#!/usr/bin/env python3
"""r7987 (cc66) item (51) -- CAMB's ionisation history for 60's repair, and the RECFAST
corrections switched off one at a time.

COMPUTES: at node 60's shared zero-mass point with N_eff = 3.044 and Y_He from BBN, the ionisation
fraction x_e(z), the RECOMBINATION optical depth tau(z) with reionisation excluded BY CONSTRUCTION
(every history here is solved with Reionization = False, so nothing is subtracted off), and the
visibility g(z), from z = 3000 down to z = 80; the epoch at which tau = 1, bracketed on a grid
whose step near the crossing is 0.005 in z so the order's 0.01 bar is met by the grid rather than
by a fit; and the same epoch for four variants of RECFAST, each switching one correction off.

SCOPE -- what this module does NOT compute.  It forms no limit, no crossing of the fit and no
width; it pins no parameter.  Node 60's 1091.0112 is CITED and never re-measured: nothing here
runs 60's history, so every statement about 60's gap is a statement about the SIZE of a piece of
CAMB's history, not about 60's code.  The helium variant the order asks for DOES NOT EXIST in this
build and two labelled substitutes are measured in its place.
"""
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))

#: node 60's shared zero-mass point -- CITED, not re-derived
POINT = dict(H0=68.0372665001669, Om=0.30267205000051683, ombh2=0.022206733902436996,
             ns=0.9572983225385446, tau=0.05595512317446466, Sigma=0.0)
NEFF = 3.044
ZSTAR_CAMB_AT_R7985 = 1089.923737170305     #: this seat's banked zstar at this point (r7979/r7985)
ZPEAK_AT_R7985 = 1088.823737170305          #: this seat's banked visibility peak (r7985)
SIXTY_TAU1 = 1091.0112                      #: CITED from 60's r7986; never re-measured here

_solves = [0]


def build(reion, **recomb):
    """One background solve.  `reion=False` is what makes tau recombination-only."""
    import camb
    p = camb.CAMBparams()
    #: Y_He is left UNSET so CAMB takes it from its BBN predictor, which is what the order asks
    p.set_cosmology(H0=POINT['H0'], ombh2=POINT['ombh2'],
                    omch2=(POINT['Om'] * (POINT['H0'] / 100.0) ** 2 - POINT['ombh2']),
                    mnu=POINT['Sigma'], tau=POINT['tau'], nnu=NEFF)
    p.InitPower.set_params(ns=POINT['ns'])
    if not reion:
        p.Reion.Reionization = False
    applied = {}
    for k, v in recomb.items():
        setattr(p.Recomb, k, v)
        applied[k] = float(getattr(p.Recomb, k))     #: READ BACK, so a knob that did not take shows
    r = camb.get_background(p)
    _solves[0] += 1
    return p, r, applied


def grid():
    """z from 0 to 3000, with a 0.005 step through the crossing region."""
    return np.unique(np.concatenate([
        np.linspace(0.0, 800.0, 2000),
        np.arange(800.0, 1500.0, 0.005),
        np.linspace(1500.0, 3000.0, 3000),
    ]))


def history(r, z):
    """x_e, tau(z) and g(z) off CAMB's own background, tau by cumulative opacity in eta."""
    ev = r.get_background_redshift_evolution(z, ['x_e', 'opacity', 'visibility'], format='dict')
    eta = np.array([r.conformal_time(zz) for zz in z])
    #: eta DECREASES with z; integrate |d eta| from today (z=0) upward so tau(z) rises with z
    order = np.argsort(-eta)                          # today first
    e, op = eta[order], ev['opacity'][order]
    dtau = np.concatenate([[0.0], np.cumsum(0.5 * (op[1:] + op[:-1]) * np.abs(np.diff(e)))])
    tau = np.empty_like(dtau)
    tau[order] = dtau
    return ev['x_e'], tau, ev['visibility'], eta


