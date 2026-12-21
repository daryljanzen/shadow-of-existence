# -*- coding: utf-8 -*-
"""r8002 (60) Ⓑ⑤ — THE BANK'S OWN SELF-CONSISTENCY FLOOR, MEASURED RATHER THAN ASSUMED.

Every bound this revision reports -- `Ⓐ③`'s spectrum moves, `Ⓑ④`'s Δ -- is a difference between
two solves.  "Is this difference real" has no answer until the bank's own repeatability is a
NUMBER, so one point is solved a SECOND time on the SAME configuration and the two are compared
bin by bin and multipole by multipole.

⛭ ** THE SECOND SOLVE IS MADE BY THE GENERATOR, NOT BY A HAND-WRITTEN COMMAND. **  The banked
   directory is copied, `lcdm_S000` is deleted from the copy, and `r7870`'s own
   `gen_pol_nufd_only.sh` is pointed at it -- so the second solve takes the same invocation,
   environment and thread pinning as the first.  *A retyped command could differ in a way that
   would be reported as the bank's repeatability.*

⛭ ** AND THE FLOOR IS EXPECTED TO BE ZERO, WHICH IS WHY IT IS WORTH MEASURING. **  The solver is
   deterministic and the threads are pinned, so a nonzero floor would mean something in the chain
   is NOT -- and `Ⓐ③`'s `1.999e-03` relative TE move would have to be read against it.  Either
   answer is a finding; neither is an assumption.

    FLOOR_NPZ=<path> python3 _floor.py          writes `floor.json`
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
BANKED = os.path.join(BW, 'bank', 'pol_grid_bvel1_nufd_only_r8002', 'lcdm_S000.npz')
BANKED_TT = os.path.join(BW, 'bank', 'pol_grid_bvel1_nufd_only_r8002', 'lcdm_S000_tt.npz')
SECOND = os.environ.get('FLOOR_NPZ', '')
SECOND_TT = os.environ.get('FLOOR_NPZ_TT', '')


def rel(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    den = np.maximum(np.abs(a), np.abs(b))
    out = np.zeros_like(den)
    m = den > 0
    out[m] = np.abs(a[m] - b[m]) / den[m]
    return out


def compare(p1, p2, label):
    z1, z2 = np.load(p1), np.load(p2)
    k1, k2 = sorted(z1.files), sorted(z2.files)
    rec = {'label': label, 'a': os.path.basename(p1), 'b': os.path.basename(p2),
           'keys_a': k1, 'keys_b': k2, 'keys_equal': k1 == k2, 'arrays': {}}
    worst, worst_at = 0.0, None
    for k in k1:
        if k not in k2:
            continue
        a, b = np.asarray(z1[k]), np.asarray(z2[k])
        if a.shape != b.shape:
            rec['arrays'][k] = {'shape_a': list(a.shape), 'shape_b': list(b.shape),
                                'shapes_equal': False}
            worst, worst_at = float('inf'), k
            continue
        if a.dtype.kind not in 'fiu':
            rec['arrays'][k] = {'dtype': str(a.dtype),
                                'bytes_identical': bool(a.tobytes() == b.tobytes())}
            continue
        r = rel(a, b)
        bit = bool(np.asarray(a).tobytes() == np.asarray(b).tobytes())
        e = {'n': int(a.size), 'bit_identical': bit, 'max_rel': float(r.max()) if r.size else 0.0,
             'rms_rel': float(np.sqrt(np.mean(r ** 2))) if r.size else 0.0,
             'n_differing': int(np.count_nonzero(a != b))}
        if r.size and r.max() > 0:
            e['at_index'] = int(np.argmax(r))
        rec['arrays'][k] = e
        if e['max_rel'] > worst:
            worst, worst_at = e['max_rel'], k
    rec['worst_max_rel'] = worst
    rec['worst_array'] = worst_at
    rec['all_bit_identical'] = all(v.get('bit_identical', False)
                                   for v in rec['arrays'].values() if 'bit_identical' in v)
    return rec


def main():
    if not SECOND or not os.path.isfile(SECOND):
        print('  ⛔ FLOOR_NPZ is not set to an existing file, so NOTHING is reported.')
        print('     The second solve is made by scratchpad/run_floor8002.sh; point FLOOR_NPZ at')
        print('     its lcdm_S000.npz once it has finished.')
        return 2
    rec = {'revision': 'r8002', 'item': 'Ⓑ⑤ the bank`s self-consistency floor',
           'point': 'lcdm_S000', 'same_configuration': True,
           'second_solve_by': 'r7870_60_*/gen_pol_nufd_only.sh, on a copy with the point deleted'}
    rec['polarisation'] = compare(BANKED, SECOND, 'the polarisation save (POLSAVE)')
    if SECOND_TT and os.path.isfile(SECOND_TT) and os.path.isfile(BANKED_TT):
        rec['temperature'] = compare(BANKED_TT, SECOND_TT, 'the temperature save (SAVE)')

    for key in ('polarisation', 'temperature'):
        r = rec.get(key)
        if not r:
            continue
        print('\n  %s' % r['label'])
        print('  ' + '-' * 100)
        print('    keys equal %s   every array bit-identical %s   worst relative %.6e  (%s)'
              % (r['keys_equal'], r['all_bit_identical'], r['worst_max_rel'], r['worst_array']))
        for k in sorted(r['arrays']):
            e = r['arrays'][k]
            if 'max_rel' not in e:
                print('      %-18s %s' % (k, e))
                continue
            print('      %-18s n %6d   bit-identical %-5s   max rel %.6e   rms %.6e   differing %d'
                  % (k, e['n'], e['bit_identical'], e['max_rel'], e['rms_rel'], e['n_differing']))

    floor = max(r['worst_max_rel'] for r in
                (rec.get('polarisation'), rec.get('temperature')) if r)
    rec['floor_max_rel'] = float(floor)
    print('\n  ⇒ THE FLOOR IS %.6e RELATIVE, on this point, this configuration, this machine.'
          % floor)
    #: Ⓐ③'s worst move, for the reading the floor exists to license
    print('    Ⓐ③`s worst spectrum move was 1.999352e-03 relative (TE, ell 1588), which is %s'
          % ('ABOVE this floor by %.3e' % (1.999352e-03 - floor) if floor < 1.999352e-03
             else 'NOT above this floor -- the move is not resolved'))
    rec['A3_worst_move_rel'] = 1.999352e-03
    rec['A3_resolved_above_floor'] = bool(floor < 1.999352e-03)
    with io.open(os.path.join(HERE, 'floor.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
