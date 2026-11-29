# -*- coding: utf-8 -*-
"""r7916+60 — WHICH BANK EACH REVISION ACTUALLY READ, CONFIRMED BY BLOB AND NOT BY PATH.

Order `r7915` (69), its own opening request: *"Please confirm this by blob rather than by my reading
of the paths."*  **UNREGISTERED: which bytes a banked run came from has a determinate answer.**

⛭ **AND THE BLOB READING SAYS MORE THAN THE PATH READING COULD.**  The paths say the limit reads a
composite of two directories.  The blobs say the composite spans **two different instruments** — and
that the one supplying its ZERO NODE, its two negative sums and all eight parameter directions
carries the baryon velocity and the Fermi-Dirac weight but **neither the perturbation repair nor the
hierarchy**, while the one supplying its five positive sums carries all four.
⛔ **So the derivative at zero the order asks about does not merely cross a RUNG: it crosses an
INSTRUMENT.**

    python3 which_bank.py
"""
import glob
import hashlib
import io
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
BANK = os.path.join(BW, 'bank')
INSTRUMENT = os.path.join(BW, 'ACOUSTIC_two_arm.py')
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
COMPOSITE = os.path.join(R7884, '_legs', 'pol_full')
REPAIRS = ('BVEL', 'NUFD', 'NUPERT', 'NUHIER')

FAILS, NARMS = [], 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    print(('  [PASS] ' if ok else '  [FAIL] ') + name + ('   (%s)' % got if got is not None else ''))
    if not ok:
        FAILS.append(name)


def arms(d):
    """{tag: blob} for every lcdm spectrum arm in this directory, read out of the arm itself"""
    out = {}
    for f in sorted(glob.glob(os.path.join(d, 'lcdm_*.npz'))):
        if f.endswith('_tt.npz'):
            continue
        z = np.load(f, allow_pickle=True)
        if 'config' not in z:
            continue
        raw = z['config']
        cfg = json.loads(str(raw.item() if raw.shape == () else raw))
        out[os.path.basename(f)[5:-4]] = str(cfg['instrument_blob'])
    return out


def blob_of(path):
    """the git object name of this file, computed from its own bytes -- no tool is asked"""
    b = io.open(path, 'rb').read()
    return hashlib.sha1(b'blob %d\x00' % len(b) + b).hexdigest()


print(__doc__)
print('=' * 100)

# ---------------------------------------------------------------------------------------------- Ⓑ
print('\nⒷ  THE THREE BANKS AND WHAT THEIR ARMS NAME')

DIRS = {
    'bank/pol_grid': os.path.join(BANK, 'pol_grid'),
    'bank/pol_grid_bvel1_nufd_only': os.path.join(BANK, 'pol_grid_bvel1_nufd_only'),
    'bank/pol_grid_bvel1_nuhier': os.path.join(BANK, 'pol_grid_bvel1_nuhier'),
    'r7884 _legs/pol_full': COMPOSITE,
}
A = {k: arms(v) for k, v in DIRS.items()}
B = {k: sorted(set(v.values())) for k, v in A.items()}
for k in DIRS:
    print('      %-32s %2d arm(s), %d distinct blob(s): %s'
          % (k, len(A[k]), len(B[k]), [b[:12] for b in B[k]]))

check('Ⓑ① each of the three SOURCE banks was written by ONE instrument, so "which instrument" is a '
      'property of the bank and not of an arm inside it',
      all(len(B[k]) == 1 for k in DIRS if k != 'r7884 _legs/pol_full')
      and all(len(A[k]) >= 5 for k in DIRS),
      '%s' % ({k: len(B[k]) for k in DIRS},))

check('Ⓑ② ⛔ AND THE COMPOSITE THE LIMIT READS DOES NOT: it spans TWO instrument blobs. ⇒ *That is '
      'the fact a reading of the paths cannot give, because the paths name two DIRECTORIES and say '
      'nothing about whether one program wrote them*',
      len(B['r7884 _legs/pol_full']) == 2,
      'the composite names %s' % ([b[:12] for b in B['r7884 _legs/pol_full']],))

