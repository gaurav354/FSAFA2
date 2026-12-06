"""Contextual guidance shown in the (i) pop-ups. Plain strings (Markdown)."""
VERSION = 3
INFO = {}
INFO['overview'] = """
**A. Purpose** – A one-screen credit health check of the selected company: can it service its debt, is it drifting towards distress, and can its earnings be trusted?

**B. How to use** – Read the Solvency Health Index (SHI) and KPI cards first, then the *Watch-list* (distress, borderline and investigate flags) and *Strengths*. Scroll through the five blocks: solvency, distress, Benford screen, earnings quality, profitability. Click **Info** beside any metric for its formula and the numbers used, and **Limits** to change its classification boundaries.

**C. Basis of values** – All figures are *company-reported* amounts (₹ crore) from Yahoo Finance (live) or from the NSE XML files you upload, for the two latest financial years. Ratios, scores and the SHI are *calculated* from them. Classification boundaries come from the lecture material or cited external sources (shown in each Info pop-up); the SHI weights are an internal analytical choice. Both can be overridden for a session. Market capitalisation is fetched live (or typed in the sidebar).

**D. Method** – Each metric is converted to a 0–100 score by linear interpolation: the first and last classification boundaries map to 40 and 75 (single-boundary tests map to 50), the end-points to 0 and 100; metrics without bands use internal scoring anchors. The number of categories never changes the score range. The SHI is the weighted average (weights: long-term solvency 25, distress 25, earnings quality 20, short-term solvency 15, profitability 15). Key terms: *CFO* – cash flow from operations; *EBITDA* – earnings before interest, tax, depreciation and amortisation; *CFADS* – cash flow available for debt service; *DSCR* – CFADS ÷ (interest + principal); *ICR* – EBIT ÷ interest.

**E. Interpretation** – SHI below 40 = Weak, 40–75 = Moderate, 75 or above = Strong (internal bands of an internally developed score, not a credit rating). A moderate index with a DSCR of Insufficient or liquidity metric still needs structuring (shorter tenor, covenants, security). Treat Benford and accrual results as prompts for investigation, not as proof of manipulation.
"""
INFO['solvency'] = """
**Purpose** – Tests whether the company can meet obligations falling due soon (short-term) and over the loan life (long-term).

**Metrics** – Short-term: current ratio, time-adjusted current ratio (cash and liquid investments 100%, receivables 80%, inventory 40%), operating cash-flow ratio, defensive interval, cash conversion (CFO ÷ EBITDA). Long-term: DSCR, interest coverage, net debt ÷ EBITDA, debt ÷ equity, FFO ÷ debt.

**Units / basis** – ₹ crore, latest financial year, reported figures. DSCR uses CFO as CFADS and *gross* debt repaid, so it is conservative for borrowers who routinely refinance.

**Reading it** – A liquidity metric in its weakest band means near-term payment risk even if profits are high. A DSCR below 1.0 means operating cash did not cover interest plus repayments in the year.
"""
INFO['distress'] = """
**Purpose** – Statistical early-warning scores that combine several ratios into one distress signal.

**Models** – *Altman Z″* (emerging-market / non-manufacturing form; Distress Zone / Grey Zone / Safe Zone from the lecture), *Altman Z* (listed manufacturers; needs market capitalisation), *Ohlson O-score* converted to a probability of distress.

**Basis** – Computed from reported balance-sheet and income-statement figures. "Other equity" (reserves) proxies retained earnings; the Ohlson size term uses total assets in ₹ crore with a price index of 100.

**Reading it** – Scores were estimated on other economies and periods; use them to rank and monitor, and combine with cash-flow evidence.
"""
INFO['benford'] = """
**Purpose** – A forensic screen. In naturally occurring financial data, about 30% of amounts start with 1 and about 5% with 9. Large departures can point to rounding, estimation, aggregation or manipulation.

**Sample** – Only leaf-level rupee line items are tested: totals, EBITDA, gross profit, net income, free cash flow, working capital and reconciliation lines are excluded; share counts, ratios and per-share data are excluded; each accounting concept is counted once per period. Quarterly statements are used where available; annual statements are added only for years before the quarterly window. Nothing is duplicated or invented.

**Statistics** – KS statistic (maximum gap between cumulative actual and expected shares) against the 5% cut-off 1.36 ÷ √N (labels: Within Cut-off / Exceeds Cut-off); MAD with Nigrini’s conformity classes (Close / Acceptable / Marginal / Non-conformity) as a separate test; chi-square (df 8; 5% critical value 15.51) as supporting information.

**Reading it** – Small samples (N < 100) have low power, so the dashboard shows a caution and leaves Benford out of the SHI. A deviation is a reason to inspect the underlying items, **not proof of fraud**.
"""
INFO['earnings'] = """
**Purpose** – Checks whether profit is backed by cash. High accruals (profit not yet received in cash) tend to be less persistent.

**Ratios** – *Sloan* = (net income − CFO) ÷ average total assets. *Balance-sheet accrual* = change in net operating assets (NOA) ÷ average NOA. *Cash-flow accrual* = [net income − (CFO + CFI)] ÷ average NOA, where CFI is investing cash flow with its sign (outflows negative).

**Adjusted CFI** – Reported CFI can include moves in liquid funds, deposits and marketable securities. If you enter the *net treasury-investment flow* in the panel below, CFI is adjusted to **operating capex & M&A CFI** = reported CFI − treasury flow, and the ratio is labelled *(adjusted)*. The data sources do not separate these flows reliably, so nothing is adjusted unless you enter a figure.

**Reading it** – Lower is better. Sloan uses the lecture’s Low Risk / Moderate / High Risk / Very High bands; the two NOA-based ratios are Not Rated because no defensible bands exist. Both accrual ratios high = serious concern; one high = investigate (capex-heavy firms show high balance-sheet accruals by construction).
"""
INFO['profitability'] = """
**Purpose** – Shows the earnings engine behind repayment capacity.

**Metrics** – PAT and growth, PAT margin, ROCE (EBIT ÷ capital employed), EPS, ROE and its five-step DuPont split (tax burden × interest burden × EBIT margin × asset turnover × equity multiplier).

**EPS** – *Reported* basic and diluted EPS (₹ per share) are used where the source provides them. Otherwise EPS is *calculated* as net income to ordinary shareholders ÷ weighted-average shares and labelled as calculated. If neither is possible the card shows N/A with the reason.

**Reading it** – Profitability carries the smallest SHI weight because a lender is repaid from cash, but weak margins or ROCE shrink the buffer for debt service.
"""
INFO['debt'] = """
**A. Purpose** – Finds the **maximum debt the projected cash flows can carry** while meeting your DSCR (and optional ICR) covenant and fully repaying by the last period.

**B. How to use**
1. Choose the CFO source: *company-reported* or *enter manually* (₹ crore). The manual figure overrides the reported CFO for the whole dashboard.
2. Check the interest rate; enter the DSCR covenant (required) and ICR covenant (optional).
3. Enter CFADS for t = 1…n (or click *Pre-fill*, then edit). Use the **＋** row to add periods.
4. Read the optimum debt, the binding constraint and the repayment schedule.

**C. Basis of prefilled values** – *Interest rate*: calculated = latest-year finance costs ÷ average borrowings (default 8% if unavailable). *CFADS*: calculated = CFO used × (1 + growth)^t, where growth is a default assumption (5%). Covenants are blank – you set them.

**D. Method** – Linear programme (equivalent to Excel Solver): maximise opening debt B₀ subject to B_t = B_{t−1}(1+r) − DS_t, B_n = 0, DS_t ≤ CFADS_t ÷ DSCR, interest_t ≤ CFADS_t ÷ ICR. Units: ₹ crore. CFADS ≈ CFO (Ind AS reports interest paid in financing).

**E. Interpretation** – If optimum debt is below the proposed or existing debt, cash flows cannot support it at those covenants. The *binding constraint* shows which covenant limits capacity.
"""
INFO['scenario'] = """
**A. Purpose** – Stress-tests the borrower: how do coverage, distress scores and the SHI change if revenue, margins, interest rates or working capital move?

**B. How to use** – Edit the shock table (rows can be added with **＋**). Each row is one scenario; the results table and chart update.

**C. Basis of values** – The *base year* is the latest reported financial year (with the CFO source you selected in Debt Sizing). The shocks in the table are **default illustrative assumptions**, not forecasts.

**D. Method** – Revenue × (1 + Δrevenue); EBITDA margin + Δmargin (percentage points); finance cost + borrowings × Δrate; extra profit taxed at 25.17%; CFO changes by the after-tax profit change less the working-capital hit (% of CFO). All metrics and the SHI are recomputed (Benford is unchanged).

**E. Interpretation** – Look for the first scenario in which DSCR < 1, ICR falls below your covenant or the SHI band changes; that is the cushion available to the lender.
"""
INFO['sensitivity'] = """
**A. Purpose** – Shows how one output moves when two drivers change together, and which single driver matters most.

**B. How to use** – Pick an output (SHI, DSCR, ICR, net debt ÷ EBITDA, Altman Z″). Read the heat map: columns = interest-rate shock, rows = EBITDA change. Then read the tornado chart.

**C. Units (from the calculation)** – *EBITDA change (%)* is the **percentage change in EBITDA relative to the latest year**, revenue unchanged. *Interest-rate shock* is in **basis points** added to the rate on total borrowings. The tornado shocks: revenue ±10%; EBITDA margin ±2 **percentage points**; rate +200 / −100 bps; CFO working-capital hit 20% of CFO / none.

**D. Method** – Same engine as Scenario Analysis; profit effects taxed at 25.17%. Tornado bars show the **change in SHI points** from the current value for the downside and upside shock.

**E. Interpretation** – Longer bars = bigger influence on credit health. Cells turning amber/red in the heat map show the combinations where the borrower becomes vulnerable.
"""
INFO['wizard'] = """
**A. Purpose** – Tests a specific proposed loan (amount and tenor) against your covenants and returns an indicative decision.

**B. How to use** – Enter amount, tenure, rate and CFADS growth; enter your minimum DSCR, minimum ICR and maximum net debt ÷ EBITDA; check the existing principal repayments. The result panel appears directly under the inputs.

**C. Basis of prefilled values** – *Interest rate*: calculated from reported finance costs ÷ average borrowings. *CFADS growth*: default assumption (3%). *Existing principal due per year*: calculated as reported borrowings ÷ 10 (assumed average remaining life) – replace with the actual maturity profile. *Existing interest*: reported interest paid. *Amount and tenure*: placeholder defaults – set your own. Covenants are blank.

**D. Method** – Pro-forma year-1 DSCR = CFADS₁ ÷ (existing interest + existing principal + new instalment); ICR = EBITDA ÷ (existing finance cost + new interest); leverage = (net debt + loan) ÷ EBITDA. The maximum loan under each covenant is computed separately; the smallest is the **binding constraint**.

**E. Interpretation** – Green = all checks pass; amber = constrained (reduce amount or tighten structure); red = fails several checks or no capacity.
"""
INFO['thresholds'] = """
Each metric has its own classification: the number of categories, their names and the boundaries come from the lecture or a cited source (see **Info**). Use **Limits** to override the boundaries: they must be strictly ascending, so intervals can never overlap or leave gaps. A value exactly on a boundary is placed as stated in Info (the lecture’s or source’s own convention). **Restore defaults** returns to the source boundaries; the source values are always shown unchanged next to any custom override. Metrics without a defensible band are *Not Rated*: their Limits edit the internal scoring anchors only. Changes apply to the selected company and profile in this session and update the score and SHI immediately.
"""

