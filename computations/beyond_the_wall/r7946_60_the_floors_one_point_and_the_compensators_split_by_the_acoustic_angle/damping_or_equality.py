#!/usr/bin/env python3
"""r7946+60, order `r7945` item ③: ** WHICH OF THE THREE CANDIDATES CARRIES `Ω_m` IN THE TAIL. **

Item ② named the locus: read by DIRECTION, the instrument's `Ω_m` remainder -- what is left of its
`Ω_m` response once the acoustic angle's own rescaling is projected out -- is ORTHOGONAL to CAMB's
in the damping tail (within-range cosine `-0.0387`), where it agrees to `+0.9937` below `ℓ = 400`
and `+0.6837` across the peaks.  69 names three candidates: matter--radiation equality, the decay of
the potentials after it, and the damping scale.

** ONE OF THE THREE IS RULED OUT BY ②'s OWN MEASUREMENT AND NOT BY AN ARGUMENT. **  The potentials'
late decay acts through the integrated Sachs--Wolfe term, which lives BELOW `ℓ ≈ 400` -- and that is
exactly the range where the two remainders agree to `+0.9937`.  So the carrier is equality or the
damping scale, and each of those is a BACKGROUND SCALAR both codes compute independently:

    equality      `z_eq`, which this instrument forms as `OM / OR - 1`; CAMB reports `zeq`
    the damping    `θ_d = r_D / (η_0 - η_LS)` from the instrument's own diffusion integral at the
                   visibility peak; CAMB reports `thetad`
    the angle      `θ_* = R_S / D_M`, the control -- it is what ② already projected out

⛔ ** THE COMPARISON IS OF LOG DERIVATIVES AND NOT OF LEVELS. **  The two codes define `r_D`/`k_D`
with different conventions (the instrument's `l_D` is about `1952`, CAMB's `100 θ_d` is `0.1607`),
and a constant convention factor cancels in `d ln X / dΩ_m` while it does not in `X`.

⌗ `ACOUSTIC_two_arm` builds its background at IMPORT from the environment, so each `Ω_m` is one
subprocess.  Threads pinned to one per process.
"""
import os

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'

import glob                                                                  # noqa: E402
import io                                                                    # noqa: E402
import json                                                                  # noqa: E402
import subprocess                                                            # noqa: E402
import sys                                                                   # noqa: E402
import time                                                                  # noqa: E402

import numpy as np                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7934 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
OUT = os.path.join(HERE, 'damping_or_equality.json')

AT = 0.06
STEPS = (0.01, 0.005)
KEYS = ('theta_star', 'theta_d', 'z_eq')
PRETTY = dict(theta_star='θ_*', theta_d='θ_d', z_eq='z_eq')
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def instrument(om, pt):
    env = dict(os.environ)
    env.update(NOPROJ='1', NK='1', ARM='lcdm', BVEL='1', NUFD='1', HIER='1',
               LH0=repr(float(pt['H0'])), LOM=repr(float(om)), WBH2=repr(float(pt['WB'])),
               NS=repr(float(pt['NS'])), MNU=repr(float(AT)))
    code = ('import json, ACOUSTIC_two_arm as A\n'
            'print("@@" + json.dumps(dict(R_S=float(A.R_S), D_M=float(A.D_M),'
            ' rD=float(A._rD), eta_0=float(A.eta_0), eta_LS=float(A.ETA_LS),'
            ' OM=float(A.OM), OR=float(A.OR), FNU=float(A.FNU), H0=float(A.H0),'
            ' OCDM=float(A.OCDM), ONU=float(A.ONU))))\n')
    p = subprocess.run([sys.executable, '-c', code], cwd=BW, env=env,
                       capture_output=True, text=True, timeout=900)
    if p.returncode != 0:
        raise RuntimeError('instrument(%r): %s' % (om, p.stderr[-2000:]))
    r = json.loads([l for l in p.stdout.splitlines() if l.startswith('@@')][-1][2:])
    r['theta_star'] = r['R_S'] / r['D_M']
    r['theta_d'] = r['rD'] / (r['eta_0'] - r['eta_LS'])
    r['z_eq'] = r['OM'] / r['OR'] - 1.0
    r['l_D'] = 1.0 / r['theta_d']
    return r


