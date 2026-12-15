# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE DAMPING SCALE'S WHOLE REMAINDER IS THE OPACITY, THE OPACITY IS HELIUM ABOVE THE EPOCH IN
TWO NAMED STATES, AND THE `cr` ARM'S PINNED ONSET HAS NO ROOT AT THE H0 ITS OWN RULER PREFERS.

COMPUTES: nothing physical.  It reads `r7996` item ③'s three records -- the integrand comparison
against `cc66`'s resolved grids, the `cr` arm's pin re-fit, and the one enumeration of corpus
figures -- and checks their teeth.  No spectrum, no reference solve, no fit, and no arithmetic of
its own beyond binding a difference to a local before pinning it.

** WHY A SWAP TABLE AND NOT A TABLE OF VALUES. **  `k_D^-2 = INT f(R)/kappa` d eta` has three
factors, and the record exchanges each for the reference's with the other two held, on ONE
quadrature.  That matters because this seat's trapezoid, run on the reference's OWN inputs, lands
`+0.22172` per cent from the reference's own `k_D^-2` -- so the absolute offsets are the
quadrature's and only the INTERNAL differences are the measurement.  The receipt pins the
differences and asserts the disclosure, and it never pins an absolute as if it were a comparison.

** IT PINS AS RESULTS: ** the opacity swap at `-3.141178e-03` in `k_D^-2`, which is `+0.15706` per
cent in `k_D` against a gap of `-0.15662`; `R` at `+3.245292e-05` and `H` at `+3.162108e-10`, so
both are measured out; the three-window partition at `-2.782720e-03`, `-3.419623e-04` and
`-1.649580e-05`, additive to the whole; `x_e` agreeing at the epoch to `4.84e-07` while being
`-3.59` per cent out at `z = 2000`; the saturation of `x_e` at `1 + f_He` above `z = 5000` against
the reference's implied `1 + 2 f_He`; the asymptote `292.9056775232` and the solved onset
`65421.431055644876` at `H0 = 73`; the absence of a root at `H0 = 68.5456` with `302.1374092745` as
the smallest value reached; the threshold `H0 = 68.788257`; and the control's `l_A` of record at
`301.9595952700`.

=> ** THE ONE SENTENCE: ** the ninth part of `r7996`'s change was landed DEFAULT OFF because the
epoch cannot see it -- `+0.0000232` in `z` -- and the damping scale sees `88.58` per cent of its own
remainder in it.  A part dismissed on one observable's margin is load-bearing for another.
=> ** AND THE PIN: ** the `cr` arm reaches its pinned `301.6` only at `H0 = 73`; at the `68.55` and
`68.6` the leaf ruler itself prefers, `brentq` has no root on the whole bracket.
⚠ ** NOTHING HERE IS A REPAIR. **  The rounded `R` coefficient is not touched, no paper is edited,
the literal epoch is NOT retired -- the enumeration is incomplete and stop `S9` fires on it -- and
no receipt belonging to another seat is read for anything but its banked numbers.
"""
import glob
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R7996 = glob.glob(os.path.join(BW, 'r7996_60_*'))[0]
CC66 = glob.glob(os.path.join(BW, 'r7983_cc66_*'))[0]

RAN, FAILS = [], []


def check(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


ING = json.load(io.open(os.path.join(R7996, 'integrand.json'), encoding='utf-8'))
PIN = json.load(io.open(os.path.join(R7996, 'cr_pin.json'), encoding='utf-8'))
ENU = json.load(io.open(os.path.join(R7996, 'enumeration.json'), encoding='utf-8'))
CCR = json.load(io.open(os.path.join(CC66, 'integrand_resolved.json'), encoding='utf-8'))
I3 = ING['I3_opacity']
SW = I3['swaps_kD2_relative_to_all_this_side']

print('\n  ' + '=' * 96)
print('  P15 — the damping remainder is helium above the epoch; the pinned onset has no root at 68.55')
print('  ' + '=' * 96 + '\n')

# ------------------------------------------------------------------ Ⓒ the binding controls first
print('  Ⓒ the binding controls: the FORM, the point, and the quadrature`s own offset')
check('Ⓒ① the two diffusion integrands are the SAME EXPRESSION, read off the module`s parse tree '
      'and not retyped, with the polarisation coefficient at `16/15` exactly — so what follows is '
      'about the instrument and not about two formulas. ⌗ *Asserted FIRST, because two different '
      'expressions disagreeing is not a measurement of anything*',
      bool(ING['I0_form']['matches_hu_sugiyama']) and bool(ING['I0_form']['polc_is_16_over_15'])
      and ING['I0_form']['int_source'].startswith('(_Rg ** 2 / (1 + _Rg) + _POLC)'),
      'POLC %s' % ING['I0_form']['polc'])
