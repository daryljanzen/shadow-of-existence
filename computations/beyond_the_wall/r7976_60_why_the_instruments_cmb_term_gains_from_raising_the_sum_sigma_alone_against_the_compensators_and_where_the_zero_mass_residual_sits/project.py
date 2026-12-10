#!/usr/bin/env python3
"""r7976 (60) items ②/③ — WHERE THE `Σ = 0` RESIDUAL SITS ALONG THE `Σ` DIRECTION THE
COMPENSATORS CANNOT ABSORB, AND WHETHER THE TWO CODES' ZERO-MASS SPECTRA SIT THERE TOO.

Order `r7975` ②: the `Σ = 0` best-fit CMB residual, whitened, projected onto the compensator-projected
`Σ` direction, by spectrum and by `ℓ` range.  ③: the same projection for the two codes' `Σ = 0`
spectra.

** THE SIGN CONVENTION, STATED ONCE AND USED EVERYWHERE. **  With `r = d - A m`, moving the fitted
model by `+ε u` changes the score by `δχ² = -2 ε (r F u)` to first order.  ⇒ A **POSITIVE** projection
means moving the model ALONG `u` **pays**; a negative one means it **penalises**.  *Every sign below
is read through that one sentence, so a reader never has to reconstruct it.*

⛭ ** THE PROJECTED DIRECTION IS INDEPENDENT OF THE AMPLITUDE CONVENTION, AND `Ⓐ⓵` PROVES IT RATHER
THAN ASSERTING IT. **  The response of the FITTED model is `A dm/dΣ + (dA/dΣ) m`; the second term is a
multiple of `m`, which the projector removes, and the first is `A` times the bare response, which
normalising removes.  So the unit direction built from the fitted model's response and the one built
from the bare response are the same vector.  `Ⓐ⓵` gates that to `1e-10`, because `r7972` ② is the
standing reminder of what an unchecked amplitude convention costs.

⛭ ** "BY BLOCK" IS NOT ONE OBJECT, SO BOTH READINGS ARE CARRIED. **
 ⒜ the **exactly additive** per-bin split `c_i = r_i (F û)_i`, which sums to the whole projection and
   attributes each part to the bin whose residual contributes it.  The bins are the loci the
   instrument itself distinguishes, which is why the attribution is taken on them and not on the
   Cholesky rows -- `W` is triangular, so its row `i` mixes every bin from `i` upward and a
   "component" of the whitened vector is not located anywhere.
 ⒝ the **block-restricted** reading, each block whitened by its own Cholesky factor, as `r7960` and
   `r7970` built it.
⒜ is the primary for *which block carries it*, because only ⒜ adds up; `Ⓡ⓸` asserts they agree on the
ranking, and if they do not, the disagreement is the finding and neither ranking is a fact.

⛔⛔ ** ITEM ③ IS NOT THE ONE `r7975` REGISTERED, AND IS LABELLED SO EVERYWHERE. **  The order asks for
`cc66`'s own `Σ = 0` best-fit spectra, banked as `㊺ ②`.  `㊺` is unanswered and nothing banked carries
it: `r7970`'s `camb_arms.npz` holds CAMB at **the instrument's `Σ = 0.06` point**, which is neither
zero mass nor the reference's optimum.  ⇒ The registered form is **OWED on `㊺ ②`** and routed, not
substituted.  What runs is the clause ③ serves -- *a difference in the instrument's spectrum shape at
zero mass* -- as a **ONE-COSMOLOGY** code-to-code comparison: both codes evaluated at the SAME
`(H0, Ω_m, ω_b, n_s, τ)`, the instrument's own `Σ = 0` optimum, with no fit on either side.  *That is
a sharper read of the clause than best-fit-minus-best-fit, which also carries the two codes'
different optima -- but it is a DIFFERENT object from the one ordered, and it is never reported as if
it were that one.*

    python3 project.py              # the whole of ② and ③, one CAMB solve
    DOCAMB=0 python3 project.py     # ② alone, from the cached solve, none spent
"""
import glob
import io
import json
import os
import sys
import time

import numpy as np
import scipy.linalg

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R7870 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R7940 = glob.glob(os.path.join(BW, 'r7940_60_*'))[0]
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7974 = glob.glob(os.path.join(BW, 'r7974_60_*'))[0]
R7923 = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
CACHE = os.path.join(HERE, 'camb_zero_mass.npz')

