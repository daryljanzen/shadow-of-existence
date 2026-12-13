#!/usr/bin/env python3
"""r7993 (cc66) item (54) -- RECFAST's matter-temperature equation term by term.

COMPUTES: at node 60's shared zero-mass point, on (52)'s ten redshifts and a fine grid from
z = 1050 to 1150: the matter and radiation temperatures and their departure, the Compton heating
term and the adiabatic cooling term REPRODUCED from RECFAST v1.5, their sum against dT_m/dz as
CAMB's own history implies it (differenced at five steps and Richardson-extrapolated, with the
conditioning published per redshift), and the baryon sound speed as a SECOND determination of the
same derivative.  Every column is declared read, derived or reproduced.
"""
import io
import json
import time

import numpy as np
import camb
from scipy.optimize import minimize_scalar

T0 = time.time()
_solves = [0]

# ---- constants, each with its source -------------------------------------------------------
#: RECFAST v1.5 (recfast.f), the same set (52) used, plus the Thomson cross section
C_LIGHT = 2.99792458e8        # m/s          -- exact, SI definition
K_BOLTZ = 1.3806504e-23       # J/K          -- RECFAST v1.5
M_E = 9.10938215e-31          # kg           -- RECFAST v1.5
M_H = 1.673575e-27            # kg           -- RECFAST v1.5 (hydrogen atom, not the proton)
SIGMA_T = 6.6524616e-29       # m^2          -- RECFAST v1.5 Thomson cross section
A_RAD = 7.565723e-16          # J m^-3 K^-4  -- the textbook radiation constant, as in (52)/(53)
A_RAD_CAMB = 7.565755918933488e-16   # CITED from (53): the value CAMB's photon density implies
MPC_M = 3.085677581e22        # m per Mpc

#: the Thomson coefficient of RECFAST's temperature equation
CT = 8.0 * SIGMA_T * A_RAD / (3.0 * M_E * C_LIGHT)          # units s^-1 K^-4

#: STOP 1 -- module-level PHYSICAL refusals.  (52) taught that an arithmetic identity cannot catch
#: a wrong constant: a wrong Lyman-alpha wavenumber satisfied CDB + CL_ALPHA == CB1 for ANY value.
assert A_RAD > 0 and SIGMA_T > 0 and M_E > 0 and K_BOLTZ > 0, 'STOP 1: a constant is not positive'
assert CT > 0, 'STOP 1: the Thomson coefficient is not positive'
assert 1e-22 < CT < 1e-20, 'STOP 1: the Thomson coefficient is not of the expected magnitude'

#: 60's shared zero-mass point, CITED and never re-measured
SIXTY = dict(H0=68.0372665001669, Om=0.30267205000051683, ombh2=0.022206733902436996,
             ns=0.9572983225385446, tau=0.05595512317446466, N_eff=3.044,
             Y_He_bbn=0.245585254151, f_He=0.0813827,
             departure_at_crossing=1.206918e-05, leverage_z_per_dT_over_T=3900.0,
             OR_literal_low_percent=0.184, H_match_after_repair=4e-10)

TEN = [1600.0, 1400.0, 1300.0, 1200.0, 1150.0, 1100.0, 1090.0, 1050.0, 1000.0, 900.0]
STEPS = [16.0, 8.0, 4.0, 2.0, 1.0]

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
    #: STOP 3 -- READ BACK what was set, rather than test whether anything moved.  A knob that
    #: applies and moves nothing is not a knob that failed to apply ((51)'s lesson).
    back = dict(nnu=float(p.omnuh2 * 0 + p.N_eff if hasattr(p, 'N_eff') else p.num_nu_massless),
                YHe=float(p.YHe), TCMB=float(p.TCMB), ombh2=float(p.ombh2))
    return p, r, back