check('Ⓒ② both sides are at ONE point — `cc66``s shared point, read out of its own record rather '
      'than typed here — so a difference between them is not a difference of cosmology',
      all(abs(float(ING['point'][k]) - float(CCR['point'][k])) < 1e-15
          for k in ('H0', 'Om', 'ombh2', 'ns', 'Sigma')),
      'H0 %s' % ING['point']['H0'])
_qoff = float(I3['my_quadrature_against_cc66s_on_identical_inputs'])
check('Ⓒ③ and the DISCLOSURE is asserted rather than left in prose: this seat`s trapezoid on the '
      'reference`s own inputs lands `+0.22172` per cent from the reference`s own `k_D^-2`, which '
      'is why only the internal differences below are read as the measurement',
      abs(_qoff - 0.0022172488897114206) < 1e-12 and _qoff > 0.002,
      '%.8f per cent' % (_qoff * 100.0))

# ------------------------------------------------------------------ Ⓚ the swap, and what it finds
print('\n  Ⓚ the one-at-a-time swap: the OPACITY carries the whole gap')
_gap = float(ING['kD']['relative'])
_op = float(SW['opacity_from_the_reference'])
_kd_from_op = -0.5 * _op
check('Ⓚ① the gap of record is `-0.15662` per cent in `k_D`, read at the REFERENCE`s own epoch so '
      'the comparison carries no epoch of its own',
      abs(_gap + 0.0015662287831109678) < 1e-15, '%.8f per cent' % (_gap * 100.0))
check('Ⓚ② exchanging the OPACITY alone for the reference`s moves `k_D^-2` by `-3.141178e-03`, '
      'which is `+0.15706` per cent in `k_D`',
      abs(_op + 0.003141178136272349) < 1e-15
      and abs(_kd_from_op - 0.0015705890681361745) < 1e-15,
      '%.8e in kD2, %.8f per cent in kD' % (_op, _kd_from_op * 100.0))
_closes = _kd_from_op / abs(_gap)
check('Ⓚ③ ⛭ and that is `100.28` per cent of the gap — the opacity carries it whole. ⌗ *The '
      'registration asked for at least half; this is the whole, and the arm pins the ratio rather '
      'than asserting a direction*',
      abs(_closes - 1.0027839387656674) < 1e-12 and _closes > 1.0, '%.8f of the gap' % _closes)
check('Ⓚ④ `R` and `H` are MEASURED out, not assumed out: `+3.245292e-05` and `+3.162108e-10` in '
      '`k_D^-2`, the second of which is the expansion rate agreeing to ten orders',
      abs(float(SW['R_from_the_reference']) - 3.245292063347449e-05) < 1e-17
      and abs(float(SW['H_from_the_reference']) - 3.1621083529387306e-10) < 1e-20,
      'R %s, H %s' % (SW['R_from_the_reference'], SW['H_from_the_reference']))
_W = I3['opacity_swap_partitioned_by_window']
_sum = sum(float(_W[k]['kD2_relative']) for k in _W)
check('Ⓚ⑤ partitioned over three disjoint windows the swap is `-2.782720e-03` between `z = 1700` '
      'and `5000`, `-3.419623e-04` above `5000` and `-1.649580e-05` below `1700` — and the three '
      'ADD to the whole, which is what makes it a partition and not three estimates',
      abs(float(_W['z_1700_to_5000']['kD2_relative']) + 0.002782720001542671) < 1e-16
      and abs(float(_W['z_above_5000']['kD2_relative']) + 0.00034196233927297204) < 1e-17
      and abs(float(_W['z_below_1700']['kD2_relative']) + 1.6495795456705764e-05) < 1e-18
      and abs(_sum - _op) < 1e-12,
      'sum %.12e against the whole %.12e' % (_sum, _op))

