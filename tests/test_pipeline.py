"""NSE-XML parsing -> metrics -> Benford -> Excel export, using a synthetic (not real) filing. Live Yahoo / real NSE files need deployment tests."""
import io, os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np, openpyxl
import core
CR = 1e7
def xml(fy_end, scale):
    rng = np.random.default_rng(int(scale * 100)); facts = dict(RevenueFromOperations=1000, OtherIncome=20, DepreciationDepletionAndAmortisationExpense=60, FinanceCosts=40, ProfitBeforeTax=140, TaxExpense=35,
        ProfitLossForPeriod=105, Expenses=880, Assets=1500, CurrentAssets=600, CurrentLiabilities=400, Liabilities=900, Equity=600, OtherEquity=300, Inventories=120,
        TradeReceivablesCurrent=180, CashAndCashEquivalents=100, CurrentInvestments=50, NoncurrentInvestments=100, BorrowingsNoncurrent=300, BorrowingsCurrent=200,
        CashFlowsFromUsedInOperatingActivities=170, CashFlowsFromUsedInInvestingActivities=-120, CashFlowsFromUsedInFinancingActivities=-30,
        InterestPaidClassifiedAsFinancingActivities=40, RepaymentsOfBorrowingsClassifiedAsFinancingActivities=80, PurchaseOfPropertyPlantAndEquipmentClassifiedAsInvestingActivities=110)
    start = f"{int(fy_end[:4]) - 1}{fy_end[4:]}"; s = ['<xbrli:xbrl xmlns:xbrli="http://www.xbrl.org/2003/instance" xmlns:in-capmkt="http://www.sebi.gov.in/xbrl/in-capmkt">',
        f'<xbrli:context id="D"><xbrli:entity><xbrli:identifier scheme="http://www.nseindia.com/Symbol">TESTCO</xbrli:identifier></xbrli:entity><xbrli:period><xbrli:startDate>{start}</xbrli:startDate><xbrli:endDate>{fy_end}</xbrli:endDate></xbrli:period></xbrli:context>',
        f'<xbrli:context id="I"><xbrli:entity><xbrli:identifier scheme="http://www.nseindia.com/Symbol">TESTCO</xbrli:identifier></xbrli:entity><xbrli:period><xbrli:instant>{fy_end}</xbrli:instant></xbrli:period></xbrli:context>']
    inst = {'Assets', 'CurrentAssets', 'CurrentLiabilities', 'Liabilities', 'Equity', 'OtherEquity', 'Inventories', 'TradeReceivablesCurrent', 'CashAndCashEquivalents', 'CurrentInvestments', 'NoncurrentInvestments', 'BorrowingsNoncurrent', 'BorrowingsCurrent'}
    for k, v in facts.items(): s.append(f'<in-capmkt:{k} contextRef="{"I" if k in inst else "D"}" unitRef="INR" decimals="-5">{v * scale * CR:.0f}</in-capmkt:{k}>')
    for i, v in enumerate(10 ** rng.uniform(3, 8, 250)): s.append(f'<in-capmkt:OtherItem{i} contextRef="D" unitRef="INR">{v:.0f}</in-capmkt:OtherItem{i}>')
    s.append('</xbrli:xbrl>'); return '\n'.join(s).encode()

class Pipeline(unittest.TestCase):
    def test_xml_to_metrics_to_excel(self):
        parsed = sorted([core.parse_xbrl(xml('2025-03-31', 0.9)), core.parse_xbrl(xml('2026-03-31', 1.0))], key=lambda p: p['fy'])
        cur, pri = core.extract_fin(parsed[1]['tags']), core.extract_fin(parsed[0]['tags'])
        self.assertAlmostEqual(cur['ebitda'], 240); self.assertAlmostEqual(cur['net_debt'], 350)
        bf = core.benford(parsed); self.assertIn(bf['mad_class'], core.CLS['bfmad']['labels'])
        for prof in (core.GEN, core.CAP):
            M = core.compute(cur, pri, 5000.0, bf, prof); S = core.shi(M)
            self.assertTrue(all(m['status'] for m in M.values())); self.assertTrue(0 <= S['score'] <= 100)
            self.assertEqual(M['bfmad']['status'], bf['mad_class']); self.assertAlmostEqual(M['nde']['value'], 350 / 240)
        wb = openpyxl.load_workbook(io.BytesIO(core.benford_excel(bf, 'TESTCO · test'))); self.assertTrue(len(wb.sheetnames) >= 1)
        text = ' '.join(str(c.value) for ws in wb for r in ws.iter_rows() for c in r if c.value is not None); self.assertIn(bf['mad_class'], text)
    def test_non_annual_file_rejected(self):
        with self.assertRaises(Exception): core.parse_xbrl(b'<x/>')
if __name__ == '__main__': unittest.main()
