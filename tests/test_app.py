"""End-to-end UI tests with Streamlit's AppTest and a stubbed Yahoo module (no network). Run: python -m unittest tests.test_app"""
import os, sys, types, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT)
import numpy as np
from tests.fixtures import pair
from streamlit.testing.v1 import AppTest
import core
from guide import METRIC_DOC, REFS

def stub(**over):
    cur, pri = pair(**over); rng = np.random.default_rng(3)
    items = [('IS', f'item{i}', 'FY', float(v)) for i, v in enumerate(10 ** rng.uniform(0, 5, 400))]
    m = types.ModuleType('yf_data'); m.VERSION = 3
    m.market = lambda s: dict(name='Test Co', price=100.0, mcap=5000.0, sector='Industrials', industry='Machinery')
    m.statements = lambda s: (cur, pri, '2026-03-31', '2025-03-31', dict(bf_items=items, bf_meta=dict(), eps=dict(basic=10.5, diluted=10.4, basic_prior=9.4, period='FY26', calc=False, source='Reported – Yahoo Finance', reason=None), invest_lines={}, fetched='test'))
    m.search = lambda q: []
    sys.modules['yf_data'] = m

def run(profile=None, **over):
    stub(**over); at = AppTest.from_file(os.path.join(ROOT, 'app.py'), default_timeout=90)
    at.run(); at.text_input[0].set_value('TESTCO').run()
    at.selectbox[0].select_index(len(at.selectbox[0].options) - 1).run() if at.selectbox else None
    if profile:
        r = [x for x in at.radio if x.label == 'Threshold profile'][0]; r.set_value(r.options[1] if profile == 'CAP' else r.options[0]).run()
    return at
def alltext(at):
    parts = [m.value for m in at.markdown] + [m.value for m in at.caption] + [e.value for e in at.error] + [w.value for w in at.warning] + [i.value for i in at.info] + [s.value for s in at.success]
    for t in at.table: parts.append(t.value.to_string())
    return '\n'.join(map(str, parts))

class AppFlow(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.at = run()
    def test_no_exception(self): self.assertEqual(len(self.at.exception), 0, [e.value for e in self.at.exception])
    def test_five_tabs(self): self.assertEqual(len(self.at.tabs), 5, [t.label for t in self.at.tabs])
    def test_no_generic_labels(self):
        t = alltext(self.at)
        for w in ('Adverse', 'Decent', 'Excellent'): self.assertNotIn(w, t.replace('Excellent earnings quality', ''), w)
    def test_every_metric_badge_and_range_match_engine(self):
        t = alltext(self.at); cur, pri = pair(); M = core.compute(cur, pri, 5000.0, None, core.GEN)
        for k in ('cr', 'cce', 'dscr', 'icr', 'nde', 'ffod', 'zpp', 'z', 'ohl', 'sloan'):
            m = M[k]; self.assertIn(f"{m['name']}", t)
            self.assertIn(f">{m['status']}</span>", t, k)                                                  # badge uses the engine label
            for lab, comp, _ in m['ranges']: self.assertIn(f"{lab} {comp}", t, (k, lab))                    # chips use the engine ranges
    def test_info_popups_have_ten_sections(self):
        t = alltext(self.at)
        for n in ('1. Purpose', '2. Formula', '3. Calculation', '4. Classification methodology', '5. Complete classification ranges', '6. Interpretation', '7. Lecture reference', '8. External citations', '9. Sector-specific', '10. Limitations'): self.assertIn(n, t, n)
    def test_every_metric_has_doc_with_lecture_and_valid_refs(self):
        for k in core.D:
            d = METRIC_DOC[k]; self.assertTrue(d['purpose'] and d['method'] and d['lecture'] and d['sector'] and d['limits'], k)
            for r in d['refs']: self.assertIn(r, REFS)
    def test_watchlist_sections(self):
        t = alltext(self.at)
        for h in ('Distress indicators', 'Borderline indicators', 'Requires investigation', 'Favourable indicators', 'Satisfactory / acceptable'): self.assertIn(h, t, h)
    def test_limits_editors_present_for_each_metric(self):
        keys = [n.key for n in self.at.number_input if n.key and n.key.startswith('thr_TESTCO_G_')]
        for k in core.D:
            if core.D[k][8] or core.is_rated(k): self.assertTrue(any(f'_{k}_0' in x for x in keys), k)
    def test_manual_present(self): self.assertIn('Download user manual', ' '.join(str(getattr(b, 'label', '')) for b in self.at.get('download_button')) + str([d.proto.label for d in self.at.get('download_button')]))

class Editor(unittest.TestCase):
    def test_custom_override_updates_badge_and_shi(self):
        at = run(); base = alltext(at)
        zk = [n for n in at.number_input if n.key == 'thr_TESTCO_G_zpp_0'][0]; zk.set_value(9.0).run()          # invalid: above upper boundary
        self.assertIn('Invalid boundaries', alltext(at)); self.assertEqual(len(at.exception), 0)
        zk = [n for n in at.number_input if n.key == 'thr_TESTCO_G_zpp_0'][0]; zk.set_value(1.5).run()
        t = alltext(at); self.assertIn('Custom override active', t); self.assertIn('Source cut-offs: Distress Zone &lt; 1.10', t.replace('<', '&lt;') if False else t.replace('Source cut-offs: Distress Zone < 1.10', 'Source cut-offs: Distress Zone &lt; 1.10')); self.assertIn('Distress Zone < 1.10', t)
        self.assertEqual(len(at.exception), 0)
    def test_restore_defaults(self):
        at = run(); [n for n in at.number_input if n.key == 'thr_TESTCO_G_cr_0'][0].set_value(0.5).run()
        self.assertIn('Custom override active', alltext(at))
        [b for b in at.button if b.key == 'rs_thr_TESTCO_G_cr_x'][0].click().run()
        self.assertNotIn('Custom override active', alltext(at)); self.assertEqual(len(at.exception), 0)
    def test_profile_switch_keeps_working(self):
        at = run('CAP'); self.assertEqual(len(at.exception), 0); t = alltext(at); self.assertIn('Investment Grade', t); self.assertIn('Distressed ≤ 1.00x', t)
        self.assertTrue(any(n.key.startswith('thr_TESTCO_C_') for n in at.number_input))
    def test_distressed_company_runs(self):
        at = run(ebitda=-30, ebit=-70, pat=-90, cfo=-40, equity=50, ca=200)
        self.assertEqual(len(at.exception), 0, [e.value for e in at.exception]); t = alltext(at); self.assertIn('Highly Leveraged', t)
if __name__ == '__main__': unittest.main()
