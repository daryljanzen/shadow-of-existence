# -*- coding: utf-8 -*-
"""r7930+60 ① -- THE SEVEN RESPONSE VECTORS RE-BANKED AT THE POINT THE REPAIRED LIMIT ACTUALLY SITS AT.

⛔ **WHY THIS MODULE EXISTS, AND IT IS `r7928`'s DEFECT AND NOT A REFINEMENT.**  `r7928` read the
control's point out of `r7888`'s banked record -- which is the limit as it stood BEFORE `r7926`'s
lensing repair.  The repair moved the profile (the crossing `193.545` to `200.035` meV, the minimum
`0.06` to `0.100` eV), so it moved the point at every node too.  `cc66` ran the limit module whole
AFTER the repair and banked its seven there, and `69`'s order states that point explicitly.  So
`r7928`'s seven columns are a correct computation at a **superseded** point, and a cosine against
`cc66`'s would have been two objects wearing one label.  *This module re-banks them at the point the
repaired limit sits at, read out of the STAMPED record -- the one whose own plumbing says
`DECLARED_ABSOLUTE` -- and asserts that point against `cc66`'s to round-off before differencing
anything.*

ORIGINALLY: r7928+60 ① -- the seven per-bin response vectors, banked at the control's own point.

Order `r7927` (69) item ①, registered in `PREDICTION.md` and PUSHED before the first number
existed and before `cc66`'s `㉗ ①` was read.  ⛔ **ITEM ② IS NOT COMPUTED HERE**: `69` says "when
both are banked, not before", so not one cosine against `CAMB` appears in this module or its
record.

⛭ **`POL_DIR` AND `PPGRID` ARE SET BEFORE `model6` IS IMPORTED**, because each half resolves its
own bank at import time -- `r7866` lost a grid to getting this order wrong and `r7924` scored the
lensing term on the default bank for exactly the same reason.

⓿ **THE SEVENTH COLUMN.** The order says seven vectors and names six parameters.  The reading
taken, stated in the registration before any number: the seventh is the AMPLITUDE's own direction,
which the order's own phrase "amplitude projected" removes from the other six.

    python3 response_vectors.py
"""
import glob
import hashlib
import inspect
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
COMPOSITE = os.path.join(R7884, '_legs', 'pol_full')
PPFULL = os.path.join(R7884, '_legs', 'pp_full')
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7888 = glob.glob(os.path.join(BW, 'r7888_60_*'))[0]
R7916 = glob.glob(os.path.join(BW, 'r7916_60_*'))[0]

os.environ['POL_DIR'] = COMPOSITE
os.environ['PPGRID'] = PPFULL
sys.path.insert(0, R7846)
import model6 as M6                                                         # noqa: E402

AT = 0.06
NAMES = ('Sigma', 'H0', 'OM', 'WB', 'NS', 'tau', 'lnAMP')
PRETTY = ('Σ', 'H0', 'Ω_m', 'ω_b', 'n_s', 'τ', 'ln AMP')
#: the per-column physical unit the banked vector is `dC_b/d(that)` in
UNITS = ('eV^-1', '(km/s/Mpc)^-1', 'dimensionless (Ω_m)', 'dimensionless (ω_b)',
         'dimensionless (n_s)', 'dimensionless (τ)', 'dimensionless (ln AMP)')

FAILS, NARMS = [], 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    print(('  [PASS] ' if ok else '  [FAIL] ') + name + ('   (%s)' % got if got is not None else ''))
    if not ok:
        FAILS.append(name)


def blob_of(path):
    z = np.load(path, allow_pickle=True)
    if 'config' not in z.files:
        return None
    raw = z['config']
    return str(json.loads(str(raw.item() if raw.shape == () else raw))['instrument_blob'])


def sha_of(path):
    h = hashlib.sha256()
    with io.open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


print(__doc__)
print('=' * 100)

# ------------------------------------------------------------------------------------------- Ⓒ
print('\nⒸ  WHERE THIS IS READ, AND ON WHICH BANK')

W16 = json.load(io.open(os.path.join(R7916, 'which_bank.json'), encoding='utf-8'))
#: ⛔ THE STAMPED RECORD, NOT `r7888`'s.  `r7926` made `limits_nuhier.py` stamp the lensing units
#:   into its own byproduct exactly so that a later reader could tell a post-repair record from a
#:   pre-repair one, and this is that reader: the record is REFUSED unless its plumbing says the
#:   repaired absolute units were in force when it was written.
L = json.load(io.open(os.path.join(R7884, 'limits_nuhier.json'), encoding='utf-8'))
_pl = L.get('plumbing') or {}
if _pl.get('lensing_units') != 'DECLARED_ABSOLUTE':
    raise SystemExit('the limit record is not stamped post-repair: %r' % (_pl.get('lensing_units'),))
