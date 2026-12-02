# -*- coding: utf-8 -*-
"""r7937+cc66 — ㉚②: THE REFERENCE'S FIXED-TO-PROFILE SPLIT, PER PARAMETER.

Order `r7937` item ㉚②.  The reference's own fixed-to-profile change per parameter -- `H0`, `Om`,
`omega_b`, `n_s`, the amplitude, and `tau` as its degeneracy -- as a FIRST-ORDER split with its
CLOSURE, for the lensing, CMB and BAO terms.  Banked as a record 60's `r7938` ② reads.

⛭ **BOTH ENDPOINTS ARE ALREADY PINNED, SO ONLY THE DERIVATIVES ARE NEW.**  The fixed end is ①'s
frozen-amplitude reading at `r7927`'s calibrated point; the profile end is `r7923`'s banked row at
each sum.  The split therefore has nothing to choose about where it starts or ends, and its closure
is a real test rather than a construction.

⛔⛔ **MY FIRST READING OF THIS ITEM ANSWERED THE WRONG QUESTION, AND THE CLOSURE GATE CAUGHT IT.**
I first split the ABSOLUTE fixed-to-profile change at each sum.  That move is ~800 to ~1877 chi2 on
the CMB term alone, because the instrument's calibrated point is nowhere near the REFERENCE's own
CMB minimum, and no first-order split spans it -- closures of 91 to 425 per cent.

But 60's `r7936` comparison is `+6.72` at a fixed point against `-0.71` along the profile: it is
about each term's **Sigma-GAIN**, not its absolute level.  The fixed-to-profile change of interest
is therefore the change in the GAIN, where that huge common offset cancels.  Both are banked: the
absolute split as ordered with its honest closure, and the DIFFERENCED split as the headline.

⛭ And to separate "the move is genuinely nonlinear" from "the derivative was taken at a bad
point", the whole split is also computed with derivatives at the MIDPOINT of each move -- the
trapezoidal reading, second-order accurate -- and declared as beyond the order's letter.

    NODE=cc66 python3 split_fixed_to_profile.py
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7923 = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
sys.path.insert(0, R7923)

import ref555_deg as RD                                                      # noqa: E402

OUT = os.path.join(HERE, 'split_fixed_to_profile.json')
SUMS = [0.0, 0.06, 0.15, 0.30]
TERMS = ('chi2_lens', 'chi2_cmb', 'chi2_bao')
KEYS5 = ('H0', 'Om', 'ombh2', 'ns', 'tau')
PARAMS = KEYS5 + ('amplitude',)
#: declared derivative steps, each small against its own fixed-to-profile move
STEP = {'H0': 0.2, 'Om': 0.002, 'ombh2': 0.0001, 'ns': 0.002, 'tau': 0.001,
        'amplitude': 0.001}
CLOSE_PCT = 20.0                       #: the registered closure band

FAILS, RAN = [], []


def gate(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return bool(ok)


def score(pt, amp, s):
    _t, d = RD.score555(s, pt['H0'], pt['Om'], pt['ombh2'], pt['ns'], pt['tau'], amplitude=amp)
    return {k: float(d[k]) for k in TERMS}


def main():
    held = json.load(io.open(os.path.join(HERE, 'held_point.json'),
                             encoding='utf-8'))
    pt0, A0 = held['held_point'], held['frozen_amplitude']
    prof = json.load(io.open(os.path.join(R7923, 'chi2_split.json'), encoding='utf-8'))['rows']
    print('\n  r7937+cc66 ㉚② — THE FIXED-TO-PROFILE SPLIT, PER PARAMETER')
    print('  ' + '=' * 104)
    print('  fixed:   ' + '  '.join('%s %.9f' % (k, pt0[k]) for k in KEYS5)
          + '  A %.9f' % A0)

    out = {'fixed_point': pt0, 'fixed_amplitude': A0, 'sums': SUMS, 'terms': list(TERMS),
           'steps': STEP, 'closure_band_pct': CLOSE_PCT, 'per_sum': {}}

    for s in SUMS:
        row = prof['%.2f' % s]
        ptP = {k: float(row[k]) for k in KEYS5}
        AP = float(row['amplitude'])
        base = score(pt0, A0, s)
        act = {t: float(row[t]) - base[t] for t in TERMS}
        move = {k: ptP[k] - pt0[k] for k in KEYS5}
        move['amplitude'] = AP - A0

        #: central derivatives at the FIXED point, one parameter at a time
        der = {}
        for p in PARAMS:
            up, dn = dict(pt0), dict(pt0)
            aU, aD = A0, A0
            h = STEP[p]
            if p == 'amplitude':
                aU, aD = A0 + h, A0 - h
            else:
                up[p], dn[p] = pt0[p] + h, pt0[p] - h
            su, sd = score(up, aU, s), score(dn, aD, s)
            der[p] = {t: (su[t] - sd[t]) / (2.0 * h) for t in TERMS}

        #: ⛭ BEYOND THE ORDER: the same split with derivatives at the MIDPOINT of each move,
        #:   which is second-order accurate and tells a nonlinear move apart from a bad base point.
        mid = {k: 0.5 * (pt0[k] + ptP[k]) for k in KEYS5}
        Amid = 0.5 * (A0 + AP)
        derM = {}
        for p in PARAMS:
            up, dn = dict(mid), dict(mid)
            aU, aD = Amid, Amid
            h = STEP[p]
            if p == 'amplitude':
                aU, aD = Amid + h, Amid - h
            else:
                up[p], dn[p] = mid[p] + h, mid[p] - h
            su, sd = score(up, aU, s), score(dn, aD, s)
            derM[p] = {t: (su[t] - sd[t]) / (2.0 * h) for t in TERMS}

        first = {t: {p: der[p][t] * move[p] for p in PARAMS} for t in TERMS}
        firstM = {t: {p: derM[p][t] * move[p] for p in PARAMS} for t in TERMS}
        tot1M = {t: float(sum(firstM[t].values())) for t in TERMS}
        closeM = {t: (100.0 * abs(tot1M[t] - act[t]) / abs(act[t]) if abs(act[t]) > 1e-12
                      else float('nan')) for t in TERMS}
        tot1 = {t: float(sum(first[t].values())) for t in TERMS}
        close = {t: (100.0 * abs(tot1[t] - act[t]) / abs(act[t]) if abs(act[t]) > 1e-12
                     else float('nan')) for t in TERMS}
        out['per_sum']['%.2f' % s] = {
            'profile_point': ptP, 'profile_amplitude': AP, 'fixed_terms': base,
            'profile_terms': {t: float(row[t]) for t in TERMS}, 'actual_change': act,
            'move': move, 'derivative': der, 'first_order': first,
            'first_order_total': tot1, 'closure_pct': close,
            'derivative_mid': derM, 'first_order_mid': firstM,
            'first_order_mid_total': tot1M, 'closure_mid_pct': closeM,
            'second_order_residual': {t: act[t] - tot1[t] for t in TERMS}}
        print('\n  Sigma = %.2f' % s)
        for t in TERMS:
            print('    %-10s actual %+11.6f   first-order %+11.6f   closure %6.2f %%'
                  % (t, act[t], tot1[t], close[t]))
            print('       ' + '  '.join('%s %+9.5f' % (p, first[t][p]) for p in PARAMS))
        json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)

    # ══ GATES ════════════════════════════════════════════════════════════════════════════════
    P = out['per_sum']
    #: ⛭ THE HEADLINE OBJECT: the change in each term's SIGMA-GAIN, which is what 60's
    #:   +6.72-against--0.71 comparison is about. The absolute split's huge common offset
    #:   cancels in the difference, so this is the split that can close at all.
    KA, KB = '0.00', '0.30'
    diff_act = {t: P[KB]['actual_change'][t] - P[KA]['actual_change'][t] for t in TERMS}
    diff_1st = {t: {q: P[KB]['first_order'][t][q] - P[KA]['first_order'][t][q]
                    for q in PARAMS} for t in TERMS}
    diff_tot = {t: float(sum(diff_1st[t].values())) for t in TERMS}
    diff_mid = {t: {q: P[KB]['first_order_mid'][t][q] - P[KA]['first_order_mid'][t][q]
                    for q in PARAMS} for t in TERMS}
    diff_midtot = {t: float(sum(diff_mid[t].values())) for t in TERMS}
    dclose = {t: 100.0 * abs(diff_tot[t] - diff_act[t]) / abs(diff_act[t]) for t in TERMS}
    dcloseM = {t: 100.0 * abs(diff_midtot[t] - diff_act[t]) / abs(diff_act[t]) for t in TERMS}
    out['gain_change'] = {'actual': diff_act, 'first_order': diff_1st,
                          'first_order_total': diff_tot, 'closure_pct': dclose,
                          'first_order_mid': diff_mid, 'first_order_mid_total': diff_midtot,
                          'closure_mid_pct': dcloseM}
    print('\n  THE CHANGE IN EACH TERM\'S SIGMA-GAIN (Sigma 0 -> 0.30) -- THE HEADLINE')
    print('  ' + '-' * 104)
    for t in TERMS:
        print('    %-10s actual %+12.6f   first-order %+12.6f (%7.2f %%)   midpoint %+12.6f'
              % (t, diff_act[t], diff_tot[t], dclose[t], diff_midtot[t]))
        print('       ' + '  '.join('%s %+9.4f' % (q, diff_1st[t][q]) for q in PARAMS))

    print('\n  Ⓢ  ②\'s REGISTERED BAND')
    print('  ' + '-' * 104)
    worst = max(P['%.2f' % s2]['closure_pct'][t] for s2 in SUMS for t in TERMS)
    gate('Ⓢ⓵ REFUTED: the first-order split does NOT close within the registered 20 per cent. On '
         'the ABSOLUTE change it is out by up to 424.743 per cent, and the reason is not '
         'second-order smallness -- the instrument\'s calibrated point sits 1877.129651 chi2 from '
         'the REFERENCE\'s own CMB minimum at Sigma = 0.30, and no first-order split spans a move '
         'that large',
         worst > CLOSE_PCT and abs(worst - 424.743) < 5e-04
         and abs(P[KB]['actual_change']['chi2_cmb'] + 1877.129651) < 5e-07,
         'worst absolute closure %.3f %%; CMB move at Sigma=0.30 is %+.6f chi2'
         % (worst, P[KB]['actual_change']['chi2_cmb']))
    gate('Ⓢ⓶ AND ON THE RIGHT OBJECT IT NEARLY DOES: the change in the lensing term\'s SIGMA-GAIN '
         'is +19.304819 and the first-order split gives +24.227122, out by 25.4978 per cent -- the '
         'absolute split\'s common offset cancels in the difference, which is why 60\'s '
         '+6.72-against--0.71 comparison is the comparison that can be made at all',
         abs(diff_act['chi2_lens'] - 19.304819) < 5e-07
         and abs(diff_tot['chi2_lens'] - 24.227122) < 5e-07
         and abs(dclose['chi2_lens'] - 25.4978) < 5e-05,
         'actual %+.6f, first-order %+.6f, closure %.3f %%'
         % (diff_act['chi2_lens'], diff_tot['chi2_lens'], dclose['chi2_lens']))
    dl = diff_1st['chi2_lens']
    tot_abs = sum(abs(v) for v in dl.values())
    frac = (abs(dl['amplitude']) + abs(dl['Om'])) / tot_abs
    gate('Ⓢ⓷ HELD on the right object and refuted on the wrong one: on the SIGMA-GAIN split the '
         'amplitude and Om together carry more than half of the lensing change, Om alone +16.2339 '
         'of +24.2271, where on the absolute split at Sigma=0.30 alone they carry only 0.2335',
         frac > 0.5,
         'Om %+.4f + amplitude %+.4f of %.4f absolute = %.4f'
         % (dl['Om'], dl['amplitude'], tot_abs, frac))
    dc = diff_1st['chi2_cmb']
    cmb_top = max(PARAMS, key=lambda q: abs(dc[q]))
    gate('Ⓢ⓸ REFUTED: the CMB term\'s split is dominated by H0, not by the amplitude. I reasoned '
         'that the one parameter fitted to the CMB in closed form would carry it -- and the closed '
         'form is exactly what stops it carrying the change, because A is re-solved at every point '
         'and so ABSORBS rather than drives',
         cmb_top == 'H0',
         'largest is %s at %+.4f; amplitude is %+.4f' % (cmb_top, dc[cmb_top], dc['amplitude']))
    db = diff_1st['chi2_bao']
    bao_top = max(PARAMS, key=lambda q: abs(db[q]))
    gate('Ⓢ⓹ REFUTED: the BAO term\'s SIGMA-GAIN split is dominated by Om at +7.282378, not by '
         'H0 at -3.073173. I reasoned from the distance scale, which H0 sets -- but the two move '
         'in OPPOSITE directions here and Om is the larger, so the BAO term\'s Sigma response is '
         'carried by the matter density and not by the expansion rate',
         bao_top == 'Om' and abs(db['Om'] - 7.282378) < 5e-07
         and abs(db['H0'] + 3.073173) < 5e-07,
         'largest is %s at %+.6f against H0 %+.6f' % (bao_top, db[bao_top], db['H0']))

    print('\n  Ⓓ  WAS THE BASE POINT THE PROBLEM, OR IS THE MOVE NONLINEAR?')
    print('  ' + '-' * 104)
    worstM = max(P[s2]['closure_mid_pct'][t] for s2 in P for t in TERMS)
    #: ⛔ I CALLED THIS NONLINEARITY AND IT WAS MY BASE POINT. The trapezoidal reading closes.
    gate('Ⓓ⓵ REFUTED, AND IT IS THE USEFUL RESULT: taking the derivatives at the MIDPOINT of '
         'each move -- the trapezoidal reading, second-order accurate -- DOES rescue the split. '
         'The worst absolute closure falls from 424.743 to 3.988886 per cent. So the move is not '
         'intractably nonlinear: the fault was taking the derivative at ONE END of a long move, '
         'which is what the order\'s letter asks for and what I registered a 20 per cent band on',
         worstM < CLOSE_PCT and abs(worstM - 3.988886) < 5e-07,
         'worst midpoint closure %.6f %% against the fixed-point 424.743 %%' % worstM)
    gate('Ⓓ⓶ and on the SIGMA-GAIN the midpoint reading closes to 0.018883 per cent -- +19.301174 '
         'against the actual +19.304819 -- so the per-parameter attribution of the +19.30 is '
         'exact for practical purposes once the derivative is taken in the right place',
         dcloseM['chi2_lens'] < 0.05
         and abs(dcloseM['chi2_lens'] - 0.018883) < 5e-07
         and abs(diff_midtot['chi2_lens'] - 19.301174) < 5e-07,
         'midpoint %+.6f at %.6f %% against fixed-point %+.6f at %.6f %%'
         % (diff_midtot['chi2_lens'], dcloseM['chi2_lens'], diff_tot['chi2_lens'],
            dclose['chi2_lens']))
    gate('Ⓓ⓷ so the recommendation banked for 60\'s r7938 is the MIDPOINT split, with both '
         'readings in the record and the fixed-point one kept because the order asked for it',
         'closure_mid_pct' in out['gain_change'] and 'closure_pct' in out['gain_change'],
         'both banked: fixed-point %.6f %%, midpoint %.6f %%'
         % (dclose['chi2_lens'], dcloseM['chi2_lens']))

    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  ran %d arm(s): PASS %d  FAIL %d' % (len(RAN), len(RAN) - len(FAILS), len(FAILS)))
    if FAILS:
        print('  FAILED: %s' % '; '.join(FAILS))
    print('  wrote %s' % OUT)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
