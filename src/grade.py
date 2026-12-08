"""Grade a generated answer against FinanceBench's reference answer.

Two methods:
  numeric  the reference is a plain number ("$1577.00", "0.66", "10.3%", "-0.02"): 52 of 150.
           Compared in code, no LLM. Correct if
               |predicted - reference| <= max(1% of |reference|, one unit of the reference's last
                                              decimal place)
           so "0.67" vs "0.66" (a rounding difference) and "1,580" vs "1577.00" count as correct.
           A percentage given as a fraction (0.103 for "10.3%") is also accepted.
           The predicted number is the answer's `final_value` (asked for explicitly), or else the
           first number in the answer text.
  judge    any other reference (text, or text with numbers): an LLM compares meaning.
           Its instructions cover known judge problems (from the agentic-RAG article): ignore wording
           and length, allow rounding, require the same time period and the same yes/no conclusion.

An answer where the LLM said the excerpts lack the information ("found": false) is incorrect.
"""

import json
import re

from .llm import chat
from .schema import Answer

_PURE_NUMBER = re.compile(r"^\s*\$?\s*(-?[\d,]*\.?\d+)\s*%?\s*$")
_ANY_NUMBER = re.compile(r"-?\$?\s?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?")

JUDGE_SYSTEM = """You grade answers to financial questions against a reference answer written by an \
expert. Decide whether the candidate answer is correct.

Guidelines:
- Judge the substance: the key facts, numbers and conclusion. Ignore wording, length, formatting and \
extra explanation, as long as the extra content does not contradict the reference.
- Numbers may differ by rounding (e.g. 10.8% vs 11%, 2.77 vs 2.8) and still be correct. Different \
values beyond rounding are incorrect.
- If the reference gives a yes/no or direction (improved/declined, accelerate/slow), the candidate \
must reach the same conclusion.
- The candidate must address the same company and time period as the question.
- If the candidate says the information is not available, it is incorrect.
- "partially_correct": the main conclusion matches but an important part is missing or wrong.

Reply with ONE JSON object and nothing else:
{"verdict": "correct" | "partially_correct" | "incorrect", "reason": "<one sentence>"}"""


def reference_number(reference: str) -> float | None:
    m = _PURE_NUMBER.match(reference)
    return float(m.group(1).replace(",", "")) if m else None


def _decimals(reference: str) -> int:
    m = re.search(r"\.(\d+)", reference)
    return len(m.group(1)) if m else 0


def _first_number(text: str) -> float | None:
    m = _ANY_NUMBER.search(text)
    return float(m.group(1).replace(",", "") + (m.group(2) or "")) if m else None


def _numeric_close(pred: float, ref: float, reference: str) -> bool:
    tol = max(0.01 * abs(ref), 10 ** -_decimals(reference))
    candidates = [pred]
    if "%" in reference:
        candidates.append(pred * 100)  # 0.103 given for "10.3%"
    return any(abs(c - ref) <= tol + 1e-12 for c in candidates)


def grade(question: str, reference: str, answer: Answer, judge_model: str) -> dict:
    """{"method", "correct" (bool), "verdict", "reason", "pred_value", "ref_value"}"""
    if not answer.found:
        return {"method": "not_found", "correct": False, "verdict": "incorrect",
                "reason": "the model said the excerpts lack the information",
                "pred_value": None, "ref_value": reference_number(reference)}

    ref_value = reference_number(reference)
    if ref_value is not None:
        pred = answer.final_value if answer.final_value is not None else _first_number(answer.answer)
        ok = pred is not None and _numeric_close(pred, ref_value, reference)
        return {"method": "numeric", "correct": ok, "verdict": "correct" if ok else "incorrect",
                "reason": f"predicted {pred} vs reference {ref_value}",
                "pred_value": pred, "ref_value": ref_value}

    user = (f"Question: {question}\n\nReference answer: {reference}\n\n"
            f"Candidate answer: {answer.answer}")
    try:
        reply = chat([("system", JUDGE_SYSTEM), ("user", user)], model=judge_model, max_tokens=4096)
    except RuntimeError as e:
        if "Empty answer" not in str(e):
            raise
        # the judge's thinking used up the whole token limit: record it, don't stop the run
        return {"method": "judge", "correct": False, "verdict": "judge_error",
                "reason": "the judge's thinking exceeded the token limit",
                "pred_value": None, "ref_value": None}
    m = re.search(r"\{.*\}", reply, re.S)
    try:
        data = json.loads(m.group(0)) if m else {}
    except json.JSONDecodeError:
        data = {}
    verdict = data.get("verdict", "unparsed")
    return {"method": "judge", "correct": verdict == "correct", "verdict": verdict,
            "reason": data.get("reason", reply[:200]), "pred_value": None, "ref_value": None}
