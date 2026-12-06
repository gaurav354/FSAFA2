# Credit Analyst Solvency Dashboard — User Manual

**Who is it for?** A credit analyst deciding whether credit can be extended to a listed Indian (non-financial) company.
**What does it answer?** How solvent is the company (short and long term)? Is it drifting towards distress? Can its earnings be trusted? How much debt can its cash flows carry? Is a specific loan (amount and tenor) serviceable?

---

## 1. Quick start
1. In the sidebar, type a company name or NSE symbol under **Company** and pick it from **Matching companies**.
2. Wait a few seconds while live statements are fetched from Yahoo Finance. No files are needed.
3. Read the **Solvency Health Index (SHI)** and the **KPI cards**, then the Watch-list and Strengths on the **Overview** tab.
4. Use **Debt Sizing**, **Scenario Analysis**, **Sensitivity Analysis** and **Loan Wizard** for the lending decision.

Every section has a **Guide** (ⓘ) button beside its title. Click it for the purpose, how to use the section, the basis of prefilled values, the method and how to interpret results. Click outside the box (or press Esc) to close it.

## 2. Sidebar
- **Company:** search by name or symbol. If a company is not listed, choose *Use “XYZ” as NSE symbol*.
- **Analysis settings – Threshold profile:** *General*, or *Capital-intensive* (utilities, power, infrastructure, telecom) which uses the S&P low-volatility leverage tables and indicative (labelled) relaxations for current ratio and interest coverage. Lecture-derived and model cut-offs are never relaxed.
- **Data – Upload NSE XML filings (optional):** upload two consecutive consolidated integrated-filing XML files to override Yahoo with filing-grade figures. NSE: nseindia.com → Companies Listing → Financial Results → Consolidated, Annual → Integrated Filing (Financials) XBRL link; repeat for the prior year.
- **Market capitalisation override:** use only if the live market cap fails (needed for Altman Z).
- **Refresh live data** clears cached data. **Download user manual** saves this guide.

## 3. Overview tab
- **Header:** company, ticker, financial year, data source, reporting basis, refresh time.
- **SHI gauge and pillar scores:** SHI is 0–100 and is an internally developed analytical score, not a credit rating; its internal bands are **Weak < 40, Moderate 40–75, Strong ≥ 75**. Click **Details** for every weight, score and contribution.
- **KPI cards:** Altman Z″, Ohlson probability of distress, cash-flow accrual ratio, debt/equity, interest coverage, ROCE, and basic and diluted EPS (₹ per share).
- **Sections:** 1 Solvency (short term then long term) · 2 Distress scores · 3 Benford screen · 4 Earnings quality · 5 Profitability and DuPont.
- **Each metric row:** the value, a one- or two-word classification badge that is specific to the metric (for example *Distress Zone*, *Highly Leveraged*, *Low Risk*, *Close*), and the numerical range of every category underneath, with the current one highlighted. **Info** (ⓘ) shows ten sections: purpose, formula, substituted calculation, classification methodology, complete ranges, interpretation, lecture reference (title and PDF page), external APA citations, sector considerations and limitations. **Limits** (⚙) opens the boundary editor.
- Colours follow the metric’s own classification: red = distress, orange = borderline, olive = acceptable, green = favourable, slate = a break-even test passed (not a comfort level), blue/violet/purple = statistical conformity (Benford), grey = *Not Rated* or not available. A text label always accompanies the colour.
- **Not Rated** means no defensible universal band exists (for example debt/equity, ROCE, ROE, the NOA-based accrual ratios and the DuPont components); the value is shown with its internal scoring anchors only.
- **Watch-list:** *Distress indicators*, *Borderline indicators*, *Requires investigation* (Benford flags and unavailable data), *Satisfactory / acceptable* and *Favourable indicators*, each using the metric’s own terminology.

### 3.1 Custom boundaries (⚙)
Each rated metric has its own number of categories (two to six). **Limits** shows one input per boundary (for example the three boundaries of the Sloan ratio, or the two of Altman Z″), the source cut-offs and their basis (lecture-derived, original model, rating-agency, indicative). Boundaries must be strictly ascending, so intervals can never overlap or leave gaps; invalid input is rejected and the source defaults stay in force. A value exactly on a boundary joins the category stated in the metric’s Info (the lecture’s or source’s own convention). For *Not Rated* metrics the two inputs set only the internal SHI scoring anchors. Custom values update the badge, score and SHI immediately, are kept per company and profile, are tagged **CUSTOM**, and **Restore defaults** returns to the source values. The source cut-offs always stay visible and unchanged next to an override.