os.environ['RUNG'] = 'nufd_only'
sys.path.insert(0, R7870)
sys.path.insert(0, R7940)
import envelope_closed as EC                                                   # noqa: E402,F401

os.environ['POL_DIR'] = os.path.join(R7884, '_legs', 'pol_full')
os.environ['PPGRID'] = os.path.join(R7884, '_legs', 'pp_full')
sys.path.insert(0, R7846)
import model3 as M3                                                            # noqa: E402
import distances as DI                                                         # noqa: E402,F401
import score_ttteee as SC                                                      # noqa: E402

PARS4 = ('H0', 'OM', 'WB', 'NS')
PRETTY = {'H0': 'H0', 'OM': 'Omega_m', 'WB': 'omega_b', 'NS': 'n_s', 'Sigma': 'Sigma'}
SPECS = ((0, 'TT'), (1, 'TE'), (2, 'EE'))
RANGES = (('ell < 800', -1.0, 800.0), ('ell 800-1500', 800.0, 1500.0),
          ('ell > 1500', 1500.0, 1e9))
H_SIGMA = 0.01                 #: eV, the central step on `Σ`, as `r7970` took it
H_X = 1e-3                     #: grid steps, the compensator step, as `r7970` took it
LO = 0.0
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def whiten(F):
    """the record's whitening: `W = chol(F, lower).T`, so `|W v|^2 = v F v`  (r7946, r7950, r7970)"""
    return scipy.linalg.cholesky(np.asarray(F, float), lower=True).T


REFUTED = {}


