"""LLM client for answer generation and the LLM judge.

Uses NibieRouter (https://router.nibie.app/v1), an OpenAI-compatible gateway that resells many
models with one key. LangChain's `ChatOpenAI` talks to it by pointing `base_url` at the gateway.

Settings:
  .env    LLM_API_KEY   the gateway key (never commit)
          LLM_BASE_URL  https://router.nibie.app/v1
  config  generate.model / evaluate.judge_model, e.g. deepseek-v4.1-flash-1017

Gateway limits (from its docs): 20 requests/minute per key, max 4,096 output tokens per request.

deepseek-v4.1-flash-1017 is a REASONING model: it "thinks" before answering, and the thinking
counts against max_tokens and is billed as output. Measured: a 60-token limit was used up by
thinking and returned an EMPTY answer; with 1,024 it used 89 thinking + 17 answer tokens. So
max_tokens must be generous, and an empty answer cut off by the limit raises an error.
`chat()` spaces requests at least MIN_INTERVAL seconds apart and retries on HTTP 429 (rate limit)
and 5xx errors with a growing wait. HTTP 402 means the prepaid balance has run out.
"""

import os
import threading
import time
from functools import cache

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from .config import ROOT

MIN_INTERVAL = 3.2          # seconds between requests: at most ~18.75 per minute (limit is 20)
MAX_OUTPUT_TOKENS = 4096    # gateway maximum per request
RETRIES = 5

_lock = threading.Lock()
_last_call = 0.0


@cache
def chat_model(model: str, temperature: float = 0.0, max_tokens: int = 2048) -> ChatOpenAI:
    load_dotenv(ROOT / ".env")
    return ChatOpenAI(
        model=model,
        api_key=os.environ["LLM_API_KEY"],
        base_url=os.environ["LLM_BASE_URL"],
        temperature=temperature,
        max_tokens=min(max_tokens, MAX_OUTPUT_TOKENS),
        max_retries=0,  # retries are handled in chat() so they also respect the pacing
        timeout=120,
    )


def _wait_turn() -> None:
    """Keep requests at least MIN_INTERVAL apart (also across threads)."""
    global _last_call
    with _lock:
        wait = _last_call + MIN_INTERVAL - time.time()
        if wait > 0:
            time.sleep(wait)
        _last_call = time.time()


def chat(messages: list, model: str, temperature: float = 0.0, max_tokens: int = 2048) -> str:
    """Send a chat request and return the reply text. `messages` is a list of LangChain
    messages or (role, text) pairs, e.g. [("system", "..."), ("user", "...")]."""
    llm = chat_model(model, temperature, max_tokens)
    for attempt in range(RETRIES):
        _wait_turn()
        try:
            reply = llm.invoke(messages)
        except Exception as e:  # openai.RateLimitError, APIStatusError, timeouts
            status = getattr(e, "status_code", None)
            if status == 402:
                raise RuntimeError("LLM gateway: prepaid balance used up (HTTP 402)") from e
            if attempt == RETRIES - 1 or (status is not None and status < 500 and status != 429):
                raise
            time.sleep(5 * (attempt + 1))
            continue
        if not reply.content and reply.response_metadata.get("finish_reason") == "length":
            raise RuntimeError(f"Empty answer: max_tokens={max_tokens} was used up by the model's "
                               "thinking. Raise max_tokens.")
        return reply.content
    raise RuntimeError("unreachable")
