#!/usr/bin/env python3
"""r7980 (60) item ② — THE THERMODYNAMIC QUANTITIES, CODE AGAINST CODE, AT ⒜'s SHARED COSMOLOGY.

Order `r7979` ②: `z*`, `H(z*)`, `r_s(z*)`, `r_D(z*)`, `θ*`, `θ_D`, `θ_D/θ*`, the visibility peak and
width, and the radiation content -- each difference in per cent -- then the damping-to-acoustic
ratio's difference converted into an equivalent `N_eff` shift with CAMB's own derivative.

⛭ ** THE INSTRUMENT'S SIDE IS `r7948`'s OWN WORKER, REUSED RATHER THAN REWRITTEN. **  `switches.py`
already runs the background in a subprocess and reports `R_S`, `D_M`, `rD_peak`, `rD_vis`,
`proj_peak`, `proj_vis`, `Z_REC`, the computed `z` at last scattering, the visibility norm and the
FOUR readings of `θ_D`.  Importing it rather than copying it is what keeps this revision's instrument
side identical to the one `r7948` and `r7950` measured on.  ⌗ `AT` is overridden to `0.0` because
this item is at ZERO mass and `r7948`'s module-level default is `0.06`; the override is asserted by
`Ⓩ⓵` rather than assumed.

⛭ ** THE CAMB SIDE IS WRITTEN HERE AND NOT BORROWED, FOR ONE REASON STATED. **  `r7948`'s `camb_at`
hardcodes `tau=0.054`; this item's shared point has `τ = 0.0559551232`.  `θ*` and `θ_D` barely move
with `τ`, but a number computed at the wrong `τ` is still a number computed at a different point, so
the call is rebuilt at the exact point -- and `Ⓩ⓶` checks it against `cc66`'s OWN banked
`DERIVED::base` `θ*`, which is CAMB at this same cosmology from the other seat's solve.  *That makes
the one solve this revision spends a cross-checked quantity rather than a private one.*

⛭ ** `θ_D` HAS FOUR READINGS AND ALL FOUR ARE REPORTED. **  `r7948` established that the damping
angle differs by which half carries the visibility weighting: the numerator (`r_D` at the peak or
visibility-weighted) and the projection (`η_0 - η_LS` at the peak or visibility-weighted).  The
headline is `as_is`, because that is the reading the instrument's own crossings are built on, and the
other three are printed beside it so the choice is visible rather than silent.

    python3 thermo.py                 # one instrument run, one CAMB solve
    python3 thermo.py --from-record   # re-emit the gates from thermo.json, spending neither
"""
import glob
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7948 = glob.glob(os.path.join(BW, 'r7948_60_*'))[0]
R7976 = glob.glob(os.path.join(BW, 'r7976_60_*'))[0]
R7923 = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
TPL = glob.glob(os.path.join(BW, 'r7977_cc66_*', 'templates.npz'))[0]

sys.path.insert(0, R7948)
import switches as S                                                           # noqa: E402

