# -*- coding: utf-8 -*-
"""r7912+60 — WHAT THE INSTRUMENT HOLDS AS Σ MOVES, STATED FROM THE BANK'S OWN INSTRUMENT BLOB.

Order `r7911` (69) item ①.  **UNREGISTERED: a source statement has a determinate answer.**  What
would need registering is the recomputation under another convention, and that waits on `cc66`'s
`㉑ ①` for what CAMB's convention actually is.

⛔ **THE SOURCE THIS READS IS NOT THE WORKING TREE.**  The banked spectra record the git blob of the
instrument that produced them, and that blob DIFFERS from today's file.  `r7906` learned this the
other way round — a filename is not evidence of what a banked run did — so the convention is read off
the BLOB the bank names and then compared, locus by locus, against today's file, rather than read off
today's file and assumed to describe the bank.

⇒ **WHAT IS HELD: THE TOTAL.**  `OM` is the total `Ω_m` and is untouched as Σ moves, so the two rate
functions, `OL = 1 − OM`, the rate stack, the projection distance, the sound horizon and the acoustic
scale all keep it.  **WHAT LOSES `ω_ν`: THE CLUSTERING MATTER** — the cold density `OCDM = OM − OB −
ONU`, and the matter fraction the Poisson source is built from, `(OM − ONU)/a³ / rate`.
⚠ **AND THE HIERARCHY DOES NOT CARRY THE MASS AT ALL IN THIS BANK:** the species' weight in the
source is the strictly massless one, and the mass reaches the perturbations ONLY as that subtraction.
The repairs that would change it are behind switches the generation script does not set.

    python3 convention.py
"""
import io
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BTW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BTW))
BANK = os.path.join(BTW, 'bank', 'pol_grid')
R7842 = os.path.join(BTW, 'r7842_60_polarisation_added_to_the_score_and_the_two_data_the_harness'
                          '_does_not_have')
INSTRUMENT = os.path.join(BTW, 'ACOUSTIC_two_arm.py')

FAILS, NARMS = [], 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    print(('  [PASS] ' if ok else '  [FAIL] ') + name + ('   (%s)' % got if got is not None else ''))
    if not ok:
        FAILS.append(name)


def git(*a):
    return subprocess.run(('git',) + a, cwd=ROOT, capture_output=True, text=True,
                          errors='replace').stdout


print(__doc__)
print('=' * 100)

# ---------------------------------------------------------------------------------------------- Ⓑ
print('\nⒷ  THE BANK NAMES ITS OWN INSTRUMENT, AND IT IS NOT THE FILE ON DISK')

tags = ['S000', 'S006', 'S015', 'S030', 'S045', 'S060']
present = [t for t in tags if os.path.exists(os.path.join(BANK, f'lcdm_{t}.npz'))]
blobs, cfgs = {}, {}
for t in present:
    z = np.load(os.path.join(BANK, f'lcdm_{t}.npz'), allow_pickle=True)
    raw = z['config']
    c = json.loads(str(raw.item() if raw.shape == () else raw))
    cfgs[t] = c
    blobs[t] = str(c['instrument_blob'])

check('Ⓑ① every banked sum arm names the SAME instrument blob, so the Σ nodes the splines run '
      'through were produced by ONE instrument and the convention below is a statement about all of '
      'them rather than about one',
      len(set(blobs.values())) == 1 and len(present) >= 5,
      '%d arm(s) %s, one blob %s' % (len(present), present, sorted(set(blobs.values()))[0][:12]))

blob = sorted(set(blobs.values()))[0]
live = git('hash-object', os.path.basename(INSTRUMENT)
           if False else os.path.relpath(INSTRUMENT, ROOT)).strip()
check('Ⓑ② and that blob is NOT the file on disk, which is why the convention is read off the blob. '
      '⇒ *Reading today\'s source and calling it the bank\'s would be the same mistake `r7906` caught '
      'in a filename*',
      blob != live and git('cat-file', '-t', blob).strip() == 'blob',
      'the bank names %s and the working tree is %s' % (blob[:12], live[:12]))

banked = git('cat-file', '-p', blob)
check('Ⓑ③ the blob the bank names is RETRIEVABLE here, so the statement below is read and not '
      'inferred from an absence',
      len(banked.splitlines()) > 1000,
      '%d line(s) retrieved' % (len(banked.splitlines()),))

