# Credit Analyst Solvency Dashboard — User Manual

**Who is it for?** A credit analyst deciding whether credit can be extended to a listed Indian (non-financial) company.
**What does it answer?** How solvent is the company (short and long term)? Is it drifting towards distress? Can its earnings be trusted? How much debt can its cash flows carry? Is a specific loan (amount and tenor) serviceable?

---

## 1. Quick start
1. In the sidebar, type a company name or NSE symbol under **Company** and pick it from **Matching companies**.
2. Wait a few seconds while live statements are fetched from Yahoo Finance. No files are needed.
3. Read the **Solvency Health Index (SHI)** and the **KPI cards**, then the elevated-risk, review and favourable-indicator summaries on the **Overview** tab.
4. Use **Debt Sizing**, **Scenario Analysis**, **Sensitivity Analysis** and **Loan Wizard** for the lending decision.

Every section has a **Guide** (ⓘ) button beside its title. Click it for the purpose, how to use the section, the basis of prefilled values, the method and how to interpret results. Click outside the box (or press Esc) to close it.

## 2. Sidebar
- **Company:** search by name or symbol. If a company is not listed, choose *Use “XYZ” as NSE symbol*.
- **Analysis settings – Threshold profile:** *General*, or *Capital-intensive* (utilities, power, infrastructure, telecom) which relaxes leverage and coverage limits.
- **Data – Upload NSE XML filings (optional):** upload two consecutive consolidated integrated-filing XML files to override Yahoo with filing-grade figures. NSE: nseindia.com → Companies Listing → Financial Results → Consolidated, Annual → Integrated Filing (Financials) XBRL link; repeat for the prior year.
- **Market capitalisation override:** use only if the live market cap fails (needed for Altman Z).
- **Refresh live data** clears cached data. **Download user manual** saves this guide.

## 3. Overview tab
- **Header:** company, ticker, financial year, data source, reporting basis, refresh time.
- **SHI gauge and pillar scores:** SHI is 0–100; **Below 40, 40 to <75, and 75 or above** (internal dashboard bands, not external ratings). Click **Details** for every weight, score and contribution.
- **KPI cards:** Altman Z″, uncalibrated Ohlson model output, cash-flow accrual ratio, debt/equity, interest coverage, ROCE, and basic and diluted EPS (₹ per share).
- **Sections:** 1 Solvency (short term then long term) · 2 Distress scores · 3 Benford screen · 4 Earnings quality · 5 Profitability and DuPont.
- **Each metric row:** value with a status tag (**metric-specific classification**), a score bar and the ranges. **Info** (ⓘ) shows the formula, the substituted calculation, every input value, the metric classification, the basis and source. **Limits** (⚙) appears only for editable profile-based reference boundaries.
- Status colours: green = favourable interpretation, orange = review/caution, red = elevated-risk interpretation, blue = reference-only, grey = not available. A text label always accompanies the colour.

### 3.1 Custom thresholds (⚙)
Classifications use metric-specific model zones, arithmetic break-even points, directional diagnostics or profile references. Fixed published model cut-offs and arithmetic boundaries are not editable. **Limits** is available only for selected profile-based metrics; these are dashboard screening assumptions, not universal academic or rating-agency thresholds. Invalid boundary ordering is rejected. Valid changes apply to the selected company and profile in this session, update the interpretation and continuous SHI score, are marked **CUSTOM**, and can be undone with **Restore defaults**.

### 3.2 Metric-specific classifications
The dashboard does not use one common three-level scale. Altman Z and Z″ use distress / grey / safe model zones. Ohlson uses the original 0.50 binary cut-point but its displayed result is uncalibrated for Indian companies because the current code fixes the GNP price index at 100 and uses ₹ crore total assets. Coverage ratios use arithmetic break-even points. PAT/EPS growth and accrual ratios use directional interpretations, not universal quality grades. Leverage and profitability ranges are dashboard profile references or peer/trend comparisons where rating methodologies use adjusted definitions and sector context.

**Altman Z:** listed manufacturing model; distress below 1.81, grey from 1.81 through 2.99, safe above 2.99. **Altman Z″:** non-manufacturing four-factor version in this code; distress below 1.10, grey from 1.10 through 2.60, safe above 2.60. The current formula does not add the +3.25 emerging-market constant. “Other equity” is used as a proxy for retained earnings because it is not distinctly tagged in the source.

**Ohlson:** the original model's 0.50 cut-point is displayed as a binary model flag, not an Indian-company default probability. The separate SHI interpolation anchors remain the dashboard's pre-existing 5% and 25% scoring assumptions. In addition, the preserved SHI safeguard caps a raw score of 75 or more at 74.9 if Z″ is in distress, Ohlson output exceeds the internal 25% safeguard, or Benford KS exceeds its critical value. That 25% safeguard is not the original Ohlson cut-point and is not a calibrated Indian default probability. An Indian-sample study finds that model performance should be validated/re-estimated for the local setting.

**Benford MAD:** Close ≤0.006; Acceptable >0.006–0.012; Marginal >0.012–0.015; Non-conformity >0.015. KS is a separate test: KS / (1.36/√N) ≤1.0 does not exceed the approximate 5% critical value; >1.0 exceeds it. Neither outcome proves or disproves manipulation.

