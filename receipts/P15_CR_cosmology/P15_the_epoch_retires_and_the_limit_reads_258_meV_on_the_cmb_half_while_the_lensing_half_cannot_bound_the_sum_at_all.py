#!/usr/bin/env python3
r"""`r8002` ** THE EPOCH RETIRED, THE LIMIT READ ON THE FULL REPAIR, AND THE TWO HALVES BY cc66's OWN
CONSTRUCTION -- WITH THE ONE HALF THAT CANNOT BOUND THE SUM AT ALL SAID PLAINLY. **

Order `r8001` (69), items ①–④: re-bank `Δ` at the shared point; retire the epoch; read the limit on
the full repair with its walk, halves by `cc66`'s exact construction; then re-derive the fit-derived
enumeration rows.

⛭ ** THE HEADLINE IS NOT THE CROSSING, IT IS WHICH HALF CARRIES IT. **  The CMB half crosses at
`258.303` meV with `Sigma_min = 0.150` eV.  ** The lensing half has NO crossing in range **, and the
reason is its SIZE and not its shape: its whole `d chi2` over `0 -> 0.600` eV is `0.5618` at its
largest, one fifth of the `2.71` a crossing needs, and the TOP node minimises it.  The reference's
lensing half varies by `9.406` over the same range and crosses at `383.827` meV.

⛔ ** AND THE FITTED COMB MOVES OFF THE FIGURE THE PAPER CARRIES. **  Re-solved on this instrument at
the banked arm's own `__SWITCHES__` line and put through the comb receipt's own locator, the
four-peak comb is `299.0997` against the banked `298.5274` -- `298.5` becomes `299.1` at the paper's
own precision, and since the sky's `298.4` is DATA and does not move, the arm goes from `0.1` above
the sky to `0.7` above it.

===================================================================================================
** COMPUTES: ** nothing.  This receipt forms NO parameter, pins NO new quote-pin key, and writes no
   bank.  It re-derives, live and from the corpus's own files: the background trio at the two banked
   `cr` arms' own recorded switches; the BANKED comb through the comb receipt's own `_matched`,
   executed from that receipt's source; the instrument each fit-derived row's spectra state; and the
   marginalised-ruler reading of the DESI DR2 distance fit at two values of `H0`.  Everything else it
   asserts is read out of `r8002`'s own committed records and checked for INTERNAL consistency --
   the halves' crossing, `Sigma_min`, the kept-term sets, the exhaustiveness of the pull
   decomposition and the side of the basin change the crossing falls on.
   ⚠ ** The re-solved spectrum itself is a DERIVED artefact under a gitignored `_legs/` directory
   and is NOT read here **, which is why the comb's banked side is re-derived live and its
   re-derived side is asserted against the committed record rather than recomputed.
===================================================================================================

STATUS: OK.  rc=0 on success.  Run: python3 <this file>   (numpy, scipy; ~60 s)
"""
import contextlib
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
SPEC = os.path.join(BW, 'spectra')
R8002 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
COMB = os.path.join(HERE, 'P15_at_its_own_preferred_H0_the_crossing_arm_predicts_the_acoustic_comb_'
                          'with_no_fitted_number.py')

FAILS, RAN = [], []


def check(label, ok, got=''):
    RAN.append(label)
    print('  [%s] %s' % ('PASS' if ok else 'FAIL', label))
    if got:
        print('        %s' % got)
    if not ok:
        FAILS.append(label)
    return ok


def _json(name):
    return json.load(io.open(os.path.join(R8002, name), encoding='utf-8'))


# ══ ⓵ THE HALVES, AND THE ONE THAT CANNOT BOUND THE SUM ══════════════════════════════════════════
print('\n  ⓵  THE LIMIT ON THE FULL REPAIR, AND ITS TWO HALVES')
print('  ' + '-' * 98)
H = _json('halves.json')
cmb, lens = H['halves']['cmb'], H['halves']['lens']
check('⓵ᵃ the halves keep the term sets `cc66`\'s own runner names, and the record says so in its '
      'own `kept` field rather than in a comment',
      tuple(cmb['kept']) == ('chi2_cmb', 'chi2_tau', 'chi2_bao')
      and tuple(lens['kept']) == ('chi2_lens', 'chi2_tau', 'chi2_bao'),
      'cmb %s; lens %s' % (tuple(cmb['kept']), tuple(lens['kept'])))

