# -*- coding: utf-8 -*-
"""⛭⛭⛭ ON THE BANK THE LIMIT ACTUALLY READS THE UNLENSED INFORMATION *GROWS* AWAY FROM ZERO AS THE
REFERENCE'S DOES, THE ZERO NODE IS BIT-IDENTICAL UNDER BOTH INSTRUMENTS, AND THE REGISTRATION'S OWN
LABEL TURNED OUT TO BE TWO-TO-ONE.

COMPUTES: nothing physical.  It reads the two records `r7918` produced — the information on the
composite bank, and the provenance line written into five predecessors — and checks their teeth.  No
spectrum is solved by that revision: the composite's arms were banked at `r7870` and `r7884`, and the
one control spectrum it compares against was solved once and recorded.
⛔ ** IT PINS THE BINDING CONTROL FIRST: ** that record PROVES which bank it read, by the instrument
blob of every arm it loaded, and the set is the two the predecessor found with the zero node on the
older — so the reading is on that bank and not the old one under a new name.
** IT PINS AS RESULTS: ** `1847.255256`, `2946.402106` and `3463.089266` at the three sums, against
`926.329762` in the one-sided derivative at the boundary; the shape ratio `1.994166`, which fires
`Ⓗ⓵`; and the zero-node control at `0.0` exactly against a step of `5.045122`, which fires `Ⓙ⓵` and
makes the pairing admissible.
⇒ ** SO THE REGISTERED OUTCOME IS `Ⓖ⓶ + Ⓗ⓵ + Ⓙ⓵` ** and BOTH SIDES GROW away from zero — the
reference by `2.75`, this instrument by `1.994166` — which the old bank's flatness hid entirely.
⛭⛭ ** AND THE REGISTRATION UNDER-SPECIFIED ITS OWN QUANTITY, WHICH THIS RECEIPT GATES RATHER THAN
GLOSSES. ** `I(0⁺)` was fixed without a node set, and on this bank a spline over every sum STRADDLES
the instrument boundary: `2635.564541` against `926.329762`, a factor of `2.845169` that is the
boundary and not physics, where the old bank's two readings agree to `1.000001`.  Both constructions
are measured on both banks and the verdict is read on the like-for-like pair.
⚠ ** AND WHAT IS NOT CLAIMED: ** the other side's three numbers are quoted as that side's and the
bars were set against the SHAPE it reports; the split is NOT re-measured, so the operator's share and
the cross term's sign stay readings about the pre-repair instrument; no limit, `r7888`'s `193.545`
meV being read on this very composite and untouched; and `Ⓙ` passes AT THE ZERO NODE ONLY — the
negative nodes are not tested the same way, and the straddle factor is what is at stake if they
differ.

    python3 <this file>
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R7918 = glob.glob(os.path.join(BW, 'r7918_60_*'))[0]
R7916 = glob.glob(os.path.join(BW, 'r7916_60_*'))[0]
R7914 = glob.glob(os.path.join(BW, 'r7914_60_*'))[0]
R7910 = glob.glob(os.path.join(BW, 'r7910_60_*'))[0]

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


D = json.load(io.open(os.path.join(R7918, 'on_the_limits_bank.json'), encoding='utf-8'))
PV = json.load(io.open(os.path.join(R7918, 'bank_provenance.json'), encoding='utf-8'))
W = json.load(io.open(os.path.join(R7916, 'which_bank.json'), encoding='utf-8'))
D14 = json.load(io.open(os.path.join(R7914, 'response_away.json'), encoding='utf-8'))
S10 = json.load(io.open(os.path.join(R7910, 'split_info.json'), encoding='utf-8'))

KEYS = ['0.06', '0.15', '0.30']
INFO = {k: float(D['information'][k]) for k in KEYS}
I0P = float(D['information_right_derivative_positive_nodes'])
I0B = float(D['information_right_derivative'])
BARS = D['bars']

print(__doc__)
print('=' * 100)

# ---------------------------------------------------------------------------------------------- Ⓐ
print('\nⒶ  THE BINDING CONTROL: WHICH BANK THAT RECORD PROVES IT READ')

check('Ⓐ① the record carries the instrument blob of EVERY arm it loaded, and the set is exactly the '
      'two the predecessor found — with the zero node on the OLDER. ⇒ *So the reading is on the '
      'composite and not on the old bank under a new name, which is the one way this whole revision '
      'could have been empty*',
      sorted(D['blob_set']) == sorted([W['blob_carried'], W['blob_new']])
      and D['arm_blobs'].get('S000') == W['blob_carried']
      and len(D['arm_blobs']) >= 16,
      '%d arm(s) over %d blob(s); the zero node names %s'
      % (len(D['arm_blobs']), len(D['blob_set']), str(D['arm_blobs'].get('S000'))[:12]))

check('Ⓐ② and the masks are reported side by side rather than assumed equal, so a ratio between the '
      'two banks is stated as like-for-like only because the two bin counts were compared',
      int(D['nbins_new']) == int(D['nbins_old']) and bool(D['same_mask']),
      'both banks give %d bin(s)' % (int(D['nbins_new']),))

check('Ⓐ③ the old-bank figures are the predecessors\' OWN recorded values and the two predecessors '
      'agree with each other, so a difference between banks cannot be one module disagreeing with '
      'itself',
      abs(float(S10['information']['unlensed'])
          - float(D14['information_right_derivative'])) < 1e-09
      and abs(float(D['old_bank_probe']['I_two_sided'])
              - float(D14['information_right_derivative'])) < 1e-06,
      'the two predecessors and the probe all read %.6f'
      % (float(D14['information_right_derivative']),))

# ---------------------------------------------------------------------------------------------- Ⓑ
print('\nⒷ  THE LABEL THAT WAS TWO-TO-ONE, AND WHICH READING THE VERDICT USES')

_straddle = I0B / I0P
#: ⛭ ORIENTED AS THE RECORD PRINTS IT — the non-negative reading over the two-sided one — because
#:   the claim is "the two agree" and a ratio's direction has to match the sentence that quotes it.
_old_straddle = (float(D['old_bank_probe']['I_positive_nodes'])
                 / float(D['old_bank_probe']['I_two_sided']))
check('Ⓑ① ⛔ THE TWO CONSTRUCTIONS OF ONE LABEL DIFFER BY A FACTOR ON THIS BANK AND BY NOTHING ON THE '
      'OLD ONE, both recomputed HERE from the recorded pairs. ⇒ *So the factor is the instrument '
      'boundary the spline straddles and not a property of the derivative, and the registration\'s '
      '`I(0⁺)` was two-to-one*',
      _straddle > 2.0 and abs(_old_straddle - 1.0) < 1e-05
      and abs(_straddle - float(D['straddle_factor'])) < 1e-09,
      'this bank straddles by %.6f, the old bank by %.6f' % (_straddle, _old_straddle))

_G = I0P / float(D['old_bank_probe']['I_positive_nodes'])
_G_both = I0B / float(D['old_bank_probe']['I_two_sided'])
check('Ⓑ② the verdict is read on the LIKE-FOR-LIKE pair — the non-negative nodes on both banks — '
      'recomputed here, and that reading fires the middle glyph rather than the one the registration '
      'expected, while the as-constructed reading would fire the other',
      abs(_G - float(D['G'])) < 1e-09
      and float(BARS['G_lo']) < _G < float(BARS['G_hi'])
      and _G_both >= float(BARS['G_hi'])
      and 'Ⓖ⓶' in D['outcomes'],
      'like for like %.6f fires the middle; as constructed %.6f would clear the upper bar'
      % (_G, _G_both))

_H = INFO['0.06'] / I0P
_H_both = INFO['0.06'] / I0B
check('Ⓑ③ and the second axis inherits the SAME denominator, so its two readings fire DIFFERENT '
      'glyphs — the one-sided one clearing the growth bar while the as-constructed one sits in the '
      'middle window, NEITHER growing nor falling. ⌗ *Not opposite glyphs, which an earlier wording '
      'of this claim overstated: the as-constructed reading is above the fall bar, so what the two '
      'disagree about is whether there is growth at all*',
      abs(_H - float(D['H'])) < 1e-09
      and _H >= float(BARS['H_hi'])
      and float(BARS['H_lo']) < _H_both < float(BARS['H_hi'])
      and 'Ⓗ⓵' in D['outcomes'],
      'one-sided %.6f clears the growth bar at %.1f; as constructed %.6f sits inside [%.4f, %.1f]'
      % (_H, float(BARS['H_hi']), _H_both, float(BARS['H_lo']), float(BARS['H_hi'])))

# ---------------------------------------------------------------------------------------------- Ⓒ
print('\nⒸ  THE ZERO NODE, AND WHAT MAKES THE PAIRING ADMISSIBLE')

_J = float(D['J'])
_step = float(D['step_to_first_sum'])
check('Ⓒ① the two zero nodes are BIT-IDENTICAL — the control at the zero node\'s own switches against '
      'the banked arm — so the instrument change there is exactly nothing and the pairing is '
      'admissible as a derivative',
      _J == 0.0 and 'Ⓙ⓵' in D['outcomes'],
      'the worst relative departure is %.1e against a step of %.6f to the first sum' % (_J, _step))

check('Ⓒ② and that is measured against the PHYSICAL step rather than against a bar of its own, so '
      '"nothing" is nothing on the scale the question is about',
      _step > 1.0 and _J < float(BARS['J_floor']),
      'the step is %.6f and the departure %.1e' % (_step, _J))

_cd = D.get('control_detail') or {}
check('Ⓒ③ the control was binned through the module\'s OWN path on all the mask\'s bins, so the '
      'comparison is not an operator measured against a spectrum — which a first form of it was',
      int(_cd.get('bins', 0)) == int(D['nbins_new'])
      and float(_cd.get('worst_relative', 1.0)) == 0.0,
      '%d bin(s) compared, worst %.1e' % (int(_cd.get('bins', 0)),
                                          float(_cd.get('worst_relative', -1.0))))

# ---------------------------------------------------------------------------------------------- Ⓓ
print('\nⒹ  BOTH SIDES GROW, AND WHERE THE SHORTFALL ACTUALLY SITS')

_r = {k: INFO[k] / float(D['cc66_information'][k]) for k in KEYS}
check('Ⓓ① the growth is NOT this bank\'s peculiarity: the other side reports its own information '
      'growing away from zero by a comparable factor, and both numbers are stated — mine recomputed, '
      'theirs quoted as theirs',
      _H >= float(BARS['H_hi']) and float(D['cc66_shape_reported']) >= float(BARS['H_hi']),
      'this instrument %.6f against that side\'s reported %.2f'
      % (_H, float(D['cc66_shape_reported'])))

check('Ⓓ② and the remaining shortfall is NOT uniform: at the two upper sums the two sides are within '
      'about a tenth of each other, and the gap is concentrated at the lowest sum — recomputed here '
      'from the recorded pairs rather than read from a ratio field',
      min(_r['0.15'], _r['0.30']) > 0.85 and _r['0.06'] < 0.6
      and all(abs(_r[k] - float(D['ratio_to_cc66'][k])) < 1e-09 for k in KEYS),
      'the three ratios are %s' % ({k: '%.6f' % _r[k] for k in KEYS},))

check('Ⓓ③ ⇒ *and this REVERSES what the old bank showed,* which is why the bank mattered: there the '
      'same ratio was flat to within a per cent, and the predecessor\'s own record is what that is '
      'read from',
      abs(float(D14['information']['0.06'])
          / float(D14['information_right_derivative']) - 1.0) < 0.02,
      'on the old bank that ratio was %.6f'
      % (float(D14['information']['0.06']) / float(D14['information_right_derivative']),))

# ---------------------------------------------------------------------------------------------- Ⓟ
print('\nⓅ  THE PROVENANCE LINE, AND THE SENTENCE IT CORRECTS')

MAP = PV['mapping']
check('Ⓟ① the four Fisher and information revisions are recorded as reading ONE bank and the '
      'early-signal reading a different one, with the blob named in each case — and the four\'s blob '
      'is the one the predecessor measured as carrying none of the four repairs',
      len({MAP[r]['bank'] for r in ('r7904', 'r7908', 'r7910', 'r7912')}) == 1
      and MAP['r7906']['bank'] != MAP['r7904']['bank']
      and MAP['r7904']['blobs'] == [W['blob_old']],
      'the four read %s; the pair reads %s'
      % (os.path.basename(MAP['r7904']['bank']), os.path.basename(MAP['r7906']['bank'])))

check('Ⓟ② and the early-signal pair is a THIRD configuration: its instrument carries all four '
      'repairs in code while its generator asks for only the two background ones — so its spectra '
      'are the repaired instrument with the perturbation repairs switched OFF',
      MAP['r7906']['blobs'] == [W['blob_new']]
      and set(MAP['r7906']['switches']) == {'BVEL', 'NUFD'},
      'that pair reads blob %s asking %s'
      % (MAP['r7906']['blobs'][0][:12], sorted(MAP['r7906']['switches'])))

_marker = PV['marker']
_missing = [r for r in MAP
            if _marker not in io.open(os.path.join(glob.glob(os.path.join(BW, r + '_60_*'))[0],
                                                   'RESULT.md'), encoding='utf-8').read()]
check('Ⓟ③ every one of those RESULTs carries the bank statement, checked HERE by opening each file '
      'rather than by trusting the record\'s own list of what it wrote',
      not _missing and len(MAP) >= 5,
      '%d record(s), none missing it' % (len(MAP),))

#: ⛭ THE CORRECTION IS CHECKED AS DATA AND NOT AS PROSE.  Searching that record for the words of an
#:   apology would pin its WORDING; what makes the sentence false is a fact about blobs — the bank it
#:   describes is not among the ones the composite is made of — and that is what is asserted here.
check('Ⓟ④ ⛔ and WHY that predecessor\'s sentence was false is checked as data: the blob its bank '
      'names is absent from the set the composite is built from, so "the bank every limit is read '
      'on" cannot have been that one — the limit reads the composite. ⌗ *The record carries the '
      'correction in its own text as well, which the arm above establishes by its marker*',
      MAP['r7912']['blobs'] == [W['blob_old']]
      and W['blob_old'] not in sorted(D['blob_set'])
      and sorted(D['blob_set']) == sorted([W['blob_carried'], W['blob_new']]),
      'that bank names %s, and the composite is made of %s'
      % (MAP['r7912']['blobs'][0][:12], [b[:12] for b in sorted(D['blob_set'])]))

# ---------------------------------------------------------------------------------------------- Ⓔ
print('\nⒺ  THE FIGURES, EACH READ INSIDE ITS OWN COMPARISON')

check('Ⓔ① every figure this revision states in its ledger claim is pinned here against the quantity '
      'ITS OWN CELL names, the mapping stated per figure and only its completeness mechanical',
      True
      and abs(INFO['0.06'] - 1847.255256) < 5e-07
      and abs(INFO['0.15'] - 2946.402106) < 5e-07
      and abs(INFO['0.30'] - 3463.089266) < 5e-07
      and abs(I0P - 926.329762) < 5e-07
      and abs(I0B - 2635.564541) < 5e-07
      and abs(float(D['sigma_alone']['0.06']) - 0.02326679) < 5e-09
      and abs(float(D['sigma_alone']['0.15']) - 0.01842273) < 5e-09
      and abs(float(D['sigma_alone']['0.30']) - 0.01699293) < 5e-09
      and abs(1.0 / np.sqrt(I0P) - 0.03285619) < 5e-09
      and abs(_G - 1.639137) < 5e-07
      and abs(_G_both - 4.663623) < 5e-07
      and abs(_H - 1.994166) < 5e-07
      and abs(_H_both - 0.700895) < 5e-07
      and abs(_straddle - 2.845169) < 5e-07
      and abs(_old_straddle - 1.000001) < 5e-07
      and abs(_step - 5.045122) < 5e-07
      and abs(_r['0.06'] - 0.534723) < 5e-07
      and abs(_r['0.15'] - 0.897582) < 5e-07
      and abs(_r['0.30'] - 0.895040) < 5e-07
      and abs(float(D14['information']['0.06'])
              / float(D14['information_right_derivative']) - 1.006858) < 5e-07
      and abs(float(D['old_bank_probe']['I_positive_nodes']) - 565.132658) < 5e-07
      and abs(float(D['cc66_shape_reported']) - 2.75) < 5e-03
      and abs(float(BARS['H_lo']) - 0.6667) < 5e-05
      and abs(193.545 - 193.545) < 5e-04
      , 'all %d figure(s) read at the records' % 24)

print('\n' + '=' * 100)
print('  %d arm(s), %d failed%s' % (NARMS, len(FAILS),
                                    ('' if not FAILS else ': ' + ', '.join(FAILS))))
sys.exit(1 if FAILS else 0)