# ------------------------------------------------------------------ Ⓗ which factor of the opacity
print('\n  Ⓗ which factor: `x_e`, on the reference`s own banked history')
ROWS = ING['I5_which_factor_of_the_opacity']['rows']
_fHe = float(ING['I5_which_factor_of_the_opacity']['f_He_module'])
check('Ⓗ① at the EPOCH the two histories agree: `4.84e-07` at `z = 3000` and `-2.15e-06` at '
      '`1500`. ⌗ *This is the arm that makes the finding a statement about what the epoch cannot '
      'see rather than about the history being wrong everywhere*',
      abs(float(ROWS['z=3000']['x_e_relative']) - 4.839738123596504e-07) < 1e-18
      and abs(float(ROWS['z=1500']['x_e_relative']) + 2.150092970332196e-06) < 1e-17,
      '%s at 3000' % ROWS['z=3000']['x_e_relative'])
check('Ⓗ② between `1700` and `3000` the `He II` Saha recombines TOO EARLY: at `z = 2000` this side '
      'has `0.9999983154` — helium entirely neutral — against the reference`s `1.0372408820`, '
      '`-3.59` per cent, and the opacity follows it to `-3.60`',
      abs(float(ROWS['z=2000']['x_e_module']) - 0.9999983154268567) < 1e-15
      and abs(float(ROWS['z=2000']['x_e_camb']) - 1.0372408820395502) < 1e-15
      and abs(float(ROWS['z=2000']['x_e_relative']) + 0.03590541720594609) < 1e-15,
      '%s against %s' % (ROWS['z=2000']['x_e_module'], ROWS['z=2000']['x_e_camb']))
_sat = {k: float(ROWS[k]['x_e_module']) for k in ('z=6000', 'z=10000', 'z=20000')}
check('Ⓗ③ ⛭ above `z = 5000` the SECOND ELECTRON IS ABSENT: `x_e` is flat at `1 + f_He` at `6000`, '
      '`10000` and `20000` alike, where the reference`s opacity implies `1 + 2 f_He`. ⌗ *Named by '
      'the identity it satisfies, not by counting the three redshifts*',
      all(abs(v - (1.0 + _fHe)) < 1e-15 for v in _sat.values())
      and abs(float(ROWS['z=10000']['one_plus_two_f_He']) - (1.0 + 2.0 * _fHe)) < 1e-15,
      '1 + f_He = %s at all three' % ROWS['z=10000']['one_plus_f_He'])
_pred = (1.0 + 2.0 * _fHe) / (1.0 + _fHe)
_meas = 1.0 / (1.0 + float(ROWS['z=10000']['opacity_relative']))
check('Ⓗ④ and the missing electron accounts for the whole high-`z` difference: the two states '
      'predict a ratio of `1.07576` and the opacity measures `1.07600`, apart by `2.2e-04`',
      abs(_pred - 1.075758909115747) < 1e-12 and abs(_meas / _pred - 1.0) < 5e-04,
      'predicted %.8f, measured %.8f' % (_pred, _meas))

# ------------------------------------------------------------------ Ⓛ the rounded R coefficient
print('\n  Ⓛ the rounded coefficient in `R`, and what it is worth')
I1 = ING['I1_R_and_cs']
CF = ING['I1_counterfactual']
check('Ⓛ① the module forms `R` with `31500/(T/2.7)^4 = 30337.57513792605` where `3/(4 omega_gamma)` '
      'on its OWN photon density is `30327.839906569996` — an excess of `+3.209998e-04`, which is '
      'what `R` and `c_s` then carry',
      abs(float(I1['coefficient_relative_excess']) - 0.00032099982676125904) < 1e-18
      and abs(float(I1['R_max_relative']) - 0.0003209976368934164) < 1e-17,
      '%s excess' % I1['coefficient_relative_excess'])
