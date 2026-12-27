#!/usr/bin/env python3
"""r8018 (60) item 0, third half -- the repaired leg's cr arm reads the PRE-REPAIR banks, and a
matched cr point for every tag it needs ALREADY EXISTS in a tracked bank.

⛔ NO SOLVES. Reads `r8002`'s own `_leg.py` source table and the tracked banks.

WHAT THIS SETTLES. cc66's "repaired leg, cr" is not a bank: it is
`r8002_60_*/_legs/repaired/pol_full/cr_S030.npz`, a file the leg assembly COPIES. `_leg.py`'s
own `SRC`/`PPSRC` tables send the cr arm to the UNSUFFIXED banks and the lcdm arm to the
`_r8002` ones, and its own row field says `carried=(arm == 'cr')`. So the cr arm of the leg is
the pre-repair arm by the leg's own declaration -- carried, never re-solved into the leg.
But r8002 DID solve the cr half: `pol_grid_bvel1_nufd_only_r8002` and
`pol_grid_bvel1_nuhier_r8002` hold a cr point for EVERY tag the leg needs, at
`DNEFF = 0.04437234493939579` on the same instrument blob as the lcdm arm. The leg was never
repointed at them. That is where the mismatch cc66 measured lives: in a source table, not in a
missing solve.
"""
import ast
import glob
import io
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.join(HERE, '..')
BANK = os.path.join(BW, 'bank')

COSMO = ('ARM', 'CRH0', 'CROM', 'WBH2', 'NS', 'MNU', 'BVEL', 'NUFD',
         'HIER', 'LMAXL', 'LSTEP', 'ZSTART', 'LEAFGEOM', 'LEAFSCALES')
# ⛭ `NUHIER` is NOT in COSMO, and the exclusion is asserted below rather than assumed: the old
#   banks record `None` and the new ones `False`, which are the same state of the hierarchy
#   switch written two ways. The test that it is a RECORDING change and not a physics change is
#   that the lcdm arm of the SAME pair -- the arm the leg already reads from `_r8002` -- shows
#   the identical None -> False shift. `check_nuhier_is_a_recording_change` fails if it does not.
MATCHED_DNEFF = 0.04437234493939579


def literal(path, names):
    """Lift named literal assignments off a parse tree -- never retyped."""
    out = {}
    tree = ast.parse(io.open(path, encoding='utf-8').read())
    for node in ast.walk(tree):
        if not isinstance(node, ast.Assign):
            continue
        for t in node.targets:
            if isinstance(t, ast.Name) and t.id in names:
                try:
                    out[t.id] = ast.literal_eval(node.value)
                except (ValueError, SyntaxError):
                    pass
    return out


def pol_cfg(bank, tag):
    f = os.path.join(BANK, bank, 'cr_%s.npz' % tag)
    if not os.path.exists(f):
        return None
    return json.loads(str(np.load(f, allow_pickle=True)['config']))