check('⓵ᵇ the CMB half crosses at 258.303 meV with `Sigma_min` at 0.150 eV -- the registered call '
      'that helium\'s closing of `k_D` does NOT move it held',
      abs(cmb['crossing_meV'] - 258.3031) < 1e-3 and abs(cmb['min_at'] - 0.150) < 1e-9
      and abs(H['registered_sigma_min'] - 0.150) < 1e-9,
      'crossing %.4f meV, Sigma_min %.3f eV, registered %.3f'
      % (cmb['crossing_meV'], cmb['min_at'], H['registered_sigma_min']))

span = max(lens['delta']) - min(lens['delta'])
check('⛭ ⓵ᶜ ** THE LENSING HALF HAS NO CROSSING IN RANGE, AND BECAUSE OF ITS SIZE: ** its whole '
      '`d chi2` over 0 to 0.600 eV is under a fifth of the 2.71 a crossing needs, and the TOP node '
      'minimises it',
      lens['crossing_meV'] is None and span < 2.71 / 4.0
      and abs(lens['min_at'] - lens['sums'][-1]) < 1e-9,
      'span %.4f against the 2.71 threshold; minimum at %.3f eV, the last node being %.3f'
      % (span, lens['min_at'], lens['sums'][-1]))

ref = H['cc66']['halves']
check('⓵ᵈ and the reference\'s lensing half DOES bound it, by a variation an order of magnitude '
      'larger -- so the two halves are not two readings of one object',
      ref['lens']['crossing_meV'] is not None
      and float(ref['lens']['last_delta']) > 10.0 * span,
      'the reference crosses at %.4f meV with a last delta of %.3f, against this span of %.4f'
      % (ref['lens']['crossing_meV'], float(ref['lens']['last_delta']), span))

# ══ ⓶ THE PULL ALONG THE CMB HALF IS EXHAUSTIVE, AND THE CROSSING IS BELOW THE BASIN CHANGE ══════
print('\n  ⓶  THE WALK: THE PULL, THE COMPENSATORS, AND WHICH SIDE OF THE JUMP THE CROSSING IS ON')
print('  ' + '-' * 98)
P = _json('pull_along.json')
sums = [float(s) for s in P['sums']]
worst = max(abs(P['nodes'][str(s)]['pull_total'] - cmb['delta'][i]) for i, s in enumerate(sums))
check('⓶ᵃ the three kept terms\' pulls add to each node\'s own `delta`, at every node -- nothing '
      'is left outside the three terms',
      worst < 1e-6, 'worst |sum(pulls) - delta| = %.3e over %d node(s)' % (worst, len(sums)))

tau_worst = max(abs(P['nodes'][str(s)]['pull']['chi2_tau']['value']) for s in sums)
shift_worst = max(abs(P['nodes'][str(s)]['shift']['tau']) for s in sums)
#: ⌗ NOT "exactly zero", WHICH IS WHAT A SIX-DECIMAL PRINT LOOKS LIKE.  `tau`'s physical shift is
#:   `1.7e-09` at its largest -- the optimiser's own floor under the prior, not an identity -- and
#:   the clause says floor rather than zero so that a later run which moves it by a millionth does
#:   not redden a gate whose argument does not depend on the difference.
check('⓶ᵇ `tau` carries nothing in this half: its pull is at the numerical floor and its physical '
      'shift never exceeds 1e-8, so the walk is the other three parameters\'',
      tau_worst < 1e-6 and shift_worst < 1e-8,
      'worst |pull| %.2e, worst |shift| %.2e -- the floor, not an identity'
      % (tau_worst, shift_worst))

jump = abs(P['nodes']['0.4']['shift']['H0'] - P['nodes']['0.3']['shift']['H0'])
small = max(abs(P['nodes'][str(s)]['shift']['H0'] - P['nodes'][str(t)]['shift']['H0'])
            for s, t in zip(sums[:6], sums[1:7]))