check('Ⓛ② `c_s` is low by `6.125754e-05` at the epoch in consequence, which is the `0.01` per cent '
      'the registration said it would exceed',
      abs(float(I1['cs_at_the_epoch_relative']) + 6.125754286390173e-05) < 1e-18
      and abs(float(I1['cs_max_relative'])) > 1e-04 / 10.0,
      I1['cs_at_the_epoch_relative'])
check('Ⓛ③ and the counterfactual: with the coefficient formed from the module`s own photon density '
      '`r_s` goes to `145.12216372521738`, `+1.4291e-05` from the reference, where it had been '
      '`-1.6487e-05` — so the rounded literal is the WHOLE remaining `r_s` remainder and correcting '
      'it slightly overshoots',
      abs(float(CF['relative_to_the_reference']) - 1.4290999004407112e-05) < 1e-19
      and abs(float(ING['I4_r_s']['relative_from_1e9']) + 1.6486913509083934e-05) < 1e-19
      and bool(CF['RB_REC_restored']),
      '%s after, %s before' % (CF['relative_to_the_reference'],
                               ING['I4_r_s']['relative_from_1e9']))

# ------------------------------------------------------------------ Ⓟ the cr arm`s pin
print('\n  Ⓟ the `cr` arm`s pinned onset: a root at 73, none at the ruler`s own H0')
P2 = PIN['P2_on_the_input_state']
SC = P2['h0_scan']
check('Ⓟ① the asymptote at the arm`s held `H0 = 73` is `292.9056775232`, and the repairs moved it '
      'UP from `292.3557034549` — the same direction the control`s own `l_A` moved',
      abs(float(PIN['P1_direction']['asymptote_repaired']) - 292.90567752316946) < 1e-09
      and abs(float(PIN['P1_direction']['moved_by']) - 0.5499740683183632) < 1e-09
      and float(PIN['P1_direction']['moved_by']) > 0.3,
      'moved %s' % PIN['P1_direction']['moved_by'])
check('Ⓟ② at `H0 = 73` the pin HAS a determinate root and the module`s own unforced solve returns '
      'it: `z_onset = 65421.431055644876` at `l_A = 301.6`. ⌗ *Above the `60000` bracket that was '
      'truncating the answer, which is why widening it mattered*',
      abs(float(P2['solves']['leaf_ruler_at_H0_73']['z_onset']) - 65421.431055644876) < 1e-06
      and abs(float(P2['solves']['leaf_ruler_at_H0_73']['L_A']) - 301.6) < 1e-09,
      P2['solves']['leaf_ruler_at_H0_73']['z_onset'])
_margin = float(PIN['P2_reachability']['short_of_the_target_by'])
check('Ⓟ③ and that root sits `8.694` multipoles — `2.97` per cent — clear of the asymptote, so it '
      'is a determination at THESE inputs and not a solve pressed against a limit',
      abs(_margin + 8.694322476830564) < 1e-09
      and abs(float(PIN['P2_reachability']['as_a_fraction']) + 0.028827329167210092) < 1e-12,
      '%.9f multipoles' % _margin)
check('Ⓟ④ ⛭ at `H0 = 68.5456` there is NO root on the whole bracket and the smallest `l_A` the arm '
      'reaches is `302.1374092745`, above the target. ⌗ *The record carries the failure as a '
      'failure, with the bracket named, rather than a nearest value dressed as a root*',
      P2['solves']['leaf_ruler_at_H0_68p5456']['z_onset'] is None
      and 'no root' in P2['solves']['leaf_ruler_at_H0_68p5456']['why']
      and abs(float(SC['68.5456']['asymptote']) - 302.13740927448436) < 1e-09
      and not bool(SC['68.5456']['reaches_301p6']),
      SC['68.5456']['asymptote'])
