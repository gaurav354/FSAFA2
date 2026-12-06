# Testing report – v3.0 (2026-12-06)

## Executed (all passed: 54 tests, 5.6 s, offline)
Command: `python3 -W ignore -m unittest tests.test_classification tests.test_app tests.test_pipeline tests.test_manual`
- **Engine (37):** category counts per metric; lecture-exact and S&P tables; exact-boundary handling; no gaps/overlaps and every band reachable; higher/lower-is-better direction; 40/75 score anchors and continuity; missing, zero, negative and extreme inputs; negative EBITDA/equity guard; General vs Capital-intensive profiles; custom overrides and Restore defaults; SHI weights, bands and cap rule; Benford KS/MAD.
- **UI via Streamlit AppTest (13):** no exceptions, five tabs, no generic labels, badges/ranges equal engine output, ten Info sections, watch-list groups, boundary editors, valid and invalid overrides, Restore defaults, Capital-intensive profile, distressed company.
- **Pipeline (2):** synthetic NSE XML → metrics → Benford → Excel export; non-annual file rejected.
- **Manual sync (2):** USER_MANUAL.md table and references equal the engine; no Adverse/Decent/Excellent text.
- `py_compile` of all modules; old-vs-new SHI comparison on synthetic cases (see CHANGELOG).

## Not executed
- Live Yahoo Finance fetches; real NSE filings (only synthetic XML).
- Deployed Streamlit Community Cloud / Render run; real-browser rendering of pop-overs, charts and downloads (AppTest does not render visually).
- Mobile layout.
- Verification of every DOI/URL; Tandon Committee primary source; Ohlson original-paper cut-off quoted in Info (from recollection).

## Known limitations
SHI values differ from v2 by design. Cut-offs are not calibrated for Indian firms or back-tested; S&P/Damodaran bands are applied to simplified dashboard definitions and are indicative.
