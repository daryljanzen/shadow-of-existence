# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE TWO INSTRUMENTS HOLD THE SAME SIX PARAMETERS, THE STEP SETTLES, THE `H0` SIGN DIFFERENCE
WAS THE FUNCTION AND THE LOCUS — AND THE MATTER DENSITY'S IS NOT THE GEOMETRY.

COMPUTES: nothing physical, and it pins no model parameter.  What is RE-DERIVED here from TRACKED
bytes is every correlation row of `r7944` from its own committed Fisher matrices, the Schur
complement that removes the two nuisances, the four-sum spline's derivative weights, the quadrature
floor's `chi^2` footprint over all `512` sign patterns, and the neutrino-density arithmetic that
holds `omega_c` while the sum moves; everything else is identities over six committed records and
four parse trees.
⛭ ** IT READS ONLY TRACKED BYTES. **  *The composite the model reads is `.gitignore`d, so this
receipt imports no model: the lensing data, its precision and the predicted bandpowers are
COMMITTED in `r7944`'s own record for exactly this reason, which is `r7916`'s bite answered rather
than re-walked.*
** IT PINS AS RESULTS: ** that both instruments hold `(H0, Omega_m INCLUDING the neutrinos, omega_b,
n_s, tau)` and derive the acoustic angle, so no Jacobian is owed — read off `STEP`, off
`OCDM = OM - OB - ONU`, off `omch2 = om_m - wb - onu` and off `set_cosmology`'s keywords; that the
cold sector carries the whole of the clustering budget's change to `4.120e-18`; that `omega_nu`
differs between the two by `0.1504` per cent and the derived `omega_cb` by `0.0007` per cent; that
the Hessian ladder on the block of record settles, its worst last-halving move being `1.538e-06`
and its first rung reproducing `r7942`'s combined row to `0.0`; that the score the limit's
calibrated column runs is NOT `Model6.chi2` as it stands, the two differing by `1688.944810` at the
same point; that in units of each direction's own width the record's node has pulls up to `55.418`
on the function being curved there where the calibrated node has `0.045537` on its own; that on the
calibrated score the Hessian block is positive definite on two of four rungs and the Gauss--Newton
row `-0.065630`, `-0.547194`, `+0.643487`, `+0.771402`, `+0.279715` is the row of record; that
`d ln theta_* / dSigma` at fixed `(omega_b, omega_c, H0)` is `+0.024879` per eV against CAMB's
`+0.025185`, `1.2180` per cent apart; and that the quadrature floor's `chi^2` footprint is
`0.345953` while its footprint in `d ln C / dSigma` is ZERO when coherent, because the spline's
derivative weights sum to zero.
⛔ ** AND SIX REGISTERED CALLS FAILED; ALL SIX ARE THE RESULT: ** the dust total at `a = 1` is NOT
unchanged by the sum, it moves by the file's own Fermi-Dirac-against-`93.14` gap; the five non-`Sigma`
gradient components were registered "in the same units" when they are in four different ones;
NOT all four correlation signs are the instrument's, `corr(Sigma, H0)` flipping on the column's own
score; `theta_*` RISES with the sum rather than falling, because a larger `Omega_m` SHRINKS `D_M`;
the floor's census does NOT come back empty; and the smallest level margin is `3.60` and not the
registered ten.
⛔ ** AND AN ERRATUM IS PINNED HERE. ** `r7924`'s Fisher block — and the rows `r7938` and `r7942`
read from it — curve `Model6.chi2` AS IT STANDS at `r7888`'s banked node, while the calibrated
column halves `amp_cmb` and takes the banked ruler.  The one published figure this withdraws is
`corr(Sigma, H0) = +0.18`: on the column's own score it is negative and under `0.07` in magnitude,
which is near-orthogonality and is `r7938`'s own `+0.05` restored.
⚠ ** AND WHAT IS NOT CLAIMED: ** no re-read of the limit, which does not move; no repair of the
erratum; no claim that `corr(Sigma, Omega_m)`'s sign difference is understood, only that it is not
the basis, not the step, not the locus, not the function and not the acoustic angle; and the floor's
incoherence ACROSS SUMS is unmeasured and routed, so the three bounds are reported and not one.

    python3 <this file>
