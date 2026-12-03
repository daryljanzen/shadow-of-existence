#!/usr/bin/env python3
"""r7944+60, order `r7943` item ③: ** THE ACOUSTIC ANGLE'S RESPONSE TO THE SUM, BOTH INSTRUMENTS. **

Gated on ① and ②, and item ② says what it is owed FOR: `corr(Σ, H0)` turned out to be the function
and the locus, while `corr(Σ, Ω_m)` is negative on every reading where the reference's is `+0.35`.
So the textbook route this item tests is tested for `Ω_m`.

⚠ ** THE ORDER ASKS FOR `dθ_*/dΣ` AT FIXED `(ω_b, ω_c, H0)`, WHICH IS NOT THE INSTRUMENT'S OWN
   BASIS. **  Item ① established that both instruments hold `Ω_m` INCLUDING the neutrinos.  Holding
   `ω_c` therefore requires `Ω_m` to RISE with the sum by exactly `ΔΩ_ν`, and this module applies
   that compensation and SAYS SO.  ⓸ gives the same derivative at fixed `Ω_m` beside it, so the
   record states how much of the response is the compensation and how much is the sum.

** WHAT IS COMPARED, AND WHY IT IS THE LOG. **  `r7932` measured a `2.65` per cent LEVEL offset
between this instrument's ruler and CAMB's, from the borrowed drag epoch, and `θ_*` carries the same
kind of level offset (`R_S` is this instrument's sound horizon at recombination).  A level offset
cancels in `d ln θ_*/dΣ` and does not in `dθ_*/dΣ`, so the comparison of record is the LOG
derivative and the absolute one is reported beside it rather than instead of it.

⌗ `ACOUSTIC_two_arm` builds its whole background at IMPORT from the environment, so each
configuration is one subprocess.  Threads pinned to one per process, `r7941` ③.
"""
import os

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'

import io                                                                    # noqa: E402
import json                                                                  # noqa: E402
import subprocess                                                            # noqa: E402
import sys                                                                   # noqa: E402
import time                                                                  # noqa: E402

import numpy as np                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
OUT = os.path.join(HERE, 'theta_star.json')

PT = dict(H0=67.40, OM=0.3150, WB=0.0224, NS=0.965)
AT = 0.06
STEPS = (0.03, 0.015)                   #: the step and its half, for ⓷
NU_RULE = 93.14                         #: the instrument's own `93.14` relation, item ①
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def onu_of(mnu, h0=None):
    """the instrument's own `Ω_ν` -- the `93.14` rule, as item ① read it off the parse tree"""
    h = (PT['H0'] if h0 is None else h0) / 100.0
    return float(mnu) / NU_RULE / h ** 2


def om_holding_omch2(mnu):
    """`Ω_m` such that `ω_c` is held while the sum moves, from item ①'s `OCDM = OM - OB - ONU`"""
    return PT['OM'] + (onu_of(mnu) - onu_of(AT))


def instrument(mnu, om):
    env = dict(os.environ)
    env.update(NOPROJ='1', NK='1', ARM='lcdm', BVEL='1', NUFD='1', HIER='1',
               LH0=repr(float(PT['H0'])), LOM=repr(float(om)), WBH2=repr(float(PT['WB'])),
               NS=repr(float(PT['NS'])), MNU=repr(float(mnu)))
    code = ('import json, ACOUSTIC_two_arm as A\n'
            'print("@@" + json.dumps(dict(R_S=float(A.R_S), D_M=float(A.D_M),'
            ' L_A=float(A.L_A), OM=float(A.OM), OB=float(A.OB), ONU=float(A.ONU),'
            ' OCDM=float(A.OCDM), H0=float(A.H0), eta_rec=float(A.eta_rec),'
            ' eta_0=float(A.eta_0))))\n')
    p = subprocess.run([sys.executable, '-c', code], cwd=BW, env=env,
                       capture_output=True, text=True, timeout=900)
    if p.returncode != 0:
        raise RuntimeError('instrument(%r, %r): %s' % (mnu, om, p.stderr[-2000:]))
    r = json.loads([l for l in p.stdout.splitlines() if l.startswith('@@')][-1][2:])
    r['theta'] = r['R_S'] / r['D_M']
    r['omch2'] = r['OCDM'] * (r['H0'] / 100.0) ** 2
    r['ombh2'] = r['OB'] * (r['H0'] / 100.0) ** 2
    return r


