#!/usr/bin/env python3
"""r7921 item 24.  CAMB's continuity at Sigma -> 0, and the information between nonzero sums.

(1) unlensed TT/TE/EE per bin at Sigma = 0, 1e-4, 1e-3 on the reference point, reporting
    max|C(s) - C(0)|/C and the RATIO of the two, which is the registered discriminator.
(2) the Fisher information of [C(0.15)-C(0.06)]/0.09 and [C(0.30)-C(0.15)]/0.15, unlensed,
    amplitude projected, 555 mask, A and P built at Sigma = 0 and HELD.

The spectra builder and the binner are IMPORTED from r7911's response_away.py rather than
re-implemented, so the build is identical BY CONSTRUCTION to the one that produced the banked
3454.61 / 3282.57 / 3869.20 -- a re-implementation could differ in the hierarchy argument alone
and the comparison would be between two different objects.

NOTHING of 60's is edited, and no file outside this directory is written.
"""
import importlib.util
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R11 = [d for d in os.listdir(BW) if d.startswith('r7911_cc66_')][0]
R03 = [d for d in os.listdir(BW) if d.startswith('r7903_cc66_')][0]

spec = importlib.util.spec_from_file_location('ra', os.path.join(BW, R11, 'response_away.py'))
RA = importlib.util.module_from_spec(spec)
spec.loader.exec_module(RA)
import camb                                                                    # noqa: E402
SC = RA.SC

LO, HI = RA.LO, RA.HI
TINY = (1e-4, 1e-3)
SUMS = (0.06, 0.15, 0.30)
BLOCKNAME = {0: 'TT', 1: 'TE', 2: 'EE'}
FAILED = []


def check(tag, ok, said=''):
    print('    %s %-56s %s' % ('[ok]  ' if ok else '[FAIL]', tag, said))
    if not ok:
        FAILED.append(tag)


def config_at(sum_ev, h0, om, wb, ns, tau):
    """what CAMB actually BUILDS at this sum -- read before any ratio is formed."""
    om_m = om * (h0 / 100.0) ** 2

    def build(onu):
        p = camb.CAMBparams()
        p.set_cosmology(H0=h0, ombh2=wb, omch2=max(om_m - wb - onu, 1e-4), mnu=sum_ev,
                        num_massive_neutrinos=3, neutrino_hierarchy='normal', tau=tau)
        return p
    p = build(0.0)
    p = build(p.omnuh2)
    return {'sum': sum_ev, 'omnuh2': float(p.omnuh2),
            'omch2': float(p.omch2), 'ombh2': float(p.ombh2), 'H0': float(p.H0),
            'num_nu_massless': float(p.num_nu_massless),
            'num_nu_massive': int(p.num_nu_massive),
            'nu_mass_eigenstates': int(p.nu_mass_eigenstates),
            'omega_m_total': float(p.ombh2 + p.omch2 + p.omnuh2)}