"""
import ast
import glob
import io
import itertools
import json
import os
import sys

import numpy as np
from scipy.interpolate import CubicSpline

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R7749 = os.path.join(BW, 'r7749_70_leafgeom_refit')
R7842 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R7846 = glob.glob(os.path.join(BW, 'r7846_60_*'))[0]
R7923C = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R7934 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
R7942 = glob.glob(os.path.join(BW, 'r7942_60_*'))[0]
R7944 = glob.glob(os.path.join(BW, 'r7944_60_*'))[0]
ACOUSTIC = os.path.join(BW, 'ACOUSTIC_two_arm.py')

NAMES = ('Sigma', 'H0', 'OM', 'WB', 'NS', 'tau')
FOUR = ('H0', 'OM', 'WB', 'NS')
SUMS = (0.0, 0.06, 0.15, 0.30)
AT = 0.06
NU_RULE = 93.14

ARMS, FAILS, READ = [], [], []


def arm(name, ok, got=None):
    ARMS.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return ok


def rd(path):
    READ.append(os.path.relpath(path, ROOT))
    return io.open(path, encoding='utf-8').read()


def rj(path):
    return json.loads(rd(path))


def tree(path):
    return ast.parse(rd(path))


def names_in(node):
    return {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}


def assign_value(path, name):
    for node in ast.walk(tree(path)):
        if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == name for t in node.targets):
            return node.value
    raise RuntimeError('%s has no assignment to %s' % (path, name))


def inv_scaled(F):
    """`r7924`'s own scaled inverse, retyped here because this receipt imports no module"""
    s = 1.0 / np.sqrt(np.diag(F))
    S = np.outer(s, s)
    return np.linalg.inv(np.asarray(F, float) * S) * S


def corr_row(F):
    C = inv_scaled(F)
    return {NAMES[j]: float(C[0, j] / np.sqrt(C[0, 0] * C[j, j])) for j in range(1, 6)}


BAS = rj(os.path.join(R7944, 'basis.json'))
SGN = rj(os.path.join(R7944, 'step_and_gn.json'))
THS = rj(os.path.join(R7944, 'theta_star.json'))
FLC = rj(os.path.join(R7944, 'floor_census.json'))
DG42 = rj(os.path.join(R7942, 'degeneracy_by_term.json'))
L34 = rj(os.path.join(R7934, 'limit_rdself.json'))

print(__doc__)
print('=' * 104)

# ══ ⒜ THE BASIS, OFF FOUR PARSE TREES ═══════════════════════════════════════════════════════════
print('\n⒜  THE BASIS OF BOTH INSTRUMENTS, OFF THE PARSE TREES AND NOT OFF THE PROSE')
step = {kw.arg: ast.literal_eval(kw.value)
        for kw in assign_value(os.path.join(R7749, 'refit.py'), 'STEP').keywords}
arm('Ⓑ⓵ the instrument`s step registry names exactly `(H0, OM, WB, NS)`, so its matter parameter '
    'is the dimensionless `Omega_m` and not `omega_c` or `omega_m`, and no acoustic angle is among '
    'them',
    sorted(step) == ['H0', 'NS', 'OM', 'WB']
    and step == {'H0': 2.0, 'OM': 0.0150, 'WB': 0.0008, 'NS': 0.020},
    'STEP = %s' % json.dumps(step, sort_keys=True))
ocdm = names_in(assign_value(ACOUSTIC, 'OCDM'))
onu = names_in(assign_value(ACOUSTIC, 'ONU'))
arm('Ⓑ⓶ and `Omega_m` INCLUDES the neutrinos: `OCDM` reads exactly `OM`, `OB` and `ONU`, and `ONU` '
    'is formed from `MNU` and `H0` alone',
    ocdm == {'OM', 'OB', 'ONU'} and onu == {'MNU', 'H0'},
    'OCDM reads %s; ONU reads %s' % (sorted(ocdm), sorted(onu)))
la = names_in(assign_value(ACOUSTIC, 'L_A'))
arm('Ⓑ⓷ and the acoustic angle is DERIVED, never held: `L_A` is assigned from the background`s own '
    '`D_M` and `R_S`',
    la == {'np', 'D_M', 'R_S'}, 'L_A reads %s' % sorted(la))
