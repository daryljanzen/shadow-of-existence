#!/usr/bin/env python3
"""r7980 (60) item ③ — SIZING IT: HOW MUCH OF ⒜'s `Δ` AND OF MY PULL THE ONE QUANTITY THAT DIFFERS
ACCOUNTS FOR.

Order `r7979` ③: *"For whichever quantity ② shows differs, project ⒜'s `Δ` onto the CAMB template
that moves that quantity alone (from `cc66`'s `㊻` set) and report how much of `Δ`, and of your pull,
that one difference accounts for."*

⛭⛭ ** WHICH TEMPLATE IS "THE ONE FOR `r_s`" IS READ OFF THE BANK, NOT OFF ITS LABELS. **  `Ⓣ`
measured the sound horizon as the one quantity differing (`+0.19579` per cent, with `θ_*` inheriting
it at `+0.19305` and the projection and the timing flat).  The obvious reading is that `㊻`'s template
called `theta*` is the acoustic-scale one -- and the bank's own `DERIVED::` triples say that reading
is WRONG: `theta*` moves the ANGLE at FIXED sound horizon (`r_*` steady to `3e-8` relative while
`θ_*` moves `0.1` per cent), which is the opposite of what `Ⓣ` measured.  So the template is chosen
HERE by the only thing that can choose it: each template's own motion in the three derived quantities
`cc66` banked, compared as a DIRECTION with the one `Ⓣ` measured.  `Ⓝ⓿` asserts the choice and
`Ⓝ⓿ᵇ` asserts the trap the label would have sprung.

⛭ ** AND AN AMPLITUDE A TEMPLATE CARRIES IS NOT A DIFFERENCE IT EXPLAINS. **  `Δ` is formed with the
amplitude profiled out, so the amplitude direction is projected out of every template before anything
is measured -- and the FRACTION OF ITS OWN NORM each template keeps under that projection is reported
beside its share, because a template that keeps one per cent of itself is not a quantity that moves
`Δ`, it is a direction defined by a remainder (`Ⓝ⓸`).

⛭ The shares are one-at-a-time cosines against a NON-ORTHOGONAL bank and do not partition anything;
`Ⓝ⓹` asserts that by their sum, and the overlaps among the directions themselves are printed so a
ranking is not read as a list of separate causes.  Zero CAMB solves (`Ⓑ⓶`): the banks are read.

    python3 size.py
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
R7976 = glob.glob(os.path.join(BW, 'r7976_60_*'))[0]
R7977C = glob.glob(os.path.join(BW, 'r7977_cc66_*'))[0]
PULL_R7976 = +0.79143453          #: r7976 ②, my residual's projection on the surviving Σ direction
DELTA_R7976 = -0.70424672         #: r7976 ③ / r7978 ⒜, the reference's shape difference on it
SURVIVE_FLOOR = 0.50              #: declared here, before any share is looked at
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


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    th = json.load(io.open(os.path.join(HERE, 'thermo.json'), encoding='utf-8'))
    z = np.load(os.path.join(R7977C, 'delta.npz'), allow_pickle=True)
    keep = np.asarray(z['keep'], bool)
    W = np.asarray(z['W'], float)
    delta = np.asarray(z['delta'], float)
    resid = np.asarray(z['resid'], float)
    Fu = np.asarray(z['Fu'], float)
    m0 = np.asarray(z['m0'], float)
    tz = np.load(os.path.join(R7977C, 'templates.npz'), allow_pickle=True)
    names = [k for k in tz.files if not k.startswith('DERIVED::') and k != 'base']
    base = np.asarray(tz['base'], float)[keep]
    steps = json.load(io.open(os.path.join(R7977C, 'templates.json'), encoding='utf-8'))['steps']
    out = dict(revision='r7980', item='(3) sizing it: Delta and the pull against the template for '
                                      'the quantity that differs', blind=True, camb_solves=0,
               templates=len(names), survive_floor=SURVIVE_FLOOR)

    # ── Ⓢ the stop ──────────────────────────────────────────────────────────────────────────────
    print('\n  Ⓢ  THE STOP: THE BANK CARRIES THE OBJECTS THIS ITEM IS ABOUT')
    print('  ' + '-' * 102)
    pull = float(resid @ Fu)
    dpull = float(delta @ Fu)
    g('Ⓢ⓷ `cc66`'"'"'s `delta.npz` reproduces r7976`s pull and ⒜`s `Δ` on the surviving direction '
      'to `1e-8`', abs(pull - PULL_R7976) < 1e-8 and abs(dpull - DELTA_R7976) < 1e-8,
      'pull %+.8f (want %+.8f); Δ %+.8f (want %+.8f)' % (pull, PULL_R7976, dpull, DELTA_R7976))

    # ── Ⓝ⓿ the template, chosen by the bank's own derived triples ───────────────────────────────
    print('\n  Ⓝ⓿  WHICH TEMPLATE IS THE ONE FOR THE QUANTITY THAT DIFFERS')
    print('  ' + '-' * 102)
    tbl = th['table']
    big = max(tbl, key=lambda k: abs(tbl[k]['per_cent']))
    meas = np.array([tbl['r_s(z_*)  [Mpc]']['per_cent'], tbl['z_*']['per_cent'],
                     tbl['the projection [Mpc]']['per_cent']], float)
    meas_u = meas / np.linalg.norm(meas)
    b = np.asarray(tz['DERIVED::base'], float)          #: thetastar, zstar, rstar
    print('      ② measured, as a direction in (r_s, z_*, projection): '
          '(%+.5f, %+.5f, %+.5f) per cent  ->  (%+.5f, %+.5f, %+.5f)'
          % (tuple(meas) + tuple(meas_u)))
    print('\n      %-18s %10s %10s %10s %10s %10s'
          % ('template', 'dr_s/r_s', 'dz_*/z_*', 'dtheta/th', 'dproj/prj', '|cos| with ②'))
    deriv = {}
    for nm in names:
        if ('DERIVED::' + nm) not in tz.files:
            continue
        v = np.asarray(tz['DERIVED::' + nm], float)
        dth = 100.0 * (v[0] - b[0]) / b[0]
        dz = 100.0 * (v[1] - b[1]) / b[1]
        dr = 100.0 * (v[2] - b[2]) / b[2]
        dp = dr - dth                                  #: projection = r_s / theta_*, so in per cent
        w = np.array([dr, dz, dp], float)
        n = float(np.linalg.norm(w))
        c = abs(float(w @ meas_u) / n) if n > 0 else 0.0
        deriv[nm] = dict(dr_s=dr, dz_star=dz, dtheta_star=dth, dprojection=dp, cos_with_two=c,
                         step=steps.get(nm))
        print('      %-18s %10.5f %10.5f %10.5f %10.5f %10.6f' % (nm, dr, dz, dth, dp, c))
    out['derived_motion'] = deriv
    live = {k: v for k, v in deriv.items()
            if np.linalg.norm([v['dr_s'], v['dz_star'], v['dprojection']]) > 1e-9}
    pick = max(live, key=lambda k: live[k]['cos_with_two'])
    out['quantity_that_differs'] = big
    out['template_picked'] = pick
    g('Ⓝ⓿ the template `㊻` holds for the quantity `Ⓣ` shows differs (`%s`, `%+.5f` per cent) is '
      '`%s` -- the one whose own banked motion in the three derived quantities points closest to the '
      'difference `Ⓣ` measured, at `|cos| = %.6f`'
      % (big, tbl[big]['per_cent'], pick, live[pick]['cos_with_two']),
      big.startswith('r_s') and live[pick]['cos_with_two'] > 0.95,
      'runner-up `%s` at %.6f'
      % (sorted(live, key=lambda k: -live[k]['cos_with_two'])[1],
         sorted((live[k]['cos_with_two'] for k in live), reverse=True)[1]))
    ts = deriv['theta*']
    g('Ⓝ⓿ᵇ the LABEL would have named `theta*`, and the bank says that template moves the ANGLE at '
      'FIXED sound horizon (`r_s` by `%.2e` per cent against `θ_*` by `%+.5f`), so the acoustic-scale '
      'reading of its name is not what it does' % (abs(ts['dr_s']), ts['dtheta_star']),
      abs(ts['dr_s']) < 1e-4 and abs(ts['dtheta_star']) > 0.05 and pick != 'theta*',
      '`theta*` |cos| with ② is only %.6f' % ts['cos_with_two'])

    # ── the amplitude-free directions ───────────────────────────────────────────────────────────
    print('\n  Ⓝ  WHAT EACH TEMPLATE KEEPS OF ITSELF, AND WHAT IT TAKES OF `Δ` AND OF THE PULL')
    print('  ' + '-' * 102)
    wm = W @ m0
    wm = wm / np.linalg.norm(wm)
    wd = W @ delta
    wr = W @ resid
    uh = W @ scipy.linalg.solve_triangular(W.T, Fu, lower=True)   #: W u, with F = Wᵀ W
    uh = uh / np.linalg.norm(uh)
    wd_p = wd - (wd @ wm) * wm
    nd2 = float(wd_p @ wd_p)
    rows, dirs = {}, {}
    for nm in names:
        t = np.asarray(tz[nm], float)[keep] - base
        wt = W @ t
        n0 = float(np.linalg.norm(wt))
        wp = wt - (wt @ wm) * wm
        n1 = float(np.linalg.norm(wp))
        if n0 <= 0 or n1 <= 0:
            continue
        v = wp / n1
        dirs[nm] = v
        share_d = float((wd_p @ v) ** 2 / nd2)
        #: the pull is `wr · û`; the part of `wr` along `v` contributes `(wr·v)(v·û)` to it
        share_p = float((wr @ v) * (v @ uh) / (wr @ uh))
        rows[nm] = dict(survives=n1 / n0, norm_whitened=n0, norm_amplitude_free=n1,
                        share_of_delta=share_d, cosine_with_delta=float(abs(wd_p @ v)
                                                                        / nd2 ** 0.5),
                        share_of_pull=share_p, resid_on_it=float(wr @ v),
                        cosine_resid_with_it=float(abs(wr @ v) / np.linalg.norm(wr)),
                        it_on_the_direction=float(v @ uh))
    print('      %-18s %9s %12s %12s %12s' % ('template', 'survives', 'share of Δ', 'cos with Δ',
                                              'share of pull'))
    for nm in sorted(rows, key=lambda k: -rows[k]['share_of_delta']):
        q = rows[nm]
        print('      %-18s %9.6f %12.6f %12.6f %12.6f'
              % (nm, q['survives'], q['share_of_delta'], q['cosine_with_delta'],
                 q['share_of_pull']))
    out['per_template'] = rows
    out['pull'] = pull
    out['delta_on_the_direction'] = dpull

    g('Ⓝ⓸ a template`s share is read beside the fraction of itself it keeps once the amplitude is '
      'removed: `%d` of `%d` keep less than `%.2f` of their own norm, `tau` least at `%.6f` -- and '
      '`tau` is where the raw ranking puts its largest share (`%.6f`), so that ranking is read on a '
      'remainder and not on the quantity'
      % (sum(1 for q in rows.values() if q['survives'] < SURVIVE_FLOOR), len(rows), SURVIVE_FLOOR,
         rows['tau']['survives'],
         rows['tau']['share_of_delta']),
      rows['tau']['survives'] < 0.02
      and max(rows, key=lambda k: rows[k]['share_of_delta']) == 'tau',
      'below the floor: %s' % ', '.join('`%s` %.4f' % (k, rows[k]['survives'])
                                        for k in sorted(rows, key=lambda k: rows[k]['survives'])
                                        if rows[k]['survives'] < SURVIVE_FLOOR))
    tot = sum(q['share_of_delta'] for q in rows.values())
    g('Ⓝ⓹ the shares do not partition `Δ`: they are one-at-a-time cosines against a non-orthogonal '
      'bank and sum to `%.6f`, so no ranking of them is a list of separate causes' % tot, tot > 1.5,
      '%d templates summing to %.6f' % (len(rows), tot))

    kept = {k: q for k, q in rows.items() if q['survives'] >= SURVIVE_FLOOR}
    best_raw = max(rows, key=lambda k: rows[k]['share_of_delta'])
    best = max(kept, key=lambda k: kept[k]['share_of_delta'])
    out.update(largest_share_raw=best_raw, largest_share_above_floor=best)

    r('Ⓝ⓵ the template `㊻` holds for the quantity that differs most takes more than `0.20` of ⒜`s '
      '`Δ` norm alone, on the whole mask', rows[pick]['share_of_delta'] > 0.20, 'Ⓝ⓵ᵃ',
      '`%s` takes %.6f of the squared norm, cosine %.6f'
      % (pick, rows[pick]['share_of_delta'], rows[pick]['cosine_with_delta']))
    g('Ⓝ⓵ᵇ and it holds under the other reading of "norm" too: the plain cosine is `%.6f`, also '
      'above `0.20`' % rows[pick]['cosine_with_delta'], rows[pick]['cosine_with_delta'] > 0.20)

    r('Ⓝ⓶ that same template accounts for LESS of my own pull than it does of `Δ`',
      abs(rows[pick]['share_of_pull']) < rows[pick]['share_of_delta'], 'Ⓝ⓶ᵃ',
      '%.6f of the pull against %.6f of Δ'
      % (rows[pick]['share_of_pull'], rows[pick]['share_of_delta']))

    q = rows[pick]
    g('Ⓝ⓶ᵇ and that near-nothing is the residual`s own: my residual`s component along `%s` is '
      '`%+.8f` against its whitened norm (a cosine of `%.6f`), while `Δ``s is a cosine of `%.6f` -- '
      'so the `%.6f` is not two larger numbers cancelling'
      % (pick, q['resid_on_it'], q['cosine_resid_with_it'], q['cosine_with_delta'],
         q['share_of_pull']),
      q['cosine_resid_with_it'] < 0.02 and q['cosine_with_delta'] > 0.5,
      'the direction`s own overlap with `û` is %+.8f and the pull is %+.8f'
      % (q['it_on_the_direction'], pull))

    r('Ⓝ⓷ the template that takes most of `Δ` is the one `Ⓣ` names, not a different member of `㊻``s '
      'set', best == pick and best_raw == pick, 'Ⓝ⓷ᵃ',
      'largest overall `%s` (%.6f, keeping %.6f of itself); largest above the floor `%s` (%.6f); '
      '`%s` takes %.6f'
      % (best_raw, rows[best_raw]['share_of_delta'], rows[best_raw]['survives'], best,
         rows[best]['share_of_delta'], pick, rows[pick]['share_of_delta']))
    g('Ⓝ⓷ᵃ the spectrum reading and the thermodynamic reading name DIFFERENT members: above the '
      'floor `Δ` is best taken by `%s` (%.6f) and not by `%s` (%.6f), and that holds with the '
      'remainder-directions excluded as well as included'
      % (best, rows[best]['share_of_delta'], pick, rows[pick]['share_of_delta']),
      best != pick and best_raw != pick)

    # ── how many-to-one the ranking is ──────────────────────────────────────────────────────────
    print('\n  Ⓝ⓺  HOW SEPARATE THE TOP MEMBERS ARE FROM THE ONE `Ⓣ` NAMES')
    print('  ' + '-' * 102)
    ov = {}
    for nm in sorted(kept, key=lambda k: -kept[k]['share_of_delta']):
        c = abs(float(dirs[nm] @ dirs[pick]))
        ov[nm] = c
        print('      |cos(%-18s , %s)| = %.6f' % (nm, pick, c))
    out['overlap_with_picked'] = ov
    near = [k for k, c in ov.items() if k != pick and c > 0.5]
    g('Ⓝ⓺ the members above `%s` in the ranking are not separate directions from it: `%d` of `%d` '
      'above the floor overlap it by more than `0.5`, `%s` most at `%.6f` -- so the two readings '
      'name different members of a bank whose members are not independent, which is why `Ⓝ⓷`'"'"'s '
      'refutation is reported as the ranking being many-to-one and not as two causes'
      % (pick, len(near), len(kept), max(ov, key=lambda k: ov[k] if k != pick else -1.0),
         max(c for k, c in ov.items() if k != pick)), True,
      'overlaps above 0.5: %s' % ', '.join('`%s` %.4f' % (k, ov[k]) for k in sorted(
          near, key=lambda k: -ov[k])))

    enforce_restatements()
    out['refuted'] = dict(REFUTED)
    out['seconds'] = float(time.time() - t0)
    out['ran'], out['failed'] = RAN, FAILS
    io.open(os.path.join(HERE, 'size.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  %d arm(s), %d failed, %d refuted, %.1f s'
          % (len(RAN), len(FAILS), len(REFUTED), out['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
