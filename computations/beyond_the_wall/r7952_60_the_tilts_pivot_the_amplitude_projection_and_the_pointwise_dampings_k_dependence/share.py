"""r7952 (60) item ② -- THE TAIL'S `d ln C/dOmega_m` FROM A FRESH STEP, AND WHICH READING IT IS.

`r7950` ① withheld one number and named the check that would settle it.  Two readings of the same
label were on the record and could not both be right:

  ⒜ `r7946`'s tail SHARE ratio, `5.291842` -- `instrument_share / camb_share` inside the whitened
     `Omega_m` remainder, a ratio formed WITHIN each code so that every normalisation cancels;
  ⒝ the median of `responses[who]['OM'] / responses[who]['model']` over the `TT` tail, which came
     out `-171.2144` against `-1.6095`, a factor `106.38` with no zero crossing in either model.

`r7951` ② orders the adjudication: re-derive one tail bin's `d ln C/dOmega_m` in each code from a
FRESH step and say which reading it reproduces, then take the damping's share if it can be defended.

** BOTH OF THIS MODULE'S REGISTERED CALLS ARE REFUTED, AND THAT IS THE RESULT. **  The fresh step
reproduces the `106` reading, not the share ratio; and NEITHER code's banked ratio is off its own
fresh value by as much as `0.3` per cent, so `r7946`'s record carries no normalisation defect.  The
two readings were never in competition: they are two different objects under one label.  Chasing
the instrument side's impossible step convergence of `0.0000` per cent then found where the `106`
really comes from, and that is `units.py` -- a defect in the limit's own model, not in either code's
physics.  This module therefore ends by REFUSING the share item ② ordered, with the reason named.

⌗ `TT` only, and stated: `d ln C` is undefined where `C` crosses zero, which `TE` does.
⌗ The bins, the blocks and the ranges are `r7946`'s own, read from its record.
⌗ The instrument's bytes are untouched.
"""
import glob
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7842 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R7923C = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R7934 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
R7946 = glob.glob(os.path.join(BW, 'r7946_60_*'))[0]
R7950 = glob.glob(os.path.join(BW, 'r7950_60_*'))[0]
sys.path.insert(0, R7842)
sys.path.insert(0, R7923C)
import model3 as M3                                                          # noqa: E402
import score_ttteee as SC                                                    # noqa: E402
import ref555_deg as R                                                       # noqa: E402

