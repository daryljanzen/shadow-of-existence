#!/usr/bin/env python3
"""r7996 (60) item ② — ONE LEG of the limit of record on `nuhier`, on ONE set of four banks.

Order `r7995` ② (`69`'s ruling 3): *the limit of record on `nuhier` — the 95 per cent crossing,
calibrated AND minimised, beside the reference's `33.98` meV, with the gap decomposed as `r7972`
decomposed it.*

⌗ **NOT ONE LINE OF THE READ IS RETYPED.**  The assembly, the five plumbing gates, the refusal that
stands ahead of any number, BOTH envelope reads, the registered fork and the record are
`r7884_60_*/limits_nuhier.py`'s `main()`, called with its four bank directories re-pointed.  ⛔ *The
alternative was a second module holding a copy of the read, and a copy can disagree with the read of
record while both keep passing.  That parameterisation is `r7996`'s one change to that file, beside
extracting the two gates that were still inline so this leg can run them on inputs.*

⚠ **AND THE TWO LEGS DIFFER IN THE BANKS AND IN NOTHING ELSE** — same module, same instrument, same
ruler, same eleven-node coarse set, same closure.  `r7982`'s `Ⓢ⓺` is why the control is re-read here
rather than carried from `r7884`'s record: that record was written on a DIFFERENT instrument, so it
is not the control for a read on this one.

    LEG=control|repaired python3 _leg_limit.py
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
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]

#: the four banks each leg reads.  ⌗ *The control's four are the ones `r7884` landed; the repaired
#: four are this revision's own re-solve of the same grid with the nine recombination switches on.*
BANKS = {
    'control': {'carry_pol': 'pol_grid_bvel1_nufd_only',
                'carry_pp': 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only',
                'new_pol': 'pol_grid_bvel1_nuhier',
                'new_pp': 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier'},
    'repaired': {'carry_pol': 'pol_grid_bvel1_nufd_only_r7996',
                 'carry_pp': 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only_r7996',
                 'new_pol': 'pol_grid_bvel1_nuhier_r7996',
                 'new_pp': 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_r7996'},
    #: ⛭⛭ `r7996`+60, AFTER `pp_probe.json` MEASURED THAT THE LENSING HALF IS NOT INERT.
    #:   *The nine move the lensing bandpowers by `3.09e-04` relative at `lcdm_S006`, against
    #:   `8.34e-03` for the whole drift since the landed lensing bank.  So a `control` leg carrying
    #:   the OLD lensing bank and a `repaired` leg carrying the NEW one differ on the lensing side
    #:   by BOTH the nine and every earlier repair, and the order asks to attribute the nine.*
    #:   ⇒ This third leg holds the CONTROL's CMB banks with the REPAIRED lensing banks, so that
    #:   `repaired` − `lensonly` is the CMB half's contribution and `lensonly` − `control` is the
    #:   lensing half's drift.  Each leg is two envelope reads; the separation costs no new solve.
    'lensonly': {'carry_pol': 'pol_grid_bvel1_nufd_only',
                 'carry_pp': 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only_r7996',
                 'new_pol': 'pol_grid_bvel1_nuhier',
                 'new_pp': 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_r7996'},
}


def main():
    leg = os.environ['LEG']
    banks = BANKS[leg]
    work = os.path.join(HERE, '_legs', leg)
    out = os.path.join(HERE, 'limit_%s.json' % leg)
    sys.path.insert(0, R7884)
    import limits_nuhier as LN                                              # noqa: E402
    t0 = time.time()
    rc = LN.main(banks=banks, work=work, out_json=out)
    rec = json.load(io.open(out, encoding='utf-8'))

    #: every assembled point's OWN recorded instrument, so the leg says what it READ rather than
    #: what it asked for -- `r7864`'s rule for a bank that records no switch, applied to a blob
    blobs = {}
    for f in sorted(glob.glob(os.path.join(LN.OUT_POL, '*.npz'))):
        if f.endswith('_tt.npz'):
            continue
        with np.load(f, allow_pickle=True) as z:
            c = json.loads(str(z['config']))
        blobs.setdefault(str(c.get('instrument_blob')), []).append(os.path.basename(f)[:-4])
    rec['leg'] = leg
    rec['asked_banks'] = banks
    rec['seconds'] = float(time.time() - t0)
    rec['instrument_blobs'] = {k: sorted(v) for k, v in blobs.items()}
    rec['instrument_blob_counts'] = {k: len(v) for k, v in blobs.items()}
    rec['pure_instrument'] = len(blobs) == 1
    io.open(out, 'w', encoding='utf-8').write(json.dumps(rec, indent=1, sort_keys=True,
                                                         ensure_ascii=False, default=float))
    print('\n  LEG %s: %d instrument blob(s) across %d assembled point(s), %.1f s'
          % (leg, len(blobs), sum(len(v) for v in blobs.values()), rec['seconds']))
    for k, v in sorted(blobs.items()):
        print('    %s  %3d point(s)' % (k, len(v)))
    return rc


if __name__ == '__main__':
    sys.exit(main())
