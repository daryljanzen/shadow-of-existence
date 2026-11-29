#!/usr/bin/env python3
"""r7915 item 22: this seat's own read of the instrument's unlensed Sigma information.

22(1)  three reads on the bank the limit reads:
         (A) within ONE rung -- S000 -> S006/S015/S030 entirely inside pol_grid_bvel1_nufd_only;
         (B) the COMPOSITE as limits_nuhier.py assembles it -- S000 from nufd_only, the positives
             from nuhier;
         (C) the RUNG DIFFERENCE at the overlap, nufd_only against nuhier at each positive sum,
             which says how much of (B)'s step is rung rather than Sigma.
22(2)  the same Fisher form on CAMB at the bank's five hierarchy sums.

The banked spectra are UNLENSED: model3 applies its lensing operators on top of them
(`_bin_through`).  This read passes UNIT operators, i.e. bins the bank's own arrays, which is what
"the instrument's unlensed response" means.

NOTHING IS REBUILT and POL_DIR IS NEVER SET: the two banks are read directly by path, each file's
SHA-256 recorded.  No file of 60's is edited.
"""
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
BANK = os.path.join(BW, 'bank')
NUFD = os.path.join(BANK, 'pol_grid_bvel1_nufd_only')
NUHIER = os.path.join(BANK, 'pol_grid_bvel1_nuhier')
R42 = [d for d in os.listdir(BW) if d.startswith('r7842_60_')][0]
R53 = [d for d in os.listdir(BW) if d.startswith('r7853_cc66_')][0]
R03 = [d for d in os.listdir(BW) if d.startswith('r7903_cc66_')][0]
sys.path.insert(0, os.path.join(BW, R42))
sys.path.insert(0, os.path.join(BW, R53))

import score_ttteee as SC                                                     # noqa: E402

ARM = 'lcdm'                     #: 60's fisher_block reads Model3('lcdm'); the second read matches
LO, HI = 100, 1996
SUM_OF = {'S000': 0.0, 'S006': 0.06, 'S015': 0.15, 'S030': 0.30,
          'S045': 0.45, 'S060': 0.60}
FAILED = []
BLOBS = {}


def check(tag, ok, said):
    print('    %s %-52s %s' % ('[ok]  ' if ok else '[FAIL]', tag, said))
    if not ok:
        FAILED.append(tag)


def load(bankdir, tag):
    """the bank's own arrays, with the file's identity recorded (control 1)"""
    p = os.path.join(bankdir, '%s_%s.npz' % (ARM, tag))
    h = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    BLOBS[os.path.relpath(p, BW)] = h
    with np.load(p, allow_pickle=True) as z:
        return (np.asarray(z['ls'], float), np.asarray(z['Dl'], float),
                np.asarray(z['Dl_TE'], float), np.asarray(z['Dl_EE'], float))


def binned_bank(bankdir, tag):
    """UNIT operators: model3's _bin_through with rtt=ree=1 and cte=0 is SC.bin_three on the bank"""
    ls, tt, te, ee = load(bankdir, tag)
    return SC.bin_three(ls, tt, te, ee)


def mask_of(vec):
    return np.isfinite(vec) & np.isin(SC.BLOCK, [0, 1, 2]) \
        & (SC.BIN_LO >= LO) & (SC.BIN_HI <= HI)


def weights(m0, keep):
    F = SC.fisher_for(keep)
    m, d = m0[keep], SC.X_DATA[keep]
    A = float((m @ F @ d) / (m @ F @ m))
    P = F - np.outer(F @ m, F @ m) / (m @ F @ m)
    return A, P


def info(A, P, d):
    return float(A * A * d @ P @ d)