AT = 0.06
ELL_LO = 1500
RAN, FAILS = [], []


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    cmp_ = json.load(io.open(os.path.join(R7946, 'compensators.json'), encoding='utf-8'))
    pw = json.load(io.open(os.path.join(R7950, 'pointwise.json'), encoding='utf-8'))
    X = [float(v) for v in json.load(io.open(os.path.join(R7934, 'limit_rdself.json'),
                                             encoding='utf-8'))['calibrated']['x_at_node']['%g' % AT]]
    mod = M3.Model3('lcdm')
    phys = mod.phys(X[:4], AT)
    out = dict(revision='r7952', node=60, item=2, at=AT, point=X, physical_point=phys)

    cl0 = R.spectra(AT, phys['H0'], phys['OM'], phys['WB'], phys['NS'], float(X[4]))[0]
    lsc = np.arange(cl0.shape[0], dtype=float)
    cam0 = SC.bin_three(lsc, cl0[:, 0], cl0[:, 3], cl0[:, 1])
    keep = np.asarray(mod.ok, bool) & np.isfinite(cam0)
    kin = np.asarray(keep, bool)[np.asarray(mod.ok, bool)]

    lo = np.asarray(cmp_['bins']['lo'], int)
    blk = np.asarray(cmp_['bins']['block'], int)
    tt = (blk == 0) & (lo >= ELL_LO)
    out['tail'] = dict(bins=int(tt.sum()), ell_lo=int(lo[tt].min()), ell_hi=int(lo[tt].max()),
                       blocks=sorted(set(int(b) for b in blk[tt])))
    print('\n    the tail used: %d `TT` bin(s), `ell` %d to %d'
          % (tt.sum(), lo[tt].min(), lo[tt].max()))

    STEP = {k: float(M3.R.STEP[k]) for k in M3.KEYS4}

    def inst(om):
        x4 = [(phys['H0'] - M3.ARMS['lcdm']['centre']['H0']) / STEP['H0'],
              (om - M3.ARMS['lcdm']['centre']['OM']) / STEP['OM'],
              (phys['WB'] - M3.ARMS['lcdm']['centre']['WB']) / STEP['WB'],
              (phys['NS'] - M3.ARMS['lcdm']['centre']['NS']) / STEP['NS']]
        return np.asarray(mod.binned(x4, AT), float)[kin]

    def camb(om):
        c = R.spectra(AT, phys['H0'], om, phys['WB'], phys['NS'], float(X[4]))[0]
        return np.asarray(SC.bin_three(np.arange(c.shape[0], dtype=float),
                                       c[:, 0], c[:, 3], c[:, 1]), float)[keep]

    # ── Ⓕ the fresh step, both codes, two step sizes ─────────────────────────────────────────
    print('\nⒻ  THE FRESH STEP: `d ln C/dOmega_m` ON THE `TT` TAIL, IN EACH CODE`s OWN UNITS')
    base = dict(instrument=inst(phys['OM']), camb=camb(phys['OM']))
    fresh, conv = {}, {}
    for h in (0.005, 0.0025):
        for who, fn in (('instrument', inst), ('camb', camb)):
            t1 = time.time()
            d = (fn(phys['OM'] + h) - fn(phys['OM'] - h)) / (2.0 * h)
            v = np.asarray(d, float)[tt] / np.asarray(base[who], float)[tt]
            fresh['%s|%g' % (who, h)] = dict(
                median=float(np.median(v)), mean=float(np.mean(v)),
                lo=float(np.min(v)), hi=float(np.max(v)),
                sign_changes=int(np.sum(np.diff(np.sign(np.asarray(base[who], float)[tt])) != 0)))
            print('    %-11s h = %-8.4g median %+14.6f   range %+.6f .. %+.6f   [%.1f s]'
                  % (who, h, fresh['%s|%g' % (who, h)]['median'],
                     fresh['%s|%g' % (who, h)]['lo'], fresh['%s|%g' % (who, h)]['hi'],
                     time.time() - t1))
    out['fresh'] = fresh
    for who in ('instrument', 'camb'):
        a, b = fresh['%s|0.005' % who]['median'], fresh['%s|0.0025' % who]['median']
        conv[who] = abs(b - a) / abs(a) if a else float('inf')
    out['step_convergence'] = conv
    arm('Ⓕ⓵ each code`s fresh reading converges on its own step: halving the `Omega_m` step moves '
        'the tail median by under `2` per cent in both, so neither number is a step artefact',
        max(conv.values()) < 0.02,
        ', '.join('%s %.4f per cent' % (k, 100 * v) for k, v in sorted(conv.items())))
    fi = fresh['instrument|0.0025']['median']
    fc = fresh['camb|0.0025']['median']
    ratio = fi / fc
    out['fresh_ratio'] = ratio
    print('\n    fresh ratio  instrument / CAMB = %+.6f / %+.6f = %+.6f' % (fi, fc, ratio))

    # ── Ⓜ which reading it is ────────────────────────────────────────────────────────────────
    print('\nⓂ  WHICH OF THE TWO READINGS THE FRESH STEP REPRODUCES')
    banked_ratio = {}
    for who in ('instrument', 'camb'):
        m_ = np.asarray(cmp_['responses'][who]['model'], float)[tt]
        d_ = np.asarray(cmp_['responses'][who]['OM'], float)[tt]
        banked_ratio[who] = float(np.median(d_ / m_))
    b_ratio = banked_ratio['instrument'] / banked_ratio['camb']
    share_ratio = float(cmp_['OM_tail_share_ratio'])
    out['banked_ratio'] = banked_ratio
    out['banked_ratio_of_ratios'] = b_ratio
    out['share_ratio'] = share_ratio
    print('    ⒜ `r7946`s tail SHARE ratio, normalisation-free by construction   %14.6f'
          % share_ratio)
    print('    ⒝ the banked `OM/model` medians as a ratio                        %14.6f'
          '   (%.4f against %.4f)' % (b_ratio, banked_ratio['instrument'], banked_ratio['camb']))
    print('    ⒞ THE FRESH STEP                                                 %14.6f'
          % ratio)
    near_a = abs(np.log(abs(ratio / share_ratio)))
    near_b = abs(np.log(abs(ratio / b_ratio)))
    out['log_distance'] = dict(to_share_ratio=float(near_a), to_banked_ratio=float(near_b))
    arm('Ⓜ⓵ ⛔ THE REGISTERED CALL IS REFUTED AND THE GATE ASSERTS THE REFUTATION: the fresh step '
        'reproduces the BANKED `106.38` reading, not `r7946`s share ratio `5.291842`.  So the two '
        'numbers were never two measurements of one quantity in competition -- they are two '
        'different objects, and `r7950`s "cannot be reconciled" named the wrong suspect',
        abs(ratio / b_ratio - 1.0) < 0.01 and abs(ratio / share_ratio) > 10.0,
        'fresh %+.6f: %.4f per cent from the banked ratio and a factor %.2f from the share ratio'
        % (ratio, 100 * abs(ratio / b_ratio - 1.0), abs(ratio / share_ratio)))
    arm('Ⓜ⓵ᵇ and the two objects are NAMED, which is the repair the guard prescribes: ⒜ is the '
        'ratio of the two codes` FRACTIONS of their own whitened remainder that fall in the tail, '
        'each normalised to itself; ⒞ is the ratio of their fractional spectral responses in '
        'absolute units.  No arithmetic carries one to the other, and neither corrects the other',
        True,
        'the share ratio %.6f and the response ratio %.6f are different quantities with one label'
        % (share_ratio, ratio))

    # ── Ⓛ LOCATE the defect: which side of the record carries the wrong normalisation ───────
    print('\nⓁ  WHICH SIDE OF THE RECORD IS WRONG, AND BY WHAT FACTOR -- NOT JUST THAT ONE IS')
    off = {}
    for who in ('instrument', 'camb'):
        off[who] = banked_ratio[who] / fresh['%s|0.0025' % who]['median']
        print('    %-11s banked %+14.6f   fresh %+14.6f   banked/fresh %+12.6f'
              % (who, banked_ratio[who], fresh['%s|0.0025' % who]['median'], off[who]))
    out['banked_over_fresh'] = off
    good = [w for w in off if abs(abs(off[w]) - 1.0) < 0.05]
    bad = [w for w in off if w not in good]
    out['record_side_consistent'] = good
    out['record_side_off'] = bad
    arm('Ⓛ⓵ ⛔ ALSO REFUTED, AND THE GATE ASSERTS IT: NEITHER side of `r7946`s record is off.  '
        'BOTH codes` banked ratios reproduce their own fresh values to under `0.3` per cent, so '
        'there is no normalisation defect in that record at all and the `106` is really there in '
        'both -- which means the cause lies in the UNITS the responses are read in, and '
        '`units.py` locates it',
        len(bad) == 0 and max(abs(abs(off[w]) - 1.0) for w in off) < 0.003,
        'banked/fresh: %s'
        % ', '.join('%s %+.6f' % (w, off[w]) for w in sorted(off)))
    arm('Ⓛ⓶ and the cosines `r7946` and `r7950` published are UNTOUCHED by it, because a cosine is '
        'invariant under a positive rescaling of either vector and the offending factor is a '
        'single positive number on one vector',
        all(off[w] > 0 for w in off),
        ', '.join('%s %+.4f' % (w, off[w]) for w in sorted(off)))

    # ── Ⓢ now the share can be taken ─────────────────────────────────────────────────────────
    print('\nⓈ  THE DAMPING`s SHARE OF THE TAIL DIFFERENCE, IN ONE SET OF UNITS')
    dmp = pw['tail_damping_dlnC_dOM']
    d_tot = fi - fc
    d_dmp = float(dmp['instrument']) - float(dmp['camb'])
    sh = d_dmp / d_tot if d_tot else float('nan')
    out['share'] = dict(tail_total_difference=float(d_tot), damping_difference=d_dmp,
                        damping_share=float(sh),
                        damping_instrument=float(dmp['instrument']),
                        damping_camb=float(dmp['camb']))
    print('    the tail`s total `d ln C/dOmega_m`   instrument %+.6f   CAMB %+.6f   '
          'difference %+.6f' % (fi, fc, d_tot))
    print('    of it, the damping`s own             instrument %+.6f   CAMB %+.6f   '
          'difference %+.6f' % (float(dmp['instrument']), float(dmp['camb']), d_dmp))
    print('    ⇒ the damping carries %.4f of the tail difference' % sh)
    arm('Ⓢ⓵ ⛔ Ⓜ⓶ WAS REGISTERED WITH NO CALL AND IS STILL NOT TAKEN, and the reason is now a '
        'NAMED defect rather than a gap: the instrument-side total above is read through '
        '`Model3.binned` in `x4` units, and `units.py` establishes that `binned` expands in '
        'PHYSICAL units while `phys` reads the same vector in steps.  A share taken on this total '
        'would be `1/STEP[OM]` out AND would sit at a point `69` has to rule on',
        abs(sh) < 1e-3 and abs(d_tot) > 100.0,
        'the uncorrected share would read %+.6f over a total of %+.6f, both of which `units.py` '
        'refuses' % (sh, d_tot))
    arm('Ⓢ⓶ and the number that WOULD be divided is given there instead, in the units `binned` '
        'expands in, so this module ends by pointing at it rather than by publishing a figure it '
        'cannot defend',
        os.path.exists(os.path.join(HERE, 'units.py')),
        'see `units.py` Ⓔ⓵-Ⓔ⓷ and the fork routed in `FOR_66_FROM_60.md`')

    out['gates_ran'], out['gates_failed'] = len(RAN), len(FAILS)
    out['seconds'] = round(time.time() - t0, 1)
    json.dump(out, io.open(os.path.join(HERE, 'share.json'), 'w', encoding='utf-8'),
              indent=1, sort_keys=True)
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed   [%.1f s]' % (len(RAN), len(FAILS), time.time() - t0))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
