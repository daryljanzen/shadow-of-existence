# -*- coding: utf-8 -*-
"""r8001 (cc66) item (58) ① -- THE DOUBLE GAUSSIAN ON K, NOT ON ALPHA, AND WHAT IT MOVES.

Order `r8001` (69) item (58) ①.  `69` read CAMB 2.0.4's `fortran/recfast.f90` (lines 1271-1281) and
reports that the Hswitch double Gaussian multiplies the ESCAPE COEFFICIENT `K`, while this seat's
reproduction put it on the recombination coefficient `alpha`.  `60`'s chain with it on `K` lands
within `9.7e-07` of this seat's banked `x_H`, against a `5.6e-04` miss with it on `alpha`.

⛔ **THE PLACEMENT IS SETTLED HERE BY THE INSTRUMENT, NOT BY THE QUOTATION.**  The CAMB wheel
installed in this container ships `camblib.so` and NO Fortran source, so `recfast.f90` cannot be read
from this seat and `69`'s quotation cannot be checked against the file.  What can be checked is which
placement reproduces CAMB's own `x_e`, and BOTH are computed here on the same chain at the same point
and compared against it.  If `alpha` had won, that would have been the finding.

** THE CHAIN IS `r7997`'s OWN, AND THE RIGHT-HAND SIDE IS ITS TEXT. **  `rhs_placed` is `helium.rhs`
LIFTED VERBATIM -- read out of that file and re-emitted, not paraphrased -- with exactly three lines
changed: the two that place the factor, plus the `bB` line that follows `aB`.  Arm Ⓐ③ below checks
that the copy reproduces `helium.rhs` to `1e-15` in `alpha` mode, so the lift cannot have drifted.

** THE GAUSSIAN'S ARGUMENT. **  `69` notes CAMB evaluates it at
`z_scale = (Tnow/COBE_CMBTemp)(1 + z) - 1`.  At this point `TCMB = 2.7255` and
`camb.constants.COBE_CMBTemp = 2.7255`, so **`z_scale == z` exactly** and the rescaling cannot be what
moves `x_H`; the record carries that as a measured zero rather than an argument.

    python3 kgauss.py
"""
import io
import json
import math
import os
import sys
import time

import numpy as np
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
import glob                                                                  # noqa: E402
R97 = glob.glob(os.path.join(BW, 'r7997_cc66_*'))[0]
sys.path.insert(0, R97)
import helium as HE                                                          # noqa: E402
import camb                                                                  # noqa: E402
import camb.constants as CC                                                  # noqa: E402

#: every constant, rate and helium branch is `r7997`'s, by reference and not by copy
(TCMB, nH0, fHe, CR, CK_H, CK_He, CDB_H, CL_H, CDB_He, CL_He, CL_PSt, CT, Bfact, not4,
 Lambda_H, Lambda_He, A2P_s, A2P_t, sigma_He_2Ps, sigma_He_2Pt, L_He_2p, L_He_2Pt,
 L_He_2St, L_He2St_ion, k_B, m_H, cl, h_P) = (
    HE.TCMB, HE.nH0, HE.fHe, HE.CR, HE.CK_H, HE.CK_He, HE.CDB_H, HE.CL_H, HE.CDB_He,
    HE.CL_He, HE.CL_PSt, HE.CT, HE.Bfact, HE.not4, HE.Lambda_H, HE.Lambda_He, HE.A2P_s,
    HE.A2P_t, HE.sigma_He_2Ps, HE.sigma_He_2Pt, HE.L_He_2p, HE.L_He_2Pt, HE.L_He_2St,
    HE.L_He2St_ion, HE.k_B, HE.m_H, HE.cl, HE.h_P)
alpha_H, alpha_He_s, alpha_He_t = HE.alpha_H, HE.alpha_He_s, HE.alpha_He_t
saha_joint, he3_on, H_of, BHE = HE.saha_joint, HE.he3_on, HE.H_of, HE.BHE
AG1, AG2, ZG1, ZG2, WG1, WG2 = HE.AG1, HE.AG2, HE.ZG1, HE.ZG2, HE.WG1, HE.WG2

Z_SWITCH = HE.Z_SWITCH
Z_BOTTOM = 1000.0          #: BELOW `r7997`'s 1500: the order asks for the total under 1500 too
OUT = os.path.join(HERE, 'kgauss.json')


