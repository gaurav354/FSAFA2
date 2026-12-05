# v3.1 Classification Redesign – Test Report

**Project:** Credit Analyst Solvency Dashboard  
**Build label:** 2026-12-05 · v3.1  
**Test type:** Offline source, classification-engine and synthetic-data checks

## Executed tests

| Test | Result | Detail |
|---|---|---|
| Python syntax compilation | PASS | `app.py`, `core.py`, `yf_data.py`, `guide.py` and the regression test script compile successfully. |
| Metric inventory / config integrity | PASS | 27 existing metric definitions; every metric has a classification configuration. |
| SHI weights | PASS | 22 weighted metrics; weights total 100; five pillar weights total 100. |
| Classification boundaries | PASS | 21 explicit tests across Altman Z/Z″, Ohlson, liquidity, coverage, accrual and Benford KS cut-offs; category counts, tone alignment and sorted boundaries also checked. |
| Profile boundaries | PASS | General and Capital-intensive profile calculations and leverage boundaries tested at exact values; missing Altman Z data and SHI weight re-normalisation also checked. |
| Custom profile thresholds | PASS | Classification accepts valid custom values for profile-based metrics. |
| Synthetic metric computation | PASS | Synthetic current/prior-year financial data returns all 27 metrics. |
| Benford handling | PASS | MAD category is separately carried through; KS ratio at 1.0 passes; low-N sample is excluded from SHI. |
| SHI calculation | PASS | Synthetic case produces a bounded 0–100 score and all five pillars. |
| Existing SHI safeguard | PASS | Conditional cap at 74.9 tested for Altman Z″ distress, Ohlson output above the internal 25% guardrail and Benford KS above 1.0. Exact KS boundary does not trigger the cap. |

## Not executed in this environment

- Streamlit browser rendering and interaction tests. Streamlit is not installed in the current execution environment.
- Live Yahoo Finance retrieval and NSE XML upload against current external data. Network access and provider credentials/session state were not available for these tests.
- End-to-end Streamlit Community Cloud or Render deployment.
- Visual checks of charts, popovers, downloads and mobile layout.

These items should be checked after redeployment. No live-integration or browser test is claimed as passed.

## How to rerun the included regression checks

From the project root, after installing `requirements.txt`:

```bash
python -m py_compile app.py core.py yf_data.py guide.py tests/test_classification_v3.py
python tests/test_classification_v3.py
```

## Interpretation

The checks validate the v3 metric-classification configuration, the tested boundary logic, the synthetic `compute()` output and SHI guardrail. They do not establish predictive validity, default calibration, fraud detection capability or suitability as a stand-alone credit rating. Profile thresholds, SHI interpolation anchors, SHI bands and the Ohlson 25% safeguard remain internal screening assumptions and are labelled as such in the dashboard documentation.


## v3.1 presentation regression
- Verified all 27 metric labels are concise; no long explanatory sentence is used as the row classification.
- Fixed-cut-off ranges display numeric intervals only.
- Zero-weight DuPont display metrics no longer show internal SHI bars.
- SHI bands are labelled numerically (Below 40, 40 to <75, 75 and above), not with generic Low/Medium/High labels.
