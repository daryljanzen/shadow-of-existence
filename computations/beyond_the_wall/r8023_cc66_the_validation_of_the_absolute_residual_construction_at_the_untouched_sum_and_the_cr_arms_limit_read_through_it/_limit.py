# -*- coding: utf-8 -*-
"""r8023 (cc66) (66) ② -- THE LIMIT READ THROUGH THE RESIDUAL CONSTRUCTION, CAMB LIVE FOR THE BULK.

Order `r8023` (69): ② runs *only if ① passes*, and `_val.py` returned **PASS**, 8 of 8 at all four
thresholds.  What is read is `r8021_cc66_*/PREDICTION.md` ②, registered at `d91042ec2`:

  * the CR arm of record's 95 per cent limit on Σ and `Σ_min`, through the construction -- CAMB live
    for the bulk, δ expanded by ⒥, this seat's restarts, the 555 ladder -- **unbounded and
    hull-bounded**, with **both halves separately**;
  * 60's two new sum nodes used **where they extend the ladder**, and the ladder printed node by node;
  * `limits_nuhier.py:406-410`'s `_mod()` **applied** -- the halving reaches the nine bandpowers;
  * the **`lcdm` control through the same construction**, against the reference's `46.552628` meV;
  * the limit read **twice**, the second with the validation's worst-point error added coherently to
    δ, the spread reported as the construction's error on `Σ_min` in meV.

** WHAT THE MODEL IS, IN ONE LINE. **  δ was built as `δ_b = A_cr·m_cr,b − A_camb·m_camb,b`, so the
arm's own amplitude-fitted CMB model is recovered EXACTLY by adding δ back:

    M_b(x4, Σ, τ)  =  A_camb(x4, Σ, τ)·m_camb,b(x4, Σ, τ)  +  δ_b(x4, Σ)

with `m_camb` live CAMB-LCDM at the ARM's OWN physical parameters on the banked 555 ladder and
`A_camb` `score_ttteee`'s one closed-form amplitude.  The lensing half is the same identity: δ_lens
was built as the HALVED arm minus CAMB's own bandpowers, so `bp_camb_live + δ_lens` is the halved
arm prediction `_mod()` asks for, and no second halving is applied on top of it.

** THE THREE CHOICES THIS FILE MAKES THAT THE REGISTER DID NOT MAKE FOR IT, STATED HERE. **

  ⓐ **The hull.**  "Hull-bounded" is read as the CONVEX HULL OF THE STENCIL POINTS -- the eight
    `±1` direction solves and the centre -- which is the cross-polytope `Σ_k |x_k| ≤ 1`, not the cube
    `max_k |x_k| ≤ 1`.  `r8005` found the profiler at `|x4| = 1.47` "outside the unit cell the ±
    direction solves measure `g` and `h` on, in four directions at once"; four directions at once is
    the cross-polytope's constraint and not the cube's.  The cube is the looser reading and the
    unbounded column (`|x_k| ≤ 6`, `model6.chi2_barrier`'s own bound) brackets it from the other side.
  ⓑ **The BAO term** is `distances.chi2_bao(H0, Ω_m, r_drag, E)` with `r_drag` CAMB's OWN derived
    drag horizon at that point -- the live analogue of `model3.bao_rdself` -- on **each arm's own
    expansion rate**: `E_leaf` for `cr` and `E_stack` for `lcdm`, exactly as `model3.ARMS` assigns
    them.  That is both the arm-of-record's reading and the reading the reference's `46.552628`
    was taken under, so the control is like for like.  `cr`'s value on `E_stack` is recorded at
    every node beside it, so the other reading is available without a new solve.
  ⓒ **τ.**  The CMB half is the REFERENCE's CMB half -- `chi2_cmb + chi2_tau + chi2_bao`, five free
    parameters, exactly `r7999`'s and `r8005`'s `KEPT` -- so τ is free in both halves and the τ prior
    is in both.  δ itself was built at `τ = 0.054` and is carried τ-INDEPENDENTLY, which is a
    limitation of this read and is reported with the τ each node lands at, not hidden.

Resumable: one JSON per `(variant, Σ)` under `_lim/`, an existing file skipped.

    python3 -I _limit.py cr_cmb_free            one variant
    python3 -I _limit.py --read                 re-read every finished variant, no solving
"""
import glob
import io
import json
import os
import sys
import time

