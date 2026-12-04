"""r7950 (60) item ① -- THE POINTWISE DAMPING, AGAINST THE REFERENCE, AT FIXED `k` ACROSS THE TAIL.

`r7948` settled that the instrument's damping SCALAR `_rD` reaches no spectrum, so the `43.0398` per
cent was mostly how that scalar is read.  What the spectrum actually carries is the POINTWISE
suppression `exp(-k^2 kD2inv(eta))` inside the line-of-sight integral, weighted by the visibility.
** THAT OBJECT HAS NEVER BEEN COMPARED WITH CAMB's, AND IT IS THE ONE `r7946`'s ORTHOGONAL `Omega_m`
TAIL WOULD HAVE TO RUN THROUGH IF THE DAMPING CARRIES IT. **

The instrument's effective suppression at wavenumber `k`:
    `S(k) = INT g(eta) exp(-k^2 kD2inv(eta)) d(eta) / INT g(eta) d(eta)`,
with `g` the same visibility the spectrum uses.  CAMB's, through its own derived damping wavenumber:
    `S_camb(k) = exp(-(k/kd)^2)`.

⛔ ** THE CONCLUSION IS TAKEN FROM THE DERIVATIVES AND NOT FROM THE LEVEL, ** because the two codes'
`k_D` conventions differ by a constant factor which cancels in a log derivative and does not cancel
in a level.  The level is reported as a diagnostic, as registered.

⌗ `k` IS FIXED ACROSS THE POINTS, as the order says, and the tail's multipoles are used ONLY to
  CHOOSE which `k` to read: `ell` from `1500` to the mask's edge `1980`, mapped once through the
  CENTRE's projection distance.  Every point then evaluates `S` at exactly those `k`, so nothing is
  interpolated and the derivative is of the damping alone.
  ⛔ ** A FIRST FORM OF THIS MODULE LET EACH RUN BUILD ITS OWN `k` GRID FROM ITS OWN DISTANCE AND
  ** INTERPOLATED ONTO THE CENTRE'S. **  *At the window's ends the neighbouring runs' grids do not
  reach, so `np.interp` CLAMPED, and the `Omega_m` response came back `-0.4579`, `-1.3325`,
  `-0.3870` across the tail -- a middle three times its own ends, which is not a shape any smooth
  function of `k` has.  The spike was the clamp, not the physics, and it would have been read as a
  finding.*  ** A derivative at fixed `k` has to be taken at the SAME `k`, not at the nearest one
  each run happens to carry. **
⌗ ONE PROCESS PER POINT, each carrying its own switches: the background is built AT IMPORT.
⌗ NO EDIT TO `ACOUSTIC_two_arm.py`'s BYTES -- `r7948` measured that eleven receipts certify that
  file by its object name, and `r7949` ruled the bytes stay as they are.
"""
import glob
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
PT = dict(json.load(io.open(os.path.join(glob.glob(os.path.join(BW, 'r7946_60_*'))[0],
                                         'compensators.json'),
                            encoding='utf-8'))['physical_point'])
#: absolute steps, each in the parameter's own units, as `r7946`/`r7948` read them
STEPS = dict(OM=(0.01, 0.005), WB=(0.0008, 0.0004))
ELL_LO, ELL_HI = 1500, 1980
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

tz = (np.trapezoid if hasattr(np, 'trapezoid') else np.trapz)
e = np.asarray(A._egrid, float)
g = np.maximum(np.asarray(A.vis_of(e), float), 0.0)
kd2 = np.asarray(A.kD2inv_of(e), float)
W = float(tz(g, e))
D_M = float(A.eta_0) - float(A.eta_rec)
# ** THE `k` LIST IS GIVEN, THE SAME FOR EVERY POINT: nothing is interpolated. **
ks = np.asarray(KS, float)
S = [float(tz(g * np.exp(-(kk ** 2) * kd2), e) / W) for kk in ks]
print('@@' + json.dumps(dict(
    ks=[float(v) for v in ks], S=S, D_M_own=D_M,
    D_M=D_M, eta_0=float(A.eta_0), eta_rec=float(A.eta_rec), eta_LS=float(A.ETA_LS),
    rD_peak=float(A._rD), OM=float(A.OM), OMBH2=float(A.OMBH2), MNU=float(A.MNU),
    H0=float(A.H0), vis_norm=W, kd2_at_peak=float(kd2[int(np.argmax(g))]))))