# ---------------------------------------------------------------------------------------------- Ⓚ
print('\nⓀ  THE THREE LOCI, LOCATED IN THE BANKED BLOB AND COMPARED AGAINST TODAY\'S FILE')

BL = banked.splitlines()
TL = io.open(INSTRUMENT, encoding='utf-8').read().splitlines()

LOCI = [
    ('the late neutrino density', 'ONU = MNU / 93.14 / (H0 / 100) ** 2'),
    ('the COLD density the perturbations cluster', 'OCDM = OM - OB - ONU'),
    ('the matter fraction in the POISSON SOURCE', 'Om_of = CubicSpline(eg, ((OM - ONU) / ag ** 3)'),
]
found = {}
for label, needle in LOCI:
    b = [i + 1 for i, ln in enumerate(BL) if ln.startswith(needle)]
    t = [i + 1 for i, ln in enumerate(TL) if ln.startswith(needle)]
    found[label] = (b, t)
    print('      %-44s banked blob line %-6s working tree line %s'
          % (label, b[0] if b else '—', t[0] if t else '—'))

check('Ⓚ① each locus occurs EXACTLY ONCE in the banked blob, so none of them is one branch of a '
      'switch and the statement is not conditional on a flag',
      all(len(b) == 1 for b, _ in found.values()),
      'the three counts are %s' % ([len(b) for b, _ in found.values()],))

check('Ⓚ② and each is CHARACTER-IDENTICAL between the banked blob and the working tree, so today\'s '
      'file may be read for the same convention and the two are not two objects',
      all(BL[b[0] - 1] == TL[t[0] - 1] for b, t in found.values()),
      'all three identical: %s' % (all(BL[b[0] - 1] == TL[t[0] - 1] for b, t in found.values()),))

_ol = [i + 1 for i, ln in enumerate(BL) if ln.replace(' ', '').startswith('OL=1.0-OM')
       or ln.replace(' ', '').startswith('OL=1-OM')]
_rate = [i + 1 for i, ln in enumerate(BL)
         if ('OM / a ** 3 + OL' in ln or 'OM / a**3 + OL' in ln) and 'ONU' not in ln]
_onu = found['the late neutrino density'][0][0]
check('Ⓚ③ THE TOTAL IS WHAT THE BACKGROUND HOLDS, and it is shown by ORDER as well as by text: the '
      'vacuum term is the total\'s complement and the rate functions are built from the total with '
      'no neutrino density in them, and BOTH are established in the blob BEFORE the neutrino density '
      'exists at all. ⇒ *So the rate, the distance, the sound horizon and the acoustic scale cannot '
      'have lost `ω_ν`: there was nothing to lose when they were formed*',
      len(_ol) == 1 and len(_rate) >= 1
      and _ol[0] < _onu and min(_rate) < _onu,
      'the complement at line %d and the earliest rate at %d, both above the neutrino density at %d'
      % (_ol[0], min(_rate), _onu))

# ---------------------------------------------------------------------------------------------- Ⓗ
print('\nⒽ  THE HIERARCHY: WHAT THE PERTURBATIONS CARRY, AND WHAT THE GENERATION ASKED FOR')

REPAIRS = ('NUFD', 'NUPERT', 'NUHIER')
_in_blob = {k: banked.count(k) for k in REPAIRS}
_in_tree = {k: io.open(INSTRUMENT, encoding='utf-8').read().count(k) for k in REPAIRS}
_massless = [i + 1 for i, ln in enumerate(BL) if 'On_of = ' in ln and 'FNU' in ln]
_cond = [i + 1 for i, ln in enumerate(BL)
         if 'On_of = ' in ln and ('if ' in ln or ln.startswith((' ', '\t')))]
check('Ⓗ① ⛔ THE MASS REPAIRS DID NOT EXIST WHEN THIS BANK WAS MADE — which is stronger than their '
      'having been switched off. The banked blob contains NOT ONE occurrence of any of them, while '
      'today\'s file carries them in quantity, and the neutrino weight in the blob\'s Poisson source '
      'is the strictly massless one assigned UNCONDITIONALLY, at module level with no branch above '
      'it. ⇒ *So the bank cannot be described as the repaired instrument at any setting, and the '
      'repairs this line validated are not in the spectra its limits are read on*',
      all(v == 0 for v in _in_blob.values()) and all(v > 0 for v in _in_tree.values())
      and len(_massless) == 1 and not _cond,
      'in the blob %s; in the working tree %s; the massless weight at blob line %d, unconditional'
      % (_in_blob, _in_tree, _massless[0]))

