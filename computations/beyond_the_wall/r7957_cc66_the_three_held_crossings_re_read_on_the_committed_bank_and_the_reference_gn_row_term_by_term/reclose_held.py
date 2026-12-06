# -*- coding: utf-8 -*-
"""r7957+cc66 (40) (1) -- THE THREE HELD CROSSINGS RE-CLOSED ON THE COMMITTED COMPOSITE BANK.

Order `r7959` (69), item (40) (1).  Registered in `PREDICTION_r7959.md` at `814791296`, pushed
before this file existed.  Bands registered earlier still, at `897176604`, and NOT widened:
both_held 106.99-110.99, ns_held 112.16-116.16, wb_held 118.82-122.82 meV.

⛭ **AN INDEPENDENT RE-CLOSURE, NOT A RE-READ.**  Through `60`'s own `closed_envelope`, `60`'s own
`Held` proxy and `60`'s own re-derived fixed point -- so the MACHINERY is shared and only the
driving is mine -- but the crossing is read off the returned (sums, totals) by MY OWN reader, and
the coarse-then-refined procedure is re-run rather than inherited.

⛭ **IDEMPOTENT BY COLUMN.**  Six closures at five to ten minutes each; the record is written after
every one and finished columns are skipped on a restart, so a reclaimed container resumes.

    NODE=cc66 python3 reclose_held.py
"""
import glob
import io
import json
import os
import sys
import time

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS',
           'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'                                   #: BEFORE numpy

import numpy as np                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
R84 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R70 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R64 = glob.glob(os.path.join(BW, 'r7864_60_*'))[0]
R40 = glob.glob(os.path.join(BW, 'r7940_60_*'))[0]
R56 = glob.glob(os.path.join(BW, 'r7956_60_*'))[0]
OUT = os.path.join(HERE, 'reclose_held.json')

CROSS = 2.71
NEXTRA = 4
I_WB, I_NS = 2, 3
#: the bands REGISTERED at 897176604, restated and not widened
BANDS = {'both_held': (106.99, 110.99), 'ns_held': (112.16, 116.16),
         'wb_held': (118.82, 122.82)}
#: 60's r7956 figures, loaded from its own record below and checked against these
SIXTY = {'both_held': 108.98909492545526, 'ns_held': 114.16301733704205,
         'wb_held': 120.82261977156675}

os.environ['RUNG'] = 'nufd_only'
sys.path.insert(0, R70)
sys.path.insert(0, R40)
import envelope_closed as EC                                                 # noqa: E402

#: the COMMITTED COMPOSITE -- the leg path, which r7958 (1) put under version control at the very
#: path the modules already read.  Set AFTER importing EC, exactly as 60's held.py does.
POL_C = os.path.join(R84, '_legs', 'pol_full')
PP_C = os.path.join(R84, '_legs', 'pp_full')
os.environ['POL_DIR'] = POL_C
os.environ['PPGRID'] = PP_C


def crossing(sums, totals):
    """MY reader: the Delta chi^2 = 2.71 upcrossing, linear in Sigma, times 1000 for meV"""
    s = [float(v) for v in sums]
    t = [float(v) for v in totals]
    i0 = int(np.argmin(t))
    d = [v - t[i0] for v in t]
    for k in range(i0 + 1, len(s)):
        if d[k] >= CROSS:
            return float(s[k - 1] + (CROSS - d[k - 1]) * (s[k] - s[k - 1])
                         / (d[k] - d[k - 1])) * 1000.0
    return None


def bracket(sums, crossing_ev):
    ss = sorted(float(v) for v in sums)
    for a, b in zip(ss, ss[1:]):
        if a <= crossing_ev <= b:
            return a, b
    return None, None


def load():
    if os.path.isfile(OUT):
        return json.load(io.open(OUT, encoding='utf-8'))
    return dict(revision='r7957', node='cc66', item=40, bands={k: list(v)
                                                               for k, v in BANDS.items()},
                pol_dir=os.path.relpath(POL_C, ROOT), pp_grid=os.path.relpath(PP_C, ROOT),
                coarse={}, refined={})


