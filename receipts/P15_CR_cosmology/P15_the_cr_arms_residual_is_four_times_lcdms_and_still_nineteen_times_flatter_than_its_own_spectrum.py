# -*- coding: utf-8 -*-
"""r8013+cc66 (63) -- THE CR ARM'S RESIDUAL IS FOUR TIMES LCDM's AND STILL NINETEEN TIMES FLATTER
THAN ITS OWN SPECTRUM, SO THE DIRECTIONS ARE THE CHEAP AXIS AND Σ IS THE DEAR ONE.

COMPUTES: nothing.  This receipt solves no Boltzmann system, interpolates nothing and forms no
comparison of its own.  It reads `r8013_cc66_*/delta_cr.json`, `flatness_cr.json`, `loo_cr.json` and
`bars_cr.json`, which `_dcr.py`, `_flat.py`, `_loo.py` and `_bars.py` wrote, and pins every figure
the INDEX row and `FOR_66.md` print by two-sided COMPARISON against those records.

SCOPE
  * does NOT read a limit, a crossing or a `Sigma_min` on the CR arm or anywhere else.  Order
    `r8013` says so explicitly, and NO meV figure appears anywhere in this revision;
  * does NOT carry ② of the order.  60's `cr` directions at `Sum = 0.30` landed at `r8015` and ②
    is reported by its OWN receipt beside this one; bars `(h)` and `(i)` stay NOT MEASURED, because
    that bank sits at a different `DNEFF` from the `Sum = 0` stencil -- never inferred from `lcdm`'s
    `2.58`, which `(62)` ④ already said could not be inherited;
  * does NOT touch 60's modules.  `Model3`, `Model6`, `score_ttteee`, `lensing_like` and
    `profile_likeforlike` were imported and called unchanged, and the grid is `r8002`'s own
    gitignored assembled leg;
  * does NOT re-word, soften or withdraw a registered bar.  SIX of the ten are refuted and every
    one of the six was this seat's own expectation that δ_cr would be large and rough;
  * treats the leave-one-out reading as a DIAGNOSTIC: no registered bar rests on it, and it is not
    ②, because it validates the `Sum` axis and not the directions;
  * mints NO quote-pin key and writes NO row in `bank/PHIPHI_UNITS.tsv`.

** WHAT δ_cr IS. **  `delta_b = A_cr * m_cr,b - A_camb * m_camb,b` on the 555 kept bins, each side
carrying `score_ttteee`'s own closed-form amplitude.  CAMB is solved at the `cr` point's OWN physical
parameters -- `refit.CENTRE` plus the offsets in `refit.STEP` -- so the comparison is the arm's
physics against LCDM's at the same numbers.  On the lensing half both sides are absolute, the arm's
by `model6.pp_model`'s own conversion with `amp_prim = 9.764232106803493e-10`, halved as
`limits_nuhier._mod()` halves it.  `Sm06` and `Sm12` are excluded because they are NEGATIVE sums and
CAMB 2.0.4 has no negative `mnu`, which leaves FOURTEEN points and not sixteen.

** THE READING. **  At the `cr` centre δ_cr is `0.8471` data sigmas at its worst bin and `53.496` of
chi2 -- `4.25` and `28.0` times `lcdm`'s, so the arm IS distinguishable from CAMB-LCDM, and not by
the margin bars `(a)` and `(b)` registered.  Every one of the fourteen exceeds `lcdm`'s worst of
twenty-two.  And δ_cr is still flatter than the `cr` spectrum by `20.39`, `18.64`, `30.04` and
`72.67` on the four directions and by `42.95` in `Sum`: it carries at most `5.4` per cent of any one
direction's response.  On the `Sum` axis, held out of sample, the factor falls BELOW ONE -- δ_cr is
two to eight times harder to interpolate in `Sum` than the full spectrum.  ** On `cr` the weak axis
is `Sum`; on `lcdm` it was the directions' drift. **

    python3 receipts/P15_CR_cosmology/P15_the_cr_arms_residual_is_four_times_lcdms_and_still_nineteen_times_flatter_than_its_own_spectrum.py
"""
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
D13 = glob.glob(os.path.join(BW, 'r8013_cc66_*'))[0]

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
    D = _read(D13, 'delta_cr.json')
    F = _read(D13, 'flatness_cr.json')
    L = _read(D13, 'loo_cr.json')
    B = _read(D13, 'bars_cr.json')
    P, S, FD = D['points'], F['size'], F['directions']
    C = S['centre']

    # ── Ⓐ  THE SET MEASURED, AND WHY IT IS FOURTEEN ──────────────────────────────────────────────
    print('\nⒶ  THE FOURTEEN POINTS, AND THE TWO THAT CANNOT EXIST')
    arm('Ⓐ① the arm is cr and the kept set is the banked ladder\'s 555 of 613',
        D['arm'] == 'cr' and D['kept_bins'] == 555 and D['bandpowers'] == 9,
        'arm %s, %d kept bins, %d bandpowers' % (D['arm'], D['kept_bins'], D['bandpowers']))
    _reg = [t for t in ('S000', 'S006', 'S015', 'S030', 'S045', 'S060')] \
        + ['%s%s' % (k, g) for k in ('H0', 'OM', 'WB', 'NS') for g in ('p', 'm')]
    arm('Ⓐ② FOURTEEN registered points measured, not sixteen -- the rest are 60\'s r8014 bank',
        len(_reg) == 14 and all(t in P for t in _reg)
        and all(t in _reg or t.endswith('_S030') for t in P),
        '%d registered of %d in the record' % (len(_reg), len(P)))
    ex = {e['tag']: e for e in D['excluded']}
    arm('Ⓐ③ and the two excluded are the NEGATIVE sums, named with their reason',
        set(ex) == {'Sm06', 'Sm12'}
        and all(ex[t]['sum'] < 0 and 'negative' in ex[t]['why'] for t in ex),
        '; '.join('%s at %+.2f' % (t, ex[t]['sum']) for t in sorted(ex)))
    arm('Ⓐ④ the cr centre is refit.CENTRE and NOT the lcdm centre',
        abs(D['centre']['H0'] - 68.570730) <= 5.0e-7
        and abs(D['centre']['OM'] - 0.291246) <= 5.0e-7
        and abs(D['centre']['WB'] - 0.021643) <= 5.0e-7
        and abs(D['centre']['NS'] - 1.015066) <= 5.0e-7,
        'H0 %.6f, Om %.6f, wb %.6f, ns %.6f' % (D['centre']['H0'], D['centre']['OM'],
                                               D['centre']['WB'], D['centre']['NS']))
    arm('Ⓐ⑤ amp_prim is cr\'s 9.764232106803493e-10 and the units are DECLARED_ABSOLUTE',
        abs(D['amp_prim'] - 9.764232106803493e-10) <= 1e-22
        and D['units'] == 'DECLARED_ABSOLUTE',
        'amp_prim %.9e, %s' % (D['amp_prim'], D['units']))
    arm('Ⓐ⑥ tau is profile_likeforlike.X0[4] on both sides of the difference',
        abs(D['tau'] - 0.054) <= 5.0e-4, 'tau = %.3f' % D['tau'])
    arm('Ⓐ⑦ the six sum nodes and the eight directions at Sum = 0 are all present',
        all(k in P for k in ('S000', 'S006', 'S015', 'S030', 'S045', 'S060'))
        and all('%s%s' % (k, s) in P for k in ('H0', 'OM', 'WB', 'NS') for s in ('p', 'm')),
        '%d keys in the record' % sum(1 for k in P))
    arm('Ⓐ⑧ and 60\'s cr Sum = 0.30 bank is recorded BY NAME now that r8014 has landed',
        D['cr_S030_bank'] is not None and 'cr' in D['cr_S030_bank']
        and 'S030' in D['cr_S030_bank'],
        'cr_S030_bank = %s' % D['cr_S030_bank'])

    # ── Ⓑ  ① -- THE SIZE OF δ_cr ─────────────────────────────────────────────────────────────────
    print('\nⒷ  ① THE SIZE OF δ_cr AT THE CENTRE AND AT THE WORST POINT')
    arm('Ⓑ① at the cr centre max|δ|/σ = 0.8471',
        abs(C['max_sigma'] - 0.8471) <= 5.0e-5, '%.4f' % C['max_sigma'])
    arm('Ⓑ② and chi2(δ) = 53.496 over the 555 bins, no amplitude refit',
        abs(C['chi2'] - 53.496) <= 5.0e-4, '%.3f' % C['chi2'])
    arm('Ⓑ③ which is 4.25 times lcdm\'s 0.1993 and 28.0 times its 1.912',
        abs(C['max_sigma'] / 0.1993 - 4.25) <= 5.0e-3
        and abs(C['chi2'] / 1.912 - 28.0) <= 5.0e-2,
        '%.2fx and %.1fx' % (C['max_sigma'] / 0.1993, C['chi2'] / 1.912))
    arm('Ⓑ④ the worst of the fourteen is 0.9855 σ at H0p and 68.430 of chi2, also at H0p',
        abs(S['worst_sigma']['value'] - 0.9855) <= 5.0e-5
        and S['worst_sigma']['key'] == 'H0p'
        and abs(S['worst_chi2']['value'] - 68.430) <= 5.0e-4
        and S['worst_chi2']['key'] == 'H0p',
        '%.4f and %.3f at %s' % (S['worst_sigma']['value'], S['worst_chi2']['value'],
                                 S['worst_sigma']['key']))
    arm('Ⓑ⑤ and the SMALLEST of the fourteen, 0.7959 σ, still exceeds lcdm\'s WORST of 0.4585',
        abs(S['min_sigma'] - 0.7959) <= 5.0e-5 and S['min_sigma'] > 0.4585,
        '%.4f against 0.4585' % S['min_sigma'])
    arm('Ⓑ⑥ the lensing half at the centre is 0.3336 bandpower σ -- SMALLER than lcdm\'s 0.5750',
        abs(C['bp_sigma'] - 0.3336) <= 5.0e-5 and C['bp_sigma'] < 0.5750,
        '%.4f against lcdm\'s 0.5750' % C['bp_sigma'])
    arm('Ⓑ⑦ and its worst over the fourteen is 1.2071 at NSm',
        abs(S['worst_bp']['value'] - 1.2071) <= 5.0e-5 and S['worst_bp']['key'] == 'NSm',
        '%.4f at %s' % (S['worst_bp']['value'], S['worst_bp']['key']))

    # ── Ⓒ  ① -- THE RATIO READING, REPORTED AND NOT SET ASIDE ────────────────────────────────────
    print('\nⒸ  ① THE ORDER\'S RATIO READING, WITH THE BINS A RATIO CANNOT SPEAK FOR COUNTED')
    R0 = P['S000']['ratio_cmb']
    arm('Ⓒ① at the centre the per-bin ratio runs 0.697374 .. 1.404166',
        abs(R0['lo'] - 0.697374) <= 5.0e-7 and abs(R0['hi'] - 1.404166) <= 5.0e-7,
        '%.6f .. %.6f' % (R0['lo'], R0['hi']))
    arm('Ⓒ② with median 0.996706 over 524 usable bins',
        abs(R0['median'] - 0.996706) <= 5.0e-7 and R0['n_usable'] == 524,
        'median %.6f over %d bins' % (R0['median'], R0['n_usable']))
    arm('Ⓒ③ and 31 bins within one data sigma of zero, COUNTED and not averaged in',
        R0['n_near_zero'] == 31 and R0['n_usable'] + R0['n_near_zero'] == D['kept_bins'],
        '%d near zero, %d + %d = %d' % (R0['n_near_zero'], R0['n_usable'], R0['n_near_zero'],
                                        R0['n_usable'] + R0['n_near_zero']))
    arm('Ⓒ④ the worst departure from unity over the fourteen is 0.5374',
        abs(F['worst_ratio_dev'] - 0.5374) <= 5.0e-5, '%.4f' % F['worst_ratio_dev'])

    # ── Ⓓ  ①ᵇ -- FLATNESS, THE MEASUREMENT THE RECOMMENDATION TURNS ON ──────────────────────────
    print('\nⒹ  ①ᵇ FLATNESS AGAINST THE cr SPECTRUM, BESIDE lcdm\'s OWN FACTORS')
    arm('Ⓓ① H0: δ_cr moves 0.5696 σ where the cr spectrum moves 11.6116 -- a factor of 20.39',
        abs(FD['H0']['delta'] - 0.5696) <= 5.0e-5
        and abs(FD['H0']['spectrum'] - 11.6116) <= 5.0e-5
        and abs(FD['H0']['factor'] - 20.39) <= 5.0e-3,
        '%.4f, %.4f, %.2f (lcdm 59.9)' % (FD['H0']['delta'], FD['H0']['spectrum'],
                                          FD['H0']['factor']))
    arm('Ⓓ② Om: 0.3137 and 5.8479 -- a factor of 18.64, the smallest of the four',
        abs(FD['OM']['delta'] - 0.3137) <= 5.0e-5
        and abs(FD['OM']['spectrum'] - 5.8479) <= 5.0e-5
        and abs(FD['OM']['factor'] - 18.64) <= 5.0e-3,
        '%.4f, %.4f, %.2f (lcdm 55.7)' % (FD['OM']['delta'], FD['OM']['spectrum'],
                                          FD['OM']['factor']))
    arm('Ⓓ③ wb: a factor of 30.04, and ns: 72.67',
        abs(FD['WB']['factor'] - 30.04) <= 5.0e-3 and abs(FD['NS']['factor'] - 72.67) <= 5.0e-3,
        '%.2f (lcdm 65.2) and %.2f (lcdm 327.7)' % (FD['WB']['factor'], FD['NS']['factor']))
    arm('Ⓓ④ in Sum, 0 to 0.30: δ_cr moves 0.0582 σ where the spectrum moves 2.4996 -- 42.95',
        abs(F['sum']['delta'] - 0.0582) <= 5.0e-5
        and abs(F['sum']['spectrum'] - 2.4996) <= 5.0e-5
        and abs(F['sum']['factor'] - 42.95) <= 5.0e-3,
        '%.4f, %.4f, %.2f (lcdm 58.7)' % (F['sum']['delta'], F['sum']['spectrum'],
                                          F['sum']['factor']))
    arm('Ⓓ⑤ so the SMALLEST factor is 18.64 and δ_cr carries at most 5.4 per cent of any one '
        'direction\'s response',
        abs(B['flatness']['min_factor'] - 18.64) <= 5.0e-3
        and B['flatness']['min_key'] == 'OM'
        and abs(100.0 / B['flatness']['min_factor'] - 5.4) <= 5.0e-2,
        'min %.2f on %s, %.1f per cent' % (B['flatness']['min_factor'], B['flatness']['min_key'],
                                           100.0 / B['flatness']['min_factor']))
    arm('Ⓓ⑥ EVERY ONE of the five factors clears 10, which is what refutes (e), (f) and (g)',
        min(list(B['flatness']['parameters'].values()) + [B['flatness']['sum']]) > 10.0,
        'the minimum over the five is %.2f'
        % min(list(B['flatness']['parameters'].values()) + [B['flatness']['sum']]))
    arm('Ⓓ⑦ and δ_cr is 2.9 to 4.5 times LESS flat than lcdm\'s δ, so nothing was inherited',
        abs(59.9 / FD['H0']['factor'] - 2.94) <= 5.0e-3
        and abs(327.7 / FD['NS']['factor'] - 4.51) <= 5.0e-3,
        'H0 %.2fx and NS %.2fx less flat' % (59.9 / FD['H0']['factor'],
                                             327.7 / FD['NS']['factor']))

    # ── Ⓔ  ②ᵇ -- THE Σ AXIS, OUT OF SAMPLE, AS A DIAGNOSTIC ─────────────────────────────────────
    print('\nⒺ  ②ᵇ THE Σ AXIS HELD OUT OF ITS OWN SPLINE -- A DIAGNOSTIC, NOT ②')
    arm('Ⓔ① the file says so itself: diagnostic, and no registered bar rests on it',
        L['diagnostic'] is True and L['registered_bar'] is False,
        'diagnostic %s, registered_bar %s' % (L['diagnostic'], L['registered_bar']))
    nd = {r['node']: r for r in L['nodes']}
    arm('Ⓔ② six nodes held out, the two endpoints marked EXTRAPOLATION and the four interior '
        'INTERPOLATION',
        len(nd) == 6 and nd['S000']['kind'] == 'extrapolation'
        and nd['S060']['kind'] == 'extrapolation'
        and all(nd[k]['kind'] == 'interpolation' for k in ('S006', 'S015', 'S030', 'S045')),
        '%d nodes, 2 extrapolations and 4 interpolations' % len(nd))
    arm('Ⓔ③ the worst interior node misses 0.1085 σ and 0.716 of chi2, at S045',
        abs(L['worst_interior']['max_sigma'] - 0.1085) <= 5.0e-5
        and abs(L['worst_interior']['chi2'] - 0.716) <= 5.0e-4
        and L['worst_interior']['at_sigma'] == 'S045',
        '%.4f σ and %.3f chi2 at %s' % (L['worst_interior']['max_sigma'],
                                        L['worst_interior']['chi2'],
                                        L['worst_interior']['at_sigma']))
    arm('Ⓔ④ the worst of all six is S060, the upper EXTRAPOLATION, at 0.4688 σ and 13.355 chi2',
        abs(nd['S060']['delta_max_sigma'] - 0.4688) <= 5.0e-5
        and abs(nd['S060']['delta_chi2'] - 13.355) <= 5.0e-4,
        '%.4f σ and %.3f chi2' % (nd['S060']['delta_max_sigma'], nd['S060']['delta_chi2']))
    arm('Ⓔ⑤ against 0.0620 σ and 0.234 chi2 interpolating to S030, the best of the six',
        abs(nd['S030']['delta_max_sigma'] - 0.0620) <= 5.0e-5
        and abs(nd['S030']['delta_chi2'] - 0.234) <= 5.0e-4,
        '%.4f σ and %.3f chi2' % (nd['S030']['delta_max_sigma'], nd['S030']['delta_chi2']))
    arm('Ⓔ⑥ read against ⓪ᵇ the Σ axis alone is REJECT over all six and NEITHER over the four '
        'interior',
        L['verdict_sum_axis_only'] == 'REJECT' and L['verdict_interior_only'] == 'NEITHER',
        '%s over six, %s over four' % (L['verdict_sum_axis_only'], L['verdict_interior_only']))
    arm('Ⓔ⑦ and the advantage over the full cr spectrum falls BELOW ONE: 0.12x in the max norm '
        'and 0.02x in chi2',
        abs(L['min_factor']['sigma'] - 0.12) <= 5.0e-3
        and abs(L['min_factor']['chi2'] - 0.02) <= 5.0e-3
        and L['min_factor']['sigma'] < 1.0,
        '%.2fx and %.2fx -- δ_cr is HARDER to interpolate in Sum than the spectrum is'
        % (L['min_factor']['sigma'], L['min_factor']['chi2']))
    arm('Ⓔ⑧ the thresholds it is read against are ⓪ᵇ\'s own, unchanged',
        abs(L['thresholds']['accept_sigma'] - 0.10) <= 5.0e-3
        and abs(L['thresholds']['accept_chi2'] - 1.0) <= 5.0e-2
        and abs(L['thresholds']['accept_bp'] - 0.10) <= 5.0e-3
        and abs(L['thresholds']['reject_sigma'] - 0.30) <= 5.0e-3
        and abs(L['thresholds']['reject_chi2'] - 9.0) <= 5.0e-2,
        'accept 0.10 / 1.0 / 0.10, reject 0.30 / 9.0')

    # ── Ⓕ  THE TEN BARS, AS REGISTERED ──────────────────────────────────────────────────────────
    print('\nⒻ  THE TEN BARS, ADJUDICATED AS REGISTERED')
    V = {v['bar']: v['verdict'] for v in B['bars']}
    arm('Ⓕ① ten bars, two HELD, six REFUTED, two NOT MEASURED',
        len(B['bars']) == 10 and B['held'] == 2 and B['refuted'] == 6 and B['not_measured'] == 2,
        '%d bars: %d HELD, %d REFUTED, %d NOT MEASURED'
        % (len(B['bars']), B['held'], B['refuted'], B['not_measured']))
    arm('Ⓕ② (c) and (j) are the two that HELD',
        V['c'] == 'HELD' and V['j'] == 'HELD',
        '(c) %s, (j) %s' % (V['c'], V['j']))
    arm('Ⓕ③ (a), (b), (d), (e), (f) and (g) are REFUTED -- every one this seat\'s own expectation',
        all(V[k] == 'REFUTED' for k in ('a', 'b', 'd', 'e', 'f', 'g')),
        ', '.join('(%s) %s' % (k, V[k]) for k in ('a', 'b', 'd', 'e', 'f', 'g')))
    arm('Ⓕ④ (h) and (i) are NOT MEASURED, and the reason names r8014 rather than lcdm\'s 2.58',
        V['h'] == 'NOT MEASURED' and V['i'] == 'NOT MEASURED'
        and all('r8014' in v['measured'] for v in B['bars'] if v['bar'] in ('h', 'i')),
        '(h) %s, (i) %s' % (V['h'], V['i']))

    # ── Ⓖ  ③ -- THE RECOMMENDATION AND ITS COSTS ────────────────────────────────────────────────
    print('\nⒼ  ③ THE RECOMMENDATION, WITH THE SOLVES IT ASKS FOR')
    RC = B['recommendation']
    arm('Ⓖ① it names the ABSOLUTE residual with a Σ-dependent response, the first of 69\'s three',
        'ABSOLUTE residual' in RC['construction'] and 'Sigma-dependent' in RC['construction'],
        RC['construction'][:72] + '...')
    arm('Ⓖ② it says an independent validation set is needed, and names the second nonzero sum',
        RC['needs_independent_validation'] is True and '0.15' in RC['further_sum'],
        'Sum = 0.15 as the second nonzero sum')
    arm('Ⓖ③ 16 instrument solves on 60\'s machine and 8 CAMB solves here',
        RC['instrument_solves'] == 16 and RC['camb_solves_here'] == 8,
        '%d instrument, %d CAMB' % (RC['instrument_solves'], RC['camb_solves_here']))
    arm('Ⓖ④ plus 4 further instrument solves for two cr sum nodes between 0.30 and 0.60',
        RC['also_instrument_solves'] == 4 and '0.30' in RC['also'] and '0.60' in RC['also'],
        '%d further solves' % RC['also_instrument_solves'])
    arm('Ⓖ⑤ and NO meV figure is claimed anywhere in the revision\'s records',
        not any('meV' in json.dumps(x) for x in (D, F, L, B)),
        'no limit, no crossing, no Sigma_min')

    # ── Ⓗ  THE lcdm FIGURES THIS ROW PRINTS BESIDE cr's, PINNED FROM THE RECORD ────────────────
    print('\nⒽ  THE lcdm FIGURES THE COMPARISON IS MADE AGAINST, PINNED AND NOT RETYPED')
    LC = S['lcdm']
    arm('Ⓗ① (62)\'s centre figures as the record carries them: 0.1993 sigma, 1.912 of chi2, '
        '0.5750 bandpower sigma',
        abs(LC['centre_max_sigma'] - 0.1993) <= 5.0e-5
        and abs(LC['centre_chi2'] - 1.912) <= 5.0e-4
        and abs(LC['centre_bp'] - 0.5750) <= 5.0e-5,
        '%.4f, %.3f, %.4f' % (LC['centre_max_sigma'], LC['centre_chi2'], LC['centre_bp']))
    arm('Ⓗ② and its WORST of twenty-two: 0.4585 sigma, 9.871 of chi2, 1.6517 bandpower sigma',
        abs(LC['worst_max_sigma'] - 0.4585) <= 5.0e-5
        and abs(LC['worst_chi2'] - 9.871) <= 5.0e-4
        and abs(LC['worst_bp'] - 1.6517) <= 5.0e-5,
        '%.4f, %.3f, %.4f' % (LC['worst_max_sigma'], LC['worst_chi2'], LC['worst_bp']))
    arm('Ⓗ③ lcdm\'s own flatness factors, as flatness_cr.json carries them for the beside-column: '
        '59.9, 55.7, 65.2, 327.7 and 58.7 in Sum',
        abs(FD['H0']['lcdm_factor'] - 59.9) <= 5.0e-2
        and abs(FD['OM']['lcdm_factor'] - 55.7) <= 5.0e-2
        and abs(FD['WB']['lcdm_factor'] - 65.2) <= 5.0e-2
        and abs(FD['NS']['lcdm_factor'] - 327.7) <= 5.0e-2
        and abs(F['sum']['lcdm_factor'] - 58.7) <= 5.0e-2,
        '%.1f, %.1f, %.1f, %.1f and %.1f' % (FD['H0']['lcdm_factor'], FD['OM']['lcdm_factor'],
                                             FD['WB']['lcdm_factor'], FD['NS']['lcdm_factor'],
                                             F['sum']['lcdm_factor']))
    arm('Ⓗ④ the sums the row names are the banked nodes\' own: 0.15, 0.30 and 0.60',
        abs(nd['S015']['sum'] - 0.15) <= 5.0e-3
        and abs(nd['S030']['sum'] - 0.30) <= 5.0e-3
        and abs(nd['S060']['sum'] - 0.60) <= 5.0e-3,
        '%.2f, %.2f, %.2f' % (nd['S015']['sum'], nd['S030']['sum'], nd['S060']['sum']))
    arm('Ⓗ⑤ and the second nonzero sum ③ asks for is that same 0.15',
        '0.15' in RC['further_sum'] and abs(nd['S015']['sum'] - 0.15) <= 5.0e-3,
        'Sum = %.2f' % nd['S015']['sum'])

    print('\n  %d arm(s) ran, %d failed' % (len(_ran), len(_failed)))
    if _failed:
        print('  ⛔ FAILED: %s' % '; '.join(_failed))
        raise SystemExit(1)
    print('  ⇒ every arm green: δ_cr is 4.25 times lcdm\'s at the centre and still 18.64 to 72.67 '
          'times flatter than the cr spectrum, so the direction stencil is cheap and the Sum axis '
          'is dear -- the opposite diagnosis from lcdm, and what ③ turns on.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