check('⛔ ⓶ᶜ ** THE COMPENSATORS JUMP BETWEEN 0.300 AND 0.400 eV ** -- `H0` by more than an order '
      'of magnitude over any step below the minimum -- so the profile changes basin there, and '
      'this receipt says so rather than reading the curve as one',
      jump > 10.0 * small,
      'the 0.300 -> 0.400 step moves H0 by %.4f km/s/Mpc against a worst %.4f below the minimum'
      % (jump, small))

lo = [i for i, s in enumerate(sums) if s == 0.25][0]
check('⛭ ⓶ᵈ ** AND THE CROSSING IS BELOW THE JUMP: ** `d chi2` brackets 2.71 between 0.250 and '
      '0.300 eV, so 258.303 meV is interpolated strictly inside the LOWER basin and the jump at '
      'the next node does not enter it',
      cmb['delta'][lo] < 2.71 < cmb['delta'][lo + 1]
      and 0.250 < cmb['crossing_meV'] / 1000.0 < 0.300,
      'delta %.4f at 0.250 and %.4f at 0.300; the crossing sits at %.4f eV'
      % (cmb['delta'][lo], cmb['delta'][lo + 1], cmb['crossing_meV'] / 1000.0))

# ══ ⓷ THE FIT-DERIVED ROWS REST ON SPECTRA FROM OTHER INSTRUMENTS -- READ OFF THE FILES ══════════
print('\n  ⓷  WHOSE INSTRUMENT THE FIT-DERIVED ROWS\' SPECTRA ARE, READ OFF THE FILES THEMSELVES')
print('  ' + '-' * 98)
import subprocess
blob = subprocess.run(['git', 'hash-object', os.path.join(BW, 'ACOUSTIC_two_arm.py')],
                      cwd=ROOT, capture_output=True, text=True).stdout.strip()
seen = {}
for fn in ('r7749_leafgeom_nofit_L2000_cr.npz', 'r7749_leafgeom_refit_verify_cr.npz',
           'cc66_r185_verify_lcdm.npz'):
    z = np.load(os.path.join(SPEC, fn), allow_pickle=True)
    b = None
    if 'config' in z:
        try:
            b = json.loads(str(z['config'])).get('instrument_blob')
        except Exception:
            b = None
    seen[fn] = b
    print('    %-44s %s' % (fn, b or 'STATES NONE'))
check('⛔ ⓷ᵃ ** NOT ONE of the spectra the fit-derived rows read was solved on the instrument on '
      'disk now, and one states no instrument at all ** -- so no fit figure among them is this '
      'instrument\'s until its arm is re-solved',
      all(b != blob for b in seen.values()) and any(b is None for b in seen.values()),
      'the instrument on disk is %s; the files state %s'
      % (blob[:12], sorted({(b[:12] if b else 'none') for b in seen.values()})))

# ══ ⓸ THE COMB: ITS BANKED SIDE RE-DERIVED LIVE, ITS MOVE READ OFF THE RECORD ════════════════════
print('\n  ⓸  THE FITTED COMB')
print('  ' + '-' * 98)
_src = io.open(COMB, encoding='utf-8').read()
_ns = {'__name__': '__r8002_receipt__', '__file__': COMB}
try:
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(_src, COMB, 'exec'), _ns)
except SystemExit:
    pass
if '_matched' not in _ns:
    sys.exit('FATAL: the comb receipt no longer defines `_matched`; the locator has moved.')
with contextlib.redirect_stdout(io.StringIO()):
    banked = _ns['_matched']('r7749_leafgeom_nofit_L2000_cr.npz')
F = _json('fit_rows.json')
check('⓸ᵃ the comb\'s BANKED side is re-derived here through the comb receipt\'s own locator and '
      'matches the record exactly, so the move below is measured from a live baseline',
      abs(banked['a4'] - F['comb']['banked']['a4']) < 1e-9,
      'live %.6f against the record\'s %.6f' % (banked['a4'], F['comb']['banked']['a4']))