refp = os.path.join(R7923C, 'ref555_deg.py')
params = [n for n in tree(refp).body if isinstance(n, ast.FunctionDef) and n.name == '_params'][0]
call = [n for n in ast.walk(params) if isinstance(n, ast.Call)
        and getattr(n.func, 'attr', None) == 'set_cosmology'][0]
kws = sorted(kw.arg for kw in call.keywords)
omch2 = names_in([kw.value for kw in call.keywords if kw.arg == 'omch2'][0])
arm('Ⓑ⓸ ⇒ THE REFERENCE HOLDS THE SAME SIX: `H0` is passed and no acoustic angle is, and its '
    '`omch2` is `om_m` LESS `wb` AND `onu`.  ** So no Jacobian transform is owed and the sign '
    'difference is not a basis artefact. **',
    'H0' in kws and not ({'cosmomc_theta', 'thetastar'} & set(kws))
    and {'om_m', 'wb', 'onu'} <= omch2,
    'keywords %s; omch2 reads %s' % (kws, sorted(omch2)))

# ══ ⒝ THE BUDGET AND THE TWO NEUTRINO CONVENTIONS ═══════════════════════════════════════════════
print('\n⒝  THE CLUSTERING BUDGET, AND THE ONE RESIDUAL DIFFERENCE BETWEEN THE INSTRUMENTS')
m = BAS['measured']
arm('Ⓒ⓵ doubling the sum at fixed `Omega_m` moves the cold sector by exactly minus the neutrinos` '
    'gain: the budget closes to `4.120e-18`',
    abs(float(m['sum_of_the_two'])) < 1e-15
    and abs(abs(float(m['sum_of_the_two'])) - 4.1200e-18) < 1e-21
    and float(m['d_OM']) == 0.0,
    'dOnu %+.12e, dOcdm %+.12e, sum %+.4e'
    % (m['d_ONU'], m['d_OCDM'], m['sum_of_the_two']))
h2 = (67.40 / 100.0) ** 2
b0 = BAS['background']['Sigma=0.06']
mine = float(b0['ONU']) * h2
arm('Ⓒ⓶ and `Omega_nu` re-derived here from the `93.14` rule reproduces the record EXACTLY, so the '
    'convention is the file`s and not this receipt`s',
    abs(0.06 / NU_RULE / h2 - float(b0['ONU'])) < 1e-18,
    '%.15e against %.15e' % (0.06 / NU_RULE / h2, float(b0['ONU'])))
nu = BAS['nu_density']
arm('Ⓒ⓷ the two `omega_nu` differ by `0.1504` per cent and the derived `omega_cb` by `0.0007` per '
    'cent, which is the ONLY residual difference between the two bases',
    abs(100 * float(nu['relative']) - 0.1504) < 5e-5
    and abs(100 * float(nu['relative_cb']) - 0.0007) < 5e-5,
    'omega_nu %.6e vs %.6e (%.4f per cent); omega_cb %.9f vs %.9f (%.4f per cent)'
    % (nu['mine_omnuh2'], nu['camb_omnuh2'], 100 * nu['relative'],
       nu['mine_omcbh2'], nu['camb_omcbh2'], 100 * nu['relative_cb']))
#: ⛔ the REFUTED registration, pinned as the identity that replaced it
gap = [float(v) for v in m['ONU_FD_minus_ONU_EARLY']]
arm('Ⓒ⓸ ⛔ and the dust total at `a = 1` is NOT `Omega_m`: it is `Omega_m` plus the file`s own gap '
    'between its Fermi-Dirac late density and the `93.14` rule, so it DOES move with the sum -- the '
    'identity holds to `2.7e-17` and the move is `5.4003e-05` of the total',
    max(abs(v) for v in m['dust_total_identity_residual']) < 1e-15
    and abs(float(m['dust_total_at_a1_relative_move']) - 5.4003e-05) < 5e-9
    and gap[0] != gap[1],
    'identity residual %.3e; relative move %.6e; the gap itself %+.6e -> %+.6e'
    % (max(abs(v) for v in m['dust_total_identity_residual']),
       m['dust_total_at_a1_relative_move'], gap[0], gap[1]))