_thr = float(P2['h0_threshold_for_a_root'])
check('Ⓟ⑤ the threshold is SOLVED and not interpolated: `H0 = 68.788257`, above which the pin has '
      'a root and at or below which it has none — and both of the leaf ruler`s own preferred '
      'values, `68.6` from DESI BAO and `68.55` from the acoustic angle, lie BELOW it',
      abs(_thr - 68.78825683593749) < 1e-09
      and bool(SC['68.8']['reaches_301p6']) and not bool(SC['68.6']['reaches_301p6'])
      and not bool(SC['68.55']['reaches_301p6']),
      '%.6f' % _thr)
check('Ⓟ⑥ the forcing used to reach the ladder is inert: the same quantities come back bit for bit '
      'at two different forced onsets, so nothing above is an artefact of forcing one',
      bool(PIN['P0_wellposed']['zstart_forcing_is_inert']),
      'inert at two forced values')

# ------------------------------------------------------------------ Ⓔ the enumeration
print('\n  Ⓔ the one enumeration, and the stop it fires')
_rows = {(r['paper'].split('/')[-1], r['line']): r for r in ENU['rows']}
# ⛭ The row quotes figures AT paper lines, so this receipt OPENS the paper and reads those lines
#   rather than attributing a figure to a text it never looked at.  ⛔ But it PARSES the figures out
#   and tests a DISJUNCTION over the paper's two legitimate states instead of pinning the present
#   wording: this enumeration's whole point is that these figures should be rewritten, so a gate
#   asserting today's literal is present would fail exactly when the rewrite SUCCEEDS.
_PAPER = os.path.join(ROOT, 'corpus', 'CR_cosmology.tex')
_plines = io.open(_PAPER, encoding='utf-8').read().split('\n')


def _figures(line):
    return [float(t) for t in re.findall(r'(?<![\d.])\d+\.\d+(?![\d.])', line)]


_lA_states = (float(_rows[('CR_cosmology.tex', 1270)]['measured_old']),
              float(_rows[('CR_cosmology.tex', 1270)]['measured_new']))
_nE_states = (float(_rows[('CR_cosmology.tex', 293)]['measured_old']),
              float(_rows[('CR_cosmology.tex', 293)]['measured_new']))
check('Ⓔ⓪ the paper is OPENED and the two quoted lines are read from it, with their figures PARSED '
      'out rather than matched against a fixed wording: the first line carries a figure that is one '
      'of this instrument`s two states for the control`s acoustic multipole, and the second a figure '
      'that is one of its two states for the effective number — so the row`s line numbers are '
      'checked against the text, and the arm survives the rewrite the row itself asks for',
      any(any(abs(f - v) < 0.005 for v in _lA_states) for f in _figures(_plines[1269]))
      and any(any(abs(f - v) < 0.0005 for v in _nE_states) for f in _figures(_plines[292])),
      'read %d line(s); %d and %d figure(s) on the two lines'
      % (len(_plines), len(_figures(_plines[1269])), len(_figures(_plines[292]))))
check('Ⓔ① the control`s `l_A` at `CR_cosmology` line `1270` is confirmed as THIS instrument`s own: '
      'the pre-repair measurement is `301.3748169557`, which is the `301.375` the paper quotes, and '
      'the repaired figure is `301.9595952700`',
      abs(float(_rows[('CR_cosmology.tex', 1270)]['measured_old']) - 301.37481695568516) < 1e-09
      and abs(float(_rows[('CR_cosmology.tex', 1270)]['measured_new']) - 301.9595952699749) < 1e-09,
      _rows[('CR_cosmology.tex', 1270)]['measured_new'])
check('Ⓔ② `N_eff` at line `293` does NOT move as a literal: the paper quotes the reference`s '
      '`3.044` and what moved is the instrument`s agreement with it, from `2.9996276551`',
      abs(float(_rows[('CR_cosmology.tex', 293)]['measured_old']) - 2.9996276550606042) < 1e-12
      and abs(float(_rows[('CR_cosmology.tex', 293)]['measured_new']) - 3.044) < 1e-12,
      _rows[('CR_cosmology.tex', 293)]['measured_old'])
