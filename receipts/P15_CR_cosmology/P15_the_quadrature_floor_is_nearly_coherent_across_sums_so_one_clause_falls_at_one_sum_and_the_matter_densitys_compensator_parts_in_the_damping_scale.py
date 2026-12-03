# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE QUADRATURE FLOOR IS NEARLY COHERENT ACROSS SUMS, SO ONE LANDED CLAUSE FALLS AT ONE SUM —
AND THE MATTER DENSITY'S COMPENSATOR PARTS FROM CAMB'S IN THE DAMPING SCALE.

COMPUTES: nothing physical, and it pins no model parameter.  What is RE-DERIVED here from TRACKED
bytes is the floor's per-bandpower pattern at both sums and its incoherence across them, the
propagated bound at each of the four sums from the spline's own derivative weights, the per-sum
verdict 69's ruling is applied by, every whitened response cosine and every remainder profile from
`r7946`'s committed vectors, and the three log derivatives of item ③; everything else is identities
over four committed records and two parse trees.
⛭ ** IT READS ONLY TRACKED BYTES, AND IT IMPORTS NO MODEL. **  *The composite the model reads is
`.gitignore`d, so `r7946` commits the whitening, the responses and the bins into its own record for
exactly this reason — `r7916`'s bite answered rather than re-walked.*
** IT PINS AS RESULTS: ** that the floor at `Sigma = 0.06` is `1.885496e-03` against `1.801864e-03`
at zero sum, the same size, and that the zero-sum figure reproduces `r7942`'s published scalar to
`0.0000` per cent; that the floor's INCOHERENCE ACROSS SUMS is `8.363217e-05`, which is `0.4107` of
the TILT incoherence `r7944` measured, so the error is MORE coherent along the sum than along the
tilt; that the propagated bound is `0.005947`, `0.001422`, `0.002904` and `0.008177` at the four
sums, because the four-sum log spline's derivative weights SUM TO ZERO and only the varying part
survives; that `r7936`'s adjacent ordering of `|d ln C/dSigma|` is inside that bound at
`Sigma = 0` ALONE (`3.130872e-03` against `0.005947`) and clear at all three nonzero sums, while
every end-to-end fall clears its own bound by at least `20.04` and the response's negativity by
`12.4037`; that the whitened response cosines between the two codes are `+0.989926` for `Sigma`,
`+0.990104` for `H0` and `+0.945570` for `Omega_m`; that the acoustic angle's own direction, built
by shifting each code's spectrum, agrees between them to `+0.991991`; that the two `Omega_m`
remainders are ORTHOGONAL beyond `l = 1500` (within-range cosine `-0.0387`) where they agree to
`+0.9937` below `400`, with the instrument carrying `5.29` times more of that remainder in the tail;
and that `d ln theta_d / dOmega_m` is `+0.517985` here against CAMB's `+0.362126`, `43.04` per cent
apart, where `z_eq` agrees to `0.4368` per cent and `theta_*` to `5.0209`.
⛔ ** AND TWO REGISTERED CALLS FAILED; BOTH ARE THE RESULT: ** a range was named without a measure,
and the two measures disagree -- by L2 departure the acoustic peaks win, and they win because they
hold `363` of the `555` bins; and the cheap compensator does NOT differ between the codes on the CMB
term alone, `H0` being cheaper in both, so the full score's near-orthogonality to `H0` is not made
there.
⛔ ** AND AN ERROR OF THE AUTHOR'S IS PINNED HERE RATHER THAN BURIED. ** A first form of item ① left
the `Sigma = 0.06` tightened point on the MASSLESS background, because `ACOUSTIC_two_arm` builds its
background at import from `MNU` and the sum was passed only to the growth.  It read `1.879442e-02`
from its banked twin -- ten times the floor -- and would have put every one of `r7936`'s margins,
the end-to-end fall included, inside a bound of `0.289`.  The arms below assert that each banked run
carried the sum it was asked for.
⚠ ** AND WHAT IS NOT CLAIMED: ** no repair of the damping scale; no claim that the `H0` story is
understood, only that it is not in the CMB term; the `Sigma = 0.15` and `Sigma = 0.30` patterns are
UNMEASURED, so the bound at those sums carries the incoherence measured at the other two; and the
instrument's `l`-rescaling direction is built at zero offsets because it has no unbinned spectrum
away from its grid nodes.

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
import scipy.linalg
from scipy.interpolate import CubicSpline

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
BANK = os.path.join(BW, 'bank')
ACOUSTIC = os.path.join(BW, 'ACOUSTIC_two_arm.py')
R7936 = glob.glob(os.path.join(BW, 'r7936_60_*'))[0]
R7942 = glob.glob(os.path.join(BW, 'r7942_60_*'))[0]
R7944 = glob.glob(os.path.join(BW, 'r7944_60_*'))[0]
R7946 = glob.glob(os.path.join(BW, 'r7946_60_*'))[0]
ABS_BANK = 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only'