# ══ ⒞ THE LADDER, RE-DERIVED FROM ITS OWN COMMITTED MATRICES ════════════════════════════════════
print('\n⒞  EVERY CORRELATION ROW RE-DERIVED FROM `r7944`s OWN COMMITTED FISHER MATRICES')
lad = SGN['ladder_record']
#: ⛔⛭ ** THE BAND HERE IS `1e-12` AND NOT ZERO, AND THE REASON IS MEASURED RATHER THAN ASSUMED. **
#:   *A first form of this receipt asserted BIT IDENTITY on these six re-derivations.  It held on
#:   this seat's tree (`0.0` on all six) and FAILED on the runner at `1.665e-16` to `6.106e-16`,
#:   because every one of them goes through `np.linalg.inv`, whose last bits are the BLAS build's
#:   and not the arithmetic's.  A re-derivation through a matrix inverse is reproducible to machine
#:   precision and no further; the correlations are of order one, so `1e-12` is four orders above
#:   what was seen and twelve below any claim made of them.  The worst departure is PRINTED, so a
#:   drift that mattered would be visible rather than merely inside a band.*
LA_BAND = 1e-12
for k in ('1', '0.5', '0.25', '0.125'):
    here = corr_row(np.asarray(lad[k]['fisher'], float))
    arm('Ⓛ⓵%s rung `%s`s row re-derived from its committed matrix reproduces the record to machine '
        'precision' % ('abcd'[('1', '0.5', '0.25', '0.125').index(k)], k),
        max(abs(here[n] - float(lad[k]['corr'][n])) for n in NAMES[1:]) < LA_BAND,
        'worst |diff| %.3e against a band of %.0e'
        % (max(abs(here[n] - float(lad[k]['corr'][n])) for n in NAMES[1:]), LA_BAND))
rows = [lad[k]['corr'] for k in ('1', '0.5', '0.25', '0.125')]
mv = max(abs(float(rows[-1][n]) - float(rows[-2][n])) for n in FOUR)
arm('Ⓛ⓶ the ladder SETTLES: all four signs hold on all four rungs and the worst last-halving move '
    'is `1.538e-06`',
    all(float(q['H0']) > 0 and float(q['OM']) < 0 and float(q['WB']) > 0 and float(q['NS']) > 0
        for q in rows) and abs(mv - 1.538e-06) < 5e-10,
    'worst last-halving move %.6e' % mv)
w42 = max(abs(float(lad['1']['corr'][n]) - float(DG42['rho']['combined'][n])) for n in NAMES[1:])
arm('Ⓛ⓷ and the first rung IS `r7942`s combined row, to `0.0` -- so the ladder is the same object '
    'that line published and not a fourth one',
    w42 == 0.0, 'worst entry difference %.3e' % w42)
arm('Ⓛ⓸ the record`s row of four: `+0.178465`, `-0.339698`, `+0.321749`, `+0.460132`',
    abs(float(lad['1']['corr']['H0']) - 0.178465) < 5e-7
    and abs(float(lad['1']['corr']['OM']) + 0.339698) < 5e-7
    and abs(float(lad['1']['corr']['WB']) - 0.321749) < 5e-7
    and abs(float(lad['1']['corr']['NS']) - 0.460132) < 5e-7,
    ' '.join('%s %+.6f' % (n, float(lad['1']['corr'][n])) for n in FOUR))

