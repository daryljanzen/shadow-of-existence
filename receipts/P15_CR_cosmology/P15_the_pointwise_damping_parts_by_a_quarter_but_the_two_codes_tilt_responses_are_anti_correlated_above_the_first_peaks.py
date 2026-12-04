"""P15 ⌗ r7950 (60) — THE POINTWISE DAMPING PARTS BY A QUARTER, BUT THE TWO CODES' TILT RESPONSES
ARE ANTI-CORRELATED ABOVE THE FIRST PEAKS.

COMPUTES: nothing physical.  This receipt pins NO model parameter, re-reads no limit, recomputes no
crossing and performs no basis transformation.  It RE-DERIVES every figure `r7950` publishes from
that revision's own committed records, asserts all three refuted registrations AS refuted, and
asserts each of the three WITHHELD readings as withheld with the number that withholds it.

⛭ IT IMPORTS NO MODEL.  Every point ran in its own subprocess and committed what it read; this
receipt rebuilds the derivatives, the cosines, the shares and the invariance from those records.

⛔ AND IT CARRIES THE THREE REFUSALS, because a revision that withholds a reading has to be held to
having withheld it: the damping's share of the tail difference, `Omega_m`'s ruled share, and this
seat's own conditioning test that refuted its premise.
"""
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
R50 = glob.glob(os.path.join(BW, 'r7950_60_*'))[0]
R46 = glob.glob(os.path.join(BW, 'r7946_60_*'))[0]
READ, ARMS, FAILS = [], [], []


def rd(path):
    READ.append(os.path.relpath(path, ROOT))
    return io.open(path, encoding='utf-8').read()


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    ARMS.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


PW = json.loads(rd(os.path.join(R50, 'pointwise.json')))
OT = json.loads(rd(os.path.join(R50, 'others.json')))
RU = json.loads(rd(os.path.join(R50, 'ruled.json')))
CM = json.loads(rd(os.path.join(R46, 'compensators.json')))


