# Credit Analyst Solvency Dashboard (Streamlit)

Tabs: **Overview** · **Debt Sizing** · **Scenario Analysis** · **Sensitivity Analysis** · **Loan Wizard**. The user manual (`USER_MANUAL.md`) is shown on the opening screen and is downloadable.

## Run locally
```
pip install -r requirements.txt
streamlit run app.py
```
## Metric classification (v3)
Every metric has its own classification (for example *Distress Zone*, *Highly Leveraged*, *Low Risk*, *Close*) taken from the lecture material first, then cited external sources; metrics without a defensible band show *Not Rated*. Ranges, sources and the SHI scoring rule are in `USER_MANUAL.md` §8 (generated from `core.py` by `python sync_manual.py`). The SHI is an internally developed score, not a credit rating.

## Tests
```
python3 -W ignore -m unittest tests.test_classification tests.test_app tests.test_pipeline tests.test_manual
```
Tests are offline (synthetic statements, stubbed Yahoo). See `TESTING_REPORT.md` for what was and was not executed.

## Deploy (GitHub → Streamlit Community Cloud or Render)
1. Replace **every** file in your GitHub repository root with the contents of this folder (app.py alone is not enough – the files must match) (`app.py`, `core.py`, `yf_data.py`, `guide.py`, `companies.csv`, `USER_MANUAL.md`, `sync_manual.py`, `requirements.txt`, `render.yaml`, `.streamlit/config.toml`, `tests/`). Commit and push.
2. Streamlit Community Cloud: create the app from the repository with main file `app.py`. Render: it redeploys automatically; start command `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`.
3. Open the site, hard-refresh (Ctrl+Shift+R) and check the sidebar footer shows **Build 2026-12-06 · v3.0**.

## Data
Yahoo Finance (`yfinance`) for live statements and market data; optional NSE integrated-filing XML for filing-grade figures. Edit `companies.csv` to extend the built-in list.
