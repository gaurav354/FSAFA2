import math, os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import core
from core import CLS, D, GEN, CAP, make, classify, cuts_valid, default_cuts, band_ranges, is_rated
from tests.fixtures import pair, fin
RATED = [k for k in D if is_rated(k)]
NOTRATED = [k for k in D if not is_rated(k)]

class Structure(unittest.TestCase):
    def test_every_metric_configured(self): self.assertEqual(set(CLS), set(D))
    def test_category_counts(self):
        counts = {k: len(CLS[k]['labels']) for k in RATED}
        self.assertEqual(sorted(set(counts.values())), [2, 3, 4, 5, 6])      # 2,3,4,5 and 6-category metrics all present
    def test_labels_short(self):
        for k in RATED:
            for lab in CLS[k]['labels']: self.assertLessEqual(len(lab.split()), 2, (k, lab))
    def test_no_generic_labels_left(self):
        banned = {'Adverse', 'Decent', 'Excellent'}
        for k in RATED: self.assertFalse(banned & set(CLS[k]['labels']), k)
    def test_lengths_and_order(self):
        for k in RATED:
            for prof in (GEN, CAP):
                cuts, cl = CLS[k]['cuts'][prof], CLS[k]['closed']; n = len(CLS[k]['labels'])
                self.assertEqual((len(cuts), len(cl), len(CLS[k]['roles']), len(CLS[k]['meanings'])), (n - 1, n - 1, n, n), k)
                self.assertTrue(cuts_valid(k, cuts), (k, prof))
                self.assertTrue(all(c in ('U', 'L') for c in cl))
    def test_lecture_tables_exact(self):
        self.assertEqual((CLS['zpp']['labels'], CLS['zpp']['cuts'][GEN]), (['Distress Zone', 'Grey Zone', 'Safe Zone'], [1.10, 2.60]))
        self.assertEqual((CLS['z']['labels'], CLS['z']['cuts'][GEN]), (['Distress Zone', 'Grey Zone', 'Safe Zone'], [1.81, 2.99]))
        self.assertEqual(CLS['sloan']['cuts'][GEN], [.05, .10, .20]); self.assertEqual(CLS['sloan']['labels'], ['Low Risk', 'Moderate', 'High Risk', 'Very High'])
        self.assertEqual((CLS['cce']['labels'], CLS['cce']['cuts'][GEN]), (['Major Concern', 'Weak', 'Acceptable', 'Strong', 'Outstanding'], [.4, .6, .8, 1.0]))
        self.assertEqual(CLS['dscr']['cuts'][GEN], [1.0]); self.assertEqual(CLS['ohl']['cuts'][GEN], [.5])
        self.assertEqual(CLS['bfmad']['labels'], ['Close', 'Acceptable', 'Marginal', 'Non-conformity']); self.assertEqual(CLS['bfmad']['cuts'][GEN], [.006, .012, .015])
        for k in ('zpp', 'z', 'sloan', 'cce', 'dscr', 'ohl', 'bf'): self.assertEqual(CLS[k]['basis'][GEN], 'lecture'); self.assertEqual(CLS[k]['cuts'][GEN], CLS[k]['cuts'][CAP])
    def test_sp_tables(self):
        self.assertEqual(CLS['nde']['cuts'][GEN], [1.5, 2, 3, 4, 5]); self.assertEqual(CLS['nde']['cuts'][CAP], [2, 3, 4, 5, 6])
        self.assertEqual(CLS['ffod']['cuts'][GEN], [.12, .20, .30, .45, .60]); self.assertEqual(CLS['ffod']['cuts'][CAP], [.06, .09, .13, .23, .35])
    def test_dupont_zero_weight_and_unrated(self):
        for k in ('tb', 'ib', 'em_', 'ato', 'emu'): self.assertEqual(D[k][8], 0); self.assertFalse(is_rated(k))
    def test_pillar_weights(self):
        w = {}
        for v in D.values(): w[v[1]] = w.get(v[1], 0) + v[8]
        self.assertEqual({k: w[k] for k in core.PILLAR_W}, core.PILLAR_W)