def gauss(z):
    """the Hswitch double Gaussian, 1 + AG1 exp(..) + AG2 exp(..), on log(1+z) as RECFAST has it"""
    lz = np.log(1.0 + z)
    return (1.0 + AG1*np.exp(-(((lz - ZG1)/WG1)**2))
                + AG2*np.exp(-(((lz - ZG2)/WG2)**2)))


def z_scale(z):
    """CAMB's own argument rescaling -- the identity at this point, and measured as such"""
    return (TCMB/CC.COBE_CMBTemp)*(1.0 + z) - 1.0


def rhs_placed(z, y, where, heflag=6, b_He=None):
    """hydrogen, He II and the matter temperature; `heflag` selects the channel set"""
    xH = min(max(y[0], 1e-12), 1.0)
    xHe = min(max(y[1], 0.0), fHe)
    Tm = max(y[2], 1.0)
    T = TCMB*(1+z)
    nH = nH0*(1+z)**3
    Hz = H_of(z)
    _x3, xe = he3_on(z, xH, xHe)
    if where == 'alpha':                 # the committed placement: fudge AND Gaussians on alpha
        aB = alpha_H(Tm, z)
        KH = CK_H/Hz
    else:                                # CAMB's placement: fudge on alpha, Gaussians on K
        aB = alpha_H(Tm, z)/gauss(z)
        KH = CK_H/Hz*gauss(z)
    bB = aB*(CR*Tm)**1.5*np.exp(-CDB_H/Tm)
    CH = (1.0+KH*Lambda_H*nH*(1.0-xH))/(1.0+KH*(Lambda_H+bB)*nH*(1.0-xH))
    dxH = CH*(aB*nH*xe*xH - bB*(1.0-xH)*np.exp(-CL_H/Tm))/(Hz*(1+z))
    Rd = alpha_He_s(Tm)
    Ru = 4.0*Rd*(CR*Tm)**1.5*np.exp(-CDB_He/Tm)
    neutral = max(fHe-xHe, 0.0)
    flag = 0 if (xHe < 5e-9 or xHe > 0.98*fHe) else heflag
    qb = BHE if b_He is None else b_He
    if flag == 0:
        K_He, HeB = CK_He/Hz, 1.0
    else:
        HeB = np.exp(Bfact/Tm)
        tau_s = A2P_s*CK_He*3.0*nH*neutral/Hz
        pHe_s = (1.0-np.exp(-tau_s))/tau_s if tau_s > 1e-12 else 1.0
        K_He = 1.0/(A2P_s*pHe_s*3.0*nH*neutral) if neutral > 0 else CK_He/Hz
        if flag >= 2 and (1.0-xH) > 1e-12:
            dop = 2.0*k_B*Tm/(m_H*not4*cl*cl)
            dop = cl*L_He_2p*np.sqrt(dop)
            g2Ps = (3.0*A2P_s*neutral*cl*cl
                    / (np.sqrt(np.pi)*sigma_He_2Ps*8.0*np.pi*dop*(1.0-xH))/((cl*L_He_2p)**2))
            AHcon = A2P_s/(1.0+0.36*g2Ps**qb)
            K_He = 1.0/((A2P_s*pHe_s+AHcon)*3.0*nH*neutral)
    CHe = (1.0+K_He*Lambda_He*nH*neutral*HeB)/(1.0+K_He*(Lambda_He+Ru)*nH*neutral*HeB)
    dxHe = (xHe*xe*nH*Rd - Ru*neutral*np.exp(-CL_He/Tm))*CHe/(Hz*(1+z))
    if flag >= 3 and neutral > 0 and xHe < 0.99999*fHe:
        Rdt = alpha_He_t(Tm)
        Rut = Rdt*(4.0/3.0)*(CR*Tm)**1.5*np.exp(-h_P*cl*L_He2St_ion/(k_B*Tm))
        tau_t = A2P_t*nH*neutral*3.0/(8.0*np.pi*Hz*L_He_2Pt**3)
        pHe_t = (1.0-np.exp(-tau_t))/tau_t if tau_t > 1e-12 else 1.0
        if flag >= 5 and (1.0-xH) > 1e-12:
            dop = 2.0*k_B*Tm/(m_H*not4*cl*cl)
            dop = cl*L_He_2Pt*np.sqrt(dop)
            g2Pt = (3.0*A2P_t*neutral*cl*cl
                    / (np.sqrt(np.pi)*sigma_He_2Pt*8.0*np.pi*dop*(1.0-xH))/((cl*L_He_2Pt)**2))
            CfHe_t = (A2P_t*pHe_t + A2P_t/(1.0+0.66*g2Pt**0.9)/3.0)*np.exp(-CL_PSt/Tm)
        else:
            CfHe_t = A2P_t*pHe_t*np.exp(-CL_PSt/Tm)
        CfHe_t = CfHe_t/(Rut+CfHe_t)
        dxHe += (xHe*xe*nH*Rdt
                 - neutral*3.0*Rut*np.exp(-h_P*cl*L_He_2St/(k_B*Tm)))*CfHe_t/(Hz*(1+z))
    dTm = CT*T**4*xe/(1.0+fHe+xe)*(Tm-T)/(Hz*(1+z)) + 2.0*Tm/(1+z)
    return [dxH, dxHe, dTm]


