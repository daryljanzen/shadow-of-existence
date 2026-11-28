#!/usr/bin/env python3
"""r7909 item 20: where the reference's Sigma information sits.

20(1)  my 19(2) block's object is score's TOTAL (CMB + lensing + tau prior + BAO).  Recomputed here
       on 60's definition: CMB ONLY, 555 bins, amplitude profiled, tau held, Sigma right-derivative.
20(2)  sigma(Sigma) with the other four FIXED, split exactly into the unlensed response's own
       information, the lensing part's own, and the cross term:  F = F_uu + 2 F_ul + F_ll.
20(3)  CAMB's lensed/unlensed TT ratio at Sigma = 0.06 and 0.30, at the reference cosmology and with
       (H0, Om) moved 1 sigma along 60's degenerate direction.

NEITHER profile_likeforlike.py NOR score_ttteee.py IS EDITED.  The masked CMB chi2 is reached by
installing r7903's mask_rescore wrapper, exactly as r7903's fisher_block does, and reading score's
own returned det['chi2_cmb'].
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


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


PL = _load('cc66_pl', os.path.join(BW, R7853, 'profile_likeforlike.py'))
MK = _load('cc66_mask', os.path.join(BW, R7903, 'mask_rescore.py'))

NAMES = ('Sigma', 'H0', 'Om', 'omega_b', 'n_s')
STEP = (0.01, 0.20, 0.0020, 0.00010, 0.0040)       #: r7903's own steps, unchanged
MODE = 'rd_camb'
LO, HI = 100, 1996                                  #: the instrument's own mask
FAILED = []


def check(tag, ok, said):
    print('    %s %-46s %s' % ('[ok]  ' if ok else '[FAIL]', tag, said))
    if not ok:
        FAILED.append(tag)


# ---------------------------------------------------------------- the evaluation point and stencil

def point(mask):
    """each mask at ITS OWN Sigma=0 best fit -- r7903's fisher_block does exactly this"""
    if mask is None:
        d = json.load(open(os.path.join(BW, R7853, 'out5', '%s_0.000.json' % MODE)))
    else:
        d = json.load(open(os.path.join(BW, R7903, 'mask_out',
                                       '%s_%s_0.000.json' % (mask, MODE))))
    return [0.0, d['H0'], d['Om'], d['ombh2'], d['ns']], d['tau'], d['total']


def sweep(x0, tau, masked):
    """every point r7903's stencil needs, for ONE mask, at THAT mask's own point"""
    offs = set()
    n = len(x0)
    offs.add(tuple([0.0] * n))
    for i in range(n):
        h = STEP[i]
        if i == 0:
            for m in (1.0, 2.0):
                d = [0.0] * n
                d[i] = m * h
                offs.add(tuple(d))
        else:
            for s in (1.0, -1.0):
                d = [0.0] * n
                d[i] = s * h
                offs.add(tuple(d))
    for i in range(n):
        for j in range(i + 1, n):
            hi, hj = STEP[i], STEP[j]
            si = (1.0,) if i == 0 else (1.0, -1.0)
            for a in si:
                for b in (1.0, -1.0):
                    d = [0.0] * n
                    d[i], d[j] = a * hi, b * hj
                    offs.add(tuple(d))
            if i == 0:
                for b in (1.0, -1.0):
                    d = [0.0] * n
                    d[j] = b * hj
                    offs.add(tuple(d))
    SC.chi2_of = MK._masked(LO, HI) if masked else MK._ORIG
    vals = {}
    for o in sorted(offs):
        x = [x0[i] + o[i] for i in range(n)]
        tot, det = PL.score(x[0], x[1], x[2], x[3], x[4], tau, MODE)
        vals[o] = (float(tot), float(det.get('chi2_cmb', float('nan'))))
    SC.chi2_of = MK._ORIG
    print('    %-7s %d point(s) scored at its own best fit' %
          ('masked' if masked else 'uncut', len(vals)))
    return vals


