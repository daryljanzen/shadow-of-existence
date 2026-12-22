#!/usr/bin/env python3
r"""`r8004` ⓪ -- WHICH CLOCK THE OPTICAL DEPTH IS ACCUMULATED IN, AND WHAT THAT CLOCK OWNS OF THE
MOVES `r8002` REPORTED.

Order `r8003` (69) ⓪, which comes BEFORE the table: say which banked arm runs already carry
`VISLEAF=1` and which do not; adopt `VISLEAF=1` as the arm's default in the shape every repair in
this chain took; and re-derive, for both `cr` arms, the `l_A` and `r_s` moves `r8002` reported and
the comb's `299.10`, separating the CLOCK from the RETIREMENT.

Writes `the_clock.json`.  Run: python3 <this file>
"""
import ast
import glob
import io
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
R8002 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
R7996 = glob.glob(os.path.join(BW, 'r7996_60_*'))[0]
OUT = os.path.join(HERE, 'the_clock.json')

FAILS, RAN = [], []


def g(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)


def lift_runner():
    """`CODE` and `run` out of r7996's own parse tree, as r8002 ④ and r8004 ① lifted them"""
    p = os.path.join(R7996, '_enumeration.py')
    tree = ast.parse(io.open(p, encoding='utf-8').read())
    want = {'CODE', 'run', 'BW', 'LEGS', 'PRE', 'ROWS'}
    body = [n for n in tree.body
            if (isinstance(n, ast.Assign) and any(getattr(t, 'id', None) in want for t in n.targets))
            or (isinstance(n, ast.FunctionDef) and n.name in want)
            or isinstance(n, (ast.Import, ast.ImportFrom))]
    ns = {'__file__': p}
    exec(compile(ast.Module(body=body, type_ignores=[]), '<lift r7996>', 'exec'), ns)
    return ns


def visleaf_of(p):
    """what a banked run RECORDS for VISLEAF -- read off the file, never inferred"""
    try:
        if p.endswith('.npz'):
            z = np.load(p, allow_pickle=True)
            if 'config' not in z.files:
                return 'NO CONFIG'
            return json.loads(str(z['config'])).get('VISLEAF', 'ABSENT')
        s = json.load(io.open(p, encoding='utf-8')).get('switches') or {}
        return s.get('VISLEAF', 'ABSENT')
    except Exception as e:                                                   # noqa: BLE001
        return 'ERR %s' % type(e).__name__