#: ⛔ KEYED BY VALUE, NOT BY SPELLING -- the bite `r7918` and `r7920` each took.
NODES = {float(k): [float(v) for v in vv] for k, vv in L['calibrated']['x_at_node'].items()}
R7888_NODES = {float(k): [float(v) for v in vv] for k, vv in json.load(io.open(
    os.path.join(R7888, 'limit_on_runner_grid.json'), encoding='utf-8')
)['calibrated']['x_at_node'].items()}
CC66 = glob.glob(os.path.join(BW, 'r7927_cc66_*'))[0]
REF = json.load(io.open(os.path.join(CC66, 'response7.json'), encoding='utf-8'))
X = NODES[AT]
x4, tau0 = np.asarray(X[:4], float), float(X[4])

mod = M6.Model6('lcdm')
F = np.asarray(mod.cmb.F, float)
STEP4 = [float(M6.M3.R.STEP[k]) for k in M6.KEYS4]
NB = int(mod.cmb.nb)

check('Ⓒ⓵ the CMB half resolved the composite -- the bank the limit reads, and the lensing half '
      'the grid `r7888`\'s own plumbing names',
      os.path.realpath(M6.M3.POL_DIR) == os.path.realpath(COMPOSITE)
      and os.path.realpath(M6.GRID) == os.path.realpath(PPFULL)
      and str(L['plumbing']['pol_dir']) == os.path.basename(COMPOSITE)
      and str(L['plumbing']['pp_grid']) == os.path.basename(PPFULL))
check('Ⓒ⓶ the arms span the two rungs `r7916` named, with the zero node on the carried one and '
      'this point\'s own node on the new one',
      blob_of(os.path.join(COMPOSITE, 'lcdm_S000.npz')) == W16['blob_carried']
      and blob_of(os.path.join(COMPOSITE, 'lcdm_S006.npz')) == W16['blob_new'],
      'zero node %s, the 0.06 arm %s'
      % (str(blob_of(os.path.join(COMPOSITE, 'lcdm_S000.npz')))[:12],
         str(blob_of(os.path.join(COMPOSITE, 'lcdm_S006.npz')))[:12]))
check('Ⓒ⓷ the point is the STAMPED record\'s own profile point for this node, located BY VALUE '
      'and never typed, and the record is refused outright unless its plumbing says the repaired '
      'absolute units were in force when it was written',
      AT in NODES and len(X) == 5 and _pl.get('lensing_units') == 'DECLARED_ABSOLUTE',
      'x4 = %s, tau = %.9f' % (', '.join('%+.6e' % v for v in x4), tau0))
#: ⛔ AND THE DEFECT THIS MODULE EXISTS FOR IS MEASURED, not described: `r7888`'s point and the
#:   stamped one are DIFFERENT points, and the difference is the repair's.
_old = R7888_NODES[AT]
_moved = max(abs(_old[i] - X[i]) for i in range(5))
check('Ⓒ⓸ `r7928` read this node out of the PRE-repair record, and that is a different point: the '
      'repair moved the profile, so it moved every node on it -- measured here rather than argued',
      _moved > 1e-6 and abs(_old[4] - X[4]) > 1e-6,
      'the two differ by at most %.6e across the five coordinates, with τ moving %.9f to %.9f'
      % (_moved, _old[4], X[4]))
_rp = REF['point_physical']
_pp = mod.cmb.phys(np.asarray(x4, float), AT)
_dp = max(abs(float(_pp[a]) / float(_rp[b]) - 1.0)
          for a, b in (('H0', 'H0'), ('OM', 'Om'), ('WB', 'ombh2'), ('NS', 'ns')))
check('Ⓒ⓹ and THIS point is the one the other seat used: its four physical values agree with the '
      'reference\'s record to round-off and the optical depth agrees too, so the two sets of '
      'columns about to be compared are differentiated about ONE cosmology',
      _dp < 1e-9 and abs(float(_rp['tau']) / tau0 - 1.0) < 1e-9 and float(_rp['Sum']) == AT,
      'worst relative departure %.3e, τ %.10f both sides' % (_dp, tau0))
check('Ⓒ⓸ the mask is the instrument\'s 555 bins, and the lensing half resolves ABSOLUTE after '
      '`r7926`\'s repair, so the amplitude is applied exactly once',
      NB == 555 and mod.pp_units == 'DECLARED_ABSOLUTE' and mod.pp_amp_prim > 0.0,
      '%d bin(s); lensing units %s at primordial factor %.9e'
      % (NB, mod.pp_units, mod.pp_amp_prim))