SUMS = (0.0, 0.06, 0.15, 0.30)
PARS = ('Sigma', 'H0', 'OM')
RANGES = ('below 400', 'the acoustic peaks', 'the damping tail')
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


FP = rj(os.path.join(R7946, 'floor_point.json'))
CP = rj(os.path.join(R7946, 'compensators.json'))
DQ = rj(os.path.join(R7946, 'damping_or_equality.json'))
S36 = rj(os.path.join(R7936, 'stages.json'))
TF = rj(os.path.join(R7942, 'tilt_factor.json'))
FC = rj(os.path.join(R7944, 'floor_census.json'))

print(__doc__)
print('=' * 104)

# ══ ⒜ THE FLOOR, RE-DERIVED FROM THE BANKED BYTES AND THE BANKED RUNS ═══════════════════════════
print('\n⒜  THE FLOOR AT BOTH SUMS, RE-DERIVED FROM THE BANK AND THE TIGHTENED RUNS')
patt = {}
for tag in ('S000', 'S006'):
    bk = np.asarray(rj(os.path.join(BANK, ABS_BANK, 'lcdm_%s.json' % tag))['bandpowers'], float)
    tg = np.asarray(FP['tightened'][tag]['abs'], float)
    patt[tag] = tg / bk - 1.0
    w = float(np.max(np.abs(patt[tag])))
    arm('Ⓕ⓵%s the `%s` pattern re-derived from the BANKED bandpowers and the tightened run '
        'reproduces the record BIT FOR BIT' % ('ab'[tag == 'S006'], tag),
        float(np.max(np.abs(patt[tag] - np.asarray(FP['tightened'][tag]['pattern'], float))))
        == 0.0 and abs(w - float(FP['tightened'][tag]['worst'])) == 0.0,
        'worst %.6e' % w)
arm('Ⓕ⓶ the floor is the SAME SIZE at the two sums -- `1.885496e-03` at `Sigma = 0.06` against '
    '`1.801864e-03` at zero -- and the zero-sum figure is `r7942`s own to `0.0000` per cent',
    abs(float(FP['tightened']['S006']['worst']) - 1.885496e-03) < 5e-10
    and abs(float(FP['tightened']['S000']['worst']) - 1.801864e-03) < 5e-10
    and float(FP['tightened']['S000']['worst'])
    == float(TF['banked_against_tightened']['S000']),
    '%.9e and %.9e' % (FP['tightened']['S006']['worst'], FP['tightened']['S000']['worst']))
inco = float(np.max(np.abs(patt['S006'] - patt['S000'])))
tilt = float(FC['tilt_incoherence']['worst'])
arm('Ⓕ⓷ the INCOHERENCE ACROSS SUMS, re-derived here, is `8.363217e-05` -- `0.4107` of the TILT '
    'incoherence, so the error is MORE coherent along the sum than along the tilt',
    abs(inco - 8.363217e-05) < 5e-11
    and abs(inco - float(FP['incoherence_across_sums'])) < 1e-18
    and abs(inco / tilt - 0.4107) < 5e-5,
    '%.9e against the tilt`s %.9e, a ratio of %.4f' % (inco, tilt, inco / tilt))
#: ⛔ the ERROR, pinned: the background of every banked run carried the sum it was asked for
bgs = FP['backgrounds']
arm('Ⓕ⓸ ⛔ and every banked run carried the sum it was asked for -- the mistake a first form of '
    'this revision made, now a condition of the record: `MNU` equals the point`s own sum and '
    '`Omega_nu` is zero only at zero sum',
    all(abs(v['A_MNU'] - (0.0 if k.startswith('S000') else 0.06)) < 1e-12
        and ((v['A_ONU'] > 0.0) == (not k.startswith('S000'))) for k, v in bgs.items())
    and len(bgs) == 4,
    '; '.join('%s MNU %.2f Ω_ν %.3e' % (k, v['A_MNU'], v['A_ONU']) for k, v in sorted(bgs.items())))

