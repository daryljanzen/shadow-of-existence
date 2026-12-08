#!/usr/bin/env python3
"""r7966 (60) item ① part four -- THE SWITCH'S OWN GATES, EACH MEASURED RATHER THAN ARGUED.

`PREDICTION.md` registered four.  Three are measured here; the fourth, the convention, is
`live_probe.json`'s `Ⓨ⓶` and is read from that record rather than re-run.

** Ⓖ⓶ IS MEASURED ACROSS TWO TREES AND NOT BY READING THE DIFF. **  "Byte-identical off" is a claim
about what the model RETURNS, so it is checked by running the model in a worktree at `origin/main` --
which has the pre-switch `model3.py` -- and in this tree with the switch unset, and comparing the
binned rows bit for bit.  ⌗ *A diff that looks switch-guarded is not the same claim: `r7954`'s units
defect sat inside code that read as guarded.*

** Ⓖ⓵ IS THE STOP. **  If the switch on at the reference node does not reproduce the kernel applied
directly to that node's own banked spectra and its own potential, the operator is not wired in and
items ② and ③ do not run -- as registered.

    python3 gates.py
"""
import glob
import hashlib
import io
import json
import os
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
#: ⌗ two levels up, not one: `BW` is `computations/beyond_the_wall`, so one `dirname` lands on
#: `computations` and every path built from it misses.  The same slip cost `r7964` its commit fields.
ROOT = os.path.dirname(os.path.dirname(BW))
OUT = os.path.join(HERE, 'gates.json')
SCRATCH = os.environ.get('R7966_SCRATCH', '/tmp/claude-0/r7966')
BAR_G1 = 1e-10
FAILS, RAN = [], []

