# -*- coding: utf-8 -*-
"""r8019+cc66 (65) ① -- WHAT THE REPOINTED LEG IS, READ OFF THE TRACKED BANKS ITS OWN SOURCE TABLE
NOW NAMES, AND NOT OFF THE LEG DIRECTORY (WHICH IS GITIGNORED AND SO CANNOT BE EVIDENCE IN CI).

COMPUTES: nothing.  No Boltzmann system is solved, nothing is interpolated and no comparison of
spectra is formed.  This reader resolves `r8002_60_*/_leg.py`'s own `SRC` and `PPSRC` tables off its
PARSE TREE -- never retyped, for the reason that file states about its tag sets -- and reads the
`config` blob of every tag those tables name, out of the tracked grids under `bank/`.

    python3 _legnow.py            write `leg_now.json`
"""
import ast
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
BANK = os.path.join(BW, 'bank')
R8002 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
ARMS = ('lcdm', 'cr')
MATCHED = 0.04437234493939579


def _assigns(path, names):
    """the named module-level assignments, off the parse tree rather than retyped"""
    src = io.open(path, encoding='utf-8').read()
    out = {}
    for node in ast.walk(ast.parse(src)):
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            t = node.targets[0]
            if isinstance(t, ast.Name) and t.id in names:
                out[t.id] = ast.literal_eval(node.value)
    if set(out) != set(names):
        raise SystemExit('  the assignments are not plain literals any more: %r' % sorted(out))
    return out


def main():
    import numpy as np
    leg = _assigns(os.path.join(R8002, '_leg.py'), ('SRC', 'PPSRC'))
    tags = _assigns(os.path.join(R7884, 'limits_nuhier.py'), ('NEW_TAGS', 'CARRY_TAGS'))
    src = {'%s|%s' % k: v for k, v in leg['SRC'].items()}
    ppsrc = {'%s|%s' % k: v for k, v in leg['PPSRC'].items()}

    rows, missing = [], []
    for arm in ARMS:
        for kind, tt in (('carry', tags['CARRY_TAGS']), ('new', tags['NEW_TAGS'])):
            grid = leg['SRC'][(arm, kind)]
            for tag in tt:
                p = os.path.join(BANK, grid, '%s_%s.npz' % (arm, tag))
                if not os.path.exists(p):
                    missing.append(os.path.join(grid, '%s_%s.npz' % (arm, tag)))
                    continue
                cfg = json.loads(str(np.load(p, allow_pickle=True)['config'].item()))
                rows.append(dict(arm=arm, kind=kind, tag=tag, grid=grid,
                                 DNEFF=cfg.get('DNEFF'), YHE=cfg.get('YHE'),
                                 NUHIER=cfg.get('NUHIER'),
                                 instrument_blob=cfg.get('instrument_blob')))
    pp_missing = [os.path.join(leg['PPSRC'][(arm, kind)], '%s_%s.json' % (arm, tag))
                  for arm in ARMS
                  for kind, tt in (('carry', tags['CARRY_TAGS']), ('new', tags['NEW_TAGS']))
                  for tag in tt
                  if not os.path.exists(os.path.join(BANK, leg['PPSRC'][(arm, kind)],
                                                     '%s_%s.json' % (arm, tag)))]

    def _set(arm, key):
        return sorted({repr(r[key]) for r in rows if r['arm'] == arm})

    dneff = {a: sorted({r['DNEFF'] for r in rows if r['arm'] == a}, key=repr) for a in ARMS}
    blobs = {a: sorted({r['instrument_blob'] for r in rows if r['arm'] == a}) for a in ARMS}
    yhe = {a: sorted({r['YHE'] for r in rows if r['arm'] == a}, key=repr) for a in ARMS}
    out = dict(
        revision='r8019', node='cc66', item='(65) ① the repointed leg, read off its own source table',
        sources_pol=src, sources_pp=ppsrc,
        every_source_is_an_r8002_twin=all(v.endswith('_r8002') for v in
                                          list(src.values()) + list(ppsrc.values())),
        n_tags=len(tags['CARRY_TAGS']) + len(tags['NEW_TAGS']),
        carry_tags=list(tags['CARRY_TAGS']), new_tags=list(tags['NEW_TAGS']),
        n_points=len(rows), missing_pol=missing, missing_pp=pp_missing,
        dneff_by_arm={a: [None if x is None else float(x) for x in dneff[a]] for a in ARMS},
        blob_by_arm=blobs, yhe_by_arm={a: yhe[a] for a in ARMS},
        matched_dneff=MATCHED,
        #: ⛭ the three things the split was: `N_eff`, the instrument blob and `Y_He`.  The first two
        #:   are now identical across the arms; `Y_He` is NOT, and must not be: it is BBN-consistent
        #:   per the point's own omega_b, and the two arms' centres sit at different omega_b.
        arms_split_on_dneff=sorted(dneff['lcdm'], key=repr) != sorted(dneff['cr'], key=repr),
        arms_split_on_blob=blobs['lcdm'] != blobs['cr'],
        all_points_at_matched_dneff=all(r['DNEFF'] is not None
                                        and abs(float(r['DNEFF']) - MATCHED) < 5.0e-17
                                        for r in rows),
        one_blob_over_both_arms=len({r['instrument_blob'] for r in rows}) == 1,
        yhe_is_per_omega_b=len(set(yhe['lcdm'])) > 1 and len(set(yhe['cr'])) > 1,
        points=rows,
    )
    with io.open(os.path.join(HERE, 'leg_now.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
    print('  %d point(s) over %d tag(s) and %d arm(s); %d missing pol, %d missing pp'
          % (len(rows), out['n_tags'], len(ARMS), len(missing), len(pp_missing)))
    print('  every source an _r8002 twin: %s' % out['every_source_is_an_r8002_twin'])
    print('  DNEFF by arm: %s' % out['dneff_by_arm'])
    print('  one blob over both arms: %s   split on DNEFF: %s   split on blob: %s'
          % (out['one_blob_over_both_arms'], out['arms_split_on_dneff'], out['arms_split_on_blob']))
    print('  YHe by arm (BBN per omega_b, so NOT one value): %s' % out['yhe_by_arm'])
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