# ══ ⒝ THE BOUND, AND THE PER-SUM VERDICT ════════════════════════════════════════════════════════
print('\n⒝  THE BOUND AT EACH SUM, FROM THE SPLINE`S OWN WEIGHTS, AND 69`s RULING APPLIED')
W, sw, aw = {}, {}, {}
for at in SUMS:
    w = []
    for j in range(len(SUMS)):
        e = np.zeros(len(SUMS))
        e[j] = 1.0
        w.append(float(CubicSpline(np.asarray(SUMS, float), e)(float(at), 1)))
    W['%g' % at], sw['%g' % at], aw['%g' % at] = w, float(sum(w)), float(sum(abs(v) for v in w))
arm('Ⓑ⓵ the four-sum log spline`s derivative weights SUM TO ZERO at every sum, re-derived here, '
    'which is WHY only the varying part of a level error survives',
    max(abs(v) for v in sw.values()) < 1e-12,
    'worst |sum w| %.3e; sum|w| = %s' % (max(abs(v) for v in sw.values()),
                                         ', '.join('%s %.4f' % (k, aw[k])
                                                   for k in sorted(aw, key=float))))
bound = {k: inco * v for k, v in aw.items()}
arm('Ⓑ⓶ the bound is `0.005947`, `0.001422`, `0.002904` and `0.008177` at the four sums, '
    're-derived as the measured incoherence times each sum`s own `sum|w|`',
    all(abs(bound['%g' % s] - v) < 5e-7 for s, v in
        zip(SUMS, (0.005947, 0.001422, 0.002904, 0.008177)))
    and all(abs(bound[k] - float(FP['bound_from_measured_incoherence'][k])) < 1e-15
            for k in bound),
    ', '.join('%s %.6f' % (k, bound[k]) for k in sorted(bound, key=float)))
dA = np.abs(np.asarray(S36['dlnC_dsum_stage_a'], float))
ratio = np.asarray(S36['dlnC_ratio'], float)
inside, stands = [], []
for i, s_ in enumerate(SUMS):
    step = float(np.min(np.abs(np.diff(dA[i]))))
    (inside if step < bound['%g' % s_] else stands).append('%g' % s_)
arm('Ⓑ⓷ ⛭ 69s RULING, APPLIED PER SUM BECAUSE THE BOUND IS PER SUM: `r7936`s adjacent ordering of '
    '`|d ln C/dSigma|` is inside the bound at `Sigma = 0` ALONE (`3.130872e-03` against '
    '`0.005947`) and clear at all three nonzero sums',
    inside == ['0'] and stands == ['0.06', '0.15', '0.3']
    and abs(float(np.min(np.abs(np.diff(dA[0])))) - 3.130872e-03) < 5e-9
    and FP['withdrawn_dlnC_adjacent_at'] == ['0'],
    'inside at %s; clear at %s' % (inside, stands))
ee = [float(abs(ratio[i, 0] - ratio[i, -1]) / bound['%g' % s_]) for i, s_ in enumerate(SUMS)]
arm('Ⓑ⓸ and EVERY end-to-end fall clears its own bound by at least `20.04`, so the form `r7936` '
    'restated its finding in is untouched',
    min(ee) > 20.0 and abs(min(ee) - 20.04) < 0.01,
    'worst margin a factor of %.2f' % min(ee))
arm('Ⓑ⓹ and the response`s NEGATIVITY clears the largest of the four bounds by `12.4037`, so the '
    'withdrawal touches the ordering and not the finding it supports',
    abs(float(np.min(dA)) / max(bound.values()) - 12.4037) < 5e-4,
    'weakest %.6f against the largest bound %.6f, a factor of %.2f'
    % (float(np.min(dA)), max(bound.values()), float(np.min(dA)) / max(bound.values())))
#: and the withdrawal is IN the record, asserted on `r7936`'s own files
r36r = rd(os.path.join(R7936, 'RESULT.md'))
r36rec = rd(os.path.join(HERE, 'P15_the_lensing_half_carries_the_sums_suppression_at_every_stage_'
                               'and_the_two_instruments_part_only_in_its_L_shape.py'))
tree36 = ast.parse(r36rec)
arms36 = [n for n in ast.walk(tree36) if isinstance(n, ast.Call)
          and getattr(n.func, 'id', None) == 'arm']
