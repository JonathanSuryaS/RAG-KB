# All failures: best setup (answers_best)

Run `20261207-143137_answers_best_referenced`: 72 of 150 answers not correct (78 correct).
Grouped by question type, then by where it went wrong. Gold page = the page FinanceBench marks as the
answer's source; page numbers are 1-indexed (as in a PDF viewer).

> Note: this list includes held-out questions, inspected on 2026-12-07 at the user's request. From now on
> the held-out scores are no longer an untouched test; later experiments must say they were designed after
> seeing these failures.

## Summary

| Where it went wrong                                | Single-figure questions | Analyst-style questions | Expert-written questions | Total              |
| -------------------------------------------------- | ----------------------- | ----------------------- | ------------------------ | ------------------ |
| A. Search missed → model said "not found"         | 9                       | 20                      | 15                       | **44**       |
| B. Search missed → model answered wrong/partial   | 1                       | 3                       | 7                        | **11**       |
| C. Gold page found → model still said "not found" | 5                       | 4                       | 1                        | **10**       |
| D. Gold page found → model answered wrong/partial | 1                       | 4                       | 2                        | **7**        |
| **Total failures**                           | **16** / 50       | **31** / 50       | **25** / 50        | **72** / 150 |

**A** and **B** are search failures (the gold page wasn't in the top 5). **C** and **D** happened even
though the gold page was found: an answer-step problem, or the page lacked something (e.g. a second page).

## What the failures say

**Search failures (A + B = 55 of 72).** The gold page wasn't in the top 5. Mostly analyst-style (23) and
expert-written (22) questions; single-figure questions are largely solved (10). In 44 of these 55 the model
honestly said "not found" rather than guessing. → Better search (step 3: question rewriting) is the main lever.

**Gold page found, still failed (C + D = 17).** Read one by one, they fall into four patterns:

| Pattern                                                      | Count | Examples                                                                                                                                                                                                                                                                                                                               | What would fix it                                                           |
| ------------------------------------------------------------ | ----- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| **Needs a second page or statement that wasn't found** | 8     | Inventory turnover (AES, Kraft Heinz) needs the income statement **and** the balance sheet; cash conversion cycle (General Mills), asset turnover, EBITDA margin (PepsiCo), dividend payout (General Mills), working capital (American Water: liabilities found, assets not)                                                     | Sub-questions: search each needed statement separately (multi-page problem) |
| **Right page, wrong part of it**                       | 3     | AMD revenue / margin drivers (page 43 found, but the retrieved chunk of that page lacks the drivers paragraph); Verizon retiree payments                                                                                                                                                                                               | Smaller or overlapping chunks; send both chunks of a found page             |
| **Definition or grading ambiguity**                    | 5     | PayPal working capital ($12.4B by the balance sheet vs reference $1.6B: a different definition); American Water dividends ($0.389B vs reference $0.40: rounding); J&J adjusted vs adjusted-operational EPS; Ulta fiscal-year naming; PepsiCo restructuring ($411M found, but the model said it isn't a separate income-statement line) | Not a retrieval problem: report as benchmark/grader ambiguity               |
| **Genuinely wrong or incomplete answer**               | 1–2  | Foot Locker board votes (the excerpt showed only some nominees); CVS legal battles (only some named)                                                                                                                                                                                                                                   | Partly retrieval (missing part of the table)                                |

**Takeaways**

1. Search is still the biggest problem (55 of 72), especially for analyst-style and expert-written questions.
2. The next biggest is **calculations that need two statements** (8): one is found, the other isn't.
3. About 5 failures are arguably not real errors (definitions, rounding, fiscal-year naming), so true answer accuracy is a little above 0.520.

## Single-figure questions (metrics-generated): 16 failures

### A. Search missed → model said "not found" (9)

**financebench_id_02987** (held-out) · gold ACTIVISIONBLIZZARD_2019_10K p[69, 70] · gold rank in top 10: 10

- **Question:** What is the FY2019 fixed asset turnover ratio for Activision Blizzard? Fixed asset turnover ratio is defined as: FY2019 revenue / (average PP&E between FY2018 and FY2019). Round your answer to two decimal places. Base your judgments on the information provided primarily in the statement of income and the statement of financial position.
- **Reference:** 24.26
- **Model answer:** The excerpts provide FY2019 total consolidated net revenues of $6,489 million, but they do not include property, plant, and equipment balances for FY2018 or FY2019, so the fixed asset turnover ratio cannot be calculated.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 ACTIVISIONBLIZZARD_2019_10K p107; #2 ACTIVISIONBLIZZARD_2019_10K p91; #3 ACTIVISIONBLIZZARD_2019_10K p174; #4 ACTIVISIONBLIZZARD_2019_10K p103; #5 ACTIVISIONBLIZZARD_2019_10K p92

**financebench_id_03620** (held-out) · gold PEPSICO_2022_10K p[62, 64] · gold rank in top 10: 6

- **Question:** What is the FY2022 unadjusted EBITDA less capex for PepsiCo? Define unadjusted EBITDA as unadjusted operating income + depreciation and amortization [from cash flow statement]. Answer in USD millions. Respond to the question by assuming the perspective of an investment analyst who can only use the details shown within the statement of cash flows and the income statement.
- **Reference:** $9068.00
- **Model answer:** The excerpts do not contain PepsiCo's FY2022 income statement or FY2022 cash flow statement, so FY2022 unadjusted operating income and depreciation and amortization cannot be determined.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 PEPSICO_2021_10K p207; #2 PEPSICO_2021_10K p63; #3 PEPSICO_2022_10K p434; #4 PEPSICO_2023Q1_EARNINGS p15; #5 PEPSICO_2021_10K p46

**financebench_id_04080** (held-out) · gold NIKE_2021_10K p[59, 61] · gold rank in top 10: not found

- **Question:** When primarily referencing the income statement and the statement of financial position, what is the FY2021 inventory turnover ratio for Nike? Inventory turnover ratio is defined as: (FY2021 COGS) / (average inventory between FY2020 and FY2021). Round your answer to two decimal places.
- **Reference:** 3.46
- **Model answer:** FY2021 inventory turnover = $24,576M COGS / average inventory of ($6,854M FY2020 + $6,854M FY2021)/2. The excerpts do not provide FY2020 or FY2021 inventory balances (only FY2022 and FY2023), so the ratio cannot be computed.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 NIKE_2023_10K p61; #2 NIKE_2019_10K p33; #3 NIKE_2023_10K p62; #4 NIKE_2023_10K p59; #5 NIKE_2019_10K p56

**financebench_id_04672** (held-out) · gold 3M_2018_10K p[58] · gold rank in top 10: not found

- **Question:** Assume that you are a public equities analyst. Answer the following question by primarily using information that is shown in the balance sheet: what is the year end FY2018 net PPNE for 3M? Answer in USD billions.
- **Reference:** $8.70
- **Model answer:** The excerpts provided do not include 3M's balance sheet, so the year-end FY2018 net PP&E cannot be determined from the given information.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 3M_2018_10K p44; #2 3M_2018_10K p100; #3 3M_2018_10K p47; #4 3M_2018_10K p46; #5 3M_2018_10K p48

**financebench_id_04700** (held-out) · gold MICROSOFT_2016_10K p[52] · gold rank in top 10: 10

- **Question:** What is the FY2016 COGS for Microsoft? Please state answer in USD millions. Provide a response to the question by primarily using the statement of income.
- **Reference:** $32780.00
- **Model answer:** The excerpts provided do not contain the statement of income or a cost of revenue/COGS figure for FY2016, so the FY2016 COGS for Microsoft cannot be determined from the provided information.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 MICROSOFT_2016_10K p43; #2 MICROSOFT_2016_10K p29; #3 MICROSOFT_2016_10K p81; #4 MICROSOFT_2016_10K p42; #5 MICROSOFT_2016_10K p94

**financebench_id_06247** (held-out) · gold WALMART_2018_10K p[57, 59] · gold rank in top 10: not found

- **Question:** What is FY2018 days payable outstanding (DPO) for Walmart? DPO is defined as: 365 * (average accounts payable between FY2017 and FY2018) / (FY2018 COGS + change in inventory between FY2017 and FY2018). Round your answer to two decimal places. Please base your judgments on the information provided primarily in the statement of financial position and the P&L statement.
- **Reference:** 42.69
- **Model answer:** The excerpts provided do not contain Walmart's FY2018 accounts payable, FY2017 accounts payable, FY2018 cost of goods sold, or FY2017/FY2018 inventory balances, so DPO cannot be calculated.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 WALMART_2018_10K p196; #2 WALMART_2018_10K p222; #3 WALMART_2020_10K p64; #4 WALMART_2019_10K p54; #5 WALMART_2020_10K p59

**financebench_id_06655** (held-out) · gold AMAZON_2017_10K p[38, 40] · gold rank in top 10: 6

- **Question:** What is Amazon's FY2017 days payable outstanding (DPO)? DPO is defined as: 365 * (average accounts payable between FY2016 and FY2017) / (FY2017 COGS + change in inventory between FY2016 and FY2017). Round your answer to two decimal places. Address the question by using the line items and information shown within the balance sheet and the P&L statement.
- **Reference:** 93.86
- **Model answer:** The provided excerpts do not include the FY2016 and FY2017 ending accounts payable balances from the balance sheet or FY2017 cost of goods sold from the P&L, so FY2017 DPO cannot be calculated from the given information.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 AMAZON_2019_10K p49; #2 AMAZON_2019_10K p43; #3 AMAZON_2017_10K p37; #4 AMAZON_2019_10K p37; #5 AMAZON_2017_10K p77

**financebench_id_10130** (held-out) · gold CORNING_2020_10K p[70, 72] · gold rank in top 10: 10

- **Question:** Based on the information provided primarily in the balance sheet and the statement of income, what is FY2020 days payable outstanding (DPO) for Corning? DPO is defined as: 365 * (average accounts payable between FY2019 and FY2020) / (FY2020 COGS + change in inventory between FY2019 and FY2020). Round your answer to two decimal places.
- **Reference:** 63.86
- **Model answer:** The provided excerpts do not include the balance sheet accounts payable or inventory figures, nor the statement of income cost of goods sold figure needed to calculate FY2020 DPO.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 CORNING_2020_10K p44; #2 CORNING_2020_10K p95; #3 CORNING_2020_10K p121; #4 CORNING_2021_10K p110; #5 CORNING_2020_10K p31

**financebench_id_10420** (held-out) · gold AES_2022_10K p[130, 132] · gold rank in top 10: not found

- **Question:** Based on the information provided primarily in the statement of financial position and the statement of income, what is AES's FY2022 return on assets (ROA)? ROA is defined as: FY2022 net income / (average total assets between FY2021 and FY2022). Round your answer to two decimal places.
- **Reference:** -0.02
- **Model answer:** The excerpts do not contain AES's consolidated total assets for FY2021 and FY2022 or consolidated net income for FY2022, so ROA cannot be calculated.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 AES_2022_10K p2; #2 AES_2022_10K p214; #3 AES_2022_10K p111; #4 AES_2022_10K p202; #5 AES_2022_10K p94

### B. Search missed → model answered wrong/partial (1)

**financebench_id_04784** (held-out) · gold WALMART_2019_10K p[48] · gold rank in top 10: not found

- **Question:** Based on the information provided primarily in the statement of income, what is the FY2018 - FY2019 change in unadjusted operating income % margin for Walmart? Answer in units of percents and round to one decimal place.
- **Reference:** 0.2%
- **Model answer:** The unadjusted operating income % margin was 4.3% in FY2018 (20,437/495,761) and 4.3% in FY2019 (21,957/510,329), so the change is 0.0 percentage points.
- **Grade:** numeric: incorrect (predicted 0.0 vs reference 0.2)
- **Top 5 pages:** #1 WALMART_2020_10K p37; #2 WALMART_2020_10K p81; #3 WALMART_2019_10K p35; #4 WALMART_2019_10K p77; #5 WALMART_2020_10K p56

### C. Gold page found → model still said "not found" (5)

**financebench_id_04103** (held-out) · gold GENERALMILLS_2019_10K p[53, 55] · gold rank in top 10: 5

- **Question:** What is the FY2019 cash conversion cycle (CCC) for General Mills? CCC is defined as: DIO + DSO - DPO. DIO is defined as: 365 * (average inventory between FY2018 and FY2019) / (FY2019 COGS). DSO is defined as: 365 * (average accounts receivable between FY2018 and FY2019) / (FY2019 Revenue). DPO is defined as: 365 * (average accounts payable between FY2018 and FY2019) / (FY2019 COGS + change in inventory between FY2018 and FY2019). Round your answer to two decimal places. Address the question by using the line items and information shown within the income statement and the balance sheet.
- **Reference:** -3.7
- **Model answer:** The excerpts do not include FY2019 revenue or cost of sales, so the CCC cannot be calculated. Only the balance sheet items needed for averages are available.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 GENERALMILLS_2019_10K p57; #2 GENERALMILLS_2020_10K p52; #3 GENERALMILLS_2019_10K p118; #4 GENERALMILLS_2019_10K p58; #5 GENERALMILLS_2019_10K p55 ★

**financebench_id_04412** (held-out) · gold LOCKHEEDMARTIN_2020_10K p[67, 69] · gold rank in top 10: 1

- **Question:** We need to calculate a reasonable approximation (or exact number if possible) of a financial metric. Basing your judgment by information plainly provided in the balance sheet and the P&L statement, what is Lockheed Martin's FY2020 asset turnover ratio? Asset turnover ratio is defined as: FY2020 revenue / (average total assets between FY2019 and FY2020). Round your answer to two decimal places.
- **Reference:** 1.33
- **Model answer:** The excerpts provide FY2020 and FY2019 total assets of $50,710 million and $47,528 million, but they do not include FY2020 revenue from the P&L statement, so the asset turnover ratio cannot be calculated.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 LOCKHEEDMARTIN_2020_10K p69 ★; #2 LOCKHEEDMARTIN_2022_10K p65; #3 LOCKHEEDMARTIN_2021_10K p68; #4 LOCKHEEDMARTIN_2021_10K p77; #5 LOCKHEEDMARTIN_2021_10K p69

**financebench_id_04481** (held-out) · gold PEPSICO_2022_10K p[62, 64] · gold rank in top 10: 4

- **Question:** What is the FY2022 unadjusted EBITDA % margin for PepsiCo? Calculate unadjusted EBITDA using unadjusted operating income and D&A (from cash flow statement). Give a response to the question by relying on the details shown in the statement of cash flows and the P&L statement.
- **Reference:** 16.5%
- **Model answer:** The excerpts do not contain PepsiCo's FY2022 net revenue or unadjusted operating income from the P&L statement, so the unadjusted EBITDA % margin cannot be calculated. The 2022 cash flow statement provides D&A of $2,763 million, but operating income and revenue are not shown.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 PEPSICO_2021_10K p63; #2 PEPSICO_2023Q1_EARNINGS p14; #3 PEPSICO_2023Q1_EARNINGS p12; #4 PEPSICO_2022_10K p64 ★; #5 PEPSICO_2022_10K p32

**financebench_id_10136** (held-out) · gold GENERALMILLS_2022_10K p[45, 49] · gold rank in top 10: 2

- **Question:** We want to calculate a financial metric. Please help us compute it by basing your answers off of the cash flow statement and the income statement. Here's the question: what is the FY2022 retention ratio (using total cash dividends paid and net income attributable to shareholders) for General Mills? Round answer to two decimal places.
- **Reference:** 0.54
- **Model answer:** The excerpts provide FY2022 net earnings attributable to General Mills of $2,707.3 million, but the cash flow statement excerpt is truncated before any dividends paid line. The $1,244.5 million figure shown is cash dividends declared, not total cash dividends paid, so the retention ratio cannot be computed from the provided excerpts.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 GENERALMILLS_2022_10K p48; #2 GENERALMILLS_2022_10K p49 ★; #3 GENERALMILLS_2022_10K p45 ★; #4 GENERALMILLS_2022_10K p28; #5 GENERALMILLS_2022_10K p46

**financebench_id_10499** (held-out) · gold KRAFTHEINZ_2019_10K p[50, 52] · gold rank in top 10: 1

- **Question:** What is Kraft Heinz's FY2019 inventory turnover ratio? Inventory turnover ratio is defined as: (FY2019 COGS) / (average inventory between FY2018 and FY2019). Round your answer to two decimal places. Please base your judgments on the information provided primarily in the balance sheet and the P&L statement.
- **Reference:** 6.25
- **Model answer:** The excerpts provide FY2019 cost of products sold ($16,830 million) but do not include the balance sheet inventory figures for FY2018 and FY2019, so average inventory and the inventory turnover ratio cannot be calculated.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 KRAFTHEINZ_2019_10K p50 ★; #2 KRAFTHEINZ_2019_10K p111; #3 KRAFTHEINZ_2019_10K p45; #4 KRAFTHEINZ_2019_10K p26; #5 KRAFTHEINZ_2019_10K p113

### D. Gold page found → model answered wrong/partial (1)

**financebench_id_05718** (held-out) · gold AMERICANWATERWORKS_2020_10K p[86] · gold rank in top 10: 3

- **Question:** How much (in USD billions) did American Water Works pay out in cash dividends for FY2020? Compute or extract the answer by primarily using the details outlined in the statement of cash flows.
- **Reference:** $0.40
- **Model answer:** American Water Works paid $389 million in cash dividends in FY2020, which is $0.389 billion.
- **Grade:** numeric: incorrect (predicted 0.389 vs reference 0.4)
- **Top 5 pages:** #1 AMERICANWATERWORKS_2022_10K p85; #2 AMERICANWATERWORKS_2021_10K p88; #3 AMERICANWATERWORKS_2020_10K p86 ★; #4 AMERICANWATERWORKS_2021_10K p89; #5 AMERICANWATERWORKS_2020_10K p84

## Analyst-style questions (domain-relevant): 31 failures

### A. Search missed → model said "not found" (20)

**financebench_id_00005** (held-out) · gold CORNING_2022_10K p[60] · gold rank in top 10: not found

- **Question:** Does Corning have positive working capital based on FY2022 data? If working capital is not a useful or relevant metric for this company, then please state that and explain why.
- **Reference:** Yes. Corning had a positive working capital amount of $831 million by FY 2022 close. This answer considers only operating current assets and current liabilities that were clearly shown in the balance sheet.
- **Model answer:** The excerpts do not contain Corning's FY2022 working capital figures (the only working capital data shown is for 2021 and 2020: $2,853 million and $4,237 million), so a FY2022 working capital determination cannot be made from the provided excerpts.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 CORNING_2022_10K p103; #2 CORNING_2022_10K p91; #3 CORNING_2022_10K p102; #4 CORNING_2021_10K p41; #5 CORNING_2021_10K p116

**financebench_id_00216** (held-out) · gold VERIZON_2022_10K p[56] · gold rank in top 10: not found

- **Question:** Does Verizon have a reasonably healthy liquidity profile based on its quick ratio for FY 2022? If the quick ratio is not relevant to measure liquidity, please state that and explain why.
- **Reference:** No. The quick ratio was approximately 0.54 for Verizon. It indicated that Verizon does not have a healthy liquidity profile.
- **Model answer:** The excerpts do not provide FY 2022 current assets, inventory, or current liabilities, so Verizon’s quick ratio cannot be calculated; they only state qualitatively that its sources of funds are sufficient to meet operating and investing requirements. Therefore, a quick-ratio-based assessment of liquidity health cannot be made from the provided excerpts.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 VERIZON_2022_10K p37; #2 VERIZON_2021_10K p76; #3 VERIZON_2022_10K p90; #4 VERIZON_2021_10K p59; #5 VERIZON_2021_10K p92

**financebench_id_00222** (held-out) · gold AMD_2022_10K p[56] · gold rank in top 10: not found

- **Question:** Does AMD have a reasonably healthy liquidity profile based on its quick ratio for FY22? If the quick ratio is not relevant to measure liquidity, please state that and explain why.
- **Reference:** Yes. The quick ratio is 1.57, calculated as (cash and cash equivalents+Short term investments+Accounts receivable, net+receivables from related parties)/ (current liabilities).
- **Model answer:** The provided excerpts do not include AMD’s current assets, inventory, or current liabilities for FY22, so the quick ratio cannot be calculated and liquidity cannot be assessed from the excerpts.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 AMD_2022_10K p60; #2 AMD_2022_10K p4; #3 AMD_2022_10K p104; #4 AMD_2022_10K p5; #5 AMD_2022_10K p42

**financebench_id_00438** (held-out) · gold ADOBE_2022_10K p[54] · gold rank in top 10: not found

- **Question:** Does Adobe have an improving operating margin profile as of FY2022? If operating margin is not a useful metric for a company like this, then state that and explain why.
- **Reference:** No the operating margins of Adobe have recently declined from 36.8% in FY 2021 to 34.6% in FY2022. A drop by 2.2% in a year.
- **Model answer:** The excerpts provided do not contain Adobe's operating income or operating margin figures for FY2022 or FY2021, so I cannot determine whether its operating margin profile is improving.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 ADOBE_2022_10K p4; #2 ADOBE_2022_10K p39; #3 ADOBE_2022_10K p58; #4 ADOBE_2022_10K p17; #5 ADOBE_2022_10K p36

**financebench_id_00499** (held-out) · gold 3M_2022_10K p[48, 50, 52] · gold rank in top 10: not found

- **Question:** Is 3M a capital-intensive business based on FY2022 data?
- **Reference:** No, the company is managing its CAPEX and Fixed Assets pretty efficiently, which is evident from below key metrics: CAPEX/Revenue Ratio: 5.1% Fixed assets/Total Assets: 20% Return on Assets= 12.4%
- **Model answer:** The excerpts do not provide enough information to determine capital intensity (e.g., capital expenditures relative to revenue or total assets) for FY2022; they only show PP&E purchases of $808 million for the first six months of 2022 and working capital data.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 3M_2023Q2_10Q p70; #2 3M_2022_10K p37; #3 3M_2023Q2_10Q p71; #4 3M_2022_10K p38; #5 3M_2023Q2_10Q p72

**financebench_id_00552** (held-out) · gold MICROSOFT_2023_10K p[60] · gold rank in top 10: not found

- **Question:** Has Microsoft increased its debt on balance sheet between FY2023 and the FY2022 period?
- **Reference:** No. Microsoft decreased its debt by $2.5bn in FY 2023 vs FY 2022.
- **Model answer:** The provided excerpts do not include Microsoft’s balance sheet debt figures for FY2023 or FY2022, so I cannot determine whether debt increased.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 MICROSOFT_2023_10K p40; #2 MICROSOFT_2023_10K p63; #3 MICROSOFT_2023_10K p96; #4 MICROSOFT_2023_10K p44; #5 MICROSOFT_2023_10K p41

**financebench_id_00566** (held-out) · gold VERIZON_2022_10K p[77] · gold rank in top 10: not found

- **Question:** Has Verizon increased its debt on balance sheet between 2022 and the 2021 fiscal period?
- **Reference:** No. Verizon's debt decreased by $229 million.
- **Model answer:** No. Total debt was $150.9 billion at December 31, 2021, and the 2022 10-K reports average debt outstanding of $151,226 million in 2022 versus $147,035 million in 2021, but the excerpts do not provide the total debt balance at December 31, 2022, so a direct comparison of year-end debt levels cannot be made from the provided excerpts.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 VERIZON_2021_10K p17; #2 VERIZON_2022_10K p25; #3 VERIZON_2022_10K p41; #4 VERIZON_2022_10K p40; #5 VERIZON_2022_10K p18

**financebench_id_00669** (held-out) · gold JOHNSON_JOHNSON_2022_10K p[34] · gold rank in top 10: not found

- **Question:** What drove gross margin change as of FY2022 for JnJ? If gross margin is not a useful metric for a company like this, then please state that and explain why.
- **Reference:** For FY22, JnJ had changes in gross margin due to: One-time COVID-19 vaccine manufacturing exit related costs, Currency impacts in the Pharmaceutical segment, Commodity inflation in the MedTech and Consumer Health segments, partially offset by Supply chain benefits in the Consumer Health segment.
- **Model answer:** The excerpts do not contain a gross margin figure or explanation for JnJ's full-year FY2022 (only Q4 2022 gross margin, which fell from 67.9% to 67.2% of sales), so the driver of the FY2022 gross margin change cannot be determined from the provided material.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 JOHNSON_JOHNSON_2023Q2_EARNINGS p1; #2 JOHNSON_JOHNSON_2022Q4_EARNINGS p1; #3 JOHNSON_JOHNSON_2022_10K p108; #4 JOHNSON_JOHNSON_2022_10K p1; #5 JOHNSON_JOHNSON_2022Q4_EARNINGS p10

**financebench_id_00684** (held-out) · gold AMCOR_2023_10K p[50] · gold rank in top 10: not found

- **Question:** Does AMCOR have an improving gross margin profile as of FY2023? If gross margin is not a useful metric for a company like this, then state that and explain why.
- **Reference:** No. For AMCOR there has been a slight decline in gross margins by 0.8%.
- **Model answer:** The excerpts do not provide gross profit or gross margin figures for FY2023 (or FY2022), so it is not possible to determine whether Amcor's gross margin profile is improving; the filings instead emphasize Adjusted EBIT and Adjusted EBIT/Sales margins (e.g., Flexibles segment margin fell from 13.6% to 12.8%).
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 AMCOR_2023Q4_EARNINGS p1; #2 AMCOR_2023_10K p30; #3 AMCOR_2023Q4_EARNINGS p7; #4 AMCOR_2023Q4_EARNINGS p6; #5 AMCOR_2023Q4_EARNINGS p3

**financebench_id_00685** (held-out) · gold BESTBUY_2023_10K p[40] · gold rank in top 10: not found

- **Question:** Are Best Buy's gross margins historically consistent (not fluctuating more than roughly 2% each year)? If gross margins are not a relevant metric for a company like this, then please state that and explain why.
- **Reference:** Yes, the margins have been consistent, there has been a minor decline of 1.1% in gross margins between FY2022 and FY2023.
- **Model answer:** The excerpts do not provide a clear multi-year gross margin series for Best Buy; excerpt [1] shows a series of percentages (19.2%, 19.3%, 18.8%, 20.0%, 20.7%) that appear to be gross profit rates, which vary by about 1.9 percentage points, but the labels are ambiguous and the other excerpts only discuss gross profit rate qualitatively. Gross margin is a relevant metric for a retailer like Best Buy, so the 'not relevant' caveat does not apply, but the excerpts are insufficient to fully confirm historical consistency.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 BESTBUY_2017_10K p26; #2 BESTBUY_2019_10K p26; #3 BESTBUY_2024Q2_10Q p18; #4 BESTBUY_2017_10K p27; #5 BESTBUY_2024Q2_10Q p14

**financebench_id_00711** (practice) · gold JOHNSON_JOHNSON_2022_10K p[46, 47] · gold rank in top 10: not found

- **Question:** Roughly how many times has JnJ sold its inventory in FY2022? Calculate inventory turnover ratio for FY2022; if conventional inventory management is not meaningful for the company then state that and explain why.
- **Reference:** JnJ sold its inventory 2.7 times in FY2022.
- **Model answer:** The excerpts do not contain inventory or cost of goods sold figures for full-year FY2022 (only quarterly cost of products sold), so the FY2022 inventory turnover ratio cannot be calculated from the provided information.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p18; #2 JOHNSON_JOHNSON_2022Q4_EARNINGS p8; #3 JOHNSON_JOHNSON_2023Q2_EARNINGS p8; #4 JOHNSON_JOHNSON_2023Q2_EARNINGS p10; #5 JOHNSON_JOHNSON_2022Q4_EARNINGS p10

**financebench_id_00720** (held-out) · gold AMERICANEXPRESS_2022_10K p[96] · gold rank in top 10: not found

- **Question:** What drove gross margin change as of the FY2022 for American Express? If gross margin is not a useful metric for a company like this, then please state that and explain why.
- **Reference:** Performance is not measured through gross margin
- **Model answer:** Gross margin is not a useful metric for American Express because it is a financial services company that reports total revenues net of interest expense rather than cost of goods sold; the excerpts do not provide a gross margin figure or a gross margin change for FY2022, so the drivers of such a change cannot be determined from the provided material.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 AMERICANEXPRESS_2022_10K p126; #2 AMERICANEXPRESS_2022_10K p99; #3 AMERICANEXPRESS_2022_10K p150; #4 AMERICANEXPRESS_2022_10K p92; #5 AMERICANEXPRESS_2022_10K p45

**financebench_id_00735** (held-out) · gold PEPSICO_2022_10K p[26] · gold rank in top 10: not found

- **Question:** Has Pepsico reported any materially important ongoing legal battles from FY2022 and FY2021?
- **Reference:** No, Pepsico is not involved in material legal battles.
- **Model answer:** The excerpts do not provide enough information to determine whether PepsiCo reported materially important ongoing legal battles in FY2022 and FY2021; they only include a generic risk-factor reference to potential litigation liabilities, not specific legal proceedings.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 PEPSICO_2022_10K p32; #2 PEPSICO_2022_10K p121; #3 PEPSICO_2023Q1_EARNINGS p16; #4 PEPSICO_2021_10K p546; #5 PEPSICO_2022_10K p64

**financebench_id_00790** (held-out) · gold CVSHEALTH_2022_10K p[108, 110] · gold rank in top 10: not found

- **Question:** Is CVS Health a capital-intensive business based on FY2022 data?
- **Reference:** Yes, CVS Health requires an extensive asset base to operate, which is evident from its ROA of only 1.82% in 2022 and 3.39% in 2021, though it should be noted that a significant portion of this asset base is goodwill, and CVS's fixed assets/total assets ratio is on the lower side of 5.6%.
- **Model answer:** The excerpts do not contain the capital expenditure or total asset figures needed to assess capital intensity for FY2022, so this cannot be determined from the provided information.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 CVSHEALTH_2022_10K p115; #2 CVSHEALTH_2022_10K p167; #3 CVSHEALTH_2022_10K p4; #4 CVSHEALTH_2022_10K p168; #5 CVSHEALTH_2022_10K p191

**financebench_id_00799** (practice) · gold AMCOR_2023_10K p[52] · gold rank in top 10: not found

- **Question:** Has AMCOR's quick ratio improved or declined between FY2023 and FY2022? If the quick ratio is not something that a financial analyst would ask about a company like this, then state that and explain why.
- **Reference:** The quick ratio has slightly improved from 0.67 times to 0.69 times between FY 2023 and FY 2022.(3.4% jump)
- **Model answer:** The excerpts do not contain balance sheet data (current assets, inventory, or current liabilities) for FY2022 or FY2023, so the quick ratio cannot be calculated and it is not possible to say whether it improved or declined.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 AMCOR_2023Q4_EARNINGS p1; #2 AMCOR_2023_10K p30; #3 AMCOR_2023Q2_10Q p34; #4 AMCOR_2023Q4_EARNINGS p5; #5 AMCOR_2023Q4_EARNINGS p7

**financebench_id_00807** (practice) · gold 3M_2023Q2_10Q p[5] · gold rank in top 10: not found

- **Question:** Does 3M have a reasonably healthy liquidity profile based on its quick ratio for Q2 of FY2023? If the quick ratio is not relevant to measure liquidity, please state that and explain why.
- **Reference:** No. The quick ratio for 3M was 0.96 by Jun'23 close, which needs a bit of an improvement to touch the 1x mark
- **Model answer:** The excerpts do not provide the current assets, inventory, or current liabilities figures needed to calculate 3M's quick ratio for Q2 FY2023, so a quick ratio cannot be computed from the provided information. The excerpts only qualitatively state that 3M maintains a strong liquidity profile, supported by cash on hand and commercial paper access.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 3M_2022_10K p37; #2 3M_2023Q2_10Q p70; #3 3M_2023Q2_10Q p73; #4 3M_2022_10K p42; #5 3M_2023Q2_10Q p83

**financebench_id_00941** (held-out) · gold 3M_2023Q2_10Q p[1] · gold rank in top 10: not found

- **Question:** Which debt securities are registered to trade on a national securities exchange under 3M's name as of Q2 of 2023?
- **Reference:** Following debt securities registered under 3M's name are listed to trade on the New York Stock Exchange: -1.500% Notes due 2026 (Trading Symbol: MMM26) -1.750% Notes due 2030 (Trading Symbol: MMM30) -1.500% Notes due 2031 (Trading Symbol: MMM31)
- **Model answer:** The excerpts do not identify any debt securities registered to trade on a national securities exchange under 3M's name; they only mention 3M's common stock (ticker MMM) listed on the NYSE, Chicago Stock Exchange, and SIX Swiss Exchange.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 3M_2023Q2_10Q p71; #2 3M_2023Q2_10Q p73; #3 3M_2022_10K p38; #4 3M_2022_10K p18; #5 3M_2022_10K p40

**financebench_id_01079** (held-out) · gold AMCOR_2023_10K p[64] · gold rank in top 10: not found

- **Question:** What are major acquisitions that AMCOR has done in FY2023, FY2022 and FY2021?
- **Reference:** Amcor completed these acquisitions during FY2023: -100% equity interest of a flexibles manufacturing company in the Czech Republic - 100% equity interest in a medical device packaging manufacturing site in Shanghai, China. -acquisition of a New Zealand-based leading manufacturer of state-of-the-art, automated protein packaging machines.
- **Model answer:** The excerpts provided do not contain information about major acquisitions by Amcor in FY2023, FY2022, or FY2021; they only discuss general business conditions, financial results, and the 2019 Bemis acquisition.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 AMCOR_2023_10K p30; #2 AMCOR_2023Q2_10Q p34; #3 AMCOR_2023Q4_EARNINGS p1; #4 AMCOR_2023Q2_10Q p7; #5 AMCOR_2020_10K p53

**financebench_id_01226** (held-out) · gold 3M_2022_10K p[27] · gold rank in top 10: not found

- **Question:** What drove operating margin change as of FY2022 for 3M? If operating margin is not a useful metric for a company like this, then please state that and explain why.
- **Reference:** Operating Margin for 3M in FY2022 has decreased by 1.7% primarily due to: -Decrease in gross Margin -mostly one-off charges including Combat Arms Earplugs litigation, impairment related to exiting PFAS manufacturing, costs related to exiting Russia and divestiture-related restructuring charges
- **Model answer:** (no answer: the model's thinking exceeded the token limit)
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 3M_2023Q2_10Q p62; #2 3M_2022_10K p37; #3 3M_2022_10K p53; #4 3M_2022_10K p21; #5 3M_2022_10K p20

**financebench_id_01290** (practice) · gold BOEING_2022_10K p[8, 10, 14] · gold rank in top 10: not found

- **Question:** Who are the primary customers of Boeing as of FY2022?
- **Reference:** Boeing's primary customers as of FY2022 are a limited number of commercial airlines and the US government. The US government accounted for 40% of Boeing's total revenues in FY2022.
- **Model answer:** The excerpts describe Boeing's segments and note that Commercial Airplanes markets commercial jet aircraft principally to the commercial airline industry worldwide, while Defense, Space & Security serves military/government customers and Global Services serves commercial and defense customers. However, they do not provide a specific list or identification of Boeing's primary customers as of FY2022.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 BOEING_2022_10K p3; #2 BOEING_2022_10K p57; #3 BOEING_2022_10K p22; #4 BOEING_2022_10K p129; #5 BOEING_2022_10K p128

### B. Search missed → model answered wrong/partial (3)

**financebench_id_00215** (practice) · gold VERIZON_2022_10K p[23, 56] · gold rank in top 10: not found

- **Question:** Is Verizon a capital intensive business based on FY 2022 data?
- **Reference:** Yes. Verizon's capital intensity ratio was approximately 2.774729. This means that it took approximately $2.77 of assets to generate $1 of revenue and thus, Verizon can be considered capital intensive.
- **Model answer:** Yes. In FY 2022, Verizon's capital expenditures were $23.1 billion against operating revenues of $136,835 million, or about 16.9% of revenue, and the company describes its strategy as requiring significant capital investments, indicating a capital intensive business.
- **Grade:** judge: partially_correct (The candidate correctly concludes Verizon is capital intensive for FY2022, but it relies on capex/revenue (16.9%) rather than the reference's total assets/revenue capital intensity ratio of approximately 2.77, so the key metric is missing.)
- **Top 5 pages:** #1 VERIZON_2021_10K p20; #2 VERIZON_2022_10K p21; #3 VERIZON_2021_10K p35; #4 VERIZON_2022_10K p38; #5 VERIZON_2022_10K p39

**financebench_id_01009** (held-out) · gold PEPSICO_2022_10K p[4, 5] · gold rank in top 10: not found

- **Question:** What are the geographies that Pepsico primarily operates in as of FY2022?
- **Reference:** As of FY2022, Pepsico primarily operates in the following geographies: North America, Latin America, Europe, Africa, Middle East, South Asia, Asia Pacific, Australia, New Zealand and China.
- **Model answer:** As of FY2022, PepsiCo is a global company that makes, markets, distributes and sells its products while serving customers and consumers in more than 200 countries and territories.
- **Grade:** judge: incorrect (The candidate answer does not list the specific geographies (North America, Latin America, Europe, etc.) that the reference requires, instead giving a generic statement about operating in 200+ countries.)
- **Top 5 pages:** #1 PEPSICO_2022_10K p32; #2 PEPSICO_2021_10K p33; #3 PEPSICO_2021_10K p28; #4 PEPSICO_2021_10K p534; #5 PEPSICO_2022_10K p482

**financebench_id_01028** (held-out) · gold AMERICANEXPRESS_2022_10K p[155] · gold rank in top 10: not found

- **Question:** What are the geographies that American Express primarily operates in as of 2022?
- **Reference:** United States, EMEA, APAC, and LACC
- **Model answer:** Per Note 24, American Express evaluates its geographic operations primarily as the United States versus outside the United States, with U.S. Consumer Services and Commercial Services serving U.S. customers, International Card Services serving customers outside the United States, and Global Merchant and Network Services operating a global network.
- **Grade:** judge: incorrect (The candidate describes U.S. vs. non-U.S. and business segments rather than naming the four primary geographies (United States, EMEA, APAC, LACC) as the reference requires.)
- **Top 5 pages:** #1 AMERICANEXPRESS_2022_10K p153; #2 AMERICANEXPRESS_2022_10K p6; #3 AMERICANEXPRESS_2022_10K p252; #4 AMERICANEXPRESS_2022_10K p157; #5 AMERICANEXPRESS_2022_10K p126

### C. Gold page found → model still said "not found" (4)

**financebench_id_00070** (held-out) · gold AMERICANWATERWORKS_2022_10K p[81, 82] · gold rank in top 10: 1

- **Question:** Does American Water Works have positive working capital based on FY2022 data? If working capital is not a useful or relevant metric for this company, then please state that and explain why.
- **Reference:** No, American Water Works had negative working capital of -$1561M in FY 2022.
- **Model answer:** The excerpts do not provide enough information to determine whether FY2022 working capital was positive: they show total current liabilities of $2,811 million but not current assets. Working capital is also not a meaningful standalone metric here because the FY2022 cash flow shows large capital expenditures ($2,297 million) and net short-term borrowings ($591 million), so current-liability balances are financing-driven and cannot be assessed without the full balance sheet.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 AMERICANWATERWORKS_2022_10K p82 ★; #2 AMERICANWATERWORKS_2021_10K p88; #3 AMERICANWATERWORKS_2022_10K p85; #4 AMERICANWATERWORKS_2022_10K p83; #5 AMERICANWATERWORKS_2021_10K p85

**financebench_id_00540** (held-out) · gold AES_2022_10K p[130, 132] · gold rank in top 10: 2

- **Question:** Roughly how many times has AES Corporation sold its inventory in FY2022? Calculate inventory turnover ratio for the FY2022; if conventional inventory management is not meaningful for the company then state that and explain why.
- **Reference:** AES has converted inventory 9.5 times in FY 2022.
- **Model answer:** The excerpts do not provide inventory balances, so the FY2022 inventory turnover ratio cannot be calculated from the given information; excerpt [2] gives total cost of sales of $10,069 million, but no beginning/ending inventory figures are included. Thus I cannot determine whether conventional inventory management is not meaningful for AES based solely on these excerpts.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 AES_2022_10K p217; #2 AES_2022_10K p132 ★; #3 AES_2022_10K p2; #4 AES_2022_10K p134; #5 AES_2022_10K p214

**financebench_id_00917** (held-out) · gold AMD_2022_10K p[43] · gold rank in top 10: 2

- **Question:** What drove operating margin change as of the FY22 for AMD? If operating margin is not a useful metric for a company like this, then please state that and explain why.
- **Reference:** The decrease in AMD's operating income was primarily driven by amortization of intangible assets associated with the Xilinx acquisition
- **Model answer:** The excerpts provided do not contain AMD's operating margin figures or a discussion of the drivers of operating margin change for FY22, so this cannot be determined from the given information.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 AMD_2022_10K p14; #2 AMD_2022_10K p43 ★; #3 AMD_2022_10K p4; #4 AMD_2022_10K p104; #5 AMD_2022_10K p60

**financebench_id_01198** (held-out) · gold AMD_2022_10K p[43] · gold rank in top 10: 4

- **Question:** What drove revenue change as of the FY22 for AMD?
- **Reference:** In 2022, AMD reported Higher sales of their EPYC server processors, higher semi-custom product sales, and the inclusion of Xilinx embedded product sales
- **Model answer:** The provided excerpts do not include AMD’s FY2022 revenue-change discussion or the specific drivers/quantities behind the year-over-year revenue change. Excerpt 4 notes the Xilinx and Pensando acquisitions expanded AMD’s portfolio and markets, but it does not state how those or other factors drove FY2022 revenue.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 AMD_2022_10K p104; #2 AMD_2022_10K p4; #3 AMD_2022_10K p106; #4 AMD_2022_10K p43 ★; #5 AMD_2022_10K p60

### D. Gold page found → model answered wrong/partial (4)

**financebench_id_00080** (held-out) · gold PAYPAL_2022_10K p[61] · gold rank in top 10: 2

- **Question:** Does Paypal have positive working capital based on FY2022 data? If working capital is not a useful or relevant metric for this company, then please state that and explain why.
- **Reference:** Yes. Paypal has a positive working capital of $ 1.6Bn as of FY2022 end.
- **Model answer:** Yes. Based on FY2022 data, PayPal had current assets of $57,517 million and current liabilities of $45,101 million, resulting in positive working capital of $12,416 million.
- **Grade:** judge: incorrect (The candidate's working capital figure of $12,416 million differs materially from the reference's $1.6 billion, though both conclude positive working capital.)
- **Top 5 pages:** #1 PAYPAL_2022_10K p107; #2 PAYPAL_2022_10K p61 ★; #3 PAYPAL_2022_10K p76; #4 PAYPAL_2022_10K p14; #5 PAYPAL_2022_10K p65

**financebench_id_00521** (practice) · gold ULTABEAUTY_2023_10K p[57] · gold rank in top 10: 4

- **Question:** What are major acquisitions that Ulta Beauty has done in FY2023 and FY2022?
- **Reference:** Ulta Beauty did not make any acquisitions in FY2023 and FY2022.
- **Model answer:** The excerpts disclose no acquisitions, net of cash acquired, in fiscal 2022 (ended January 28, 2023) or fiscal 2021 (ended January 29, 2022); the only acquisition cash outflow shown is $1.220 million in fiscal 2020, with no target named.
- **Grade:** judge: partially_correct (It correctly states no acquisitions in FY2022, but it discusses FY2021 instead of confirming FY2023.)
- **Top 5 pages:** #1 ULTABEAUTY_2023_10K p59; #2 ULTABEAUTY_2023Q4_EARNINGS p1; #3 ULTABEAUTY_2023_10K p8; #4 ULTABEAUTY_2023_10K p57 ★; #5 ULTABEAUTY_2023_10K p5

**financebench_id_01107** (held-out) · gold CVSHEALTH_2022_10K p[173, 174] · gold rank in top 10: 3

- **Question:** Has CVS Health reported any materially important ongoing legal battles from 2022, 2021 and 2020?
- **Reference:** Yes, CVS Health has been involved in multiple ongoing legal battles. Some notable legal dispute areas for CVS are: (1) usual and customary pricing litigation: where it's claimed that CVSâs retail pharmacies overcharged for prescription drugs; (2) PBM litigation and investigations: where it's claimed that that rebate agreements between the drug manufacturers and PBMs caused inflated prices for certain drug products; and (3) controlled substances litigation: legal matters around opioids for which CVS has agreed to pay up to $4.3 billion to claimants in remediation and $625 million to attorneys and fees
- **Model answer:** Yes. The 2022 10-K describes materially important ongoing opioid-related litigation, including the consolidated multidistrict litigation In re National Prescription Opiate Litigation, state Attorneys General suits, and subpoenas/CIDs; it also notes a November 2021 jury liability finding with a $651 million judgment in August 2022 (under appeal, not accrued) and a $484 million Florida settlement recorded in 2022. The excerpts do not provide comparable detail for 2021 and 2020 beyond the 2021 jury finding and the multi-year context.
- **Grade:** judge: partially_correct (The candidate confirms ongoing legal battles and mentions opioid litigation, but omits the reference's key areas (usual and customary pricing and PBM litigation) and the $4.3 billion/$625 million figures, and does not fully cover 2021 and 2020.)
- **Top 5 pages:** #1 CVSHEALTH_2022_10K p114; #2 CVSHEALTH_2022_10K p164; #3 CVSHEALTH_2022_10K p174 ★; #4 CVSHEALTH_2022_10K p68; #5 CVSHEALTH_2022_10K p163

**financebench_id_01328** (held-out) · gold PEPSICO_2022_10K p[78] · gold rank in top 10: 1

- **Question:** What is the quantity of restructuring costs directly outlined in Pepsico's income statements for FY2022? If restructuring costs are not explicitly outlined then state 0.
- **Reference:** Pepsico's restructuring costs in FY2022 amounted to $411 million .
- **Model answer:** PepsiCo’s FY2022 income statement does not explicitly outline restructuring costs as a separate line item; the $411 million restructuring and impairment charge is disclosed in the notes/cash flow, so the requested income-statement amount is 0.
- **Grade:** judge: incorrect (The reference states restructuring costs were $411 million, while the candidate concludes the income-statement amount is 0, contradicting the expected figure.)
- **Top 5 pages:** #1 PEPSICO_2022_10K p78 ★; #2 PEPSICO_2021_10K p63; #3 PEPSICO_2022_10K p67; #4 PEPSICO_2023Q1_EARNINGS p6; #5 PEPSICO_2022_10K p64

## Expert-written questions (novel-generated): 25 failures

### A. Search missed → model said "not found" (15)

**financebench_id_00288** (held-out) · gold BESTBUY_2024Q2_10Q p[20] · gold rank in top 10: not found

- **Question:** Was there any drop in Cash & Cash equivalents between FY 2023 and Q2 of FY2024?
- **Reference:** Yes, there was a decline of ~42% between FY2023 and Q2 of FY 2024.
- **Model answer:** The excerpts do not provide a cash and cash equivalents balance for Q2 of FY2024, so a comparison to FY 2023 cannot be made. The Best Buy 10-Q only reports a $762 million decrease in cash, cash equivalents and restricted cash for the first six months of fiscal 2024, without an ending balance.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 BESTBUY_2024Q2_10Q p21; #2 BOEING_2022_10K p42; #3 BESTBUY_2023_10K p29; #4 WALMART_2018_10K p63; #5 BOEING_2018_10K p38

**financebench_id_00302** (held-out) · gold PFIZER_2021_10K p[59] · gold rank in top 10: not found

- **Question:** Did Pfizer grow its PPNE between FY20 and FY21?
- **Reference:** Yes, change in PPNE was positive year over year
- **Model answer:** The excerpts provided do not contain any data on Pfizer's PPNE (property, plant and equipment, net) for FY20 or FY21, so I cannot determine whether it grew.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 PFIZER_2021_10K p9; #2 PFIZER_2021_10K p136; #3 PFIZER_2021_10K p45; #4 PFIZER_2021_10K p6; #5 Pfizer_2023Q2_10Q p39

**financebench_id_00394** (held-out) · gold JPMORGAN_2022Q2_10Q p[21] · gold rank in top 10: not found

- **Question:** In 2022 Q2, which of JPM's business segments had the highest net income?
- **Reference:** Corporate & Investment Bank. Its net income was $3725 million.
- **Model answer:** The excerpts do not provide net income by business segment for 2022 Q2. Excerpt [3]'s segment results table is truncated after total net revenue, and excerpt [1] gives only ROE (CCB 24%, AWM 23%, CB 15%, CIB 14%), which cannot be used to determine net income rankings.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 JPMORGAN_2022Q2_10Q p7; #2 JPMORGAN_2022_10K p50; #3 JPMORGAN_2022Q2_10Q p177; #4 JPMORGAN_2022_10K p49; #5 JPMORGAN_2022Q2_10Q p8

**financebench_id_00603** (practice) · gold ULTABEAUTY_2023Q4_EARNINGS p[3] · gold rank in top 10: not found

- **Question:** What drove the increase in Ulta Beauty's merchandise inventories balance at end of FY2023?
- **Reference:** Increase in Merchandise inventories balance was driven by the opening of 47 new stores. The answer here assumes FY2023 refers to the 12 months ended on January 28, 2023 (although the company refers to this period as its fiscal 2022.
- **Model answer:** The excerpts do not contain an explanation of what drove the increase in merchandise inventories; they only show that merchandise inventories, net rose from $1,499,218 thousand at January 29, 2022 to $1,603,451 thousand at January 28, 2023.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 ULTABEAUTY_2023_10K p19; #2 ULTABEAUTY_2023_10K p42; #3 ULTABEAUTY_2023_10K p54; #4 ULTABEAUTY_2023_10K p59; #5 ULTABEAUTY_2023_10K p5

**financebench_id_00606** (held-out) · gold ULTABEAUTY_2023Q4_EARNINGS p[2] · gold rank in top 10: not found

- **Question:** Did Ulta Beauty's wages expense as a percent of net sales increase or decrease in FY2023?
- **Reference:** Wages expense as a percent of net sales increased in FY2023. The answer here assumes FY2023 refers to the 12 months ended on January 28, 2023 (although the company refers to this period as its fiscal 2022.
- **Model answer:** The excerpts do not separately disclose a wages expense line item; they only report total selling, general and administrative (SG&A) expenses, which decreased from 23.9% of net sales in FY2022 to 23.5% in FY2023. Wages expense as a percent of net sales cannot be determined from the provided excerpts.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 ULTABEAUTY_2023Q4_EARNINGS p1; #2 ULTABEAUTY_2023_10K p55; #3 ULTABEAUTY_2023Q4_EARNINGS p6; #4 ULTABEAUTY_2023_10K p66; #5 ULTABEAUTY_2023_10K p57

**financebench_id_00724** (held-out) · gold Pfizer_2023Q2_10Q p[38] · gold rank in top 10: not found

- **Question:** For Pfizer, which geographic region had the biggest drop in Q22023 year over year revenues (on a percentage basis)?
- **Reference:** Developed Rest of the World
- **Model answer:** The provided excerpts do not include Pfizer’s Q2 2023 revenues broken out by geographic region, so the region with the largest year-over-year percentage decline cannot be determined from them.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 PFIZER_2021_10K p109; #2 Pfizer_2023Q2_10Q p39; #3 PFIZER_2021_10K p39; #4 PFIZER_2021_10K p110; #5 Pfizer_2023Q2_10Q p49

**financebench_id_01865** (held-out) · gold 3M_2022_10K p[25] · gold rank in top 10: not found

- **Question:** If we exclude the impact of M&A, which segment has dragged down 3M's overall growth in 2022?
- **Reference:** The consumer segment shrunk by 0.9% organically.
- **Model answer:** The excerpts provided do not contain segment-level organic growth data for 2022, so it is not possible to identify which segment dragged down overall growth excluding M&A.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 3M_2022_10K p21; #2 3M_2022_10K p34; #3 3M_2023Q2_10Q p52; #4 3M_2022_10K p19; #5 3M_2022_10K p10

**financebench_id_01911** (held-out) · gold MGMRESORTS_2022Q4_EARNINGS p[14] · gold rank in top 10: not found

- **Question:** What was MGM's interest coverage ratio using FY2022 Adjusted EBIT as the numerator and annual Interest Expense as the denominator?
- **Reference:** As adjusted EBIT is negative, coverage ratio is zero
- **Model answer:** The excerpts do not provide FY2022 Adjusted EBIT (only Adjusted EBITDAR of $3,497,254 thousand), so the interest coverage ratio cannot be calculated from the provided information.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 MGMRESORTS_2023Q2_10Q p53; #2 MGMRESORTS_2022_10K p41; #3 MGMRESORTS_2022Q4_EARNINGS p2; #4 MGMRESORTS_2022_10K p74; #5 MGMRESORTS_2022_10K p100

**financebench_id_01912** (held-out) · gold MGMRESORTS_2022Q4_EARNINGS p[3, 4] · gold rank in top 10: not found

- **Question:** Which region had the worst topline performance for MGM during FY2022?
- **Reference:** MGM China experienced the worst topline performance amongst the other regions presented. Its revenue declined 44% in FY2022 whereas the other regions presented increased their revenues.
- **Model answer:** The provided excerpts do not include FY2022 segment-level revenue figures or comparisons, so I cannot determine which region had the worst topline performance.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 MGMRESORTS_2022_10K p65; #2 MGMRESORTS_2023Q2_10Q p9; #3 MGMRESORTS_2022_10K p99; #4 MGMRESORTS_2023Q2_10Q p24; #5 MGMRESORTS_2022Q4_EARNINGS p1

**financebench_id_01928** (held-out) · gold AMCOR_2023Q4_EARNINGS p[12] · gold rank in top 10: not found

- **Question:** What Was AMCOR's Adjusted Non GAAP EBITDA for FY 2023
- **Reference:** AMCOR's Adj. EBITDA was $2,018mn in FY 2023
- **Model answer:** The excerpts do not provide AMCOR's full-year FY2023 Adjusted EBITDA; they show Q4 FY2023 Adjusted EBITDA of $540 million and FY2023 Adjusted EBIT of $1,608 million, but not FY2023 Adjusted EBITDA.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 AMCOR_2023Q4_EARNINGS p1; #2 AMCOR_2023_10K p35; #3 AMCOR_2023Q4_EARNINGS p11; #4 AMCOR_2023Q4_EARNINGS p7; #5 AMCOR_2023Q4_EARNINGS p2

**financebench_id_01936** (held-out) · gold AMCOR_2023Q2_10Q p[15] · gold rank in top 10: not found

- **Question:** What is the nature & purpose of AMCOR's restructuring liability as oF Q2 of FY2023 close?
- **Reference:** 87% of the total restructuring liability is related Employee liabilities.
- **Model answer:** The excerpts provided do not contain information describing the nature and purpose of Amcor's restructuring liability as of the Q2 FY2023 close; the Q2 10-Q balance sheet excerpt shows only aggregated 'Other current liabilities' and 'Other non-current liabilities' without a restructuring liability breakdown or description.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 AMCOR_2023_10K p30; #2 AMCOR_2023Q4_EARNINGS p7; #3 AMCOR_2023Q2_10Q p34; #4 AMCOR_2023_10K p37; #5 AMCOR_2023Q2_10Q p7

**financebench_id_01964** (held-out) · gold AMERICANEXPRESS_2022_10K p[98] · gold rank in top 10: not found

- **Question:** What was the largest liability in American Express's Balance Sheet in 2022?
- **Reference:** Customer deposits
- **Model answer:** The excerpts provided do not include American Express's consolidated balance sheet for 2022, so the largest liability cannot be determined from them.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 AMERICANEXPRESS_2022_10K p152; #2 AMERICANEXPRESS_2022_10K p92; #3 AMERICANEXPRESS_2022_10K p99; #4 AMERICANEXPRESS_2022_10K p139; #5 AMERICANEXPRESS_2022_10K p65

**financebench_id_01981** (held-out) · gold AMERICANEXPRESS_2022_10K p[45] · gold rank in top 10: not found

- **Question:** Was American Express able to retain card members during 2022?
- **Reference:** Yes
- **Model answer:** The excerpts do not contain enough information to determine Card Member retention during 2022; they discuss retention efforts and report 76.7 million proprietary cards-in-force at December 31, 2022, but provide no retention or attrition rate.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 AMERICANEXPRESS_2022_10K p29; #2 AMERICANEXPRESS_2022_10K p188; #3 AMERICANEXPRESS_2022_10K p6; #4 AMERICANEXPRESS_2022_10K p5; #5 AMERICANEXPRESS_2022_10K p9

**financebench_id_02119** (held-out) · gold JPMORGAN_2021Q1_10Q p[6] · gold rank in top 10: not found

- **Question:** If JPM went bankrupted by the end by 2021 Q1 and liquidated all of its assets to pay its shareholders, how much could each shareholder get?
- **Reference:** They could receive $66.56 per share.
- **Model answer:** The excerpts do not provide JPMorgan’s total liabilities and common shares outstanding at March 31, 2021; Excerpt 1 gives total assets of $3,689,336 million but does not include the complete liabilities or equity/share-count data needed for a liquidation per-share calculation. Therefore, the amount each shareholder could get cannot be calculated from the provided excerpts.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 JPMORGAN_2021Q1_10Q p81; #2 JPMORGAN_2022_10K p267; #3 JPMORGAN_2022Q2_10Q p90; #4 JPMORGAN_2023Q2_10Q p98; #5 JPMORGAN_2021Q1_10Q p115

**financebench_id_02416** (held-out) · gold PFIZER_2021_10K p[70, 71] · gold rank in top 10: not found

- **Question:** What are three main companies acquired by Pfizer mentioned in this 10K report?
- **Reference:** Trillium, Array, and Therachon
- **Model answer:** The excerpts do not identify three main companies acquired by Pfizer; they only list defined terms such as Anacor, Arena, Array, and Biohaven, without stating which were acquired or identifying them as the three main acquisitions.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 PFIZER_2021_10K p3; #2 PFIZER_2021_10K p136; #3 PFIZER_2021_10K p134; #4 Pfizer_2023Q2_10Q p4; #5 PFIZER_2021_10K p6

### B. Search missed → model answered wrong/partial (7)

**financebench_id_00283** (held-out) · gold Pfizer_2023Q2_10Q p[41] · gold rank in top 10: 10

- **Question:** How much does Pfizer expect to pay to spin off Upjohn in the future in USD million?
- **Reference:** 77.78
- **Model answer:** Pfizer expects approximately $175 million in future Upjohn separation costs, representing the remaining ~25% of the approximately $700 million total expected cost after ~75% had been incurred through December 31, 2021.
- **Grade:** numeric: incorrect (predicted 175.0 vs reference 77.78)
- **Top 5 pages:** #1 PFIZER_2021_10K p71; #2 PFIZER_2021_10K p32; #3 PFIZER_2021_10K p110; #4 PFIZER_2021_10K p113; #5 PFIZER_2021_10K p42

**financebench_id_00299** (held-out) · gold JPMORGAN_2021Q1_10Q p[19] · gold rank in top 10: not found

- **Question:** Which of JPM's business segments had the lowest net revenue in 2021 Q1?
- **Reference:** Corporate. Its net revenue was -$473 million.
- **Model answer:** Commercial Banking had the lowest net revenue in 2021 Q1 at $2,393 million, compared with Consumer & Community Banking ($12,517 million), Corporate & Investment Bank ($14,605 million) and Asset & Wealth Management ($4,077 million).
- **Grade:** judge: incorrect (The reference identifies Corporate as the segment with the lowest net revenue (-$473 million), while the candidate names Commercial Banking at $2,393 million.)
- **Top 5 pages:** #1 JPMORGAN_2022Q2_10Q p177; #2 JPMORGAN_2021Q1_10Q p28; #3 JPMORGAN_2021Q1_10Q p160; #4 JPMORGAN_2022Q2_10Q p5; #5 JPMORGAN_2022Q2_10Q p37

**financebench_id_00585** (held-out) · gold BOEING_2022_10K p[55] · gold rank in top 10: 6

- **Question:** How does Boeing's effective tax rate in FY2022 compare to FY2021?
- **Reference:** Effective tax rate in FY2022 was 0.62%, compared to -14.76% in FY2021.
- **Model answer:** Boeing’s FY2022 effective income tax rate was (0.6)%, compared with 14.8% in FY2021, a decrease of 15.4 percentage points.
- **Grade:** judge: incorrect (The candidate reverses the FY2021 sign (14.8% instead of -14.76%), treats FY2022 as negative (0.6)% rather than 0.62%, and concludes a decrease instead of an increase.)
- **Top 5 pages:** #1 BOEING_2022_10K p27; #2 BOEING_2022_10K p57; #3 BOEING_2022_10K p43; #4 BOEING_2022_10K p24; #5 BOEING_2022_10K p5

**financebench_id_00601** (held-out) · gold ULTABEAUTY_2023Q4_EARNINGS p[2] · gold rank in top 10: 10

- **Question:** What drove the reduction in SG&A expense as a percent of net sales in FY2023?
- **Reference:** Lower marketing expenses and leverage of incentive compensation due to higher sales. The answer here assumes FY2023 refers to the 12 months ended on January 28, 2023 (although the company refers to this period as its fiscal 2022.
- **Model answer:** The reduction in SG&A expense as a percent of net sales in FY2023 was primarily driven by exchange rate movements, which decreased SG&A by $38 million (3%) compared to fiscal year 2022.
- **Grade:** judge: incorrect (The candidate identifies exchange rate movements, whereas the reference states the reduction was driven by lower marketing expenses and leverage of incentive compensation due to higher sales.)
- **Top 5 pages:** #1 3M_2023Q2_10Q p63; #2 BESTBUY_2024Q2_10Q p18; #3 COSTCO_2021_10K p22; #4 AMCOR_2023Q2_10Q p40; #5 AMCOR_2023_10K p33

**financebench_id_00757** (held-out) · gold AMD_2022_10K p[12] · gold rank in top 10: not found

- **Question:** Did AMD report customer concentration in FY22?
- **Reference:** Yes, one customer accounted for 16% of consolidated net revenue
- **Model answer:** Yes—AMD's FY22 10-K indicates customer concentration, stating that a small number of customers will continue to account for a substantial part of its revenue (though specific percentages are not given in these excerpts).
- **Grade:** judge: partially_correct (The candidate correctly says yes to customer concentration but omits the key fact that one customer accounted for 16% of consolidated net revenue.)
- **Top 5 pages:** #1 AMD_2022_10K p43; #2 AMD_2022_10K p4; #3 AMD_2022_10K p104; #4 AMD_2022_10K p5; #5 AMD_2022_10K p106

**financebench_id_01935** (held-out) · gold AMCOR_2022_8K_dated-2022-07-01 p[2] · gold rank in top 10: not found

- **Question:** What was the key agenda of the AMCOR's 8k filing dated 1st July 2022?
- **Reference:** Amcor Finance (USA), Inc. and Amcor Flexibles North America, Inc., entered into supplemental indentures relating to Guaranteed Senior Notes due 2026 and 2028. This involved the substitution of the Substitute Issuer (Amcor Flexibles North America) for the Former Issuer (Amcor Finance) and the assumption of covenants under the indentures. (In essence a novation agreement)
- **Model answer:** The 8-K dated July 1, 2022 related to the First and Second Supplemental Indentures dated June 30, 2022 among Amcor Finance (USA), Inc., Amcor Flexibles North America, Inc., and Deutsche Bank Trust Company Americas. The excerpts do not provide a more detailed agenda beyond those debt-related supplemental indentures.
- **Grade:** judge: partially_correct (The candidate identifies the supplemental indentures and parties but omits the key substance—the substitution of the issuer and assumption of covenants (novation) for the 2026 and 2028 notes.)
- **Top 5 pages:** #1 AMCOR_2023_10K p114; #2 AMCOR_2022_8K_dated-2022-07-01 p1; #3 AMCOR_2022_8K_dated-2022-07-01 p3; #4 AMCOR_2023Q4_EARNINGS p14; #5 AMCOR_2023Q4_EARNINGS p5

**financebench_id_02419** (held-out) · gold Pfizer_2023Q2_10Q p[41] · gold rank in top 10: not found

- **Question:** As of Q2'2023, is Pfizer spinning off any large business segments?
- **Reference:** Yes, it's spinning off Upjohn.
- **Model answer:** No. As of Q2 2023, Pfizer reports two operating segments (Biopharma and Business Innovation) with no disclosed spinoff of a large business segment; instead, the company announced an agreement to acquire Seagen.
- **Grade:** judge: incorrect (The reference states Pfizer is spinning off Upjohn, while the candidate answers no and identifies no spinoff, contradicting the required conclusion.)
- **Top 5 pages:** #1 Pfizer_2023Q2_10Q p38; #2 Pfizer_2023Q2_10Q p13; #3 Pfizer_2023Q2_10Q p10; #4 Pfizer_2023Q2_10Q p39; #5 Pfizer_2023Q2_10Q p4

### C. Gold page found → model still said "not found" (1)

**financebench_id_02024** (held-out) · gold VERIZON_2021_10K p[63, 94] · gold rank in top 10: 3

- **Question:** As of FY 2021, how much did Verizon expect to pay for its retirees in 2024?
- **Reference:** The estimated pension benefits were $1097 million, and the estimated health care and life insurance benefits were $862 million.
- **Model answer:** The provided excerpts do not disclose Verizon’s expected retiree payments for 2024 as of FY 2021; excerpt [1] discusses postretirement benefit obligations but does not give a 2024 payment amount.
- **Grade:** not_found: incorrect (the model said the excerpts lack the information)
- **Top 5 pages:** #1 VERIZON_2022_10K p38; #2 VERIZON_2021_10K p36; #3 VERIZON_2021_10K p94 ★; #4 VERIZON_2021_10K p92; #5 VERIZON_2022_10K p92

### D. Gold page found → model answered wrong/partial (2)

**financebench_id_00651** (practice) · gold JOHNSON_JOHNSON_2022Q4_EARNINGS p[1] · gold rank in top 10: 2

- **Question:** Is growth in JnJ's adjusted EPS expected to accelerate in FY2023?
- **Reference:** No, rate of growth in adjusted EPS is expected to decelerate slightly from 3.6% in FY2022 to 3.5% in FY2023.
- **Model answer:** Yes—on the initial FY2023 guidance, adjusted EPS growth was expected at 4.0% at the midpoint versus 3.6% actual growth in FY2022, a modest acceleration (though adjusted operational EPS growth was guided at 3.5%).
- **Grade:** judge: incorrect (The candidate concludes that adjusted EPS growth is expected to accelerate, whereas the reference answer says it is expected to decelerate slightly from 3.6% to 3.5%.)
- **Top 5 pages:** #1 JOHNSON_JOHNSON_2023Q2_EARNINGS p1; #2 JOHNSON_JOHNSON_2022Q4_EARNINGS p1 ★; #3 JOHNSON_JOHNSON_2022Q4_EARNINGS p5; #4 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p4; #5 JOHNSON_JOHNSON_2023Q2_EARNINGS p5

**financebench_id_00822** (practice) · gold FOOTLOCKER_2022_8K_dated-2022-05-20 p[2] · gold rank in top 10: 3

- **Question:** Were there any board member nominees who had substantially more votes against joining than the other nominees?
- **Reference:** Yes, his name is Richard A. Johnson
- **Model answer:** Yes—among the nominees shown, Dona D. Young received substantially more votes against (6,074,467) than Kimberly Underhill (4,906,500) and Tristan Walker (4,419,340), though the excerpt does not show all ten nominees.
- **Grade:** judge: incorrect (The candidate correctly says yes, but identifies Dona D. Young rather than the reference's Richard A. Johnson as the nominee with substantially more votes against.)
- **Top 5 pages:** #1 WALMART_2020_10K p92; #2 AMERICANWATERWORKS_2021_10K p148; #3 FOOTLOCKER_2022_8K_dated-2022-05-20 p2 ★; #4 MGMRESORTS_2020_10K p119; #5 AMCOR_2023_10K p121

---

## Deep dive: financebench_id_03620 (PepsiCo FY2022 EBITDA less capex)

**The answer needs 3 numbers from 2 pages of PepsiCo's FY2022 10-K:**
operating income **11,512** (income statement, PDF p62) + D&A **2,763** − capex **5,207** (cash flow statement, PDF p64) = **9,068** ✓.

**Trace through the pipeline:**

| Step | What happened | Problem? |
|---|---|---|
| 1. Filter | PepsiCo, report years 2021–2024 | ⚠️ The 2021 10-K is allowed (the one-year-before rule, added for outlook questions). Its statements look the same but show FY2021/2020/2019, not FY2022 |
| 2. Cleaning | Removed "Answer in USD millions." but **kept** "Respond to the question by assuming the perspective of an investment analyst who can only use the details shown within…" | ⚠️ The rule only knows "Give a response…". This wording is in 3 questions, all held-out, so the practice-built rules never saw it |
| 3. Meaning search (100 candidates) | Top hits: deferred-compensation plan pages ("Cashout Limit", "ARTICLE II – DEFINITIONS") from exhibits at the back of the reports. The question's "Define unadjusted EBITDA as…" and "perspective", "details" matched legal definition sections | ❌ Gold cash flow page only at **36**; gold income statement page **not among the 100 candidates at all** |
| 4. Reranker + merge | The reranker put the gold cash flow page at **#2**, but merged with meaning-search rank 36 it ended **#6**, just outside the top 5. #2 is the **2021** 10-K's cash flow statement (wrong year, near-identical) | ❌ Missed by one place |
| 5. Answer | The top 5 had no FY2022 statement → "The excerpts do not contain PepsiCo's FY2022 income statement or cash flow statement" | ✅ Correct behaviour: it didn't guess |

**Four separate causes, each fixable differently:**
1. **Cleaning gap** (rules match exact phrasings): an LLM rewrite (step 3a) would handle new phrasings.
2. **"Define … as" pulls in legal definition pages** from plan exhibits: rewriting into statement terms (step 3a) removes this wording from the search.
3. **Wrong-year twin statements:** prefer the report whose year matches the question (a boost for the FY2022 10-K over the 2021 10-K).
4. **Two statements needed** (income statement + cash flow): even at #6 the cash flow page alone gives only 2 of 3 numbers. → Sub-questions: search each statement separately.
