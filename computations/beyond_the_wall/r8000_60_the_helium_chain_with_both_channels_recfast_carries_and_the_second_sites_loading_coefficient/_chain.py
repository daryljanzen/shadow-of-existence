# -*- coding: utf-8 -*-
"""r8000+60 ① — the ninth recombination part and the second site, measured.

Order `r7999` (69) ①, rulings 1 and 2 as ONE change.  Registered in `PREDICTION.md`, committed and
pushed ALONE before this file existed.

EVERY configuration is a CHILD PROCESS, because the recombination switches are read at import and no
in-process flip can be trusted.  The epoch and the damping scale are read through `r7996`'s own
`_module_epoch.py`, which executes `r7990`'s criterion prefix, so this file makes no second
implementation of either.

    NODE=60 python3 _chain.py
"""
import glob
import io
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
SB = os.path.join(ROOT, 'storyboard_receipts')
PROBE = os.path.join(HERE, '_probe.py')
EPOCH = glob.glob(os.path.join(BW, 'r7996_60_*', '_module_epoch.py'))[0]
CC66 = glob.glob(os.path.join(BW, 'r7987_cc66_*'))[0]
OUT = os.path.join(HERE, 'chain.json')
#: the registration commit: the solver as it stood before a line of this change was written
PRE_REV = os.environ.get('PRE_REV', '80fefa3ac')
PRE_SOLVER = os.path.join(SB, '_tmp_pre_r8000_RD_diffusion_direct.py')

SWITCHES = ('RECLEV', 'RECALPHA', 'RECGAUSS', 'RECSTART', 'RECNE', 'RECTM', 'RECMH',
            'HEMASS', 'HEEVOLVE', 'RBSOLV')
PT = json.load(io.open(os.path.join(CC66, 'history.json'), encoding='utf-8'))['point']
POINT = dict(LH0=repr(float(PT['H0'])), LOM=repr(float(PT['Om'])), WBH2=repr(float(PT['ombh2'])),
             NS=repr(float(PT['ns'])), MNU=repr(float(PT['Sigma'])))


def _env(**extra):
    env = dict(os.environ)
    env.update(OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1')
    for k in ('YHE', 'DNEFF', 'ORFAC', 'ZREC', 'BTWDIR', 'PROBE', 'PRE_SOLVER') + SWITCHES:
        env.pop(k, None)
    env.update({k: v for k, v in extra.items() if v is not None})
    return env


def run(path, cwd, **extra):
    t = time.time()
    p = subprocess.run([sys.executable, path], cwd=cwd, env=_env(**extra),
                       capture_output=True, text=True, timeout=10800)
    if p.returncode != 0:
        raise RuntimeError('%s %s: %s' % (os.path.basename(path), extra, p.stderr[-3000:]))
    lines = [ln for ln in p.stdout.splitlines() if ln.startswith('@@')]
    if not lines:
        raise RuntimeError('%s %s printed no result' % (os.path.basename(path), extra))
    d = json.loads(lines[-1][2:])
    d['seconds'] = round(time.time() - t, 1)
    return d


def main():
    t0 = time.time()
    print(__doc__)
    rec = dict(revision='r8000', node='60', item='① rulings 1 and 2 as one change',
               order='r7999 (69)', pre_revision=PRE_REV,
               bank=os.path.relpath(glob.glob(os.path.join(BW, 'r7997_cc66_*',
                                                           'helium_for_sixty.npz'))[0], ROOT))

    # ── Ⓒ the coefficient, on both sides ──────────────────────────────────────────────────────
    print('  Ⓒ the coefficient, on both sides and at both sites ...', flush=True)
    rec['coeff_on'] = run(PROBE, HERE, PROBE='coeff', RBSOLV='1')
    rec['coeff_off'] = run(PROBE, HERE, PROBE='coeff', RBSOLV='0')

    # ── Ⓑ the off end, against the solver as the registration left it ─────────────────────────
    print('  Ⓑ the off end, against the solver at %s ...' % PRE_REV, flush=True)
    blob = subprocess.run(['git', 'show', '%s:storyboard_receipts/RD_diffusion_direct.py' % PRE_REV],
                          cwd=ROOT, capture_output=True, text=True)
    if blob.returncode != 0:
        raise RuntimeError('cannot materialise the pre-r8000 solver: %s' % blob.stderr[-500:])
    io.open(PRE_SOLVER, 'w', encoding='utf-8').write(blob.stdout)
    try:
        rec['off_end'] = run(PROBE, HERE, PROBE='offend', PRE_SOLVER=PRE_SOLVER,
                             HEEVOLVE='0', RBSOLV='0')
        dims = {}
        for he in ('0', '1'):
            for tm in ('0', '1'):
                d = run(PROBE, HERE, PROBE='offend', PRE_SOLVER=PRE_SOLVER,
                        HEEVOLVE=he, RECTM=tm, RBSOLV='0')
                dims['HEEVOLVE=%s RECTM=%s' % (he, tm)] = d['dimension']['as_configured']
                if he == '0':
                    dims.setdefault('off_end_identical', {})['RECTM=%s' % tm] = d['off_end']
        rec['dimension'] = dims
    finally:
        if os.path.exists(PRE_SOLVER):
            os.remove(PRE_SOLVER)
        assert not os.path.exists(PRE_SOLVER), 'the materialised pre-r8000 solver was not removed'
    rec['pre_solver_removed'] = True

    # ── Ⓐ the chain against cc66's bank ───────────────────────────────────────────────────────
    print('  Ⓐ the chain against cc66`s bank, state by state ...', flush=True)
    rec['chain'] = run(PROBE, HERE, PROBE='chain', HEEVOLVE='1', RBSOLV='1')

    # ── Ⓒ④ / Ⓓ② the module's own two legs ────────────────────────────────────────────────────
    print('  Ⓒ④ the module`s own two legs, three configurations ...', flush=True)
    rec['legs'] = {
        'nine_off_literal': run(PROBE, HERE, PROBE='legs', HEEVOLVE='0', RBSOLV='0'),
        'nine_off_repaired': run(PROBE, HERE, PROBE='legs', HEEVOLVE='0', RBSOLV='1'),
        'nine_on_repaired': run(PROBE, HERE, PROBE='legs', HEEVOLVE='1', RBSOLV='1'),
    }

    # ── Ⓓ the epoch and the damping scale, through r7996's own criterion ──────────────────────
    print('  Ⓓ the epoch and the damping scale, through r7996`s criterion ...', flush=True)
    ep = {}
    for tag, he in (('nine_off', '0'), ('nine_on', '1')):
        ep[tag] = run(EPOCH, BW, ARM='lcdm', NOPROJ='1', NK='1', HEEVOLVE=he, RBSOLV='0', **POINT)
    rec['epoch'] = {k: dict(z_tau1=v['z_tau1'], gap_to_camb=v['gap_to_camb'],
                            z_camb_tau1=v['z_camb_tau1'], damping=v['damping'],
                            rulers=v['rulers'], seconds=v['seconds']) for k, v in ep.items()}

    rec['seconds'] = round(time.time() - t0, 1)
    io.open(OUT, 'w', encoding='utf-8').write(json.dumps(rec, indent=1, sort_keys=True,
                                                         ensure_ascii=False, default=float))
    print('\n  wrote %s  (%.1f s)' % (os.path.relpath(OUT, ROOT), rec['seconds']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
