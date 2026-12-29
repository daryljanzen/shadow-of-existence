# -*- coding: utf-8 -*-
"""r8002 (60) Ⓑ① — THE LEG, ASSEMBLED, AND THE MANIFEST THE BANKED `config` CANNOT BE.

** WHY A MANIFEST AT ALL. **  `ACOUSTIC_two_arm.py`'s `_SWITCH_SNAPSHOT` records `instrument_blob`
-- the blob of that file ALONE -- and carries no key for the recombination change (which lives in
`storyboard_receipts/RD_diffusion_direct.py`) and none for `ZREC`.  `r8002`'s own `Ⓐ③` measured the
consequence directly: two `lcdm_S000` solves that differ by `1.999e-03` relative in `TE` carry
BYTE-IDENTICAL `config` records.  ⇒ *So the leg's provenance is written beside it, in the shape
`r7996` used for the solver blob, and the stop below is read off this file rather than off the
banked records.*

** THE TAG SETS ARE NOT RETYPED. **  `NEW_TAGS` and `CARRY_TAGS` are read off `r7884`'s
`limits_nuhier.py` parse tree, because a second spelling of a tag set is how a leg comes to stand
for a grid it is not.

    python3 _leg.py            assemble, write `manifest.json`, print the stop's verdict
"""
import ast
import glob
import hashlib
import io
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
BANK = os.path.join(BW, 'bank')
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
LEG = os.path.join(HERE, '_legs', 'repaired')
ARMS = ('lcdm', 'cr')

#: ⛭ this revision's own re-solves.  ** REPOINTED AT `r8019` (69) ITEM `(65)` `①`, ON `60`'s OWN
#:   ROUTED `⒜` OF `r8018` `⓪ᶜ`, AND THE `cr` HALF IS NO LONGER CARRIED. **  *Until `r8019` the two
#:   `cr` rows named the UNSUFFIXED pre-repair banks while the `lcdm` rows named their `_r8002`
#:   twins, so the leg paired a repaired arm with a carried one -- and `r8018`'s `_leg_sources.py`
#:   measured that `r8002` had in fact solved the `cr` half too: all sixteen tags sit in the
#:   `_r8002` twins at `DNEFF = 0.04437234493939579` on blob `3b163851...`, on BOTH arms.  The four
#:   rows below therefore move to the twins at ZERO solves, which matches the leg's two arms on
#:   `N_eff`, instrument blob and `Y_He`-from-BBN at once.  `carried` is computed from this table
#:   rather than asserted of an arm, and is now false of every row.*
SRC = {
    ('lcdm', 'carry'): 'pol_grid_bvel1_nufd_only_r8002',
    ('lcdm', 'new'): 'pol_grid_bvel1_nuhier_r8002',
    ('cr', 'carry'): 'pol_grid_bvel1_nufd_only_r8002',
    ('cr', 'new'): 'pol_grid_bvel1_nuhier_r8002',
}
PPSRC = {
    ('lcdm', 'carry'): 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only_r8002',
    ('lcdm', 'new'): 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_r8002',
    ('cr', 'carry'): 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only_r8002',
    ('cr', 'new'): 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_r8002',
}


def tag_sets():
    """NEW_TAGS and CARRY_TAGS off `limits_nuhier.py`'s parse tree, never retyped"""
    src = io.open(os.path.join(R7884, 'limits_nuhier.py'), encoding='utf-8').read()
    out = {}
    for node in ast.walk(ast.parse(src)):
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            t = node.targets[0]
            if isinstance(t, ast.Name) and t.id in ('NEW_TAGS', 'CARRY_TAGS'):
                out[t.id] = tuple(ast.literal_eval(node.value))
    if set(out) != {'NEW_TAGS', 'CARRY_TAGS'}:
        raise SystemExit('  ⛔ the tag sets are not two plain assignments any more: %r' % sorted(out))
    return out['NEW_TAGS'], out['CARRY_TAGS']


def sha(path):
    h = hashlib.sha256()
    with io.open(path, 'rb') as fh:
        for blk in iter(lambda: fh.read(1 << 16), b''):
            h.update(blk)
    return h.hexdigest()


