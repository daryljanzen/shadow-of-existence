# -*- coding: utf-8 -*-
"""P15 -- NONE OF THE NAMED FIGURES IMPORTS model3, ESTABLISHED BY WALKING THE IMPORT GRAPH; AND THE
VISIBILITY-WEIGHTED SUPPRESSION IS CUT-DEPENDENT BECAUSE THE DAMPING INTEGRAL DIVERGES.

COMPUTES: a transitive walk of the import graph from the entry scripts of two named figure sets --
the Gauss-Newton row's chain and r7939's crossing -- resolving every module name to a file on disk
and reporting every import of model3 or limits_nuhier by file and line; the same search over every
.py under this seat's own computation directories and receipts; the function list of the one of 60's
modules the chain does use; CAMB's running diffusion-damping integral 1/k_D^2(eta) over its own
opacity and baryon-photon ratio, with its endpoint against CAMB's derived k_d; and the
visibility-weighted suppression on r7949's 24-point k grid under four cuts, against the
single-Gaussian form.
IT DOES NOT COMPUTE a limit, a profile or a mass crossing, builds no Fisher, and makes no claim
about model3's correctness or about node 60's repair of it.

Order r7953 (69) item 38. PREDICTION.md committed ALONE at 1e6b22d83 and pushed before a line of
the audit or the computation existed. Record is provenance_and_visibility.json.

WHAT THE AUDIT ANSWERS, AND THE THREE REGISTERED CLAIMS ABOUT IT THAT WERE WRONG:

  THE ANSWER IS NO, AND IT IS ESTABLISHED BY A WALK RATHER THAN BY RECOLLECTION. The Gauss-Newton
  row's chain reaches 5 module files and imports model3 and limits_nuhier ZERO times; r7939's 3
  entry scripts do the same. So neither the Gauss-Newton row at 33/34 nor this seat's crossing is
  touched by 60's units defect, and those figures stand without waiting on the repair.

  ⛔ BUT FIVE FILES OF MINE DO IMPORT THEM, which I registered that none did. They are named by
  file and line in the record -- r7871's sum_response, r7873's source_terms, r7875's
  amplitude_check and two P15 receipts. They belong to OTHER revisions than the figures the order
  names, so the answer above is unaffected, but the blanket claim I registered was false.

  ⛔ AND THE REASON I REGISTERED FOR THE ANSWER WAS WRONG. I said the chain is built from
  ref555_deg's OWN stack. It is not: it reaches score_ttteee and lensing_like in 60's directories
  and distances in 70's.
  => SITTING IN A DIRECTORY IS NOT BEING IMPORTED FROM IT. score_ttteee lives in r7842_60, which is
  model3.py's own directory, so a census keyed on "does the chain touch 60's directories" would
  have answered YES and called these figures tainted. Only the import question is the one 60's
  defect turns on, and the two questions have opposite answers here.

  AND THE DEFECT CLASS CANNOT BE PRESENT IN WHAT THE CHAIN DOES USE, which is stronger than "no
  import": 60's defect is that one method expands a PARAMETER OFFSET as a physical offset while its
  siblings read the same vector in grid steps. score_ttteee defines exactly _bin_one, bin_three,
  fisher_for and chi2_of -- readers that take SPECTRA as arguments and no parameter vector at all,
  so there is no offset for two conventions to disagree about.

  ⛔ AND THIS SEAT DOES HAVE A CROSSING FIGURE OF ITS OWN, which I registered that it did not.
  r7939's own directory holds it. That is a fact about my own records I had wrong; the substance is
  unchanged, because that chain imports neither module either.

WHAT THE VISIBILITY-WEIGHTED SUPPRESSION TURNS OUT TO BE:

  THE RUNNING INTEGRAL IS CAMB'S OBJECT, AND THAT IS WHAT LICENSES THE REST. 1/k_D^2 built as a
  running integral of the standard diffusion integrand over CAMB's own opacity and baryon-photon
  ratio gives k_D at last scattering of 0.140585781 against CAMB's derived 0.140544533, 0.029349
  per cent off -- inside the 1 per cent registered, so this is a reading of CAMB's number and not a
  reimplementation beside it.
  ⛔ An earlier form of the script claimed to SELECT between two damping forms by that agreement.
  The two expressions were ALGEBRAICALLY IDENTICAL -- their difference simplifies to exactly zero --
  so the selection was vacuous and the claim that one "beat" the other was false. One form, and the
  endpoint agreement is its whole licence.

  ⇒ AND THE OBJECT AS SPECIFIED IS ILL-DEFINED. 1/k_D^2 DIVERGES after recombination, because the
  diffusion integrand goes as 1/tau-dot and tau-dot goes to zero: it reaches 5153074.403 times its
  value at last scattering by z = 50. So exp(-k^2/k_D^2) is driven to zero on a tail of NONZERO
  visibility measure for ANY k, however small, and the average has no k -> 0 limit of 1 -- its limit
  is 1 minus the visibility fraction in the divergent tail.
  ⛔ I registered that a low-k disagreement "would have meant the normalisation integral was wrong,
  which is a bug and not a finding". The normalisation is correct and that diagnosis was wrong. My
  first guess at the cause, a reionisation bump, was wrong too: the sampled range stops at z = 50
  and contains none.

  SO THE AVERAGE IS CUT-DEPENDENT AND IS BANKED WITH ITS CUT NAMED. S at k = 0.02 runs 0.973830974
  on the visibility FWHM, 0.946027732 above z = 800, 0.923235586 above z = 600, 0.914821906 above
  z = 400 and 0.909513266 uncut -- a spread of 6.60 per cent. All four are banked so that 60 cannot
  compare its own number against mine under a different implicit cut; the FWHM is primary because it
  is read off the visibility's own shape rather than a round number in z.

  ⛔ AND THE RATIO IS U-SHAPED, NOT MONOTONE: I registered the weighted form as less suppressed at
  every point with the ratio rising throughout. It is below 1 on 19 of the 24 points. It falls from
  0.993752371 at k = 0.02 to a minimum of 0.865861317 at k = 0.141100262, then rises through 1 at
  k = 0.220298537 to 4.829304826 at k = 0.40.
  => TWO COMPETING EFFECTS WHERE I HAD REGISTERED ONE: at small exponent the average is governed by
  the mean of 1/k_D^2, which EXCEEDS its value at last scattering because the running integral grows
  steeply across the FWHM, so the weighted form is MORE suppressed there; only at large exponent
  does convexity take over. ⛭ And the turnover sits at the damping scale itself -- k at the minimum
  over r7949's k_d is 1.003953425 -- which is where k^2/k_D^2 passes 1 and the linear regime gives
  way to the convex one.

  THE F MATRIX WAS ALREADY BANKED, AND THE LOCATION CLAIM IS VERIFIED BY LOADING IT. r7951's record
  carries it under `fisher`, and re-solving F v = grad theta_* from the banked numbers alone
  reproduces the ruled direction to zero, with the overlaps 0.961233 / 0.907527 present and the
  matrix's parameter order explicit.

    python3 <this file>
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7953_cc66_the_model3_provenance_audit_and_the_visibility_weighted_suppression')

_ran = [0]
_bad = []


def arm(name, ok, got=None):
    _ran[0] += 1
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        _bad.append(name)


def scope(line):
    print('  SCOPE: %s' % line)


J = json.load(io.open(os.path.join(R, 'provenance_and_visibility.json'), encoding='utf-8'))
AU, DM, DV = J['audit'], J['damping'], J['divergence']
RM, FB = J['ratio_minimum'], J['fisher_bank']
CUT = J['suppression_weighted_by_cut']
RATIO = J['ratio']

print(__doc__)
print('=' * 100)

# -- A. the audit ---------------------------------------------------------------------------------
print('\nA  38 (1): THE IMPORT-GRAPH WALK, NOT A RECOLLECTION')
scope('every module name is resolved to a file on disk and followed, so the answer is auditable; '
      'the record lists the modules reached, not just the verdict')
arm('the Gauss-Newton row\'s chain reaches 5 module files and imports model3 or limits_nuhier ZERO '
    'times, so the row at 33/34 -- and 35/36/37, the same chain -- is untouched by 60\'s defect',
    len(AU['gauss_newton']['hits']) == 0 and len(AU['gauss_newton']['modules']) == 5,
    '%d module(s) reached, %d target import(s)'
    % (len(AU['gauss_newton']['modules']), len(AU['gauss_newton']['hits'])))
arm('and r7939\'s 3 entry scripts likewise import them ZERO times, so this seat\'s own crossing is '
    'untouched as well',
    sum(len(c['hits']) for c in AU['crossing']) == 0 and len(AU['crossing']) == 3,
    '%d entry script(s), %d target import(s)'
    % (len(AU['crossing']), sum(len(c['hits']) for c in AU['crossing'])))
arm('⛔ BUT FIVE FILES OF MINE DO IMPORT THEM, where I registered that none did -- named by file '
    'and line, in revisions other than the ones the order asks about',
    len(AU['my_importers']) == 5
    and all(h['module'] in ('model3', 'limits_nuhier') for h in AU['my_importers']),
    '; '.join('%s:%d' % (h['file'].split('/')[-1][:34], h['line']) for h in AU['my_importers']))
arm('⛔ AND THE CHAIN DOES REACH OTHER SEATS\' MODULES, so my registered reason -- "ref555_deg\'s '
    'OWN stack" -- was false: score_ttteee and lensing_like are 60\'s and distances is 70\'s. '
    'SITTING IN model3\'s DIRECTORY IS NOT BEING IMPORTED FROM IT, and a census keyed on the '
    'directory would have given the opposite answer',
    len(AU['gauss_newton']['touches_60_or_70']) == 3
    and any('r7842_60_' in m for m in AU['gauss_newton']['touches_60_or_70']),
    'reaches %s' % ', '.join(m.split('/')[-1] for m in AU['gauss_newton']['touches_60_or_70']))
arm('and the defect CLASS cannot be present in what the chain does use: score_ttteee defines '
    'exactly _bin_one, bin_three, fisher_for and chi2_of, readers that take SPECTRA and no '
    'parameter vector, so there is no offset for a physical-versus-grid-step convention to differ on',
    AU['score_ttteee_defs'] == ['_bin_one', 'bin_three', 'fisher_for', 'chi2_of'],
    'defines %s' % ', '.join(AU['score_ttteee_defs']))

# -- B. the damping history is CAMB's object ------------------------------------------------------
print('\nB  38 (2): THE RUNNING INTEGRAL IS CAMB\'S OWN NUMBER')
_rel = 100.0 * DM['endpoint_rel_error']
arm('the running integral\'s endpoint gives k_D at last scattering of 0.140585781 against CAMB\'s '
    'derived 0.140544533 -- 0.029349 per cent off, inside the 1 per cent registered, so this is a '
    'READING of CAMB\'s object rather than a reimplementation beside it',
    abs(DM['kd_running'] - 0.140585781) < 5e-10
    and abs(DM['kd_camb'] - 0.140544533) < 5e-10
    and abs(_rel - 0.029349) < 5e-7 and _rel < 1.0,
    'k_D(eta_*) %.9f vs CAMB %.9f, %.6f per cent off' % (DM['kd_running'], DM['kd_camb'], _rel))
arm('⇒ AND 1/k_D^2 DIVERGES AFTER RECOMBINATION, which is what makes the specified average '
    'ill-defined: 50.596118566 at last scattering, growing 5153074.403-fold by z = 50, because the '
    'diffusion integrand goes as 1/tau-dot and tau-dot goes to zero',
    abs(DV['inv_at_eta_star'] - 50.596118566) < 5e-10
    and abs(DV['growth'] - 5153074.403) < 5e-4 and DV['growth'] > 1e6,
    '1/k_D^2 %.9f at eta_*, x%.3f by z = 50' % (DV['inv_at_eta_star'], DV['growth']))

# -- C. the cut dependence -----------------------------------------------------------------------
print('\nC  SO THE AVERAGE IS CUT-DEPENDENT, AND ALL FOUR CUTS ARE BANKED')
_S = CUT['visibility FWHM'][0]
_spread = 100.0 * max(abs(v[0] / _S - 1.0) for k, v in CUT.items() if k != 'visibility FWHM')
arm('S at k = 0.02 runs 0.973830974 on the visibility FWHM, 0.946027732 above z = 800, '
    '0.923235586 above z = 600, 0.914821906 above z = 400 and 0.909513266 uncut -- a spread of '
    '6.60 per cent, so no single number can be handed to another seat without its cut',
    abs(CUT['visibility FWHM'][0] - 0.973830974) < 5e-10
    and abs(CUT['z >= 800'][0] - 0.946027732) < 5e-10
    and abs(CUT['z >= 600'][0] - 0.923235586) < 5e-10
    and abs(CUT['z >= 400'][0] - 0.914821906) < 5e-10
    and abs(CUT['no cut (as specified)'][0] - 0.909513266) < 5e-10
    and abs(_spread - 6.60) < 5e-3,
    'spread %.2f per cent across %d cuts; FWHM spans z = %.1f to %.1f'
    % (_spread, len(CUT), DV['fwhm_z'][0], DV['fwhm_z'][1]))
arm('and the uncut form does NOT tend to 1 at the low-k end -- 0.909513266 against the single '
    'Gaussian\'s 0.979953359 -- which is the ill-definedness showing itself rather than a '
    'normalisation bug, since the FWHM-restricted form does tend to 1 (0.973830974 / 0.979953359)',
    #: ⛔ divide by the RECORD's single-Gaussian value, not by a rounded literal of it: the first
    #: form of this arm used 0.979953359 and the rounding alone exceeded the pin's own tolerance.
    abs(CUT['no cut (as specified)'][0] / J['suppression_single'][0] - 0.928118933) < 5e-10
    and abs(CUT['visibility FWHM'][0] / J['suppression_single'][0] - 0.993752371) < 5e-10,
    'uncut ratio %.9f vs FWHM ratio %.9f at k = 0.02'
    % (CUT['no cut (as specified)'][0] / J['suppression_single'][0],
       CUT['visibility FWHM'][0] / J['suppression_single'][0]))

# -- D. the U shape ------------------------------------------------------------------------------
print('\nD  AND THE RATIO IS U-SHAPED, WITH ITS TURNOVER AT THE DAMPING SCALE')
_below = sum(1 for r in RATIO if r < 1.0)
arm('⛔ the ratio is below 1 on 19 of the 24 points, where I registered it above 1 throughout: it '
    'falls from 0.993752371 to a minimum of 0.865861317 at k = 0.141100262, then rises through 1 '
    'at k = 0.220298537 to 4.829304826 -- two competing effects where I had registered one',
    _below == 19
    and abs(RATIO[0] - 0.993752371) < 5e-10
    and abs(RM['value'] - 0.865861317) < 5e-10
    and abs(RM['k'] - 0.141100262) < 5e-10
    and abs(J['k_crossover'] - 0.220298537) < 5e-10
    and abs(RATIO[-1] - 4.829304826) < 5e-10,
    '%d of 24 below 1; %.9f -> min %.9f at k = %.9f -> crosses at %.9f -> %.9f'
    % (_below, RATIO[0], RM['value'], RM['k'], J['k_crossover'], RATIO[-1]))
arm('⛭ and the turnover sits AT THE DAMPING SCALE: k at the minimum over r7949\'s banked k_d is '
    '1.003953425, which is where k^2/k_D^2 passes 1 and the linear regime gives way to the convex '
    'one -- so the U is a statement about the two regimes and not about the grid',
    abs(RM['k_over_kd'] - 1.003953425) < 5e-10 and abs(DM['kd_r7949'] - 0.140544629) < 5e-10,
    'k_min / k_d = %.9f (k_min %.9f, k_d %.9f)'
    % (RM['k_over_kd'], RM['k'], DM['kd_r7949']))

# -- E. the matrix location ----------------------------------------------------------------------
print('\nE  38 (3): WHERE THE F MATRIX IS, VERIFIED BY LOADING IT')
arm('r7951\'s record carries it under `fisher`, and re-solving F v = grad theta_* from the banked '
    'numbers alone reproduces the ruled direction to zero, with the overlaps 0.961233 / 0.907527 '
    'present and the parameter order explicit -- a location claim checked by use, not asserted',
    FB['resolved_direction_diff'] == 0.0
    and FB['reduced_order'] == ['Sigma', 'H0', 'Om']
    and FB['order'] == ['Sigma', 'H0', 'Om', 'omega_b', 'n_s', 'tau', 'A']
    and abs(FB['overlaps']['H0'] - 0.961233) < 5e-7
    and abs(FB['overlaps']['Om'] - 0.907527) < 5e-7,
    're-solved direction differs by %.1e; order %s' % (FB['resolved_direction_diff'], FB['order']))

# -- F. the boundary -----------------------------------------------------------------------------
print('\nF  THE BOUNDARY OF THE CLAIM')
scope('no limit, no profile and NO MASS CROSSING is computed or re-read -- the crossing of record '
      'stays 33.98 meV by 69\'s r7939 ruling; the audit reports provenance and nothing else')
scope('NO CLAIM ABOUT model3\'s CORRECTNESS or about 60\'s repair of it, both of which are 60\'s; '
      'this row reports only which of MY files import it')
scope('no Fisher is built here: the matrix claim is verified by loading what r7951 banked')
scope('ONE damping form is used and its licence is the endpoint agreement with CAMB\'s own k_d; an '
      'earlier form of the script claimed to select between two forms that were algebraically '
      'identical, and that claim is withdrawn rather than left in as a false show of rigour')
scope('the visibility-weighted average is reported WITH its cut and its 6.60 per cent cut '
      'sensitivity, because the object as specified has no k -> 0 limit of 1 and so cannot be '
      'compared between codes without one')

print('\n' + '=' * 100)
print('  ran %d arm-check(s): %d failed' % (_ran[0], len(_bad)))
for b in _bad:
    print('  FAILED: %s' % b)
assert len(_bad) == 0, 'receipt arms failed: %s' % '; '.join(_bad)
sys.exit(1 if _bad else 0)