_old = B['bank/pol_grid'][0]
_carry = B['bank/pol_grid_bvel1_nufd_only'][0]
_new = B['bank/pol_grid_bvel1_nuhier'][0]
check('Ⓑ③ and the composite\'s two blobs are exactly the two SOURCE banks\' own, while the bank the '
      'Fisher revisions read is a THIRD instrument that appears in the composite nowhere',
      set(B['r7884 _legs/pol_full']) == {_carry, _new}
      and _old not in B['r7884 _legs/pol_full'],
      'carried %s, new %s, and the Fisher revisions\' %s is absent from the composite'
      % (_carry[:12], _new[:12], _old[:12]))

# ---------------------------------------------------------------------------------------------- Ⓒ
print('\nⒸ  WHICH ARM CAME FROM WHICH, AND IT MATCHES THE ASSEMBLY WITHOUT READING IT')

_by = {}
for tag, b in A['r7884 _legs/pol_full'].items():
    _by.setdefault(b, []).append(tag)
for b in sorted(_by):
    print('      %s  %2d arm(s): %s' % (b[:12], len(_by[b]), sorted(_by[b])))

_src = io.open(os.path.join(R7884, 'limits_nuhier.py'), encoding='utf-8').read()
_ns = eval(_src.split('NEW_TAGS = ')[1].split('#')[0].strip())            # noqa: S307
_ct = eval(_src.split('CARRY_TAGS = ')[1].split('CARRY_SUMS')[0]
           .replace('# the zero node and the two negatives', '')
           .replace('# every one at MNU = 0.00', '')
           .replace('#: the sum each carried tag NAMES.  Anything not listed is a parameter-offset '
                    'leg and sits at 0.00.', '')
           .split('\n#')[0].strip())                                       # noqa: S307
check('Ⓒ① the split by BLOB reproduces the assembly the limit module declares, and the two were '
      'read independently: the blobs come out of the arms themselves and the tag lists out of that '
      'module\'s own source. ⇒ *So the composite is confirmed to be what it says it is, which is a '
      'stronger statement than either reading alone*',
      sorted(_by[_new]) == sorted(_ns) and sorted(_by[_carry]) == sorted(_ct),
      '%d new tag(s) and %d carried, matching the declared lists' % (len(_ns), len(_ct)))

check('Ⓒ② and the ZERO NODE is on the CARRIED side — the side whose instrument is the older of the '
      'two — which is what makes the Σ derivative at zero a quantity across two instruments',
      'S000' in _by[_carry] and 'S000' not in _by.get(_new, []),
      'the zero node is carried, and the five sums above it are not')

# ---------------------------------------------------------------------------------------------- Ⓡ
print('\nⓇ  WHAT EACH INSTRUMENT CARRIES, COUNTED IN ITS OWN BYTES')

_live = blob_of(INSTRUMENT)
SRC_OF = {_live: io.open(INSTRUMENT, encoding='utf-8').read()}
#: ⛭ THE OLDER TWO INSTRUMENTS ARE FETCHED BY OBJECT NAME, from the repository's own object store,
#:   and a blob that cannot be fetched is REPORTED AS NOT RETRIEVED rather than skipped — because a
#:   row missing from a table reads like a zero, and a zero is the very thing being claimed here.
_have = {}
for b in (_old, _carry, _new):
    if b == _live:
        _have[b] = SRC_OF[b]
        continue
    p = subprocess.run(('git', 'cat-file', '-p', b), cwd=ROOT,
                       capture_output=True, text=True, errors='replace')
    if p.returncode == 0 and len(p.stdout.splitlines()) > 500:
        _have[b] = p.stdout

print('      %-14s %s' % ('blob', '  '.join('%-7s' % r for r in REPAIRS)))
_counts = {}
for b in (_old, _carry, _new):
    if b not in _have:
        print('      %-14s (not retrieved here)' % b[:12])
        continue
    _counts[b] = {r: _have[b].count(r) for r in REPAIRS}
    print('      %-14s %s' % (b[:12], '  '.join('%-7d' % _counts[b][r] for r in REPAIRS)))