import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R02 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
LEG = os.path.join(R02, '_legs', 'repaired')
os.environ.setdefault('POL_DIR', os.path.join(LEG, 'pol_full'))
os.environ.setdefault('PPGRID', os.path.join(LEG, 'pp_full'))
R05 = glob.glob(os.path.join(BW, 'r8005_cc66_*'))[0]
for p in (R05,
          glob.glob(os.path.join(BW, 'r7853_cc66_*'))[0],
          glob.glob(os.path.join(BW, 'r7846_60_*'))[0],
          glob.glob(os.path.join(BW, 'r7842_60_*'))[0],
          glob.glob(os.path.join(BW, 'r7749_70_*'))[0]):
    sys.path.insert(0, p)
from scipy.interpolate import CubicSpline                                    # noqa: E402

import _live as LV                                                           # noqa: E402
import distances as DI                                                       # noqa: E402
import lensing_like as LL                                                    # noqa: E402
import model3 as M3                                                          # noqa: E402
import model6 as M6                                                          # noqa: E402
import refit as R                                                            # noqa: E402
import score_ttteee as SC                                                    # noqa: E402

OUT = os.path.join(HERE, '_lim')
KEYS4 = ('H0', 'OM', 'WB', 'NS')
TAU0 = 0.054
#: the limit of record's own Σ grid (`envelope_closed.SUMS`) WITH 60's two new nodes inserted where
#: they extend it -- `r8022` ⓪ᵃ named `0.375` and `0.525` before solving them
SUMS = [0.0, 0.03, 0.06, 0.10, 0.15, 0.20, 0.25, 0.30, 0.375, 0.40, 0.50, 0.525, 0.60]
NEW_NODES = (0.375, 0.525)
#: the corpus's crossing: `_live.CROSS`, read off the module rather than retyped
CROSS = LV.CROSS
TAU_BOX = (0.02, 0.12)                       # `profile_likeforlike.BOX`'s own τ interval
X_FREE = 6.0                                 # `model6.chi2_barrier`'s own bound on |x_k|
#: the reference's CMB half on THIS ladder, `r8005` ⓪ / `r8007`'s `REF_CMB_HALF`
REF_CMB_HALF = 46.552628
#: bar (z)/(aa)/(bb)'s own yardstick: the mask's measured worth (`r8005`: 2.3579 % of 216.8641 meV)
MASK_MEV = 5.1135

VARIANTS = {}
for _arm, _tag in (('cr', 'cr'), ('lcdm', 'lcdm'), ('cr', 'crerr'), ('lcdm', 'camb')):
    for _half in ('cmb', 'joint'):
        for _b in ('free', 'hull'):
            VARIANTS['%s_%s_%s' % (_tag, _half, _b)] = dict(
                arm=_arm, lensing=(_half == 'joint'), bound=_b,
                with_error=(_tag == 'crerr'), zero_delta=(_tag == 'camb'))
#: ⛭ ** THE CONTROL'S OWN CONTROL, ADDED AT `r8023` BECAUSE THE CONTROL MISSED. **
#:   The register asks that the `lcdm` arm through the construction land near the reference's
#:   `46.552628` meV.  It does NOT -- it lands near `103` meV -- and TWO DIFFERENT THINGS can
#:   produce that miss, which bar (z) cannot distinguish on its own:
#:     ⒤ δ_lcdm itself: adding δ back gives the INSTRUMENT's `lcdm` arm, not CAMB, and the
#:        reference is pure CAMB (`profile_likeforlike`);
#:     ⒥ the PROTOCOL: `46.552628` is the reference's own 613-bin profile points RE-SCORED on
#:        the 555 ladder (`r8005` ⓪), whereas every read here is RE-PROFILED on the 555 ladder,
#:        and re-profiling at each sum can only flatten the rise, so it can only WEAKEN the limit.
#:   The `camb_*` variants are this file's identical ladder, protocol and bounds with **delta = 0**,
#:   so they are the reference's CMB half re-profiled on the 555 ladder and nothing else.  They
#:   separate ⒤ from ⒥ by subtraction, and WITHOUT them a missed (z) would be reported as the
#:   construction's failure when it may be the yardstick's.  Diagnostic, not a re-registered bar.