# ══ ⒟ THE SCHUR COMPLEMENT, RE-DERIVED ══════════════════════════════════════════════════════════
print('\n⒟  THE GAUSS--NEWTON BLOCKS, AND THE SCHUR COMPLEMENT THAT REMOVES THE NUISANCES')
for key in ('record', 'calibrated'):
    G = SGN['gauss_newton'][key]
    Ff = np.asarray(G['fisher_full'], float)
    F6 = np.asarray(G['fisher6'], float)
    th, nu_ = list(range(6)), list(range(6, Ff.shape[0]))
    S = Ff[np.ix_(th, th)] - Ff[np.ix_(th, nu_)] @ np.linalg.solve(Ff[np.ix_(nu_, nu_)],
                                                                   Ff[np.ix_(nu_, th)])
    S = 0.5 * (S + S.T)
    arm('Ⓖ⓵%s the `%s` six-parameter block IS the Schur complement of its own committed '
        'eight-by-%d, re-derived here' % ('ab'[key == 'calibrated'], key, Ff.shape[0]),
        float(np.max(np.abs(S - F6)) / np.max(np.abs(F6))) < 1e-12,
        'worst relative departure %.3e over %d nuisance(s): %s'
        % (float(np.max(np.abs(S - F6)) / np.max(np.abs(F6))), len(nu_),
           G['parameter_names'][6:]))
    here = corr_row(F6)
    arm('Ⓖ⓶%s and its correlation row re-derived from that block reproduces the record to machine '
        'precision' % ('ab'[key == 'calibrated'],),
        max(abs(here[n] - float(G['corr'][n])) for n in NAMES[1:]) < LA_BAND,
        '%s;  worst |diff| %.3e' % (' '.join('%s %+.6f' % (n, here[n]) for n in NAMES[1:]),
                                    max(abs(here[n] - float(G['corr'][n])) for n in NAMES[1:])))
    arm('Ⓖ⓷%s and it is POSITIVE DEFINITE both before and after the complement'
        % ('ab'[key == 'calibrated'],),
        float(np.min(np.linalg.eigvalsh(Ff))) > 0.0
        and float(np.min(np.linalg.eigvalsh(F6))) > 0.0,
        'least eigenvalues %+.4e and %+.4e'
        % (float(np.min(np.linalg.eigvalsh(Ff))), float(np.min(np.linalg.eigvalsh(F6)))))

# ══ ⒠ THE LOCUS AND THE FUNCTION ════════════════════════════════════════════════════════════════
print('\n⒠  WHICH SCORE IS BEING CURVED, AND WHERE -- THE ERRATUM')
chi = SGN['chi2_at']
banked = float(L34['calibrated']['totals'][L34['calibrated']['sums'].index(AT)])
arm('Ⓔ⓵ the calibrated score at `r7934`s node reproduces that limit`s OWN banked total to '
    '`9.9e-06`, so the score `r7944` built is the column`s and not a third one',
    abs(float(chi['calibrated@r7934']) - banked) < 1e-4,
    '%.9f against the banked %.9f' % (chi['calibrated@r7934'], banked))
gapf = float(chi['plain@r7934']) - float(chi['calibrated@r7934'])
arm('Ⓔ⓶ ⛔ and `Model6.chi2` AS IT STANDS is a DIFFERENT FUNCTION: `1688.944810` of `chi^2` apart '
    'at the same point',
    abs(gapf - 1688.944810) < 5e-6,
    'plain %.6f against calibrated %.6f, a gap of %+.6f'
    % (chi['plain@r7934'], chi['calibrated@r7934'], gapf))
pl = SGN['pull_at']
wp = max(float(v) for v in pl['plain@r7888'].values())
wc = max(float(v) for v in pl['calibrated@r7934'].values())
arm('Ⓔ⓷ ⛔ THE ERRATUM, in the only units that can carry it: at `r7888`s node the pulls on the '
    'function being curved reach `55.418` widths, where at the calibrated node they reach '
    '`0.045537` on its own score',
    abs(wp - 55.4183) < 5e-4 and abs(wc - 0.045537) < 5e-7 and wc < 0.01 * wp,
    'worst pull %.4f against %.6f, a ratio of %.1f' % (wp, wc, wp / wc))
arm('Ⓔ⓸ and the calibrated node IS a minimum of its own score: a fresh refinement from it gains '
    '`8.414e-06` of a `chi^2`',
    abs(float(SGN['refined']['gain_over_banked_node']) - 8.4142e-06) < 5e-10,
    'gain %.6e chi^2' % SGN['refined']['gain_over_banked_node'])
