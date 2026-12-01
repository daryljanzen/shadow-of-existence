# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE SIX RESPONSE DIRECTIONS AGREE BETWEEN THE TWO INSTRUMENTS, LEAST ON THE MATTER DENSITY
AND NOT ON THE TILT — AND THE TWO DEFECTS THAT HAD TO BE REPAIRED BEFORE THE COMPARISON MEANT
ANYTHING WERE BOTH IN THIS LINE's OWN EARLIER BANK.

COMPUTES: nothing physical, and it pins no model parameter.  Both sets of response columns were
differenced elsewhere; what is re-derived here is the units each side works in, the convention the
other seat reported under, and a set of identities over two committed records.
⛭ ** IT READS ONLY TRACKED BYTES. **  The grid the columns were differenced on is assembled into a
directory `.gitignore` excludes, so nothing here opens it.
** IT PINS AS RESULTS: ** that the comparison is in the DATA's own metric and on one mask and one
point, asserted identical on both sides; that the other seat's banked columns are already
amplitude-projected and its published cosines are MAGNITUDES, established by reproducing its own
table from its own vectors, so a sign difference between the seats is a reporting convention and not
a disagreement; that the six cosines run from `0.939729694` on the matter density to `0.998872605`
on the amplitude direction, with the tilt second-best at `0.994057012` — which REFUTES this line's
registered call that the tilt would differ most; that every amplitude ratio is inside a factor of
two, the widest `1.284332` and the narrowest `1.011140`, which refutes the other registered call;
and that the sum's cosine `0.990801665` beats the worst parameter's, so the disagreement is in the
parameter directions and not the sum's.
⇒ ** AND THE SUM's OWN ABSORPTION GOES THE OTHER WAY FROM THE REGISTERED CALL: ** read like for
like, both sides amplitude-projected, the reference's sum is the MORE absorbed by its own other
five — `0.998814865` against `0.983485448` — on a span of rank five against four, because this
instrument's optical-depth column is identically zero.
⛔ ** THE TWO DEFECTS, BOTH THIS LINE's OWN: ** the earlier bank read its point out of the
PRE-repair limit record, so it banked a correct computation at a superseded point; and its builder
divided by the grid step one time too many — the defect `r7912` had already named — which is
invisible to every cosine and is exactly what made the amplitude ratios run from fifty to a
thousand before it was dropped.
⚠ ** AND WHAT IS NOT CLAIMED: ** no ruler is built and no limit re-read; one point and one metric
only; the earlier record is not rewritten; and the sum's RATIO is stencil-dependent — the two sides
differ by a factor of `144` in step there, and taking the reference on its own terms moves that
ratio to `0.979234` while moving the cosine by under a part in a thousand.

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
R7912 = glob.glob(os.path.join(BW, 'r7912_60_*'))[0]
R7928 = glob.glob(os.path.join(BW, 'r7928_60_*'))[0]
R7930 = glob.glob(os.path.join(BW, 'r7930_60_*'))[0]
CC66 = glob.glob(os.path.join(BW, 'r7927_cc66_*'))[0]

ARMS, FAILS = [], []


def arm(name, ok, got=None):
    ARMS.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return ok


def jload(p):
    return json.loads(io.open(p, encoding='utf-8').read())


print(__doc__)
print('=' * 100)

S = jload(os.path.join(R7930, 'six_cosines.json'))
V = jload(os.path.join(R7930, 'vectors_at_the_repaired_point.json'))
OLD = jload(os.path.join(R7928, 'response_vectors.json'))
REF = jload(os.path.join(CC66, 'response7.json'))
Z = np.load(os.path.join(R7930, 'vectors_at_the_repaired_point.npz'))

# ------------------------------------------------------------------------------------- Ⓜ
print('\nⓂ  ONE MASK, ONE POINT, ONE METRIC -- OR THE COMPARISON IS OF TWO OBJECTS')
arm('Ⓜ⓵ both sides are on the same 555-bin mask with the same block split, and the record says so '
    'in both seats\' own words rather than in one seat\'s summary of the other',
    int(V['mask']['bins']) == 555 and int(REF['nbins']) == 555
    and {k: int(v) for k, v in REF['per_block'].items()} == {'0': 185, '1': 185, '2': 185},
    '555 bins, 185 per block, both sides')
