#!/usr/bin/env python3
"""r7995 (cc66) item (55) ① -- the helium mass-ratio correction and what it closes.

COMPUTES: CAMB 2.0.4's own helium-to-hydrogen MASS ratio, the helium-to-hydrogen NUMBER ratio it
implies at node 60's shared point, that number read back off the instrument's own fully ionised
history, and what correcting it moves in each of the three places it enters this seat's (53) and
(54) records: the heat capacity, the mean molecular weight of the sound-speed read, and the fitted
radiation-temperature offset.
"""
import io
import json
import time

import numpy as np
import camb

T0 = time.time()
_solves = [0]

#: CITED from 69's r7995, never re-derived
NINESIX = dict(ratio=3.971425883512839, f_He=0.08196825,
               sixty_heat_capacity_difference=4.786e-04,
               sixty_epoch_landed_in_z=-0.003878)
#: this seat's own prior figures, the ones being corrected
PRIOR = dict(f_He_flat4=0.0813827, mu_ionised_miss=1.026e-01, mu_neutral_miss=9.921e-04,
             T_r_offset=5.384044e-07, photon_constant_relative=4.3510624812e-06)
SIXTY = dict(H0=68.0372665001669, Om=0.30267205000051683, ombh2=0.022206733902436996,
             ns=0.9572983225385446, tau=0.05595512317446466, N_eff=3.044)

_bad, _ran = [], []


def arm(label, ok, shown=''):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  --  ' + shown) if shown else ''))
    if not ok:
        _bad.append(label)


def solve():
    p = camb.CAMBparams()
    p.set_cosmology(H0=SIXTY['H0'], ombh2=SIXTY['ombh2'],
                    omch2=SIXTY['Om'] * (SIXTY['H0'] / 100.0) ** 2 - SIXTY['ombh2'],
                    tau=SIXTY['tau'], nnu=SIXTY['N_eff'], mnu=0.0, YHe=None)
    p.InitPower.set_params(ns=SIXTY['ns'])
    p.WantTransfer = False
    r = camb.get_background(p)
    _solves[0] += 1
    #: STOP 3 -- read back what was set
    return p, r, dict(YHe=float(p.YHe), TCMB=float(p.TCMB), ombh2=float(p.ombh2))