### 3.3 Benford first-digit screen
- **What is tested:** leading digits of leaf-level rupee line items only. Totals and roll-ups (total assets, current assets, gross profit, EBITDA, net income, free cash flow, working capital), reconciliation lines and non-currency fields (share counts, ratios, per-share figures) are excluded. Different labels for the same economic item are counted once per period (first available alias).
- **Periods:** quarterly statements where the source provides them; annual statements only for years that end before the quarterly window, so no period is counted twice. Nothing is duplicated or invented.
- **Shown:** valid observations (N), periods covered and date range, accounting concepts, number of excluded items, KS statistic vs the 1.36/√N cut-off, MAD and chi-square.
- **Chart:** observed frequency (percentage printed on each bar) against the Benford expectation (red line).
- **Caution:** if N < 100 a warning appears and the test is left out of the SHI. Benford analysis is an anomaly screen, **not proof of fraud or manipulation**.
- **Download Benford data (Excel):** summary, methodology, digit analysis, every observation used, and every excluded item with the reason.

### 3.4 Earnings quality and adjusted CFI
Ratios: Sloan, balance-sheet accrual and cash-flow accrual. Cash-flow accrual = [net income − (CFO + CFI)] ÷ average net operating assets, with CFI signed (outflows negative).
Reported CFI can include movements in liquid funds, fixed deposits and marketable securities. Open **Cash-flow accrual: adjusted CFI** and enter the net treasury-investment flow (outflow negative, redemption positive). CFI then becomes *operating capex & M&A CFI* = reported CFI − treasury flow, the ratio is labelled **(adjusted)**, and a reconciliation of reported and adjusted CFI is shown. The data sources do not separate treasury and strategic investments reliably, so **no adjustment is made unless you enter one**.

### 3.5 EPS
Reported basic and diluted EPS (₹ per share) are shown with the period. If the source provides none, EPS is *calculated* as net income to ordinary shareholders ÷ weighted-average shares and labelled as calculated. Closing shares are never used. If neither is possible the card shows N/A with the reason.

## 4. Debt Sizing tab
Finds the maximum debt the cash flows can carry under your covenants.
1. **CFO source:** *Company-reported* or *Enter manually* (₹ crore). A manual value overrides the reported CFO for the whole dashboard (all ratios, schedules and the SHI recalculate); a banner shows the reported figure for comparison.
2. **Interest rate** (prefilled: latest finance cost ÷ average borrowings, or an 8% default if unavailable), **DSCR covenant** (required), **ICR covenant** (optional) – covenants start blank.
3. **CFADS table:** enter cash flow available for debt service for t = 1…n, or click *Prefill* (CFO used × (1 + growth)^t; growth defaults to 5%). Use the **＋** row to add periods.
4. Results: optimum debt, comparison with existing borrowings, the **binding constraint**, the repayment schedule and a chart.
A note under each input says whether the value is **Reported**, **Calculated**, an **Assumption** or **Manual**.

## 5. Scenario Analysis tab
Edit the shock table (revenue %, EBITDA margin in percentage points, interest rate in basis points, working-capital hit as % of CFO). The base is the latest reported year. The shocks are illustrative assumptions, not forecasts. Each scenario recomputes DSCR, ICR, net debt/EBITDA, Altman Z″, the uncalibrated Ohlson model output and the SHI.

## 6. Sensitivity Analysis tab
- **Heat map:** the chosen output for combinations of **EBITDA change (% versus the latest year, revenue unchanged)** and **interest-rate shock (basis points on borrowings)**.
- **Tornado chart:** change in SHI points when one assumption is shocked alone (revenue ±10%, EBITDA margin ±2 percentage points, rate +200/−100 bps, working-capital hit 20%/none). Red = downside, green = upside; longer bars matter more.

## 7. Loan Wizard tab
1. Enter amount, tenure, rate and CFADS growth. Amount (₹1,000 cr) and tenure (7 years) are placeholders; the rate is calculated from reported data; growth (3%) is an assumption.
2. Enter your covenants (minimum DSCR, minimum ICR, maximum net debt/EBITDA).
3. Check **existing principal due per year** (prefilled as reported borrowings ÷ 10 – an assumption, replace it with the actual maturity schedule).
4. The **result panel** appears directly under the inputs: **green = acceptable, amber = constrained, red = adverse**, with the maximum supportable loan, requested amount, binding constraint, pro-forma DSCR/ICR/leverage and year-1 debt-service headroom. Below it: the pass/fail checks and the maximum loan allowed by each covenant.

## 8. Metric guide

**Reading classifications:** Metric rows use short, metric-specific labels (for example, *Distress zone*, *Grey zone*, *Safe zone*, *Debt-service shortfall* and *Accrual-led earnings*). The compact line beneath a metric shows the numerical boundary or the peer/trend context. Open **Info** for the full methodology, formula, source, caveats and interpretation. Where no accepted universal numerical bands exist, the dashboard deliberately uses a neutral peer-/trend-relative descriptor rather than inventing a favourable/adverse grade. DuPont driver rows are descriptive and excluded from the SHI; their bars are therefore not displayed.