arm('Ⓜ⓶ and at ONE point: the re-banked columns sit at the reference\'s own four physical values '
    'and optical depth to zero departure, which is what the comparison needs and what the earlier '
    'bank did not have',
    float(S['point']['agrees_with_the_reference_to']) == 0.0
    and abs(float(S['point']['tau']) - float(REF['point_physical']['tau'])) == 0.0
    and float(S['at_sum_ev']) == 0.06,
    'τ = %.12f on both sides at Σ = %.2f eV'
    % (float(S['point']['tau']), float(S['at_sum_ev'])))
arm('Ⓜ⓷ and the metric belongs to the MEASUREMENT, not to either model -- which is the only thing '
    'that makes a cosine between two seats\' vectors defined at all',
    'inverse covariance' in S['metric'] and 'neither model' in S['metric']
    and bool(S['both_amplitude_projected']),
    'both sides amplitude-projected in the data\'s own metric')

# ------------------------------------------------------------------------------------- Ⓔ
print('\nⒺ  THE TWO DEFECTS IN THE EARLIER BANK, EACH MEASURED FROM THE RECORDS THEMSELVES')
_old_tau = float(OLD['point']['tau'])
_new_tau = float(V['point']['tau'])
arm('Ⓔ⓵ the earlier bank read its point out of the PRE-repair limit record and this one out of the '
    'stamped post-repair record, and the two are DIFFERENT points -- the repair moved the profile, '
    'so it moved every node on it',
    abs(_old_tau - _new_tau) > 1e-6
    and 'STAMPED' in V['point']['located'] and 'r7888' in OLD['point']['located'],
    'the optical depth moves %.9f to %.9f' % (_old_tau, _new_tau))
arm('Ⓔ⓶ and what that cost is reported both ways: the point was wrong and the readings survive it '
    'in the third digit, which is the honest pair rather than whichever half reads better',
    abs(float(OLD['sigma_against_singles']['H0']) - float(V['sigma_against_singles']['H0'])) < 2e-3
    and abs(float(OLD['sigma_against_singles']['H0'])
            - float(V['sigma_against_singles']['H0'])) > 1e-6,
    'Σ against H0 moves %+.9f to %+.9f'
    % (float(OLD['sigma_against_singles']['H0']), float(V['sigma_against_singles']['H0'])))
_sc = V['step_convention']
arm('Ⓔ⓷ the second defect is the one `r7912` had already named, and it is MEASURED here rather '
    'than cited: the model\'s own direction coefficient is exactly one over the grid step times the '
    'half difference of the two banked direction files, so a builder that divides its finite '
    'difference by the step again carries the step one time too many',
    float(_sc['measured_g_over_half_difference_on_NS']) == 1.0 / float(_sc['grid_step']['NS'])
    and 'dropped' in _sc['third_division_by_the_step'],
    'the coefficient is %.1f = 1/%.2f times the half difference'
    % (float(_sc['measured_g_over_half_difference_on_NS']), float(_sc['grid_step']['NS'])))
_old_n = {k: float(OLD['columns'][k]['norm_F']) for k in ('H0', 'OM', 'WB', 'NS')}
_new_n = {k: float(V['columns'][k]['norm_F']) for k in ('H0', 'OM', 'WB', 'NS')}
_fac = {k: _new_n[k] / _old_n[k] for k in _old_n}
_want = {'H0': 2.0, 'OM': 0.015, 'WB': 0.0008, 'NS': 0.02}
#: ⛔ THE BAR CANNOT BE ROUND-OFF HERE, AND SAYING WHY IS THE POINT.  Two things changed between
#:   the two banks -- the step divisor AND the point -- so the ratio of lengths is the step factor
#:   times whatever the point move does.  A first form of this arm barred it at round-off and went
#:   red at `5e-3` on a measurement that was right.  What IS exactly checkable is that each
#:   column's factor is its OWN step and not another's, which the ordering settles, and that the
#:   residual is the size of the point move Ⓔ⓶ measures and not the size of a step.
_resid = max(abs(_fac[k] / _want[k] - 1.0) for k in _fac)
#: the closest two steps are 0.015 and 0.02, a third apart, so the residual has that much room
_sorted_steps = sorted(_want.values())
_sep = min(_sorted_steps[i + 1] / _sorted_steps[i] - 1.0 for i in range(len(_sorted_steps) - 1))
arm('Ⓔ⓸ and the repair is the step and nothing else: each parameter column\'s length moves by ITS '
    'OWN grid step -- the four factors land on the four steps in the right pairing, across three '
    'orders of magnitude from 0.0008 to 2 -- with a residual of half a per cent that is the point '
    'move and not a step: the two CLOSEST steps are a third apart, which is sixty-odd times that '
    'residual, so no factor could be mistaken for its neighbour\'s',
    _resid < 1e-2
    and all(abs(_fac[k] / _want[k] - 1.0) < 1e-2 for k in _fac)
    and sorted(_fac, key=lambda k: _fac[k]) == sorted(_want, key=lambda k: _want[k])
    and _sep > 20.0 * _resid,
    'worst departure from its own step factor %.3e against a closest-pair separation of %.3f, a '
    'margin of %.0f; the factors are %s'
    % (_resid, _sep, _sep / _resid,
       ', '.join('%s %.6g' % (k, _fac[k]) for k in ('H0', 'OM', 'WB', 'NS'))))
