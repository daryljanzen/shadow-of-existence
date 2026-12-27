#!/usr/bin/env python3
"""r8018 (60) item 0 — which N_eff every `cr` bank was solved at, read off the points themselves.

⛔ NO SOLVES. This reads tracked artefacts only: each bank's own point records, and the
instrument's own source for what an unset knob means.

THE CRITERION, from `ACOUSTIC_two_arm.py` itself rather than from any prose:
  * the file's own `FNU` codes `_n0_file = 2.9996276551` (the file says so on its own line);
  * `DNEFF` is "add this much to the N_eff this file's own FNU codes";
  * `NEFF_DEFAULT = 3.044`, and an unset `DNEFF` now defaults to `NEFF_DEFAULT - _n0_file`.
  ⇒ a point recording `DNEFF = 0.04437234493939579` ran at 3.044 exactly;
    a point recording `DNEFF: None` ran at 2.9996276551;
    a point recording no DNEFF key at all does not state it, and the generator must be read.

TWO DATES, read from the repository's own history and not from memory:
  * `DNEFF` the knob arrived at r7801+70.2 (dfe54d9c3) -- before that the instrument had no
    N_eff knob, so every solve before it ran at 2.9996276551;
  * 3.044 became the DEFAULT at r7982+60.5 (8e2955760) -- before that an unset knob still meant
    2.9996276551, so "unset" does not mean 3.044 on any bank older than r7982.
"""
import glob
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(HERE, '..', 'bank')

N0_FILE = 2.9996276551          # the instrument's own comment, its own FNU
DNEFF_MATCHED = 0.04437234493939579


def neff_of(dneff):
    if dneff == 'no key':
        return 'NOT STATED BY THE POINT'
    if dneff in (None, 'None'):
        return '%.10f' % N0_FILE
    try:
        return '%.10f' % (N0_FILE + float(dneff))
    except (TypeError, ValueError):
        return 'unreadable: %r' % (dneff,)


def read_pol(path):
    z = np.load(path, allow_pickle=True)
    if 'config' not in z.files:
        return 'no key'
    cfg = json.loads(str(z['config']))
    return cfg['DNEFF'] if 'DNEFF' in cfg else 'no key'


def read_pp(path):
    j = json.load(open(path))
    sw = j.get('switches', {})
    if 'DNEFF' in sw:
        return sw['DNEFF']
    if 'DNEFF' in j:
        return j['DNEFF']
    return 'no key'


def main():
    rows = []
    for d in sorted(glob.glob(os.path.join(BANK, '*/'))):
        name = os.path.basename(d.rstrip('/'))
        pts = [f for f in sorted(glob.glob(os.path.join(d, 'cr_*')))
               if not f.endswith('.log') and not f.endswith('_tt.npz')]
        if not pts:
            continue
        seen = {}
        for f in pts:
            try:
                dn = read_pol(f) if f.endswith('.npz') else read_pp(f)
            except Exception as exc:                      # noqa: BLE001 - reported, not hidden
                dn = 'unreadable: %s' % exc
            seen.setdefault(repr(dn), []).append(os.path.basename(f))
        rows.append((name, len(pts), seen))

    print('  r8018 item 0 -- the N_eff every cr bank was solved at, off the points themselves\n')
    print('  %-62s %5s  %s' % ('bank', 'pts', 'N_eff as the points state it'))
    for name, n, seen in rows:
        for key, files in sorted(seen.items()):
            dn = eval(key)                                # noqa: S307 - our own repr, round-trip
            print('  %-62s %5d  %s' % (name if len(seen) == 1 else name + ' *', n, neff_of(dn)))
            if len(seen) > 1:
                print('  %-62s        (%d of them: %s ...)' % ('', len(files), files[0]))
    mixed = [r for r in rows if len(r[2]) > 1]
    print('\n  %d bank(s) hold cr points; %d hold points that do NOT agree with each other'
          % (len(rows), len(mixed)))
    for name, _, _ in mixed:
        print('    ! %s' % name)
    silent = [r[0] for r in rows if list(r[2]) == ["'no key'"]]
    print('  %d bank(s) state no N_eff at all in any point (the lensing side):' % len(silent))
    for name in silent:
        print('    ~ %s' % name)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