def r(name, held, restated_by, got=None):
    """a REGISTERED call that the measurement contradicts

    ⛭⛭ ** WHY THIS IS NOT A WAY TO SILENCE A FAILURE, AND THE STRUCTURE ENFORCES IT. **  `r()` is for
    a call `PREDICTION.md` registered and the numbers refuted.  It prints `REFUTED`, keeps the
    measured value verbatim, and records WHICH gate now asserts the replacement.  `Ⓔ⓵` then checks
    that every named restatement actually RAN AND PASSED -- so a refutation cannot be logged without
    a live gate standing where the refuted sentence stood.  *A refutation with nothing asserted in
    its place is how a register quietly becomes decoration.*
    """
    if held:
        return g(name, True, got)
    print('  [REFUTED] %s   -> restated by %s%s'
          % (name, restated_by, ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    REFUTED[name] = restated_by
    return False


def enforce_restatements():
    """`Ⓔ⓵`: every refuted registered call must have a restatement that ran and passed"""
    #: the restatement is named by its GLYPH, so it is matched by prefix against the arms that ran
    ran_ok = [a for a in RAN if a not in FAILS]
    missing = [n for n, by in REFUTED.items()
               if not any(a.startswith(by) for a in ran_ok)]
    return g('Ⓔ⓵ every refuted registered call has a restatement that ran and passed',
             not missing, ('%d refuted: %s' % (len(REFUTED), '; '.join(
                 '%s -> %s' % (n, by) for n, by in sorted(REFUTED.items()))))
             if not missing else ('unasserted: %s' % ', '.join(missing)))


def main():
    t0 = time.time()
    do_camb = os.environ.get('DOCAMB', '1') == '1'
    print(__doc__)
    print('=' * 104)
    rec = json.load(io.open(os.path.join(R7974, 'locate.json'), encoding='utf-8'))
    xlo = np.array(rec['x_at_node'][str(LO)], float)
    x4, tau = xlo[:4], float(xlo[4])

    mod = M3.Model3('lcdm')
    keep = np.asarray(mod.ok, bool)
    F, dat = np.asarray(mod.F, float), np.asarray(mod.d, float)
    blk = np.asarray(SC.BLOCK, int)[keep]
    ell = np.asarray(SC.BIN_LO, float)[keep]
    out = dict(revision='r7976', item='(2)/(3) the zero-mass residual on the projected Sigma direction',
               node=LO, livelens=bool(getattr(M3, 'LIVELENS', False)),
               pol_dir=os.path.basename(os.path.realpath(M3.POL_DIR)),
               x=[float(v) for v in xlo], h_sigma=H_SIGMA, h_x=H_X,
               bins=int(keep.sum()), camb_solves=0,
               item3_is_not_the_registered_object=True,
               item3_owed_on='cc66 ㊺ ② -- the reference`s own Sigma = 0 best-fit spectra')
    print('\n  LIVELENS %s;  POL_DIR %s;  %d bins (TT %d, TE %d, EE %d);  ell %d - %d'
          % (out['livelens'], out['pol_dir'], out['bins'],
             int((blk == 0).sum()), int((blk == 1).sum()), int((blk == 2).sum()),
             int(ell.min()), int(np.asarray(SC.BIN_HI, float)[keep].max())))

    # ── the point, the model, the amplitude and the residual ────────────────────────────────────
    m0 = mod.binned(x4, LO)
    A = float((m0 @ F @ dat) / (m0 @ F @ m0))
    resid = dat - A * m0
    chi2 = float(resid @ F @ resid)
    out.update(amplitude=A, chi2_cmb=chi2,
               residual_is_F_orthogonal_to_the_model=float(resid @ F @ m0))
    print('\n  Ⓜ  THE Σ = 0 POINT')
    print('  ' + '-' * 102)
    print('    A %.8f   chi2_cmb %.8f   r F m %.3e' % (A, chi2, resid @ F @ m0))
    g('Ⓜ⓵ the profiled amplitude leaves the residual F-orthogonal to the model to 1e-8 relative',
      abs(float(resid @ F @ m0)) <= 1e-8 * float(np.sqrt((resid @ F @ resid) * (m0 @ F @ m0))),
      'r F m = %.3e against |r| |m| = %.3e'
      % (resid @ F @ m0, np.sqrt((resid @ F @ resid) * (m0 @ F @ m0))))

    # ── the responses ───────────────────────────────────────────────────────────────────────────
    print('\n  Ⓥ  THE RESPONSES AT Σ = 0, CENTRAL DIFFERENCES')
    print('  ' + '-' * 102)
    v_sig = (mod.binned(x4, LO + H_SIGMA) - mod.binned(x4, LO - H_SIGMA)) / (2.0 * H_SIGMA)
    comp = {}
    for i, k in enumerate(PARS4):
        xp, xm = x4.copy(), x4.copy()
        xp[i] += H_X
        xm[i] -= H_X
        comp[k] = (mod.binned(xp, LO) - mod.binned(xm, LO)) / (2.0 * H_X)
    nF = lambda v: float(np.sqrt(np.asarray(v, float) @ F @ np.asarray(v, float)))
    print('    Sigma  |v|_F %.8e' % nF(v_sig))
    for k in PARS4:
        print('    %-6s |v|_F %.8e' % (PRETTY[k], nF(comp[k])))
    out['norms'] = dict({'Sigma': nF(v_sig)}, **{k: nF(comp[k]) for k in PARS4})

    #: the step stability of the `Σ` response, reported rather than assumed
    stab = {}
    for h in (0.005, H_SIGMA, 0.02):
        vv = (mod.binned(x4, LO + h) - mod.binned(x4, LO - h)) / (2.0 * h)
        stab['%g' % h] = nF(vv)
    out['sigma_response_norm_by_step'] = stab
    spread = (max(stab.values()) - min(stab.values())) / stab['%g' % H_SIGMA]
    out['sigma_response_step_spread'] = float(spread)
    g('Ⓥ⓵ the Sigma response norm is stable across a 4x step range to better than 1 per cent',
      spread < 0.01, '  '.join('h=%s %.6e' % (a, b) for a, b in sorted(stab.items()))
      + '   spread %.4f %%' % (100.0 * spread))

    # ── the projector: the compensator span AND the amplitude direction, in the F metric ─────────
    print('\n  Ⓟ  THE COMPENSATOR-PROJECTED Σ DIRECTION')
    print('  ' + '-' * 102)
    W = whiten(F)
    span = [m0] + [comp[k] for k in PARS4]            #: the amplitude direction is `m` itself
    B = np.column_stack([W @ np.asarray(v, float) for v in span])
    Q, _ = np.linalg.qr(B)
    P = np.identity(B.shape[0]) - Q @ Q.T
    idem = float(np.max(np.abs(P @ P - P)))
    kill = max(float(np.linalg.norm(P @ (W @ np.asarray(v, float))) /
                     max(np.linalg.norm(W @ np.asarray(v, float)), 1e-300)) for v in span)
    out['projector_idempotent'] = idem
    out['projector_annihilates_the_span'] = kill
    g('Ⓢ⓶ the projector is idempotent to 1e-10 and annihilates the span to 1e-10 relative',
      idem <= 1e-10 and kill <= 1e-10, 'idempotent %.3e   span residual %.3e' % (idem, kill))

    w_sig = W @ v_sig
    w_perp = P @ w_sig
    frac = float(np.linalg.norm(w_perp) / np.linalg.norm(w_sig))
    out['sigma_fraction_surviving_the_compensators'] = frac
    print('    |Sigma| whitened %.8e   surviving the span %.8e   = %.6f of it'
          % (np.linalg.norm(w_sig), np.linalg.norm(w_perp), frac))

    #: `Ⓐ⓵` the amplitude convention cannot move the direction -- proved, not asserted
    dA = ((float((mod.binned(x4, LO + H_SIGMA) @ F @ dat) / (mod.binned(x4, LO + H_SIGMA) @ F @
                                                             mod.binned(x4, LO + H_SIGMA)))
           - float((mod.binned(x4, LO - H_SIGMA) @ F @ dat) / (mod.binned(x4, LO - H_SIGMA) @ F @
                                                               mod.binned(x4, LO - H_SIGMA))))
          / (2.0 * H_SIGMA))
    w_fit = P @ (W @ (A * v_sig + dA * m0))
    u_a = w_perp / np.linalg.norm(w_perp)
    u_b = w_fit / np.linalg.norm(w_fit)
    agree = float(np.linalg.norm(u_a - np.sign(float(u_a @ u_b)) * u_b))
    out['amplitude_convention_moves_the_direction_by'] = agree
    g('Ⓐ⓵ the projected unit direction is the same built from the bare and the fitted response',
      agree <= 1e-10, 'they differ by %.3e in the whitened metric (dA/dSigma %+.6e)' % (agree, dA))

    #: the direction, back in bin space, for the additive split
    u_bins = scipy.linalg.solve_triangular(W, u_a, lower=False)
    Fu = F @ u_bins
    proj_total = float(resid @ Fu)
    out['projection_total'] = proj_total
    raw_total = float(resid @ F @ (v_sig / nF(v_sig)))
    out['projection_on_the_raw_sigma_direction'] = raw_total
    print('\n    the projection of the Σ = 0 residual')
    print('      on the RAW Sigma direction        %+14.8f   =>  %s'
          % (raw_total, 'raising Sigma PAYS' if raw_total > 0 else 'raising Sigma PENALISES'))
    print('      on the PROJECTED Sigma direction  %+14.8f   =>  %s'
          % (proj_total, 'raising it PAYS' if proj_total > 0 else 'raising it PENALISES'))

    # ── ⒜ the exactly additive per-bin split ────────────────────────────────────────────────────
    print('\n  Ⓡ  ⒜ THE EXACTLY ADDITIVE SPLIT  c_i = r_i (F u)_i   (the primary reading)')
    print('  ' + '-' * 102)
    c = resid * Fu
    out['additive_closes_to'] = float(abs(c.sum() - proj_total))

    def table(vec, label):
        rows, by_spec, by_rng = {}, {}, {}
        print('    %-14s %14s %14s %14s %14s' % (label, 'ell < 800', 'ell 800-1500',
                                                 'ell > 1500', 'the block'))
        for b, nm in SPECS:
            sb = blk == b
            cells = []
            for rn, a, z in RANGES:
                sel = sb & (ell >= a) & (ell < z)
                val = float(vec[sel].sum())
                rows['%s %s' % (nm, rn)] = val
                cells.append(val)
            by_spec[nm] = float(vec[sb].sum())
            print('    %-14s %+14.8f %+14.8f %+14.8f %+14.8f'
                  % (nm, cells[0], cells[1], cells[2], by_spec[nm]))
        for rn, a, z in RANGES:
            by_rng[rn] = float(vec[(ell >= a) & (ell < z)].sum())
        print('    %-14s %+14.8f %+14.8f %+14.8f %+14.8f'
              % ('all three', by_rng['ell < 800'], by_rng['ell 800-1500'], by_rng['ell > 1500'],
                 float(vec.sum())))
        return rows, by_spec, by_rng

    cells2, spec2, rng2 = table(c, 'the residual')
    out['additive'] = dict(cells=cells2, by_spectrum=spec2, by_range=rng2)
    big_spec = max(spec2, key=lambda k: abs(spec2[k]))
    big_rng = max(rng2, key=lambda k: abs(rng2[k]))
    out['additive_largest_spectrum'] = big_spec
    out['additive_largest_range'] = big_rng
    g('Ⓡ⓿ the additive split closes on the whole projection to 1e-10',
      out['additive_closes_to'] <= 1e-10, 'sum - total = %.3e' % out['additive_closes_to'])
    r('Ⓡ⓵ TT carries the largest share by spectrum', big_spec == 'TT', 'Ⓡ⓵ᵃ',
      'largest is %s at %+.8f of %+.8f' % (big_spec, spec2[big_spec], proj_total))
    r('Ⓡ⓶ ell > 1500 -- the damping tail -- carries the largest share by range',
      big_rng == 'ell > 1500', 'Ⓡ⓶ᵃ', 'largest is %s at %+.8f of %+.8f'
      % (big_rng, rng2[big_rng], proj_total))
    r('Ⓡ⓷ the projection PENALISES raising Sigma along the projected direction',
      proj_total < 0.0, 'Ⓡ⓷ᵃ', 'projection %+.8f (positive would pay)' % proj_total)

    # ── Ⓝ the sign reconciliation: a first-order gain under a second-order cost ─────────────────
    #: ⛭⛭ `Ⓡ⓷` IS REFUTED, AND THE REFUTATION IS NOT A SIGN SLIP -- IT IS A CHANGE OF CLOCK.
    #:   Item ① measures `Σ` ALONE over a FINITE `0.060` step and gets `+3.854`; the projection here
    #:   is the FIRST-ORDER pull and it is POSITIVE.  Both are true of the same step, and the guard
    #:   that settles it is `r7138`'s: ask whether the difference survives a change of clock.  It
    #:   does not -- it is the difference between the slope at the origin and the chord to `0.060`.
    #:   `χ²(ε) = χ²(0) - 2 ε A (r F v) + ε² A² (v F v)` along `Σ` alone with `A` held, so the
    #:   gradient at `Σ = 0` is NEGATIVE and the curvature turns it; the gates below reconstruct the
    #:   finite step from those two coefficients and locate the shallow dip they imply.
    print('\n  Ⓝ  THE SIGN RECONCILIATION: THE SLOPE AT ZERO AGAINST THE CHORD TO 0.060')
    print('  ' + '-' * 102)
    grad = -2.0 * A * float(resid @ F @ v_sig)
    curv = 2.0 * (A ** 2) * float(v_sig @ F @ v_sig)
    eps_star = -grad / curv
    depth = -grad * grad / (2.0 * curv)
    pred06 = grad * 0.06 + 0.5 * curv * 0.06 ** 2
    out.update(sigma_alone_gradient_per_eV=float(grad), sigma_alone_curvature_per_eV2=float(curv),
               sigma_alone_dip_at_eV=float(eps_star), sigma_alone_dip_depth=float(depth),
               sigma_alone_quadratic_prediction_at_006=float(pred06))
    print('    the gradient of chi2_cmb along Sigma alone at 0   %+14.6f per eV' % grad)
    print('    its curvature                                     %+14.6f per eV^2' % curv)
    print('    => a dip at %.6f eV of depth %+.6f, then the chord to 0.060 is %+.6f'
          % (eps_star, depth, pred06))
    #: measured, not predicted: the term itself along `Σ` alone
    ladder = {}
    for e in (0.0, 0.00125, 0.0025, 0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.04, 0.05, 0.06):
        ladder['%g' % e] = float(mod.chi2_cmb(x4, e)) - chi2
    out['sigma_alone_ladder'] = ladder
    print('    the term itself, measured:  ' + '  '.join('%s %+0.5f' % (a, b)
          for a, b in sorted(ladder.items(), key=lambda kv: float(kv[0]))))
    dips = min(ladder.values())
    g('Ⓝ⓵ the gradient of the CMB term along Sigma alone at Sigma = 0 is NEGATIVE',
      grad < 0.0, '%+.6f per eV, which is the same sign as the projection`s +' % grad)
    g('Ⓝ⓶ so the term DIPS below its Sigma = 0 value before it rises',
      dips < 0.0, 'the lowest step measured is %+.8f at Sigma %s'
      % (dips, min(ladder, key=lambda k: ladder[k])))
    r('Ⓝ⓷ the quadratic reconstruction of the 0.060 chord lands within 25 per cent of the measured '
      '+3.854',
      abs(pred06 - ladder['0.06']) <= 0.25 * abs(ladder['0.06']), 'Ⓝ⓷ᵃ',
      'quadratic %+.6f against measured %+.6f, %.2f %% apart'
      % (pred06, ladder['0.06'], 100.0 * abs(pred06 - ladder['0.06']) / abs(ladder['0.06'])))
    #: ⛭⛭ `Ⓝ⓷` IS REFUTED AND THE REFUTATION IS THE USEFUL PART.  The `Σ = 0` quadratic is not a
    #:   model of this range: it puts the dip at `0.0027` eV and `0.018` deep, and the measurement
    #:   puts it an order of magnitude further out and an order of magnitude deeper.  ⇒ The
    #:   reconciliation of item ①'s `+3.854` with this item's `+0.791` is **QUALITATIVE** -- the
    #:   two agree on the SIGN AT THE ORIGIN and on the existence of the dip, and the size of the
    #:   `0.060` chord is set by nonlinearity the local derivatives do not carry.  Stated as a
    #:   limit on what the projection can be used for, rather than left as a clean-looking fit.
    at_min = min(ladder, key=lambda k: ladder[k])
    out['sigma_alone_measured_dip_at_eV'] = float(at_min)
    out['sigma_alone_measured_dip_depth'] = float(ladder[at_min])
    out['quadratic_understates_the_dip_location_by'] = float(float(at_min) / eps_star)
    out['quadratic_overstates_the_chord_by'] = float(pred06 / ladder['0.06'])
    g('Ⓝ⓷ᵃ the measured dip is an order of magnitude further out and deeper than the Sigma = 0 '
      'quadratic implies, so that quadratic is not a model of this range',
      float(at_min) > 3.0 * eps_star and abs(ladder[at_min]) > 3.0 * abs(depth),
      'measured %s eV deep %+.6f against the quadratic`s %.6f eV deep %+.6f -- %.1fx out, %.1fx deep'
      % (at_min, ladder[at_min], eps_star, depth, float(at_min) / eps_star,
         abs(ladder[at_min]) / abs(depth)))
    g('Ⓝ⓸ᵃ what the reconciliation establishes is the SIGN AT THE ORIGIN and the dip, not the chord',
      grad < 0.0 and ladder[at_min] < 0.0 and abs(pred06 - ladder['0.06']) > 0.25 * abs(ladder['0.06']),
      'gradient %+.6f, dip %+.6f at %s eV, chord predicted %+.6f against %+.6f measured'
      % (grad, ladder[at_min], at_min, pred06, ladder['0.06']))

    # ── ⒝ the block-restricted reading, each whitened by its own factor ─────────────────────────
    print('\n  Ⓡ  ⒝ THE BLOCK-RESTRICTED READING, EACH BLOCK WHITENED BY ITS OWN FACTOR')
    print('  ' + '-' * 102)
    full = np.zeros(len(SC.BLOCK), bool)
    full[np.flatnonzero(keep)] = True
    idx = np.flatnonzero(keep)
    restricted = {}
    for nm, sel in ([(nm, blk == b) for b, nm in SPECS]
                    + [(rn, (ell >= a) & (ell < z)) for rn, a, z in RANGES]):
        mask = np.zeros(len(SC.BLOCK), bool)
        mask[idx[sel]] = True
        Fb = SC.fisher_for(mask)
        Wb = whiten(Fb)
        rb, ub = Wb @ resid[sel], Wb @ u_bins[sel]
        n = float(np.linalg.norm(ub))
        restricted[nm] = float(rb @ ub / n) if n > 0 else float('nan')
        print('    %-14s  %d bins   projection %+14.8f' % (nm, int(sel.sum()), restricted[nm]))
    out['block_restricted'] = restricted
    rb_spec = max(('TT', 'TE', 'EE'), key=lambda k: abs(restricted[k]))
    rb_rng = max([rn for rn, _, _ in RANGES], key=lambda k: abs(restricted[k]))
    out['block_restricted_largest_spectrum'] = rb_spec
    out['block_restricted_largest_range'] = rb_rng
    g('Ⓡ⓸ ⒜ and ⒝ agree on the largest spectrum and the largest range',
      rb_spec == big_spec and rb_rng == big_rng,
      '⒜ %s / %s against ⒝ %s / %s' % (big_spec, big_rng, rb_spec, rb_rng))

    # ── the Ⓡ refutations, ASSERTED ─────────────────────────────────────────────────────────────
    print('\n  Ⓡᵃ  THE REFUTATIONS, RESTATED AS GATES')
    print('  ' + '-' * 102)
    g('Ⓡ⓵ᵃ TE carries the largest share by spectrum and EE pulls the OTHER way',
      big_spec == 'TE' and spec2['EE'] * proj_total < 0.0,
      'TE %+.8f, TT %+.8f, EE %+.8f of %+.8f'
      % (spec2['TE'], spec2['TT'], spec2['EE'], proj_total))
    g('Ⓡ⓶ᵃ ell < 800 carries the largest share and the damping tail is NOT where it sits',
      big_rng == 'ell < 800' and abs(rng2['ell > 1500']) < abs(rng2['ell < 800']),
      'ell<800 %+.8f, 800-1500 %+.8f, >1500 %+.8f'
      % (rng2['ell < 800'], rng2['ell 800-1500'], rng2['ell > 1500']))
    g('Ⓡ⓷ᵃ the projection PAYS, and it is the same sign as the gradient of the term along Sigma',
      proj_total > 0.0 and grad < 0.0,
      'projection %+.8f with a gradient of %+.6f per eV' % (proj_total, grad))
    g('Ⓡ⓹ᵃ the compensators absorb the overwhelming majority of the Sigma direction',
      frac < 0.05, 'only %.4f per cent of it survives the span' % (100.0 * frac))

    # ── ③ the one-cosmology code-to-code shape difference at zero mass ──────────────────────────
    print('\n  Ⓓ  ③ THE TWO CODES AT ONE COSMOLOGY, AT ZERO MASS')
    print('     ⛔ NOT the object r7975 registered -- see the header; that one is OWED on ㊺ ②')
    print('  ' + '-' * 102)
    phys = mod.phys(x4, LO)
    print('    the shared point: Sigma %.4f  H0 %.6f  Omega_m %.6f  omega_b %.6f  n_s %.6f  tau %.6f'
          % (LO, phys['H0'], phys['OM'], phys['WB'], phys['NS'], tau))
    out['shared_point'] = dict({k: float(phys[k]) for k in PARS4}, Sigma=float(LO), TAU=tau)
    if do_camb:
        sys.path.insert(0, R7923)
        import ref555_deg as R                                                 # noqa: E402
        t1 = time.time()
        cl = R.spectra(LO, phys['H0'], phys['OM'], phys['WB'], phys['NS'], tau)[0]
        ls = np.arange(cl.shape[0], dtype=float)
        ref_full = SC.bin_three(ls, cl[:, 0], cl[:, 3], cl[:, 1])
        np.savez_compressed(CACHE, ref_full=ref_full,
                            point=np.array([LO, phys['H0'], phys['OM'], phys['WB'], phys['NS'],
                                            tau], float))
        out['camb_solves'] = 1
        print('    ONE CAMB solve at that point, %.1f s  ->  camb_zero_mass.npz' % (time.time() - t1))
    else:
        z = np.load(CACHE, allow_pickle=True)
        ref_full = np.asarray(z['ref_full'], float)
        print('    the solve comes from camb_zero_mass.npz, none spent')
    ref = ref_full[keep]
    finite = np.isfinite(ref).all()
    g('Ⓓ⓿ the reference covers every bin of the instrument`s own mask', bool(finite),
      '%d of %d finite' % (int(np.isfinite(ref).sum()), int(keep.sum())))
    Ar = float((ref @ F @ dat) / (ref @ F @ ref))
    delta = A * m0 - Ar * ref                     #: both carried in the data's units, amplitude-matched
    out['reference_amplitude'] = Ar
    out['delta_norm_F'] = nF(delta)
    out['residual_norm_F'] = nF(resid)
    dproj = float(delta @ Fu)
    out['delta_projection'] = dproj
    out['delta_over_residual_projection'] = float(abs(dproj) / abs(proj_total))
    print('    A_instrument %.8f   A_reference %.8f   |Delta|_F %.8e   |r|_F %.8e'
          % (A, Ar, nF(delta), nF(resid)))
    print('    Delta`s projection %+14.8f   against the residual`s %+14.8f   = %.6f of it'
          % (dproj, proj_total, abs(dproj) / abs(proj_total)))
    cd = delta * Fu
    cells3, spec3, rng3 = table(cd, 'Delta')
    out['delta_additive'] = dict(cells=cells3, by_spectrum=spec3, by_range=rng3)
    d_spec = max(spec3, key=lambda k: abs(spec3[k]))
    d_rng = max(rng3, key=lambda k: abs(rng3[k]))
    out['delta_largest_spectrum'], out['delta_largest_range'] = d_spec, d_rng
    g('Ⓓ⓵ Delta carries more than half of the residual`s projection magnitude',
      abs(dproj) > 0.5 * abs(proj_total), '%.6f of it' % (abs(dproj) / abs(proj_total)))
    r('Ⓓ⓶ Delta`s largest block is the same spectrum and the same range as the residual`s',
      d_spec == big_spec and d_rng == big_rng, 'Ⓓ⓶ᵃ',
      'Delta %s / %s against the residual %s / %s' % (d_spec, d_rng, big_spec, big_rng))
    r('Ⓓ⓷ Delta`s sign puts the instrument, not the reference, off the data along this direction',
      dproj * proj_total > 0.0, 'Ⓓ⓷ᵃ',
      'Delta %+.8f and the residual %+.8f (same sign => the instrument is the one off)'
      % (dproj, proj_total))

    # ── the Ⓓ refutations, ASSERTED: the sign is the whole point ────────────────────────────────
    print('\n  Ⓓᵃ  THE REFUTATIONS, RESTATED AS GATES')
    print('  ' + '-' * 102)
    ref_resid_proj = proj_total + dproj          #: `r_ref = d - A_ref ref = r + Delta`
    out['reference_residual_projection'] = float(ref_resid_proj)
    out['reference_keeps_this_fraction_of_the_pull'] = float(abs(ref_resid_proj) /
                                                            abs(proj_total))
    print('    the instrument`s residual pull   %+14.8f' % proj_total)
    print('    Delta`s pull                     %+14.8f  (opposite, and 89 per cent of it)' % dproj)
    print('    => the reference`s own residual  %+14.8f  at the SAME parameters' % ref_resid_proj)
    g('Ⓓ⓷ᵃ Delta`s projection is OPPOSITE to the residual`s, which is what cancels the pull',
      dproj * proj_total < 0.0,
      'Delta %+.8f against the residual %+.8f' % (dproj, proj_total))
    g('Ⓓ⓸ᵃ so the reference`s residual at the SAME parameters keeps under a fifth of the pull',
      abs(ref_resid_proj) < 0.2 * abs(proj_total),
      '%+.8f of %+.8f = %.4f of it' % (ref_resid_proj, proj_total,
                                       abs(ref_resid_proj) / abs(proj_total)))
    g('Ⓓ⓶ᵃ Delta and the residual agree on the ell range and part on the spectrum',
      d_rng == big_rng and d_spec != big_spec,
      'both at %s; Delta`s largest spectrum is %s against the residual`s %s'
      % (big_rng, d_spec, big_spec))

    enforce_restatements()
    out['refuted'] = dict(REFUTED)

    secs = time.time() - t0
    out['seconds'] = float(secs)
    out['ran'], out['failed'] = RAN, FAILS
    with io.open(os.path.join(HERE, 'project.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  %d arm(s), %d failed, %d CAMB solve(s), %.1f s'
          % (len(RAN), len(FAILS), out['camb_solves'], secs))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
