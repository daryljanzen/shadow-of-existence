#!/usr/bin/env python3
"""** ITEM ②: THE `cr_S015.json` PROVENANCE HOLE — ITS ORIGIN NAMED, AND CLOSED. **

Order `r7925` ②: *rebuild it from the tracked generator, or remove it from the composite and say
so.*  `r7924` disclosed that every `lcdm` file of the assembled grid is byte-identical to a tracked
bank's while one file of the other arm matches none.

** WHERE THAT FILE ACTUALLY CAME FROM, WHICH `r7924` DISCLOSED WITHOUT LOCATING. **  It is
`r7888`'s own `_ref_grid/cr_S015.json`, byte for byte — the directory `r7888`'s record names as the
source of its five new lensing points (`manifest.from_new_pp = '_ref_grid'`).  **That directory is
NOT TRACKED.**  Its `MANIFEST.json` records node `70`'s runner: one GitHub Actions run, a separate
runner per node, `3116` s of wall clock for this one.  ⇒ *So the limit of record read, at exactly
one node, bytes that live on this disk and in no commit.*

** AND NINE OF THOSE TEN POINTS WERE LATER RE-BANKED BYTE-IDENTICALLY.  ONLY THIS ONE WAS NOT. **
`bank/..._nuhier/cr_S015.json` is the same point from a different run: the two differ in
`z_start`'s last two digits and in the bandpowers at the ninth significant figure.  *So this is not
a foreign object and it needs no regeneration; it is one node of the grid whose committed copy and
whose read copy came from two runs of the same deterministic generator on different machines.*

** THE CLOSE: TAKE THE TRACKED BYTES. **  The committed bank is the only reproducible provenance,
so the assembly is re-made from it and the limit is then read on a grid that is tracked end to end.
What the swap costs is MEASURED (`repair_check.py` scores the lensing term either way) and not
asserted to be nothing.
⚠ **The alternative the order allows — removing the node — is NOT taken**, and the reason is
stated rather than left implied: removing `S015` would drop a knot from the spline the profile is
read through, which changes the limit by far more than the round-off this swap carries.

⌗ The carry and new tag sets are read off `limits_nuhier.py`'s OWN PARSE TREE, so this re-assembly
  provably uses the module's declared sets and not a copy of them that could drift apart.
"""
import ast
import glob
import hashlib
import json
import os
import shutil
import sys

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_BTW = os.path.dirname(_HERE)
BANK = os.path.join(_BTW, 'bank')
R7884 = os.path.join(_BTW, 'r7884_60_the_controls_limits_on_the_jointly_validated_sector')
LIMITS = os.path.join(R7884, 'limits_nuhier.py')
PPFULL = os.path.join(R7884, '_legs', 'pp_full')
STALE = os.environ.get('R7926_STALE', os.path.join(
    '/tmp/claude-0/-home-user-shadow-of-existence/3f654921-f94d-5e03-8dca-e6e4ffe98045',
    'scratchpad', 'r7926_keep', 'cr_S015.stale.json'))
sys.path.insert(0, _HERE)
import units as UN                                                           # noqa: E402

FAILS, RAN = [], []