arm('Ⓔ⓹ ⛔ and on the column`s own score the Hessian ladder is positive definite on TWO of four '
    'rungs only, so no correlation can be read from the finer two and the reading passes to the '
    'Gauss--Newton block',
    SGN['calibrated_rungs_positive_definite'] == ['1', '0.5']
    and float(SGN['ladder_calibrated']['0.125']['least_eigenvalue']) < 0.0,
    'positive definite on %s; least eigenvalue on the finest %+.4e'
    % (SGN['calibrated_rungs_positive_definite'],
       SGN['ladder_calibrated']['0.125']['least_eigenvalue']))

# ══ ⒡ THE SIGNS ═════════════════════════════════════════════════════════════════════════════════
print('\n⒡  THE TWO SIGNS 69 ASKED ABOUT')
reads = SGN['calibrated_readings']
arm('Ⓢ⓵ ⛔ `corr(Sigma, H0)` is NEGATIVE on all three readable readings on the column`s own score, '
    'and under `0.07` in magnitude -- so the `+0.18` of record was the function and the locus, and '
    'what it restores is near-ORTHOGONALITY',
    SGN['signs_that_flip_on_the_columns_own_score'] == ['H0']
    and all(float(q['H0']) < 0.0 for q in reads)
    and max(abs(float(q['H0'])) for q in reads) < 0.07,
    'readings %s against the record`s %+.6f and the reference`s -0.46'
    % (' '.join('%+.6f' % float(q['H0']) for q in reads), float(lad['1']['corr']['H0'])))
arm('Ⓢ⓶ ⛭ and `corr(Sigma, Omega_m)` is NEGATIVE on every reading, at every locus, on both '
    'functions and on every rung, where the reference`s is `+0.35` -- ** that sign difference '
    'survives the basis, the step, the locus and the function **',
    all(float(q['OM']) < 0.0 for q in reads)
    and all(float(lad[k]['corr']['OM']) < 0.0 for k in ('1', '0.5', '0.25', '0.125'))
    and float(SGN['gauss_newton']['record']['corr']['OM']) < 0.0,
    'calibrated %s; the record`s ladder %s'
    % (' '.join('%+.4f' % float(q['OM']) for q in reads),
       ' '.join('%+.4f' % float(lad[k]['corr']['OM']) for k in ('1', '0.5', '0.25', '0.125'))))
rr = SGN['row_of_record_for_69']['corr']
arm('Ⓢ⓷ the row of record for 69: `-0.065630`, `-0.547194`, `+0.643487`, `+0.771402`, `+0.279715`',
    abs(float(rr['H0']) + 0.065630) < 5e-7 and abs(float(rr['OM']) + 0.547194) < 5e-7
    and abs(float(rr['WB']) - 0.643487) < 5e-7 and abs(float(rr['NS']) - 0.771402) < 5e-7
    and abs(float(rr['tau']) - 0.279715) < 5e-7,
    ' '.join('%s %+.6f' % (n, float(rr[n])) for n in NAMES[1:]))

# ══ ⒢ THE ACOUSTIC ANGLE ════════════════════════════════════════════════════════════════════════
print('\n⒢  THE ACOUSTIC ANGLE`S SUM RESPONSE, RE-DERIVED FROM THE FIVE COMMITTED BACKGROUNDS')
for who in ('instrument', 'camb'):
    tab = THS[who]
    lo, hi = tab['wc@0.03']['theta'], tab['wc@0.09']['theta']
    here = (np.log(hi) - np.log(lo)) / (2 * 0.03)
    rec = float(THS['derivatives']['%s|wc|0.03' % who]['dlntheta_dSigma'])
    arm('Ⓐ⓵%s the `%s`s log derivative re-derived from its own two committed `theta_*` reproduces '
        'the record to machine precision' % ('ab'[who == 'camb'], who),
        abs(here - rec) < 1e-15, '%+.12f against %+.12f per eV' % (here, rec))
ag = THS['agreement_wc']
arm('Ⓐ⓶ ⛔ and `theta_*` RISES with the sum -- the registration had `D_M`s own response backwards '
    '-- at `+0.024879` per eV against CAMB`s `+0.025185`, `1.2180` per cent apart',
    float(ag['instrument']) > 0.0 and float(ag['camb']) > 0.0
    and abs(float(ag['instrument']) - 0.024879) < 5e-7
    and abs(float(ag['camb']) - 0.025185) < 5e-7
    and abs(100 * float(ag['relative']) - 1.2180) < 5e-5,
    'instrument %+.6f, CAMB %+.6f, %.4f per cent apart'
    % (ag['instrument'], ag['camb'], 100 * ag['relative']))