### 3.2 Benford first-digit screen
- **What is tested:** leading digits of leaf-level rupee line items only. Totals and roll-ups (total assets, current assets, gross profit, EBITDA, net income, free cash flow, working capital), reconciliation lines and non-currency fields (share counts, ratios, per-share figures) are excluded. Different labels for the same economic item are counted once per period (first available alias).
- **Periods:** quarterly statements where the source provides them; annual statements only for years that end before the quarterly window, so no period is counted twice. Nothing is duplicated or invented.
- **Shown:** valid observations (N), periods covered and date range, accounting concepts, number of excluded items, KS statistic vs the 1.36/√N cut-off, MAD and chi-square.
- **Two separate tests:** the **KS** test is compared with its statistical cut-off (labels *Within Cut-off* / *Exceeds Cut-off*); **MAD** uses Nigrini’s conformity classes (*Close*, *Acceptable*, *Marginal*, *Non-conformity*). They answer different questions and can disagree.
- **Chart:** observed frequency (percentage printed on each bar) against the Benford expectation (red line).
- **Caution:** if N < 100 a warning appears and the test is left out of the SHI. Benford analysis is an anomaly screen, **not proof of fraud or manipulation**.
- **Download Benford data (Excel):** summary, methodology, digit analysis, every observation used, and every excluded item with the reason.

### 3.3 Earnings quality and adjusted CFI
Ratios: Sloan, balance-sheet accrual and cash-flow accrual. Cash-flow accrual = [net income − (CFO + CFI)] ÷ average net operating assets, with CFI signed (outflows negative).
Reported CFI can include movements in liquid funds, fixed deposits and marketable securities. Open **Cash-flow accrual: adjusted CFI** and enter the net treasury-investment flow (outflow negative, redemption positive). CFI then becomes *operating capex & M&A CFI* = reported CFI − treasury flow, the ratio is labelled **(adjusted)**, and a reconciliation of reported and adjusted CFI is shown. The data sources do not separate treasury and strategic investments reliably, so **no adjustment is made unless you enter one**.

### 3.4 EPS
Reported basic and diluted EPS (₹ per share) are shown with the period. If the source provides none, EPS is *calculated* as net income to ordinary shareholders ÷ weighted-average shares and labelled as calculated. Closing shares are never used. If neither is possible the card shows N/A with the reason.

## 4. Debt Sizing tab
Finds the maximum debt the cash flows can carry under your covenants.
1. **CFO source:** *Company-reported* or *Enter manually* (₹ crore). A manual value overrides the reported CFO for the whole dashboard (all ratios, schedules and the SHI recalculate); a banner shows the reported figure for comparison.
2. **Interest rate** (prefilled: latest finance cost ÷ average borrowings, or an 8% default if unavailable), **DSCR covenant** (required), **ICR covenant** (optional) – covenants start blank.
3. **CFADS table:** enter cash flow available for debt service for t = 1…n, or click *Prefill* (CFO used × (1 + growth)^t; growth defaults to 5%). Use the **＋** row to add periods.
4. Results: optimum debt, comparison with existing borrowings, the **binding constraint**, the repayment schedule and a chart.
A note under each input says whether the value is **Reported**, **Calculated**, an **Assumption** or **Manual**.

## 5. Scenario Analysis tab
Edit the shock table (revenue %, EBITDA margin in percentage points, interest rate in basis points, working-capital hit as % of CFO). The base is the latest reported year. The shocks are illustrative assumptions, not forecasts. Each scenario recomputes DSCR, ICR, net debt/EBITDA, Altman Z″, Ohlson probability and the SHI.

## 6. Sensitivity Analysis tab
- **Heat map:** the chosen output for combinations of **EBITDA change (% versus the latest year, revenue unchanged)** and **interest-rate shock (basis points on borrowings)**.
- **Tornado chart:** change in SHI points when one assumption is shocked alone (revenue ±10%, EBITDA margin ±2 percentage points, rate +200/−100 bps, working-capital hit 20%/none). Red = downside, green = upside; longer bars matter more.

## 7. Loan Wizard tab
1. Enter amount, tenure, rate and CFADS growth. Amount (₹1,000 cr) and tenure (7 years) are placeholders; the rate is calculated from reported data; growth (3%) is an assumption.
2. Enter your covenants (minimum DSCR, minimum ICR, maximum net debt/EBITDA).
3. Check **existing principal due per year** (prefilled as reported borrowings ÷ 10 – an assumption, replace it with the actual maturity schedule).
4. The **result panel** appears directly under the inputs: **green = acceptable, amber = constrained, red = not supported**, with the maximum supportable loan, requested amount, binding constraint, pro-forma DSCR/ICR/leverage and year-1 debt-service headroom. Below it: the pass/fail checks and the maximum loan allowed by each covenant.

