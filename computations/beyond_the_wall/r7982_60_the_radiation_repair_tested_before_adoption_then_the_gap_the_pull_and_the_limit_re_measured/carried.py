#!/usr/bin/env python3
"""r7982 (60) item ② — RE-MEASURING WHAT THE DEFECT WAS CARRYING.

Order `r7981` ②: *"With the repaired default: `Δ` at ⒜'s point (and its shift-in-`ℓ` content in `TE`
`ℓ 500`–`800`, which `r_s` would produce), your `Σ = 0` residual's pull along `Σ` by range under the
dense whitening, and your profile's minimum `Σ_min`."*

⛭⛭ ** THE TWO LEGS ARE PURE BANKS, AND THAT IS WHAT MAKES THE REPAIR THE ONLY DIFFERENCE. **  The
bank `r7978` and `r7980` read -- `r7884`'s assembled `pol_full` -- is a COMPOSITE: its `Σ = 0` point
and all four parameter directions come from `pol_grid_bvel1_nufd_only`, but its five NONZERO sums
come from `pol_grid_bvel1_nuhier`, a different rung.  The repaired bank
`pol_grid_bvel1_nufd_dneff044` is pure.  ⇒ So the comparison is run on
`pol_grid_bvel1_nufd_only` against `pol_grid_bvel1_nufd_dneff044`, which differ in `DNEFF` and in
NOTHING ELSE, and the composite's own numbers are reported BESIDE them as a third column rather than
used as the baseline (`Ⓢ⓺`).

⛭ ** AND THE RULER IS HELD FIXED AS WELL AS CHANGED. **  The surviving `Σ` direction is built from the
instrument's own responses, so the repair moves the ruler as well as the object.  Every projection is
therefore reported TWICE: on the control's direction, which isolates what the spectra did, and on
each leg's own direction, which is what that instrument would report for itself.  *`r7138`'s guard:
when two descriptions differ, first ask whether the difference survives a change of clock.*

    python3 carried.py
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
R7978 = glob.glob(os.path.join(BW, 'r7978_60_*'))[0]
R7980 = glob.glob(os.path.join(BW, 'r7980_60_*'))[0]
PULL_COMPOSITE = +0.79143453          #: `r7976` ②, read on `pol_full`
DELTA_COMPOSITE = -0.70424672         #: `r7976` ③ / `r7978` ⒜, same bank
TE_SHIFT_R7978 = 0.7487818452262642   #: `r7978` ③, `TE` in `ℓ 500`-`800`, declared order
RANGES = (('ell 2-30', 2.0, 30.0), ('ell 30-200', 30.0, 200.0), ('ell 200-500', 200.0, 500.0),
          ('ell 500-800', 500.0, 800.0), ('ell 800+', 800.0, 1e9))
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
    return g('Ⓔ⓿ every refuted registered call has a restatement that ran and passed', not miss,
             ('%d refuted: %s' % (len(REFUTED), '; '.join(sorted(REFUTED.values()))))
             if not miss else ('unasserted: %s' % ', '.join(miss)))


def by_range(vec, Fu, lo):
    """The additive split of `vec · Fu` by `ℓ` range, which sums to the total by construction."""
    c = np.asarray(vec, float) * np.asarray(Fu, float)
    out = {}
    for nm, a, b in RANGES:
        sel = (lo >= a) & (lo < b)
        out[nm] = float(c[sel].sum()) if sel.any() else None
    return out


def peak(d):
    live = {k: v for k, v in d.items() if v is not None}
    return max(live, key=lambda k: abs(live[k]))


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    L = {}
    for nm in ('control', 'repaired'):
        z = np.load(os.path.join(HERE, 'leg_%s.npz' % nm), allow_pickle=True)
        L[nm] = dict(z=z, meta=json.loads(str(z['meta'])))
    C, R = L['control'], L['repaired']
    out = dict(revision='r7982', item='(2) re-measuring what the defect was carrying', blind=True,
               camb_solves=0, legs={k: v['meta'] for k, v in L.items()})

    # ── Ⓢ the stops ─────────────────────────────────────────────────────────────────────────────
    print('\n  Ⓢ  THE STOPS')
    print('  ' + '-' * 102)
    g('Ⓢ⓺ⁱ each leg read the bank it was ASKED for, and the two differ only in `DNEFF`',
      C['meta']['pol_dir'] == C['meta']['asked_pol'] == 'pol_grid_bvel1_nufd_only'
      and R['meta']['pol_dir'] == R['meta']['asked_pol'] == 'pol_grid_bvel1_nufd_dneff044',
      'control %s; repaired %s' % (C['meta']['pol_dir'], R['meta']['pol_dir']))
    g('Ⓢ⓺ⁱⁱ the data, the mask and the Fisher are IDENTICAL across the legs -- they are the '
      'measurement, not the model -- so every difference below is the instrument`s',
      bool(np.array_equal(C['z']['keep'], R['z']['keep']))
      and float(np.max(np.abs(C['z']['d'] - R['z']['d']))) == 0.0
      and float(np.max(np.abs(C['z']['F'] - R['z']['F']))) == 0.0,
      '%d bins, data and Fisher agree bit for bit' % int(C['z']['keep'].sum()))
    g('Ⓢ⓺ⁱⁱⁱ both legs sit at the SAME physical point, and it is the one `r7976`s cached reference '
      'was solved at, so `Δ` costs no CAMB solve',
      C['meta']['phys'] == R['meta']['phys']
      and abs(C['meta']['cached_point'][1] - C['meta']['phys']['H0']) < 1e-12
      and abs(C['meta']['cached_point'][2] - C['meta']['phys']['OM']) < 1e-12
      and abs(C['meta']['cached_point'][5] - C['meta']['tau']) < 1e-12,
      'H0 %.7f, Om %.8f, tau %.10f' % (C['meta']['phys']['H0'], C['meta']['phys']['OM'],
                                       C['meta']['tau']))

    lo = np.asarray(C['z']['lo'], float)
    cp, rp = float(C['meta']['pull']), float(R['meta']['pull'])
    cd, rd = float(C['meta']['delta_projection']), float(R['meta']['delta_projection'])
    g('Ⓢ⓺ ⛔ AND THE COMPOSITE`S OWN NUMBERS ARE NOT THE BASELINE: on a PURE bank the pull is '
      '`%+.8f` where `pol_full` gave `%+.8f` -- a difference of `%.2f` per cent -- and `Δ` is '
      '`%+.8f` against `%+.8f`, because the composite substitutes `nuhier` solves for the five '
      'NONZERO sums and the `Σ` direction is built across them'
      % (cp, PULL_COMPOSITE, 100.0 * abs(cp / PULL_COMPOSITE - 1.0), cd, DELTA_COMPOSITE),
      abs(cp / PULL_COMPOSITE - 1.0) > 0.05,
      'the pull differs by %.2f per cent and Δ by %.2f per cent between the pure bank and the '
      'composite' % (100.0 * abs(cp / PULL_COMPOSITE - 1.0),
                     100.0 * abs(cd / DELTA_COMPOSITE - 1.0)))
    te_c = C['meta']['shapes']['TE']['orders']['declared']['shift']
    g('Ⓢ⓻ and the SHAPE fit is NOT affected by the composite: the control leg reproduces `r7978` '
      '③`s `TE` shift share to `%.3e`, because that fit reads only the `Σ = 0` point and the four '
      'directions, all of which the composite took from this same pure bank'
      % abs(te_c - TE_SHIFT_R7978), abs(te_c - TE_SHIFT_R7978) < 1e-12,
      'control %.12f against r7978`s %.12f' % (te_c, TE_SHIFT_R7978))

    # ── Δ and the pull, on both rulers ──────────────────────────────────────────────────────────
    print('\n  Ⓔ  `Δ` AND THE PULL, ON THE CONTROL`S RULER AND ON EACH LEG`S OWN')
    print('  ' + '-' * 102)
    FuC, FuR = np.asarray(C['z']['Fu'], float), np.asarray(R['z']['Fu'], float)
    dC, dR = np.asarray(C['z']['delta'], float), np.asarray(R['z']['delta'], float)
    rC, rR = np.asarray(C['z']['resid'], float), np.asarray(R['z']['resid'], float)
    fixed = dict(control_delta=float(dC @ FuC), repaired_delta=float(dR @ FuC),
                 control_pull=float(rC @ FuC), repaired_pull=float(rR @ FuC))
    ownd = dict(control_delta=cd, repaired_delta=rd, control_pull=cp, repaired_pull=rp)
    out['on_the_controls_direction'] = fixed
    out['on_each_legs_own_direction'] = ownd
    print('      %-28s %16s %16s %12s' % ('', 'control', 'repaired', 'moved'))
    for lab, dd in (('on the control`s direction', fixed), ('on each leg`s own direction', ownd)):
        print('      %-28s' % lab)
        for q in ('delta', 'pull'):
            a, b = dd['control_' + q], dd['repaired_' + q]
            print('        %-26s %16.8f %16.8f %+12.8f' % (q, a, b, b - a))
    md_f = abs(fixed['repaired_delta'] - fixed['control_delta']) / abs(fixed['control_delta'])
    mp_f = abs(fixed['repaired_pull'] - fixed['control_pull']) / abs(fixed['control_pull'])
    md_o = abs(rd - cd) / abs(cd)
    mp_o = abs(rp - cp) / abs(cp)
    out.update(delta_moved_fraction_fixed=md_f, pull_moved_fraction_fixed=mp_f,
               delta_moved_fraction_own=md_o, pull_moved_fraction_own=mp_o)

    #: ⛔ the identity that makes the two numbers ONE number on a fixed direction
    sumC = rC + dC
    sumR = rR + dR
    ident = float(np.max(np.abs(sumR - sumC)))
    equal_opposite = abs((fixed['repaired_delta'] - fixed['control_delta'])
                         + (fixed['repaired_pull'] - fixed['control_pull']))
    uc = np.asarray(C['z']['u_bins'], float)
    ur = np.asarray(R['z']['u_bins'], float)
    FF = np.asarray(C['z']['F'], float)
    cos_u = float(abs(uc @ FF @ ur)
                  / np.sqrt(float(uc @ FF @ uc) * float(ur @ FF @ ur)))
    out.update(residual_plus_delta_is_bank_independent=ident,
               equal_and_opposite_to=float(equal_opposite), direction_cosine=cos_u)
    g('Ⓔ⓵ⁱ ⛔ ON A FIXED DIRECTION THE TWO NUMBERS ARE ONE NUMBER: `resid + Δ = d - A_ref·ref` holds '
      'nothing of the instrument, so it is bit-identical across the legs (`%.3e` on `555` bins) and '
      'the pull and `Δ` must move EQUAL AND OPPOSITE -- they do, to `%.3e`. ⇒ So the repair`s effect '
      'on the pair, read on one ruler, is `%+.8f` and not two independent numbers'
      % (ident, equal_opposite, fixed['repaired_pull'] - fixed['control_pull']),
      ident < 1e-09 and equal_opposite < 1e-09)
    g('Ⓔ⓵ⁱⁱ and the two rulers differ because the DIRECTION TURNS: the control`s surviving `Σ` '
      'direction and the repaired one have a whitened cosine of `%.8f`, so a projection read on '
      'each leg`s own direction is not a projection of the same thing' % cos_u,
      cos_u < 0.9999, 'the direction turns by %.6f in cosine' % (1.0 - cos_u))

    r('Ⓔ⓵ ⒜`s `Δ` on the surviving `Σ` direction moves by MORE than `10` per cent of its own '
      'magnitude once the repair is in',
      md_f > 0.10 and md_o > 0.10, 'Ⓔ⓵ᵃ',
      '%.4f on the control`s direction and %.4f on each leg`s own -- both under a tenth'
      % (md_f, md_o))
    r('Ⓔ⓷ the pull itself changes by LESS than `5` per cent', mp_o < 0.05 and mp_f < 0.05,
      'Ⓔ⓷ᵃ',
      '%.4f on the control`s direction and %.4f on each leg`s own' % (mp_f, mp_o))
    g('Ⓔ⓷ᵃ ⛔ AND THE REFUTATION DOES NOT SURVIVE A CHANGE OF CLOCK, WHICH IS THE ANSWER: on ONE '
      'direction the pull moves `%.2f` per cent -- INSIDE the registered `5` -- and the `%.2f` per '
      'cent comes from reading each leg on its OWN direction, which turns (cosine `%.8f`). ⇒ So the '
      'residual`s own position along `Σ` barely moves and `r7980` ③`s `1.9014e-05` is not refuted; '
      'what the repair moves is WHERE THE SURVIVING `Σ` DIRECTION POINTS'
      % (100.0 * mp_f, 100.0 * mp_o, cos_u),
      mp_f < 0.05 and mp_o > 0.05 and cos_u < 0.9999,
      'fixed ruler %.4f against own ruler %.4f, a factor %.2f'
      % (mp_f, mp_o, mp_o / max(mp_f, 1e-300)))
    g('Ⓔ⓵ᵃ and on the FIXED ruler `Δ` and the pull move by the same `%.8f` in opposite senses, so '
      'neither is the smaller mover -- the question "which of the two the defect was carrying" has '
      'no answer at this resolution, and the item reports that rather than ranking them'
      % abs(fixed['repaired_pull'] - fixed['control_pull']),
      abs(md_f - mp_f) < 0.01 and equal_opposite < 1e-09,
      'Δ %.4f against the pull %.4f on one ruler; %.4f and %.4f on their own'
      % (md_f, mp_f, md_o, mp_o))

    # ── the pull by range ───────────────────────────────────────────────────────────────────────
    print('\n  Ⓔ⓶  THE PULL BY `ℓ` RANGE, UNDER THE DENSE WHITENING')
    print('  ' + '-' * 102)
    rng = dict(control_own=by_range(rC, FuC, lo), repaired_own=by_range(rR, FuR, lo),
               repaired_on_control=by_range(rR, FuC, lo),
               control_delta=by_range(dC, FuC, lo), repaired_delta=by_range(dR, FuR, lo))
    out['by_range'] = rng
    hdr = [nm for nm, _, _ in RANGES]
    print('      %-24s %13s %13s %13s %13s %13s' % tuple([''] + hdr))
    for lab in ('control_own', 'repaired_own', 'repaired_on_control', 'control_delta',
                'repaired_delta'):
        print('      %-24s' % lab, end='')
        for nm in hdr:
            v = rng[lab][nm]
            print(' %13s' % ('unreadable' if v is None else '%+13.8f' % v), end='')
        print()
    pk = {k: peak(v) for k, v in rng.items()}
    out['peaks'] = pk
    r('Ⓔ⓶ the pull`s peak STAYS in `ℓ 500`-`800` once the repair is in',
      pk['repaired_own'] == 'ell 500-800' and pk['control_own'] == 'ell 500-800', 'Ⓔ⓶ᵃ',
      'control peaks in %s, repaired in %s (and on the control`s own direction, %s)'
      % (pk['control_own'], pk['repaired_own'], pk['repaired_on_control']))
    g('Ⓔ⓶ᵛ `ℓ 2`-`30` is reported UNREADABLE on this mask in every column, never as a projection '
      'of zero', all(v['ell 2-30'] is None for v in rng.values()),
      'the mask begins at ell %d' % int(lo.min()))

    # ── the shift content ───────────────────────────────────────────────────────────────────────
    print('\n  Ⓔ⓸  THE SHIFT-IN-`ℓ` CONTENT OF `Δ` IN `ℓ 500`-`800`')
    print('  ' + '-' * 102)
    sh = {k: L[k]['meta']['shapes'] for k in L}
    out['shapes'] = sh
    print('      %-10s %-10s %12s %12s %12s %12s' % ('spectrum', 'order', 'shift', 'amplitude',
                                                      'width', 'joint'))
    for s in ('TT', 'TE', 'EE'):
        for leg in ('control', 'repaired'):
            for o in ('declared', 'reversed'):
                q = sh[leg]['shapes' if False else s]['orders'][o]
                print('      %-10s %-10s %12.6f %12.6f %12.6f %12.6f'
                      % ('%s %s' % (s, leg[:4]), o, q['shift'], q['amplitude'], q['width'],
                         sh[leg][s]['joint_explained']))
    te_r = sh['repaired']['TE']['orders']['declared']['shift']
    te_rr = sh['repaired']['TE']['orders']['reversed']['shift']
    te_cr = sh['control']['TE']['orders']['reversed']['shift']
    out.update(te_shift_control=te_c, te_shift_repaired=te_r,
               te_shift_control_reversed=te_cr, te_shift_repaired_reversed=te_rr)
    r('Ⓔ⓸ `Δ``s `TE` shift-in-`ℓ` share FALLS from `r7978` ③`s `0.748782`, since a shift is what an '
      '`r_s` difference produces and the repair removes most of one -- and it falls under BOTH '
      'Gram-Schmidt orders, `r7978` having measured the shares moving `0.731201` between them',
      te_r < te_c and te_rr < te_cr, 'Ⓔ⓸ᵃ',
      'declared %.6f -> %.6f (a factor %.2f); reversed %.6f -> %.6f'
      % (te_c, te_r, te_c / max(te_r, 1e-300), te_cr, te_rr))

    enforce_restatements()
    out['refuted'] = dict(REFUTED)
    out['seconds'] = float(time.time() - t0)
    out['ran'], out['failed'] = RAN, FAILS
    io.open(os.path.join(HERE, 'carried.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  %d arm(s), %d failed, %d refuted, %.1f s'
          % (len(RAN), len(FAILS), len(REFUTED), out['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
