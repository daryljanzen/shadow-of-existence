# -*- coding: utf-8 -*-
"""P15 -- THE MATTER-DENSITY DIRECTIONS PART IN THE DAMPING TAIL AND NOT IN THE TRANSITION, SO THE
CANDIDATE DEFECT IS Om's LATE-TIME POTENTIAL TERM AND NOT ITS MATTER-RADIATION TRANSFER FUNCTION.

COMPUTES: the between-side Om and Sigma response cosines at the stamped control point, split by
block (TT, TE, EE) and by ell band (100-500, 500-1000, 1000-1500, 1500-1996), in one Fisher metric,
with the cross terms and an exact reconstruction. IT DOES NOT COMPUTE a limit, does not re-fit
either side, does not repair the instrument, and names a candidate for a repair rather than making
one.

Order r7931 (69) item 28(1). PREDICTION.md committed at 9306ca50c BEFORE a line of the computation
existed. Record is band_split.json. Item 28(2) is NOT begun: the order gates it on 60's RDSELF,
which does not exist yet.

WHAT HOLDS AND WHAT IS REFUTED:

  THE TWO SIDES ARE AT ONE POINT, EXACTLY. 60's r7930 re-banked at the STAMPED record's calibrated
  column -- the same source r7927 read -- and the two points agree at 0.000e+00 on every one of the
  five coordinates. So this splits two vectors at one point and needs no new CAMB solve. And 60's
  step-convention repair is real: the Om amplitude ratio now reads 1.236826 straight from the bank,
  where r7929 had to multiply by the grid step 0.0150 to reach an O(1) number at all.

  MY REGISTERED CALL IS REFUTED, AND THE ALTERNATIVE I NAMED IN THE REGISTRATION IS THE WINNER.
  I registered that the Om departure would be lowest in 100-500, where the matter-radiation
  transition's signature sits. It is lowest in 1500-1996, and the cosine falls MONOTONICALLY with
  ell across all four bands: 0.989063, 0.969765, 0.918680, 0.905880. The registration named the
  alternative in terms -- "if the instrument's lensing smoothing is what differs ... then the
  departure sits in 1500-1996 instead, and Om's late-time potential term is the defect rather than
  its transfer function" -- and that is what the measurement says. The departure is concentrated in
  the two highest bands, both below 0.92 where both lower bands are above 0.96.
  => The candidate defect is Om's late-time potential term, which is where model6.py:18's separable
  lensing approximation and r7926's standing 49.8 per cent normalisation drift both live.

  BY BLOCK MY CALL HELD: TT is lowest at 0.928601, against TE 0.954306 and EE 0.970052.

  AND SIGMA, THE CONTROL, STAYS UNIFORM: every block and band keeps its cosine above 0.983, so the
  departure is a property of Om and not of a band, a mask edge or the binning.

  MY FIRST BAND RULE WAS NOT A PARTITION, AND IT GATED THE RESULT. `(lo >= a) & (hi <= b)` drops
  every bin that STRADDLES a band edge: it covered 549 of 555, and the reconstruction residual was
  exactly that loss at 1.0e-02 rather than any metric subtlety. A split that silently discards the
  boundary bins could have been the very thing that moved the lowest band, so nothing was readable
  until it was fixed. Bins are now assigned by their own CENTRE into half-open intervals, all 555
  are covered exactly once, and the reconstruction is exact at 0.000e+00.

  AND TWO MORE BARS OF MINE WERE ANCHORED TO THE WRONG BASELINE: I compared against r7929's
  readings at 60's OLD (r7888) point, where 60 has since re-banked at the stamped one. The
  like-for-like baseline is r7929's own at-my-point column, read out of its record rather than
  retyped, and against that the full-mask cosines reproduce to 0.001 or better.

    python3 <this file>
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7931_cc66_where_the_matter_density_directions_part_block_by_block_and_'
                     'band_by_band')

_ran = [0]
_bad = []


def arm(name, ok, got=None):
    _ran[0] += 1
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        _bad.append(name)


def scope(line):
    print('  SCOPE: %s' % line)


D = json.load(io.open(os.path.join(R, 'band_split.json'), encoding='utf-8'))
BAND = D['partitions']['band']
BLOCK = D['partitions']['block']
BN = ('100-500', '500-1000', '1000-1500', '1500-1996')
KN = ('TT', 'TE', 'EE')

print(__doc__)
print('=' * 100)

# ── A. one point, and the step repair ───────────────────────────────────────────────────────────
print('\nA  THE TWO SIDES ARE AT ONE POINT, AND 60\'s STEP REPAIR IS REAL')
arm('60\'s re-banked point agrees with r7927\'s at 0.000e+00 on every one of the five coordinates, '
    'so no new CAMB solve is needed and this is not a point gap being localised',
    max(D['point_gaps']) == 0.0 and 'STAMPED' in D['located_60'],
    'worst gap %.3e; located %s' % (max(D['point_gaps']), D['located_60']))
arm('the Om amplitude ratio reads 1.236826 straight from the bank, inside a quarter of one, where '
    'r7929 had to multiply by the grid step 0.0150 to reach an O(1) number',
    abs(D['ratio_om_as_banked'] - 1.236826) < 5e-07 and 0.75 < D['ratio_om_as_banked'] < 1.25,
    'as banked %.6f; unrepaired this would read %.4g'
    % (D['ratio_om_as_banked'], D['ratio_om_as_banked'] / 0.0150))
arm('and the full-mask cosines reproduce r7929\'s OWN at-my-point readings -- the like-for-like '
    'baseline, since 60 re-banked at that point -- to 0.002 or better',
    abs(D['cos_full']['Om'] - D['baseline_at_my_point']['Om']) < 0.002
    and abs(D['cos_full']['Sum'] - D['baseline_at_my_point']['Sum']) < 0.002,
    'Om %.6f against %.6f; Sum %.6f against %.6f'
    % (D['cos_full']['Om'], D['baseline_at_my_point']['Om'],
       D['cos_full']['Sum'], D['baseline_at_my_point']['Sum']))
scope('the at-60s-old-point column reads 0.934939 and 0.989530. That differs for the POINT and not '
      'for the step repair, and comparing against it was my own baseline error, corrected here.')

# ── B. the decomposition ────────────────────────────────────────────────────────────────────────
print('\nB  THE DECOMPOSITION IS EXACT, AFTER A DEFECT IN MY OWN BAND RULE')
arm('six of the 555 bins STRADDLE a band edge, which my first rule silently dropped -- the defect '
    'that gated this whole reading',
    D['bins_straddling_edges'] == 6, '%d bin(s)' % D['bins_straddling_edges'])
arm('both partitions now cover all 555 bins exactly once',
    BAND['covered'] == 555 and BLOCK['covered'] == 555
    and sum(BAND['sizes'].values()) == 555 and sum(BLOCK['sizes'].values()) == 555,
    'band %s; block %s' % (BAND['sizes'], BLOCK['sizes']))
arm('and the restricted form RECONSTRUCTS the full-mask inner product exactly, cross terms '
    'included, for both partitions and both parameters',
    max(BAND['reconstruction'][k]['residual_rel'] for k in ('Om', 'Sum')) == 0.0
    and max(BLOCK['reconstruction'][k]['residual_rel'] for k in ('Om', 'Sum')) == 0.0,
    'worst residual %.3e'
    % max(P['reconstruction'][k]['residual_rel'] for P in (BAND, BLOCK) for k in ('Om', 'Sum')))
scope('the restriction is the SUB-MATRIX of F, declared as a choice: it makes the decomposition '
      'additive and exact. A marginal reading -- the inverse of a covariance sub-matrix -- would '
      'weight the bands differently, and nothing here is claimed of that reading.')
scope('the cross terms are PRINTED and are not small: Om carries %+.6g across the bands and %+.6g '
      'across the blocks. A per-piece cosine is a cosine of the restricted vectors, which is the '
      'right object for "where do the directions part", and is NOT a share of the total.'
      % (BAND['reconstruction']['Om']['cross'], BLOCK['reconstruction']['Om']['cross']))

# ── C. the registered call, refuted ─────────────────────────────────────────────────────────────
print('\nC  28(1): MY REGISTERED CALL IS REFUTED AND THE NAMED ALTERNATIVE WINS')
b = {n: BAND[n]['cos_Om'] for n in BN}
arm('REFUTED: I registered the lowest Om cosine in 100-500; it is HIGHEST there at 0.989063 and '
    'lowest in 1500-1996 at 0.905880',
    min(b, key=lambda n: b[n]) == '1500-1996' and max(b, key=lambda n: b[n]) == '100-500'
    and abs(b['100-500'] - 0.989063) < 5e-07 and abs(b['1500-1996'] - 0.905880) < 5e-07,
    '  '.join('%s %.6f' % (n, b[n]) for n in BN))
arm('and the fall is MONOTONE with ell across all four bands, measured and not asserted -- '
    '0.989063, 0.969765, 0.918680, 0.905880',
    bool(D['band_monotone_down'])
    and abs(D['band_sequence_om'][0] - 0.989063) < 5e-07
    and abs(D['band_sequence_om'][1] - 0.969765) < 5e-07
    and abs(D['band_sequence_om'][2] - 0.918680) < 5e-07
    and abs(D['band_sequence_om'][3] - 0.905880) < 5e-07,
    'monotone %s: %s' % (D['band_monotone_down'],
                         '  '.join('%.6f' % v for v in D['band_sequence_om'])))
arm('the departure is concentrated in the two HIGHEST bands -- both below 0.92 where both lower '
    'bands are above 0.96',
    b['1000-1500'] < 0.92 and b['1500-1996'] < 0.92
    and b['500-1000'] > 0.96 and b['100-500'] > 0.96,
    'high %.6f / %.6f against low %.6f / %.6f'
    % (b['1000-1500'], b['1500-1996'], b['500-1000'], b['100-500']))
arm('and the four bands are genuinely separated -- the spread is 0.083182 -- so "the lowest band" '
    'names a departure and not a tie',
    abs((max(b.values()) - min(b.values())) - 0.083182) < 5e-07,
    'spread %.6f' % (max(b.values()) - min(b.values())))
k = {n: BLOCK[n]['cos_Om'] for n in KN}
arm('BY BLOCK my call HELD: TT is lowest at 0.928601, against TE 0.954306 and EE 0.970052',
    min(k, key=lambda n: k[n]) == 'TT' and abs(k['TT'] - 0.928601) < 5e-07
    and abs(k['TE'] - 0.954306) < 5e-07 and abs(k['EE'] - 0.970052) < 5e-07,
    '  '.join('%s %.6f' % (n, k[n]) for n in KN))

# ── D. the control ──────────────────────────────────────────────────────────────────────────────
print('\nD  THE SIGMA CONTROL, WHICH IS WHAT MAKES C A STATEMENT ABOUT Om')
sb = {n: BAND[n]['cos_Sum'] for n in BN}
sk = {n: BLOCK[n]['cos_Sum'] for n in KN}
arm('every block and every band keeps Sigma\'s cosine above 0.983, so the departure is a property '
    'of Om and not of a band, a mask edge or the binning',
    min(list(sb.values()) + list(sk.values())) > 0.983,
    'worst %.6f; bands %s; blocks %s'
    % (min(list(sb.values()) + list(sk.values())),
       '  '.join('%s %.6f' % (n, sb[n]) for n in BN),
       '  '.join('%s %.6f' % (n, sk[n]) for n in KN)))
arm('and Sigma is NOT merely flat: its own worst band sits in 1000-1500 at 0.983705, so the metric '
    'and the split do resolve structure in the control too -- the Om fall is 9.3 times the '
    'control\'s over the same four bands',
    min(sb, key=lambda n: sb[n]) == '1000-1500'
    and abs(sb['1000-1500'] - 0.983705) < 5e-07
    and ((max(b.values()) - min(b.values())) / (max(sb.values()) - min(sb.values()))) > 5.0,
    'Sigma spread %.6f against Om\'s %.6f, ratio %.1fx'
    % (max(sb.values()) - min(sb.values()), max(b.values()) - min(b.values()),
       (max(b.values()) - min(b.values())) / (max(sb.values()) - min(sb.values()))))

# ── E. what this does not do ────────────────────────────────────────────────────────────────────
print('\nE  WHAT 28(1) DOES NOT DO')
scope('a band-localised departure is a CANDIDATE for a repair, as the order says, and NOT what '
      'sets the limit now: r7929 measured the limit\'s Sigma sensitivity sitting in the frozen '
      'ruler, not here.')
scope('this compares two DERIVATIVES. Neither side is right by virtue of a higher cosine, and '
      'nothing here says CAMB\'s damping tail is correct and the instrument\'s is not.')
scope('28(2) is NOT begun: the order gates it on 60\'s RDSELF, which does not exist yet.')
scope('no limit, no re-fit, no repair of the instrument, and 60\'s record is not patched.')

print('\n' + '=' * 100)
print('  %d arm-checks, %d failed' % (_ran[0], len(_bad)))
for x in _bad:
    print('    FAILED: %s' % x)
print('=' * 100)
assert len(_bad) == 0, '%d arm(s) failed: %s' % (len(_bad), '; '.join(_bad))
sys.exit(1 if _bad else 0)