| Metric | Meaning |
|---|---|
| Current / time-adjusted current ratio | Short-term assets (with haircuts for slow receivables and inventory) against short-term liabilities |
| OCF ratio, cash conversion | Is profit turning into cash? |
| Defensive interval | Days costs can be paid from liquid assets |
| DSCR | CFADS ÷ (interest + principal repaid) |
| ICR | EBIT ÷ interest |
| Net debt / EBITDA, debt/equity, net-cash-accrual proxy / borrowings | Leverage and internal funds against debt |
| Altman Z″, Z; Ohlson | Model-specific distress zones / uncalibrated Ohlson model output |
| Sloan, balance-sheet and cash-flow accruals | Directional accrual indicators; no universal numerical grade |
| Benford | Digit-pattern anomaly screen |
| ROCE, PAT margin, DuPont | Profitability and its drivers |

## 9. Limitations
- Yahoo Finance data can be incomplete or differ slightly from NSE filings; unavailable metrics show *N/A* and the SHI re-weights the rest. Use the XML override for filing-grade work.
- Some thresholds are original model cut-offs or arithmetic break-even points; other profile references are dashboard analyst assumptions or peer/trend comparisons. The SHI scoring anchors, 40/75 bands and 25% Ohlson safeguard are internal assumptions and have not been back-tested against defaults. When raw SHI is at least 75, the existing safeguard caps displayed SHI at 74.9 if Altman Z″ indicates distress, Ohlson output exceeds 25%, or the Benford KS ratio exceeds 1.0. The SHI is not a credit rating. Ohlson output is uncalibrated for Indian companies in this implementation. Rating-agency formulas for DSCR, ICR, FFO and ROCE differ from the dashboard formulas.
- Benford and accrual ratios are screening tools, not proof of manipulation.
- DSCR uses gross repayments, which may understate coverage for firms that routinely refinance; agency definitions may exclude revolving debt or adjust working capital. Dashboard ICR = EBIT / finance costs, not all agency definitions.
- Yahoo usually provides only a few quarters of data, so the Benford sample may be small (a warning is shown).
- The tool supports, and does not replace, credit judgement. It is not designed for banks, NBFCs or insurers.

## 10. Troubleshooting
- *Live data could not be fetched:* press **Refresh live data**, try another company, or upload two NSE XML files.
- *A metric shows N/A:* the source did not report an input; open its ⓘ to see which.
- *Debt Sizing / Loan Wizard show only a prompt:* covenant boxes are intentionally blank; fill them in.
- *A section shows “could not be displayed”:* open **Technical details** inside it and share the text when asking for help.

## 11. Methodology references (APA 7)

Altman, E. I. (1968). Financial ratios, discriminant analysis and the prediction of corporate bankruptcy. *The Journal of Finance, 23*(4), 589–609. https://doi.org/10.1111/j.1540-6261.1968.tb00843.x

Altman, E. I. (2018). A fifty-year retrospective on credit risk models, the Altman Z-score family of models and their applications to financial markets and managerial strategies. *Journal of Credit Risk, 14*(4), 1–34. https://doi.org/10.21314/JCR.2018.243

CRISIL Ratings. (2026, March). *Criteria for manufacturing, trading and corporate services sector (including approach for financial ratios).* https://www.crisil.com/content/dam/crisilrating/criteria-and-methodology/criteria-for-manufacturing-trading-and-corporate-services-sector.pdf

ICRA Limited. (2025, July). *Corporate credit rating methodology.* https://www.icra.in/Rating/GetRatingMethodologyFile/960~Corporate%20Credit%20Rating%20Methodology%2C%20Jul%202025.pdf

Fitch Ratings. (2026, January 9). *Corporate rating criteria.* https://www.fitchratings.com/research/corporate-finance/corporate-rating-criteria-09-01-2026

Nigrini, M. J. (2012). *Benford’s law: Applications for forensic accounting, auditing, and fraud detection.* John Wiley & Sons. https://doi.org/10.1002/9781119203094

Ohlson, J. A. (1980). Financial ratios and the probabilistic prediction of bankruptcy. *Journal of Accounting Research, 18*(1), 109–131. https://doi.org/10.2307/2490395

Richardson, S. A., Sloan, R. G., Soliman, M. T., & Tuna, İ. (2005). Accrual reliability, earnings persistence and stock prices. *Journal of Accounting and Economics, 39*(3), 437–485. https://doi.org/10.1016/j.jacceco.2005.04.005

Singh, B. P., & Mishra, A. K. (2016). Re-estimation and comparisons of alternative accounting based bankruptcy prediction models for Indian companies. *Financial Innovation, 2*, Article 6. https://doi.org/10.1186/s40854-016-0026-9

Sloan, R. G. (1996). Do stock prices fully reflect information in accruals and cash flows about future earnings? *The Accounting Review, 71*(3), 289–315.

Robinson, T. R., Henry, E., Pirie, W. L., & Broihahn, M. A. (2012). *International financial statement analysis* (2nd ed.). CFA Institute Investment Series. John Wiley & Sons.