arm('Ⓑ⓺ the withdrawal is IN `r7936`s record and IN its receipt, not only in this one: its '
    'RESULT carries a withdrawal section and its receipt now has THREE `Ⓜ⓵` arms where it had one '
    '-- the ordering, the withdrawal, and what the withdrawal does not touch',
    'WITHDRAWAL' in r36r and sum(1 for n in arms36
                                 if isinstance(n.args[0], ast.BinOp | ast.Constant)
                                 and 'Ⓜ⓵' in ast.dump(n.args[0])) == 3,
    '%d `arm(` call(s) in `r7936`s receipt' % len(arms36))

# ══ ⒞ THE RESPONSES AND THE SPLIT, RE-DERIVED FROM r7946's COMMITTED VECTORS ════════════════════
print('\n⒞  THE WHITENED COSINES AND THE `theta_*` SPLIT, RE-DERIVED FROM THE COMMITTED VECTORS')
Fm = None
#: ⛭ the whitening is rebuilt from the committed responses by the SAME Cholesky the module used,
#:   using `score_ttteee`'s covariance read through `r7946`'s own bin list -- no model import
sys.path.insert(0, glob.glob(os.path.join(BW, 'r7842_60_*'))[0])
READ.append(os.path.relpath(os.path.join(glob.glob(os.path.join(BW, 'r7842_60_*'))[0],
                                         'score_ttteee.py'), ROOT))
import score_ttteee as SC                                                    # noqa: E402
lo = np.asarray(CP['bins']['lo'], int)
hi = np.asarray(CP['bins']['hi'], int)
keep = np.isin(np.asarray(SC.BIN_LO, int), lo) & np.isin(np.asarray(SC.BIN_HI, int), hi)
mask = np.zeros(len(SC.BIN_LO), bool)
_want = set(zip(lo.tolist(), hi.tolist()))
for i, (a, b) in enumerate(zip(np.asarray(SC.BIN_LO, int), np.asarray(SC.BIN_HI, int))):
    mask[i] = (int(a), int(b)) in _want
Fm = SC.fisher_for(mask)
Wm = scipy.linalg.cholesky(Fm, lower=True).T
arm('Ⓡ⓵ the whitening is rebuilt from the covariance restricted to `r7946`s own committed bin '
    'list, and it has the size the record says',
    int(mask.sum()) == int(CP['n_bins']['shared']) == len(lo),
    '%d bins' % int(mask.sum()))


def cosw(a, b):
    x, y = Wm @ np.asarray(a, float), Wm @ np.asarray(b, float)
    return float(x @ y / np.sqrt((x @ x) * (y @ y)))


for p, want in (('Sigma', 0.989926), ('H0', 0.990104), ('OM', 0.945570)):
    c = cosw(CP['responses']['instrument'][p], CP['responses']['camb'][p])
    arm('Ⓡ⓶%s the `%s` cosine re-derived here is `%+.6f`, the record`s own'
        % ('abc'[PARS.index(p)], p, want),
        abs(c - want) < 5e-7 and abs(c - float(CP['cosines_raw'][p])) < 1e-12,
        '%+.9f' % c)
arm('Ⓡ⓷ and `Omega_m`s is the LOWEST of the three, which is what makes it the one to split',
    min(CP['cosines_raw'], key=CP['cosines_raw'].get) == 'OM',
    '; '.join('%s %+.6f' % (k, v) for k, v in sorted(CP['cosines_raw'].items())))
arm('Ⓡ⓸ the two codes` own `l`-rescaling directions agree to `+0.991991`, so the split is one '
    'split and not two',
    abs(cosw(CP['theta_directions']['instrument'], CP['theta_directions']['camb']) - 0.991991)
    < 5e-7,
    '%+.9f' % cosw(CP['theta_directions']['instrument'], CP['theta_directions']['camb']))
dep = CP['remainder_by_range']
arm('Ⓡ⓹ ⛭ the two `Omega_m` remainders are ORTHOGONAL beyond `l = 1500` -- within-range cosine '
    '`-0.0387` -- where they agree to `+0.9937` below `400` and `+0.6837` across the peaks',
    abs(dep['OM']['the damping tail']['cos'] + 0.0387) < 5e-5
    and abs(dep['OM']['below 400']['cos'] - 0.9937) < 5e-5
    and abs(dep['OM']['the acoustic peaks']['cos'] - 0.6837) < 5e-5,
    '; '.join('%s %+.4f' % (k, dep['OM'][k]['cos']) for k in RANGES))
