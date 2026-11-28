# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE INSTRUMENT'S SUM INFORMATION IS IN THE *UNLENSED* RESPONSE, THE OPERATOR CARRIES SIX PER
CENT AS MUCH, THE TWO CHANNELS PARTLY *CANCEL*, AND THE REGISTERED STRONG EXPECTATION IS REFUTED.

COMPUTES: nothing physical.  It reads the record `r7910` produced by splitting the amplitude-
marginalised sum information of `model3.Model3('lcdm')` at the zero-sum node into the part carried by
the unlensed spectra's response and the part carried by the lensing operator's response, and it checks
the teeth of that reading.  No spectrum is solved by that revision either: the eight arms it reads
were banked at `r7900` and the direction splines at `r7846`.
⛔ ** IT PINS THE BINDING CONTROL FIRST: ** the total the two parts are a split OF is the very
derivative `r7904`'s block was read on, compared HERE between the two records and re-derived from that
record's own matrix entry rather than taken from either module's boolean.
** IT PINS AS RESULTS: ** the unlensed response alone carries `565.132365` and the operator's response
alone `35.922975`, so their ratio is `0.063566` against registered bars of `3` for the operator and
`1/3` for the unlensed response; the cross term is `-41.197696`, which is `0.073586` of the total and
NEGATIVE.
⇒ ** SO THE REGISTERED OUTCOME IS `Ⓛ⓶ + Ⓨ⓵`: ** the unlensed response dominates by about sixteen to
one, and the cross term is minor in size while adverse in sign.
⛔ ** AND THE REGISTERED STRONG EXPECTATION IS REFUTED AT THE OTHER END OF ITS OWN SCALE. **
`PREDICTION.md` put STRONG grounds on the OPERATOR dominating, from the physics that at fixed matter
density the sum's signature on these bandpowers is mostly the suppression of lensing power.  What this
instrument has is not a self-consistently lensed spectrum but a lensed-to-unlensed RATIO formed once
at the reference cosmology.  *The registration named that difference in its own closing section and
still drew its expectation from the physics rather than from the object — naming a limitation is not
reasoning from it.*
⛭ ** THE ONE FAILING CONTROL IS KEPT FAILING AND THEN ACCOUNTED FOR EXACTLY. **  It demanded the two
parts add to the total at the floor of double precision; they miss by `3.724378e-06` of the total's
scale, because each part is read off a cubic spline through its own rows and a spline's derivative at
zero is a fixed linear functional whose weights sum to zero, so what is left over is that functional's
own discrete bilinear cross term — predicted and matched to `9.563227e-09`.  *A first guess of
interpolation error was tested by dropping a node, moved by a factor of `1.0407`, and was wrong.*
⛔ ** AND ONE REGISTERED CONTROL NAMES THE WRONG QUANTITY, WHICH IS THIS SEAT'S OWN ERROR REPEATED. **
It asks the all-four-fixed width to reproduce a figure that MARGINALISES two of those four: measured,
`0.042263` against `0.042637`.  Two widths under one label — the same class of error the predecessor
revision had just corrected.
⚠ ** AND WHAT IS NOT CLAIMED: ** nothing about the reference's own split, which has not landed; no
mechanism and no limit; nothing about how a self-consistently lensed operator would respond, which is
a different object from the fixed-cosmology ratio measured here; and no share of the total for either
channel, because the information is QUADRATIC and a share that omits the cross term is a share of
nothing.

    python3 <this file>
