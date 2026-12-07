#!/usr/bin/env python3
"""r7964 (60) item ① -- THE BOUNDED SEARCH: ONE SOLVE PER INVOCATION, AGAINST THE BOUND REGISTERED.

`PREDICTION.md` narrows the four unrecorded switches to ONE live dimension by reading the record:
the bank's `lcdm_S000` is byte-identical to two committed grids, both declaring `bvel1_primnorm1`
in the directory name AND in the generator's own `env` line, and both writing modules are
byte-identical to their bank-time versions.  So the candidate list is four SOLVES, not sixteen
combinations, and this module runs exactly ONE of them per invocation so the stop can be honoured.

    python3 search.py a      today's tree at the bank's own declared environment
    python3 search.py b      the same with `NUFD=1`, a CONTROL on the massless-limit reading
    python3 search.py c      (run inside a detached worktree at `75dc06466`, r7860)
    python3 search.py d      (run inside a detached worktree at `027f02460`, r7854)

⌗ `PPBANK` overrides the bank path, which a historical worktree needs because the bank's own leg
  did not exist at that commit.  The BANK IS ALWAYS THE COMMITTED FILE, never regenerated here.
⌗ Round-off is the registered `1e-12` on `max |live/banked - 1|` across all 36 multipoles.  The
  result is appended to `search.json` so four invocations leave one record.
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
OUT = os.path.join(HERE, 'search.json')
ROUNDOFF = 1e-12

#: the bank's own nine recorded switches are read FROM the bank; these are the two the writer of
#: that era did not record, fixed by `PREDICTION.md` reads ⓿.1 and ⓿.2 from the grid's declaration
DECLARED = dict(BVEL='1', PRIMNORM='1', NOPROJ='1', NK='4')
CANDIDATES = {
    'a': ('today`s tree at the bank`s own declared environment', {}),
    'b': ('the same with NUFD=1 -- a CONTROL on the massless-limit reading, not a new candidate',
          dict(NUFD='1')),
    'c': ('the solver at 75dc06466 (r7860, the bank`s own commit)', {}),
    'd': ('the solver at 027f02460 (r7854, where BVEL landed)', {}),
}


def bank_path():
    p = os.environ.get('PPBANK')
    if p:
        return p
    return glob.glob(os.path.join(BW, 'r7884_60_*', '_legs', 'pp_full', 'lcdm_S000.json'))[0]


def main():
    which = (sys.argv[1] if len(sys.argv) > 1 else 'a').strip().lower()
    if which not in CANDIDATES:
        print('  candidate must be one of %s' % ', '.join(sorted(CANDIDATES)))
        return 2
    label, extra = CANDIDATES[which]
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    bf = bank_path()
    bank = json.load(io.open(bf, encoding='utf-8'))
    sw = dict(bank['switches'])
    ls = [int(v) for v in bank['ls']]
    bc = np.asarray(bank['cl'], float)

    for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
        os.environ[v] = '1'
    env = {}
    env.update(sw)                      # the bank's own nine, read off the bank
    env.update(DECLARED)                # the two the grid declares and the writer did not record
    env.update(extra)                   # the candidate's own addition
    env['ETAREF'] = str(float(bank['etaref']))
    for k, v in sorted(env.items()):
        os.environ[k] = str(v)
    print('\n  candidate %s -- %s' % (which.upper(), label))
    print('  bank:        %s' % os.path.relpath(bf, BW if bf.startswith(BW) else '/'))
    print('  environment: %s' % '  '.join('%s=%s' % kv for kv in sorted(env.items())))

    R46 = glob.glob(os.path.join(BW, 'r7846_60_*'))[0]
    sys.path.insert(0, R46)
    import growth_kdep as GK                                               # noqa: E402
    import phiphi as PPH                                                   # noqa: E402
    A = GK.A
    print('  the writer`s own call: NKP %d, KMIN %.1e, KMAX %.1e, NS %.3f, PRIMNORM %s'
          % (PPH.NKP, PPH.KMIN, PPH.KMAX, PPH.NS, PPH.PRIMNORM))

    etaref = float(bank['etaref'])
    mnu = float(bank['mnu'])
    a_ref = float(A.a_of_eta(etaref))
    kk = np.logspace(np.log10(PPH.KMIN), np.log10(PPH.KMAX), 48)
    gr = GK.GrowthKDep(mnu, kk=kk, a_start=a_ref)
    live = np.asarray(PPH.clpp([float(v) for v in ls], mnu, etaref=etaref, growth=gr), float)
    dt = time.time() - t0

    rat = live / bc
    worst = float(np.max(np.abs(rat - 1.0)))
    i_worst = int(np.argmax(np.abs(rat - 1.0)))
    spread = float(rat.max() / rat.min())
    slope = float(np.polyfit(np.log(np.asarray(ls, float)), np.log(rat), 1)[0])
    lands = worst < ROUNDOFF

    rec = dict(revision='r7964', node=60, item=1, candidate=which, label=label,
               seconds=round(dt, 1), environment=env, bank=os.path.basename(bf),
               n_multipoles=len(ls), roundoff_bar=ROUNDOFF,
               nkp=PPH.NKP, primnorm=bool(PPH.PRIMNORM), a_ref=a_ref,
               ls=ls, live=[float(v) for v in live], banked=[float(v) for v in bc],
               ratio=[float(v) for v in rat],
               worst_abs_rel=worst, worst_at_L=ls[i_worst], spread=spread, loglog_slope=slope,
               lands=bool(lands))
    print('\n  Ⓢ  THE READING')
    print('  ' + '-' * 102)
    print('    live/banked:     %.12f at L = %d   ->  %.12f at L = %d'
          % (rat[0], ls[0], rat[-1], ls[-1]))
    print('    worst |ratio-1|: %.6e at L = %d   (bar %.0e)' % (worst, ls[i_worst], ROUNDOFF))
    print('    the spread is %.9f with a log-log slope of %.9f' % (spread, slope))
    print('    ⇒  candidate %s %s' % (which.upper(), 'LANDS' if lands else 'DOES NOT LAND'))

    hist = []
    if os.path.exists(OUT):
        try:
            prev = json.load(io.open(OUT, encoding='utf-8'))
            hist = prev if isinstance(prev, list) else [prev]
        except ValueError:
            hist = []
    hist = [h for h in hist if h.get('candidate') != which] + [rec]
    hist.sort(key=lambda h: h.get('candidate', ''))
    json.dump(hist, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  one solve, %.1f s, %d candidate(s) on record -> %s'
          % (dt, len(hist), os.path.basename(OUT)))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