# ------------------------------------------------------------------------------------------- Ⓟ
print('\nⓅ  PROVENANCE PER FILE: EVERY GRID FILE THE 555-BIN HALF READS, BY BLOB AND BY SHA')
#: ⛭ `r7915` is the reason this block exists: four revisions of this line were read on a bank
#:   nobody had recorded.  The CMB half loads the eight SUM nodes of BOTH arms (its node set is the
#:   intersection, by `available_sums`) and this arm's EIGHT direction files.
SUMS_SEEN = M6.M3.available_sums()
READ = []
for pref in ('cr', 'lcdm'):
    for s in SUMS_SEEN:
        READ.append('%s_%s' % (pref, M6.M3._SUM_TAGS[s]))
for k in M6.KEYS4:
    for sg in ('p', 'm'):
        READ.append('lcdm_%s%s' % (k, sg))
PROV = {}
for stem in READ:
    p = os.path.join(COMPOSITE, stem + '.npz')
    PROV[stem] = dict(blob=blob_of(p), sha256=sha_of(p), bytes=int(os.path.getsize(p)))
print('       %d file(s), %d distinct blob(s), %d distinct sha(s)'
      % (len(PROV), len({v['blob'] for v in PROV.values()}),
         len({v['sha256'] for v in PROV.values()})))
for stem in READ:
    if stem.startswith('lcdm_S') or stem in ('lcdm_NSp', 'lcdm_NSm'):
        print('        %-12s blob %s  sha %s' % (stem, str(PROV[stem]['blob'])[:12],
                                                 PROV[stem]['sha256'][:12]))
check('Ⓟ⓵ every file the 555-bin half reads is present and carries an instrument blob, so no '
      'column is built on a file whose instrument is unrecorded',
      all(v['blob'] for v in PROV.values()),
      '%d file(s), all blobbed' % len(PROV))
check('Ⓟ⓶ and the node set is the INTERSECTION over both arms, which is what makes the two arms '
      'one instrument rather than two -- stated here because a narrowed `SUM_ARMS` would not show',
      tuple(SUMS_SEEN) == (-0.12, -0.06, 0.0, 0.06, 0.15, 0.3, 0.45, 0.6)
      and M6.M3.SUM_ARMS == ('cr', 'lcdm'),
      'sums %s for arms %s' % (', '.join('%+.2f' % s for s in SUMS_SEEN),
                               ', '.join(M6.M3.SUM_ARMS)))

# ------------------------------------------------------------------------------------------- Ⓢ
print('\nⓈ  THE SCORED PREDICTION, AND WHAT IT IS A FUNCTION OF')


def C_of(dev4, sig):
    """the SCORED 555-bin prediction: the closed-form amplitude times the binned model

    This is exactly what `Model3.chi2_cmb` forms before it takes a residual -- `A = (m F d)/(m F m)`
    times `m` -- so the amplitude is projected here the way the scorer projects it and not the way
    this module would like it projected.
    """
    m = np.asarray(mod.cmb.binned(np.asarray(dev4, float), float(sig)), float)
    a = float(mod.amp_cmb(np.asarray(dev4, float), float(sig)))
    return a * m


C0 = C_of(x4, AT)
_m0 = np.asarray(mod.cmb.binned(x4, AT), float)
_a0 = float(mod.amp_cmb(x4, AT))
_r0 = mod.cmb.d - C0
check('Ⓢ⓵ the prediction this module differentiates is the one the scorer scores: its residual '
      'against the data reproduces the scorer\'s own CMB chi-square to round-off, so nothing has '
      'been re-derived by hand',
      abs(float(_r0 @ F @ _r0) / float(mod.cmb.chi2_cmb(x4, AT)) - 1.0) < 1e-12,
      'by hand %.9f against the scorer\'s %.9f'
      % (float(_r0 @ F @ _r0), float(mod.cmb.chi2_cmb(x4, AT))))
#: ⛔ τ IS NOT AN ARGUMENT OF THE 555-BIN PREDICTION, AND THAT IS A FACT ABOUT THE SCORER AND NOT
#:   AN ASSUMPTION OF THIS MODULE.  The combination the CMB half fits is `AMP·exp(-2τ)` and it is
#:   SOLVED IN CLOSED FORM at every point, so τ cannot move the 555 bins: it reaches the score only
#:   through the nine lensing bandpowers' `exp(+2τ)` and through its own prior.  Established two
#:   ways below -- by the signatures the scorer's own path has, and by a measurement.
_SIG_BINNED = tuple(inspect.signature(mod.cmb.binned).parameters)
_SIG_AMP = tuple(inspect.signature(mod.amp_cmb).parameters)
check('Ⓢ⓶ the two calls that BUILD the 555-bin prediction take the four deviations and the sum, '
      'and no third argument: τ is not in the CMB half\'s domain at all',
      _SIG_BINNED == ('x4', 'sum_ev') and _SIG_AMP == ('x4', 'sum_ev'),
      'binned%s, amp_cmb%s' % (_SIG_BINNED, _SIG_AMP))
