# -*- coding: utf-8 -*-
"""r8002 (60) Ⓑ② Ⓑ③ Ⓑ④-swap — THE MASK INDEX-FOR-INDEX, THE KNOT IDENTITY, AND THE CARRY MEASURED.

Three things the Δ of item ① rests on, none of them argued:

  Ⓑ②  the kept-bin mask is the SAME MASK, not merely the same count.  `555 == 555` is satisfied by
      any two masks of that weight; this compares `np.flatnonzero(ok)` element by element, and the
      sum-node set the mask is formed over besides.
  Ⓑ③  the knot identity.  `Model3.base` and `Model3.g/h` are cubic splines; a spline is only equal
      to the data it was built from AT ITS KNOTS, and every quantity in `shape.py` is evaluated at
      `Sum = 0`, which is a knot.  So `base(0.0)` must return the `S000` row itself and `g[k](0.0)`,
      `h[k](0.0)` the `_SG[0]` rows -- checked against a re-derivation from the bank files, for all
      four of `H0, OM, WB, NS`.
  Ⓑ④  the carry.  48 of the leg's 96 files are the `cr` half, carried from the pre-change bank and
      NAMED as carried.  The claim that they cannot reach Δ is an argument from `Model3('lcdm')`
      loading `lcdm_*` alone, with the `cr` files entering only `available_sums()`, which tests that
      a path exists.  ** AN ARGUMENT IS NOT A MEASUREMENT. **  So the `cr` rows are PERMUTED among
      themselves -- every file still present, every one holding another node's spectrum -- and Δ is
      re-formed.  If the carry is genuinely unread, Δ returns BIT-IDENTICAL.  If it is read, the
      permutation is a large perturbation and Δ moves.  ** THE WHOLE cr HALF MOVES, not a sample
      of it: ** the eight sum nodes are rotated among themselves and the eight direction files among
      themselves, and the driver ASSERTS that no `cr` file was left in place.

⛔ The leg is `.gitignore:109` (`computations/beyond_the_wall/*/_legs/`), so NOTHING here is a
   receipt read: this driver re-assembles from the TRACKED banks through `_leg.py` exactly as item
   ① did, and the swapped copy is written to a scratch directory, never beside the leg.

    python3 _carry_and_knots.py          writes `carry_and_knots.json`
"""
import glob
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
R7842 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
LANDED = os.path.join(R7884, '_legs', 'pol_full')
LANDED_PP = os.path.join(R7884, '_legs', 'pp_full')
R7978 = glob.glob(os.path.join(BW, 'r7978_60_*'))[0]
SHAPE = os.path.join(R7978, 'shape.py')
SHAPE_JSON = os.path.join(R7978, 'shape.json')
LEG = os.path.join(HERE, '_legs', 'repaired')
GRID = os.path.join(HERE, 'live_ratio_grid.npz')
TOL = 1e-12


def sha(path):
    h = hashlib.sha256()
    with io.open(path, 'rb') as fh:
        for blk in iter(lambda: fh.read(1 << 16), b''):
            h.update(blk)
    return h.hexdigest()