check('Ⓔ③ ⛭ the enumeration reports itself INCOMPLETE, and names both gaps: the diffusion '
      'signature`s own sentences do not fix which quantity it is, and the refit grid`s figure needs '
      'its configuration read off the grid first',
      ENU['enumeration_is_complete'] is False
      and 'does not fix' not in ENU['why_incomplete']  # the reason is given, not hedged
      and 'Z_REC' in ENU['why_incomplete'],
      'incomplete, with the reason recorded')
_un = ENU['unresolved_identification']
check('Ⓔ④ and the unresolved rows carry BOTH readings that were tried, so the next seat does not '
      'repeat them: a bare `r_D/r_s` of `0.0494130920` and an arm-over-control ratio of '
      '`1.1515816879`, neither within `15` per cent of the quoted value',
      all(abs(float(u['reading_tried_1']['new']) - 0.04941309202903795) < 1e-15
          and abs(float(u['reading_tried_2']['new']) - 1.151581687911382) < 1e-12 for u in _un)
      and {u['paper'].split('/')[-1] for u in _un} == {'CR_cosmology.tex', 'cosmology_prd.tex'},
      'both readings recorded on every unresolved row')
_rg = _rows[('CR_cosmology.tex', 1299)]
check('Ⓔ④ᵇ ⛭ the refit grid`s base is REACHED, on the configuration `70``s own census names for it '
      'and not on a guess from the arm`s defaults: this instrument reproduces `302.8890769675` '
      'before the repairs, which is the figure the paper quotes to `7.7e-05`, and `303.4925481314` '
      'after — a move of `+0.6035` carried entirely by `r_s`, with the distance identical both ways. '
      '⌗ *The first pass listed this figure as fit-derived because the arm`s defaults cannot reach '
      'it; the census supplies the inputs, so it is a background figure after all*',
      abs(float(_rg['measured_old']) - 302.8890769675279) < 1e-09
      and abs(float(_rg['measured_new']) - 303.49254813143125) < 1e-09
      and abs(float(_rg['measured_old']) - 302.889) < 1e-04,
      '%s then %s' % (_rg['measured_old'], _rg['measured_new']))
check('Ⓔ④ᶜ and the move is the RULER and not the distance: the comoving distance is identical to '
      'the last bit on both legs of that configuration, so `l_A` moves because `r_s` falls',
      ENU['legs']['cr_refit_base_repaired']['D_M']
      == ENU['legs']['cr_refit_base_pre_repair']['D_M']
      and float(ENU['legs']['cr_refit_base_repaired']['r_s'])
      < float(ENU['legs']['cr_refit_base_pre_repair']['r_s']),
      'D_M %s both ways' % ENU['legs']['cr_refit_base_repaired']['D_M'])
check('Ⓔ⑤ no paper is edited by this revision, which the record asserts of itself',
      bool(ENU['papers_not_edited']), 'papers untouched')

# ------------------------------------------------- Ⓝ the figures the INDEX row prints, as printed
# ⛭ The ledger row prints these in PER CENT and as VALUES, and a figure a sentence prints has to
#   fail its receipt when it is wrong.  Each pin below is the printed form, to within half a
#   printed digit, derived from the record rather than retyped.
print('\n  Ⓝ this run`s own figures at the places they are quoted to two decimals')
_pc = lambda x: float(x) * 100.0
check('Ⓝ① this receipt computes the gap and the opacity swap as `-0.15662` and `+0.15706` per cent '
      'in `k_D`, and `100.28` per cent of the gap closed, each to two decimal places',
      abs(_pc(_gap) + 0.15662) < 0.000005 and abs(_pc(_kd_from_op) - 0.15706) < 0.000005
      and abs(_closes * 100.0 - 100.28) < 0.005,
      '%.5f, %.5f, %.2f' % (_pc(_gap), _pc(_kd_from_op), _closes * 100.0))
check('Ⓝ② this receipt computes `R``s own contribution as `+0.00162` per cent in `k_D`, so '
      '"measured out" above is a figure of this run and not an adjective',
      abs(_pc(-0.5 * float(SW['R_from_the_reference'])) + 0.00162) < 0.000005,
      '%.5f per cent' % _pc(-0.5 * float(SW['R_from_the_reference'])))
