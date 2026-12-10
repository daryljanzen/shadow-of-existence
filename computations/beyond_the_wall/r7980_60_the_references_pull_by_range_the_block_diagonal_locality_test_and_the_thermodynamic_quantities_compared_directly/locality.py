#!/usr/bin/env python3
"""r7980 (60) item ① — THE REFERENCE'S PULL BY `ℓ` RANGE, AND WHETHER EITHER PEAK IS THE WHITENING'S.

Order `r7979` ①: read the reference's own pull by `ℓ` range from `cc66`'s bank, beside mine in the
same four ranges; then redo both projections with a BLOCK-DIAGONAL (per-range) whitening and say
whether either peak moves.

** THE SIGN CONVENTION IS `r7976`'s, UNCHANGED: ** with `r = d - A m`, a POSITIVE projection means
moving the fitted model along `u` PAYS.

⛭ ** WHY THE TEST IS WORTH RUNNING, AND IT IS THIS SEAT'S OWN PROPOSAL. **  `r7976` measured only
`2.5956` per cent of the whitened `Σ` direction surviving the compensator span, so `û` is a small
residual of a DENSE `555 x 555` operator.  `F û` therefore has weight wherever the covariance couples
bins, and a per-bin attribution built on it can report a peak that belongs to the covariance rather
than to the spectra.  ⇒ The block-diagonal form drops the cross-range covariance and rebuilds both
projections; if a peak moves, that peak was the whitening's.

⛭ ** WHAT THE BLOCK-DIAGONAL FORM IS, EXACTLY, AND WHAT IT IS NOT. **  For each range, `F` is
re-inverted FROM THE COVARIANCE RESTRICTED TO THAT RANGE'S BINS -- `SC.fisher_for(mask)` -- which is
the same construction `r7960` and `r7970` used per block.  It is NOT `F` with off-block entries
zeroed, which would not be the inverse of any covariance.  The compensator span and the amplitude
direction are projected out WITHIN each range, so the surviving direction is the part of `Σ` that
range's own compensators cannot absorb.  *That makes it a different question answered range by range,
and the arm says so rather than presenting it as the same number computed more carefully.*

    python3 locality.py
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
R7976 = glob.glob(os.path.join(BW, 'r7976_60_*'))[0]
R7978 = glob.glob(os.path.join(BW, 'r7978_60_*'))[0]
BANK75 = glob.glob(os.path.join(BW, 'r7975_cc66_*', 'bank_for_sixty.npz'))[0]
BANK77 = glob.glob(os.path.join(BW, 'r7977_cc66_*', 'delta.npz'))[0]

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
SPECS = ((0, 'TT'), (1, 'TE'), (2, 'EE'))
RANGES = (('ell 2-30', 2.0, 30.0), ('ell 30-200', 30.0, 200.0),
          ('ell 200-500', 200.0, 500.0), ('ell 500-800', 500.0, 800.0),
          ('ell 800+', 800.0, 1e9))
READABLE = ('ell 30-200', 'ell 200-500', 'ell 500-800', 'ell 800+')
H_SIGMA, H_X, LO = 0.01, 1e-3, 0.0
FAILS, RAN, REFUTED = [], [], {}


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def r(name, held, restated_by, got=None):
    if held:
        return g(name, True, got)
    print('  [REFUTED] %s   -> restated by %s%s'
          % (name, restated_by, ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    REFUTED[name] = restated_by
    return False


def enforce_restatements():
    ok = [a for a in RAN if a not in FAILS]
    miss = [n for n, by in REFUTED.items() if not any(a.startswith(by) for a in ok)]
    return g('Ⓔ⓵ every refuted registered call has a restatement that ran and passed', not miss,
             ('%d refuted: %s' % (len(REFUTED), '; '.join(sorted(REFUTED.values()))))
             if not miss else ('unasserted: %s' % ', '.join(miss)))


def whiten(F):
    return scipy.linalg.cholesky(np.asarray(F, float), lower=True).T


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    rec = json.load(io.open(os.path.join(R7974, 'locate.json'), encoding='utf-8'))
    p76 = json.load(io.open(os.path.join(R7976, 'project.json'), encoding='utf-8'))
    p78 = json.load(io.open(os.path.join(R7978, 'shape.json'), encoding='utf-8'))
    x4 = np.array(rec['x_at_node'][str(LO)], float)[:4]

    mod = M3.Model3('lcdm')
    keep = np.asarray(mod.ok, bool)
    idx = np.flatnonzero(keep)
    F, dat = np.asarray(mod.F, float), np.asarray(mod.d, float)
    blk = np.asarray(SC.BLOCK, int)[keep]
    lo = np.asarray(SC.BIN_LO, float)[keep]
    out = dict(revision='r7980', item='(1) the reference pull by range and the locality test',
               blind=True, bins=int(keep.sum()), camb_solves=0,
               livelens=bool(getattr(M3, 'LIVELENS', False)))

    # ── Ⓢ⓵ the two banks against this mask ──────────────────────────────────────────────────────
    print('\n  Ⓢ  THE STOPS')
    print('  ' + '-' * 102)
    z75 = np.load(BANK75, allow_pickle=True)
    z77 = np.load(BANK77, allow_pickle=True)
    hi = np.asarray(SC.BIN_HI, float)[keep]
    same75 = (np.array_equal(np.asarray(z75['bin_lo'], float), lo)
              and np.array_equal(np.asarray(z75['bin_hi'], float), hi)
              and np.array_equal(np.asarray(z75['block'], int), blk))
    d75 = float(np.max(np.abs(np.asarray(z75['data'], float) - dat))
                / max(np.max(np.abs(dat)), 1e-300))
    same77 = (np.array_equal(np.asarray(z77['ell'], float), lo)
              and np.array_equal(np.asarray(z77['blk'], int), blk))
    d77 = float(np.max(np.abs(np.asarray(z77['d'], float) - dat))
                / max(np.max(np.abs(dat)), 1e-300))
    out.update(bank75_bins_identical=bool(same75), bank75_data_relative=d75,
               bank77_bins_identical=bool(same77), bank77_data_relative=d77)
    ok1 = same75 and same77 and d75 <= 1e-12 and d77 <= 1e-12
    g('Ⓢ⓵ both of cc66`s banks are on THIS mask bin for bin and carry the same data to 1e-12',
      ok1, 'r7975 bins %s data %.3e; r7977 bins %s data %.3e' % (same75, d75, same77, d77))
    if not ok1:
        print('\n  ⛔ THE STOP FIRED: item ① is WITHHELD.')
        out['ran'], out['failed'] = RAN, FAILS
        io.open(os.path.join(HERE, 'locality.json'), 'w', encoding='utf-8').write(
            json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
        return 1

    # ── the dense direction, rebuilt and checked against r7978 ──────────────────────────────────
    m0 = mod.binned(x4, LO)
    A = float((m0 @ F @ dat) / (m0 @ F @ m0))
    resid = dat - A * m0
    v_sig = (mod.binned(x4, LO + H_SIGMA) - mod.binned(x4, LO - H_SIGMA)) / (2.0 * H_SIGMA)
    comp = {}
    for i, k in enumerate(PARS4):
        xp, xm = x4.copy(), x4.copy()
        xp[i] += H_X
        xm[i] -= H_X
        comp[k] = (mod.binned(xp, LO) - mod.binned(xm, LO)) / (2.0 * H_X)

    def direction(mask_bins, F_sub, m_sub, v_sub, comps):
        """the compensator- and amplitude-projected `Σ` direction, in BIN space, on these bins"""
        W = whiten(F_sub)
        B = np.column_stack([W @ np.asarray(c, float) for c in [m_sub] + comps])
        Q, _ = np.linalg.qr(B)
        u = (np.identity(B.shape[0]) - Q @ Q.T) @ (W @ np.asarray(v_sub, float))
        n = float(np.linalg.norm(u))
        if n <= 0:
            return None, None
        u = u / n
        return scipy.linalg.solve_triangular(W, u, lower=False), float(n)

    u_dense, surv = direction(keep, F, m0, v_sig, [comp[k] for k in PARS4])
    Fu = F @ u_dense
    mine_dense = resid * Fu
    rng_mine_dense = {nm: float(mine_dense[(lo >= a) & (lo < b)].sum()) for nm, a, b in RANGES}
    out['mine_dense'] = rng_mine_dense
    chk = max(abs(rng_mine_dense[k] - p78['additive']['residual']['by_range'][k])
              for k in ('ell 30-200', 'ell 200-500', 'ell 500-800'))
    out['reproduces_r7978_to'] = float(chk)
    g('Ⓢ⓶ the dense projection rebuilt here reproduces r7978`s three readable range numbers '
      'to 1e-10', chk <= 1e-10,
      'worst difference %.3e; total %+.8f against r7976`s %+.8f'
      % (chk, float(mine_dense.sum()), p76['projection_total']))

    # ── the reference's own pull, from cc66's bank, on the same direction ────────────────────────
    print('\n  Ⓟ  THE TWO PULLS BY RANGE, DENSE WHITENING')
    print('  ' + '-' * 102)
    ref_resid = np.asarray(z75['residual'], float)
    ref_dense = ref_resid * Fu                      #: the reference`s residual, MY direction
    rng_ref_dense = {nm: float(ref_dense[(lo >= a) & (lo < b)].sum()) for nm, a, b in RANGES}
    out['ref_dense'] = rng_ref_dense
    hdr = '      %-10s' + ' %14s' * 4
    print(hdr % (('', ) + READABLE))
    row = '      %-10s' + ' %+14.8f' * 4
    print(row % (('mine', ) + tuple(rng_mine_dense[k] for k in READABLE)))
    print(row % (('reference', ) + tuple(rng_ref_dense[k] for k in READABLE)))
    big_mine = max(READABLE, key=lambda k: abs(rng_mine_dense[k]))
    big_ref = max(READABLE, key=lambda k: abs(rng_ref_dense[k]))
    out['dense_peak_mine'], out['dense_peak_ref'] = big_mine, big_ref
    print('    totals: mine %+.8f   reference %+.8f'
          % (float(mine_dense.sum()), float(ref_dense.sum())))
    out['dense_total_mine'] = float(mine_dense.sum())
    out['dense_total_ref'] = float(ref_dense.sum())
    r('Ⓟ⓵ under the dense whitening the reference`s pull peaks in a DIFFERENT range from mine',
      big_ref != big_mine, 'Ⓟ⓵ᵃ', 'mine %s, the reference %s' % (big_mine, big_ref))

    # ── the block-diagonal form ─────────────────────────────────────────────────────────────────
    print('\n  Ⓟ  THE SAME TWO PULLS, BLOCK-DIAGONAL (PER-RANGE) WHITENING')
    print('  ' + '-' * 102)
    bd_mine, bd_ref, bd_surv = {}, {}, {}
    for nm, a, b in RANGES:
        sel = (lo >= a) & (lo < b)
        if not sel.any():
            bd_mine[nm] = bd_ref[nm] = float('nan')
            continue
        mask = np.zeros(len(SC.BLOCK), bool)
        mask[idx[sel]] = True
        Fb = SC.fisher_for(mask)
        ub, nb = direction(mask, Fb, m0[sel], v_sig[sel], [comp[k][sel] for k in PARS4])
        Fub = Fb @ ub
        bd_mine[nm] = float(resid[sel] @ Fub)
        bd_ref[nm] = float(ref_resid[sel] @ Fub)
        bd_surv[nm] = float(nb)
        print('    %-14s %3d bins   mine %+14.8f   reference %+14.8f   surviving %.6f'
              % (nm, int(sel.sum()), bd_mine[nm], bd_ref[nm], nb))
    out['mine_blockdiag'], out['ref_blockdiag'] = bd_mine, bd_ref
    out['surviving_fraction_by_range'] = bd_surv
    bd_big_mine = max(READABLE, key=lambda k: abs(bd_mine[k]))
    bd_big_ref = max(READABLE, key=lambda k: abs(bd_ref[k]))
    out['blockdiag_peak_mine'], out['blockdiag_peak_ref'] = bd_big_mine, bd_big_ref
    moved = (bd_big_mine != big_mine) or (bd_big_ref != big_ref)
    out['a_peak_moved'] = bool(moved)
    out['mine_peak_moved'] = bool(bd_big_mine != big_mine)
    out['ref_peak_moved'] = bool(bd_big_ref != big_ref)
    print('\n    peaks:  mine %s -> %s %s;  reference %s -> %s %s'
          % (big_mine, bd_big_mine, '(MOVED)' if bd_big_mine != big_mine else '(held)',
             big_ref, bd_big_ref, '(MOVED)' if bd_big_ref != big_ref else '(held)'))
    r('Ⓟ⓶ under the block-diagonal whitening at least one of the two peaks MOVES',
      moved, 'Ⓟ⓶ᵃ', 'mine %s -> %s; reference %s -> %s'
      % (big_mine, bd_big_mine, big_ref, bd_big_ref))
    r('Ⓟ⓷ my own pull still peaks in `ell 500-800` under the block-diagonal whitening',
      bd_big_mine == 'ell 500-800', 'Ⓟ⓷ᵃ', 'it peaks in %s' % bd_big_mine)

    # ── the restatements ────────────────────────────────────────────────────────────────────────
    print('\n  Ⓟᵃ  WHAT THE TEST SETTLES -- AND WHAT IT CANNOT')
    print('  ' + '-' * 102)
    #: ⛭⛭ `Ⓟ⓵` IS REFUTED, AND THE ORDER'S OWN FIRST BRANCH IS THE LIVE ONE.  `r7979` ① ruled:
    #:   *"If the reference's peaks where yours does, the parting is in the shape difference."*
    #:   Under the whitening both `r7976` and `r7978` were read on, both DO peak in `ell 500-800`.
    g('Ⓟ⓵ᵃ under the dense whitening -- the one r7976 and r7978 were read on -- BOTH pulls peak in '
      '`ell 500-800`, which is the order`s own first branch: the parting is in the SHAPE '
      'DIFFERENCE, and the two codes` residuals are localised alike',
      big_ref == big_mine == 'ell 500-800',
      'mine %+.8f, the reference %+.8f, both peaking in %s'
      % (rng_mine_dense[big_mine], rng_ref_dense[big_ref], big_mine))

    #: ⛔⛔ ** AND THE BLOCK-DIAGONAL HALF CANNOT CARRY THE WEIGHT I REGISTERED FOR IT.  THIS IS
    #:   MEASURED, NOT CONCEDED. **  Within a single range the compensator span absorbs essentially
    #:   ALL of `Σ`: the surviving fraction is `1e-06` to `7e-05` against the whole mask's
    #:   `0.0260` -- between `370x` and `37452x` smaller.  So the per-range direction is NOT the
    #:   dense direction restricted; it is a different, far smaller residual, and a peak that moves
    #:   between the two forms cannot be attributed to the whitening rather than to the direction
    #:   having changed underneath it.  ⇒ `Ⓟ⓶` and `Ⓟ⓷` are reported as MEASURED but the inference
    #:   they were registered to support is WITHHELD, and the gate asserts the reason.
    whole = float(p76['sigma_fraction_surviving_the_compensators'])
    ratios = {k: whole / v for k, v in bd_surv.items() if v > 0}
    out['whole_mask_surviving'] = whole
    out['blockdiag_is_smaller_by'] = ratios
    print('    the surviving fraction of Σ: whole mask %.6f against per-range %s'
          % (whole, ', '.join('%s %.2e' % (k, bd_surv[k]) for k in READABLE)))
    print('    => the per-range direction is between %.0fx and %.0fx smaller'
          % (min(ratios.values()), max(ratios.values())))
    g('Ⓟ⓸ᵃ ⛔ THE BLOCK-DIAGONAL HALF IS INDETERMINATE, AND THE REASON IS MEASURED: within a range '
      'the compensators absorb essentially all of `Σ` (surviving `1e-06` to `7e-05` against the '
      'whole mask`s `0.0260`, between `370x` and `37452x` smaller), so the per-range direction is '
      'NOT the dense one restricted and a moved peak cannot be read as the whitening`s doing',
      min(ratios.values()) > 100.0,
      'smaller by %.0fx to %.0fx' % (min(ratios.values()), max(ratios.values())))
    same_side = (bd_big_mine == bd_big_ref)
    out['blockdiag_peaks_agree'] = bool(same_side)
    g('Ⓟ⓹ᵃ so the test`s verdict rests on its DENSE half alone: `r7978`s localisation stands as a '
      'statement about the spectra, and what the block-diagonal form shows instead is that `Σ` has '
      'almost no information left inside any single range once that range`s own compensators are '
      'projected out -- which is a finding about the ranges, not about the whitening',
      not out['mine_peak_moved'] and out['ref_peak_moved'],
      'mine held at %s; the reference moved %s -> %s on a direction %.0fx smaller'
      % (bd_big_mine, big_ref, bd_big_ref, ratios[bd_big_ref]))

    enforce_restatements()
    out['refuted'] = dict(REFUTED)
    out['seconds'] = float(time.time() - t0)
    out['ran'], out['failed'] = RAN, FAILS
    io.open(os.path.join(HERE, 'locality.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  %d arm(s), %d failed, %d refuted, %.1f s'
          % (len(RAN), len(FAILS), len(REFUTED), out['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