def main():
    out = {}
    print('  r7915 item 22 -- the second read, on the bank the limit reads')
    print('  arm %s; banks read by path, nothing rebuilt, POL_DIR never set' % ARM)

    b000 = binned_bank(NUFD, 'S000')
    keep = mask_of(b000)
    per = {b: int(((SC.BLOCK == b) & keep).sum()) for b in (0, 1, 2)}
    nb = int(keep.sum())
    print('\n  Ⓞ the mask the BANK can actually fill')
    check('the bank covers the full 555, 185 per block',
          nb == 555 and per == {0: 185, 1: 185, 2: 185}, '%d bin(s), %s' % (nb, per))
    A_i, P_i = weights(b000, keep)
    print('    instrument A at S000 = %.6g  (the bank carries its own normalisation)' % A_i)

    print('\n  Ⓐ within ONE rung: nufd_only throughout -- a pure Sigma read')
    rowsA = {}
    for tag in ('S006', 'S015', 'S030'):
        s = SUM_OF[tag]
        d = (binned_bank(NUFD, tag)[keep] - b000[keep]) / s
        rowsA[tag] = info(A_i, P_i, d)
        print('    S000 -> %s (Sigma=%.2f): F = %12.4f' % (tag, s, rowsA[tag]))
    check('Ⓐ reads only files under the nufd_only bank (control 2)',
          all('nufd_only' in k for k in BLOBS if k.endswith(('S000.npz', 'S006.npz',
                                                             'S015.npz', 'S030.npz'))),
          '%d blob(s) so far, all nufd_only' % len(BLOBS))

    print('\n  Ⓑ the COMPOSITE, as limits_nuhier.py assembles it: S000 nufd, positives nuhier')
    rowsB = {}
    for tag in ('S006', 'S015', 'S030', 'S045', 'S060'):
        s = SUM_OF[tag]
        d = (binned_bank(NUHIER, tag)[keep] - b000[keep]) / s
        rowsB[tag] = info(A_i, P_i, d)
        print('    S000(nufd) -> %s(nuhier) (Sigma=%.2f): F = %12.4f' % (tag, s, rowsB[tag]))

    print('\n  Ⓒ the RUNG DIFFERENCE at the overlap -- how much of Ⓑ is rung and not Sigma')
    rowsC = {}
    for tag in ('S006', 'S015', 'S030', 'S045', 'S060'):
        dd = (binned_bank(NUHIER, tag)[keep] - binned_bank(NUFD, tag)[keep]) / SUM_OF[tag]
        rowsC[tag] = info(A_i, P_i, dd)
        print('    rung(%s): F = %12.4f' % (tag, rowsC[tag]))
    share = rowsC['S006'] / rowsA['S006']
    print('    rung share at S006, against Ⓐ\'s own step: %.4f' % share)

    print('\n  the registered claims of 22(1)')
    check('1. the composite instrument EXCEEDS the pre-repair 565.1',
          rowsB['S006'] > 565.0, 'F_B(0.06) = %.4f' % rowsB['S006'])
    check('1. inside the registered band [565, 6000]',
          565.0 <= rowsB['S006'] <= 6000.0, '%.4f' % rowsB['S006'])
    check('3. the rung difference at S006 carries at least 5 per cent of Ⓐ\'s step',
          share >= 0.05, 'share %.4f' % share)
    check('4. Ⓐ and Ⓑ differ at 0.06 by more than Ⓐ\'s own 0.06->0.15 step',
          abs(rowsB['S006'] - rowsA['S006']) > abs(rowsA['S015'] - rowsA['S006']),
          '|%.2f - %.2f| = %.2f against %.2f'
          % (rowsB['S006'], rowsA['S006'], abs(rowsB['S006'] - rowsA['S006']),
             abs(rowsA['S015'] - rowsA['S006'])))

    print('\n  Ⓓ 22(2): CAMB at the bank\'s five hierarchy sums, same Fisher form')
    import camb                                                               # noqa: E402
    spec = importlib.util.spec_from_file_location(
        'pl', os.path.join(BW, R53, 'profile_likeforlike.py'))
    PL = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(PL)
    pt = json.load(open(os.path.join(BW, R03, 'mask_out', 'instr555_rd_camb_0.000.json')))
    h0, om, wb, ns, tau = pt['H0'], pt['Om'], pt['ombh2'], pt['ns'], pt['tau']

    def camb_spec(sum_ev):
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

    def binc(cl):
        return SC.bin_three(np.arange(cl.shape[0], dtype=float), cl[:, 0], cl[:, 3], cl[:, 1])

    L0, U0 = camb_spec(0.0)
    mL0, mU0 = binc(L0), binc(U0)
    kc = mask_of(mL0)
    A_c, P_c = weights(mL0, kc)
    u0 = mU0[kc]
    rowsD = {}
    for s in (0.06, 0.15, 0.30, 0.45, 0.60):
        _, Us = camb_spec(s)
        rowsD['%.2f' % s] = info(A_c, P_c, (binc(Us)[kc] - u0) / s)
        print('    CAMB Sigma=%.2f: F = %12.4f' % (s, rowsD['%.2f' % s]))
    check('5. CAMB F(0.06) reproduces r7911\'s banked 3454.61 exactly',
          abs(round(rowsD['0.06'], 2) - 3454.61) <= 1e-9, '%.4f' % rowsD['0.06'])
    check('6. the CAMB sequence is non-monotone: F(0.15) < F(0.06) and F(0.60) > F(0.45)',
          rowsD['0.15'] < rowsD['0.06'] and rowsD['0.60'] > rowsD['0.45'],
          '%.1f < %.1f and %.1f > %.1f' % (rowsD['0.15'], rowsD['0.06'],
                                           rowsD['0.60'], rowsD['0.45']))
    check('7. every CAMB reading inside [1000, 20000]',
          all(1000.0 <= v <= 20000.0 for v in rowsD.values()),
          'min %.1f max %.1f' % (min(rowsD.values()), max(rowsD.values())))
    R = rowsD['0.06'] / rowsB['S006']
    print('\n    R = F_CAMB(0.06) / F_instr,composite(0.06) = %.4f' % R)
    check('2. R falls below the pre-repair 2.2', R < 2.2, 'R = %.4f' % R)
    check('2. inside the registered band [0.4, 2.2]', 0.4 <= R <= 2.2, '%.4f' % R)

    out.update(arm=ARM, bins=nb, per_block=per, amplitude_instrument=A_i,
               amplitude_camb=A_c, within_rung=rowsA, composite=rowsB, rung_difference=rowsC,
               rung_share_at_S006=share, camb=rowsD, R_at_0p06=R, blobs=BLOBS, failed=FAILED,
               note=('A and P are built at Sigma=0 from EACH SIDE\'s own model and held across '
                     'that side\'s sums; they are not shared between sides, because the amplitude '
                     'direction belongs to the model being differentiated'))
    with open(os.path.join(HERE, 'second_read.json'), 'w') as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print('\n  %d control(s)/claim(s) failed: %s' % (len(FAILED), FAILED or 'none'))
    return 1 if FAILED else 0


if __name__ == '__main__':
    sys.exit(main())