def fisher_from(vals, which):
    """r7903's stencil exactly: central in the four, FORWARD in Sigma; which=0 total, 1 cmb-only"""
    n = len(NAMES)
    H = np.zeros((n, n))

    def f(d):
        return vals[tuple(round(v, 12) for v in d)][which]

    z = [0.0] * n
    f0 = f(z)
    for i in range(n):
        h = STEP[i]
        a, b = [0.0] * n, [0.0] * n
        if i == 0:
            a[i], b[i] = h, 2.0 * h
            H[i, i] = (f(b) - 2.0 * f(a) + f0) / (h * h)
        else:
            a[i], b[i] = h, -h
            H[i, i] = (f(a) - 2.0 * f0 + f(b)) / (h * h)
    for i in range(n):
        for j in range(i + 1, n):
            hi, hj = STEP[i], STEP[j]
            if i == 0:
                pp, pm, zp, zm = ([0.0] * n for _ in range(4))
                pp[i], pp[j] = hi, hj
                pm[i], pm[j] = hi, -hj
                zp[j], zm[j] = hj, -hj
                H[i, j] = (f(pp) - f(pm) - f(zp) + f(zm)) / (2.0 * hi * hj)
            else:
                pp, pm, mp, mm = ([0.0] * n for _ in range(4))
                pp[i], pp[j] = hi, hj
                pm[i], pm[j] = hi, -hj
                mp[i], mp[j] = -hi, hj
                mm[i], mm[j] = -hi, -hj
                H[i, j] = (f(pp) - f(pm) - f(mp) + f(mm)) / (4.0 * hi * hj)
            H[j, i] = H[i, j]
    return 0.5 * H


def sigmas(F):
    C = np.linalg.inv(F)
    return float(np.sqrt(C[0, 0])), float(np.sqrt(1.0 / F[0, 0]))


# ------------------------------------------------------------------- spectra, lensed and unlensed

def spectra(sum_ev, h0, om, wb, ns, tau):
    """PL.score's OWN build, one get_results, BOTH spectra from it (control 3)"""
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
    cls = r.get_cmb_power_spectra(p, CMB_unit='muK',
                                 spectra=['lensed_scalar', 'unlensed_scalar'])
    return cls['lensed_scalar'], cls['unlensed_scalar']


def binned(cl):
    ls = np.arange(cl.shape[0], dtype=float)
    return SC.bin_three(ls, cl[:, 0], cl[:, 3], cl[:, 1])


def keep_and_weight(mb):
    keep = np.isfinite(mb) & np.isin(SC.BLOCK, [0, 1, 2]) \
        & (SC.BIN_LO >= LO) & (SC.BIN_HI <= HI)
    return keep, SC.fisher_for(keep)


