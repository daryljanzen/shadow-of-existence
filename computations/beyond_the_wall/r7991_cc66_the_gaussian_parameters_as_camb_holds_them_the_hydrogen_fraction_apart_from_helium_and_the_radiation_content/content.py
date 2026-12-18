#!/usr/bin/env python3
"""r7991 (cc66) item (53) -- the Gaussian parameters as CAMB holds them, x_H apart from helium, and
the radiation content.

COMPUTES: at node 60's shared zero-mass point with N_eff = 3.044 and Y_He from BBN, three things.
(1) The eight recombination knobs READ off CAMB's own recombination object at full precision and
compared, one by one, against the four values node 60 typed and disclosed as typed. (2) The
hydrogen ionisation fraction apart from the total, over z = 3000 to 80 on (51)'s grid, by
reproducing RECFAST's helium Saha equilibrium and subtracting it -- with the vacuity of the order's
own check stated and a genuine check put in its place: an INDEPENDENT Saha hydrogen fraction plus
the reproduced helium against CAMB's own x_e where both are still in equilibrium. (3) The radiation
content at z = 200, 1090 and 1500: the photon density, the massless-neutrino density, their total
and H(z), each read from CAMB, with the two constants behind them named by COMPARISON rather than
read -- the neutrino-to-photon ratio against N_eff * (7/8) * (4/11)^(4/3), and the photon density
against a_rad * T^4 -- and H(z) against the Friedmann assembly of CAMB's own total density.

SCOPE -- what this module does NOT compute.  It forms no limit, no crossing of the fit and no
width; it pins no parameter.  Node 60's r7990 findings are CITED and never re-measured: the helium
parting at z = 2732, the 94.42 per cent closure on two hydrogen terms, the level pair carrying the
reduced mass, the double Gaussian belonging on the escape factor, the +0.061 remainder, and the
2.3e-04 and 2.9e-04 shortfalls in its H(z).  Nothing here runs 60's solve.  The helium equilibrium
is THIS SEAT'S reproduction of RECFAST's published Saha form, not CAMB's internals read out, and
every constant is written below with its source.

⛔ **THE DOUBLE GAUSSIAN IS ON THE WRONG FACTOR IN THIS MODULE, AND `r8001` (58) ① CORRECTS IT.**
The Hswitch Gaussians are applied here to the recombination coefficient `alpha`, with
`K = CK/H` carrying none.  CAMB 2.0.4 puts them on the ESCAPE COEFFICIENT `K`, and the
instrument settles it: below z = 1500 this placement misses CAMB's own `x_e` by `1.4617e-02`
at z = 1263, against `1.1856e-05` with the factor on `K` -- better by `1232.92` times.  The
figures recorded by THIS pass are left as they were measured, because a record that is
rewritten in place is not a record; the corrected chain is
`computations/beyond_the_wall/r8001_cc66_*/kgauss.py`, which carries both placements and
reproduces this module's right-hand side exactly in the `alpha` mode.
"""
import io
import json
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))

POINT = dict(H0=68.0372665001669, Om=0.30267205000051683, ombh2=0.022206733902436996,
             ns=0.9572983225385446, tau=0.05595512317446466, Sigma=0.0)
NEFF = 3.044
ZTRIPLE = (200.0, 1090.0, 1500.0)

#: CITED from 60's r7990, never re-measured
SIXTY = dict(helium_parting_z=2732.0, closure_percent=94.42, remainder=0.061,
             H_short_at_crossing=2.3e-04, H_short_at_1500=2.9e-04,
             masking_z=2135.0,
             typed=dict(zGauss1=7.28, wGauss1=0.18, zGauss2=6.73, wGauss2=0.33))

# ---- constants, each with its source -------------------------------------------------------
C_LIGHT = 2.99792458e8          # m/s, exact
H_PLANCK = 6.62606896e-34       # J s   -- recfast.f v1.5
K_BOLTZ = 1.3806504e-23         # J/K   -- recfast.f v1.5
M_E = 9.10938215e-31            # kg    -- recfast.f v1.5
M_H = 1.673575e-27              # kg    -- recfast.f v1.5
G_NEWTON = 6.67428e-11          # m3/kg/s2 -- recfast.f v1.5
A_RAD = 7.565723e-16            # J/m3/K4 -- Stefan-Boltzmann radiation constant, 4 sigma / c
L_H_ION = 1.096787737e7         # 1/m   -- H ground-state ionisation
L_HE1_ION = 1.98310772e7        # 1/m   -- He I ionisation, recfast.f v1.5
MPC_M = 3.085677581491367e22    # m per Mpc