mvw = THS['step_move_wc']
arm('Ⓐ⓶ᵇ and each log derivative is converged to `0.59` per cent on halving the step in `Sigma`, '
    'which is the figure the citing row prints',
    abs(100 * float(mvw['instrument']) - 0.59) < 0.005
    and abs(100 * float(mvw['camb']) - 0.59) < 0.005,
    'instrument %.4f per cent, CAMB %.4f per cent'
    % (100 * float(mvw['instrument']), 100 * float(mvw['camb'])))
#: the compensation the order's condition requires, re-derived from the `93.14` rule alone
dom = 0.06 / NU_RULE / h2
arm('Ⓐ⓷ and the `Omega_m` that holds `omega_c` while the sum moves is the `93.14` rule applied '
    'twice: re-derived here it reproduces `r7944`s own compensation EXACTLY',
    all(abs((0.315 + (float(k) / NU_RULE / h2 - dom)) - float(v['om_omch2_held'])) < 1e-15
        for k, v in THS['compensation'].items()),
    'at Sigma = 0.09 eV, Omega_m = %.9f against the record`s %.9f'
    % (0.315 + (0.09 / NU_RULE / h2 - dom), THS['compensation']['0.09']['om_omch2_held']))
arm('Ⓐ⓸ ⇒ so the textbook route by which the sum couples to `Omega_m` is reproduced to a couple of '
    'per cent.  ** The surviving sign difference is NOT the geometry. **',
    abs(float(ag['relative'])) < 0.03
    and abs(float(THS['at_fixed_Om']['instrument']) / float(THS['at_fixed_Om']['camb']) - 1.0)
    < 0.10,
    'omega_c held %.4f per cent apart; Omega_m held %.4f per cent apart'
    % (100 * float(ag['relative']),
       100 * abs(float(THS['at_fixed_Om']['instrument'])
                 / float(THS['at_fixed_Om']['camb']) - 1.0)))

# ══ ⒣ THE FLOOR ═════════════════════════════════════════════════════════════════════════════════
print('\n⒣  THE QUADRATURE FLOOR, ITS `chi^2` FOOTPRINT AND ITS EXACT CANCELLATION IN A DERIVATIVE')
F = float(FLC['floor']['worst'])
arm('Ⓣ⓵ the floor of record is `1.844893e-03` per bandpower, and it is `r7942`s own measured '
    'number read from that record',
    abs(F - 1.844893e-03) < 5e-10
    and abs(F - float(rj(os.path.join(R7942, 'tilt_factor.json'))[
        'banked_against_tightened']['NSp'])) == 0.0,
    '%.9e' % F)
#: the derivative weights, re-derived here rather than read
W, sums_w, abs_w = {}, {}, {}
for at in SUMS:
    w = []
    for j in range(len(SUMS)):
        e = np.zeros(len(SUMS))
        e[j] = 1.0
        w.append(float(CubicSpline(np.asarray(SUMS, float), e)(float(at), 1)))
    W['%g' % at] = w
    sums_w['%g' % at] = float(sum(w))
    abs_w['%g' % at] = float(sum(abs(v) for v in w))
arm('Ⓣ⓶ the four-sum log spline`s derivative weights SUM TO ZERO at every sum, re-derived here, so '
    'a perfectly COHERENT level error in the bandpowers cancels EXACTLY in `d ln C / dSigma`',
    max(abs(v) for v in sums_w.values()) < 1e-12
    and all(abs(abs_w[k] - float(FLC['spline_weight_abs_sums'][k])) < 1e-9 for k in abs_w),
    'worst |sum w| %.3e; sum|w| = %s' % (max(abs(v) for v in sums_w.values()),
                                         ', '.join('%s %.4f' % (k, abs_w[k])
                                                   for k in sorted(abs_w, key=float))))