class Boundaries(unittest.TestCase):
    def test_exact_boundaries_and_neighbours(self):
        eps = 1e-9
        for k in RATED:
            for prof in (GEN, CAP):
                cuts, cl, labs = CLS[k]['cuts'][prof], CLS[k]['closed'], CLS[k]['labels']
                for i, (c, f) in enumerate(zip(cuts, cl)):
                    self.assertEqual(classify(c - eps, cuts, cl), i); self.assertEqual(classify(c + eps, cuts, cl), i + 1)
                    self.assertEqual(classify(c, cuts, cl), i + 1 if f == 'U' else i, (k, c))
                    m = make(k, c, [], '', prof); self.assertEqual(m['status'], labs[i + 1 if f == 'U' else i])
    def test_every_category_reachable_and_no_gaps(self):
        for k in RATED:
            for prof in (GEN, CAP):
                cuts, cl, labs = CLS[k]['cuts'][prof], CLS[k]['closed'], CLS[k]['labels']; seen = set()
                span = max(cuts) - min(cuts) or 1
                for x in [min(cuts) - span] + [c + d for c in cuts for d in (-span / 1000, 0, span / 1000)] + [max(cuts) + span]:
                    seen.add(make(k, x, [], '', prof)['status'])
                self.assertEqual(seen, set(labs), (k, prof))
    def test_monotonic_class_index(self):
        for k in RATED:
            cuts, cl = CLS[k]['cuts'][GEN], CLS[k]['closed']; xs = [min(cuts) - 5 + i * (max(cuts) - min(cuts) + 10) / 400 for i in range(401)]
            idx = [classify(x, cuts, cl) for x in xs]; self.assertEqual(idx, sorted(idx))
    def test_specific_boundary_conventions(self):
        s = lambda k, v, p=GEN: make(k, v, [], '', p)['status']
        self.assertEqual((s('zpp', 1.10), s('zpp', 2.60), s('zpp', 2.6001), s('zpp', 1.0999)), ('Grey Zone', 'Grey Zone', 'Safe Zone', 'Distress Zone'))
        self.assertEqual((s('z', 1.81), s('z', 2.99), s('z', 3.0)), ('Grey Zone', 'Grey Zone', 'Safe Zone'))
        self.assertEqual((s('sloan', .05), s('sloan', .10), s('sloan', .20), s('sloan', .2001), s('sloan', -.016)), ('Low Risk', 'Moderate', 'High Risk', 'Very High', 'Low Risk'))
        self.assertEqual((s('cce', 1.0), s('cce', 1.0001), s('cce', .8), s('cce', .4), s('cce', .3999)), ('Strong', 'Outstanding', 'Strong', 'Weak', 'Major Concern'))
        self.assertEqual((s('dscr', .9999), s('dscr', 1.0)), ('Insufficient', 'Sufficient'))
        self.assertEqual((s('ohl', .5), s('ohl', .5001)), ('Not Flagged', 'Distress'))
        self.assertEqual((s('bf', 1.0), s('bf', 1.0001)), ('Within Cut-off', 'Exceeds Cut-off'))
        self.assertEqual((s('bfmad', .006), s('bfmad', .0061), s('bfmad', .012), s('bfmad', .015), s('bfmad', .0151)), ('Close', 'Acceptable', 'Acceptable', 'Marginal', 'Non-conformity'))

class Direction(unittest.TestCase):
    def test_score_direction(self):
        for k in RATED + NOTRATED:
            if not D[k][8] and not is_rated(k): continue
            c = default_cuts(k); lo, hi = min(c) - 10 * (abs(c[-1] - c[0]) or 1), max(c) + 10 * (abs(c[-1] - c[0]) or 1)
            sl, sh = make(k, lo, [], '')['score'], make(k, hi, [], '')['score']
            self.assertTrue(sh > sl if D[k][2] else sl > sh, k); self.assertTrue(0 <= min(sl, sh) and max(sl, sh) <= 100)
    def test_score_anchors_40_75_regardless_of_category_count(self):
        for k in RATED:
            if CLS[k]['mode'] != 'cuts' or len(CLS[k]['cuts'][GEN]) < 2: continue
            c = CLS[k]['cuts'][GEN]; vals = [make(k, x, [], '')['score'] for x in (c[0], c[-1])]
            self.assertAlmostEqual(sorted(vals)[0], 40, 6); self.assertAlmostEqual(sorted(vals)[1], 75, 6)
        for k in ('dscr', 'ohl', 'bf'): self.assertAlmostEqual(make(k, CLS[k]['cuts'][GEN][0], [], '')['score'], 50, 6)
    def test_score_continuous_at_boundaries(self):
        for k in RATED:
            for c in CLS[k]['cuts'][GEN]:
                a, b = make(k, c - 1e-11, [], '')['score'], make(k, c + 1e-11, [], '')['score']; self.assertAlmostEqual(a, b, 4, k)