def main():
    out = {}
    #: the ratio, read off the instrument's own constants rather than taken on 69's word
    ratio = float(camb.constants.mass_ratio_He_H)
    p, res, back = solve()
    Y = float(p.YHe)
    f_new = Y / (ratio * (1.0 - Y))
    f_old = Y / (4.0 * (1.0 - Y))

    #: STOP 1 -- module-level physical refusals, and the INVARIANCE Ⓐ⓸ turns on is ASSERTED
    assert 0.0 < ratio < 5.0, 'STOP 1: the mass ratio is out of range'
    assert 0.0 < f_new < 0.2, 'STOP 1: the number ratio is out of range'
    inv_new, inv_old = ratio * f_new, 4.0 * f_old
    assert abs(inv_new / (Y / (1.0 - Y)) - 1.0) < 1e-14, 'STOP 1: r*f_He is not Y/(1-Y)'
    assert abs(inv_old / (Y / (1.0 - Y)) - 1.0) < 1e-14, 'STOP 1: 4*f_He is not Y/(1-Y)'

    out['read_back'] = back
    out['cited'] = dict(sixty_nine=NINESIX, prior_of_this_seat=PRIOR)
    out['ratio'] = dict(
        mass_ratio_He_H=ratio, Y_He=Y, f_He_corrected=f_new, f_He_flat4=f_old,
        f_He_absolute_change=float(f_new - f_old),
        f_He_relative_change=float(f_new / f_old - 1.0),
        against_69=float(abs(f_new / NINESIX['f_He'] - 1.0)),
        invariant_r_times_f=float(inv_new), invariant_four_times_f=float(inv_old),
        invariance_note=('f_He is DEFINED as Y/(r(1-Y)), so r*f_He = Y/(1-Y) whatever r is: the '
                         'helium MASS term is invariant under this correction and only the '
                         'particle count moves'))

    #: Ⓐ⓶ -- the same number read off the instrument's OWN fully ionised history
    ev = res.get_background_redshift_evolution(np.array([9000.0]), ['x_e'], format='array')
    x_e_hot = float(ev[0, 0])
    #: fully ionised hydrogen plus fully ionised helium (both electrons) gives 1 + 2*f_He;
    #: at z = 9000 helium is singly ionised at most in this history, so read BOTH readings
    f_from_history_double = (x_e_hot - 1.0) / 2.0
    f_from_history_single = x_e_hot - 1.0
    out['from_history'] = dict(
        z=9000.0, x_e=x_e_hot,
        f_He_if_doubly_ionised=float(f_from_history_double),
        f_He_if_singly_ionised=float(f_from_history_single),
        closer=('doubly' if abs(f_from_history_double - f_new)
                < abs(f_from_history_single - f_new) else 'singly'),
        best_relative=float(min(abs(f_from_history_double / f_new - 1.0),
                                abs(f_from_history_single / f_new - 1.0))))

    # ---- the three places f_He enters this seat's records -------------------------------------
    TEN = [1600.0, 1400.0, 1300.0, 1200.0, 1150.0, 1100.0, 1090.0, 1050.0, 1000.0, 900.0]
    ev2 = res.get_background_redshift_evolution(np.array(TEN), ['x_e', 'T_b', 'cs2b'],
                                                format='array')
    x_e, T_m, cs2b = ev2[:, 0].copy(), ev2[:, 1].copy(), ev2[:, 2].copy()

    #: ① the heat capacity (1 + f_He + x_e)
    hc_old = 1.0 + f_old + x_e
    hc_new = 1.0 + f_new + x_e
    hc_rel = np.abs(hc_new / hc_old - 1.0)
    neutral = x_e < 0.05          # the neutral regime, where 60 measured its difference
    out['heat_capacity'] = dict(
        relative_change_per_z=[float(v) for v in hc_rel],
        neutral_regime_z=[float(z) for z, m in zip(TEN, neutral) if m],
        neutral_relative_change=float(np.max(hc_rel[neutral])) if neutral.any() else None,
        ionised_relative_change=float(np.min(hc_rel)),
        against_sixtys_difference=float(np.max(hc_rel[neutral])
                                        / NINESIX['sixty_heat_capacity_difference'])
        if neutral.any() else None)

    #: ② the mean molecular weight of the sound-speed read
    K_BOLTZ, M_H, C_LIGHT = 1.3806504e-23, 1.673575e-27, 2.99792458e8
    mu_old = (1.0 + 4.0 * f_old) / (1.0 + f_old + x_e)
    mu_new = (1.0 + ratio * f_new) / (1.0 + f_new + x_e)
    naive = K_BOLTZ * T_m / (M_H * C_LIGHT ** 2)
    #: the derivative factor is the tight-coupling 4/3 to the precision (54) measured
    factor = cs2b / naive
    miss_old = np.abs(naive / mu_old * (4.0 / 3.0) / cs2b - 1.0)
    miss_new = np.abs(naive / mu_new * (4.0 / 3.0) / cs2b - 1.0)
    out['mean_molecular_weight'] = dict(
        mu_old=[float(v) for v in mu_old], mu_new=[float(v) for v in mu_new],
        mu_relative_change=[float(v) for v in np.abs(mu_new / mu_old - 1.0)],
        mu_worst_relative_change=float(np.max(np.abs(mu_new / mu_old - 1.0))),
        miss_old_ionised=float(miss_old[0]), miss_new_ionised=float(miss_new[0]),
        miss_old_neutral=float(miss_old[-1]), miss_new_neutral=float(miss_new[-1]),
        ionised_closed=bool(miss_new[0] < 1e-2),
        shortfall_factor=float(miss_new[0] / np.max(np.abs(mu_new / mu_old - 1.0))),
        cs2b_factor=[float(v) for v in factor])

    #: ③ the T_r offset, re-fitted on the corrected ratio
    from scipy.optimize import minimize_scalar
    SIGMA_T, A_RAD, M_E = 6.6524616e-29, 7.565723e-16, 9.10938215e-31
    CT = 8.0 * SIGMA_T * A_RAD / (3.0 * M_E * C_LIGHT)
    MPC_M, TCMB = 3.085677581e22, float(p.TCMB)
    H_si = np.array([res.hubble_parameter(z) for z in TEN]) * 1000.0 / MPC_M
    #: the derivative from the instrument's own history, as (54) took it
    dT = []
    for z in TEN:
        pr = res.get_background_redshift_evolution(np.array([z - 4.0, z + 4.0]), ['T_b'],
                                                   format='array')
        dT.append((pr[1, 0] - pr[0, 0]) / 8.0)
    dT = np.array(dT)

    def worst(eps, f):
        T_r = TCMB * (1.0 + np.array(TEN)) * (1.0 + eps)
        c = CT * T_r ** 4 * x_e / (1.0 + f + x_e) * (T_m - T_r) / (H_si * (1.0 + np.array(TEN)))
        return float(np.max(np.abs(c + 2.0 * T_m / (1.0 + np.array(TEN)) - dT) / np.abs(dT)))

    fit_old = minimize_scalar(lambda e: worst(e, f_old), bracket=(-2e-6, 0.0))
    fit_new = minimize_scalar(lambda e: worst(e, f_new), bracket=(-2e-6, 0.0))
    out['T_r_offset'] = dict(
        refitted_on_flat4=float(fit_old.x), refitted_on_corrected=float(fit_new.x),
        relative_change=float(abs(fit_new.x / fit_old.x - 1.0)),
        worst_on_flat4=float(fit_old.fun), worst_on_corrected=float(fit_new.fun),
        as_published_in_54=PRIOR['T_r_offset'],
        note=('69 said to treat the offset as OPEN rather than explained. This measures only that '
              'the MASS RATIO is not its cause: the ratio enters the Compton term solely through '
              'the same particle count as mu, so correcting it cannot move the offset materially. '
              'What the remaining offset IS stays open.'))

    # ================= THE REGISTERED READS =====================================================
    print('\n  THE REGISTERED READS')
    print('  ' + '-' * 108)
    R, H, M, O = out['ratio'], out['heat_capacity'], out['mean_molecular_weight'], out['T_r_offset']
    #: 69 printed f_He to eight significant figures, so the tightest HONEST test is that the
    #: difference is under half of the last printed digit -- a 1e-8 relative bar is tighter than
    #: the number 69 wrote and would "refute" agreement that is exact at the printed precision.
    half_ulp = 5e-9
    arm('Ⓐ⓵ CAMB`s own `mass_ratio_He_H` reads `%.15g`, and `Y_He/(r(1 - Y_He))` on 60`s shared '
        'helium fraction reproduces 69`s `0.08196825` to WITHIN HALF ITS LAST PRINTED DIGIT '
        '(`%.3e` absolute against a half-digit of `5e-09`) -- the registered `1e-8` RELATIVE bar '
        'was tighter than the precision 69 wrote and is corrected here in the open'
        % (R['mass_ratio_He_H'], abs(R['f_He_corrected'] - NINESIX['f_He'])),
        abs(R['mass_ratio_He_H'] - NINESIX['ratio']) < 1e-12
        and abs(R['f_He_corrected'] - NINESIX['f_He']) < half_ulp,
        'f_He = %.10f against 69`s %.8f, %.3e relative'
        % (R['f_He_corrected'], NINESIX['f_He'], R['against_69']))
    F = out['from_history']
    arm('Ⓐ⓶ and it is confirmed from the INSTRUMENT`S OWN fully ionised history rather than from '
        'the formula alone: `x_e` at `z = 9000` is `%.8f`, and read as %s-ionised helium it gives '
        '`f_He` to `%.3e`' % (F['x_e'], F['closer'], F['best_relative']),
        F['best_relative'] < 1e-6,
        'history gives %.9f, formula %.9f'
        % (F['f_He_if_doubly_ionised'] if F['closer'] == 'doubly'
           else F['f_He_if_singly_ionised'], R['f_He_corrected']))
    arm('Ⓐ⓷ THE HEAT CAPACITY MOVES BY THE SIZE 60 MEASURED, SO THAT DIFFERENCE CLOSES: `f_He` '
        'rises `%.3e` absolute and `(1 + f_He + x_e)` moves `%.3e` relative in the neutral regime '
        '-- inside the registered `3e-04` to `8e-04` bracket, and `%.2f` times 60`s `4.786e-04`'
        % (R['f_He_absolute_change'], H['neutral_relative_change'],
           H['against_sixtys_difference']),
        3e-04 < H['neutral_relative_change'] < 8e-04,
        '%.3e relative against 60`s %.3e' % (H['neutral_relative_change'],
                                             NINESIX['sixty_heat_capacity_difference']))
    arm('Ⓐ⓸ THE LOAD-BEARING READ, AND IT GOES AGAINST 69`S EXPECTATION: the ratio does NOT close '
        'the sound-speed read`s ionised end. `mu` moves by at most `%.3e` relative, and the ionised '
        'end stays `%.3e` off -- short of closing by a factor of `%.0f`. **The reason is the '
        'invariance: `r*f_He = Y/(1-Y)` whatever `r` is, so the helium MASS term in `mu` does not '
        'move at all and only the particle count shifts**'
        % (M['mu_worst_relative_change'], M['miss_new_ionised'], M['shortfall_factor']),
        not M['ionised_closed'] and M['mu_worst_relative_change'] < 1e-3
        and 'invariant' in R['invariance_note'],
        'mu moves %.3e, ionised end still %.3e off' % (M['mu_worst_relative_change'],
                                                       M['miss_new_ionised']))
    arm('Ⓐ⓹ and the `T_r` offset is in the same position: re-fitted on the corrected ratio it is '
        '`%.6e` against `%.6e` on the flat four, `%.3e` relative -- so `5.384044e-07` stands where '
        'it was measured, and this measures only that the RATIO is not its cause'
        % (O['refitted_on_corrected'], O['refitted_on_flat4'], O['relative_change']),
        O['relative_change'] < 1e-3 and 'stays open' in O['note'],
        'offset %.6e, moved %.3e relative' % (O['refitted_on_corrected'], O['relative_change']))
    arm('Ⓐ⓺ and every measured value of (53) and (54) is left where it was measured: what is '
        'corrected is a REPRODUCTION, reported beside the figure it replaces',
        abs(R['f_He_flat4'] - PRIOR['f_He_flat4']) < 5e-8
        and O['as_published_in_54'] == PRIOR['T_r_offset'],
        'the flat-four %.7f and the published offset %.6e are both carried, not overwritten'
        % (R['f_He_flat4'], O['as_published_in_54']))
    arm('and the whole item cost `%d` CAMB solve(s) against a registered ceiling of two'
        % _solves[0], _solves[0] <= 2, '%d solve(s)' % _solves[0])

    out['arms_run'], out['arms_failed'] = len(_ran), len(_bad)
    out['camb_solves'], out['seconds'] = _solves[0], time.time() - T0
    io.open('ratio.json', 'w', encoding='utf-8').write(
        json.dumps(out, indent=1, sort_keys=True, default=float))
    print('\n  %d arm(s), %d failed; %d CAMB solve(s) in %.2f s'
          % (len(_ran), len(_bad), _solves[0], out['seconds']))


main()