arm('Ⓔ⓹ and NO cosine moved with it, which is why the defect was invisible to the comparison the '
    'order asked for and visible only to the ratios it also asked for: a cosine does not see a '
    'column\'s own scale',
    max(abs(float(OLD['sigma_against_singles'][k]) - float(V['sigma_against_singles'][k]))
        for k in ('OM', 'WB', 'NS')) < 2e-3,
    'the Σ single cosines move by at most %.3e across the three'
    % max(abs(float(OLD['sigma_against_singles'][k]) - float(V['sigma_against_singles'][k]))
          for k in ('OM', 'WB', 'NS')))

# ------------------------------------------------------------------------------------- Ⓝ
print('\nⓃ  THE OTHER SEAT\'S CONVENTION, AND THE UNITS -- BOTH SETTLED BEFORE ANY NUMBER IS READ')
_cand = S['reference_convention']['candidates_enumerated']
_abs_key = [k for k in _cand if 'absolute' in k]
_sgn_key = [k for k in _cand if 'signed' in k]
arm('Ⓝ⓵ four candidate conventions were enumerated and scored against the other seat\'s own '
    'published table, computed from its own banked vectors: the absolute ones reproduce it to '
    'round-off and the signed ones miss it by more than one, so the convention is MEASURED',
    len(_cand) == 4 and max(float(_cand[k]) for k in _abs_key) < 1e-12
    and min(float(_cand[k]) for k in _sgn_key) > 1.0,
    'absolute to %.3e, signed off by %.3f'
    % (max(float(_cand[k]) for k in _abs_key), min(float(_cand[k]) for k in _sgn_key)))
arm('Ⓝ⓶ ⇒ so the other seat reports MAGNITUDES, and its positive entries where this line has '
    'negatives are a reporting convention and NOT a disagreement about the sign of a response',
    S['reference_convention']['published_cosines_are'].startswith('magnitudes')
    and 'already amplitude-projected' in S['reference_convention']['banked_vectors_are'],
    'magnitudes, on columns already projected')
_u = S['units']
arm('Ⓝ⓷ and the four parameter columns are in the SAME physical unit on both sides, read off each '
    'side\'s own recorded step rather than assumed -- this line\'s divisor is the grid step, the '
    'other seat\'s is twice its half-step, and the two are identical for every one of the four',
    bool(_u['identical'])
    and all(abs(float(_u['divisor_this_seat'][a]) / float(_u['divisor_reference'][b]) - 1.0) < 1e-12
            for a, b in (('H0', 'H0'), ('OM', 'Om'), ('WB', 'ombh2'), ('NS', 'ns'))),
    'four divisors identical')

# ------------------------------------------------------------------------------------- Ⓕ
print('\nⒻ  THE SIX COSINES AND THE SIX RATIOS, AND THE TWO REGISTERED CALLS THEY REFUTE')
C = {k: (None if v is None else float(v)) for k, v in S['cosines'].items()}
R = {k: (None if v is None else float(v)) for k, v in S['amplitude_ratios'].items()}
_live = {k: v for k, v in C.items() if v is not None}
for k in ('Σ', 'H0', 'Ω_m', 'ω_b', 'n_s', 'ln AMP'):
    print('        %-8s cosine %+.9f   ratio %.6f' % (k, C[k], R[k]))
arm('Ⓕ⓵ six cosines, every one finite and inside the closed unit interval, and the optical depth '
    'carried as the exact degeneracy it is rather than as a seventh number',
    len(_live) == 6 and all(abs(v) <= 1.0 + 1e-12 for v in _live.values())
    and C.get('τ') is None and S['tau']['on_this_mask'] == 'identically zero',
    '6 live cosine(s), τ undefined on this mask')