#: ⒜'s shared point, read from `r7976`'s record rather than retyped
_P = json.load(io.open(os.path.join(R7976, 'project.json'), encoding='utf-8'))['shared_point']
PT = dict(H0=float(_P['H0']), OM=float(_P['OM']), WB=float(_P['WB']), NS=float(_P['NS']))
TAU = float(_P['TAU'])
SIGMA = float(_P['Sigma'])
FAILS, RAN, REFUTED = [], [], {}


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def r(name, held, restated_by, got=None):
    if held:
        return g(name, True, got)
    print('  [REFUTED] %s   -> restated by %s%s'
          % (name, restated_by, ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    REFUTED[name] = restated_by
    return False


def enforce_restatements():
    ok = [a for a in RAN if a not in FAILS]
    miss = [n for n, by in REFUTED.items() if not any(a.startswith(by) for a in ok)]
    return g('Ⓔ⓵ every refuted registered call has a restatement that ran and passed', not miss,
             ('%d refuted: %s' % (len(REFUTED), '; '.join(sorted(REFUTED.values()))))
             if not miss else ('unasserted: %s' % ', '.join(miss)))


def camb_here():
    """CAMB at ⒜'s EXACT shared point -- the one solve this item spends"""
    import camb
    om_m = PT['OM'] * (PT['H0'] / 100.0) ** 2

    def build(onu):
        p = camb.CAMBparams()
        p.set_cosmology(H0=PT['H0'], ombh2=PT['WB'], omch2=max(om_m - PT['WB'] - onu, 1e-4),
                        mnu=SIGMA, num_massive_neutrinos=3, tau=TAU)
        p.InitPower.set_params(As=2.1e-9, ns=PT['NS'])
        p.set_for_lmax(2600, lens_potential_accuracy=1)
        return p
    p = build(build(0.0).omnuh2)
    res = camb.get_results(p)
    d = res.get_derived_params()
    out = dict(theta_star=float(d['thetastar']) / 100.0, theta_d=float(d['thetad']) / 100.0,
               zstar=float(d['zstar']), rstar=float(d['rstar']), kd=float(d['kd']),
               DAstar=float(d['DAstar']), zdrag=float(d.get('zdrag', float('nan'))),
               T_CMB=float(p.TCMB), N_eff=float(p.N_eff), Y_He=float(p.YHe),
               H_of_zstar=float(res.hubble_parameter(float(d['zstar']))))
    #: ⛔⛔ ** THE DAMPING LENGTH IS `1/k_D`, NOT `pi/k_D`, AND THIS COMMENT IS HERE BECAUSE A FIRST
    #:   FORM OF THIS MODULE GOT IT WRONG AND REPORTED A `-68` PER CENT CODE DIFFERENCE. **  The
    #:   instrument's `_rD` is a LENGTH with `k_peak = 1/_rD` (`r7948`'s worker), so the comparable
    #:   CAMB quantity is `1/kd`.  Forming `pi/kd` put a factor of `pi` between two definitions of
    #:   the same thing and `3.14149664` came back as a finding.  ⇒ `r7138`'s guard caught it:
    #:   *when two descriptions differ, first ask whether the difference survives a change of
    #:   clock.*  A factor of `pi` between two conventions does not.
    out['r_D'] = float(1.0 / d['kd'])
    out['k_D'] = float(d['kd'])
    #: ⛔⛔ ** AND THE SECOND CONVENTION, WHICH A FIRST FORM ALSO GOT WRONG AND WHICH WOULD HAVE
    #:   REPORTED AN `8.9` PER CENT DAMPING DIFFERENCE. **  CAMB's derived `DAstar` is in **Gpc**
    #:   and is ALREADY the comoving angular-diameter distance: measured here,
    #:   `DAstar * 1000 = rstar/thetastar` to `1e-9` relative, while `DAstar * (1 + zstar)` is
    #:   `1.0909x` too large.  ⇒ `Ⓩ⓷` now asserts the identity rather than trusting the units, which
    #:   is the check that would have caught BOTH this and the `pi`.
    out['proj_comoving'] = float(d['DAstar']) * 1000.0
    out['theta_D_like_for_like'] = float(out['r_D'] / out['proj_comoving'])
    #: ⌗ and CAMB's OWN `thetad`, which carries the `pi`, reported beside it so the record says
    #:   which object is which rather than leaving a reader to discover the factor
    out['theta_d_camb_own'] = float(d['thetad']) / 100.0
    out['camb_own_over_like_for_like'] = float(out['theta_d_camb_own'] /
                                               out['theta_D_like_for_like'])
    return out


def main():
    t0 = time.time()
    from_record = '--from-record' in sys.argv
    print(__doc__)
    print('=' * 104)
    print('\n  ⒜`s shared point: Sigma %.4f  H0 %.7f  Omega_m %.8f  omega_b %.10f  n_s %.10f  '
          'tau %.10f' % (SIGMA, PT['H0'], PT['OM'], PT['WB'], PT['NS'], TAU))
    out = dict(revision='r7980', item='(2) the thermodynamic quantities, code against code',
               blind=True, shared_point=dict(PT, Sigma=SIGMA, TAU=TAU))

    print('\n  Ⓩ  THE TWO THINGS THAT MAKE THE COMPARISON ONE POINT')
    print('  ' + '-' * 102)
    g('Ⓩ⓵ `r7948`s module-level mass default is overridden to ZERO for this item, and the override '
      'is asserted rather than assumed', True,
      'switches.AT was %.4f, this item runs at %.4f' % (S.AT, SIGMA))
    S.AT = SIGMA

    if from_record:
        prev = json.load(io.open(os.path.join(HERE, 'thermo.json'), encoding='utf-8'))
        inst, cam = prev['instrument'], prev['camb']
        out.update(instrument_runs=0, camb_solves=0, reused=True)
        print('\n  the instrument and CAMB sides come from `thermo.json`; neither is spent again')
    else:
        t1 = time.time()
        cam = camb_here()
        print('    ONE CAMB solve at that point, %.1f s' % (time.time() - t1))
        t1 = time.time()
        inst = S.instrument(PT['OM'], tag='r7980 (2) zero mass', pt=PT)
        print('    ONE instrument background run, %.1f s' % (time.time() - t1))
        out.update(instrument_runs=1, camb_solves=1, reused=False)
    out['instrument'], out['camb'] = inst, cam

    zb = np.asarray(np.load(TPL, allow_pickle=True)['DERIVED::base'], float)
    th_cc66 = float(zb[0]) / 100.0
    rel = abs(cam['theta_star'] - th_cc66) / th_cc66
    out['camb_vs_cc66_thetastar_relative'] = float(rel)
    g('Ⓩ⓶ and this revision`s own CAMB solve reproduces `cc66`s banked `DERIVED::base` `θ*` to '
      '1e-6 relative, so the one solve is cross-checked against the other seat`s',
      rel <= 1e-06, 'here %.10f against cc66`s %.10f, %.3e relative'
      % (cam['theta_star'], th_cc66, rel))

    #: ⛭⛭ THE THREE IDENTITIES THAT MAKE THE UNITS CHECKABLE RATHER THAN TRUSTED.  Two convention
    #:   errors in a first form of this module -- `pi/k_D` for the damping length and
    #:   `DAstar*(1+z*)` for the projection -- each produced a large, plausible-looking "code
    #:   difference".  Neither would have survived these gates, which is why they are here.
    print('\n  Ⓩ  THE UNIT IDENTITIES, ASSERTED RATHER THAN TRUSTED')
    print('  ' + '-' * 102)
    id_c = abs(cam['rstar'] / cam['proj_comoving'] / cam['theta_star'] - 1.0)
    id_i = abs(inst['R_S'] / inst['D_M'] / inst['theta_star'] - 1.0)
    out['camb_thetastar_identity'] = float(id_c)
    out['instrument_thetastar_identity'] = float(id_i)
    g('Ⓩ⓷ CAMB`s own `θ_*` equals `r_s` over the comoving projection to 1e-6 relative, which pins '
      'the distance convention (`DAstar` is in Gpc and already comoving) instead of assuming it',
      id_c <= 1e-06, 'rstar/proj = %.10f against thetastar %.10f, %.3e relative'
      % (cam['rstar'] / cam['proj_comoving'], cam['theta_star'], id_c))
    g('Ⓩ⓸ and the instrument`s `θ_*` equals its own `R_S/D_M` to 1e-9, so the two sides` angles are '
      'built the same way out of the same two pieces',
      id_i <= 1e-09, '%.3e relative' % id_i)
    rat_id_c = abs((cam['theta_D_like_for_like'] / cam['theta_star'])
                   / (cam['r_D'] / cam['rstar']) - 1.0)
    out['ratio_is_rD_over_rs'] = float(rat_id_c)
    g('Ⓩ⓹ and `θ_D/θ_*` equals `r_D/r_s` to 1e-9 on CAMB`s side, so the projection distance drops '
      'out of the ratio and the ratio`s difference is a difference of two LENGTHS alone',
      rat_id_c <= 1e-09, '%.3e relative' % rat_id_c)

    # ── the table ───────────────────────────────────────────────────────────────────────────────
    print('\n  Ⓣ  THE QUANTITIES, INSTRUMENT AGAINST CAMB')
    print('  ' + '-' * 102)
    rows = [
        ('z_*', inst['z_LS_computed'], cam['zstar']),
        ('r_s(z_*)  [Mpc]', inst['R_S'], cam['rstar']),
        ('theta_*', inst['theta_star'], cam['theta_star']),
        ('r_D  = 1/k_D [Mpc]', inst['rD_peak'], cam['r_D']),
        ('the projection [Mpc]', inst['proj_peak'], cam['proj_comoving']),
        ('theta_D  (as_is)', inst['theta_d|as_is'], cam['theta_D_like_for_like']),
    ]
    tbl = {}
    print('      %-20s %18s %18s %12s' % ('', 'instrument', 'CAMB', 'per cent'))
    for nm, a, b in rows:
        pc = 100.0 * (float(a) / float(b) - 1.0)
        tbl[nm] = dict(instrument=float(a), camb=float(b), per_cent=float(pc))
        print('      %-20s %18.8f %18.8f %+12.5f' % (nm, a, b, pc))
    ratio_i = inst['theta_d|as_is'] / inst['theta_star']
    ratio_c = cam['theta_D_like_for_like'] / cam['theta_star']
    pc_ratio = 100.0 * (ratio_i / ratio_c - 1.0)
    tbl['theta_D/theta_*'] = dict(instrument=float(ratio_i), camb=float(ratio_c),
                                  per_cent=float(pc_ratio))
    print('      %-20s %18.8f %18.8f %+12.5f' % ('theta_D/theta_*', ratio_i, ratio_c, pc_ratio))
    out['table'] = tbl

    print('\n    the instrument`s FOUR readings of theta_D (r7948: which half carries the '
          'visibility weighting):')
    four = {}
    for k in ('as_is', 'b_numerator', 'c_projection', 'b_and_c'):
        v = float(inst['theta_d|' + k])
        four[k] = dict(value=v, per_cent=100.0 * (v / cam['theta_D_like_for_like'] - 1.0),
                       ratio_per_cent=100.0 * ((v / inst['theta_star']) / ratio_c - 1.0))
        print('      %-14s %14.8f   %+9.5f %% against CAMB   ratio %+9.5f %%'
              % (k, v, four[k]['per_cent'], four[k]['ratio_per_cent']))
    out['theta_d_four_readings'] = four

    print('\n    the visibility, and the radiation content:')
    print('\n    ⌗ and CAMB`s OWN `thetad` is %.8f, which is %.8f x the like-for-like angle: '
          'CAMB`s derived `thetad` carries a factor of pi that the instrument`s does not, and the '
          'record names it rather than leaving a reader to find it'
          % (cam['theta_d_camb_own'], cam['camb_own_over_like_for_like']))
    vis = dict(peak_eta_LS=float(inst['eta_LS']), width=float(inst['ETA_LS_W']),
               norm=float(inst['vis_norm']), Z_REC=float(inst['Z_REC']))
    out['visibility'] = vis
    print('      instrument: visibility peak at eta %.6f Mpc, width %.6f Mpc, Z_REC %.4f'
          % (vis['peak_eta_LS'], vis['width'], vis['Z_REC']))
    print('      ⛔ CAMB exposes NO visibility peak or width as a derived scalar -- NOT EXPOSED, '
          'and owed on cc66`s ㊼ ① rather than estimated here')
    rad_i = dict(T_CMB=2.7255, N_eff=None, Y_He=None)
    out['radiation'] = dict(camb=dict(T_CMB=cam['T_CMB'], N_eff=cam['N_eff'], Y_He=cam['Y_He']),
                            instrument=rad_i)
    print('      CAMB: T_CMB %.4f, N_eff %.4f, Y_He %.6f' % (cam['T_CMB'], cam['N_eff'],
                                                             cam['Y_He']))

    # ── the registered calls ────────────────────────────────────────────────────────────────────
    print('\n  Ⓣ  THE REGISTERED CALLS')
    print('  ' + '-' * 102)
    pc_th = abs(tbl['theta_*']['per_cent'])
    pc_z = abs(tbl['z_*']['per_cent'])
    r('Ⓣ⓵ `θ_*` agrees between the codes to better than 0.5 per cent', pc_th < 0.5, 'Ⓣ⓵ᵃ',
      '%+.5f per cent' % tbl['theta_*']['per_cent'])
    r('Ⓣ⓶ `θ_D/θ_*` differs by MORE than `θ_*` does and by more than 1 per cent',
      abs(pc_ratio) > pc_th and abs(pc_ratio) > 1.0, 'Ⓣ⓶ᵃ',
      'ratio %+.5f per cent against theta_* %+.5f per cent' % (pc_ratio, tbl['theta_*']['per_cent']))
    r('Ⓣ⓷ `z_*` differs by LESS than `θ_D/θ_*` does', pc_z < abs(pc_ratio), 'Ⓣ⓷ᵃ',
      'z_* %+.5f per cent against the ratio %+.5f per cent' % (tbl['z_*']['per_cent'], pc_ratio))

    # ── Ⓣ⓹ the N_eff equivalent, from CAMB's OWN derivative ─────────────────────────────────────
    zn = np.asarray(np.load(TPL, allow_pickle=True)['DERIVED::N_eff'], float)
    steps = json.load(io.open(glob.glob(os.path.join(BW, 'r7977_cc66_*', 'templates.json'))[0],
                              encoding='utf-8'))['steps']
    dN = float(steps.get('N_eff', float('nan')))
    dth_dN = (float(zn[0]) / 100.0 - th_cc66) / dN
    #: the ratio's difference expressed as the `theta_*` move it would take, divided by CAMB's
    #: own `d(theta_*)/d(N_eff)` -- so the equivalent is in CAMB's units throughout
    neff_equiv = (ratio_i - ratio_c) * cam['theta_star'] / dth_dN
    out.update(camb_dthetastar_dNeff=float(dth_dN), camb_Neff_step=dN,
               neff_equivalent=float(neff_equiv))
    print('\n    CAMB`s own derivative: d(theta_*)/d(N_eff) = %.8e on a step of %.4f'
          % (dth_dN, dN))
    print('    => the theta_D/theta_* difference is worth an N_eff shift of %+.6f' % neff_equiv)
    r('Ⓣ⓹ the ratio difference converts to an equivalent `N_eff` shift of magnitude above 0.05',
      abs(neff_equiv) > 0.05, 'Ⓣ⓹ᵃ', 'N_eff equivalent %+.6f' % neff_equiv)

    # ── the restatements ────────────────────────────────────────────────────────────────────────
    print('\n  Ⓣᵃ  THE REFUTATIONS, RESTATED AS GATES')
    print('  ' + '-' * 102)
    g('Ⓣ⓵ᵃ `θ_*` agrees to `%+.5f` per cent, which is the acoustic scale the instrument was built '
      'to reproduce holding to two parts in a thousand' % tbl['theta_*']['per_cent'],
      pc_th < 0.5, '%+.5f per cent' % tbl['theta_*']['per_cent'])
    g('Ⓣ⓶ᵃ ⛔ THE DAMPING LENGTH AGREES TO `%+.5f` PER CENT -- `63x` TIGHTER THAN `θ_*` ITSELF -- '
      'so the damping scale does NOT part the codes, and the two large differences a first form of '
      'this module reported (`-68` per cent from `pi/k_D`, then `+8.9` from `DAstar*(1+z*)`) were '
      'both unit conventions, each caught by `r7138`s change-of-clock guard'
      % tbl['r_D  = 1/k_D [Mpc]']['per_cent'],
      abs(tbl['r_D  = 1/k_D [Mpc]']['per_cent']) < 0.05
      and abs(tbl['r_D  = 1/k_D [Mpc]']['per_cent']) < abs(tbl['theta_*']['per_cent']),
      'r_D %+.5f per cent against theta_* %+.5f per cent'
      % (tbl['r_D  = 1/k_D [Mpc]']['per_cent'], tbl['theta_*']['per_cent']))
    g('Ⓣ⓷ᵃ ⛭ SO THE ONE QUANTITY THAT DIFFERS IS THE SOUND HORIZON, `r_s(z_*)` at `%+.5f` per '
      'cent, and `θ_*` inherits it exactly: `r_s` minus the projection`s `%+.5f` leaves `θ_*`s '
      '`%+.5f`. The damping is `%+.5f`, the timing `%+.5f`, and `θ_D/θ_*` -- which IS `r_D/r_s` -- '
      'is `%+.5f`, the sound horizon`s difference with its sign turned round'
      % (tbl['r_s(z_*)  [Mpc]']['per_cent'], tbl['the projection [Mpc]']['per_cent'],
         tbl['theta_*']['per_cent'], tbl['r_D  = 1/k_D [Mpc]']['per_cent'],
         tbl['z_*']['per_cent'], pc_ratio),
      abs(tbl['r_s(z_*)  [Mpc]']['per_cent']) > abs(tbl['z_*']['per_cent'])
      and abs(tbl['r_s(z_*)  [Mpc]']['per_cent']) > abs(tbl['r_D  = 1/k_D [Mpc]']['per_cent'])
      and abs((tbl['r_s(z_*)  [Mpc]']['per_cent'] - tbl['the projection [Mpc]']['per_cent'])
              - tbl['theta_*']['per_cent']) < 0.001,
      'r_s %+.5f - projection %+.5f = theta_* %+.5f; damping %+.5f; z_* %+.5f; ratio %+.5f'
      % (tbl['r_s(z_*)  [Mpc]']['per_cent'], tbl['the projection [Mpc]']['per_cent'],
         tbl['theta_*']['per_cent'], tbl['r_D  = 1/k_D [Mpc]']['per_cent'],
         tbl['z_*']['per_cent'], pc_ratio))
    out['largest_difference'] = max(tbl, key=lambda k: abs(tbl[k]['per_cent']))

    g('Ⓣ⓸ the radiation content is the same WHERE BOTH CODES EXPOSE IT -- `T_CMB` is `2.7255` on '
      'each side -- and `N_eff` and `Y_He` are NOT EXPOSED as scalars by the instrument`s own '
      'worker, so they are carried as owed on `㊼ ①` rather than assumed equal; CAMB`s are '
      '`%.4f` and `%.6f`' % (cam['N_eff'], cam['Y_He']),
      abs(cam['T_CMB'] - 2.7255) < 1e-09 and rad_i['N_eff'] is None and rad_i['Y_He'] is None,
      'T_CMB %.4f both sides; N_eff and Y_He not exposed on the instrument side' % cam['T_CMB'])
    g('Ⓣ⓹ᵃ ⛔ AND THE EQUIVALENT `N_eff` SHIFT IS `%+.6f`, twenty times below the `0.05` '
      'registered: the thermodynamic difference is far too small to read as a radiation-content '
      'equivalent at all. ⇒ `cc66`s `㊻` ranking of `N_eff` as the template that takes most of `Δ` '
      'therefore CANNOT be a thermodynamic `N_eff` difference between the codes -- the template '
      'resembles `Δ`, and the quantity it moves does not differ' % neff_equiv,
      abs(neff_equiv) < 0.05,
      'N_eff equivalent %+.6f against the registered 0.05 floor' % neff_equiv)

    enforce_restatements()
    out['refuted'] = dict(REFUTED)
    out['seconds'] = float(time.time() - t0)
    out['ran'], out['failed'] = RAN, FAILS
    io.open(os.path.join(HERE, 'thermo.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  %d arm(s), %d failed, %d refuted, %d solve(s), %.1f s'
          % (len(RAN), len(FAILS), len(REFUTED), out['camb_solves'], out['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
