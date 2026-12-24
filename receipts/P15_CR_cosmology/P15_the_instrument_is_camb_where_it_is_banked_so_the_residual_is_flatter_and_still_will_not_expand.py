# -*- coding: utf-8 -*-
"""r8011+cc66 (62) -- THE INSTRUMENT IS CAMB WHERE IT IS BANKED, SO δ IS 59 TIMES FLATTER THAN THE
SPECTRUM AND STILL WILL NOT EXPAND: ITS OWN RESPONSE DRIFTS 2.6 TIMES ITS OWN SIZE IN Σ.

COMPUTES: nothing.  This receipt solves no Boltzmann system, expands nothing and forms no comparison
of its own.  It reads `r8011_cc66_*/delta.json`, `validation.json` and `bars.json`, which `_delta.py`,
`_val.py` and `_bars.py` wrote, and pins every figure the INDEX row and `FOR_66.md` print by
two-sided COMPARISON against those records.

SCOPE
  * does NOT read a limit, a crossing or a `Sigma_min`.  Item ③ of the order DID NOT RUN, because
    ⓪ᵇ's registered bar makes it conditional on ② accepting and neither reading accepts -- so four
    of the nine bars are recorded NOT MEASURED and no meV figure appears anywhere in this revision;
  * does NOT touch 60's modules.  `Model3`, `Model6`, `score_ttteee`, `lensing_like`, `distances`
    and `profile_likeforlike` were imported and called unchanged, and `r8002`'s own `_leg.py`
    assembled the leg into a gitignored `_legs/`;
  * does NOT re-word, soften or withdraw a registered bar.  `(a)` is refuted and its refutation is
    the headline; `(e)` is refuted on a conjunction it passes half of;
  * mints NO quote-pin key and writes NO row in `bank/PHIPHI_UNITS.tsv`.

** WHAT δ IS. **  `delta_b = A_inst * m_inst,b - A_camb * m_camb,b` on the 555 kept bins, each side
carrying `score_ttteee`'s own closed-form amplitude, so the difference is a SHAPE residual in data
units rather than the two conventions' overall scale.  On the lensing half both sides are absolute,
the instrument's by `model6.pp_model`'s own conversion with the instrument's own amplitude, halved
as `limits_nuhier._mod()` halves it.

** THE READING. **  At the banked lcdm centre δ is `0.1993` data sigmas at its worst bin and `1.912`
of chi2 -- so the instrument IS CAMB where it is banked, and the `25.75` of CMB-half chi2 the gap
costs at `Sum = 0.30` is the expansion and not the instrument's physics.  δ is flatter than the
spectrum by `59.9`, `55.7`, `65.2` and `327.7` on the four directions and by `58.7` in `Sum`.  And it
STILL will not expand: δ's own first-order response in `H0` is `0.0951` sigma at `Sum = 0` and moves
`0.2453` by `0.30` -- `2.58` times its own size -- which accounts for all but `0.027` of the absolute
reading's worst miss of `0.2722`.

    python3 receipts/P15_CR_cosmology/P15_the_instrument_is_camb_where_it_is_banked_so_the_residual_is_flatter_and_still_will_not_expand.py
"""
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
D11 = glob.glob(os.path.join(BW, 'r8011_cc66_*'))[0]
D08 = glob.glob(os.path.join(BW, 'r8008_60_*'))[0]

_ran, _failed = [], []


def _read(d, name):
    return json.load(io.open(os.path.join(d, name), encoding='utf-8'))


def arm(name, ok, got=None):
    _ran.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        _failed.append(name)
    return bool(ok)