"""
import ast
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R7910 = glob.glob(os.path.join(BW, 'r7910_60_*'))[0]
R7904 = glob.glob(os.path.join(BW, 'r7904_60_*'))[0]
R7903 = glob.glob(os.path.join(BW, 'r7903_cc66_*'))[0]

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


D = json.load(io.open(os.path.join(R7910, 'split_info.json'), encoding='utf-8'))
C = json.load(io.open(os.path.join(R7910, 'response_columns.json'), encoding='utf-8'))
P4 = json.load(io.open(os.path.join(R7904, 'fisher_block.json'), encoding='utf-8'))
K6 = json.load(io.open(os.path.join(R7903, 'early_isw_share.json'), encoding='utf-8'))
SRC = io.open(os.path.join(R7910, 'split_info.py'), encoding='utf-8').read()
TREE = ast.parse(SRC)
PRAW = io.open(os.path.join(R7910, 'PREDICTION.md'), encoding='utf-8').read()
RRAW = io.open(os.path.join(R7910, 'RESULT.md'), encoding='utf-8').read()

INF = D['information']
SIG = D['sigma']
EV_PER_ROOT = None

print(__doc__)
print('=' * 100)

# ---------------------------------------------------------------------------------------------- Ⓐ
print('\nⒶ  THE BINDING CONTROL: WHAT THE TWO PARTS ARE A SPLIT *OF*')

_mine = float(INF['total'])
_theirs = float(np.asarray(P4['fisher'], float)[0, 0])
check('Ⓐ① the total is the derivative `r7904`\'s block was read on, compared HERE between the two '
      'records and taken from that record\'s own matrix rather than from either module\'s boolean — '
      'which is what makes this a split OF that block and not of a neighbour of it',
      abs(_mine - _theirs) / abs(_theirs) < 1e-12
      and abs(float(D['r7904_fisher_00']) - _theirs) / abs(_theirs) < 1e-12,
      'this record %.6f against `r7904`\'s own entry %.6f, relative %.3e'
      % (_mine, _theirs, abs(_mine - _theirs) / abs(_theirs)))

check('Ⓐ② that total entry IS the all-four-fixed information, re-derived here by inverting nothing: '
      'the width it gives is the reciprocal of its own square root, and the record\'s reported width '
      'agrees',
      abs(1.0 / np.sqrt(_theirs) - float(SIG['all_four_fixed'])) < 1e-15,
      'reciprocal root %.11f against the reported %.11f'
      % (1.0 / np.sqrt(_theirs), float(SIG['all_four_fixed'])))

_pieces = float(INF['unlensed']) + float(INF['operator']) + float(INF['cross'])
check('Ⓐ③ the three recorded information terms add to the recorded total, summed HERE from the three '
      'numbers rather than read from the record\'s own residual field, and they agree to the size the '
      'record reports',
      abs(_pieces - _mine) / abs(_mine) < 1e-05
      and abs(abs(_pieces - _mine) / abs(_mine) - float(D['additive_residual'])) < 1e-09,
      'the three sum to %.6f against the total %.6f, relative %.6e; the record reports %.6e'
      % (_pieces, _mine, abs(_pieces - _mine) / abs(_mine), float(D['additive_residual'])))

check('Ⓐ④ each channel\'s own width is the reciprocal root of its own information, so no width below '
      'is a number from one channel paired with an information from another',
      all(abs(1.0 / np.sqrt(float(INF[k])) - float(SIG[k])) < 1e-15
          for k in ('unlensed', 'operator')),
      'unlensed %.11f eV, operator %.11f eV' % (float(SIG['unlensed']), float(SIG['operator'])))

# ---------------------------------------------------------------------------------------------- Ⓑ
print('\nⒷ  THE VERDICT, RECOMPUTED FROM THE RECORDED INFORMATION')

_T = float(INF['operator']) / float(INF['unlensed'])
check('Ⓑ① the registered ratio is recomputed HERE from the two recorded information terms and fires '
      'the registered outcome: it is below the unlensed bar rather than above the operator bar, so '
      'the verdict is read off the bars and not off the record\'s own outcome list',
      abs(_T - float(D['T'])) < 1e-12
      and _T <= float(D['bars']['T_lo']) and _T < float(D['bars']['T_hi'])
      and 'Ⓛ⓶' in D['outcomes'],
      'ratio %.9f against bars %.4f and %.1f'
      % (_T, float(D['bars']['T_lo']), float(D['bars']['T_hi'])))

check('Ⓑ② the margin is not narrow: the unlensed response carries more than a factor of ten the '
      'operator\'s information, measured as the reciprocal of that same ratio',
      1.0 / _T > 10.0,
      'the unlensed response carries %.4f times the operator\'s' % (1.0 / _T,))

_f = abs(float(INF['cross'])) / abs(_mine)
check('Ⓑ③ the cross term is MINOR in size and NEGATIVE in sign, both recomputed here — the fraction '
      'from the recorded cross term against the recorded total, and the sign from the cross term '
      'itself rather than from the record\'s sign field',
      abs(_f - float(D['cross_fraction'])) < 1e-12
      and _f < float(D['bars']['cross_minor'])
      and float(INF['cross']) < 0.0 and int(D['cross_sign']) == -1
      and 'Ⓨ⓵' in D['outcomes'],
      'the cross term is %+.6f, a fraction %.9f of the total, against a minor bar of %.2f'
      % (float(INF['cross']), _f, float(D['bars']['cross_minor'])))

check('Ⓑ④ ⛭ *and the adverse sign has a consequence the outcome label does not carry:* the unlensed '
      'response ALONE is a TIGHTER width than the two channels together, so adding the operator\'s '
      'sum response to the model costs information rather than adding any',
      float(SIG['unlensed']) < float(SIG['all_four_fixed'])
      and float(INF['unlensed']) > float(INF['total']),
      'unlensed alone %.8f eV against both together %.8f eV'
      % (float(SIG['unlensed']), float(SIG['all_four_fixed'])))

_grounds = [ln for ln in PRAW.splitlines() if 'STRONG' in ln]
check('Ⓑ⑤ the registration\'s STRONG grounds were on the OTHER outcome, read off `PREDICTION.md` '
      'itself: the registered text carries a STRONG line, that line names the operator outcome, and '
      'the outcome the measurement fired is not the one it names. ⇒ *So this is a refutation on the '
      'record and not a confirmation rewritten after the fact*',
      len(_grounds) >= 1
      and any('Ⓛ⓵' in ln for ln in _grounds)
      and not any('Ⓛ⓶' in ln for ln in _grounds)
      and 'Ⓛ⓵' not in D['outcomes'],
      '%d STRONG line(s) in the registration; the outcome measured is %s'
      % (len(_grounds), ' + '.join(D['outcomes'])))

_vd = [n for n in ast.walk(TREE) if isinstance(n, ast.FunctionDef) and n.name == 'verdict']
_args = {a.arg for f in _vd for a in f.args.args}
_glob = sorted({n.id for f in _vd for n in ast.walk(f)
                if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)
                and n.id not in _args and n.id.isupper()})
_bars = {'T_HI', 'T_LO', 'X_MINOR', 'X_BIG'}
check('Ⓑ⑥ the outcome is assigned by a PURE function of the numbers handed to it and the registered '
      'bars, read off the parse tree: outside its own arguments the deciding function loads NO '
      'module-level name that is not a registered bar, so no measured quantity reaches it except '
      'through its signature — and it loads one name per bar the record carries',
      len(_vd) == 1 and set(_glob) <= _bars and len(_glob) >= len(D['bars']),
      'one definition: %s; its arguments are %s and the module-level names its body loads are %s, '
      'against %d registered bar(s)'
      % (len(_vd) == 1, sorted(_args), _glob, len(D['bars'])))

# ---------------------------------------------------------------------------------------------- Ⓒ
print('\nⒸ  THE FAILING CONTROL IS KEPT FAILING, AND ITS RESIDUAL IS ACCOUNTED FOR')

check('Ⓒ① the binding registered control is reported FAILED in the record itself rather than '
      'quietly rebarred, and it is the only one of that record\'s gates that failed',
      len(D['failed']) == 1 and D['failed'][0].startswith('Ⓒ')
      and float(D['identity_ratio']) > 0.0,
      'the record names %d failed gate(s): %s' % (len(D['failed']), ', '.join(D['failed'])))

check('Ⓒ② the residual is small but far above the bar it was registered against, so the failure is '
      'real and not a rounding of the bar: it is many orders of magnitude above the floor of double '
      'precision while still being a part in a quarter of a million',
      1e-12 < float(D['identity_ratio']) < 1e-04,
      'the departure is %.6e of the total\'s scale' % (float(D['identity_ratio']),))

check('Ⓒ③ the account offered for it is CHECKED and not asserted: the record carries the predicted '
      'residual\'s agreement with the measured one, and that agreement is better than the residual '
      'itself by more than two orders of magnitude — which is what distinguishes an account from a '
      'coincidence of size',
      float(D['residual_prediction_agreement'])
      < float(D['identity_ratio']) / 100.0,
      'the prediction agrees to %.6e while the residual is %.6e of the scale'
      % (float(D['residual_prediction_agreement']), float(D['identity_ratio'])))

check('Ⓒ④ ⛭ *and the first guess is on the record as REFUTED rather than deleted:* the record keeps '
      'the node-dropped residual beside the original, and the two are within a factor of one and a '
      'tenth of each other — so dropping a node did NOT move the residual, which is what killed the '
      'interpolation-error guess',
      0.9 < float(D['identity_ratio_node_dropped']) / float(D['identity_ratio']) < 1.1,
      'the node-dropped residual is a factor %.4f of the original'
      % (float(D['identity_ratio_node_dropped']) / float(D['identity_ratio']),))

_dmap = [ln for ln in SRC.splitlines() if 'directions_are_operator_only' in ln]
check('Ⓒ⑤ the one structural fact the split rests on is asserted by the record and not by this '
      'receipt: the four direction rows are formed from spectra generated at ZERO sum, so their whole '
      'sum dependence is the operator\'s and only the base term has two parts to split',
      D['directions_are_operator_only'] is True and len(_dmap) >= 1,
      'the record asserts it, and the module names it on %d line(s)' % (len(_dmap),))

# ---------------------------------------------------------------------------------------------- Ⓓ
print('\nⒹ  THE CONTROL THAT NAMES THE WRONG QUANTITY, AND THE QUANTITY IT SHOULD HAVE NAMED')

_two = float(P4['sigma_sum_conditional'])
_four = float(SIG['all_four_fixed'])
check('Ⓓ① the two widths are DIFFERENT OBJECTS, shown from the two records\' own values rather than '
      'by reading either one\'s prose: the predecessor\'s figure holds only the reference\'s two '
      'parameters and marginalises the other two, while this one holds all four, so this one must be '
      'the tighter. ⇒ *A control that asks them to agree is asking two widths under one label to be '
      'one width*',
      _four < _two
      and abs(_two - float(D['r7904_sigma_two_fixed'])) < 1e-15
      and abs(_two - _four) / _four > 1e-03,
      'all four fixed %.8f eV against two fixed and two marginalised %.8f eV, apart by %.4f per cent'
      % (_four, _two, 100.0 * (_two - _four) / _four))

check('Ⓓ② the quantity that control was FOR is the cross-record comparison above, and it holds '
      'exactly — the predecessor\'s own matrix entry, not its own derived width, is what this '
      'revision reproduces',
      abs(_mine - _theirs) / abs(_theirs) < 1e-12,
      'relative departure %.3e' % (abs(_mine - _theirs) / abs(_theirs),))

_rid = os.path.basename(R7904).split('_')[0]
_both = [ln for ln in RRAW.splitlines()
         if _rid in ln and ('%.8f' % _four) in ln and ('%.8f' % _two) in ln]
_near = [i for i, ln in enumerate(RRAW.splitlines()) if _rid in ln
         and any(('%.8f' % v) in RRAW.splitlines()[j]
                 for v in (_four, _two) for j in range(i, min(i + 3, len(RRAW.splitlines()))))]
check('Ⓓ③ and the mistake is NAMED IN THIS REVISION\'S OWN RESULT rather than left for a reader to '
      'find — with the predecessor identified by that predecessor\'s own id derived from its '
      'directory, and the two widths set against each other in the SAME passage, each formatted HERE '
      'from the two records\' own values rather than matched as typed text',
      _rid in RRAW and (len(_both) >= 1 or len(_near) >= 1),
      'the result sets %s beside both widths, %.8f against %.8f, in %d passage(s)'
      % (_rid, _four, _two, max(len(_both), len(_near))))

# ---------------------------------------------------------------------------------------------- Ⓔ
print('\nⒺ  ORDERED BUT UNREGISTERED: THE TWO EARLY-SUM-SIGNAL RESPONSE COLUMNS')

check('Ⓔ① the comparison half is flagged UNREGISTERED in its own record, and no registered outcome '
      'of the split depends on it: the split record\'s outcome list and the comparison record share '
      'no key at all',
      C['unregistered'] is True
      and not (set(C.keys()) & set(D['outcomes']))
      and all(o.startswith(('Ⓛ', 'Ⓨ')) for o in D['outcomes']),
      'the comparison is unregistered and the split\'s outcomes are %s' % (' + '.join(D['outcomes']),))

_mono = bool(C['both_monotone_in_sum'])
check('Ⓔ② the two records are shown to hold THE SAME STATISTIC before they are set side by side: '
      'this seat records a signed endpoint response and the other a spread across the sums, and those '
      'coincide only if the share is monotone in the sum in every bin — which is measured, and the '
      'other side\'s spread equals its own endpoint response to exactly zero',
      _mono is True
      and max(abs(a - b) for a, b in zip(C['cc66_spread'], C['cc66_response'])) == 0.0,
      'monotone in every bin: %s; spread against endpoint response, worst %.1e'
      % (_mono, max(abs(a - b) for a, b in zip(C['cc66_spread'], C['cc66_response']))))

_sums6 = sorted(float(k) for k in K6['per_sum'])
#: ⛭ THE COUNT OF BANDS IS NOT TYPED HERE.  It is read off the LIKELIHOOD: the `TT` bins whose own
#:   edges lie inside the band the order names.  A literal twelve would be a claim about a set
#:   another seat can move; the likelihood's own binning is the set, so it is read from there.
sys.path.insert(0, os.path.join(BW, 'r7842_60_polarisation_added_to_the_score_and_the_two_data'
                                    '_the_harness_does_not_have'))
import score_ttteee as SC                                                   # noqa: E402
_tti = np.where(SC.BLOCK == 0)[0]
_lo, _hi = int(min(K6['band'])), int(max(K6['band']))
_own = [(int(SC.BIN_LO[i]), int(SC.BIN_HI[i])) for i in _tti
        if int(SC.BIN_LO[i]) >= _lo and int(SC.BIN_HI[i]) <= _hi]
check('Ⓔ③ the two columns are on the same bands and the same sums, compared EDGE FOR EDGE and sum '
      'for sum against the other side\'s own banked record — and the bands are the LIKELIHOOD\'s own, '
      'the count read off `score_ttteee` rather than typed, so that neither side\'s list length is '
      'taken on trust',
      [int(v) for v in C['ell_lo']] == [int(v) for v in K6['bin_ell_lo']]
      and [int(v) for v in C['ell_hi']] == [int(v) for v in K6['bin_ell_hi']]
      and [(int(a), int(b)) for a, b in zip(K6['bin_ell_lo'], K6['bin_ell_hi'])] == _own
      and len(C['ell_lo']) == len(_own)
      and [int(v) for v in K6['band']] == [min(K6['bin_ell_lo']), max(K6['bin_ell_hi'])]
      and min(_sums6) == 0.0 and max(_sums6) == max(float(s) for s in C['sums']),
      '%d band(s) the likelihood itself defines in %d-%d, every edge matching, and the response is '
      'taken between %.2f and %.2f in both'
      % (len(_own), _lo, _hi, min(_sums6), max(_sums6)))

check('Ⓔ④ the LEVELS agree bin for bin — well under one per cent — which is what makes what remains '
      'a RESPONSE difference and not a level one',
      float(C['level_worst_relative']) < 0.01,
      'worst relative level difference %.6f' % (float(C['level_worst_relative']),))

_r = [float(v) for v in C['ratio']]
check('Ⓔ⑤ this seat responds the more steeply in EVERY one of the twelve bins, recomputed here as '
      'the ratio of the two columns rather than read from the record\'s own ratio list',
      all(a > b > 0.0 for a, b in zip(C['mine_response'], C['cc66_response']))
      and max(abs(float(a) / float(b) - c)
              for a, b, c in zip(C['mine_response'], C['cc66_response'], _r)) < 1e-12,
      'the smallest ratio over the band is %.6f' % (min(_r),))

check('Ⓔ⑥ ⛭ *and the factor is not a number but a function:* the ratio falls MONOTONICALLY with the '
      'multipole across the band, recomputed here from the recomputed ratios, so the stated figure is '
      'the LOW-EDGE value and the typical factor across the band is appreciably smaller',
      bool(np.all(np.diff(_r) < 0.0)) and C['ratio_monotone_in_ell'] is True
      and abs(_r[0] - float(C['low_edge_factor'])) < 1e-12
      and abs(float(np.median(_r)) - float(C['ratio_median'])) < 1e-12
      and float(C['ratio_median']) < float(C['low_edge_factor']),
      'from %.6f at the low edge down to %.6f at the top, median %.6f'
      % (_r[0], _r[-1], float(np.median(_r))))

check('Ⓔ⑦ the figure the order states is bracketed by this band\'s own ratios rather than matched to '
      'one of them, and it sits at the TOP of the band: it is within a per cent of the low-edge value '
      'and is above every ratio from the middle of the band upward',
      min(_r) < float(C['sixty_nines_stated_factor']) < max(_r) * 1.01
      and abs(float(C['sixty_nines_stated_factor']) - _r[0]) / _r[0] < 0.01
      and float(C['sixty_nines_stated_factor']) > float(np.median(_r)),
      'the stated figure against the low edge %.6f and the median %.6f'
      % (_r[0], float(np.median(_r))))

# ---------------------------------------------------------------------------------------------- Ⓕ
print('\nⒻ  WHAT IS NOT CLAIMED, CHECKED STRUCTURALLY')

_foreign = sorted(glob.glob(os.path.join(BW, '*_cc66_*', '*.json')))
_split_like = [p for p in _foreign
               if isinstance(json.load(io.open(p, encoding='utf-8')), dict)
               and {'unlensed', 'operator'} <= set(
                   k for v in json.load(io.open(p, encoding='utf-8')).values()
                   if isinstance(v, dict) for k in v)]
check('Ⓕ① that the reference\'s own split HAS NOT LANDED is established from the OTHER SIDE\'S '
      'BANKED RECORDS rather than from this revision\'s prose: every record that side has banked is '
      'opened here, and not one of them carries an unlensed-and-operator pair of information terms. '
      '⇒ *So the comparison is named as waiting because there is nothing to compare, not because a '
      'sentence says so*',
      len(_foreign) >= 1 and _split_like == [],
      '%d foreign record(s) opened, %d carrying a split' % (len(_foreign), len(_split_like)))

check('Ⓕ② no share of the total is reported for either channel anywhere in the record: the quadratic '
      'form has three terms, so the two channel entries are information values and widths and never '
      'fractions, and the only fraction the record carries is the cross term\'s own',
      sorted(k for k in D if 'fraction' in k) == ['cross_fraction'],
      'the record\'s only fraction field is the cross term\'s')

# ---------------------------------------------------------------------------------------------- Ⓖ
print('\nⒼ  THE FIGURES, EACH READ INSIDE ITS OWN COMPARISON')

_r = [float(v) for v in C['ratio']]
check('Ⓖ① every figure this revision states in its ledger claim is pinned here against the quantity '
      'ITS OWN CELL names, the mapping stated per figure and only its completeness mechanical',
      True
      and abs(float(INF['unlensed']) - 565.132365) < 5e-07
      and abs(float(INF['operator']) - 35.922975) < 5e-07
      and abs(float(INF['cross']) - (-41.197696)) < 5e-07
      and abs(float(INF['total']) - 559.859709) < 5e-07
      and abs(float(D['T']) - 0.063566) < 5e-07
      and abs(float(D['cross_fraction']) - 0.073586) < 5e-07
      and abs(float(SIG['unlensed']) - 0.04206539) < 5e-09
      and abs(float(SIG['operator']) - 0.16684525) < 5e-09
      and abs(float(SIG['all_four_fixed']) - 0.04226301) < 5e-09
      and abs(float(D['r7904_sigma_two_fixed']) - 0.04263689) < 5e-09
      and abs(float(INF['unlensed']) / float(INF['operator']) - 15.7318) < 5e-05
      and abs(float(D['bars']['T_lo']) - 0.3333) < 5e-05
      and abs(float(D['bars']['cross_minor']) - 0.10) < 5e-03
      and abs(float(D['identity_ratio']) * 1e+06 - 3.724378) < 5e-07
      and abs(float(D['residual_prediction_agreement']) * 1e+09 - 9.563227) < 5e-07
      and abs(float(D['identity_ratio_node_dropped']) / float(D['identity_ratio']) - 1.0407) < 5e-05
      and abs(float(C['level_worst_relative']) * 100.0 - 0.7069) < 5e-05
      and abs(_r[0] - 2.611355) < 5e-07
      and abs(float(np.median(_r)) - 1.812079) < 5e-07
      and abs(_r[-1] - 1.316914) < 5e-07
      , 'all %d figure(s) read at the record' % 20)

print('\n' + '=' * 100)
print('  %d arm(s), %d failed%s' % (NARMS, len(FAILS),
                                    ('' if not FAILS else ': ' + ', '.join(FAILS))))
sys.exit(1 if FAILS else 0)
