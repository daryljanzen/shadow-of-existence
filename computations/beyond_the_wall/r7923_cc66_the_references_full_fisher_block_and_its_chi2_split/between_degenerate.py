#!/usr/bin/env python3
"""r7923, ruling (3): 24(2)'s between-sums informations RE-RUN DEGENERATE.

r7923 ruled that the comparison standardises on three DEGENERATE species on both sides, because
that is what the instrument's bank carries, and that 24(2)'s 3173.37 and 4510.45 -- built with
neutrino_hierarchy='normal' at their 0.06 end -- must be re-run degenerate before anyone compares
them with 60's between-sum secants (3830.5 and 4027.6, r7922).

NOT REGISTERED, and deliberately so: this is a measured quantity re-run under a ruled convention,
not a new claim. The registration that governs it is 24(2)'s own, in r7921's PREDICTION.md.

The builder is r7921's degenerate_control.spectra_deg, imported rather than re-implemented, so the
species configuration is the one r7923's ruling (1) names and not a second opinion about it.
"""
import importlib.util
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R21 = [d for d in os.listdir(BW) if d.startswith('r7921_cc66_')][0]
R03 = [d for d in os.listdir(BW) if d.startswith('r7903_cc66_')][0]

spec = importlib.util.spec_from_file_location('dg', os.path.join(BW, R21, 'degenerate_control.py'))
DG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(DG)
RA, SC = DG.RA, DG.SC
import camb                                                                    # noqa: E402

# 24(2) as it was banked, built NORMAL at its 0.06 end
NORMAL = {'0.06->0.15': 3173.37, '0.15->0.30': 4510.45}
FAILED = []


def check(tag, ok, said=''):
    print('    %s %-56s %s' % ('[ok]  ' if ok else '[FAIL]', tag, said))
    if not ok:
        FAILED.append(tag)


def main():
    d = json.load(open(os.path.join(BW, R03, 'mask_out', 'instr555_rd_camb_0.000.json')))
    h0, om, wb, ns, tau = d['H0'], d['Om'], d['ombh2'], d['ns'], d['tau']
    print('  r7923 ruling (3) -- 24(2) re-run DEGENERATE')
    print('  builder imported from %s/degenerate_control.py' % R21)

    L0, U0, p0 = DG.spectra_deg(0.0, h0, om, wb, ns, tau)
    mL0, mU0 = RA.binned(L0), RA.binned(U0)
    keep = np.isfinite(mL0) & np.isin(SC.BLOCK, [0, 1, 2]) \
        & (SC.BIN_LO >= RA.LO) & (SC.BIN_HI <= RA.HI)
    per = {b: int(((SC.BLOCK == b) & keep).sum()) for b in (0, 1, 2)}
    check('the 555 mask is re-derived, 185 per block',
          int(keep.sum()) == 555 and per == {0: 185, 1: 185, 2: 185},
          '%d bins, %s' % (int(keep.sum()), per))
    Fb = SC.fisher_for(keep)
    m, dat = mL0[keep], SC.X_DATA[keep]
    A = float((m @ Fb @ dat) / (m @ Fb @ m))
    P = Fb - np.outer(Fb @ m, Fb @ m) / (m @ Fb @ m)
    u0 = mU0[keep]
    print('    A = %.6f, built at Sigma = 0 from the lensed model and held' % A)

    ub, cfg = {}, {}
    for s in (0.06, 0.15, 0.30):
        _, Us, p = DG.spectra_deg(s, h0, om, wb, ns, tau)
        ub[s] = RA.binned(Us)[keep]
        cfg['%.2f' % s] = dict(num_nu_massive=int(p.num_nu_massive),
                               nu_mass_eigenstates=int(p.nu_mass_eigenstates),
                               num_nu_massless=float(p.num_nu_massless),
                               omnuh2=float(p.omnuh2))
    # ruling (1): three degenerate species, asserted and REPORTED
    print('    configuration at each sum (ruling (1)):')
    for k in sorted(cfg):
        c = cfg[k]
        print('      Sigma=%s  massive=%d eigenstates=%d massless=%.4f omnuh2=%.6e'
              % (k, c['num_nu_massive'], c['nu_mass_eigenstates'],
                 c['num_nu_massless'], c['omnuh2']))
    check('ruling (1): THREE massive species in ONE eigenstate, none massless, at every sum',
          all(cfg[k]['num_nu_massive'] == 3 and cfg[k]['nu_mass_eigenstates'] == 1
              and cfg[k]['num_nu_massless'] == 0.0 for k in cfg))

    rows = {}
    for lab, a, b in (('0.06->0.15', 0.06, 0.15), ('0.15->0.30', 0.15, 0.30)):
        du = (ub[b] - ub[a]) / (b - a)
        F = float(A * A * du @ P @ du)
        rows[lab] = dict(F_degenerate=F, F_normal_banked=NORMAL[lab],
                         ratio=F / NORMAL[lab],
                         sigma=float(1.0 / np.sqrt(F)) if F > 0 else None)
        print('    %s : F(degenerate) = %9.2f   banked F(normal) = %9.2f   ratio %.5f'
              % (lab, F, NORMAL[lab], F / NORMAL[lab]))

    # the LOWER secant has its 0.06 end in the configuration the ruling retires, so it is the
    # one expected to move; the upper secant uses 0.15 and 0.30, both already degenerate-equivalent.
    lo, hi = rows['0.06->0.15'], rows['0.15->0.30']
    check('the UPPER secant (0.15->0.30) barely moves, both ends already three-massive',
          abs(hi['ratio'] - 1.0) < 0.01, 'ratio %.5f' % hi['ratio'])
    check('the LOWER secant (0.06->0.15) is the one that moves, its 0.06 end having been the '
          'one-eigenstate build the ruling retires',
          abs(lo['ratio'] - 1.0) > abs(hi['ratio'] - 1.0),
          'lower %.5f against upper %.5f' % (lo['ratio'], hi['ratio']))

    out = dict(point=dict(H0=h0, Om=om, ombh2=wb, ns=ns, tau=tau), amplitude=A,
               camb_version=camb.__version__, bins=int(keep.sum()), per_block=per,
               configuration=cfg, rows=rows, failed=FAILED, registered=False,
               ruling='r7923 (3); convention from r7923 (1), three degenerate species',
               definition='[C(b)-C(a)]/(b-a), unlensed, amplitude projected, 555 mask, A and P '
                          'built at Sigma=0 from the lensed model and held, DEGENERATE build')
    with open(os.path.join(HERE, 'between_degenerate.json'), 'w') as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print('\n  %d check(s) failed: %s' % (len(FAILED), FAILED or 'none'))
    return 1 if FAILED else 0


if __name__ == '__main__':
    sys.exit(main())