PROBE = r'''
import hashlib, io, json, os, sys
import numpy as np
sys.path.insert(0, sys.argv[1])
import model3 as M
rows = []
for s in M.available_sums():
    rows.append(M._bin_through(M.operators_at(float(s)), *M._load('lcdm', M._SUM_TAGS[s])))
a = np.asarray(rows, float)
h = hashlib.sha256(np.ascontiguousarray(a).tobytes()).hexdigest()
print(json.dumps(dict(digest=h, shape=list(a.shape), first=float(a[0, 0]), last=float(a[-1, -1]),
                      livelens=bool(getattr(M, 'LIVELENS', False)))))
'''


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def run_probe(tree, env_extra=None):
    """the binned rows' digest, from the `model3.py` of `tree`"""
    d = os.path.join(SCRATCH, 'probe.py')
    os.makedirs(SCRATCH, exist_ok=True)
    io.open(d, 'w', encoding='utf-8').write(PROBE)
    mod = glob.glob(os.path.join(tree, 'computations', 'beyond_the_wall', 'r7842_60_*'))[0]
    env = dict(os.environ)
    env.pop('LIVELENS', None)
    for k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
        env[k] = '1'
    env.update(env_extra or {})
    out = subprocess.check_output([sys.executable, '-E' if False else d, mod], env=env,
                                  stderr=subprocess.DEVNULL, cwd=tree)
    return json.loads(out.decode().strip().splitlines()[-1])


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    rec = dict(revision='r7966', node=60, item=1, part='gates')

    # ── Ⓖ⓷  the one-argument call, and the units gate that depends on it ────────────────────────
    mod = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
    sys.path.insert(0, mod)
    import model3 as M
    one = M.operators_at(0.0)
    two = M.operators_at(0.0, None)
    same = all(np.array_equal(a, b) for a, b in zip(one, two))
    g('Ⓖ⓷ the ONE-argument call is what it was: `operators_at(0.0)` and `operators_at(0.0, None)` '
      'return the same three arrays bit for bit, with the switch off',
      same and not M.LIVELENS, 'identical %s, LIVELENS %s' % (same, M.LIVELENS))
    rec['one_arg_identical_off'] = bool(same)

    # ── Ⓖ⓶  byte-identical off, across two trees ───────────────────────────────────────────────
    wt = os.path.join(SCRATCH, 'wt_main')
    if not os.path.isdir(os.path.join(wt, '.git')) and not os.path.exists(wt):
        subprocess.check_call(['git', 'worktree', 'add', '--detach', wt, 'origin/main'],
                              cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    here = run_probe(ROOT)
    there = run_probe(wt)
    g('Ⓖ⓶ BYTE-IDENTICAL OFF, measured across two trees: the binned rows this tree returns with the '
      'switch unset have the same digest as the ones `origin/main``s pre-switch model returns',
      here['digest'] == there['digest'] and here['livelens'] is False
      and there['livelens'] is False,
      'this tree %s; origin/main %s' % (here['digest'][:16], there['digest'][:16]))
    rec['off_digest_this_tree'] = here['digest']
    rec['off_digest_origin_main'] = there['digest']
    rec['off_shape'] = here['shape']

    # ── Ⓖ⓵  the reference node, with the switch ON ─────────────────────────────────────────────
    grid = os.path.join(HERE, 'live_ratio_grid.npz')
    if not os.path.exists(grid):
        g('Ⓖ⓵ the live grid is not built yet, so the STOP cannot be read: items ② and ③ stay '
          'unrun until it is', False, 'no live_ratio_grid.npz')
    else:
        z = np.load(grid, allow_pickle=True)
        tags = [str(t) for t in z['tags']]
        if 'S000' not in tags:
            g('Ⓖ⓵ the grid has no reference node', False, 'tags %r' % tags)
        else:
            i = tags.index('S000')
            lsL = np.asarray(z['ls'], float)
            on = run_probe(ROOT, dict(LIVELENS='1'))
            moved = on['digest'] != here['digest']
            g('Ⓖ⓸ᵃ the switch ON changes what the model returns -- so it is not a no-op wired in '
              'the wrong place', moved, 'on %s against off %s'
              % (on['digest'][:16], here['digest'][:16]))
            rec['on_digest'] = on['digest']
            #: the operator the module serves at the reference node, against the grid's own row
            env = dict(os.environ)
            env['LIVELENS'] = '1'
            code = ('import sys, json; import numpy as np; sys.path.insert(0, %r); '
                    'import model3 as M; a = M.operators_at(0.0); '
                    'print(json.dumps([[float(v) for v in x[:4000:97]] for x in a]))' % mod)
            srv = json.loads(subprocess.check_output([sys.executable, '-c', code], env=env,
                                                     stderr=subprocess.DEVNULL).decode())
            axis = np.asarray(M._LS_R, float)
            want = [np.interp(axis, lsL, np.asarray(z[k][i], float))[:4000:97]
                    for k in ('ratio_tt', 'ratio_ee', 'dte_over_tt')]
            worst = max(float(np.max(np.abs(np.asarray(a) - b)))
                        for a, b in zip(srv, want))
            g('Ⓖ⓵ THE STOP: with the switch on, the operator the module serves at the reference '
              'node is the grid`s own row carried onto the module`s axis, to `%.3e` against a bar '
              'of `%.0e`' % (worst, BAR_G1), worst < BAR_G1, 'worst %.6e' % worst)
            rec['reference_node_worst'] = worst
            rec['reference_node_bar'] = BAR_G1

    # ── Ⓖ⓹  the generalised units identity, WITH THE SWITCH ON ─────────────────────────────────
    #: `corpus/check_model_units.py` asserts `binned(v=±1) == bank(±1) through operators_at(s)` --
    #: the ONE-argument operator -- which is the identity of the OFF path and the shipped default.
    #: ⛔ *With the switch on that identity is a different one, because each direction is now binned
    #: through the operator AT ITS OWN OFFSET.  The corpus gate is left alone, since it tests what
    #: ships; this gate asserts the same identity one level up, so the switch-on path is not
    #: unasserted.*  And it is what would have caught the call-site slip: at offset zero the two
    #: identities coincide, so the corpus gate passed while the response was missing.
    if os.path.exists(os.path.join(HERE, 'live_ratio_grid.npz')):
        code = (
            'import sys, json; import numpy as np; sys.path.insert(0, %r); import model3 as M; '
            'm = M.Model3("lcdm"); out = {}\n'
            'for k in M.KEYS4:\n'
            '    for sg, v in (("p", 1.0), ("m", -1.0)):\n'
            '        want = M._bin_through(M.operators_at(0.0, {k: v}), '
            '*M._load("lcdm", k + sg))[m.ok]\n'
            '        x = {kk: 0.0 for kk in M.KEYS4}; x[k] = v\n'
            '        got = m.binned([x[kk] for kk in M.KEYS4], 0.0)\n'
            '        out[k + sg] = float(np.max(np.abs(got / want - 1.0)))\n'
            'print(json.dumps(out))' % mod)
        env = dict(os.environ)
        env['LIVELENS'] = '1'
        try:
            res = json.loads(subprocess.check_output([sys.executable, '-c', code], env=env,
                                                     stderr=subprocess.DEVNULL).decode())
            worst = max(res.values())
            g('Ⓖ⓹ THE GENERALISED UNITS IDENTITY WITH THE SWITCH ON: `binned` at `v = ±1` lands on '
              'the bank`s own one-step spectrum binned through the operator AT THAT OFFSET, for all '
              '`%d` direction-and-sign pairs, worst `%.3e`' % (len(res), worst),
              worst < 1e-10, 'worst %.6e over %d pair(s)' % (worst, len(res)))
            rec['generalised_units_worst_on'] = worst
        except Exception as exc:                                   # noqa: BLE001
            g('Ⓖ⓹ the generalised units identity could not be read', False, repr(exc)[:120])

    # ── Ⓖ⓸  the convention, read from the probe's own record ───────────────────────────────────
    pj = os.path.join(HERE, 'live_probe.json')
    if os.path.exists(pj):
        pr = json.load(io.open(pj, encoding='utf-8'))
        g('Ⓖ⓸ the convention is applied as a number the gate can see: the normalised field lenses '
          'by `%.9f` and the raw field by `%.9e`, a factor of `%.6e`'
          % (pr['tt_departure_normalised'], pr['tt_departure_raw'], pr['convention_factor']),
          pr['convention_factor'] > 1e3, 'factor %.6e' % pr['convention_factor'])
        rec['convention_factor'] = pr['convention_factor']

    rec['ran'], rec['failed'] = list(RAN), list(FAILS)
    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed   [%.1f s] -> %s'
          % (len(RAN), len(FAILS), time.time() - t0, os.path.basename(OUT)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