#: the chi^2 footprint, re-derived from the COMMITTED data, precision and prediction
fp = FLC['chi2_footprint']
m0 = np.asarray(fp['bandpowers'], float)
d = np.asarray(fp['data'], float)
Fm = np.asarray(fp['fisher'], float)
c0 = float((d - m0) @ Fm @ (d - m0))
worst = 0.0
for s in itertools.product((-1.0, 1.0), repeat=len(m0)):
    dm = F * np.asarray(s, float) * m0
    worst = max(worst, abs(float((d - m0 - dm) @ Fm @ (d - m0 - dm)) - c0))
arm('Ⓣ⓷ in a `chi^2` the floor does NOT cancel: maximised over all `512` sign patterns its '
    'footprint is `0.345953`, re-derived here from the committed data, precision and prediction',
    abs(worst - 0.345953) < 5e-6 and abs(c0 - float(fp['lensing_chi2_at_node'])) < 1e-9
    and abs(worst - float(fp['worst_over_sign_patterns'])) < 1e-9,
    'footprint %.6f chi^2 against a lensing chi^2 of %.6f at the node' % (worst, c0))
arm('Ⓣ⓸ ⛔ and the census does NOT come back empty: three readings sit inside even the optimistic '
    'spline bound, two between it and the worst case, and two `chi^2` readings inside the '
    'footprint -- so ⓵ IS OWED',
    len(FLC['inside_optimistic']) == 3 and len(FLC['between_optimistic_and_worst']) == 2
    and len(FLC['chi2_inside_footprint']) == 2,
    'inside optimistic %s; between %s; chi^2 inside %s'
    % (FLC['inside_optimistic'], FLC['between_optimistic_and_worst'],
       FLC['chi2_inside_footprint']))
least = float(FLC['least_level_reading'])
arm('Ⓣ⓹ what stands is that NO level comparison is inside the floor -- the smallest is '
    '`6.647875e-03`, a factor of `3.6034` -- and ⛔ that factor REFUTES the registered margin of '
    'ten, so the pass is reported as narrow',
    abs(least - 6.647875e-03) < 5e-9 and abs(least / F - 3.6034) < 5e-4 and least / F < 10.0,
    'least level reading %.6e, margin %.4f' % (least, least / F))
arm('Ⓣ⓺ ⛭ and what discharges ⓵ is ONE tightened point at a NONZERO sum, because the three bounds '
    'differ ONLY through the floor`s incoherence across sums -- which `r7942` measured across the '
    'TILT, at zero sum, at `2.036089e-04`',
    int(FLC['what_discharges_it']['cost_points']) == 1
    and abs(float(FLC['tilt_incoherence']['worst']) - 2.036089e-04) < 5e-10,
    '%s; the tilt incoherence is %.6e, a ratio of %.4f to the floor'
    % (FLC['what_discharges_it']['what'], FLC['tilt_incoherence']['worst'],
       float(FLC['tilt_incoherence']['worst']) / F))

# ══ Ⓚ WHAT WAS READ ═════════════════════════════════════════════════════════════════════════════
print('\nⓀ  WHAT THIS RECEIPT READ, AND THAT ALL OF IT IS TRACKED')
uniq = sorted(set(READ))
try:
    import subprocess
    out = subprocess.run(['git', '-C', ROOT, 'ls-files', '-z', '--'] + uniq,
                         capture_output=True, text=True, timeout=300)
    tracked = set(p for p in out.stdout.split('\0') if p)
except Exception as exc:                                   # pragma: no cover
    tracked = None
    print('  (git unavailable: %r)' % (exc,))
if tracked is not None:
    missing = [p for p in uniq if p not in tracked]
    arm('Ⓚ⓵ every one of the %d files read above is TRACKED -- no `.gitignore`d farm is reached, '
        'which is `r7916`s bite answered' % len(uniq), not missing,
        '%d tracked, %d untracked%s' % (len(uniq) - len(missing), len(missing),
                                        (': %s' % missing[:4]) if missing else ''))
for p in uniq:
    print('    %s' % p)

print('\n' + '=' * 104)
print('  %d arm(s), %d failed' % (len(ARMS), len(FAILS)))
if FAILS:
    print('  FAILED: ' + '; '.join(FAILS))
sys.exit(1 if FAILS else 0)