def main():
    out = {}
    x6, tau6, tot6 = point(None)          # the 613 best fit
    x5, tau5, tot5 = point('instr555')    # the 555 mask's OWN best fit
    print('  r7909 item 20 -- where the reference\'s Sigma information sits')
    print('  613 point: H0 %.5f Om %.5f wb %.6f ns %.5f tau %.5f' % tuple(x6[1:] + [tau6]))
    print('  555 point: H0 %.5f Om %.5f wb %.6f ns %.5f tau %.5f' % tuple(x5[1:] + [tau5]))
    x0, tau, banked_total = x6, tau6, tot6

    print('\n  Ⓐ CONTROL 1 -- the TOTAL-chi2 block must reproduce r7903\'s banked sigmas')
    v6 = sweep(x6, tau6, False)
    v5 = sweep(x5, tau5, True)
    vals = {'uncut': v6, 'masked': v5}
    F_tot_555 = fisher_from(v5, 0)
    F_tot_613 = fisher_from(v6, 0)
    s555, _ = sigmas(F_tot_555)
    s613, _ = sigmas(F_tot_613)
    check('total chi2, 613 bins, sigma(Sigma)=0.0190',
          abs(round(s613, 4) - 0.0190) <= 1e-9, 'read %.6f' % s613)
    check('total chi2, 555 bins, sigma(Sigma)=0.0204',
          abs(round(s555, 4) - 0.0204) <= 1e-9, 'read %.6f' % s555)
    check('the point reproduces r7853\'s banked total',
          abs(vals['uncut'][tuple([0.0] * 5)][0] - banked_total) < 1e-6,
          '%.4f vs %.4f' % (vals['uncut'][tuple([0.0] * 5)][0], banked_total))
    out['control_total'] = dict(sigma_613=s613, sigma_555=s555, banked_total=banked_total)

    print('\n  Ⓑ 20(1) -- the SAME block on 60\'s definition: CMB ONLY, 555 bins')
    F_cmb = fisher_from(vals['masked'], 1)
    w = np.linalg.eigvalsh(F_cmb)
    sm, sc = sigmas(F_cmb)
    check('CMB-only 5x5 block is positive definite', bool(w.min() > 0),
          'min eigenvalue %.4e, cond %.4e' % (w.min(), w.max() / w.min()))
    # R uses sigma marginalised over the two held parameters only (omega_b, n_s fixed)
    keep3 = [0, 1, 2]
    s_cond_wbns = float(np.sqrt(np.linalg.inv(F_cmb[np.ix_(keep3, keep3)])[0, 0]))
    R = sm / s_cond_wbns
    print('      sigma_marg(Sigma)              = %.6f eV' % sm)
    print('      sigma_cond(all four fixed)     = %.6f eV' % sc)
    print('      sigma(omega_b, n_s fixed)      = %.6f eV' % s_cond_wbns)
    print('      R = sigma_marg / sigma_cond    = %.4f' % R)
    check('20(1) sigma_marg LOOSER than the total-chi2 0.0204', sm > 0.0204,
          '%.6f > 0.0204' % sm)
    check('20(1) registered band [0.022, 0.12]', 0.022 <= sm <= 0.12, '%.6f' % sm)
    check('20(1) registered R in [1.0, 3.0]', 1.0 <= R <= 3.0, '%.4f' % R)
    out['item1'] = dict(sigma_marg=sm, sigma_cond_all_fixed=sc,
                        sigma_cond_wb_ns_fixed=s_cond_wbns, R=R,
                        condition_number=float(w.max() / w.min()),
                        min_eigenvalue=float(w.min()),
                        definition='CMB only, 555 bins, amplitude profiled, tau held, '
                                   'Sigma right-derivative')

    print('\n  Ⓒ 20(2) -- the split: unlensed response vs the lensing of the peaks')
    h = STEP[0]
    L0, U0 = spectra(0.0, x5[1], x5[2], x5[3], x5[4], tau5)
    L1, U1 = spectra(h, x5[1], x5[2], x5[3], x5[4], tau5)
    mL0, mU0, mL1, mU1 = binned(L0), binned(U0), binned(L1), binned(U1)
    keep, Fb = keep_and_weight(mL0)
    nb = int(keep.sum())
    per = {b: int(((SC.BLOCK == b) & keep).sum()) for b in (0, 1, 2)}
    check('the mask keeps 555 bins, 185 per block',
          nb == 555 and per == {0: 185, 1: 185, 2: 185}, '%d bins, %s' % (nb, per))
    m, d = mL0[keep], SC.X_DATA[keep]
    A = float((m @ Fb @ d) / (m @ Fb @ m))
    chi2_here = float((d - A * m) @ Fb @ (d - A * m))
    check('my own CAMB build reproduces score\'s masked chi2_cmb',
          abs(chi2_here - v5[tuple([0.0] * 5)][1]) < 1e-6,
          '%.6f vs %.6f' % (chi2_here, v5[tuple([0.0] * 5)][1]))
    P = Fb - np.outer(Fb @ m, Fb @ m) / (m @ Fb @ m)      # amplitude direction projected out
    du = (mU1[keep] - mU0[keep]) / h                       # unlensed response
    dl = ((mL1[keep] - mU1[keep]) - (mL0[keep] - mU0[keep])) / h   # the lensing part's response
    F_uu = float(A * A * du @ P @ du)
    F_ll = float(A * A * dl @ P @ dl)
    F_ul = float(A * A * du @ P @ dl)
    F_tt = F_uu + 2.0 * F_ul + F_ll
    dt = (mL1[keep] - mL0[keep]) / h
    F_direct = float(A * A * dt @ P @ dt)
    check('the split is exact: F_uu + 2F_ul + F_ll == F_SigmaSigma',
          abs(F_tt - F_direct) / abs(F_direct) < 1e-10,
          'relative %.2e' % (abs(F_tt - F_direct) / abs(F_direct)))
    frac = F_ll / F_tt
    print('      F_uu  (unlensed response)      = %12.4f' % F_uu)
    print('      2F_ul (cross term)             = %12.4f' % (2.0 * F_ul))
    print('      F_ll  (lensing of the peaks)   = %12.4f' % F_ll)
    print('      F_SigmaSigma (Fisher form)     = %12.4f   sigma = %.6f eV'
          % (F_tt, 1.0 / np.sqrt(F_tt)))
    print('      F_SigmaSigma (finite diff.)    = %12.4f   sigma = %.6f eV'
          % (F_cmb[0, 0], sc))
    print('      F_ll / F_SigmaSigma            = %.4f' % frac)
    check('20(2) the LENSING part dominates: F_ll > F_uu', F_ll > F_uu,
          '%.4f > %.4f' % (F_ll, F_uu))
    check('20(2) registered F_ll/F >= 0.6', frac >= 0.6, '%.4f' % frac)
    check('20(2) registered |2F_ul| < F_ll', abs(2.0 * F_ul) < F_ll,
          '%.4f < %.4f' % (abs(2.0 * F_ul), F_ll))
    check('20(2) registered sigma_cond in [0.005, 0.05]', 0.005 <= sc <= 0.05, '%.6f' % sc)
    print('      -- step scan: is the dominance a secant artefact across mnu=0? --')
    scan = {}
    for hh in (0.005, 0.01, 0.02, 0.04):
        La, Ua = (L0, U0)
        Lb, Ub = spectra(hh, x5[1], x5[2], x5[3], x5[4], tau5)
        mb_a, mu_a = binned(La)[keep], binned(Ua)[keep]
        mb_b, mu_b = binned(Lb)[keep], binned(Ub)[keep]
        duh = (mu_b - mu_a) / hh
        dlh = ((mb_b - mu_b) - (mb_a - mu_a)) / hh
        uu = float(A * A * duh @ P @ duh)
        ll = float(A * A * dlh @ P @ dlh)
        ul = float(A * A * duh @ P @ dlh)
        tt_ = uu + 2.0 * ul + ll
        scan[hh] = dict(F_uu=uu, F_ll=ll, F_ul=ul, F_total=tt_, lensing_fraction=ll / tt_)
        print('         h=%.3f eV: F_uu %10.2f  F_ll %8.2f  2F_ul %10.2f  F_ll/F %.4f'
              % (hh, uu, ll, 2.0 * ul, ll / tt_))
    stable = all(v['F_uu'] > v['F_ll'] for v in scan.values())
    check('the 20(2) verdict is the same at every step tried', stable,
          'F_uu > F_ll at h = %s' % ', '.join('%.3f' % k for k in sorted(scan)))
    out['step_scan'] = {('%.3f' % k): v for k, v in scan.items()}
    out['item2'] = dict(F_uu=F_uu, F_ul=F_ul, F_ll=F_ll, F_total_split=F_tt,
                        F_direct=F_direct, F_finite_difference=float(F_cmb[0, 0]),
                        sigma_from_split=float(1.0 / np.sqrt(F_tt)),
                        sigma_cond_finite_difference=sc, lensing_fraction=frac,
                        amplitude=A, bins=nb, per_block=per)

    print('\n  Ⓓ 20(3) -- the control on an operator held at the reference cosmology')
    dH0, dOm = -0.3816, 2.80e-05        # 1 sigma along 60's degenerate (H0, Om) axis
    tt = SC.BLOCK == 0
    sel = keep & tt
    rows = {}
    for s in (0.06, 0.30):
        Lr, Ur = spectra(s, x5[1], x5[2], x5[3], x5[4], tau5)
        Lm, Um = spectra(s, x5[1] + dH0, x5[2] + dOm, x5[3], x5[4], tau5)
        ratio_ref = binned(Lr)[sel] / binned(Ur)[sel]
        ratio_mov = binned(Lm)[sel] / binned(Um)[sel]
        rows[s] = dict(ref=ratio_ref, mov=ratio_mov)
        print('      Sigma=%.2f: ratio mean %.6f, degenerate move shifts it by RMS %.3e'
              % (s, float(ratio_ref.mean()),
                 float(np.sqrt(np.mean((ratio_mov - ratio_ref) ** 2)))))
    d_sigma = rows[0.30]['ref'] - rows[0.06]['ref']
    d_deg = 0.5 * ((rows[0.06]['mov'] - rows[0.06]['ref'])
                   + (rows[0.30]['mov'] - rows[0.30]['ref']))
    rms_sigma = float(np.sqrt(np.mean(d_sigma ** 2)))
    rms_deg = float(np.sqrt(np.mean(d_deg ** 2)))
    r = rms_deg / rms_sigma
    print('      RMS(d ratio | Sigma 0.06->0.30) = %.4e over %d TT bins' % (rms_sigma, sel.sum()))
    print('      RMS(d ratio | degenerate move)  = %.4e' % rms_deg)
    print('      r = %.4f' % r)
    check('20(3) registered r > 0.03 (the move is not negligible)', r > 0.03, '%.4f' % r)
    check('20(3) registered r < 1 (Sigma is still the larger)', r < 1.0, '%.4f' % r)
    check('20(3) registered band r in [0.05, 0.8]', 0.05 <= r <= 0.8, '%.4f' % r)
    out['item3'] = dict(dH0=dH0, dOm=dOm, rms_sigma=rms_sigma, rms_degenerate=rms_deg, r=r,
                        tt_bins=int(sel.sum()),
                        ratio_mean={str(s): float(rows[s]['ref'].mean()) for s in rows})

    out['failed'] = FAILED
    with open(os.path.join(HERE, 'sigma_split.json'), 'w') as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print('\n  %d control(s)/claim(s) failed: %s' % (len(FAILED), FAILED or 'none'))
    return 1 if FAILED else 0


if __name__ == '__main__':
    sys.exit(main())