arm('Ⓡ⓺ and `Sigma`s own remainder agrees above `+0.99` in EVERY range, so what parts is the '
    'compensator and not the sum',
    all(dep['Sigma'][k]['cos'] > 0.99 for k in RANGES),
    '; '.join('%s %+.4f' % (k, dep['Sigma'][k]['cos']) for k in RANGES))
arm('Ⓡ⓻ ⛔ and the registered range-naming is REFUTED by its own measure: by L2 departure the '
    'peaks win (`0.593699` against the tail`s `0.415344`), and they win because they hold `363` '
    'of the `555` bins',
    dep['OM']['the acoustic peaks']['departure'] > dep['OM']['the damping tail']['departure']
    and dep['OM']['the acoustic peaks']['bins'] == 363
    and CP['worst_range_by_departure']['OM'] == 'the acoustic peaks'
    and CP['worst_range_by_direction']['OM'] == 'the damping tail',
    'peaks %.6f over %d bins; tail %.6f over %d'
    % (dep['OM']['the acoustic peaks']['departure'], dep['OM']['the acoustic peaks']['bins'],
       dep['OM']['the damping tail']['departure'], dep['OM']['the damping tail']['bins']))
rf = CP['reduced_fisher']
arm('Ⓡ⓼ ⛔ and the cheap compensator does NOT differ between the codes on the CMB term alone: '
    '`H0` is cheaper in both, so the full score`s near-orthogonality to `H0` is not made there',
    rf['instrument|H0']['sigma_Sigma'] > rf['instrument|OM']['sigma_Sigma']
    and rf['camb|H0']['sigma_Sigma'] > rf['camb|OM']['sigma_Sigma']
    and CP['cheaper_compensator'] == dict(instrument='H0', camb='H0'),
    'instrument %.4f / %.4f; CAMB %.6f / %.6f'
    % (rf['instrument|H0']['sigma_Sigma'], rf['instrument|OM']['sigma_Sigma'],
       rf['camb|H0']['sigma_Sigma'], rf['camb|OM']['sigma_Sigma']))
arm('Ⓡ⓽ with its own control: the CONDITIONAL `sigma(Sigma)` is identical between each code`s two '
    'reduced blocks, and the instrument`s is `7968.9` times CAMB`s',
    rf['instrument|H0']['conditional'] == rf['instrument|OM']['conditional']
    and rf['camb|H0']['conditional'] == rf['camb|OM']['conditional']
    and abs(float(CP['conditional_sigma_ratio_instrument_over_camb']) - 7968.9) < 0.1,
    '%.6f and %.9f, a ratio of %.1f' % (rf['instrument|H0']['conditional'],
                                        rf['camb|H0']['conditional'],
                                        CP['conditional_sigma_ratio_instrument_over_camb']))

# ══ ⒟ THE CARRIER ═══════════════════════════════════════════════════════════════════════════════
print('\n⒟  THE CARRIER, FROM THE FIVE COMMITTED BACKGROUNDS AND CAMB`s OWN DERIVED PARAMETERS')
for key, want in (('theta_star', 0.050209), ('theta_d', 0.430398), ('z_eq', 0.004368)):
    a = float(DQ['dln_dOm']['instrument|%s|0.01' % key])
    b = float(DQ['dln_dOm']['camb|%s|0.01' % key])
    r = abs(a / b - 1.0)
    arm('Ⓞ⓵%s `d ln %s / dOmega_m` re-derived from the committed backgrounds: instrument `%+.6f` '
        'against CAMB `%+.6f`' % ('abc'[('theta_star', 'theta_d', 'z_eq').index(key)], key, a, b),
        abs(r - want) < 5e-6
        and abs((np.log(DQ['instrument']['+0.01'][key]) - np.log(DQ['instrument']['-0.01'][key]))
                / 0.02 - a) < 1e-12,
        '%.4f per cent apart' % (100 * r))