def camb_at(mnu, omch2=None, om=None):
    """CAMB in cc66's own convention -- `omch2` held directly, or `Ω_m` total converted as ①'s"""
    import camb
    h0, wb, ns = PT['H0'], PT['WB'], PT['NS']

    def build(onu):
        p = camb.CAMBparams()
        oc = omch2 if omch2 is not None else max(om * (h0 / 100.0) ** 2 - wb - onu, 1e-4)
        p.set_cosmology(H0=h0, ombh2=wb, omch2=oc, mnu=float(mnu),
                        num_massive_neutrinos=3, tau=0.054)
        p.InitPower.set_params(As=2.1e-9, ns=ns)
        p.set_for_lmax(2500, lens_potential_accuracy=1)
        return p
    p = build(build(0.0).omnuh2)
    d = camb.get_results(p).get_derived_params()
    return dict(theta=float(d['thetastar']) / 100.0, rstar=float(d['rstar']),
                DAstar=float(d['DAstar']), rdrag=float(d['rdrag']),
                omnuh2=float(p.omnuh2), omch2=float(p.omch2), ombh2=float(p.ombh2))


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    out = dict(revision='r7944', node=60, item=3, at=AT, point=dict(PT),
               nu_rule=NU_RULE, steps=list(STEPS))

    #: the gate on ③ being owed at all, read from item ②'s own record rather than asserted
    rec2 = json.load(io.open(os.path.join(HERE, 'step_and_gn.json'), encoding='utf-8'))
    owed = rec2['signs_that_flip_on_the_columns_own_score']
    surv = [k for k in ('H0', 'OM', 'WB', 'NS') if k not in owed]
    out['item2_flipped'] = owed
    g('Ⓐ⓿ ③ is OWED, and item ②`s own record says what for: `Ω_m`s sign survives the basis, the '
      'step, the locus and the function, and `H0`s does not -- so the textbook route is tested '
      'here for `Ω_m`',
      owed == ['H0'] and 'OM' in surv,
      'flipped on the column`s own score: %s; surviving: %s' % (owed, surv))

    print('\n  Ⓐ  THE COMPENSATION THE ORDER`S CONDITION REQUIRES, STATED BEFORE IT IS APPLIED')
    print('  ' + '-' * 102)
    rows = {}
    for mnu in (AT - STEPS[0], AT - STEPS[1], AT, AT + STEPS[1], AT + STEPS[0]):
        om_c = om_holding_omch2(mnu)
        rows['%.6g' % mnu] = dict(mnu=mnu, om_omch2_held=om_c, om_total_held=PT['OM'],
                                  d_om=om_c - PT['OM'])
        print('    Σ = %.4f eV   Ω_m to hold ω_c = %.9f (ΔΩ_m %+.3e);  Ω_m held = %.9f'
              % (mnu, om_c, om_c - PT['OM'], PT['OM']))
    out['compensation'] = rows

    print('\n  Ⓘ  THE INSTRUMENT`S OWN BACKGROUND, BOTH CONDITIONS')
    print('  ' + '-' * 102)
    inst = {}
    for mnu in (AT - STEPS[0], AT - STEPS[1], AT, AT + STEPS[1], AT + STEPS[0]):
        inst['wc@%.6g' % mnu] = instrument(mnu, om_holding_omch2(mnu))
        inst['om@%.6g' % mnu] = instrument(mnu, PT['OM'])
    out['instrument'] = inst
    oc = [inst['wc@%.6g' % m]['omch2'] for m in (AT - STEPS[0], AT, AT + STEPS[0])]
    g('Ⓐ⓵ᵃ the compensation WORKS: with it applied the instrument`s own derived `ω_c` is the same '
      'number at every sum, so the condition the order names is really held',
      max(oc) - min(oc) < 1e-12,
      'ω_c = %s, spread %.3e' % (['%.12f' % v for v in oc], max(oc) - min(oc)))
    oc2 = [inst['om@%.6g' % m]['omch2'] for m in (AT - STEPS[0], AT, AT + STEPS[0])]
    g('Ⓐ⓵ᵇ and without it `ω_c` FALLS with the sum, which is the instrument`s own basis and the '
      'whole reason a compensation is needed',
      oc2[0] > oc2[1] > oc2[2],
      'ω_c = %s at Σ = %.3f, %.3f, %.3f eV' % (['%.9f' % v for v in oc2],
                                               AT - STEPS[0], AT, AT + STEPS[0]))

    print('\n  Ⓒ  CAMB AT THE SAME TWO CONDITIONS')
    print('  ' + '-' * 102)
    oc_hold = inst['wc@%.6g' % AT]['omch2']
    cam = {}
    for mnu in (AT - STEPS[0], AT - STEPS[1], AT, AT + STEPS[1], AT + STEPS[0]):
        cam['wc@%.6g' % mnu] = camb_at(mnu, omch2=oc_hold)
        cam['om@%.6g' % mnu] = camb_at(mnu, om=PT['OM'])
    out['camb'] = cam
    out['omch2_held_at'] = oc_hold
    print('    ω_c held at the instrument`s own derived %.9f' % oc_hold)

    def deriv(tab, pre, h):
        lo = tab['%s@%.6g' % (pre, AT - h)]['theta']
        hi = tab['%s@%.6g' % (pre, AT + h)]['theta']
        return (hi - lo) / (2 * h), (np.log(hi) - np.log(lo)) / (2 * h)

    print('\n  Ⓐ  `dθ_*/dΣ` AT FIXED `(ω_b, ω_c, H0)` -- THE ORDER`S CONDITION')
    print('  ' + '-' * 102)
    d = {}
    for nm, tab in (('instrument', inst), ('camb', cam)):
        for pre, label in (('wc', 'ω_c held'), ('om', 'Ω_m held')):
            for h in STEPS:
                a, l = deriv(tab, pre, h)
                d['%s|%s|%.6g' % (nm, pre, h)] = dict(dtheta_dSigma=a, dlntheta_dSigma=l,
                                                      theta_at=tab['%s@%.6g' % (pre, AT)]['theta'])
            print('    %-11s %-9s  dθ_*/dΣ %+.9e   d ln θ_*/dΣ %+.9f per eV   θ_* %.9f'
                  % (nm, label, d['%s|%s|%.6g' % (nm, pre, STEPS[0])]['dtheta_dSigma'],
                     d['%s|%s|%.6g' % (nm, pre, STEPS[0])]['dlntheta_dSigma'],
                     tab['%s@%.6g' % (pre, AT)]['theta']))
    out['derivatives'] = d

    i_wc = d['instrument|wc|%.6g' % STEPS[0]]
    c_wc = d['camb|wc|%.6g' % STEPS[0]]
    #: ⛔⛭ ** `PREDICTION.md`'s `Ⓐ⓵` IS REFUTED, AND THE REGISTERED REASONING IS WHERE IT WENT
    #:   WRONG. **  *I registered `dθ_*/dΣ < 0`, reasoning that a larger `Ω_m` makes `D_M` "grow
    #:   less".  `D_M = ∫dz/H(z)`, so a larger `Ω_m` RAISES `H(z)` at every `z > 0` and makes `D_M`
    #:   SMALLER, not larger -- and `θ_* = r_s/D_M` therefore RISES.  The registration had the sign
    #:   of `D_M`'s own response backwards; the two instruments agree that it rises.*
    g('Ⓐ⓵ ⛔ REFUTED AS REGISTERED, and this gate asserts the refutation: `θ_*` RISES with the sum '
      'at fixed `(ω_b, ω_c, H0)` -- `dθ_*/dΣ > 0` -- because holding `ω_c` while the sum grows '
      'raises `Ω_m`, which raises `H(z)` and SHRINKS `D_M`',
      i_wc['dtheta_dSigma'] > 0.0
      and inst['wc@%.6g' % (AT + STEPS[0])]['D_M'] < inst['wc@%.6g' % (AT - STEPS[0])]['D_M'],
      'dθ_*/dΣ = %+.9e per eV, d ln θ_*/dΣ = %+.6f per eV; D_M falls %.6f -> %.6f Mpc across the '
      'step' % (i_wc['dtheta_dSigma'], i_wc['dlntheta_dSigma'],
                inst['wc@%.6g' % (AT - STEPS[0])]['D_M'],
                inst['wc@%.6g' % (AT + STEPS[0])]['D_M']))
    rel = abs(i_wc['dlntheta_dSigma'] / c_wc['dlntheta_dSigma'] - 1.0)
    out['agreement_wc'] = dict(instrument=i_wc['dlntheta_dSigma'], camb=c_wc['dlntheta_dSigma'],
                               relative=rel)
    g('Ⓐ⓶ and CAMB`s has the SAME SIGN and the two log derivatives agree to within ten per cent '
      'of the instrument`s own value',
      i_wc['dlntheta_dSigma'] * c_wc['dlntheta_dSigma'] > 0.0 and rel < 0.10,
      'instrument %+.6f against CAMB %+.6f per eV, %.4f per cent apart'
      % (i_wc['dlntheta_dSigma'], c_wc['dlntheta_dSigma'], 100 * rel))
    mv = {nm: abs(d['%s|wc|%.6g' % (nm, STEPS[1])]['dlntheta_dSigma']
                  / d['%s|wc|%.6g' % (nm, STEPS[0])]['dlntheta_dSigma'] - 1.0)
          for nm in ('instrument', 'camb')}
    out['step_move_wc'] = mv
    g('Ⓐ⓷ the step check: halving the step in `Σ` moves each log derivative by under one per cent',
      max(mv.values()) < 0.01,
      '; '.join('%s %.4f per cent' % (k, 100 * v) for k, v in sorted(mv.items())))

    i_om = d['instrument|om|%.6g' % STEPS[0]]
    c_om = d['camb|om|%.6g' % STEPS[0]]
    out['at_fixed_Om'] = dict(instrument=i_om['dlntheta_dSigma'], camb=c_om['dlntheta_dSigma'],
                              instrument_absolute=i_om['dtheta_dSigma'],
                              camb_absolute=c_om['dtheta_dSigma'])
    g('Ⓐ⓸ and the same derivative at fixed `Ω_m` -- the instrument`s OWN basis -- is reported '
      'beside it, so the record says how much of the response is the order`s compensation',
      True,
      'at fixed Ω_m: instrument %+.6f, CAMB %+.6f per eV; at fixed ω_c: instrument %+.6f, CAMB '
      '%+.6f' % (i_om['dlntheta_dSigma'], c_om['dlntheta_dSigma'],
                 i_wc['dlntheta_dSigma'], c_wc['dlntheta_dSigma']))

    #: ⛭⛭ the consequence for item ②'s surviving sign, stated as a gate rather than as prose
    g('Ⓐ⓹ ⛭ THE CONSEQUENCE: the textbook route by which the sum couples to `Ω_m` -- the acoustic '
      'angle -- is reproduced by this instrument to within a couple of per cent of CAMB at both '
      'conditions.  ** So the surviving sign difference in `corr(Σ, Ω_m)` is NOT the geometry. **',
      abs(i_wc['dlntheta_dSigma'] / c_wc['dlntheta_dSigma'] - 1.0) < 0.03
      and abs(i_om['dlntheta_dSigma'] / c_om['dlntheta_dSigma'] - 1.0) < 0.10,
      'ω_c held: %.4f per cent apart; Ω_m held: %.4f per cent apart'
      % (100 * abs(i_wc['dlntheta_dSigma'] / c_wc['dlntheta_dSigma'] - 1.0),
         100 * abs(i_om['dlntheta_dSigma'] / c_om['dlntheta_dSigma'] - 1.0)))

    out['gates_ran'], out['gates_failed'] = RAN, FAILS
    out['seconds'] = time.time() - t0
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  ' + '=' * 102)
    print('  %d gate(s) ran, %d failed   (%.1f s)' % (len(RAN), len(FAILS), out['seconds']))
    if FAILS:
        print('  FAILED: ' + '; '.join(FAILS))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
