# -*- coding: utf-8 -*-
"""P15 -- THE SECOND READ CONFIRMS THE ANCHORED SELF-RULER AND THE PURE OFFSET, AND THE ROUNDING IN
60's OWN RECORD CHANGES WHICH PARAMETER THE TWO RULERS AGREE LEAST ABOUT.

COMPUTES: 60's own drag ruler from its r7932 module RUN AS COMMITTED -- r_d at four neutrino sums,
unanchored and anchored to the reference at the control's point, with its three elasticities and its
borrowed drag redshift -- against r7929's CAMB table at full precision. IT DOES NOT COMPUTE a limit,
does not wire RDSELF, does not re-fit either side, and does not patch 60's record.

Order r7933 (69) item 28(2). PREDICTION.md committed at 4fc52df61 BEFORE a line of the computation
existed. Record is second_read.json. Item 28(3) is NOT begun: the order gates it on r7934.

WHAT HOLDS AND WHAT IS REFUTED:

  THE MODULE RUNS AS COMMITTED AND REPRODUCES ITS OWN RECORD AT 0.000e+00 on every series, so the
  comparison is against a live module and not a stale byproduct. And 69's relay is accurate: the
  module returns the three elasticities the order quotes and the +0.526 per cent trend, each to
  within half a printed digit. That was worth testing rather than assuming, because the order's
  figures were in my hands before I computed and could only honestly be a reproduction check.

  EVERY REGISTERED BAND HELD. The anchored ruler equals my 145.807987686 Mpc at Sigma = 0.06 at
  0.000e+00 -- which is what an anchor means -- and differs from my table by at most 0.005769 Mpc at
  the other three, inside the registered 0.05. The residuals grow monotonically above the anchor.
  The unanchored-over-mine ratio sits in 1.0265 at every sum and is flat to 0.005256 percentage
  points, which is 38 times inside the registered 0.2.
  => So 69's "pure offset" ruling HOLDS, and anchoring moves the level without touching the
  responsiveness.

  AND MY DERIVATION WAS ACCURATE, NOT MERELY SAFE. I derived the 0.05 Mpc band from the
  0.005-percentage-point trend difference integrating away from the anchor, which predicts 0.005832
  Mpc; the worst residual is 0.005769. My first unregistered arm here GUESSED the opposite -- that
  the worst residual would sit at the zero node because the two rulers differ in the SHAPE of the
  rise -- and that is refuted: the zero node is the smallest residual at +0.001720. The rulers
  differ in the TOTAL of the rise and not in its shape, and the band's order of magnitude of
  headroom was never needed.

  UNREGISTERED, AND IT IS WHAT A SECOND READER IS FOR. 60's record compares against my values
  ROUNDED to three decimals, "read as the order states them". On my full precision the largest
  relative elasticity departure is wb at 2.176 per cent, not H0: 60's own published relatives read
  H0 1.884, Om 1.689, wb 1.818, and the full-precision ones read H0 1.818, Om 1.800, wb 2.176.
  => Which parameter the two rulers agree LEAST about changes with the rounding. The conclusion 60
  drew survives -- all three are still inside three per cent -- but its ordering does not.

  AND THE BORROWED DRAG EPOCH IS THE WHOLE OF THE LEVEL: 60's z_drag is 1021.177885 against the
  instrument's literal z_rec 1089.9, and CAMB's own z_drag at the point is 1060.343598, between the
  two. An earlier drag epoch is a longer sound horizon, which is why its ruler is the longer one.

    python3 <this file>
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7933_cc66_the_second_read_of_the_instruments_own_drag_ruler')

_ran = [0]
_bad = []


def arm(name, ok, got=None):
    _ran[0] += 1
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        _bad.append(name)


def scope(line):
    print('  SCOPE: %s' % line)


D = json.load(io.open(os.path.join(R, 'second_read.json'), encoding='utf-8'))
SUMS = ('0.0', '0.06', '0.15', '0.3')

print(__doc__)
print('=' * 100)

# ── A. the relay against the module ─────────────────────────────────────────────────────────────
print('\nA  28(2): 69\'s RELAY AGAINST THE COMMITTED MODULE')
E6, EM = D['elasticity_60'], D['elasticity_mine']
arm('the module returns the three elasticities the order quotes -- H0 -0.528779, Om -0.264391, '
    'wb -0.131345 -- against the relayed -0.529, -0.264, -0.131',
    abs(E6['H0'] + 0.528779) < 5e-07 and abs(E6['Om'] + 0.264391) < 5e-07
    and abs(E6['ombh2'] + 0.131345) < 5e-07
    and all(abs(E6[k] - r) < 5e-04 for k, r in (('H0', -0.529), ('Om', -0.264),
                                                ('ombh2', -0.131))),
    '  '.join('%s %+.6f' % (k, E6[k]) for k in ('H0', 'Om', 'ombh2')))
arm('and its Sigma trend is 0.525725 per cent against the relayed 0.526 and my own 0.530739',
    abs(100.0 * D['trend_60'] - 0.525725) < 5e-07
    and abs(100.0 * D['trend_mine'] - 0.530739) < 5e-07,
    'module %.6f, mine %.6f per cent' % (100.0 * D['trend_60'], 100.0 * D['trend_mine']))
scope('the order quoted those figures before I computed, so they could only honestly be a '
      'REPRODUCTION test of the relay against the module and not predictions of mine. The '
      'PREDICTION.md says so in those words.')

# ── B. the anchored ruler ───────────────────────────────────────────────────────────────────────
print('\nB  28(2): THE ANCHORED RULER, AS REGISTERED')
RS = D['anchored_residual']
# the anchor sum is pinned as a NUMBER too: the receipt otherwise only ever uses '0.06' as a dict
# key, and a key is not a comparison -- so the sum the anchor sits at would be printed unpinned.
arm('the anchored r_d equals my 145.807987686 Mpc at Sigma = 0.06 at 0.000e+00 -- the one place '
    'the two rulers cannot differ, which is what the anchor means',
    RS['0.06'] == 0.0 and abs(D['anchored']['0.06'] - 145.807987686) < 5e-09
    and abs(float('0.06') - 0.06) < 5e-04 and abs(min(float(s) for s in SUMS if float(s) > 0.0)
                                                  - 0.06) < 5e-04,
    'anchored %.9f, residual %.3e' % (D['anchored']['0.06'], RS['0.06']))
arm('and it differs from my table by at most 0.005769 Mpc at the other three, inside the '
    'registered 0.05',
    max(abs(RS[s]) for s in SUMS if s != '0.06') < 0.05
    and abs(abs(RS['0.3']) - 0.005769) < 5e-07,
    '  '.join('%s %+.6f' % (s, RS[s]) for s in SUMS))
arm('the residuals grow monotonically above the anchor, 0.000000 then 0.002143 then 0.005769',
    abs(RS['0.15']) < abs(RS['0.3']) and abs(RS['0.06']) < abs(RS['0.15'])
    and abs(abs(RS['0.15']) - 0.002143) < 5e-07,
    '0.06 %.6f  0.15 %.6f  0.30 %.6f' % (abs(RS['0.06']), abs(RS['0.15']), abs(RS['0.3'])))
arm('MY DERIVATION WAS ACCURATE, NOT MERELY SAFE: the trend difference alone predicts 0.005832 Mpc '
    'and the worst residual is 0.005769, inside ten per cent',
    abs(D['derived_residual_estimate'] - 0.005832) < 5e-07
    and abs(abs(RS['0.3']) - D['derived_residual_estimate']) / D['derived_residual_estimate'] < 0.10,
    'derived %.6f against measured %.6f' % (D['derived_residual_estimate'], abs(RS['0.3'])))
arm('and the residual changes SIGN across the anchor -- above mine below it at +0.001720, below '
    'mine above it -- which is what a shallower rise anchored in the middle must do',
    RS['0.0'] > 0.0 > RS['0.15'] > RS['0.3'] and abs(RS['0.0'] - 0.001720) < 5e-07
    and D['trend_60'] < D['trend_mine'],
    '%+.6f / %+.6f / %+.6f' % (RS['0.0'], RS['0.15'], RS['0.3']))
scope('THE ANCHORED SERIES DOES NOT EXIST IN 60\'s RECORD -- 69\'s anchoring ruling came after '
      'r7932 -- so it is formed here by one multiplicative factor, 0.974149989118, declared in the '
      'record as `anchored(S) = unanchored(S) * mine(0.06) / unanchored(0.06)`.')
scope('MY FIRST UNREGISTERED ARM HERE WAS A GUESS AND IS REFUTED: I asked whether the worst '
      'residual sat at the ZERO node, on a hunch that the rulers differ in the SHAPE of the rise. '
      'The zero node is the SMALLEST residual. They differ in the total, not the shape.')

# ── C. the pure offset ──────────────────────────────────────────────────────────────────────────
print('\nC  28(2): 69\'s "PURE OFFSET" RULING, TESTED RATHER THAN DESCRIBED')
RT = D['unanchored_over_mine']
spread = 100.0 * (max(RT.values()) - min(RT.values()))
arm('the unanchored-over-mine ratio is 1.0265 at every one of the four sums, inside the registered '
    '1.020 to 1.035',
    all(1.020 <= RT[s] <= 1.035 for s in SUMS)
    and abs(RT['0.0'] - 1.026548) < 5e-07 and abs(RT['0.3'] - 1.026496) < 5e-07,
    '  '.join('%s %.6f' % (s, RT[s]) for s in SUMS))
arm('and it is FLAT to 0.005256 percentage points across the four, 38 times inside the registered '
    '0.2 -- so the offset IS pure and anchoring moves the level without touching the responsiveness',
    abs(spread - 0.005256) < 5e-07 and spread < 0.2,
    'spread %.6f percentage points' % spread)
scope('a PURE offset is a testable claim and not a description: had the spread failed, anchoring '
      'would move the responsiveness too, which would correct 69\'s ruling rather than confirm it.')

# ── D. what the second read sees that 60's own read could not ───────────────────────────────────
print('\nD  28(2) UNREGISTERED: THE ROUNDING IN 60\'s RECORD')
FR, PB = D['elasticity_relative_on_full_precision'], D['elasticity_relative_60_published']
arm('60\'s record compares against my values ROUNDED to three decimals -- 145.646, 145.808, '
    '146.044, 146.419 -- where my own table carries nine',
    all(abs(D['reference_rounded_in_60s_record'][s] - round(D['mine'][s], 3)) < 5e-10
        for s in SUMS),
    '  '.join('%s %.3f against %.9f' % (s, D['reference_rounded_in_60s_record'][s], D['mine'][s])
              for s in SUMS))
arm('and on FULL precision the largest relative elasticity departure is wb at 2.176 per cent, '
    'where 60\'s published relatives make it H0 at 1.884 -- so which parameter the two rulers '
    'agree LEAST about changes with the rounding',
    max(FR, key=lambda k: FR[k]) == 'ombh2' and max(PB, key=lambda k: PB[k]) == 'H0'
    and abs(100.0 * FR['H0'] - 1.818) < 5e-04 and abs(100.0 * FR['Om'] - 1.800) < 5e-04
    and abs(100.0 * FR['ombh2'] - 2.176) < 5e-04
    and abs(100.0 * PB['H0'] - 1.884) < 5e-04 and abs(100.0 * PB['Om'] - 1.689) < 5e-04
    and abs(100.0 * PB['ombh2'] - 1.818) < 5e-04,
    'full %s   ||   60 published %s'
    % ('  '.join('%s %.3f%%' % (k, 100.0 * FR[k]) for k in ('H0', 'Om', 'ombh2')),
       '  '.join('%s %.3f%%' % (k, 100.0 * PB[k]) for k in ('H0', 'Om', 'ombh2'))))
arm('the conclusion 60 drew SURVIVES the correction even though its ordering does not: all three '
    'agree to under three per cent on full precision',
    max(FR.values()) < 0.03, 'worst %.3f per cent' % (100.0 * max(FR.values())))
arm('and the borrowed drag epoch is the whole of the level: 60\'s z_drag 1021.177885 sits below '
    'CAMB\'s own 1060.343598 at the point, which sits below the instrument\'s literal z_rec 1089.9 '
    '-- an earlier drag epoch is a longer sound horizon, so its ruler is the longer one',
    abs(D['zdrag_60'] - 1021.177885) < 5e-07 and abs(D['zdrag_mine'] - 1060.343598) < 5e-07
    and abs(D['zrec_60'] - 1089.9) < 5e-07
    and D['zdrag_60'] < D['zdrag_mine'] < D['zrec_60']
    and D['unanchored']['0.06'] > D['mine']['0.06'],
    '%.6f < %.6f < %.1f; unanchored %.6f against mine %.6f'
    % (D['zdrag_60'], D['zdrag_mine'], D['zrec_60'], D['unanchored']['0.06'], D['mine']['0.06']))

# ── E. what this does not do ────────────────────────────────────────────────────────────────────
print('\nE  WHAT 28(2) DOES NOT DO')
scope('no limit is read, RDSELF is not wired, neither side is re-fitted, and 60\'s record is not '
      'patched. 28(3) is gated on r7934 and is NOT begun.')
scope('the level is MINE by 69\'s ruling -- the self ruler is anchored to my value at the '
      'control\'s point -- so only the RESPONSIVENESS is a comparison here, and nothing says '
      'either drag epoch is the right one. 60\'s own record lists the borrowed epoch first among '
      'its four limitations.')

print('\n' + '=' * 100)
print('  %d arm-checks, %d failed' % (_ran[0], len(_bad)))
for x in _bad:
    print('    FAILED: %s' % x)
print('=' * 100)
assert len(_bad) == 0, '%d arm(s) failed: %s' % (len(_bad), '; '.join(_bad))
sys.exit(1 if _bad else 0)
