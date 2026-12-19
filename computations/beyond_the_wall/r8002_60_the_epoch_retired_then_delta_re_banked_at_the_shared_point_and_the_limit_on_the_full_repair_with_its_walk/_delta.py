# -*- coding: utf-8 -*-
"""r8002 (60) Ⓑ④ — Δ RE-FORMED, on the landed leg as a control and on this revision's leg.

** IT DOES NOT WRITE A SECOND SHAPE.PY. **  `r7978`'s own `shape.py` is run as a subprocess, twice,
with nothing changed but `POL_DIR`, `PPGRID` and `LIVEGRID`.  A second copy of that file with two
paths changed is exactly the drift `r7866`'s generator header warns about.

⛔ ** AND IT PUTS `r7978`'s OWN `shape.json` BACK. **  That file is a landed record and `shape.py`
rewrites it in place; this driver hashes it first, restores it from git afterwards, and ASSERTS the
hash came back -- the shape `r8000` used for the pre-change solver it materialised out of git.

    python3 _delta.py          writes `delta.json`, prints the comparison
"""
import glob
import hashlib
import io
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
R7978 = glob.glob(os.path.join(BW, 'r7978_60_*'))[0]
SHAPE = os.path.join(R7978, 'shape.py')
SHAPE_JSON = os.path.join(R7978, 'shape.json')
LEG = os.path.join(HERE, '_legs', 'repaired')
GRID = os.path.join(HERE, 'live_ratio_grid.npz')


def sha(path):
    h = hashlib.sha256()
    with io.open(path, 'rb') as fh:
        for blk in iter(lambda: fh.read(1 << 16), b''):
            h.update(blk)
    return h.hexdigest()


def run(label, extra):
    env = dict(os.environ)
    for k in ('POL_DIR', 'PPGRID', 'LIVEGRID', 'SHAPE_POL_DIR', 'SHAPE_PPGRID'):
        env.pop(k, None)
    env.update(OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1',
               NUMEXPR_NUM_THREADS='1')
    env.update(extra)
    p = subprocess.run([sys.executable, SHAPE], cwd=R7978, env=env,
                       capture_output=True, text=True, timeout=10800)
    out = dict(label=label, rc=p.returncode, stdout_tail=p.stdout[-4000:],
               stderr_tail=p.stderr[-2000:])
    if os.path.exists(SHAPE_JSON):
        out['shape'] = json.load(io.open(SHAPE_JSON, encoding='utf-8'))
    return out


def main():
    before = sha(SHAPE_JSON)
    rec = {'revision': 'r8002', 'item': '① Δ re-formed', 'shape_json_sha_before': before}
    try:
        rec['control'] = run('landed leg, landed operators', {})
        rec['rebanked'] = run('r8002 leg, r8002 operators',
                              {'SHAPE_POL_DIR': os.path.join(LEG, 'pol_full'),
                               'SHAPE_PPGRID': os.path.join(LEG, 'pp_full'),
                               'LIVEGRID': GRID})
    finally:
        subprocess.run(['git', 'checkout', '--', os.path.relpath(SHAPE_JSON, ROOT)],
                       cwd=ROOT, check=False, capture_output=True)
        rec['shape_json_sha_after'] = sha(SHAPE_JSON)
        rec['shape_json_restored'] = (rec['shape_json_sha_after'] == before)
        with io.open(os.path.join(HERE, 'delta.json'), 'w', encoding='utf-8') as fh:
            fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
    if not rec['shape_json_restored']:
        print('  ⛔ r7978`s shape.json was NOT restored -- stopping rather than leaving it edited')
        return 1

    for k in ('control', 'rebanked'):
        r = rec.get(k, {})
        s = r.get('shape') or {}
        print('\n  %s  [rc %s]  pol_dir %s' % (k.upper(), r.get('rc'), s.get('pol_dir')))
        for f in ('projection_delta_a', 'projection_delta_b', 'projection_residual',
                  'projection_optima', 'delta_a_matches_r7976', 'bins', 'bank_bins_identical'):
            if f in s:
                print('    %-26s %r' % (f, s[f]))
        if r.get('rc') != 0:
            print('    stderr: %s' % r.get('stderr_tail', '')[-500:])
    return 0


if __name__ == '__main__':
    sys.exit(main())
