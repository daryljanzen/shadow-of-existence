#!/usr/bin/env python3
"""POST HOC, registered nowhere: WHY the unlensed response dominates.

20(2)'s registered reason was wrong.  It assumed that holding the TOTAL omega_m fixed while raising
Sigma leaves the early-time matter budget alone, so that Sigma could only reach the spectra by
lensing.  The measurement refuted the claim that followed from it (F_uu = 1258 against F_ll = 46).

The correction: at these sums the neutrinos are still RELATIVISTIC at recombination.  For
Sigma = 0.01 .. 0.04 eV the single mass is 0.003 .. 0.013 eV and the non-relativistic transition
z_nr ~ m / (3.15 T_nu0) falls at z ~ 20 .. 80, long after z ~ 1100.  So `omch2 = Om h^2 - wb - onu`
REMOVES cold dark matter from the budget at recombination and replaces it with radiation.  The early
matter density really does change, the acoustic peaks and the early-ISW move, and the unlensed
response is large.

THE TEST: redo the unlensed response holding omega_c fixed instead (letting the total omega_m rise
with omega_nu).  If the correction is right, that response must be much SMALLER, because then the
recombination-epoch CDM density is untouched.  This is a post-hoc test of a mechanism, not a
registered prediction, and it is reported as post hoc.
"""
import importlib.util
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7853 = [d for d in os.listdir(BW) if d.startswith('r7853_cc66_')][0]
R7842 = [d for d in os.listdir(BW) if d.startswith('r7842_60_')][0]
R7903 = [d for d in os.listdir(BW) if d.startswith('r7903_cc66_')][0]
sys.path.insert(0, os.path.join(BW, R7853))
sys.path.insert(0, os.path.join(BW, R7842))

import camb                                                                   # noqa: E402
import score_ttteee as SC                                                     # noqa: E402

spec = importlib.util.spec_from_file_location('cc66_pl',
                                              os.path.join(BW, R7853, 'profile_likeforlike.py'))
PL = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PL)

LO, HI = 100, 1996


def spectra(sum_ev, h0, om, wb, ns, tau, hold):
    """hold='om_m' is what score does; hold='om_c' keeps CDM and lets the total omega_m rise"""
    om_m = om * (h0 / 100.0) ** 2

    def build(onu):
        p = camb.CAMBparams()
        omch2 = (om_m - wb - onu) if hold == 'om_m' else (om_m - wb)
        p.set_cosmology(H0=h0, ombh2=wb, omch2=max(omch2, 1e-4), mnu=sum_ev,
                        num_massive_neutrinos=3, neutrino_hierarchy='normal', tau=tau)
        p.InitPower.set_params(As=2.1e-9, ns=ns)
        p.set_for_lmax(PL.LMAX, lens_potential_accuracy=PL.ACC)
        return p
    p = build(0.0)
    p = build(p.omnuh2)
    r = camb.get_results(p)
    c = r.get_cmb_power_spectra(p, CMB_unit='muK',
                                spectra=['lensed_scalar', 'unlensed_scalar'])
    d = r.get_derived_params()
    return c['lensed_scalar'], c['unlensed_scalar'], float(d['zdrag']), p.omnuh2


def binned(cl):
    return SC.bin_three(np.arange(cl.shape[0], dtype=float), cl[:, 0], cl[:, 3], cl[:, 1])


def main():
    d = json.load(open(os.path.join(BW, R7903, 'mask_out', 'instr555_rd_camb_0.000.json')))
    h0, om, wb, ns, tau = d['H0'], d['Om'], d['ombh2'], d['ns'], d['tau']
    print('  POST HOC -- why the unlensed response dominates (registered nowhere)')
    print('  555 point: H0 %.5f Om %.5f wb %.6f ns %.5f tau %.5f' % (h0, om, wb, ns, tau))
    L0, U0, _, _ = spectra(0.0, h0, om, wb, ns, tau, 'om_m')
    m0 = binned(L0)
    keep = np.isfinite(m0) & np.isin(SC.BLOCK, [0, 1, 2]) \
        & (SC.BIN_LO >= LO) & (SC.BIN_HI <= HI)
    Fb = SC.fisher_for(keep)
    m, dat = m0[keep], SC.X_DATA[keep]
    A = float((m @ Fb @ dat) / (m @ Fb @ m))
    P = Fb - np.outer(Fb @ m, Fb @ m) / (m @ Fb @ m)
    u0 = binned(U0)[keep]
    out = {}
    print('\n  the unlensed response, the same step, two conventions for what is held fixed:')
    for hold in ('om_m', 'om_c'):
        rows = {}
        for hh in (0.01, 0.02, 0.04):
            _, Ub, zdrag, onu = spectra(hh, h0, om, wb, ns, tau, hold)
            du = (binned(Ub)[keep] - u0) / hh
            rows[hh] = float(A * A * du @ P @ du)
        out[hold] = rows
        print('    hold %-5s : F_uu = %s'
              % (hold, '  '.join('h=%.2f %9.2f' % (k, v) for k, v in sorted(rows.items()))))
    ratio = {k: out['om_c'][k] / out['om_m'][k] for k in out['om_m']}
    print('\n    F_uu(omega_c held) / F_uu(omega_m held) = %s'
          % '  '.join('h=%.2f %.4f' % (k, v) for k, v in sorted(ratio.items())))
    ok = all(v < 0.5 for v in ratio.values())
    print('    %s holding CDM fixed instead removes most of the unlensed response: %s'
          % ('[ok]  ' if ok else '[no]  ', 'yes' if ok else 'NO -- the correction is wrong too'))
    # the neutrinos' own epoch, for the record
    _, _, zdrag, onu = spectra(0.04, h0, om, wb, ns, tau, 'om_m')
    mass = 0.04 / 3.0
    z_nr = mass / (3.15 * 1.676e-4)
    print('\n    at Sigma=0.04 eV: omega_nu = %.6f, one mass = %.5f eV,' % (onu, mass))
    print('    z_nr ~ m/(3.15 T_nu0) ~ %.0f, against z_drag = %.0f' % (z_nr, zdrag))
    print('    -- the neutrinos are relativistic at recombination by a factor of ~%.0f in z'
          % (zdrag / z_nr))
    out['ratio'] = ratio
    out['z_nr_at_0p04'] = z_nr
    out['z_drag'] = zdrag
    out['omega_nu_at_0p04'] = float(onu)
    out['verdict'] = ('holding omega_c instead of omega_m removes most of the unlensed response'
                      if ok else 'the corrected mechanism does NOT survive its own test')
    out['status'] = 'POST HOC -- registered nowhere, reported as post hoc'
    with open(os.path.join(HERE, 'mechanism_posthoc.json'), 'w') as f:
        json.dump(out, f, indent=1, sort_keys=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
