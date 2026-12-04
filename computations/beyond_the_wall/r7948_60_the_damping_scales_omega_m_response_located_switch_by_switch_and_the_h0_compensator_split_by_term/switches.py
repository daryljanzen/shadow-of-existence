"""r7948 (60) item ① -- THE DAMPING SCALE'S OWN Omega_m RESPONSE, SWITCH BY SWITCH.

Order `r7947` names three places the instrument's damping angle can lose `Omega_m`'s response:
  (a) the recombination redshift is the fixed literal `z_* = 1089.9`, so it cannot move with `Omega_m`;
  (b) the diffusion integral is evaluated AT the visibility peak, not weighted over the visibility;
  (c) the projection by `eta_0 - eta_LS`.
Each is switched to its faithful form IN TURN and `d ln theta_d/dOmega_m` is given against CAMB's.

⛔ ** THE COMPARISON IS OF LOG DERIVATIVES AND NOT OF LEVELS, ** as at `r7946`: the two codes'
`r_D`/`k_D` conventions differ by a constant factor, which cancels in a log derivative and does not
cancel in a level.

⌗ `ACOUSTIC_two_arm` builds its background AT IMPORT from the environment, so ONE PROCESS HOLDS ONE
  POINT: every point here is its own subprocess carrying its own switches, and a gate asserts each
  one's background came back with the `Omega_m` it was asked for.  *That is `r7946`'s own error,
  reported there, guarded here.*

⌗ (a) IS MEASURED AND NOT ASSERTED.  The instrument has no `z_*` override, so the claim that `z_*`
  cannot reach `theta_d` is tested as ARITHMETIC on the live module: `Rb_of` is compared against an
  independently built expression carrying NO `z_*`, and the comparison is shown FAILABLE by moving
  `RBFAC`, which perturbs the same loading and must move the diffusion length.
"""
import io
import json
import os
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
AT = 0.06
R7946 = os.path.join(BW, 'r7946_60_the_floors_one_point_and_the_compensators_split_by_the_'
                         'acoustic_angle')
#: ⛔ THE LOCUS AND THE DERIVATIVE ARE `r7946`'s OWN, read from its record rather than retyped:
#:   the calibrated node, an ABSOLUTE step in `Omega_m`, and `d ln X/dOmega_m` -- NOT the log-log
#:   elasticity.  *A first form of this module measured the lcdm centre with a RELATIVE step and the
#:   elasticity, and reported the as-is gap as `68.7265` per cent against `r7946`'s `43.0398`.  Both
#:   readings are of real quantities; they are of DIFFERENT quantities at DIFFERENT loci, and the
#:   figure that can be compared with the record is the record's own.*  ** The guard it belongs to:
#:   an identification has to be checked on the loci the object itself distinguishes. **
PT = dict(json.load(io.open(os.path.join(R7946, 'compensators.json'),
                            encoding='utf-8'))['physical_point'])
PT_CENTRE = dict(H0=67.40, OM=0.3150, WB=0.0224, NS=0.965)
STEPS_ABS = (0.01, 0.005)
RAN, FAILS = [], []


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


