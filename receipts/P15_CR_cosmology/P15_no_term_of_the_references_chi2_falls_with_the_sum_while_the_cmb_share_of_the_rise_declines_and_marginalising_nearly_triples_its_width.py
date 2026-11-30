# -*- coding: utf-8 -*-
"""P15 -- NO TERM OF THE REFERENCE'S chi2 FALLS WITH THE SUM, THE CMB SHARE OF THE RISE DECLINES,
AND MARGINALISING NEARLY TRIPLES ITS SUM WIDTH.

COMPUTES: the reference likelihood's 7x7 Fisher block in (Sigma, H0, Omega_m, omega_b, n_s, tau, A)
at Sigma = 0.06 eV, and its profile chi2 split by term at Sigma = 0, 0.06, 0.15, 0.30, both on CMB
555 bins + lensing + BAO + the tau prior with three DEGENERATE species. It computes sigma(Sigma)
marginalised, conditional, and with each other parameter held in turn, and the share of the chi2
rise carried by each term. IT DOES NOT COMPUTE a limit, does not touch the instrument, and does not
re-fit the corpus's 193.545 meV or 30.56 meV. The numbers here are widths and shares, not bounds.

Order r7923 (69) item 25. PREDICTION.md committed at 498c7d3e2 BEFORE a line of the computation
existed; the records are chi2_split.json, fisher7.json and profile_local.json, banked at
e0c3fad67 and after.

WHAT HOLDS, WHAT IS REFUTED -- stated here rather than left to be inferred:

  item 25(2) REGISTRATION PROPER HOLDS. No term's chi2 falls at any sum; the worst fall anywhere is
  exactly 0.0000 against 0.5 of registered slack. Since the instrument's own minimum sits at
  0.06 eV, SOME term must fall on its side, so the split names the puller.

  item 25(1) REGISTRATION PROPER HOLDS. The ordering of the single-parameter holds is
  H0 > Omega_m > tau > n_s > omega_b, with a factor of 17.3 between the largest and smallest effect
  against a registered 3, and it is the SAME ordering at the coarsest and the finest ladder rung.
  sigma(Sigma) conditional is 0.016929 eV against a registered central of 0.017.

  FOUR REGISTERED CLAIMS ARE REFUTED, and each refutation is reported in its own arm:
    - sigma(Sigma) marginalised is 0.035772 eV at the finest rung, outside [0.012, 0.028];
    - the marginal/conditional ratio is 2.200863, outside [1.00, 1.70];
    - the CMB term does NOT carry the majority of the rise at every sum -- its share DECLINES
      55.9, 47.6, 41.7 per cent, so beyond about 0.1 eV the reference's sum sensitivity is
      carried mostly by lensing and BAO;
    - tau carries 5.65, 6.93, 7.16 per cent of the rise against a registered under 5.

TWO CONCLUSIONS OF THIS SEAT'S ARE WITHDRAWN IN THIS RECEIPT, and the arms that withdraw them are
written to FAIL if the withdrawal is wrong:

  (a) I predicted the eighth ladder rung would be WORSE than the quarter, on a noise-amplification
      account of the drift. The moves are 7.56, 14.16, 1.43 per cent -- the ladder settles. The
      prediction was wrong and section H says so.
  (b) I read a profile curvature built from the sums at 0, 0.06 and 0.15 as independent
      corroboration of the block's coarsest rung, on 0.3 per cent agreement. Those stencils are
      0.06 and 0.09 wide against Fisher steps of 0.01 and below, so one number is an AVERAGE
      curvature over a wide interval and the other a LOCAL one, and their agreement is not
      evidence. Section J replaces it with the like-for-like test.

    python3 <this file>
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7923_cc66_the_references_full_fisher_block_and_its_chi2_split')

_ran = [0]
_bad = []


def arm(name, ok, got=None):
    _ran[0] += 1
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        _bad.append(name)


def scope(line):
    print('  SCOPE: %s' % line)


SPLIT = json.load(io.open(os.path.join(R, 'chi2_split.json'), encoding='utf-8'))
FISH = json.load(io.open(os.path.join(R, 'fisher7.json'), encoding='utf-8'))
ROWS, DEL, SHARE = SPLIT['rows'], SPLIT['deltas'], SPLIT['share']
LAD = FISH['ladder']

print(__doc__)
print('=' * 100)

# ── A. the likelihood is the reference's own, and the two halves are ONE object ──────────────────
print('\nA  THE LIKELIHOOD, AND THAT BOTH HALVES ARE THE SAME ONE')
arm('the CMB term is scored on the instrument\'s 555 bins, 185 from each block, at every sum',
    all(ROWS[k]['nb'] == 555 for k in ROWS)
    and all(ROWS[k]['per_block'] == {'0': 185, '1': 185, '2': 185} for k in ROWS),
    'nb %s, per_block %s' % (sorted(set(ROWS[k]['nb'] for k in ROWS)), ROWS['0.06']['per_block']))
arm('the four terms sum to the total at every sum, to < 1e-9',
    max(abs(ROWS[k]['chi2_cmb'] + ROWS[k]['chi2_lens'] + ROWS[k]['chi2_tau']
            + ROWS[k]['chi2_bao'] - ROWS[k]['total']) for k in ROWS) < 1e-09,
    'worst %.3e' % max(abs(ROWS[k]['chi2_cmb'] + ROWS[k]['chi2_lens'] + ROWS[k]['chi2_tau']
                           + ROWS[k]['chi2_bao'] - ROWS[k]['total']) for k in ROWS))
arm('the Sigma = 0 rung reproduces r7903\'s banked 555 minimum EXACTLY, so this is that record\'s '
    'likelihood and not a near copy: total 563.641676',
    abs(ROWS['0.00']['total'] - 563.641676) < 5e-07, '%.6f' % ROWS['0.00']['total'])
arm('the block is evaluated at item 25(2)\'s OWN Sigma = 0.06 conditional minimum: H0 = 68.39861154',
    abs(FISH['point']['H0'] - 68.39861154) < 5e-09, '%.8f' % FISH['point']['H0'])
arm('and at that minimum\'s tau = 0.05810758', abs(FISH['point']['tau'] - 0.05810758) < 5e-09,
    '%.8f' % FISH['point']['tau'])
arm('and at its profiled amplitude A = 1.00121149',
    abs(FISH['point']['A'] - 1.00121149) < 5e-09, '%.8f' % FISH['point']['A'])

# ── B. ruling (1) and its scope ──────────────────────────────────────────────────────────────────
print('\nB  RULING (1): THREE DEGENERATE SPECIES -- AND THE ONE RUNG WHERE IT CANNOT BIND')
arm('at every NONZERO sum CAMB builds three massive species in ONE degenerate eigenstate, none '
    'massless', all(ROWS[k]['num_nu_massive'] == 3 and ROWS[k]['nu_mass_eigenstates'] == 1
                    and ROWS[k]['num_nu_massless'] == 0.0
                    for k in ROWS if float(k) > 0),
    '; '.join('%s:%d/%d' % (k, ROWS[k]['num_nu_massive'], ROWS[k]['nu_mass_eigenstates'])
              for k in sorted(ROWS) if float(k) > 0))
arm('AT Sigma = 0 THE RULING DOES NOT BIND, because no massive species exists to be made '
    'degenerate: 0 massive, 0 eigenstates, 3.044 massless, omega_nu exactly 0',
    ROWS['0.00']['num_nu_massive'] == 0 and ROWS['0.00']['nu_mass_eigenstates'] == 0
    and ROWS['0.00']['omnuh2'] == 0.0 and abs(ROWS['0.00']['num_nu_massless'] - 3.044) < 5e-04,
    'massive %d, eigenstates %d, massless %.4f, omega_nu %.1e'
    % (ROWS['0.00']['num_nu_massive'], ROWS['0.00']['nu_mass_eigenstates'],
       ROWS['0.00']['num_nu_massless'], ROWS['0.00']['omnuh2']))
scope('the zero rung is therefore CONVENTION-FREE -- the degenerate and `normal` builds are the '
      'same object there -- which is why it survived item 24\'s defect and why both sides share it.')
arm('the omega_m-preserving convention is implemented: omega_c + omega_b + omega_nu equals each '
    'row\'s own omega_m to < 1e-12',
    max(abs(ROWS[k]['omch2'] + ROWS[k]['ombh2'] + ROWS[k]['omnuh2'] - ROWS[k]['om_m_total'])
        for k in ROWS) < 1e-12,
    'worst %.3e' % max(abs(ROWS[k]['omch2'] + ROWS[k]['ombh2'] + ROWS[k]['omnuh2']
                           - ROWS[k]['om_m_total']) for k in ROWS))
scope('that is the IDENTITY, not a claim that omega_m is constant: Omega_m and H0 are re-profiled '
      'at every sum, so omega_m drifts by +4.07e-04 across the four, and the drift is reported.')

# ── C. item 25(2): the split, and the registration proper ───────────────────────────────────────
print('\nC  ITEM 25(2): THE SPLIT, AND THAT NO TERM FALLS')
arm('the total is monotone: 563.6417, 568.0603, 581.1263, 616.4733',
    abs(ROWS['0.00']['total'] - 563.6417) < 5e-05 and abs(ROWS['0.06']['total'] - 568.0603) < 5e-05
    and abs(ROWS['0.15']['total'] - 581.1263) < 5e-05
    and abs(ROWS['0.30']['total'] - 616.4733) < 5e-05,
    '%.4f -> %.4f -> %.4f -> %.4f' % (ROWS['0.00']['total'], ROWS['0.06']['total'],
                                      ROWS['0.15']['total'], ROWS['0.30']['total']))
arm('the top rung\'s own recorded sum is 0.30 eV, so the label and the build agree',
    abs(ROWS['0.30']['sum'] - 0.30) < 5e-07, '%.6f' % ROWS['0.30']['sum'])
arm('THE REGISTRATION PROPER: no term falls anywhere -- the worst fall over all three nonzero sums '
    'and all four terms is exactly 0.0000, against 0.5 of registered slack',
    SPLIT['worst_fall'] == 0.0, 'worst fall %.4f' % SPLIT['worst_fall'])
arm('Delta total at 0.06 is 4.418617, inside the registered [0.5, 6]',
    abs(DEL['0.06']['total'] - 4.418617) < 5e-07, '%.6f' % DEL['0.06']['total'])
arm('Delta total at 0.15 is 17.484651', abs(DEL['0.15']['total'] - 17.484651) < 5e-07,
    '%.6f' % DEL['0.15']['total'])
arm('Delta total at 0.30 is 52.831594', abs(DEL['0.30']['total'] - 52.831594) < 5e-07,
    '%.6f' % DEL['0.30']['total'])

print('\nD  THE REFUTED HALF OF 25(2): THE CMB SHARE DECLINES, AND tau OVERSHOOTS')
arm('REFUTED -- the CMB share of the rise at 0.06 is 0.558549, a majority',
    abs(SHARE['0.06']['chi2_cmb'] - 0.558549) < 5e-07, '%.6f' % SHARE['0.06']['chi2_cmb'])
arm('but at 0.15 it is 0.475526, BELOW half', abs(SHARE['0.15']['chi2_cmb'] - 0.475526) < 5e-07,
    '%.6f' % SHARE['0.15']['chi2_cmb'])
arm('and at 0.30 it is 0.417454, so the registered "majority at every sum" fails at two of three '
    'sums', abs(SHARE['0.30']['chi2_cmb'] - 0.417454) < 5e-07, '%.6f' % SHARE['0.30']['chi2_cmb'])
arm('the decline is MONOTONE, which is what makes it a structure rather than one bad sum',
    SHARE['0.06']['chi2_cmb'] > SHARE['0.15']['chi2_cmb'] > SHARE['0.30']['chi2_cmb'],
    '%.4f > %.4f > %.4f' % (SHARE['0.06']['chi2_cmb'], SHARE['0.15']['chi2_cmb'],
                            SHARE['0.30']['chi2_cmb']))
arm('and lensing plus BAO overtake the CMB by 0.30: their joint share is 0.510927',
    abs(SHARE['0.30']['chi2_lens'] + SHARE['0.30']['chi2_bao'] - 0.510927) < 5e-07,
    '%.6f against the CMB\'s %.6f' % (SHARE['0.30']['chi2_lens'] + SHARE['0.30']['chi2_bao'],
                                      SHARE['0.30']['chi2_cmb']))
arm('REFUTED -- tau\'s share at 0.06 is 0.056464, above the registered 0.05',
    abs(SHARE['0.06']['chi2_tau'] - 0.056464) < 5e-07, '%.6f' % SHARE['0.06']['chi2_tau'])
arm('and it RISES: 0.069286 at 0.15', abs(SHARE['0.15']['chi2_tau'] - 0.069286) < 5e-07,
    '%.6f' % SHARE['0.15']['chi2_tau'])
arm('and 0.071619 at 0.30', abs(SHARE['0.30']['chi2_tau'] - 0.071619) < 5e-07,
    '%.6f' % SHARE['0.30']['chi2_tau'])

print('\nE  WHY tau OVERSHOT: THE A-tau TRADE THE REGISTRATION NAMED AS 25(1)\'s RISK')
arm('from 0 to 0.06 the fit RAISES tau by +1.952e-03',
    abs((ROWS['0.06']['tau'] - ROWS['0.00']['tau']) - 1.952e-03) < 5e-07,
    '%+.6e' % (ROWS['0.06']['tau'] - ROWS['0.00']['tau']))
arm('and RAISES the amplitude by +2.677e-03',
    abs((ROWS['0.06']['amplitude'] - ROWS['0.00']['amplitude']) - 2.677e-03) < 5e-07,
    '%+.6e' % (ROWS['0.06']['amplitude'] - ROWS['0.00']['amplitude']))
_ae0 = ROWS['0.00']['amplitude'] * pow(2.718281828459045, -2.0 * ROWS['0.00']['tau'])
_ae6 = ROWS['0.06']['amplitude'] * pow(2.718281828459045, -2.0 * ROWS['0.06']['tau'])
arm('while the combination A exp(-2 tau) FALLS by -1.094e-03, so tau is damping an amplitude it '
    'raised -- the trade the registration named, with the tau prior paying for it',
    abs((_ae6 - _ae0) + 1.094e-03) < 5e-07, '%+.6e' % (_ae6 - _ae0))

# ── F. item 25(1): the block, and the registration proper ───────────────────────────────────────
print('\nF  ITEM 25(1): THE BLOCK, AND THE ORDERING THAT WAS THE REGISTRATION PROPER')
arm('the block is positive definite at the coarsest rung, smallest eigenvalue 7.707735',
    LAD['step']['posdef'] and abs(min(LAD['step']['eigenvalues']) - 7.707735) < 5e-06,
    '%.6f' % min(LAD['step']['eigenvalues']))
arm('and at the finest, smallest eigenvalue 9.859535',
    LAD['eighth']['posdef'] and abs(min(LAD['eighth']['eigenvalues']) - 9.859535) < 5e-06,
    '%.6f' % min(LAD['eighth']['eigenvalues']))
arm('the block is exactly symmetric before symmetrising, both rungs: relative asymmetry 0',
    LAD['step']['asym_rel'] == 0.0 and LAD['eighth']['asym_rel'] == 0.0,
    '%.1e and %.1e' % (LAD['step']['asym_rel'], LAD['eighth']['asym_rel']))
arm('sigma(Sigma) CONDITIONAL is 0.016929 eV, against a registered central of 0.017',
    abs(LAD['step']['sigma_Sigma_cond'] - 0.016929) < 5e-07,
    '%.6f' % LAD['step']['sigma_Sigma_cond'])
arm('THE REGISTRATION PROPER: holding H0 tightens sigma(Sigma) most, by a factor 1.260731',
    abs(LAD['step']['holds']['H0']['tighten'] - 1.260731) < 5e-07,
    '%.6f' % LAD['step']['holds']['H0']['tighten'])
arm('Omega_m second, 1.160106', abs(LAD['step']['holds']['Om']['tighten'] - 1.160106) < 5e-07,
    '%.6f' % LAD['step']['holds']['Om']['tighten'])
arm('tau third, 1.044526', abs(LAD['step']['holds']['tau']['tighten'] - 1.044526) < 5e-07,
    '%.6f' % LAD['step']['holds']['tau']['tighten'])
arm('and omega_b LEAST, 1.015100',
    abs(LAD['step']['holds']['omega_b']['tighten'] - 1.015100) < 5e-07,
    '%.6f' % LAD['step']['holds']['omega_b']['tighten'])
arm('so the registered ordering holds -- H0 or Omega_m most, omega_b or n_s least',
    FISH['physical_order'][0] in ('H0', 'Om') and FISH['physical_order'][-1] in ('omega_b', 'n_s'),
    ' > '.join(FISH['physical_order']))
arm('and by a factor of 17.27 between the largest and smallest effect, against a registered 3',
    abs((LAD['step']['holds']['H0']['tighten'] - 1.0)
        / (LAD['step']['holds']['omega_b']['tighten'] - 1.0) - 17.27) < 5e-03,
    '%.2f' % ((LAD['step']['holds']['H0']['tighten'] - 1.0)
              / (LAD['step']['holds']['omega_b']['tighten'] - 1.0)))
arm('THE ORDERING IS THE SAME AT THE FINEST RUNG, so the registration proper does not depend on '
    'the step',
    sorted(LAD['step']['holds'], key=lambda k: -LAD['step']['holds'][k]['tighten'])
    == sorted(LAD['eighth']['holds'], key=lambda k: -LAD['eighth']['holds'][k]['tighten']),
    'coarse ' + ' > '.join(sorted(LAD['step']['holds'],
                                  key=lambda k: -LAD['step']['holds'][k]['tighten']))
    + '  |  fine ' + ' > '.join(sorted(LAD['eighth']['holds'],
                                       key=lambda k: -LAD['eighth']['holds'][k]['tighten'])))
arm('the registered DEFECT-GUARD holds: the amplitude\'s hold is NOT the largest -- it is fifth of '
    'six, tightening by 1.023535', FISH['order_by_tightening'][0] != 'A'
    and abs(LAD['step']['holds']['A']['tighten'] - 1.023535) < 5e-07,
    'full order %s, A at %.6f' % (' > '.join(FISH['order_by_tightening']),
                                  LAD['step']['holds']['A']['tighten']))
arm('n_s is near-inert here, tightening by 1.031067 -- 8.39 times weaker than H0, which is the '
    'half of the discriminator that lives on MY side',
    abs(LAD['step']['holds']['n_s']['tighten'] - 1.031067) < 5e-07,
    '%.6f, ratio to H0 %.2f' % (LAD['step']['holds']['n_s']['tighten'],
                                (LAD['step']['holds']['H0']['tighten'] - 1.0)
                                / (LAD['step']['holds']['n_s']['tighten'] - 1.0)))
arm('rho(Sigma, H0) is -0.608974, the degenerate direction, and rho(Sigma, omega_b) only +0.171841',
    abs(LAD['step']['corr'][0][1] + 0.608974) < 5e-07
    and abs(LAD['step']['corr'][0][3] - 0.171841) < 5e-07,
    '%+.6f and %+.6f' % (LAD['step']['corr'][0][1], LAD['step']['corr'][0][3]))

print('\nG  THE REFUTED HALF OF 25(1): MARGINALISING NEARLY TRIPLES THE REFERENCE\'S WIDTH')
arm('REFUTED -- sigma(Sigma) MARGINALISED is 0.035772 eV at the finest rung',
    abs(LAD['eighth']['sigma_Sigma_marg'] - 0.035772) < 5e-07,
    '%.6f' % LAD['eighth']['sigma_Sigma_marg'])
#: the band edges belong INSIDE the comparison that refutes them, not only in the prose
arm('and it is OUTSIDE the registered band, which ran from 0.012 to 0.028 eV',
    not (0.012 <= LAD['eighth']['sigma_Sigma_marg'] <= 0.028),
    '%.6f against [0.012, 0.028]' % LAD['eighth']['sigma_Sigma_marg'])
arm('REFUTED -- the marginal/conditional ratio is 2.200863',
    abs(LAD['eighth']['ratio'] - 2.200863) < 5e-07, '%.6f' % LAD['eighth']['ratio'])
arm('and it is OUTSIDE the registered band, which ran from 1.00 to 1.70',
    not (1.00 <= LAD['eighth']['ratio'] <= 1.70),
    '%.6f against [1.00, 1.70]' % LAD['eighth']['ratio'])
arm('and it is 2.701487 at the coarsest rung, so the refutation is not a property of one step',
    abs(LAD['step']['ratio'] - 2.701487) < 5e-07, '%.6f' % LAD['step']['ratio'])
scope('69\'s framing of item 25 cites the reference\'s CMB-only marginal 0.0226 eV beside its '
      'conditional 0.0188 -- a ratio near 1.20 -- to conclude that profiling "barely touches the '
      'reference\'s" width. On the FULL likelihood with tau and A free, that ratio is 2.20 to 2.70. '
      'The 1.20 does not survive the two extra nuisance directions, so the asymmetry the order is '
      'chasing was drawn between two differently-marginalised objects. THIS IS A STATEMENT ABOUT '
      'MY OWN SIDE ONLY: the instrument is not recomputed here.')

print('\nH  THE LADDER, AND A PREDICTION OF MINE THAT WAS WRONG')
arm('sigma(Sigma) marginalised runs 0.045735, 0.042276, 0.036291, 0.035772 down the four rungs',
    abs(LAD['step']['sigma_Sigma_marg'] - 0.045735) < 5e-07
    and abs(LAD['half']['sigma_Sigma_marg'] - 0.042276) < 5e-07
    and abs(LAD['quarter']['sigma_Sigma_marg'] - 0.036291) < 5e-07
    and abs(LAD['eighth']['sigma_Sigma_marg'] - 0.035772) < 5e-07,
    '%.6f %.6f %.6f %.6f' % (LAD['step']['sigma_Sigma_marg'], LAD['half']['sigma_Sigma_marg'],
                             LAD['quarter']['sigma_Sigma_marg'],
                             LAD['eighth']['sigma_Sigma_marg']))
arm('the successive relative moves are 0.075638, 0.141570, 0.014278',
    abs(FISH['ladder_rel_moves'][0] - 0.075638) < 5e-07
    and abs(FISH['ladder_rel_moves'][1] - 0.141570) < 5e-07
    and abs(FISH['ladder_rel_moves'][2] - 0.014278) < 5e-07,
    '%.6f %.6f %.6f' % tuple(FISH['ladder_rel_moves']))
arm('MY PREDICTION WAS WRONG. I predicted the last rung would be WORSE than the quarter on a '
    'noise-amplification account; the last move is 1.43 per cent, an order below the one before, '
    'so the ladder SETTLES and the account is not supported',
    FISH['ladder_rel_moves'][2] < FISH['ladder_rel_moves'][1],
    'last move %.3f per cent against %.3f per cent before it'
    % (100 * FISH['ladder_rel_moves'][2], 100 * FISH['ladder_rel_moves'][1]))
arm('the CONDITIONAL is stable down the whole ladder -- 0.016929 to 0.016254, a total of 3.99 per '
    'cent -- which is what separates a genuine curvature from an inversion artefact, since the '
    'conditional needs no inversion',
    abs(100 * abs(LAD['eighth']['sigma_Sigma_cond'] - LAD['step']['sigma_Sigma_cond'])
        / LAD['step']['sigma_Sigma_cond'] - 3.99) < 5e-02,
    '%.6f to %.6f, %.2f per cent' % (LAD['step']['sigma_Sigma_cond'],
                                     LAD['eighth']['sigma_Sigma_cond'],
                                     100 * abs(LAD['eighth']['sigma_Sigma_cond']
                                               - LAD['step']['sigma_Sigma_cond'])
                                     / LAD['step']['sigma_Sigma_cond']))
arm('289 CAMB solves built the four rungs, the amplitude rows costing none of them',
    FISH['camb_solves'] == 289, '%d' % FISH['camb_solves'])

# ── J. the like-for-like test that replaces a withdrawn inference ───────────────────────────────
print('\nJ  PROFILING AGAINST MARGINALISING, AT MATCHED STEP -- AND THE INFERENCE I WITHDREW')
PL = json.load(io.open(os.path.join(R, 'profile_local.json'), encoding='utf-8'))
arm('the profile curve at the three matched points reads 567.0484, 568.0603, 569.1716, rising -- '
    'so this is a curvature on a SLOPE, the reference\'s minimum being at Σ = 0, and σ from it is '
    'a local width rather than an interval about a minimum',
    abs(PL['totals']['0.05'] - 567.0484) < 5e-05 and abs(PL['totals']['0.06'] - 568.0603) < 5e-05
    and abs(PL['totals']['0.07'] - 569.1716) < 5e-05
    and PL['totals']['0.05'] < PL['totals']['0.06'] < PL['totals']['0.07'],
    '%.4f < %.4f < %.4f' % (PL['totals']['0.05'], PL['totals']['0.06'], PL['totals']['0.07']))
arm('the profile second derivative at Σ = 0.06 on h = 0.01 is 993.5469',
    abs(PL['chi2pp'] - 993.5469) < 5e-05, '%.4f' % PL['chi2pp'])
arm('so σ(Σ) from PROFILING -- five parameters re-minimised at each flank, 285 and 274 '
    'evaluations -- is 0.044866 eV', abs(PL['sigma_profile'] - 0.044866) < 5e-07,
    '%.6f' % PL['sigma_profile'])
arm('AND IT AGREES WITH THE FISHER MARGINAL AT THE SAME STEP TO 1.9 PER CENT: the ratio is '
    '0.981011. On the reference, profiling does NOT inflate the width over marginalising',
    abs(PL['sigma_profile'] / PL['sigma_fisher_marg_step'] - 0.981011) < 5e-07,
    '%.6f' % (PL['sigma_profile'] / PL['sigma_fisher_marg_step']))
arm('while profile against CONDITIONAL is 2.650189 -- so what widens the reference is letting the '
    'other six parameters move, not the choice between profiling and marginalising',
    abs(PL['sigma_profile'] / PL['sigma_fisher_cond_step'] - 2.650189) < 5e-07,
    '%.6f' % (PL['sigma_profile'] / PL['sigma_fisher_cond_step']))
arm('the wide-stencil curvature I first quoted, 0.045790 eV, and this local one differ by 2.02 '
    'per cent', abs(100 * abs(PL['sigma_profile'] - 0.045790) / 0.045790 - 2.02) < 5e-03,
    '%.2f per cent' % (100 * abs(PL['sigma_profile'] - 0.045790) / 0.045790))
scope('THE WITHDRAWAL IS ON THE REASONING, NOT THE NUMBER. I read the near-agreement of a '
      'wide-stencil curvature with the block\'s coarsest rung as independent corroboration of it. '
      'The two are different objects -- an average curvature over an interval of 0.06 to 0.09, and '
      'a local one at h = 0.01 -- and two quantities can be close because the function is smooth. '
      'Closeness is not evidence that either is converged and is not an independent route. I then '
      'wrote an arm DEMANDING that they differ materially, which failed at 2 per cent; that was '
      'the same mistake twice, trying to settle a reasoning error by measurement. The inference is '
      'withdrawn and the figures stand.')
scope('WHAT REMAINS OPEN, said rather than buried: σ(Σ) marginalised is step-dependent -- 0.045735 '
      'eV at h = 0.01 against 0.035772 at h = 0.00125 -- and the matched-step agreement with '
      'profiling does NOT settle that, because a profile second difference and a Fisher second '
      'difference at the same h share the same leading truncation. So the ORDERING, the '
      'conditional width, and the profile-versus-marginal comparison are solid; the absolute '
      'marginal width is reported as the range 0.036 to 0.046 eV and not as one number.')

print('\n' + '=' * 100)
print('  %d arm-checks, %d failed' % (_ran[0], len(_bad)))
for b in _bad:
    print('    FAILED: %s' % b)
print('=' * 100)

#: ⛔ THE ACTING CHECK IS AN `assert`, AND THE REASON IS WORTH RECORDING RATHER THAN HIDING.
#:   This receipt first ended `sys.exit(1 if _bad else 0)`, which DOES make a non-zero exit depend
#:   on the arms -- and `corpus/acting_check.py` still counted it as carrying NO CHECK AT ALL, so
#:   `check_receipts` failed the assertion census and the debt rose from 0 to 1. The rule is right
#:   to have failed it and the fault is mine: its `COLLECT` clause spells the accumulator
#:   `fail\w*\.append(` and mine is `_bad.append(`, while its third clause traces a non-zero exit
#:   back to a name DERIVED FROM A COMPARISON and `_bad = []` carries no comparison -- every
#:   comparison in this file happens at an `arm(...)` CALL SITE and reaches `_bad` through a
#:   function parameter, which `comparison_derived` does not follow across a function boundary.
#:   ⇒ So the acting check is stated the way the corpus already states it, as `assert`, which is
#:   `EXPLICIT`'s own clause and what my ㉔ receipt uses. The `sys.exit` is kept BELOW it so the
#:   exit code is still the arms' and not the assert's alone.
assert len(_bad) == 0, '%d arm(s) failed: %s' % (len(_bad), '; '.join(_bad))
sys.exit(1 if _bad else 0)