# ----------------------------------------------------------------------------- per-metric documentation (Info pop-ups, manual)
LEC_TITLE = 'Financial Statement Analysis – Forensic Auditing (Term V MBA)'
REFS = {
 'altman1968': "Altman, E. I. (1968). Financial ratios, discriminant analysis and the prediction of corporate bankruptcy. *The Journal of Finance, 23*(4), 589–609. https://doi.org/10.1111/j.1540-6261.1968.tb00843.x",
 'altman2005': "Altman, E. I. (2005). An emerging market credit scoring system for corporate bonds. *Emerging Markets Review, 6*(4), 311–323. https://doi.org/10.1016/j.ememar.2005.09.007",
 'ohlson1980': "Ohlson, J. A. (1980). Financial ratios and the probabilistic prediction of bankruptcy. *Journal of Accounting Research, 18*(1), 109–131. https://doi.org/10.2307/2490395",
 'sloan1996': "Sloan, R. G. (1996). Do stock prices fully reflect information in accruals and cash flows about future earnings? *The Accounting Review, 71*(3), 289–315.",
 'hribar2002': "Hribar, P., & Collins, D. W. (2002). Errors in estimating accruals: Implications for empirical research. *Journal of Accounting Research, 40*(1), 105–134. https://doi.org/10.1111/1475-679X.00041",
 'richardson2005': "Richardson, S. A., Sloan, R. G., Soliman, M. T., & Tuna, İ. (2005). Accrual reliability, earnings persistence and stock prices. *Journal of Accounting and Economics, 39*(3), 437–485. https://doi.org/10.1016/j.jacceco.2005.04.005",
 'nigrini2012': "Nigrini, M. J. (2012). *Benford’s law: Applications for forensic accounting, auditing, and fraud detection*. John Wiley & Sons. (ISBN 978-1-118-15285-0)",
 'sp2019': "S&P Global Ratings. (2019). *Corporate methodology* (Criteria | Corporates | General; first published 19 November 2013, republished 1 July 2019), Tables 17–19. https://www.maalot.co.il/Publications/MT20190703113602.PDF",
 'sp2021': "S&P Global Ratings. (2021, February 19). *How we rate nonfinancial corporate entities*. https://www.spglobal.com/content/dam/spglobal/ratings/en/documents/pdfs/how-we-rate-nonfinancial-corporate-entities.pdf",
 'damodaran': "Damodaran, A. (2017). *Ratings, interest coverage ratios and default spread* [Data table, dated January 2017]. NYU Stern School of Business. https://pages.stern.nyu.edu/adamodar/New_Home_Page/datafile/ratinglarge.htm",
 'tandon': "MBAKnol. (n.d.). *Tandon Committee report on working capital: Norms and recommendations*. https://mbaknol.com/business-finance/tandon-committee-report-on-working-capital-norms-and-recommendations (secondary summary of the Reserve Bank of India’s Tandon Committee, 1975; the primary report was not retrieved).",
}
_LEC = lambda s: f"{LEC_TITLE}, {s}"
METRIC_DOC = {
 'cr': dict(purpose='Basic test of whether current assets cover obligations due within a year.',
    method='Not covered by lecture bands. Bands combine the 1.00x break-even with the 1.33x minimum that the Tandon Committee’s second method of lending prescribes for Indian bank working-capital finance.',
    lecture=_LEC('Sessions 3 & 4 (PDF p.41–42: industries where the current ratio is misleading) and Sessions 5 & 6 (PDF p.4 and p.11: 1.80x “looks good” and is shown Green only as a worked example); the lecture gives no bands.'),
    refs=['tandon'], sector='Capital-intensive profile uses a relaxed indicative 0.80x / 1.20x because receivables from utilities, EPC and infrastructure customers are slow but regular. Lecture: current ratio is least informative for retail, infrastructure and EPC.',
    limits='Treats all current assets alike; the 1.33x norm is a bank lending norm, not an academic standard. Read with TACR, DIR and the cash-flow ratios.'),
 'tacr': dict(purpose='Liquidity after discounting current assets by how fast and how fully they convert to cash.',
    method='Single break-even test at 1.00x: weighted realisable assets against current liabilities. The lecture gives no bands; its worked example (TACR 1.03x) is shown as an amber signal, i.e. close to break-even.',
    lecture=_LEC('Sessions 5 & 6 (PDF p.9: realisation weights 100% cash, 80% receivables, 40% inventory; PDF p.11: signal table) and Sessions 3 & 4 (PDF p.43: TACR for long receivable cycles).'),
    refs=[], sector='Most useful for infrastructure, EPC, real estate and power (lecture). Weights are the lecture’s illustrative values, not sector-calibrated.',
    limits='“Covered” only means break-even. The weights are assumptions (editable in core.py). Displayed scoring uses internal anchors, not the cut-off.'),
 'ocfr': dict(purpose='Whether operations generate cash to meet current liabilities.',
    method='Not rated: the lecture shows OCF ratio 0.10x flagged red in a worked example but gives no band edges, and no credible universal bands were found. Internal scoring anchors are used for the SHI only.',
    lecture=_LEC('Sessions 5 & 6 (PDF p.6 and p.11: OCF ratio 0.10x flagged Red against a current ratio of 1.8x; PDF p.19: negative CFO is a bigger warning sign than healthy EBITDA margins).'),
    refs=[], sector='Capital-intensive profile uses lower internal anchors (indicative).', limits='Scale depends on the sector’s working-capital cycle; compare with peers and trend.'),
 'dir': dict(purpose='Days the company can pay cash operating expenses from liquid assets if revenue stopped.',
    method='Not rated: the lecture treats higher as better (examples: 70 days, 116 days amber, 150 days) but gives no band edges. Internal scoring anchors only.',
    lecture=_LEC('Sessions 3 & 4 (PDF p.46: interpretation of DIR) and Sessions 5 & 6 (PDF p.11: 116 days shown Amber).'),
    refs=[], sector='Needs sector peer comparison; no sector band is published.', limits='Counts receivables at book value; uses expenses less depreciation as cash cost.'),
 'cce': dict(purpose='How much of EBITDA turns into operating cash.',
    method='Lecture classification used exactly: Major Concern, Weak, Acceptable, Strong, Outstanding.',
    lecture=_LEC('Sessions 3 & 4, PDF p.36: >100% Outstanding; 80–100% Strong; 60–80% Acceptable; 40–60% Weak; <40% Major concern.'),
    refs=[], sector='Same bands for both profiles. Capital-intensive firms with heavy working-capital cycles may sit lower; judge against peers.',
    limits='The lecture gives no explicit treatment of exactly 100% or 40/60/80%; the dashboard places 100% in Strong (“>100%” is Outstanding) and 40/60/80% in the higher band. CFO is after interest/tax under some filings, so CCE is not strictly comparable across firms.'),
 'dscr': dict(purpose='Ability of operating cash flow to service interest plus principal.',
    method='Lecture boundary at 1.00x: below 1 CFADS is insufficient. Whether a DSCR above 1.00x is adequate depends on the lender’s required DSCR, which is lender- and project-specific, so the dashboard does not invent a second band; test your covenant in the Loan Wizard and Debt Sizing.',
    lecture=_LEC('Sessions 5 & 6, PDF p.25 (“High DSCR means high debt capacity and low risk; DSCR below 1 means CFADS is insufficient”; “Project DSCR < Required DSCR” is the default test).'),
    refs=[], sector='Break-even is universal, so it is not relaxed for capital-intensive firms. Lecture: project-finance DSCR is forward-looking and sculpted.',
    limits='Backward-looking here (CFO ÷ gross repayments); gross repayments include refinanced debt and make DSCR conservative for rolling-debt borrowers.'),
 'icr': dict(purpose='How many times EBIT covers finance costs.',
    method='Not banded in the lecture. Bands collapse Damodaran’s synthetic-rating table (EBIT ÷ interest to rating) into Distressed (CCC or lower), Speculative (B-/BB) and Investment Grade (BBB or better). This is a synthetic, US-based mapping, not an actual rating.',
    lecture=_LEC('Sessions 3 & 4 (PDF p.18 and p.20: ICR 1.5x before vs 9.2x after a debt-to-equity conversion, with a warning to check the quality of the improvement); no bands.'),
    refs=['damodaran'], sector='Capital-intensive profile: indicative 1.0x / 2.0x (break-even and a relaxed upper cut-off). S&P’s low-volatility table is more lenient for stable-cash-flow sectors than its standard table (Tables 17 vs 19), which motivates the relaxation, but the values are analyst-indicative.',
    limits='Damodaran’s ranges are for large listed non-financial firms and EBIT coverage. Rating agencies use EBITDA/interest and adjusted debt. Lender covenants differ.'),
 'nde': dict(purpose='Years of EBITDA needed to repay net borrowings.',
    method='S&P Global Ratings financial-risk assessment ranges for Debt/EBITDA: standard-volatility table for the General profile, low-volatility table for the Capital-intensive profile. The labels are S&P’s financial-risk descriptors.',
    lecture=_LEC('not banded. The lecture treats leverage through trading on equity and gearing (Sessions 7 & 8) without classification ranges.'),
    refs=['sp2019', 'sp2021'], sector='Capital-intensive (utilities, infrastructure, power, telecom): S&P low-volatility table, so the same multiple is judged less harshly. Choose the profile that matches the business.',
    limits='S&P uses adjusted debt (leases, pensions, surplus cash adjustments) and its own EBITDA; the dashboard uses reported borrowings less cash, bank balances and current investments. Zero or negative EBITDA with net debt is classified Highly Leveraged.'),
 'de': dict(purpose='Balance-sheet gearing: borrowings per rupee of book equity.',
    method='Not rated: no defensible universal academic or agency band exists, and acceptable gearing is sector-specific. Internal scoring anchors only.',
    lecture=_LEC('Sessions 3 & 4 (PDF p.18 and p.20: a debt-to-equity conversion moved D/E from 10.0x to 0.17x with no extra operating profit); Session 20 (PDF p.2: D/E as a dependent variable influenced by ROA, size, cash flow and asset tangibility).'),
    refs=[], sector='Capital-intensive profile uses a more tolerant internal scoring anchor (indicative).', limits='Book equity can be altered by conversions, losses or revaluations; zero or negative equity with debt is scored at the weakest level.'),
 'ffod': dict(purpose='Internally generated funds relative to borrowings.',
    method='S&P Global Ratings financial-risk ranges for FFO/debt (standard volatility for General; low volatility for Capital-intensive).',
    lecture=_LEC('Sessions 9 & 10 (PDF p.11 and p.20: FFO/TL as a cash-generation indicator in the Ohlson model; higher FFO means a lower distress signal); no bands.'),
    refs=['sp2019', 'sp2021'], sector='Capital-intensive: S&P low-volatility table.',
    limits='Dashboard FFO = PAT + depreciation over borrowings; S&P’s FFO is EBITDA − interest − tax over adjusted debt, so results are indicative only.'),
 'zpp': dict(purpose='Altman Z″ distress score for non-manufacturers and emerging-market firms.',
    method='Lecture zones used as taught. Do not mix with the Z or Z′ cut-offs.',
    lecture=_LEC('Sessions 7 & 8, PDF p.55: Safe Zone Z″ > 2.60; Grey Zone 1.10 < Z″ < 2.60; Distress Zone Z″ < 1.10.'),
    refs=['altman2005', 'altman1968'], sector='Model cut-offs are not relaxed for capital-intensive firms; instead consider the high-asset base in X1/X3.',
    limits='Retained earnings is proxied by “other equity” (reserves). Exactly 1.10 is placed in Grey Zone and exactly 2.60 in Grey Zone (strict inequalities in the lecture). Calibrated on US/emerging-market bond samples, not Indian listed firms.'),
 'z': dict(purpose='Original Altman Z-score for listed manufacturers.',
    method='Lecture zones used as taught; requires market capitalisation.',
    lecture=_LEC('Sessions 7 & 8, PDF p.53: Safe Zone Z > 2.99; Grey Zone 1.81 < Z < 2.99; Distress Zone Z < 1.81.'),
    refs=['altman1968'], sector='Intended for public manufacturers; use Z″ for services, utilities and trading firms.',
    limits='Estimated on 1960s US manufacturers. Exactly 1.81 and 2.99 are placed in Grey Zone.'),
 'ohl': dict(purpose='Probability of distress from Ohlson’s logit model.',
    method='Two layers: (1) the original model computes T and converts it to P = e^T/(1+e^T); (2) the dashboard classification adopts the lecture’s reading that P above 0.5 signals default within two years. The original paper’s own error-minimising cut-off was much lower (about 3.8%); this difference reflects calibration on a different sample, and neither is calibrated for Indian companies.',
    lecture=_LEC('Sessions 9 & 10, PDF p.5 (a result larger than 0.5 suggests default within two years), p.13 (logistic conversion; T = −3 gives 4.74%), p.22 (worked example, P ≈ 63.7%).'),
    refs=['ohlson1980'], sector='No sector adjustment. The probability is sensitive to the size term, which uses total assets in ₹ crore with a price index of 100.',
    limits='“Not Flagged” is not a clean bill of health. The lecture’s own worked example gives P ≈ 63.7% for a profitable firm, showing that the 0.5 cut-off is conservative or poorly calibrated for some profiles.'),
 'sloan': dict(purpose='Share of earnings that is accrual rather than cash.',
    method='Lecture bands used exactly. Negative values (cash above earnings) fall in Low Risk, consistent with the lecture’s −1.6% example labelled excellent earnings quality.',
    lecture=_LEC('Sessions 7 & 8, PDF p.3: 0–5% Low risk; 5–10% Moderate; 10–20% High risk; >20% Very high risk. Sessions 5 & 6, PDF p.8: 4.4% accrual-ratio worked example (“a warning, not proof”).'),
    refs=['sloan1996'], sector='Capital-intensive and growing firms may show higher accruals by construction; not relaxed.',
    limits='Boundaries 5/10/20% are placed in the lower-risk band. Not proof of manipulation (lecture). Uses reported CFO and average total assets.'),
 'bsa': dict(purpose='Growth in net operating assets relative to their size.',
    method='Not rated: the lecture gives illustrative points only (18% flagged as a red flag if rising; examples 6.1% vs 47.6%) and the 2×2 matrix with Low/High undefined, so no band edges can be taken from it. Different accrual measures should not share thresholds. Internal scoring anchors only.',
    lecture=_LEC('Sessions 7 & 8, PDF p.9 (balance-sheet accrual ratio and 18% example), p.12 (Low/High matrix), p.16 (6.1% vs 47.6% worked example).'),
    refs=['hribar2002', 'richardson2005'], sector='Capex-heavy firms show high balance-sheet accruals by construction (lecture: Tata Steel capex-cycle example).',
    limits='NOA definition: operating assets less operating liabilities, as in the lecture.'),
 'cfa': dict(purpose='Gap between profit and cash after investing flows.',
    method='Not rated: the lecture contrasts 3.3% (profits mostly cash-backed) with “25% or more” (profits on paper) as illustrations, not defined bands. Internal scoring anchors only.',
    lecture=_LEC('Sessions 7 & 8, PDF p.10 (3.3% vs 25% illustration), p.12 (matrix), p.18 (−1.6% vs 11.0% worked example).'),
    refs=['hribar2002', 'richardson2005'], sector='Adjusted CFI can be used (Earnings-quality panel) to strip treasury flows.',
    limits='Uses CFI with its sign as taught; treasury flows in CFI distort the ratio unless adjusted.'),
 'bf': dict(purpose='Statistical test of leading-digit conformity to Benford’s Law.',
    method='Lecture procedure: KS = maximum of the cumulative difference; cut-off = 1.36/√N; KS above the cut-off flags possible manipulation. The dashboard shows KS ÷ cut-off: 1.0 is the cut-off. This is a significance test, so its labels are separate from the MAD labels.',
    lecture=_LEC('Sessions 9 & 10, PDF p.29 (procedure and decision point: KS above the cut-off indicates possible manipulation).'),
    refs=['nigrini2012'], sector='Not sector-specific.', limits='Anomaly screen, not proof of fraud. Small samples have low power (N < 100 is excluded from the SHI).'),
 'bfmad': dict(purpose='Size of the average deviation from Benford’s digit shares.',
    method='Nigrini’s conformity ranges for the first-digit test: Close, Acceptable, Marginal (marginally acceptable), Non-conformity. The lecture covers KS only, not MAD, so this is an external classification.',
    lecture=_LEC('not covered (Sessions 9 & 10 cover KS and the cut-off only).'),
    refs=['nigrini2012'], sector='Not sector-specific.', limits='Ranges were developed for large samples; with small N the MAD is noisy. MAD and KS can disagree; they answer different questions. Displayed for information, not in the SHI.'),
 'patg': dict(purpose='Direction of profit year on year.',
    method='Only the sign is classified (a definitional break-even). The size of growth has no universal band and is scored with internal anchors.',
    lecture=_LEC('Sessions 1 & 2 (PDF p.6: ROE and EPS growth as the wealth-manager lens); no bands.'), refs=[], sector='Judge growth against sector and cycle.',
    limits='Growth from a negative or tiny base is not meaningful.'),
 'pm': dict(purpose='Net profit per rupee of revenue.',
    method='Only break-even is classified (Loss / Profit). Margin level is sector-specific, so it is not banded; internal anchors score it.',
    lecture=_LEC('Sessions 1 & 2 (PDF p.16, DuPont: ROE = NPM × ATO × EM).'), refs=[], sector='Capital-intensive profile uses lower internal anchors (indicative).', limits='“Profit” is not a quality judgement.'),
 'roce': dict(purpose='Return on total capital employed.',
    method='Not rated: value creation depends on the cost of capital (lecture: ROIC above cost of capital creates value; ROIIC 5% vs debt cost 9% is a warning). No cost of capital is supplied here, so internal scoring anchors are used.',
    lecture=_LEC('Sessions 7 & 8, PDF p.19 (ROE / ROCE / ROIC comparison table) and p.25 (ROIIC 5% vs debt cost 9%, credit-analyst view).'),
    refs=[], sector='Capital-intensive profile uses lower internal anchors (indicative).', limits='Compare with the firm’s cost of debt or WACC.'),
 'epsg': dict(purpose='Direction of earnings per share year on year.',
    method='Only the sign is classified.', lecture=_LEC('Sessions 1 & 2 (PDF p.6).'), refs=[], sector='Affected by buybacks, issues and splits.', limits='Check share-count changes.'),
 'roe': dict(purpose='Return on shareholders’ equity, decomposed by DuPont.',
    method='Not rated: depends on cost of equity and leverage; internal scoring anchors only.',
    lecture=_LEC('Sessions 1 & 2 (PDF p.16): ROE = net profit margin × asset turnover × equity multiplier; modified DuPont: margin = EBIT margin × interest burden × tax burden. Sessions 3 & 4 (PDF p.6: DuPont exercise).'),
    refs=[], sector='High leverage lifts ROE without improving credit quality.', limits='Year-end balances are used so that the DuPont identity holds exactly.'),
 'tb': dict(purpose='DuPont component: profit retained after tax (explanatory).', method='Not rated; explanatory component with zero SHI weight.', lecture=_LEC('Sessions 1 & 2 (PDF p.16).'), refs=[], sector='Affected by deferred tax.', limits='Can exceed 1 with deferred-tax credits.'),
 'ib': dict(purpose='DuPont component: profit left after interest (explanatory).', method='Not rated; explanatory component with zero SHI weight.', lecture=_LEC('Sessions 1 & 2 (PDF p.16).'), refs=[], sector='Falls as leverage rises.', limits='Distorted by other income.'),
 'em_': dict(purpose='DuPont component: operating profitability (explanatory).', method='Not rated; explanatory component with zero SHI weight.', lecture=_LEC('Sessions 1 & 2 (PDF p.16).'), refs=[], sector='Sector-specific.', limits='—'),
 'ato': dict(purpose='DuPont component: asset efficiency (explanatory).', method='Not rated; explanatory component with zero SHI weight.', lecture=_LEC('Sessions 1 & 2 (PDF p.16).'), refs=[], sector='Capital-intensive firms are structurally low.', limits='—'),
 'emu': dict(purpose='DuPont component: leverage (explanatory).', method='Not rated; explanatory component with zero SHI weight; higher means more assets funded by borrowing and liabilities.', lecture=_LEC('Sessions 1 & 2 (PDF p.16).'), refs=[], sector='Capital-intensive firms are structurally higher.', limits='—'),
}