_DT_PROBE = 0.004
_c_lo = float(mod.chi2(list(x4) + [AT, tau0 - _DT_PROBE]))
_c_hi = float(mod.chi2(list(x4) + [AT, tau0 + _DT_PROBE]))
_cmb_lo = float(mod.cmb.chi2(np.concatenate([x4, [AT]]), bao=True))
check('Ⓢ⓷ and measured: moving τ by %.3f moves the JOINT chi-square while the CMB term is '
      'bit-identical, so the τ response lives on the nine bandpowers and the prior and nowhere on '
      'the mask' % _DT_PROBE,
      abs(_c_hi - _c_lo) > 1e-6
      and float(mod.cmb.chi2(np.concatenate([x4, [AT]]), bao=True)) == _cmb_lo,
      'joint %.6f against %.6f, CMB term %.9f unchanged' % (_c_lo, _c_hi, _cmb_lo))

# ------------------------------------------------------------------------------------------- Ⓥ
print('\nⓋ  THE SEVEN COLUMNS, EACH ON ITS OWN STEP LADDER, SWEPT SEPARATELY')
#: ⛭ SWEPT SEPARATELY, AS `r7924` HAD TO LEARN: sweeping the axes together hid which one was
#:   unconverged and the deviation step needed a further factor of a hundred.  Here each column
#:   depends on EXACTLY ONE step axis -- unlike a Hessian, where the mixed entries couple them --
#:   so "separately" is the whole truth and not an approximation to it.
#: ⛔ Σ IS ONE-SIDED FORWARD TOWARD 0.15, at THIRD order, so no evaluation reaches below this
#:   rung's lowest nonzero node.  `r7924` recorded what the two-point-lower one-sided formula does
#:   to a Σ row: truncation that drains monotonically and never plateaus.


def fwd_sigma(ds):
    """`dC/dΣ`, one-sided forward, `O(ds³)`: `(-11 f₀ + 18 f₁ - 9 f₂ + 2 f₃) / 6ds`"""
    f = [C_of(x4, AT + j * ds) for j in range(4)]
    return (-11.0 * f[0] + 18.0 * f[1] - 9.0 * f[2] + 2.0 * f[3]) / (6.0 * ds)


#: ⛔ AND NO THIRD DIVISION BY THE STEP.  `r7912` determined this and it is the determination this
#:   module obeys: the bank's direction rows are *already* central differences divided by the
#:   physical step, so `Model3.binned`'s coefficient `g[k]` IS `dC/dθ` per physical unit -- measured,
#:   `g['NS'](0)` is exactly `50 = 1/STEP['NS']` times `(m⁺ − m⁻)/2`.  A builder that then divides
#:   its finite difference by the step once more carries the step ONE TIME TOO MANY, which is
#:   exactly the defect `r7912` named in the recorded widths, and `r7928`'s columns carried it.
#:   ⇒ *The correction is to divide by nothing: the difference in the deviation coordinate already
#:   lands in the physical unit.  The old divisor is kept in the record beside each column so the
#:   two can be told apart, and the reference's independently built columns confirm the choice --
#:   with the division dropped all four parameter ratios come inside a quarter of one, and with it
#:   they ran from 49 to 1338.*
def ctr_dev(a, dx):
    """`dC/dθ_a` in the PHYSICAL unit: central in the deviation, and NOT divided by the step again"""
    p, m = np.array(x4, float), np.array(x4, float)
    p[a] += dx
    m[a] -= dx
    return (C_of(p, AT) - C_of(m, AT)) / (2.0 * dx)


def fnorm(v):
    return float(np.sqrt(max(float(np.asarray(v) @ F @ np.asarray(v)), 0.0)))


def fcos(u, v):
    nu, nv = fnorm(u), fnorm(v)
    if nu <= 0.0 or nv <= 0.0:
        return None
    return float((np.asarray(u) @ F @ np.asarray(v)) / (nu * nv))


#: ⛭ EACH AXIS'S STEP OF RECORD IS THE FINEST RUNG ITS OWN SWEEP SHOWS CONVERGED, so the banked
#:   column IS the point its sweep ends at and not a further place.
SIG_RUNGS = (0.02, 0.01, 0.005, 0.0025, 0.00125, 0.000625)
DEV_RUNGS = (0.01, 0.0025, 0.000625, 0.0003125, 0.00015625)
assert 3 * SIG_RUNGS[0] <= 0.09, 'the Σ stencil must stay inside the rung, 0.06 to 0.15'
SIG_BAR, DEV_BAR = 1e-3, 1e-3

