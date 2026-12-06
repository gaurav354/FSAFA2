"""Synthetic statements (₹ crore) used by the tests – no network needed."""
def fin(scale=1.0, **over):
    f = dict(rev=1000, other_inc=20, dep=60, fin=40, pbt=140, tax=35, pat=105, expenses=880, pat_owner=105, eps=10.5, eps_basic=10.5, eps_diluted=10.4,
             ebit=180, ebitda=240, ta=1500, ca=600, cl=400, tl=900, equity=600, re=300, inv=120, rec=180, cash=100, bank=0.0, cur_inv=50, nc_inv=100, eq_inv=0.0,
             debt=500, cfo=170, cfi=-120, cff=-30, cfo_rep=170, cfi_rep=-120, cfi_adj=None, int_paid=40, repay=80, capex=110, noa=1000)
    f = {k: (v * scale if isinstance(v, (int, float)) and k not in ('eps', 'eps_basic', 'eps_diluted') else v) for k, v in f.items()}
    f.update(over); f['liquid'] = f['cash'] + f['bank'] + f['cur_inv']; f['net_debt'] = f['debt'] - f['liquid']
    return f
def pair(**over_cur):
    pri = fin(0.9); cur = fin(1.0, **over_cur)
    return cur, pri