def main():
    d = json.load(open(os.path.join(BW, R03, 'mask_out', 'instr555_rd_camb_0.000.json')))
    h0, om, wb, ns, tau = d['H0'], d['Om'], d['ombh2'], d['ns'], d['tau']
    print('  r7921 item 24 -- continuity at zero, and the response between nonzero sums')
    print('  555 point: H0 %.5f Om %.5f wb %.6f ns %.5f tau %.5f' % (h0, om, wb, ns, tau))
    print('  builder imported from %s/response_away.py' % R11)

    # ---------------------------------------------- control 5: the configuration at every sum
    print('\n  CAMB\'s neutrino configuration at each sum, READ BEFORE any ratio:')
    cfg = {}
    for s in (0.0,) + TINY + SUMS:
        c = config_at(s, h0, om, wb, ns, tau)
        cfg['%g' % s] = c
        print('    Sigma=%-8g omnuh2=%.6e  massless=%.4f massive=%d eigenstates=%d  omch2=%.8f'
              % (s, c['omnuh2'], c['num_nu_massless'], c['num_nu_massive'],
                 c['nu_mass_eigenstates'], c['omch2']))
    tot = [cfg[k]['omega_m_total'] for k in cfg]
    check('control 1: total omega_m held across all six builds to < 1e-12',
          max(tot) - min(tot) < 1e-12, 'spread %.3e' % (max(tot) - min(tot)))
    check('control 2: omega_b, H0 identical by EXACT equality',
          len({cfg[k]['ombh2'] for k in cfg}) == 1 and len({cfg[k]['H0'] for k in cfg}) == 1)
    switch = cfg['0']['num_nu_massive'] != cfg['0.0001']['num_nu_massive']
    print('    => the massive-species count %s between Sigma = 0 and 1e-4'
          % ('CHANGES' if switch else 'does NOT change'))

    # ---------------------------------------------- the spectra
    L0, U0 = RA.spectra(0.0, h0, om, wb, ns, tau)
    mU0 = RA.binned(U0)
    mL0 = RA.binned(L0)
    keep = np.isfinite(mL0) & np.isin(SC.BLOCK, [0, 1, 2]) \
        & (SC.BIN_LO >= LO) & (SC.BIN_HI <= HI)
    per = {b: int(((SC.BLOCK == b) & keep).sum()) for b in (0, 1, 2)}
    check('control 6: the mask re-derived here keeps 555 bins, 185 per block',
          int(keep.sum()) == 555 and per == {0: 185, 1: 185, 2: 185},
          '%d bins, %s' % (int(keep.sum()), per))

    # determinism
    _, U0b = RA.spectra(0.0, h0, om, wb, ns, tau)
    check('control 7: the Sigma = 0 run repeated is bit-identical',
          bool(np.array_equal(RA.binned(U0b)[keep], mU0[keep])))

    # ---------------------------------------------- 24(1): continuity at zero
    print('\n  24(1) continuity at zero -- per bin on the 555 mask, unlensed')
    u0 = mU0[keep]
    blk = SC.BLOCK[keep]
    cont = {}
    for s in TINY:
        _, Us = RA.spectra(s, h0, om, wb, ns, tau)
        us = RA.binned(Us)[keep]
        dd = us - u0
        row = {}
        for b in (0, 1, 2):
            sel = blk == b
            c0, dc = u0[sel], dd[sel]
            rms = float(np.sqrt(np.mean(c0 ** 2)))
            # TE crosses zero, so |dC|/|C| blows up at a crossing and means nothing there.
            # Guard on |C0| > 0.1*RMS and REPORT how many bins the guard drops.
            g = np.abs(c0) > 0.1 * rms
            row[BLOCKNAME[b]] = {
                'rel_max_guarded': float(np.max(np.abs(dc[g] / c0[g]))),
                'bins_guarded_out': int((~g).sum()),
                'absmax_over_rms': float(np.max(np.abs(dc)) / rms),
                'rms_C0': rms}
        row['rel_max_all_blocks'] = max(row[BLOCKNAME[b]]['rel_max_guarded'] for b in (0, 1, 2))
        row['absmax_over_rms_all'] = max(row[BLOCKNAME[b]]['absmax_over_rms'] for b in (0, 1, 2))
        cont['%g' % s] = row
        print('    Sigma=%-8g  max|dC|/|C| (guarded) = %.3e   max|dC|/RMS = %.3e'
              % (s, row['rel_max_all_blocks'], row['absmax_over_rms_all']))
        for b in (0, 1, 2):
            r = row[BLOCKNAME[b]]
            print('        %s  rel %.3e  (%d bin(s) dropped by the |C0| guard)  absmax/RMS %.3e'
                  % (BLOCKNAME[b], r['rel_max_guarded'], r['bins_guarded_out'],
                     r['absmax_over_rms']))

    r4, r3 = cont['0.0001'], cont['0.001']
    ratio_rel = r3['rel_max_all_blocks'] / r4['rel_max_all_blocks']
    ratio_abs = r3['absmax_over_rms_all'] / r4['absmax_over_rms_all']
    print('    RATIO (the registered discriminator): on the guarded relative measure %.4f, '
          'on the RMS-normalised measure %.4f' % (ratio_rel, ratio_abs))
    check('24(1) max|C(1e-4)-C(0)|/C inside the registered band [1e-7, 1e-3]',
          1e-7 <= r4['rel_max_all_blocks'] <= 1e-3, '%.3e' % r4['rel_max_all_blocks'])
    check('24(1) max|C(1e-3)-C(0)|/C inside the registered band [1e-6, 3e-3]',
          1e-6 <= r3['rel_max_all_blocks'] <= 3e-3, '%.3e' % r3['rel_max_all_blocks'])
    check('24(1) REGISTERED: the ratio is >= 3, i.e. scaling with Sigma and not a step',
          ratio_rel >= 3.0, 'ratio %.4f' % ratio_rel)
    check('24(1) and the same call on the RMS-normalised measure, which needs no guard',
          ratio_abs >= 3.0, 'ratio %.4f' % ratio_abs)

    # ---------------------------------------------- 24(2): between nonzero sums
    print('\n  24(2) the information between nonzero sums')
    Fb = SC.fisher_for(keep)
    m, dat = mL0[keep], SC.X_DATA[keep]
    A = float((m @ Fb @ dat) / (m @ Fb @ m))
    P = Fb - np.outer(Fb @ m, Fb @ m) / (m @ Fb @ m)
    print('    A = %.6f, built at Sigma = 0 from the LENSED model and held' % A)
    check('control 3: P annihilates the amplitude direction it was built from',
          float(abs(m @ P @ m)) / float(abs(m @ Fb @ m)) < 1e-12,
          'residual %.3e' % (float(abs(m @ P @ m)) / float(abs(m @ Fb @ m))))

    ub = {}
    for s in SUMS:
        _, Us = RA.spectra(s, h0, om, wb, ns, tau)
        ub[s] = RA.binned(Us)[keep]

    def inf(vec):
        return float(A * A * vec @ P @ vec)

    # control 4: scale invariance of the projector, as in 22(D)
    def inf_scaled(vec, scale):
        ms = m * scale
        As = float((ms @ Fb @ dat) / (ms @ Fb @ ms))
        Ps = Fb - np.outer(Fb @ ms, Fb @ ms) / (ms @ Fb @ ms)
        return float(As * As * (vec * scale) @ Ps @ (vec * scale))
    probe = (ub[0.15] - ub[0.06]) / 0.09
    base = inf(probe)
    rel = abs(inf_scaled(probe, 1.1e4) - base) / base
    check('control 4: the information is invariant under a global rescaling of the model',
          rel < 1e-10, 'relative change %.3e at scale 1.1e4' % rel)

    rows = {}
    for lab, a, b in (('0.06->0.15', 0.06, 0.15), ('0.15->0.30', 0.15, 0.30)):
        du = (ub[b] - ub[a]) / (b - a)
        F = inf(du)
        rows[lab] = dict(F=F, sigma=float(1.0 / np.sqrt(F)) if F > 0 else None,
                         rms=float(np.sqrt(np.mean(du ** 2))))
        print('    %s : F = %10.2f   sigma = %.6f eV   RMS = %.5f'
              % (lab, F, rows[lab]['sigma'], rows[lab]['rms']))

    # the from-zero figures RECOMPUTED here, not quoted
    fz = {}
    for s in SUMS:
        du = (ub[s] - u0) / s
        fz['%.2f' % s] = inf(du)
    print('    from-zero, recomputed here (not quoted): %s'
          % {k: round(v, 2) for k, v in fz.items()})

    Fa, Fbb = rows['0.06->0.15']['F'], rows['0.15->0.30']['F']
    check('24(2) F(0.06->0.15) inside the registered band [1500, 8000]',
          1500.0 <= Fa <= 8000.0, '%.2f' % Fa)
    check('24(2) F(0.15->0.30) inside the registered band [1500, 8000]',
          1500.0 <= Fbb <= 8000.0, '%.2f' % Fbb)
    check('24(2) the two agree within a factor of two',
          0.5 <= Fa / Fbb <= 2.0, 'ratio %.4f' % (Fa / Fbb))
    check('24(2) REGISTERED: each within 25 % of the from-zero figure at its upper sum',
          abs(Fa / fz['0.15'] - 1) <= 0.25 and abs(Fbb / fz['0.30'] - 1) <= 0.25,
          '%.4f and %.4f of the from-zero figures' % (Fa / fz['0.15'], Fbb / fz['0.30']))

    out = dict(point=dict(H0=h0, Om=om, ombh2=wb, ns=ns, tau=tau),
               camb_version=camb.__version__, amplitude=A,
               bins=int(keep.sum()), per_block=per,
               configuration=cfg, massive_count_changes_at_zero=bool(switch),
               continuity=cont, ratio_relative=ratio_rel, ratio_rms_normalised=ratio_abs,
               between=rows, from_zero_recomputed=fz, failed=FAILED,
               builder='imported from %s/response_away.py' % R11,
               definition='24(1) max|C(s)-C(0)|/C per bin, unlensed, 555 mask, guarded on '
                          '|C0| > 0.1*RMS per block; 24(2) [C(b)-C(a)]/(b-a), unlensed, '
                          'amplitude projected, A and P built at Sigma=0 from the lensed '
                          'model and held')
    with open(os.path.join(HERE, 'continuity_and_between.json'), 'w') as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print('\n  %d control(s)/claim(s) failed: %s' % (len(FAILED), FAILED or 'none'))
    return 1 if FAILED else 0


if __name__ == '__main__':
    sys.exit(main())
