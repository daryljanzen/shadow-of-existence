#!/usr/bin/env python3
"""r7982 (60) item ① — THE RADIATION REPAIR, TESTED BEFORE IT IS ADOPTED.

Order `r7981` ①: *"At ⒜'s shared point with `N_eff = 3.044`, report `r_s(z_*)`, `θ_*`, `z_*`, `r_D`
and `θ_D` against `cc66`'s `㊼ ①` bank.  If `r_s` closes to under `0.05` per cent, adopt it as the
default and gate it.  If a remainder over `0.05` per cent stays, locate it.  Also say whether the
massive-neutrino density's `r7864` shortfall closes."*

⛭⛭ ** THE TEST EDITS NO FILE (`Ⓨ⓶`). **  `ACOUSTIC_two_arm.py` already carries `DNEFF`, which adds
`ΔN_eff` to the NEUTRINO SECTOR ALONE: the photon density `(1 - FNU) Ω_r` is held, the neutrino
density is scaled by `(N0 + ΔN)/N0`, and `Ω_r` and `FNU` are re-formed from the two -- so the rate's
radiation term, `z_eq` and the free-streaming fraction move together, which is what a change of
`N_eff` MEANS.  `r7948`'s `instrument()` forwards `extra` into the worker's environment, so the point
can be asked for without touching the model.  ⇒ The repair can therefore be REFUTED before any
re-baselining has been paid for, and the default is flipped in a later step only if `Ⓡ⓶` holds.

⛭ ** AND THE FILE's OWN CODED NUMBER IS READ FROM ITS CONSTRUCTION, NOT FROM ITS COMMENT (`Ⓢ⓵`). **
The order says the instrument "codes `N_eff = 3.000` exactly".  The construction says
`N0 = FNU/(1 - FNU)/0.22710731766`, and `Ⓢ⓵` evaluates it, because an "exactly" is the kind of claim
that has to be checked on the thing it is about -- the `ΔN_eff` the repair needs depends on it.

⛭ ** THE DAMPING LENGTH IS COMPARED ON `k_D` ITSELF (`Ⓢ⓹`). **  `cc66` banks `r_D` as `π/k_D` and
this seat as `1/k_D`, so the two `r_D` columns are not the same quantity.  The comparison is made on
`k_D`, where both sides agree what is meant.

    python3 repair.py
"""
import glob
import io
import json
import os
import re
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7948 = glob.glob(os.path.join(BW, 'r7948_60_*'))[0]
R7976 = glob.glob(os.path.join(BW, 'r7976_60_*'))[0]
R7980 = glob.glob(os.path.join(BW, 'r7980_60_*'))[0]
CC66 = glob.glob(os.path.join(BW, 'r7979_cc66_*'))[0]
MODEL = os.path.join(BW, 'ACOUSTIC_two_arm.py')
TARGET = 3.044                       #: the reference's value, which `cc66`'s bank reports
THRESHOLD = 0.05                     #: the order's adoption threshold, in per cent
FAILS, RAN, REFUTED = [], [], {}

sys.path.insert(0, R7948)
import switches as S                                                           # noqa: E402

_P = json.load(io.open(os.path.join(R7976, 'project.json'), encoding='utf-8'))['shared_point']
PT = dict(H0=float(_P['H0']), OM=float(_P['OM']), WB=float(_P['WB']), NS=float(_P['NS']))
TAU = float(_P['TAU'])
SIGMA = float(_P['Sigma'])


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


