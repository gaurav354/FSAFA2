# Credit Analyst Solvency Dashboard (Streamlit)

Tabs: **Overview** · **Debt Sizing** · **Scenario Analysis** · **Sensitivity Analysis** · **Loan Wizard**. The user manual (`USER_MANUAL.md`) is shown on the opening screen and is downloadable.

## Run locally
```
pip install -r requirements.txt
streamlit run app.py
```
## Deploy to Streamlit Community Cloud
1. Push the complete project folder to the root of your GitHub repository. Replace all matching files, not only `app.py`.
2. In Streamlit Community Cloud, create or update the app using the repository, the deployed branch and `app.py` as the main file.
3. Confirm the app installs `requirements.txt`; after deployment, hard-refresh and check the sidebar footer shows **Build 2026-12-05 · v3.1**.

## Deploy to Render (alternative)
1. Replace every file in the GitHub repository root with the contents of this folder, including `.streamlit/config.toml` and `render.yaml`.
2. Render redeploys automatically (or use *Manual Deploy → Deploy latest commit*). The start command is `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`.
3. Open the site, hard-refresh (Ctrl+Shift+R) and check the sidebar footer shows **Build 2026-12-05 · v3.1**.

## Data
Yahoo Finance (`yfinance`) for live statements and market data; optional NSE integrated-filing XML for filing-grade figures. Edit `companies.csv` to extend the built-in list.

## Classification methodology (v3.1)
Metric classifications use short, metric-specific labels and are distinct from the internally developed SHI scoring anchors. Numerical cut-offs are shown compactly below each metric; methodology and limitations are in Info panels. Where no defensible universal band exists, the metric is marked peer-/trend-relative rather than assigned an invented grade. Original model zones, arithmetic break-even points and directional diagnostics are distinguished from dashboard profile references and peer/trend-only measures. The prior conditional SHI safeguard is retained: a raw score of at least 75 is capped at 74.9 when a major Altman Z″, Ohlson (internal 25% safeguard) or Benford KS flag is present. See the in-dashboard Info panel and `USER_MANUAL.md` for methodology, limitations and sources.
