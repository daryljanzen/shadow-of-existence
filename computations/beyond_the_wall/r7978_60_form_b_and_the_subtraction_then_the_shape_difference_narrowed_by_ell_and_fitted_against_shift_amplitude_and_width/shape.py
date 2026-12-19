#!/usr/bin/env python3
"""r7978 (60) items ①–③ — FORM ⒝ AND THE SUBTRACTION, THEN THE SHAPE DIFFERENCE NARROWED BY `ℓ` AND
FITTED AGAINST A SHIFT, AN AMPLITUDE AND A WIDTH.

Order `r7977` ①–③, with the fork ruled as this seat recommended: ⒜ (one cosmology, no fit either
side) is kept as the control and ⒝ (best fit against best fit) is run beside it, the separation being
one subtraction.

** THE SIGN CONVENTION IS `r7976`'s, UNCHANGED. **  With `r = d - A m`, moving the fitted model by
`+ε u` gives `δχ² = -2 ε (r F u)`, so a POSITIVE projection means moving along `u` pays.

⛭ ** THE DIRECTION IS `r7976`'s OWN, AND `Ⓢ⓶` PROVES IT RATHER THAN REBUILDING A LOOKALIKE. **  The
compensator-projected `Σ` direction is rebuilt here by the same construction and then CHECKED against
`r7976`'s record to `1e-12` in the whitened metric.  *Two revisions reading "the same direction" when
each built its own is how a comparison quietly becomes two comparisons.*

⛭ ** AND `Ⓢ⓵` CHECKS THE BANK BEFORE IT IS USED. **  Form ⒝ rests on `cc66`'s committed
`bank_for_sixty.npz`.  Its `bin_lo`, `bin_hi` and `block` must equal this mask's exactly and its
`data` must equal this instrument's `d` to `1e-12` relative, or ⒝ is not like-for-like and nothing in
① or ③ is reported.

⛔⛔ ** THE ORDER'S FIRST `ℓ` RANGE CANNOT BE READ ON THIS MASK, AND THAT IS ASSERTED, NOT PRINTED AS
A ZERO. **  `r7977` ② names `2`–`30`; the mask begins at `ℓ 100` and the range holds **0 bins**.
`Ⓛ⓿` asserts the count and the reporting.  *A range with no bins has no projection, and printing
`0.000000` for it would put a number where there is no measurement.*

⛭ ** ITEM ③'s THREE TEMPLATES ARE NOT ORTHOGONAL, SO THE METHOD IS GATED. **  `dC/dℓ`, `C` and `C ℓ²`
overlap, so "the fraction each takes" is undefined until an order is fixed.  `Ⓕ⓿` asserts that the
module reports the JOINT least-squares explained fraction (order-free), each template's share after
Gram-Schmidt in the declared order `shift, amplitude, width`, AND the same under the REVERSED order,
so a reader can see how much of each share is the ordering rather than the difference.

    python3 shape.py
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
R7975C = glob.glob(os.path.join(BW, 'r7975_cc66_*'))[0]
BANK = os.path.join(R7975C, 'bank_for_sixty.npz')
CAMBZ = os.path.join(R7976, 'camb_zero_mass.npz')

os.environ['RUNG'] = 'nufd_only'
sys.path.insert(0, R7870)
sys.path.insert(0, R7940)
import envelope_closed as EC                                                   # noqa: E402,F401

#: ⛭⛭ `r8002`+60 — ** THE LEG IS NAMED BY ITS OWN VARIABLES, AND THE DEFAULT STAYS AN
#:    UNCONDITIONAL ASSIGNMENT. **  *Δ can be re-formed on a leg without a second copy of this file,
#:    which is the drift `r7866`'s generator header warns about -- but the override must NOT be
#:    `setdefault`.*
#:   ⛔ ** `r8002` TRIED `setdefault` FIRST AND IT BROKE A LANDED READ. **  `envelope_closed`, imported
#:    three lines above, ALREADY sets `POL_DIR` and `PPGRID` from `RUNG` (its lines 57-58), so
#:    `setdefault` was a no-op and this file silently read `bank/pol_grid_bvel1_nufd_only` instead of
#:    the assembled `_legs/pol_full`.  *`⒜` moved from `-0.7042467151104972` to
#:    `-0.6898582664191558`, and `r8002`'s own control run on the landed leg is what caught it.*
#:   ⇒ So the default is the assignment it always was, and only `SHAPE_POL_DIR` / `SHAPE_PPGRID`
#:     redirect it -- names this file owns, which nothing upstream can have set.
os.environ['POL_DIR'] = (os.environ.get('SHAPE_POL_DIR')
                         or os.path.join(R7884, '_legs', 'pol_full'))
os.environ['PPGRID'] = (os.environ.get('SHAPE_PPGRID')
                        or os.path.join(R7884, '_legs', 'pp_full'))
sys.path.insert(0, R7846)
import model3 as M3                                                            # noqa: E402
import distances as DI                                                         # noqa: E402,F401
import score_ttteee as SC                                                      # noqa: E402

PARS4 = ('H0', 'OM', 'WB', 'NS')
SPECS = ((0, 'TT'), (1, 'TE'), (2, 'EE'))
RANGES = (('ell 2-30', 2.0, 30.0), ('ell 30-200', 30.0, 200.0),
          ('ell 200-500', 200.0, 500.0), ('ell 500-800', 500.0, 800.0))
H_SIGMA = 0.01
H_X = 1e-3
LO = 0.0
FAILS, RAN = [], []
REFUTED = {}


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def r(name, held, restated_by, got=None):
    """a REGISTERED call the measurement contradicts; `Ⓔ⓵` checks its restatement ran and passed"""
    if held:
        return g(name, True, got)
    print('  [REFUTED] %s   -> restated by %s%s'
          % (name, restated_by, ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    REFUTED[name] = restated_by
    return False


def enforce_restatements():
    ran_ok = [a for a in RAN if a not in FAILS]
    missing = [n for n, by in REFUTED.items() if not any(a.startswith(by) for a in ran_ok)]
    return g('Ⓔ⓵ every refuted registered call has a restatement that ran and passed',
             not missing,
             ('%d refuted: %s' % (len(REFUTED), '; '.join(sorted(REFUTED.values()))))
             if not missing else ('unasserted: %s' % ', '.join(missing)))


def whiten(F):
    return scipy.linalg.cholesky(np.asarray(F, float), lower=True).T


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    rec = json.load(io.open(os.path.join(R7974, 'locate.json'), encoding='utf-8'))
    prev = json.load(io.open(os.path.join(R7976, 'project.json'), encoding='utf-8'))
    x4 = np.array(rec['x_at_node'][str(LO)], float)[:4]
    tau = float(np.array(rec['x_at_node'][str(LO)], float)[4])

    mod = M3.Model3('lcdm')
    keep = np.asarray(mod.ok, bool)
    F, dat = np.asarray(mod.F, float), np.asarray(mod.d, float)
    idx = np.flatnonzero(keep)
    blk = np.asarray(SC.BLOCK, int)[keep]
    lo = np.asarray(SC.BIN_LO, float)[keep]
    hi = np.asarray(SC.BIN_HI, float)[keep]
    mid = 0.5 * (lo + hi)
    out = dict(revision='r7978', item='(1)-(3) form b, the subtraction, the ranges and the shapes',
               node=LO, livelens=bool(getattr(M3, 'LIVELENS', False)),
               pol_dir=os.path.basename(os.path.realpath(M3.POL_DIR)),
               bins=int(keep.sum()), camb_solves=0, blind=True)
    print('\n  LIVELENS %s;  POL_DIR %s;  %d bins;  ell %d - %d'
          % (out['livelens'], out['pol_dir'], out['bins'], int(lo.min()), int(hi.max())))

    # ── Ⓛ⓿ the range the mask cannot answer ─────────────────────────────────────────────────────
    print('\n  Ⓛ⓿  THE ORDER`S FIRST RANGE, COUNTED BEFORE IT IS ASKED FOR')
    print('  ' + '-' * 102)
    counts = {}
    for nm, a, b in RANGES:
        sel = (lo >= a) & (lo < b)
        counts[nm] = dict(total=int(sel.sum()),
                          **{s: int((sel & (blk == i)).sum()) for i, s in SPECS})
        print('    %-14s %3d bins   TT %3d  TE %3d  EE %3d'
              % (nm, counts[nm]['total'], counts[nm]['TT'], counts[nm]['TE'], counts[nm]['EE']))
    out['range_bin_counts'] = counts
    out['unreadable_ranges'] = [nm for nm in counts if counts[nm]['total'] == 0]
    g('Ⓛ⓿ `ell 2-30` holds ZERO bins on this mask and is reported as UNREADABLE, not as a zero',
      counts['ell 2-30']['total'] == 0 and out['unreadable_ranges'] == ['ell 2-30'],
      '2-30 holds %d bins; the mask begins at ell %d'
      % (counts['ell 2-30']['total'], int(lo.min())))

    # ── the point, the residual and the direction ───────────────────────────────────────────────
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
    W = whiten(F)
    B = np.column_stack([W @ np.asarray(v, float) for v in [m0] + [comp[k] for k in PARS4]])
    Q, _ = np.linalg.qr(B)
    u_w = (np.identity(B.shape[0]) - Q @ Q.T) @ (W @ v_sig)
    u_w = u_w / np.linalg.norm(u_w)
    u_bins = scipy.linalg.solve_triangular(W, u_w, lower=False)
    Fu = F @ u_bins
    proj_resid = float(resid @ Fu)

    print('\n  Ⓢ  THE TWO STOPS')
    print('  ' + '-' * 102)
    same_dir = abs(proj_resid - float(prev['projection_total']))
    out['direction_agrees_with_r7976_to'] = same_dir
    g('Ⓢ⓶ the direction is the SAME vector r7976 used: the residual`s projection on it reproduces '
      'r7976`s `+0.79143453` to 1e-12',
      same_dir <= 1e-12, 'here %+.12f against r7976`s %+.12f, apart by %.3e'
      % (proj_resid, prev['projection_total'], same_dir))

    z = np.load(BANK, allow_pickle=True)
    b_lo, b_hi = np.asarray(z['bin_lo'], float), np.asarray(z['bin_hi'], float)
    b_blk = np.asarray(z['block'], int)
    b_dat, b_mod = np.asarray(z['data'], float), np.asarray(z['model'], float)
    bins_same = (b_lo.shape == lo.shape and np.array_equal(b_lo, lo)
                 and np.array_equal(b_hi, hi) and np.array_equal(b_blk, blk))
    dat_rel = float(np.max(np.abs(b_dat - dat)) / max(np.max(np.abs(dat)), 1e-300))
    out['bank_bins_identical'] = bool(bins_same)
    out['bank_data_relative'] = dat_rel
    ok_stop = bins_same and dat_rel <= 1e-12
    g('Ⓢ⓵ cc66`s bank is on THIS mask bin for bin and carries the same data to 1e-12 relative',
      ok_stop, 'bins identical %s; data %.3e relative' % (bins_same, dat_rel))
    if not ok_stop:
        print('\n  ⛔ THE STOP FIRED: form ⒝ is not like-for-like, so ① and ③ are WITHHELD.')
        out['ran'], out['failed'] = RAN, FAILS
        with io.open(os.path.join(HERE, 'shape.json'), 'w', encoding='utf-8') as fh:
            fh.write(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
        return 1

    # ── ① form ⒝ and the subtraction ────────────────────────────────────────────────────────────
    print('\n  ①  FORM ⒝ AND THE SUBTRACTION')
    print('  ' + '-' * 102)
    zc = np.load(CAMBZ, allow_pickle=True)
    ref_a_full = np.asarray(zc['ref_full'], float)
    ref_a = ref_a_full[keep]
    A_a = float((ref_a @ F @ dat) / (ref_a @ F @ ref_a))
    d_a = A * m0 - A_a * ref_a                     #: ⒜, one cosmology, r7976's own object
    d_b = A * m0 - b_mod                           #: ⒝, best fit against best fit
    d_opt = d_b - d_a                              #: what the two optima add, exactly
    pa, pb, po = float(d_a @ Fu), float(d_b @ Fu), float(d_opt @ Fu)
    out.update(projection_residual=proj_resid, projection_delta_a=pa, projection_delta_b=pb,
               projection_optima=po,
               delta_a_matches_r7976=abs(pa - float(prev['delta_projection'])))
    print('    the residual                       %+14.8f' % proj_resid)
    print('    ⒜ one cosmology, no fit either side %+14.8f   (r7976: %+.8f)'
          % (pa, prev['delta_projection']))
    print('    ⒝ best fit against best fit        %+14.8f' % pb)
    print('    the two optima`s own contribution   %+14.8f   = ⒝ - ⒜, exactly' % po)
    print('    the reference`s own residual on ⒝   %+14.8f' % (proj_resid + pb))
    g('Ⓞ⓿ ⒜ reproduces r7976`s own `-0.70424672` to 1e-10, so the control is the same object',
      out['delta_a_matches_r7976'] <= 1e-10,
      'here %+.8f against r7976`s %+.8f' % (pa, prev['delta_projection']))
    r('Ⓞ⓵ the two optima ADD to the shape difference rather than cancel it',
      abs(pb) > abs(pa), 'Ⓞ⓵ᵃ', '⒝ %+.8f against ⒜ %+.8f' % (pb, pa))
    out['reference_residual_on_b'] = float(proj_resid + pb)
    out['b_over_residual'] = float(abs(pb) / abs(proj_resid))
    r('Ⓞ⓶ ⒝ still carries more than half the residual`s pull, with the opposite sign',
      abs(pb) > 0.5 * abs(proj_resid) and pb * proj_resid < 0.0, 'Ⓞ⓶ᵃ',
      '⒝ %+.8f = %.6f of %+.8f, sign product %+.3e'
      % (pb, abs(pb) / abs(proj_resid), proj_resid, pb * proj_resid))
    r('Ⓞ⓷ the optima`s contribution is smaller in magnitude than the shape difference',
      abs(po) < abs(pa), 'Ⓞ⓷ᵃ', 'optima %+.8f against the shape %+.8f' % (po, pa))

    # ── the ⒝ reading that ⒜ could not give, asserted ───────────────────────────────────────────
    #: ⛭⛭ `r7976` ③ read ⒜ and found the reference`s residual at `+0.08718781`, `11` per cent of
    #:   the instrument`s and the SAME sign -- which made the reference look nearly neutral along
    #:   `Σ`.  On ⒝, at the reference`s OWN optimum, it is NEGATIVE.  That is the directly
    #:   comparable statement, and it is the one that matches `r7977`'s uncompensated pair
    #:   (`cc66`'s CMB term RISING `+0.683` on `Σ` alone to `0.010` where the instrument`s falls
    #:   `-0.095`): a negative projection is a term that PENALISES raising `Σ`.
    print('\n  Ⓞᵃ  WHAT ⒝ SAYS THAT ⒜ COULD NOT')
    print('  ' + '-' * 102)
    ref_a_resid = proj_resid + pa
    out['reference_residual_on_a'] = float(ref_a_resid)
    print('    the reference`s own residual on ⒜  %+14.8f   (its parameters held at MINE)'
          % ref_a_resid)
    print('    the reference`s own residual on ⒝  %+14.8f   (at ITS OWN optimum)'
          % (proj_resid + pb))
    g('Ⓞ⓸ᵃ on ⒝ the reference`s own residual is NEGATIVE -- it PENALISES raising `Σ` where the '
      'instrument`s pays -- and ⒜ could not say so, having read it at the instrument`s parameters',
      (proj_resid + pb) < 0.0 < proj_resid and ref_a_resid > 0.0,
      '⒝ %+.8f against ⒜`s %+.8f, with the instrument at %+.8f'
      % (proj_resid + pb, ref_a_resid, proj_resid))
    g('Ⓞ⓹ᵃ and that is the SIGN r7977`s uncompensated pair reports from the other side, so the two '
      'readings agree rather than needing to be reconciled',
      (proj_resid + pb) * proj_resid < 0.0,
      'the reference penalises (%+.8f) where the instrument pays (%+.8f)'
      % (proj_resid + pb, proj_resid))

    def by_block(vec):
        rows = {}
        for i, s in SPECS:
            rows[s] = float(vec[blk == i].sum())
        return rows

    cells = {}
    for nm, vec in (('residual', resid * Fu), ('delta_a', d_a * Fu), ('delta_b', d_b * Fu),
                    ('optima', d_opt * Fu)):
        cells[nm] = dict(by_spectrum=by_block(vec),
                         by_range={rn: float(vec[(lo >= a) & (lo < b)].sum())
                                   for rn, a, b in RANGES},
                         cells={'%s %s' % (s, rn):
                                float(vec[(blk == i) & (lo >= a) & (lo < b)].sum())
                                for i, s in SPECS for rn, a, b in RANGES
                                if counts[rn]['total'] > 0})
    out['additive'] = cells
    print('\n    by spectrum:')
    print('      %-10s %14s %14s %14s' % ('', 'TT', 'TE', 'EE'))
    for nm in ('residual', 'delta_a', 'delta_b', 'optima'):
        s = cells[nm]['by_spectrum']
        print('      %-10s %+14.8f %+14.8f %+14.8f' % (nm, s['TT'], s['TE'], s['EE']))

    # ── ② the ranges ────────────────────────────────────────────────────────────────────────────
    print('\n  ②  THE RANGES  (`ell 2-30` is UNREADABLE and is printed as such, not as a zero)')
    print('  ' + '-' * 102)
    readable = [rn for rn, _, _ in RANGES if counts[rn]['total'] > 0]
    print('      %-10s %14s %14s %14s %14s' % ('', 'ell 2-30', 'ell 30-200', 'ell 200-500',
                                               'ell 500-800'))
    for nm in ('residual', 'delta_a', 'delta_b', 'optima'):
        br = cells[nm]['by_range']
        print('      %-10s %14s %+14.8f %+14.8f %+14.8f'
              % (nm, 'UNREADABLE', br['ell 30-200'], br['ell 200-500'], br['ell 500-800']))
    big_r = max(readable, key=lambda k: abs(cells['residual']['by_range'][k]))
    big_a = max(readable, key=lambda k: abs(cells['delta_a']['by_range'][k]))
    out['largest_readable_range_residual'] = big_r
    out['largest_readable_range_delta_a'] = big_a
    r('Ⓛ⓵ `ell 200-500` carries the largest share of the residual`s pull among the readable ranges',
      big_r == 'ell 200-500', 'Ⓛ⓵ᵃ', 'largest is %s at %+.8f'
      % (big_r, cells['residual']['by_range'][big_r]))
    r('Ⓛ⓶ ⒜`s largest readable range below 800 is the SAME as the residual`s',
      big_a == big_r, 'Ⓛ⓶ᵃ', 'the residual %s, ⒜ %s' % (big_r, big_a))
    cr = cells['residual']['cells']
    r('Ⓛ⓷ in that range TE carries more of the residual`s pull than TT',
      abs(cr['TE %s' % big_r]) > abs(cr['TT %s' % big_r]), 'Ⓛ⓷ᵃ',
      'TE %+.8f against TT %+.8f in %s' % (cr['TE %s' % big_r], cr['TT %s' % big_r], big_r))
    print('\n    per spectrum in %s:   TT %+.8f   TE %+.8f   EE %+.8f'
          % (big_r, cr['TT %s' % big_r], cr['TE %s' % big_r], cr['EE %s' % big_r]))

    # ── the Ⓛ refutations, ASSERTED ─────────────────────────────────────────────────────────────
    print('\n  Ⓛᵃ  THE RANGE REFUTATIONS, RESTATED AS GATES')
    print('  ' + '-' * 102)
    rr = cells['residual']['by_range']
    ra = cells['delta_a']['by_range']
    g('Ⓛ⓵ᵃ `ell 500-800` carries the pull, `ell 30-200` pulls the OTHER way and `ell 200-500` is '
      'nearly inert -- so below `ell 800` the pull is a 500-800 object and not a low-multipole one',
      big_r == 'ell 500-800' and rr['ell 30-200'] * proj_resid < 0.0
      and abs(rr['ell 200-500']) < 0.1 * abs(rr['ell 500-800']),
      '30-200 %+.8f, 200-500 %+.8f, 500-800 %+.8f'
      % (rr['ell 30-200'], rr['ell 200-500'], rr['ell 500-800']))
    g('Ⓛ⓶ᵃ ⒜`s largest readable range is `ell 200-500`, DIFFERENT from the residual`s -- so the '
      'pull and the shape difference part in `ell` as well as in spectrum, and r7976`s `89` per '
      'cent is a fact about the TOTALS and not a co-location',
      big_a == 'ell 200-500' and big_a != big_r,
      'the residual peaks in %s (%+.8f) and ⒜ in %s (%+.8f)'
      % (big_r, rr[big_r], big_a, ra[big_a]))

    # ── ③ the three shapes in the range ② names ─────────────────────────────────────────────────
    print('\n  ③  WHAT ⒜`s DIFFERENCE LOOKS LIKE IN %s' % big_r.upper())
    print('  ' + '-' * 102)
    a_lo, a_hi = [(x, y) for rn, x, y in RANGES if rn == big_r][0]
    shapes = {}
    for i, s in SPECS:
        sel = (blk == i) & (lo >= a_lo) & (lo < a_hi)
        mask = np.zeros(len(SC.BLOCK), bool)
        mask[idx[sel]] = True
        Wb = whiten(SC.fisher_for(mask))
        C = (A * m0)[sel]
        l = mid[sel]
        order = np.argsort(l)
        dC = np.zeros_like(C)
        dC[order] = np.gradient(C[order], l[order])
        T = {'shift': dC, 'amplitude': C, 'width': C * l ** 2}
        y = Wb @ d_a[sel]
        cols = {k: Wb @ v for k, v in T.items()}
        M = np.column_stack([cols['shift'], cols['amplitude'], cols['width']])
        coef, *_ = np.linalg.lstsq(M, y, rcond=None)
        joint = float(1.0 - np.linalg.norm(y - M @ coef) ** 2 / np.linalg.norm(y) ** 2)
        got = {}
        for nm_o, keys in (('declared: shift, amplitude, width',
                            ('shift', 'amplitude', 'width')),
                           ('reversed: width, amplitude, shift',
                            ('width', 'amplitude', 'shift'))):
            basis, share = [], {}
            for k in keys:
                v = cols[k].copy()
                for b2 in basis:
                    v = v - (v @ b2) * b2
                n = float(np.linalg.norm(v))
                if n <= 0:
                    share[k] = 0.0
                    continue
                b2 = v / n
                basis.append(b2)
                share[k] = float((y @ b2) ** 2 / np.linalg.norm(y) ** 2)
            got[nm_o] = share
        shapes[s] = dict(joint_explained=joint, left=float(1.0 - joint), orders=got,
                         norm=float(np.linalg.norm(y)), bins=int(sel.sum()))
        print('    %s (%d bins):  joint explained %.6f, left %.6f' % (s, int(sel.sum()), joint,
                                                                      1.0 - joint))
        for nm_o in got:
            print('      %-36s shift %.6f  amplitude %.6f  width %.6f'
                  % (nm_o, got[nm_o]['shift'], got[nm_o]['amplitude'], got[nm_o]['width']))
    out['shapes'] = shapes
    out['shape_range'] = big_r

    dec = 'declared: shift, amplitude, width'
    rev = 'reversed: width, amplitude, shift'
    spread = max(abs(shapes[s]['orders'][dec][k] - shapes[s]['orders'][rev][k])
                 for _, s in SPECS for k in ('shift', 'amplitude', 'width'))
    out['order_changes_the_shares_by'] = float(spread)
    g('Ⓕ⓿ the templates are NOT orthogonal, and the module shows it: the joint fit is reported '
      'order-free and the per-template shares move by %.6f between the declared order and its '
      'reverse' % spread,
      spread > 1e-06, 'the largest share moved by %.6f between the two orders' % spread)
    rank = {s: max(('shift', 'amplitude', 'width'), key=lambda k: shapes[s]['orders'][dec][k])
            for _, s in SPECS}
    out['largest_template'] = rank
    r('Ⓕ⓵ the SHIFT template takes the largest single share in that range',
      all(v == 'shift' for v in rank.values()), 'Ⓕ⓵ᵃ',
      '; '.join('%s %s' % (s, rank[s]) for _, s in SPECS))
    worst_left = max(shapes[s]['left'] for _, s in SPECS)
    out['most_left_unexplained'] = float(worst_left)
    r('Ⓕ⓶ the three together leave more than 25 per cent of ⒜`s norm unexplained in that range',
      worst_left > 0.25, 'Ⓕ⓶ᵃ',
      '; '.join('%s leaves %.6f' % (s, shapes[s]['left']) for _, s in SPECS))
    r('Ⓕ⓷ the ranking is the same in TE and TT',
      rank['TE'] == rank['TT'], 'Ⓕ⓷ᵃ', 'TE %s against TT %s' % (rank['TE'], rank['TT']))

    # ── the Ⓕ refutations, ASSERTED ─────────────────────────────────────────────────────────────
    print('\n  Ⓕᵃ  THE SHAPE REFUTATIONS, RESTATED AS GATES')
    print('  ' + '-' * 102)
    robust = {s2: (max(('shift', 'amplitude', 'width'),
                       key=lambda k: shapes[s2]['orders'][dec][k])
                   == max(('shift', 'amplitude', 'width'),
                          key=lambda k: shapes[s2]['orders'][rev][k]))
              for _, s2 in SPECS}
    out['ranking_is_order_robust'] = {k: bool(v) for k, v in robust.items()}
    for _, s2 in SPECS:
        print('    %-3s declared %-9s  reversed %-9s  -> %s'
              % (s2, max(('shift', 'amplitude', 'width'),
                         key=lambda k: shapes[s2]['orders'][dec][k]),
                 max(('shift', 'amplitude', 'width'),
                     key=lambda k: shapes[s2]['orders'][rev][k]),
                 'ROBUST' if robust[s2] else 'an ARTEFACT of the ordering'))
    g('Ⓕ⓵ᵃ the shift is largest only in `TE`, and `TE` is the ONLY spectrum whose ranking survives '
      'reversing the order -- so `TT`s and `EE`s rankings are artefacts of the ordering and are not '
      'facts about the difference',
      rank['TE'] == 'shift' and robust['TE'] and not robust['TT'] and not robust['EE'],
      'TE %s (robust); TT %s (%s); EE %s (%s)'
      % (rank['TE'], rank['TT'], 'robust' if robust['TT'] else 'artefact',
         rank['EE'], 'robust' if robust['EE'] else 'artefact'))
    g('Ⓕ⓶ᵃ the three leave only `4` to `14` per cent, so the difference IS these three shapes and '
      'the next question is which parameter moves them, not what the fourth shape is',
      worst_left < 0.25 and all(shapes[s2]['joint_explained'] > 0.75 for _, s2 in SPECS),
      '; '.join('%s explains %.6f' % (s2, shapes[s2]['joint_explained']) for _, s2 in SPECS))
    g('Ⓕ⓷ᵃ the ranking DIFFERS between TE and TT, and the one order-free statement is that `TE`s '
      'largest single share is the shift -- `%.6f` declared and `%.6f` reversed'
      % (shapes['TE']['orders'][dec]['shift'], shapes['TE']['orders'][rev]['shift']),
      rank['TE'] != rank['TT'] and shapes['TE']['orders'][dec]['shift'] > 0.5
      and shapes['TE']['orders'][rev]['shift'] > 0.5,
      'TE shift %.6f / %.6f against TT %s'
      % (shapes['TE']['orders'][dec]['shift'], shapes['TE']['orders'][rev]['shift'], rank['TT']))

    enforce_restatements()
    out['refuted'] = dict(REFUTED)
    secs = time.time() - t0
    out['seconds'] = float(secs)
    out['ran'], out['failed'] = RAN, FAILS
    with io.open(os.path.join(HERE, 'shape.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  %d arm(s), %d failed, %d refuted, %d CAMB solve(s), %.1f s'
          % (len(RAN), len(FAILS), len(REFUTED), out['camb_solves'], secs))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