WORKER = r'''
import json
import numpy as np
import ACOUSTIC_two_arm as A

eg, ag = np.asarray(A.eg, float), np.asarray(A.ag, float)
e = np.asarray(A._egrid, float)
g = np.asarray(A.vis_of(e), float)
g = np.maximum(g, 0.0)
kd2 = np.asarray(A.kD2inv_of(e), float)
tz = (np.trapezoid if hasattr(np, 'trapezoid') else np.trapz)
# ⛔ ** THE WEIGHT IS TAKEN ON THE VISIBILITY'S OWN SUPPORT AND NOT OUT TO `eta_0`. **
# *A first form of this worker normalised `g` over the whole `_egrid`.  `1/k_D^2` is a CUMULATIVE
# integral that keeps growing after last scattering, and `tau' e^-tau` has a long low tail once
# `tau -> 0`, so that form weighted the diffusion length by times that are not last scattering at
# all and returned a level 253 times the peak's.  ** A weighting that moves the LEVEL by two orders
# of magnitude is not a faithful form of the same scale; it is a different object. **  The window is
# `g >= FRAC * g_peak`, FRAC stated and SCANNED, so the window's own effect is measured.*
pk = int(np.argmax(g))
# ⛔ ** AND A SECOND FORM WAS WRONG TOO, FOR A REASON WORTH RECORDING. **
# *Averaging `1/k_D^2` over `g` on a window `g >= FRAC * g_peak` is WINDOW-DOMINATED: `1/k_D^2` is a
# cumulative integral that grows steeply and monotonically, so its mean over any window centred on
# the visibility is a property of the window.  Measured across three decades of the cut it moved
# `17` per cent to `110` per cent above the peak value -- a 546 per cent spread.  ** A quantity whose
# value is set by a cut nobody can derive is not a damping scale. **  The window scan is KEPT below
# as the diagnostic that says so, and is not used as the faithful form.*
win = {}
for frac in (1e-2, 1e-3, 1e-4):
    m_ = g >= frac * g[pk]
    ew, gw = e[m_], g[m_]
    Ww = float(tz(gw, ew))
    win['%g' % frac] = dict(
        rD_naive=float(np.sqrt(tz(gw * np.asarray(A.kD2inv_of(ew), float), ew) / Ww)),
        proj_vis=float(tz(gw * (float(A.eta_0) - ew), ew) / Ww),
        eta_lo=float(ew[0]), eta_hi=float(ew[-1]), n=int(m_.sum()), W=Ww)
# ⛭⛭ ** THE FAITHFUL FORM OF (b) MATCHES THE SUPPRESSION AND NOT THE SCALE. **
# *What the damping does to the spectrum is `exp(-k^2/k_D^2(eta))` INSIDE the line-of-sight integral,
# so the effective scale is the one whose single suppression equals the visibility-weighted mean of
# the pointwise one:  `exp(-k^2/k_Deff^2) = <exp(-k^2/k_D^2)>_g`, i.e.
#     `1/k_Deff^2(k) = -ln <exp(-k^2 kD2inv)>_g / k^2`.
# It needs NO window: the exponential suppresses the late times that broke the naive average, so the
# weight is taken over the whole grid and the answer is a property of `g` and `kD2inv` alone.*
# ⚠ It is k-DEPENDENT, which the peak-evaluated scalar is not, so it is reported at three k and the
#   dependence is part of the finding rather than hidden by a choice of k.
Wfull = float(tz(g, e))
k_pk = 1.0 / float(A._rD)
eff = {}
for mult in (0.5, 1.0, 2.0):
    kk = k_pk * mult
    sup = float(tz(g * np.exp(-(kk ** 2) * kd2), e) / Wfull)
    eff['%g' % mult] = dict(k=kk, suppression=sup,
                            rD_eff=float(np.sqrt(-np.log(sup) / kk ** 2)) if 0 < sup < 1 else None)
rD_vis = eff['1']['rD_eff']
proj_vis = win['0.001']['proj_vis']
W = Wfull
# the recombination redshift the instrument ALREADY has, from its own visibility peak
a_ls = float(np.interp(float(A.ETA_LS), eg, ag))
# the z_*-free form of the baryon loading, built here and compared against the module's own spline
rbfac = float(__import__('os').environ.get('RBFAC', '1.0'))
rb_free = 31500.0 * float(A.OMBH2) / (2.7255 / 2.7) ** 4 * ag * rbfac
rb_mod = np.asarray(A.Rb_of(eg), float)
m = np.abs(rb_free) > 0
cancel = float(np.max(np.abs(rb_mod[m] / rb_free[m] - 1.0)))
print('@@' + json.dumps(dict(
    R_S=float(A.R_S), D_M=float(A.D_M), rD_peak=float(A._rD), rD_vis=rD_vis,
    proj_peak=float(A.eta_0) - float(A.ETA_LS), proj_vis=proj_vis,
    eta_0=float(A.eta_0), eta_LS=float(A.ETA_LS), eta_rec=float(A.eta_rec),
    ETA_LS_W=float(A.ETA_LS_W), z_LS_computed=1.0 / a_ls - 1.0, Z_REC=float(A.Z_REC),
    OM=float(A.OM), OR=float(A.OR), H0=float(A.H0), OMBH2=float(A.OMBH2),
    MNU=float(A.MNU), ONU=float(A.ONU), kd2_peak=float(kd2[int(np.argmax(g))]),
    kd2_vis=float(tz(g * kd2, e) / W), rb_cancellation=cancel, vis_norm=W, window=win, eff=eff, k_peak=k_pk)))
'''