class EdgeValues(unittest.TestCase):
    def test_missing_values(self):
        for k in D:
            for v in (None, float('nan'), float('inf'), -float('inf')):
                m = make(k, v, [], ''); self.assertEqual((m['status'], m['score'], m['value']), ('N/A', None, None), (k, v))
    def test_zero_negative_extreme(self):
        for k in D:
            for v in (0, -1, -1e9, 1e9, 1e-12):
                m = make(k, v, [], '')
                if m['score'] is not None: self.assertTrue(0 <= m['score'] <= 100, (k, v))
                self.assertTrue(m['status'] in (CLS[k]['labels'] or ['Not Rated']), (k, v))
    def test_negative_ebitda_with_net_debt_is_weakest(self):
        cur, pri = pair(ebitda=-20, ebit=-60, dep=40)
        M = core.compute(cur, pri, 5000.0, None, GEN)
        self.assertEqual((M['nde']['status'], M['nde']['score']), ('Highly Leveraged', 0.0)); self.assertTrue(M['nde']['worst'])
    def test_negative_equity_with_debt_is_weakest(self):
        cur, pri = pair(equity=-50)
        M = core.compute(cur, pri, 5000.0, None, GEN); self.assertEqual((M['de']['status'], M['de']['score']), ('Not Rated', 0.0))
    def test_net_cash_not_flagged(self):
        cur, pri = pair(debt=0, cash=500)
        M = core.compute(cur, pri, 5000.0, None, GEN); self.assertEqual(M['nde']['status'], 'Minimal')

class Profiles(unittest.TestCase):
    def test_cap_profile_differs_where_documented(self):
        for k in ('cr', 'icr', 'nde', 'ffod'): self.assertNotEqual(CLS[k]['cuts'][GEN], CLS[k]['cuts'][CAP], k)
        self.assertEqual(make('nde', 3.5, [], '', GEN)['status'], 'Significant'); self.assertEqual(make('nde', 3.5, [], '', CAP)['status'], 'Intermediate')
    def test_every_metric_under_both_profiles(self):
        cur, pri = pair()
        for prof in (GEN, CAP):
            M = core.compute(cur, pri, 5000.0, None, prof)
            self.assertEqual(set(M), set(D) - set()) if False else self.assertTrue(set(D) <= set(M) | {'bf', 'bfmad'})
            for k, m in M.items(): self.assertEqual(m['profile'], prof)
    def test_basis_tags(self):
        self.assertEqual(make('cr', 1.2, [], '', GEN)['basis'], core.BASIS['banking']); self.assertEqual(make('cr', 1.2, [], '', CAP)['basis'], core.BASIS['indicative'])
        self.assertEqual(make('zpp', 2, [], '')['basis'], core.BASIS['lecture']); self.assertEqual(make('de', 1, [], '')['basis'], core.BASIS['internal'])

