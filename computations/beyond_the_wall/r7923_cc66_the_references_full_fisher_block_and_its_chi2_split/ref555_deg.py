# -*- coding: utf-8 -*-
"""r7923+cc66 — THE SHARED SCORER FOR ㉕: THE REFERENCE'S OWN LIKELIHOOD, 555 BINS, DEGENERATE.

One module so that ㉕① and ㉕② cannot drift apart: the Fisher block and the χ² split must be the
same likelihood at the same point or neither answers the order.

⛭ **IT DIFFERS FROM `r7853`'s `profile_likeforlike.score` IN EXACTLY TWO PLACES**, and the rest is
copied rather than re-derived:
  ⑴ `neutrino_hierarchy='normal'` is DROPPED, which is `r7923`'s ruling ⑴ -- three massive species
     in one degenerate eigenstate at every sum. The ㉔ defect was that `normal` gives Σ = 0.06 a
     ONE-eigenstate build while every larger sum gets two, so the 0.06 end was not comparable with
     the others. `config_at` asserts the configuration rather than trusting the argument list.
  ⑵ the CMB term is scored on the **instrument's 555-bin mask** (`ℓ ≥ 100` and `ℓ ≤ 1996`,
     185 per block), because the order names "CMB 555". The mask logic is `r7903`'s `mask_rescore`,
     re-measured here from `SC.BIN_LO`/`BIN_HI` rather than assumed.

⚠ **THE AMPLITUDE SCALES THE LENSING BANDPOWERS TOO**, not only the CMB spectra: `r7853`'s own line
is `bp = amp * LL.bandpowers_from(...)`. So when ㉕① frees `A` as its seventh parameter, `A` enters
BOTH `chi2_cmb` and `chi2_lens`, and `amplitude=` here is threaded to both. Treating `A` as a
CMB-only nuisance would give a seventh row that is not this likelihood's.

⌗ *`mode` is `rd_camb` throughout -- the calibrated ruler, the one the limit question rests on and
the one `r7903`'s block used.*
"""
import glob
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7853 = glob.glob(os.path.join(BW, 'r7853_cc66_*'))[0]
sys.path.insert(0, R7853)

import camb                                                                  # noqa: E402
import profile_likeforlike as PL                                             # noqa: E402
import score_ttteee as SC                                                    # noqa: E402

LL = PL.LL
DI = PL.DI
LMAX = PL.LMAX                      #: 2600
ACC = PL.ACC                        #: 1
MODE = 'rd_camb'
LO, HI = 100, 1996                  #: the instrument's own mask, r7903 ⑲①
BOX = PL.BOX
NB_EXPECT, PER_BLOCK_EXPECT = 555, 185


def config_at(sum_ev, h0=68.6, om=0.299, wb=0.0225, ns=0.968, tau=0.056):
    """ruling ⑴'s subject: what CAMB ACTUALLY builds at this sum, read off the params object"""
    om_m = om * (h0 / 100.0) ** 2
    p = _params(sum_ev, h0, om_m, wb, ns, tau, 0.0)
    p = _params(sum_ev, h0, om_m, wb, ns, tau, p.omnuh2)
    return {'sum': float(sum_ev), 'num_nu_massive': int(p.num_nu_massive),
            'nu_mass_eigenstates': int(p.nu_mass_eigenstates),
            'num_nu_massless': float(p.num_nu_massless), 'omnuh2': float(p.omnuh2)}


def _params(sum_ev, h0, om_m, wb, ns, tau, onu):
    p = camb.CAMBparams()
    #: ⑴ DEGENERATE: no `neutrino_hierarchy` argument. Everything else is r7853's line.
    p.set_cosmology(H0=h0, ombh2=wb, omch2=max(om_m - wb - onu, 1e-4), mnu=sum_ev,
                    num_massive_neutrinos=3, tau=tau)
    p.InitPower.set_params(As=2.1e-9, ns=ns)
    p.set_for_lmax(LMAX, lens_potential_accuracy=ACC)
    return p


def chi2_555(ls, Dtt, Dte, Dee, amplitude=None):
    """the CMB term on the instrument's mask; returns the A-quadratic's pieces too"""
    mb = SC.bin_three(ls, Dtt, Dte, Dee)
    keep = (np.isfinite(mb) & np.isin(SC.BLOCK, [0, 1, 2])
            & (SC.BIN_LO >= LO) & (SC.BIN_HI <= HI))
    F = SC.fisher_for(keep)
    m, d = mb[keep], SC.X_DATA[keep]
    Fm = F @ m
    mFm, mFd = float(m @ Fm), float(m @ (F @ d))
    A = (mFd / mFm) if amplitude is None else float(amplitude)
    r = d - A * m
    return (float(r @ F @ r), int(keep.sum()), float(A),
            {b: int(((SC.BLOCK == b) & keep).sum()) for b in (0, 1, 2)}, mFm, mFd)


def spectra(sum_ev, h0, om, wb, ns, tau):
    """the CAMB solve, degenerate; returns what both terms need and the configuration built"""
    om_m = om * (h0 / 100.0) ** 2
    p = _params(sum_ev, h0, om_m, wb, ns, tau, 0.0)
    p = _params(sum_ev, h0, om_m, wb, ns, tau, p.omnuh2)
    r = camb.get_results(p)
    cl = r.get_cmb_power_spectra(p, CMB_unit='muK', spectra=['lensed_scalar'])['lensed_scalar']
    raw = r.get_lens_potential_cls(lmax=LMAX, raw_cl=True)[:, 0]
    return (cl, raw, float(r.get_derived_params()['rdrag']), float(p.omnuh2),
            int(p.num_nu_massive), int(p.nu_mass_eigenstates), float(p.num_nu_massless),
            float(max(om_m - wb - p.omnuh2, 1e-4)), float(om_m))


def score555(sum_ev, h0, om, wb, ns, tau, amplitude=None):
    """total χ² = CMB(555) + lensing + τ + BAO, degenerate. `amplitude=None` profiles A."""
    try:
        cl, raw, rd_camb, onu, nmass, neig, nmless, omch2, om_m = spectra(
            sum_ev, h0, om, wb, ns, tau)
    except Exception as exc:                                  # a refused build is not a minimum
        return 1e9, {'failed': repr(exc)}
    c2c, nb, A, per_block, mFm, mFd = chi2_555(np.arange(cl.shape[0], dtype=float),
                                               cl[:, 0], cl[:, 3], cl[:, 1], amplitude)
    #: ⚠ the SAME A scales the lensing bandpowers, as in r7853
    c2l = float(LL.chi2(A * LL.bandpowers_from(np.arange(raw.shape[0], dtype=float), raw)))
    c2t = float(LL.chi2_tau(tau))
    c2b = float(DI.chi2_bao(h0, om, rd_camb, DI.E_stack))
    tot = float(c2c) + c2l + c2t + c2b
    return tot, dict(chi2_cmb=float(c2c), chi2_lens=c2l, chi2_tau=c2t, chi2_bao=c2b,
                     total=float(tot), amplitude=float(A), amplitude_fixed=amplitude is not None,
                     rd_used=rd_camb, nb=int(nb), per_block=per_block, mFm=mFm, mFd=mFd,
                     H0=float(h0), Om=float(om), ombh2=float(wb), ns=float(ns), tau=float(tau),
                     sum=float(sum_ev), omnuh2=onu, omch2=omch2, om_m_total=om_m,
                     num_nu_massive=nmass, nu_mass_eigenstates=neig, num_nu_massless=nmless)