def _amp(m, F, d):
    den = float(m @ F @ m)
    return float(m @ F @ d) / den if den > 0 else float('nan')


class Construction(object):
    """⒥, the absolute reading, on one arm: the base spline over the banked sums plus the stencil"""

    def __init__(self, arm, zero_delta=False):
        self.arm = arm
        self.zero_delta = bool(zero_delta)
        path = os.path.join(HERE, 'delta_%s.json' % arm)
        D = json.load(io.open(path, encoding='utf-8'))
        self.D, P = D, D['points']
        self.tau_built = float(D['tau'])
        nodes = sorted(((float(v['sum']), k) for k, v in P.items()
                        if not v['off'] and float(v['sum']) >= 0.0))
        self.node_tags = [k for _, k in nodes]
        self.node_sums = np.asarray([s for s, _ in nodes], float)
        self.extends = [s for s in self.node_sums if float(s) in NEW_NODES]
        dc = lambda k: np.asarray(P[k]['delta_cmb'], float)                  # noqa: E731
        dl = lambda k: np.asarray(P[k]['delta_lens'], float)                 # noqa: E731
        self.base_c = CubicSpline(self.node_sums, np.array([dc(k) for k in self.node_tags]), axis=0)
        self.base_l = CubicSpline(self.node_sums, np.array([dl(k) for k in self.node_tags]), axis=0)
        #: the six-node base too, so the EXTENSION's own effect is measurable and not assumed
        six = [(s, k) for s, k in nodes if float(s) not in NEW_NODES]
        self.base_c6 = CubicSpline(np.asarray([s for s, _ in six], float),
                                   np.array([dc(k) for _, k in six]), axis=0)
        d0c, d0l = dc('S000'), dl('S000')
        self.g_c, self.h_c, self.g_l, self.h_l = {}, {}, {}, {}
        for k in KEYS4:
            p, m = dc('%sp' % k), dc('%sm' % k)
            self.g_c[k], self.h_c[k] = (p - m) / 2.0, (p - 2.0 * d0c + m)
            p, m = dl('%sp' % k), dl('%sm' % k)
            self.g_l[k], self.h_l[k] = (p - m) / 2.0, (p - 2.0 * d0l + m)
        self.centre = dict(M3.ARMS[arm]['centre'])
        self.E = M3.ARMS[arm]['E']

    def delta(self, x4, s, half):
        if self.zero_delta:
            return np.zeros_like(self.base_c(0.0) if half == 'cmb' else self.base_l(0.0))
        b = (self.base_c if half == 'cmb' else self.base_l)(float(s))
        g = self.g_c if half == 'cmb' else self.g_l
        h = self.h_c if half == 'cmb' else self.h_l
        out = np.asarray(b, float).copy()
        for j, k in enumerate(KEYS4):
            out = out + g[k] * x4[j] + 0.5 * h[k] * x4[j] * x4[j]
        return out

    def phys(self, x4, s):
        c = self.centre
        return (c['H0'] + R.STEP['H0'] * x4[0], c['OM'] + R.STEP['OM'] * x4[1],
                c['WB'] + R.STEP['WB'] * x4[2], c['NS'] + R.STEP['NS'] * x4[3])

    def worst_validation_error(self):
        """the Δδ vectors at the validation's worst point, for the second read of the limit"""
        P = self.D['points']
        best, bk = -1.0, None
        sig = _SIG
        for k in KEYS4:
            for sg in ('p', 'm'):
                tag = '%s%s_S015' % (k, sg)
                if tag not in P:
                    continue
                x4 = np.zeros(4)
                x4[KEYS4.index(k)] = +1.0 if sg == 'p' else -1.0
                dcv = self.delta(x4, 0.15, 'cmb') - np.asarray(P[tag]['delta_cmb'], float)
                v = float(np.max(np.abs(dcv) / sig))
                if v > best:
                    best, bk = v, (tag, dcv,
                                   self.delta(x4, 0.15, 'lens')
                                   - np.asarray(P[tag]['delta_lens'], float))
        return dict(point=bk[0], max_sigma=best, d_cmb=bk[1], d_lens=bk[2])


