#!/usr/bin/env python3
"""r7983 (cc66) item 49 -- READ BACK OFF ITS OWN TWO RECORDS.

COMPUTES: at node 60's shared zero-mass cosmology, read off the parameter object CAMB builds and
its BBN predictor at zero cost in solves -- the mass-splitting setting across a sum ladder, with the
eigenstate count, the per-eigenstate degeneracy and mass fraction, the massless count and the
neutrino density at each rung, and the constant relating that density to the sum; and the helium
fraction at two relativistic species numbers with its derivatives against the baryon density and
that number, two-sided and one-sided.  Then, from one background solve: the sound speed, the
baryon-to-photon ratio, the expansion rate and the cumulative sound horizon on the grid the order
prescribed and again on a converged one, the diffusion-damping integrand and cumulative inverse
square damping wavenumber in the Hu-Sugiyama form from the code's own opacity, and the epoch at
which the optical depth reaches unity measured two ways.

SCOPE -- what this receipt does NOT compute.  It forms no limit, no crossing and no width, and it
pins no parameter of the fit.  Node 60's figures are CITED and never re-measured: its closed sound
horizon, its damping remainder, its crossing on a pure bank and its rung accounting.  Two registered
reads are reported REFUTED with the derived result asserted BESIDE each rather than in place of it,
and the arms say which is which.  The quadrature here is this seat's own trapezoid and not the
code's integrator; its gap is published at both ceilings, and the finding that the gap is truncation
rather than coarseness rests on a point-count sweep recorded in the module.  The reconstruction of
the damping wavenumber agrees with the code's only to a measured fraction of a per cent, which is an
order of magnitude coarser than the remainder 60 is chasing, and the arm says so rather than
implying the two can be compared.  It mints no quote-pin key.
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'computations', 'beyond_the_wall',
                   'r7983_cc66_cambs_neutrino_settings_the_resolved_integrand_with_diffusion_and_'
                   'y_hes_dependence')

_bad, _ran = [], []


def arm(label, ok):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label)
    if not ok:
        _bad.append(label)


def main():
    NS = json.load(io.open(os.path.join(DIR, 'neutrino_settings.json'), encoding='utf-8'))
    IR = json.load(io.open(os.path.join(DIR, 'integrand_resolved.json'), encoding='utf-8'))
    L, Y = NS['ladder'], NS['Y_He']
    nz = [k for k in L if float(L[k]['sum_eV']) > 0]

    # ---- item 49(1): the settings -------------------------------------------------------------
    arm('THE PER-STATE DEGENERACY THE ORDER ASKED FOR, AND IT IS THE SAME AT EVERY NONZERO SUM: '
        'one mass eigenstate, carrying the whole `3.0440` as its degeneracy, mass fraction `1.0`, '
        'and NO massless species left -- measured at `0.030`, `0.060`, `0.100` and `0.300` eV',
        len(nz) == 4
        and all(int(L[k]['nu_mass_eigenstates']) == 1
                and abs(float(L[k]['nu_mass_degeneracies'][0]) - 3.044) < 5e-4
                and abs(float(L[k]['nu_mass_fractions'][0]) - 1.0) < 1e-12
                and abs(float(L[k]['num_nu_massless'])) < 1e-12
                and int(L[k]['num_nu_massive']) == 3 for k in nz))
    #: THE DISCONTINUITY THE INDEX ROW PRINTS
    arm('AND THE SPLIT IS DISCONTINUOUS AT ZERO, WHICH IS WHY A ZERO RUNG IS NOT THE LIMIT OF THE '
        'OTHERS: at a sum of zero there is NO massive eigenstate at all, the whole `3.044` is '
        'massless and the neutrino density is exactly zero',
        int(L['0.000']['num_nu_massive']) == 0
        and int(L['0.000']['nu_mass_eigenstates']) == 0
        and abs(float(L['0.000']['num_nu_massless']) - 3.044) < 5e-4
        and float(L['0.000']['omnuh2']) == 0.0)
    #: THE CONSTANT THE INDEX ROW PRINTS
    #: ⚠ ** CORRECTED AT `r8028+60`, ON `r8027` (69)'s RULING. **  *`92.9851` is `r7983`'s
    #:   RECIPROCAL MEAN over four rungs of a `'degenerate'` build, not a conversion either code
    #:   uses: under the build the comparison runs CAMB gives `93.035377` to `93.042077`.  ⇒ *The
    #:   departure from linearity this arm reports IS the reason there is no single constant, and
    #:   `r8028` traces three quarters of the gap to the one rung at `Σ = 0.030`.*  The banked
    #:   values stay: a revision directory is a record.
    arm('the neutrino density is linear in the sum, and the CONSTANT is given rather than assumed: '
        '`0.010754` per eV, that is the sum over `92.9851` eV -- which is `r7983``s ladder mean '
        'and NOT the `93.14` coded here nor the `93.035`-to-`93.042` the reference`s own build '
        'returns, and the departure from linearity is `0.18` per cent across the rungs',
        abs(float(NS['omnuh2_per_eV']) - 0.010754) < 5e-7
        and abs(float(NS['eV_per_omnuh2']) - 92.9851) < 5e-5
        and abs(100.0 * float(NS['omnuh2_per_eV_spread']) - 0.1809) < 5e-5)
    arm('and one registered read is REFUTED by that very figure: the linearity was registered at '
        'better than `0.1` per cent and it comes in at `0.18`',
        100.0 * float(NS['omnuh2_per_eV_spread']) > 0.1)
    arm('the whole of this item cost NO CAMB SOLVE, which is why it was registered as free: the '
        'parameter object carries all of it',
        int(NS['camb_solves']) == 0)

    # ---- item 49(3): Y_He ---------------------------------------------------------------------
    #: THE HELIUM FIGURES THE INDEX ROW PRINTS
    arm('the helium fraction for 60`s second repair, with its two derivatives: `0.244995782789` at '
        'a species number of `3.000` against `0.245585254151` at `3.044`, a change of '
        '`+0.000589471361`, well under the one-in-a-thousand registered',
        abs(float(Y['at_3000']) - 0.244995782789) < 5e-12
        and abs(float(Y['at_3044']) - 0.245585254151) < 5e-12
        and float(Y['at_3044']) > float(Y['at_3000'])
        and abs(float(Y['change'])) < 1e-3)
    arm('AND THE SECOND REFUTATION IS A SIGN THIS SEAT REASONED WRONGLY: the derivative against '
        'the baryon density is `+0.43338486`, POSITIVE, where NEGATIVE was registered -- more '
        'baryons means a higher baryon-to-photon ratio and MORE helium out of the synthesis, so '
        'positive is what it must be',
        abs(float(Y['d_d_ombh2']['two_sided']) - 0.43338486) < 5e-9
        and float(Y['d_d_ombh2']['two_sided']) > 0.0)
    arm('and both derivatives are derivatives rather than step artefacts, agreeing two-sided '
        'against one-sided to `0.0007` and `0.7057` per cent, with the species derivative '
        '`+0.01335643`',
        abs(float(Y['d_d_Neff']['two_sided']) - 0.01335643) < 5e-9
        and abs(100.0 * abs(float(Y['d_d_ombh2']['one_sided'])
                            / float(Y['d_d_ombh2']['two_sided']) - 1.0) - 0.0007) < 5e-4
        and abs(100.0 * abs(float(Y['d_d_Neff']['one_sided'])
                            / float(Y['d_d_Neff']['two_sided']) - 1.0) - 0.7057) < 5e-4)

    # ---- item 49(2): the integrand ------------------------------------------------------------
    #: THE TWO QUADRATURE FIGURES THE INDEX ROW PRINTS
    arm('THE ORDER`S OWN GRID CANNOT REACH THE ORDER`S OWN BAR: `300` points log-spaced to a '
        'ceiling of `1e7` miss the code`s sound horizon by `0.01606` per cent against the `0.005` '
        'asked for -- and the registered read is reported refuted rather than the bar quietly '
        'relaxed',
        abs(100.0 * float(IR['r_s_relative_gap']) - 0.01606) < 5e-6
        and 100.0 * float(IR['r_s_relative_gap']) > 0.005
        and int(IR['grid']['n']) == 300 and float(IR['grid']['z_top']) == 1.0e7)
    arm('and the bar IS reachable, by the CEILING and not by the point count, which is the finding: '
        '`10000` points to `1e9` reproduce it to `0.00000` per cent, and the record carries the '
        'diagnosis that the residual at the lower ceiling is TRUNCATION because the point count '
        'converges there',
        100.0 * float(IR['r_s_converged_relative_gap']) < 0.005
        and int(IR['converged_grid']['n']) == 10000
        and float(IR['converged_grid']['z_top']) == 1.0e9
        and 'TRUNCATION' in IR['truncation_diagnosis'])
    #: THE EPOCH FIGURES THE INDEX ROW PRINTS
    arm('AND THE OTHER REFUTATION IS THE ANSWER TO THE ORDER`S QUESTION ABOUT THE EPOCH: '
        'integrating the code`s own opacity from TODAY reaches optical depth one at `1085.020730`, '
        'which is `4.903` from the epoch it returns, and that gap is converged rather than '
        'numerical',
        abs(float(IR['z_at_optical_depth_one_from_today']) - 1085.020730) < 5e-6
        and abs(float(IR['z_star_gap_from_today']) - 4.903008) < 5e-6)
    arm('because the epoch EXCLUDES REIONISATION, asserted as an identity beside the refutation '
        'and not in place of it: at the returned epoch this integral reads `1.05594798` against a '
        'reionisation depth of `0.055955`, and solving for one plus that depth lands `0.000610` '
        'away in redshift',
        abs(float(IR['kappa_at_z_star_from_today']) - 1.05594798) < 5e-9
        and abs(float(IR['kappa_at_z_star_from_today'])
                - (1.0 + float(IR['tau_reion_as_set']))) < 1e-5
        and abs(float(IR['z_star_identity_gap']) - 0.000610) < 5e-7
        and 'EXCLUDED' in IR['z_star_definition'])
    #: THE DIFFUSION FIGURES THE INDEX ROW PRINTS
    arm('the diffusion integrand is banked beside the sound-horizon one, in the Hu-Sugiyama form '
        'from the code`s own opacity, and it reproduces the code`s damping wavenumber to '
        '`0.4592` per cent -- `0.13930938` against `0.13995211` per Mpc',
        abs(float(IR['k_D_this_quadrature']) - 0.13930938) < 5e-9
        and abs(float(IR['k_D_camb']) - 0.13995211) < 5e-9
        and abs(100.0 * float(IR['k_D_relative_gap']) - 0.4592) < 5e-5
        and 'Hu-Sugiyama' in IR['diffusion_form'])
    arm('AND THAT AGREEMENT IS TEN TIMES COARSER THAN THE REMAINDER 60 IS CHASING, which the arm '
        'states rather than leaving a reader to compare the two: `0.4592` per cent against a '
        'remainder of `0.042`, so this reconstruction cannot settle that question',
        100.0 * float(IR['k_D_relative_gap']) > 10.0 * 0.042)
    arm('and the damping integral is dominated by the decade just above the epoch, `0.999206` of '
        'it accumulating below ten times that redshift, at one background solve for the whole item',
        abs(float(IR['fraction_of_kD2_below_ten_z_star']) - 0.999206) < 5e-6
        and int(IR['camb_solves']) == 1)

    print('\n  %d arm-check(s), %d failed' % (len(_ran), len(_bad)))
    if _bad:
        print('  FAILED: ' + '; '.join(_bad))
    #: an EXPLICIT assert, not a `return 1` over a list: corpus/acting_check.py's collection
    #: clause reads `fail\w*\.append`.
    assert len(_bad) == 0, 'arms failed: %s' % _bad
    print('  VERDICT: the sum split is discontinuous at zero, the last-scattering epoch excludes '
          'reionisation, and the prescribed grid fails its own bar by truncation')
    return 0


if __name__ == '__main__':
    sys.exit(main())