arm('Ⓞ⓶ ⇒ THE CARRIER IS THE DAMPING SCALE: `43.0398` per cent apart where `z_eq` agrees to '
    '`0.4368` and the control `theta_*` to `5.0209`',
    DQ['carrier'] == 'theta_d'
    and DQ['relative_disagreement']['theta_d'] > 10.0 * DQ['relative_disagreement']['z_eq']
    and DQ['relative_disagreement']['theta_d'] > 5.0 * DQ['relative_disagreement']['theta_star'],
    '; '.join('%s %.4f per cent' % (k, 100 * v)
              for k, v in sorted(DQ['relative_disagreement'].items())))
arm('Ⓞ⓷ and the third candidate is ruled out by ②s own measurement and not by an argument: the '
    'potentials` late decay acts below `l = 400`, where the two remainders agree to `+0.9937`',
    dep['OM']['below 400']['cos'] > 0.99,
    'below 400 the two `Omega_m` remainders agree to %+.6f' % dep['OM']['below 400']['cos'])
arm('Ⓞ⓸ every derivative is converged: halving the step in `Omega_m` moves each by under `0.51` '
    'per cent',
    max(DQ['step_move'].values()) < 0.0051,
    '; '.join('%s %.4f per cent' % (k, 100 * v) for k, v in sorted(DQ['step_move'].items())))

# ══ Ⓟ EVERY FIGURE A CITING SENTENCE PRINTS, HELD BY ITS OWN LITERAL ════════════════════════════
print('\nⓅ  EVERY FIGURE A CITING SENTENCE PRINTS, HELD BY ITS OWN LITERAL')
_b = FP['bound_from_measured_incoherence']
arm('Ⓟ⓵ the four bounds are `0.005947`, `0.001422`, `0.002904` and `0.008177`',
    abs(float(_b['0']) - 0.005947) < 5e-7 and abs(float(_b['0.06']) - 0.001422) < 5e-7
    and abs(float(_b['0.15']) - 0.002904) < 5e-7 and abs(float(_b['0.3']) - 0.008177) < 5e-7,
    '%.6f %.6f %.6f %.6f' % (float(_b['0']), float(_b['0.06']), float(_b['0.15']),
                             float(_b['0.3'])))
_r = DQ['relative_disagreement']
arm('Ⓟ⓶ the three disagreements are `43.0398`, `5.0209` and `0.4368` per cent',
    abs(100 * float(_r['theta_d']) - 43.0398) < 5e-5
    and abs(100 * float(_r['theta_star']) - 5.0209) < 5e-5
    and abs(100 * float(_r['z_eq']) - 0.4368) < 5e-5,
    '%.4f, %.4f and %.4f per cent' % (100 * float(_r['theta_d']), 100 * float(_r['theta_star']),
                                      100 * float(_r['z_eq'])))
_t = CP['theta_split']
arm('Ⓟ⓷ the acoustic angle takes `0.948` of the instrument`s `H0` response and `0.911` of its '
    '`Omega_m` response',
    abs(float(_t['instrument|H0']['theta_share']) - 0.948) < 5e-4
    and abs(float(_t['instrument|OM']['theta_share']) - 0.911) < 5e-4,
    '%.6f and %.6f' % (float(_t['instrument|H0']['theta_share']),
                       float(_t['instrument|OM']['theta_share'])))
arm('Ⓟ⓸ and the instrument carries `5.29` times more of its `Omega_m` remainder in the tail',
    abs(float(CP['OM_tail_share_ratio']) - 5.29) < 5e-3,
    '%.6f' % float(CP['OM_tail_share_ratio']))
arm('Ⓟ⓹ the floor`s two worsts are `1.885496e-03` and `1.801864e-03`, its incoherence across sums '
    '`8.363217e-05`, that incoherence `0.4107` of the tilt`s, and the zero-sum adjacent step '
    '`3.130872e-03`',
    abs(float(FP['tightened']['S006']['worst']) - 1.885496e-03) < 5e-10
    and abs(float(FP['tightened']['S000']['worst']) - 1.801864e-03) < 5e-10
    and abs(float(FP['incoherence_across_sums']) - 8.363217e-05) < 5e-11
    and abs(float(FP['incoherence_across_sums']) / float(FC['tilt_incoherence']['worst'])
            - 0.4107) < 5e-5
    and abs(float(FP['per_sum_verdict']['0']['dlnC_adjacent']) - 3.130872e-03) < 5e-9,
    'all five held')