_M6 = M6.Model6('lcdm')
_OK = _M6.cmb.ok
_F, _DAT = _M6.cmb.F, _M6.cmb.d
_SIG = np.sqrt(np.diag(SC.COV))[_OK]
_LAD = LV._LADDER


def chi2_point(con, s, x5, lensing, err=None):
    """one live-CAMB evaluation of the arm's own half, through the construction"""
    x4, tau = np.asarray(x5[:4], float), float(x5[4])
    h0, om, wb, ns = con.phys(x4, s)
    try:
        ls, tt, te, ee, raw, rd = LV.solve(h0, om, wb, ns, tau, float(s))
    except Exception:
        return 1e9, None
    m_camb = SC.bin_three(_LAD, np.interp(_LAD, ls, tt), np.interp(_LAD, ls, te),
                          np.interp(_LAD, ls, ee))[_OK]
    A_c = _amp(m_camb, _F, _DAT)
    if not np.isfinite(A_c):
        return 1e9, None
    M = A_c * m_camb + con.delta(x4, s, 'cmb')
    if err is not None:
        M = M + err['d_cmb']
    r = _DAT - M
    c2c = float(r @ _F @ r)
    c2t = float(LL.chi2_tau(tau))
    c2b = float(DI.chi2_bao(h0, om, rd, con.E))
    tot = c2c + c2t + c2b
    det = dict(chi2_cmb=c2c, chi2_tau=c2t, chi2_bao=c2b, rdrag=float(rd),
               chi2_bao_stack=float(DI.chi2_bao(h0, om, rd, DI.E_stack)),
               amp_camb=float(A_c), H0=h0, OM=om, WB=wb, NS=ns, tau=tau, sum=float(s))
    if lensing:
        bp = LL.bandpowers_from(np.arange(len(raw), dtype=float), raw) + con.delta(x4, s, 'lens')
        if err is not None:
            bp = bp + err['d_lens']
        c2l = float(LL.chi2(bp))
        det['chi2_lens'] = c2l
        tot += c2l
    det['total'] = float(tot)
    return float(tot), det


def _feasible(x5, bound):
    x4, tau = np.asarray(x5[:4], float), float(x5[4])
    if not (TAU_BOX[0] <= tau <= TAU_BOX[1]):
        return False
    if bound == 'hull':
        return float(np.sum(np.abs(x4))) <= 1.0 + 1e-12
    return float(np.max(np.abs(x4))) <= X_FREE


_EMU = {}


def emulator_start(arm, s, lensing, bound):
    """`r8005`'s own discipline: the LIVE profile starts from the EMULATED arm's own optimum

    The emulated arm is the thing the construction approximates, so its minimum is where the live
    one is looked for -- `r8005` ⒞ started every live re-profile from the emulator's point and
    found a COLLAPSED SIMPLEX, not a wrong optimum, which one restart cured.  Costs no CAMB solve.
    """
    key = (arm, lensing)
    if key not in _EMU:
        _EMU[key] = M6.Model6(arm) if lensing else M3.Model3(arm)
    mod = _EMU[key]

    def f(v):
        if not _feasible(v, bound):
            return 1e9
        x6 = np.concatenate([np.asarray(v[:4], float), [float(s)], [float(v[4])]])
        return float(mod.chi2(x6) if lensing else mod.chi2(x6[:5]))
    r = minimize(f, np.array([0.0, 0.0, 0.0, 0.0, TAU0], float), method='Nelder-Mead',
                 options=dict(xatol=1e-4, fatol=1e-4, maxfev=4000))
    return ([float(v) for v in r.x], float(r.fun)) if _feasible(r.x, bound)         else ([0.0, 0.0, 0.0, 0.0, TAU0], float('nan'))


