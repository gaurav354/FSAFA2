# Change log – v2 (Build 2026-12-05)

## Bugs identified and resolved
1. **Debt Sizing `KeyError: ['DebtService'] not in index`.** Cause: the schedule was renamed (`DebtService` → `Debt service`) and then formatted using the original column names. It only appeared once cash flows were entered. Fix: schedule display now renames first, builds the format map from columns that exist, handles infinite/empty values, and cannot fail on optional columns.
2. **Tabs stopped after Debt Sizing** (earlier): default input values outside allowed ranges crashed the page. Fixed with validated defaults; each tab now runs in isolation and shows a short message with collapsed technical details instead of a traceback.
3. **Misleading banner labels** that looked like buttons were removed.
4. Zero/NaN equity in the Loan Wizard no longer causes a division error.

## New / changed features
- **Manual CFO override** (Debt Sizing): choose company-reported or manual (₹ crore); flows through every metric, schedule, scenario, wizard and the SHI; reported value preserved and shown.
- **Provenance tags** (Reported / Calculated / Assumption / Manual) beside every prefilled input in Debt Sizing, Scenario, Sensitivity and Loan Wizard.
- **ⓘ guidance pop-ups** for Overview, Debt Sizing, Scenario, Sensitivity, Loan Wizard and the Solvency, Distress, Benford, Earnings-quality and Profitability blocks (purpose, how to use, basis of values, method, interpretation).
- **Sensitivity**: units determined from the calculation (EBITDA change = % change in EBITDA, revenue unchanged; rate shock in bps; margin shock in percentage points). Heat map and tornado now have titles, axis labels, units, legend and value labels; interpretation note added.
- **Loan Wizard**: prominent green/amber/red result panel directly under the inputs with maximum supportable loan, binding constraint (DSCR, ICR or leverage, each computed separately), pro-forma DSCR/ICR/leverage and headroom.
- **Wording**: all references to teaching material removed from the app, manual and README.
- **Custom thresholds (⚙)** per metric: direction-aware, validated, per company and profile, instant re-scoring and SHI update, restore defaults, CUSTOM tag.
- **Benford redesign**: whitelist of leaf-level concepts; roll-ups, reconciliation lines and non-currency fields excluded; canonical aliases (one observation per concept per period); quarterly data used where available, annual only for earlier years; N, periods, concepts, exclusions, MAD and chi-square shown; low-N warning (N < 100 excluded from SHI); bar labels, legend and axis titles; Excel export with methodology and excluded items. NSE-XML sample also drops roll-ups and segment splits.
- **Cash-flow accrual**: reported vs adjusted CFI (operating capex & M&A) with reconciliation; adjustment only from an analyst entry because the sources do not separate treasury flows; metric labelled “(adjusted)”.
- **EPS**: basic and diluted EPS extracted (annual, with weighted-average-share calculation as labelled fallback, trailing EPS as last resort, otherwise N/A with a reason); shown in KPI cards and Profitability.
- **UI redesign**: solid navy/teal palette, no emojis or gradients, KPI cards, consistent status colours (green/blue/amber-red/grey) with text labels, grouped sidebar, standard chart styling, cash-flow composition chart, data-source/refresh header.

## Data points that cannot be reliably derived
- Liquid-fund / fixed-deposit flows inside CFI (not separable in Yahoo or the NSE XBRL tags) – manual entry only.
- Quarterly cash flows and more than ~5 quarters of history (Yahoo limits) – Benford sample may be small.
- Reporting basis (consolidated vs standalone) from Yahoo.
- Retained earnings (proxy: other equity); actual debt maturity profile (assumed borrowings ÷ 10).

## Testing
**Executed (offline, with the Streamlit calls stubbed and Yahoo data simulated – no internet in the build environment):** full script run for XML and Yahoo-shaped data, blank and filled covenants, prefilled cash flows, manual CFO, CFI adjustment, valid/invalid custom thresholds, low-N Benford, missing EPS, odd interest/zero equity, capital-intensive profile, per-company state isolation; schedule formatting (normal, infinite, empty); direction-aware threshold effects; wizard capacity; Benford sample (leaf filter, alias de-duplication, quarterly/annual rule); EPS block; Excel export; compile of all Python files; search for removed wording.
**Not executed – please verify manually on the deployed site:** live Yahoo fetches for TCS, BHEL and Marico (EPS availability, quarterly Benford sample size, Marico CFI lines); pop-up open/close behaviour; chart rendering in the browser; download buttons; Render deployment.


## v3.0 – Metric-specific methodology redesign
- Replaced universal Adverse/Decent/Excellent metric labels with metric-specific classifications.
- Added model-specific Altman Z/Z″ zones, original Ohlson 0.50 cut-point caveat, Benford MAD/KS separation, arithmetic coverage boundaries, directional accrual/growth interpretations and profile/peer references.
- Separated metric classifications from continuous internal SHI scores; preserved the five SHI pillar weights and internal 40/75 score bands.
- Preserved the original conditional SHI safeguard: raw SHI ≥75 is capped at 74.9 when Altman Z″ is in distress, Ohlson output exceeds the internal 25% safeguard, or Benford KS exceeds its approximate critical value. This is distinct from metric classification (including Ohlson's original 0.50 cut-point).
- Expanded metric Info panels and documentation with methodology references and limitations.
- Kept financial statement calculations, metric formulas, debt sizing and scenario logic unchanged.


## v3.1 – Concise metric classifications and cleaner indicator rows
- Replaced explanatory sentences in metric status labels with concise, metric-specific classifications.
- Replaced generic SHI band names with numeric labels (Below 40, 40 to <75, 75 and above).
- Retained literature/model terminology where applicable (Altman distress/grey/safe zones; Benford conformity and KS terminology; accrual-led vs cash-flow-supported earnings).
- Replaced verbose numeric-range descriptions beneath indicators with compact cut-off intervals.
- For metrics without defensible universal bands, use concise peer-/trend-relative or descriptive labels; full reasoning and limitations remain in Info.
- Removed misleading contribution bars from zero-weight DuPont display components and clarified that they are excluded from SHI.
- Preserved financial formulas, classification boundaries, five SHI pillar weights and the conditional SHI safeguard.