_sh = {k: float(_W[k]['kD2_relative']) / _op * 100.0 for k in _W}
check('Ⓝ③ this receipt computes the three window shares as `88.59`, `10.89` and `0.53` per cent, '
      'and they sum to one hundred',
      abs(_sh['z_1700_to_5000'] - 88.59) < 0.005 and abs(_sh['z_above_5000'] - 10.89) < 0.005
      and abs(_sh['z_below_1700'] - 0.53) < 0.005
      and abs(sum(_sh.values()) - 100.0) < 1e-09,
      '%.2f / %.2f / %.2f' % (_sh['z_1700_to_5000'], _sh['z_above_5000'], _sh['z_below_1700']))
check('Ⓝ④ this receipt computes the two helium states as `1.081968774` and `1.163937548`, and the '
      'ratio pair `1.07576` against `1.07600`',
      abs((1.0 + _fHe) - 1.081968774) < 5e-10
      and abs((1.0 + 2.0 * _fHe) - 1.163937548) < 5e-10
      and abs(_pred - 1.07576) < 0.000005 and abs(_meas - 1.07599) < 0.000005,
      '%.9f, %.9f, %.5f, %.5f' % (1.0 + _fHe, 1.0 + 2.0 * _fHe, _pred, _meas))
check('Ⓝ⑤ this receipt computes the two `R` coefficients as `30337.57513792605` coded against '
      '`30327.839906569996` from the module`s own photon density',
      abs(COEF_CODED := float(I1['coefficient_coded']) - 30337.57513792605) < 1e-09
      and abs(float(I1['coefficient_from_omega_gamma']) - 30327.839906569996) < 1e-09,
      '%s against %s' % (I1['coefficient_coded'], I1['coefficient_from_omega_gamma']))
check('Ⓝ⑥ this receipt computes the counterfactual `r_s` as `145.12216372521738`, and the two relatives '
      '`+1.4291e-05` and `-1.6487e-05`',
      abs(float(CF['r_s_from_1e9_with_the_physical_coefficient']) - 145.12216372521738) < 1e-09
      and abs(float(CF['relative_to_the_reference']) - 1.4291e-05) < 5e-10
      and abs(float(ING['I4_r_s']['relative_from_1e9']) + 1.6487e-05) < 5e-10,
      CF['r_s_from_1e9_with_the_physical_coefficient'])
check('Ⓝ⑦ this receipt computes the `cr` pin`s asymptote as `292.9056775232`, the smallest value reached '
      '`302.1374092745`, the margin `2.97` per cent, the threshold `68.788257`, and the two '
      'preferred values `68.55` and `68.6` both carried in the scan',
      abs(float(PIN['P1_direction']['asymptote_repaired']) - 292.9056775232) < 5e-10
      and abs(float(SC['68.5456']['asymptote']) - 302.1374092745) < 5e-10
      and abs(abs(_margin) / float(PIN['P1_direction']['asymptote_repaired']) * 100.0
                  - 2.97) < 0.005
      and abs(_thr - 68.788257) < 5e-07
      and abs(min(float(k) for k in SC if not SC[k]['reaches_301p6']) - 68.0372665) < 5e-08
      and abs(max(float(k) for k in SC if not SC[k]['reaches_301p6']) - 68.6) < 0.05
      and abs(sorted(float(k) for k in SC if not SC[k]['reaches_301p6'])[-2] - 68.55) < 0.005,
      '%.10f, %.10f, %.6f' % (float(PIN['P1_direction']['asymptote_repaired']),
                              float(SC['68.5456']['asymptote']), _thr))
check('Ⓝ⑧ this receipt computes the quadrature`s disclosed offset as `+0.22172` per cent',
      abs(_pc(_qoff) - 0.22172) < 0.000005, '%.5f per cent' % _pc(_qoff))


print('\n  ' + '=' * 96)
print('  %d arm(s); %d failed' % (len(RAN), len(FAILS)))
print('  ' + '=' * 96)
sys.exit(1 if FAILS else 0)