## 8. Metric guide and classification reference
The table below is generated from the same configuration the dashboard uses (`core.py`), so labels and ranges always match the app. **Basis** says where a classification comes from: *Lecture-derived* (Financial Statement Analysis – Forensic Auditing, Term V MBA, with PDF page in each Info), *Original academic model*, *Rating-agency methodology*, *Academic benchmark*, *Indian banking norm (indicative)*, *Indicative analyst benchmark*, *Definitional break-even* or *Statistical test*. Labels are listed from the lowest value to the highest. Boundary rules (which side an exact boundary value joins) are stated in each Info.

<!-- CLASS-TABLE:START -->
| Metric | Direction | Classification (General profile) | Capital-intensive profile | Basis | Source |
|---|---|---|---|---|---|
| Current Ratio | higher is better | Weak < 1.00x; Marginal 1.00x – 1.33x; Adequate ≥ 1.33x | Weak < 0.80x; Marginal 0.80x – 1.20x; Adequate ≥ 1.20x | Indian banking norm (indicative) (Capital-intensive: Indicative analyst benchmark) | Tandon Committee second method of lending (1.33x); 1.00x break-even |
| Time-Adjusted Current Ratio | higher is better | Shortfall < 1.00x; Covered ≥ 1.00x | same | Definitional break-even | Break-even of weighted realisable assets vs current liabilities; weights 100/80/40% from lecture |
| Operating Cash Flow Ratio | higher is better | Not Rated (scoring anchors 0.20x / 0.50x) | scoring anchors 0.15x / 0.35x | Internal scoring anchors – not a classification | – |
| Defensive Interval Ratio (days) | higher is better | Not Rated (scoring anchors 60 d / 120 d) | same | Internal scoring anchors – not a classification | – |
| Cash Conversion Efficiency | higher is better | Major Concern < 40.0%; Weak 40.0% – 60.0%; Acceptable 60.0% – 80.0%; Strong 80.0% – 100.0%; Outstanding > 100.0% | same | Lecture-derived | Lecture: Sessions 3 & 4, PDF p.36 (CCE interpretation table) |
| DSCR | higher is better | Insufficient < 1.00x; Sufficient ≥ 1.00x | same | Lecture-derived | Lecture: Sessions 5 & 6, PDF p.25 (“DSCR below 1 means CFADS is insufficient”) |
| Interest Coverage (ICR) | higher is better | Distressed ≤ 1.25x; Speculative 1.25x – 2.50x; Investment Grade > 2.50x | Distressed ≤ 1.00x; Speculative 1.00x – 2.00x; Investment Grade > 2.00x | Academic benchmark (Capital-intensive: Indicative analyst benchmark) | Damodaran synthetic-rating table (EBIT ÷ interest, large non-financial firms, Jan 2017 page) |
| Net Debt / EBITDA | lower is better | Minimal < 1.50x; Modest 1.50x – 2.00x; Intermediate 2.00x – 3.00x; Significant 3.00x – 4.00x; Aggressive 4.00x – 5.00x; Highly Leveraged > 5.00x | Minimal < 2.00x; Modest 2.00x – 3.00x; Intermediate 3.00x – 4.00x; Significant 4.00x – 5.00x; Aggressive 5.00x – 6.00x; Highly Leveraged > 6.00x | Rating-agency methodology | S&P Corporate Methodology (2013, rep. 2019), Table 17 standard volatility, Debt/EBITDA |
| Debt / Equity | lower is better | Not Rated (scoring anchors 2.00x / 1.00x) | scoring anchors 3.00x / 1.50x | Internal scoring anchors – not a classification | – |
| FFO / Total Debt | higher is better | Highly Leveraged < 12.0%; Aggressive 12.0% – 20.0%; Significant 20.0% – 30.0%; Intermediate 30.0% – 45.0%; Modest 45.0% – 60.0%; Minimal ≥ 60.0% | Highly Leveraged < 6.0%; Aggressive 6.0% – 9.0%; Significant 9.0% – 13.0%; Intermediate 13.0% – 23.0%; Modest 23.0% – 35.0%; Minimal ≥ 35.0% | Rating-agency methodology | S&P Corporate Methodology (2013, rep. 2019), Table 17 standard volatility, FFO/debt |
| Altman Z″ (emerging / non-mfg) | higher is better | Distress Zone < 1.10; Grey Zone 1.10 – 2.60; Safe Zone > 2.60 | same | Lecture-derived | Lecture: Sessions 7 & 8, PDF p.55 (Altman Z″ zones) |
| Altman Z (listed manufacturer) | higher is better | Distress Zone < 1.81; Grey Zone 1.81 – 2.99; Safe Zone > 2.99 | same | Lecture-derived | Lecture: Sessions 7 & 8, PDF p.53 (Altman Z zones) |
| Ohlson O-Score → P(distress) | lower is better | Not Flagged ≤ 50.0%; Distress > 50.0% | same | Lecture-derived | Lecture: Sessions 9 & 10, PDF p.5 (“larger than 0.5 suggests default within two years”) |
| Sloan Ratio (TATA) | lower is better | Low Risk ≤ 5.0%; Moderate 5.0% – 10.0%; High Risk 10.0% – 20.0%; Very High > 20.0% | same | Lecture-derived | Lecture: Sessions 7 & 8, PDF p.3 (Sloan ratio range / risk level) |
| Balance-Sheet Accrual Ratio | lower is better | Not Rated (scoring anchors 10.0% / 5.0%) | same | Internal scoring anchors – not a classification | – |
| Cash-Flow Accrual Ratio | lower is better | Not Rated (scoring anchors 15.0% / 5.0%) | same | Internal scoring anchors – not a classification | – |
| Benford KS ÷ cut-off | lower is better | Within Cut-off ≤ 1.00; Exceeds Cut-off > 1.00 | same | Lecture-derived | Lecture: Sessions 9 & 10, PDF p.29 (KS and cut-off 1.36/√N) |
| Benford MAD (conformity) | lower is better | Close ≤ 0.006; Acceptable 0.006 – 0.012; Marginal 0.012 – 0.015; Non-conformity > 0.015 | same | Statistical test | Nigrini (2012), first-digit MAD conformity ranges |
| PAT Growth (YoY) | higher is better | Declining < 0.0%; Growing ≥ 0.0% | same | Definitional break-even | Sign of year-on-year change |
| PAT Margin | higher is better | Loss < 0.0%; Profit ≥ 0.0% | same | Definitional break-even | Break-even of net profit |
| ROCE | higher is better | Not Rated (scoring anchors 8.0% / 15.0%) | scoring anchors 7.0% / 12.0% | Internal scoring anchors – not a classification | – |
| EPS Growth (YoY) | higher is better | Declining < 0.0%; Growing ≥ 0.0% | same | Definitional break-even | Sign of year-on-year change |
| ROE (DuPont) | higher is better | Not Rated (scoring anchors 8.0% / 15.0%) | same | Internal scoring anchors – not a classification | – |
| Tax burden (PAT ÷ PBT) | higher is better | Not Rated (scoring anchors 0.60x / 0.70x) | same | Internal scoring anchors – not a classification | – |
| Interest burden (PBT ÷ EBIT) | higher is better | Not Rated (scoring anchors 0.60x / 0.85x) | same | Internal scoring anchors – not a classification | – |
| EBIT margin | higher is better | Not Rated (scoring anchors 8.0% / 15.0%) | scoring anchors 15.0% / 30.0% | Internal scoring anchors – not a classification | – |
| Asset turnover | higher is better | Not Rated (scoring anchors 0.30x / 0.80x) | scoring anchors 0.20x / 0.40x | Internal scoring anchors – not a classification | – |
| Equity multiplier | lower is better | Not Rated (scoring anchors 4.00x / 2.50x) | scoring anchors 5.00x / 3.00x | Internal scoring anchors – not a classification | – |
<!-- CLASS-TABLE:END -->

