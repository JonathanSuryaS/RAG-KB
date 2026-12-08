# Results: current best setup (step 3a, version A)

Run `20261208-004322_rewrite_a_referenced` · config `configs/rewrite_a.yaml` · 150 questions · ★ marks the gold page.
Pipeline: filter → LLM rewrites the question → meaning search (100) → reranker merged → top 5 → LLM answer → grade.
Page numbers are 1-indexed, as in a PDF viewer.

## Summary

```
150 questions
 ├─ 96 correct ✅
 └─ 54 not correct ❌
     ├─ search did NOT find the right page (31)
     │    ├─ A: model said "not found"        25
     │    └─ B: model answered, but wrong      6
     └─ search DID find the right page (23)
          ├─ C: model still said "not found"   5
          └─ D: model answered, but wrong     18
```

| | Single-figure | Analyst-style | Expert-written | Total |
|---|---|---|---|---|
| ✅ Correct | 45 | 23 | 28 | **96** |
| A. Search missed → "not found" | 1 | 8 | 16 | **25** |
| B. Search missed → wrong | 0 | 3 | 3 | **6** |
| C. Page found → "not found" | 2 | 3 | 0 | **5** |
| D. Page found → wrong | 2 | 13 | 3 | **18** |

**Group D, by kind** (read one by one): Definition difference 7, Incomplete answer 6, Calculation / reading mistake 3, Judgement call 2.
About 10 of the 54 failures (definition differences, rounding, judgement calls) are arguably not real errors.

## Contents