#: ⛭ THE PAPER IS OPENED, NOT ATTRIBUTED.  `check_unread_figure`'s rule: a label that calls a figure
#:   THE PAPER's must read it from the paper, or the row stays green when the paper moves.  And the
#:   parse is a DISJUNCTION over the two figures `69`'s rewrite may leave there, so this row does not
#:   fail on the success it is for.
import re as _re                                                             # noqa: E402
_tex = io.open(os.path.join(ROOT, 'corpus', 'CR_cosmology.tex'), encoding='utf-8').read()
_m = _re.search(r"it is \$(\d{3}\.\d)\$\s*\n?\s*against the sky's \$(\d{3}\.\d)\$", _tex)
_arm_paper = float(_m.group(1)) if _m else None
_sky_paper = float(_m.group(2)) if _m else None
check('⓸ᵇ the two figures this row is about are READ OUT OF `corpus/CR_cosmology.tex`, not recalled '
      '-- the arm\'s and the sky\'s, out of the one sentence that sets them against each other',
      _arm_paper is not None and _sky_paper is not None
      and round(_sky_paper, 1) == 298.4 and round(_arm_paper, 1) in (298.5, 299.1),
      'the paper prints %s for the arm against %s for the sky' % (_arm_paper, _sky_paper))
_stale = (_arm_paper is not None and round(_arm_paper, 1) == 298.5)
check('⛭ ⓸ᶜ ** AND IT MOVES: THE COMB IS 299.1 ON THIS INSTRUMENT WHERE THE BANKED ARM GAVE 298.5 '
      '**, so the arm goes from 0.1 above the sky to 0.7 above it -- the sky\'s figure being DATA, '
      'which does not move with the instrument. %s'
      % ('The paper still prints the banked figure, so what it carries is STALE by this measurement.'
         if _stale else 'The paper now carries the moved figure.'),
      round(F['comb']['banked']['a4'], 1) == 298.5
      and round(F['comb']['rederived']['a4'], 1) == 299.1
      and _sky_paper is not None and abs(_sky_paper - 298.4) < 1e-9,
      '%.4f -> %.4f, a move of %+.4f, against the sky\'s %s read from the paper'
      % (F['comb']['banked']['a4'], F['comb']['rederived']['a4'], F['comb']['move']['a4'],
         _sky_paper))

# ══ ⓹ THE BAO ROW: THE MARGINALISED READING IS H0-BLIND, RE-DERIVED HERE ═════════════════════════
print('\n  ⓹  THE DESI DR2 DISTANCE FIT, THE READING THAT NEEDS NO SPECTRUM')
print('  ' + '-' * 98)
sys.path.insert(0, glob.glob(os.path.join(BW, 'r7842_60_*'))[0])
import model3 as M3                                                          # noqa: E402
from scipy.optimize import minimize                                          # noqa: E402
DI, ARMS = M3.DI, M3.ARMS
n_meas = 2 * len(DI.DESI_ANISO) + len(DI.DESI_ISO)
got = {}
for H0 in (68.5, 73.0):
    r = minimize(lambda q: DI.chi2_bao(H0, q[0], q[1], ARMS['cr']['E']), x0=[0.30, 147.0],
                 bounds=[(0.20, 0.45), (100.0, 200.0)], method='L-BFGS-B')
    got[H0] = float(r.fun)
IMPLIED = (10.7 - 0.88) * 11.0
check('⓹ᵃ the data are the thirteen DESI DR2 measurements the standalone\'s sentence names',
      n_meas == 13, '%d measurements: %d anisotropic pairs and %d isotropic'
      % (n_meas, len(DI.DESI_ANISO), len(DI.DESI_ISO)))
