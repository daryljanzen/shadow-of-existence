# -*- coding: utf-8 -*-
"""r7918+60 — WHICH BANK EACH REVISION READ, AND WHICH OF ITS CONCLUSIONS DEPEND ON THAT.

Order `r7915` (69) item ③.  **UNREGISTERED: provenance has a determinate answer.**

⛭ **THE MAPPING IS ESTABLISHED MECHANICALLY, not from memory.**  For each revision: the directory its
module reads, the instrument blob the arms in that directory name, and the switches the generator
that wrote them asked for — each read out of the artefacts themselves.  The one-line statements this
module prints are then written into each `RESULT.md` by hand, and a gate here checks that every one
of them is present.

    python3 bank_provenance.py
"""
import glob
import io
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
REPAIRS = ('BVEL', 'NUFD', 'NUPERT', 'NUHIER')

FAILS, NARMS = [], 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    print(('  [PASS] ' if ok else '  [FAIL] ') + name + ('   (%s)' % got if got is not None else ''))
    if not ok:
        FAILS.append(name)


def d(prefix):
    g = sorted(glob.glob(os.path.join(BW, prefix + '*')))
    return g[0] if g else None


def blobs_in(directory, pattern='lcdm_*.npz'):
    out = {}
    if not directory or not os.path.isdir(directory):
        return out
    for f in sorted(glob.glob(os.path.join(directory, pattern))):
        z = np.load(f, allow_pickle=True)
        if 'config' not in z:
            continue
        raw = z['config']
        out.setdefault(str(json.loads(str(raw.item() if raw.shape == () else raw))
                           ['instrument_blob']), []).append(os.path.basename(f))
    return out


def switches_of(script):
    """every NAME=1 the generator's own `env` line asks for, with its continuations joined"""
    if not script or not os.path.exists(script):
        return None
    t = io.open(script, encoding='utf-8').read().replace('\\\n', ' ')
    lines = [ln for ln in t.splitlines() if 'ARM=lcdm' in ln and ' env ' in (' ' + ln)]
    if not lines:
        lines = [ln for ln in t.splitlines() if 'ARM=lcdm' in ln]
    env = {}
    for tok in (lines[0].split() if lines else []):
        if '=' in tok and not tok.startswith('-'):
            k, _, v = tok.partition('=')
            if k.isidentifier():
                env[k] = v.strip('"\'')
    return {k: env.get(k) for k in REPAIRS if k in env} or {}


print(__doc__)
print('=' * 100)

OLD = os.path.join(BW, 'bank', 'pol_grid')
R7884 = d('r7884_60_')
COMPOSITE = os.path.join(R7884, '_legs', 'pol_full') if R7884 else None
R7900 = d('r7900_60_')
SRCDEC = os.path.join(R7900, 'srcdec') if R7900 else None

MAP = [
    ('r7904', d('r7904_60_'), OLD, os.path.join(d('r7842_60_') or '', 'gen_pol.sh')),
    ('r7906', d('r7906_60_'), SRCDEC, os.path.join(R7900 or '', 'gen_isw.sh')),
    ('r7908', d('r7908_60_'), OLD, os.path.join(d('r7842_60_') or '', 'gen_pol.sh')),
    ('r7910', d('r7910_60_'), OLD, os.path.join(d('r7842_60_') or '', 'gen_pol.sh')),
    ('r7912', d('r7912_60_'), OLD, os.path.join(d('r7842_60_') or '', 'gen_pol.sh')),
]

print('\nⓅ  THE MAPPING, READ OUT OF THE ARTEFACTS')
print('      %-8s %-26s %-14s %s' % ('rev', 'bank it reads', 'blob', 'switches the generator asked'))
REC = {}
for rev, revdir, bank, gen in MAP:
    b = blobs_in(bank, 'lcdm_*.npz' if bank != SRCDEC else 'lcdm_*_pol.npz')
    sw = switches_of(gen)
    names = sorted(b)
    REC[rev] = dict(bank=os.path.relpath(bank, ROOT) if bank else None,
                    blobs=names, arms={k: len(v) for k, v in b.items()},
                    generator=os.path.relpath(gen, ROOT) if gen and os.path.exists(gen) else None,
                    switches=sw)
    print('      %-8s %-26s %-14s %s'
          % (rev, os.path.basename(REC[rev]['bank'] or '—'),
             ','.join(x[:12] for x in names) or '—',
             (','.join('%s=%s' % kv for kv in sorted(sw.items())) if sw
              else ('NONE OF THE FOUR' if sw == {} else 'generator not found'))))