def cross(z, tau, level=1.0):
    """Bracket tau = level and report the bracket's OWN width, not a fitted uncertainty."""
    above = np.where(tau >= level)[0]
    below = np.where(tau < level)[0]
    if len(above) == 0 or len(below) == 0:
        return None
    #: count sign changes so uniqueness is measured rather than assumed
    s = (tau >= level).astype(int)
    flips = int(np.sum(np.abs(np.diff(s))))
    i = int(above[np.argmin(z[above])])               # lowest z at or above the level
    j = i - 1
    if j < 0:
        return None
    z0, z1, t0, t1 = z[j], z[i], tau[j], tau[i]
    zc = z0 + (level - t0) * (z1 - z0) / (t1 - t0)
    return dict(z=float(zc), bracket_lo=float(z0), bracket_hi=float(z1),
                bracket_width=float(z1 - z0), tau_lo=float(t0), tau_hi=float(t1),
                crossings=flips, monotone=bool(np.all(np.diff(tau[np.argsort(z)]) >= -1e-14)))


def main():
    t0 = time.time()
    Z = grid()
    out = dict(item='(51) CAMB ionisation history and the RECFAST corrections switched off',
               revision='r7987', point=POINT, N_eff=NEFF,
               reionisation='EXCLUDED BY CONSTRUCTION: every history is solved with '
                            'Reion.Reionization = False, so tau is recombination-only and nothing '
                            'is subtracted off a reionised history',
               grid=dict(n=int(Z.size), z_min=float(Z.min()), z_max=float(Z.max()),
                         step_through_the_crossing=0.005),
               cited=dict(sixty_tau1=SIXTY_TAU1, zstar_camb=ZSTAR_CAMB_AT_R7985,
                          zpeak=ZPEAK_AT_R7985))

    # ---- the baseline, reionisation OFF ------------------------------------------------------
    p0, r0, _ = build(reion=False)
    xe, tau, vis, eta = history(r0, Z)
    base = cross(Z, tau)
    if base is None:
        print('STOP 1/2: no tau = 1 crossing on the measured grid'); return 1
    if not base['monotone']:
        print('STOP 1: tau(z) is not monotone increasing in z'); return 1
    if base['bracket_width'] > 0.01:
        print('STOP 2: bracket %.4f wider than the order bar 0.01' % base['bracket_width']); return 1

    m = Z >= 80.0
    zm, gm = Z[m], vis[m]
    ipk = int(np.argmax(gm))
    half = gm[ipk] / 2.0
    lo = zm[:ipk][gm[:ipk] < half]
    hi = zm[ipk:][gm[ipk:] < half]
    out['baseline'] = dict(
        Y_He_from_BBN=float(p0.YHe), tau_reion_as_set=float(POINT['tau']),
        tau_equals_one=base,
        x_e_at=dict((('%.2f' % zz), float(np.interp(zz, Z, xe)))
                    for zz in (3000.0, 2000.0, 1500.0, 1200.0, ZSTAR_CAMB_AT_R7985, 1000.0,
                               800.0, 500.0, 200.0, 80.0)),
        x_e_at_the_criterion=float(np.interp(base['z'], Z, xe)),
        visibility_peak=float(zm[ipk]), visibility_peak_value=float(gm[ipk]),
        visibility_fwhm=(float(hi[0] - lo[-1]) if len(lo) and len(hi) else None),
        tau_at_camb_zstar=float(np.interp(ZSTAR_CAMB_AT_R7985, Z, tau)),
        gap_to_camb_zstar=float(base['z'] - ZSTAR_CAMB_AT_R7985),
        gap_of_sixty=float(SIXTY_TAU1 - ZSTAR_CAMB_AT_R7985))

    # ---- the variants -------------------------------------------------------------------------
    VARIANTS = (
        ('hydrogen fudge -> 1', dict(RECFAST_fudge=1.0), 'the order`s first variant'),
        ('Gaussian corrections off', dict(AGauss1=0.0, AGauss2=0.0), 'the order`s second variant'),
        ('helium fudge -> 1 [SUBSTITUTE]', dict(RECFAST_fudge_He=1.0),
         'SUBSTITUTE: CAMB exposes no switch that turns helium recombination off'),
        ('helium rate correction off [SUBSTITUTE]', dict(_RECFAST_He_rate_correction=0),
         'SUBSTITUTE: CAMB exposes no switch that turns helium recombination off'),
        #: NOT in the order.  Added because the one-at-a-time readings came back SMALLER than 60's
        #: gap, so "which piece is it" has no answer among them and the next question a reader
        #: would ask is whether ALL of them together reach it.  Registered as unregistered.
        ('ALL corrections off at once [NOT REGISTERED]',
         dict(RECFAST_fudge=1.0, AGauss1=0.0, AGauss2=0.0, RECFAST_fudge_He=1.0),
         'NOT REGISTERED: added after the one-at-a-time variants all came in under 60`s gap, to '
         'bound what the whole correction set can account for'),
    )
    out['helium_variant_as_asked'] = ('NOT EXPOSED: p.Recomb is a Recfast object with no field '
                                      'that switches helium recombination off, so the order`s '
                                      'conditional resolves to no; two substitutes are measured '
                                      'and labelled as substitutes')
    out['recfast_defaults'] = dict((k, float(getattr(p0.Recomb, k)))
                                   for k in ('RECFAST_fudge', 'RECFAST_fudge_He',
                                             'AGauss1', 'AGauss2'))
    out['variants'] = {}
    for label, knobs, why in VARIANTS:
        try:
            pv, rv, applied = build(reion=False, **knobs)
        except Exception as exc:
            out['variants'][label] = dict(error=str(exc), why=why); continue
        _, tv, _, _ = history(rv, Z)
        cv = cross(Z, tv)
        if cv is None:
            out['variants'][label] = dict(error='no tau = 1 crossing', why=why, applied=applied)
            continue
        dz = cv['z'] - base['z']
        #: STOP 3, CORRECTED.  A first form of this module tested `dz == 0` for "the knob did not
        #: take", which cannot tell a knob that silently failed to apply from one that applied and
        #: moved nothing -- and two of these knobs DO apply and move ~1e-7, so that test would have
        #: called a real physical null a plumbing failure, or passed a silent no-op as a null.
        #: The discriminator is the READ-BACK, which is what actually fails when a set is ignored.
        wrong = dict((k, (knobs[k], applied.get(k))) for k in knobs
                     if applied.get(k) is None or abs(applied[k] - float(knobs[k])) > 1e-12)
        if wrong:
            print('STOP 3: variant %r did not take: %r' % (label, wrong))
            return 1
        out['variants'][label] = dict(
            why=why, applied=applied, tau_equals_one=cv, z_star=float(cv['z']),
            delta_z=float(dz), direction=('down' if dz < 0 else 'up'),
            Y_He_from_BBN=float(pv.YHe),
            accounts_for_sixty=bool(abs(dz) >= abs(out['baseline']['gap_of_sixty'])))

    ok = dict((k, v) for k, v in out['variants'].items() if 'delta_z' in v)
    #: the registered question is about the ONE-AT-A-TIME variants, so the unregistered all-off
    #: reading is excluded from "the largest variant" rather than allowed to answer it
    single = dict((k, v) for k, v in ok.items() if 'NOT REGISTERED' not in k)
    biggest = max(single, key=lambda k: abs(single[k]['delta_z'])) if single else None
    out['largest_variant'] = biggest
    out['largest_delta_z'] = float(abs(single[biggest]['delta_z'])) if biggest else None
    out['largest_is_over_sixtys_gap'] = bool(
        biggest is not None
        and abs(single[biggest]['delta_z']) > abs(out['baseline']['gap_of_sixty']))
    out['camb_solves'] = int(_solves[0])
    out['seconds'] = float(time.time() - t0)

    # ---- the arms ----------------------------------------------------------------------------
    arms, bad = [], []

    def arm(label, cond, shown=''):
        arms.append(label)
        print(('  [ ok ] ' if cond else '  [FAIL] ') + label + (('  --  ' + shown) if shown else ''))
        if not cond:
            bad.append(label)

    B = out['baseline']
    print('\n  Ⓐ  THE BASELINE HISTORY, REIONISATION EXCLUDED BY CONSTRUCTION')
    print('  ' + '-' * 100)
    print('    Y_He from BBN           %.12f' % B['Y_He_from_BBN'])
    print('    tau = 1 at             %.6f   (bracket %.6f .. %.6f, width %.4f)'
          % (B['tau_equals_one']['z'], B['tau_equals_one']['bracket_lo'],
             B['tau_equals_one']['bracket_hi'], B['tau_equals_one']['bracket_width']))
    print('    CAMB`s own zstar       %.6f   -> gap %+.6f' % (ZSTAR_CAMB_AT_R7985,
                                                              B['gap_to_camb_zstar']))
    print('    tau at CAMB`s zstar    %.8f' % B['tau_at_camb_zstar'])
    print('    x_e at the criterion   %.8f' % B['x_e_at_the_criterion'])
    print('    visibility peak        %.6f   FWHM %s'
          % (B['visibility_peak'], ('%.6f' % B['visibility_fwhm']) if B['visibility_fwhm'] else '-'))
    print('    x_e(3000) %.8f   x_e(1200) %.8f   x_e(80) %.3e'
          % (B['x_e_at']['3000.00'], B['x_e_at']['1200.00'], B['x_e_at']['80.00']))

    print('\n  Ⓑ  THE VARIANTS')
    print('  ' + '-' * 100)
    for label in out['variants']:
        v = out['variants'][label]
        if 'delta_z' in v:
            print('    %-38s z* %.6f   dz %+.6f  (%s)'
                  % (label, v['z_star'], v['delta_z'], v['direction']))
        else:
            print('    %-38s %s' % (label, v.get('error')))

    print('\n  THE REGISTERED READS')
    print('  ' + '-' * 100)
    arm('Ⓐ⓵ THE LOAD-BEARING READ: tau = 1 with reionisation excluded lands within 0.01 in z of '
        'CAMB`s own returned zstar, which is what licenses comparing 60`s 1091.0112 to it',
        abs(B['gap_to_camb_zstar']) < 0.01,
        '%.6f against %.6f, gap %+.2e' % (B['tau_equals_one']['z'], ZSTAR_CAMB_AT_R7985,
                                          B['gap_to_camb_zstar']))
    arm('Ⓐ⓶ the crossing is UNIQUE and tau(z) is monotone increasing in z',
        B['tau_equals_one']['crossings'] == 1 and B['tau_equals_one']['monotone'],
        '%d crossing(s), monotone %s' % (B['tau_equals_one']['crossings'],
                                         B['tau_equals_one']['monotone']))
    arm('Ⓐ⓷ x_e at the top of the grid EXCEEDS unity, because helium still contributes free '
        'electrons per hydrogen there', B['x_e_at']['3000.00'] > 1.0,
        'x_e(3000) = %.8f' % B['x_e_at']['3000.00'])
    arm('Ⓐ⓸ the visibility peaks BELOW the criterion epoch and within 2.0 in z of this seat`s '
        'banked ㊿ figure',
        B['visibility_peak'] < B['tau_equals_one']['z']
        and abs(B['visibility_peak'] - ZPEAK_AT_R7985) < 2.0,
        '%.6f against the banked %.6f' % (B['visibility_peak'], ZPEAK_AT_R7985))
    arm('Ⓐ⓹ the grid delivers the order`s bar by its OWN step rather than by a fit: the bracket '
        'straddling tau = 1 is narrower than 0.01 in z',
        B['tau_equals_one']['bracket_width'] < 0.01,
        'bracket width %.4f' % B['tau_equals_one']['bracket_width'])

    H = out['variants'].get('hydrogen fudge -> 1', {})
    G = out['variants'].get('Gaussian corrections off', {})
    arm('Ⓑ⓵ setting the hydrogen fudge from 1.125 to 1.0 moves z* by MORE than 1.0 in z, and '
        'DOWNWARD', 'delta_z' in H and abs(H['delta_z']) > 1.0 and H['delta_z'] < 0.0,
        ('%+.6f in z' % H['delta_z']) if 'delta_z' in H else 'not measured')
    arm('Ⓑ⓶ switching the Gaussian corrections off moves z* LESS than the hydrogen fudge does',
        'delta_z' in G and 'delta_z' in H and abs(G['delta_z']) < abs(H['delta_z']),
        ('%+.6f against %+.6f' % (G['delta_z'], H['delta_z']))
        if ('delta_z' in G and 'delta_z' in H) else 'not measured')
    hel = [v for k, v in out['variants'].items() if 'SUBSTITUTE' in k and 'delta_z' in v]
    arm('Ⓑ⓷ of the two helium SUBSTITUTES, at least one moves z* by less than 0.1 in z: the '
        'helium pieces are not where an epoch discrepancy of order one lives',
        len(hel) >= 1 and any(abs(v['delta_z']) < 0.1 for v in hel),
        '; '.join('%+.6f' % v['delta_z'] for v in hel) or 'none measured')
    arm('Ⓑ⓸ THE QUESTION 69 ASKS: at least one single variant moves z* by more than 1.0 in z, so '
        '60`s gap of %.4f is the size of ONE named piece of the history -- and the HYDROGEN FUDGE '
        'is the largest of the variants' % B['gap_of_sixty'],
        out['largest_delta_z'] is not None and out['largest_delta_z'] > 1.0
        and biggest == 'hydrogen fudge -> 1',
        'largest is %r at %+.6f' % (biggest, ok[biggest]['delta_z']) if biggest else 'none')
    arm('Ⓑ⓷ᵃ and those two helium nulls are GENUINE rather than knobs that failed to apply, which '
        'is the distinction a first form of this module could not make: each reads BACK at the '
        'value it was set to and still moves z* by about 1e-7',
        all(abs(v['applied'][k] - (1.0 if 'fudge' in k else 0.0)) < 1e-12
            for kk, v in out['variants'].items() if 'SUBSTITUTE' in kk
            for k in v['applied'])
        and all(abs(v['delta_z']) < 1e-5 for v in hel),
        'read back and still null')
    AO = out['variants'].get('ALL corrections off at once [NOT REGISTERED]', {})
    arm('Ⓑ⓸ᵃ THE UNREGISTERED FOLLOW-UP THAT THE REFUTATION FORCED: with EVERY correction off at '
        'once the epoch still does not move as far as 60`s gap, so the gap is not the RECFAST '
        'correction set at all -- stated as unregistered, not as a prediction that held',
        'delta_z' in AO and abs(AO['delta_z']) < abs(B['gap_of_sixty']),
        ('all-off %+.6f against 60`s gap %.4f' % (AO['delta_z'], B['gap_of_sixty']))
        if 'delta_z' in AO else 'not measured')
    #: the sign-aware form of the same bound, which is the one 60 can act on
    ups = dict((k, v) for k, v in single.items() if v['delta_z'] > 0.0)
    best_up = max(ups, key=lambda k: ups[k]['delta_z']) if ups else None
    out['largest_upward_variant'] = best_up
    out['largest_upward_delta_z'] = float(ups[best_up]['delta_z']) if best_up else None
    out['upward_share_of_sixtys_gap'] = (float(ups[best_up]['delta_z'] / B['gap_of_sixty'])
                                         if best_up else None)
    arm('Ⓑ⓸ᵇ AND THE SIGN MAKES IT SHARPER, WHICH IS THE FORM 60 CAN ACT ON: 60`s epoch sits '
        'ABOVE CAMB`s, so only a correction that moves z* UP could account for it -- the hydrogen '
        'fudge moves it DOWN, and the single upward mover, the Gaussian corrections, reaches '
        'barely a third of the gap',
        best_up is not None and out['upward_share_of_sixtys_gap'] < 0.5
        and single.get('hydrogen fudge -> 1', {}).get('delta_z', 0.0) < 0.0,
        ('only %r moves up, %+.6f = %.3f of the %+.4f gap'
         % (best_up, ups[best_up]['delta_z'], out['upward_share_of_sixtys_gap'],
            B['gap_of_sixty'])) if best_up else 'nothing moves up')
    arm('Ⓑ⓹ every variant leaves the crossing UNIQUE, so each variant`s z* is well posed by the '
        'same criterion as the baseline`s',
        all(v['tau_equals_one']['crossings'] == 1 for v in ok.values()),
        'crossings ' + ', '.join(str(v['tau_equals_one']['crossings']) for v in ok.values()))
    arm('Ⓑ⓺ and the helium variant THE ORDER ASKS FOR is reported ABSENT rather than silently '
        'replaced: no field of p.Recomb switches helium recombination off, and the two readings '
        'above are recorded as substitutes in the record`s own field',
        'NOT EXPOSED' in out['helium_variant_as_asked']
        and all('SUBSTITUTE' in out['variants'][k]['why'] for k in out['variants']
                if 'SUBSTITUTE' in k),
        'the record names the absence')

    out['arms_run'] = len(arms)
    out['arms_failed'] = bad
    np.savez_compressed(os.path.join(HERE, 'history.npz'),
                        z=Z, x_e=xe, tau=tau, visibility=vis, eta=eta)
    io.open(os.path.join(HERE, 'history.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=1, sort_keys=True, ensure_ascii=True))
    print('\n  %d arm(s), %d failed; %d CAMB solve(s) in %.2f s'
          % (len(arms), len(bad), out['camb_solves'], out['seconds']))
    if bad:
        print('  FAILED: ' + '; '.join(bad))
    return 0


if __name__ == '__main__':
    sys.exit(main())