def model_in(pol_dir, ppgrid, livegrid):
    """build Model3('lcdm') in a SUBPROCESS against one leg, and report what Ⓑ②/Ⓑ③ need"""
    code = r'''
import json, os, sys
import numpy as np
sys.path.insert(0, %r)
import model3 as M3
mod = M3.Model3('lcdm')
ok = np.asarray(mod.ok, bool)
idx = np.flatnonzero(ok)
out = dict(nb=int(mod.nb), bins=int(ok.sum()), idx_sha=__import__('hashlib').sha256(
    idx.tobytes()).hexdigest(), idx_first=idx[:6].tolist(), idx_last=idx[-6:].tolist(),
    sums=[float(s) for s in M3.available_sums()], sg=[float(s) for s in M3._SG],
    pol_dir=os.path.basename(M3.POL_DIR))

# Ⓑ③ -- the knots, re-derived from the bank rather than read off the spline
b0 = M3._load('lcdm', M3._SUM_TAGS[0.00])
row0 = M3._bin_through(M3.operators_at(0.0), *b0)[ok]
got0 = np.asarray(mod.base(0.0), float)
out['base_knot_relmax'] = float(np.max(np.abs(got0 - row0) / np.maximum(np.abs(row0), 1e-300)))

s0 = float(M3._SG[0])
ops = M3.operators_at(s0)
b = M3._bin_through(ops, *b0)[ok]
out['sg0'] = s0
out['g_knot_relmax'], out['h_knot_relmax'] = {}, {}
for k in M3.KEYS4:
    rp = M3._load('lcdm', k + 'p')
    rm = M3._load('lcdm', k + 'm')
    ops_p = M3.operators_at(s0, {k: +1.0}) if M3.LIVELENS else ops
    ops_m = M3.operators_at(s0, {k: -1.0}) if M3.LIVELENS else ops
    mp = M3._bin_through(ops_p, *rp)[ok]
    mm = M3._bin_through(ops_m, *rm)[ok]
    gk, hk = (mp - mm) / 2.0, mp - 2 * b + mm
    for nm, want, have in (('g', gk, np.asarray(mod.g[k](0.0), float)),
                           ('h', hk, np.asarray(mod.h[k](0.0), float))):
        out[nm + '_knot_relmax'][k] = float(np.max(
            np.abs(have - want) / np.maximum(np.abs(want), 1e-300)))
print('@@JSON@@' + json.dumps(out))
''' % (R7842,)
    env = dict(os.environ)
    for k in ('POL_DIR', 'PPGRID', 'LIVEGRID', 'SHAPE_POL_DIR', 'SHAPE_PPGRID'):
        env.pop(k, None)
    env.update(OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
    if pol_dir:
        env['POL_DIR'], env['PPGRID'] = pol_dir, ppgrid
    if livegrid:
        env['LIVEGRID'] = livegrid
    p = subprocess.run([sys.executable, '-c', code], cwd=R7842, env=env,
                       capture_output=True, text=True, timeout=7200)
    tag = [ln for ln in p.stdout.splitlines() if ln.startswith('@@JSON@@')]
    if not tag:
        raise SystemExit('model build failed [rc %s]\n%s\n%s'
                         % (p.returncode, p.stdout[-2000:], p.stderr[-3000:]))
    return json.loads(tag[0][len('@@JSON@@'):])


def run_shape(extra):
    env = dict(os.environ)
    for k in ('POL_DIR', 'PPGRID', 'LIVEGRID', 'SHAPE_POL_DIR', 'SHAPE_PPGRID'):
        env.pop(k, None)
    env.update(OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
    env.update(extra)
    p = subprocess.run([sys.executable, SHAPE], cwd=R7978, env=env,
                       capture_output=True, text=True, timeout=10800)
    s = {}
    if os.path.exists(SHAPE_JSON):
        s = json.load(io.open(SHAPE_JSON, encoding='utf-8'))
    return p.returncode, s, p.stderr[-1500:]


def swapped_leg(dest):
    """the leg, with the `cr` rows PERMUTED among themselves -- same files, other contents"""
    src = os.path.join(LEG, 'pol_full')
    pol = os.path.join(dest, 'pol_full')
    os.makedirs(pol)
    names = sorted(os.listdir(src))
    # ** THE WHOLE cr HALF, not a sample of it. **  Two derangements, each a rotation by one within
    # its own family so that every name still exists and every one holds ANOTHER cr node's spectrum:
    # the eight sum nodes among themselves, and the eight direction files among themselves.  Each
    # carries its `_tt` partner with it, so no file is left paired with a stranger by accident.
    cr_sums = sorted(n for n in names if n.startswith('cr_S') and not n.endswith('_tt.npz'))
    cr_dirs = sorted(n for n in names
                     if n.startswith('cr_') and n not in cr_sums and not n.endswith('_tt.npz'))
    rot = {}
    for fam in (cr_sums, cr_dirs):
        rot.update({fam[i]: fam[(i + 1) % len(fam)] for i in range(len(fam))})
    rot.update({k[:-4] + '_tt.npz': v[:-4] + '_tt.npz' for k, v in list(rot.items())})
    for n in names:
        shutil.copy2(os.path.join(src, rot.get(n, n)), os.path.join(pol, n))
    shutil.copytree(os.path.join(LEG, 'pp_full'), os.path.join(dest, 'pp_full'))
    moved = sum(1 for n in names if rot.get(n, n) != n)
    n_cr = sum(1 for n in names if n.startswith('cr_'))
    assert moved == n_cr, 'the permutation left %d of %d cr files in place' % (n_cr - moved, n_cr)
    return pol, os.path.join(dest, 'pp_full'), moved, n_cr


def main():
    rec = {'revision': 'r8002', 'item': 'Ⓑ② Ⓑ③ Ⓑ④-swap', 'tol': TOL}

    # ── Ⓑ② ────────────────────────────────────────────────────────────────────────────────────
    # the LANDED leg is the composite `shape.py` reads by default (its own line 74),
    # not `envelope_closed`'s rung bank -- the distinction the `setdefault` defect turned on
    landed = model_in(LANDED, LANDED_PP, None)
    rebank = model_in(os.path.join(LEG, 'pol_full'), os.path.join(LEG, 'pp_full'), GRID)
    rec['B2'] = {
        'landed': landed, 'rebanked': rebank,
        'mask_index_for_index': landed['idx_sha'] == rebank['idx_sha'],
        'count_equal': landed['bins'] == rebank['bins'],
        'sum_nodes_equal': landed['sums'] == rebank['sums'],
        'operator_grid_equal': landed['sg'] == rebank['sg'],
    }
    rec['B2']['pass'] = all(rec['B2'][k] for k in
                            ('mask_index_for_index', 'count_equal', 'sum_nodes_equal'))

    # ── Ⓑ③ ────────────────────────────────────────────────────────────────────────────────────
    worst = max([rebank['base_knot_relmax']]
                + list(rebank['g_knot_relmax'].values())
                + list(rebank['h_knot_relmax'].values()))
    rec['B3'] = {'base_knot_relmax': rebank['base_knot_relmax'],
                 'g_knot_relmax': rebank['g_knot_relmax'],
                 'h_knot_relmax': rebank['h_knot_relmax'],
                 'sg0': rebank['sg0'], 'worst': worst, 'pass': worst < TOL}

    # ── Ⓑ④ the swap ───────────────────────────────────────────────────────────────────────────
    before = sha(SHAPE_JSON)
    tmp = tempfile.mkdtemp(prefix='r8002_swap_',
                           dir=os.environ.get('SWAPDIR', tempfile.gettempdir()))
    try:
        pol, pp, moved, ncr = swapped_leg(tmp)
        rec['B4swap'] = {'cr_files_moved': moved, 'cr_files_total': ncr, 'dir': tmp}
        rc_s, sh_s, err_s = run_shape({'SHAPE_POL_DIR': pol, 'SHAPE_PPGRID': pp,
                                       'LIVEGRID': GRID})
        rec['B4swap'].update(rc=rc_s, stderr_tail=err_s, shape={
            k: sh_s.get(k) for k in ('projection_delta_a', 'projection_delta_b',
                                     'projection_residual', 'projection_optima', 'bins',
                                     'bank_bins_identical', 'pol_dir')})
    finally:
        subprocess.run(['git', 'checkout', '--', os.path.relpath(SHAPE_JSON, ROOT)],
                       cwd=ROOT, check=False, capture_output=True)
        rec['shape_json_restored'] = (sha(SHAPE_JSON) == before)
        shutil.rmtree(tmp, ignore_errors=True)

    dj = json.load(io.open(os.path.join(HERE, 'delta.json'), encoding='utf-8'))
    base = dj['rebanked']['shape']
    sw = rec['B4swap']['shape']
    same = {}
    for k in ('projection_delta_a', 'projection_delta_b', 'projection_residual',
              'projection_optima'):
        a, b = base.get(k), sw.get(k)
        same[k] = {'rebanked': a, 'swapped': b,
                   'bit_identical': (a == b) if not isinstance(a, list) else (a == b)}
    rec['B4swap']['against_rebanked'] = same
    rec['B4swap']['pass'] = (rec['shape_json_restored']
                             and all(v['bit_identical'] for v in same.values()))

    with io.open(os.path.join(HERE, 'carry_and_knots.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))

    print('\n  Ⓑ②  mask index-for-index %s   count %s/%s   nodes %s   grid %s'
          % (rec['B2']['mask_index_for_index'], landed['bins'], rebank['bins'],
             rec['B2']['sum_nodes_equal'], rec['B2']['operator_grid_equal']))
    print('      landed pol_dir %s   rebanked pol_dir %s'
          % (landed['pol_dir'], rebank['pol_dir']))
    print('  Ⓑ③  knots at Sum = %r   base %.3e   worst over g,h %.3e   (tol %g)'
          % (rec['B3']['sg0'], rec['B3']['base_knot_relmax'], worst, TOL))
    for k in sorted(rebank['g_knot_relmax']):
        print('        %-3s g %.3e   h %.3e'
              % (k, rebank['g_knot_relmax'][k], rebank['h_knot_relmax'][k]))
    print('  Ⓑ④  %d of %d cr files permuted, shape rc %s, shape.json restored %s'
          % (moved, ncr, rec['B4swap']['rc'], rec['shape_json_restored']))
    for k, v in sorted(same.items()):
        print('        %-20s %r  ->  %r   identical %s'
              % (k, v['rebanked'], v['swapped'], v['bit_identical']))
    bad = [n for n in ('B2', 'B3', 'B4swap') if not rec[n]['pass']]
    print('\n  %s' % ('ALL THREE PASS' if not bad else '⛔ FAILED: %s' % ', '.join(bad)))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