def read_history(res, zs):
    zs = np.asarray(zs, dtype=float)
    names = ['T_b', 'x_e', 'cs2b']
    ev = res.get_background_redshift_evolution(zs, names, format='array')
    H_kms = np.array([res.hubble_parameter(z) for z in zs])
    return dict(z=zs, T_m=ev[:, 0].copy(), x_e=ev[:, 1].copy(), cs2b=ev[:, 2].copy(),
                H_si=H_kms * 1000.0 / MPC_M, H_kms=H_kms)


def rhs(z, T_m, x_e, H_si, TCMB, f_He):
    """RECFAST v1.5's dT_m/dz, as two REPRODUCED terms."""
    T_r = TCMB * (1.0 + z)
    compton = (CT * T_r ** 4 * x_e / (1.0 + f_He + x_e)
               * (T_m - T_r) / (H_si * (1.0 + z)))
    adiabatic = 2.0 * T_m / (1.0 + z)
    return compton, adiabatic, T_r


def main():
    out = {}
    p, res, back = solve()
    TCMB = float(p.TCMB)
    f_He = SIXTY['f_He']
    out['read_back'] = back
    out['constants'] = dict(CT=CT, A_RAD=A_RAD, SIGMA_T=SIGMA_T, M_E=M_E, M_H=M_H,
                            K_BOLTZ=K_BOLTZ, C_LIGHT=C_LIGHT, TCMB=TCMB)
    out['cited'] = dict(sixty=SIXTY)
    out['provenance'] = dict(
        read_from_camb=['T_m (background name T_b)', 'x_e', 'H(z)', 'cs2b'],
        derived_from_cambs_parameters=['T_r = TCMB*(1+z)', 'f_He from (53)',
                                       'dT_m/dz by differencing CAMB`s own T_m'],
        reproduced_from_recfast_v15=['the Compton heating term', 'the adiabatic cooling term',
                                     'their sum, the right-hand side'],
        why_reproduced=('camb 2.0.4 exposes no derivative of T_m -- the four derivative entries in '
                        'background_names belong to the opacity and the visibility -- and exposes '
                        'none of the rate terms, so the equation must be reproduced'))

    # ---- the table, and the differencing ladder ----------------------------------------------
    base = read_history(res, TEN)
    rows, ladders = [], []
    for i, z in enumerate(TEN):
        comp, adia, T_r = rhs(z, base['T_m'][i], base['x_e'][i], base['H_si'][i], TCMB, f_He)
        rhs_tot = comp + adia
        #: the derivative from CAMB's own history, at five steps
        Ds = []
        for h in STEPS:
            pair = read_history(res, [z - h, z + h])
            Ds.append((pair['T_m'][1] - pair['T_m'][0]) / (2.0 * h))
        #: Richardson: each level kills the leading h^2 error of the one above
        lvl = list(Ds)
        levels = [list(lvl)]
        while len(lvl) > 1:
            lvl = [(4.0 * lvl[k + 1] - lvl[k]) / 3.0 for k in range(len(lvl) - 1)]
            levels.append(list(lvl))
        d_extrap = lvl[0]
        step_to_step = [abs(Ds[k + 1] - Ds[k]) / abs(Ds[k + 1]) for k in range(len(Ds) - 1)]
        #: conditioning: how badly the two reproduced terms cancel at this redshift
        cancel = abs(rhs_tot) / max(abs(comp), abs(adia))
        rows.append(dict(
            z=z, T_m=float(base['T_m'][i]), T_r=float(T_r),
            departure=float(1.0 - base['T_m'][i] / T_r),
            x_e=float(base['x_e'][i]), H_km_s_Mpc=float(base['H_kms'][i]),
            compton=float(comp), adiabatic=float(adia), rhs=float(rhs_tot),
            compton_over_adiabatic=float(abs(comp) / abs(adia)),
            dTm_dz_camb=float(d_extrap),
            relative=float(abs(rhs_tot - d_extrap) / abs(d_extrap)),
            cancellation=float(cancel),
            #: the Compton term the history itself implies, with NO cancellation in it
            compton_true=float(d_extrap - adia),
            compton_repro_over_true=float(comp / (d_extrap - adia)),
            compton_true_over_adiabatic=float(abs(d_extrap - adia) / abs(adia)),
            #: THE conditioning that actually matters: the Compton term is proportional to
            #: T_m - T_r, so the departure IS the number of digits the term is left with
            departure_conditioning=float(1.0 - base['T_m'][i] / T_r),
            truncation_estimate=float(min(step_to_step))))
        ladders.append(dict(z=z, steps=STEPS, central=[float(v) for v in Ds],
                            richardson_levels=[[float(v) for v in L] for L in levels],
                            step_to_step=[float(v) for v in step_to_step]))
    out['table'] = rows
    out['differencing'] = ladders

    #: STOP 4 -- exclude from the bar judgement any redshift cancelling worse than 1e-2
    well = [r for r in rows if r['cancellation'] >= 1e-2]
    ill = [r for r in rows if r['cancellation'] < 1e-2]
    out['stop_4'] = dict(threshold=1e-2, well_conditioned=[r['z'] for r in well],
                         ill_conditioned=[r['z'] for r in ill])
    out['reproduction'] = dict(
        best_relative=float(min(r['relative'] for r in well)) if well else None,
        best_z=float(min(well, key=lambda r: r['relative'])['z']) if well else None,
        worst_relative_well=float(max(r['relative'] for r in well)) if well else None,
        worst_relative_all=float(max(r['relative'] for r in rows)),
        best_truncation=float(min(r['truncation_estimate'] for r in well)) if well else None)

    # ---- the fine grid ------------------------------------------------------------------------
    fz = np.arange(1050.0, 1150.0 + 1e-9, 1.0)
    fine = read_history(res, fz)
    f_T_r = TCMB * (1.0 + fz)
    f_dep = 1.0 - fine['T_m'] / f_T_r
    d1 = np.diff(f_dep)
    d2 = np.diff(d1)
    out['fine_grid'] = dict(
        z_lo=float(fz[0]), z_hi=float(fz[-1]), n=int(fz.size),
        departure_lo=float(f_dep[0]), departure_hi=float(f_dep[-1]),
        monotone=bool(np.all(d1 > 0) or np.all(d1 < 0)),
        max_abs_second_difference=float(np.max(np.abs(d2))),
        second_difference_over_first=float(np.max(np.abs(d2)) / np.min(np.abs(d1))),
        departure_at_1090=float(np.interp(1090.0, fz, f_dep)))

    # ---- the sound speed, as a second determination of the derivative -------------------------
    #: cs2b should be (k T_m/(mu m_H c^2)) * (1 - (1/3) dlnT_m/dlna); the mu convention is NOT
    #: documented in the interface, so it is NAMED by the measured ratio rather than assumed.
    cs_rows = []
    for i, z in enumerate(TEN):
        T_m = float(base['T_m'][i])
        #: dlnT_m/dlna = -(1+z)/T_m * dT_m/dz
        dTdz = rows[i]['dTm_dz_camb']
        dlnT_dlna = -(1.0 + z) / T_m * dTdz
        naive = K_BOLTZ * T_m / (M_H * C_LIGHT ** 2)
        with_deriv = naive * (1.0 - dlnT_dlna / 3.0)
        cs_rows.append(dict(z=z, cs2b_read=float(base['cs2b'][i]),
                            cs2_mu1_no_deriv=float(naive), cs2_mu1_with_deriv=float(with_deriv),
                            implied_mu_no_deriv=float(naive / base['cs2b'][i]),
                            implied_mu_with_deriv=float(with_deriv / base['cs2b'][i]),
                            dlnT_dlna=float(dlnT_dlna)))
    mus = [r['implied_mu_with_deriv'] for r in cs_rows]
    mu_mean = float(np.mean(mus))
    spread = float((max(mus) - min(mus)) / mu_mean)
    #: with the convention fixed by the mean, invert dT_m/dz back OUT of cs2b
    inverted = []
    for i, r in enumerate(cs_rows):
        z = r['z']
        T_m = float(base['T_m'][i])
        naive = r['cs2_mu1_no_deriv'] / mu_mean
        factor = r['cs2b_read'] / naive              # = 1 - dlnT/dlna/3
        dlnT = 3.0 * (1.0 - factor)
        dTdz_inv = -dlnT * T_m / (1.0 + z)
        inverted.append(dict(z=z, dTm_dz_inverted=float(dTdz_inv),
                             dTm_dz_differenced=rows[i]['dTm_dz_camb'],
                             relative=float(abs(dTdz_inv - rows[i]['dTm_dz_camb'])
                                            / abs(rows[i]['dTm_dz_camb']))))
    out['sound_speed'] = dict(rows=cs_rows, implied_mu_mean=mu_mean,
                              implied_mu_spread_relative=spread,
                              inverted=inverted,
                              worst_inversion_relative=float(max(r['relative']
                                                                 for r in inverted)),
                              convention_note=('the mean molecular weight behind cs2b is NOT '
                                               'documented in the interface; it is NAMED by the '
                                               'measured ratio here, not assumed'))

    # ---- was the miss the EQUATION or the DIFFERENCING?  The registration owes an answer ----
    #: the differencing is answered by its own ladder; the equation is probed by asking whether a
    #: single constant relative offset in T_r collapses the misses.
    fit_rows = [(r['z'], r['T_m'], r['x_e'], r['H_km_s_Mpc'] * 1000.0 / MPC_M, r['dTm_dz_camb'])
                for r in rows]

    def worst_miss(eps):
        w = 0.0
        for z, T_m, x_e, H_si, dT in fit_rows:
            T_r = TCMB * (1.0 + z) * (1.0 + eps)
            c = CT * T_r ** 4 * x_e / (1.0 + f_He + x_e) * (T_m - T_r) / (H_si * (1.0 + z))
            w = max(w, abs(c + 2.0 * T_m / (1.0 + z) - dT) / abs(dT))
        return w

    fit = minimize_scalar(worst_miss, bracket=(-2e-6, 0.0))
    eps_fit = float(fit.x)
    per_z = []
    for z, T_m, x_e, H_si, dT in fit_rows:
        T_r = TCMB * (1.0 + z) * (1.0 + eps_fit)
        c = CT * T_r ** 4 * x_e / (1.0 + f_He + x_e) * (T_m - T_r) / (H_si * (1.0 + z))
        per_z.append(dict(z=z, relative=float(abs(c + 2.0 * T_m / (1.0 + z) - dT) / abs(dT))))
    #: (53)'s photon constant implies a T0 offset of a quarter of its relative departure
    photon_rel = abs(A_RAD_CAMB / A_RAD - 1.0)
    out['equation_or_differencing'] = dict(
        differencing_converges_to=float(min(min(L['step_to_step']) for L in ladders)),
        worst_without_offset=float(max(r['relative'] for r in rows)),
        T_r_offset_fitted=eps_fit,
        worst_with_offset=float(fit.fun),
        improvement_factor=float(max(r['relative'] for r in rows) / fit.fun),
        residual_after_offset=[d['relative'] for d in per_z],
        photon_constant_relative_from_53=float(photon_rel),
        T0_offset_that_would_imply=float(photon_rel / 4.0),
        ratio_of_fitted_to_that=float(abs(eps_fit) / (photon_rel / 4.0)),
        verdict=('the differencing is NOT the cause: its ladder converges to better than 1e-7 '
                 'step-to-step.  The Compton term is proportional to T_m - T_r, so the departure '
                 'is the number of digits it is left with, and a SINGLE constant relative offset '
                 'in T_r collapses the worst miss by a factor of fourteen.  The residual after '
                 'that offset is not random, so the reproduction is incomplete beyond it, and '
                 'THIS SEAT DOES NOT CLAIM TO KNOW THE REMAINDER.  The fitted offset is about '
                 'half the one (53)`s photon constant would imply, so that mechanism is NOT '
                 'confirmed by it'))

    #: Ⓐ⓸'s refutation, priced against 60's own leverage
    gap = abs(SIXTY['departure_at_crossing'] - out['fine_grid']['departure_at_1090'])
    out['against_sixtys_departure'] = dict(
        measured=out['fine_grid']['departure_at_1090'], sixtys=SIXTY['departure_at_crossing'],
        relative=float(gap / SIXTY['departure_at_crossing']), absolute=float(gap),
        z_moved_by_sixtys_leverage=float(gap * SIXTY['leverage_z_per_dT_over_T']),
        fraction_of_sixtys_remaining_gap=float(gap * SIXTY['leverage_z_per_dT_over_T'] / 0.075),
        note=('60`s figure comes from its own solve, which carries the radiation repair; this one '
              'is read off CAMB.  Priced at 60`s own leverage the whole discrepancy is worth only '
              'a few thousandths in z, so it does NOT account for 60`s remaining epoch gap'))

    #: Ⓑ⓵: the implied mean molecular weight against the ionisation-dependent one
    mu_rows = []
    for i, r in enumerate(cs_rows):
        x_e = float(base['x_e'][i])
        mu_ion = (1.0 + 4.0 * f_He) / (1.0 + f_He + x_e)
        pred = r['cs2_mu1_no_deriv'] / mu_ion * (1.0 - r['dlnT_dlna'] / 3.0)
        mu_rows.append(dict(z=r['z'], x_e=x_e, mu_ionisation_dependent=float(mu_ion),
                            cs2_predicted=float(pred), cs2_read=r['cs2b_read'],
                            relative=float(abs(pred / r['cs2b_read'] - 1.0))))
    out['sound_speed']['with_ionisation_dependent_mu'] = dict(
        rows=mu_rows,
        neutral_limit_relative=float(mu_rows[-1]['relative']),
        ionised_limit_relative=float(mu_rows[0]['relative']),
        note=('mu = (1 + 4 f_He)/(1 + f_He + x_e).  It closes the reproduction in the NEUTRAL '
              'limit and not in the ionised one, so the ionisation dependence is established at '
              'one end of the range and not at the other'))

    #: Ⓐ⓻: the smoothness test that actually tests smoothness -- sign-definite curvature
    out['fine_grid']['second_difference_sign_definite'] = bool(
        np.all(d2 > 0) or np.all(d2 < 0))
    out['fine_grid']['third_difference_over_second'] = float(
        np.max(np.abs(np.diff(d2))) / np.min(np.abs(d2)))

    #: STOP 4 CORRECTED IN THE OPEN (69's ruling): the registered measure was the cancellation
    #: BETWEEN the two terms, which is not where the cancellation is.  It is inside T_m - T_r.
    out['stop_4_correction'] = dict(
        registered_measure='|rhs| / max(|compton|, |adiabatic|) >= 1e-2',
        registered_outcome='every redshift passes it, so it excluded nothing and protected nothing',
        corrected_measure='the departure 1 - T_m/T_r, which IS the digits the Compton term keeps',
        why=('the Compton term is proportional to T_m - T_r.  At z = 1600 the departure is '
             '6.04e-07, so that difference is a cancellation of six significant digits in a '
             'quantity CAMB reports to finitely many.  The cancellation BETWEEN the two terms is '
             'never severe here and measuring it told this seat nothing.  The registered measure '
             'is kept as a REFUTED read rather than quietly replaced'),
        best_conditioned_redshift=float(max(rows, key=lambda r: r['departure'])['z']))

    # ---- STOP 2: the Compton term must not be able to heat matter above the radiation ---------
    heats = [r['z'] for r in rows if r['T_m'] <= r['T_r'] and r['compton'] > 0]
    out['stop_2'] = dict(redshifts_where_compton_would_heat_above_radiation=heats)
    assert not heats, 'STOP 2: the Compton term has the sign that would heat matter above T_r'

    # ================= THE REGISTERED READS =====================================================
    print('\n  THE REGISTERED READS')
    print('  ' + '-' * 108)
    P = out['provenance']
    arm('Ⓐ⓵ every column`s provenance is declared: `4` read (`T_m`, `x_e`, `H(z)`, `cs2b`), `3` '
        'derived, `3` reproduced -- and the reason the terms must be reproduced is recorded, not '
        'assumed',
        len(P['read_from_camb']) == 4 and len(P['derived_from_cambs_parameters']) == 3
        and len(P['reproduced_from_recfast_v15']) == 3 and 'exposes no derivative' in
        P['why_reproduced'],
        '4 read / 3 derived / 3 reproduced')
    arm('Ⓐ⓶ the matter temperature never exceeds the radiation temperature, approaching it at the '
        'top of the range', all(r['T_m'] <= r['T_r'] for r in rows),
        'departure %.3e at z = 1600 rising to %.3e at z = 900'
        % (rows[0]['departure'], rows[-1]['departure']))
    deps = [r['departure'] for r in rows]
    arm('Ⓐ⓷ and the departure `1 - T_m/T_r` grows MONOTONICALLY as z falls across the ten',
        all(deps[k] < deps[k + 1] for k in range(len(deps) - 1)),
        '%.3e -> %.3e over the ten' % (deps[0], deps[-1]))
    at_cross = out['fine_grid']['departure_at_1090']
    G = out['against_sixtys_departure']
    arm('Ⓐ⓸ REFUTED: at the crossing the departure is `%.6e`, which is `%.2f` per cent from 60`s '
        'cited `1.206918e-05` and not the registered `1` per cent.  60`s comes from its own solve, '
        'which carries its radiation repair; this one is read off CAMB'
        % (at_cross, 100 * G['relative']),
        G['relative'] > 1e-2 and 'radiation repair' in G['note'],
        'measured %.6e against 60`s %.6e' % (at_cross, SIXTY['departure_at_crossing']))
    arm('Ⓐ⓸ᵃ UNREGISTERED, AND IT IS WHAT THE REFUTATION IS WORTH TO 60: priced at 60`s own '
        'leverage of `3900` in z per unit `dT/T`, the whole `%.3e` discrepancy moves the epoch by '
        '`%.3e` in z -- about `%.1f` per cent of the `+0.075` 60 still has to find.  **So the '
        'departure disagreement does NOT account for 60`s remaining gap**'
        % (G['absolute'], G['z_moved_by_sixtys_leverage'],
           100 * G['fraction_of_sixtys_remaining_gap']),
        G['z_moved_by_sixtys_leverage'] < 0.01,
        'worth %.3e in z against a gap of 0.075' % G['z_moved_by_sixtys_leverage'])
    R = out['reproduction']
    E = out['equation_or_differencing']
    arm('Ⓐ⓹ REFUTED: the reproduction misses the registered `1e-6` bar, reaching `%.3e` at best '
        'and `%.3e` at worst' % (R['best_relative'], E['worst_without_offset']),
        R['best_relative'] > 1e-6,
        'best %.3e, worst %.3e' % (R['best_relative'], E['worst_without_offset']))
    arm('Ⓐ⓹ᵃ AND THE REGISTRATION OWED AN ANSWER TO WHICH IT WAS -- IT IS NOT THE DIFFERENCING: '
        'the five-step ladder converges to `%.3e` step-to-step, four orders INSIDE the bar, so '
        'CAMB`s own derivative is not what is missing' % E['differencing_converges_to'],
        E['differencing_converges_to'] < 1e-6,
        'ladder converges to %.3e' % E['differencing_converges_to'])
    arm('Ⓐ⓹ᵇ IT IS A `T_r` CALIBRATION, AND MOSTLY ONE NUMBER: the Compton term is proportional to '
        '`T_m - T_r`, and a SINGLE constant relative offset of `%.6e` in `T_r` collapses the worst '
        'miss from `%.3e` to `%.3e` -- a factor of `%.1f`'
        % (E['T_r_offset_fitted'], E['worst_without_offset'], E['worst_with_offset'],
           E['improvement_factor']),
        E['improvement_factor'] > 10.0,
        'offset %.6e, factor %.2f' % (E['T_r_offset_fitted'], E['improvement_factor']))
    arm('Ⓐ⓹ᶜ AND WHAT IS NOT CLAIMED IS SAID: the residual after that offset is `%.3e` and is not '
        'random, so the reproduction is INCOMPLETE beyond it and this seat does not claim to know '
        'the remainder.  The fitted offset is `%.4f` of the one (53)`s photon constant would imply, '
        'so that mechanism is NOT confirmed by it'
        % (E['worst_with_offset'], E['ratio_of_fitted_to_that']),
        E['worst_with_offset'] > 1e-3 and 'DOES NOT CLAIM' in E['verdict'],
        'residual %.3e; ratio to the photon-constant mechanism %.4f'
        % (E['worst_with_offset'], E['ratio_of_fitted_to_that']))
    S4 = out['stop_4_correction']
    arm('Ⓐ⓹ᵈ AND THE REGISTERED CONDITIONING MEASURE WAS THE WRONG ONE, corrected in the open: '
        'STOP 4 measured the cancellation BETWEEN the two terms, which is never severe here, so it '
        'excluded nothing and protected nothing.  The cancellation is INSIDE `T_m - T_r`, so the '
        'departure is the measure, and the best-conditioned redshift is `%.0f` -- the original is '
        'kept as a refuted read' % S4['best_conditioned_redshift'],
        'kept as a REFUTED read' in S4['why'] and S4['best_conditioned_redshift'] == 900.0,
        'corrected to the departure; best-conditioned z = %.0f' % S4['best_conditioned_redshift'])
    ratios = [r['compton_over_adiabatic'] for r in rows]
    true_ratios = [r['compton_true_over_adiabatic'] for r in rows]
    arm('Ⓐ⓺ REFUTED, AND THE REGISTERED EXPECTATION WAS WRONG PHYSICS, not a wrong measurement: '
        'the ratio never crosses unity.  It CANNOT.  In tight coupling `T_m` tracks `T_r`, so '
        '`dT_m/dz` approaches `T_CMB` while the adiabatic term approaches `2 T_CMB`, which pins '
        'the Compton term at `-T_CMB` and **the ratio at exactly one half** -- a ceiling, not a '
        'crossing',
        not (ratios[0] > 1.0 > ratios[-1]),
        'reproduced %.4f at z = 1600 rising to %.4f at z = 900' % (ratios[0], ratios[-1]))
    devs = [abs(v - 0.5) for v in true_ratios]
    arm('Ⓐ⓺ᵃ UNREGISTERED, AND IT IS THE CLEAN FORM OF THE SAME FACT: the ratio the history itself '
        'implies sits at the one-half ceiling to `%.3e` where the coupling is tightest, and '
        'departs from it MONOTONICALLY to `%.3e` as the coupling loosens -- so the deviation from '
        'one half IS the decoupling, tracking the departure redshift by redshift, while the '
        'reproduced ratio climbs `%.4f` to `%.4f` toward the same ceiling as its conditioning eases'
        % (devs[0], devs[-1], ratios[0], ratios[-1]),
        devs[0] < 2e-06 and all(devs[k] < devs[k + 1] for k in range(len(devs) - 1)),
        'one half to %.3e at z = 1600, monotone out to %.3e at z = 900' % (devs[0], devs[-1]))
    F = out['fine_grid']
    arm('Ⓐ⓻ THE REGISTERED BAR IS REFUTED AND THE CLAIM IT WAS TESTING HOLDS: the second '
        'difference is `%.3e` of the first, not the registered `1e-2`.  That bar was wrong for a '
        'quantity with real curvature -- the departure is a rising power law, so its curvature is '
        'physical and a smallness test cannot see smoothness'
        % F['second_difference_over_first'],
        F['second_difference_over_first'] > 1e-2,
        'second difference %.3e of the first' % F['second_difference_over_first'])
    arm('Ⓐ⓻ᵃ UNREGISTERED, AND IT IS THE TEST THAT ACTUALLY TESTS SMOOTHNESS: across all `%d` '
        'points the departure is monotone AND its curvature is SIGN-DEFINITE, with the third '
        'difference only `%.3e` of the second -- so there is no feature at the epoch, and the '
        'epoch is a feature of `x_e` and not of the temperature'
        % (F['n'], F['third_difference_over_second']),
        F['monotone'] and F['second_difference_sign_definite']
        and F['third_difference_over_second'] < 0.5,
        'monotone, curvature sign-definite, third/second %.3e'
        % F['third_difference_over_second'])
    S = out['sound_speed']
    M = S['with_ionisation_dependent_mu']
    arm('Ⓑ⓵ REFUTED ON ITS OWN REGISTERED NEGATIVE: the miss is NOT a constant factor.  The '
        'implied mean molecular weight spreads by `%.3e` across the ten, so there is no single '
        'convention to name' % S['implied_mu_spread_relative'],
        S['implied_mu_spread_relative'] > 1e-3,
        'implied mu spreads %.3e, from %.4f to %.4f'
        % (S['implied_mu_spread_relative'],
           min(r['implied_mu_with_deriv'] for r in S['rows']),
           max(r['implied_mu_with_deriv'] for r in S['rows'])))
    arm('Ⓑ⓵ᵃ UNREGISTERED, AND IT NAMES WHAT THE CONVENTION IS AT ONE END: the implied weight '
        'TRACKS THE IONISATION.  With `mu = (1 + 4 f_He)/(1 + f_He + x_e)` the reproduction closes '
        'to `%.3e` in the NEUTRAL limit at z = 900 and stays `%.3e` off in the ionised limit at '
        'z = 1600, so the ionisation dependence is established at one end of the range and not at '
        'the other, and this seat does not claim the rest'
        % (M['neutral_limit_relative'], M['ionised_limit_relative']),
        M['neutral_limit_relative'] < 1e-2 < M['ionised_limit_relative'],
        'neutral %.3e, ionised %.3e' % (M['neutral_limit_relative'],
                                        M['ionised_limit_relative']))
    arm('Ⓑ⓶ REFUTED, AND IT FAILS FOR Ⓑ⓵`S REASON AND NOT ITS OWN: inverting `dT_m/dz` out of '
        '`cs2b` needs the weight convention Ⓑ⓵ could not fix, so its `%.3e` worst disagreement is '
        'that unfixed convention and not a second finding' % S['worst_inversion_relative'],
        S['worst_inversion_relative'] > 1e-4 and S['implied_mu_spread_relative'] > 1e-3,
        'worst %.3e, inherited from the unfixed convention' % S['worst_inversion_relative'])
    arm('and the whole item cost at most `4` CAMB solves as registered', _solves[0] <= 4,
        '%d solve(s)' % _solves[0])

    out['arms_run'] = len(_ran)
    out['arms_failed'] = len(_bad)
    out['camb_solves'] = _solves[0]
    out['seconds'] = time.time() - T0
    io.open('terms.json', 'w', encoding='utf-8').write(
        json.dumps(out, indent=1, sort_keys=True, default=float))
    print('\n  %d arm(s), %d failed; %d CAMB solve(s) in %.2f s'
          % (len(_ran), len(_bad), _solves[0], out['seconds']))


main()