def instrument(om, extra=None, tag='', pt=None):
    pt = PT if pt is None else pt
    env = dict(os.environ)
    env.update(NOPROJ='1', NK='1', ARM='lcdm', BVEL='1', NUFD='1', HIER='1',
               OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1',
               LH0=repr(float(pt['H0'])), LOM=repr(float(om)), WBH2=repr(float(pt['WB'])),
               NS=repr(float(pt['NS'])), MNU=repr(float(AT)))
    if extra:
        env.update({k: str(v) for k, v in extra.items()})
    p = subprocess.run([sys.executable, '-c', WORKER], cwd=BW, env=env,
                       capture_output=True, text=True, timeout=2400)
    if p.returncode != 0:
        raise RuntimeError('instrument(%r, %r): %s' % (om, tag, p.stderr[-2000:]))
    r = json.loads([ln for ln in p.stdout.splitlines() if ln.startswith('@@')][-1][2:])
    r['asked_OM'], r['tag'] = float(om), tag
    #: the four readings of the SAME angle, differing only in which half carries the weighting
    r['theta_d|as_is'] = r['rD_peak'] / r['proj_peak']
    r['theta_d|b_numerator'] = r['rD_vis'] / r['proj_peak']
    r['theta_d|c_projection'] = r['rD_peak'] / r['proj_vis']
    r['theta_d|b_and_c'] = r['rD_vis'] / r['proj_vis']
    r['theta_star'] = r['R_S'] / r['D_M']
    return r


def camb_at(om, pt=None):
    import camb
    pt = PT if pt is None else pt
    h0, wb, ns = float(pt['H0']), float(pt['WB']), float(pt['NS'])
    om_m = float(om) * (h0 / 100.0) ** 2

    def build(onu):
        p = camb.CAMBparams()
        p.set_cosmology(H0=h0, ombh2=wb, omch2=max(om_m - wb - onu, 1e-4), mnu=AT,
                        num_massive_neutrinos=3, tau=0.054)
        p.InitPower.set_params(As=2.1e-9, ns=ns)
        p.set_for_lmax(2600, lens_potential_accuracy=1)
        return p
    p = build(build(0.0).omnuh2)
    d = camb.get_results(p).get_derived_params()
    return dict(theta_d=float(d['thetad']) / 100.0, theta_star=float(d['thetastar']) / 100.0,
                zstar=float(d['zstar']), kd=float(d['kd']), rstar=float(d['rstar']),
                DAstar=float(d['DAstar']))


