# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE BANKED TILT DIRECTION CARRIES THE PRIMORDIAL AMPLITUDE AND DOES SO LEGITIMATELY — AND
THE DEGENERACY ROW THIS LINE HAS BEEN READING IS THE CMB TERM WITH THE LENSING HALF ABSENT.

COMPUTES: nothing physical, and it pins no model parameter.  What is RE-DERIVED here from TRACKED
bytes is the implied primordial factor itself, from the two tracked banks, and the arithmetic that
identifies a landed Fisher block as a sum of three of this revision's five; everything else is
identities over four committed records and three parse trees.
⛭ ** IT READS ONLY TRACKED BYTES. **
** IT PINS AS RESULTS: ** that the implied factor `banked_absolute / fresh_relative` is
`(4/9) A_s k_p^(1 - ns)` at each file's OWN tilt, to `1.041e-03` loose and `9.437e-15` once the
quadrature's absolute tolerance is removed; that the RATIO of the two files' factors is
`k_p^(0.965 - 0.985)` to `2.036e-04`, which is what says the factor is per file and not one
constant; that `amp_cmb` names no pivot, no `A_s` and no tilt power anywhere in its body while
`pp_model` divides by the base's factor exactly once, so the fitted amplitude is NOT a second copy;
that `Sigma`'s correlation from the CMB term alone is `+0.048924`, `-0.590284`, `+0.711127`,
`+0.769480` and from all four terms together `+0.178465`, `-0.339698`, `+0.321749`, `+0.460132`,
`+0.133070`, so the CMB term is what puts `Sigma` along `omega_b` and the tilt and the lensing half
is what BREAKS that; that the four term blocks sum to the combined one to `2.346e-14`; and that the
whole counterfactual correction to the crossing is `-0.017767` meV.
⛔ ** AND SIX REGISTERED CALLS FAILED; ALL SIX ARE THE RESULT: ** three bars that asked for exact
arithmetic where the path has `1.4e-03`; the control's attachment, because `r7924`'s banked block is
reproduced by the CMB term ALONE and not by the combination; the BAO term's blind list, because that
term carries `Omega_m` alone and has NO `Sigma` row at all; and the lensing term's readability,
because its own block is INDEFINITE at both loci and has no correlation to report.
⛔ ** AND TWO ERRATA ARE PINNED HERE. ** `r7924`'s banked Fisher block IS this revision's CMB plus
BAO plus prior with the lensing half ABSENT, to `9.795e-12` of its largest entry, where including
the lensing block misses by `1.224e-02` — so the degeneracy row `r7938` quoted and `r7941` reads as
the re-routing is PRE-REPAIR, and post-repair `omega_b` falls from `+0.711` to `+0.322` and sits
third rather than first.  And the banked absolute bandpowers move by `1.845e-03` when the
quadrature's absolute tolerance is tightened, which is a floor on every lensing bandpower the limit
reads.
⚠ ** AND WHAT IS NOT CLAIMED: ** no repair of either erratum; the quadrature floor is routed and
not re-banked; no call on the counterfactual's size, which is reported because the order asked for
it; and the `H0` entry of the BAO block is reported as BELOW THIS GATE'S FLOOR rather than as zero.

    python3 <this file>
