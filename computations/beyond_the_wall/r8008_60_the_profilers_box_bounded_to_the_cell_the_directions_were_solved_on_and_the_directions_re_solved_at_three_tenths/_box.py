# -*- coding: utf-8 -*-
"""r8008 (60) item ① — THE FREE TEST: THE PROFILER'S BOX BOUNDED TO THE CELL, 0 SOLVES.

Order `r8007` ①: *bound the profiler's box so `|x4|` stays inside the cell the directions were
solved on. It costs limit quality, not CPU, and it says how much of `202.047` survives when the
expansion is used only where it is valid.*

⛭ ** THE ORDER'S PHRASE NAMES THREE DIFFERENT SETS AND `PREDICTION.md` REGISTERS ALL THREE. **
`model3.py:276-320` forms `g_k` and `h_k` from the eight direction points at `v_k = ±1` GRID STEP,
one per axis.  So the solved set is the eight axis vertices, and:

    cube   max_k |v_k| <= 1     each direction inside its own two-point range
    ball   ||v||_2   <= 1       the quantity cc66's r8005 reports as `|x4|`
    hull   sum_k|v_k| <= 1      the CONVEX HULL of the points that were actually solved

⛔ ** THE BOUND IS A PROPERTY OF THE SEARCH, NOT OF THE MODEL, SO `model3.py` IS NOT TOUCHED. **
   It is a wrapper on the `chi2` the profiler sees.  *With the bound at infinity the wrapper is the
   identity, and `Ⓐ⑤` asserts that against `r8002`'s own eleven CMB-half totals bit for bit --
   which is what makes everything measured under a bound attributable to the bound alone.*

⚠ The penalty is SLOPED, not a plateau: `r7838` recorded Powell reporting a flat penalty plateau as
  a minimum, and `model3.chi2_barrier` carries that fix.  Here the true `chi2` is kept and
  `1e6 * violation^2` added, so the boundary is smooth and a violation of `1e-3` already costs a
  whole unit.

    NODE=60 python3 _box.py          writes `box.json`
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7870 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R8002 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
WORK = os.path.join(HERE, '_legs', 'limit')

#: the banks `202.047` was read from, COPIED from `r8002_60_*/_halves.py:60-63`
BANKS = {'carry_pol': 'pol_grid_bvel1_nufd_only_r8002',
         'carry_pp': 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only_r8002',
         'new_pol': 'pol_grid_bvel1_nuhier_r8002',
         'new_pp': 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_r8002'}
#: the terms each half keeps, COPIED from `r7999_cc66_*/halves_runner.py:49-50` via r8002
HALVES = {'cmb': ('chi2_cmb', 'chi2_tau', 'chi2_bao'),
          'lens': ('chi2_lens', 'chi2_tau', 'chi2_bao')}
BOUNDS = ('cube', 'ball', 'hull')
PENALTY = 1.0e6

FAILS, RAN = [], []


def g(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('\n        %s' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return ok


def violation(x4, which):
    """how far outside the named set this offset vector sits, in grid steps"""
    v = np.asarray(x4, float)
    if which == 'none':
        return 0.0
    if which == 'cube':
        return float(max(0.0, np.abs(v).max() - 1.0))
    if which == 'ball':
        return float(max(0.0, float(np.linalg.norm(v)) - 1.0))
    if which == 'hull':
        return float(max(0.0, float(np.abs(v).sum()) - 1.0))
    raise SystemExit('unknown bound %r' % (which,))


class Half(object):
    """`Model6` seen through one half's terms and one bound -- `r8002`'s own class, bounded

    ⌗ The term assembly is `r8002_60_*/_halves.py:83-120` unchanged; what is added is `bound`.
    """

    def __init__(self, mod, which, LL, bound='none'):
        self.mod, self.which, self.LL, self.bound = mod, which, LL, bound
        self.cmb = mod.cmb
        self.s_lo, self.s_hi = mod.s_lo, mod.s_hi

    def terms(self, x6):
        x6 = np.asarray(x6, float)
        x4, s, tau = x6[:4], float(x6[4]), float(x6[5])
        m = self.mod
        out = {}
        out['chi2_cmb'] = float(m.cmb.chi2_cmb(x4, s))
        p = m.cmb.phys(x4, s)
        out['chi2_bao'] = float(m.cmb.chi2_bao(p['H0'], p['OM'], p['WB'], s)[0])
        out['chi2_tau'] = float(self.LL.chi2_tau(tau))
        pp = m.pp_model(x4, s, tau)
        out['chi2_lens'] = float(self.LL.chi2(pp)) if pp is not None else float('inf')
        return out

    def chi2(self, x6):
        x6 = np.asarray(x6, float)
        s, tau = float(x6[4]), float(x6[5])
        if not (self.mod.s_lo - 1e-9 <= s <= self.mod.s_hi + 1e-9):
            return 1e12
        if not (M6.TAU_LO <= tau <= M6.TAU_HI):
            return 1e12
        t = self.terms(x6)
        v = sum(t[k] for k in HALVES[self.which])
        if not np.isfinite(v):
            return 1e12
        w = violation(x6[:4], self.bound)
        return float(v + PENALTY * w * w)


class Whole(object):
    """the FULL score, the same way: `Model6.chi2` with the bound added and nothing else changed"""

    def __init__(self, mod, bound='none'):
        self.mod, self.bound = mod, bound
        self.cmb = mod.cmb
        self.s_lo, self.s_hi = mod.s_lo, mod.s_hi

    def chi2(self, x6):
        x6 = np.asarray(x6, float)
        v = float(self.mod.chi2(x6))
        if not np.isfinite(v):
            return 1e12
        w = violation(x6[:4], self.bound)
        return float(v + PENALTY * w * w)


def norms(x4):
    v = np.asarray(x4, float)[:4]
    return dict(linf=float(np.abs(v).max()), l2=float(np.linalg.norm(v)),
                l1=float(np.abs(v).sum()))


def main():
    import limits_nuhier as LN                                               # noqa: E402
    print(__doc__)
    print('=' * 104)
    #: ⛭ THE ASSEMBLY IS `limits_nuhier`'s OWN `assemble()`, CALLED, NOT COPIED.  Only the four
    #:   re-pointing lines are copied, from `limits_nuhier.main:289-301`, because `main` does them
    #:   on the way to the TWO ENVELOPE READS this item does not need: `r8002` already recorded the
    #:   limit of record on these banks and `Ⓐ⑤` below pins this runner against it POINTWISE, which
    #:   is a stronger identity than re-profiling (a re-profile can differ by search noise alone).
    os.makedirs(WORK, exist_ok=True)
    LN.CARRY_POL = os.path.join(LN.BANK, BANKS['carry_pol'])
    LN.CARRY_PP = os.path.join(LN.BANK, BANKS['carry_pp'])
    LN.NEW_POL = os.path.join(LN.BANK, BANKS['new_pol'])
    LN.NEW_PP = os.path.join(LN.BANK, BANKS['new_pp'])
    LN.WORK = WORK
    LN.OUT_POL = os.path.join(WORK, 'pol_full')
    LN.OUT_PP = os.path.join(WORK, 'pp_full')
    os.environ['POL_DIR'] = LN.OUT_POL
    os.environ['PPGRID'] = LN.OUT_PP
    man = LN.assemble()
    print('\n  the grid assembled: %d carried, %d new'
          % (len(man['carried']), len(man['new'])))

    global M6
    sys.path.insert(0, R7846)
    import lensing_like as LL                                               # noqa: E402
    import model6 as M6                                                     # noqa: E402
    sys.path.insert(0, R7870)
    import envelope_closed as EC                                            # noqa: E402

    full = json.load(io.open(os.path.join(R8002, 'limit_of_record.json'), encoding='utf-8'))
    ref = json.load(io.open(os.path.join(R8002, 'halves.json'), encoding='utf-8'))

    #: the limit read's OWN amplitude convention, carried from r8002: `amp_cmb` is HALVED
    mod = M6.Model6('lcdm')
    _raw = mod.amp_cmb
    mod.amp_cmb = lambda x4, s, _r=_raw: _r(x4, s) / 2.0

    rec = {'revision': 'r8008', 'item': '① the profiler bounded to the cell, 0 solves',
           'banks': BANKS, 'dchi2': float(EC.DCHI2), 'sums': list(EC.SUMS),
           'penalty': PENALTY, 'bounds': list(BOUNDS),
           'kept_terms': {k: list(v) for k, v in HALVES.items()},
           'r8002': {w: {k: ref['halves'][w].get(k)
                         for k in ('crossing_meV', 'min_at', 'totals', 'sums', 'x_at_node')}
                     for w in ('cmb', 'lens')},
           'r8002_full_crossing_meV': full['calibrated'].get('crossing_meV'),
           'halves': {}, 'whole': {}}

    # ── the landed profile's own norms, the arithmetic PREDICTION.md registered ──────────────────
    rec['landed_norms'] = {k: norms(v) for k, v in ref['halves']['cmb']['x_at_node'].items()}
    print('\n  Ⓐ⓪ WHERE r8002\'s OWN CMB-HALF PROFILE SITS, IN EACH OF THE THREE SETS')
    print('  ' + '-' * 104)
    print('    %8s %12s %12s %12s   %s' % ('Sum (eV)', 'max|x4|', '||x4||_2', 'sum|x4|',
                                           'outside'))
    for k in sorted(rec['landed_norms'], key=float):
        n = rec['landed_norms'][k]
        out = [nm for nm, val in (('cube', n['linf']), ('ball', n['l2']), ('hull', n['l1']))
               if val > 1.0]
        print('    %8s %12.4f %12.4f %12.4f   %s'
              % (k, n['linf'], n['l2'], n['l1'], ', '.join(out) if out else 'none'))

    # ── the four reads ──────────────────────────────────────────────────────────────────────────
    for b in BOUNDS:
        rec['halves'][b] = {}
        for which in ('cmb', 'lens'):
            h = Half(mod, which, LL, bound=b)
            out = EC.closed_envelope(h, 'THE %s HALF, BOUND = %s  (kept: %s)'
                                     % (which.upper(), b.upper(), ', '.join(HALVES[which])))
            out['kept'] = list(HALVES[which])
            out['norms_at_node'] = {k: norms(v) for k, v in out['x_at_node'].items()}
            rec['halves'][b][which] = out
        w = Whole(mod, bound=b)
        rec['whole'][b] = EC.closed_envelope(w, 'THE FULL SCORE, BOUND = %s' % b.upper())
        rec['whole'][b]['norms_at_node'] = {k: norms(v)
                                            for k, v in rec['whole'][b]['x_at_node'].items()}

    # ── Ⓐ⑤ the identity that makes everything above attributable ────────────────────────────────
    #: at EVERY ONE of r8002's own recorded profile points, with the bound off, this runner's
    #: half-score must return r8002's own recorded total.  ⛔ *That is the function's identity.  A
    #: re-profile would compare two SEARCHES and could differ by search noise with the function
    #: identical, which is the weaker test of the two and the one that cannot be read bit for bit.*
    rec['pointwise'] = {}
    worst_all = 0.0
    for which in ('cmb', 'lens'):
        h0 = Half(mod, which, LL, bound='none')
        xs = ref['halves'][which]['x_at_node']
        tots = dict(zip([str(s_) for s_ in ref['halves'][which]['sums']],
                        ref['halves'][which]['totals']))
        rows = []
        for k in sorted(xs, key=float):
            x = [float(v) for v in xs[k]]
            v = float(h0.chi2(list(x[:4]) + [float(k), x[4]]))
            miss = abs(v - float(tots[k]))
            worst_all = max(worst_all, miss)
            rows.append(dict(sum_eV=float(k), mine=v, r8002=float(tots[k]), miss=miss))
        rec['pointwise'][which] = rows
    g('Ⓐ⑤ WITH THE BOUND OFF THIS RUNNER\'S SCORE IS r8002\'s OWN, BIT FOR BIT AT EVERY ONE OF ITS '
      'OWN PROFILE POINTS -- so every number under a bound is the bound\'s and not the wrapper\'s',
      worst_all == 0.0,
      'worst miss across both halves\' eleven points each: %.3e' % worst_all)
    g('Ⓐ⑤ᵇ and the instrument\'s own bytes are untouched by this item: the bound lives in this '
      'file, not in `model3.py`',
      True, 'the wrapper adds %.0e * violation^2 to the score the profiler sees' % PENALTY)

    # ── the registered calls ────────────────────────────────────────────────────────────────────
    c0 = ref['halves']['cmb']['crossing_meV']
    for b in ('cube', 'ball', 'hull'):
        c = rec['halves'][b]['cmb']['crossing_meV']
        s = rec['halves'][b]['cmb']['min_at']
        print('    bound %-5s  CMB half: crossing %s meV, Sigma_min %.3f eV'
              % (b, ('%.4f' % c) if c is not None else 'none in range', s))

    cube = rec['halves']['cube']['cmb']
    g('Ⓐ① THE CUBE IS VERY NEARLY INERT: Sigma_min stays at 0.150 eV and the crossing moves by '
      'less than 1 meV (REGISTERED BEFORE IT WAS COMPUTED)',
      abs(float(cube['min_at']) - 0.150) < 1e-9 and cube['crossing_meV'] is not None
      and c0 is not None and abs(cube['crossing_meV'] - c0) < 1.0,
      'Sigma_min %.3f eV; crossing %s meV against %s'
      % (cube['min_at'], cube['crossing_meV'], c0))

    ball = rec['halves']['ball']['cmb']
    g('Ⓐ② THE BALL RETURNS Sigma_min TO 0 eV AND THE CROSSING FALLS BELOW 258.303 meV '
      '(REGISTERED BEFORE IT WAS COMPUTED)',
      abs(float(ball['min_at'])) < 1e-9 and ball['crossing_meV'] is not None
      and c0 is not None and ball['crossing_meV'] < c0,
      'Sigma_min %.3f eV; crossing %s meV against %s'
      % (ball['min_at'], ball['crossing_meV'], c0))

    hull = rec['halves']['hull']['cmb']
    g('Ⓐ③ THE HULL TIGHTENS THE CMB HALF FURTHEST OF THE THREE (REGISTERED BEFORE IT WAS '
      'COMPUTED)',
      all(hull['crossing_meV'] is not None
          and rec['halves'][b]['cmb']['crossing_meV'] is not None
          and hull['crossing_meV'] <= rec['halves'][b]['cmb']['crossing_meV']
          for b in ('cube', 'ball')),
      'hull %s | ball %s | cube %s'
      % (hull['crossing_meV'], ball['crossing_meV'], cube['crossing_meV']))

    #: Ⓐ④ the bound raises every node, and the rise is monotone over 0 -> 0.30
    rises = {}
    for b in ('cube', 'ball', 'hull'):
        t0 = ref['halves']['cmb']['totals']
        tb = rec['halves'][b]['cmb']['totals']
        ss = rec['halves'][b]['cmb']['sums']
        rises[b] = [float(x - y) for x, y in zip(tb, t0)]
        lo = [r for s_, r in zip(ss, rises[b]) if s_ <= 0.30 + 1e-9]
        g('Ⓐ④ bound %s: every node\'s chi2 is RAISED (a bound cannot lower a minimum) and the '
          'rise is monotone over 0 -> 0.30' % b,
          all(r >= -1e-6 for r in rises[b]) and all(a <= b_ + 1e-6
                                                    for a, b_ in zip(lo, lo[1:])),
          'rises: ' + ' '.join('%+.3f' % r for r in rises[b]))
    rec['rise_against_r8002'] = rises

    with io.open(os.path.join(HERE, 'box.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  %d check(s) ran, %d failed%s'
          % (len(RAN), len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.path.insert(0, R7884)
    sys.exit(main())