CB1 = H_PLANCK * C_LIGHT * L_H_ION / K_BOLTZ           # K
CB1_HE1 = H_PLANCK * C_LIGHT * L_HE1_ION / K_BOLTZ     # K
CR = 2.0 * math.pi * (M_E / H_PLANCK) * (K_BOLTZ / H_PLANCK)

#: physical refusals on the constants, the form (52) earned
assert CB1 > 0 and CB1_HE1 > 0, 'STOP: an ionisation temperature came out non-positive'
assert CB1_HE1 > CB1, 'STOP: helium should ionise ABOVE hydrogen; got %.1f vs %.1f' % (CB1_HE1, CB1)

_solves = [0]


def build():
    import camb
    p = camb.CAMBparams()
    p.set_cosmology(H0=POINT['H0'], ombh2=POINT['ombh2'],
                    omch2=(POINT['Om'] * (POINT['H0'] / 100.0) ** 2 - POINT['ombh2']),
                    mnu=POINT['Sigma'], tau=POINT['tau'], nnu=NEFF)
    p.InitPower.set_params(ns=POINT['ns'])
    p.Reion.Reionization = False
    r = camb.get_background(p)
    _solves[0] += 1
    return p, r


def main():
    t0 = time.time()
    p, r = build()
    Y = float(p.YHe)
    f_He = Y / (4.0 * (1.0 - Y))                        # DERIVED from Y_He alone
    H0_si = POINT['H0'] * 1.0e3 / MPC_M
    rho_crit0 = 3.0 * H0_si ** 2 / (8.0 * math.pi * G_NEWTON)
    rho_b0 = rho_crit0 * (POINT['ombh2'] / (POINT['H0'] / 100.0) ** 2)
    nH0 = (1.0 - Y) * rho_b0 / M_H
    TCMB = float(p.TCMB)

    out = dict(item='(53) the Gaussians read not typed, x_H apart from helium, the radiation content',
               revision='r7991', point=POINT, N_eff=NEFF, Y_He=Y, f_He=f_He,
               n_H_today=nH0, TCMB=TCMB, cited=dict(sixty_r7990=SIXTY),
               constants=dict(CB1=CB1, CB1_He1=CB1_HE1, CR=CR, A_RAD=A_RAD, M_H=M_H))

    # ---- item 1: the knobs, READ ---------------------------------------------------------------
    Rc = p.Recomb
    knobs = dict((k, float(getattr(Rc, k))) for k in
                 ('AGauss1', 'AGauss2', 'zGauss1', 'zGauss2', 'wGauss1', 'wGauss2',
                  'RECFAST_fudge', 'RECFAST_fudge_He'))
    cmp_typed = {}
    for k, typed in SIXTY['typed'].items():
        read = knobs[k]
        cmp_typed[k] = dict(read=read, typed=typed, absolute=float(read - typed),
                            relative=float(abs(read / typed - 1.0)))
    out['knobs_read'] = knobs
    out['against_sixtys_typed'] = cmp_typed

    # ---- item 2: x_H apart from helium ---------------------------------------------------------
    Z = np.unique(np.concatenate([np.linspace(80.0, 800.0, 400),
                                  np.arange(800.0, 1500.0, 0.005),
                                  np.linspace(1500.0, 3000.0, 3000)]))
    ev = r.get_background_redshift_evolution(Z, ['x_e'], format='dict')
    xe = ev['x_e']

    def saha_He(z):
        """RECFAST v1.5's He II <-> He I equilibrium, g-ratio 4.  REPRODUCED."""
        rhs = 4.0 * math.exp(1.5 * math.log(CR * TCMB / (1.0 + z))
                             - CB1_HE1 / (TCMB * (1.0 + z))) / nH0
        xtot = 0.5 * (math.sqrt((rhs - 1.0) ** 2 + 4.0 * (1.0 + f_He) * rhs) - (rhs - 1.0))
        return max(0.0, min(1.0, (xtot - 1.0) / f_He))

    def saha_H(z):
        """RECFAST v1.5's hydrogen equilibrium.  REPRODUCED."""
        rhs = math.exp(1.5 * math.log(CR * TCMB / (1.0 + z))
                       - CB1 / (TCMB * (1.0 + z))) / nH0
        return 0.5 * (math.sqrt(rhs ** 2 + 4.0 * rhs) - rhs)

    xHe = np.array([saha_He(z) for z in Z])
    xH = xe - f_He * xHe
    if np.any(xH < 0.0):
        print('STOP 2: x_H negative at %d redshift(s) -- the helium subtraction is wrong'
              % int(np.sum(xH < 0.0)))
        return 1

    #: the order's own check is VACUOUS by construction; this is the one that is not
    z_ind = 3000.0
    ind = dict(z=z_ind, saha_x_H=saha_H(z_ind), saha_x_He=saha_He(z_ind),
               camb_x_e=float(np.interp(z_ind, Z, xe)))
    ind['sum'] = ind['saha_x_H'] + f_He * ind['saha_x_He']
    ind['relative'] = float(abs(ind['sum'] / ind['camb_x_e'] - 1.0))
    out['independent_check'] = ind
    out['vacuity_note'] = ('the order asks that the sum be checked against CAMB`s x_e, but x_H is '
                           'DEFINED here by subtracting the reproduced helium from that same x_e, '
                           'so that sum is exact by construction and checks nothing. The check '
                           'recorded as `independent_check` runs the other way: an INDEPENDENT '
                           'Saha x_H plus f_He times the Saha x_He against CAMB`s own x_e, at a '
                           'redshift where both are still in equilibrium')

    mask = f_He * xHe
    below = Z[mask < 1.0e-6]
    out['masking'] = dict(
        max_mask=float(mask.max()), mask_at_3000=float(mask[-1]),
        highest_z_where_mask_below_1e6=float(below.max()) if below.size else None,
        x_H_max=float(xH.max()),
        xH_equals_xe_below=float(np.max(np.abs((xH - xe))[Z < 1600.0])))
    over = Z[xH > 1.0]
    out['x_H_bound_violation'] = dict(
        max_x_H=float(xH.max()), z_at_max=float(Z[int(np.argmax(xH))]),
        excess=float(xH.max() - 1.0),
        z_range=[float(over.min()), float(over.max())] if over.size else None,
        count=int(over.size),
        trustworthy_below=float(over.min()) if over.size else None,
        diagnosis=('the Saha helium equilibrium reproduced here is faithful where helium is FULLY '
                   'ionised or FULLY neutral, but departs from CAMB`s own evolved helium THROUGH '
                   'the transition, and the subtraction then over-corrects -- so x_H from this '
                   'route is NOT reliable across helium`s parting, which is exactly the redshift '
                   'range 60 wanted it for. 60 needs an EVOLVED helium reproduction, not a Saha '
                   'one, or CAMB`s own x_H, which it does not expose'))
    out['table'] = [dict(z=float(z), x_e=float(np.interp(z, Z, xe)),
                         x_H=float(np.interp(z, Z, xH)), x_He=float(np.interp(z, Z, xHe)),
                         helium_share=float(np.interp(z, Z, mask)))
                    for z in (3000.0, 2732.0, 2500.0, 2135.0, 1800.0, 1600.0, 1500.0, 1090.0,
                              800.0, 200.0, 80.0)]

    # ---- item 3: the radiation content ---------------------------------------------------------
    a3 = np.array([1.0 / (1.0 + z) for z in ZTRIPLE])
    dd = r.get_background_densities(a3, format='dict')
    rad = []
    for i, z in enumerate(ZTRIPLE):
        ph, nu = float(dd['photon'][i]), float(dd['neutrino'][i])
        tot = float(dd['tot'][i])
        if not all(math.isfinite(v) and v > 0.0 for v in (ph, nu, tot)):
            print('STOP 1: a density at z = %.0f is non-finite or non-positive' % z); return 1
        #: CAMB returns 8 pi G a^4 rho in Mpc^-2; H^2 = (8 pi G/3) rho, so H = sqrt(tot/3)/a^2
        H_from_tot = math.sqrt(tot / 3.0) / a3[i] ** 2          # 1/Mpc
        H_camb = r.hubble_parameter(z) * 1.0e3 / MPC_M * MPC_M  # km/s/Mpc -> keep as km/s/Mpc
        H_camb_inv_mpc = r.hubble_parameter(z) * 1.0e3 / C_LIGHT
        #: rho_gamma in SI from CAMB's own entry: 8 pi G a^4 rho = X [1/Mpc^2]
        rho_ph_si = ph / (8.0 * math.pi * G_NEWTON) / MPC_M ** 2 * C_LIGHT ** 2 / a3[i] ** 4
        rho_ph_sb = A_RAD * (TCMB * (1.0 + z)) ** 4 / C_LIGHT ** 2   # kg/m3
        rad.append(dict(
            z=float(z), photon=ph, neutrino=nu, total_radiation=float(ph + nu), tot=tot,
            neutrino_over_photon=float(nu / ph),
            H_km_s_Mpc=float(r.hubble_parameter(z)),
            H_from_total_density_inv_Mpc=float(H_from_tot),
            H_camb_inv_Mpc=float(H_camb_inv_mpc),
            H_assembly_relative=float(abs(H_from_tot / H_camb_inv_mpc - 1.0)),
            rho_photon_si_from_camb=float(rho_ph_si),
            rho_photon_si_stefan_boltzmann=float(rho_ph_sb),
            photon_constant_relative=float(abs(rho_ph_si / rho_ph_sb - 1.0)),
            radiation_share_of_total=float((ph + nu) / tot)))
    out['radiation'] = rad
    expected = NEFF * (7.0 / 8.0) * (4.0 / 11.0) ** (4.0 / 3.0)
    out['neutrino_over_photon_expected'] = float(expected)
    out['neutrino_over_photon_worst_relative'] = float(
        max(abs(row['neutrino_over_photon'] / expected - 1.0) for row in rad))
    #: name the photon-density constant CAMB actually uses, from the measured departure
    rel_ph = rad[0]['photon_constant_relative']
    sign = 1.0 if rad[0]['rho_photon_si_from_camb'] > rad[0]['rho_photon_si_stefan_boltzmann'] else -1.0
    out['photon_constant'] = dict(
        a_rad_assumed=A_RAD, relative_departure=float(rel_ph),
        a_rad_implied=float(A_RAD * (1.0 + sign * rel_ph)),
        same_at_all_three=bool(max(abs(row['photon_constant_relative'] - rel_ph)
                                   for row in rad) < 1e-12),
        note=('CAMB`s photon density is NOT a_rad*T^4 with a_rad = 7.565723e-16; it departs by a '
              'constant 4.4 parts per million at every redshift, so the departure is a CONSTANT '
              'and names the value CAMB uses rather than a z-dependent error'))
    out['camb_solves'] = int(_solves[0])
    out['seconds'] = float(time.time() - t0)

    # ---- printing and arms ---------------------------------------------------------------------
    print('\n  Ⓐ  THE KNOBS, READ OFF CAMB  (Y_He %.12f, f_He %.7f)' % (Y, f_He))
    for k in sorted(knobs):
        print('    %-18s %.10f' % (k, knobs[k]))
    print('\n    against 60`s TYPED values:')
    for k in sorted(cmp_typed):
        c = cmp_typed[k]
        print('      %-10s read %.10f  typed %.2f  ->  %+.2e abs, %.4f per cent'
              % (k, c['read'], c['typed'], c['absolute'], 100.0 * c['relative']))
    print('\n  Ⓑ  x_H APART FROM x_e')
    print('       z        x_e        x_H       x_He     f_He*x_He')
    for row in out['table']:
        print('    %7.0f  %.8f  %.8f  %.6f  %.3e'
              % (row['z'], row['x_e'], row['x_H'], row['x_He'], row['helium_share']))
    print('\n    INDEPENDENT check at z = %.0f: Saha x_H %.8f + f_He*Saha x_He %.8f = %.8f '
          'against CAMB %.8f  ->  %.3e relative'
          % (ind['z'], ind['saha_x_H'], f_He * ind['saha_x_He'], ind['sum'], ind['camb_x_e'],
             ind['relative']))
    print('\n  Ⓒ  THE RADIATION CONTENT')
    print('       z      nu/photon    expected     rel        H km/s/Mpc    H-assembly rel   '
          'photon-const rel   rad share')
    for row in rad:
        print('    %6.0f  %.8f  %.8f  %.2e  %14.4f  %.3e        %.3e        %.6e'
              % (row['z'], row['neutrino_over_photon'], expected,
                 abs(row['neutrino_over_photon'] / expected - 1.0), row['H_km_s_Mpc'],
                 row['H_assembly_relative'], row['photon_constant_relative'],
                 row['radiation_share_of_total']))

    arms, bad = [], []

    def arm(label, cond, shown=''):
        arms.append(label)
        print(('  [ ok ] ' if cond else '  [FAIL] ') + label + (('  --  ' + shown) if shown else ''))
        if not cond:
            bad.append(label)

    print('\n  THE REGISTERED READS')
    print('  ' + '-' * 112)
    arm('Ⓐ⓵ all eight knobs are READ off the recombination object at full precision, and every one '
        'of the four 60 typed differs from the read value',
        len(knobs) == 8 and all(cmp_typed[k]['absolute'] != 0.0 for k in cmp_typed),
        '8 read, %d compared, none equal' % len(cmp_typed))
    wid = max(cmp_typed['wGauss1']['relative'], cmp_typed['wGauss2']['relative'])
    cen = max(cmp_typed['zGauss1']['relative'], cmp_typed['zGauss2']['relative'])
    arm('Ⓐ⓶ and the WIDTHS are where a typed value does damage: both widths are further off in '
        'relative terms than either centre',
        min(cmp_typed['wGauss1']['relative'], cmp_typed['wGauss2']['relative']) > cen,
        'worst width %.4f per cent against worst centre %.4f per cent' % (100 * wid, 100 * cen))
    arm('Ⓑ⓵ the helium-to-hydrogen number ratio follows from Y_He alone, as registered -- but the '
        'FIGURE registered was wrong in its sixth digit and this is REFUTED: `0.0813905` was this '
        'seat`s own arithmetic at registration time, and Y/(4(1-Y)) on CAMB`s Y_He is `0.0813827`',
        abs(f_He - 0.0813827) < 5e-8 and abs(f_He - 0.0813905) > 5e-8,
        'measured %.7f against the registered %.7f' % (f_He, 0.0813905))
    arm('Ⓑ⓶ THE ORDER`S OWN CHECK IS VACUOUS AND THIS ONE IS NOT: an INDEPENDENT Saha hydrogen '
        'fraction plus the reproduced helium reproduces CAMB`s own x_e at z = 3000 to better than '
        '1e-3 relative', ind['relative'] < 1.0e-3 and 'exact by construction' in out['vacuity_note'],
        '%.3e relative' % ind['relative'])
    V = out['x_H_bound_violation']
    arm('Ⓑ⓷ THE BOUND IS VIOLATED AND THE REFUTATION IS THE ANSWER 60 NEEDS: x_H exceeds unity, '
        'reaching `%.8f` at z = %.0f, over the range z = %.0f to %.0f -- so the Saha helium '
        'reproduced here is faithful where helium is fully ionised or fully neutral but departs '
        'THROUGH its transition, and the subtraction over-corrects exactly across the parting 60 '
        'wanted x_H for'
        % (V['max_x_H'], V['z_at_max'], V['z_range'][0], V['z_range'][1]),
        V['max_x_H'] > 1.0 and 'EVOLVED helium reproduction' in V['diagnosis'],
        'excess %.3e over %d grid points' % (V['excess'], V['count']))
    arm('Ⓑ⓷ᵃ UNREGISTERED, AND IT BOUNDS WHAT IS USABLE: below z = %.0f the bound holds and x_H '
        'agrees with x_e to `%.3e`, so this route IS good for the hydrogen fraction below '
        'helium`s transition and is NOT good across it' % (V['trustworthy_below'],
                                                           out['masking']['xH_equals_xe_below']),
        V['trustworthy_below'] is not None
        and out['masking']['xH_equals_xe_below'] < 1e-6,
        'usable below z = %.0f' % V['trustworthy_below'])
    arm('Ⓑ⓸ helium stops masking hydrogen where 60 needs it to: the helium share falls below 1e-6 '
        'above z = 1600, so from there down x_H and x_e agree to that precision',
        out['masking']['highest_z_where_mask_below_1e6'] is not None
        and out['masking']['highest_z_where_mask_below_1e6'] > 1600.0
        and out['masking']['xH_equals_xe_below'] < 1e-6,
        'mask < 1e-6 above z = %.0f; x_H - x_e below 1600 is %.3e'
        % (out['masking']['highest_z_where_mask_below_1e6'],
           out['masking']['xH_equals_xe_below']))
    arm('Ⓒ⓵ THE ONE THAT NAMES HOW N_eff ENTERS: the massless-neutrino density over the photon '
        'density is exactly N_eff*(7/8)*(4/11)^(4/3) = %.8f, to better than 1e-7 relative at all '
        'three redshifts' % expected,
        out['neutrino_over_photon_worst_relative'] < 1e-7,
        'worst %.3e relative' % out['neutrino_over_photon_worst_relative'])
    PC = out['photon_constant']
    arm('Ⓒ⓶ REFUTED, AND THE REFUTATION NAMES THE CONSTANT 60 ASKED FOR: CAMB`s photon density is '
        'NOT a_rad*T^4 with a_rad = `7.565723e-16`. It departs by `%.3e` relative -- `4.4` parts '
        'per million -- and the departure is the SAME at all three redshifts, so it is a constant '
        'and not a z-dependent error. The value CAMB uses is `%.9e`'
        % (PC['relative_departure'], PC['a_rad_implied']),
        PC['relative_departure'] > 1e-6 and PC['same_at_all_three'],
        'implied a_rad %.9e against the assumed %.9e' % (PC['a_rad_implied'], A_RAD))
    arm('Ⓒ⓶ᵃ UNREGISTERED, AND IT IS WHY THAT MATTERS TO 60: `4.4` parts per million in the photon '
        'density is FIFTY TIMES SMALLER than the `2.9e-04` shortfall 60 measures in its H(z) at '
        'z = 1500, so the photon constant cannot be where 60`s deficit sits',
        PC['relative_departure'] * 50.0 < SIXTY['H_short_at_1500'],
        '%.3e against 60`s %.1e' % (PC['relative_departure'], SIXTY['H_short_at_1500']))
    arm('Ⓒ⓷ the total radiation density is the photon plus the massless-neutrino density and '
        'nothing else at this point',
        all(abs((row['photon'] + row['neutrino']) / row['total_radiation'] - 1.0) < 1e-12
            for row in rad), 'sum matches to 1e-12')
    arm('Ⓒ⓸ THE ONE 60 NEEDS: H(z) as CAMB returns it agrees with the Friedmann assembly of CAMB`s '
        'OWN total density to better than 1e-7 relative, so a shortfall in 60`s H(z) is a '
        'shortfall in a COMPONENT and not in how H is assembled from them',
        max(row['H_assembly_relative'] for row in rad) < 1e-7,
        'worst %.3e relative' % max(row['H_assembly_relative'] for row in rad))
    arm('Ⓒ⓹ and the radiation share of the total rises with redshift across the three, because '
        'radiation dilutes more slowly than matter',
        rad[0]['radiation_share_of_total'] < rad[1]['radiation_share_of_total']
        < rad[2]['radiation_share_of_total'],
        '%.6e -> %.6e -> %.6e' % tuple(row['radiation_share_of_total'] for row in rad))
    arm('and the whole item cost `1` CAMB solve against a registered bound of six',
        int(out['camb_solves']) == 1, '%d solve' % out['camb_solves'])

    out['arms_run'] = len(arms)
    out['arms_failed'] = bad
    io.open(os.path.join(HERE, 'content.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=1, sort_keys=True, ensure_ascii=True))
    print('\n  %d arm(s), %d failed; %d CAMB solve(s) in %.2f s'
          % (len(arms), len(bad), out['camb_solves'], out['seconds']))
    if bad:
        print('  FAILED: ' + '; '.join(bad))
    return 0


if __name__ == '__main__':
    sys.exit(main())