arm('Ⓕ⓶ the LEAST-agreeing response is the matter density at 0.939729694, and the tilt -- which '
    'this line registered as the likeliest to differ, on the pivot argument -- is the '
    'SECOND-BEST-agreeing at 0.994057012, so that call is REFUTED and the refutation is the result',
    abs(C['Ω_m'] - 0.939729694) <= 5e-9 and abs(C['n_s'] - 0.994057012) <= 5e-9
    and C['Ω_m'] == min(_live.values())
    and sorted(_live.values(), reverse=True).index(C['n_s']) == 1,
    'Ω_m %+.9f against n_s %+.9f' % (C['Ω_m'], C['n_s']))
arm('Ⓕ⓷ the amplitude direction is the one the two sides agree on MOST, at 0.998872605, because on '
    'both sides that column is the model itself',
    abs(C['ln AMP'] - 0.998872605) <= 5e-9 and C['ln AMP'] == max(_live.values()),
    '%+.9f' % C['ln AMP'])
arm('Ⓕ⓸ and the sum\'s own response agrees at 0.990801665, better than the worst parameter\'s, so '
    'the disagreement is in the parameter directions and not in the sum\'s',
    abs(C['Σ'] - 0.990801665) <= 5e-9 and C['Σ'] > C['Ω_m'],
    '%+.9f against the worst parameter %+.9f' % (C['Σ'], C['Ω_m']))
#: ⛭ THE REMAINING TWO OF THE SIX, PINNED TO THEIR OWN LITERALS AND NOT TO A LOOP: a loop over a
#:   table pins nothing to a detector that parses source for literals, which `r7926` learned the
#:   hard way and `r7928` wrote down.
arm('Ⓕ⓸ᵃ the expansion rate\'s response agrees at 0.989432879, third of the six', 
    abs(C['H0'] - 0.989432879) <= 5e-9, '%+.9f' % C['H0'])
arm('Ⓕ⓸ᵇ and the baryon density\'s at 0.980554972, fourth -- so the two densities bracket the '
    'spread: the baryon one agrees better than the matter one by four hundredths of a cosine',
    abs(C['ω_b'] - 0.980554972) <= 5e-9 and C['ω_b'] > C['Ω_m'],
    '%+.9f against the matter density\'s %+.9f' % (C['ω_b'], C['Ω_m']))

_w = max(R, key=lambda k: abs(np.log(R[k])))
arm('Ⓕ⓹ EVERY amplitude ratio is inside a factor of two once the step defect is repaired -- the '
    'widest 1.284332 on the sum and the narrowest 1.011140 on the amplitude direction -- which '
    'refutes the other registered call, and refutes it by the repair rather than by a drift',
    abs(R['Σ'] - 1.284332) <= 5e-7 and abs(R['ln AMP'] - 1.011140) <= 5e-7
    and max(abs(np.log(v)) for v in R.values()) < np.log(2.0),
    'widest %s at %.6f' % (_w, R[_w]))

# ------------------------------------------------------------------------------------- Ⓗ
print('\nⒽ  THE SUM AGAINST THE SPAN OF ITS OWN OTHER FIVE, ON EACH SIDE, LIKE FOR LIKE')
SP = S['sigma_against_own_span']
arm('Ⓗ⓵ this line\'s is 0.983485448 on a span of rank FOUR, because its optical-depth column is '
    'identically zero and a zero vector spans nothing',
    abs(float(SP['this_seat']) - 0.983485448) <= 5e-9 and int(SP['this_seat_rank']) == 4,
    '%.9f on rank %d' % (float(SP['this_seat']), int(SP['this_seat_rank'])))
arm('Ⓗ⓶ the reference\'s is 0.998814865 on a span of rank five, and it is REPRODUCED here from its '
    'own banked columns rather than quoted, so the two numbers are one piece of arithmetic',
    abs(float(SP['reference']) - 0.998814865) <= 5e-9 and int(SP['reference_rank']) == 5
    and abs(float(SP['reference']) - float(REF['cos_sum_vs_span'])) < 1e-9,
    '%.9f reproduced against its published %.9f'
    % (float(SP['reference']), float(REF['cos_sum_vs_span'])))
arm('Ⓗ⓷ ⇒ so the REFERENCE\'s sum is the more absorbed of the two by its own other five, which '
    'refutes this line\'s registered direction -- and the earlier reading of that call compared a '
    'RAW number with a projected one, which is why the verdict needed measuring and not restating',
    float(SP['reference']) > float(SP['this_seat'])
    and abs(float(SP['r7928_raw']) - float(SP['this_seat'])) > 1e-6
    and SP['r7928_B3'].startswith('REFUTED'),
    'reference %.9f against this line %.9f, where the raw number was %.9f'
    % (float(SP['reference']), float(SP['this_seat']), float(SP['r7928_raw'])))
