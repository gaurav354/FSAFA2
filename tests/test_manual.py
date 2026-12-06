import os, unittest
import core, guide, sync_manual
class ManualSync(unittest.TestCase):
    def test_manual_matches_engine(self):
        s = open(sync_manual.P, encoding='utf-8').read(); t, r = sync_manual.build()
        self.assertIn(t, s); self.assertIn(r, s)
    def test_no_generic_labels(self):
        for f in ('USER_MANUAL.md', 'README.md'):
            txt = open(os.path.join(os.path.dirname(sync_manual.P), f), encoding='utf-8').read()
            for w in ('Adverse', 'Decent', 'Excellent'): self.assertNotIn(w, txt)
if __name__ == '__main__': unittest.main()