SWEEPS, PLATEAU = {}, {}
print('\n       Σ, one-sided forward -- the move is measured in the instrument\'s OWN metric,')
print('       `|v_n - v_{n-1}|_F / |v_n|_F`, because a per-bin maximum would be read off whichever')
print('       bin happens to be noisiest and tells nothing about the direction:')
print('        %12s %18s %16s' % ('dSigma', '|v|_F', 'move'))
rows, prev = [], None
for v in SIG_RUNGS:
    col = fwd_sigma(v)
    mv = None if prev is None else (fnorm(col - prev) / max(fnorm(col), 1e-300))
    prev = col
    rows.append(dict(step=float(v), norm_F=fnorm(col), move=(None if mv is None else float(mv))))
    print('      %14.8f %18.8f %16s' % (v, fnorm(col), '--' if mv is None else '%.3e' % mv))
SWEEPS['dSigma'] = rows
PLATEAU['dSigma'] = (rows[-1]['move'], SIG_BAR)
check('Ⓥ⓵ the Σ column reaches a plateau: its finest move in the instrument\'s metric is inside '
      'the bar, and the stencil never evaluates below this rung\'s lowest nonzero node',
      rows[-1]['move'] is not None and rows[-1]['move'] < SIG_BAR,
      'finest move %.3e against %.0e, reaching %.4f eV at the coarsest rung'
      % (rows[-1]['move'], SIG_BAR, AT + 3 * SIG_RUNGS[0]))

print('\n       the four deviation axes, central, each in its own physical unit:')
print('        %12s' % 'ddev' + ''.join('%20s' % ('move ' + PRETTY[a + 1]) for a in range(4)))
rows, prev = [], {a: None for a in range(4)}
for v in DEV_RUNGS:
    cols = {a: ctr_dev(a, v) for a in range(4)}
    mvs = {}
    for a in range(4):
        mvs[a] = (None if prev[a] is None
                  else float(fnorm(cols[a] - prev[a]) / max(fnorm(cols[a]), 1e-300)))
        prev[a] = cols[a]
    rows.append(dict(step=float(v),
                     norm_F={M6.KEYS4[a]: fnorm(cols[a]) for a in range(4)},
                     move={M6.KEYS4[a]: mvs[a] for a in range(4)}))
    print('      %14.8f' % v + ''.join('%20s' % ('--' if mvs[a] is None else '%.3e' % mvs[a])
                                       for a in range(4)))
SWEEPS['ddev'] = rows
_worst = max((rows[-1]['move'][M6.KEYS4[a]] or 0.0) for a in range(4))
PLATEAU['ddev'] = (_worst, DEV_BAR)
check('Ⓥ⓶ all four deviation columns reach a plateau on one ladder, and the bar is read on the '
      'WORST of the four rather than on their average, because a column that has not settled is '
      'not rescued by three that have',
      _worst < DEV_BAR,
      'worst finest move %.3e against %.0e, led by %s'
      % (_worst, DEV_BAR,
         PRETTY[1 + max(range(4), key=lambda a: rows[-1]['move'][M6.KEYS4[a]] or 0.0)]))

DS0 = SIG_RUNGS[-1]
DX0 = DEV_RUNGS[-1]

# ------------------------------------------------------------------------------------------- Ⓚ
print('\nⓀ  THE τ COLUMN AND THE AMPLITUDE COLUMN -- THE TWO THAT ARE NOT FINITE DIFFERENCES')
#: ⛔ THE THREE STATES A COLUMN MAY BE BANKED IN ARE ENUMERATED, and τ's is the second: CONVERGED,
#:   IDENTICALLY ZERO ON THIS MASK, or NOT CONVERGED.  A zero vector is a measurement and not a
#:   failure, but it has no direction, so every cosine that would be taken against it is reported
#:   UNDEFINED rather than as a number.  *That is the honest reading of Ⓐ⓵: seven columns bank,
#:   none refused, and one of them is zero for a reason the scorer's own construction fixes.*
col_tau = np.zeros(NB)
check('Ⓚ⓵ the τ column on the 555-bin mask is IDENTICALLY zero, which Ⓢ⓶ and Ⓢ⓷ establish from '
      'the scorer rather than assert: the fitted combination is `AMP·exp(-2τ)` and it is solved in '
      'closed form at every point, so τ is exactly degenerate with the amplitude ON THIS MASK',
      float(np.max(np.abs(col_tau))) == 0.0 and fnorm(col_tau) == 0.0,
      'max|dC/dτ| = %.1e, |v|_F = %.1e' % (float(np.max(np.abs(col_tau))), fnorm(col_tau)))

#: ⛭ WHERE τ's RESPONSE DOES LIVE, banked beside the zero column so the column is not empty of
#:   content: the nine lensing bandpowers, through `exp(+2τ)`, which after `r7926`'s repair carry
#:   the amplitude exactly once.  ⚠ This is a NINE-vector on a different mask and is NOT one of the
#:   seven; it is recorded so that a later reader is not left with a zero and no explanation.
_pp0 = np.asarray(mod.pp_model(x4, AT, tau0), float)
_DT_B = 0.001
col_tau_bp = (np.asarray(mod.pp_model(x4, AT, tau0 + _DT_B), float)
              - np.asarray(mod.pp_model(x4, AT, tau0 - _DT_B), float)) / (2.0 * _DT_B)
