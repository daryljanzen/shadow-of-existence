"""P15 ⌗ r7952 (60) — THE TILT'S ANTI-CORRELATION IS THE PIVOT, AND THE LIMIT'S MODEL READS ITS
PARAMETER VECTOR IN TWO UNITS.

COMPUTES: nothing physical.  This receipt pins NO model parameter, re-reads no limit, recomputes no
crossing and performs no basis transformation.  It RE-DERIVES every figure `r7952` publishes from
that revision's own committed records, asserts all five refuted registrations AS refuted, and
asserts the one WITHHELD reading as withheld with the number that withholds it.

⛭ IT IMPORTS NO MODEL AND RUNS NO SOLVE.  Every number below is rebuilt from the four committed
JSON records, so the receipt runs where the suite runs it and cannot drift from the revision.

⛔ AND IT CARRIES THE DEFECT AS A FACT ABOUT THE RECORD, NOT AS A PIN ON TODAY'S FILE.  `r7952`
found that `Model3.binned` expands in physical units while `Model3.phys`, `Model3.chi2_barrier` and
the BAO term read the same vector as grid steps.  The fork is `69`'s to rule.  So the arms below
assert what `r7952` MEASURED about `model3.py` as it stood at this revision, and NOT that the file
must stay that way — a pin on today's bytes would forbid the very repair the revision asks for,
which is the error `r7948`'s receipt made and had restated.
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
R52 = glob.glob(os.path.join(BW, 'r7952_60_*'))[0]
R50 = glob.glob(os.path.join(BW, 'r7950_60_*'))[0]
R49C = glob.glob(os.path.join(BW, 'r7949_cc66_*'))[0]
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


PV = json.loads(rd(os.path.join(R52, 'pivot.json')))
SH = json.loads(rd(os.path.join(R52, 'share.json')))
UN = json.loads(rd(os.path.join(R52, 'units.json')))
KD = json.loads(rd(os.path.join(R52, 'kdep.json')))
OT = json.loads(rd(os.path.join(R50, 'others.json')))
CC = json.loads(rd(os.path.join(R49C, 'damping_and_responses.json')))
#: ⛭ `r7946`'s OWN vectors, opened HERE, so the ratio `r7950` published is RECOMPUTED by this
#:   receipt rather than attributed to a record it never reads -- which is what
#:   `check_unread_figure` asks for, and it is the right thing to ask: a figure this receipt only
#:   copies cannot fail when the record it came from moves.
R46 = glob.glob(os.path.join(BW, 'r7946_60_*'))[0]
CM46 = json.loads(rd(os.path.join(R46, 'compensators.json')))
DFLT, OWN = 'camb default', 'the instrument`s own'


def main():
    print(__doc__)
    print('=' * 100)

    # ══ Ⓟ ITEM ① -- THE TWO PIVOTS ════════════════════════════════════════════════════════════
    print('\nⓅ  ITEM ①: THE TWO PIVOTS, AND THAT ONE OF THEM IS NOT WRITTEN DOWN')
    arm('Ⓟ⓵ the instrument`s primordial weight appears at exactly `3` sites and every one of them '
        'is `k**(NS - 1)/k*dk` with no pivot and no amplitude, so its implicit pivot is '
        '`k_p = 1 Mpc^-1`',
        len(PV['pivot']['instrument_weight_sites']) == 3
        and PV['pivot']['instrument'] == 1.0
        and all('(NS - 1)' in f for f in PV['pivot']['instrument_weight_forms']),
        'lines %s' % PV['pivot']['instrument_weight_sites'])
    arm('Ⓟ⓶ CAMB`s is `0.05 Mpc^-1`, read from the live object, so the two differ by '
        '`ln(1/0.05) = 2.995732`',
        abs(PV['pivot']['camb'] - 0.05) < 1e-12
        and abs(PV['pivot']['ln_ratio'] - 2.995732) < 5e-7,
        '%.6g against %.6g, ln ratio %.6f'
        % (PV['pivot']['camb'], PV['pivot']['instrument'], PV['pivot']['ln_ratio']))
    arm('Ⓟ⓷ `Cl` is exactly linear in the primordial amplitude on the instrument`s side: `P` is '
        'loaded at `12` sites, NONE inside `evolve` and none at a power other than one',
        len(PV['P_loads']) == 12 and not PV['P_loads_inside_evolve']
        and not PV['P_nonlinear_loads'],
        '%d load(s), %d inside `evolve`, %d nonlinear'
        % (len(PV['P_loads']), len(PV['P_loads_inside_evolve']),
           len(PV['P_nonlinear_loads'])))
    arm('Ⓟ⓸ and the local builder reproduced `ref555_deg.spectra` BIT FOR BIT at the default '
        'pivot, so the pivot was the only thing that moved',
        PV['replica_bit_for_bit'] is True, 'array_equal')

    # ══ Ⓐ THE HEADLINE: THE ANTI-CORRELATION IS THE PIVOT ═════════════════════════════════════
    print('\nⒶ  THE HEADLINE: REBUILT AT THE INSTRUMENT`s OWN PIVOT, THE DISAGREEMENT IS GONE')
    RNG = ('below 400', 'the acoustic peaks', 'the damping tail')
    raw0 = [PV['cosines'][DFLT]['by_range'][r]['raw'] for r in RNG]
    raw1 = [PV['cosines'][OWN]['by_range'][r]['raw'] for r in RNG]
    arm('Ⓐ⓵ at CAMB`s own pivot the published readings are reproduced to `5e-5`: `+0.9147`, '
        '`-0.7268`, `-0.9822`',
        all(abs(a - b) < 5e-7 for a, b in zip(raw0, (0.914700, -0.726772, -0.982208)))
        and all(abs(raw0[i] - OT['by_range']['NS'][RNG[i]]['cos']) < 1e-9 for i in range(3)),
        ', '.join('%+.6f' % v for v in raw0))
    arm('Ⓐ⓶ ⛔ AND AT THE INSTRUMENT`s OWN PIVOT ALL THREE ARE POSITIVE AND ABOVE `+0.98`: '
        '`+0.9995`, `+0.9982`, `+0.9872` -- so the sign was a convention and nothing in the '
        'instrument is owed for it',
        all(v > 0.98 for v in raw1)
        and all(abs(a - b) < 5e-5
                for a, b in zip(raw1, (0.999489, 0.998172, 0.987212))),
        ', '.join('%+.6f' % v for v in raw1))
    prj = [PV['cosines'][DFLT]['by_range'][r]['projected'] for r in RNG]
    arm('Ⓐ⓵ᵇ and the two the row prints to six decimals are pinned one by one, each within half a '
        'printed digit, so neither can move without this arm failing: the peaks` `-0.726772` and '
        'the tail`s `-0.982208`',
        abs(raw0[1] - (-0.726772)) < 5e-7 and abs(raw0[2] - (-0.982208)) < 5e-7,
        'peaks %+.6f against -0.726772, tail %+.6f against -0.982208' % (raw0[1], raw0[2]))
    arm('Ⓐ⓷ the registered projection on the SPECTRUM direction does remove the anti-correlation '
        '-- `+0.9967`, `+0.9930`, `+0.4608` -- which is the call that held',
        all(v > 0 for v in prj) and abs(prj[2] - 0.460833) < 5e-6,
        ', '.join('%+.6f' % v for v in prj))
    arm('Ⓐ⓸ ⛔ BUT THE INVARIANCE CALL IS ASSERTED AS REFUTED: that projection moves by `0.6014` '
        'across the pivot, where `1e-6` was registered, and the move is worst in the damping tail',
        PV['pivot_move']['projected_worst'] > 1e-6
        and abs(PV['pivot_move']['projected_worst'] - 0.6014) < 5e-4
        and PV['pivot_move']['raw_worst'] > 0.1,
        'projected move %.4f, raw move %.4f'
        % (PV['pivot_move']['projected_worst'], PV['pivot_move']['raw_worst']))

    # ══ Ⓛ WHY IT IS REFUTED, AND THE INVARIANCE RESTATED ══════════════════════════════════════
    print('\nⓁ  WHY: CAMB`s AMPLITUDE DIRECTION IS NOT ITS SPECTRUM, AND THE GAP IS THE TAIL`s')
    at = PV['amp_direction_cos_against_spectrum'][DFLT]['by_range']
    gap_t, gap_l = 1.0 - at['the damping tail'], 1.0 - at['below 400']
    arm('Ⓛ⓵ `cos(dC/dlnA, m)` is `0.997115` in the tail against `0.999964` below `400` -- a factor '
        '`79.7` in `1 - cos` -- because CAMB`s spectrum is lensed and the instrument`s binned CMB '
        'term is not',
        abs(at['the damping tail'] - 0.99711514) < 5e-8
        and abs(at['below 400'] - 0.99996379) < 5e-8
        and 70 < gap_t / gap_l < 90
        and UN is not None and PV['model3_mentions_lensing'] is False,
        'tail %.3e against below-400 %.3e, factor %.1f' % (gap_t, gap_l, gap_t / gap_l))
    arm('Ⓛ⓶ and the pivot identity is MEASURED at cosine `0.999975`, so a pivot change adds '
        'exactly `ln(k_p`/k_p)` times the amplitude direction and nothing else',
        abs(PV['pivot_identity_cos'] - 0.999975204) < 5e-9,
        '%.9f' % PV['pivot_identity_cos'])
    m2 = PV['cosines_projected_on_measured']
    arm('Ⓛ⓷ restated on the MEASURED direction the invariance holds by a factor `23.4` rather than '
        'by an asserted bound: the worst move is `2.567e-02` against `6.014e-01`',
        abs(PV['pivot_move_on_measured'] - 2.567e-02) < 5e-5
        and PV['pivot_move_on_measured'] < PV['pivot_move']['projected_worst'] / 10.0,
        '%.3e against %.3e'
        % (PV['pivot_move_on_measured'], PV['pivot_move']['projected_worst']))
    arm('Ⓛ⓸ and on that direction every reading at both pivots is POSITIVE, with the tail`s '
        'surviving at `+0.1587` and `+0.1330` -- a residual, not an anti-correlation',
        all(v > 0 for lab in m2 for v in m2[lab].values())
        and abs(m2[DFLT]['the damping tail'] - 0.1587) < 5e-4
        and abs(m2[OWN]['the damping tail'] - 0.1330) < 5e-4,
        'tail %+.4f at CAMB`s pivot and %+.4f at the instrument`s'
        % (m2[DFLT]['the damping tail'], m2[OWN]['the damping tail']))

    # ══ Ⓦ THE SIGN FLIP, LOCATED ══════════════════════════════════════════════════════════════
    print('\nⓌ  THE SIGN FLIP, LOCATED IN `k` AND IN `ell`')
    W = PV['where']
    li = W['ln_k_over_kp']['instrument k_p = 1']
    lc = W['ln_k_over_kp']['camb k_p = 0.05']
    arm('Ⓦ⓵ the tail `ell` `1500-1996` is `k = 0.1099-0.1463 Mpc^-1` on `D_M = 13644.826 Mpc`, '
        'where `ln(k/k_p)` is `-2.208 .. -1.922` for the instrument and `+0.788 .. +1.074` for '
        'CAMB -- opposite signs at every `ell` in it',
        all(v < 0 for v in li) and all(v > 0 for v in lc)
        and abs(W['D_M'] - 13644.826476703507) < 5e-6
        and abs(W['tail_k'][0] - 0.1099) < 5e-5 and abs(W['tail_k'][1] - 0.1463) < 5e-5
        and abs(li[0] + 2.208) < 5e-4 and abs(li[1] + 1.922) < 5e-4
        and abs(lc[0] - 0.788) < 5e-4 and abs(lc[1] - 1.074) < 5e-4,
        'k %.4f..%.4f; ln %+.3f..%+.3f against %+.3f..%+.3f'
        % (W['tail_k'][0], W['tail_k'][1], li[0], li[1], lc[0], lc[1]))
    arm('Ⓦ⓶ CAMB`s pivot sits at `ell = 682` and its response`s first sign change on the mask is '
        'at `ell = 523`, within `25` per cent of it, while the instrument`s pivot is at '
        '`ell = 13645` -- off the mask -- and its response crosses nowhere',
        abs(W['ell_of_pivot']['camb'] - 682.2413238351754) < 5e-6
        and KD is not None
        and PV['sign_crossings_ell'][DFLT] == [523.0]
        and not PV['sign_crossings_ell']['instrument'],
        'predicted %.0f, crossing %s, instrument crossings %d'
        % (W['ell_of_pivot']['camb'], PV['sign_crossings_ell'][DFLT],
           len(PV['sign_crossings_ell']['instrument'])))
    arm('Ⓦ⓷ and the tilt multiplies the `k`-integrand at `5` sites and nothing in the ODE solve, '
        'which is what makes the pivot the whole of the difference',
        len(W['P_multiplies_a_k_sum_at']) == 5,
        'lines %s' % W['P_multiplies_a_k_sum_at'])

    # ══ Ⓜ ITEM ② -- BOTH REGISTERED CALLS REFUTED ═════════════════════════════════════════════
    print('\nⓂ  ITEM ②: BOTH REGISTERED CALLS ASSERTED AS REFUTED')
    #: the ratio `r7950` published, recomputed HERE from `r7946`'s own banked vectors
    _lo = np.asarray(CM46['bins']['lo'], int)
    _blk = np.asarray(CM46['bins']['block'], int)
    _tt = (_blk == 0) & (_lo >= 1500)
    _bk = {}
    for _who in ('instrument', 'camb'):
        _m = np.asarray(CM46['responses'][_who]['model'], float)[_tt]
        _d = np.asarray(CM46['responses'][_who]['OM'], float)[_tt]
        _bk[_who] = float(np.median(_d / _m))
    _bkr = _bk['instrument'] / _bk['camb']
    _shr = float(CM46['OM_tail_share_ratio'])
    arm('Ⓜ⓵⁰ BOTH figures the next arm divides are RECOMPUTED OR READ HERE, from the banked record '
        'this receipt opens, rather than attributed to a revision it does not: the response ratio '
        '`106.376804` as the median of `OM/model` over the `TT` tail in each code, and the tail '
        'share ratio `5.291842` from the same file. So neither can move without this arm failing',
        abs(_bkr - 106.376804) < 5e-6
        and abs(_bkr - SH['banked_ratio_of_ratios']) < 1e-9
        and abs(_shr - 5.291842) < 5e-7
        and abs(_shr - SH['share_ratio']) < 1e-12,
        'response ratio %+.6f, share ratio %+.6f' % (_bkr, _shr))
    arm('Ⓜ⓵ ⛔ the fresh step reproduces the response ratio to `0.3241` per cent and is a factor '
        '`20.04` from the share ratio, which refutes the registration as this seat set it down',
        abs(SH['fresh_ratio'] - 106.032048) < 5e-5
        and abs(100 * abs(SH['fresh_ratio'] / SH['banked_ratio_of_ratios'] - 1.0)
                - 0.3241) < 5e-5
        and abs(SH['share_ratio'] - 5.291842) < 5e-7
        and abs(SH['fresh_ratio'] / SH['share_ratio']) > 10,
        'fresh %+.6f against banked %+.6f and share %+.6f'
        % (SH['fresh_ratio'], SH['banked_ratio_of_ratios'], SH['share_ratio']))
    arm('Ⓜ⓶ ⛔ and NEITHER side of `r7946`s record is off its own fresh value by `0.3` per cent '
        '(instrument `+1.002545`, CAMB `+0.999296`), which refutes the second registration: there '
        'is no normalisation defect in that record',
        not SH['record_side_off']
        and max(abs(abs(v) - 1.0) for v in SH['banked_over_fresh'].values()) < 0.003,
        ', '.join('%s %+.6f' % (k, v) for k, v in sorted(SH['banked_over_fresh'].items())))
    arm('Ⓜ⓷ each code`s fresh reading converges on its own step, worst `0.9460` per cent on '
        'halving',
        max(SH['step_convergence'].values()) < 0.02,
        ', '.join('%s %.4f per cent' % (k, 100 * v)
                  for k, v in sorted(SH['step_convergence'].items())))

    # ══ Ⓤ THE DEFECT, AS A FACT ABOUT THE RECORD ══════════════════════════════════════════════
    print('\nⓊ  THE DEFECT `r7952` MEASURED IN `model3.py`, AS A FACT ABOUT THE RECORD')
    arm('Ⓤ⓵ the banked `n_s` direction sat at exactly `+-STEP[NS] = 0.02` from the base, read from '
        'the files` own `ns` key: `0.985` and `0.945` against `0.965`',
        abs(UN['banked_ns']['NSp'] - 0.985) < 1e-12
        and abs(UN['banked_ns']['NSm'] - 0.945) < 1e-12
        and abs(UN['banked_ns']['S000'] - 0.965) < 1e-12,
        'NSp %.3f, S000 %.3f, NSm %.3f'
        % (UN['banked_ns']['NSp'], UN['banked_ns']['S000'], UN['banked_ns']['NSm']))
    k1 = 'v = +1   (one STEP, as `phys` reads it)'
    k2 = 'v = +STEP (a physical offset)'
    arm('Ⓤ⓶ ⛔ and `binned` reproduced that bank to `2.22e-16` when its `v` was a PHYSICAL offset '
        'and missed it by a factor of `635.6` at `v = 1` -- measured at `r7952`, on `model3.py` as '
        'it stood there',
        UN['bank_reproduction'][k2] < 1e-10 and UN['bank_reproduction'][k1] > 5e2,
        'at v = STEP %.3e; at v = 1 %.4f'
        % (UN['bank_reproduction'][k2], UN['bank_reproduction'][k1]))
    arm('Ⓤ⓷ so the two terms of one `chi^2` sat at two cosmologies `3.8778` per cent apart in '
        '`Omega_m`: `0.31482103` as `phys` reported it against `0.30306852` as `binned` used it',
        abs(UN['two_points']['phys']['OM'] - 0.31482102786748034) < 5e-12
        and abs(UN['two_points']['as_binned_reads_it']['OM'] - 0.30306852) < 5e-7
        and abs(100 * abs(UN['two_points']['phys']['OM']
                          / UN['two_points']['as_binned_reads_it']['OM'] - 1) - 3.8778) < 5e-5
        and len(UN['phys_call_lines']) == 2,
        '%.8f against %.8f, `phys` called at lines %s'
        % (UN['two_points']['phys']['OM'],
           UN['two_points']['as_binned_reads_it']['OM'], UN['phys_call_lines']))
    arm('Ⓤ⓸ and the posterior`s own width settles which reading the fit ran in: `sd(x4[OM])` is '
        '`0.006577`, a physical-sized `Omega_m` width, and `9.865e-05` as a width in steps',
        abs(UN['posterior_sd_x4_OM'] - 0.006576696766312619) < 5e-12
        and UN['posterior_sd_times_step'] < 2e-4,
        '%.6f physical against %.3e in steps'
        % (UN['posterior_sd_x4_OM'], UN['posterior_sd_times_step']))
    arm('Ⓤ⓹ ⛔ AND WHAT IS NOT AFFECTED IS ASSERTED TOO, because that is what makes the published '
        'record stand: the coded direction matches the bank`s own central difference at cosine '
        '`0.999999138`, so only the unit label is wrong and no cosine moves',
        abs(UN['coded_direction_cos_against_bank'] - 0.999999138) < 5e-10,
        'cosine %.9f' % UN['coded_direction_cos_against_bank'])
    it2 = UN['item2_corrected']
    arm('Ⓤ⓺ re-read in the units `binned` expands in, the tail`s two responses part by '
        '`+1.117636` at the model`s own point and `+1.505535` at `phys`s -- both of order one, so '
        'the published `106.377380` is that factor times `1/STEP[OM] = 66.67`',
        abs(it2['what `binned` used']['ratio'] - 1.117636) < 5e-6
        and abs(it2['`phys`s point']['ratio'] - 1.505535) < 5e-6
        and abs(UN['item2_as_published_r7950']['ratio'] - 106.37738) < 5e-5
        and abs(1.0 / UN['step']['OM'] - 66.67) < 5e-3,
        '%+.6f and %+.6f against %+.6f'
        % (it2['what `binned` used']['ratio'], it2['`phys`s point']['ratio'],
           UN['item2_as_published_r7950']['ratio']))
    arm('Ⓤ⓻ ⛔ AND THE WITHHELD READING IS ASSERTED AS WITHHELD: the damping`s share of the tail '
        'difference is STILL not taken, because the two candidate totals differ by `5.6422` per '
        'cent and the choice between them is `69`s ruling',
        abs(100 * abs(it2['what `binned` used']['instrument']
                      / it2['`phys`s point']['instrument'] - 1) - 5.6422) < 5e-4,
        'the two candidate totals %+.6f and %+.6f'
        % (it2['what `binned` used']['instrument'], it2['`phys`s point']['instrument']))

    # ══ Ⓚ ITEM ③ -- THE k-DEPENDENCE AND cc66's GRID ══════════════════════════════════════════
    print('\nⓀ  ITEM ③: WHAT `kD2inv_of` TAKES, AND THE FACTOR ON cc66`s GRID')
    arm('Ⓚ⓵ every one of `kD2inv_of`s `4` calls in the instrument passes exactly ONE argument, a '
        'time, and no wavenumber name appears in the lines that form `_kD2inv` -- so the answer to '
        '`cc66`s question is NO for the object it names',
        len(KD['calls']) == 4 and all(a == 1 for _, a in KD['calls'])
        and not KD['wavenumber_tokens_near_integrand'],
        '%d call(s), argument counts %s' % (len(KD['calls']),
                                            sorted({a for _, a in KD['calls']})))
    arm('Ⓚ⓶ and YES for the object the evidence is about: the `k` dependence is the explicit '
        '`k**2` of the suppression, at `2` sites',
        len(KD['suppression_lines']) == 2, 'lines %s' % KD['suppression_lines'])
    arm('Ⓚ⓷ the factor is monotone in `k` at both cosmologies and the two cosmologies move it by '
        'at most `8.6628` per cent, so the grid comparison is about the codes',
        KD['monotone'] is True and abs(100 * KD['cosmology_move'] - 8.6628) < 5e-4,
        'worst %.4f per cent' % (100 * KD['cosmology_move']))
    arm('Ⓚ⓸ ⛔ THE SPAN REGISTRATION IS ASSERTED AS REFUTED: `290.79`, not three orders of '
        'magnitude -- and the same integral read at the visibility peak gives a single Gaussian '
        'spanning `2793.74`, so the visibility weighting fattens the high-`k` tail by `9.61`',
        abs(KD['span'] - 290.7933) < 5e-4
        and abs(KD['span_single_gaussian'] - 2793.7366) < 5e-4
        and KD['span_single_gaussian'] / KD['span'] > 3.0,
        '%.4f against %.4f, a factor %.4f'
        % (KD['span'], KD['span_single_gaussian'],
           KD['span_single_gaussian'] / KD['span']))
    arm('Ⓚ⓹ and that identifies what `cc66` banked: its `damping_factor` IS the single-Gaussian '
        'form, reproduced from the instrument`s own peak-read integral to `1.0841` per cent at '
        'every one of the `24` points',
        abs(100 * KD['cc66_factor_is_single_gaussian_worst'] - 1.0841) < 5e-4
        and len(CC['damping_factor']) == 24 and len(KD['k_grid']) == 24,
        'worst %.4f per cent over %d point(s)'
        % (100 * KD['cc66_factor_is_single_gaussian_worst'], len(KD['k_grid'])))
    rmin = KD['ratio_minimum']
    arm('Ⓚ⓺ ⛔ AND THE MONOTONE-RATIO REGISTRATION IS ASSERTED AS REFUTED: the ratio is `U`-shaped '
        '-- `0.929633` at `k = 0.02`, a minimum of `0.734145` at `k = 0.12387`, and `9.515961` at '
        'the cut`s edge',
        abs(rmin['value'] - 0.734145) < 5e-6 and abs(rmin['k'] - 0.12387) < 5e-5
        and 0 < rmin['index'] < 23
        and abs(KD['ratio_against_cc66'][-1] - 9.515961) < 5e-6,
        'minimum %+.6f at k = %.5f, index %d of %d'
        % (rmin['value'], rmin['k'], rmin['index'], len(KD['ratio_against_cc66'])))
    arm('Ⓚ⓻ and the integral the question NAMED is the scalar it is: `49.718893` at this line`s '
        'node and `50.558362` at `cc66`s point, with no `k` index to give it',
        abs(KD['runs']['this line`s calibrated node']['kd2_peak'] - 49.7188927) < 5e-6
        and abs(KD['runs']['cc66`s own point']['kd2_peak'] - 50.5583618) < 5e-6,
        '%.6f and %.6f' % (KD['runs']['this line`s calibrated node']['kd2_peak'],
                           KD['runs']['cc66`s own point']['kd2_peak']))
    arm('Ⓚ⓼ and each of the two processes came back with the `Omega_m`, `H0` and `omega_b` it was '
        'asked for, so one process really did hold one point',
        all(abs(KD['runs'][l]['OM'] - KD['runs'][l]['asked']['OM']) == 0.0
            and abs(KD['runs'][l]['OMBH2'] - KD['runs'][l]['asked']['WB']) == 0.0
            for l in KD['runs']),
        '%d point(s), worst |dOM| 0' % len(KD['runs']))

    # ══ Ⓡ WHAT WAS READ ══════════════════════════════════════════════════════════════════════
    print('\nⓇ  WHAT THIS RECEIPT READ')
    tracked = subprocess.run(['git', 'ls-files', '--error-unmatch'] + sorted(set(READ)),
                             cwd=ROOT, capture_output=True, text=True)
    arm('Ⓡ⓵ every file this receipt read is TRACKED, so it runs where the suite runs it',
        tracked.returncode == 0, '%d file(s), none untracked' % len(set(READ)))
    for f in sorted(set(READ)):
        print('    %s' % f)
    arm('Ⓡ⓶ and `43` gates ran across the revision`s four modules with none failing, which is the '
        'figure the INDEX row prints',
        (PV['gates_ran'] + SH['gates_ran'] + UN['gates_ran'] + KD['gates_ran']) == 43
        and (PV['gates_failed'] + SH['gates_failed'] + UN['gates_failed']
             + KD['gates_failed']) == 0,
        '%d + %d + %d + %d = %d gate(s), %d failed'
        % (PV['gates_ran'], SH['gates_ran'], UN['gates_ran'], KD['gates_ran'],
           PV['gates_ran'] + SH['gates_ran'] + UN['gates_ran'] + KD['gates_ran'],
           PV['gates_failed'] + SH['gates_failed'] + UN['gates_failed'] + KD['gates_failed']))

    print('\n' + '=' * 100)
    print('  %d arm(s), %d failed' % (len(ARMS), len(FAILS)))
    for b in FAILS:
        print('    FAILED: %s' % b)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