**How the SHI uses classifications.** Classification labels never feed the SHI directly. Each metric is scored 0–100 by linear interpolation: the first and last boundaries map to 40 and 75, single-boundary tests map to 50, and the worst/best end-points to 0 and 100, so a metric with more categories does not receive a higher or lower score range. Break-even classifications (time-adjusted current ratio, PAT margin, growth) and Not Rated metrics are scored from fixed or editable internal anchors. Pillar weights are unchanged (long-term solvency 25, distress 25, earnings quality 20, short-term solvency 15, profitability 15).

**Notes on specific metrics**
- **Altman Z, Z″:** each model keeps its own zones; they are never mixed.
- **Ohlson:** the probability comes from the original logit; the dashboard classification adopts the lecture’s 50% reading. The original paper’s own cut-off was much lower and neither is calibrated for Indian companies, so *Not Flagged* is not a clean bill of health.
- **DSCR:** only the lecture’s 1.00x break-even is classified; the lender’s required DSCR (covenant) is lender-specific and is tested in Debt Sizing and the Loan Wizard.
- **Net debt/EBITDA, FFO/debt:** S&P financial-risk ranges (standard volatility for General; low volatility for Capital-intensive). Dashboard definitions of debt, EBITDA and FFO are simpler than S&P’s adjusted measures, so treat the badge as indicative.
- **Interest coverage:** collapsed from Damodaran’s synthetic-rating table (US large firms); not an actual rating.