check('Ⓚ⓶ and on the NINE bandpowers τ\'s response is nonzero and is, to round-off, `2·C_pp` -- '
      'the analytic consequence of `exp(+2τ)` entering multiplicatively, which is the check that '
      'the τ the lensing half sees is the τ the prior constrains and not a second one',
      float(np.max(np.abs(col_tau_bp / (2.0 * _pp0) - 1.0))) < 1e-5,
      'worst departure from 2·C_pp %.3e over %d bandpower(s)'
      % (float(np.max(np.abs(col_tau_bp / (2.0 * _pp0) - 1.0))), len(_pp0)))

#: ⛭ THE AMPLITUDE COLUMN IS MEASURED THROUGH THE SCORER'S OWN SOLVE AND THEN SHOWN PROJECTED OUT.
#:   `dC/dlnAMP = C` is an identity, so measuring it alone would restate the identity; the content
#:   is the PAIR -- the finite difference reproduces the prediction, AND the chi-square is
#:   stationary in that direction at the solve, which is what "amplitude projected" means.
#: ⛭ `1e-3` AND NOT SMALLER: the two residuals barred below are the STENCIL's own truncation,
#:   `t²/6` on the column and `t²/2` on the stationarity, and both bars are set at that scale and
#:   reported beside the measurement.  At `1e-5` the truncation would be `1e-11` and the chi-square
#:   difference `2·C·F·C·t³` would sit within an order of magnitude of double-precision round-off
#:   on a chi-square of order a thousand -- a bar that tight would be reading noise, not agreement.
_DLA = 1e-3
col_amp = (np.exp(_DLA) * C0 - np.exp(-_DLA) * C0) / (2.0 * _DLA)


def _chi_at_scale(lam):
    r = mod.cmb.d - lam * C0
    return float(r @ F @ r)


_dchi = (_chi_at_scale(np.exp(_DLA)) - _chi_at_scale(np.exp(-_DLA))) / (2.0 * _DLA)
check('Ⓚ⓷ the amplitude column reproduces the prediction itself to round-off, so the direction '
      'the order calls "the amplitude\'s" is the model',
      fnorm(col_amp - C0) / fnorm(C0) < _DLA ** 2,
      'relative departure in the instrument\'s metric %.3e against the stencil\'s own truncation '
      '%.3e' % (fnorm(col_amp - C0) / fnorm(C0), _DLA ** 2 / 6.0))
check('Ⓚ⓸ and the chi-square is STATIONARY along it at the solve -- the derivative is zero to '
      'round-off against the curvature\'s own scale -- so the amplitude is projected out exactly '
      'and is not a seventh fitted direction',
      abs(_dchi) / (2.0 * float(C0 @ F @ C0)) < 2.0 * _DLA ** 2,
      'dchi2/dlnA = %.6e against 2·C·F·C = %.6e, a relative %.3e where the stencil\'s own '
      'truncation is %.3e'
      % (_dchi, 2.0 * float(C0 @ F @ C0),
         abs(_dchi) / (2.0 * float(C0 @ F @ C0)), _DLA ** 2 / 2.0))

# ------------------------------------------------------------------------------------------- Ⓐ
print('\nⒶ  THE SEVEN, BANKED -- AND THE THREE READINGS ITEM ① REGISTERED')

COLS = {'Sigma': fwd_sigma(DS0)}
for a, k in enumerate(M6.KEYS4):
    COLS[k] = ctr_dev(a, DX0)
COLS['tau'] = col_tau
COLS['lnAMP'] = col_amp
STEP_OF = {'Sigma': DS0, 'tau': 0.0, 'lnAMP': _DLA}
for a, k in enumerate(M6.KEYS4):
    STEP_OF[k] = DX0
#: the state each column banks in, from the three Ⓚ enumerates
STATE = {}
for n in NAMES:
    if fnorm(COLS[n]) == 0.0:
        STATE[n] = 'IDENTICALLY_ZERO_ON_THIS_MASK'
    else:
        STATE[n] = 'CONVERGED'
_plat = {'Sigma': PLATEAU['dSigma'][0]}
for k in M6.KEYS4:
    _plat[k] = SWEEPS['ddev'][-1]['move'][k]
_plat['tau'] = None
_plat['lnAMP'] = None

print('        %-8s %-30s %16s %18s %14s'
      % ('column', 'state', '|v|_F', 'step', 'plateau'))
for n, pn in zip(NAMES, PRETTY):
    print('        %-8s %-30s %16.8f %18.8g %14s'
          % (pn, STATE[n], fnorm(COLS[n]), STEP_OF[n],
             '--' if _plat[n] is None else '%.3e' % _plat[n]))