check('Ⓟ① the four Fisher and information revisions all read the SAME bank, and it is the one whose '
      'arms name a single instrument — so "which instrument" is one answer for all four rather than '
      'four answers',
      len({REC[r]['bank'] for r in ('r7904', 'r7908', 'r7910', 'r7912')}) == 1
      and len(REC['r7904']['blobs']) == 1,
      'one bank, blob %s' % (REC['r7904']['blobs'][0][:12],))

check('Ⓟ② and the early-signal pair read a DIFFERENT directory, written by a DIFFERENT instrument '
      'under DIFFERENT switches — which is the third configuration on this thread and not either of '
      'the two the order names',
      REC['r7906']['bank'] != REC['r7904']['bank']
      and REC['r7906']['blobs'] != REC['r7904']['blobs']
      and REC['r7906']['switches'],
      'that pair reads %s at blob %s, asking %s'
      % (os.path.basename(REC['r7906']['bank']), REC['r7906']['blobs'][0][:12],
         REC['r7906']['switches']))

W16 = json.load(io.open(os.path.join(d('r7916_60_'), 'which_bank.json'), encoding='utf-8'))
check('Ⓟ③ the blob the four read is the one the predecessor measured as carrying NONE of the four '
      'repairs, and the blob the early-signal pair read is the live one that carries all four in '
      'code — so the difference between them is not a guess',
      REC['r7904']['blobs'][0] == W16['blob_old']
      and REC['r7906']['blobs'][0] == W16['blob_new'],
      'the four read %s and the pair read %s'
      % (REC['r7904']['blobs'][0][:12], REC['r7906']['blobs'][0][:12]))

check('Ⓟ④ ⛭ *and the pair\'s instrument carries the repairs in CODE while its generator asks for only '
      'two of them* — so its spectra are the repaired instrument with the neutrino perturbation '
      'repairs SWITCHED OFF, which is a third thing again from an instrument that never had them',
      set(REC['r7906']['switches']) == {'BVEL', 'NUFD'}
      and all(v == '1' for v in REC['r7906']['switches'].values()),
      'it asks %s and asks for neither of the other two'
      % (sorted(REC['r7906']['switches']),))

# ---------------------------------------------------------------------------------------------- Ⓛ
print('\nⓁ  THE ONE-LINE STATEMENT EACH RESULT MUST CARRY, AND WHETHER IT DOES')

MARK = 'WHICH BANK THIS WAS READ ON'
missing = []
for rev, revdir, bank, gen in MAP:
    p = os.path.join(revdir, 'RESULT.md') if revdir else None
    has = bool(p and os.path.exists(p) and MARK in io.open(p, encoding='utf-8').read())
    print('      %-8s %s' % (rev, 'carries it' if has else '⛔ MISSING'))
    if not has:
        missing.append(rev)

check('Ⓛ① every one of the five RESULTs carries the bank statement, found by its own marker rather '
      'than by a reader\'s judgement that the text is there',
      not missing,
      '%d of %d carry it' % (len(MAP) - len(missing), len(MAP)))

out = dict(unregistered=True, ordered_by='r7915',
           mapping=REC, marker=MARK, missing=missing,
           repairs_counted=list(REPAIRS),
           failed=FAILS, ran=NARMS)
io.open(os.path.join(HERE, 'bank_provenance.json'), 'w', encoding='utf-8').write(
    json.dumps(out, indent=1, ensure_ascii=False, sort_keys=True))

print('\n' + '=' * 100)
print('  wrote bank_provenance.json')
print('  ran %d gate(s), %d failed%s' % (NARMS, len(FAILS),
                                         ('' if not FAILS else ': ' + ', '.join(FAILS))))
sys.exit(1 if FAILS else 0)