### References (APA 7)
Lecture material: *Financial Statement Analysis – Forensic Auditing (Term V MBA)*, Sessions 1–2, 3–4, 5–6, 7–8, 9–10, 11–12, 15–16, 17–19 and 20 (page numbers are given in each metric’s Info).

<!-- REFS:START -->
- Altman, E. I. (1968). Financial ratios, discriminant analysis and the prediction of corporate bankruptcy. *The Journal of Finance, 23*(4), 589–609. https://doi.org/10.1111/j.1540-6261.1968.tb00843.x
- Altman, E. I. (2005). An emerging market credit scoring system for corporate bonds. *Emerging Markets Review, 6*(4), 311–323. https://doi.org/10.1016/j.ememar.2005.09.007
- Ohlson, J. A. (1980). Financial ratios and the probabilistic prediction of bankruptcy. *Journal of Accounting Research, 18*(1), 109–131. https://doi.org/10.2307/2490395
- Sloan, R. G. (1996). Do stock prices fully reflect information in accruals and cash flows about future earnings? *The Accounting Review, 71*(3), 289–315.
- Hribar, P., & Collins, D. W. (2002). Errors in estimating accruals: Implications for empirical research. *Journal of Accounting Research, 40*(1), 105–134. https://doi.org/10.1111/1475-679X.00041
- Richardson, S. A., Sloan, R. G., Soliman, M. T., & Tuna, İ. (2005). Accrual reliability, earnings persistence and stock prices. *Journal of Accounting and Economics, 39*(3), 437–485. https://doi.org/10.1016/j.jacceco.2005.04.005
- Nigrini, M. J. (2012). *Benford’s law: Applications for forensic accounting, auditing, and fraud detection*. John Wiley & Sons. (ISBN 978-1-118-15285-0)
- S&P Global Ratings. (2019). *Corporate methodology* (Criteria | Corporates | General; first published 19 November 2013, republished 1 July 2019), Tables 17–19. https://www.maalot.co.il/Publications/MT20190703113602.PDF
- S&P Global Ratings. (2021, February 19). *How we rate nonfinancial corporate entities*. https://www.spglobal.com/content/dam/spglobal/ratings/en/documents/pdfs/how-we-rate-nonfinancial-corporate-entities.pdf
- Damodaran, A. (2017). *Ratings, interest coverage ratios and default spread* [Data table, dated January 2017]. NYU Stern School of Business. https://pages.stern.nyu.edu/adamodar/New_Home_Page/datafile/ratinglarge.htm
- MBAKnol. (n.d.). *Tandon Committee report on working capital: Norms and recommendations*. https://mbaknol.com/business-finance/tandon-committee-report-on-working-capital-norms-and-recommendations (secondary summary of the Reserve Bank of India’s Tandon Committee, 1975; the primary report was not retrieved).
<!-- REFS:END -->

## 9. Limitations
- Yahoo Finance data can be incomplete or differ slightly from NSE filings; unavailable metrics show *N/A* and the SHI re-weights the rest. Use the XML override for filing-grade work.
- The SHI and its weights are an internally developed analytical score, not an externally validated rating, and have not been back-tested against defaults. Classification cut-offs come from the sources shown in each Info; indicative and capital-intensive values are labelled as such and are not academic standards.
- DOIs and URLs in the references were checked where retrievable in the build session; spot-check them before formal submission.
- Benford and accrual ratios are screening tools, not proof of manipulation.
- DSCR uses gross repayments, which understates coverage for firms that routinely refinance.
- Yahoo usually provides only a few quarters of data, so the Benford sample may be small (a warning is shown).
- The tool supports, and does not replace, credit judgement. It is not designed for banks, NBFCs or insurers.

## 10. Troubleshooting
- *Live data could not be fetched:* press **Refresh live data**, try another company, or upload two NSE XML files.
- *A metric shows N/A:* the source did not report an input; open its ⓘ to see which.
- *Debt Sizing / Loan Wizard show only a prompt:* covenant boxes are intentionally blank; fill them in.
- *A section shows “could not be displayed”:* open **Technical details** inside it and share the text when asking for help.