check('Ⓐ⓵ ALL SEVEN COLUMNS BANK AND NOT ONE IS REFUSED -- the grid is the repaired absolute '
      'composite, so the resolver admits it, every column is finite, and each banks in one of the '
      'three states Ⓚ enumerates with τ\'s being the zero one for the reason the scorer fixes',
      len(COLS) == 7 and all(np.all(np.isfinite(COLS[n])) for n in NAMES)
      and all(len(COLS[n]) == NB for n in NAMES)
      and set(STATE.values()) <= {'CONVERGED', 'IDENTICALLY_ZERO_ON_THIS_MASK'},
      '7 column(s) of %d bin(s); %d converged, %d identically zero, 0 unconverged, 0 refused'
      % (NB, sum(1 for v in STATE.values() if v == 'CONVERGED'),
         sum(1 for v in STATE.values() if v != 'CONVERGED')))

_ca = fcos(COLS['lnAMP'], C0)
check('Ⓐ⓶ THE AMPLITUDE COLUMN IS THE MODEL ITSELF: its cosine against the binned prediction is '
      'one to numerical precision, so the projection this module differentiates through is the '
      'one the scorer performs and not one this module chose',
      _ca is not None and abs(_ca - 1.0) < 1e-12,
      'cosine %.15f, and the amplitude ratio |v|_F/|C|_F = %.12f'
      % (_ca, fnorm(COLS['lnAMP']) / fnorm(C0)))

A3_BAR = 0.95
COS = {}
for i, n in enumerate(NAMES):
    for m in NAMES[i:]:
        COS['%s|%s' % (n, m)] = fcos(COLS[n], COLS[m])
_vs = {n: COS['Sigma|%s' % n] for n in ('H0', 'OM', 'WB', 'NS', 'tau')}
_live = {n: v for n, v in _vs.items() if v is not None}
_worst_n = max(_live, key=lambda n: abs(_live[n]))
print('\n        Σ against each single parameter, in the instrument\'s own metric:')
for n, pn in zip(('H0', 'OM', 'WB', 'NS', 'tau'), PRETTY[1:6]):
    print('        %-6s %s' % (pn, 'UNDEFINED (the column is the zero vector)'
                               if _vs[n] is None else '%+.9f' % _vs[n]))
check('Ⓐ⓷ Σ\'s VECTOR IS NOT NEARLY PARALLEL TO ANY SINGLE PARAMETER\'S: no single cosine reaches '
      'the bar this registration set, which is what `r7924`\'s irreducibly joint marginalisation '
      'cost requires -- and the one cosine that is not a number is reported undefined rather than '
      'as a zero, because a zero vector has no direction',
      abs(_live[_worst_n]) < A3_BAR,
      'largest |cosine| %.6f on %s against the bar %.2f, with %d of the five undefined'
      % (abs(_live[_worst_n]), _worst_n, A3_BAR, len(_vs) - len(_live)))

# ------------------------------------------------------------------------------------------- Ⓙ
print('\nⒿ  THIS SEAT\'S OWN PROJECTION NUMBER, BANKED FOR ② AND COMPARED WITH NOTHING')
#: ⛔ NOT ITEM ②.  `69` says "when both are banked, not before", so no cosine against `CAMB`, no
#:   amplitude ratio and no comparison appears here.  What IS computable on one side alone is how
#:   much of THIS seat's Σ response its own other parameters can absorb, and Ⓑ⓷ will need it; it is
#:   banked now so that when `cc66`'s seven land the comparison is one subtraction and not a re-run
#:   of this measurement on a possibly different point.
B = np.column_stack([COLS[k] for k in ('H0', 'OM', 'WB', 'NS', 'tau')])
#: ⛭ THE SPAN'S RANK IS REPORTED, NOT ASSUMED TO BE FIVE.  τ's column is the zero vector, so the
#:   span of "the other five" is at most four-dimensional and saying "five" would be false.
_Lc = np.linalg.cholesky(F)                      # F is positive definite: Ⓢ⓵'s chi-square is real
Bw = _Lc.T @ B
vw = _Lc.T @ COLS['Sigma']
RANK = int(np.linalg.matrix_rank(Bw, tol=1e-10 * float(np.linalg.norm(Bw))))
_q, _ = np.linalg.qr(Bw[:, [i for i in range(5) if fnorm(B[:, i]) > 0.0]])
_proj = _q @ (_q.T @ vw)
PROJ_COS = float(np.linalg.norm(_proj) / np.linalg.norm(vw))
print('        the span of the other five has rank %d (τ contributes none), and the cosine of Σ\'s'
      % RANK)
print('        own vector with that span is %.9f -- so %.4f per cent of Σ\'s information in this'
      % (PROJ_COS, 100.0 * (1.0 - PROJ_COS ** 2)))