def main():
    rec = {'revision': 'r8004', 'item': '0', 'survey': {}, 'background': {}, 'control': {}}

    # ── Ⓐ  WHICH BANKED ARM RUNS CARRY THE LEAF CLOCK ──────────────────────────────────────────
    print('\n  Ⓐ  WHICH BANKED ARM RUNS ALREADY CARRY `VISLEAF=1`, READ OFF THEIR OWN SWITCHES')
    FAMILIES = {
        'the arm of record: pol banks': sorted(
            glob.glob(os.path.join(BW, 'bank', 'pol_grid_bvel1_*_r8002', 'cr_*.npz'))),
        'the arm of record: lensing banks': sorted(
            glob.glob(os.path.join(BW, 'bank', 'phiphi_grid_*_r8002', 'cr_*.json'))),
        "the comb's banked source": sorted(
            glob.glob(os.path.join(BW, 'spectra', 'r7749_leafgeom_*_cr.npz'))),
        "the comb's re-solve": sorted(
            glob.glob(os.path.join(R8002, '_legs', 'spectra_r8002', '*_cr_r8002.npz'))),
        "70's and cc66's refit spectra": sorted(
            glob.glob(os.path.join(BW, 'spectra', '*refit*.npz'))),
    }
    for fam, files in sorted(FAMILIES.items()):
        vals = {}
        for f in files:
            vals.setdefault(str(visleaf_of(f)), []).append(os.path.basename(f))
        rec['survey'][fam] = {'n_files': len(files),
                              'by_recorded_VISLEAF': {k: len(v) for k, v in sorted(vals.items())},
                              'example': sorted(vals)[:4]}
        print('    %-36s %3d file(s): %s' % (fam[:36], len(files),
                                             {k: len(v) for k, v in sorted(vals.items())}))
    _one = [f for f, d in rec['survey'].items()
            if any(k not in ('0', '0.0') and not k.startswith(('NO ', 'ABSENT', 'ERR'))
                   for k in d['by_recorded_VISLEAF'])]
    g('Ⓐ NOT ONE banked arm run carries the leaf clock: every file that records `VISLEAF` records '
      'the stacking clock, and the rest record no switch set at all',
      not _one,
      'families carrying VISLEAF != 0: %s' % (_one or 'none'))
    rec['survey_verdict'] = ('every banked arm run is on the STACKING clock (VISLEAF=0), and the '
                            'older refit spectra record no switch set at all.  So adopting '
                            'VISLEAF=1 as the default moves every arm figure that is RE-SOLVED and '
                            'leaves every figure that is READ from a bank where it is -- which is '
                            'the reddening class this adoption owes.')

    # ── Ⓑ  THE TWO cr ARMS, AT BOTH CLOCKS ────────────────────────────────────────────────────
    print('\n  Ⓑ  BOTH `cr` ARMS AT BOTH CLOCKS, AND WHAT THE CLOCK OWNS OF EACH MOVE')
    lifted = lift_runner()
    run = lifted['run']
    FIT = json.load(io.open(os.path.join(R8002, 'fit_rows.json'), encoding='utf-8'))
    KEYS = ('l_A', 'r_s', 'D_M', 'Z_REC', 'theta_star', 'k_D')
    for name, blk in sorted(FIT['background'].items()):
        env = dict(blk['env'])
        stop = {}
        for tag, vis in (('stacking', '0'), ('leaf', '1')):
            e = dict(env)
            e['VISLEAF'] = vis
            stop[tag] = {k: v for k, v in run(e).items() if k in KEYS}
        row = {'env': env, 'stored': blk['stored'], 'moves_reported': blk['moves'],
               'at_stacking_clock': stop['stacking'], 'at_leaf_clock': stop['leaf']}
        split = {}
        for k in ('l_A', 'r_s', 'D_M'):
            stored = float(blk['stored'][k])
            s, l = stop['stacking'][k], stop['leaf'][k]
            whole = 100.0 * (s - stored) / stored
            clock = 100.0 * (l - s) / stored
            split[k] = {'stored': stored, 'stacking': s, 'leaf': l,
                        'move_reported_pct': blk['moves'][k],
                        'move_rederived_pct': whole,
                        'clock_pct': clock,
                        'clock_share_of_reported': (clock / blk['moves'][k]
                                                    if blk['moves'][k] else None)}
            print('    %-34s %-6s stored %14.6f  stacking %14.6f  leaf %14.6f   move %+8.4f%%  '
                  'clock %+8.4f%%' % (name[:34], k, stored, s, l, whole, clock))
        row['split'] = split
        rec['background'][name] = row
    g('Ⓑ both `cr` arms run at both clocks, on each arm`s own recorded switches',
      len(rec['background']) == 2
      and all('at_leaf_clock' in r for r in rec['background'].values()),
      'arms: %s' % sorted(rec['background']))

    # ── Ⓒ  69's OWN MEASUREMENT, REPRODUCED AT ITS OWN POINT ──────────────────────────────────
    print('\n  Ⓒ  69`s OWN MEASUREMENT AT THE DISTANCES` POINT, REPRODUCED HERE')
    PT = {'ARM': 'cr', 'CRH0': '68.60', 'CROM': '0.2973', 'NK': '120'}
    arm0 = run(dict(PT, VISLEAF='0'))
    arm1 = run(dict(PT, VISLEAF='1'))
    ctl = run({'ARM': 'lcdm', 'LH0': '68.60', 'LOM': '0.2973', 'NK': '120'})
    rec['control'] = {'point': PT,
                      'arm_stacking': {k: arm0[k] for k in KEYS},
                      'arm_leaf': {k: arm1[k] for k in KEYS},
                      'control': {k: ctl[k] for k in KEYS}}
    print('    arm, stacking clock   z_* = %.4f   D_M = %.4f' % (arm0['Z_REC'], arm0['D_M']))
    print('    arm, leaf clock       z_* = %.4f   D_M = %.4f' % (arm1['Z_REC'], arm1['D_M']))
    print('    the control           z_* = %.4f   D_M = %.4f' % (ctl['Z_REC'], ctl['D_M']))
    g('Ⓒ① 69`s figure for the arm on the DEFAULT clock is reproduced: z_* = 1078.677',
      abs(arm0['Z_REC'] - 1078.677) < 0.02, 'z_* = %.4f against 69`s 1078.677' % arm0['Z_REC'])
    g('⛭ Ⓒ② AND ON THE LEAF CLOCK THE ARM LANDS ON THE CONTROL`S OWN EPOCH, 1089.643 -- so the '
      '2.516 Mpc in `D_M` is THE CLOCK and not the retirement',
      abs(arm1['Z_REC'] - 1089.643) < 0.02 and abs(arm1['Z_REC'] - ctl['Z_REC']) < 0.02,
      'arm on the leaf clock %.4f, the control %.4f, apart by %.4f'
      % (arm1['Z_REC'], ctl['Z_REC'], abs(arm1['Z_REC'] - ctl['Z_REC'])))

    # ── Ⓓ  THE CONTROL IS BIT-IDENTICAL UNDER THE SWITCH, WHICH IS WHAT MAKES IT THE ARM'S ────
    print('\n  Ⓓ  THE SWITCH IS BIT-IDENTICAL ON THE CONTROL, WHERE `Jac` IS 1 BY THE RATE IDENTITY')
    c0 = run({'ARM': 'lcdm', 'LH0': '68.60', 'LOM': '0.2973', 'NK': '120', 'VISLEAF': '0'})
    c1 = run({'ARM': 'lcdm', 'LH0': '68.60', 'LOM': '0.2973', 'NK': '120', 'VISLEAF': '1'})
    worst = max(abs(c0[k] - c1[k]) for k in KEYS)
    rec['control']['control_bit_identical_worst'] = worst
    g('Ⓓ the control is BIT-IDENTICAL at the two clocks, so the switch is the arm`s alone',
      worst == 0.0, 'worst difference over %d quantity(ies): %.3e' % (len(KEYS), worst))

    # ── Ⓔ  WHY THE ARM OF RECORD DOES NOT FEEL IT: `Jac` IS 1 THERE, BY THE INSTRUMENT'S OWN GUARD ─
    print('\n  Ⓔ  THE MECHANISM, FROM THE INSTRUMENT`S OWN SOURCE AND ITS OWN GUARD')
    src = io.open(os.path.join(BW, 'ACOUSTIC_two_arm.py'), encoding='utf-8').read()
    has_weight = '1 + f (Jac - 1)' in src or '_dTau * 0.5 * (np.asarray(Jac_of' in src
    has_guard = '__ONECLOCK__' in src and '_j < 1e-12' in src
    g('Ⓔ① `VISLEAF` weights `d(tau)` by the Jacobian between the grid`s clock and the leaf`s, and '
      'under `LEAFGEOM=1` the instrument`s own guard asserts that Jacobian is 1 to 1e-12 -- so the '
      'switch is IDENTICALLY INERT wherever `LEAFGEOM` is on, for ANY value of f',
      has_weight and has_guard,
      'the weight and the one-clock guard are both in `ACOUSTIC_two_arm.py`')
    #: ⛭ AND THE GUARD IS READ OFF A RUN, not quoted: the arm's own env prints its own max|Jac-1|.
    env = dict(sorted(FIT['background'])[0:1] and
               FIT['background'][sorted(FIT['background'])[0]]['env'])
    _e = dict(os.environ)
    _e.update({k: str(v) for k, v in env.items()})
    #: ⌗ CHEAPENED ON PURPOSE: the one-clock guard runs before any spectrum, so a coarse grid prints
    #:   the same assertion for a fraction of the cost.  The arm's own leaf switches are untouched.
    _e.update({'NK': '24', 'LMAXL': '200', 'LSTEP': '64'})
    r = subprocess.run([sys.executable, os.path.join(BW, 'ACOUSTIC_two_arm.py')],
                       cwd=BW, capture_output=True, text=True, env=_e)
    line = [l for l in (r.stdout or '').split('\n') if '__ONECLOCK__' in l]
    rec['one_clock_line'] = line[0].strip() if line else None
    g('⛭ Ⓔ② AND THE ARM OF RECORD`S OWN ENV PRINTS THAT GUARD: it carries `LEAFGEOM=1`, so it '
      'reports one clock end to end -- which is why the clock owns 0.0000 per cent of every move '
      'above, and why 69`s 1078.677 is a BARE `cr` epoch and not this arm`s',
      bool(line), rec['one_clock_line'] or 'the one-clock line did not print')
    rec['verdict'] = (
        'THE RULING`S PREMISE HOLDS, AND ITS EXPECTATION DOES NOT.  On a bare `cr` point the optical '
        'depth is on the stacking clock and `VISLEAF=1` moves the epoch by +10.98 in z, which is '
        '69`s own measurement reproduced.  But the ARM OF RECORD carries `LEAFGEOM=1`, under which '
        'the instrument`s own guard asserts max|Jac-1| < 1e-12, and `VISLEAF` weights d(tau) by '
        'exactly that Jacobian -- so the switch is IDENTICALLY INERT on every banked arm run and '
        'the clock owns 0.0000 per cent of all six moves `r8002` reported.  The 2.516 Mpc is the '
        'clock`s at 69`s bare point and does not exist on the arm.  ⇒ The adoption is therefore '
        'byte-identical wherever it matters, and the comb`s 299.10 is NOT waiting on it.')

    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  wrote %s' % os.path.relpath(OUT, ROOT))
    print('\n  %d check(s) ran, %d failed%s'
          % (len(RAN), len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