def profile_node(con, s, x0, lensing, bound, err, maxfev):
    """`r8005`'s restart discipline: one pass, then a restart FROM WHERE IT STOPPED"""
    calls = [0]

    def f(v):
        if not _feasible(v, bound):
            return 1e9
        calls[0] += 1
        return chi2_point(con, s, v, lensing, err)[0]

    r1 = minimize(f, np.array(x0, float), method='Nelder-Mead',
                  options=dict(xatol=1e-3, fatol=5e-3, maxfev=maxfev))
    r2 = minimize(f, np.array(r1.x, float), method='Nelder-Mead',
                  options=dict(xatol=1e-3, fatol=5e-3, maxfev=maxfev))
    best = r2 if float(r2.fun) <= float(r1.fun) else r1
    tot, det = chi2_point(con, s, best.x, lensing, err)
    if det is None:
        raise RuntimeError('the minimiser landed where CAMB will not solve: Sum = %.3f' % s)
    det.update(x=[float(v) for v in best.x],
               x4_absmax=float(np.max(np.abs(best.x[:4]))),
               x4_absmax_sum=float(np.sum(np.abs(best.x[:4]))),
               pass1=float(r1.fun), pass2=float(r2.fun),
               restart_helped=bool(float(r2.fun) < float(r1.fun) - 1e-9),
               nfev=int(r1.nfev) + int(r2.nfev), calls=int(calls[0]),
               hit_maxfev=bool(r1.nfev >= maxfev or r2.nfev >= maxfev),
               start=[float(v) for v in x0])
    return det


def read_profile(sums, totals):
    """the corpus's own read: the first `2.71` upcrossing above the minimum, in meV"""
    s, t = np.asarray(sums, float), np.asarray(totals, float)
    i0 = int(np.argmin(t))
    d = t - t[i0]
    dips = [(float(s[k]), float(t[k] - t[k - 1]))
            for k in range(i0 + 1, len(s)) if t[k] < t[k - 1] - 1e-6]
    cross = None
    for k in range(i0 + 1, len(s)):
        if d[k] >= CROSS:
            cross = float(s[k - 1] + (CROSS - d[k - 1]) * (s[k] - s[k - 1])
                          / (d[k] - d[k - 1])) * 1000.0
            break
    return dict(sums=[float(v) for v in s], totals=[float(v) for v in t],
                delta=[float(v) for v in d], min_at=float(s[i0]),
                dips=[list(x) for x in dips], monotonic_above_min=not dips,
                crossing_meV=cross, dchi2=CROSS)


#: the per-pass Nelder-Mead budget.  A node that BINDS it is flagged `hit_maxfev` in its own
#: record and re-run at a larger budget rather than reported as converged.
MAXFEV = int(os.environ.get('LIMFEV', '300'))


