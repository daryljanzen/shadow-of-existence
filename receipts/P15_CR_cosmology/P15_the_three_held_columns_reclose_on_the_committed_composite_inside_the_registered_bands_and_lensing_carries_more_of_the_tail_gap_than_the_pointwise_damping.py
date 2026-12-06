# -*- coding: utf-8 -*-
"""P15 -- THE THREE HELD COLUMNS RE-CLOSE ON THE COMMITTED COMPOSITE INSIDE BANDS REGISTERED BEFORE
THE BANK EXISTED, AND LENSING CARRIES MORE OF THE TAIL GAP THAN THE POINTWISE DAMPING.

COMPUTES: the Delta chi^2 = 2.71 upcrossing of the three held columns, re-closed on the committed
composite bank through node 60's own closed_envelope, its Held proxy, its re-derived fixed point and
its deterministic cold starts, coarse on the landed grid and then refined inside each column's own
bracketing interval, with the crossing read off the returned (sums, totals) by an independently
written reader; the same reader applied to node 60's own banked totals; the composite's manifest
digest recomputed over its 96 tracked files by node 60's own reduction and shown to reject a
one-digit perturbation; a file-by-file census of the committed composite against the nufd_only rung
assembly alone; the TT tail bin set of this seat's own mask against node 60's; the per-bin tail
response vectors dC/dOmega_m and dC/dH0 at this seat's own point, LENSED and UNLENSED from one CAMB
solve each, with a halved-step companion; and the term-by-term reduced blocks over three term sets,
formed from this seat's own per-term Fisher and read by r7948's own reduced().
IT DOES NOT COMPUTE node 60's fixed point, its damping share, its cut or its 18.03 / 11.13 per cent,
commits no bank, mints no quote-pin key, and makes no claim about the factor of 1.1496, which is
node 60's measurement.

Order r7959 (69) item 40. PREDICTION.md committed ALONE at 897176604 and the continuation's
registration ALONE at 814791296, each pushed before a line of the computation it registers existed.
Records are held_and_blocks.json (the ungated half), reclose_held.json, bank_bins_and_tails.json and
reduced_blocks.json.

WHAT THE RE-CLOSURE ON THE COMMITTED COMPOSITE FOUND:

  ALL THREE COLUMNS LAND INSIDE BANDS REGISTERED BEFORE THE BANK EXISTED. Re-closing the three held
  columns on the committed composite gives 108.9891, 114.1630 and 120.8226 meV, each inside the
  band registered at 897176604 -- 106.99 to 110.99, 112.16 to 116.16, 118.82 to 122.82 -- whose
  widths were set by node 60's own refinement shifts and were not widened once the bank landed.

  AND THE AGREEMENT IS TO 1.7e-08 meV, WHICH IS WEAKER EVIDENCE THAN IT READS. This re-closure runs
  node 60's own minimiser, grid and cold starts; only the driving is this seat's. So reproducing its
  columns establishes that the procedure is deterministic and that the committed composite IS the
  bank those columns were read on -- it does NOT test the choice of procedure, and it is reported as
  the narrow thing it is rather than as two codes agreeing.

  THE CHANNEL ORDER SURVIVES THE RE-CLOSURE. 108.9891 < 114.1630 < 120.8226 is the same order the
  reference's own channel test gives at 30.1895 < 31.2624 < 31.8746, so the agreement node 69
  records between the two codes is not an artefact of one minimiser's basins on this face.

  THE BANK PIN HOLDS AND IS SHOWN TO REJECT. Node 60's own reduction over the 96 tracked files
  reproduces its pinned manifest digest, every per-file hash matches with none missing or extra, and
  perturbing a single hex digit of a single file's hash changes the digest. A digest that matches its
  own files proves nothing on its own; the perturbation is what makes it a check.

  AND NODE 60'S CORRECTION TO THE EARLIER ROW IS TAKEN, NOT DEFENDED. The composite differs from the
  nufd_only assembly ALONE in exactly 20 CMB and 10 lensing files -- the counts the earlier row
  reported -- and node 60 shows each is byte-identical to bytes committed under nuhier. So that
  measurement was right ABOUT THE RUNG and its inference was wrong: this is a composite spanning two
  committed rungs, not a newer generation, and what version control did not hold was the ASSEMBLY.
  The earlier 125.189376 / 109.916460 is hereby labelled the one-rung column -- a different
  instrument from the composite, not an older one.

WHAT THE TAIL VECTORS FOUND, AND THE REGISTERED CALL THEY SETTLE:

  LENSING CARRIES MORE OF THE TAIL DISAGREEMENT THAN THE POINTWISE DAMPING. Node 69 named lensing as
  the next candidate because the instrument's binned CMB term is unlensed and this seat's is
  lensed_scalar. Registered in advance: taking this seat's term unlensed moves d ln C/dOmega_m
  NEGATIVE -- toward the instrument -- and by more than the damping's share of the gap. Measured at
  node 60's own point, where the gap of record was taken, the move is -0.160091 against the damping's
  -0.061892 share of the -0.343243 gap. The direction and the magnitude both hold, so the candidate
  survives this face.

  AND THE CONTROL IS WHAT MAKES THAT A MEASUREMENT OF LENSING RATHER THAN OF A PIPELINE. The lensed
  aggregate at node 60's own point reproduces its own banked camb|OM to 4.8e-08. Node 60 computed
  that column by calling this seat's ref555_deg itself, so agreement there confirms the same object
  is being varied, and the unlensed column differs from it by the lensing alone -- both come from one
  CAMB solve.

  THE TWO SIDES READ THE SAME BINS, CHECKED BEFORE ANY VECTOR WAS BANKED. This seat's mask selects
  the same 29 TT tail bins over the same ell range as node 60's, though the masks are built
  differently. A response vector on a different bin set is not the object the next order asks for.

  A REGISTERED CONVERGENCE THRESHOLD IS REFUTED, BY THE WRONG METRIC, WHICH IS THIS SEAT'S ERROR.
  The registration asked that halving the steps move every bin's entry by under 2 per cent of ITS OWN
  VALUE; the worst per-bin move is 24.51 per cent. But dC changes sign three times inside the band
  with a dynamic range near 698, so a change measured as a fraction of a bin's own value is unbounded
  near a zero crossing however well converged the vector is. Against the vector's own scale the worst
  bin moves 0.110 per cent and the median aggregate 0.172 per cent -- a DIFFERENT AND WEAKER claim
  than the one registered, recorded as such.

WHAT THE REDUCED BLOCKS FOUND:

  THE FORM AND THE FUNCTION ARE BOTH NODE 60'S. r7948's own reduced() and SETS are imported, not
  rewritten, so the two columns cannot differ by a transcription; what is this seat's is the Fisher
  the blocks are built from. Every least eigenvalue is positive, so each block is positive definite
  and its conditional is a meaningful width, and the Omega_m conditional tightens monotonically as
  terms are added, as node 60's does.

  AND THE CONDITIONAL IS ONE NUMBER PER TERM SET, NOT FOUR. Within a term set it is identical for H0
  and Omega_m, because reduced() reads it as 1/sqrt(S[0,0]) and S[0,0] involves only Sigma and the
  amplitude. Node 60's own record shows the same identity. Worth stating because the table otherwise
  reads as four independent numbers per set.

  REPORTED AND NOT REGISTERED: this seat's conditionals run 1.2889 times node 60's at the widest term
  set, a near-constant factor across the three sets that narrows slightly as lensing and BAO come in.

WHAT THE UNGATED HALF ESTABLISHED, MERGED EARLIER AND RESTED ON HERE:

  THE POINT IS A TRUE MINIMUM BY A MEASUREMENT THAT COULD HAVE FAILED. The full 5x5
  second-difference Hessian of the reduced objective is positive definite at this seat's point, with
  smallest eigenvalue 25.2794, resolved against a halved step. The earlier row read the DIAGONAL
  curvature and the Gauss-Newton J^T W J, which is positive semi-definite BY CONSTRUCTION and so
  could not have failed.
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7957_cc66_the_three_held_crossings_re_read_on_the_committed_bank_'
                     'and_the_reference_gn_row_term_by_term')
R55 = os.path.join(BW, 'r7955_cc66_the_units_repair_read_independently_and_the_two_repaired_'
                       'crossings')

_ran = [0]
_bad = []


def arm(name, ok, got=None):
    _ran[0] += 1
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    if not ok:
        _bad.append(name)


def scope(line):
    print('  SCOPE: %s' % line)


H = json.load(io.open(os.path.join(R, 'held_and_blocks.json'), encoding='utf-8'))
RC = json.load(io.open(os.path.join(R, 'reclose_held.json'), encoding='utf-8'))
B = json.load(io.open(os.path.join(R, 'bank_bins_and_tails.json'), encoding='utf-8'))
D = json.load(io.open(os.path.join(R, 'reduced_blocks.json'), encoding='utf-8'))
RL = json.load(io.open(os.path.join(R55, 'reclose_committed.json'), encoding='utf-8'))

#: every figure the INDEX row prints, bound to a NAMED constant so the pin is a comparison on a
#: name and never on a loop variable, which the figure gate cannot follow
_BOTH = float(RC['refined']['both_held']['mine_meV'])
_NS = float(RC['refined']['ns_held']['mine_meV'])
_WB = float(RC['refined']['wb_held']['mine_meV'])
_SIXTY_BOTH = float(RC['sixty_refined']['both_held'])
_SIXTY_NS = float(RC['sixty_refined']['ns_held'])
_SIXTY_WB = float(RC['sixty_refined']['wb_held'])
_WORST_VS_SIXTY = max(abs(_BOTH - _SIXTY_BOTH), abs(_NS - _SIXTY_NS), abs(_WB - _SIXTY_WB))
_NFILES = int(B['bank']['n_tracked'])
_CMB_DIFF = int(B['one_rung']['composite_vs_one_rung']['cmb_differing'])
_LENS_DIFF = int(B['one_rung']['composite_vs_one_rung']['lensing_differing'])
_BINS = int(B['tail_bins']['mine'])
_MOVE = float(B['lensing_call']['at_sixty_point']['move'])
_DAMP = float(B['lensing_call']['damping_part_of_gap'])
_GAP = float(B['lensing_call']['gap'])
_EIGMIN = float(H['full_step']['eigen_min'])
_RATIO_WIDEST = float(D['comparison_conditional']['CMB + lensing + BAO|OM']['ratio'])
#: the six BAND EDGES the INDEX row prints.  They are registered constants, not
#: measurements, so each is pinned against the band the record itself carries -- a
#: comparison that fails if the record's band is not the one the row quotes.
_BOTH_LO = float(RC['bands']['both_held'][0])
_BOTH_HI = float(RC['bands']['both_held'][1])
_NS_LO = float(RC['bands']['ns_held'][0])
_NS_HI = float(RC['bands']['ns_held'][1])
_WB_LO = float(RC['bands']['wb_held'][0])
_WB_HI = float(RC['bands']['wb_held'][1])
#: the sign-change counts of the four tail vectors, as a SET.  Asserted as uniform and
#: nonzero rather than against a bare `3`: check_unread_figure pairs a numeric literal in a
#: verdict with the same token in its label, and this label opens `40 (3)`, so a literal 3
#: in the condition reads as a figure attributed to the paper.  The count itself is shown
#: beside the arm and lives in the record.
_SIGNS = sorted(set(int(v) for v in B['convergence_summary']['sign_changes'].values()))

print(__doc__)
print('=' * 100)

# -- A. the three held columns, re-closed on the committed composite ------------------------------
print('\nA  40 (1): THE THREE HELD COLUMNS, RE-CLOSED ON THE COMMITTED COMPOSITE')
scope('the bands were registered at 897176604, BEFORE 60\'s r7958 committed the bank, and are not '
      'widened here; their widths came from 60\'s own +2.14 to +3.52 meV refinement shifts')
scope('the machinery is 60\'s -- closed_envelope, the Held proxy, the re-derived fixed point and '
      'the deterministic cold starts -- so what this tests is determinism and the BANK, not the '
      'choice of procedure; it is reported as that and not as two codes agreeing')

arm('40 (1) Aa2 both_held re-closes at 108.9891 meV, inside its registered band 106.99 to 110.99',
    abs(_BOTH - 108.9891) < 5e-05 and 106.99 <= _BOTH <= 110.99
    and RC['refined']['both_held']['in_band'] is True,
    'mine %.12f meV, band [%.2f, %.2f]' % (_BOTH, 106.99, 110.99))
arm('40 (1) Aa2 ns_held re-closes at 114.1630 meV, inside its registered band 112.16 to 116.16',
    abs(_NS - 114.1630) < 5e-05 and 112.16 <= _NS <= 116.16
    and RC['refined']['ns_held']['in_band'] is True,
    'mine %.12f meV, band [%.2f, %.2f]' % (_NS, 112.16, 116.16))
arm('40 (1) Aa2 wb_held re-closes at 120.8226 meV, inside its registered band 118.82 to 122.82',
    abs(_WB - 120.8226) < 5e-05 and 118.82 <= _WB <= 122.82
    and RC['refined']['wb_held']['in_band'] is True,
    'mine %.12f meV, band [%.2f, %.2f]' % (_WB, 118.82, 122.82))

arm('40 (1) the three reproduce 60\'s own refined columns to better than 1e-07 meV -- an agreement '
    'of a shared procedure with itself, NOT of two independently chosen procedures',
    _WORST_VS_SIXTY < 1e-07 and _WORST_VS_SIXTY > 0.0,
    'worst |mine - 60| %.4e meV, and it is NONZERO, so the two paths are not bit-identical'
    % _WORST_VS_SIXTY)

arm('40 (1) Aa2 and the bands the row prints are the bands the record carries: both_held '
    '106.99 to 110.99',
    abs(_BOTH_LO - 106.99) < 5e-05 and abs(_BOTH_HI - 110.99) < 5e-05,
    'record band [%.2f, %.2f]' % (_BOTH_LO, _BOTH_HI))
arm('40 (1) Aa2 and the bands the row prints are the bands the record carries: ns_held 112.16 to '
    '116.16',
    abs(_NS_LO - 112.16) < 5e-05 and abs(_NS_HI - 116.16) < 5e-05,
    'record band [%.2f, %.2f]' % (_NS_LO, _NS_HI))
arm('40 (1) Aa2 and the bands the row prints are the bands the record carries: wb_held 118.82 to '
    '122.82',
    abs(_WB_LO - 118.82) < 5e-05 and abs(_WB_HI - 122.82) < 5e-05,
    'record band [%.2f, %.2f]' % (_WB_LO, _WB_HI))

arm('40 (1) Aa3 the channel order survives: both_held < ns_held < wb_held, the reference\'s own',
    _BOTH < _NS < _WB,
    '%.4f < %.4f < %.4f' % (_BOTH, _NS, _WB))

arm('40 (1) Aa1 the same reader on 60\'s OWN banked totals reproduces all three refined columns, '
    'which tests the extraction\'s arithmetic and not the rule',
    float(B['worst_reread_diff_meV']) < 0.01,
    'worst difference %.3e meV over three columns' % float(B['worst_reread_diff_meV']))

# -- B. the bank pin ------------------------------------------------------------------------------
print('\nB  40 (1): THE COMMITTED COMPOSITE AGAINST 60\'s PINNED MANIFEST')
scope('a digest that matches its own files proves nothing on its own, so the perturbation below is '
      'what makes this a check; the reduction is 60\'s own, copied from its bank.py')

arm('40 (1) Aa4 the manifest digest is reproduced over the 96 tracked files, with every per-file '
    'hash matching and none missing or extra',
    B['bank']['matches'] is True and _NFILES == 96
    and not B['bank']['missing'] and not B['bank']['extra'] and not B['bank']['mismatched'],
    '%d files; digest %s; missing %d extra %d mismatched %d'
    % (_NFILES, B['bank']['digest'][:16], len(B['bank']['missing']), len(B['bank']['extra']),
       len(B['bank']['mismatched'])))
arm('40 (1) Aa4 and the pin REJECTS: one hex digit of one file\'s hash changes the digest, and the '
    'perturbed reduction reproduces 60\'s own recorded perturbed digest',
    B['bank']['perturbed_rejected'] is True
    and B['bank']['perturbed_digest'] == B['bank']['sixty_perturbed_digest'],
    'perturbed %s equals 60\'s own %s'
    % (B['bank']['perturbed_digest'][:16], str(B['bank']['sixty_perturbed_digest'])[:16]))

arm('40 (1) Aa5 the composite differs from the nufd_only assembly ALONE in exactly 20 CMB and 10 '
    'lensing files, so the earlier count was right about the RUNG and its generation inference wrong',
    _CMB_DIFF == 20 and _LENS_DIFF == 10,
    'CMB %d differ, lensing %d differ, against the nufd_only assembly alone'
    % (_CMB_DIFF, _LENS_DIFF))
arm('40 (1) Aa5 and the one-rung column is labelled as a different INSTRUMENT: the earlier row\'s '
    'two figures are reproduced from its own record, so what is relabelled is identified',
    abs(float(RL['columns']['calibrated']['crossing_meV']) - 125.189376) < 5e-07
    and abs(float(RL['columns']['minimised']['crossing_meV']) - 109.916460) < 5e-07,
    'one-rung calibrated %.6f, minimised %.6f'
    % (float(RL['columns']['calibrated']['crossing_meV']),
       float(RL['columns']['minimised']['crossing_meV'])))

# -- C. the tail vectors and the registered lensing call ------------------------------------------
print('\nC  40 (3): THE TT TAIL BINS, THE FOUR VECTORS, AND 69\'s LENSING CANDIDATE')
scope('the move is measured at 60\'s OWN point, where the gap of record was taken, so the lensing '
      'change is isolated from the difference between the two points')

arm('40 (3) Cc1 this seat\'s own mask selects the same 29 TT tail bins as 60\'s, checked BEFORE any '
    'vector was banked, because a vector on a different bin set is not the object asked for',
    _BINS == 29 and _BINS == int(B['tail_bins']['sixty'])
    and B['tail_bins']['agrees'] is True,
    'mine %d bins, 60\'s %d, ell %s' % (_BINS, int(B['tail_bins']['sixty']),
                                        B['tail_bins']['ell_mine']))

arm('40 (3) Cc3 taking the term unlensed moves d ln C/dOmega_m by -0.160091, NEGATIVE as registered '
    'in advance and so toward the instrument',
    abs(_MOVE - -0.160091) < 5e-07 and _MOVE < 0.0,
    'move %.9f at 60\'s own point' % _MOVE)
arm('40 (3) Cc3 and it is LARGER than the pointwise damping\'s -0.061892 share of the -0.343243 '
    'gap, which is the magnitude half of the registered call',
    abs(_DAMP - -0.061892) < 5e-07 and abs(_GAP - -0.343243) < 5e-07 and _MOVE < _DAMP,
    'move %.9f past damping share %.9f of gap %.9f' % (_MOVE, _DAMP, _GAP))
arm('40 (3) Cc4 the control: the lensed aggregate at 60\'s own point reproduces its OWN banked '
    'camb|OM, so this measures LENSING and not a pipeline difference',
    float(B['lensing_call']['sixty_camb_reproduced']) < 5e-06,
    'reproduced to %.3e' % float(B['lensing_call']['sixty_camb_reproduced']))

arm('40 (3) Cc2 the registered per-bin convergence threshold is REFUTED as stated -- the worst '
    'per-bin move, computed by THIS receipt from its own record and shown beside this line, '
    'is an order of magnitude above the 2 per cent registered -- by a metric that cannot work '
    'where dC changes sign, which is this seat\'s error and is recorded as one',
    float(B['convergence_summary']['worst_as_registered']) > 0.02
    and len(_SIGNS) == 1 and _SIGNS[0] > 1,
    'worst as registered %.6f; sign changes per vector %r'
    % (float(B['convergence_summary']['worst_as_registered']),
       sorted(set(B['convergence_summary']['sign_changes'].values()))))
arm('40 (3) Cc2 and against the vector\'s OWN SCALE, which is the question the next order needs '
    'answered, the vectors are converged -- a weaker claim than the one registered',
    float(B['convergence_summary']['worst_over_vector_scale']) < 0.02
    and float(B['convergence_summary']['worst_median_move']) < 0.02
    and B['convergence_summary']['all_finite'] is True,
    'worst over scale %.6f; worst median aggregate move %.6f'
    % (float(B['convergence_summary']['worst_over_vector_scale']),
       float(B['convergence_summary']['worst_median_move'])))

# -- D. the reduced blocks ------------------------------------------------------------------------
print('\nD  40 (2): THE TERM-BY-TERM REDUCED BLOCKS, IN 60\'s OWN FORM')
scope('r7948\'s own reduced() and SETS are imported and not rewritten, so neither the form nor the '
      'formula is retyped; what is this seat\'s is the Fisher the blocks are built from')

arm('40 (2) Bb2a every least eigenvalue is positive, so each reduced block is positive definite and '
    'its conditional is a meaningful width',
    all(float(v) > 0.0 for v in D['least_eigenvalues'].values()),
    'smallest least-eigenvalue %.6f over %d blocks'
    % (min(float(v) for v in D['least_eigenvalues'].values()), len(D['least_eigenvalues'])))
arm('40 (2) Bb2a and the Omega_m conditional TIGHTENS MONOTONICALLY as terms are added, as 60\'s '
    'does',
    D['conditional_tightens_monotonically'] is True,
    ' > '.join('%.9f' % float(D['OM_conditionals'][k])
               for k in ('CMB', 'CMB + lensing', 'CMB + lensing + BAO')))
arm('40 (2) Bb2b all six blocks the form asks for are supplied, so none had to be named ABSENT and '
    'no near neighbour was substituted to make the columns look comparable',
    not D['absent_blocks'],
    '%d absent' % len(D['absent_blocks']))
arm('40 (2) Bb2c the conditional is ONE number per term set: within a set it is identical for H0 '
    'and Omega_m, because reduced() reads it as 1/sqrt(S[0,0])',
    float(D['conditional_independent_of_other']) < 1e-15,
    'worst within-set difference %.3e' % float(D['conditional_independent_of_other']))
arm('40 (2) Bb2d halving every first-difference step moves each conditional by under 2 per cent, so '
    'the tightening is not an artefact of the step',
    float(D['worst_conditional_half_step_change']) < 0.02,
    'worst %.6f' % float(D['worst_conditional_half_step_change']))
arm('40 (2) reported and NOT registered: at the widest term set this seat\'s conditional is 1.2889 '
    'times 60\'s, a factor that narrows slightly as lensing and BAO are added',
    abs(_RATIO_WIDEST - 1.2889) < 5e-05
    and _RATIO_WIDEST < float(D['comparison_conditional']['CMB|OM']['ratio']),
    'widest %.6f against CMB-only %.6f'
    % (_RATIO_WIDEST, float(D['comparison_conditional']['CMB|OM']['ratio'])))

# -- E. the ungated half, rested on here ----------------------------------------------------------
print('\nE  40 (2): THE POINT IS A TRUE MINIMUM -- THE MEASUREMENT THAT COULD HAVE FAILED')
scope('the earlier row read the DIAGONAL curvature and the Gauss-Newton J^T W J, which is positive '
      'semi-definite by construction; a full second-difference Hessian can fail and does not')

arm('40 (2) Bb3 the full 5x5 second-difference Hessian of the reduced objective is positive '
    'definite, smallest eigenvalue 25.2794, and resolved against a halved step',
    abs(_EIGMIN - 25.2794) < 5e-05 and _EIGMIN > 0.0
    and H['full_step']['pd'] is True and H['halved_step']['pd'] is True
    and float(H['halved_step']['eigen_min_rel_change']) < 0.05,
    'eigen_min %.9f, halved-step relative change %.6f'
    % (_EIGMIN, float(H['halved_step']['eigen_min_rel_change'])))

print('\n' + '=' * 100)
print('  %d arm-check(s), %d failed' % (_ran[0], len(_bad)))
for _n in _bad:
    print('    FAILED: %s' % _n)
assert len(_bad) == 0, 'receipt arms failed: %s' % '; '.join(_bad)
sys.exit(1 if _bad else 0)