def save(rec):
    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104, flush=True)

    import model3 as M3                                                      # noqa: E402
    import distances as DI                                                   # noqa: E402
    import model6 as M6                                                      # noqa: E402
    from channel_test import Held                                            # noqa: E402

    print('  CMB grid     : %s' % os.path.relpath(M3.POL_DIR, ROOT))
    print('  lensing grid : %s' % os.path.relpath(M6.GRID, ROOT))
    assert os.path.abspath(M3.POL_DIR) == os.path.abspath(POL_C), M3.POL_DIR
    assert os.path.abspath(M6.GRID) == os.path.abspath(PP_C), M6.GRID

    fp = json.load(io.open(os.path.join(R56, 'fixedpoint.json'), encoding='utf-8'))
    x_fix = [float(v) for v in fp['x_fixed_of_record']]
    held_rec = json.load(io.open(os.path.join(R56, 'held.json'), encoding='utf-8'))
    sixty = {k: float(held_rec['refined'][k]['crossing_meV']) for k in BANDS}
    worst_sixty = max(abs(sixty[k] - SIXTY[k]) for k in BANDS)
    print('  60`s refined columns, loaded from its own held.json: %s'
          % '  '.join('%s %.6f' % (k, sixty[k]) for k in sorted(sixty)))
    print('  against the three I registered against: worst difference %.3e meV' % worst_sixty)
    assert worst_sixty < 1e-09, 'r7956 has moved: %r' % sixty
    print('  holding n_s = %.12f, omega_b = %.12f (60`s re-derived fixed point)'
          % (x_fix[I_NS], x_fix[I_WB]), flush=True)

    rec = load()
    rec['x_held_at'] = x_fix
    rec['sixty_refined'] = sixty
    rec['sixty_fixed_node'] = fp['fixed_node']

    r_bank = EC.L7864.Ruler(os.path.join(R64, 'rd_grid_nufd.npz'), 'r_drag',
                            "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                            'instrument')
    LANDED = list(EC.SUMS)
    rec['landed_sums'] = [float(v) for v in LANDED]

    def _mod():
        m = M6.Model6('lcdm')
        raw = m.amp_cmb
        m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
        EC.L7864.attach(m, r_bank, M3, DI)
        return m

    HOLDS = (('both_held', {I_NS: x_fix[I_NS], I_WB: x_fix[I_WB]}, 'BOTH HELD'),
             ('ns_held', {I_NS: x_fix[I_NS]}, '`n_s` HELD'),
             ('wb_held', {I_WB: x_fix[I_WB]}, '`omega_b` HELD'))

    print('\n  COARSE, ON THE LANDED GRID')
    print('  ' + '-' * 102, flush=True)
    for key, hold, lab in HOLDS:
        if key in rec['coarse']:
            print('    skip %-10s (done: %.4f meV)' % (key, rec['coarse'][key]['mine_meV']))
            continue
        p = Held(_mod(), hold)
        t1 = time.time()
        r = EC.closed_envelope(p, 'cc66 COARSE -- %s' % lab)
        r = {k: v for k, v in r.items() if k != 'x_at_node'}
        r['seconds'] = round(time.time() - t1, 1)
        r['mine_meV'] = crossing(r['sums'], r['totals'])
        rec['coarse'][key] = r
        save(rec)
        print('    %-10s coarse: mine %s meV   EC %s meV   [%.1f s]'
              % (key, ('%.4f' % r['mine_meV']) if r['mine_meV'] else 'not reached',
                 ('%.4f' % r['crossing_meV']) if r.get('crossing_meV') else 'not reached',
                 r['seconds']), flush=True)

    print('\n  REFINED, INSIDE EACH COLUMN`S OWN BRACKETING INTERVAL')
    print('  ' + '-' * 102, flush=True)
    for key, hold, lab in HOLDS:
        if key in rec['refined']:
            print('    skip %-10s (done: %.4f meV)' % (key, rec['refined'][key]['mine_meV']))
            continue
        c = rec['coarse'].get(key, {}).get('mine_meV')
        if c is None:
            print('    %-10s coarse never reached 2.71 -- not refined, and reported as such' % key)
            continue
        lo, hi = bracket(LANDED, c / 1000.0)
        if lo is None:
            print('    %-10s coarse %.4f meV brackets no landed pair -- reported' % (key, c))
            continue
        extra = [lo + (hi - lo) * (i + 1.0) / (NEXTRA + 1.0) for i in range(NEXTRA)]
        EC.SUMS = sorted(set(LANDED) | set(round(v, 6) for v in extra))
        print('    refining %-10s coarse %.4f meV in [%.3f, %.3f] eV; adding %s'
              % (key, c, lo, hi, ', '.join('%.4f' % v for v in extra)), flush=True)
        p = Held(_mod(), hold)
        t1 = time.time()
        r = EC.closed_envelope(p, 'cc66 REFINED -- %s' % lab)
        r = {k: v for k, v in r.items() if k != 'x_at_node'}
        r['seconds'] = round(time.time() - t1, 1)
        r['extra_nodes'] = [float(v) for v in extra]
        r['bracket'] = [float(lo), float(hi)]
        r['mine_meV'] = crossing(r['sums'], r['totals'])
        if r['mine_meV'] is not None:
            r['vs_sixty_meV'] = r['mine_meV'] - sixty[key]
            r['in_band'] = bool(BANDS[key][0] <= r['mine_meV'] <= BANDS[key][1])
        rec['refined'][key] = r
        EC.SUMS = list(LANDED)
        save(rec)
        print('    %-10s refined: mine %s meV   60 %.4f   difference %s   in band %s   [%.1f s]'
              % (key, ('%.4f' % r['mine_meV']) if r['mine_meV'] else 'not reached',
                 sixty[key],
                 ('%+.4f' % r['vs_sixty_meV']) if r.get('vs_sixty_meV') is not None else '--',
                 r.get('in_band'), r['seconds']), flush=True)

    rec['seconds'] = round(time.time() - t0, 1)
    save(rec)
    print('\n' + '=' * 104)
    print('  %-10s %12s %12s %12s %10s %s' % ('column', 'mine', '60`s', 'difference', 'in band',
                                              'registered band'))
    for key in ('both_held', 'ns_held', 'wb_held'):
        r = rec['refined'].get(key)
        if not r or r.get('mine_meV') is None:
            print('  %-10s not reached' % key)
            continue
        print('  %-10s %12.4f %12.4f %+12.4f %10s [%.2f, %.2f]'
              % (key, r['mine_meV'], sixty[key], r['vs_sixty_meV'], r['in_band'],
                 BANDS[key][0], BANDS[key][1]))
    print('  [%.1f s]  record -> %s' % (time.time() - t0, os.path.relpath(OUT, ROOT)), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
