# -*- coding: utf-8 -*-
"""P15 -- CAMB's DAMPING SCALE IS THE QUADRATURE OF A LOCAL INTEGRAND RATHER THAN AN ENVELOPE FIT,
AND TWO OF THE REGISTERED ARMS CANNOT BE EVALUATED AS WRITTEN -- WHICH IS REPORTED, NOT PATCHED.

COMPUTES: at the reference's own Sigma = 0.06 profile minimum, CAMB's derived damping wavenumber
k_d and the two acoustic-angle identities that fix its units; the damping FACTOR exp(-(k/k_d)^2)
pointwise on 24 log-spaced k from 0.02 to 0.40 1/Mpc, with its first derivatives in Om and omega_b
by central difference and a halved-step convergence check; and the whitened 555-bin CMB responses
to omega_b, n_s and tau, their norms over four ell bands that partition the mask, and tau's overlap
with the amplitude direction.
IT DOES NOT COMPUTE a Fisher matrix, an error bar, or any envelope fit to the spectrum; it performs
no basis transformation, reports no limit and re-reads no crossing -- the crossing of record stays
33.98 meV by 69's r7939 ruling.

Order r7949 (69) item 36. PREDICTION.md committed ALONE at bfc1dd1df and pushed before a line of
the computation existed. Record is damping_and_responses.json.

WHAT HOLDS, WHAT IS REFUTED, AND WHAT CANNOT BE JUDGED AT ALL:

  TWO REGISTERED ARMS ARE UNEVALUABLE, AND SAYING SO IS A RESULT RATHER THAN A GAP.

  (1) Ⓐ⓵ REGISTERED A READ OF CAMB's FORTRAN SOURCE. The installed CAMB 2.0.4 ships camblib.so and
  zero .f90 files, so there is no source to read and the arm cannot be evaluated as written. The
  definition is established from the shipped binary instead: __results_MOD_ddamping_da sits in the
  symbol table beside __results_MOD_dsound_da_exact and __results_MOD_dsound_da_approx, i.e. as a
  d(quantity)/da integrand of exactly the form the sound horizon uses, so k_d is the quadrature of
  a LOCAL integrand along the thermal history -- not a fit to the observed envelope of the peaks.
  => THIS IS WHAT MAKES 60's PEAK-READ COMPARISON THE LIKE-FOR-LIKE ONE, and its 10.55 per cent
  suppression-matched residual a CROSS-DEFINITION number rather than a discrepancy in one object.

  (2) Ⓑ⓷ REGISTERED THE TWO SENSITIVITIES COMPARED "once each is scaled by the parameter's own
  Fisher error". No banked record carries a Fisher error for omega_b -- r7943's block banks
  correlations and eigenvalues, r7947's banks 2x2 blocks for the (Sigma, H0) and (Sigma, Om) pairs
  only -- and this computation builds no Fisher. So the arm reports the PER-UNIT-STEP comparison,
  which is a different normalisation, and under it the ordering is the OPPOSITE of the one I
  registered: Om moves the damping factor 1.6097x MORE than omega_b, where I registered omega_b as
  the larger. The direction I expected is contradicted under this scaling and UNTESTED under the
  one I registered, and the arm says so rather than letting 60 read it as settled.

  THE IDENTITIES CLOSE TO ROUND-OFF, AND THE WORD "EXACTLY" IS WITHDRAWN. thetastar =
  100*rstar/DAstar closes to a relative zero; thetad = 100*pi/(k_d*DAstar) closes to 1.7277e-16,
  one ulp. The first form of this arm asserted == 0.0 for both and FAILED on the second -- the same
  over-claim 35 (U+32BF) caught on an overlap. The units are the reason the pair is worth pinning
  at all: DAstar is returned in Gpc while rstar is Mpc and k_d is 1/Mpc, so the trap is a factor of
  1000, where I had registered a factor of 100.

  THE DAMPING FACTOR FALLS MONOTONE AND BARYONS RAISE IT EVERYWHERE. exp(-(k/k_d)^2) runs
  0.979953359 at k = 0.02 down to 3.035026e-04 at k = 0.40, strictly falling, and d(factor)/d(omega_b)
  is POSITIVE at every one of the 24 grid points (5.727545e-02 to 8.570670e+00) -- more baryons
  shorten the diffusion length, so the suppression weakens. Halving both steps moves every
  derivative on the grid by at most 0.004670 per cent (Om) and 0.246412 per cent (omega_b), so the
  derivatives are converged at the step used.

  AND ON THE SPECTRUM SIDE, tau IS THE AMPLITUDE. tau's whitened 555-bin response is colinear with
  the amplitude's to |cos| = 0.999997063, past the registered 0.95, which is why 32 (U+325C) was
  right to treat tau as the amplitude degeneracy rather than as an independent direction. n_s puts
  0.499020 of its whitened response above ell = 1000 against tau's 0.293631: a tilt pivots the
  spectrum, so its lever arm is longest at the ends, while tau is nearly scale-free over the mask.
  The four bands partition the mask exactly -- 132 + 168 + 168 + 87 = 555, nothing dropped and
  nothing double counted -- so a share computed from them is a share of the whole.

    python3 <this file>
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7949_cc66_cambs_damping_definition_and_the_pointwise_damping_banked')

_ran = [0]
_bad = []


def arm(name, ok, got=None):
    _ran[0] += 1
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        _bad.append(name)


def scope(line):
    print('  SCOPE: %s' % line)


J = json.load(io.open(os.path.join(R, 'damping_and_responses.json'), encoding='utf-8'))
D = J['derived']
I = J['identities']
SY = J['symbols']
ST = J['step']
BAND = J['responses_by_band']
WH = J['responses_whole']
SH = J['share_above_1000']
FAC = J['damping_factor']
DOM = J['d_damping_dOm']
DWB = J['d_damping_dwb']

print(__doc__)
print('=' * 100)

# -- A. the definition, and the arm that cannot be evaluated ------------------------------------
print('\nA  36: WHAT CAMB\'S DAMPING SCALE IS, ESTABLISHED FROM THE BINARY BECAUSE NO SOURCE SHIPS')
scope('the installed CAMB 2.0.4 is read as a shipped library; nothing here recompiles it or '
      'reimplements its thermal history')
arm('Ⓐ⓵ CANNOT BE EVALUATED AS REGISTERED -- the registration said CAMB\'s Fortran would be read '
    'for the definition, and the install ships ZERO .f90 files, so there is no source to read',
    SY['f90_count'] == 0,
    '%d .f90 file(s) found in the installed package' % SY['f90_count'])
arm('so it is established from the shipped symbol table instead: __results_MOD_ddamping_da is a '
    'd(quantity)/da INTEGRAND sitting beside dsound_da_exact and dsound_da_approx, which is the '
    'form the sound horizon uses -- so k_d is a QUADRATURE OF A LOCAL INTEGRAND, not an envelope fit',
    SY['damping'] == ['__results_MOD_ddamping_da']
    and '__results_MOD_dsound_da_exact' in SY['sound']
    and '__results_MOD_dsound_da_approx' in SY['sound'],
    'damping %s; sound %s' % (SY['damping'], SY['sound']))
_kd = D['kd']
arm('and the derived wavenumber at the reference\'s profile minimum is k_d = 0.140544629 1/Mpc',
    abs(_kd - 0.140544629) < 5e-10,
    'k_d %.9f 1/Mpc' % _kd)

_rel_d = abs(I['thetad_pred'] - D['thetad']) / D['thetad']
_rel_s = abs(I['thetastar_pred'] - D['thetastar']) / D['thetastar']
arm('THE TWO IDENTITIES CLOSE TO ROUND-OFF AND NOT EXACTLY: thetad = 100*pi/(k_d*DAstar) closes to '
    '1.727740e-16, ONE ULP, while thetastar = 100*rstar/DAstar closes to a relative zero -- the '
    'first form of this arm asserted == 0.0 for both and failed, so the word "exactly" is withdrawn',
    _rel_d > 0.0 and _rel_d < 1e-15 and abs(_rel_d - 1.727740e-16) < 5e-22 and _rel_s == 0.0,
    'thetad rel %.6e (nonzero), thetastar rel %.6e' % (_rel_d, _rel_s))
arm('and the unit trap the pair exposes is a factor of 1000, NOT the 100 I registered, because '
    'DAstar is returned in Gpc while rstar is Mpc and k_d is 1/Mpc',
    abs(D['DAstar_Gpc'] - 13.914376) < 5e-7 and abs(D['rstar_Mpc'] - 144.899559) < 5e-7,
    'DAstar %.6f Gpc vs rstar %.6f Mpc' % (D['DAstar_Gpc'], D['rstar_Mpc']))
scope('=> therefore 60\'s PEAK-READ comparison is the like-for-like one, and its 10.55 per cent '
      'suppression-matched residual is a CROSS-DEFINITION number, not a discrepancy inside one '
      'object; whether the two definitions should be reconciled is 69\'s ruling, not this row\'s')

# -- B. the pointwise damping --------------------------------------------------------------------
print('\nB  THE DAMPING FACTOR ON THE GRID, AND THE SECOND UNEVALUABLE ARM')
scope('24 k log-spaced 0.02-0.40 1/Mpc; the factor is exp(-(k/k_d)^2), CAMB\'s own functional form '
      'evaluated pointwise -- CAMB exposes ONE k_d, so a k-DEPENDENT damping scale is a different '
      'object in kind and 60 must say whether its kD2inv_of is k-dependent before the rows are joined')
arm('the factor FALLS MONOTONE across the grid, 0.979953359 at k = 0.02 to 3.035026e-04 at k = 0.40',
    all(FAC[i] > FAC[i + 1] for i in range(len(FAC) - 1))
    and abs(FAC[0] - 0.979953359) < 5e-10
    and abs(FAC[-1] - 3.035026e-04) < 5e-11,
    '%d point(s), %.9f -> %.6e' % (len(FAC), FAC[0], FAC[-1]))
_dwb_lo, _dwb_hi = min(DWB), max(DWB)
arm('d(factor)/d(omega_b) is POSITIVE AT EVERY GRID POINT -- more baryons shorten the diffusion '
    'length, so the suppression weakens rather than deepens',
    all(x > 0.0 for x in DWB)
    and abs(_dwb_lo - 5.727545e-02) < 5e-9 and abs(_dwb_hi - 8.570670e+00) < 5e-7,
    'range %.6e to %.6e over %d point(s)' % (_dwb_lo, _dwb_hi, len(DWB)))
_dom_lo, _dom_hi = min(DOM), max(DOM)
arm('and d(factor)/d(Om) is positive everywhere too, 4.610006e-03 to 6.898051e-01, so the two '
    'parameters push the factor the SAME way and the comparison below is of magnitudes, not signs',
    all(x > 0.0 for x in DOM)
    and abs(_dom_lo - 4.610006e-03) < 5e-10 and abs(_dom_hi - 6.898051e-01) < 5e-8,
    'range %.6e to %.6e' % (_dom_lo, _dom_hi))

_s_om = _dom_hi * ST['Om']
_s_wb = _dwb_hi * ST['omega_b']
_ratio = _s_om / _s_wb
scope('Ⓑ⓷ CANNOT BE EVALUATED AS REGISTERED -- the registration asked for each sensitivity scaled '
      'by THE PARAMETER\'S OWN FISHER ERROR, and no banked record carries a Fisher error for '
      'omega_b (r7943 banks correlations and eigenvalues; r7947 banks 2x2 blocks for the Sigma-H0 '
      'and Sigma-Om pairs only), while this computation builds no Fisher. Scaled PER UNIT STEP '
      'instead -- Om step %g, omega_b step %g -- which is a DIFFERENT normalisation, so the arm '
      'below is a substitute and is labelled one' % (ST['Om'], ST['omega_b']))
arm('AND UNDER THE SCALING THAT IS AVAILABLE THE REGISTERED ORDERING IS CONTRADICTED: per unit '
    'step Om moves the factor 1.379610e-03 against omega_b\'s 8.570670e-04, a ratio of 1.6097 the '
    'wrong way round -- I registered omega_b as the larger. REFUTED under per-step scaling, '
    'UNTESTED under the Fisher scaling registered, and 60 should not read it as settled',
    _s_om > _s_wb
    and abs(_s_om - 1.379610e-03) < 5e-10
    and abs(_s_wb - 8.570670e-04) < 5e-11
    and abs(_ratio - 1.6097) < 5e-5,
    'per step: Om %.6e, omega_b %.6e, ratio %.4f' % (_s_om, _s_wb, _ratio))
arm('the derivatives are CONVERGED at the step used -- halving both steps moves every derivative '
    'on the grid by at most 0.004670 per cent (Om) and 0.246412 per cent (omega_b), inside the '
    'registered 2 per cent',
    abs(J['step_check_pct']['Om'] - 0.004670) < 5e-7
    and abs(J['step_check_pct']['omega_b'] - 0.246412) < 5e-7
    and max(J['step_check_pct'].values()) < 2.0,
    'worst shift: Om %.6f%%, omega_b %.6f%%'
    % (J['step_check_pct']['Om'], J['step_check_pct']['omega_b']))

# -- C. the whitened CMB responses ---------------------------------------------------------------
print('\nC  THE WHITENED 555-BIN RESPONSES, AND WHY tau IS THE AMPLITUDE')
scope('the whitening is r7945\'s block-diagonal W restricted to the 555 CMB bins -- the same object '
      'whose stacked residual reproduces score555 to 1.137e-13, not a re-derivation')
arm('tau\'s whitened response is COLINEAR WITH THE AMPLITUDE\'S to |cos| = 0.999997063, past the '
    'registered 0.95 -- which is why 32 (U+325C) treated tau as the amplitude degeneracy rather '
    'than as an independent direction',
    abs(J['cos_tau_amplitude'] - 0.999997063) < 5e-10
    and J['cos_tau_amplitude'] > 0.95,
    '|cos(tau, A)| %.9f at amplitude %.6f' % (J['cos_tau_amplitude'], J['amplitude']))
arm('n_s puts a LARGER share of its whitened response above ell = 1000 than tau does, 0.499020 '
    'against 0.293631, with omega_b between them at 0.345272 -- a tilt pivots the spectrum so its '
    'lever arm is longest at the ends, while tau is nearly scale-free over the mask',
    SH['n_s'] > SH['tau']
    and abs(SH['n_s'] - 0.499020) < 5e-7
    and abs(SH['tau'] - 0.293631) < 5e-7
    and abs(SH['omega_b'] - 0.345272) < 5e-7,
    'n_s %.6f, omega_b %.6f, tau %.6f' % (SH['n_s'], SH['omega_b'], SH['tau']))
_bins = sum(BAND[b]['bins'] for b in BAND)
arm('the four bands PARTITION the mask -- 132 + 168 + 168 + 87 = 555 bins, nothing dropped and '
    'nothing double counted -- so a share computed from them is a share of the whole',
    _bins == 555
    and sorted(BAND[b]['bins'] for b in BAND) == [87, 132, 168, 168],
    '%d binned over %d band(s), whole-mask norms omega_b %.6f / n_s %.6f / tau %.6f'
    % (_bins, len(BAND), WH['omega_b'], WH['n_s'], WH['tau']))

# -- D. the boundary -----------------------------------------------------------------------------
print('\nD  THE BOUNDARY OF THE CLAIM')
scope('no Fisher matrix, error bar or marginal row is built here, so nothing in this revision '
      'constrains the sum; r7947 remains the compensator row of record')
scope('the damping factor is evaluated pointwise in k from CAMB\'s ONE derived k_d -- it is not a '
      'fit to the observed peak envelope, and 60\'s peak-read number is therefore a different object')
scope('no limit, profile or crossing is re-read -- the crossing of record stays 33.98 meV by 69\'s '
      'r7939 ruling, and r7949 touches no crossing')
scope('the registered Ⓐ⓵ and Ⓑ⓷ are reported UNEVALUABLE rather than replaced by nearby arms that '
      'would have passed; the substitutes are labelled as substitutes in both cases')

print('\n' + '=' * 100)
print('  ran %d arm-check(s): %d failed' % (_ran[0], len(_bad)))
for b in _bad:
    print('  FAILED: %s' % b)
assert len(_bad) == 0, 'receipt arms failed: %s' % '; '.join(_bad)
sys.exit(1 if _bad else 0)