def run_variant(name, maxfev=None):
    maxfev = MAXFEV if maxfev is None else maxfev
    v = VARIANTS[name]
    con = Construction(v['arm'], zero_delta=v.get('zero_delta', False))
    err = con.worst_validation_error() if v['with_error'] else None
    os.makedirs(os.path.join(OUT, name), exist_ok=True)
    print('\n  %s: arm %s, %s half, %s, %s' % (name, v['arm'],
                                               'joint' if v['lensing'] else 'CMB',
                                               'hull Σ|x|≤1' if v['bound'] == 'hull'
                                               else 'unbounded |x|≤6',
                                               'δ + the worst validation error (%s, %.4f σ)'
                                               % (err['point'], err['max_sigma']) if err
                                               else ('δ = 0, pure live CAMB: the control'
                                                     "'s own control" if con.zero_delta
                                                     else 'δ as built')))
    print('    the construction\'s base ladder: %s'
          % ' '.join('%.3f' % x for x in con.node_sums)
          + ('   (60\'s new nodes: %s)' % ' '.join('%.3f' % x for x in con.extends)
             if con.extends else '   (no new node on this arm)'))
    x0, t0 = [0.0, 0.0, 0.0, 0.0, TAU0], time.time()
    rows = []
    for s in SUMS:
        path = os.path.join(OUT, name, '%.4f.json' % float(s))
        if os.path.exists(path):
            det = json.load(io.open(path, encoding='utf-8'))
            print('    [skip] Sum = %.4f  total %12.4f' % (float(s), det['total']), flush=True)
        else:
            xe, fe = emulator_start(v['arm'], float(s), v['lensing'], v['bound'])
            te = chi2_point(con, float(s), xe, v['lensing'], err)[0]
            tp = chi2_point(con, float(s), x0, v['lensing'], err)[0] if s != SUMS[0] else 1e9
            start = list(xe) if te <= tp else list(x0)
            det = profile_node(con, float(s), start, v['lensing'], v['bound'], err, maxfev)
            det.update(start_emulator=[float(q) for q in xe], start_emulator_chi2=float(te),
                       start_previous_chi2=float(tp), emulated_chi2=float(fe),
                       start_from=('emulator' if te <= tp else 'previous node'))
            det.update(variant=name, arm=v['arm'], bound=v['bound'], lensing=v['lensing'],
                       with_error=bool(err is not None),
                       error_point=(err['point'] if err else None))
            json.dump(det, io.open(path, 'w', encoding='utf-8'), indent=1, sort_keys=True)
            print('    Sum = %.4f  total %12.4f  cmb %11.4f  bao %8.4f  tau %6.4f  '
                  '|x4|max %5.3f  nfev %4d%s  [%.0f s]'
                  % (float(s), det['total'], det['chi2_cmb'], det['chi2_bao'], det['tau'],
                     det['x4_absmax'], det['nfev'], ' MAXFEV' if det['hit_maxfev'] else '',
                     time.time() - t0), flush=True)
        rows.append(det)
        x0 = list(det['x'])                 # the warm start the next node begins from
    out = read_profile([r['sum'] for r in rows], [r['total'] for r in rows])
    out.update(variant=name, arm=v['arm'], bound=v['bound'], lensing=v['lensing'],
               zero_delta=bool(con.zero_delta), with_error=bool(err is not None),
               error_point=(err['point'] if err else None),
               error_max_sigma=(float(err['max_sigma']) if err else None),
               base_ladder=[float(x) for x in con.node_sums],
               new_nodes_in_base=[float(x) for x in con.extends],
               tau_built=con.tau_built, nodes=rows)
    json.dump(out, io.open(os.path.join(OUT, '%s.json' % name), 'w', encoding='utf-8'),
              indent=1, sort_keys=True)
    print('    ⇒ %s: Σ_min = %.4f eV, the %.2f crossing = %s'
          % (name, out['min_at'], CROSS,
             ('%.3f meV' % out['crossing_meV']) if out['crossing_meV'] is not None
             else 'NOT REACHED on this grid'))
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if '--read' in sys.argv:
        for n in sorted(VARIANTS):
            p = os.path.join(OUT, '%s.json' % n)
            if os.path.exists(p):
                d = json.load(io.open(p, encoding='utf-8'))
                print('  %-18s Σ_min %.4f   crossing %s meV'
                      % (n, d['min_at'], ('%.3f' % d['crossing_meV'])
                         if d['crossing_meV'] is not None else '   none'))
        return 0
    if not args:
        print(__doc__)
        print('  variants: %s' % ', '.join(sorted(VARIANTS)))
        return 2
    for n in args:
        if n not in VARIANTS:
            raise SystemExit('unknown variant: %s' % n)
        run_variant(n)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