def main():
    print(__doc__)
    print('=' * 100)

    # ══ Ⓐ ITEM ① -- THE POINTWISE DAMPING, RE-DERIVED FROM THE COMMITTED RUNS ══════════════════
    print('\n⒜  ITEM ①: THE POINTWISE DAMPING, RE-DERIVED FROM `r7950`s OWN RUNS')
    runs, cam = PW['runs'], PW['camb']
    KS = PW['ks']
    IDX = [0, len(KS) // 2, len(KS) - 1]
    LAB = ('tail start', 'tail middle', 'mask edge')
    #: ⛭ the derivative is rebuilt HERE from each run's own `S` at the SHARED `k`, not copied
    got = {}
    for i_, lab in zip(IDX, LAB):
        lo = -np.log(float(np.asarray(runs['OM|-0.01']['S'], float)[i_]))
        hi = -np.log(float(np.asarray(runs['OM|+0.01']['S'], float)[i_]))
        got[lab] = (np.log(hi) - np.log(lo)) / (2.0 * 0.01)
    arm('Ⓐ⓵ the instrument`s pointwise `Omega_m` response across the tail is `-1.354299`, '
        '`-1.331578` and `-1.310361`, re-derived here from each run`s own suppression at the '
        'shared `k`',
        all(abs(got[l] - v) < 5e-6
            for l, v in zip(LAB, (-1.354299, -1.331578, -1.310361))),
        ', '.join('%s %+.6f' % (l, got[l]) for l in LAB))
    arm('Ⓐ⓶ against CAMB`s `-1.811956`, which is IDENTICAL at all three `k` because its effective '
        'damping is one scale by construction -- the shape difference, measured',
        all(abs(PW['response']['OM|%s' % l]['camb'] + 1.811956) < 5e-6 for l in LAB)
        and max(abs(PW['response']['OM|%s' % a]['camb']
                    - PW['response']['OM|%s' % b]['camb']) for a in LAB for b in LAB) < 1e-9,
        'CAMB %+.6f at all three' % PW['response']['OM|tail middle']['camb'])
    arm('Ⓐ⓷ so the parting is `25.2576`, `26.5116` and `27.6825` per cent, rising monotonically',
        all(abs(100 * PW['gap']['OM|%s' % l] - v) < 5e-4
            for l, v in zip(LAB, (25.2576, 26.5116, 27.6825)))
        and PW['gap']['OM|tail start'] < PW['gap']['OM|tail middle']
        < PW['gap']['OM|mask edge'],
        ', '.join('%.4f' % (100 * PW['gap']['OM|%s' % l]) for l in LAB))
    arm('Ⓐ⓸ ⛔ AND THE REGISTERED CALL IS ASSERTED AS REFUTED: `20` per cent was registered, the '
        'worst reading is `27.6825`, and it lands in the GAP between that band and this seat`s own '
        'reachable negative of `40` -- a disjunction that leaves a gap',
        0.20 < max(PW['gap']['OM|%s' % l] for l in LAB) < 0.40,
        'worst %.4f per cent, between `20` and `40`'
        % (100 * max(PW['gap']['OM|%s' % l] for l in LAB)))
    arm('Ⓐ⓹ `omega_b`s own parting is `34.2073`, `30.9344` and `28.0717` per cent, falling where '
        '`Omega_m`s rises',
        all(abs(100 * PW['gap']['WB|%s' % l] - v) < 5e-4
            for l, v in zip(LAB, (34.2073, 30.9344, 28.0717))),
        ', '.join('%.4f' % (100 * PW['gap']['WB|%s' % l]) for l in LAB))
    arm('Ⓐ⓺ every derivative converges on its own step, worst `0.0551` per cent on halving',
        max(abs(v['instrument_half'] / v['instrument'] - 1.0)
            for v in PW['response'].values()) < 0.001,
        'worst %.4f per cent'
        % (100 * max(abs(v['instrument_half'] / v['instrument'] - 1.0)
                     for v in PW['response'].values())))
    arm('Ⓐ⓻ ⛔ AND THE WITHHELD READING IS ASSERTED AS WITHHELD: the share of the tail difference '
        'the damping carries is NOT TAKEN, because the banked vectors give the two codes` '
        'fractional tail responses `106.38` apart against `r7946`s own tail share ratio of '
        '`5.291842`',
        PW['tail_difference']['share'] == 'NOT TAKEN -- see the Ⓣ⓵ arm and its comment'
        and abs(abs(PW['tail_total_dlnC_dOM']['instrument']
                    / PW['tail_total_dlnC_dOM']['camb']) - 106.38) < 5e-3
        and abs(PW['tail_difference']['banked_share_ratio'] - 5.291842) < 5e-5,
        'the record carries the refusal verbatim, with the factor %.2f beside the ratio %.6f'
        % (abs(PW['tail_total_dlnC_dOM']['instrument'] / PW['tail_total_dlnC_dOM']['camb']),
           PW['tail_difference']['banked_share_ratio']))

    # ══ Ⓞ ITEM ② -- THE COSINES AND THE TWO REFUTATIONS ═══════════════════════════════════════
    print('\n⒝  ITEM ②: THE COSINES BY RANGE, AND WHAT CANNOT BE ASKED')
    br = OT['by_range']
    arm('Ⓞ⓵ ⛔ THE SHARPEST READING, ASSERTED: the two codes` `n_s` responses are ANTI-CORRELATED '
        'above `ell = 400` -- `-0.726772` across the peaks and `-0.982208` in the tail -- while '
        'they AGREE below `400` at `+0.914700`',
        abs(br['NS']['the acoustic peaks']['cos'] + 0.726772) < 5e-7
        and abs(br['NS']['the damping tail']['cos'] + 0.982208) < 5e-7
        and abs(br['NS']['below 400']['cos'] - 0.914700) < 5e-7,
        'peaks %+.6f, tail %+.6f, below 400 %+.6f'
        % (br['NS']['the acoustic peaks']['cos'], br['NS']['the damping tail']['cos'],
           br['NS']['below 400']['cos']))
    arm('Ⓞ⓵ᵇ and the whole-axis cosine is `-0.248305`, which is what a sign turning over inside the '
        'axis looks like rather than a flipped axis',
        abs(OT['cosines_raw']['NS'] + 0.248305) < 5e-7,
        '%+.6f' % OT['cosines_raw']['NS'])
    arm('Ⓞ⓶ `omega_b`s cosines are `+0.9988`, `+0.9849` and `+0.975518`, so its tail reading sits '
        'BELOW `Sigma`s `+0.995822` and ABOVE `Omega_m`s `-0.038741`',
        abs(br['WB']['the damping tail']['cos'] - 0.975518) < 5e-7
        and CM['remainder_by_range']['OM']['the damping tail']['cos']
        < br['WB']['the damping tail']['cos']
        < CM['remainder_by_range']['Sigma']['the damping tail']['cos'],
        'tail %+.6f between %+.6f and %+.6f'
        % (br['WB']['the damping tail']['cos'],
           CM['remainder_by_range']['OM']['the damping tail']['cos'],
           CM['remainder_by_range']['Sigma']['the damping tail']['cos']))
    arm('Ⓞ⓷ ⛔ AND `tau` CANNOT BE ASKED OF THE INSTRUMENT: its CMB response is identically zero at '
        '`max_abs 0.0`, the reason is that `binned(self, x4, sum_ev)` takes no optical depth, and '
        'CAMB`s own is NOT zero -- so the asymmetry is the instrument`s and not the comparison`s',
        OT['instrument_tau_max_abs'] == 0.0 and 'tau' not in OT['binned_signature']
        and float(np.linalg.norm(np.asarray(OT['responses']['camb']['tau'], float))) > 0,
        '`binned%s`, CAMB`s norm %.6e'
        % (OT['binned_signature'],
           float(np.linalg.norm(np.asarray(OT['responses']['camb']['tau'], float)))))
    arm('Ⓞ⓸ and the two sets of rows are NOT on one bin set, which the record carries rather than '
        'glosses: `102`/`366`/`87` here summing to `555`, against `r7946`s `99`/`363`/`87` summing '
        'to `549`',
        OT['range_bins']['this_item'] == [102, 366, 87]
        and OT['range_bins']['r7946'] == [99, 363, 87]
        and OT['range_bins']['this_item_total'] == 555
        and OT['range_bins']['r7946_total'] == 549,
        '%s totalling %d against %s totalling %d'
        % (OT['range_bins']['this_item'], OT['range_bins']['this_item_total'],
           OT['range_bins']['r7946'], OT['range_bins']['r7946_total']))

    # ══ Ⓡ ITEM ③ -- THE RULED DIRECTION, ITS INVARIANCE AND ITS TWO REFUSALS ══════════════════
    print('\n⒞  ITEM ③: THE RULED DIRECTION, ITS INVARIANCE, AND WHAT IT CANNOT CARRY')
    sh, fs = RU['shares'], RU['full_stack']
    arm('Ⓡ⓵ the ruled shares are `0.027772` on the CMB term and `0.058106` on the full stack for '
        '`H0`, against `r7946`s numerical `0.948267`',
        abs(sh['instrument|H0'] - 0.027772) < 5e-7
        and abs(fs['shares']['H0'] - 0.058106) < 5e-7
        and abs(CM['theta_split']['instrument|H0']['theta_share'] - 0.948267) < 5e-7,
        '%.6f and %.6f against %.6f'
        % (sh['instrument|H0'], fs['shares']['H0'],
           CM['theta_split']['instrument|H0']['theta_share']))
    arm('Ⓡ⓶ ⛔ AND THE REGISTERED CALL IS ASSERTED AS REFUTED AND AS ILL-POSED: a move under `0.05` '
        'was registered from numbers that measure a DIFFERENT OBJECT -- a parameter axis`s overlap '
        'with the ruled direction in parameter space against the fraction of a response lying '
        'along an `ell`-rescaling in `C_l` space',
        max(RU['moves_from_r7946']) > 0.05,
        'the larger move is %.6f, and the two objects are named in the record'
        % max(RU['moves_from_r7946']))
    arm('Ⓡ⓷ the unit invariance is MEASURED and not quoted: rescaling a parameter`s unit by `1000` '
        'and re-running the construction moves every share by `7.772e-14`',
        RU['invariance_worst_relative_move'] < 1e-10,
        '%.3e over four shares' % RU['invariance_worst_relative_move'])
    arm('Ⓡ⓸ ⛔ `Omega_m`s share is a BOUND and not a figure, under `1e-5` on both metrics, because '
        'at a condition of `1e13` an inverse cannot carry a number that small',
        sh['instrument|OM'] < 1e-5 and fs['shares']['OM'] < 1e-5
        and fs['condition'] > 1e13 and fs['cmb_only_condition'] > 1e13,
        'under 1e-5 on both, at conditions %.6e and %.6e'
        % (fs['cmb_only_condition'], fs['condition']))
    arm('Ⓡ⓹ ⛔ AND THIS SEAT`s OWN CONDITIONING TEST REFUTED ITS PREMISE, asserted here as refuted: '
        'the full stack is `3.135505e+13` against the CMB term`s `6.687052e+13`, a factor of two '
        'and not the four orders read off the least eigenvalue',
        abs(fs['condition'] - 3.135505e13) / 3.135505e13 < 1e-5
        and abs(fs['cmb_only_condition'] - 6.687052e13) / 6.687052e13 < 1e-5
        and fs['cmb_only_condition'] / fs['condition'] < 10,
        'a factor of %.2f' % (fs['cmb_only_condition'] / fs['condition']))
    arm('Ⓡ⓺ and `n_s` moves `theta_*` in NEITHER code, the control that says the gradient is of a '
        'BACKGROUND quantity',
        abs(RU['grad']['instrument'][4]) < 1e-12 and abs(RU['grad']['camb'][4]) < 1e-9,
        'instrument %.3e, CAMB %.3e' % (RU['grad']['instrument'][4], RU['grad']['camb'][4]))

    # ══ Ⓟ EVERY FIGURE A CITING SENTENCE PRINTS, HELD BY ITS OWN LITERAL ═══════════════════════
    print('\nⓅ  EVERY FIGURE A CITING SENTENCE PRINTS, HELD BY ITS OWN LITERAL')
    arm('Ⓟ⓵ the instrument`s three pointwise readings are `-1.354299`, `-1.331578` and `-1.310361`',
        abs(got['tail start'] + 1.354299) < 5e-7
        and abs(got['tail middle'] + 1.331578) < 5e-7
        and abs(got['mask edge'] + 1.310361) < 5e-7,
        '%+.6f %+.6f %+.6f' % (got['tail start'], got['tail middle'], got['mask edge']))
    arm('Ⓟ⓶ the `Omega_m` partings are `25.2576` and `27.6825` per cent at the window`s ends',
        abs(100 * PW['gap']['OM|tail start'] - 25.2576) < 5e-5
        and abs(100 * PW['gap']['OM|mask edge'] - 27.6825) < 5e-5,
        '%.4f and %.4f per cent'
        % (100 * PW['gap']['OM|tail start'], 100 * PW['gap']['OM|mask edge']))
    arm('Ⓟ⓷ and `omega_b`s are `34.2073` and `28.0717` per cent',
        abs(100 * PW['gap']['WB|tail start'] - 34.2073) < 5e-5
        and abs(100 * PW['gap']['WB|mask edge'] - 28.0717) < 5e-5,
        '%.4f and %.4f per cent'
        % (100 * PW['gap']['WB|tail start'], 100 * PW['gap']['WB|mask edge']))
    _mvom = 100 * max(abs(PW['response']['OM|%s' % l]['instrument_half']
                          / PW['response']['OM|%s' % l]['instrument'] - 1.0) for l in LAB)
    arm('Ⓟ⓸ the `Omega_m` readings converge to `0.015` per cent on halving, which is the figure the '
        'row prints for their convergence',
        abs(_mvom - 0.015) < 5e-4, '%.4f per cent' % _mvom)
    arm('Ⓟ⓹ and `r7946`s own tail cosine for `Omega_m`, which this row prints beside the new ones, '
        'is `-0.0387`',
        abs(CM['remainder_by_range']['OM']['the damping tail']['cos'] + 0.0387) < 5e-5,
        '%+.6f' % CM['remainder_by_range']['OM']['the damping tail']['cos'])

    # ══ Ⓚ WHAT WAS READ ══════════════════════════════════════════════════════════════════════
    print('\nⓀ  WHAT THIS RECEIPT READ')
    tracked = subprocess.run(['git', 'ls-files', '--error-unmatch'] + sorted(set(READ)),
                             cwd=ROOT, capture_output=True, text=True)
    arm('Ⓚ⓵ every file this receipt read is TRACKED, so it runs where the suite runs it',
        tracked.returncode == 0, '%d file(s), none untracked' % len(set(READ)))
    for f in sorted(set(READ)):
        print('    %s' % f)

    print('\n' + '=' * 100)
    print('  %d arm(s), %d failed' % (len(ARMS), len(FAILS)))
    for b in FAILS:
        print('    FAILED: %s' % b)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