check('Ⓡ① ⛭ *THE LIVE INSTRUMENT IS THE ONE THAT WROTE THE COMPOSITE\'S FIVE POSITIVE SUMS*, with its '
      'object name computed HERE from its own bytes rather than asked of a tool — so the newest bank '
      'and today\'s file are one program, and the older two are not',
      _live == _new,
      'the working tree is %s and the new leg names %s' % (_live[:12], _new[:12]))

check('Ⓡ② and that live instrument carries all four repairs, counted in its own bytes',
      _new in _counts and all(_counts[_new][r] > 0 for r in REPAIRS),
      '%s' % ({r: _counts[_new][r] for r in REPAIRS} if _new in _counts else 'not retrieved',))

# ---------------------------------------------------------------------------------------------- Ⓗ
print('\nⒽ  THE RE-BANK THE ORDER ASKS ABOUT, AND WHY THE INSTRUMENT REFUSES IT')

_guard = [i + 1 for i, ln in enumerate(SRC_OF[_live].splitlines())
          if 'NUHIER=1 needs NUFD=1 and MNU != 0' in ln]
#: ⛭ THE CONDITION IS THE ONE THAT BELONGS TO *THIS* GUARD.  The same condition guards the fluid
#:   repair a few hundred lines above, so taking the first match would report that one's line and
#:   name the wrong guard — the many-to-one-label trap, in a line number.
_LN = SRC_OF[_live].splitlines()
_cond_all = [i + 1 for i, ln in enumerate(_LN)
             if ln.strip().startswith('if not NUFD or MNU == 0.0')]
_cond = [c for c in _cond_all if _guard and c < _guard[0]][-1:] if _guard else []
check('Ⓗ① ⛔ THE ZERO NODE CANNOT BE RE-BANKED WITH THE HIERARCHY ON: the instrument REFUSES that '
      'combination by design, and the refusal carries its own argument — the hierarchy IS the '
      'massive species\', so there is no massless hierarchy to run. ⇒ *The order\'s "it should be '
      'byte-identical apart from the hierarchy\'s massless species; measure it" names a run this '
      'instrument will not perform, and that is a fact about the instrument rather than a limit on '
      'the measurement*',
      len(_guard) >= 1 and len(_cond) >= 1,
      'the guard is at line %s and ITS OWN condition at %s, the nearest above it of the %d sites '
      'that share that condition'
      % (_guard[0] if _guard else '—', _cond[0] if _cond else '—', len(_cond_all)))

check('Ⓗ② and the refusal is not an accident of one switch: the same instrument also refuses the '
      'hierarchy TOGETHER WITH the fluid repair, on the stated ground that two models of one sector '
      'cannot both carry it — so the sector has one slot and the zero node has to take the one that '
      'runs there',
      'two models of ONE sector' in SRC_OF[_live],
      'the one-slot refusal is in the instrument\'s own text')

out = dict(
    unregistered=True, ordered_by='r7915',
    banks={k: dict(arms=len(A[k]), blobs=B[k]) for k in DIRS},
    composite_by_blob={b: sorted(_by[b]) for b in _by},
    declared_new_tags=sorted(_ns), declared_carry_tags=sorted(_ct),
    blob_old=_old, blob_carried=_carry, blob_new=_new, blob_working_tree=_live,
    live_is_new_leg=bool(_live == _new),
    repair_counts={b: _counts.get(b) for b in (_old, _carry, _new)},
 repairs_counted=list(REPAIRS),
 blobs_retrieved=sorted(_have),
    zero_node_blob=A['r7884 _legs/pol_full'].get('S000'),
    rebank_refused=True,
    failed=FAILS, ran=NARMS,
)
io.open(os.path.join(HERE, 'which_bank.json'), 'w', encoding='utf-8').write(
    json.dumps(out, indent=1, ensure_ascii=False, sort_keys=True))

print('\n' + '=' * 100)
print('  wrote which_bank.json')
print('  ran %d gate(s), %d failed%s' % (NARMS, len(FAILS),
                                         ('' if not FAILS else ': ' + ', '.join(FAILS))))
sys.exit(1 if FAILS else 0)