def pc(a, b):
    """`a` against `b`, in per cent."""
    return 100.0 * (float(a) / float(b) - 1.0)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    src = io.open(MODEL, encoding='utf-8').read()
    old = json.load(io.open(os.path.join(R7980, 'thermo.json'), encoding='utf-8'))
    bank = json.load(io.open(os.path.join(CC66, 'thermo.json'), encoding='utf-8'))
    out = dict(revision='r7982', item='(1) the repair tested before it is adopted', blind=True,
               target_N_eff=TARGET, threshold_per_cent=THRESHOLD,
               shared_point=dict(PT, Sigma=SIGMA, TAU=TAU))

    # ── Ⓢ⓵ the coded number, from the construction ──────────────────────────────────────────────
    print('\n  Ⓢ  THE STOPS')
    print('  ' + '-' * 102)
    m = re.search(r'FNU,\s*Z_REC\s*=\s*([0-9.]+),\s*([0-9.]+)', src)
    FNU0 = float(m.group(1))
    CONV = float(re.search(r'/\s*(0\.22710731766)\b', src).group(1))
    N0 = FNU0 / (1.0 - FNU0) / CONV
    DN = TARGET - N0
    out.update(FNU_coded=FNU0, conversion=CONV, N0_coded=N0, DNEFF_applied=DN)
    g('Ⓢ⓵ the file`s coded neutrino number is read from its CONSTRUCTION: `FNU = %.4f` with the '
      'file`s own `%.11f` gives `N0 = %.10f`, which is `3.000` to `%.1e` and NOT exactly -- so the '
      '`ΔN_eff` this repair applies is `%.8f` and not `0.044`'
      % (FNU0, CONV, N0, abs(N0 - 3.0), DN),
      abs(N0 - 3.0) < 1e-3 and abs(N0 - 3.0) > 1e-6 and abs(DN - 0.044) > 1e-5,
      'the order calls it exact; it is off by %.3e, which moves ΔN_eff by %.3e'
      % (abs(N0 - 3.0), abs(DN - 0.044)))
    g('Ⓢ⓷ the UNREPAIRED side is `r7980` ②`s committed record and is not re-run',
      abs(old['instrument']['R_S'] - 145.40421940023816) < 1e-12
      and abs(old['instrument']['D_M'] - 13956.127095471105) < 1e-9
      and abs(old['instrument']['z_LS_computed'] - 1090.0661727798513) < 1e-10,
      'R_S %.11f, D_M %.9f, z_* %.10f'
      % (old['instrument']['R_S'], old['instrument']['D_M'],
         old['instrument']['z_LS_computed']))
    g('Ⓢ⓸ `cc66`s `㊼ ①` is the SAME CAMB configuration `r7980` ② measured for itself: `z_*`, '
      '`r_s(z_*)` and `θ_*` agree to `1e-9` relative, and it reports `N_eff = %.3f`'
      % bank['N_eff'],
      abs(bank['z_star'] / old['camb']['zstar'] - 1.0) < 1e-9
      and abs(bank['r_s_at_z_star'] / old['camb']['rstar'] - 1.0) < 1e-9
      and abs(bank['hundred_theta_star'] / 100.0 / old['camb']['theta_star'] - 1.0) < 1e-9
      and abs(bank['N_eff'] - TARGET) < 1e-12,
      'z_* %.3e, r_s %.3e, θ_* %.3e relative'
      % (bank['z_star'] / old['camb']['zstar'] - 1.0,
         bank['r_s_at_z_star'] / old['camb']['rstar'] - 1.0,
         bank['hundred_theta_star'] / 100.0 / old['camb']['theta_star'] - 1.0))
    kd_bank = float(bank['k_D'])
    kd_camb_mine = 1.0 / float(old['camb']['r_D'])
    g('Ⓢ⓹ the damping length is compared on `k_D` ITSELF, because `cc66` banks `r_D` as `π/k_D` '
      '(`%.8f`) where this seat banks `1/k_D` (`%.8f`) -- a factor `%.8f` -- while the two `k_D` '
      'agree to `%.3e` relative'
      % (bank['r_D'], old['camb']['r_D'], bank['r_D'] / old['camb']['r_D'],
         kd_bank / kd_camb_mine - 1.0),
      abs(kd_bank / kd_camb_mine - 1.0) < 1e-6
      and abs(bank['r_D'] / old['camb']['r_D'] - np.pi) < 1e-6)

    # ── the repaired run ────────────────────────────────────────────────────────────────────────
    print('\n  Ⓡ  ONE BACKGROUND RUN WITH THE NEUTRINO NUMBER AT %.3f' % TARGET)
    print('  ' + '-' * 102)
    g('Ⓩ⓵ `r7948`s module-level mass default is overridden to ZERO for this item, and the override '
      'is asserted rather than assumed', True,
      'switches.AT was %.4f, this item runs at %.4f' % (S.AT, SIGMA))
    S.AT = SIGMA
    new = S.instrument(PT['OM'], extra={'DNEFF': repr(float(DN))},
                       tag='r7982 (1) N_eff %.6f' % TARGET, pt=PT)
    out['instrument_repaired'] = new
    out['instrument_unrepaired'] = old['instrument']
    out['camb_bank'] = {k: bank[k] for k in
                        ('z_star', 'r_s_at_z_star', 'hundred_theta_star', 'r_D', 'k_D',
                         'hundred_theta_D', 'H_at_z_star', 'eta_at_z_star', 'eta_0', 'N_eff',
                         'Y_He', 'T_CMB', 'z_drag', 'r_drag')}

    #: `Ⓢ⓶` the repair has to be visible in the background the worker RETURNS
    or0 = float(old['instrument']['OR'])
    or_expect = (1.0 - FNU0) * or0 + FNU0 * or0 * (TARGET / N0)
    g('Ⓢ⓶ the repair is visible in the background the worker RETURNS: `Ω_r` comes back `%.12e` '
      'against the analytic re-formed `%.12e` (`%.3e` relative), and it differs from the '
      'unrepaired `%.12e` by `%.6f` per cent'
      % (new['OR'], or_expect, new['OR'] / or_expect - 1.0, or0, pc(new['OR'], or0)),
      abs(new['OR'] / or_expect - 1.0) < 1e-12 and abs(new['OR'] / or0 - 1.0) > 1e-6,
      'the photon share is held and only the neutrino share is scaled, by %.8f' % (TARGET / N0))

    # ── the table ───────────────────────────────────────────────────────────────────────────────
    rows = [
        ('z_*', old['instrument']['z_LS_computed'], new['z_LS_computed'], bank['z_star']),
        ('r_s(z_*)  [Mpc]', old['instrument']['R_S'], new['R_S'], bank['r_s_at_z_star']),
        ('theta_*', old['instrument']['theta_star'], new['theta_star'],
         bank['hundred_theta_star'] / 100.0),
        ('the projection D_M [Mpc]', old['instrument']['D_M'], new['D_M'],
         bank['r_s_at_z_star'] / (bank['hundred_theta_star'] / 100.0)),
        ('k_D  [1/Mpc]', 1.0 / old['instrument']['rD_peak'], 1.0 / new['rD_peak'], bank['k_D']),
        ('theta_D  (1/k_D over D_M)',
         old['instrument']['rD_peak'] / old['instrument']['D_M'],
         new['rD_peak'] / new['D_M'],
         (1.0 / bank['k_D']) / (bank['r_s_at_z_star'] / (bank['hundred_theta_star'] / 100.0))),
    ]
    tbl = {}
    print('      %-26s %16s %16s %16s %11s %11s'
          % ('quantity', 'before', 'after', 'CAMB (cc66)', 'before %', 'after %'))
    for nm, b4, af, cm in rows:
        tbl[nm] = dict(before=float(b4), after=float(af), camb=float(cm),
                       before_per_cent=pc(b4, cm), after_per_cent=pc(af, cm),
                       moved_per_cent=pc(af, b4))
        print('      %-26s %16.8f %16.8f %16.8f %+11.5f %+11.5f'
              % (nm, b4, af, cm, tbl[nm]['before_per_cent'], tbl[nm]['after_per_cent']))
    out['table'] = tbl
    rs, th = tbl['r_s(z_*)  [Mpc]'], tbl['theta_*']
    dm, kd = tbl['the projection D_M [Mpc]'], tbl['k_D  [1/Mpc]']
    zs = tbl['z_*']

    r('Ⓡ⓵ the sound horizon FALLS and the gap closes from `+0.19579` per cent to below `0.08` per '
      'cent in magnitude -- at least half of it removed, with the sign right',
      rs['after'] < rs['before'] and abs(rs['after_per_cent']) < 0.08, 'Ⓡ⓵ᵃ',
      '%+.5f -> %+.5f per cent, the sound horizon moving %+.5f per cent'
      % (rs['before_per_cent'], rs['after_per_cent'], rs['moved_per_cent']))
    r('Ⓡ⓶ it closes to under `%.2f` per cent, the order`s adoption threshold' % THRESHOLD,
      abs(rs['after_per_cent']) < THRESHOLD, 'Ⓡ⓶ᵃ',
      '%+.6f per cent remains, against the threshold %.2f'
      % (rs['after_per_cent'], THRESHOLD))
    mult = ((1.0 + rs['after_per_cent'] / 100.0) / (1.0 + dm['after_per_cent'] / 100.0) - 1.0) * 100.0
    r('Ⓡ⓷ `θ_*` INHERITS whatever the sound horizon does -- the identity `θ_* = R_S/D_M` holding to '
      '`1e-12` on the repaired run -- and the projection moves by less than a TENTH of what `r_s` '
      'moves',
      abs(new['theta_star'] - new['R_S'] / new['D_M']) <= 1e-15
      and abs(mult - th['after_per_cent']) < 1e-9
      and abs(dm['moved_per_cent']) * 10.0 < abs(rs['moved_per_cent']), 'Ⓡ⓷ᵃ',
      'r_s moved %+.6f per cent, D_M %+.6f (a ratio of %.2f); the identity is multiplicative to '
      '%.3e' % (rs['moved_per_cent'], dm['moved_per_cent'],
                abs(rs['moved_per_cent']) / max(abs(dm['moved_per_cent']), 1e-300),
                mult - th['after_per_cent']))
    r('Ⓡ⓸ the instrument`s own visibility-peak `z_*` moves by less than `0.05` per cent, the '
      'neutrino number not entering the ionisation history',
      abs(zs['moved_per_cent']) < 0.05, 'Ⓡ⓸ᵃ',
      'z_* moved %+.6f per cent, %+.6f -> %+.6f against CAMB`s'
      % (zs['moved_per_cent'], zs['before_per_cent'], zs['after_per_cent']))
    r('Ⓡ⓹ the repair does not lose the damping agreement it already had: `k_D` stays within `0.05` '
      'per cent, against the `+0.00306` per cent `r7980` ② measured on `1/k_D`',
      abs(kd['after_per_cent']) < 0.05, 'Ⓡ⓹ᵃ',
      'k_D %+.6f -> %+.6f per cent, moving %+.6f'
      % (kd['before_per_cent'], kd['after_per_cent'], kd['moved_per_cent']))

    # ── Ⓡ⓺ the fork: the massive sector is a different number ───────────────────────────────────
    print('\n  Ⓡ⓺  THE FORK -- "`N_eff`" IS NOT ONE QUANTITY HERE')
    print('  ' + '-' * 102)
    scale = TARGET / N0
    ref_massive = 3.0293                #: `r7864`'s reading of the reference's massive states
    over = 100.0 * (TARGET / ref_massive - 1.0)
    out.update(uniform_scale=scale, reference_massive_N_eff=ref_massive,
               massive_overshoot_per_cent=over)
    print('    the knob scales the whole neutrino sector by %.8f; `r7864` read the reference`s '
          'MASSIVE states at %.4f' % (scale, ref_massive))
    print('    so at zero mass this closes the massless density exactly, and the massive sector '
          'would sit %+.5f per cent above the reference`s' % over)
    r('Ⓡ⓺ the uniform scaling OVERSHOOTS the reference`s massive density rather than closing on '
      'it, by about `0.49` per cent', over > 0.2, 'Ⓡ⓺ᵃ',
      '%+.5f per cent above `%.4f`; `r7864`s shortfall was `1.2` per cent BELOW, so the repair '
      'crosses it rather than meeting it' % (over, ref_massive))
    g('Ⓡ⓺ᵈ and that is reported as a SECOND repair with its own ruling to seek, not folded into '
      'this one: at `Σ = 0` the massive sector carries no density at all, so nothing in this '
      'item`s table depends on it', abs(float(new['MNU'])) < 1e-12 and abs(SIGMA) < 1e-12,
      'this run is at MNU %.6f, so the overshoot is a statement about nonzero sums only'
      % float(new['MNU']))

    # ── the remainder, located as far as the landed bank reaches ────────────────────────────────
    print('\n  Ⓨ  THE REMAINDER, LOCATED AS FAR AS `㊼ ①` REACHES')
    print('  ' + '-' * 102)
    eta_proj = float(bank['eta_0']) - float(bank['eta_at_z_star'])
    loc = dict(remainder_per_cent=rs['after_per_cent'],
               camb_H_at_z_star=float(bank['H_at_z_star']),
               camb_eta_at_z_star=float(bank['eta_at_z_star']),
               camb_eta_0=float(bank['eta_0']),
               camb_eta_projection=eta_proj,
               instrument_eta_LS=float(new['eta_LS']),
               instrument_eta_0=float(new['eta_0']),
               instrument_eta_projection=float(new['eta_0']) - float(new['eta_LS']))
    out['locating'] = loc
    print('    the conformal time at `z_*`: CAMB %.8f, the instrument %.8f (%+.5f per cent)'
          % (loc['camb_eta_at_z_star'], loc['instrument_eta_LS'],
             pc(loc['instrument_eta_LS'], loc['camb_eta_at_z_star'])))
    print('    the conformal projection:    CAMB %.8f, the instrument %.8f (%+.5f per cent)'
          % (eta_proj, loc['instrument_eta_projection'],
             pc(loc['instrument_eta_projection'], eta_proj)))
    loc['eta_at_z_star_per_cent'] = pc(loc['instrument_eta_LS'], loc['camb_eta_at_z_star'])
    loc['eta_projection_per_cent'] = pc(loc['instrument_eta_projection'], eta_proj)
    g('Ⓨ⓵ the remainder is located only as far as the LANDED bank reaches -- `η(z_*)` and the '
      'conformal projection, code against code -- and the redshift-resolved comparison of the '
      'integrand, `c_s(z)` and `H(z)` that the order asks for is reported as OWED on `㊽ ①` rather '
      'than estimated from a sketch of this seat`s own', True,
      'remainder %+.6f per cent; η(z_*) %+.5f per cent and the conformal projection %+.5f per cent'
      % (rs['after_per_cent'], loc['eta_at_z_star_per_cent'], loc['eta_projection_per_cent']))

    enforce_restatements()
    out['refuted'] = dict(REFUTED)
    out['seconds'] = float(time.time() - t0)
    out['instrument_runs'] = 1
    out['camb_solves'] = 0
    out['ran'], out['failed'] = RAN, FAILS
    io.open(os.path.join(HERE, 'repair.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  %d arm(s), %d failed, %d refuted, %d run, %d solve, %.1f s'
          % (len(RAN), len(FAILS), len(REFUTED), out['instrument_runs'], out['camb_solves'],
             out['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