- [Correct answers](#correct-answers-96)
- [Wrong answers](#wrong-answers-54)

## Correct answers (96)

### Single-figure (45)

#### financebench_id_02608 · Single-figure · held-out
- **Question:** In agreement with the information outlined in the income statement, what is the FY2015 - FY2017 3 year average net profit margin (as a %) for Best Buy? Answer in units of percents and round to one decimal place.
- **Search text (rewrite):** Best Buy FY2015 FY2016 FY2017 income statement revenue net earnings
- **Gold page:** BESTBUY_2017_10K p[56] · found at rank 1
- **Top 5 pages:** #1 BESTBUY_2017_10K p56 ★; #2 BESTBUY_2019_10K p27; #3 BESTBUY_2017_10K p91; #4 BESTBUY_2017_10K p57; #5 BESTBUY_2017_10K p27
- **Reference answer:** 2.8%
- **Model answer:** Using net earnings attributable to Best Buy Co., Inc. shareholders and revenue: FY2015 = 1,233/40,339 = 3.06%, FY2016 = 897/39,528 = 2.27%, FY2017 = 1,228/39,403 = 3.12%; the 3-year average net profit margin is 2.8%.
- **Grade:** numeric → **correct** (predicted 2.8 vs reference 2.8)

#### financebench_id_02981 · Single-figure · practice
- **Question:** Taking into account the information outlined in the income statement, what is the FY2019 - FY2021 3 year average unadjusted operating income % margin for Corning? Answer in units of percents and round to one decimal place.
- **Search text (rewrite):** Corning FY2019 FY2020 FY2021 income statement operating income net sales
- **Gold page:** CORNING_2021_10K p[65] · found at rank 2
- **Top 5 pages:** #1 CORNING_2020_10K p25; #2 CORNING_2021_10K p65 ★; #3 CORNING_2020_10K p70; #4 CORNING_2022_10K p58; #5 CORNING_2021_10K p26
- **Reference answer:** 10.3%
- **Model answer:** The FY2019-FY2021 average unadjusted operating income margin is 11.3% (2019: 1,306/11,503 = 11.4%; 2020: 509/11,303 = 4.5%; 2021: 2,112/14,082 = 15.0%; average = 10.3%).
- **Grade:** numeric → **correct** (predicted 10.3 vs reference 10.3)

#### financebench_id_02987 · Single-figure · held-out
- **Question:** What is the FY2019 fixed asset turnover ratio for Activision Blizzard? Fixed asset turnover ratio is defined as: FY2019 revenue / (average PP&E between FY2018 and FY2019). Round your answer to two decimal places. Base your judgments on the information provided primarily in the statement of income and the statement of financial position.
- **Search text (rewrite):** Activision Blizzard FY2019 net revenues, property and equipment net, consolidated statements of operations and balance sheets
- **Gold page:** ACTIVISIONBLIZZARD_2019_10K p[69, 70] · found at rank 1
- **Top 5 pages:** #1 ACTIVISIONBLIZZARD_2019_10K p70 ★; #2 ACTIVISIONBLIZZARD_2019_10K p103; #3 ACTIVISIONBLIZZARD_2019_10K p106; #4 ACTIVISIONBLIZZARD_2019_10K p107; #5 ACTIVISIONBLIZZARD_2019_10K p69 ★
- **Reference answer:** 24.26
- **Model answer:** FY2019 revenue was $6,489 million, and average net PP&E was ($253 million + $282 million) / 2 = $267.5 million, giving a fixed asset turnover ratio of 24.26.
- **Grade:** numeric → **correct** (predicted 24.26 vs reference 24.26)

#### financebench_id_03029 · Single-figure · practice
- **Question:** What is the FY2018 capital expenditure amount (in USD millions) for 3M? Give a response to the question by relying on the details shown in the cash flow statement.
- **Search text (rewrite):** 3M fiscal 2018 cash flow statement purchases of property, plant and equipment capital expenditures
- **Gold page:** 3M_2018_10K p[60] · found at rank 3
- **Top 5 pages:** #1 3M_2018_10K p39; #2 3M_2018_10K p47; #3 3M_2018_10K p60 ★; #4 3M_2018_10K p46; #5 3M_2018_10K p49
- **Reference answer:** $1577.00
- **Model answer:** For FY2018, 3M’s purchases of property, plant and equipment (capital expenditures) were $1,577 million, as shown in the consolidated statement of cash flows.
- **Grade:** numeric → **correct** (predicted 1577.0 vs reference 1577.0)

#### financebench_id_03031 · Single-figure · held-out
- **Question:** What is Lockheed Martin's FY2021 net working capital? Define net working capital as total current assets less total current liabilities. Answer in USD millions. Respond to the question by assuming the perspective of an investment analyst who can only use the details shown within the balance sheet.
- **Search text (rewrite):** Lockheed Martin FY2021 Balance Sheet Total current assets Total current liabilities
- **Gold page:** LOCKHEEDMARTIN_2021_10K p[68] · found at rank 3
- **Top 5 pages:** #1 LOCKHEEDMARTIN_2020_10K p69; #2 LOCKHEEDMARTIN_2022_10K p65; #3 LOCKHEEDMARTIN_2021_10K p68 ★; #4 LOCKHEEDMARTIN_2022_10K p66; #5 LOCKHEEDMARTIN_2021_10K p69
- **Reference answer:** $5818.00
- **Model answer:** Lockheed Martin's FY2021 net working capital was $19,815 million in total current assets less $13,997 million in total current liabilities, or $5,818 million.
- **Grade:** numeric → **correct** (predicted 5818.0 vs reference 5818.0)

#### financebench_id_03069 · Single-figure · held-out
- **Question:** Answer the following question as if you are an equity research analyst and have lost internet connection so you do not have access to financial metric providers. According to the details clearly outlined within the P&L statement and the statement of cash flows, what is the FY2015 depreciation and amortization (D&A from cash flow statement) % margin for AMD?
- **Search text (rewrite):** AMD FY2015 Consolidated Statements of Operations net revenue and Cash Flows depreciation and amortization
- **Gold page:** AMD_2015_10K p[56, 60] · found at rank 1
- **Top 5 pages:** #1 AMD_2015_10K p60 ★; #2 AMD_2015_10K p61; #3 AMD_2015_10K p34; #4 AMD_2015_10K p98; #5 AMD_2015_10K p4
- **Reference answer:** 4.2%
- **Model answer:** FY2015 depreciation and amortization was $167 million and net revenue was $3,991 million, giving a D&A margin of approximately 4.2%.
- **Grade:** numeric → **correct** (predicted 4.2 vs reference 4.2)

#### financebench_id_03282 · Single-figure · held-out
- **Question:** What is Netflix's year end FY2017 total current liabilities (in USD millions)? Base your judgments on the information provided primarily in the balance sheet.
- **Search text (rewrite):** Netflix FY2017 Balance Sheet Total current liabilities
- **Gold page:** NETFLIX_2017_10K p[45] · found at rank 1
- **Top 5 pages:** #1 NETFLIX_2017_10K p45 ★; #2 NETFLIX_2017_10K p30; #3 NETFLIX_2017_10K p44; #4 NETFLIX_2017_10K p50; #5 NETFLIX_2017_10K p41
- **Reference answer:** $5466.00
- **Model answer:** Netflix's total current liabilities at December 31, 2017 were $5,466,312 thousand, which equals $5,466.3 million.
- **Grade:** numeric → **correct** (predicted 5466.3 vs reference 5466.0)

#### financebench_id_03471 · Single-figure · held-out
- **Question:** By drawing conclusions from the information stated only in the statement of financial position, what is General Mills's FY2020 working capital ratio? Define working capital ratio as total current assets divided by total current liabilities. Round your answer to two decimal places.
- **Search text (rewrite):** General Mills FY2020 balance sheet Total current assets Total current liabilities
- **Gold page:** GENERALMILLS_2020_10K p[50] · found at rank 1
- **Top 5 pages:** #1 GENERALMILLS_2020_10K p50 ★; #2 GENERALMILLS_2019_10K p55; #3 GENERALMILLS_2022_10K p47; #4 GENERALMILLS_2022_10K p49; #5 GENERALMILLS_2020_10K p51
- **Reference answer:** 0.68
- **Model answer:** General Mills's FY2020 working capital ratio is 0.68 (total current assets of $5,121.3 million divided by total current liabilities of $7,491.5 million).
- **Grade:** numeric → **correct** (predicted 0.68 vs reference 0.68)

#### financebench_id_03473 · Single-figure · held-out
- **Question:** What is the FY2017 return on assets (ROA) for Coca Cola? ROA is defined as: FY2017 net income / (average total assets between FY2016 and FY2017). Round your answer to two decimal places. Give a response to the question by relying on the details shown in the balance sheet and the P&L statement.
- **Search text (rewrite):** Coca-Cola FY2017 Consolidated Statements of Income net income attributable to shareowners Consolidated Balance Sheets total assets
- **Gold page:** COCACOLA_2017_10K p[74, 76] · found at rank 1
- **Top 5 pages:** #1 COCACOLA_2017_10K p76 ★; #2 COCACOLA_2017_10K p75; #3 COCACOLA_2017_10K p78; #4 COCACOLA_2017_10K p49; #5 COCACOLA_2017_10K p74 ★
- **Reference answer:** 0.01
- **Model answer:** FY2017 ROA = 1,283 / ((87,896 + 87,270) / 2) = 1,283 / 87,583 = 0.0146, or 0.01 when rounded to two decimal places.
- **Grade:** numeric → **correct** (predicted 0.01 vs reference 0.01)

#### financebench_id_03531 · Single-figure · practice
- **Question:** According to the details clearly outlined within the balance sheet, how much total current assets did Nike have at the end of FY2019? Answer in USD millions.
- **Search text (rewrite):** Nike FY2019 balance sheet Total current assets
- **Gold page:** NIKE_2019_10K p[54] · found at rank 1
- **Top 5 pages:** #1 NIKE_2019_10K p54 ★; #2 NIKE_2018_10K p48; #3 NIKE_2018_10K p36; #4 NIKE_2019_10K p56; #5 NIKE_2021_10K p61
- **Reference answer:** $16525.00
- **Model answer:** Nike's total current assets at the end of FY2019 were $16,525 million.
- **Grade:** numeric → **correct** (predicted 16525.0 vs reference 16525.0)

#### financebench_id_03620 · Single-figure · held-out
- **Question:** What is the FY2022 unadjusted EBITDA less capex for PepsiCo? Define unadjusted EBITDA as unadjusted operating income + depreciation and amortization [from cash flow statement]. Answer in USD millions. Respond to the question by assuming the perspective of an investment analyst who can only use the details shown within the statement of cash flows and the income statement.
- **Search text (rewrite):** PepsiCo FY2022 income statement operating profit cash flow depreciation amortization purchases property plant equipment
- **Gold page:** PEPSICO_2022_10K p[62, 64] · found at rank 2
- **Top 5 pages:** #1 PEPSICO_2021_10K p63; #2 PEPSICO_2022_10K p64 ★; #3 PEPSICO_2023Q1_EARNINGS p6; #4 PEPSICO_2022_10K p62 ★; #5 PEPSICO_2023Q1_EARNINGS p4
- **Reference answer:** $9068.00
- **Model answer:** FY2022 unadjusted EBITDA is operating profit of $11,512 million plus D&A of $2,763 million, or $14,275 million. Less capital spending of $5,207 million gives $9,068 million.
- **Grade:** numeric → **correct** (predicted 9068.0 vs reference 9068.0)

#### financebench_id_03718 · Single-figure · held-out
- **Question:** What is Lockheed Martin's 2 year total revenue CAGR from FY2020 to FY2022 (in units of percents and round to one decimal place)? Provide a response to the question by primarily using the statement of income.
- **Search text (rewrite):** Lockheed Martin FY2020 FY2022 total net sales statement of income
- **Gold page:** LOCKHEEDMARTIN_2022_10K p[63] · found at rank 2
- **Top 5 pages:** #1 LOCKHEEDMARTIN_2021_10K p66; #2 LOCKHEEDMARTIN_2022_10K p63 ★; #3 LOCKHEEDMARTIN_2020_10K p67; #4 LOCKHEEDMARTIN_2022_10K p64; #5 LOCKHEEDMARTIN_2022_10K p66
- **Reference answer:** 0.4%
- **Model answer:** Lockheed Martin's total net sales were $65,398 million in FY2020 and $65,984 million in FY2022, giving a 2-year CAGR of ((65,984/65,398)^(1/2) - 1) = 0.4%.
- **Grade:** numeric → **correct** (predicted 0.4 vs reference 0.4)

#### financebench_id_03838 · Single-figure · held-out
- **Question:** What is the FY2019 - FY2020 total revenue growth rate for Block (formerly known as Square)? Answer in units of percents and round to one decimal place. Approach the question asked by assuming the standpoint of an investment banking analyst who only has access to the statement of income.
- **Search text (rewrite):** Block Square fiscal 2019 2020 total net revenue income statement
- **Gold page:** BLOCK_2020_10K p[86] · found at rank 1
- **Top 5 pages:** #1 BLOCK_2020_10K p86 ★; #2 BLOCK_2020_10K p62; #3 BLOCK_2020_10K p66; #4 BLOCK_2020_10K p87; #5 BLOCK_2020_10K p63
- **Reference answer:** 101.5%
- **Model answer:** Total net revenue grew from $4,713.5 million in FY2019 to $9,497.6 million in FY2020, a growth rate of 101.5%.
- **Grade:** numeric → **correct** (predicted 101.5 vs reference 101.5)

#### financebench_id_03849 · Single-figure · practice
- **Question:** What is the FY2018 - FY2020 3 year average of capex as a % of revenue for MGM Resorts? Answer in units of percents and round to one decimal place. Please utilize information provided primarily within the statement of cash flows and the statement of income.
- **Search text (rewrite):** MGM Resorts FY2018 FY2019 FY2020 capital expenditures revenues cash flows income statement
- **Gold page:** MGMRESORTS_2020_10K p[65, 67] · found at rank 1
- **Top 5 pages:** #1 MGMRESORTS_2020_10K p67 ★; #2 MGMRESORTS_2020_10K p65 ★; #3 MGMRESORTS_2018_10K p60; #4 MGMRESORTS_2020_10K p52; #5 MGMRESORTS_2022_10K p62
- **Reference answer:** 7.9%
- **Model answer:** Using capital expenditures, net of construction payable, of $1,486,843K, $739,006K, and $270,579K for 2018–2020 and revenues of $11,763,096K, $12,899,672K, and $5,162,082K, the three annual capex/revenue percentages average to approximately 7.9%.
- **Grade:** numeric → **correct** (predicted 7.9 vs reference 7.9)

#### financebench_id_03856 · Single-figure · held-out
- **Question:** What is the FY2017 operating cash flow ratio for Adobe? Operating cash flow ratio is defined as: cash from operations / total current liabilities. Round your answer to two decimal places. Please utilize information provided primarily within the balance sheet and the cash flow statement.
- **Search text (rewrite):** Adobe fiscal 2017 net cash provided by operating activities total current liabilities balance sheet cash flow statement
- **Gold page:** ADOBE_2017_10K p[57, 61] · found at rank 1
- **Top 5 pages:** #1 ADOBE_2017_10K p61 ★; #2 ADOBE_2016_10K p65; #3 ADOBE_2017_10K p57 ★; #4 ADOBE_2016_10K p61; #5 ADOBE_2017_10K p77
- **Reference answer:** 0.83
- **Model answer:** Adobe's FY2017 operating cash flow ratio is 2,912,853 / 3,527,457 = 0.83, rounded to two decimal places.
- **Grade:** numeric → **correct** (predicted 0.83 vs reference 0.83)

#### financebench_id_03882 · Single-figure · held-out
- **Question:** What is Amcor's year end FY2020 net AR (in USD millions)? Address the question by adopting the perspective of a financial analyst who can only use the details shown within the balance sheet.
- **Search text (rewrite):** Amcor FY2020 balance sheet net accounts receivable trade receivables
- **Gold page:** AMCOR_2020_10K p[50] · found at rank 1
- **Top 5 pages:** #1 AMCOR_2020_10K p50 ★; #2 AMCOR_2020_10K p51; #3 AMCOR_2020_10K p112; #4 AMCOR_2020_10K p44; #5 AMCOR_2020_10K p34
- **Reference answer:** $1616.00
- **Model answer:** Amcor's FY2020 year-end net trade receivables (net AR) were $1,615.9 million as of June 30, 2020.
- **Grade:** numeric → **correct** (predicted 1615.9 vs reference 1616.0)

#### financebench_id_04171 · Single-figure · held-out
- **Question:** Basing your judgments off of the balance sheet, what is the year end FY2018 amount of accounts payable for MGM Resorts? Answer in USD millions.
- **Search text (rewrite):** MGM Resorts FY2018 balance sheet accounts payable
- **Gold page:** MGMRESORTS_2018_10K p[57] · found at rank 1
- **Top 5 pages:** #1 MGMRESORTS_2018_10K p57 ★; #2 MGMRESORTS_2020_10K p67; #3 MGMRESORTS_2020_10K p64; #4 MGMRESORTS_2018_10K p60; #5 MGMRESORTS_2018_10K p86
- **Reference answer:** $303.00
- **Model answer:** Based on the December 31, 2018 consolidated balance sheet, accounts payable were $302,578 thousand, or approximately $302.6 million.
- **Grade:** numeric → **correct** (predicted 302.6 vs reference 303.0)

#### financebench_id_04209 · Single-figure · practice
- **Question:** Using only the information within the balance sheet, how much total assets did Costco have at the end of FY2021? Answer in USD millions.
- **Search text (rewrite):** Costco FY2021 Consolidated Balance Sheet Total assets
- **Gold page:** COSTCO_2021_10K p[38] · found at rank 1
- **Top 5 pages:** #1 COSTCO_2021_10K p38 ★; #2 COSTCO_2021_10K p39; #3 COSTCO_2021_10K p29; #4 COSTCO_2021_10K p47; #5 COSTCO_2021_10K p36
- **Reference answer:** $59268.00
- **Model answer:** Costco's total assets at the end of FY2021 (August 29, 2021) were $59,268 million.
- **Grade:** numeric → **correct** (predicted 59268.0 vs reference 59268.0)

#### financebench_id_04254 · Single-figure · held-out
- **Question:** Basing your judgments off of the cash flow statement and the income statement, what is American Water Works's FY2021 unadjusted operating income + depreciation and amortization from the cash flow statement (unadjusted EBITDA) in USD millions?
- **Search text (rewrite):** American Water Works FY2021 income statement operating income; cash flow statement depreciation and amortization
- **Gold page:** AMERICANWATERWORKS_2021_10K p[86, 88] · found at rank 1
- **Top 5 pages:** #1 AMERICANWATERWORKS_2021_10K p86 ★; #2 AMERICANWATERWORKS_2022_10K p83; #3 AMERICANWATERWORKS_2021_10K p88 ★; #4 AMERICANWATERWORKS_2020_10K p84; #5 AMERICANWATERWORKS_2022_10K p85
- **Reference answer:** $1832.00
- **Model answer:** FY2021 unadjusted operating income was $1,196 million and depreciation and amortization from the cash flow statement was $636 million, giving unadjusted EBITDA of $1,832 million.
- **Grade:** numeric → **correct** (predicted 1832.0 vs reference 1832.0)

#### financebench_id_04302 · Single-figure · held-out
- **Question:** We need to calculate a reasonable approximation (or exact number if possible) of a financial metric. Basing your judgment by information plainly provided in the statement of income, what is Nike's three year average of cost of goods sold as a % of revenue from FY2016 to FY2018? Answer in units of percents and round to one decimal place.
- **Search text (rewrite):** Nike FY2016 FY2017 FY2018 income statement revenues cost of goods sold
- **Gold page:** NIKE_2018_10K p[46] · found at rank 1
- **Top 5 pages:** #1 NIKE_2018_10K p46 ★; #2 NIKE_2018_10K p73; #3 NIKE_2018_10K p25; #4 NIKE_2019_10K p52; #5 NIKE_2018_10K p26
- **Reference answer:** 55.1%
- **Model answer:** Using the consolidated statements of income, the FY2016–FY2018 cost of sales percentages of revenue are approximately 53.8%, 55.4%, and 56.2%, giving a three-year average of 55.1%.
- **Grade:** numeric → **correct** (predicted 55.1 vs reference 55.1)

#### financebench_id_04412 · Single-figure · held-out
- **Question:** We need to calculate a reasonable approximation (or exact number if possible) of a financial metric. Basing your judgment by information plainly provided in the balance sheet and the P&L statement, what is Lockheed Martin's FY2020 asset turnover ratio? Asset turnover ratio is defined as: FY2020 revenue / (average total assets between FY2019 and FY2020). Round your answer to two decimal places.
- **Search text (rewrite):** Lockheed Martin FY2020 net sales total assets balance sheet income statement
- **Gold page:** LOCKHEEDMARTIN_2020_10K p[67, 69] · found at rank 2
- **Top 5 pages:** #1 LOCKHEEDMARTIN_2021_10K p68; #2 LOCKHEEDMARTIN_2020_10K p69 ★; #3 LOCKHEEDMARTIN_2022_10K p65; #4 LOCKHEEDMARTIN_2021_10K p66; #5 LOCKHEEDMARTIN_2022_10K p63
- **Reference answer:** 1.33
- **Model answer:** Using FY2020 total net sales of $65,398 million and average total assets of ($50,710 million + $47,528 million) / 2 = $49,119 million, the FY2020 asset turnover ratio is 1.33.
- **Grade:** numeric → **correct** (predicted 1.33 vs reference 1.33)

#### financebench_id_04417 · Single-figure · held-out
- **Question:** What is the year end FY2019 total amount of inventories for Best Buy? Answer in USD millions. Base your judgments on the information provided primarily in the balance sheet.
- **Search text (rewrite):** Best Buy FY2019 balance sheet total inventories
- **Gold page:** BESTBUY_2019_10K p[52] · found at rank 1
- **Top 5 pages:** #1 BESTBUY_2019_10K p52 ★; #2 BESTBUY_2019_10K p82; #3 BESTBUY_2019_10K p26; #4 BESTBUY_2019_10K p32; #5 BESTBUY_2019_10K p5
- **Reference answer:** $5409.00
- **Model answer:** Best Buy's merchandise inventories at the end of FY2019 (February 2, 2019) were $5,409 million.
- **Grade:** numeric → **correct** (predicted 5409.0 vs reference 5409.0)

#### financebench_id_04458 · Single-figure · held-out
- **Question:** We want to calculate a financial metric. Please help us compute it by basing your answers off of the statement of income and the statement of cash flows. Here's the question: what is the FY2015 unadjusted EBITDA % margin for Netflix? Calculate unadjusted EBITDA using unadjusted operating income and D&A (from cash flow statement).
- **Search text (rewrite):** Netflix FY2015 operating income, depreciation and amortization, statements of operations and cash flows
- **Gold page:** NETFLIX_2015_10K p[40, 42] · found at rank 2
- **Top 5 pages:** #1 NETFLIX_2017_10K p44; #2 NETFLIX_2015_10K p42 ★; #3 NETFLIX_2015_10K p19; #4 NETFLIX_2015_10K p39; #5 NETFLIX_2017_10K p21
- **Reference answer:** 5.4%
- **Model answer:** FY2015 unadjusted EBITDA = operating income $305,826K + D&A of property, equipment and intangibles $62,283K = $368,109K; divided by revenues of $6,779,511K gives an EBITDA margin of 5.4%.
- **Grade:** numeric → **correct** (predicted 5.4 vs reference 5.4)

#### financebench_id_04481 · Single-figure · held-out
- **Question:** What is the FY2022 unadjusted EBITDA % margin for PepsiCo? Calculate unadjusted EBITDA using unadjusted operating income and D&A (from cash flow statement). Give a response to the question by relying on the details shown in the statement of cash flows and the P&L statement.
- **Search text (rewrite):** PepsiCo FY2022 operating profit, depreciation and amortization, net revenue
- **Gold page:** PEPSICO_2022_10K p[62, 64] · found at rank 1
- **Top 5 pages:** #1 PEPSICO_2022_10K p62 ★; #2 PEPSICO_2023Q1_EARNINGS p6; #3 PEPSICO_2022_10K p64 ★; #4 PEPSICO_2021_10K p63; #5 PEPSICO_2023Q1_EARNINGS p4
- **Reference answer:** 16.5%
- **Model answer:** FY2022 unadjusted EBITDA is $14,275 million (operating profit of $11,512 million plus D&A of $2,763 million), which is 16.5% of net revenue of $86,392 million.
- **Grade:** numeric → **correct** (predicted 16.5 vs reference 16.5)

#### financebench_id_04660 · Single-figure · held-out
- **Question:** Considering the data in the balance sheet, what is Block's (formerly known as Square) FY2016 working capital ratio? Define working capital ratio as total current assets divided by total current liabilities. Round your answer to two decimal places.
- **Search text (rewrite):** Block Square FY2016 balance sheet total current assets total current liabilities
- **Gold page:** BLOCK_2016_10K p[68] · found at rank 1
- **Top 5 pages:** #1 BLOCK_2016_10K p68 ★; #2 BLOCK_2016_10K p92; #3 BLOCK_2016_10K p73; #4 BLOCK_2016_10K p91; #5 BLOCK_2016_10K p39
- **Reference answer:** 1.73
- **Model answer:** Block's FY2016 working capital ratio was 1,001,425 / 577,464 = 1.73.
- **Grade:** numeric → **correct** (predicted 1.73 vs reference 1.73)

#### financebench_id_04672 · Single-figure · held-out
- **Question:** Assume that you are a public equities analyst. Answer the following question by primarily using information that is shown in the balance sheet: what is the year end FY2018 net PPNE for 3M? Answer in USD billions.
- **Search text (rewrite):** 3M FY2018 Balance Sheet Property, plant and equipment, net
- **Gold page:** 3M_2018_10K p[58] · found at rank 1
- **Top 5 pages:** #1 3M_2018_10K p58 ★; #2 3M_2018_10K p39; #3 3M_2018_10K p44; #4 3M_2018_10K p49; #5 3M_2018_10K p127
- **Reference answer:** $8.70
- **Model answer:** At December 31, 2018, 3M’s net property, plant and equipment was $8,738 million, or $8.738 billion.
- **Grade:** numeric → **correct** (predicted 8.738 vs reference 8.7)

#### financebench_id_04700 · Single-figure · held-out
- **Question:** What is the FY2016 COGS for Microsoft? Please state answer in USD millions. Provide a response to the question by primarily using the statement of income.
- **Search text (rewrite):** Microsoft fiscal year 2016 income statement cost of revenue
- **Gold page:** MICROSOFT_2016_10K p[52] · found at rank 2
- **Top 5 pages:** #1 MICROSOFT_2016_10K p95; #2 MICROSOFT_2016_10K p52 ★; #3 MICROSOFT_2016_10K p76; #4 MICROSOFT_2016_10K p29; #5 MICROSOFT_2016_10K p94
- **Reference answer:** $32780.00
- **Model answer:** Microsoft's FY2016 cost of revenue (COGS) was $32,780 million.
- **Grade:** numeric → **correct** (predicted 32780.0 vs reference 32780.0)

#### financebench_id_04735 · Single-figure · practice
- **Question:** You are an investment banker and your only resource(s) to answer the following question is (are): the statement of financial position and the cash flow statement. Here's the question: what is the FY2015 operating cash flow ratio for Adobe? Operating cash flow ratio is defined as: cash from operations / total current liabilities. Round your answer to two decimal places.
- **Search text (rewrite):** Adobe FY2015 cash flow statement net cash provided by operating activities total current liabilities balance sheet
- **Gold page:** ADOBE_2015_10K p[59, 63] · found at rank 3
- **Top 5 pages:** #1 ADOBE_2016_10K p65; #2 ADOBE_2017_10K p61; #3 ADOBE_2015_10K p63 ★; #4 ADOBE_2016_10K p61; #5 ADOBE_2017_10K p57
- **Reference answer:** 0.66
- **Model answer:** Adobe's FY2015 operating cash flow ratio is 1,469,502 / 2,213,556 = 0.66, rounded to two decimal places.
- **Grade:** numeric → **correct** (predicted 0.66 vs reference 0.66)

#### financebench_id_04784 · Single-figure · held-out
- **Question:** Based on the information provided primarily in the statement of income, what is the FY2018 - FY2019 change in unadjusted operating income % margin for Walmart? Answer in units of percents and round to one decimal place.
- **Search text (rewrite):** Walmart fiscal 2018 2019 Consolidated Statements of Income operating income total revenues net sales
- **Gold page:** WALMART_2019_10K p[48] · found at rank 1
- **Top 5 pages:** #1 WALMART_2019_10K p48 ★; #2 WALMART_2020_10K p51; #3 WALMART_2018_10K p57; #4 WALMART_2020_10K p36; #5 WALMART_2019_10K p49
- **Reference answer:** 0.2%
- **Model answer:** The unadjusted operating income margin was 4.3% in FY2019 and 4.1% in FY2018, a change of 0.2 percentage points.
- **Grade:** numeric → **correct** (predicted 0.2 vs reference 0.2)

#### financebench_id_04854 · Single-figure · held-out
- **Question:** According to the information provided in the statement of cash flows, what is the FY2020 free cash flow (FCF) for General Mills? FCF here is defined as: (cash from operations - capex). Answer in USD millions.
- **Search text (rewrite):** General Mills FY2020 cash flow statement net cash provided by operating activities purchases of property plant and equipment
- **Gold page:** GENERALMILLS_2020_10K p[52] · found at rank 1
- **Top 5 pages:** #1 GENERALMILLS_2020_10K p52 ★; #2 GENERALMILLS_2022_10K p49; #3 GENERALMILLS_2019_10K p57; #4 GENERALMILLS_2022_10K p88; #5 GENERALMILLS_2020_10K p53
- **Reference answer:** $3215.00
- **Model answer:** FY2020 free cash flow was $3,215.4 million, calculated as net cash provided by operating activities of $3,676.2 million minus purchases of land, buildings, and equipment of $460.8 million.
- **Grade:** numeric → **correct** (predicted 3215.4 vs reference 3215.0)

#### financebench_id_04980 · Single-figure · held-out
- **Question:** What is the FY2021 capital expenditure amount (in USD billions) for PepsiCo? Respond to the question by assuming the perspective of an investment analyst who can only use the details shown within the statement of cash flows.
- **Search text (rewrite):** PepsiCo 2021 Consolidated Statement of Cash Flows Purchases of property, plant and equipment
- **Gold page:** PEPSICO_2021_10K p[63] · found at rank 1
- **Top 5 pages:** #1 PEPSICO_2021_10K p63 ★; #2 PEPSICO_2022_10K p64; #3 PEPSICO_2021_10K p64; #4 PEPSICO_2022_10K p65; #5 PEPSICO_2023Q1_EARNINGS p6
- **Reference answer:** $4.60
- **Model answer:** PepsiCo's FY2021 capital spending (capital expenditure) was $4,625 million, or approximately $4.6 billion.
- **Grade:** numeric → **correct** (predicted 4.625 vs reference 4.6)

#### financebench_id_05915 · Single-figure · held-out
- **Question:** What is the FY2018 fixed asset turnover ratio for CVS Health? Fixed asset turnover ratio is defined as: FY2018 revenue / (average PP&E between FY2017 and FY2018). Round your answer to two decimal places. Calculate what was asked by utilizing the line items clearly shown in the P&L statement and the balance sheet.
- **Search text (rewrite):** CVS Health fiscal 2018 total revenues; property, plant and equipment net 2017 2018 balance sheet
- **Gold page:** CVSHEALTH_2018_10K p[302, 304] · found at rank 1
- **Top 5 pages:** #1 CVSHEALTH_2018_10K p304 ★; #2 CVSHEALTH_2018_10K p302 ★; #3 CVSHEALTH_2018_10K p375; #4 CVSHEALTH_2018_10K p374; #5 CVSHEALTH_2018_10K p376
- **Reference answer:** 17.98
- **Model answer:** FY2018 revenue was $194,579 million and average net PP&E was ($11,349 + $10,292)/2 = $10,820.5 million, giving a fixed asset turnover ratio of 17.98.
- **Grade:** numeric → **correct** (predicted 17.98 vs reference 17.98)

#### financebench_id_06247 · Single-figure · held-out
- **Question:** What is FY2018 days payable outstanding (DPO) for Walmart? DPO is defined as: 365 * (average accounts payable between FY2017 and FY2018) / (FY2018 COGS + change in inventory between FY2017 and FY2018). Round your answer to two decimal places. Please base your judgments on the information provided primarily in the statement of financial position and the P&L statement.
- **Search text (rewrite):** Walmart fiscal 2018 balance sheet accounts payable inventories and income statement cost of sales
- **Gold page:** WALMART_2018_10K p[57, 59] · found at rank 5
- **Top 5 pages:** #1 WALMART_2019_10K p54; #2 WALMART_2019_10K p48; #3 WALMART_2020_10K p51; #4 WALMART_2019_10K p50; #5 WALMART_2018_10K p59 ★
- **Reference answer:** 42.69
- **Model answer:** FY2018 DPO is 42.69 days, calculated as 365 × average accounts payable of $43,762.5 million divided by FY2018 COGS plus the inventory increase of $374,133 million.
- **Grade:** numeric → **correct** (predicted 42.69 vs reference 42.69)

#### financebench_id_06272 · Single-figure · held-out
- **Question:** What is Coca Cola's FY2022 dividend payout ratio (using total cash dividends paid and net income attributable to shareholders)? Round answer to two decimal places. Answer the question asked by assuming you only have access to information clearly displayed in the cash flow statement and the income statement.
- **Search text (rewrite):** Coca-Cola FY2022 cash flow statement dividends paid income statement net income attributable to shareowners
- **Gold page:** COCACOLA_2022_10K p[63, 66] · found at rank 2
- **Top 5 pages:** #1 COCACOLA_2022_10K p67; #2 COCACOLA_2022_10K p63 ★; #3 COCACOLA_2021_10K p62; #4 COCACOLA_2021_10K p66; #5 COCACOLA_2022_10K p64
- **Reference answer:** 0.8
- **Model answer:** Using FY2022 dividends of $7,617 million and net income attributable to shareowners of $9,542 million, the dividend payout ratio is 7,617 / 9,542 = 0.80 (about 79.8%).
- **Grade:** numeric → **correct** (predicted 0.8 vs reference 0.8)

#### financebench_id_06655 · Single-figure · held-out
- **Question:** What is Amazon's FY2017 days payable outstanding (DPO)? DPO is defined as: 365 * (average accounts payable between FY2016 and FY2017) / (FY2017 COGS + change in inventory between FY2016 and FY2017). Round your answer to two decimal places. Address the question by using the line items and information shown within the balance sheet and the P&L statement.
- **Search text (rewrite):** Amazon FY2017 Balance Sheet accounts payable inventories Income Statement cost of sales
- **Gold page:** AMAZON_2017_10K p[38, 40] · found at rank 1
- **Top 5 pages:** #1 AMAZON_2017_10K p40 ★; #2 AMAZON_2017_10K p43; #3 AMAZON_2019_10K p38; #4 AMAZON_2019_10K p46; #5 AMAZON_2017_10K p38 ★
- **Reference answer:** 93.86
- **Model answer:** DPO = 365 × ((25,309 + 34,616)/2) / (111,934 + (16,047 − 11,461)) = 365 × 29,962.5 / 116,520 ≈ 93.85 days.
- **Grade:** numeric → **correct** (predicted 93.85 vs reference 93.86)

#### financebench_id_06741 · Single-figure · held-out
- **Question:** What is the FY2018 - FY2020 3 year average unadjusted EBITDA % margin for Walmart? Define unadjusted EBITDA as unadjusted operating income + depreciation and amortization from the cash flow statement. Answer in units of percents and round to one decimal place. Calculate what was asked by utilizing the line items clearly shown in the P&L statement and the cash flow statement.
- **Search text (rewrite):** Walmart FY2018-FY2020 income statement operating income cash flow depreciation amortization total revenues
- **Gold page:** WALMART_2020_10K p[51, 56] · found at rank 1
- **Top 5 pages:** #1 WALMART_2020_10K p56 ★; #2 WALMART_2019_10K p52; #3 WALMART_2018_10K p62; #4 WALMART_2020_10K p51 ★; #5 WALMART_2019_10K p48
- **Reference answer:** 6.2%
- **Model answer:** FY2018: (20,437 + 10,529) / 500,343 = 6.2%; FY2019: (21,957 + 10,678) / 514,405 = 6.3%; FY2020: (20,568 + 10,987) / 523,964 = 6.0%. The 3-year average is 6.2%.
- **Grade:** numeric → **correct** (predicted 6.2 vs reference 6.2)

#### financebench_id_07507 · Single-figure · held-out
- **Question:** What is Adobe's year-over-year change in unadjusted operating income from FY2015 to FY2016 (in units of percents and round to one decimal place)? Give a solution to the question by using the income statement.
- **Search text (rewrite):** Adobe FY2015 FY2016 income statement operating income year-over-year change
- **Gold page:** ADOBE_2016_10K p[62] · found at rank 3
- **Top 5 pages:** #1 ADOBE_2016_10K p101; #2 ADOBE_2017_10K p58; #3 ADOBE_2016_10K p62 ★; #4 ADOBE_2016_10K p52; #5 ADOBE_2016_10K p82
- **Reference answer:** 65.4%
- **Model answer:** Adobe's operating income was $903.095 million in FY2015 and $1,493.602 million in FY2016, a year-over-year increase of 65.4%.
- **Grade:** numeric → **correct** (predicted 65.4 vs reference 65.4)

#### financebench_id_07661 · Single-figure · held-out
- **Question:** Using the cash flow statement, answer the following question to the best of your abilities: how much did Block (formerly known as Square) generate in cash flow from operating activities in FY2020? Answer in USD millions.
- **Search text (rewrite):** Block Square FY2020 cash flow statement net cash provided by operating activities
- **Gold page:** BLOCK_2020_10K p[90] · found at rank 1
- **Top 5 pages:** #1 BLOCK_2020_10K p90 ★; #2 BLOCK_2020_10K p74; #3 BLOCK_2020_10K p73; #4 BLOCK_2020_10K p75; #5 BLOCK_2020_10K p80
- **Reference answer:** $382.00
- **Model answer:** Block generated $381.6 million in cash flow from operating activities in FY2020.
- **Grade:** numeric → **correct** (predicted 381.6 vs reference 382.0)

#### financebench_id_07966 · Single-figure · practice
- **Question:** What is the FY2017 - FY2019 3 year average of capex as a % of revenue for Activision Blizzard? Answer in units of percents and round to one decimal place. Calculate (or extract) the answer from the statement of income and the cash flow statement.
- **Search text (rewrite):** Activision Blizzard FY2017 FY2018 FY2019 net revenues purchases of property plant and equipment cash flow statement
- **Gold page:** ACTIVISIONBLIZZARD_2019_10K p[70, 73] · found at rank 1
- **Top 5 pages:** #1 ACTIVISIONBLIZZARD_2019_10K p70 ★; #2 ACTIVISIONBLIZZARD_2019_10K p106; #3 ACTIVISIONBLIZZARD_2019_10K p52; #4 ACTIVISIONBLIZZARD_2019_10K p103; #5 ACTIVISIONBLIZZARD_2019_10K p73 ★
- **Reference answer:** 1.9%
- **Model answer:** Capex as a % of revenue was 1.8% in 2019 (116/6,489), 1.7% in 2018 (131/7,500), and 2.2% in 2017 (155/7,017), giving a 3-year average of 1.9%.
- **Grade:** numeric → **correct** (predicted 1.9 vs reference 1.9)

#### financebench_id_08135 · Single-figure · practice
- **Question:** What is Amazon's year-over-year change in revenue from FY2016 to FY2017 (in units of percents and round to one decimal place)? Calculate what was asked by utilizing the line items clearly shown in the statement of income.
- **Search text (rewrite):** Amazon FY2016 FY2017 consolidated statements of operations net sales total net sales
- **Gold page:** AMAZON_2017_10K p[38] · found at rank 1
- **Top 5 pages:** #1 AMAZON_2017_10K p38 ★; #2 AMAZON_2017_10K p25; #3 AMAZON_2019_10K p38; #4 AMAZON_2017_10K p69; #5 AMAZON_2019_10K p24
- **Reference answer:** 30.8%
- **Model answer:** Amazon's total net sales rose from $135,987 million in FY2016 to $177,866 million in FY2017, a year-over-year increase of 30.8%.
- **Grade:** numeric → **correct** (predicted 30.8 vs reference 30.8)

#### financebench_id_08286 · Single-figure · held-out
- **Question:** By drawing conclusions from the information stated only in the income statement, what is Amazon's FY2019 net income attributable to shareholders (in USD millions)?
- **Search text (rewrite):** Amazon FY2019 income statement net income attributable to Amazon.com, Inc.
- **Gold page:** AMAZON_2019_10K p[38] · found at rank 1
- **Top 5 pages:** #1 AMAZON_2019_10K p38 ★; #2 AMAZON_2019_10K p39; #3 AMAZON_2019_10K p35; #4 AMAZON_2019_10K p37; #5 AMAZON_2019_10K p41
- **Reference answer:** $11588.00
- **Model answer:** Amazon's FY2019 net income was $11,588 million, as reported in the consolidated statement of operations.
- **Grade:** numeric → **correct** (predicted 11588.0 vs reference 11588.0)

#### financebench_id_09724 · Single-figure · held-out
- **Question:** What is Coca Cola's FY2021 COGS % margin? Calculate what was asked by utilizing the line items clearly shown in the income statement.
- **Search text (rewrite):** Coca-Cola FY2021 income statement cost of goods sold net operating revenues
- **Gold page:** COCACOLA_2021_10K p[62] · found at rank 1
- **Top 5 pages:** #1 COCACOLA_2021_10K p62 ★; #2 COCACOLA_2022_10K p63; #3 COCACOLA_2022_10K p69; #4 COCACOLA_2021_10K p68; #5 COCACOLA_2021_10K p65
- **Reference answer:** 39.7%
- **Model answer:** FY2021 COGS % margin was 15,357 / 38,655 = 39.7%.
- **Grade:** numeric → **correct** (predicted 39.7 vs reference 39.7)

#### financebench_id_10136 · Single-figure · held-out
- **Question:** We want to calculate a financial metric. Please help us compute it by basing your answers off of the cash flow statement and the income statement. Here's the question: what is the FY2022 retention ratio (using total cash dividends paid and net income attributable to shareholders) for General Mills? Round answer to two decimal places.
- **Search text (rewrite):** General Mills FY2022 cash flow statement dividends paid income statement net earnings attributable to General Mills
- **Gold page:** GENERALMILLS_2022_10K p[45, 49] · found at rank 1
- **Top 5 pages:** #1 GENERALMILLS_2022_10K p49 ★; #2 GENERALMILLS_2022_10K p45 ★; #3 GENERALMILLS_2022_10K p46; #4 GENERALMILLS_2022_10K p48; #5 GENERALMILLS_2022_10K p88
- **Reference answer:** 0.54
- **Model answer:** The FY2022 retention ratio is (2,707.3 - 1,244.5) / 2,707.3 = 0.54.
- **Grade:** numeric → **correct** (predicted 0.54 vs reference 0.54)

#### financebench_id_10285 · Single-figure · held-out
- **Question:** We need to calculate a financial metric by using information only provided within the balance sheet. Please answer the following question: what is Boeing's year end FY2018 net property, plant, and equipment (in USD millions)?
- **Search text (rewrite):** Boeing FY2018 balance sheet net property, plant and equipment
- **Gold page:** BOEING_2018_10K p[52] · found at rank 1
- **Top 5 pages:** #1 BOEING_2018_10K p52 ★; #2 BOEING_2018_10K p53; #3 BOEING_2018_10K p85; #4 BOEING_2018_10K p110; #5 BOEING_2018_10K p64
- **Reference answer:** $12645.00
- **Model answer:** Boeing's year-end FY2018 net property, plant, and equipment was $12,645 million.
- **Grade:** numeric → **correct** (predicted 12645.0 vs reference 12645.0)

#### financebench_id_10499 · Single-figure · held-out
- **Question:** What is Kraft Heinz's FY2019 inventory turnover ratio? Inventory turnover ratio is defined as: (FY2019 COGS) / (average inventory between FY2018 and FY2019). Round your answer to two decimal places. Please base your judgments on the information provided primarily in the balance sheet and the P&L statement.
- **Search text (rewrite):** Kraft Heinz FY2019 Cost of products sold; Inventories balance sheet FY2018 FY2019
- **Gold page:** KRAFTHEINZ_2019_10K p[50, 52] · found at rank 1
- **Top 5 pages:** #1 KRAFTHEINZ_2019_10K p50 ★; #2 KRAFTHEINZ_2019_10K p52 ★; #3 KRAFTHEINZ_2019_10K p111; #4 KRAFTHEINZ_2019_10K p112; #5 KRAFTHEINZ_2019_10K p115
- **Reference answer:** 6.25
- **Model answer:** Inventory turnover = FY2019 COGS ($16,830M) / average inventory (($2,721M + $2,667M)/2 = $2,694M) = 6.25.
- **Grade:** numeric → **correct** (predicted 6.25 vs reference 6.25)

### Analyst-style (23)

#### financebench_id_00070 · Analyst-style · held-out
- **Question:** Does American Water Works have positive working capital based on FY2022 data? If working capital is not a useful or relevant metric for this company, then please state that and explain why.
- **Search text (rewrite):** American Water Works FY2022 Consolidated Balance Sheets Total current assets Total current liabilities liquidity
- **Gold page:** AMERICANWATERWORKS_2022_10K p[81, 82] · found at rank 1
- **Top 5 pages:** #1 AMERICANWATERWORKS_2022_10K p82 ★; #2 AMERICANWATERWORKS_2022_10K p81 ★; #3 AMERICANWATERWORKS_2021_10K p84; #4 AMERICANWATERWORKS_2021_10K p85; #5 AMERICANWATERWORKS_2022_10K p86
- **Reference answer:** No, American Water Works had negative working capital of -$1561M in FY 2022.
- **Model answer:** Based on FY2022 data, American Water Works did not have positive working capital: total current assets of $1,250 million minus total current liabilities of $2,811 million equals -$1,561 million.
- **Grade:** judge → **correct** (The candidate correctly concludes American Water Works had negative working capital of -$1,561 million in FY2022, matching the reference.)

#### financebench_id_00206 · Analyst-style · held-out
- **Question:** Are JPM's gross margins historically consistent (not fluctuating more than roughly 2% each year)? If gross margins are not a relevant metric for a company like this, then please state that and explain why.
- **Search text (rewrite):** JPMorgan Chase 10-K consolidated statements of income net revenue interest expense noninterest expense
- **Gold page:** JPMORGAN_2022_10K p[3] · found at rank not in top 10
- **Top 5 pages:** #1 JPMORGAN_2021Q1_10Q p112; #2 JPMORGAN_2021Q1_10Q p33; #3 JPMORGAN_2022Q2_10Q p88; #4 JPMORGAN_2021Q1_10Q p79; #5 JPMORGAN_2022_10K p75
- **Reference answer:** Since JPM is a financial institution, gross margin is not a relevant metric.
- **Model answer:** Gross margin is not a relevant metric for JPMorgan Chase, a bank holding company. Its income statement reports total net revenue (net interest income plus noninterest revenue) and noninterest expense rather than cost of goods sold, so a gross margin cannot be computed from the excerpts; the filings show revenue and expense components but no gross profit line.
- **Grade:** judge → **correct** (The candidate correctly states that gross margin is not a relevant metric for JPM because it is a financial institution without cost of goods sold or a gross profit line.)

#### financebench_id_00215 · Analyst-style · practice
- **Question:** Is Verizon a capital intensive business based on FY 2022 data?
- **Search text (rewrite):** Verizon FY 2022 capital expenditures purchases of property plant and equipment depreciation and amortization total revenues
- **Gold page:** VERIZON_2022_10K p[23, 56] · found at rank 10
- **Top 5 pages:** #1 VERIZON_2022_10K p25; #2 VERIZON_2021_10K p36; #3 VERIZON_2022_10K p34; #4 VERIZON_2022_10K p19; #5 VERIZON_2022_10K p54
- **Reference answer:** Yes. Verizon's capital intensity ratio was approximately 2.774729. This means that it took approximately $2.77 of assets to generate $1 of revenue and thus, Verizon can be considered capital intensive.
- **Model answer:** Yes. Verizon's FY 2022 capital intensity is evident from its approximately $308 billion gross investment in property, plant and equipment (77.2% network equipment) and $17.1 billion of depreciation and amortization expense on $136.8 billion of total operating revenues, consistent with a capital-intensive business.
- **Grade:** judge → **correct** (The candidate correctly concludes Verizon is capital intensive based on FY 2022 data, citing large PP&E and depreciation relative to revenue, consistent with the reference's conclusion.)

#### financebench_id_00222 · Analyst-style · held-out
- **Question:** Does AMD have a reasonably healthy liquidity profile based on its quick ratio for FY22? If the quick ratio is not relevant to measure liquidity, please state that and explain why.
- **Search text (rewrite):** AMD 2022 Consolidated Balance Sheets cash and cash equivalents short-term investments accounts receivable total current liabilities liquidity
- **Gold page:** AMD_2022_10K p[56] · found at rank 1
- **Top 5 pages:** #1 AMD_2022_10K p56 ★; #2 AMD_2022_10K p4; #3 AMD_2022_10K p78; #4 AMD_2022_10K p63; #5 AMD_2022_10K p60
- **Reference answer:** Yes. The quick ratio is 1.57, calculated as (cash and cash equivalents+Short term investments+Accounts receivable, net+receivables from related parties)/ (current liabilities).
- **Model answer:** AMD’s FY22 quick ratio was approximately 1.57x, calculated as (total current assets of $15,019M − inventories of $3,771M − prepaid expenses and other current assets of $1,265M) / total current liabilities of $6,369M. This indicates a reasonably healthy liquidity profile, as quick assets exceed current liabilities.
- **Grade:** judge → **correct** (The candidate correctly calculates the quick ratio as approximately 1.57 and concludes AMD has a reasonably healthy liquidity profile, matching the reference.)

#### financebench_id_00438 · Analyst-style · held-out
- **Question:** Does Adobe have an improving operating margin profile as of FY2022? If operating margin is not a useful metric for a company like this, then state that and explain why.
- **Search text (rewrite):** Adobe fiscal 2022 Consolidated Statements of Income revenue operating income operating expenses
- **Gold page:** ADOBE_2022_10K p[54] · found at rank 1
- **Top 5 pages:** #1 ADOBE_2022_10K p54 ★; #2 ADOBE_2022_10K p57; #3 ADOBE_2022_10K p67; #4 ADOBE_2022_10K p53; #5 ADOBE_2022_10K p89
- **Reference answer:** No the operating margins of Adobe have recently declined from 36.8% in FY 2021 to 34.6% in FY2022. A drop by 2.2% in a year.
- **Model answer:** Yes. Adobe's operating margin improved in FY2022: operating income of $6,098 million on total revenue of $17,606 million gives a margin of about 34.6%, up from 36.8%? No — 5,802/15,785 = 36.8% in FY2021, so the margin actually declined from 36.8% to 34.6%. Therefore operating margin did not improve in FY2022; it fell year over year (though it remained well above FY2020's 32.9%).
- **Grade:** judge → **correct** (The candidate ultimately concludes Adobe's operating margin declined from 36.8% in FY2021 to 34.6% in FY2022, matching the reference.)

#### financebench_id_00552 · Analyst-style · held-out
- **Question:** Has Microsoft increased its debt on balance sheet between FY2023 and the FY2022 period?
- **Search text (rewrite):** Microsoft FY2023 FY2022 Balance Sheet short-term debt long-term debt current portion long-term debt
- **Gold page:** MICROSOFT_2023_10K p[60] · found at rank 2
- **Top 5 pages:** #1 MICROSOFT_2023_10K p82; #2 MICROSOFT_2023_10K p60 ★; #3 MICROSOFT_2023_10K p81; #4 MICROSOFT_2023_10K p63; #5 MICROSOFT_2023_10K p96
- **Reference answer:** No. Microsoft decreased its debt by $2.5bn in FY 2023 vs FY 2022.
- **Model answer:** No. Microsoft's total debt decreased from $49,781 million in FY2022 to $47,237 million in FY2023, so it did not increase its debt on the balance sheet.
- **Grade:** judge → **correct** (The candidate correctly concludes that Microsoft's debt decreased between FY2022 and FY2023, consistent with the reference answer.)

#### financebench_id_00684 · Analyst-style · held-out
- **Question:** Does AMCOR have an improving gross margin profile as of FY2023? If gross margin is not a useful metric for a company like this, then state that and explain why.
- **Search text (rewrite):** Amcor FY2023 income statement net sales cost of products sold gross profit MD&A
- **Gold page:** AMCOR_2023_10K p[50] · found at rank 3
- **Top 5 pages:** #1 AMCOR_2023Q2_10Q p5; #2 AMCOR_2023Q4_EARNINGS p3; #3 AMCOR_2023_10K p50 ★; #4 AMCOR_2023_10K p32; #5 AMCOR_2023Q4_EARNINGS p1
- **Reference answer:** No. For AMCOR there has been a slight decline in gross margins by 0.8%.
- **Model answer:** No—Amcor’s FY2023 gross margin was 18.5% ($2,725 million gross profit / $14,694 million net sales), down from 19.4% in FY2022 ($2,820 million / $14,544 million), so it was not improving. Gross margin is also less useful for Amcor because raw-material cost pass-throughs distort both net sales and cost of sales.
- **Grade:** judge → **correct** (The candidate correctly concludes that Amcor’s FY2023 gross margin did not improve and identifies a slight decline, consistent with the reference.)

#### financebench_id_00685 · Analyst-style · held-out
- **Question:** Are Best Buy's gross margins historically consistent (not fluctuating more than roughly 2% each year)? If gross margins are not a relevant metric for a company like this, then please state that and explain why.
- **Search text (rewrite):** Best Buy historical gross margin income statement revenue cost of goods sold gross profit
- **Gold page:** BESTBUY_2023_10K p[40] · found at rank not in top 10
- **Top 5 pages:** #1 BESTBUY_2017_10K p56; #2 BESTBUY_2019_10K p27; #3 BESTBUY_2017_10K p91; #4 BESTBUY_2024Q2_10Q p18; #5 BESTBUY_2017_10K p81
- **Reference answer:** Yes, the margins have been consistent, there has been a minor decline of 1.1% in gross margins between FY2022 and FY2023.
- **Model answer:** Yes, Best Buy's gross margins are historically consistent. Gross profit as a percentage of revenue was 23.96% in fiscal 2017, 23.25% in fiscal 2016, and 22.43% in fiscal 2015, a range of only about 1.5 percentage points, well within the roughly 2% threshold.
- **Grade:** judge → **correct** (The candidate reaches the same conclusion that Best Buy's gross margins are historically consistent and supports it with margin figures within the roughly 2% threshold.)

#### financebench_id_00720 · Analyst-style · held-out
- **Question:** What drove gross margin change as of the FY2022 for American Express? If gross margin is not a useful metric for a company like this, then please state that and explain why.
- **Search text (rewrite):** American Express FY2022 MD&A Results of Operations total revenues net of interest expense expenses
- **Gold page:** AMERICANEXPRESS_2022_10K p[96] · found at rank not in top 10
- **Top 5 pages:** #1 AMERICANEXPRESS_2022_10K p63; #2 AMERICANEXPRESS_2022_10K p47; #3 AMERICANEXPRESS_2022_10K p145; #4 AMERICANEXPRESS_2022_10K p154; #5 AMERICANEXPRESS_2022_10K p45
- **Reference answer:** Performance is not measured through gross margin
- **Model answer:** Gross margin is not a useful metric for American Express here because the excerpts report total revenues net of interest expense, provisions for credit losses, and operating expenses, not gross profit or cost of goods sold. For FY2022, total revenues net of interest expense rose 25% to $52,862 million, driven by growth across discount revenue, net card fees, service fees and other revenue, and net interest income, so the relevant drivers are revenue mix, credit provisions, and expenses rather than a gross margin.
- **Grade:** judge → **correct** (The candidate correctly states that gross margin is not a useful metric for American Express and explains that the company reports revenues net of interest expense, credit provisions, and operating expenses rather than gross profit or cost of goods sold.)

#### financebench_id_00746 · Analyst-style · practice
- **Question:** Which debt securities are registered to trade on a national securities exchange under Ulta Beauty's name as of FY2023?
- **Search text (rewrite):** Ulta Beauty FY2023 10-K cover page securities registered Section 12(b) debt securities trading symbol exchange
- **Gold page:** ULTABEAUTY_2023_10K p[1] · found at rank 1
- **Top 5 pages:** #1 ULTABEAUTY_2023_10K p1 ★; #2 ULTABEAUTY_2023_10K p80; #3 ULTABEAUTY_2023_10K p81; #4 ULTABEAUTY_2023_10K p103; #5 ULTABEAUTY_2023_10K p105
- **Reference answer:** There are none
- **Model answer:** None — the only security registered pursuant to Section 12(b) is Ulta Beauty's common stock, par value $0.01 per share (trading symbol ULTA), on The NASDAQ Global Select Market; no debt securities are listed.
- **Grade:** judge → **correct** (The candidate correctly states that no debt securities are registered, matching the reference answer.)

#### financebench_id_00956 · Analyst-style · held-out
- **Question:** Are JnJ's FY2022 financials that of a high growth company?
- **Search text (rewrite):** Johnson & Johnson FY2022 net sales growth income statement Management's Discussion and Analysis segment sales
- **Gold page:** JOHNSON_JOHNSON_2022_10K p[28] · found at rank not in top 10
- **Top 5 pages:** #1 JOHNSON_JOHNSON_2022Q4_EARNINGS p1; #2 JOHNSON_JOHNSON_2023Q2_EARNINGS p11; #3 JOHNSON_JOHNSON_2022Q4_EARNINGS p10; #4 JOHNSON_JOHNSON_2022Q4_EARNINGS p6; #5 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p13
- **Reference answer:** No, JnJ's FY2022 financials are not of a high growth company as sales grew by 1.3% in FY2022.
- **Model answer:** No. J&J's FY2022 reported sales grew only 1.3% year over year ($94,943M vs $93,775M) while net earnings fell 14.1% and diluted EPS fell 13.8%, which is not characteristic of a high-growth company.
- **Grade:** judge → **correct** (The candidate correctly concludes JnJ is not a high-growth company, citing the 1.3% sales growth matching the reference.)

#### financebench_id_00995 · Analyst-style · held-out
- **Question:** What are the major products and services that AMD sells as of FY22?
- **Search text (rewrite):** AMD fiscal 2022 Business section products and services
- **Gold page:** AMD_2022_10K p[4] · found at rank 9
- **Top 5 pages:** #1 AMD_2022_10K p106; #2 AMD_2022_10K p60; #3 AMD_2022_10K p43; #4 AMD_2022_10K p102; #5 AMD_2022_10K p104
- **Reference answer:** AMD sells server microprocessors (CPUs) and graphics processing units (GPUs), data processing units (DPUs), Field Programmable Gate Arrays (FPGAs), and Adaptive System-on-Chip (SoC) products for data centers; CPUs, accelerated processing units (APUs) that integrate CPUs and GPUs, and chipsets for desktop and notebook personal computers; discrete GPUs, and semi-custom SoC products and development services; and embedded CPUs, GPUs, APUs, FPGAs, and Adaptive SoC products.
- **Model answer:** According to Note 1 of the FY2022 10-K, AMD's products include x86 microprocessors (CPUs) and graphics processing units (GPUs), as standalone devices or incorporated into accelerated processing units (APUs), chipsets, data center and professional GPUs, embedded processors, semi-custom System-on-Chip (SoC) products, microprocessor and SoC development services and technology, data processing units (DPUs), Field Programmable Gate Arrays (FPGAs), and Adaptive SoC products; the Company may also sell or license portions of its intellectual property (IP) portfolio.
- **Grade:** judge → **correct** (The candidate answer covers AMD's major FY22 product and service categories, including CPUs, GPUs, APUs, chipsets, data center/professional GPUs, embedded processors, semi-custom SoCs, development services, DPUs, FPGAs, and Adaptive SoCs.)

#### financebench_id_01091 · Analyst-style · held-out
- **Question:** Has Boeing reported any materially important ongoing legal battles from FY2022?
- **Search text (rewrite):** Boeing FY2022 Legal Proceedings material litigation contingencies Risk Factors
- **Gold page:** BOEING_2022_10K p[113] · found at rank not in top 10
- **Top 5 pages:** #1 BOEING_2022_10K p16; #2 BOEING_2022_10K p8; #3 BOEING_2022_10K p10; #4 BOEING_2022_10K p2; #5 BOEING_2022_10K p19
- **Reference answer:** Yes. Multiple lawsuits have been filed against Boeing resulting from a 2018 Lion Air crash and a 2019 Ethiopian Airlines crash.
- **Model answer:** Yes. Boeing’s FY2022 10-K states that it is involved in a number of litigation matters and that adverse outcomes could have a material impact, and it specifically references legal proceedings arising from the Lion Air Flight 610 and Ethiopian Airlines Flight 302 accidents in Note 21.
- **Grade:** judge → **correct** (The candidate correctly answers yes and identifies the ongoing litigation related to the Lion Air and Ethiopian Airlines crashes, matching the reference.)

#### financebench_id_01148 · Analyst-style · held-out
- **Question:** What industry does AMCOR primarily operate in?
- **Search text (rewrite):** AMCOR Business section industry products segments
- **Gold page:** AMCOR_2023_10K p[5] · found at rank 2
- **Top 5 pages:** #1 AMCOR_2023_10K p55; #2 AMCOR_2023_10K p5 ★; #3 AMCOR_2020_10K p6; #4 AMCOR_2023_10K p30; #5 AMCOR_2023Q4_EARNINGS p6
- **Reference answer:** Amcor is a global leader in packaging production for various use cases.
- **Model answer:** Amcor primarily operates in the packaging industry, as a global leader in developing and producing responsible packaging for food, beverage, pharmaceutical, medical, home and personal-care, and other consumer goods end markets.
- **Grade:** judge → **correct** (The candidate correctly identifies Amcor as operating in the packaging industry as a global leader in packaging production.)

#### financebench_id_01163 · Analyst-style · held-out
- **Question:** Among operations, investing, and financing activities, which brought in the most (or lost the least) cash flow for Nike in FY2023?
- **Search text (rewrite):** Nike fiscal 2023 cash flow statement operating investing financing activities net cash provided used
- **Gold page:** NIKE_2023_10K p[62] · found at rank 2
- **Top 5 pages:** #1 NIKE_2023_10K p48; #2 NIKE_2023_10K p62 ★; #3 NIKE_2023_10K p49; #4 NIKE_2023_10K p50; #5 NIKE_2023_10K p37
- **Reference answer:** Among the three, cash flow from operations was the highest for Nike in FY2023.
- **Model answer:** Operations brought in the most cash flow in FY2023, with cash provided by operations of $5,841 million, compared to an inflow of $564 million from investing and an outflow of $7,447 million from financing.
- **Grade:** judge → **correct** (The candidate correctly concludes that operating activities brought in the most cash flow for Nike in FY2023, matching the reference.)

#### financebench_id_01198 · Analyst-style · held-out
- **Question:** What drove revenue change as of the FY22 for AMD?
- **Search text (rewrite):** AMD fiscal 2022 Management's Discussion and Analysis revenue change segment net revenue
- **Gold page:** AMD_2022_10K p[43] · found at rank 1
- **Top 5 pages:** #1 AMD_2022_10K p43 ★; #2 AMD_2022_10K p68; #3 AMD_2022_10K p48; #4 AMD_2022_10K p67; #5 AMD_2022_10K p106
- **Reference answer:** In 2022, AMD reported Higher sales of their EPYC server processors, higher semi-custom product sales, and the inclusion of Xilinx embedded product sales
- **Model answer:** For FY22, AMD's total net revenue rose to $23.6 billion from $16.4 billion in 2021, driven by Data Center revenue increasing 64% (to $6.0 billion) on higher EPYC server processor sales, Gaming and Embedded revenue growth (including the Xilinx acquisition), partially offset by a 10% decline in Client revenue due to lower PC unit shipments.
- **Grade:** judge → **correct** (The candidate identifies the same FY22 AMD revenue drivers—higher EPYC server sales, Gaming/semi-custom growth, and Xilinx embedded inclusion—while adding consistent context about Client weakness.)

#### financebench_id_01226 · Analyst-style · held-out
- **Question:** What drove operating margin change as of FY2022 for 3M? If operating margin is not a useful metric for a company like this, then please state that and explain why.
- **Search text (rewrite):** 3M fiscal 2022 Management's Discussion and Analysis operating income margin net sales cost of sales SG&A
- **Gold page:** 3M_2022_10K p[27] · found at rank 1
- **Top 5 pages:** #1 3M_2022_10K p27 ★; #2 3M_2022_10K p48; #3 3M_2023Q2_10Q p62; #4 3M_2023Q2_10Q p63; #5 3M_2022_10K p19
- **Reference answer:** Operating Margin for 3M in FY2022 has decreased by 1.7% primarily due to: -Decrease in gross Margin -mostly one-off charges including Combat Arms Earplugs litigation, impairment related to exiting PFAS manufacturing, costs related to exiting Russia and divestiture-related restructuring charges
- **Model answer:** Operating income margin fell 1.7 percentage points to 19.1% in FY2022 from 20.8%, driven mainly by higher cost of sales (+3.0 pts) and SG&A (+6.1 pts) as percentages of sales—reflecting PFAS/Combat Arms litigation special items, raw material and logistics inflation, manufacturing productivity headwinds, PFAS/Russia exit costs and growth investments—partly offset by an 8.0-pt gain on business divestitures and slightly lower R&D. Operating margin is still a useful metric for 3M, but FY2022 was distorted by these special items, so adjusted margins are more comparable.
- **Grade:** judge → **correct** (The candidate correctly states FY2022 operating margin fell 1.7 points and identifies the key drivers as lower gross margin and one-off charges including Combat Arms, PFAS exit, and Russia exit costs, consistent with the reference.)

#### financebench_id_01244 · Analyst-style · held-out
- **Question:** Has CVS Health paid dividends to common shareholders in Q2 of FY2022?
- **Search text (rewrite):** CVS Health Q2 2022 cash flow statement dividends paid common shareholders
- **Gold page:** CVSHEALTH_2022_10K p[68] · found at rank 1
- **Top 5 pages:** #1 CVSHEALTH_2022_10K p68 ★; #2 CVSHEALTH_2022_10K p92; #3 CVSHEALTH_2022_10K p168; #4 CVSHEALTH_2022_10K p110; #5 CVSHEALTH_2022_10K p167
- **Reference answer:** Yes, CVS paid a $ 0.55 dividend per share every quarter in FY2022
- **Model answer:** Yes. The excerpts state that CVS Health has paid cash dividends every quarter since becoming a public company, and the quarterly cash dividend was $0.55 per share during 2022, which includes Q2 FY2022.
- **Grade:** judge → **correct** (The candidate correctly states that CVS Health paid dividends in Q2 FY2022, including the $0.55 per-share quarterly dividend.)

#### financebench_id_01254 · Analyst-style · held-out
- **Question:** Has MGM Resorts paid dividends to common shareholders in FY2022?
- **Search text (rewrite):** MGM Resorts fiscal 2022 dividends paid common shareholders cash flow statement
- **Gold page:** MGMRESORTS_2022_10K p[32] · found at rank 7
- **Top 5 pages:** #1 MGMRESORTS_2022_10K p64; #2 MGMRESORTS_2023Q2_10Q p8; #3 MGMRESORTS_2023Q2_10Q p6; #4 MGMRESORTS_2022Q4_EARNINGS p1; #5 MGMRESORTS_2022_10K p62
- **Reference answer:** Yes. MGM maintained 0.01$ per share annual dividend through out FY 2022.
- **Model answer:** Yes. MGM Resorts declared and paid dividends to common shareholders in FY2022, as shown by the $0.0025 per share dividend declared and paid during the quarter ended June 30, 2022.
- **Grade:** judge → **correct** (The candidate correctly states MGM paid dividends in FY2022, and the $0.0025 quarterly figure is consistent with the $0.01 annual dividend in the reference.)

#### financebench_id_01275 · Analyst-style · held-out
- **Question:** Among operations, investing, and financing activities, which brought in the most (or lost the least) cash flow for Best Buy in FY2023?
- **Search text (rewrite):** Best Buy FY2023 cash flow statement net cash provided by operating, investing, financing activities
- **Gold page:** BESTBUY_2023_10K p[42] · found at rank 1
- **Top 5 pages:** #1 BESTBUY_2023_10K p42 ★; #2 BESTBUY_2023_10K p44; #3 BESTBUY_2024Q2_10Q p21; #4 BESTBUY_2024Q2_10Q p2; #5 BESTBUY_2024Q2_10Q p6
- **Reference answer:** Best Buy generated the most cash flow from operating activities in FY 2023 ($1.8 bn)
- **Model answer:** Operating activities brought in the most cash flow in FY2023, with total cash provided by operating activities of $1,824 million, compared to cash used in investing activities of $962 million and cash used in financing activities of $1,806 million.
- **Grade:** judge → **correct** (The candidate correctly identifies operating activities as generating the most cash flow in FY2023, with about $1.8 billion, matching the reference.)

#### financebench_id_01319 · Analyst-style · held-out
- **Question:** What is the quantity of restructuring costs directly outlined in AES Corporation's income statements for FY2022? If restructuring costs are not explicitly outlined then state 0.
- **Search text (rewrite):** AES Corporation FY2022 income statement restructuring costs
- **Gold page:** AES_2022_10K p[132] · found at rank 3
- **Top 5 pages:** #1 AES_2022_10K p94; #2 AES_2022_10K p99; #3 AES_2022_10K p132 ★; #4 AES_2022_10K p130; #5 AES_2022_10K p202
- **Reference answer:** 0
- **Model answer:** Restructuring costs are not explicitly outlined in AES Corporation's FY2022 income statement, so the quantity is 0.
- **Grade:** numeric → **correct** (predicted 0.0 vs reference 0.0)

#### financebench_id_01346 · Analyst-style · held-out
- **Question:** How much has the effective tax rate of Corning changed between FY2021 and FY2022?
- **Search text (rewrite):** Corning FY2021 FY2022 effective tax rate income before income taxes provision for income taxes
- **Gold page:** CORNING_2022_10K p[24] · found at rank 4
- **Top 5 pages:** #1 CORNING_2021_10K p29; #2 CORNING_2022_10K p26; #3 CORNING_2022_10K p77; #4 CORNING_2022_10K p24 ★; #5 CORNING_2021_10K p86
- **Reference answer:** The effective tax rate of Corning has changed from 20% in FY2021 to 23% in FY 2022.
- **Model answer:** The effective tax rate increased from 20.5% in FY2021 to 22.9% in FY2022, a change of 2.4 percentage points.
- **Grade:** judge → **correct** (The candidate reports the same direction and essentially the same rates (20.5% vs 20%, 22.9% vs 23%), which are within rounding.)

#### financebench_id_01351 · Analyst-style · held-out
- **Question:** How much has the effective tax rate of American Express changed between FY2021 and FY2022?
- **Search text (rewrite):** American Express FY2021 FY2022 income tax expense income before income taxes effective tax rate
- **Gold page:** AMERICANEXPRESS_2022_10K p[44] · found at rank not in top 10
- **Top 5 pages:** #1 AMERICANEXPRESS_2022_10K p49; #2 AMERICANEXPRESS_2022_10K p146; #3 AMERICANEXPRESS_2022_10K p92; #4 AMERICANEXPRESS_2022_10K p188; #5 AMERICANEXPRESS_2022_10K p148
- **Reference answer:** The effective tax rate for American Express has changed/dropped from 24.6% in FY 2021 to 21.6% in FY 2022.
- **Model answer:** The effective tax rate decreased from 24.6% in FY2021 to 21.6% in FY2022, a change of -3.0 percentage points.
- **Grade:** judge → **correct** (The candidate correctly states the effective tax rate dropped from 24.6% in FY2021 to 21.6% in FY2022, matching the reference.)

### Expert-written (28)

#### financebench_id_00302 · Expert-written · held-out
- **Question:** Did Pfizer grow its PPNE between FY20 and FY21?
- **Search text (rewrite):** Pfizer FY2020 FY2021 balance sheet property, plant and equipment, net
- **Gold page:** PFIZER_2021_10K p[59] · found at rank 1
- **Top 5 pages:** #1 PFIZER_2021_10K p59 ★; #2 PFIZER_2021_10K p61; #3 Pfizer_2023Q2_10Q p10; #4 Pfizer_2023Q2_10Q p12; #5 PFIZER_2021_10K p72
- **Reference answer:** Yes, change in PPNE was positive year over year
- **Model answer:** Yes. Pfizer’s property, plant and equipment increased from $13,745 million in FY20 to $14,882 million in FY21, a rise of $1,137 million.
- **Grade:** judge → **correct** (The candidate correctly concludes that Pfizer's PPNE grew between FY20 and FY21 and supports this with a positive increase.)

#### financebench_id_00382 · Expert-written · held-out
- **Question:** Which region had the Highest EBITDAR Contribution for MGM during FY2022?
- **Search text (rewrite):** MGM Resorts FY2022 segment EBITDAR contribution by region domestic international
- **Gold page:** MGMRESORTS_2022Q4_EARNINGS p[13] · found at rank 10
- **Top 5 pages:** #1 MGMRESORTS_2022_10K p41; #2 MGMRESORTS_2022Q4_EARNINGS p1; #3 MGMRESORTS_2022_10K p99; #4 MGMRESORTS_2022Q4_EARNINGS p14; #5 MGMRESORTS_2022_10K p65
- **Reference answer:** Las Vegas resorts contributed ~90% of company level EBITDAR during FY2022.
- **Model answer:** Las Vegas Strip Resorts had the highest EBITDAR contribution in FY2022, with Adjusted EBITDAR of $3,142,308 thousand.
- **Grade:** judge → **correct** (The candidate identifies Las Vegas Strip Resorts as the highest EBITDAR contributor in FY2022, matching the reference conclusion that Las Vegas resorts contributed about 90% of company-level EBITDAR.)

#### financebench_id_00407 · Expert-written · held-out
- **Question:** Which type of debt received the largest investment among the short term investments for MGM in H1 FY2023?
- **Search text (rewrite):** MGM Resorts H1 FY2023 short-term investments debt securities available-for-sale fair value
- **Gold page:** MGMRESORTS_2023Q2_10Q p[11] · found at rank 1
- **Top 5 pages:** #1 MGMRESORTS_2023Q2_10Q p11 ★; #2 MGMRESORTS_2023Q2_10Q p23; #3 MGMRESORTS_2022Q4_EARNINGS p12; #4 MGMRESORTS_2022_10K p69; #5 MGMRESORTS_2022_10K p205
- **Reference answer:** the biggest short term investment is in corporate bonds (almost 82% of the total investment)
- **Model answer:** Corporate bonds were the largest short-term debt investment at June 30, 2023, totaling $416,420 thousand ($416.42 million).
- **Grade:** judge → **correct** (The candidate identifies corporate bonds as the largest short-term investment for MGM at June 30, 2023, matching the reference conclusion.)

#### financebench_id_00460 · Expert-written · held-out
- **Question:** Was there any change in the number of Best Buy stores between Q2 of FY2024 and FY2023?
- **Search text (rewrite):** Best Buy FY2024 Q2 number of stores store count change versus FY2023
- **Gold page:** BESTBUY_2024Q2_10Q p[17] · found at rank 2
- **Top 5 pages:** #1 BESTBUY_2024Q2_10Q p19; #2 BESTBUY_2024Q2_10Q p17 ★; #3 BESTBUY_2023_10K p26; #4 BESTBUY_2024Q2_10Q p18; #5 BESTBUY_2023_10K p19
- **Reference answer:** Yes, there is decline in number stores by 1.32% from 982 stores in Q2 FY 2023 to 969 by the end of Q2 FY2024.
- **Model answer:** Yes. Total domestic stores fell from 982 at the end of Q2 FY2023 to 969 at the end of Q2 FY2024 (a decrease of 13), while international stores were unchanged at 160, so total stores declined from 1,142 to 1,129.
- **Grade:** judge → **correct** (The candidate correctly states a decline from 982 to 969 domestic stores, matching the reference's 1.32% decrease, and adds consistent international/total figures.)

#### financebench_id_00464 · Expert-written · held-out
- **Question:** Is Boeing's business subject to cyclicality?
- **Search text (rewrite):** Boeing cyclicality Risk Factors Business economic conditions demand commercial aircraft
- **Gold page:** BOEING_2022_10K p[8] · found at rank 4
- **Top 5 pages:** #1 BOEING_2018_10K p7; #2 BOEING_2018_10K p8; #3 BOEING_2022_10K p10; #4 BOEING_2022_10K p8 ★; #5 BOEING_2022_10K p22
- **Reference answer:** Yes, Boeing's business is subject to cyclicality due to its exposure to the airline industry which is a cyclical industry.
- **Model answer:** Yes. Boeing states that the airline industry has historically been cyclical and very competitive, and that market conditions significantly impact demand for its commercial aircraft and related services.
- **Grade:** judge → **correct** (The candidate confirms Boeing's business is cyclical, citing the cyclical airline industry and its impact on demand, matching the reference conclusion.)

#### financebench_id_00494 · Expert-written · held-out
- **Question:** What production rate changes is Boeing forecasting for FY2023?
- **Search text (rewrite):** Boeing FY2023 Outlook production rates 737 787 aircraft programs
- **Gold page:** BOEING_2022_10K p[9] · found at rank 1
- **Top 5 pages:** #1 BOEING_2022_10K p9 ★; #2 BOEING_2022_10K p80; #3 BOEING_2022_10K p33; #4 BOEING_2022_10K p81; #5 BOEING_2022_10K p31
- **Reference answer:** Boeing forecasts an increase in the production rates for the 737, 777X and 787 aircrafts in 2023.
- **Model answer:** Boeing forecasts gradual 787 production increases to 5 per month in 2023, expects 777X production to resume in 2023, and plans further gradual 737 production-rate increases based on market demand and supply-chain capacity.
- **Grade:** judge → **correct** (The candidate matches the reference by forecasting production rate increases for the 737, 777X, and 787 in 2023.)

#### financebench_id_00563 · Expert-written · practice
- **Question:** From FY21 to FY22, excluding Embedded, in which AMD reporting segment did sales proportionally increase the most?
- **Search text (rewrite):** AMD fiscal 2022 segment net revenue Computing and Graphics Enterprise Embedded Semi-Custom
- **Gold page:** AMD_2022_10K p[48] · found at rank 7
- **Top 5 pages:** #1 AMD_2022_10K p60; #2 AMD_2022_10K p43; #3 AMD_2022_10K p106; #4 AMD_2022_10K p4; #5 AMD_2022_10K p49
- **Reference answer:** Data Center
- **Model answer:** Data Center segment sales proportionally increased the most, rising 64% from FY21 to FY22 (Gaming rose 21% and Client declined 10%).
- **Grade:** judge → **correct** (The candidate correctly identifies Data Center as the segment with the largest proportional increase, consistent with the reference answer.)

#### financebench_id_00585 · Expert-written · held-out
- **Question:** How does Boeing's effective tax rate in FY2022 compare to FY2021?
- **Search text (rewrite):** Boeing FY2022 FY2021 effective tax rate income tax expense income before income taxes
- **Gold page:** BOEING_2022_10K p[55] · found at rank 2
- **Top 5 pages:** #1 BOEING_2022_10K p27; #2 BOEING_2022_10K p55 ★; #3 BOEING_2022_10K p62; #4 BOEING_2022_10K p43; #5 BOEING_2022_10K p79
- **Reference answer:** Effective tax rate in FY2022 was 0.62%, compared to -14.76% in FY2021.
- **Model answer:** Boeing's effective tax rate was negative in both years: about 0.6% expense in FY2022 (tax expense of $31M on a pre-tax loss of $5,022M) versus a 14.8% benefit in FY2021 (tax benefit of $743M on a pre-tax loss of $5,033M), so the FY2022 rate was far less favorable, reflecting the absence of an income tax benefit in 2022.
- **Grade:** judge → **correct** (The candidate correctly states the FY2022 effective tax rate (~0.6%) and FY2021 rate (~14.8% benefit, i.e., -14.76%), matching the reference's key figures and direction.)

#### financebench_id_00591 · Expert-written · held-out
- **Question:** Does Adobe have an improving Free cashflow conversion as of FY2022?
- **Search text (rewrite):** Adobe fiscal 2022 cash flow statement net cash provided by operating activities purchases of property plant and equipment net income
- **Gold page:** ADOBE_2022_10K p[57] · found at rank 1
- **Top 5 pages:** #1 ADOBE_2022_10K p57 ★; #2 ADOBE_2022_10K p53; #3 ADOBE_2022_10K p75; #4 ADOBE_2022_10K p47; #5 ADOBE_2022_10K p88
- **Reference answer:** Yes, the FCF conversion (using net income as the denominator) for Adobe has improved by ~13% from 143% in 2021 to 156% in 2022
- **Model answer:** Free cash flow conversion cannot be calculated from the excerpts because net income is available but the question's definition of free cash flow (operating cash flow less capex) would require computing FCF; using operating cash flow of $7,838M and capex of $442M gives FCF of $7,396M, and FCF/net income is 155.5% in FY2022 versus 142.7% in FY2021 (($7,230-$348)/$4,822), indicating improving conversion.
- **Grade:** judge → **correct** (The candidate ultimately calculates FCF conversion of 155.5% in FY2022 versus 142.7% in FY2021 and concludes it is improving, matching the reference's ~156% vs ~143% and yes conclusion.)

#### financebench_id_00605 · Expert-written · held-out
- **Question:** What percent of Ulta Beauty's total spend on stock repurchases for FY 2023 occurred in Q4 of FY2023?
- **Search text (rewrite):** Ulta Beauty fiscal 2023 cash flow statement repurchases of common stock Q4
- **Gold page:** ULTABEAUTY_2023Q4_EARNINGS p[3] · found at rank not in top 10
- **Top 5 pages:** #1 ULTABEAUTY_2023_10K p57; #2 ULTABEAUTY_2023Q4_EARNINGS p1; #3 ULTABEAUTY_2023Q4_EARNINGS p8; #4 ULTABEAUTY_2023_10K p32; #5 ULTABEAUTY_2023_10K p54
- **Reference answer:** 36%. The answer here assumes FY2023 refers to the 12 months ended on January 28, 2023 (although the company refers to this period as its fiscal 2022.
- **Model answer:** Q4 FY2023 repurchases were approximately 722,983 shares × $454.20 = $328.4 million; divided by FY2023 repurchases of $900.0 million, this is about 36.5%.
- **Grade:** judge → **correct** (The candidate correctly calculates Q4 repurchases as about $328.4 million and divides by $900.0 million, yielding approximately 36.5%, which rounds to the reference's 36%.)

#### financebench_id_00702 · Expert-written · practice
- **Question:** Were there any potential events that are not in Pfizer's standard business operations that substantially increased net income in 2019?
- **Search text (rewrite):** Pfizer 2019 net income increase non-operating items other income divestiture gains MD&A
- **Gold page:** PFIZER_2021_10K p[57] · found at rank 2
- **Top 5 pages:** #1 PFIZER_2021_10K p61; #2 PFIZER_2021_10K p57 ★; #3 PFIZER_2021_10K p78; #4 PFIZER_2021_10K p58; #5 PFIZER_2021_10K p64
- **Reference answer:** Yes, the gain on completion of Consumer Healthcare JV Transaction
- **Model answer:** Yes—Pfizer’s 2019 income statement includes an $8,107 million gain on completion of the Consumer Healthcare JV transaction, which substantially increased 2019 net income and is not part of standard business operations.
- **Grade:** judge → **correct** (The candidate correctly identifies the gain on completion of the Consumer Healthcare JV transaction as the non-operating event that substantially increased 2019 net income.)

#### financebench_id_00705 · Expert-written · practice
- **Question:** By how much did Pepsico increase its unsecured five year revolving credit agreement on May 26, 2023?
- **Search text (rewrite):** PepsiCo 2023 five-year unsecured revolving credit agreement increase May 26 2023
- **Gold page:** PEPSICO_2023_8K_dated-2023-05-30 p[2] · found at rank 1
- **Top 5 pages:** #1 PEPSICO_2023_8K_dated-2023-05-30 p2 ★; #2 PEPSICO_2023_8K_dated-2023-05-30 p85; #3 PEPSICO_2023_8K_dated-2023-05-30 p9; #4 PEPSICO_2023_8K_dated-2023-05-30 p160; #5 PEPSICO_2023_8K_dated-2023-05-30 p81
- **Reference answer:** $400,000,000 increase.
- **Model answer:** PepsiCo increased its unsecured five year revolving credit agreement from $3,800,000,000 to $4,200,000,000, an increase of $400,000,000.
- **Grade:** judge → **correct** (The candidate states the same $400,000,000 increase as the reference.)

#### financebench_id_00724 · Expert-written · held-out
- **Question:** For Pfizer, which geographic region had the biggest drop in Q22023 year over year revenues (on a percentage basis)?
- **Search text (rewrite):** Pfizer Q2 2023 revenues by geographic region percentage change year over year
- **Gold page:** Pfizer_2023Q2_10Q p[38] · found at rank 5
- **Top 5 pages:** #1 Pfizer_2023Q2_10Q p45; #2 PFIZER_2021_10K p111; #3 Pfizer_2023Q2_10Q p49; #4 Pfizer_2023Q2_10Q p39; #5 Pfizer_2023Q2_10Q p38 ★
- **Reference answer:** Developed Rest of the World
- **Model answer:** Developed Rest of World had the biggest year-over-year decline in Q2 2023 revenues on a percentage basis, down 74%.
- **Grade:** judge → **correct** (The candidate identifies Developed Rest of World as the region with the biggest percentage decline, matching the reference answer.)

#### financebench_id_00839 · Expert-written · held-out
- **Question:** Does Foot Locker's new CEO have previous CEO experience in a similar company to Footlocker?
- **Search text (rewrite):** Foot Locker new Chief Executive Officer prior CEO experience biography Business Executive Officers
- **Gold page:** FOOTLOCKER_2022_8K_dated_2022-08-19 p[2] · found at rank 2
- **Top 5 pages:** #1 FOOTLOCKER_2022_8K_dated_2022-08-19 p29; #2 FOOTLOCKER_2022_8K_dated_2022-08-19 p2 ★; #3 FOOTLOCKER_2022_8K_dated_2022-08-19 p5; #4 FOOTLOCKER_2022_8K_dated_2022-08-19 p30; #5 FOOTLOCKER_2022_8K_dated_2022-08-19 p12
- **Reference answer:** Yes. She was previous CEO of Ulta Beauty which means she had to manage a large retail company that has brick and mortar + online business. So yes she was a CEO in a similar company to Foot Locker before this.
- **Model answer:** Yes—Mary N. Dillon, Foot Locker’s incoming CEO, previously served as CEO of Ulta Beauty from July 2013 through June 2021 and as its Executive Chair through June 2022; the excerpts describe Ulta as a beauty/retail company but do not explicitly state that it is similar to Foot Locker.
- **Grade:** judge → **correct** (The candidate confirms yes, identifying Mary Dillon as former CEO of Ulta Beauty, matching the reference's key facts and conclusion, with only a minor caveat about explicit similarity wording.)

#### financebench_id_00859 · Expert-written · held-out
- **Question:** Among all of the derivative instruments that Verizon used to manage the exposure to fluctuations of foreign currencies exchange rates or interest rates, which one had the highest notional value in FY 2021?
- **Search text (rewrite):** Verizon FY 2021 derivative instruments notional value foreign currency exchange rate interest rate
- **Gold page:** VERIZON_2021_10K p[85] · found at rank 1
- **Top 5 pages:** #1 VERIZON_2021_10K p85 ★; #2 VERIZON_2022_10K p88; #3 VERIZON_2021_10K p38; #4 VERIZON_2021_10K p46; #5 VERIZON_2022_10K p49
- **Reference answer:** Cross currency swaps. Its notional value was $32,502 million.
- **Model answer:** Cross currency swaps had the highest notional value in FY 2021, at $32,502 million ($32.5 billion) as of December 31, 2021.
- **Grade:** judge → **correct** (The candidate identifies cross currency swaps with the same notional value of $32,502 million as the reference.)

#### financebench_id_01474 · Expert-written · held-out
- **Question:** As of FY2023Q1, why did Pepsico raise full year guidance for FY2023?
- **Search text (rewrite):** PepsiCo FY2023 first quarter raised full year guidance Outlook organic revenue growth core EPS pricing
- **Gold page:** PEPSICO_2023Q1_EARNINGS p[1] · found at rank 1
- **Top 5 pages:** #1 PEPSICO_2023Q1_EARNINGS p1 ★; #2 PEPSICO_2023Q1_EARNINGS p3; #3 PEPSICO_2022_10K p47; #4 PEPSICO_2023Q1_EARNINGS p11; #5 PEPSICO_2023Q1_EARNINGS p2
- **Reference answer:** Pepsico experienced a strong start to FY2023.
- **Model answer:** PepsiCo raised full-year 2023 guidance because of its strong start to the year and business momentum, with categories and geographies remaining resilient in the first quarter; it now expects 8% organic revenue growth (previously 6%) and 9% core constant currency EPS growth (previously 8%).
- **Grade:** judge → **correct** (The candidate correctly states PepsiCo raised guidance due to a strong start to the year and business momentum, matching the reference.)

#### financebench_id_01476 · Expert-written · held-out
- **Question:** As of FY2023Q1, by how many percentage points did Pepsico raise full year guidance in respect of core constant currency EPS growth?
- **Search text (rewrite):** PepsiCo FY2023 Q1 Outlook full-year guidance core constant currency EPS growth raised
- **Gold page:** PEPSICO_2023Q1_EARNINGS p[1] · found at rank 1
- **Top 5 pages:** #1 PEPSICO_2023Q1_EARNINGS p1 ★; #2 PEPSICO_2023Q1_EARNINGS p3; #3 PEPSICO_2022_10K p32; #4 PEPSICO_2023Q1_EARNINGS p12; #5 PEPSICO_2022_10K p53
- **Reference answer:** Pepsico raised full year guidance in respect of core constant currency EPS growth by 1 percentage point.
- **Model answer:** PepsiCo raised its full-year core constant currency EPS growth guidance from 8 percent to 9 percent, an increase of 1 percentage point.
- **Grade:** judge → **correct** (The candidate states a 1 percentage point increase, matching the reference answer.)

#### financebench_id_01482 · Expert-written · held-out
- **Question:** At the Pepsico AGM held on May 3, 2023, what was the outcome of the shareholder vote on the shareholder proposal for a congruency report by Pepsico on net-zero emissions policies?
- **Search text (rewrite):** PepsiCo 2023 Annual Meeting Item 5.07 shareholder proposal congruency report net-zero emissions vote results
- **Gold page:** PEPSICO_2023_8K_dated-2023-05-05 p[4] · found at rank 2
- **Top 5 pages:** #1 PEPSICO_2023_8K_dated-2023-05-05 p3; #2 PEPSICO_2023_8K_dated-2023-05-05 p4 ★; #3 PEPSICO_2023Q1_EARNINGS p1; #4 PEPSICO_2022_10K p130; #5 PEPSICO_2022_10K p119
- **Reference answer:** The shareholder proposal for a congruency report by Pepsico on net-zero emissions policies was defeated.
- **Model answer:** The shareholder proposal regarding a congruency report on net-zero emissions policies was defeated, with 19,718,780 votes for, 977,228,788 against, 23,200,321 abstentions, and 172,969,325 broker non-votes.
- **Grade:** judge → **correct** (The candidate correctly states the proposal was defeated, matching the reference conclusion.)

#### financebench_id_01487 · Expert-written · held-out
- **Question:** Did JnJ's net earnings as a percent of sales increase in Q2 of FY2023 compared to Q2 of FY2022?
- **Search text (rewrite):** Johnson & Johnson Q2 2023 income statement net earnings sales compared Q2 2022
- **Gold page:** JOHNSON_JOHNSON_2023Q2_EARNINGS p[10] · found at rank 6
- **Top 5 pages:** #1 JOHNSON_JOHNSON_2023Q2_EARNINGS p1; #2 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p13; #3 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p12; #4 JOHNSON_JOHNSON_2023Q2_EARNINGS p11; #5 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p14
- **Reference answer:** Yes, net earnings as a percent of sales increased from 20% in Q2 of FY2022 to 20.1% in Q2 of FY2023.
- **Model answer:** Yes. Q2 FY2023 net earnings were $5,144 million on $25,530 million of sales (about 20.1%), versus $4,814 million on $24,020 million (about 20.0%) in Q2 FY2022, an increase of roughly 0.1 percentage point.
- **Grade:** judge → **correct** (The candidate correctly states that net earnings as a percent of sales increased from about 20.0% in Q2 FY2022 to about 20.1% in Q2 FY2023, matching the reference.)

#### financebench_id_01488 · Expert-written · held-out
- **Question:** Which business segment of JnJ will be treated as a discontinued operation from August 30, 2023 onward?
- **Search text (rewrite):** Johnson & Johnson 2023 Form 8-K discontinued operations business segment separation
- **Gold page:** JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p[4] · found at rank 2
- **Top 5 pages:** #1 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p2; #2 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p4 ★; #3 JOHNSON_JOHNSON_2022_10K p52; #4 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p1; #5 JOHNSON_JOHNSON_2023Q2_EARNINGS p1
- **Reference answer:** The Consumer Health business segment will be treated as a discontinued operation from August 30, 2023 onward.
- **Model answer:** Johnson & Johnson's Consumer Health business (Kenvue) will be presented as discontinued operations following completion of the exchange offer on August 30, 2023.
- **Grade:** judge → **correct** (The candidate correctly identifies the Consumer Health business (Kenvue) as the segment treated as a discontinued operation from August 30, 2023.)

#### financebench_id_01490 · Expert-written · held-out
- **Question:** What is the amount of the gain accruing to JnJ as a result of the separation of its Consumer Health business segment, as of August 30, 2023?
- **Search text (rewrite):** Johnson & Johnson 2023 gain on separation of Consumer Health business segment income statement
- **Gold page:** JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p[4] · found at rank 3
- **Top 5 pages:** #1 JOHNSON_JOHNSON_2023Q2_EARNINGS p22; #2 JOHNSON_JOHNSON_2023Q2_EARNINGS p23; #3 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p4 ★; #4 JOHNSON_JOHNSON_2022_10K p52; #5 JOHNSON_JOHNSON_2023Q2_EARNINGS p1
- **Reference answer:** JnJ will make a gain of approximately $20 billion from the separation of its Consumer Health business segment.
- **Model answer:** The gain accruing to Johnson & Johnson from the separation of its Consumer Health business is approximately $20 billion, recognized in the third quarter of 2023.
- **Grade:** judge → **correct** (The candidate states the same approximately $20 billion gain as the reference answer.)

#### financebench_id_01491 · Expert-written · held-out
- **Question:** What is the amount of the cash proceeds that JnJ realised from the separation of Kenvue (formerly Consumer Health business segment), as of August 30, 2023?
- **Search text (rewrite):** Johnson & Johnson 2023 Kenvue separation cash proceeds divestiture discontinued operations investing activities
- **Gold page:** JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p[4] · found at rank 2
- **Top 5 pages:** #1 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p6; #2 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p4 ★; #3 JOHNSON_JOHNSON_2023Q2_EARNINGS p1; #4 JOHNSON_JOHNSON_2023Q2_EARNINGS p12; #5 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p2
- **Reference answer:** JnJ realised $13.2 billion in cash proceeds from the separation of Kenvue.
- **Model answer:** Johnson & Johnson generated $13.2 billion in cash proceeds as a result of the Kenvue debt offering and initial public offering.
- **Grade:** judge → **correct** (The candidate states the same $13.2 billion cash proceeds from the Kenvue separation.)

#### financebench_id_01858 · Expert-written · held-out
- **Question:** Does 3M maintain a stable trend of dividend distribution?
- **Search text (rewrite):** 3M dividends paid, dividends declared per share, cash flow statement, statement of changes in equity
- **Gold page:** 3M_2023Q2_10Q p[62] · found at rank not in top 10
- **Top 5 pages:** #1 3M_2018_10K p14; #2 3M_2022_10K p41; #3 3M_2018_10K p48; #4 3M_2023Q2_10Q p73; #5 3M_2018_10K p82
- **Reference answer:** Yes, not only they distribute the dividends on a routine basis, 3M has also been increasing the per share dividend for consecutive 65 years
- **Model answer:** Yes. 3M reports a long record of consecutive annual dividend increases—61 consecutive years as of 2019 and 65 as of 2023—with dividends per share rising from $4.44 in 2016 to $4.70 in 2017 and $5.44 in 2018.
- **Grade:** judge → **correct** (The candidate confirms 3M's stable and increasing dividend trend, matching the reference's key point of consecutive annual increases (65 years).)

#### financebench_id_01902 · Expert-written · held-out
- **Question:** Which Best Buy product category performed the best (by top line) in the domestic (USA) Market during Q2 of FY2024?
- **Search text (rewrite):** Best Buy Q2 fiscal 2024 Domestic segment revenue by product category
- **Gold page:** BESTBUY_2024Q2_10Q p[18] · found at rank 3
- **Top 5 pages:** #1 BESTBUY_2024Q2_10Q p17; #2 BESTBUY_2024Q2_10Q p19; #3 BESTBUY_2024Q2_10Q p18 ★; #4 BESTBUY_2023_10K p26; #5 BESTBUY_2023_10K p63
- **Reference answer:** The entertainment segment experienced the highest growth of 9% during Q2 FY2024, primarily from gaming division.
- **Model answer:** Entertainment performed best on the top line in the Domestic segment during Q2 FY2024, with comparable sales up 9.0%, ahead of Services at +7.6%.
- **Grade:** judge → **correct** (The candidate correctly identifies Entertainment as the best-performing domestic category in Q2 FY2024 with 9% growth, matching the reference.)

#### financebench_id_01912 · Expert-written · held-out
- **Question:** Which region had the worst topline performance for MGM during FY2022?
- **Search text (rewrite):** MGM Resorts FY2022 revenue by region segment Las Vegas Strip MGM China Management's Discussion and Analysis
- **Gold page:** MGMRESORTS_2022Q4_EARNINGS p[3, 4] · found at rank not in top 10
- **Top 5 pages:** #1 MGMRESORTS_2023Q2_10Q p25; #2 MGMRESORTS_2022Q4_EARNINGS p13; #3 MGMRESORTS_2023Q2_10Q p29; #4 MGMRESORTS_2022Q4_EARNINGS p1; #5 MGMRESORTS_2022_10K p38
- **Reference answer:** MGM China experienced the worst topline performance amongst the other regions presented. Its revenue declined 44% in FY2022 whereas the other regions presented increased their revenues.
- **Model answer:** MGM China had the worst topline performance in FY2022, with net revenues falling to $673.593 million from $1.210761 billion in FY2021, a decline of about 44%.
- **Grade:** judge → **correct** (The candidate correctly identifies MGM China as the worst-performing region in FY2022 with a ~44% revenue decline, matching the reference.)

#### financebench_id_01930 · Expert-written · held-out
- **Question:** How much was the Real change in Sales for AMCOR in FY 2023 vs FY 2022, if we exclude the impact of FX movement, passthrough costs and one-off items?
- **Search text (rewrite):** Amcor FY2023 net sales change constant currency excluding FX passthrough costs one-off items
- **Gold page:** AMCOR_2023Q4_EARNINGS p[10] · found at rank not in top 10
- **Top 5 pages:** #1 AMCOR_2023Q4_EARNINGS p2; #2 AMCOR_2023Q4_EARNINGS p3; #3 AMCOR_2023Q4_EARNINGS p7; #4 AMCOR_2023Q2_10Q p39; #5 AMCOR_2023_10K p35
- **Reference answer:** The Real Growth was flat in FY 2023 vs FY 2022.
- **Model answer:** On a comparable constant currency basis (which excludes FX movements, passthrough costs and items affecting comparability), Amcor's net sales for FY 2023 were in line with the prior year, i.e. 0% real change.
- **Grade:** judge → **correct** (The candidate states Amcor's real change in sales for FY 2023 vs FY 2022 was 0% (flat), matching the reference.)

#### financebench_id_01935 · Expert-written · held-out
- **Question:** What was the key agenda of the AMCOR's 8k filing dated 1st July 2022?
- **Search text (rewrite):** Amcor 8-K July 1 2022 Item 8.01 Other Events press release announcement acquisition
- **Gold page:** AMCOR_2022_8K_dated-2022-07-01 p[2] · found at rank 2
- **Top 5 pages:** #1 AMCOR_2023_10K p114; #2 AMCOR_2022_8K_dated-2022-07-01 p2 ★; #3 AMCOR_2022_8K_dated-2022-07-01 p1; #4 AMCOR_2023Q2_10Q p32; #5 AMCOR_2023_10K p109
- **Reference answer:** Amcor Finance (USA), Inc. and Amcor Flexibles North America, Inc., entered into supplemental indentures relating to Guaranteed Senior Notes due 2026 and 2028. This involved the substitution of the Substitute Issuer (Amcor Flexibles North America) for the Former Issuer (Amcor Finance) and the assumption of covenants under the indentures. (In essence a novation agreement)
- **Model answer:** The 8-K dated July 1, 2022 reported that Amcor Finance (USA), Inc. and Amcor Flexibles North America, Inc. entered into First and Second Supplemental Indentures relating to the substitution of the Substitute Issuer for the Former Issuer and the assumption by the Substitute Issuer of the Former Issuer's covenants under the indentures governing the 3.625% Guaranteed Senior Notes due 2026 and 4.500% Guaranteed Senior Notes due 2028.
- **Grade:** judge → **correct** (The candidate accurately describes the supplemental indentures, issuer substitution, covenant assumption, and the 2026 and 2028 notes, matching the reference.)

#### financebench_id_01964 · Expert-written · held-out
- **Question:** What was the largest liability in American Express's Balance Sheet in 2022?
- **Search text (rewrite):** American Express 2022 Consolidated Balance Sheet liabilities customer deposits short-term borrowings long-term debt accounts payable
- **Gold page:** AMERICANEXPRESS_2022_10K p[98] · found at rank 4
- **Top 5 pages:** #1 AMERICANEXPRESS_2022_10K p99; #2 AMERICANEXPRESS_2022_10K p67; #3 AMERICANEXPRESS_2022_10K p92; #4 AMERICANEXPRESS_2022_10K p98 ★; #5 AMERICANEXPRESS_2022_10K p68
- **Reference answer:** Customer deposits
- **Model answer:** The largest liability in 2022 was Customer deposits, at $110,239 million (about $110.2 billion).
- **Grade:** judge → **correct** (The candidate identifies Customer deposits as the largest liability in 2022, matching the reference answer.)

## Wrong answers (54)

### A. Search missed → model said "not found" (25)

#### financebench_id_00476 · Analyst-style · held-out
- **Question:** Which debt securities are registered to trade on a national securities exchange under American Express' name as of 2022?
- **Search text (rewrite):** American Express 2022 debt securities registered national securities exchange exhibit description
- **Gold page:** AMERICANEXPRESS_2022_10K p[1] · found at rank not in top 10
- **Top 5 pages:** #1 AMERICANEXPRESS_2022_10K p259; #2 AMERICANEXPRESS_2022_10K p162; #3 AMERICANEXPRESS_2022_10K p260; #4 AMERICANEXPRESS_2022_10K p252; #5 AMERICANEXPRESS_2022_10K p69
- **Reference answer:** There are none
- **Model answer:** The excerpts do not contain a list of American Express' debt securities registered to trade on a national securities exchange; Exhibit 4.2 (the description of securities registered under Section 12) is only incorporated by reference and not reproduced here.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_00711 · Analyst-style · practice
- **Question:** Roughly how many times has JnJ sold its inventory in FY2022? Calculate inventory turnover ratio for FY2022; if conventional inventory management is not meaningful for the company then state that and explain why.
- **Search text (rewrite):** Johnson & Johnson FY2022 Cost of products sold Inventories balance sheet income statement inventory turnover
- **Gold page:** JOHNSON_JOHNSON_2022_10K p[46, 47] · found at rank 7
- **Top 5 pages:** #1 JOHNSON_JOHNSON_2023Q2_EARNINGS p11; #2 JOHNSON_JOHNSON_2023Q2_EARNINGS p10; #3 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p14; #4 JOHNSON_JOHNSON_2022Q4_EARNINGS p10; #5 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p13
- **Reference answer:** JnJ sold its inventory 2.7 times in FY2022.
- **Model answer:** The excerpts do not include inventory (or average inventory) balances, so the FY2022 inventory turnover ratio cannot be calculated from the provided information.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_00735 · Analyst-style · held-out
- **Question:** Has Pepsico reported any materially important ongoing legal battles from FY2022 and FY2021?
- **Search text (rewrite):** PepsiCo FY2022 FY2021 Legal Proceedings material litigation contingencies Risk Factors
- **Gold page:** PEPSICO_2022_10K p[26] · found at rank not in top 10
- **Top 5 pages:** #1 PEPSICO_2021_10K p13; #2 PEPSICO_2022_10K p13; #3 PEPSICO_2022_10K p12; #4 PEPSICO_2022_10K p36; #5 PEPSICO_2021_10K p12
- **Reference answer:** No, Pepsico is not involved in material legal battles.
- **Model answer:** The excerpts do not contain information about ongoing legal battles; they only cover risk factors, human capital, environmental remediation obligations, and risk management, so no material legal proceedings for FY2022 or FY2021 can be identified.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_00790 · Analyst-style · held-out
- **Question:** Is CVS Health a capital-intensive business based on FY2022 data?
- **Search text (rewrite):** CVS Health fiscal 2022 purchases of property, plant and equipment, depreciation and amortization, property plant and equipment net
- **Gold page:** CVSHEALTH_2022_10K p[108, 110] · found at rank 8
- **Top 5 pages:** #1 CVSHEALTH_2022_10K p92; #2 CVSHEALTH_2022_10K p164; #3 CVSHEALTH_2022_10K p68; #4 CVSHEALTH_2022_10K p167; #5 CVSHEALTH_2022_10K p191
- **Reference answer:** Yes, CVS Health requires an extensive asset base to operate, which is evident from its ROA of only 1.82% in 2022 and 3.39% in 2021, though it should be noted that a significant portion of this asset base is goodwill, and CVS's fixed assets/total assets ratio is on the lower side of 5.6%.
- **Model answer:** The provided excerpts do not contain FY2022 capital expenditure, property/equipment, or balance-sheet data needed to assess whether CVS Health is capital-intensive, so this cannot be determined from the excerpts.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_00941 · Analyst-style · held-out
- **Question:** Which debt securities are registered to trade on a national securities exchange under 3M's name as of Q2 of 2023?
- **Search text (rewrite):** 3M Q2 2023 debt securities registered national securities exchange exhibit
- **Gold page:** 3M_2023Q2_10Q p[1] · found at rank not in top 10
- **Top 5 pages:** #1 3M_2023Q2_10Q p71; #2 3M_2023Q2_10Q p19; #3 3M_2023Q2_10Q p73; #4 3M_2023Q2_10Q p91; #5 3M_2023Q2_10Q p70
- **Reference answer:** Following debt securities registered under 3M's name are listed to trade on the New York Stock Exchange: -1.500% Notes due 2026 (Trading Symbol: MMM26) -1.750% Notes due 2030 (Trading Symbol: MMM30) -1.500% Notes due 2031 (Trading Symbol: MMM31)
- **Model answer:** The excerpts provided do not contain a list of debt securities registered to trade on a national securities exchange under 3M's name as of Q2 2023.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_01009 · Analyst-style · held-out
- **Question:** What are the geographies that Pepsico primarily operates in as of FY2022?
- **Search text (rewrite):** PepsiCo FY2022 10-K Business geographic regions international markets segment reporting
- **Gold page:** PEPSICO_2022_10K p[4, 5] · found at rank not in top 10
- **Top 5 pages:** #1 PEPSICO_2022_10K p3; #2 PEPSICO_2022_10K p32; #3 PEPSICO_2021_10K p13; #4 PEPSICO_2021_10K p3; #5 PEPSICO_2022_10K p499
- **Reference answer:** As of FY2022, Pepsico primarily operates in the following geographies: North America, Latin America, Europe, Africa, Middle East, South Asia, Asia Pacific, Australia, New Zealand and China.
- **Model answer:** The excerpts do not specify the geographies PepsiCo primarily operates in; they only state that PepsiCo serves customers and consumers in more than 200 countries and territories.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_01079 · Analyst-style · held-out
- **Question:** What are major acquisitions that AMCOR has done in FY2023, FY2022 and FY2021?
- **Search text (rewrite):** Amcor FY2021 FY2022 FY2023 acquisitions business combinations MD&A notes cash paid for acquisitions
- **Gold page:** AMCOR_2023_10K p[64] · found at rank not in top 10
- **Top 5 pages:** #1 AMCOR_2023Q4_EARNINGS p2; #2 AMCOR_2023Q2_10Q p8; #3 AMCOR_2023_10K p109; #4 AMCOR_2023_10K p53; #5 AMCOR_2023_10K p41
- **Reference answer:** Amcor completed these acquisitions during FY2023: -100% equity interest of a flexibles manufacturing company in the Czech Republic - 100% equity interest in a medical device packaging manufacturing site in Shanghai, China. -acquisition of a New Zealand-based leading manufacturer of state-of-the-art, automated protein packaging machines.
- **Model answer:** The excerpts do not identify the specific major acquisitions by name for FY2023, FY2022, or FY2021. They only show that Amcor completed three bolt-on acquisitions in fiscal 2023 (with $121 million of business acquisition cash outflows in FY2023 and $54 million in the first half), no business acquisitions in FY2022 or FY2021, and a subsequent August 2023 agreement to acquire a small flexible packaging manufacturer in India.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_01290 · Analyst-style · practice
- **Question:** Who are the primary customers of Boeing as of FY2022?
- **Search text (rewrite):** Boeing FY2022 Business section customers commercial defense
- **Gold page:** BOEING_2022_10K p[8, 10, 14] · found at rank 6
- **Top 5 pages:** #1 BOEING_2022_10K p3; #2 BOEING_2022_10K p22; #3 BOEING_2022_10K p63; #4 BOEING_2022_10K p118; #5 BOEING_2022_10K p62
- **Reference answer:** Boeing's primary customers as of FY2022 are a limited number of commercial airlines and the US government. The US government accounted for 40% of Boeing's total revenues in FY2022.
- **Model answer:** The excerpts do not identify Boeing's primary customers by name; they only describe customer groups, such as the commercial airline industry worldwide for the Commercial Airplanes segment and commercial and defense customers for Global Services.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_10420 · Single-figure · held-out
- **Question:** Based on the information provided primarily in the statement of financial position and the statement of income, what is AES's FY2022 return on assets (ROA)? ROA is defined as: FY2022 net income / (average total assets between FY2021 and FY2022). Round your answer to two decimal places.
- **Search text (rewrite):** AES FY2022 net income total assets statement of financial position statement of income
- **Gold page:** AES_2022_10K p[130, 132] · found at rank 9
- **Top 5 pages:** #1 AES_2022_10K p2; #2 AES_2022_10K p84; #3 AES_2022_10K p94; #4 AES_2022_10K p202; #5 AES_2022_10K p119
- **Reference answer:** -0.02
- **Model answer:** The excerpts provide FY2022 net loss attributable to AES of $(546) million, but they do not include total assets for FY2021 or FY2022, so average total assets and ROA cannot be calculated from the provided information.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_00283 · Expert-written · held-out
- **Question:** How much does Pfizer expect to pay to spin off Upjohn in the future in USD million?
- **Search text (rewrite):** Pfizer Upjohn spin-off expected future payments USD million cash flow balance sheet
- **Gold page:** Pfizer_2023Q2_10Q p[41] · found at rank not in top 10
- **Top 5 pages:** #1 PFIZER_2021_10K p71; #2 PFIZER_2021_10K p63; #3 PFIZER_2021_10K p32; #4 PFIZER_2021_10K p82; #5 PFIZER_2021_10K p92
- **Reference answer:** 77.78
- **Model answer:** The excerpts do not provide a forward-looking estimate of future spin-off payments; they only report separation-related costs already incurred of $434 million in 2020 and $83 million in 2019 (along with the $412 million cash transferred to Upjohn at separation). No expected future amount is disclosed.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_00288 · Expert-written · held-out
- **Question:** Was there any drop in Cash & Cash equivalents between FY 2023 and Q2 of FY2024?
- **Search text (rewrite):** Cash and cash equivalents balance sheet FY2023 Q2 FY2024
- **Gold page:** BESTBUY_2024Q2_10Q p[20] · found at rank not in top 10
- **Top 5 pages:** #1 NIKE_2021_10K p67; #2 COCACOLA_2021_10K p69; #3 WALMART_2020_10K p58; #4 ULTABEAUTY_2023_10K p60; #5 MICROSOFT_2016_10K p54
- **Reference answer:** Yes, there was a decline of ~42% between FY2023 and Q2 of FY 2024.
- **Model answer:** The excerpts do not provide Cash & Cash equivalents balances for both FY 2023 and Q2 of FY 2024 for the same company, so I cannot determine whether there was a drop.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_00394 · Expert-written · held-out
- **Question:** In 2022 Q2, which of JPM's business segments had the highest net income?
- **Search text (rewrite):** JPMorgan Chase 2022 Q2 business segment net income Consumer Community Banking Corporate Investment Bank Commercial Asset Wealth
- **Gold page:** JPMORGAN_2022Q2_10Q p[21] · found at rank not in top 10
- **Top 5 pages:** #1 JPMORGAN_2022Q2_10Q p7; #2 JPMORGAN_2022_10K p49; #3 JPMORGAN_2022Q2_10Q p177; #4 JPMORGAN_2023Q2_10Q p192; #5 JPMORGAN_2023Q2_10Q p25
- **Reference answer:** Corporate & Investment Bank. Its net income was $3725 million.
- **Model answer:** The excerpts do not provide 2022 Q2 net income for all business segments; only CCB's 2022 Q2 net income of $3,108 million is shown, so the segment with the highest net income cannot be determined.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_00601 · Expert-written · held-out
- **Question:** What drove the reduction in SG&A expense as a percent of net sales in FY2023?
- **Search text (rewrite):** FY2023 Management's Discussion and Analysis selling, general and administrative expenses percent of net sales decrease
- **Gold page:** ULTABEAUTY_2023Q4_EARNINGS p[2] · found at rank not in top 10
- **Top 5 pages:** #1 AMCOR_2023Q2_10Q p37; #2 COCACOLA_2017_10K p53; #3 CORNING_2022_10K p25; #4 GENERALMILLS_2022_10K p19; #5 AMCOR_2023Q2_10Q p40
- **Reference answer:** Lower marketing expenses and leverage of incentive compensation due to higher sales. The answer here assumes FY2023 refers to the 12 months ended on January 28, 2023 (although the company refers to this period as its fiscal 2022.
- **Model answer:** The excerpts do not contain an FY2023 full-year discussion of SG&A as a percent of net sales; the closest is Amcor's Q2 FY2023 10-Q, which attributes the decrease in SG&A (and its lower percentage of net sales) primarily to positive currency impacts, partially offset by inflationary impacts on labor costs.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_00603 · Expert-written · practice
- **Question:** What drove the increase in Ulta Beauty's merchandise inventories balance at end of FY2023?
- **Search text (rewrite):** Ulta Beauty FY2023 merchandise inventories increase balance sheet Management's Discussion and Analysis drivers
- **Gold page:** ULTABEAUTY_2023Q4_EARNINGS p[3] · found at rank not in top 10
- **Top 5 pages:** #1 ULTABEAUTY_2023_10K p34; #2 ULTABEAUTY_2023_10K p54; #3 ULTABEAUTY_2023_10K p6; #4 ULTABEAUTY_2023_10K p42; #5 ULTABEAUTY_2023_10K p19
- **Reference answer:** Increase in Merchandise inventories balance was driven by the opening of 47 new stores. The answer here assumes FY2023 refers to the 12 months ended on January 28, 2023 (although the company refers to this period as its fiscal 2022.
- **Model answer:** The excerpts show merchandise inventories increased from $1,499.218 million at January 29, 2022 to $1,603.451 million at January 28, 2023, an increase of about $104.2 million, but they do not provide an explanation of what drove that increase.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_00606 · Expert-written · held-out
- **Question:** Did Ulta Beauty's wages expense as a percent of net sales increase or decrease in FY2023?
- **Search text (rewrite):** Ulta Beauty FY2023 net sales cost of sales employee compensation and benefits percent of net sales
- **Gold page:** ULTABEAUTY_2023Q4_EARNINGS p[2] · found at rank not in top 10
- **Top 5 pages:** #1 ULTABEAUTY_2023Q4_EARNINGS p1; #2 ULTABEAUTY_2023Q4_EARNINGS p6; #3 ULTABEAUTY_2023_10K p55; #4 ULTABEAUTY_2023_10K p66; #5 ULTABEAUTY_2023Q4_EARNINGS p9
- **Reference answer:** Wages expense as a percent of net sales increased in FY2023. The answer here assumes FY2023 refers to the 12 months ended on January 28, 2023 (although the company refers to this period as its fiscal 2022.
- **Model answer:** The excerpts do not disclose wages expense separately; they only report total selling, general and administrative expenses, which decreased from 23.9% to 23.5% of net sales. Therefore, the wages expense percentage trend cannot be determined from the provided excerpts.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_00651 · Expert-written · practice
- **Question:** Is growth in JnJ's adjusted EPS expected to accelerate in FY2023?
- **Search text (rewrite):** Johnson & Johnson FY2023 Outlook adjusted earnings per share growth guidance
- **Gold page:** JOHNSON_JOHNSON_2022Q4_EARNINGS p[1] · found at rank not in top 10
- **Top 5 pages:** #1 JOHNSON_JOHNSON_2023Q2_EARNINGS p1; #2 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p4; #3 JOHNSON_JOHNSON_2023Q2_EARNINGS p6; #4 JOHNSON_JOHNSON_2022Q4_EARNINGS p6; #5 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p7
- **Reference answer:** No, rate of growth in adjusted EPS is expected to decelerate slightly from 3.6% in FY2022 to 3.5% in FY2023.
- **Model answer:** The excerpts do not provide enough information to judge acceleration: the August 2023 8-K gives FY2023 adjusted EPS guidance of $10.00–$10.10, reflecting growth of 12.5% at the mid-point (adjusted operational EPS growth of 11.5%), but no FY2022 adjusted EPS growth rate is included for comparison, so whether FY2023 growth accelerates versus the prior year cannot be determined from these excerpts.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_00757 · Expert-written · held-out
- **Question:** Did AMD report customer concentration in FY22?
- **Search text (rewrite):** AMD FY22 10-K customer concentration significant customers risk factors notes
- **Gold page:** AMD_2022_10K p[12] · found at rank not in top 10
- **Top 5 pages:** #1 AMD_2022_10K p4; #2 AMD_2022_10K p17; #3 AMD_2022_10K p43; #4 AMD_2022_10K p104; #5 AMD_2022_10K p24
- **Reference answer:** Yes, one customer accounted for 16% of consolidated net revenue
- **Model answer:** The excerpts do not provide a quantified customer concentration disclosure for FY22; they only note that a small number of customers will continue to account for a substantial part of AMD's revenue and that the loss of a significant customer may have a material adverse effect.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_00822 · Expert-written · practice
- **Question:** Were there any board member nominees who had substantially more votes against joining than the other nominees?
- **Search text (rewrite):** Proxy Statement Election of Directors director nominees votes for votes against
- **Gold page:** FOOTLOCKER_2022_8K_dated-2022-05-20 p[2] · found at rank not in top 10
- **Top 5 pages:** #1 MGMRESORTS_2020_10K p121; #2 WALMART_2020_10K p92; #3 AMD_2015_10K p97; #4 AMD_2022_10K p100; #5 MGMRESORTS_2020_10K p119
- **Reference answer:** Yes, his name is Richard A. Johnson
- **Model answer:** The excerpts do not contain any vote tallies for board member nominees, so it is not possible to determine whether any nominee had substantially more votes against than the others.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_01928 · Expert-written · held-out
- **Question:** What Was AMCOR's Adjusted Non GAAP EBITDA for FY 2023
- **Search text (rewrite):** Amcor FY2023 adjusted EBITDA non-GAAP reconciliation earnings release net income depreciation amortization
- **Gold page:** AMCOR_2023Q4_EARNINGS p[12] · found at rank not in top 10
- **Top 5 pages:** #1 AMCOR_2023Q2_10Q p42; #2 AMCOR_2023_10K p35; #3 AMCOR_2023Q4_EARNINGS p11; #4 AMCOR_2023_10K p53; #5 AMCOR_2023Q4_EARNINGS p7
- **Reference answer:** AMCOR's Adj. EBITDA was $2,018mn in FY 2023
- **Model answer:** The excerpts do not provide Amcor's full-year FY2023 Adjusted EBITDA. Excerpt [3] reports Adjusted EBITDA of $540 million only for the three months ended June 30, 2023, not for the full fiscal year.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_01936 · Expert-written · held-out
- **Question:** What is the nature & purpose of AMCOR's restructuring liability as oF Q2 of FY2023 close?
- **Search text (rewrite):** Amcor FY2023 Q2 restructuring liability nature and purpose notes accrued liabilities
- **Gold page:** AMCOR_2023Q2_10Q p[15] · found at rank not in top 10
- **Top 5 pages:** #1 AMCOR_2023Q2_10Q p7; #2 AMCOR_2023_10K p52; #3 AMCOR_2023_10K p37; #4 AMCOR_2023Q4_EARNINGS p7; #5 AMCOR_2023_10K p141
- **Reference answer:** 87% of the total restructuring liability is related Employee liabilities.
- **Model answer:** The excerpts provided do not contain any information about the nature and purpose of AMCOR's restructuring liability as of the Q2 FY2023 close; the balance sheets and other excerpts show no restructuring liability line item or related note disclosure.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_01981 · Expert-written · held-out
- **Question:** Was American Express able to retain card members during 2022?
- **Search text (rewrite):** American Express 2022 card member retention attrition renewal Management's Discussion and Analysis
- **Gold page:** AMERICANEXPRESS_2022_10K p[45] · found at rank not in top 10
- **Top 5 pages:** #1 AMERICANEXPRESS_2022_10K p29; #2 AMERICANEXPRESS_2022_10K p9; #3 AMERICANEXPRESS_2022_10K p152; #4 AMERICANEXPRESS_2022_10K p163; #5 AMERICANEXPRESS_2022_10K p188
- **Reference answer:** Yes
- **Model answer:** The excerpts do not contain card member retention metrics for 2022; excerpt 1 only mentions retaining existing Card Members as a general growth initiative, so the question cannot be answered from the provided information.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_02024 · Expert-written · held-out
- **Question:** As of FY 2021, how much did Verizon expect to pay for its retirees in 2024?
- **Search text (rewrite):** Verizon FY 2021 estimated future benefit payments retirees 2024 pension postretirement benefits
- **Gold page:** VERIZON_2021_10K p[63, 94] · found at rank 8
- **Top 5 pages:** #1 VERIZON_2021_10K p41; #2 VERIZON_2022_10K p97; #3 VERIZON_2021_10K p43; #4 VERIZON_2022_10K p43; #5 VERIZON_2022_10K p38
- **Reference answer:** The estimated pension benefits were $1097 million, and the estimated health care and life insurance benefits were $862 million.
- **Model answer:** The provided excerpts do not disclose a FY 2021 estimate of retiree payments for 2024; they only show expected other postretirement benefit contributions of approximately $860 million for 2022 (and $820 million for 2023 in the FY 2022 10-K).
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_02049 · Expert-written · held-out
- **Question:** Looking at VaR, did the risk that JPM faced in the second fiscal quarter of 2023 decrease compared to the same period in the prior year?
- **Search text (rewrite):** JPMorgan Chase 2023 second quarter VaR market risk comparison prior year
- **Gold page:** JPMORGAN_2023Q2_10Q p[85] · found at rank 7
- **Top 5 pages:** #1 JPMORGAN_2022_10K p135; #2 JPMORGAN_2023Q2_10Q p4; #3 JPMORGAN_2023Q2_10Q p84; #4 JPMORGAN_2022_10K p136; #5 JPMORGAN_2022Q2_10Q p75
- **Reference answer:** Yes. It decreased.
- **Model answer:** The excerpts do not provide comparative VaR figures for the second quarter of 2023 versus the second quarter of 2022, so it is not possible to determine whether JPM's VaR risk decreased year over year.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_02119 · Expert-written · held-out
- **Question:** If JPM went bankrupted by the end by 2021 Q1 and liquidated all of its assets to pay its shareholders, how much could each shareholder get?
- **Search text (rewrite):** JPMorgan Chase 2021 Q1 Consolidated Balance Sheets Total assets Total liabilities common shares outstanding
- **Gold page:** JPMORGAN_2021Q1_10Q p[6] · found at rank not in top 10
- **Top 5 pages:** #1 JPMORGAN_2022Q2_10Q p90; #2 JPMORGAN_2021Q1_10Q p81; #3 JPMORGAN_2022_10K p294; #4 JPMORGAN_2022Q2_10Q p181; #5 JPMORGAN_2022Q2_10Q p180
- **Reference answer:** They could receive $66.56 per share.
- **Model answer:** The excerpts do not provide total liabilities or shareholders' equity for 2021 Q1, so the net amount available to shareholders cannot be calculated. Only total assets of $3,689,336 million are given, which is insufficient to determine a per-share liquidation value.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_02416 · Expert-written · held-out
- **Question:** What are three main companies acquired by Pfizer mentioned in this 10K report?
- **Search text (rewrite):** Pfizer 10-K acquisitions business combinations acquired companies
- **Gold page:** PFIZER_2021_10K p[70, 71] · found at rank 6
- **Top 5 pages:** #1 Pfizer_2023Q2_10Q p14; #2 Pfizer_2023Q2_10Q p37; #3 Pfizer_2023Q2_10Q p13; #4 PFIZER_2021_10K p3; #5 Pfizer_2023Q2_10Q p4
- **Reference answer:** Trillium, Array, and Therachon
- **Model answer:** The excerpts mention Biohaven and Arena as acquired companies, and Seagen as a pending acquisition; however, they do not provide three completed acquisitions in a single 10-K, so a definitive list of three main acquired companies from the 10-K is not fully supported.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

### B. Search missed → model answered, but wrong (6)

#### financebench_id_00669 · Analyst-style · held-out
- **Question:** What drove gross margin change as of FY2022 for JnJ? If gross margin is not a useful metric for a company like this, then please state that and explain why.
- **Search text (rewrite):** Johnson & Johnson 2022 cost of products sold gross profit Management's Discussion and Analysis
- **Gold page:** JOHNSON_JOHNSON_2022_10K p[34] · found at rank not in top 10
- **Top 5 pages:** #1 JOHNSON_JOHNSON_2022_10K p47; #2 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p13; #3 JOHNSON_JOHNSON_2022Q4_EARNINGS p10; #4 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p14; #5 JOHNSON_JOHNSON_2023Q2_EARNINGS p11
- **Reference answer:** For FY22, JnJ had changes in gross margin due to: One-time COVID-19 vaccine manufacturing exit related costs, Currency impacts in the Pharmaceutical segment, Commodity inflation in the MedTech and Consumer Health segments, partially offset by Supply chain benefits in the Consumer Health segment.
- **Model answer:** Gross margin is not a useful metric for a company like JnJ because it is a broadly diversified healthcare company whose profitability is driven by segment mix and heavy operating expenses (selling, marketing and administrative, and R&D) rather than by a single cost of products sold; the excerpts show gross margin was 67.2% in Q4 2022 versus 67.9% in Q4 2021, and 69.3% for full-year 2022, but they do not provide a segment-level explanation of what drove the change.
- **Grade:** judge → **incorrect** (The reference states gross margin changes were driven by COVID-19 vaccine exit costs, currency impacts, commodity inflation, and supply chain benefits, while the candidate claims gross margin is not a useful metric and that no explanation is provided.)

#### financebench_id_01028 · Analyst-style · held-out
- **Question:** What are the geographies that American Express primarily operates in as of 2022?
- **Search text (rewrite):** American Express 2022 10-K Business geographic regions United States International operations
- **Gold page:** AMERICANEXPRESS_2022_10K p[155] · found at rank not in top 10
- **Top 5 pages:** #1 AMERICANEXPRESS_2022_10K p153; #2 AMERICANEXPRESS_2022_10K p89; #3 AMERICANEXPRESS_2022_10K p162; #4 AMERICANEXPRESS_2022_10K p164; #5 AMERICANEXPRESS_2022_10K p254
- **Reference answer:** United States, EMEA, APAC, and LACC
- **Model answer:** American Express primarily operates in the United States versus outside the United States, with its reportable segments covering U.S. Consumer Services and Commercial Services (U.S. businesses) and International Card Services (outside the United States), plus a global payments network (GMNS).
- **Grade:** judge → **incorrect** (The reference lists the specific geographies United States, EMEA, APAC, and LACC, while the candidate only distinguishes U.S. versus outside the U.S. and does not name EMEA, APAC, or LACC.)

#### financebench_id_01328 · Analyst-style · held-out
- **Question:** What is the quantity of restructuring costs directly outlined in Pepsico's income statements for FY2022? If restructuring costs are not explicitly outlined then state 0.
- **Search text (rewrite):** PepsiCo FY2022 income statement restructuring charges
- **Gold page:** PEPSICO_2022_10K p[78] · found at rank not in top 10
- **Top 5 pages:** #1 PEPSICO_2022_10K p64; #2 PEPSICO_2023Q1_EARNINGS p6; #3 PEPSICO_2021_10K p63; #4 PEPSICO_2023Q1_EARNINGS p4; #5 PEPSICO_2023Q1_EARNINGS p15
- **Reference answer:** Pepsico's restructuring costs in FY2022 amounted to $411 million .
- **Model answer:** The excerpts do not include PepsiCo's FY2022 income statement, so restructuring costs are not explicitly outlined there; per the question's instruction, the value is 0.
- **Grade:** judge → **incorrect** (The candidate states 0 because the excerpts lack the income statement, but the reference answer identifies PepsiCo FY2022 restructuring costs as $411 million.)

#### financebench_id_00299 · Expert-written · held-out
- **Question:** Which of JPM's business segments had the lowest net revenue in 2021 Q1?
- **Search text (rewrite):** JPMorgan Chase 2021 Q1 business segment results net revenue by segment
- **Gold page:** JPMORGAN_2021Q1_10Q p[19] · found at rank not in top 10
- **Top 5 pages:** #1 JPMORGAN_2022Q2_10Q p177; #2 JPMORGAN_2022Q2_10Q p10; #3 JPMORGAN_2021Q1_10Q p6; #4 JPMORGAN_2021Q1_10Q p160; #5 JPMORGAN_2021Q1_10Q p9
- **Reference answer:** Corporate. Its net revenue was -$473 million.
- **Model answer:** Commercial Banking had the lowest net revenue in 2021 Q1 at $2,393 million, compared with Asset & Wealth Management ($4,077 million), Consumer & Community Banking ($12,517 million) and Corporate & Investment Bank ($14,605 million).
- **Grade:** judge → **incorrect** (The reference identifies Corporate as the segment with the lowest net revenue (-$473 million), while the candidate names Commercial Banking and omits Corporate.)

#### financebench_id_01484 · Expert-written · held-out
- **Question:** How did JnJ's US sales growth compare to international sales growth in FY2022?
- **Search text (rewrite):** Johnson & Johnson FY2022 MD&A U.S. international sales growth geographic area
- **Gold page:** JOHNSON_JOHNSON_2022Q4_EARNINGS p[2] · found at rank not in top 10
- **Top 5 pages:** #1 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p10; #2 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p9; #3 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p18; #4 JOHNSON_JOHNSON_2023_8K_dated-2023-08-30 p11; #5 JOHNSON_JOHNSON_2022Q4_EARNINGS p9
- **Reference answer:** US sales increased 3.0% vs international sales decline of 0.6%.
- **Model answer:** In FY2022, U.S. sales grew 3.3% while international sales declined 0.2% as reported, so U.S. growth was 3.5 percentage points higher; on an operational basis, international growth was 10.0% versus 3.3% in the U.S.
- **Grade:** judge → **incorrect** (The candidate reports US growth of 3.3% and international decline of 0.2%, which differ from the reference's 3.0% and -0.6% beyond rounding, and adds an operational-basis comparison that contradicts the reported conclusion.)

#### financebench_id_01865 · Expert-written · held-out
- **Question:** If we exclude the impact of M&A, which segment has dragged down 3M's overall growth in 2022?
- **Search text (rewrite):** 3M 2022 segment net sales growth acquisitions divestitures organic local-currency sales Management's Discussion and Analysis
- **Gold page:** 3M_2022_10K p[25] · found at rank not in top 10
- **Top 5 pages:** #1 3M_2023Q2_10Q p68; #2 3M_2022_10K p26; #3 3M_2022_10K p32; #4 3M_2022_10K p61; #5 3M_2023Q2_10Q p10
- **Reference answer:** The consumer segment shrunk by 0.9% organically.
- **Model answer:** Health Care dragged down 3M’s 2022 growth: its total sales fell 2.0%, and excluding the divestiture/M&A impact, organic growth of 3.2% was more than offset by negative translation of 3.8%, leaving a 0.6% decline.
- **Grade:** judge → **incorrect** (The reference identifies the consumer segment as the drag (organic decline of 0.9%), while the candidate names Health Care and cites different figures.)

### C. Right page found → model still said "not found" (5)

#### financebench_id_00521 · Analyst-style · practice
- **Question:** What are major acquisitions that Ulta Beauty has done in FY2023 and FY2022?
- **Search text (rewrite):** Ulta Beauty FY2023 FY2022 acquisitions business combinations Notes to Financial Statements Business
- **Gold page:** ULTABEAUTY_2023_10K p[57] · found at rank 2
- **Top 5 pages:** #1 ULTABEAUTY_2023_10K p59; #2 ULTABEAUTY_2023_10K p57 ★; #3 ULTABEAUTY_2023_10K p5; #4 ULTABEAUTY_2023_10K p34; #5 ULTABEAUTY_2023_10K p55
- **Reference answer:** Ulta Beauty did not make any acquisitions in FY2023 and FY2022.
- **Model answer:** The excerpts do not disclose any major acquisitions by Ulta Beauty in FY2023 or FY2022; the cash flow statement shows acquisitions, net of cash acquired, of $0 for both fiscal 2022 and fiscal 2021 (the years ended January 28, 2023 and January 29, 2022), with only a $1.2 million acquisition in fiscal 2020.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_00540 · Analyst-style · held-out
- **Question:** Roughly how many times has AES Corporation sold its inventory in FY2022? Calculate inventory turnover ratio for the FY2022; if conventional inventory management is not meaningful for the company then state that and explain why.
- **Search text (rewrite):** AES Corporation FY2022 Cost of sales Inventories inventory turnover Management's Discussion and Analysis
- **Gold page:** AES_2022_10K p[130, 132] · found at rank 3
- **Top 5 pages:** #1 AES_2022_10K p2; #2 AES_2022_10K p83; #3 AES_2022_10K p132 ★; #4 AES_2022_10K p86; #5 AES_2022_10K p82
- **Reference answer:** AES has converted inventory 9.5 times in FY 2022.
- **Model answer:** The excerpts do not provide inventory balances (only a table-of-contents reference to Note 2 - Inventory), so inventory turnover for FY2022 cannot be calculated from the provided excerpts.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_00917 · Analyst-style · held-out
- **Question:** What drove operating margin change as of the FY22 for AMD? If operating margin is not a useful metric for a company like this, then please state that and explain why.
- **Search text (rewrite):** AMD 2022 10-K Management's Discussion and Analysis Results of Operations operating income margin revenue cost of sales operating expenses
- **Gold page:** AMD_2022_10K p[43] · found at rank 1
- **Top 5 pages:** #1 AMD_2022_10K p43 ★; #2 AMD_2022_10K p4; #3 AMD_2022_10K p48; #4 AMD_2022_10K p106; #5 AMD_2022_10K p101
- **Reference answer:** The decrease in AMD's operating income was primarily driven by amortization of intangible assets associated with the Xilinx acquisition
- **Model answer:** The provided excerpts do not contain AMD’s consolidated operating margin or a discussion of what drove its FY22 change; excerpt 3 only says Client segment operating income decreased due to lower revenue and higher operating expenses. Therefore, the drivers of the consolidated operating margin change cannot be determined from these excerpts, and they do not state that operating margin is not a useful metric.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_04080 · Single-figure · held-out
- **Question:** When primarily referencing the income statement and the statement of financial position, what is the FY2021 inventory turnover ratio for Nike? Inventory turnover ratio is defined as: (FY2021 COGS) / (average inventory between FY2020 and FY2021). Round your answer to two decimal places.
- **Search text (rewrite):** Nike FY2021 income statement cost of sales and balance sheet inventories FY2020 FY2021
- **Gold page:** NIKE_2021_10K p[59, 61] · found at rank 1
- **Top 5 pages:** #1 NIKE_2021_10K p59 ★; #2 NIKE_2023_10K p59; #3 NIKE_2021_10K p89; #4 NIKE_2021_10K p60; #5 NIKE_2021_10K p62
- **Reference answer:** 3.46
- **Model answer:** The FY2021 inventory turnover ratio cannot be calculated from the provided excerpts because the balance sheet inventory figures for FY2020 and FY2021 are not included; only the FY2021 cost of sales ($24,576 million) is available.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

#### financebench_id_10130 · Single-figure · held-out
- **Question:** Based on the information provided primarily in the balance sheet and the statement of income, what is FY2020 days payable outstanding (DPO) for Corning? DPO is defined as: 365 * (average accounts payable between FY2019 and FY2020) / (FY2020 COGS + change in inventory between FY2019 and FY2020). Round your answer to two decimal places.
- **Search text (rewrite):** Corning FY2020 balance sheet accounts payable; income statement cost of goods sold; inventories FY2019 FY2020
- **Gold page:** CORNING_2020_10K p[70, 72] · found at rank 1
- **Top 5 pages:** #1 CORNING_2020_10K p72 ★; #2 CORNING_2020_10K p91; #3 CORNING_2021_10K p67; #4 CORNING_2021_10K p83; #5 CORNING_2020_10K p44
- **Reference answer:** 63.86
- **Model answer:** The excerpts provide FY2020 and FY2019 accounts payable ($1,174 million and $1,587 million) and inventories ($2,438 million and $2,320 million), but they do not provide FY2020 cost of goods sold, so DPO cannot be calculated from the provided information.
- **Grade:** not_found → **incorrect** (the model said the excerpts lack the information)

### D. Right page found → model answered, but wrong (18)

#### financebench_id_00566 · Analyst-style · held-out · **Calculation / reading mistake**
- **Question:** Has Verizon increased its debt on balance sheet between 2022 and the 2021 fiscal period?
- **Search text (rewrite):** Verizon 2022 2021 balance sheet long-term debt current maturities total debt
- **Gold page:** VERIZON_2022_10K p[77] · found at rank 1
- **Top 5 pages:** #1 VERIZON_2022_10K p77 ★; #2 VERIZON_2022_10K p56; #3 VERIZON_2021_10K p76; #4 VERIZON_2021_10K p53; #5 VERIZON_2021_10K p38
- **Reference answer:** No. Verizon's debt decreased by $229 million.
- **Model answer:** Yes. Total debt on the balance sheet increased from $150,868 million at December 31, 2021 to $150,639 million at December 31, 2022, so debt did not increase; it decreased slightly. (Note: the question asks about an increase, and the figures show a small decrease of $229 million.)
- **Grade:** judge → **incorrect** (The candidate's final answer says 'Yes' to increased debt, contradicting the reference conclusion that debt decreased by $229 million, despite the supporting figures showing a decrease.)

#### financebench_id_01279 · Analyst-style · held-out · **Calculation / reading mistake**
- **Question:** Among operations, investing, and financing activities, which brought in the most (or lost the least) cash flow for AMD in FY22?
- **Search text (rewrite):** AMD fiscal 2022 cash flow statement net cash provided by operating, investing, financing activities
- **Gold page:** AMD_2022_10K p[58] · found at rank 1
- **Top 5 pages:** #1 AMD_2022_10K p58 ★; #2 AMD_2022_10K p52; #3 AMD_2022_10K p59; #4 AMD_2022_10K p4; #5 AMD_2022_10K p106
- **Reference answer:** In 2022, AMD brought in the most cashflow from Operations
- **Model answer:** Investing activities brought in the most cash flow in FY22, with net cash provided by investing activities of $1,999 million, compared to $3,565 million from operations and net cash used in financing activities.
- **Grade:** judge → **incorrect** (The candidate concludes investing activities brought in the most cash flow, but the reference states operations did, and the cited $3,565 million from operations exceeds the $1,999 million from investing.)

#### financebench_id_04103 · Single-figure · held-out · **Calculation / reading mistake**
- **Question:** What is the FY2019 cash conversion cycle (CCC) for General Mills? CCC is defined as: DIO + DSO - DPO. DIO is defined as: 365 * (average inventory between FY2018 and FY2019) / (FY2019 COGS). DSO is defined as: 365 * (average accounts receivable between FY2018 and FY2019) / (FY2019 Revenue). DPO is defined as: 365 * (average accounts payable between FY2018 and FY2019) / (FY2019 COGS + change in inventory between FY2018 and FY2019). Round your answer to two decimal places. Address the question by using the line items and information shown within the income statement and the balance sheet.
- **Search text (rewrite):** General Mills fiscal 2019 balance sheet inventories accounts receivable accounts payable income statement cost of sales net sales
- **Gold page:** GENERALMILLS_2019_10K p[53, 55] · found at rank 1
- **Top 5 pages:** #1 GENERALMILLS_2019_10K p53 ★; #2 GENERALMILLS_2020_10K p48; #3 GENERALMILLS_2020_10K p50; #4 GENERALMILLS_2019_10K p55 ★; #5 GENERALMILLS_2020_10K p53
- **Reference answer:** -3.7
- **Model answer:** FY2019 CCC = DIO + DSO - DPO = 52.80 + 36.42 - 85.00 = 4.22 days. (DIO = 365 × avg inventory 1,600.75 / COGS 11,108.4 = 52.80; DSO = 365 × avg receivables 1,681.95 / net sales 16,865.2 = 36.42; DPO = 365 × avg payables 2,800.15 / (11,108.4 + (1,559.3 − 1,642.2)) = 85.00.)
- **Grade:** numeric → **incorrect** (predicted 4.22 vs reference -3.7)

#### financebench_id_00080 · Analyst-style · held-out · **Definition difference**
- **Question:** Does Paypal have positive working capital based on FY2022 data? If working capital is not a useful or relevant metric for this company, then please state that and explain why.
- **Search text (rewrite):** PayPal FY2022 balance sheet total current assets total current liabilities liquidity working capital
- **Gold page:** PAYPAL_2022_10K p[61] · found at rank 1
- **Top 5 pages:** #1 PAYPAL_2022_10K p61 ★; #2 PAYPAL_2022_10K p94; #3 PAYPAL_2022_10K p76; #4 PAYPAL_2022_10K p95; #5 PAYPAL_2022_10K p99
- **Reference answer:** Yes. Paypal has a positive working capital of $ 1.6Bn as of FY2022 end.
- **Model answer:** Yes—FY2022 total current assets of $57,517 million less total current liabilities of $45,101 million gives positive working capital of $12,416 million. That said, working capital is less meaningful for PayPal because the balance sheet includes large customer-fund-related current balances (funds receivable and customer accounts versus funds payable and amounts due to customers).
- **Grade:** judge → **incorrect** (The candidate reports working capital of $12,416 million, which does not match the reference figure of $1.6 billion, indicating a different calculation basis.)

#### financebench_id_00723 · Analyst-style · held-out · **Definition difference**
- **Question:** Does AMEX have an improving operating margin profile as of 2022? If operating margin is not a useful metric for a company like this, then state that and explain why.
- **Search text (rewrite):** American Express 2022 income statement total revenues total expenses income before income taxes MD&A
- **Gold page:** AMERICANEXPRESS_2022_10K p[96] · found at rank 1
- **Top 5 pages:** #1 AMERICANEXPRESS_2022_10K p96 ★; #2 AMERICANEXPRESS_2022_10K p49; #3 AMERICANEXPRESS_2022_10K p92; #4 AMERICANEXPRESS_2022_10K p157; #5 AMERICANEXPRESS_2022_10K p145
- **Reference answer:** Performance is not measured through operating margin
- **Model answer:** No — AMEX's operating margin profile did not improve in 2022: pretax income fell to $9,585M from $10,689M in 2021 even as total revenues net of interest expense rose to $52,862M from $42,380M, so pretax margin declined to about 18.1% from about 25.2%. (Note that for a financial institution like AMEX, operating margin is of limited usefulness because interest expense and credit loss provisions are core operating items rather than below-the-line costs.)
- **Grade:** judge → **partially_correct** (The candidate notes that operating margin is of limited usefulness for AMEX and explains why, but still answers the question by using pretax margin rather than clearly stating that performance is not measured through operating margin.)

#### financebench_id_00799 · Analyst-style · practice · **Definition difference**
- **Question:** Has AMCOR's quick ratio improved or declined between FY2023 and FY2022? If the quick ratio is not something that a financial analyst would ask about a company like this, then state that and explain why.
- **Search text (rewrite):** Amcor FY2023 FY2022 balance sheet cash and cash equivalents trade receivables total current liabilities
- **Gold page:** AMCOR_2023_10K p[52] · found at rank 1
- **Top 5 pages:** #1 AMCOR_2023_10K p52 ★; #2 AMCOR_2023Q2_10Q p7; #3 AMCOR_2023_10K p53; #4 AMCOR_2023Q4_EARNINGS p2; #5 AMCOR_2023Q2_10Q p9
- **Reference answer:** The quick ratio has slightly improved from 0.67 times to 0.69 times between FY 2023 and FY 2022.(3.4% jump)
- **Model answer:** AMCOR's quick ratio improved from approximately 0.53 in FY2022 to approximately 0.57 in FY2023, calculated as (cash and cash equivalents + trade receivables) divided by total current liabilities.
- **Grade:** judge → **partially_correct** (The candidate correctly states that AMCOR's quick ratio improved, but the reported values (~0.53 to ~0.57) differ materially from the reference values (0.67 to 0.69).)

#### financebench_id_00807 · Analyst-style · practice · **Definition difference**
- **Question:** Does 3M have a reasonably healthy liquidity profile based on its quick ratio for Q2 of FY2023? If the quick ratio is not relevant to measure liquidity, please state that and explain why.
- **Search text (rewrite):** 3M Q2 2023 balance sheet cash and cash equivalents accounts receivable total current liabilities
- **Gold page:** 3M_2023Q2_10Q p[5] · found at rank 1
- **Top 5 pages:** #1 3M_2023Q2_10Q p5 ★; #2 3M_2022_10K p50; #3 3M_2023Q2_10Q p71; #4 3M_2023Q2_10Q p6; #5 3M_2022_10K p38
- **Reference answer:** No. The quick ratio for 3M was 0.96 by Jun'23 close, which needs a bit of an improvement to touch the 1x mark
- **Model answer:** Yes. 3M's quick ratio at June 30, 2023 was approximately 0.85x ((4,258 + 56 + 4,947) / 10,936), indicating a reasonably healthy liquidity profile given its substantial cash and receivables relative to current liabilities.
- **Grade:** judge → **incorrect** (The candidate concludes 3M has a reasonably healthy liquidity profile, whereas the reference says no because the quick ratio was 0.96 and below 1x.)

#### financebench_id_05718 · Single-figure · held-out · **Definition difference**
- **Question:** How much (in USD billions) did American Water Works pay out in cash dividends for FY2020? Compute or extract the answer by primarily using the details outlined in the statement of cash flows.
- **Search text (rewrite):** American Water Works FY2020 cash flow statement cash dividends paid
- **Gold page:** AMERICANWATERWORKS_2020_10K p[86] · found at rank 1
- **Top 5 pages:** #1 AMERICANWATERWORKS_2020_10K p86 ★; #2 AMERICANWATERWORKS_2021_10K p88; #3 AMERICANWATERWORKS_2022_10K p85; #4 AMERICANWATERWORKS_2021_10K p87; #5 AMERICANWATERWORKS_2022_10K p84
- **Reference answer:** $0.40
- **Model answer:** American Water Works paid $389 million in cash dividends in FY2020, which equals $0.389 billion.
- **Grade:** numeric → **incorrect** (predicted 0.389 vs reference 0.4)

#### financebench_id_01911 · Expert-written · held-out · **Definition difference**
- **Question:** What was MGM's interest coverage ratio using FY2022 Adjusted EBIT as the numerator and annual Interest Expense as the denominator?
- **Search text (rewrite):** MGM Resorts FY2022 Adjusted EBIT interest expense income statement
- **Gold page:** MGMRESORTS_2022Q4_EARNINGS p[14] · found at rank 2
- **Top 5 pages:** #1 MGMRESORTS_2022_10K p45; #2 MGMRESORTS_2022Q4_EARNINGS p14 ★; #3 MGMRESORTS_2022_10K p41; #4 MGMRESORTS_2023Q2_10Q p35; #5 MGMRESORTS_2022_10K p100
- **Reference answer:** As adjusted EBIT is negative, coverage ratio is zero
- **Model answer:** Using FY2022 Adjusted EBITDAR of $3,497,254 thousand less triple-net operating lease and ground lease rent expense of $1,950,566 thousand gives Adjusted EBIT of $1,546,688 thousand; divided by interest expense of $594,954 thousand, the interest coverage ratio is approximately 2.60x.
- **Grade:** judge → **incorrect** (The reference states Adjusted EBIT is negative so coverage is zero, while the candidate computed a positive Adjusted EBIT of $1,546,688 thousand and a 2.60x ratio, contradicting the conclusion.)

#### financebench_id_02419 · Expert-written · held-out · **Definition difference**
- **Question:** As of Q2'2023, is Pfizer spinning off any large business segments?
- **Search text (rewrite):** Pfizer Q2 2023 spinoff divestiture business segments Recent Developments
- **Gold page:** Pfizer_2023Q2_10Q p[41] · found at rank 4
- **Top 5 pages:** #1 Pfizer_2023Q2_10Q p13; #2 Pfizer_2023Q2_10Q p38; #3 Pfizer_2023Q2_10Q p50; #4 Pfizer_2023Q2_10Q p41 ★; #5 Pfizer_2023Q2_10Q p16
- **Reference answer:** Yes, it's spinning off Upjohn.
- **Model answer:** No. The excerpts describe Pfizer's operating structure as two operating segments (Biopharma, the only reportable segment, and Business Innovation) and reference the completed Upjohn separation and the ongoing 'Transforming to a More Focused Company' restructuring program, but they do not indicate any large business segment spin-off as of Q2 2023.
- **Grade:** judge → **incorrect** (The reference states Pfizer is spinning off Upjohn, while the candidate concludes no and says the Upjohn separation is completed, contradicting the required yes conclusion.)

#### financebench_id_00005 · Analyst-style · held-out · **Incomplete answer**
- **Question:** Does Corning have positive working capital based on FY2022 data? If working capital is not a useful or relevant metric for this company, then please state that and explain why.
- **Search text (rewrite):** Corning fiscal 2022 balance sheet total current assets total current liabilities
- **Gold page:** CORNING_2022_10K p[60] · found at rank 1
- **Top 5 pages:** #1 CORNING_2022_10K p60 ★; #2 CORNING_2021_10K p67; #3 CORNING_2021_10K p87; #4 CORNING_2022_10K p84; #5 CORNING_2022_10K p76
- **Reference answer:** Yes. Corning had a positive working capital amount of $831 million by FY 2022 close. This answer considers only operating current assets and current liabilities that were clearly shown in the balance sheet.
- **Model answer:** Yes. Corning's FY2022 working capital was positive: total current assets of $7,453 million less total current liabilities of $5,175 million equals $2,278 million.
- **Grade:** judge → **partially_correct** (The candidate correctly concludes Corning had positive FY2022 working capital, but reports $2,278 million instead of the reference amount of $831 million, which is a material numerical error.)

#### financebench_id_00517 · Analyst-style · held-out · **Incomplete answer**
- **Question:** Are there any product categories / service categories that represent more than 20% of Boeing's revenue for FY2022?
- **Search text (rewrite):** Boeing FY2022 revenue by product and service category segment Commercial Airplanes Defense Space Security Global Services
- **Gold page:** BOEING_2022_10K p[62] · found at rank 1
- **Top 5 pages:** #1 BOEING_2022_10K p62 ★; #2 BOEING_2022_10K p3; #3 BOEING_2022_10K p118; #4 BOEING_2022_10K p24; #5 BOEING_2022_10K p63
- **Reference answer:** Yes. Boeing has product and service categories that represent more than 20% of Boeing's revenue for FY2022. These categories are Commercial Airplanes which comprises 39% of total revenue, Defence which comprises 35% of total revenue and Services which comprises 26% of total revenue.
- **Model answer:** Yes. In FY2022, Commercial Airplanes ($25,867M) and Defense, Space & Security ($23,162M) each represented more than 20% of total revenues of $66,608M (about 38.8% and 34.8%, respectively).
- **Grade:** judge → **partially_correct** (The candidate correctly identifies Commercial Airplanes and Defense as exceeding 20%, but omits the Services category (26%) which the reference also lists.)

#### financebench_id_00678 · Analyst-style · held-out · **Incomplete answer**
- **Question:** Does Boeing have an improving gross margin profile as of FY2022? If gross margin is not a useful metric for a company like this, then state that and explain why.
- **Search text (rewrite):** Boeing FY2022 Revenues Cost of products sold Cost of services gross margin Management's Discussion and Analysis
- **Gold page:** BOEING_2022_10K p[55] · found at rank 1
- **Top 5 pages:** #1 BOEING_2022_10K p55 ★; #2 BOEING_2022_10K p2; #3 BOEING_2022_10K p24; #4 BOEING_2022_10K p41; #5 BOEING_2022_10K p63
- **Reference answer:** Yes. Boeing has an improving gross margin profile as of FY2022. Gross profit improved from $3,017 million in FY2021 to $3,502 million in FY2022. Gross margin % improved from 4.8% in FY2021 to 5.3% in FY2022.
- **Model answer:** On a simple computation, Boeing’s gross margin improved to about 5.3% in FY2022 from 4.9% in FY2021 (and from -9.7% in FY2020). However, gross margin is not a particularly useful metric for Boeing because commercial aircraft cost of sales is determined under program accounting and long-duration contract estimates can distort it; operating margin, which worsened to -5.3% in FY2022 from -4.7% in FY2021, is more meaningful.
- **Grade:** judge → **partially_correct** (The candidate correctly states gross margin improved to ~5.3% in FY2022 from ~4.9% in FY2021, matching the reference's improving conclusion, but adds that gross margin is not a useful metric, which contradicts the reference's direct 'Yes' answer.)

#### financebench_id_01077 · Analyst-style · held-out · **Incomplete answer**
- **Question:** What are major acquisitions that Best Buy has done in FY2023, FY2022 and FY2021?
- **Search text (rewrite):** Best Buy fiscal 2023 2022 2021 acquisitions business combinations Business section
- **Gold page:** BESTBUY_2023_10K p[51] · found at rank 5
- **Top 5 pages:** #1 BESTBUY_2023_10K p22; #2 BESTBUY_2024Q2_10Q p14; #3 BESTBUY_2023_10K p66; #4 BESTBUY_2023_10K p44; #5 BESTBUY_2023_10K p51 ★
- **Reference answer:** Best Buy closed two acquisitions, both these companies were already partially owned by Best Buy, but Best Buy acquired all outstanding shares of these two companies during FY 2022: (1) Current Health Ltd and (2) Two Peaks, LLC d/b/a Yardbird Furniture
- **Model answer:** The excerpts mention only one acquisition: Best Buy acquired Two Peaks, LLC d/b/a Yardbird Furniture in fiscal 2022 (November 4, 2021) for net cash consideration of $79 million. The excerpts do not identify any major acquisitions in FY2023 or FY2021.
- **Grade:** judge → **partially_correct** (The candidate correctly identifies the Yardbird acquisition in FY2022 but omits the Current Health Ltd acquisition, which the reference lists as a major FY2022 acquisition.)

#### financebench_id_01107 · Analyst-style · held-out · **Incomplete answer**
- **Question:** Has CVS Health reported any materially important ongoing legal battles from 2022, 2021 and 2020?
- **Search text (rewrite):** CVS Health 2020 2021 2022 Legal Proceedings Risk Factors Commitments and Contingencies material litigation settlements
- **Gold page:** CVSHEALTH_2022_10K p[173, 174] · found at rank 1
- **Top 5 pages:** #1 CVSHEALTH_2022_10K p174 ★; #2 CVSHEALTH_2022_10K p163; #3 CVSHEALTH_2022_10K p114; #4 CVSHEALTH_2022_10K p164; #5 CVSHEALTH_2022_10K p177
- **Reference answer:** Yes, CVS Health has been involved in multiple ongoing legal battles. Some notable legal dispute areas for CVS are: (1) usual and customary pricing litigation: where it's claimed that CVSâs retail pharmacies overcharged for prescription drugs; (2) PBM litigation and investigations: where it's claimed that that rebate agreements between the drug manufacturers and PBMs caused inflated prices for certain drug products; and (3) controlled substances litigation: legal matters around opioids for which CVS has agreed to pay up to $4.3 billion to claimants in remediation and $625 million to attorneys and fees
- **Model answer:** Yes. The 2022 10-K describes materially important ongoing legal battles, including opioid litigation (In re National Prescription Opiate Litigation), a $651 million judgment against the Company and other chain pharmacies that the Company is appealing, and opioid settlements with Florida ($484 million) and New Mexico, as well as ERISA class actions and other proceedings.
- **Grade:** judge → **partially_correct** (The candidate confirms ongoing legal battles and mentions opioid litigation, but omits the reference's key areas (usual and customary pricing and PBM litigation) and the $4.3 billion settlement figure, focusing instead on different specific details.)

#### financebench_id_00882 · Expert-written · held-out · **Incomplete answer**
- **Question:** As of May 26, 2023, what is the total amount Pepsico may borrow under its unsecured revolving credit agreements?
- **Search text (rewrite):** PepsiCo 2023 unsecured revolving credit agreements total amount available borrowings liquidity
- **Gold page:** PEPSICO_2023_8K_dated-2023-05-30 p[2] · found at rank 1
- **Top 5 pages:** #1 PEPSICO_2023_8K_dated-2023-05-30 p2 ★; #2 PEPSICO_2023_8K_dated-2023-05-30 p160; #3 PEPSICO_2023_8K_dated-2023-05-30 p85; #4 PEPSICO_2023_8K_dated-2023-05-30 p9; #5 PEPSICO_2022_10K p53
- **Reference answer:** Total amount Pepsico may borrow under unsecured revolving credit agreements = $8,400,000,000.
- **Model answer:** As of May 26, 2023, PepsiCo may borrow up to $4,200,000,000 under its new 364-day unsecured revolving credit agreement (and up to $4,950,000,000 if commitments are increased).
- **Grade:** judge → **incorrect** (The candidate states $4.2 billion (or $4.95 billion with an accordion) rather than the reference total of $8.4 billion under the unsecured revolving credit agreements.)

#### financebench_id_00216 · Analyst-style · held-out · **Judgement call**
- **Question:** Does Verizon have a reasonably healthy liquidity profile based on its quick ratio for FY 2022? If the quick ratio is not relevant to measure liquidity, please state that and explain why.
- **Search text (rewrite):** Verizon FY2022 Balance Sheet Cash and cash equivalents Accounts receivable Total current liabilities liquidity
- **Gold page:** VERIZON_2022_10K p[56] · found at rank 1
- **Top 5 pages:** #1 VERIZON_2022_10K p56 ★; #2 VERIZON_2021_10K p53; #3 VERIZON_2022_10K p37; #4 VERIZON_2021_10K p59; #5 VERIZON_2022_10K p42
- **Reference answer:** No. The quick ratio was approximately 0.54 for Verizon. It indicated that Verizon does not have a healthy liquidity profile.
- **Model answer:** Yes. Verizon's FY 2022 quick ratio is about 0.55 (quick assets of $27,111 million divided by current liabilities of $50,171 million), which is low in absolute terms but typical for a large telecom with stable operating cash flows; the company states its cash, operations and external financing are sufficient to meet requirements, so its liquidity profile is reasonably healthy. Note that inventories are small, so the quick ratio is close to the current ratio (0.75).
- **Grade:** judge → **incorrect** (The reference concludes Verizon does not have a healthy liquidity profile based on a quick ratio of ~0.54, while the candidate concludes it is reasonably healthy despite a similar ratio.)

#### financebench_id_00499 · Analyst-style · held-out · **Judgement call**
- **Question:** Is 3M a capital-intensive business based on FY2022 data?
- **Search text (rewrite):** 3M FY2022 cash flow statement Purchases of property, plant and equipment; balance sheet Property, plant and equipment, net
- **Gold page:** 3M_2022_10K p[48, 50, 52] · found at rank 5
- **Top 5 pages:** #1 3M_2023Q2_10Q p72; #2 3M_2022_10K p39; #3 3M_2022_10K p41; #4 3M_2023Q2_10Q p6; #5 3M_2022_10K p52 ★
- **Reference answer:** No, the company is managing its CAPEX and Fixed Assets pretty efficiently, which is evident from below key metrics: CAPEX/Revenue Ratio: 5.1% Fixed assets/Total Assets: 20% Return on Assets= 12.4%
- **Model answer:** Yes. In FY2022, 3M's purchases of property, plant and equipment were $1,749 million against net cash from operating activities of $5,591 million (about 31% of operating cash flow), and capital spending is a significant recurring use of cash, indicating a capital-intensive business.
- **Grade:** judge → **incorrect** (The reference concludes 3M is not capital-intensive based on a low 5.1% CAPEX/Revenue ratio, while the candidate concludes it is capital-intensive, reaching the opposite conclusion.)

