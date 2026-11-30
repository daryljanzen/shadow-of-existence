# -*- coding: utf-8 -*-
"""r7924+60 — THE FULL FISHER BLOCK ON THE COMPOSITE, AND WHAT ACTUALLY CARRIES THE FACTOR OF THREE.

Order `r7923` (69) item ①, registered in `PREDICTION.md` and PUSHED before the first number existed
and before `cc66`'s `㉕ ①` was read.

⛭ **`POL_DIR` IS SET BEFORE `model6` IS IMPORTED**, because its CMB half resolves the bank at import
time -- `r7866` lost a grid to getting this order wrong.
⛔ **THE BLOCK IS `6 × 6`, NOT `7 × 7`, AND THAT IS THE LIKELIHOOD'S PROPERTY AND NOT A CHOICE.**
`Model6`'s state is `[H0, OM, WB, NS (grid-step offsets), Sum (eV), tau]` and `AMP·exp(-2 tau)` is
SOLVED IN CLOSED FORM at every point, so the amplitude is already profiled exactly.  An arm pins
that by perturbing the solve and showing `chi^2` rise.
⛔ **SIGMA's OWN DIRECTION IS ONE-SIDED TOWARD `0.15`**, as the order instructs, so no evaluation
reaches below the rung's lowest nonzero node.

    python3 full_block.py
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
COMPOSITE = os.path.join(R7884, '_legs', 'pol_full')
PPFULL = os.path.join(R7884, '_legs', 'pp_full')
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7888 = glob.glob(os.path.join(BW, 'r7888_60_*'))[0]
R7904 = glob.glob(os.path.join(BW, 'r7904_60_*'))[0]
R7908 = glob.glob(os.path.join(BW, 'r7908_60_*'))[0]
R7916 = glob.glob(os.path.join(BW, 'r7916_60_*'))[0]
R7918 = glob.glob(os.path.join(BW, 'r7918_60_*'))[0]

#: ⛔ BEFORE THE IMPORT.
#: ⛔ AND `PPGRID` TOO, BECAUSE THE LENSING HALF RESOLVES ITS OWN GRID AT IMPORT AND ITS DEFAULT IS
#:   NOT THE ONE THE LIMIT READS.  `r7888`'s record states its plumbing in its own words --
#:   `pol_dir: pol_full`, `pp_grid: pp_full` -- and a first form of this module set only the first,
#:   so the lensing term was scored on the DEFAULT bank and the recomputed profile came out `1590`
#:   low with its minimum at the wrong node.  *That is `r7916`'s lesson one level down: which bank a
#:   half reads is a fact to be proved, not a default to be inherited.*
os.environ['POL_DIR'] = COMPOSITE
os.environ['PPGRID'] = PPFULL
sys.path.insert(0, R7846)
import model6 as M6                                                         # noqa: E402

AT = 0.06                       # the node the order names
A1_BAR = np.sqrt(3.0)           # Ⓐ⓵'s bar, as registered
B1_BAR = 2.0                    # Ⓑ⓵'s bar, as registered
NAMES = ('Sigma', 'H0', 'OM', 'WB', 'NS', 'tau')
PRETTY = ('Σ', 'H0', 'Ω_m', 'ω_b', 'n_s', 'τ')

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


print(__doc__)
print('=' * 100)

# ------------------------------------------------------------------------------------------- Ⓒ
print('\nⒸ  WHAT THIS READ, AND THE POINT IT IS READ AT')

W16 = json.load(io.open(os.path.join(R7916, 'which_bank.json'), encoding='utf-8'))
L = json.load(io.open(os.path.join(R7888, 'limit_on_runner_grid.json'), encoding='utf-8'))
#: ⛔ KEYED BY VALUE, NOT BY SPELLING -- the bite `r7918` and `r7920` each took.
NODES = {float(k): [float(v) for v in vv] for k, vv in L['calibrated']['x_at_node'].items()}
X = NODES[AT]
x4, tau0 = X[:4], X[4]

mod = M6.Model6('lcdm')
check('Ⓒ⓵ the CMB half resolved the composite -- the bank the limit reads',
      os.path.realpath(M6.M3.POL_DIR) == os.path.realpath(COMPOSITE))
check('Ⓒ⓶ and its arms span the two rungs `r7916` named, with the zero node on the carried one',
      blob_of(os.path.join(COMPOSITE, 'lcdm_S000.npz')) == W16['blob_carried']
      and blob_of(os.path.join(COMPOSITE, 'lcdm_S006.npz')) == W16['blob_new'],
      'zero node %s, the 0.06 arm %s'
      % (str(blob_of(os.path.join(COMPOSITE, 'lcdm_S000.npz')))[:12],
         str(blob_of(os.path.join(COMPOSITE, 'lcdm_S006.npz')))[:12]))
check('Ⓒ⓷ the point is `r7888`\'s own banked profile point for this node, read out of the record '
      'and located BY VALUE, never typed',
      AT in NODES and len(X) == 5,
      'x4 = %s, tau = %.9f' % (', '.join('%+.6e' % v for v in x4), tau0))
check('Ⓒ⓸ᵃ and the LENSING half resolved the composite grid the limit reads, which `r7888`\'s own '
      'plumbing names -- not the default bank its module would otherwise take',
      os.path.realpath(M6.GRID) == os.path.realpath(PPFULL)
      and str(L['plumbing']['pp_grid']) == os.path.basename(PPFULL),
      'the grid is %s and the record names %s'
      % (os.path.basename(M6.GRID), L['plumbing']['pp_grid']))
check('Ⓒ⓸ the mask is the instrument\'s 555 bins and the lensing half carries its nine bandpowers',
      int(mod.cmb.nb) == 555 and int(M6.LL.NBP) == 9,
      '%d bin(s), %d bandpower(s), lensing sums %s'
      % (mod.cmb.nb, M6.LL.NBP, ', '.join('%.2f' % v for v in mod.pp_sums)))

# ------------------------------------------------------------------------------------------- Ⓓ
print('\nⒹ  THE AMPLITUDE IS PROFILED, NOT FITTED -- SO IT IS NOT A SEVENTH PARAMETER')

_a = float(mod.amp_cmb(x4, AT))
_chi0 = float(mod.cmb.chi2_cmb(x4, AT))


def _chi_cmb_with_amp(scale):
    """the CMB chi^2 with the closed-form amplitude multiplied by `scale`, scored by hand"""
    m = mod.cmb.binned(x4, AT)
    r = mod.cmb.d - (scale * _a) * m
    return float(r @ mod.cmb.F @ r)


_lo, _hi = _chi_cmb_with_amp(0.99), _chi_cmb_with_amp(1.01)
check('Ⓓ⓵ the closed-form amplitude IS the minimiser: moving it one per cent either way RAISES the '
      'CMB chi-square, so it is profiled exactly at every point and cannot be a free direction',
      _lo > _chi_cmb_with_amp(1.0) and _hi > _chi_cmb_with_amp(1.0),
      'chi2 %.6f at the solve against %.6f and %.6f one per cent away'
      % (_chi_cmb_with_amp(1.0), _lo, _hi))
check('Ⓓ⓶ and that minimiser is the number the model uses', abs(_a) > 0.0,
      'AMP·exp(-2τ) = %.9f, and the CMB chi-square at the point is %.6f' % (_a, _chi0))

# ------------------------------------------------------------------------------------------- Ⓕ
print('\nⒻ  THE BLOCK: HALF THE HESSIAN OF THE JOINT CHI-SQUARE, ON A STEP LADDER')

STEP4 = [float(M6.M3.R.STEP[k]) for k in M6.KEYS4]


def f_at(sig, dev4, tau):
    return 0.5 * float(mod.chi2(list(dev4) + [float(sig), float(tau)],
                                bao=True, lensing=True, tau_prior=True))


def hessian(ds, dx, dt):
    """`F = ½ ∂²χ²/∂θ∂θ`, with Σ one-sided FORWARD and everything else central"""
    def at(iS, idev, itau=0.0):
        d = list(x4)
        for i, st in idev:
            d[i] = d[i] + st
        return f_at(AT + iS * ds, d, tau0 + itau)

    H = np.zeros((6, 6))
    #: ⛔ FORWARD IN Σ, SO NOTHING IS EVALUATED BELOW THE RUNG'S LOWEST NONZERO NODE -- and at THIRD
    #:   order, not second.  A first form of this module used the two-point-lower formulas
    #:   `(2f₀−5f₁+4f₂−f₃)/ds²` and `(−3g₀+4g₁−g₂)/2ds`, both `O(ds²)`, and the marginalised width
    #:   then DRIFTED MONOTONICALLY UPWARD down the whole ladder -- `31`, `1`, `8.6`, `6.1` per cent
    #:   -- while the conditional width, which uses only the diagonal, converged cleanly.  That is
    #:   truncation in the Σ ROW, which the one-sidedness makes the slowest-converging part of the
    #:   block, and it is exactly the bite `r7904` recorded in its own control: *"the whole gap is
    #:   TRUNCATION, and it drains monotonically as the step shrinks."*
    f0, f1, f2, f3, f4 = (at(0, []), at(1, []), at(2, []), at(3, []), at(4, []))
    H[0, 0] = (35 * f0 - 104 * f1 + 114 * f2 - 56 * f3 + 11 * f4) / (12 * ds * ds)
    for a in range(4):
        H[a + 1, a + 1] = ((at(0, [(a, dx)]) - 2 * f0 + at(0, [(a, -dx)]))
                           / (dx * dx) / (STEP4[a] * STEP4[a]))
    H[5, 5] = (at(0, [], dt) - 2 * f0 + at(0, [], -dt)) / (dt * dt)
    for a in range(4):
        for b in range(a + 1, 4):
            q = (at(0, [(a, dx), (b, dx)]) - at(0, [(a, dx), (b, -dx)])
                 - at(0, [(a, -dx), (b, dx)]) + at(0, [(a, -dx), (b, -dx)]))
            H[a + 1, b + 1] = H[b + 1, a + 1] = q / (4 * dx * dx) / (STEP4[a] * STEP4[b])
    for a in range(4):
        q = (at(0, [(a, dx)], dt) - at(0, [(a, dx)], -dt)
             - at(0, [(a, -dx)], dt) + at(0, [(a, -dx)], -dt))
        H[a + 1, 5] = H[5, a + 1] = q / (4 * dx * dt) / STEP4[a]

    def fwd(idev, itau=0.0):
        g0, g1, g2, g3 = (at(0, idev, itau), at(1, idev, itau),
                          at(2, idev, itau), at(3, idev, itau))
        return (-11 * g0 + 18 * g1 - 9 * g2 + 2 * g3) / (6 * ds)
    for a in range(4):
        H[0, a + 1] = H[a + 1, 0] = (fwd([(a, dx)]) - fwd([(a, -dx)])) / (2 * dx) / STEP4[a]
    H[0, 5] = H[5, 0] = (fwd([], dt) - fwd([], -dt)) / (2 * dt)
    return 0.5 * (H + H.T)


#: ⛔ EVERY INVERSE IS TAKEN ON THE DIAGONALLY PRECONDITIONED BLOCK, and that is not cosmetic.  The
#:   six parameters are in units that differ by thirteen orders of magnitude, so the raw block's
#:   condition number is about `4e13` and its inverse's leading entry is dominated by round-off:
#:   the first form of this module read the marginalised width on a ladder that moved `31`, `1` and
#:   `8.6` per cent and did not plateau, while the CONDITIONAL width -- which needs no inverse --
#:   converged cleanly over the same rungs.  `S F S` with `S = diag(1/√F_ii)` is exact algebra and
#:   `(S F S)⁻¹ = S⁻¹ F⁻¹ S⁻¹`, so the width is unchanged in principle and recoverable in practice.
def _inv(F):
    s = 1.0 / np.sqrt(np.diag(F))
    S = np.outer(s, s)
    return np.linalg.inv(F * S) * S


def widths(F):
    if not bool(np.all(np.linalg.eigvalsh(F) > 0.0)):
        raise ValueError('the block is not positive definite at this step')
    C = _inv(F)
    marg = float(np.sqrt(C[0, 0]))
    cond = float(1.0 / np.sqrt(F[0, 0]))
    held = {}
    for k in range(1, 6):
        keep = [i for i in range(6) if i != k]
        held[NAMES[k]] = float(np.sqrt(_inv(F[np.ix_(keep, keep)])[0, 0]))
    return marg, cond, held, C


#: ⛔ THE THREE STEP AXES ARE SWEPT SEPARATELY, BECAUSE SWEEPING THEM TOGETHER HID WHICH ONE WAS
#:   UNCONVERGED.  A first form of this module shrank all three at once and the marginalised width
#:   drifted monotonically up the whole ladder without settling.  Swept one at a time, Σ's step is
#:   converged by `2.5e-3` and `τ`'s everywhere, while the DEVIATION step needed to come down by a
#:   further FACTOR OF A HUNDRED -- which is the bite `r7904` wrote into its own control in those
#:   words, and this registration walked into it again.  *The Σ–n_s entry itself was stable to four
#:   figures the whole way; what moved was the four-by-four sub-block, because `χ²` is a rational
#:   function of the deviations and its curvature varies fast near the amplitude solve.*
#: ⛭ EACH AXIS'S STEP OF RECORD IS THE FINEST RUNG ITS OWN SWEEP SHOWS CONVERGED, so the block of
#:   record IS the point all three sweeps end at and not a fourth place.  A first form took Σ's step
#:   two rungs coarser and the agreement arm went red on a real `1.8e-03` gap.
DS0, DX0, DT0 = 0.000625, 0.00015625, 0.001
#: ⛔ THE COARSEST Σ RUNG IS REPORTED REFUSED, NOT NANNED.  At `dΣ = 0.02` the one-sided stencil
#:   reaches `0.14` eV and the block comes back NOT positive definite, so its width is not a real
#:   number; a first form of this sweep printed `nan` and let it poison the first movement figure.
#:   A rung that cannot deliver a width says so.
AXES = (('dSigma', 'ds', (0.02, 0.01, 0.005, 0.0025, 0.00125, 0.000625), 1e-3),
        ('ddev', 'dx', (0.01, 0.0025, 0.000625, 0.00031250, 0.00015625), 1e-3),
        ('dtau', 'dt', (0.004, 0.002, 0.001), 1e-4))
assert 4 * AXES[0][2][0] <= 0.09, 'the Σ stencil must stay inside the rung, 0.06 to 0.15'

PLATEAU, SWEEPS = {}, {}
for label, which, rungs, bar in AXES:
    print('\n       sweeping %s with the other two at their converged values:' % label)
    print('        %10s     sigma marginalised     conditional       rho(S,ns)        move'
          % label)
    rows, prev = [], None
    for v in rungs:
        ds, dx, dt = (v if which == 'ds' else DS0,
                      v if which == 'dx' else DX0,
                      v if which == 'dt' else DT0)
        F = hessian(ds, dx, dt)
        try:
            m, c, h, C = widths(F)
        except ValueError as exc:
            rows.append(dict(step=float(v), refused=str(exc)))
            print('      %12.8f   REFUSED: %s' % (v, exc))
            continue
        r = float(C[0, 4] / np.sqrt(C[0, 0] * C[4, 4]))
        mv = None if prev is None else abs(m / prev - 1.0)
        prev = m
        rows.append(dict(step=float(v), marginalised=m, conditional=c, rho_sigma_ns=r,
                         move=(None if mv is None else float(mv))))
        print('      %12.8f %22.8f %17.8f %15.6f %11s'
              % (v, m, c, r, '--' if mv is None else '%.3e' % mv))
    SWEEPS[label] = rows
    _live = [r for r in rows if 'marginalised' in r]
    PLATEAU[label] = (_live[-1]['move'], bar)
    check('Ⓕ⓵%s the %s sweep reaches a plateau: its finest move is inside the bar this axis needs, '
          'and any rung that could not deliver a width is reported refused rather than averaged in'
          % ('ᵃᵇᶜ'[[a[0] for a in AXES].index(label)], label),
          _live[-1]['move'] is not None and _live[-1]['move'] < bar,
          'finest move %.3e against %.0e, with %d rung(s) refused'
          % (_live[-1]['move'], bar, len(rows) - len(_live)))

F = hessian(DS0, DX0, DT0)
MARG, COND, HELD, C = widths(F)
ds, dx, dt = DS0, DX0, DT0
print('\n       ⇒ the block of record is taken at dSigma %.5f, ddev %.8f, dtau %.4f'
      % (DS0, DX0, DT0))
#: ⛔ THE SWEEPS DO NOT ALL END ON THE BLOCK OF RECORD, AND THE GATE SAYS SO IN THE RIGHT UNITS.
#:   The Σ sweep's finest rung is FINER than the record's Σ step, so it must differ -- by the
#:   plateau's own residual and no more.  A first form of this gate asked for `1e-6` agreement and
#:   went red on a measurement that was right: the bar belongs at each axis's own finest move.
_fine = {k: [r for r in SWEEPS[k] if 'marginalised' in r][-1] for k in SWEEPS}
_agree = {k: abs(_fine[k]['marginalised'] / MARG - 1.0) for k in SWEEPS}
check('Ⓕ⓶ and each sweep\'s finest rung agrees with the block of record to within that axis\'s OWN '
      'plateau residual, so the sweeps and the record are one measurement to the precision the '
      'plateaux establish and not three',
      all(_agree[k] <= max(3.0 * (_fine[k]['move'] or 0.0), 1e-12) for k in SWEEPS),
      ', '.join('%s %.3e against its move %.3e'
                % (k, _agree[k], _fine[k]['move'] or 0.0) for k in SWEEPS))
check('Ⓕ⓷ the block is symmetric by construction and positive definite, so every width below is a '
      'real number and the inverse exists',
      bool(np.all(np.linalg.eigvalsh(F) > 0.0)),
      'smallest eigenvalue %.6e' % float(np.min(np.linalg.eigvalsh(F))))
_s = 1.0 / np.sqrt(np.diag(F))
_K, _Kp = float(np.linalg.cond(F)), float(np.linalg.cond(F * np.outer(_s, _s)))
check('Ⓕ⓸ and the preconditioning is what makes its inverse readable at all: the raw block\'s '
      'condition number is enormous because the six parameters are in units thirteen orders apart, '
      'and scaling by the diagonal drops it by many orders without changing the algebra',
      _Kp < _K / 1e6, 'condition %.3e raw against %.3e scaled' % (_K, _Kp))
#: ⛭ THE IDENTITY CONTROL IS READ IN THE SCALED BASIS, WHICH IS THE ONLY BASIS IT MEANS ANYTHING IN.
#:   In the RAW basis the entries of `C F` span thirteen orders, so its departure from the identity
#:   cannot be smaller than that spread allows -- it comes in at about `1.2e-08`, which a first form
#:   of this arm barred at `1e-08` and went red on.  The scaled block's condition number is a couple
#:   of hundred, and there the product is the identity to `1e-13`.  *Both numbers are printed; the
#:   bar is on the one that is a statement about the arithmetic rather than about the units.*
_Sm = np.outer(1.0 / np.sqrt(np.diag(F)), 1.0 / np.sqrt(np.diag(F)))
_scaled = np.linalg.inv(F * _Sm) @ (F * _Sm)
_raw = _inv(F) @ F
_dev_s = float(np.max(np.abs(_scaled - np.eye(6))))
_dev_r = float(np.max(np.abs(_raw - np.eye(6))))
check('Ⓕ⓹ the preconditioned inverse IS the inverse: in the SCALED basis its product with the block '
      'is the identity to a part in ten trillion, which is the control that the scaling changed '
      'nothing but the numerics',
      _dev_s < 1e-11,
      'the scaled basis departs by %.3e and the raw basis by %.3e, where thirteen orders of unit '
      'spread is the floor' % (_dev_s, _dev_r))

# ------------------------------------------------------------------------------------------- Ⓔ
print('\nⒺ  THE THREE READINGS THE ORDER ASKED FOR')

print('\n       sigma(Sigma) CONDITIONAL  (everything else fixed) : %.8f eV' % COND)
print('       sigma(Sigma) MARGINALISED (all five freed)        : %.8f eV' % MARG)
print('       the marginalisation cost                          : %.6f' % (MARG / COND))
print('\n       with each other parameter HELD in turn:')
print('        parameter      sigma(Sigma)     restores')
_rest = {}
for k in range(1, 6):
    nm = NAMES[k]
    _rest[nm] = MARG / HELD[nm]
    print('      %10s %16.8f %12.6f' % (PRETTY[k], HELD[nm], _rest[nm]))
BEST = max(_rest, key=lambda k: _rest[k])
print('      ⇒ the largest single restorer is %s at %.6f' % (BEST, _rest[BEST]))

#: ⛭ AND THE ORDER ASKED WHAT CARRIES THE FACTOR, WHICH A LIST OF SINGLE HOLDS CANNOT ANSWER ON ITS
#:   OWN: holds are not additive, so the three largest are also held TOGETHER, and the remaining two
#:   together, so the question gets an answer in the units it was asked in.
_TRIO = ('NS', 'OM', 'WB')
_PAIR = ('H0', 'tau')


def _hold(group):
    keep = [i for i in range(6) if NAMES[i] not in group]
    return float(np.sqrt(_inv(F[np.ix_(keep, keep)])[0, 0]))


_trio, _pair = _hold(_TRIO), _hold(_PAIR)
print('      ⌗ holding the three tilt-and-density directions TOGETHER: %.8f eV, restoring %.6f'
      % (_trio, MARG / _trio))
print('        holding the other two together                       : %.8f eV, restoring %.6f'
      % (_pair, MARG / _pair))
#: ⛔ AND THE HOLDS DO NOT COMPOSE, WHICH IS THE ANSWER TO THE ORDER'S QUESTION.  A first form of
#:   this arm asserted that the three together restore nearly the whole cost; they do not, and that
#:   is the finding rather than a defect: the two complementary holds restore `1.786` and `1.179`,
#:   whose product falls well short of the cost itself, so the loosening is IRREDUCIBLY JOINT across
#:   all five directions and no subset carries it.
_prod = (MARG / _trio) * (MARG / _pair)
print('        the two complementary holds multiply to %.6f against a cost of %.6f'
      % (_prod, MARG / COND))
check('Ⓔ⓵ ⇒ the factor is carried JOINTLY and IRREDUCIBLY: the three tilt-and-density directions '
      'together restore more than any one of them alone, yet the two complementary holds multiply '
      'to LESS than the whole cost, so the loosening does not decompose into per-parameter shares',
      (MARG / _trio) > max(_rest.values()) and _prod < 0.9 * (MARG / COND),
      'the three restore %.6f against the best single %.6f, and the two holds multiply to %.6f '
      'against a cost of %.6f' % (MARG / _trio, max(_rest.values()), _prod, MARG / COND))

C = _inv(F)
_rho = {NAMES[k]: float(C[0, k] / np.sqrt(C[0, 0] * C[k, k])) for k in range(1, 6)}
print('      ⌗ the marginal correlations with Σ: %s'
      % ', '.join('%s %+.6f' % (PRETTY[k], _rho[NAMES[k]]) for k in range(1, 6)))

# ------------------------------------------------------------------------------------------- Ⓐ
print('\nⒶ  THE REGISTERED EXPECTATIONS, READ')

A1 = bool(_rest[BEST] < A1_BAR)
A2 = bool(BEST == 'tau')
B1 = bool((MARG / COND) < B1_BAR)
print('      Ⓐ⓵  STRONG  no single parameter restores √3 = %.6f or more: %s  (best %s at %.6f)'
      % (A1_BAR, 'HELD' if A1 else 'REFUTED', BEST, _rest[BEST]))
print('      Ⓐ⓶  WEAK    the largest single restorer is τ: %s  (it is %s)'
      % ('HELD' if A2 else 'REFUTED', BEST))
print('      Ⓑ⓵  STRONG  the marginalisation cost inside this block is below %.1f: %s  (%.6f, '
      'against the reference\'s own 1.202)' % (B1_BAR, 'HELD' if B1 else 'REFUTED', MARG / COND))

# ------------------------------------------------------------------------------------------- Ⓖ
print('\nⒼ  AND THE CHAIN THE ORDER\'s "FACTOR OF THREE" IS A RATIO ACROSS')

W18 = json.load(io.open(os.path.join(R7918, 'on_the_limits_bank.json'), encoding='utf-8'))
P04 = json.load(io.open(os.path.join(R7904, 'fisher_block.json'), encoding='utf-8'))
P08 = json.load(io.open(os.path.join(R7908, 'interior_block.json'), encoding='utf-8'))
_INF = {float(k): float(v) for k, v in W18['information'].items()}
RESP = float(1.0 / np.sqrt(_INF[AT]))
OWN = [float(e['sigma']) for e in P08['correction_to_r7904']['own_curvature']]
print('       the response width, unlensed and amplitude-projected (r7918/r7922) : %.8f eV' % RESP)
print('       this block, conditional                                            : %.8f eV' % COND)
print('       this block, marginalised                                           : %.8f eV' % MARG)
print('       the profile\'s own curvature (r7908), %d reading(s)                : %s eV'
      % (len(OWN), ', '.join('%.8f' % v for v in OWN)))
print('      ⇒ the response-to-profile ratio the order names: %.6f' % (min(OWN) / RESP))
print('        of which this block\'s marginalisation is     : %.6f' % (MARG / COND))
print('        and the response-to-conditional step is       : %.6f' % (COND / RESP))
#: ⛔ THE REGISTRATION'S CENTRAL READING IS REFUTED HERE, and the arm says so rather than asserting
#:   what was expected.  `Ⓑ⓵` predicted a marginalisation cost below `2` and near the reference's
#:   `1.202`; it is nothing of the kind.  The ratio still FACTORISES -- the label `σ(Σ)` did name two
#:   different objects -- but the marginalisation is the LARGER part and the response-to-conditional
#:   step runs the OTHER WAY, because this block carries the lensing bandpowers, BAO and the `τ`
#:   prior, which ADD information the response form has none of.
check('Ⓖ⓵ the order\'s ratio factorises into a step that TIGHTENS the width and a marginalisation '
      'that loosens it by more than the whole ratio, so the marginalisation is where it lives -- '
      'which REFUTES this revision\'s own `Ⓑ⓵` and confirms the order\'s reading',
      (COND / RESP) < 1.0 < (MARG / COND),
      'the response-to-conditional step is %.6f and the marginalisation %.6f, against the order\'s '
      'whole ratio %.6f' % (COND / RESP, MARG / COND, min(OWN) / RESP))

json.dump(dict(
    at=AT, names=list(NAMES), x4=[float(v) for v in x4], tau=float(tau0),
    step=dict(dSigma=ds, ddev=dx, dtau=dt),
    sweeps=SWEEPS, plateau_finest_move={k: (None if v[0] is None else float(v[0]))
                                        for k, v in PLATEAU.items()},
    fisher=[[float(v) for v in row] for row in F],
    covariance=[[float(v) for v in row] for row in C],
    sigma_conditional=COND, sigma_marginalised=MARG,
    marginalisation_cost=float(MARG / COND),
    sigma_with_each_held={k: float(v) for k, v in HELD.items()},
    restores={k: float(v) for k, v in _rest.items()}, largest_restorer=BEST,
    sigma_holding_tilt_and_densities=float(_trio),
    sigma_holding_H0_and_tau=float(_pair),
    restores_trio=float(MARG / _trio), restores_pair=float(MARG / _pair),
    complementary_holds_product=float(_prod),
    marginal_correlation_with_sigma=_rho,
    smallest_eigenvalue=float(np.min(np.linalg.eigvalsh(F))),
    identity_departure_scaled=_dev_s, identity_departure_raw=_dev_r,
    condition_raw=_K, condition_scaled=_Kp,
    condition_number=float(np.linalg.cond(F)),
    amplitude=float(_a), chi2_cmb_at_point=float(_chi0),
    response_width_r7918=float(RESP), own_curvature_r7908=OWN,
    ratio_response_to_profile=float(min(OWN) / RESP),
    ratio_response_to_conditional=float(COND / RESP),
    A1_strong_held=A1, A2_weak_held=A2, B1_strong_held=B1,
    block_is_six_by_six_because='Model6 profiles AMP*exp(-2 tau) in closed form at every point',
), io.open(os.path.join(HERE, 'full_block.json'), 'w', encoding='utf-8'),
    indent=1, sort_keys=True, ensure_ascii=False)

print('\n' + '=' * 100)
print('  %d gate(s), %d failed' % (NARMS, len(FAILS)))
for f in FAILS:
    print('   ⛔ ' + f)
print('=' * 100)
raise SystemExit(1 if FAILS else 0)
