# -*- coding: utf-8 -*-
"""P15 -- THE LENSING KERNEL IS THE OPERATOR CAMB APPLIES, AND THE RESIDUAL IS A TRUNCATION OFFSET
LOCATED BY A TWO-SIDED PROBE.

COMPUTES: camb.correlations.lensed_cls applied to CAMB's own unlensed_scalar and lensing potential
spectra at this seat's own point, compared against CAMB's own lensed_scalar on the instrument's
555-bin mask, block by block, with the deviation measured against each block's own RMS and never
against a single bin's own value; the same comparison over a ladder in lmax and in
lens_potential_accuracy and with the high-L lensing template on and off; the same comparison with
the RAW C_L^phiphi substituted for the kernel's own convention, and the raw column multiplied by
[L(L+1)]^2/2pi against the kernel's own column; and a two-sided multiplicative probe of the
potential input locating the offset and the point at which the comparison rejects.
IT DOES NOT COMPUTE node 60's lensing share, its damping share, its amplitude correction, its
frozen-template finding or its anti-alignment, builds no live operator of its own, reads no
crossing or limit, and mints no quote-pin key.

Order r7961 (69) item 41. PREDICTION.md committed ALONE at 545619f08 and pushed before a line of
the computation existed. Record is kernel_validation.json. Item 41's second half is GATED on node
60's r7962 and is reported NOT EVALUABLE there with the reason named.

WHAT VALIDATING THE KERNEL FOUND:

  THE KERNEL IS THE OPERATOR CAMB APPLIES, AT BOTH BARS REGISTERED BEFORE MEASURING. Applied to
  CAMB's own unlensed and potential spectra, it returns CAMB's own lensed spectrum on the 555-bin
  mask to a worst deviation of 6.1236e-05 of the block's own RMS -- inside the 1 per cent primary
  bar and inside the 0.1 per cent stronger claim. So a gate on node 60's r7962 operator can mean
  what it is meant to mean, which is the whole reason this row exists.

  AND THE MEASURE WAS CHOSEN BEFORE THE MEASUREMENT, FOR A STATED REASON. Item 40 registered a
  per-bin threshold on a response vector and it was refuted as stated -- by the metric, not the
  vectors, because the quantity changed sign inside the band. TE changes sign repeatedly across
  this mask and EE falls by orders of magnitude across it, so every bar here is against a block's
  own RMS. The reason was written into the registration in advance.

  THE phiphi CONVENTION IS IDENTIFIED BY ARITHMETIC AND TWO-SIDEDLY. The kernel takes
  [L(L+1)]^2 C_L^phiphi / 2pi. Feeding the RAW C_L^phiphi that r7945's pieces banks degrades the
  reproduction by a factor of 571.28, and multiplying that raw column by [L(L+1)]^2/2pi reproduces
  the kernel's own column to 1.9460e-16. Omitting the factor breaks the operator and applying it IS
  the operator, so the convention rests on neither a docstring nor a recollection.

  THE SETTING THE RESIDUAL TRACKS IS lmax HEADROOM, READ OFF A LADDER. The worst deviation falls
  monotonically with lmax: 1.5055e-04 at the corpus's own 2600, 1.1600e-04 at 3000, 8.3719e-05 at
  3500, 6.1236e-05 at 4000. Raising lens_potential_accuracy above 1 makes it slightly WORSE, which
  is reported rather than smoothed.

WHAT WENT AGAINST WHAT THIS SEAT EXPECTED, BOTH RECORDED AS SUCH:

  THE REGISTERED FAILABILITY RANGE DOES NOT REJECT, AND THE REASON IS THE FINDING. The registration
  said a small multiplicative perturbation of the potential input would drive the comparison red.
  Within |eps| <= 1e-2 it does not: the residual is a SYSTEMATIC under-lensing, so a small POSITIVE
  perturbation CANCELS part of it instead of adding to it. The deviation is non-monotone in eps and
  minimised at eps = +0.001, where it falls to 4.3336e-05 from 6.1236e-05 unperturbed. That LOCATES
  the offset rather than bounding it: the kernel under-lenses by about what a one-part-in-a-thousand
  scaling of C_L^phiphi would supply, which is the same truncation the lmax ladder measures. Probed
  two-sidedly and wider, the check does reject -- the 1 per cent bar at |eps| = 0.30 and a detector
  keyed on the achieved agreement at |eps| = 0.05. The registered range is reported as having
  failed to reject, not rescued by widening it.

  AND use_lensing_template CHANGES NOTHING, WHERE THIS SEAT EXPECTED IT TO BE THE ANSWER. Its
  factor is exactly 1 at every lmax on the ladder. The template extends inputs ABOVE their supplied
  maximum, and the kernel is called with lmax equal to the inputs' own maximum, so there is nothing
  above it to extend. The registration said the setting would be named from the ladder; the ladder
  names lmax headroom and not the template, which is the opposite of what was expected.
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7961_cc66_the_lensing_kernel_validated_against_cambs_own_lensed_spectra')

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


J = json.load(io.open(os.path.join(R, 'kernel_validation.json'), encoding='utf-8'))
BEST, CONV, FAIL = J['best'], J['convention'], J['failability']

#: every figure the INDEX row prints, bound to a NAMED constant so each pin is a comparison on a
#: name.  NOTE: the record's at_corpus_config keys are the STRINGS 'false'/'true': json.dump lowercases
#: boolean keys, and indexing it with Python's False would raise.
_WORST = float(BEST['worst_over_rms'])
_AT2600 = float(J['at_corpus_config']['false']['worst_over_rms'])
_BY = {k: float(v) for k, v in J['by_lmax'].items()}
_RATIO = float(CONV['ratio'])
_REBUILD = float(CONV['raw_times_factor_matches_kernel_column'])
_MINDEV = float(FAIL['minimum_deviation'])
_BINS = int(J['n_bins'])
_PERBLOCK = int(J['bins_per_block']['TT'])
_BESTLMAX = int(BEST['lmax'])

print(__doc__)
print('=' * 100)

# -- A. the kernel is the operator --------------------------------------------------------------
print('\nA  41 (1): THE KERNEL AGAINST CAMB`s OWN LENSED SPECTRA')
scope('the comparison is on the instrument`s own 555-bin mask, block by block, against each '
      'block`s own RMS -- never a single bin`s own value, because TE changes sign across this mask '
      'and EE falls by orders of magnitude across it')
scope('both bars were registered at 545619f08 before any measurement, with that reason stated')

arm('41 (1) Aa1 the kernel reproduces CAMB`s own lensed_scalar to 6.1236e-05 of the block`s own '
    'RMS, inside the registered 1 per cent primary bar',
    abs(_WORST - 6.1236e-05) < 5e-09 and _WORST < 0.01,
    'worst %.9e over three blocks at lmax %d' % (_WORST, _BESTLMAX))
arm('41 (1) Aa2 and inside the stronger 0.1 per cent claim registered as what was expected to hold',
    _WORST < 0.001,
    'worst %.9e against 0.001' % _WORST)
arm('41 (1) the mask is the instrument`s own: 555 bins, 185 in each of TT, TE and EE',
    _BINS == 555 and _PERBLOCK == 185
    and all(int(v) == 185 for v in J['bins_per_block'].values()),
    '%d bins, %s' % (_BINS, J['bins_per_block']))

# -- B. the convention ---------------------------------------------------------------------------
print('\nB  41 (1): THE phiphi CONVENTION, BY ARITHMETIC AND TWO-SIDEDLY')
scope('a convention read off a docstring is a recollection; these two measurements make it a '
      'finding -- omitting the factor breaks the operator, and applying it IS the operator')

arm('41 (1) Aa3 feeding the RAW C_L^phiphi degrades the reproduction by a factor of 571.28',
    abs(_RATIO - 571.28) < 0.005 and _RATIO > 100.0,
    'raw %.9e vs correct %.9e, factor %.6f'
    % (float(CONV['worst_with_raw_clpp']), float(CONV['worst_with_correct_clpp']), _RATIO))
arm('41 (1) Aa3 and the raw column times [L(L+1)]^2/2pi reproduces the kernel`s own column to '
    '1.9460e-16',
    abs(_REBUILD - 1.9460e-16) < 5e-20 and _REBUILD < 1e-12,
    'relative difference %.6e' % _REBUILD)

# -- C. the ladder -------------------------------------------------------------------------------
print('\nC  41 (1): THE SETTING THE RESIDUAL TRACKS, READ OFF A LADDER')
scope('the order asks what settings this needs; the answer is measured over a ladder rather than '
      'asserted, and the registered direction was that the deviation falls with headroom')

arm('41 (1) Aa4 the deviation falls monotonically with lmax: 1.5055e-04 at the corpus`s own 2600 '
    'down to 6.1236e-05 at 4000',
    abs(_BY['2600'] - 1.5055e-04) < 5e-09 and abs(_BY['4000'] - 6.1236e-05) < 5e-09
    and _BY['4000'] < _BY['3500'] < _BY['3000'] < _BY['2600']
    and J['falls_with_lmax'] is True,
    '2600 %.6e > 3000 %.6e > 3500 %.6e > 4000 %.6e'
    % (_BY['2600'], _BY['3000'], _BY['3500'], _BY['4000']))
arm('41 (1) Aa4 and raising lens_potential_accuracy above its corpus value makes it slightly '
    'WORSE, reported rather than smoothed',
    float(J['by_acc']['4']) > float(J['by_acc']['1'])
    and float(J['by_acc']['8']) > float(J['by_acc']['1']),
    'accuracy 1 %.6e, 4 %.6e, 8 %.6e'
    % (float(J['by_acc']['1']), float(J['by_acc']['4']), float(J['by_acc']['8'])))
arm('41 (1) Aa6 UNREGISTERED and against expectation: use_lensing_template changes the answer by a '
    'factor of exactly one at every lmax, because the kernel is called with lmax equal to the '
    'inputs` own maximum and the template only extends inputs ABOVE it',
    all(abs(float(v) - 1.0) < 1e-12 for v in J['template_gain_by_lmax'].values()),
    'gains %s' % {k: '%.6f' % float(v) for k, v in sorted(J['template_gain_by_lmax'].items())})

# -- D. the two-sided probe ----------------------------------------------------------------------
print('\nD  41 (1): THE REGISTERED FAILABILITY RANGE DOES NOT REJECT, AND WHY')
scope('the registration said a small multiplicative perturbation would drive the comparison red; '
      'it does not within the range registered, and the reason locates the residual')

arm('41 (1) Aa5 the registered range |eps| <= 1e-2 does NOT reject, so that claim is refuted as '
    'stated',
    FAIL['registered_range_rejects'] is False,
    'registered range rejects: %s' % FAIL['registered_range_rejects'])
arm('41 (1) Aa5 the deviation is NON-MONOTONE in eps and minimised at a POSITIVE perturbation, '
    'falling to 4.3336e-05 from the unperturbed value -- so the residual is a systematic '
    'under-lensing that a small positive scaling cancels, which locates it',
    abs(_MINDEV - 4.3336e-05) < 5e-09 and _MINDEV < _WORST
    and float(FAIL['eps_minimising_deviation']) > 0.0,
    'minimum %.9e at eps %s, against %.9e unperturbed'
    % (_MINDEV, FAIL['eps_minimising_deviation'], _WORST))
_EPS_PRIMARY = abs(float(FAIL['smallest_abs_eps_rejected_by_primary']))
_EPS_SENSITIVE = abs(float(FAIL['smallest_abs_eps_rejected_by_sensitive']))
arm('41 (1) Aa5 and probed two-sidedly the check DOES reject, so the reproduction is a check and '
    'not a certificate: the 1 per cent bar is crossed at |eps| = 0.30 and a detector keyed on the '
    'achieved agreement at |eps| = 0.05',
    abs(_EPS_PRIMARY - 0.30) < 5e-03 and abs(_EPS_SENSITIVE - 0.05) < 5e-04
    and FAIL['smallest_abs_eps_rejected_by_primary'] is not None
    and FAIL['smallest_abs_eps_rejected_by_sensitive'] is not None,
    'primary bar crossed at |eps| %s; achieved-agreement detector at |eps| %s'
    % (FAIL['smallest_abs_eps_rejected_by_primary'],
       FAIL['smallest_abs_eps_rejected_by_sensitive']))

# -- E. the gated half ---------------------------------------------------------------------------
print('\nE  41 (2): THE INSTRUMENT`s OWN SPECTRA, GATED')
_gate = J['r7962_present']
arm('41 (2) the gated half is declared, not quietly answered: 60`s r7962 is %s, and CAMB`s own '
    'lensed spectra are NOT a substitute for its banked operator'
    % ('PRESENT' if _gate else 'ABSENT'),
    (_gate is False and any(a.get('tag') == 'Bb1' and a.get('evaluable') is False
                            for a in J['arms'])) or _gate is True,
    'r7962 present: %s; Bb1 recorded NOT EVALUABLE with its reason' % _gate)

print('\n' + '=' * 100)
print('  %d arm-check(s), %d failed' % (_ran[0], len(_bad)))
for _n in _bad:
    print('    FAILED: %s' % _n)
assert len(_bad) == 0, 'receipt arms failed: %s' % '; '.join(_bad)
sys.exit(1 if _bad else 0)