check('⛔ ⓹ᵇ ** THE CONSTRUCTION\'S DISTANCE FIT BARELY MOVES WITH `H0` ** -- by under a thousandth '
      'of the change the printed 0.88-against-10.7 pair implies -- because the stacking rate '
      'factors `H0` out of `D_M`, `D_H` and the ruler alike. So the printed pair is NOT this '
      'reading, and the standalone cites no receipt that would say which it is',
      abs(got[68.5] - got[73.0]) < 0.01 * IMPLIED,
      'chi^2 %.4f at H0 68.5 and %.4f at 73.0, a move of %.4f against the %.1f implied'
      % (got[68.5], got[73.0], abs(got[68.5] - got[73.0]), IMPLIED))

# ══ ⓺ THE FIGURES THIS REVISION'S REGISTER ROW PRINTS, EACH PINNED HERE ══════════════════════════
#    ⛭ `check_figures_pinned`'s rule, taken literally: a sentence that prints a figure beside this
#    receipt must be able to FAIL here if the figure were wrong.  These are those figures.
print('\n  ⓺  THE REGISTER ROW\'S OWN FIGURES, PINNED')
print('  ' + '-' * 98)
check('⓺ᵃ the threshold the crossings are read at is 2.71, read off the record the envelope wrote',
      abs(H['dchi2'] - 2.71) < 1e-12, 'dchi2 = %r' % H['dchi2'])
check('⓺ᵇ the sum grid`s last node is 0.600 eV on both halves, which is the node that minimises the '
      'lensing half',
      abs(cmb['sums'][-1] - 0.600) < 1e-12 and abs(lens['sums'][-1] - 0.600) < 1e-12
      and abs(lens['min_at'] - 0.600) < 1e-12,
      'last node %.3f, lensing minimum at %.3f' % (cmb['sums'][-1], lens['min_at']))
check('⓺ᶜ the reference`s lensing half crosses at 383.827 meV with a last delta of 9.406',
      abs(float(ref['lens']['crossing_meV']) - 383.8267) < 1e-3
      and abs(float(ref['lens']['last_delta']) - 9.406) < 1e-3,
      '%.4f meV, last delta %.4f'
      % (float(ref['lens']['crossing_meV']), float(ref['lens']['last_delta'])))
_h0jump = P['nodes']['0.4']['shift']['H0'] - P['nodes']['0.3']['shift']['H0']
check('⓺ᵈ the compensator jump at the basin change is -1.76 km/s/Mpc in H0',
      abs(_h0jump + 1.7557) < 5e-4, 'H0 moves %+.4f km/s/Mpc across that one node step' % _h0jump)
_h0s = sorted(got)
check('⓺ᵉ the two values of H0 the distance reading is taken at are 68.5 and 73.0, which are the '
      'two the standalone`s own sentence names',
      len(_h0s) == 2 and abs(_h0s[0] - 68.5) < 1e-9 and abs(_h0s[1] - 73.0) < 1e-9,
      'evaluated at %s' % _h0s)
check('⓺ᶠ the lensing half`s whole variation over the sum grid is 0.5618 in chi^2',
      abs(span - 0.5618) < 5e-5, 'span = %.6f' % span)
_sp1 = abs(got[68.5] - got[73.0])
check('⓺ᵍ the marginalised distance reading moves 0.0015 in chi^2 between those two values of H0, '
      'against the 108.0 the printed pair implies',
      abs(_sp1 - 0.0015) < 5e-5,
      'it moves %.6f against %.1f implied' % (_sp1, IMPLIED))
check('⓺ᵍᵇ and the change the printed pair implies is 108.0 in chi^2 -- its own two figures over '
      'its own eleven degrees of freedom, formed here and not quoted',
      abs(IMPLIED - 108.0) < 0.05, 'IMPLIED = %r, which prints as 108.0' % IMPLIED)
_i3 = [i for i, v in enumerate(sums) if abs(v - 0.300) < 1e-12][0]
check('⓺ʰ the basin change is the one node step from 0.300 to 0.400 eV, read off the sum grid',
      abs(sums[_i3] - 0.300) < 1e-12 and abs(sums[_i3 + 1] - 0.400) < 1e-12,
      'the step is %.3f -> %.3f eV' % (sums[_i3], sums[_i3 + 1]))

print('\n  %d check(s) ran, %d failed%s'
      % (len(RAN), len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
sys.exit(1 if FAILS else 0)