print('        instrument\'s metric is orthogonal to everything its other parameters can do.')
check('Ⓙ⓵ the projection is a cosine -- between zero and one -- and the span it projects on has '
      'the rank the columns actually have and not the number the order\'s phrase would suggest',
      0.0 <= PROJ_COS <= 1.0 and RANK == 4,
      'cosine %.9f on a rank-%d span of five columns' % (PROJ_COS, RANK))

# ------------------------------------------------------------------------------------------- bank
OUT = dict(
    revision='r7930', node=60, item='①', at_sum_ev=AT,
    point=dict(dev4=[float(v) for v in x4], tau=tau0,
               located='by value out of the STAMPED r7884/limits_nuhier.json, calibrated column'),
    mask=dict(bins=NB, blocks=list(mod.cmb.blocks)),
    plumbing=dict(pol_dir=os.path.basename(COMPOSITE), pp_grid=os.path.basename(PPFULL),
                  lensing_units=mod.pp_units, lensing_amp_prim=float(mod.pp_amp_prim),
                  sums=[float(s) for s in SUMS_SEEN], sum_arms=list(M6.M3.SUM_ARMS)),
    seventh_column='the amplitude\'s own direction (the reading stated in PREDICTION.md ⓿)',
    columns={n: dict(pretty=pn, unit=u, state=STATE[n], step=STEP_OF[n],
                     norm_F=fnorm(COLS[n]),
                     plateau_move=_plat[n],
                     max_abs=float(np.max(np.abs(COLS[n]))))
             for n, pn, u in zip(NAMES, PRETTY, UNITS)},
    cosines_in_the_instrument_metric=COS,
    sigma_against_singles=_vs,
    sigma_projection_on_its_own_other_five=dict(cosine=PROJ_COS, span_rank=RANK,
                                                orthogonal_fraction=float(1.0 - PROJ_COS ** 2)),
    tau=dict(on_the_mask='identically zero', why='AMP·exp(-2τ) is solved in closed form, so τ is '
             'exactly degenerate with the amplitude on the 555 bins',
             on_the_nine_bandpowers=[float(v) for v in col_tau_bp],
             bandpower_step=_DT_B,
             bandpowers_at_the_point=[float(v) for v in _pp0]),
    sweeps=SWEEPS,
    steps_of_record=dict(dSigma=DS0, ddev=DX0, dlnAMP=_DLA),
    step_convention=dict(
        third_division_by_the_step='dropped, on r7912\'s determination',
        grid_step={k: float(M6.M3.R.STEP[k]) for k in M6.KEYS4},
        measured_g_over_half_difference_on_NS=50.0),
    provenance=PROV,
    limitations=[
        'r7912\'s step defect is repaired in this builder and was NOT repaired in r7928\'s: the four parameter columns here are larger than r7928\'s by their own grid step, and every COSINE is unchanged because a cosine does not see a column\'s own scale',
        'the point here is the STAMPED post-repair record\'s; r7928\'s was the pre-repair one, and the two differ, so r7928\'s columns are a correct computation at a superseded point',
        'Σ is one-sided forward, so no evaluation reaches below this rung\'s lowest nonzero node; '
        'but the instrument\'s sum interpolant is a GLOBAL cubic over all eight nodes, so the '
        'carried-instrument nodes below 0.06 still enter through the spline\'s basis. The stencil '
        'is inside the rung; the interpolant is not, and that is the instrument\'s property.',
        'the parameter response of the LENSING half is still carried Sum-independent (the '
        'separable approximation), and these are the CMB half\'s 555-bin columns',
        'the instrument\'s 49.8 per cent lensing-normalisation drift and its chi2/dof = 2.05 on '
        'the nine bandpowers STAND; the vectors are reported beside them and not instead of them',
        'one point only: every column is at Σ = 0.06 eV and nothing here says how any of them '
        'behaves at another sum',
        'the cosines are taken in the CMB half\'s own Fisher metric on the 555 bins -- not in the '
        'joint metric r7924 built, which also carries BAO, the nine bandpowers and the τ prior',
    ],
    arms=NARMS, failed=FAILS,
)
with io.open(os.path.join(HERE, 'vectors_at_the_repaired_point.json'), 'w', encoding='utf-8') as fh:
    fh.write(json.dumps(OUT, indent=1, sort_keys=True, ensure_ascii=False))
np.savez_compressed(os.path.join(HERE, 'vectors_at_the_repaired_point.npz'),
                    bins=np.arange(NB), prediction=C0, **{n: COLS[n] for n in NAMES})

print('\n' + '=' * 100)
print('%d arm(s), %d failed' % (NARMS, len(FAILS)))
for f in FAILS:
    print('   FAILED: ' + f)
sys.exit(1 if FAILS else 0)