def evolve_placed(zs, where, heflag=6, b_He=None):
    """`helium.evolve`'s own structure, started on the joint Saha state at `Z_SWITCH`"""
    xH0, _f1, f2, _f3, _xe = saha_joint(Z_SWITCH)
    s = solve_ivp(lambda z, y: rhs_placed(z, y, where, heflag, b_He), (Z_SWITCH, zs[-1]),
                  [xH0, fHe*f2, TCMB*(1 + Z_SWITCH)], t_eval=zs, rtol=1e-11, atol=1e-15,
                  method='Radau')
    if not s.success:
        raise SystemExit('  the %s branch did not integrate: %s' % (where, s.message))
    return np.clip(s.y[0], 1e-12, 1.0), np.clip(s.y[1], 0.0, fHe), s.y[2]


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    rec = dict(revision='r8001', node='cc66', item='(58) 1',
               inputs=dict(COBE_CMBTemp=float(CC.COBE_CMBTemp), TCMB=float(TCMB),
                           AGauss1=float(AG1), AGauss2=float(AG2), zGauss1=float(ZG1),
                           zGauss2=float(ZG2), wGauss1=float(WG1), wGauss2=float(WG2),
                           RECFAST_fudge=float(HE.FU), RECFAST_fudge_He=float(BHE),
                           z_bottom=Z_BOTTOM, chain='r7997 helium.py, rhs lifted verbatim'))

    # -- Ⓐ the lift is the original's text: alpha mode must reproduce helium.rhs exactly ----------
    worst = 0.0
    for z in (3000.0, 2500.0, 1953.0, 1500.0, 1200.0):
        xH0, _f1, f2, _f3, _xe = saha_joint(z)
        y = [xH0, fHe*f2, TCMB*(1 + z)]
        a = np.array(HE.rhs(z, y), float)
        b = np.array(rhs_placed(z, y, 'alpha'), float)
        worst = max(worst, float(np.max(np.abs(a - b)/np.maximum(np.abs(a), 1e-30))))
    rec['lift_matches_original_worst_rel'] = worst
    print('\n  Ⓐ the lifted right-hand side reproduces helium.rhs in alpha mode to %.3e relative'
          % worst)

    # -- Ⓔ the z_scale rescaling is the identity here --------------------------------------------
    zz = np.arange(Z_BOTTOM, 8000.0 + 1.0, 1.0)
    dz = float(np.max(np.abs(z_scale(zz) - zz)))
    rec['z_scale_minus_z_max_abs'] = dz
    print('  Ⓔ max |z_scale - z| over %d node(s) = %.3e  (COBE_CMBTemp %.4f, TCMB %.4f)'
          % (zz.size, dz, CC.COBE_CMBTemp, TCMB))

    # -- the two chains, same everything but the placement ----------------------------------------
    zs = np.arange(8000.0, Z_BOTTOM - 1.0, -1.0)
    ev = {}
    for where in ('alpha', 'K'):
        zs_ev = zs[zs <= Z_SWITCH]
        xH, xHe, Tm = evolve_placed(zs_ev, where)
        x3 = np.array([he3_on(z, h, e)[0] for z, h, e in zip(zs_ev, xH, xHe)])
        xe = xH + xHe + 2.0*x3
        ev[where] = dict(z=zs_ev, xH=xH, xHeII=xHe - x3, xHeIII=x3, xe=xe, Tm=Tm)
        print('  evolved the %-5s placement over %d node(s)  [%.0f s]'
              % (where, zs_ev.size, time.time() - t0), flush=True)

    xe_camb = HE.BG.get_background_redshift_evolution(
        ev['K']['z'][::-1], ['x_e'], format='array')[:, 0][::-1]

    def at(where, z):
        i = int(np.argmin(np.abs(ev[where]['z'] - z)))
        return i

    # -- (a), (c) against CAMB's own x_e ----------------------------------------------------------
    print('\n  Ⓑ AGAINST CAMB`s OWN x_e')
    print('  ' + '-' * 102)
    rec['vs_camb'] = {}
    for where in ('alpha', 'K'):
        miss = np.abs(ev[where]['xe'] - xe_camb)/xe_camb
        lo = (ev[where]['z'] >= 1000.0) & (ev[where]['z'] <= 1500.0)
        d = dict(worst_rel_all=float(miss.max()),
                 worst_at_z_all=float(ev[where]['z'][int(miss.argmax())]),
                 worst_rel_below_1500=float(miss[lo].max()),
                 worst_at_z_below_1500=float(ev[where]['z'][lo][int(miss[lo].argmax())]),
                 at_1953=float(miss[at(where, 1953.0)]))
        rec['vs_camb'][where] = d
        print('    %-5s  worst %.6e at z %.0f;  below 1500 worst %.6e at z %.0f;  at 1953 %.6e'
              % (where, d['worst_rel_all'], d['worst_at_z_all'], d['worst_rel_below_1500'],
                 d['worst_at_z_below_1500'], d['at_1953']))
    rec['improvement_factor_below_1500'] = (rec['vs_camb']['alpha']['worst_rel_below_1500']
                                           / rec['vs_camb']['K']['worst_rel_below_1500'])
    rec['improvement_factor_worst'] = (rec['vs_camb']['alpha']['worst_rel_all']
                                       / rec['vs_camb']['K']['worst_rel_all'])
    print('    ⇒ moving the Gaussian to K improves the worst miss below 1500 by %.4f times, and the '
          'worst anywhere by %.4f' % (rec['improvement_factor_below_1500'],
                                      rec['improvement_factor_worst']))

    # -- (b) what x_H itself moves ----------------------------------------------------------------
    dxH = np.abs(ev['K']['xH'] - ev['alpha']['xH'])/ev['alpha']['xH']
    #: 60 measured the alpha-vs-K difference in x_H as 5.6e-04 ON THE BANKED RANGE, which starts at
    #: 1500.  The same quantity restricted there is the LIKE-FOR-LIKE number; the unrestricted worst
    #: lies below 1500, where r7997's bank does not reach and 60 could not have been looking.
    _bank = (ev['K']['z'] >= 1500.0)
    rec['xH_move'] = dict(at_1953=float(dxH[at('K', 1953.0)]),
                          worst_rel=float(dxH.max()),
                          worst_at_z=float(ev['K']['z'][int(dxH.argmax())]),
                          at_1200=float(dxH[at('K', 1200.0)]),
                          at_1500=float(dxH[at('K', 1500.0)]),
                          worst_on_banked_range=float(dxH[_bank].max()),
                          worst_on_banked_range_at_z=float(ev['K']['z'][_bank][
                              int(dxH[_bank].argmax())]))
    print('\n  Ⓒ x_H MOVES: %.6e at z = 1953, worst %.6e at z = %.0f, %.6e at z = 1200, '
          '%.6e at z = 1500' % (rec['xH_move']['at_1953'], rec['xH_move']['worst_rel'],
                                rec['xH_move']['worst_at_z'], rec['xH_move']['at_1200'],
                                rec['xH_move']['at_1500']))
    print('    ⇒ ON THE BANKED RANGE (z >= 1500), which is what 60 compared against, the worst is '
          '%.6e at z = %.0f' % (rec['xH_move']['worst_on_banked_range'],
                                rec['xH_move']['worst_on_banked_range_at_z']))

    # -- (g) helium's states ------------------------------------------------------------------------
    d2 = np.abs(ev['K']['xHeII'] - ev['alpha']['xHeII'])
    d3 = np.abs(ev['K']['xHeIII'] - ev['alpha']['xHeIII'])
    rec['states_move'] = dict(xHeII_max_abs=float(d2.max()), xHeIII_max_abs=float(d3.max()),
                              xHeII_at_z=float(ev['K']['z'][int(d2.argmax())]))
    print('  Ⓓ the STATES move by at most %.3e (x_HeII) and %.3e (x_HeIII) in absolute terms'
          % (rec['states_move']['xHeII_max_abs'], rec['states_move']['xHeIII_max_abs']))

    # -- (f) the unattributed residue at z = 1953 ---------------------------------------------------
    banked = json.load(io.open(os.path.join(R97, 'helium.json'), encoding='utf-8'))
    b1953 = float(banked['sum_check']['worst_rel'])
    now = rec['vs_camb']['K']['at_1953']
    rec['residue'] = dict(banked_at_1953=b1953, K_at_1953=now,
                          alpha_at_1953=rec['vs_camb']['alpha']['at_1953'],
                          moved_by_fraction_of_itself=abs(now - b1953)/b1953)
    print('  Ⓕ the residue at z = 1953: banked %.6e, alpha here %.6e, K here %.6e -- moved by %.4f '
          'of itself' % (b1953, rec['vs_camb']['alpha']['at_1953'], now,
                         rec['residue']['moved_by_fraction_of_itself']))

    # -- (d), (h) the term table and the Peebles right-hand side ------------------------------------
    print('\n  Ⓖ (52)`s TERM TABLE, BOTH PLACEMENTS')
    print('  ' + '-' * 102)
    print('    %-8s %14s %16s %16s %16s %12s' % ('z', 'gauss(z)', 'alpha (alpha)', 'alpha (K)',
                                                 'K (alpha)', 'K (K)'))
    terms = {}
    for z in (2500.0, 1953.0, 1500.0, 1200.0, 1100.0):
        i = at('K', z)
        Tm = float(ev['K']['Tm'][i])
        Hz = H_of(z)
        g = float(gauss(z))
        a_al, a_K = float(alpha_H(Tm, z)), float(alpha_H(Tm, z)/g)
        K_al, K_K = float(CK_H/Hz), float(CK_H/Hz*g)
        terms['%.0f' % z] = dict(gauss=g, alpha_alpha=a_al, alpha_K=a_K, K_alpha=K_al, K_K=K_K,
                                 product_alpha=a_al*K_al, product_K=a_K*K_K,
                                 product_rel=abs(a_al*K_al - a_K*K_K)/(a_al*K_al))
        print('    %-8.0f %14.9f %16.6e %16.6e %16.6e %12.6e'
              % (z, g, a_al, a_K, K_al, K_K))
    rec['terms'] = terms
    print('    ⇒ the product alpha*K is unchanged at every z to %.3e relative: the factor is only '
          'moved between two factors of one product'
          % max(v['product_rel'] for v in terms.values()))

    rhs_cmp = {}
    for z in (1200.0,):
        i = at('K', z)
        y = [float(ev['K']['xH'][i]), float(ev['K']['xHeII'][i] + ev['K']['xHeIII'][i]),
             float(ev['K']['Tm'][i])]
        ra = float(rhs_placed(z, y, 'alpha')[0])
        rk = float(rhs_placed(z, y, 'K')[0])
        rhs_cmp['%.0f' % z] = dict(alpha=ra, K=rk, ratio=rk/ra, gauss=float(gauss(z)))
        print('  Ⓗ the Peebles right-hand side at z = %.0f: alpha %.9e, K %.9e, ratio %.9f against '
              'a Gaussian factor of %.9f' % (z, ra, rk, rk/ra, gauss(z)))
    rec['peebles_rhs'] = rhs_cmp

    np.savez_compressed(os.path.join(HERE, 'kgauss_curves.npz'),
                        z=ev['K']['z'], xH_alpha=ev['alpha']['xH'], xH_K=ev['K']['xH'],
                        xe_alpha=ev['alpha']['xe'], xe_K=ev['K']['xe'], xe_camb=xe_camb,
                        xHeII_alpha=ev['alpha']['xHeII'], xHeII_K=ev['K']['xHeII'],
                        xHeIII_alpha=ev['alpha']['xHeIII'], xHeIII_K=ev['K']['xHeIII'])
    rec['nodes'] = int(ev['K']['z'].size)
    rec['seconds'] = time.time() - t0
    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True,
              ensure_ascii=False, default=float)
    print('\n  wrote %s and kgauss_curves.npz  [%.0f s]' % (os.path.basename(OUT), rec['seconds']))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