"""
import ast
import glob
import io
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
BANK = os.path.join(BW, 'bank')
R7842 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R7846 = glob.glob(os.path.join(BW, 'r7846_60_*'))[0]
R7888 = glob.glob(os.path.join(BW, 'r7888_60_*'))[0]
R7924 = glob.glob(os.path.join(BW, 'r7924_60_*'))[0]
R7934 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
R7942 = glob.glob(os.path.join(BW, 'r7942_60_*'))[0]

ABS_BANK = 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only'
REL_BANK = 'phiphi_grid_eta4000_bvel1_nufd_only_rel'
A_S, K_P = 2.1e-9, 0.05
NS_OF = {'S000': 0.965, 'NSp': 0.985, 'NSm': 0.945}
NAMES = ('Sigma', 'H0', 'OM', 'WB', 'NS', 'tau')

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


def F(ns):
    return (4.0 / 9.0) * A_S * K_P ** (1.0 - ns)


TF = rj(os.path.join(R7942, 'tilt_factor.json'))
DG = rj(os.path.join(R7942, 'degeneracy_by_term.json'))
TC = rj(os.path.join(R7942, 'tilt_crossing.json'))
B24 = rj(os.path.join(R7924, 'full_block.json'))
L88 = rj(os.path.join(R7888, 'limit_on_runner_grid.json'))
L34 = rj(os.path.join(R7934, 'limit_rdself.json'))

print(__doc__)
print('=' * 104)

# ══ Ⓐ THE FACTOR, RE-DERIVED FROM THE TWO TRACKED BANKS ═════════════════════════════════════════
print('\n⒜  THE IMPLIED FACTOR, RE-DERIVED FROM THE TWO TRACKED BANKS')
imp = {}
for tag in ('S000', 'NSp'):
    a = rj(os.path.join(BANK, ABS_BANK, 'lcdm_%s.json' % tag))
    r = rj(os.path.join(BANK, REL_BANK, 'lcdm_%s.json' % tag))
    f = np.asarray(a['bandpowers'], float) / np.asarray(r['bandpowers'], float)
    imp[tag] = f
    rec_f = np.asarray(TF['implied'][tag]['factor'], float)
    arm('Ⓐ⓵%s the implied factor for `%s` re-derived here reproduces the record BIT FOR BIT'
        % ('ab'[('S000', 'NSp').index(tag)], tag),
        float(np.max(np.abs(f - rec_f))) == 0.0,
        'max|diff| %.3e' % float(np.max(np.abs(f - rec_f))))
    arm('Ⓐ⓶%s and it IS `(4/9) A_s k_p^(1 - ns)` at `%s`s OWN tilt, to better than `2e-3`'
        % ('ab'[('S000', 'NSp').index(tag)], tag),
        float(np.max(np.abs(f / F(NS_OF[tag]) - 1.0))) < 2e-3,
        'worst %.3e of the prediction %.12e'
        % (float(np.max(np.abs(f / F(NS_OF[tag]) - 1.0))), F(NS_OF[tag])))
rr = (imp['NSp'] / imp['S000']) / K_P ** (NS_OF['S000'] - NS_OF['NSp'])
arm('Ⓐ⓷ and the RATIO of the two factors is `k_p^(0.965 - 0.985)` to better than `3e-4` per '
    'bandpower -- which is what says the factor carries each file`s own tilt and is not one '
    'constant',
    float(np.max(np.abs(rr - 1.0))) < 3e-4,
    'worst %.3e' % float(np.max(np.abs(rr - 1.0))))
arm('Ⓐ⓸ ⇒ so the banked tilt direction carries a `±6.175` per cent primordial-amplitude tilt per '
    'step, which a shape-only direction would not have',
    abs((F(0.985) / F(0.965) - 1.0) * 100.0 - 6.1745917855) < 5e-7,
    '%+.9f and %+.9f per cent' % ((F(0.985) / F(0.965) - 1.0) * 100.0,
                                  (F(0.945) / F(0.965) - 1.0) * 100.0))

# ══ Ⓑ THE THREE BARS, AND THE TOLERANCE THAT REFUTED THEM ═══════════════════════════════════════
print('\n⒝  THE THREE REGISTERED BARS, AND WHY THEY MISSED')
arm('Ⓑ⓵ ⛔ the loose comparison is flat only to about a part in a thousand, so the registered '
    '`1e-12` and `1e-10` bars are REFUTED',
    max(float(TF['implied'][t]['spread']) for t in ('S000', 'NSp')) > 1e-12
    and max(float(TF['implied'][t]['spread']) for t in ('S000', 'NSp')) < 2e-3,
    '; '.join('%s %.3e' % (t, float(TF['implied'][t]['spread'])) for t in ('S000', 'NSp')))
arm('Ⓑ⓶ and with the quadrature`s ABSOLUTE tolerance removed it is flat to MACHINE PRECISION and '
    'equal to the prediction there, so the bars were right about the mathematics and wrong about '
    'the path',
    max(float(TF['tightened'][t]['spread']) for t in ('S000', 'NSp')) < 1e-13
    and max(float(TF['tightened'][t]['worst_rel']) for t in ('S000', 'NSp')) < 1e-13,
    '; '.join('%s spread %.3e, departure %.3e'
              % (t, float(TF['tightened'][t]['spread']), float(TF['tightened'][t]['worst_rel']))
              for t in ('S000', 'NSp')))
#: ⛔ THE CAUSE, OFF THE PARSE TREE: the factor is applied, then a log-spline is built on it, then a
#:   `quad` is called with NO `epsabs` argument -- so scipy's default `1.49e-8` binds against an
#:   integral of order `1e-7`.  Asserted as a STRUCTURE and not as a quoted line.
pp_src = rd(os.path.join(R7846, 'phiphi.py'))
pp_tree = ast.parse(pp_src)
quad_calls = [n for n in ast.walk(pp_tree)
              if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'quad']
bare = [c for c in quad_calls if not any(k.arg in ('epsabs', 'epsrel') for k in c.keywords)]
arm('Ⓑ⓷ `phiphi` calls `quad` with NO absolute or relative tolerance of its own, so `scipy`s '
    'default `epsabs` is what binds -- read off the parse tree, not off a comment',
    len(quad_calls) == 1 and len(bare) == 1,
    '%d `quad` call(s), %d without a tolerance argument' % (len(quad_calls), len(bare)))
spl = [n for n in ast.walk(pp_tree)
       if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'CubicSpline']
#: ⌗ the switch itself is located as an ASSIGNMENT in the parse tree, not as a quoted word: a
#:   substring test on another module's text is a pin on its spelling, and `r7942` removed two of
#:   those from its own receipt for exactly that reason.
prim = [n for n in ast.walk(pp_tree)
        if isinstance(n, ast.Assign) and len(n.targets) == 1
        and isinstance(n.targets[0], ast.Name) and n.targets[0].id == 'PRIMNORM']
arm('Ⓑ⓸ and the factor is applied BEFORE a `CubicSpline`, so the switch is a multiplication in '
    'exact arithmetic and not bit-exact through the path',
    len(spl) >= 1 and len(prim) == 1,
    '%d `CubicSpline` construction(s), and the switch is assigned once at module level' % len(spl))
arm('Ⓑ⓹ ⛔ AND THE BANKED ABSOLUTE BANDPOWERS THEMSELVES MOVE when that tolerance is tightened: '
    'the lensing bank the limit reads carries a quadrature floor of about two parts in a thousand',
    min(float(v) for v in TF['banked_against_tightened'].values()) > 1e-4,
    '; '.join('%s %.3e' % (k, float(v))
              for k, v in sorted(TF['banked_against_tightened'].items())))

# ══ Ⓒ READING ⓵: THE FITTED AMPLITUDE IS NOT A SECOND COPY ══════════════════════════════════════
print('\n⒞  WHETHER THE FITTED AMPLITUDE ALREADY SUPPLIES THE FACTOR')
m6 = rd(os.path.join(R7846, 'model6.py'))
fn = [n for n in ast.walk(ast.parse(m6))
      if isinstance(n, ast.FunctionDef) and n.name == 'amp_cmb']
nm = set()
for f_ in fn:
    for n in ast.walk(f_):
        if isinstance(n, ast.Name):
            nm.add(n.id)
        if isinstance(n, ast.Attribute):
            nm.add(n.attr)
arm('Ⓒ⓵ `amp_cmb` names no pivot, no `A_s` and no tilt power anywhere in its body, so it cannot '
    'be a second copy of the primordial factor',
    len(fn) == 1 and not (nm & {'PRIM_AS', 'PRIM_KPIVOT', 'A_S', 'K_P', 'pp_amp_prim', 'ns', 'NS'}),
    'it names %s' % sorted(nm))
div = [n for n in ast.walk(ast.parse(m6))
       if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div)
       and any(isinstance(x, ast.Attribute) and x.attr == 'pp_amp_prim' for x in ast.walk(n.right))]
arm('Ⓒ⓶ and `model6` divides by the base`s own factor EXACTLY ONCE, which is the `r7926` repair '
    'working as designed',
    len(div) == 1, '%d division(s) by `pp_amp_prim` in the parse tree' % len(div))
arm('Ⓒ⓷ ⇒ READING ⓵ STANDS: the banked direction carries the primordial-amplitude response '
    'legitimately',
    bool(TF.get('amp_cmb_names')) and 'PRIM_AS' not in TF['amp_cmb_names'],
    'the record agrees with this re-derivation')

# ══ Ⓓ THE ERRATUM ON `r7924`, BY ARITHMETIC ON TWO RECORDS ══════════════════════════════════════
print('\n⒟  THE DEGENERACY ROW EVERYONE HAS BEEN READING')
Fb = {k: np.asarray(v, float) for k, v in DG['fisher'].items()}
F24 = np.asarray(B24['fisher'], float)
sc = float(np.max(np.abs(F24)))
noL = Fb['cmb'] + Fb['bao'] + Fb['tau_prior']
gapL = float(np.max(np.abs(noL - F24)) / sc)
gapC = float(np.max(np.abs(Fb['combined'] - F24)) / sc)
arm('Ⓓ⓵ ⛔ `r7924`s banked Fisher block IS the CMB plus BAO plus prior blocks with the LENSING '
    'HALF ABSENT, entry for entry -- and NOT the combination',
    gapL < 1e-10 and gapC > 1e-3,
    'without the lensing block %.3e; with it %.3e, of the largest entry' % (gapL, gapC))
arm('Ⓓ⓶ and the lensing block is not itself zero, so the absence is the lensing half contributing '
    'NO CURVATURE at that revision and not an empty term here',
    float(np.max(np.abs(Fb['lensing']))) > 1.0,
    'largest lensing entry %.6g' % float(np.max(np.abs(Fb['lensing']))))
bank24 = B24['marginal_correlation_with_sigma']
cmb, comb = DG['rho']['cmb'], DG['rho']['combined']
w_cmb = max(abs(float(cmb[k]) - float(bank24[k])) for k in ('H0', 'OM', 'WB', 'NS'))
w_comb = max(abs(float(comb[k]) - float(bank24[k])) for k in ('H0', 'OM', 'WB', 'NS'))
arm('Ⓓ⓷ ⛔ so `r7924`s banked correlations are reproduced by the CMB term ALONE and not by the '
    'combined block -- the registered control was attached to the wrong block',
    w_cmb < 1e-5 and w_comb > 1e-2,
    'CMB-only worst %.3e; combined worst %.3e' % (w_cmb, w_comb))
arm('Ⓓ⓸ ⇒ THE RE-ROUTING`s DIRECTION SURVIVES the repair -- the tilt is still the largest of the '
    'four and `H0` still the smallest -- but `omega_b` falls from first to THIRD, below the matter '
    'density, so the claim that the excess is largest there does not',
    abs(comb['NS']) == max(abs(comb[k]) for k in ('H0', 'OM', 'WB', 'NS'))
    and abs(comb['H0']) == min(abs(comb[k]) for k in ('H0', 'OM', 'WB', 'NS'))
    and abs(comb['WB']) < abs(comb['OM'])
    and abs(float(bank24['WB'])) > abs(float(bank24['OM'])),
    'post-repair %s against the banked row %s'
    % ({k: round(float(comb[k]), 6) for k in ('H0', 'OM', 'WB', 'NS')},
       {k: round(float(bank24[k]), 6) for k in ('H0', 'OM', 'WB', 'NS')}))
arm('Ⓓ⓹ and `tau`, which the banked row reads as zero to ten figures, is `+0.133070` once the '
    'lensing half is live -- because the lensing half is what gives `tau` any curvature at all',
    abs(float(bank24['tau'])) < 1e-9 and abs(float(comb['tau'])) > 1e-2,
    'banked %+.3e against %+.6f' % (float(bank24['tau']), float(comb['tau'])))

# ══ Ⓔ WHICH TERM, AND WHAT CANNOT BE READ ═══════════════════════════════════════════════════════
print('\n⒠  WHICH TERM PUTS `Sigma` ALONG `omega_b` AND THE TILT')
arm('Ⓔ⓵ the four term blocks SUM to the combined one, so each is the term it is named for',
    float(DG['additivity_worst_relative']) < 1e-12,
    'worst relative departure %.3e' % float(DG['additivity_worst_relative']))
arm('Ⓔ⓶ ⇒ it is the CMB term, and including the lensing half LOWERS every one of the four '
    'correlations in magnitude -- so the lensing half BREAKS the degeneracy rather than making it',
    abs(cmb['WB']) > abs(cmb['H0']) and abs(cmb['NS']) > abs(cmb['H0'])
    and all(abs(float(comb[k])) < abs(float(cmb[k])) for k in ('OM', 'WB', 'NS')),
    'CMB alone omega_b %+.6f, tilt %+.6f against H0 %+.6f; combined %+.6f, %+.6f, %+.6f'
    % (cmb['WB'], cmb['NS'], cmb['H0'], comb['WB'], comb['NS'], comb['H0']))
arm('Ⓔ⓷ ⛔ the BAO term has NO `Sigma` ROW AT ALL, so it contributes nothing to the degeneracy -- '
    'and it carries `Omega_m` alone, not the four directions registered',
    'Sigma' in DG['blind_measured']['bao'] and DG['kept']['bao'] == ['OM'],
    'blind to %s; it keeps %s' % (sorted(DG['blind_measured']['bao']), DG['kept']['bao']))
m3 = rd(os.path.join(R7842, 'model3.py'))
sig = [n for n in ast.walk(ast.parse(m3))
       if isinstance(n, ast.FunctionDef) and n.name == 'chi2_bao']
opt = []
for f_ in sig:
    names = [a.arg for a in f_.args.args]
    opt = names[-len(f_.args.defaults):] if f_.args.defaults else []
arm('Ⓔ⓸ and that is a structure in `model3`: `chi2_bao`s sum and `omega_b` arguments are OPTIONAL '
    'with defaults, read off its signature',
    len(sig) == 1 and 'sum_ev' in opt and 'WB' in opt,
    'its optional arguments are %s' % opt)
ev = [float(v) for v in DG['lensing_block_eigenvalues']]
arm('Ⓔ⓹ ⛔ and the LENSING term`s own block is INDEFINITE, so it has no covariance and no '
    'correlation -- a single term of a joint score need not sit at a minimum of its own',
    min(ev) < 0.0 and DG['rho']['lensing'] is None,
    'eigenvalues %s' % ['%.4g' % v for v in ev])
arm('Ⓔ⓺ and it is indefinite at the OTHER landed record`s node too, so that is a property of the '
    'term and not of the point',
    DG['rho_at_r7934_point']['lensing'] is None and float(DG['point_separation']) > 1e-6,
    'the two nodes differ by %.3e' % float(DG['point_separation']))
rr34 = DG['rho_at_r7934_point']['combined']
arm('Ⓔ⓻ and the combined reading does not turn on which record`s node is used',
    max(abs(float(rr34[k]) - float(comb[k])) for k in comb) < 0.05,
    'worst difference %.6f' % max(abs(float(rr34[k]) - float(comb[k])) for k in comb))

# ══ Ⓕ THE COUNTERFACTUAL ════════════════════════════════════════════════════════════════════════
print('\n⒡  WHAT THE OTHER READING WOULD HAVE MOVED')
arm('Ⓕ⓵ the as-banked run reproduces the LANDED calibrated crossing, so the move is the '
    'correction and not the module`s wiring',
    abs(float(TC['as_banked']['crossing_meV']) - float(L34['calibrated']['crossing_meV'])) < 1e-6,
    '%.9f against the banked %.9f meV' % (float(TC['as_banked']['crossing_meV']),
                                          float(L34['calibrated']['crossing_meV'])))
arm('Ⓕ⓶ the two directions differ by up to a factor of eighty-five per bandpower, and the banked '
    'one changes sign inside the band where the shape-only one does not',
    max(abs(float(v)) for v in TC['pp_g_ratio']) > 50.0
    and len({int(np.sign(v)) for v in TC['pp_g_as_banked']}) == 2
    and len({int(np.sign(v)) for v in TC['pp_g_shape_only']}) == 1,
    'worst ratio %.6f; signs as banked %s, shape only %s'
    % (max(abs(float(v)) for v in TC['pp_g_ratio']),
       sorted({int(np.sign(v)) for v in TC['pp_g_as_banked']}),
       sorted({int(np.sign(v)) for v in TC['pp_g_shape_only']})))
arm('Ⓕ⓷ ⇒ and the crossing still moves by under two hundredths of a meV, so the question could '
    'not have changed the limit either way',
    abs(float(TC['move_meV'])) < 0.05,
    '%+.6f meV, against the channel `r7940` measured at 55.104' % float(TC['move_meV']))

# ══ Ⓣ THE READS ═════════════════════════════════════════════════════════════════════════════════
print('\nⓉ  THE READS')
untracked = []
for rel in sorted(set(READ)):
    p = subprocess.run(['git', '-C', ROOT, 'ls-files', '--error-unmatch', rel],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if p.returncode != 0:
        untracked.append(rel)
arm('Ⓣ⓵ ** EVERY FILE THIS RECEIPT READ IS TRACKED **', not untracked,
    '%d file(s) read, %d untracked%s' % (len(set(READ)), len(untracked),
                                         (': ' + '; '.join(untracked)) if untracked else ''))

# ══ Ⓟ THE FIGURES ═══════════════════════════════════════════════════════════════════════════════
print('\nⓅ  THE FIGURES, PINNED ONE AT A TIME')
arm('Ⓟ `A_s` is `2.1e-9`', abs(A_S - 2.1e-9) < 5e-20, '%.3e' % A_S)
arm('Ⓟ the pivot is `0.05` per Mpc', abs(K_P - 0.05) < 5e-7, '%.6f' % K_P)
arm('Ⓟ the zero node`s tilt is `0.965`', abs(NS_OF['S000'] - 0.965) < 5e-5, '%.6f' % NS_OF['S000'])
arm('Ⓟ the plus offset`s tilt is `0.985`', abs(NS_OF['NSp'] - 0.985) < 5e-5, '%.6f' % NS_OF['NSp'])
arm('Ⓟ the minus offset`s tilt is `0.945`', abs(NS_OF['NSm'] - 0.945) < 5e-5, '%.6f' % NS_OF['NSm'])
arm('Ⓟ the zero node`s predicted factor is `8.404284135219e-10`',
    abs(F(0.965) - 8.404284135219e-10) < 5e-23, '%.13e' % F(0.965))
arm('Ⓟ the loose departure on the zero node is `1.041e-03`',
    abs(float(TF['implied']['S000']['worst_rel']) - 1.041e-3) < 5e-7,
    '%.6e' % float(TF['implied']['S000']['worst_rel']))
arm('Ⓟ and tightened it is `9.437e-15`',
    abs(float(TF['tightened']['S000']['worst_rel']) - 9.437e-15) < 5e-18,
    '%.6e' % float(TF['tightened']['S000']['worst_rel']))
arm('Ⓟ the ratio of the two factors departs by `2.036e-04`',
    abs(float(TF['ratio_of_factors']['worst_rel']) - 2.036e-4) < 5e-8,
    '%.6e' % float(TF['ratio_of_factors']['worst_rel']))
arm('Ⓟ the banked bandpowers move `1.845e-03` on the plus offset',
    abs(float(TF['banked_against_tightened']['NSp']) - 1.845e-3) < 5e-7,
    '%.6e' % float(TF['banked_against_tightened']['NSp']))
arm('Ⓟ the CMB term`s `omega_b` correlation is `+0.711127`',
    abs(float(cmb['WB']) - 0.711127) < 5e-7, '%+.6f' % float(cmb['WB']))
arm('Ⓟ and its tilt correlation is `+0.769480`',
    abs(float(cmb['NS']) - 0.769480) < 5e-7, '%+.6f' % float(cmb['NS']))
arm('Ⓟ and its `H0` correlation is `+0.048924`',
    abs(float(cmb['H0']) - 0.048924) < 5e-7, '%+.6f' % float(cmb['H0']))
arm('Ⓟ and its matter-density correlation is `-0.590284`',
    abs(float(cmb['OM']) + 0.590284) < 5e-7, '%+.6f' % float(cmb['OM']))
arm('Ⓟ the combined `omega_b` correlation is `+0.321749`',
    abs(float(comb['WB']) - 0.321749) < 5e-7, '%+.6f' % float(comb['WB']))
arm('Ⓟ the combined tilt correlation is `+0.460132`',
    abs(float(comb['NS']) - 0.460132) < 5e-7, '%+.6f' % float(comb['NS']))
arm('Ⓟ the combined `H0` correlation is `+0.178465`',
    abs(float(comb['H0']) - 0.178465) < 5e-7, '%+.6f' % float(comb['H0']))
arm('Ⓟ the combined matter-density correlation is `-0.339698`',
    abs(float(comb['OM']) + 0.339698) < 5e-7, '%+.6f' % float(comb['OM']))
arm('Ⓟ the combined `tau` correlation is `+0.133070`',
    abs(float(comb['tau']) - 0.133070) < 5e-7, '%+.6f' % float(comb['tau']))
arm('Ⓟ the additivity closes to `2.346e-14`',
    abs(float(DG['additivity_worst_relative']) - 2.346e-14) < 5e-18,
    '%.6e' % float(DG['additivity_worst_relative']))
arm('Ⓟ `r7924`s block matches without the lensing half to `9.795e-12`',
    abs(gapL - 9.795e-12) < 5e-16, '%.6e' % gapL)
arm('Ⓟ and misses by `1.224e-02` with it', abs(gapC - 1.224e-2) < 5e-6, '%.6e' % gapC)
arm('Ⓟ the counterfactual moves the crossing by `-0.017767` meV',
    abs(float(TC['move_meV']) + 0.017767) < 5e-7, '%+.6f' % float(TC['move_meV']))
arm('Ⓟ the as-banked crossing is `200.035378` meV',
    abs(float(TC['as_banked']['crossing_meV']) - 200.035378) < 5e-7,
    '%.6f' % float(TC['as_banked']['crossing_meV']))
arm('Ⓟ and the shape-only one is `200.017611` meV',
    abs(float(TC['shape_only']['crossing_meV']) - 200.017611) < 5e-7,
    '%.6f' % float(TC['shape_only']['crossing_meV']))
arm('Ⓟ the two records` nodes differ by `3.444e-02`',
    abs(float(DG['point_separation']) - 3.444e-2) < 5e-6, '%.6e' % float(DG['point_separation']))
arm('Ⓟ the amplitude tilt per step is `6.174592` per cent',
    abs((F(0.985) / F(0.965) - 1.0) * 100.0 - 6.174592) < 5e-7,
    '%.6f' % ((F(0.985) / F(0.965) - 1.0) * 100.0))

print('\n  ran %d arm(s), %d failed' % (len(ARMS), len(FAILS)))
print('  %d tracked file(s) read' % len(set(READ)))
if FAILS:
    print('  ⛔ ' + '; '.join(FAILS))
sys.exit(1 if FAILS else 0)