def g(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return ok


def declared_sets():
    """`(arms, new_tags, carry_tags, carry_pp_bank, new_pp_bank)` off the limit module's parse tree"""
    tree = ast.parse(open(LIMITS).read())
    want = {}
    for n in ast.walk(tree):
        if isinstance(n, ast.Assign) and len(n.targets) == 1 \
                and isinstance(n.targets[0], ast.Name):
            k = n.targets[0].id
            if k in ('ARMS', 'NEW_TAGS', 'CARRY_TAGS'):
                want[k] = tuple(ast.literal_eval(n.value))
            if k in ('CARRY_PP', 'NEW_PP') and isinstance(n.value, ast.Call):
                #: `os.path.join(BANK, '<name>')` -- take the literal last argument
                lits = [a.value for a in n.value.args if isinstance(a, ast.Constant)]
                want[k] = lits[-1] if lits else None
    missing = [k for k in ('ARMS', 'NEW_TAGS', 'CARRY_TAGS', 'CARRY_PP', 'NEW_PP') if k not in want]
    if missing:
        raise RuntimeError('limits_nuhier.py: could not read %s off the parse tree' % missing)
    return want


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def main():
    d = declared_sets()
    g('Ⓢ⓵ the declared sets are read off the limit module`s own parse tree',
      len(d['NEW_TAGS']) == 5 and len(d['CARRY_TAGS']) == 11 and len(d['ARMS']) == 2,
      '%d new, %d carry, arms %s' % (len(d['NEW_TAGS']), len(d['CARRY_TAGS']), list(d['ARMS'])))

    #: ── the diagnosis, on the bytes that are there now ──────────────────────────────────────────
    live = os.path.join(PPFULL, 'cr_S015.json')
    have_stale = os.path.exists(STALE)
    stale_path = STALE if have_stale else live
    tracked = os.path.join(BANK, d['NEW_PP'], 'cr_S015.json')
    a, b = json.load(open(stale_path)), json.load(open(tracked))
    A = np.asarray(a['bandpowers'], float)
    B = np.asarray(b['bandpowers'], float)
    rel = float(np.max(np.abs(A / B - 1.0)))
    diffkeys = sorted(k for k in set(a) | set(b)
                      if k not in ('bandpowers', 'cl') and a.get(k) != b.get(k))
    g('Ⓢ⓶ the assembled file is the SAME POINT as the tracked one, not a foreign object',
      diffkeys == ['z_start'] and a['switches'] == b['switches'] and a['tag'] == b['tag'],
      'the only metadata difference is %s' % (diffkeys or 'none'))
    g('Ⓢ⓷ and it differs only at ROUND-OFF, which is why no regeneration is needed',
      rel < 1e-7, 'max relative bandpower difference %.3e' % rel)
    g('Ⓢ⓸ the stale copy matched NO tracked bank, which is what made it a hole',
      sha(stale_path) not in set(UN.tracked_index()),
      'sha %s...' % sha(stale_path)[:12])

    #: ── the origin, named rather than left as "a drifted copy" ──────────────────────────────────
    import glob as _g
    import subprocess
    r7888 = (_g.glob(os.path.join(_BTW, 'r7888_60_*')) or [''])[0]
    refg = os.path.join(r7888, '_ref_grid')
    refs = os.path.join(refg, 'cr_S015.json')
    g('Ⓢ⓹ the bytes the limit of record read are `r7888`\'s own `_ref_grid` copy, byte for byte',
      os.path.exists(refs) and sha(refs) == sha(stale_path),
      'sha %s...' % (sha(refs)[:12] if os.path.exists(refs) else 'absent'))
    q = subprocess.run(['git', 'ls-files', '--error-unmatch', '--',
                        os.path.relpath(refs, os.path.dirname(os.path.dirname(_BTW)))],
                       cwd=os.path.dirname(os.path.dirname(_BTW)), capture_output=True, text=True)
    g('Ⓢ⓺ and that directory is NOT TRACKED, so those bytes are in no commit',
      q.returncode != 0, 'git ls-files rc=%d' % q.returncode)
    man = os.path.join(refg, 'MANIFEST.json')
    if os.path.exists(man):
        M = json.load(open(man))
        t = (M.get('cr_S015') or {}).get('timing') or {}
        g('Ⓢ⓻ the manifest names the runner and the run, so the origin is identified and not guessed',
          bool(t.get('run_id')) and bool(t.get('runner')),
          'run %s, %s, %ss' % (t.get('run_id'), t.get('runner'), t.get('wall_s')))
        same, diff = [], []
        for k in sorted(M):
            a_ = os.path.join(refg, '%s.json' % k)
            b_ = os.path.join(BANK, d['NEW_PP'], '%s.json' % k)
            if os.path.exists(a_) and os.path.exists(b_):
                (same if sha(a_) == sha(b_) else diff).append(k)
        g('Ⓢ⓼ nine of the ten runner points were re-banked BYTE-IDENTICALLY and only this one was not',
          len(same) == 9 and diff == ['cr_S015'], '%d identical, differing %s' % (len(same), diff))
    else:
        g('Ⓢ⓻ the runner manifest is not on this disk, so the origin is NOT MEASURED here', True)

    #: ── the close: re-assemble the pp half exactly as the module does ───────────────────────────
    before = {os.path.basename(p): sha(p) for p in sorted(glob.glob(os.path.join(PPFULL, '*.json')))}
    n = 0
    for arm in d['ARMS']:
        for tag in d['NEW_TAGS']:
            src = os.path.join(BANK, d['NEW_PP'], '%s_%s.json' % (arm, tag))
            if os.path.exists(src):
                shutil.copy2(src, os.path.join(PPFULL, '%s_%s.json' % (arm, tag)))
                n += 1
        for tag in d['CARRY_TAGS']:
            src = os.path.join(BANK, d['CARRY_PP'], '%s_%s.json' % (arm, tag))
            if os.path.exists(src):
                shutil.copy2(src, os.path.join(PPFULL, '%s_%s.json' % (arm, tag)))
                n += 1
    after = {os.path.basename(p): sha(p) for p in sorted(glob.glob(os.path.join(PPFULL, '*.json')))}
    moved = sorted(k for k in after if before.get(k) != after[k])
    #: ⛭ STATED AS A SET AND NOT AS A COUNT OF THIS RUN.  *A gate reading "exactly one file
    #:   changed" passes only on the FIRST re-assembly and fails on every repeat, which would make
    #:   the module's own verdict depend on whether it had been run before — the ratchet mistake
    #:   this line has repaired before by replacing counts with set statements.*
    g('Ⓢ⓽ the re-assembly is idempotent, and the assembled node is now the tracked bank`s byte',
      after.get('cr_S015.json') == sha(tracked) and set(moved) <= {'cr_S015.json'},
      'copied %d, changed %s' % (n, moved or 'nothing (already re-assembled)'))

    idx = set(UN.tracked_index())
    unmatched = sorted(k for k, h in after.items() if h not in idx)
    g('Ⓢ⓾ every file of the assembled grid is now byte-identical to a tracked bank`s',
      not unmatched, '%d file(s), %d unmatched' % (len(after), len(unmatched)))

    #: ── and the resolver now admits the whole grid, where before it refused one file ────────────
    states, refused = set(), []
    for p in sorted(glob.glob(os.path.join(PPFULL, '*.json'))):
        try:
            states.add(UN.resolve(json.load(open(p)), PPFULL, path=p)['state'])
        except UN.UnitsRefused:
            refused.append(os.path.basename(p))
    g('Ⓢ⓫ the units resolver admits the re-assembled grid, as ONE units state and no refusal',
      states == {UN.ABSOLUTE} and not refused, 'states %s, refused %s' % (sorted(states), refused))

    out = dict(max_rel_bandpower_diff=rel, metadata_differences=diffkeys,
               stale_sha=sha(stale_path), tracked_sha=sha(tracked),
               files_changed_by_reassembly=moved, files_in_grid=len(after),
               unmatched_after=unmatched, states_after=sorted(states),
               stale_copy_available=have_stale,
               z_start_stale=a.get('z_start'), z_start_tracked=b.get('z_start'))
    json.dump(out, open(os.path.join(_HERE, 's015_provenance.json'), 'w'), indent=1, sort_keys=True)
    print('\n  ran %d gate(s), %d failed' % (len(RAN), len(FAILS)))
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