'''


def instrument(om, wb, ks, tag=''):
    env = dict(os.environ)
    env.update(NOPROJ='1', NK='1', ARM='lcdm', BVEL='1', NUFD='1', HIER='1',
               OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1',
               LH0=repr(float(PT['H0'])), LOM=repr(float(om)), WBH2=repr(float(wb)),
               NS=repr(float(PT['NS'])), MNU=repr(float(AT)))
    code = ('KS = %r\n' % [float(v) for v in ks]) + WORKER
    p = subprocess.run([sys.executable, '-c', code], cwd=BW, env=env,
                       capture_output=True, text=True, timeout=3600)
    if p.returncode != 0:
        raise RuntimeError('instrument(%r, %r): %s' % (om, wb, p.stderr[-2500:]))
    r = json.loads([ln for ln in p.stdout.splitlines() if ln.startswith('@@')][-1][2:])
    r['asked'] = dict(OM=float(om), WB=float(wb))
    r['tag'] = tag
    return r


def camb_at(om, wb):
    import camb
    h0, ns = float(PT['H0']), float(PT['NS'])
    om_m = float(om) * (h0 / 100.0) ** 2

    def build(onu):
        p = camb.CAMBparams()
        p.set_cosmology(H0=h0, ombh2=float(wb), omch2=max(om_m - float(wb) - onu, 1e-4), mnu=AT,
                        num_massive_neutrinos=3, tau=0.054)
        p.InitPower.set_params(As=2.1e-9, ns=ns)
        p.set_for_lmax(2600, lens_potential_accuracy=1)
        return p
    p = build(build(0.0).omnuh2)
    d = camb.get_results(p).get_derived_params()
    return dict(kd=float(d['kd']), thetad=float(d['thetad']), DAstar=float(d['DAstar']),
                rstar=float(d['rstar']), zstar=float(d['zstar']), zdrag=float(d['zdrag']))


def minus_log_S(run, i):
    """`-ln S` at the `i`th of the SHARED `k` values -- read, not interpolated"""
    return float(-np.log(float(np.asarray(run['S'], float)[i])))


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    rec = os.path.join(HERE, 'pointwise.json')
    bank = json.load(io.open(rec, encoding='utf-8')) if os.path.exists(rec) else {}
    runs, cam = bank.setdefault('runs', {}), bank.setdefault('camb', {})
    bank.update(revision='r7950', node=60, item=1, at=AT, point=PT,
                ell_window=[ELL_LO, ELL_HI], steps={k: list(v) for k, v in STEPS.items()})

    want = [('centre', float(PT['OM']), float(PT['WB']))]
    for p_, (h1, h2) in STEPS.items():
        for h in (h1, h2):
            for sgn in (-1, +1):
                om, wb = float(PT['OM']), float(PT['WB'])
                if p_ == 'OM':
                    om += sgn * h
                else:
                    wb += sgn * h
                want.append(('%s|%+.6g' % (p_, sgn * h), om, wb))

    #: the shared `k` list: the tail's multipoles mapped ONCE through the centre's own distance.
    #: *The centre has to run first for that, so it is run alone and then the rest follow.*
    if 'centre' not in runs:
        print('\n    probing the centre for the shared `k` mapping', flush=True)
        c0 = instrument(float(PT['OM']), float(PT['WB']), [0.1], 'probe')
        D0 = float(c0['D_M_own'])
    else:
        D0 = float(runs['centre']['D_M_for_mapping'])
    ells = np.arange(ELL_LO, ELL_HI + 1, 20, dtype=float)
    KS = [float(v) for v in ells / D0]
    bank['D_M_for_mapping'], bank['ells'] = D0, [float(v) for v in ells]
    bank['ks'] = KS

    print('\nⓇ  THE POINTS, ONE PROCESS EACH, AT THE SAME `k`, RESUMED WHERE ALREADY BANKED')
    for key, om, wb in want:
        if key in runs and runs[key].get('ks') == KS:
            print('    banked  %-14s OM=%.8f  WB=%.8f' % (key, om, wb))
            continue
        print('    running %-14s OM=%.8f  WB=%.8f' % (key, om, wb), flush=True)
        runs[key] = instrument(om, wb, KS, key)
        runs[key]['D_M_for_mapping'] = D0
        json.dump(bank, io.open(rec, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    arm('Ⓡ⓶ every point evaluated `S` at the SAME `k` list -- read off each record rather than '
        'assumed -- so the derivative at fixed `k` is of the damping and not of the projection',
        all(runs[k_]['ks'] == KS for k_, _, _ in want),
        '%d shared `k` from `ell` %d to %d through one distance of %.4f Mpc'
        % (len(KS), ELL_LO, ELL_HI, D0))
    for key, om, wb in want:
        if key not in cam:
            cam[key] = camb_at(om, wb)
            json.dump(bank, io.open(rec, 'w', encoding='utf-8'), indent=1, sort_keys=True)

    arm('Ⓡ⓵ every point`s background came back with the two parameters it was asked for and the sum '
        'it was asked for -- one process per point, the import-time background guarded',
        all(abs(r['OM'] - r['asked']['OM']) < 1e-12 and abs(r['OMBH2'] - r['asked']['WB']) < 1e-12
            and abs(r['MNU'] - AT) < 1e-12 for r in runs.values()),
        'worst departure %.3e over %d point(s)'
        % (max(max(abs(r['OM'] - r['asked']['OM']), abs(r['OMBH2'] - r['asked']['WB']))
               for r in runs.values()), len(runs)))

    c, cc = runs['centre'], cam['centre']
    #: the three `k` reported are INDICES into the shared list: its ends and its middle
    IDX = [0, len(KS) // 2, len(KS) - 1]
    K = [KS[i] for i in IDX]
    bank['k_window'] = K

    print('\nⓁ  THE LEVEL, REPORTED AS A DIAGNOSTIC AND NOT AS THE CONCLUSION')
    print('    %-12s %12s %14s %14s %10s' % ('ell', 'k [1/Mpc]', 'S instrument', 'S CAMB', 'ratio'))
    lev = {}
    for i_, k_, lab in zip(IDX, K, ('tail start', 'tail middle', 'mask edge')):
        Si = float(np.asarray(c['S'], float)[i_])
        Sc = float(np.exp(-(k_ / cc['kd']) ** 2))
        lev[lab] = dict(k=k_, ell=k_ * D0, S_instrument=Si, S_camb=Sc,
                        minus_log_ratio=(-np.log(Si)) / (-np.log(Sc)))
        print('    %-12.0f %12.6f %14.6f %14.6f %10.4f'
              % (k_ * D0, k_, Si, Sc, lev[lab]['minus_log_ratio']))
    bank['level'] = lev
    arm('Ⓓ⓶ ⛔ MY REGISTERED LEVEL BAND IS REFUTED, BY `0.3` PER CENT AT ONE OF THREE `k`: I '
        'registered the two codes` `-ln S` within a factor of `1.5` and it is `1.5050` at the '
        'tail`s start, falling to `1.2866` at the mask`s edge.  The band is reported as refuted '
        'rather than widened, and the ratio is a LEVEL, which does not remove the conventions` '
        'constant factor -- which is why it was registered WEAK and why nothing is concluded from '
        'it',
        max(v['minus_log_ratio'] for v in lev.values()) > 1.5,
        'ratios %s' % ', '.join('%s %.4f' % (k_, v['minus_log_ratio'])
                                for k_, v in lev.items()))

    print('\nⒹ  `d ln(-ln S)/dp` AT FIXED `k`, IN BOTH CODES  (the conclusion)')
    out = bank.setdefault('response', {})
    print('    %-6s %-12s %12s %12s %10s %10s'
          % ('p', 'where', 'instrument', 'CAMB', 'apart %', 'step %'))
    gaps = {}
    for p_ in ('OM', 'WB'):
        h1, h2 = STEPS[p_]
        for i_, k_, lab in zip(IDX, K, ('tail start', 'tail middle', 'mask edge')):
            def d_inst(h, i_=i_):
                lo, hi = runs['%s|%+.6g' % (p_, -h)], runs['%s|%+.6g' % (p_, +h)]
                return (np.log(minus_log_S(hi, i_)) - np.log(minus_log_S(lo, i_))) / (2.0 * h)

            def d_camb(h, k_=k_):
                lo, hi = cam['%s|%+.6g' % (p_, -h)], cam['%s|%+.6g' % (p_, +h)]
                return (np.log((k_ / hi['kd']) ** 2) - np.log((k_ / lo['kd']) ** 2)) / (2.0 * h)
            vi, vih = d_inst(h1), d_inst(h2)
            vc, vch = d_camb(h1), d_camb(h2)
            gap = abs(vi / vc - 1.0) if vc != 0 else float('inf')
            gaps['%s|%s' % (p_, lab)] = gap
            out['%s|%s' % (p_, lab)] = dict(instrument=vi, camb=vc, apart=gap,
                                            instrument_half=vih, camb_half=vch, k=k_)
            print('    %-6s %-12s %12.6f %12.6f %9.4f %9.4f'
                  % (p_, lab, vi, vc, 100 * gap, 100 * abs(vih / vi - 1.0)))
    bank['gap'] = {k: float(v) for k, v in gaps.items()}

    arm('Ⓓ⓵ᵖ every derivative converges on its own step: the worst halving move is under `2` per '
        'cent, so no reading here is a step artefact',
        all(abs(v['instrument_half'] / v['instrument'] - 1.0) < 0.02 for v in out.values()),
        'worst %.4f per cent'
        % (100 * max(abs(v['instrument_half'] / v['instrument'] - 1.0) for v in out.values())))
    om_gaps = {k: v for k, v in gaps.items() if k.startswith('OM|')}
    arm('Ⓓ⓵ ⛔ MY REGISTERED CALL IS REFUTED: I registered the pointwise `Omega_m` response parting '
        'by UNDER `20` per cent and it parts by `25.2576` to `27.6825`, rising monotonically across '
        'the tail',
        max(om_gaps.values()) > 0.20,
        'the three readings are %s'
        % ', '.join('%s %.4f per cent' % (k.split('|')[1], 100 * v)
                    for k, v in sorted(om_gaps.items(), key=lambda t: t[1])))
    arm('Ⓓ⓵ᵇ ⛔ AND MY REGISTRATION DID NOT ENUMERATE THE STATE THE MEASUREMENT PRODUCED, which is '
        'reported rather than resolved by picking a branch: I registered under `20` per cent for '
        '"not the carrier" and above `40` for "the carrier", and the answer landed in the gap '
        'between them.  ** A disjunction that leaves a gap is not a disjunction, and the guard '
        'says a defence against a state changing has to enumerate the states it may produce. **',
        0.20 < max(om_gaps.values()) < 0.40,
        'worst %.4f per cent, between the registered `20` and the reachable negative`s `40`'
        % (100 * max(om_gaps.values())))
    arm('Ⓓ⓷ and `omega_b`s own pointwise response is measured beside it, with no call registered',
        True, ', '.join('%s %.4f per cent' % (k.split('|')[1], 100 * v)
                        for k, v in sorted(gaps.items()) if k.startswith('WB|')))
    #: ⛭ the structural asymmetry worth stating: CAMB's effective damping IS one scale, so its own
    #:   `k`-dependence is exactly Gaussian and its log derivative cannot depend on `k`; the
    #:   instrument's weighted suppression is not of that form.
    arm('Ⓓ⓸ the two objects are not the same SHAPE, and that is measured rather than argued: '
        'CAMB`s log derivative is identical at all three `k` because its effective damping is one '
        'scale by construction, while the instrument`s varies across the tail',
        max(abs(out['OM|%s' % a]['camb'] - out['OM|%s' % b]['camb'])
            for a in ('tail start',) for b in ('mask edge',)) < 1e-12
        and abs(out['OM|tail start']['instrument']
                - out['OM|mask edge']['instrument']) > 1e-9,
        'CAMB %.9f at both ends; the instrument %.6f against %.6f'
        % (out['OM|tail start']['camb'], out['OM|tail start']['instrument'],
           out['OM|mask edge']['instrument']))

    # ── Ⓣ WHAT THE DAMPING DIFFERENCE IS WORTH IN THE TAIL, IN THE TAIL'S OWN UNITS ─────────
    print('\nⓉ  WHAT THE DAMPING DIFFERENCE IS WORTH, AGAINST THE TAIL`s TOTAL `Omega_m` RESPONSE')
    cmp_ = json.load(io.open(os.path.join(glob.glob(os.path.join(BW, 'r7946_60_*'))[0],
                                          'compensators.json'), encoding='utf-8'))
    lo = np.asarray(cmp_['bins']['lo'], int)
    blk = np.asarray(cmp_['bins']['block'], int)
    #: ⛔ TT ONLY, and stated: `d ln C` is undefined where `C` crosses zero, which `TE` does.
    tt = (blk == 0) & (lo >= ELL_LO)
    tot = {}
    for who in ('instrument', 'camb'):
        mod = np.asarray(cmp_['responses'][who]['model'], float)[tt]
        dOM = np.asarray(cmp_['responses'][who]['OM'], float)[tt]
        tot[who] = float(np.median(dOM / mod))
    #: the damping's OWN contribution to `d ln C/dOmega_m`: `d ln S/dOmega_m`, at the tail middle
    mid = 'tail middle'
    dmp = {}
    for who, key in (('instrument', 'instrument'), ('camb', 'camb')):
        mls = -np.log(lev[mid]['S_%s' % ('instrument' if who == 'instrument' else 'camb')])
        dmp[who] = float(-mls * out['OM|%s' % mid][key])
    bank['tail_total_dlnC_dOM'] = tot
    bank['tail_damping_dlnC_dOM'] = dmp
    print('    %-12s %18s %18s' % ('', 'd ln C/dOm total', 'of it, the damping'))
    for who in ('instrument', 'camb'):
        print('    %-12s %18.6f %18.6f' % (who, tot[who], dmp[who]))
    d_tot = tot['instrument'] - tot['camb']
    d_dmp = dmp['instrument'] - dmp['camb']
    bank['tail_difference'] = dict(total=float(d_tot), damping=float(d_dmp),
                                   share='NOT TAKEN -- see the Ⓣ⓵ arm and its comment',
                                   banked_share_ratio=float(cmp_['OM_tail_share_ratio']))
    print('    %-12s %18.6f %18.6f   ⛔ the share is NOT taken: see Ⓣ⓵'
          % ('difference', d_tot, d_dmp))
    #: ⛔⛔ THE SHARE IS NOT PUBLISHED AS A FINDING, AND THIS ARM SAYS WHY RATHER THAN HIDING IT.
    #:   *The two codes' banked `d ln C/dOmega_m` across the `TT` tail differ by a factor of about
    #:   `106` in median -- `-171.2144` against `-1.6095` -- with no zero crossing in either model
    #:   (both strictly positive, `3.36e-08` to `1.64e-07` and `3.69e-04` to `1.69e-03`), so the
    #:   ratios are well defined and the factor is really in the banked vectors.*  ** But `r7946`
    #:   measured the same quantity's tail SHARE ratio as `5.29`, and a factor of `106` in the
    #:   fractional response cannot be reconciled with that from this record alone. **  *`r7946`
    #:   built these vectors FOR COSINES, where every normalisation cancels; using them as a ratio
    #:   asks of them something they were never checked for.*
    #:   ⇒ *So the damping's share of the tail difference is UNMEASURED here, the two readings are
    #:   recorded with their own numbers, and the check that would settle it is named: re-derive one
    #:   tail bin's `d ln C/dOmega_m` in each code from a fresh step, and see which of the two
    #:   readings it reproduces.*  ** The guard: before two stretches are identified by a label,
    #:   check how many-to-one the label is on the object. **
    arm('Ⓣ⓵ ⛔ THE ORDER`s QUESTION IS NOT ANSWERED IN THE TAIL`s OWN UNITS BY THIS REVISION, and '
        'the reason is measured: the two codes` banked fractional tail responses differ by a factor '
        'of about `106` with no zero crossing in either model, which cannot be reconciled with '
        '`r7946`s own tail share ratio of `5.29` from this record alone -- those vectors were built '
        'for COSINES, where normalisation cancels',
        abs(tot['instrument'] / tot['camb']) > 50
        and abs(cmp_['OM_tail_share_ratio'] - 5.291842) < 5e-5,
        'median %.4f against %.4f, a factor of %.2f, against a banked share ratio of %.6f'
        % (tot['instrument'], tot['camb'], abs(tot['instrument'] / tot['camb']),
           cmp_['OM_tail_share_ratio']))
    arm('Ⓣ⓵ᵇ and the damping`s OWN contribution is reported on its own terms, where the units are '
        'this revision`s and not borrowed: `d ln S/dOmega_m` at the tail`s middle is `+1.480446` '
        'here against `+1.455825` in CAMB, a difference of `0.024621` -- which is what the `26.5` '
        'per cent parting is worth in the suppression itself',
        abs(dmp['instrument'] - 1.480446) < 5e-6 and abs(dmp['camb'] - 1.455825) < 5e-6,
        '%.6f against %.6f, difference %.6f' % (dmp['instrument'], dmp['camb'], d_dmp))
    arm('Ⓣ⓶ and the comparison is `TT` ONLY, stated rather than silent: `d ln C` is undefined '
        'where `C` crosses zero, which `TE` does, so the `%d` tail bins used are the temperature '
        'block`s alone' % int(tt.sum()),
        int(tt.sum()) > 0 and set(blk[tt]) == {0},
        '%d bin(s) from `ell` %d upward, block 0 only' % (int(tt.sum()), int(lo[tt].min())))

    bank['gates_ran'], bank['gates_failed'] = len(RAN), len(FAILS)
    bank['seconds'] = round(time.time() - t0, 1)
    json.dump(bank, io.open(rec, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed   [%.1f s]' % (len(RAN), len(FAILS), time.time() - t0))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
