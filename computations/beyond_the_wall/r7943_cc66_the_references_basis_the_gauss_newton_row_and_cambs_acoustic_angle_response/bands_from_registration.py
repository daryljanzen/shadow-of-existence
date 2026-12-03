# -*- coding: utf-8 -*-
"""r7943+cc66 — ㉝: THE REGISTERED BANDS, BANKED FROM `PREDICTION.md` ITSELF.

⛭ **A BAND QUOTED FROM MEMORY IS NOT A REGISTRATION.**  `check_figures_pinned` is right to object
to a receipt printing "the registered 0.05" with nothing behind it: a figure a citing sentence
prints has to fail the receipt when it is wrong, and a literal retyped into the receipt cannot.
So the bands are PARSED OUT OF THE REGISTRATION DOCUMENT -- the file committed alone at `cab443d49`
before a line of the computation existed -- and banked with the sentence each was read from.  If
the registration said something else, this record says so and the receipt's pins move with it.

⌗ *This takes no CAMB solve.  It reads one file.*
"""
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PRED = os.path.join(HERE, 'PREDICTION.md')

#: each band: the key, the regex that must match exactly once in PREDICTION.md, and the group
WANT = (
    ('gn_step_band', r'moves `corr\(\u03a3, H0\)` by less than\s+`([0-9.]+)`', 1),
    ('gn_value_band', r'agrees in VALUE within `([0-9.]+)` on all five', 1),
    ('theta_step_pct', r'moves `d\u03b8_\*/d\u03a3` by less than `([0-9.]+)` per cent', 1),
    ('hold_gap_pct', r'MAGNITUDE by more than `([0-9.]+)` per cent', 1),
    ('basis_tol', r'Registered band: both to within `([0-9e.-]+)`', 1),
    ('omegac_float_tol', r'`\u03c9_c` differs\s+between the two sums by more than `([0-9e.-]+)`', 1),
    ('thetastar_float_tol',
     r'`\u03b8_\*` differs between the two sums by more than `([0-9e.-]+)`', 1),
    ('onu_fixed_point_tol', r'a THIRD pass moves `omnuh2` by less than\s+`([0-9e.-]+)`', 1),
)


def main():
    text = io.open(PRED, encoding='utf-8').read()
    out, bad = {}, []
    for key, pat, grp in WANT:
        hits = re.findall(pat, text)
        if len(hits) != 1:
            bad.append('%s: %d match(es) for %r' % (key, len(hits), pat))
            continue
        out[key] = float(hits[0])
    print()
    print('  r7943+cc66 ㉝ — THE REGISTERED BANDS, PARSED OUT OF PREDICTION.md')
    print('  ' + '=' * 102)
    for k, v in sorted(out.items()):
        print('    %-22s %s' % (k, repr(v)))
    if bad:
        print()
        for b in bad:
            print('  ⛔ %s' % b)
        print('  ⇒ the registration does not say what this banker expected, so NOTHING is banked')
        return 1
    rec = dict(source='PREDICTION.md', registered_at='cab443d49', bands=out)
    path = os.path.join(HERE, 'bands.json')
    with io.open(path, 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True))
    print()
    print('  all %d band(s) read exactly once each from the registration' % len(out))
    print('  wrote %s' % path)
    return 0


if __name__ == '__main__':
    sys.exit(main())