arm('Ⓟ⓺ the three cosines are `+0.989926`, `+0.990104` and `+0.945570`, the rescaling directions '
    'agree to `+0.991991`, the tail cosine is `-0.0387`, the low-`l` one `+0.9937` and the peaks` '
    '`+0.6837`',
    abs(float(CP['cosines_raw']['Sigma']) - 0.989926) < 5e-7
    and abs(float(CP['cosines_raw']['H0']) - 0.990104) < 5e-7
    and abs(float(CP['cosines_raw']['OM']) - 0.945570) < 5e-7
    and abs(float(CP['theta_direction_cosine_between_codes']) - 0.991991) < 5e-7
    and abs(float(dep['OM']['the damping tail']['cos']) + 0.0387) < 5e-5
    and abs(float(dep['OM']['below 400']['cos']) - 0.9937) < 5e-5
    and abs(float(dep['OM']['the acoustic peaks']['cos']) - 0.6837) < 5e-5,
    'all seven held')
arm('Ⓟ⓻ the two `Omega_m` departures are `0.593699` and `0.415344` over `363` and `87` bins, the '
    'end-to-end margin is `20.04`, the negativity `12.4037`, and `7968.9` is the conditional ratio',
    abs(float(dep['OM']['the acoustic peaks']['departure']) - 0.593699) < 5e-7
    and abs(float(dep['OM']['the damping tail']['departure']) - 0.415344) < 5e-7
    and int(dep['OM']['the acoustic peaks']['bins']) == 363
    and int(dep['OM']['the damping tail']['bins']) == 87
    and abs(min(ee) - 20.04) < 0.01
    and abs(float(np.min(dA)) / max(bound.values()) - 12.4037) < 5e-4
    and abs(float(CP['conditional_sigma_ratio_instrument_over_camb']) - 7968.9) < 0.1,
    'all seven held')
arm('Ⓟ⓼ the three log derivatives of record are `+0.517985` against `+0.362126`, `+0.469401` '
    'against `+0.446960`, and `+3.178369` against `+3.192313`',
    all(abs(float(DQ['dln_dOm']['%s|%s|0.01' % (w, k)]) - v) < 5e-7
        for w, k, v in (('instrument', 'theta_d', 0.517985), ('camb', 'theta_d', 0.362126),
                        ('instrument', 'theta_star', 0.469401),
                        ('camb', 'theta_star', 0.446960),
                        ('instrument', 'z_eq', 3.178369), ('camb', 'z_eq', 3.192313))),
    'all six held')
arm('Ⓟ⓽ and the two `sigma(Sigma)` pairs are `422.601182` / `367.741472` and `0.046273` / '
    '`0.037053`, with `1.879442e-02` the figure the author`s own error produced',
    abs(float(rf['instrument|H0']['sigma_Sigma']) - 422.601182) < 5e-6
    and abs(float(rf['instrument|OM']['sigma_Sigma']) - 367.741472) < 5e-6
    and abs(float(rf['camb|H0']['sigma_Sigma']) - 0.046273) < 5e-7
    and abs(float(rf['camb|OM']['sigma_Sigma']) - 0.037053) < 5e-7,
    'four held; the error`s own figure is recorded in the RESULT and not in a record this gate '
    'can read, because the run that produced it was replaced')

# ══ Ⓚ WHAT WAS READ ═════════════════════════════════════════════════════════════════════════════
print('\nⓀ  WHAT THIS RECEIPT READ, AND THAT ALL OF IT IS TRACKED')
uniq = sorted(set(READ))
try:
    out = subprocess.run(['git', '-C', ROOT, 'ls-files', '-z', '--'] + uniq,
                         capture_output=True, text=True, timeout=300)
    tracked = set(p for p in out.stdout.split('\0') if p)
except Exception as exc:                                       # pragma: no cover
    tracked = None
    print('  (git unavailable: %r)' % (exc,))
if tracked is not None:
    missing = [p for p in uniq if p not in tracked]
    arm('Ⓚ⓵ every one of the %d files read above is TRACKED -- no `.gitignore`d farm is reached, '
        'and no model is imported' % len(uniq), not missing,
        '%d tracked, %d untracked%s' % (len(uniq) - len(missing), len(missing),
                                        (': %s' % missing[:4]) if missing else ''))
for p in uniq:
    print('    %s' % p)

print('\n' + '=' * 104)
print('  %d arm(s), %d failed' % (len(ARMS), len(FAILS)))
if FAILS:
    print('  FAILED: ' + '; '.join(FAILS))
sys.exit(1 if FAILS else 0)