class Overrides(unittest.TestCase):
    def test_custom_override_changes_class_and_keeps_source(self):
        m = make('zpp', 2.0, [], '', GEN, ovr={'zpp': [1.5, 1.9]})
        self.assertEqual((m['status'], m['custom']), ('Safe Zone', True)); self.assertEqual(m['def_cuts'], [1.10, 2.60]); self.assertEqual(m['cuts'], [1.5, 1.9])
        self.assertEqual(make('zpp', 2.0, [], '', GEN)['status'], 'Grey Zone')
    def test_override_equal_to_default_is_not_custom(self): self.assertFalse(make('zpp', 2.0, [], '', GEN, ovr={'zpp': [1.10, 2.60]})['custom'])
    def test_invalid_override_ignored(self):
        for bad in ([2.6, 1.1], [1.1, 1.1], [1.1], [1.1, float('nan')], ['a', 'b'], [1, 2, 3]):
            m = make('zpp', 2.0, [], '', GEN, ovr={'zpp': bad}); self.assertFalse(m['custom']); self.assertEqual(m['cuts'], [1.10, 2.60]); self.assertFalse(cuts_valid('zpp', bad))
    def test_valid_ordering_prevents_gaps_overlaps(self):
        self.assertTrue(cuts_valid('nde', [1, 2, 3, 4, 5])); self.assertFalse(cuts_valid('nde', [1, 3, 2, 4, 5]))
    def test_notrated_anchor_override_changes_score_not_label(self):
        a, b = make('de', 1.5, [], '', GEN), make('de', 1.5, [], '', GEN, ovr={'de': [3.0, 1.0]})
        self.assertEqual((a['status'], b['status']), ('Not Rated', 'Not Rated')); self.assertNotEqual(a['score'], b['score']); self.assertTrue(b['custom'])
        self.assertFalse(cuts_valid('de', [1.0, 3.0]))     # lower-is-better anchors must descend
    def test_override_moves_score_and_shi(self):
        cur, pri = pair(); base = core.shi(core.compute(cur, pri, 5000.0, None, GEN))['score']
        s2 = core.shi(core.compute(cur, pri, 5000.0, None, GEN, {'cr': [3.0, 4.0]}))['score']; self.assertLess(s2, base)
    def test_restore_defaults_equivalent(self):
        cur, pri = pair(); a = core.shi(core.compute(cur, pri, 5000.0, None, GEN))['score']
        b = core.shi(core.compute(cur, pri, 5000.0, None, GEN, {k: default_cuts(k) for k in D}))['score']; self.assertAlmostEqual(a, b, 9)

class SHI(unittest.TestCase):
    def test_weights_and_pillars(self):
        cur, pri = pair(); M = core.compute(cur, pri, 5000.0, None, GEN); S = core.shi(M)
        self.assertEqual(set(S['pillars']), set(core.PILLAR_W))
        tot = sum(m['weight'] for m in M.values() if m['score'] is not None); manual = sum(m['weight'] * m['score'] for m in M.values() if m['score'] is not None) / tot
        self.assertAlmostEqual(S['raw'], manual, 9); self.assertTrue(0 <= S['score'] <= 100); self.assertIn(S['status'], core.SHI_LABELS)
    def test_band_edges(self):
        self.assertEqual((core.band(39.99), core.band(40), core.band(74.99), core.band(75)), ('Weak', 'Moderate', 'Moderate', 'Strong'))
    def test_missing_data_renormalises(self):
        cur, pri = pair(); M = core.compute(cur, pri, None, None, GEN); self.assertEqual(M['z']['status'], 'N/A'); S = core.shi(M); self.assertTrue(S['score'] is not None and S['coverage'] < 1)
    def test_cap_when_distress(self):
        cur, pri = pair(); M = core.compute(cur, pri, 5000.0, None, GEN)
        for m in M.values():
            if m['score'] is not None and m['weight']: m['score'] = 95.0
        M['zpp'] = make('zpp', 0.5, [], '', GEN); M['zpp']['score'] = 95.0; S = core.shi(M)
        self.assertIsNotNone(S['cap']); self.assertLess(S['score'], 75); self.assertEqual(S['status'], 'Moderate')

class Benford(unittest.TestCase):
    def test_mad_labels_from_single_source(self):
        import numpy as np
        rng = np.random.default_rng(1); vals = list(10 ** rng.uniform(0, 5, 20000))          # log-uniform => Benford-conforming
        r = core.benford_values([('src', 'item%d' % i, 'p', v) for i, v in enumerate(vals)])
        self.assertIn(r['mad_class'], CLS['bfmad']['labels']); self.assertEqual(r['mad_class'], CLS['bfmad']['labels'][classify(r['mad'], CLS['bfmad']['cuts'][GEN], CLS['bfmad']['closed'])])
        self.assertEqual(r['mad_class'], 'Close')
    def test_non_benford_flags(self):
        r = core.benford_values([('src', 'item%d' % i, 'p', 5000 + i) for i in range(300)])   # every number starts with 5
        self.assertTrue(r['fail']); self.assertEqual(r['mad_class'], 'Non-conformity')
        M = core.compute(*pair(), 5000.0, r, GEN)
        self.assertEqual((M['bf']['status'], M['bfmad']['status']), ('Exceeds Cut-off', 'Non-conformity')); self.assertTrue(M['bf']['worst'])
if __name__ == '__main__': unittest.main()