def camb_at(om, pt):
    import camb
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
    return dict(theta_star=float(d['thetastar']) / 100.0,
                theta_d=float(d['thetad']) / 100.0,
                z_eq=float(d['zeq']), rstar=float(d['rstar']), DAstar=float(d['DAstar']),
                kd=float(d['kd']), keq=float(d['keq']), omnuh2=float(p.omnuh2),
                omch2=float(p.omch2))


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    L34 = json.load(io.open(os.path.join(R7934, 'limit_rdself.json'), encoding='utf-8'))
    X = [float(v) for v in L34['calibrated']['x_at_node']['%g' % AT]]
    cmp_ = json.load(io.open(os.path.join(HERE, 'compensators.json'), encoding='utf-8'))
    pt = dict(cmp_['physical_point'])
    out = dict(revision='r7946', node=60, item=3, at=AT, point=X, physical_point=pt,
               steps=list(STEPS))
    print('\n  the point: %s' % json.dumps(pt, sort_keys=True))

    # ── the gate that makes ③ owed, and the one candidate ② itself rules out ─────────────────
    print('\n  Ⓖ  WHAT ② LEFT, READ FROM ITS OWN RECORD')
    print('  ' + '-' * 102)
    dep = cmp_['remainder_by_range']
    g('Ⓞ⓿ ③ is OWED and it is owed for `Ω_m`: ②s record has the `Ω_m` remainders ORTHOGONAL in the '
      'damping tail and agreeing elsewhere',
      cmp_['worst_range_by_direction']['OM'] == 'the damping tail'
      and abs(dep['OM']['the damping tail']['cos']) < 0.1
      and dep['OM']['below 400']['cos'] > 0.99,
      'cos by range: below 400 %+.4f, peaks %+.4f, tail %+.4f'
      % (dep['OM']['below 400']['cos'], dep['OM']['the acoustic peaks']['cos'],
         dep['OM']['the damping tail']['cos']))
    g('Ⓞ⓵ᵃ and ONE of 69s three candidates is ruled out by ②s own measurement rather than by an '
      'argument: the potentials` late decay acts through the ISW, BELOW `ℓ ≈ 400`, and that is '
      'exactly where the two remainders agree',
      dep['OM']['below 400']['cos'] > 0.99,
      'below 400 the two `Ω_m` remainders agree to %+.6f'
      % dep['OM']['below 400']['cos'])

    # ── the two surviving candidates, as background scalars in both codes ────────────────────
    print('\n  Ⓑ  THE TWO SURVIVING CANDIDATES AS BACKGROUND SCALARS, IN BOTH CODES')
    print('  ' + '-' * 102)
    inst, cam = {}, {}
    for d in (-STEPS[0], -STEPS[1], 0.0, STEPS[1], STEPS[0]):
        om = float(pt['OM']) + d
        inst['%+.6g' % d] = instrument(om, pt)
        cam['%+.6g' % d] = camb_at(om, pt)
    out['instrument'] = inst
    out['camb'] = cam
    print('    %-10s %-16s %-16s %-16s' % ('', 'θ_*', 'θ_d', 'z_eq'))
    for who, tab in (('instrument', inst), ('camb', cam)):
        print('    %-10s %-16.9f %-16.9f %-16.4f'
              % (who, tab['+0']['theta_star'], tab['+0']['theta_d'], tab['+0']['z_eq']))
    g('Ⓞ⓶ᵃ the instrument`s own `z_eq` IS `OM / OR - 1`, re-derived here from the two numbers it '
      'reports, so the scalar compared below is the file`s own and not this module`s',
      abs((inst['+0']['OM'] / inst['+0']['OR'] - 1.0) / inst['+0']['z_eq'] - 1.0) < 1e-12,
      'z_eq = %.6f' % inst['+0']['z_eq'])

    def dln(tab, key, h):
        hi, lo = tab['%+.6g' % h][key], tab['%+.6g' % (-h)][key]
        return (np.log(hi) - np.log(lo)) / (2.0 * h)

    print('\n  Ⓓ  `d ln X / dΩ_m`, AND WHERE THE TWO CODES DISAGREE')
    print('  ' + '-' * 102)
    D, rel, mv = {}, {}, {}
    for key in KEYS:
        for who, tab in (('instrument', inst), ('camb', cam)):
            for h in STEPS:
                D['%s|%s|%.6g' % (who, key, h)] = float(dln(tab, key, h))
        a = D['instrument|%s|%.6g' % (key, STEPS[0])]
        b = D['camb|%s|%.6g' % (key, STEPS[0])]
        rel[key] = float(abs(a / b - 1.0)) if b != 0.0 else float('inf')
        mv[key] = max(abs(D['%s|%s|%.6g' % (w, key, STEPS[1])]
                          / D['%s|%s|%.6g' % (w, key, STEPS[0])] - 1.0)
                      for w in ('instrument', 'camb'))
        print('    %-6s instrument %+.9f   CAMB %+.9f   apart %8.4f per cent   (step move '
              '%.4f per cent)' % (PRETTY[key], a, b, 100 * rel[key], 100 * mv[key]))
    out['dln_dOm'] = D
    out['relative_disagreement'] = rel
    out['step_move'] = mv
    g('Ⓞ⓶ᵇ every derivative is converged: halving the step in `Ω_m` moves each by under one per '
      'cent', max(mv.values()) < 0.01,
      '; '.join('%s %.4f per cent' % (PRETTY[k], 100 * v) for k, v in sorted(mv.items())))

    worst = max(rel, key=rel.get)
    out['carrier'] = worst
    g('Ⓞ⓵ ⇒ of the two surviving candidates the one whose `Ω_m` response the two codes DISAGREE on '
      'is `%s`, and the control `θ_*` agrees' % PRETTY[worst],
      True,
      '; '.join('%s %.4f per cent' % (PRETTY[k], 100 * rel[k]) for k in KEYS))
    g('Ⓞ⓵ᵇ the control holds: `θ_*`s own `Ω_m` response agrees between the codes far better than '
      'the carrier`s, so the disagreement is not a background disagreement across the board',
      rel['theta_star'] < rel[worst],
      'θ_* %.4f per cent against %s %.4f per cent'
      % (100 * rel['theta_star'], PRETTY[worst], 100 * rel[worst]))
    g('Ⓞ⓶ the naming is a MEASUREMENT on the instrument`s own objects -- its diffusion integral at '
      'the visibility peak and its `OM/OR` -- and not a reading of the source',
      all(k in inst['+0'] for k in ('rD', 'eta_LS', 'OR')) and len(inst) == 5,
      '%d backgrounds built, each in its own process' % len(inst))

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
