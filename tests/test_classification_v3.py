"""Offline regression tests for the v3 metric-specific classification layer.
Run from the project root: python tests/test_classification_v3.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import core


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def synthetic_financials():
    current = dict(
        rev=1000.0, other_inc=10.0, dep=50.0, fin=30.0, pbt=120.0,
        tax=30.0, pat=90.0, pat_owner=90.0, eps=9.0, ebit=150.0,
        ebitda=200.0, expenses=800.0, ta=1500.0, ca=500.0, cl=300.0,
        tl=800.0, equity=700.0, re=400.0, inv=100.0, rec=120.0,
        cash=80.0, bank=20.0, cur_inv=30.0, nc_inv=100.0, eq_inv=0.0,
        debt=400.0, liquid=130.0, net_debt=270.0, cfo=160.0, cfi=-100.0,
        int_paid=30.0, repay=50.0, capex=100.0, noa=900.0,
        cfo_rep=160.0, cfi_rep=-100.0, cfi_adj=None, cff=-20.0,
        eps_basic=9.0, eps_diluted=8.5,
    )
    prior = current.copy()
    prior.update(ta=1400.0, pat=80.0, noa=850.0, eps=8.0, eps_basic=8.0)
    return current, prior


def run():
    check(core.VERSION == 3, "core version should be 3")
    check(set(core.CLASSIFICATIONS) == set(core.D), "every metric needs a classification definition")
    check(len(core.D) == 27, "expected 27 existing metric definitions")
    check(sum(1 for v in core.D.values() if v[8] > 0) == 22, "expected 22 SHI-weighted metrics")
    check(sum(core.PILLAR_W.values()) == 100, "SHI pillar weights must total 100")
    check(sum(v[8] for v in core.D.values() if v[8] > 0) == 100, "metric weights must retain their 100 total")
    for key, cfg in core.CLASSIFICATIONS.items():
        check(len(cfg["labels"]) == len(cfg["tones"]), f"{key}: category labels and tones must align")
        if cfg["mode"] == "fixed":
            check(len(cfg.get("cuts", [])) + 1 == len(cfg["labels"]), f"{key}: boundaries must match category count")
            check(cfg.get("cuts", []) == sorted(cfg.get("cuts", [])), f"{key}: boundaries must be ordered")

    cases = [
        ("z", 1.80, "Distress zone"), ("z", 1.81, "Grey zone"),
        ("z", 2.99, "Grey zone"), ("z", 3.00, "Safe zone"),
        ("zpp", 1.09, "Distress zone"), ("zpp", 1.10, "Grey zone"),
        ("zpp", 2.60, "Grey zone"), ("zpp", 2.61, "Safe zone"),
        ("ohl", .499, "Below original 0.50 model cut-off"),
        ("ohl", .50, "At/above original 0.50 model cut-off"),
        ("cr", .999, "Below 1.0x: current-liability shortfall"),
        ("cr", 1.0, "At least 1.0x: book coverage"),
        ("ocfr", -.001, "Negative operating cash flow"),
        ("ocfr", 0, "Positive CFO, below current-liability coverage"),
        ("ocfr", 1.0, "CFO at least equals current liabilities"),
        ("sloan", 0, "CFO at/above net income"),
        ("sloan", .001, "Net income exceeds CFO"),
        ("bsa", 0, "NOA not increasing relative to base"),
        ("bsa", .001, "Positive balance-sheet accrual"),
        ("bf", 1.0, "KS statistic within 5% critical value"),
        ("bf", 1.0001, "KS statistic exceeds 5% critical value"),
    ]
    for key, value, expected in cases:
        actual = core.classify(key, value)["status"]
        check(actual == expected, f"{key} at {value}: expected {expected!r}, got {actual!r}")

    for profile in (core.GEN, core.CAP):
        adverse, favourable = core.thr("nde", profile)
        check(core.classify("nde", favourable, profile)["status"] == "Within lower-leverage reference", "ND/EBITDA favourable boundary")
        check(core.classify("nde", adverse, profile)["status"] == "Above analyst watch threshold", "ND/EBITDA adverse boundary")
        adverse, favourable = core.thr("de", profile)
        check(core.classify("de", favourable, profile)["status"] == "At/below lower-leverage reference", "D/E favourable boundary")
        check(core.classify("de", adverse, profile)["status"] == "Above analyst watch threshold", "D/E adverse boundary")

    check(core.classify("nde", 2.0, core.GEN, (2.5, 1.5))["customizable"], "custom threshold override should be supported")
    check(core.band(39.99) == "Low SHI", "SHI low band")
    check(core.band(40.0) == "Intermediate SHI", "SHI middle band lower edge")
    check(core.band(75.0) == "High SHI", "SHI high band edge")

    current, prior = synthetic_financials()
    benford = dict(n=150, ks=1.36/(150**.5), cutoff=1.36/(150**.5), mad=.005,
                   mad_class="Close", low_n=False)
    metrics = core.compute(current, prior, mcap=1200.0, benford=benford, profile=core.GEN)
    check(len(metrics) == 27, "compute should return all 27 metrics")
    check(metrics["bf"]["status"] == "KS statistic within 5% critical value", "Benford KS exact critical boundary")
    check(metrics["bf"]["mad_class"] == "Close" and metrics["bf"]["sample_n"] == 150, "MAD must remain separate from KS")
    index = core.shi(metrics)
    check(index["score"] is not None and 0 <= index["score"] <= 100, "SHI score range")
    check(set(index["pillars"]) == set(core.PILLAR_W), "all SHI pillars represented")

    capital_metrics = core.compute(current, prior, mcap=1200.0, benford=benford, profile=core.CAP)
    check(len(capital_metrics) == 27, "Capital-intensive profile should compute all metrics")
    missing_market_cap = core.compute(current, prior, mcap=None, benford=None, profile=core.GEN)
    check(missing_market_cap["z"]["status"] == "N/A", "Altman Z should be unavailable without market cap")
    missing_index = core.shi(missing_market_cap)
    check(0 < missing_index["coverage"] < 1, "SHI should re-normalise weights when a weighted metric is unavailable")

    low_sample = core.compute(current, prior, mcap=1200.0,
                              benford={**benford, "low_n": True}, profile=core.GEN)
    check(low_sample["bf"]["status"] == "N/A" and low_sample["bf"]["value"] is None,
          "low-N Benford result should be unavailable for SHI")

    # Verify that the pre-existing conditional safeguard remains distinct from
    # metric-level classifications and the Ohlson model's 0.50 cut-point.
    hi_metrics = {}
    for key, definition in core.D.items():
        hi_metrics[key] = {
            "key": key, "pillar": definition[1], "weight": definition[8],
            "score": 90.0 if definition[8] else None, "status": "Safe zone",
            "value": 0.0 if definition[8] else None,
        }
    plain = core.shi(hi_metrics)
    check(plain["score"] == 90.0 and plain["cap"] is None, "no SHI safeguard when no flags exist")
    hi_metrics["zpp"]["status"] = "Distress zone"
    altman_capped = core.shi(hi_metrics)
    check(altman_capped["score"] == 74.9 and altman_capped["status"] == "Intermediate SHI", "Altman safeguard")
    hi_metrics["zpp"]["status"] = "Safe zone"
    hi_metrics["ohl"]["value"] = .30
    hi_metrics["ohl"]["status"] = "Below original 0.50 model cut-off"
    ohlson_capped = core.shi(hi_metrics)
    check(ohlson_capped["score"] == 74.9 and any("internal 25%" in x for x in ohlson_capped["cap"][1]),
          "Ohlson internal SHI safeguard is separate from 0.50 model cut-point")
    hi_metrics["ohl"]["value"] = .10
    hi_metrics["bf"]["value"] = 1.0001
    benford_capped = core.shi(hi_metrics)
    check(benford_capped["score"] == 74.9 and any("Benford KS" in x for x in benford_capped["cap"][1]), "Benford safeguard")
    hi_metrics["bf"]["value"] = 1.0
    exact_benford = core.shi(hi_metrics)
    check(exact_benford["score"] == 90.0 and exact_benford["cap"] is None, "Benford safeguard exact boundary")

    print("PASS: configuration completeness, all 27 metrics, 22 weighted metrics, five pillar weights")
    print(f"PASS: {len(cases)} metric classification and boundary cases")
    print("PASS: ordered classification boundaries, General/Capital-intensive profiles, custom override")
    print("PASS: synthetic compute in both profiles, missing metric re-normalisation, Benford KS/MAD separation and low-sample exclusion")
    print("PASS: original conditional SHI safeguard for Altman, Ohlson and Benford")


if __name__ == "__main__":
    run()