def main():
    print(__doc__)
    print('=' * 104)
    D = _read(D11, 'delta.json')
    V = _read(D11, 'validation.json')
    B = _read(D11, 'bars.json')
    P, rows, ver = D['points'], V['rows'], V['verdict']
    bars = {b['bar']: b for b in B['bars']}
    flat = B['flatness']
    fr, ab = ver['fractional'], ver['absolute']
    fs = next(r['full_spectrum'] for r in rows if r['point'] == 'H0m_S030')
    drift = {d['key']: d for d in V['drift']}

    # ── Ⓐ WHAT WAS BUILT ──────────────────────────────────────────────────────────────────────
    arm('Ⓐ① ** THE 22 BANKED POINTS WERE MEASURED, ALL OF THEM **, on the 555 kept bins and the '
        'nine lensing bandpowers',
        len(P) == 22 and D['kept_bins'] == 555 and D['bandpowers'] == 9,
        '%d point(s), %d bins, %d bandpowers' % (len(P), D['kept_bins'], D['bandpowers']))
    arm('Ⓐ② ** AND THEY ARE THE SIX SUM NODES, THE EIGHT DIRECTIONS AT `Sum = 0` AND 60`s EIGHT '
        'RE-SOLVED AT `Sum = 0.30` **, each at its own physical parameters',
        sorted(v['where'] for v in P.values()).count('sum node') == 6
        and sorted(v['where'] for v in P.values()).count('direction at Sum = 0') == 8
        and sorted(v['where'] for v in P.values()).count(
            'direction re-solved at Sum = 0.30') == 8,
        '6 + 8 + 8')
    arm('Ⓐ③ ** AND NONE OF `(59)`s SOLVES COULD BE REUSED, because none of the 22 is one of its '
        'points **: its records sit at the PROFILER`s optimum at each sum, not at the banked centre',
        D['coincide_with_59'] == 0, '%d coincide' % D['coincide_with_59'])
    arm('Ⓐ④ ** THE LENSING HALF`s UNITS WERE RESOLVED ONCE, to the grid`s own declaration **',
        D['units'] == 'DECLARED_ABSOLUTE' and abs(D['amp_prim'] - 8.40428414e-10) <= 1e-18,
        '%s, amp_prim = %.9g' % (D['units'], D['amp_prim']))
    arm('Ⓐ⑤ ** AND THE REFERENCE`s OWN `tau` WAS USED, NOT A FITTED ONE **',
        abs(D['tau'] - 0.054) <= 5e-4, 'tau = %.3f' % D['tau'])

    # ── Ⓑ ① δ IS SMALL WHERE THE INSTRUMENT IS BANKED ─────────────────────────────────────────
    c = P['S000']
    arm('Ⓑ① ** δ AT THE BANKED lcdm CENTRE IS `0.1993` DATA SIGMAS AND `1.912` OF chi2 **, so the '
        'instrument IS CAMB where it is banked',
        abs(c['max_sigma'] - 0.1993) <= 5e-5 and abs(c['chi2_delta'] - 1.912) <= 5e-4,
        '%.4f sigma, chi2 %.3f' % (c['max_sigma'], c['chi2_delta']))
    arm('Ⓑ② ** AND NO BANKED POINT OF THE 22 EXCEEDS `0.4585` SIGMAS OR `9.871` OF chi2 **',
        abs(max(v['max_sigma'] for v in P.values()) - 0.4585) <= 5e-5
        and abs(max(v['chi2_delta'] for v in P.values()) - 9.871) <= 5e-4,
        'worst %.4f sigma, worst chi2 %.3f' % (max(v['max_sigma'] for v in P.values()),
                                               max(v['chi2_delta'] for v in P.values())))
    arm('Ⓑ③ ** WHICH REFUTES BAR (a) AS REGISTERED **, which required `> 1.0` sigma and `> 100` of '
        'chi2 at the centre',
        bars['a']['verdict'] == 'REFUTED' and c['max_sigma'] < 1.0 and c['chi2_delta'] < 100.0,
        bars['a']['verdict'])
    arm('Ⓑ④ ** AND THE WORST LENSING BANDPOWER MISS OVER THE 22 IS `1.6517` OF ITS OWN SIGMA **',
        abs(max(v['max_bp_sigma'] for v in P.values()) - 1.6517) <= 5e-5,
        '%.4f' % max(v['max_bp_sigma'] for v in P.values()))

    # ── Ⓒ THE FLATNESS, WHICH IS THE PREMISE ──────────────────────────────────────────────────
    fp = flat['parameters']
    arm('Ⓒ① ** δ IS FLATTER THAN THE SPECTRUM BY `59.9`, `55.7`, `65.2` AND `327.7` ON THE FOUR '
        'DIRECTIONS **, so bar (b) holds on 4 of 4 and not the 3 of 4 it asked',
        abs(fp['H0']['factor'] - 59.9) <= 0.05 and abs(fp['OM']['factor'] - 55.7) <= 0.05
        and abs(fp['WB']['factor'] - 65.2) <= 0.05 and abs(fp['NS']['factor'] - 327.7) <= 0.05
        and bars['b']['verdict'] == 'HELD',
        '%.1f %.1f %.1f %.1f' % (fp['H0']['factor'], fp['OM']['factor'],
                                 fp['WB']['factor'], fp['NS']['factor']))
    arm('Ⓒ② ** AND BY `58.7` IN `Sum` BETWEEN `0` AND `0.30` **: δ moves `0.0425` sigma where the '
        'spectrum moves `2.4922`, which is bar (c)',
        abs(flat['sum']['factor'] - 58.7) <= 0.05
        and abs(flat['sum']['delta'] - 0.0425) <= 5e-5
        and abs(flat['sum']['spectrum'] - 2.4922) <= 5e-5
        and bars['c']['verdict'] == 'HELD',
        '%.1f from %.4f against %.4f' % (flat['sum']['factor'], flat['sum']['delta'],
                                         flat['sum']['spectrum']))
    arm('Ⓒ③ ** AND δ`s OWN MOVE IN `H0` IS `0.1902` SIGMA WHERE THE SPECTRUM`s IS `11.3817` **',
        abs(fp['H0']['delta'] - 0.1902) <= 5e-5 and abs(fp['H0']['spectrum'] - 11.3817) <= 5e-5,
        '%.4f against %.4f' % (fp['H0']['delta'], fp['H0']['spectrum']))

    # ── Ⓓ ② DOES NOT ACCEPT, ON EITHER READING ────────────────────────────────────────────────
    arm('Ⓓ① ** THE FRACTIONAL READING -- THE ORDER`s LITERAL ONE -- IS A REJECT AT `17.2773` SIGMAS '
        'AND `437.258` OF chi2 **, because a fractional response divides by a δ that crosses zero',
        abs(fr['worst_max_sigma'] - 17.2773) <= 5e-5
        and abs(fr['worst_chi2'] - 437.258) <= 5e-4 and fr['call'] == 'REJECT',
        '%.4f sigma, chi2 %.3f, %s' % (fr['worst_max_sigma'], fr['worst_chi2'], fr['call']))
    arm('Ⓓ② ** AND IT IS WORSE THAN THE FULL SPECTRUM, `0.05` IN THE MAX NORM AND `0.09` IN chi2 **',
        abs(fr['worst_factor_sigma'] - 0.05) <= 5e-3
        and abs(fr['worst_factor_chi2'] - 0.09) <= 5e-3,
        '%.2f and %.2f' % (fr['worst_factor_sigma'], fr['worst_factor_chi2']))
    arm('Ⓓ③ ** THE ABSOLUTE READING MISSES ALL THREE ACCEPT CLAUSES: `0.2722` SIGMA AGAINST `0.10`, '
        '`2.260` OF chi2 AGAINST `1.0`, `0.1377` BANDPOWER SIGMA AGAINST `0.10` **',
        abs(ab['worst_max_sigma'] - 0.2722) <= 5e-5 and abs(ab['worst_chi2'] - 2.260) <= 5e-4
        and abs(ab['worst_bp_sigma'] - 0.1377) <= 5e-5 and ab['call'] == 'NEITHER',
        '%.4f / %.3f / %.4f, %s' % (ab['worst_max_sigma'], ab['worst_chi2'],
                                    ab['worst_bp_sigma'], ab['call']))
    arm('Ⓓ④ ** AND OF THE TWO "MUCH SMALLER" CLAUSES IT PASSES ONE: `16.53` IN chi2 AGAINST A BAR '
        'OF `10`, AND `3.29` IN THE MAX NORM AGAINST A BAR OF `5` **',
        abs(ab['worst_factor_chi2'] - 16.53) <= 5e-3
        and abs(ab['worst_factor_sigma'] - 3.29) <= 5e-3
        and ab['worst_factor_chi2'] >= 10.0 and ab['worst_factor_sigma'] < 5.0,
        '%.2f and %.2f' % (ab['worst_factor_chi2'], ab['worst_factor_sigma']))
    arm('Ⓓ⑤ ** THE FULL SPECTRUM`s OWN ERROR AT THE SAME POINT IS `0.8954` SIGMA AND `37.350` OF '
        'chi2 **, which is what both readings are measured against',
        abs(fs['max_sigma'] - 0.8954) <= 5e-5 and abs(fs['chi2'] - 37.350) <= 5e-4,
        '%.4f sigma, chi2 %.3f' % (fs['max_sigma'], fs['chi2']))
    arm('Ⓓ⑥ ** SO BARS (d) AND (e) ARE BOTH REFUTED, AND ③ DID NOT RUN **',
        bars['d']['verdict'] == 'REFUTED' and bars['e']['verdict'] == 'REFUTED'
        and not ab['accept'] and not fr['accept'],
        '(d) %s, (e) %s' % (bars['d']['verdict'], bars['e']['verdict']))

    # ── Ⓔ WHY IT MISSES ───────────────────────────────────────────────────────────────────────
    arm('Ⓔ① ** δ`s FIRST-ORDER RESPONSE IN `H0` IS `0.0951` SIGMA AND MOVES `0.2453` BY `Sum = 0.30` '
        '**, which is `2.58` times its own size',
        abs(drift['H0']['first_order_scale_sigma'] - 0.0951) <= 5e-5
        and abs(drift['H0']['first_order_drift_sigma'] - 0.2453) <= 5e-5
        and abs(drift['H0']['first_order_drift_sigma']
                / drift['H0']['first_order_scale_sigma'] - 2.58) <= 5e-3,
        '%.4f on %.4f, ratio %.2f' % (drift['H0']['first_order_drift_sigma'],
                                      drift['H0']['first_order_scale_sigma'],
                                      drift['H0']['first_order_drift_sigma']
                                      / drift['H0']['first_order_scale_sigma']))
    arm('Ⓔ② ** AND THAT DRIFT ACCOUNTS FOR ALL BUT `0.027` OF THE ABSOLUTE READING`s WORST MISS **',
        abs(ab['worst_max_sigma'] - V['worst_drift_sigma'] - 0.027) <= 5e-4
        and V['worst_drift_sigma'] >= 0.5 * ab['worst_max_sigma'],
        '%.4f - %.4f = %.4f' % (ab['worst_max_sigma'], V['worst_drift_sigma'],
                                ab['worst_max_sigma'] - V['worst_drift_sigma']))
    arm('Ⓔ③ ** WHILE THE SECOND-ORDER TERM DRIFTS `0.0671` ON `0.3976`, so the quadratic is NOT '
        'what is failing **',
        abs(drift['H0']['second_order_drift_sigma'] - 0.0671) <= 5e-5
        and abs(drift['H0']['second_order_scale_sigma'] - 0.3976) <= 5e-5,
        '%.4f on %.4f' % (drift['H0']['second_order_drift_sigma'],
                          drift['H0']['second_order_scale_sigma']))
    arm('Ⓔ④ ** AND EVERY DIRECTION DRIFTS BY MORE THAN ITS OWN RESPONSE **, `OM` `0.1241` on '
        '`0.0471`, `WB` `0.0517` on `0.0285`, `NS` `0.0068` on `0.0030`',
        all(drift[k]['first_order_drift_sigma'] > drift[k]['first_order_scale_sigma']
            for k in ('H0', 'OM', 'WB', 'NS'))
        and abs(drift['OM']['first_order_drift_sigma'] - 0.1241) <= 5e-5
        and abs(drift['OM']['first_order_scale_sigma'] - 0.0471) <= 5e-5
        and abs(drift['WB']['first_order_drift_sigma'] - 0.0517) <= 5e-5
        and abs(drift['WB']['first_order_scale_sigma'] - 0.0285) <= 5e-5
        and abs(drift['NS']['first_order_drift_sigma'] - 0.0068) <= 5e-5
        and abs(drift['NS']['first_order_scale_sigma'] - 0.0030) <= 5e-5,
        '4 of 4 drift past their own response')

    # ── Ⓕ THE REGISTER ────────────────────────────────────────────────────────────────────────
    arm('Ⓕ① ** THE NINE BARS ARE ADJUDICATED 2 HELD, 3 REFUTED, 4 NOT MEASURED **, the four because '
        '③ is conditional on an ACCEPT that did not come',
        B['held'] == 2 and B['refuted'] == 3 and B['not_measured'] == 4 and len(B['bars']) == 9,
        '%d / %d / %d of %d' % (B['held'], B['refuted'], B['not_measured'], len(B['bars'])))
    arm('Ⓕ② ** AND NOT ONE BAR WAS RE-WORDED **: (b) and (c) HELD, (a), (d) and (e) REFUTED, '
        '(f) through (i) NOT MEASURED',
        [bars[k]['verdict'] for k in 'abcdefghi']
        == ['REFUTED', 'HELD', 'HELD', 'REFUTED', 'REFUTED',
            'NOT MEASURED', 'NOT MEASURED', 'NOT MEASURED', 'NOT MEASURED'],
        ' '.join('%s=%s' % (k, bars[k]['verdict'][0]) for k in 'abcdefghi'))
    arm('Ⓕ③ ** AND NO meV FIGURE IS CLAIMED ANYWHERE IN THIS REVISION **, because the limit was '
        'never read',
        all('crossing' not in k and 'meV' not in k for v in P.values() for k in v),
        'no crossing key in any of the 22 records')

    # ── Ⓖ THE BAR ITSELF, AS REGISTERED ───────────────────────────────────────────────────────
    bar = V['bar']
    arm('Ⓖ① ** THE BAR THE VERDICT IS READ AGAINST IS `PREDICTION.md`s OWN **: accept `0.10` sigma, '
        '`1.0` of chi2, `0.10` bandpower sigma; reject `0.30` and `9.0`; factors `5` and `10`',
        abs(bar['accept_sigma'] - 0.10) <= 5e-4 and abs(bar['accept_chi2'] - 1.0) <= 5e-4
        and abs(bar['accept_bp'] - 0.10) <= 5e-4 and abs(bar['reject_sigma'] - 0.30) <= 5e-4
        and abs(bar['reject_chi2'] - 9.0) <= 5e-4 and abs(bar['factor_sigma'] - 5.0) <= 5e-4
        and abs(bar['factor_chi2'] - 10.0) <= 5e-4,
        'as registered')
    arm('Ⓖ② ** AND 60`s `r8008` IS CITED, NOT RE-DERIVED **: its remedy record is the file 60 wrote',
        os.path.exists(os.path.join(D08, 'remedy.json'))
        and os.path.exists(os.path.join(D08, 'box.json')),
        'remedy.json and box.json both present')

    print('\n  %d arm(s) ran, %d failed' % (len(_ran), len(_failed)))
    if _failed:
        print('  ⛔ FAILED: %s' % '; '.join(_failed))
        raise SystemExit(1)
    print('  ⇒ every arm green: the instrument is CAMB where it is banked, the residual is two '
          'orders flatter than the spectrum, and it still will not expand because its own response '
          'is almost all drift.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
