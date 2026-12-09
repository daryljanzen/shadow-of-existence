#!/usr/bin/env python3
"""r7968 (60) item ① — THE FLIP IS A RELABELLING, AND THE FREEZE IS A FREEZE.

Order `r7967` ① rules the live operator the instrument of record and asks for the switch's default
flipped, with the re-baselines, in the same revision.  This module asserts the two construction
properties everything else in the revision rests on:

** Ⓓ⓵ THE FLIP CHANGES WHICH PATH IS DEFAULT AND NOTHING ELSE. **  The binned rows the module
returns with NO variable set must carry `r7966`'s recorded ON digest, and with `LIVELENS=0` must
carry its recorded OFF digest — both read from `r7966`'s own committed `gates.json` rather than
recomputed here, so this is a comparison against the record and not against a second measurement of
the same thing.  ⌗ *The probe is `r7966`'s own, copied so the digests are comparable by
construction; a probe that differed in any detail would make the comparison meaningless.*

** Ⓕ⓵ THE FREEZE MAKES THE OPERATOR INDEPENDENT OF THE OFFSETS. **  Item ② reads a DIFFERENCE
between columns run with one direction's parameter response suppressed.  Before any of those numbers
mean anything, `LIVEFREEZE=all` has to make `operators_at(s, off)` independent of `off` bit for bit
at every sum node — and each single-direction freeze has to suppress THAT direction and leave the
other three exactly as they were.

    python3 default_gates.py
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
ROOT = os.path.dirname(os.path.dirname(BW))
MOD = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R66 = glob.glob(os.path.join(BW, 'r7966_60_*'))[0]
OUT = os.path.join(HERE, 'default_gates.json')
SCRATCH = os.environ.get('R7968_SCRATCH', '/tmp/claude-0/r7968')
KEYS4 = ('H0', 'OM', 'WB', 'NS')
FAILS, RAN = [], []

#: ⚑ `r7966`'s own probe, copied verbatim from its `gates.py` so the digest is the same object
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


def run_probe(env_extra=None, drop_livelens=True):
    d = os.path.join(SCRATCH, 'probe.py')
    os.makedirs(SCRATCH, exist_ok=True)
    io.open(d, 'w', encoding='utf-8').write(PROBE)
    env = dict(os.environ)
    if drop_livelens:
        env.pop('LIVELENS', None)
    env.pop('LIVEFREEZE', None)
    for k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
        env[k] = '1'
    env.update(env_extra or {})
    out = subprocess.check_output([sys.executable, d, MOD], env=env, cwd=ROOT,
                                  stderr=subprocess.DEVNULL)
    return json.loads(out.decode().strip().splitlines()[-1])


def ops_digest(freeze, offs):
    """the three operator arrays at every sum node, under `freeze`, with offsets `offs`"""
    code = (
        'import sys, json, hashlib; import numpy as np; sys.path.insert(0, %r); '
        'import model3 as M\n'
        'rows = []\n'
        'for s in M.available_sums():\n'
        '    for off in %r:\n'
        '        a = M.operators_at(float(s), off)\n'
        '        rows.append(np.concatenate([np.asarray(x, float).ravel() for x in a]))\n'
        'b = np.asarray(rows, float)\n'
        'print(json.dumps(dict(digest=hashlib.sha256(np.ascontiguousarray(b).tobytes())'
        '.hexdigest(), shape=list(b.shape), freeze=sorted(M.LIVEFREEZE), '
        'livelens=bool(M.LIVELENS))))' % (MOD, offs))
    env = dict(os.environ)
    env.pop('LIVELENS', None)
    if freeze is None:
        env.pop('LIVEFREEZE', None)
    else:
        env['LIVEFREEZE'] = freeze
    out = subprocess.check_output([sys.executable, '-c', code], env=env, cwd=ROOT,
                                  stderr=subprocess.DEVNULL)
    return json.loads(out.decode().strip().splitlines()[-1])


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    rec = dict(revision='r7968', node=60, item=1, part='default')
    r66 = json.load(io.open(os.path.join(R66, 'gates.json'), encoding='utf-8'))
    want_on, want_off = r66['on_digest'], r66['off_digest_this_tree']

    # ── Ⓓ⓵ the flip is a relabelling ────────────────────────────────────────────────────────────
    print('\n  Ⓓ⓵  THE FLIP: EACH PATH RETURNS WHAT IT RETURNED UNDER THE OPPOSITE DEFAULT')
    print('  ' + '-' * 102)
    dflt = run_probe()
    offp = run_probe({'LIVELENS': '0'}, drop_livelens=False)
    print('    r7966 recorded  ON  %s      OFF %s' % (want_on[:16], want_off[:16]))
    print('    this tree       default %s (LIVELENS %s)' % (dflt['digest'][:16], dflt['livelens']))
    print('    this tree      LIVELENS=0 %s (LIVELENS %s)'
          % (offp['digest'][:16], offp['livelens']))
    rec['default_digest'] = dflt['digest']
    rec['livelens0_digest'] = offp['digest']
    rec['r7966_on_digest'] = want_on
    rec['r7966_off_digest'] = want_off
    rec['default_is_live'] = bool(dflt['livelens'])
    g('Ⓓ⓵ THE DEFAULT IS NOW THE LIVE PATH and it returns `r7966`s recorded ON digest bit for bit, '
      'while `LIVELENS=0` returns its recorded OFF digest bit for bit -- so the flip relabels which '
      'path is default and changes neither path',
      dflt['digest'] == want_on and offp['digest'] == want_off
      and dflt['livelens'] is True and offp['livelens'] is False,
      'default %s == ON %s; off %s == OFF %s'
      % (dflt['digest'][:12], want_on[:12], offp['digest'][:12], want_off[:12]))

    # ── Ⓕ⓵ the freeze ───────────────────────────────────────────────────────────────────────────
    print('\n  Ⓕ⓵  THE FREEZE: `LIVEFREEZE` SUPPRESSES EXACTLY THE DIRECTIONS IT NAMES')
    print('  ' + '-' * 102)
    offs_all = [None] + [{k: v} for k in KEYS4 for v in (+1.0, -1.0)]
    zeros = [None] * len(offs_all)
    base = ops_digest(None, offs_all)
    allf = ops_digest('all', offs_all)
    #: with every direction frozen the operator must not see `off` at all: the same call with the
    #: offsets REPLACED by `None` has to give the identical digest
    allf_noff = ops_digest('all', zeros)
    print('    live, all offsets            %s' % base['digest'][:16])
    print('    LIVEFREEZE=all, all offsets  %s   (freeze %s)'
          % (allf['digest'][:16], allf['freeze']))
    print('    LIVEFREEZE=all, no offsets   %s' % allf_noff['digest'][:16])
    rec['freeze_all_independent_of_off'] = bool(allf['digest'] == allf_noff['digest'])
    rec['freeze_all_differs_from_live'] = bool(allf['digest'] != base['digest'])
    g('Ⓕ⓵ with `LIVEFREEZE=all` the operator is INDEPENDENT of the offsets, bit for bit at every '
      'sum node -- the same calls with the offsets replaced by `None` give the identical digest -- '
      'and it still differs from the unfrozen live operator, so the freeze is not a no-op',
      allf['digest'] == allf_noff['digest'] and allf['digest'] != base['digest']
      and sorted(allf['freeze']) == sorted(KEYS4),
      'independent %s; differs from live %s; froze %s'
      % (allf['digest'] == allf_noff['digest'], allf['digest'] != base['digest'],
         sorted(allf['freeze'])))

    #: and each single freeze has to suppress THAT direction and leave the other three alone
    print('\n    each single freeze, against the live operator direction by direction:')
    singles = {}
    for k in KEYS4:
        one = ops_digest(k, [{k: +1.0}, {k: -1.0}])
        one_noff = ops_digest(k, [None, None])
        others = [{kk: +1.0} for kk in KEYS4 if kk != k]
        liv_o = ops_digest(None, others)
        frz_o = ops_digest(k, others)
        singles[k] = dict(suppressed=bool(one['digest'] == one_noff['digest']),
                          others_untouched=bool(liv_o['digest'] == frz_o['digest']))
        print('      %-3s  its own offsets suppressed %-5s   the other three untouched %s'
              % (k, singles[k]['suppressed'], singles[k]['others_untouched']))
    rec['single_freezes'] = singles
    g('Ⓕ⓵ᵇ and each single freeze suppresses THAT direction`s offsets exactly -- the call with its '
      'offsets is identical to the call without them -- while the other three directions` operator '
      'is bit-for-bit what the unfrozen live operator gives, for all `%d` directions' % len(KEYS4),
      all(v['suppressed'] and v['others_untouched'] for v in singles.values()),
      '; '.join('%s %s/%s' % (k, v['suppressed'], v['others_untouched'])
                for k, v in singles.items()))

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
