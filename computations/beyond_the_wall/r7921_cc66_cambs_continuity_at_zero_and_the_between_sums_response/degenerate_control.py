#!/usr/bin/env python3
"""r7921 cc66, UNREGISTERED CONTROL on my OWN banked figures, prompted by 24(1)'s configuration read.

24(1) required me to report which configuration CAMB builds at each sum before forming any ratio.
Doing that showed something the order did not ask about: under neutrino_hierarchy='normal' -- the
build that produced my banked 3454.61 / 3282.57 / 3869.20 / 4002.41 / 3980.03 -- Sigma = 0.06 is the
ONLY one of the five sums that carries ONE massive eigenstate and 2.0293 MASSLESS species, while
0.15 and above carry THREE massive in TWO eigenstates and none massless.

That boundary is exactly where the reported ratio pattern breaks (0.559 at 0.06; 0.93x above).

So this re-runs the same Fisher form under the DEGENERATE build, whose configuration is UNIFORM
across all five sums (3 massive, 1 eigenstate, 0 massless from 1e-4 up), to test whether the 0.06
outlier survives a comparison that crosses no configuration boundary.

NOT REGISTERED, and offered as a control on my own earlier numbers rather than as a result. The
configuration census it rests on is a determinate fact about which species a run built, not a
prediction.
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
SUMS = (0.06, 0.15, 0.30, 0.45, 0.60)
BANKED = {0.06: 3454.6060, 0.15: 3282.5704, 0.30: 3869.2041, 0.45: 4002.4096, 0.60: 3980.0272}
FAILED = []


def check(tag, ok, said=''):
    print('    %s %-54s %s' % ('[ok]  ' if ok else '[FAIL]', tag, said))
    if not ok:
        FAILED.append(tag)


def spectra_deg(sum_ev, h0, om, wb, ns, tau):
    """IDENTICAL to r7911's spectra() except the hierarchy argument is omitted (degenerate)."""
    om_m = om * (h0 / 100.0) ** 2

    def build(onu):
        p = camb.CAMBparams()
        p.set_cosmology(H0=h0, ombh2=wb, omch2=max(om_m - wb - onu, 1e-4), mnu=sum_ev,
                        num_massive_neutrinos=3, tau=tau)
        p.InitPower.set_params(As=2.1e-9, ns=ns)
        p.set_for_lmax(RA.PL.LMAX, lens_potential_accuracy=RA.PL.ACC)
        return p
    p = build(0.0)
    p = build(p.omnuh2)
    r = camb.get_results(p)
    c = r.get_cmb_power_spectra(p, CMB_unit='muK',
                                spectra=['lensed_scalar', 'unlensed_scalar'])
    return c['lensed_scalar'], c['unlensed_scalar'], p


def main():
    d = json.load(open(os.path.join(BW, R03, 'mask_out', 'instr555_rd_camb_0.000.json')))
    h0, om, wb, ns, tau = d['H0'], d['Om'], d['ombh2'], d['ns'], d['tau']
    print('  r7921 cc66 -- UNREGISTERED control: the five sums under the DEGENERATE build')

    L0, U0, p0 = spectra_deg(0.0, h0, om, wb, ns, tau)
    mL0, mU0 = RA.binned(L0), RA.binned(U0)
    keep = np.isfinite(mL0) & np.isin(SC.BLOCK, [0, 1, 2]) \
        & (SC.BIN_LO >= RA.LO) & (SC.BIN_HI <= RA.HI)
    check('the mask keeps 555 bins', int(keep.sum()) == 555, '%d' % int(keep.sum()))
    Fb = SC.fisher_for(keep)
    m, dat = mL0[keep], SC.X_DATA[keep]
    A = float((m @ Fb @ dat) / (m @ Fb @ m))
    P = Fb - np.outer(Fb @ m, Fb @ m) / (m @ Fb @ m)
    u0 = mU0[keep]
    print('    A = %.6f, built at Sigma = 0 from the lensed model and held' % A)

    cfgs, rows = {}, {}
    for s in SUMS:
        _, Us, p = spectra_deg(s, h0, om, wb, ns, tau)
        cfgs['%.2f' % s] = dict(omnuh2=float(p.omnuh2),
                                num_nu_massless=float(p.num_nu_massless),
                                num_nu_massive=int(p.num_nu_massive),
                                nu_mass_eigenstates=int(p.nu_mass_eigenstates))
        du = (RA.binned(Us)[keep] - u0) / s
        F = float(A * A * du @ P @ du)
        rows['%.2f' % s] = dict(F_degenerate=F, F_normal_banked=BANKED[s],
                                ratio=F / BANKED[s])
        print('    Sigma=%.2f  F(degenerate) = %9.2f   banked F(normal) = %9.2f   ratio %.5f'
              % (s, F, BANKED[s], F / BANKED[s]))

    eig = {cfgs[k]['nu_mass_eigenstates'] for k in cfgs}
    mls = {cfgs[k]['num_nu_massless'] for k in cfgs}
    check('the degenerate build\'s configuration is UNIFORM across all five sums',
          len(eig) == 1 and len(mls) == 1,
          'eigenstates %s, massless %s' % (sorted(eig), sorted(mls)))

    Fd = [rows['%.2f' % s]['F_degenerate'] for s in SUMS]
    # was the 0.06 figure the outlier under 'normal'?  it is the only sum BELOW its neighbours
    Fn = [BANKED[s] for s in SUMS]
    print('    normal   : %s' % [round(x, 1) for x in Fn])
    print('    degenerate: %s' % [round(x, 1) for x in Fd])
    sh_n = Fn[0] / np.mean(Fn[1:])
    sh_d = Fd[0] / np.mean(Fd[1:])
    print('    F(0.06) over the mean of the four higher sums:  normal %.5f   degenerate %.5f'
          % (sh_n, sh_d))
    check('the 0.06 point moves by more than 1 per cent between the two builds',
          abs(rows['0.06']['ratio'] - 1.0) > 0.01,
          'ratio %.5f' % rows['0.06']['ratio'])
    check('the four higher sums move by less than the 0.06 point does',
          all(abs(rows['%.2f' % s]['ratio'] - 1.0) < abs(rows['0.06']['ratio'] - 1.0)
              for s in SUMS[1:]),
          '%s' % [round(rows['%.2f' % s]['ratio'], 5) for s in SUMS[1:]])

    per = {b: int(((SC.BLOCK == b) & keep).sum()) for b in (0, 1, 2)}
    out = dict(point=dict(H0=h0, Om=om, ombh2=wb, ns=ns, tau=tau), amplitude=A,
               bins=int(keep.sum()), per_block=per,
               camb_version=camb.__version__, configurations=cfgs, rows=rows,
               share_0p06_normal=float(sh_n), share_0p06_degenerate=float(sh_d),
               failed=FAILED, registered=False,
               definition='same Fisher form as 21(2)/22(2) but with neutrino_hierarchy omitted, '
                          'so the species configuration is uniform across the five sums')
    with open(os.path.join(HERE, 'degenerate_control.json'), 'w') as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print('\n  %d check(s) failed: %s' % (len(FAILED), FAILED or 'none'))
    return 1 if FAILED else 0


if __name__ == '__main__':
    sys.exit(main())