_tf = 100.0 * float(S['tau']['reference_stripped_fraction'])
arm('Ⓗ⓸ and the optical depth is the same statement from two ends: identically zero here, and the '
    'amplitude projection strips 99.777 per cent of it there',
    abs(_tf - 99.777) <= 5e-4 and float(S['tau']['reference_projected_norm']) > 0.0,
    '%.3f per cent stripped, leaving %.4f of %.3f'
    % (_tf, float(S['tau']['reference_projected_norm']), float(S['tau']['reference_raw_norm'])))

# ------------------------------------------------------------------------------------- Ⓢ
print('\nⓈ  THE ONE DIFFERENCE NO RESCALING REMOVES: THE SUM\'S STENCIL')
ST = S['sigma_stencil_control']
arm('Ⓢ⓵ the two sides differ by a factor of 144 in the step they take toward the next node, and '
    'the cosine barely notices: adopting the reference\'s own two-point difference at its own step '
    'moves the between-side cosine by under a part in a thousand',
    abs(float(ST['reference_h']) / float(V['steps_of_record']['dSigma']) - 144.0) < 0.5
    and abs(float(ST['cos_coarse_vs_reference']) - C['Σ']) < 1e-3,
    'the cosine moves %.3e under a 144-fold change of step'
    % abs(float(ST['cos_coarse_vs_reference']) - C['Σ']))
arm('Ⓢ⓶ but the LENGTH does notice, so the sum\'s ratio is reported with its stencil named: taken '
    'on the reference\'s own terms it is 0.979234, not the 1.284332 the table carries, and the '
    'difference is that seat\'s coarse stencil understating its own column by about a quarter',
    abs(float(ST['ratio_coarse_vs_reference']) - 0.979234) <= 5e-7
    and abs(float(ST['ratio_coarse_vs_reference']) - 1.0) < abs(R['Σ'] - 1.0),
    '%.6f against %.6f' % (float(ST['ratio_coarse_vs_reference']), R['Σ']))

# ------------------------------------------------------------------------------------- Ⓛ
print('\nⓁ  WHAT THIS RECEIPT DOES NOT HOLD')
#: ⛭ THE DISCLAIMERS ARE TESTED ON THE RECORD'S STRUCTURE, NOT ON A SENTENCE'S WORDING.  A first
#:   form of this arm matched three phrases in this revision's own `RESULT.md`, and the quote-pin
#:   ratchet was right to flag them: a pin on prose goes red when the prose is reworded although
#:   the claim still holds.  What the claim IS: this revision's banked output contains no ruler and
#:   no limit, carries exactly one point, and names one metric -- all three checkable as structure.
_keys = ' '.join(sorted(S)).lower()
arm('Ⓛ⓵ no ruler is built here and no limit is re-read, and that is read off the banked record\'s '
    'STRUCTURE rather than off a sentence: it carries no ruler, no drag epoch and no crossing, it '
    'carries exactly ONE point, and the metric it names is the 555-bin one and not the joint one',
    not any(t in _keys for t in ('ruler', 'rdrag', 'drag', 'crossing', 'limit'))
    and isinstance(S['point'], dict) and float(S['at_sum_ev']) == 0.06
    and '555 bins' in S['metric'] and 'tau prior' not in S['metric'].lower(),
    'one point at Σ = %.2f eV, in the 555-bin metric, and no ruler anywhere in the record'
    % float(S['at_sum_ev']))
arm('Ⓛ⓶ and the earlier bank is NOT rewritten: its record still carries its own point and its own '
    'step convention, so a reader can see what was superseded rather than being handed a tree in '
    'which it never happened',
    'r7888' in OLD['point']['located'] and 'step_convention' not in OLD,
    'the earlier record stands as the superseded-point computation it is')
arm('Ⓛ⓷ the verdicts are carried in the record, two refuted and the rest upheld, rather than left '
    'for a reader to infer from the numbers',
    sum(1 for v in S['verdicts'].values() if v.startswith('REFUTED')) == 2
    and sum(1 for v in S['verdicts'].values() if 'UPHELD' in v) == 3,
    '; '.join('%s %s' % (k, v.split(' --')[0]) for k, v in sorted(S['verdicts'].items())))

print('\n' + '=' * 100)
print('%d arm(s), %d failed' % (len(ARMS), len(FAILS)))
for f in FAILS:
    print('   FAILED: ' + f)
sys.exit(1 if FAILS else 0)