def main():
    leg = os.path.join(glob.glob(os.path.join(BW, 'r8002_60_*'))[0], '_leg.py')
    src = literal(leg, {'SRC', 'PPSRC'})
    tags = literal(os.path.join(glob.glob(os.path.join(BW, 'r7884_60_*'))[0], 'limits_nuhier.py'),
                   {'NEW_TAGS', 'CARRY_TAGS'})

    print('\n  -- the leg\'s own source table, per arm ' + '-' * 46)
    for key in ('SRC', 'PPSRC'):
        for (arm, kind), bank in sorted(src[key].items()):
            print('    %-6s %-5s %-6s -> %s' % (key, arm, kind, bank))

    print('\n  -- a matched cr point for every tag the leg needs ' + '-' * 34)
    rows, unmatched, differs, vacuous = [], [], [], set()
    for kind, keys in (('carry', tags['CARRY_TAGS']), ('new', tags['NEW_TAGS'])):
        old = src['SRC'][('cr', kind)]
        new = old + '_r8002'
        for tag in keys:
            a, b = pol_cfg(old, tag), pol_cfg(new, tag)
            if b is None:
                unmatched.append((kind, tag))
                continue
            dn = b.get('DNEFF')
            ok = dn is not None and abs(float(dn) - MATCHED_DNEFF) < 5e-17
            # ⛭ compare only keys the record actually CARRIES, and count the rest as vacuous
            #   rather than as agreement: `CRH0`, `CROM`, `WBH2`, `NS`, `HIER`, `LSTEP` are ABSENT
            #   from every polarisation config, so a bare equality test on them compares None
            #   with None and asserts nothing. The four stepped parameters are exactly the absent
            #   ones; ⒡ below witnesses them on the lensing twin, which does record them.
            present = [k for k in COSMO if k in b]
            vacuous.update(k for k in COSMO if k not in b)
            bad = [k for k in present if (a or {}).get(k) != b.get(k)]
            if bad:
                differs.append((tag, bad))
            rows.append((kind, tag, ok, b.get('instrument_blob'), bad))
    for kind, tag, ok, blob, bad in rows:
        print('    %-5s cr_%-5s matched=%-5s blob=%s%s'
              % (kind, tag, ok, str(blob)[:8], ('  COSMOLOGY DIFFERS: %s' % bad) if bad else ''))

    # ⛭ the asserted exclusion: the same None -> False shift on the arm the leg already uses
    shifts = []
    for kind, keys in (('carry', tags['CARRY_TAGS']), ('new', tags['NEW_TAGS'])):
        bank_old = src['SRC'][('cr', kind)]
        for tag in keys:
            for arm in ('cr', 'lcdm'):
                fo = os.path.join(BANK, bank_old, '%s_%s.npz' % (arm, tag))
                fn = os.path.join(BANK, bank_old + '_r8002', '%s_%s.npz' % (arm, tag))
                if not (os.path.exists(fo) and os.path.exists(fn)):
                    continue
                co = json.loads(str(np.load(fo, allow_pickle=True)['config']))
                cn = json.loads(str(np.load(fn, allow_pickle=True)['config']))
                shifts.append((arm, tag, co.get('NUHIER'), cn.get('NUHIER')))
    cr_sh = sorted({(repr(o), repr(n)) for a, _, o, n in shifts if a == 'cr'})
    lc_sh = sorted({(repr(o), repr(n)) for a, _, o, n in shifts if a == 'lcdm'})
    print('\n  -- NUHIER, the one key that moved, on BOTH arms ' + '-' * 37)
    print('    cr   records %s' % (cr_sh,))
    print('    lcdm records %s   <- the arm the leg already reads from _r8002' % (lc_sh,))
    print('    check_nuhier_is_a_recording_change: %s'
          % ('PASS -- both arms shift the same way, so it is not the cr arm\'s physics'
             if cr_sh == lc_sh else 'FAIL -- the arms shift differently, so it IS content'))

    print('\n  %d tag(s) the leg needs have NO matched cr point: %s'
          % (len(unmatched), unmatched or 'none'))
    print('  %d tag(s) differ on the cosmology keys the record CARRIES: %s'
          % (len(differs), differs or 'none'))
    print('  %d cosmology key(s) are ABSENT from the polarisation record, so untestable there: %s'
          % (len(vacuous), sorted(vacuous)))
    print('  %d of %d matched cr points carry DNEFF = %.17g'
          % (sum(1 for r in rows if r[2]), len(rows), MATCHED_DNEFF))

    # the lensing twin, which records no DNEFF key at all and is matched by blob instead
    print('\n  -- the lensing twin, matched by instrument blob ' + '-' * 37)
    miss = []
    for kind, keys in (('carry', tags['CARRY_TAGS']), ('new', tags['NEW_TAGS'])):
        new = src['PPSRC'][('cr', kind)] + '_r8002'
        for tag in keys:
            f = os.path.join(BANK, new, 'cr_%s.json' % tag)
            if not os.path.exists(f):
                miss.append((kind, tag))
                continue
            j = json.load(open(f))
            print('    %-5s cr_%-5s blob=%s' % (kind, tag, str(j.get('instrument_blob'))[:8]))
    print('\n  %d lensing tag(s) missing from the matched banks: %s' % (len(miss), miss or 'none'))

    # ⒡ the four stepped parameters, witnessed where they ARE recorded: the lensing twin
    print('\n  -- the eight directions read off the lensing twin\'s own switches ' + '-' * 21)
    centre = dict(CRH0=68.570730, CROM=0.291246, WBH2=0.021643, NS=1.015066)
    step = dict(CRH0=2.0, CROM=0.0150, WBH2=0.0008, NS=0.020)
    axis = dict(H0p=('CRH0', +1), H0m=('CRH0', -1), OMp=('CROM', +1), OMm=('CROM', -1),
                WBp=('WBH2', +1), WBm=('WBH2', -1), NSp=('NS', +1), NSm=('NS', -1))
    bank = src['PPSRC'][('cr', 'carry')] + '_r8002'
    wrong = []
    for tag, (key, sign) in sorted(axis.items()):
        j = json.load(open(os.path.join(BANK, bank, 'cr_%s.json' % tag)))
        sw = j['switches']
        got = {k: float(sw[k]) for k in centre}
        want = dict(centre)
        want[key] = centre[key] + sign * step[key]
        off = {k: got[k] - want[k] for k in centre if abs(got[k] - want[k]) > 1e-9}
        if off:
            wrong.append((tag, off))
        print('    cr_%-4s %-5s %+d step  %s' % (tag, key, sign,
              'at the stepped point' if not off else 'OFF: %s' % off))
    print('\n  %d direction(s) are not at exactly one grid step: %s' % (len(wrong), wrong or 'none'))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
