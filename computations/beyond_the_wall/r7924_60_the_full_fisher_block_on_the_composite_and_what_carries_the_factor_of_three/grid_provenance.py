# -*- coding: utf-8 -*-
"""r7924+60 — WHERE THE LIMIT's ASSEMBLED LENSING GRID CAME FROM, FILE BY FILE, BY HASH.

This is the half of the provenance that cannot live in a receipt: the assembled grid is derived data
`.gitignore` excludes, so a clone has none of it.  The mapping is measured HERE, where the data is,
and written to a record; the receipt then verifies the TRACKED side of that record — that each named
bank really does hold a file of the recorded hash — which is a claim about bytes a clone has.

    python3 grid_provenance.py
"""
import glob
import hashlib
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
PPF = os.path.join(glob.glob(os.path.join(BW, 'r7884_60_*'))[0], '_legs', 'pp_full')
BANKS = sorted(glob.glob(os.path.join(BW, 'bank', 'phiphi_grid*')))


def sha(p):
    return hashlib.sha256(io.open(p, 'rb').read()).hexdigest()


print(__doc__)
print('=' * 100)
if not os.path.isdir(PPF):
    raise SystemExit('  ⛔ the assembled grid is not on this disk, so there is nothing to map')

OUT, UNMATCHED = {}, []
for f in sorted(os.listdir(PPF)):
    if not f.endswith('.json'):
        continue
    h = sha(os.path.join(PPF, f))
    src = sorted(os.path.basename(b) for b in BANKS
                 if os.path.exists(os.path.join(b, f)) and sha(os.path.join(b, f)) == h)
    OUT[f] = dict(sha256=h, tracked_banks=src)
    if not src:
        UNMATCHED.append(f)
    print('      %-20s %s  <- %s' % (f, h[:12], ', '.join(src) if src else 'NO TRACKED MATCH'))

print('\n      %d file(s) mapped, %d with no tracked match: %s'
      % (len(OUT), len(UNMATCHED), ', '.join(UNMATCHED) if UNMATCHED else 'none'))
json.dump(dict(assembled=os.path.relpath(PPF, os.path.dirname(BW)), files=OUT,
               unmatched=UNMATCHED,
               banks_searched=[os.path.basename(b) for b in BANKS]),
          io.open(os.path.join(HERE, 'grid_provenance.json'), 'w', encoding='utf-8'),
          indent=1, sort_keys=True, ensure_ascii=False)
print('      ⇒ written to grid_provenance.json')
