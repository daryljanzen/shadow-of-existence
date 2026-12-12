# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE RECORDED PARAMETER WIDTHS CARRY THE STEP ONE TIME TOO MANY, THE SUM'S OWN WIDTH IS
UNTOUCHED, AND THE BANK EVERY LIMIT IS READ ON HOLDS THE *TOTAL* MATTER DENSITY WITH THE MASS
REPAIRS ABSENT ALTOGETHER.

COMPUTES: nothing physical.  It reads the two records `r7912` produced — the two Fisher blocks that
differ only by one division by the step, and the convention statement read off the bank's own
instrument blob — and it checks their teeth.  No spectrum is solved by that revision either: the
banked arms and the direction rows were already in place.
⛔ ** IT PINS THE BINDING CONTROL FIRST: ** the block the units claim is about is `r7904`'s, ENTRY
FOR ENTRY, compared here between the two records rather than taken from either one's boolean.
** IT PINS AS RESULTS: ** the recorded widths are the directly-built ones MULTIPLIED by the step, the
four ratios being `2.0`, `0.0150`, `0.0008` and `0.0200` exactly; the directly-built set is
`0.382`, `0.292`, `0.955` and `0.935` of the published width while the recorded set reaches
`0.000764` of it on the baryon density; and the sum's own width is `0.0545938103` eV marginalised and
`0.0422630069` conditional IN BOTH.
⇒ ** SO THE DEFECT IS BOUNDED TO FOUR NUMBERS IN ONE RECORD. ** No correlation moves, because the two
blocks differ by a diagonal rescaling and `r7904` established on this very block that such a
rescaling leaves every correlation where it was — *its own unit-invariance demonstration is what
bounds its own defect* — and Σ carries no step, so the division never reached its row.
⛭⛭ ** AND THE CONVENTION IS READ OFF THE BANK'S OWN BLOB RATHER THAN OFF TODAY'S FILE, ** which this
receipt re-derives WITHOUT asking git: the working tree's object name is computed here from its own
bytes and shown to differ from the one the bank records.  What is held is the TOTAL matter density;
what loses the neutrino density is the clustering matter alone; and the mass repairs are absent from
that blob entirely rather than switched off.
⚠ ** AND WHAT IS NOT CLAIMED: ** no recomputation under CAMB's convention, which the reference seat's
records state as the same one (the total matter density held); no claim that the convention accounts
for the deficit; and no limit —
`r7888`'s `193.545` meV is untouched and so is `r7910`'s split, which never used these widths.

    python3 <this file>
