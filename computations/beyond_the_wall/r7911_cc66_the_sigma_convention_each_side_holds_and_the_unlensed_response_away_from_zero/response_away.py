#!/usr/bin/env python3
"""r7911 item 21(2): the unlensed response away from Sigma = 0.

Per-bin [C(Sigma) - C(0)] / Sigma at Sigma = 0.06, 0.15 and 0.30 eV, UNLENSED, with the amplitude
direction projected out, on the instrument's 555-bin mask, and the information each carries in the
SAME Fisher form as r7909's 20(2): F = A^2 d^T P d.

A and P are built at Sigma = 0 from the LENSED model -- the same A and P r7909's split used -- and
held across all three sums, so F(0.06) is directly comparable to that split's F_uu = 1257.92.

NEITHER profile_likeforlike.py NOR score_ttteee.py NOR any file of 60's IS EDITED.
"""
import importlib.util
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R53 = [d for d in os.listdir(BW) if d.startswith('r7853_cc66_')][0]
R42 = [d for d in os.listdir(BW) if d.startswith('r7842_60_')][0]
R03 = [d for d in os.listdir(BW) if d.startswith('r7903_cc66_')][0]
sys.path.insert(0, os.path.join(BW, R53))
sys.path.insert(0, os.path.join(BW, R42))

import camb                                                                   # noqa: E402
import score_ttteee as SC                                                     # noqa: E402

spec = importlib.util.spec_from_file_location('pl', os.path.join(BW, R53, 'profile_likeforlike.py'))
PL = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PL)

LO, HI = 100, 1996
SUMS = (0.06, 0.15, 0.30)
FAILED = []


def check(tag, ok, said):
    print('    %s %-50s %s' % ('[ok]  ' if ok else '[FAIL]', tag, said))
    if not ok:
        FAILED.append(tag)


def spectra(sum_ev, h0, om, wb, ns, tau):
    """score's OWN build; lensed and unlensed from ONE get_results (control 1)"""
    om_m = om * (h0 / 100.0) ** 2

    def build(onu):
        p = camb.CAMBparams()
        p.set_cosmology(H0=h0, ombh2=wb, omch2=max(om_m - wb - onu, 1e-4), mnu=sum_ev,
                        num_massive_neutrinos=3, neutrino_hierarchy='normal', tau=tau)
        p.InitPower.set_params(As=2.1e-9, ns=ns)
        p.set_for_lmax(PL.LMAX, lens_potential_accuracy=PL.ACC)
        return p
    p = build(0.0)
    p = build(p.omnuh2)
    r = camb.get_results(p)
    c = r.get_cmb_power_spectra(p, CMB_unit='muK',
                                spectra=['lensed_scalar', 'unlensed_scalar'])
    return c['lensed_scalar'], c['unlensed_scalar']


def binned(cl):
    return SC.bin_three(np.arange(cl.shape[0], dtype=float), cl[:, 0], cl[:, 3], cl[:, 1])


def main():
    d = json.load(open(os.path.join(BW, R03, 'mask_out', 'instr555_rd_camb_0.000.json')))
    h0, om, wb, ns, tau = d['H0'], d['Om'], d['ombh2'], d['ns'], d['tau']
    print('  r7911 item 21(2) -- the unlensed response away from Sigma = 0')
    print('  555 point: H0 %.5f Om %.5f wb %.6f ns %.5f tau %.5f' % (h0, om, wb, ns, tau))

    L0, U0 = spectra(0.0, h0, om, wb, ns, tau)
    mL0, mU0 = binned(L0), binned(U0)
    keep = np.isfinite(mL0) & np.isin(SC.BLOCK, [0, 1, 2]) \
        & (SC.BIN_LO >= LO) & (SC.BIN_HI <= HI)
    per = {b: int(((SC.BLOCK == b) & keep).sum()) for b in (0, 1, 2)}
    check('the mask keeps 555 bins, 185 per block',
          int(keep.sum()) == 555 and per == {0: 185, 1: 185, 2: 185},
          '%d bins, %s' % (int(keep.sum()), per))
    Fb = SC.fisher_for(keep)
    m, dat = mL0[keep], SC.X_DATA[keep]
    A = float((m @ Fb @ dat) / (m @ Fb @ m))
    P = Fb - np.outer(Fb @ m, Fb @ m) / (m @ Fb @ m)
    print('    A = %.6f, built at Sigma = 0 from the LENSED model and held' % A)

    u0 = mU0[keep]
    rows, vecs = {}, {}
    for s in SUMS:
        _, Us = spectra(s, h0, om, wb, ns, tau)
        du = (binned(Us)[keep] - u0) / s
        vecs[s] = du
        F = float(A * A * du @ P @ du)
        rows[s] = dict(F=F, sigma=float(1.0 / np.sqrt(F)) if F > 0 else None,
                       rms=float(np.sqrt(np.mean(du ** 2))))
        print('    Sigma=%.2f: F = %10.2f   sigma = %.6f eV   RMS(response) = %.5f'
              % (s, F, rows[s]['sigma'], rows[s]['rms']))

    Fs = [rows[s]['F'] for s in SUMS]
    check('21(2) the information FALLS across the three sums',
          Fs[0] > Fs[1] > Fs[2], '%.1f > %.1f > %.1f' % tuple(Fs))
    check('21(2) F(0.06) inside the registered band [400, 4000]',
          400.0 <= Fs[0] <= 4000.0, '%.2f' % Fs[0])
    check('21(2) the fall is at most a factor of 10', Fs[0] / Fs[2] <= 10.0,
          'factor %.3f' % (Fs[0] / Fs[2]))
    c06, c30 = vecs[0.06], vecs[0.30]
    rho = float(np.corrcoef(c06, c30)[0, 1])
    check('21(2) the 0.06 and 0.30 per-bin vectors correlate above 0.8',
          rho > 0.8, 'rho = %.6f' % rho)
    # control 3: the Sigma=0.06 secant against the banked Sigma -> 0 forward difference
    banked = 1257.9167
    check('control: F(0.06) within a factor of 3 of the banked 1257.92',
          (1.0 / 3.0) <= Fs[0] / banked <= 3.0, 'ratio %.4f' % (Fs[0] / banked))

    out = dict(point=dict(H0=h0, Om=om, ombh2=wb, ns=ns, tau=tau), amplitude=A,
               bins=int(keep.sum()), per_block=per, banked_sigma_to_zero=banked,
               rows={('%.2f' % s): rows[s] for s in SUMS},
               rho_06_30=rho, failed=FAILED,
               definition='[C(Sigma)-C(0)]/Sigma, unlensed, amplitude projected, 555 mask, '
                          'A and P built at Sigma=0 from the lensed model and held')
    with open(os.path.join(HERE, 'response_away.json'), 'w') as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print('\n  %d control(s)/claim(s) failed: %s' % (len(FAILED), FAILED or 'none'))
    return 1 if FAILED else 0


if __name__ == '__main__':
    sys.exit(main())