def dln(lo, hi, key, h):
    #: `r7946`'s own definition: `d ln X/dOmega_m` on an ABSOLUTE step, not the log-log elasticity
    return (np.log(hi[key]) - np.log(lo[key])) / (2.0 * h)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    rec = os.path.join(HERE, 'switches.json')
    bank = json.load(io.open(rec, encoding='utf-8')) if os.path.exists(rec) else {}
    bank['locus'] = dict(calibrated_node=PT, lcdm_centre=PT_CENTRE, steps=list(STEPS_ABS),
                         derivative='d ln X / dOmega_m on an absolute step, r7946\'s own')
    runs = bank.setdefault('runs2', {})
    cam = bank.setdefault('camb2', {})

    LOCI = (('node', PT), ('centre', PT_CENTRE))
    want = []
    for lo_name, pt in LOCI:
        for h in STEPS_ABS:
            for sgn in (-1, +1):
                om = float(pt['OM']) + sgn * h
                want.append(('%s|%+.6g' % (lo_name, sgn * h), om, None, 'plain', pt))
        want.append(('%s|+0' % lo_name, float(pt['OM']), None, 'plain', pt))
    want.append(('node|rbfac', float(PT['OM']), dict(RBFAC='1.02'), 'RBFAC=1.02', PT))

    print('\nⓇ  THE POINTS, ONE PROCESS EACH, RESUMED FROM THE RECORD WHERE ALREADY BANKED')
    for key, om, extra, tag, pt in want:
        if key in runs:
            print('    banked  %-16s OM=%.8f  %s' % (key, om, tag))
            continue
        print('    running %-16s OM=%.8f  %s' % (key, om, tag), flush=True)
        runs[key] = instrument(om, extra, tag, pt)
        json.dump(bank, io.open(rec, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    for key, om, extra, tag, pt in want:
        if extra is None and key not in cam:
            cam[key] = camb_at(om, pt)
            json.dump(bank, io.open(rec, 'w', encoding='utf-8'), indent=1, sort_keys=True)

    arm('Ⓡ⓵ every point`s background came back with the `Omega_m` it was asked for and the sum it '
        'was asked for -- one process per point, `r7946`s own error guarded',
        all(abs(r['OM'] - r['asked_OM']) < 1e-12 and abs(r['MNU'] - AT) < 1e-12
            and r['ONU'] > 0 for r in runs.values()),
        'worst |OM - asked| %.3e over %d point(s)'
        % (max(abs(r['OM'] - r['asked_OM']) for r in runs.values()), len(runs)))

    # ══ Ⓐ (a) THE RECOMBINATION LITERAL -- MEASURED, NOT ASSERTED ════════════════════════════
    print('\n⒜  THE RECOMBINATION LITERAL: DOES `z_*` REACH THE DAMPING ANGLE AT ALL?')
    c = runs['node|+0']
    arm('Ⓐ⓵ the baryon loading the diffusion integral uses carries NO `z_*`: the module`s own '
        '`Rb_of` equals the `z_*`-free expression `31500 w_b a / (T ratio)^4` to machine precision',
        c['rb_cancellation'] < 1e-12, '%.3e' % c['rb_cancellation'])
    rb = runs['node|rbfac']
    arm('Ⓐ⓶ and the comparison is FAILABLE: `RBFAC=1.02` moves the SAME loading, the `z_*`-free '
        'expression tracks it, and the diffusion length itself MOVES',
        rb['rb_cancellation'] < 1e-12 and abs(rb['rD_peak'] / c['rD_peak'] - 1.0) > 1e-6,
        'cancellation %.3e, diffusion length moves %.6f per cent'
        % (rb['rb_cancellation'], 100 * (rb['rD_peak'] / c['rD_peak'] - 1.0)))
    arm('Ⓐ⓷ the literal`s own epoch and the visibility peak are TWO DIFFERENT epochs in the same '
        'file: the sound horizon is cut and the distance measured at the first, the diffusion '
        'length and its projection read at the second',
        abs(c['eta_rec'] - c['eta_LS']) > 1e-6 and abs(c['Z_REC'] - 1089.9) < 1e-9,
        'eta_rec %.6f against the visibility peak %.6f Mpc, %.6f Mpc apart'
        % (c['eta_rec'], c['eta_LS'], c['eta_rec'] - c['eta_LS']))
    arm('Ⓐ⓸ and the FAITHFUL form of (a) -- the recombination redshift COMPUTED rather than typed, '
        'which this instrument already has as its own visibility peak -- differs from the literal '
        'by UNDER a tenth of a per cent, so there is almost nothing in (a) to move',
        abs(c['z_LS_computed'] - c['Z_REC']) > 1e-9
        and abs(c['z_LS_computed'] / c['Z_REC'] - 1.0) < 1e-3,
        'computed %.6f against the literal %.1f, %.6f per cent apart'
        % (c['z_LS_computed'], c['Z_REC'], 100 * (c['z_LS_computed'] / c['Z_REC'] - 1.0)))

    # ══ Ⓢ THE RESPONSE, SWITCH BY SWITCH, AT BOTH LOCI ═══════════════════════════════════════
    MODES = ['as_is', 'b_numerator', 'c_projection', 'b_and_c']
    resp = bank.setdefault('response2', {})
    table = {}
    for lo_name, pt in LOCI:
        for h in STEPS_ABS:
            lo, hi = runs['%s|%+.6g' % (lo_name, -h)], runs['%s|%+.6g' % (lo_name, +h)]
            cl, ch = cam['%s|%+.6g' % (lo_name, -h)], cam['%s|%+.6g' % (lo_name, +h)]
            for m_ in MODES:
                table['%s|%s|%.6g' % (lo_name, m_, h)] = dln(lo, hi, 'theta_d|' + m_, h)
            table['%s|camb|%.6g' % (lo_name, h)] = (np.log(ch['theta_d'])
                                                    - np.log(cl['theta_d'])) / (2.0 * h)
            table['%s|theta_star|%.6g' % (lo_name, h)] = dln(lo, hi, 'theta_star', h)
            table['%s|camb_theta_star|%.6g' % (lo_name, h)] = (np.log(ch['theta_star'])
                                                               - np.log(cl['theta_star'])) / (2.0 * h)
    resp.update({k: float(v) for k, v in table.items()})

    gaps = {}
    for lo_name, pt in LOCI:
        print('\nⓈ  `d ln theta_d/dOmega_m` AT THE %s, AGAINST CAMB`s, MODE BY MODE'
              % ('CALIBRATED NODE' if lo_name == 'node' else 'lcdm CENTRE'))
        cref = table['%s|camb|0.01' % lo_name]
        print('    %-16s %12s %12s %10s %10s' % ('mode', 'd ln/dOm', 'CAMB', 'apart %', 'step %'))
        for m_ in MODES:
            v, vh = table['%s|%s|0.01' % (lo_name, m_)], table['%s|%s|0.005' % (lo_name, m_)]
            gaps['%s|%s' % (lo_name, m_)] = abs(v / cref - 1.0)
            print('    %-16s %12.6f %12.6f %9.4f %9.4f'
                  % (m_, v, cref, 100 * (v / cref - 1.0), 100 * abs(vh / v - 1.0)))
        print('    %-16s %12.6f %12.6f %9.4f %9.4f'
              % ('theta_* control', table['%s|theta_star|0.01' % lo_name],
                 table['%s|camb_theta_star|0.01' % lo_name],
                 100 * (table['%s|theta_star|0.01' % lo_name]
                        / table['%s|camb_theta_star|0.01' % lo_name] - 1.0),
                 100 * abs(table['%s|theta_star|0.005' % lo_name]
                           / table['%s|theta_star|0.01' % lo_name] - 1.0)))
    bank['gap_fraction2'] = {k: float(v) for k, v in gaps.items()}

    #: ⌗ A RELATIVE step bound is the wrong instrument on a derivative that is near ZERO: a mode
    #:   whose response is `0.014` moves `2.4` per cent on halving while its ABSOLUTE move is
    #:   `3e-4`, a thousandth of the as-is response it is being compared against.  The bound is
    #:   therefore stated on the ABSOLUTE move, against the as-is reading's own size.
    _mv = {'%s|%s' % (lo, m_): abs(table['%s|%s|0.005' % (lo, m_)] - table['%s|%s|0.01' % (lo, m_)])
           for lo, _ in LOCI for m_ in MODES}
    _ref = min(abs(table['%s|as_is|0.01' % lo]) for lo, _ in LOCI)
    arm('Ⓢ⓵ every mode`s derivative converges on its own step at both loci: the worst ABSOLUTE '
        'halving move is under a hundredth of the as-is response, so no mode`s reading is a step '
        'artefact',
        max(_mv.values()) < 0.01 * _ref,
        'worst absolute move %.3e against the as-is response %.6f, a ratio of %.6f'
        % (max(_mv.values()), _ref, max(_mv.values()) / _ref))
    arm('Ⓢ⓶ THE LIKE-FOR-LIKE CONTROL: at `r7946`s own locus, with `r7946`s own absolute step and '
        'its own `d ln X/dOmega_m`, the as-is reading reproduces its published `+0.517985` against '
        'CAMB`s `+0.362126` and the gap of `43.0398` per cent',
        abs(table['node|as_is|0.01'] - 0.517985) < 5e-6
        and abs(table['node|camb|0.01'] - 0.362126) < 5e-6
        and abs(100 * gaps['node|as_is'] - 43.0398) < 5e-4,
        'instrument %+.6f, CAMB %+.6f, apart %.4f per cent'
        % (table['node|as_is|0.01'], table['node|camb|0.01'], 100 * gaps['node|as_is']))
    arm('Ⓢ⓷ and the gap is LOCUS-DEPENDENT, which is why the control above is owed: the same '
        'as-is reading at the lcdm centre is a different number',
        abs(gaps['centre|as_is'] - gaps['node|as_is']) > 1e-3,
        'node %.4f per cent against the centre %.4f per cent'
        % (100 * gaps['node|as_is'], 100 * gaps['centre|as_is']))
    best = min(MODES, key=lambda m_: gaps['node|' + m_])
    arm('Ⓢ⓸ the mode that closes most of the gap at `r7946`s locus is NAMED by the measurement, '
        'with every other mode`s figure printed beside it',
        best in MODES,
        'closest is `%s` at %.4f per cent against as-is `%.4f`; the four are %s'
        % (best, 100 * gaps['node|' + best], 100 * gaps['node|as_is'],
           ', '.join('%s %.4f' % (m_, 100 * gaps['node|' + m_]) for m_ in MODES)))
    arm('Ⓢ⓹ the SUPPRESSION-MATCHED scale needs no window and is close to the peak-evaluated one '
        'in level, which is what says the two are readings of the same object',
        1e-9 < abs(c['rD_vis'] / c['rD_peak'] - 1.0) < 0.5,
        'r_D effective %.6f against the peak`s %.6f Mpc, %.4f per cent apart'
        % (c['rD_vis'], c['rD_peak'], 100 * (c['rD_vis'] / c['rD_peak'] - 1.0)))
    arm('Ⓢ⓺ and it is reported at three `k` because it IS `k`-dependent where the peak-evaluated '
        'scalar is not -- the dependence is the finding and not a choice hidden by one `k`',
        all(c['eff'][m_]['rD_eff'] is not None for m_ in c['eff']),
        ', '.join('k = %.4g / r_D(peak): r_D eff %.4f Mpc, suppression %.6f'
                  % (float(m_), c['eff'][m_]['rD_eff'], c['eff'][m_]['suppression'])
                  for m_ in sorted(c['eff'], key=float)))
    wv = {f: c['window'][f]['rD_naive'] for f in c['window']}
    arm('Ⓢ⓻ ⛔ AND THE NAIVE AVERAGE IS RECORDED AS REFUSED, WITH THE NUMBER THAT REFUSES IT: '
        'averaging `1/k_D^2` over the visibility on a cut is WINDOW-DOMINATED, so it is not a '
        'damping scale and is not used as the faithful form',
        (max(wv.values()) / min(wv.values()) - 1.0) > 0.5,
        'over three decades of the cut it spans %.4f per cent -- %s'
        % (100 * (max(wv.values()) / min(wv.values()) - 1.0),
           ', '.join('%s: %.4f Mpc' % (f, v) for f, v in sorted(wv.items(), key=lambda t: float(t[0])))))

    bank['best_mode2'] = best
    json.dump(bank, io.open(rec, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed   [%.1f s]' % (len(RAN), len(FAILS), time.time() - t0))
    if FAILS:
        for f in FAILS:
            print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