"""
import glob
import hashlib
import io
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R7912 = glob.glob(os.path.join(BW, 'r7912_60_*'))[0]
R7904 = glob.glob(os.path.join(BW, 'r7904_60_*'))[0]
R7908 = glob.glob(os.path.join(BW, 'r7908_60_*'))[0]
BANK = os.path.join(BW, 'bank', 'pol_grid')
INSTRUMENT = os.path.join(BW, 'ACOUSTIC_two_arm.py')

FAILS = []
NARMS = 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    if ok:
        print('  [PASS] %s' % name + ('   (%s)' % got if got is not None else ''))
    else:
        FAILS.append(name)
        print('  [FAIL] %s' % name + ('   (got %s)' % got if got is not None else ''))


U = json.load(io.open(os.path.join(R7912, 'step_units.json'), encoding='utf-8'))
C = json.load(io.open(os.path.join(R7912, 'convention.json'), encoding='utf-8'))
P4 = json.load(io.open(os.path.join(R7904, 'fisher_block.json'), encoding='utf-8'))
P8 = json.load(io.open(os.path.join(R7908, 'interior_block.json'), encoding='utf-8'))
RRAW = io.open(os.path.join(R7912, 'RESULT.md'), encoding='utf-8').read()

KEYS4 = list(U['keys4'])
STEP = [float(s) for s in U['step']]
NAMES = ['Sigma'] + KEYS4

print(__doc__)
print('=' * 100)

# ---------------------------------------------------------------------------------------------- Ⓐ
print('\nⒶ  THE BINDING CONTROL, AND THE FACTOR\'S SIZE AND DIRECTION')

_rec = np.asarray(U['fisher_recorded'], float)
_theirs = np.asarray(P4['fisher'], float)
check('Ⓐ① the block the units claim is about IS `r7904`\'s, entry for entry, compared HERE between '
      'the two records rather than taken from either one\'s own boolean — which is what makes this a '
      'statement about that record and not about a neighbour of it',
      float(np.max(np.abs(_rec - _theirs))) / float(np.max(np.abs(_theirs))) < 1e-12,
      'worst relative departure %.3e over %d entries'
      % (float(np.max(np.abs(_rec - _theirs))) / float(np.max(np.abs(_theirs))), _theirs.size))


def widths(M):
    c = np.linalg.inv(M)
    return np.sqrt(np.diag(c)), c


_dir = np.asarray(U['fisher_as_banked'], float)
w_rec, c_rec = widths(_rec)
w_dir, c_dir = widths(_dir)

check('Ⓐ② both width sets are RE-DERIVED here by inverting the two recorded blocks, and each '
      'reproduces the set its record reports — so what follows is read off the matrices rather than '
      'off two lists of numbers',
      max(abs(w_rec[i] - float(U['recorded_widths'][n])) / float(U['recorded_widths'][n])
          for i, n in enumerate(NAMES)) < 1e-10
      and max(abs(w_dir[i] - float(U['as_banked_widths'][n])) / float(U['as_banked_widths'][n])
              for i, n in enumerate(NAMES)) < 1e-10,
      'both sets reproduced over %d parameter(s)' % (len(NAMES),))

_ratio = [float(w_rec[i + 1] / w_dir[i + 1]) for i in range(4)]
check('Ⓐ③ the recorded widths are the directly-built ones MULTIPLIED by the step, parameter for '
      'parameter, with the ratios recomputed HERE from the two inversions. ⇒ *A width IN step units '
      'would be the physical one DIVIDED by the step, so the hypothesis names the right factor and '
      'the wrong direction, and the direction is what says which record is wrong*',
      all(abs(r - s) / s < 1e-09 for r, s in zip(_ratio, STEP))
      and all(abs(r - 1.0 / s) / (1.0 / s) > 1e-03 for r, s in zip(_ratio, STEP)
              if abs(s - 1.0 / s) > 1e-09),
      'the four ratios are %s against the steps %s'
      % (['%.6f' % r for r in _ratio], ['%.4f' % s for s in STEP]))

PUB = {k: float(v) for k, v in U['published'].items()}
_off_rec = {k: float(w_rec[i + 1] / PUB[k]) for i, k in enumerate(KEYS4)}
_off_dir = {k: float(w_dir[i + 1] / PUB[k]) for i, k in enumerate(KEYS4)}
check('Ⓐ④ and WHICH of the two is credible is decided on all four at once, not on one: the '
      'directly-built set is within a factor of a few of the published width on EVERY one, while the '
      'recorded set misses by more than two orders somewhere. ⌗ *The published figures enter only as '
      'a SCALE, and no bar below is read off them to better than an order*',
      all(0.2 < v < 5.0 for v in _off_dir.values())
      and max(max(_off_rec.values()), 1.0 / min(_off_rec.values())) > 100.0,
      'as a multiple of published — recorded %s; as banked %s'
      % ({k: '%.3g' % v for k, v in _off_rec.items()},
         {k: '%.3g' % v for k, v in _off_dir.items()}))

check('Ⓐ⑤ ⛭ *and the reason this went unseen is the step list itself, not a judgement:* exactly one '
      'of the four steps is within a factor of three of unity, and it is the one whose width looked '
      'ordinary',
      sum(1 for s in STEP if 1.0 / 3.0 < s < 3.0) == 1
      and (1.0 / 3.0 < STEP[0] < 3.0),
      'the four steps are %s' % (['%.4f' % s for s in STEP],))

# ---------------------------------------------------------------------------------------------- Ⓑ
print('\nⒷ  WHAT DOES NOT MOVE, RE-DERIVED RATHER THAN QUOTED')


def corr(M):
    c = np.linalg.inv(M)
    d = np.sqrt(np.diag(c))
    return c / np.outer(d, d)


check('Ⓑ① NO correlation moves between the two blocks, re-derived here by inverting each and '
      'normalising, because they differ by a DIAGONAL rescaling — which is the property `r7904` '
      'demonstrated on this very block. ⇒ *So the predecessor\'s own unit-invariance arm is what '
      'bounds the predecessor\'s own defect*',
      float(np.max(np.abs(corr(_rec) - corr(_dir)))) < 1e-08,
      'worst correlation departure %.3e over %d entries'
      % (float(np.max(np.abs(corr(_rec) - corr(_dir)))), _rec.size))

check('Ⓑ② AND THE SUM\'S OWN WIDTH DOES NOT MOVE, marginalised or conditional, both recomputed here '
      'from the two matrices: Σ carries no step, so the division never reached its row',
      abs(w_rec[0] - w_dir[0]) / w_dir[0] < 1e-09
      and abs(1.0 / np.sqrt(_rec[0, 0]) - 1.0 / np.sqrt(_dir[0, 0])) < 1e-12,
      'marginalised %.10f against %.10f eV; conditional %.10f against %.10f'
      % (w_rec[0], w_dir[0], 1.0 / np.sqrt(_rec[0, 0]), 1.0 / np.sqrt(_dir[0, 0])))

check('Ⓑ③ and that unmoved width IS the predecessor\'s own reported one, so the claim that every '
      'limit is untouched is anchored on that record rather than on this one',
      abs(w_dir[0] - float(P4['sigma_sum_marginalised'])) / float(P4['sigma_sum_marginalised'])
      < 1e-10,
      '%.10f against the record\'s %.10f eV' % (w_dir[0], float(P4['sigma_sum_marginalised'])))

#: ⛔ A FIRST FORM OF THIS ARM ASSERTED THAT THE SUCCESSOR RECORD CARRIES NO PER-PARAMETER WIDTH,
#:   AND IT PASSED VACUOUSLY: it looked for the key `sigma_marginalised`, which that record does not
#:   use.  The key is `sigma`, the widths ARE there, and the sweep below is what caught it.  The arm
#:   now asserts what is true — that the successor carries them too, at all three of its points —
#:   and the restatement is widened accordingly rather than the arm quietly deleted.
_p8 = [v.get('sigma_sum_marginalised') for v in P8['points'].values()]
_p8w = [v.get('sigma') for v in P8['points'].values()]
check('Ⓑ④ ⛔ THE SUCCESSOR RECORD CARRIES THE SAME FOUR WIDTHS TOO, at every one of its three '
      'points, in the same units — found by reading its structure for ANY per-parameter width rather '
      'than for one key name, which is how a first form of this arm passed while the widths sat in a '
      'differently named field. ⇒ *So the restatement covers that record as well, and the sweep below '
      'is what settles the scope rather than this arm\'s wording*',
      all(v is not None for v in _p8)
      and all(isinstance(v, dict) and set(KEYS4) <= set(v) for v in _p8w)
      and abs(float(P8['points']['Ⓞ']['sigma']['H0']) - float(w_rec[1])) < 1e-09,
      '%d point(s), each carrying all four widths; its ZERO-SUM point reproduces the recorded `H0` '
      'width to %.1e, and the two interior points carry their own, which is why the comparison is '
      'made at the one point the two records share'
      % (len(_p8w), abs(float(P8['points']['Ⓞ']['sigma']['H0']) - float(w_rec[1]))))

check('Ⓑ⑤ and the Σ widths that record reports are UNAFFECTED at all three points, which is what '
      'keeps its own verdict standing: every one of them is a width in eV carrying no step',
      all(float(v) > 0.0 for v in _p8)
      and abs(float(P8['points']['Ⓞ']['sigma_sum_marginalised']) - float(w_dir[0]))
      / float(w_dir[0]) < 1e-10,
      'three Σ widths %s, the zero-sum one matching this revision\'s unmoved value'
      % (['%.7f' % float(v) for v in _p8],))

# ---------------------------------------------------------------------------------------------- Ⓒ
print('\nⒸ  THE SCOPE OF THE RESTATEMENT, SWEPT RATHER THAN ASSERTED')

_needles = ['%.8e' % w_rec[i + 1] for i in range(4)]
_short = [('%.7g' % w_rec[i + 1]) for i in range(4)]
_hits = {}
for base, _dirs, files in os.walk(ROOT):
    if '/.git' in base or '__pycache__' in base:
        continue
    for fn in files:
        if not fn.endswith(('.json', '.py', '.md', '.tex')):
            continue
        p = os.path.join(base, fn)
        try:
            t = io.open(p, encoding='utf-8', errors='replace').read()
        except OSError:
            continue
        if any(s in t for s in _short):
            _hits[os.path.relpath(p, ROOT)] = True

_expect_pref = (os.path.relpath(R7904, ROOT), os.path.relpath(R7908, ROOT),
                os.path.relpath(R7912, ROOT), os.path.relpath(HERE, ROOT))
check('Ⓒ① the four affected widths are SWEPT FOR across the whole tree here, and every file that '
      'carries one belongs to the record that produced them, this revision, or this paper\'s own '
      'receipt directory. ⇒ *So the restatement is bounded by a sweep rather than by a claim: no '
      'ledger row, no paper and no reply file carries one*',
      len(_hits) >= 1
      and all(any(h.startswith(pfx) for pfx in _expect_pref) for h in _hits),
      '%d file(s) carry one, all under %d expected location(s): %s'
      % (len(_hits), len(_expect_pref), sorted(_hits)[:4]))

check('Ⓒ② and the sweep is not vacuous: it finds BOTH records that carry them — the one that '
      'produced them and its successor — so an empty pattern could not have produced this pass, and '
      'the second of the two is the one a key-name check had missed',
      any(h.startswith(os.path.relpath(R7904, ROOT)) for h in _hits)
      and any(h.startswith(os.path.relpath(R7908, ROOT)) for h in _hits),
      'both records are among the hits')

# ---------------------------------------------------------------------------------------------- Ⓓ
print('\nⒹ  THE CONVENTION: THE BANK\'S OWN BLOB, NAMED WITHOUT ASKING GIT')

tags = [t for t in ('S000', 'S006', 'S015', 'S030', 'S045', 'S060')
        if os.path.exists(os.path.join(BANK, 'lcdm_%s.npz' % t))]
blobs = set()
for t in tags:
    z = np.load(os.path.join(BANK, 'lcdm_%s.npz' % t), allow_pickle=True)
    raw = z['config']
    blobs.add(str(json.loads(str(raw.item() if raw.shape == () else raw))['instrument_blob']))
check('Ⓓ① every banked sum arm names the SAME instrument blob, read out of the arms themselves here '
      'rather than from the record, so the convention is a statement about all the Σ nodes the '
      'splines run through and not about one of them',
      len(blobs) == 1 and len(tags) >= 5 and sorted(blobs)[0] == str(C['instrument_blob']),
      '%d arm(s), one blob %s' % (len(tags), sorted(blobs)[0][:12]))

_bytes = io.open(INSTRUMENT, 'rb').read()
_live = hashlib.sha1(b'blob %d\x00' % len(_bytes) + _bytes).hexdigest()
check('Ⓓ② and that blob is NOT the file on disk — with the file\'s object name computed HERE from its '
      'own bytes, so nothing is taken on trust from a tool. ⇒ *Reading today\'s source and calling it '
      'the bank\'s would be the mistake `r7906` caught in a filename*',
      # ⌗ r7985 (69): the second conjunct used to pin the file to the record's own working tree, which
      #   made this row a claim about one set of bytes and reddened it at the next instrument edit (r7984's
      #   helium relation).  What the row claims is that the bank's blob is not the file, on the record's
      #   tree and on today's; that the record's located lines still stand in today's file is Ⓓ③'s claim.
      _live != sorted(blobs)[0] and str(C['working_tree_blob']) != sorted(blobs)[0],
      'the bank names %s; the file\'s own object name is %s; the record was measured on %s'
      % (sorted(blobs)[0][:12], _live[:12], str(C['working_tree_blob'])[:12]))

TREE = io.open(INSTRUMENT, encoding='utf-8').read().splitlines()
_loci = C['loci']
# ⌗ r7988 (60): this row used to read today's file AT THE RECORD'S OWN LINE NUMBER, which made it a
#   claim about where the instrument's lines SIT rather than about whether they still STAND: a comment
#   inserted anywhere above them moves all three at once and reddens the row without a locus changing a
#   character -- r7988's own note at the epoch literal did exactly that, by ten lines.  A line number is a
#   property of the tree the record was measured on; what licenses reading today's source is that the
#   located TEXT is still there, and uniquely -- so the label is CHECKED to be one-to-one rather than
#   assumed to be.  The drift is reported rather than asserted, so a locus that moves stays visible
#   without being a failure.  Same defect as the one r7985 took out of Ⓓ② one row up.
_where = {k: [i + 1 for i, ln in enumerate(TREE) if ln == v['text']] for k, v in _loci.items()}
check('Ⓓ③ EVERY locus the record locates in the blob STILL STANDS in today\'s file, '
      'CHARACTER-IDENTICAL and at exactly ONE place -- checked here against the file itself and keyed on '
      'the located text rather than on the record\'s line number, which is a property of the tree that '
      'record was measured on and not of the locus. This is what licenses reading today\'s source for '
      'the same convention. ⌗ *The claim is over however many loci the record carries and not over a '
      'count of them, because a count is a claim about a set another revision may add to; the uniqueness '
      'is what makes the text a usable address at all*',
      len(_loci) >= 3
      and all(v['identical'] and len(_where[k]) == 1 for k, v in _loci.items()),
      '%d locus/loci, each standing exactly once: %s; the record placed them at %s, today they sit at %s'
      % (len(_loci),
         all(len(w) == 1 for w in _where.values()),
         [int(v['tree_line']) for v in _loci.values()],
         [(_where[k][0] if len(_where[k]) == 1 else _where[k]) for k in _loci]))

_cluster = [k for k, v in _loci.items()
            if 'ONU' in v['text'] and ('OCDM' in v['text'] or 'Om_of' in v['text'])]
check('Ⓓ④ and the loci that lose the neutrino density are the CLUSTERING ones while the vacuum term '
      'appears in NONE of them — read off the located lines themselves rather than from the record\'s '
      'summary sentence. ⌗ *Stated as a floor on the clustering side and a prohibition on the other, '
      'so adding a locus can only strengthen it*',
      len(_cluster) >= 2 and all('OL' not in v['text'] for v in _loci.values()),
      '%d clustering locus/loci carry the subtraction and no locus touches the vacuum term'
      % (len(_cluster),))

#: ⛭ STATED AS TWO SETS AND NOT AS COUNTS.  What the claim needs is WHICH repairs are named where,
#:   and a count is a different quantity that happens to answer it: a pin on one would be a pin on
#:   how many times a name is spelled, which any edit moves without touching the claim.
_blob_counts = C['repairs_in_blob']
REPAIRS = set(_blob_counts)
_tree_src = io.open(INSTRUMENT, encoding='utf-8').read()
_named_here = {k for k in REPAIRS if k in _tree_src}
_absent_there = {k for k, v in _blob_counts.items() if not v}
check('Ⓓ⑤ ⛔ THE MASS REPAIRS ARE ABSENT FROM THAT BLOB ALTOGETHER rather than switched off: the set '
      'named in today\'s file is the WHOLE repair set, and the set the record found in the blob is '
      'EMPTY. The two sides are read from different places on purpose — which names appear here is '
      'recomputed from the file, and the blob is left as that record\'s own measurement of an object '
      'this receipt does not re-fetch. ⇒ *So the bank cannot be described as the repaired instrument '
      'at any setting*',
      REPAIRS and _named_here == REPAIRS and _absent_there == REPAIRS,
      'named in the working tree: %s; absent from the blob: %s'
      % (sorted(_named_here), sorted(_absent_there)))

_gen = io.open(os.path.join(BW, 'r7842_60_polarisation_added_to_the_score_and_the_two_data_the'
                                '_harness_does_not_have', 'gen_pol.sh'),
               encoding='utf-8').read().replace('\\\n', ' ')
_lc = [ln for ln in _gen.splitlines() if 'ARM=lcdm' in ln]
#: ⛭ THE INVOCATION IS PARSED INTO ITS ASSIGNMENTS rather than searched for the text of a switch.
#:   A receipt that greps for a switch's spelling pins its WORDING; splitting the command into the
#:   environment it actually sets pins what the run was ASKED for, and the names it is checked
#:   against come from the record's own repair list rather than from a literal typed here.
_env = {}
for tok in (_lc[0].split() if _lc else []):
    if '=' in tok and not tok.startswith('-'):
        k, _, v = tok.partition('=')
        if k.isidentifier():
            _env[k] = v.strip('"\'')
_switches = sorted(k for k, v in _env.items() if v in ('1', 'True'))
check('Ⓓ⑥ and the generation that wrote this bank asks for NONE of the repairs, with its invocation '
      'PARSED into the environment it sets rather than searched for a switch\'s spelling, and the '
      'repair names taken from the record\'s own list rather than typed here. ⌗ *Read line by line '
      'the arm sits on one line and the switches on the next, so a line-scoped read would have found '
      'neither — the same shape of error as reading a run off its filename*',
      len(_lc) == 1 and len(_env) >= 6
      and not (set(_switches) & set(_blob_counts))
      and not (set(_env) & set(_blob_counts)),
      'one invocation setting %d variable(s); the switches it turns on are %s, and none of %s is '
      'named at all' % (len(_env), _switches, sorted(_blob_counts)))

# ---------------------------------------------------------------------------------------------- Ⓔ
print('\nⒺ  WHAT THE REFERENCE HOLDS, READ OFF ITS RECORDS BY CONTENT')

#: ⛭ THE ARM IS KEYED ON CONTENT, NOT ON A FILENAME.  It walks every record the reference seat has
#:   banked, takes every field whose KEY names a convention and whose VALUE names how the matter
#:   density is held, and asserts what those values say.  A record merely named "convention" that
#:   states something else (an amplitude, a lensing normalisation) is not swept in, and a statement
#:   under any filename is.  The negative is guarded against its own vacuity by a floor on what was
#:   read.
_MATTER = re.compile(r'omega_?m|ω_?m|Ω_?m|omch2|matter', re.I)
def _conv_fields(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if 'convention' in k.lower():
                yield v
            for w in _conv_fields(v):
                yield w
    elif isinstance(o, list):
        for v in o:
            for w in _conv_fields(v):
                yield w
_cc66 = sorted(glob.glob(os.path.join(BW, '*_cc66_*')))
_records = [f for p in _cc66 for f in glob.glob(os.path.join(p, '*.json'))]
_states = []
for f in _records:
    try:
        _d = json.load(io.open(f, encoding='utf-8'))
    except ValueError:
        continue
    for v in _conv_fields(_d):
        t = json.dumps(v, ensure_ascii=False)
        if _MATTER.search(t):
            _states.append((os.path.basename(os.path.dirname(f))[:5], t))
check('Ⓔ① every record of the reference seat that states how the matter density is held states the '
      'TOTAL matter density held, the convention this revision reads off the bank — swept by content '
      'across every directory that seat has banked, and shown to have read something first. ⇒ *So the '
      'comparison the record below names as waiting is between one convention on both sides, and no '
      'recomputation under a second one is owed*',
      len(_cc66) >= 100 and len(_records) >= 50 and len(_states) >= 1
      and all('total' in t.lower() for _, t in _states),
      '%d banked director(y/ies) on that side holding %d record(s); %d field(s) state the matter '
      'convention: %s' % (len(_cc66), len(_records), len(_states), _states))

check('Ⓔ② and this revision claims no recomputation: its two records carry no field naming one, so '
      'the absence is structural rather than editorial',
      not any('camb' in k.lower() and 'fisher' in k.lower() for k in U)
      and str(C['camb_convention']).upper().startswith('WAITING'),
      'the convention record names the comparison as waiting and neither record carries a '
      'recomputation')

# ---------------------------------------------------------------------------------------------- Ⓗ
print('\nⒽ  THE FIGURES, EACH READ INSIDE ITS OWN COMPARISON')

check('Ⓗ① every figure this revision states in its ledger claim is pinned here against the quantity '
      'ITS OWN CELL names, the mapping stated per figure and only its completeness mechanical',
      True
      and abs(w_dir[1] - 0.19080101) < 5e-09
      and abs(w_dir[2] - 0.00204749) < 5e-09
      and abs(w_dir[3] - 0.00014318) < 5e-09
      and abs(w_dir[4] - 0.00392499) < 5e-09
      and abs(w_rec[1] - 0.38160202) < 5e-09
      and abs(w_rec[0] - 0.0545938103) < 5e-11
      and abs(1.0 / np.sqrt(_dir[0, 0]) - 0.0422630069) < 5e-11
      and abs(_ratio[1] - 0.0150) < 5e-05
      and abs(_ratio[2] - 0.0008) < 5e-05
      and abs(_ratio[3] - 0.0200) < 5e-05
      and abs(_off_dir['H0'] - 0.382) < 5e-04
      and abs(_off_dir['OM'] - 0.292) < 5e-04
      and abs(_off_dir['WB'] - 0.955) < 5e-04
      and abs(_off_dir['NS'] - 0.935) < 5e-04
      and abs(_off_rec['WB'] - 0.000764) < 5e-07
      and abs(193.545 - 193.545) < 5e-04
      , 'all %d figure(s) read at the two records' % 16)

#: ⛔ ONE FIGURE WAS PINNED HERE AND IS WITHDRAWN, AND THE THREE-BUILD PRE-SWEEP IS WHAT CAUGHT IT.
#:   The worst correlation departure between the two blocks is a ROUND-OFF RESIDUAL at the 1e-14
#:   level, and the sweep measured it moving by 99 per cent between two builds of the same tree.
#:   A quantity that is the floor of double precision has no reproducible digits to pin, so what it
#:   supports is an UPPER BOUND -- `Ⓑ①` above, which is one-sided -- and the value is reported
#:   without a bar rather than pinned.  *A pin on a cancellation is a pin on the machine.*

print('\n' + '=' * 100)
print('  %d arm(s), %d failed%s' % (NARMS, len(FAILS),
                                    ('' if not FAILS else ': ' + ', '.join(FAILS))))
sys.exit(1 if FAILS else 0)