def blob(path):
    with io.open(path, 'rb') as fh:
        b = fh.read()
    return hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest()


def main():
    import numpy as np
    new_tags, carry_tags = tag_sets()
    pol_out = os.path.join(LEG, 'pol_full')
    pp_out = os.path.join(LEG, 'pp_full')
    for d in (pol_out, pp_out):
        os.makedirs(d, exist_ok=True)
    rows, missing = [], []
    for arm in ARMS:
        for kind, tags in (('carry', carry_tags), ('new', new_tags)):
            gp = os.path.join(BANK, SRC[(arm, kind)])
            gq = os.path.join(BANK, PPSRC[(arm, kind)])
            for tag in tags:
                for base, src_dir, dst_dir in ((f'{arm}_{tag}.npz', gp, pol_out),
                                               (f'{arm}_{tag}_tt.npz', gp, pol_out),
                                               (f'{arm}_{tag}.json', gq, pp_out)):
                    s = os.path.join(src_dir, base)
                    if not os.path.exists(s):
                        missing.append(os.path.join(os.path.basename(src_dir), base))
                        continue
                    shutil.copy2(s, os.path.join(dst_dir, base))
                    row = dict(arm=arm, tag=tag, kind=kind, file=base,
                               grid=os.path.basename(src_dir), sha256=sha(s),
                               carried=not SRC[(arm, kind)].endswith('_r8002'))
                    if base.endswith('.npz') and not base.endswith('_tt.npz'):
                        z = np.load(s, allow_pickle=True)
                        cfg = json.loads(str(z['config']))
                        row['instrument_blob'] = cfg.get('instrument_blob')
                        row['config_has_zrec'] = ('ZREC' in cfg)
                        row['config_has_recombination_key'] = any(
                            k in cfg for k in ('RECLEV', 'RECALPHA', 'RECGAUSS', 'RECSTART',
                                               'RECNE', 'RECTM', 'RECMH', 'HEMASS', 'HEEVOLVE',
                                               'RBSOLV', 'RBPHYS'))
                    rows.append(row)

    inst = os.path.join(BW, 'ACOUSTIC_two_arm.py')
    solver = os.path.join(ROOT, 'storyboard_receipts', 'RD_diffusion_direct.py')
    lcdm_blobs = sorted({r['instrument_blob'] for r in rows
                         if r['arm'] == 'lcdm' and 'instrument_blob' in r})
    man = dict(
        revision='r8002', node=60, item='① the leg Δ is re-banked on',
        leg=os.path.relpath(LEG, ROOT),
        instrument_blob_live=blob(inst), solver_blob_live=blob(solver),
        epoch='ZREC unset -- the instrument`s own tau = 1 crossing, retired at r8002 ②',
        new_tags=list(new_tags), carry_tags=list(carry_tags),
        sources={'%s/%s' % k: v for k, v in
                 list({('pol', '%s_%s' % k): v for k, v in SRC.items()}.items())
                 + list({('pp', '%s_%s' % k): v for k, v in PPSRC.items()}.items())},
        files=rows, missing=missing,
        lcdm_instrument_blobs=lcdm_blobs,
        #: ⛔ *stated rather than implied: the banked record cannot carry either of these, so the
        #:   leg's own purity claim rests on this file and on the command that wrote it.*
        config_can_state_the_solver=False,
        config_can_state_the_epoch=False,
    )
    with io.open(os.path.join(HERE, 'manifest.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(man, indent=1, sort_keys=True, ensure_ascii=False))

    print('  leg: %d file(s) copied, %d missing' % (len(rows), len(missing)))
    for m in missing[:8]:
        print('    MISSING  %s' % m)
    print('  lcdm instrument blob(s): %s' % ', '.join(lcdm_blobs))
    ok = len(missing) == 0 and len(lcdm_blobs) == 1
    print('\n  %s Ⓢ⓵ — the leg`s `lcdm` half is pure on ONE instrument blob and nothing is missing'
          % ('[PASS]' if ok else '[STOP]'))
    if not ok:
        print('  ⛔ ① IS WITHHELD: a mixed Δ is not Δ on any instrument.')
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