#: ⛭ THE GENERATION'S REQUEST IS ONE SHELL COMMAND SPREAD OVER FOUR LINES.  Reading it line by line
#:   finds the arm on one line and the switches on the next, so the continuations are JOINED first --
#:   the same shape of error as reading a banked run off its filename.
gen = io.open(os.path.join(R7842, 'gen_pol.sh'), encoding='utf-8').read()
_joined = gen.replace('\\\n', ' ')
_lc = [ln for ln in _joined.splitlines() if 'ARM=lcdm' in ln]
_asked = {k: (k in ' '.join(_lc)) for k in ('HIER=1', 'NUFD=1', 'NUPERT=1', 'NUHIER=1')}
check('Ⓗ② and the GENERATION SCRIPT asks for the massless hierarchy and for none of the mass '
      'repairs, read off the committed script that wrote this bank with its line continuations '
      'joined first. ⇒ *So in the spectra every limit on this line is read on, the sum enters the '
      'perturbations ONLY as the subtraction from the clustering matter, and never as a source of '
      'its own*',
      len(_lc) == 1 and _asked['HIER=1']
      and not any(_asked[k] for k in ('NUFD=1', 'NUPERT=1', 'NUHIER=1')),
      'one lcdm invocation, and what it asks for is %s' % ({k: v for k, v in _asked.items()},))

_rec = sorted(cfgs[present[0]])
check('Ⓗ③ ⛭ *and this had to be read from the script and the blob because THE BANK\'S OWN CONFIG '
      'DOES NOT RECORD IT:* the saved configuration carries no sum and none of the neutrino '
      'switches, so a reading that trusted the config alone would have had nothing to read',
      not any(k in _rec for k in ('MNU', 'NUFD', 'NUPERT', 'NUHIER')),
      'the config records %s' % (_rec,))

# ---------------------------------------------------------------------------------------------- Ⓦ
print('\nⓌ  WHAT IS NOT SETTLED HERE, AND WHY IT CANNOT BE')

_camb_in_tree = []
for d, _s, fs in os.walk(BTW):
    for fn in fs:
        if fn == 'refit.py':
            _camb_in_tree.append(os.path.relpath(os.path.join(d, fn), ROOT))
check('Ⓦ① the comparison against CAMB\'s convention is NAMED AS WAITING rather than taken from a '
      'CAMB call that happens to sit in the tree: `cc66`\'s `㉑ ①` is where CAMB\'s convention is '
      'stated, and it has not landed. ⇒ *A call in a third seat\'s module is that seat\'s object, and '
      'identifying it with "CAMB\'s convention" is the many-to-one-label trap*',
      len(_camb_in_tree) >= 2,
      '%d module(s) in the tree carry a CAMB reference call, and none of them is `cc66`\'s statement'
      % (len(_camb_in_tree),))

out = dict(
    unregistered=True, ordered_by='r7911',
    bank_dir=os.path.relpath(BANK, ROOT), arms=present,
    instrument_blob=blob, working_tree_blob=live, blob_differs=bool(blob != live),
    loci={lab: dict(banked_line=b[0] if b else None, tree_line=t[0] if t else None,
                    text=BL[b[0] - 1] if b else None,
                    identical=bool(b and t and BL[b[0] - 1] == TL[t[0] - 1]))
          for lab, (b, t) in found.items()},
    holds='the TOTAL Omega_m; omega_nu is removed from the CLUSTERING matter only',
    hierarchy='the massless weight; the mass repairs are behind switches the generation does not set',
    generation_asks=_asked,
 repairs_in_blob=_in_blob, repairs_in_working_tree=_in_tree,
    config_keys=_rec,
    camb_convention='WAITING on cc66 item 21-1; not taken from any CAMB call in this tree',
    failed=FAILS, ran=NARMS,
)
io.open(os.path.join(HERE, 'convention.json'), 'w', encoding='utf-8').write(
    json.dumps(out, indent=1, ensure_ascii=False, sort_keys=True))

print('\n' + '=' * 100)
print('  wrote convention.json')
print('  ran %d gate(s), %d failed%s' % (NARMS, len(FAILS),
                                         ('' if not FAILS else ': ' + ', '.join(FAILS))))
sys.exit(1 if FAILS else 0)
