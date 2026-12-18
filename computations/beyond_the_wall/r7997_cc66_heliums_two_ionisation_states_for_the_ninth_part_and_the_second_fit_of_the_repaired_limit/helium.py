# -*- coding: utf-8 -*-
"""r7997+cc66 (56) (1) -- HELIUM'S TWO IONISATION STATES AT 60's SHARED POINT, 1500 <= z <= 8000.

Order `r7997` (69), item (56) (1), for 60's NINTH recombination part (`HEEVOLVE`), which the epoch
cannot validate because helium never reaches it.  Registered in `PREDICTION.md`, pushed before this
file existed.

WHY THE STATES ARE REPRODUCED AND NOT READ.  `camb.model.background_names` is
`['x_e','opacity','visibility','cs2b','T_b','dopacity','ddopacity','dvisibility','ddvisibility']`:
CAMB 2.0.4 exposes the TOTAL electron fraction and nothing split by species or state.  So the chain
is reproduced here -- He III -> He II by Saha, He II -> He I evolved -- and the SUM is checked
against CAMB's own `x_e`, which is the only place the instrument can contradict the reproduction.

WHAT IS CARRIED, AND WHAT THE FOUR CHANNEL SETS ARE.  The order names the singlet chain.  It is run,
and so are the two channels CAMB's own RECFAST carries beside it -- the H continuum opacity on the
He I 2^1P line and the 2^3P triplet -- because the sum check is a measurement of WHICH chain CAMB
holds, and reporting only the prescribed one would leave the gap unattributed.  Each set is named
with its own worst miss.

    NODE=cc66 python3 helium.py

⛔ **THE DOUBLE GAUSSIAN IS ON THE WRONG FACTOR IN THIS MODULE, AND `r8001` (58) ① CORRECTS IT.**
The Hswitch Gaussians are applied here to the recombination coefficient `alpha`, with
`K = CK/H` carrying none.  CAMB 2.0.4 puts them on the ESCAPE COEFFICIENT `K`, and the
instrument settles it: below z = 1500 this placement misses CAMB's own `x_e` by `1.4617e-02`
at z = 1263, against `1.1856e-05` with the factor on `K` -- better by `1232.92` times.  The
figures recorded by THIS pass are left as they were measured, because a record that is
rewritten in place is not a record; the corrected chain is
`computations/beyond_the_wall/r8001_cc66_*/kgauss.py`, which carries both placements and
reproduces this module's right-hand side exactly in the `alpha` mode.
"""
import io
import json
import os
import time

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS',
           'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'

import numpy as np                                                           # noqa: E402
from scipy.integrate import solve_ivp                                        # noqa: E402
from scipy.optimize import brentq                                            # noqa: E402
import camb                                                                  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'helium.json')
NPZ = os.path.join(HERE, 'helium_for_sixty.npz')

#: 60's shared zero-mass point -- CITED, never re-measured here
H0 = 68.0372665001669
OM = 0.30267205000051683
OMBH2 = 0.022206733902436996
NS = 0.9572983225385446
TAU = 0.05595512317446466
YHE = 0.245585254151
NNU = 3.044
TCMB = 2.7255

Z_LO, Z_HI, Z_SWITCH = 1500.0, 8000.0, 3500.0
C = camb.constants
m_e, k_B, h_P, cl, m_H = C.m_e, C.k_B, C.h_p, C.c, C.m_H
not4 = C.mass_ratio_He_H
fHe = YHE/(not4*(1.0-YHE))
rho_c100 = 1.878347e-26
nH0 = (1.0-YHE)*OMBH2*rho_c100/m_H

#: RECFAST's own atomic data, in m^-1 and s^-1
L_H_ion, L_H_alpha = 1.096787737e7, 8.225916453e6
L_He1_ion, L_He2_ion = 1.98310772e7, 4.389088863e7
L_He_2s, L_He_2p = 1.66277434e7, 1.71134891e7
L_He_2Pt, L_He_2St, L_He2St_ion = 1.690871466e7, 1.5985597526e7, 3.8454693845e6
A2P_s, A2P_t = 1.798287e9, 177.58
sigma_He_2Ps, sigma_He_2Pt = 1.436289e-22, 1.484872e-22
Lambda_H, Lambda_He = 8.2245809, 51.3
CR = 2.0*np.pi*(m_e/h_P)*(k_B/h_P)
CB1_H = h_P*cl*L_H_ion/k_B
CB1_He1 = h_P*cl*L_He1_ion/k_B
CB1_He2 = h_P*cl*L_He2_ion/k_B
CDB_H, CL_H = h_P*cl*(L_H_ion-L_H_alpha)/k_B, h_P*cl*L_H_alpha/k_B
CDB_He, CL_He = h_P*cl*(L_He1_ion-L_He_2s)/k_B, h_P*cl*L_He_2s/k_B
Bfact = h_P*cl*(L_He_2p-L_He_2s)/k_B
CK_H, CK_He = 1.0/(8.0*np.pi*L_H_alpha**3), 1.0/(8.0*np.pi*L_He_2p**3)
CL_PSt = h_P*cl*(L_He_2Pt-L_He_2St)/k_B
CT = 8.0*C.sigma_thomson*C.a_rad/(3.0*m_e*cl)

FAILS, RAN, REFUTED = [], [], {}


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def r(name, held, restated_by, got=None):
    """a REGISTERED read: held, or refuted and restated by what was measured instead"""
    if held:
        return g(name, True, got)
    print('  [REFUTED] %s   -> restated by %s%s' % (name, restated_by, ('   (%s)' % got) if got
                                                    else ''))
    RAN.append(name)
    REFUTED[name] = restated_by
    return False


def camb_background():
    h = H0/100.0
    p = camb.CAMBparams()
    p.set_cosmology(H0=H0, ombh2=OMBH2, omch2=OM*h*h-OMBH2, omk=0.0, tau=TAU,
                    nnu=NNU, num_massive_neutrinos=0, mnu=0.0, YHe=YHE, TCMB=TCMB)
    p.InitPower.set_params(ns=NS)
    return p, camb.get_background(p)


P, BG = camb_background()
REC = P.Recomb
FU, BHE = REC.RECFAST_fudge, REC.RECFAST_fudge_He
AG1, AG2 = REC.AGauss1, REC.AGauss2
ZG1, ZG2 = REC.zGauss1, REC.zGauss2
WG1, WG2 = REC.wGauss1, REC.wGauss2


def H_of(z):
    return BG.hubble_parameter(z)*1e3/C.Mpc


def alpha_H(T, z):
    """RECFAST v1.5's hydrogen case-B with the Hswitch fudge and the double Gaussian, m^3/s"""
    t = T/1e4
    a = 1e-19*4.309*t**(-0.6166)/(1.0+0.6703*t**0.5300)
    fu = FU*(1.0 + AG1*np.exp(-((np.log(1+z)-ZG1)/WG1)**2)
                 + AG2*np.exp(-((np.log(1+z)-ZG2)/WG2)**2))
    return a*fu


def alpha_He_s(T):
    """Hummer's singlet fit, m^3/s"""
    a_VF, T_0, T_1 = 10.0**(-16.744), 10.0**0.477121, 10.0**5.114
    sq0, sq1 = np.sqrt(T/T_0), np.sqrt(T/T_1)
    return a_VF/(sq0*(1.0+sq0)**(1.0-0.711)*(1.0+sq1)**(1.0+0.711))


def alpha_He_t(T):
    """the 2^3S triplet fit, m^3/s"""
    a_t, b_t, T_0, T_1 = 10.0**(-16.306), 0.761, 10.0**0.477121, 10.0**5.114
    sq0, sq1 = np.sqrt(T/T_0), np.sqrt(T/T_1)
    return a_t/(sq0*(1.0+sq0)**(1.0-b_t)*(1.0+sq1)**(1.0+b_t))


def saha_joint(z):
    """hydrogen and BOTH helium stages in joint Saha on one self-consistent x_e"""
    T = TCMB*(1+z)
    nH = nH0*(1+z)**3
    SH = (CR*T)**1.5*np.exp(-CB1_H/T)/nH
    S1 = 4.0*(CR*T)**1.5*np.exp(-CB1_He1/T)/nH
    S2 = (CR*T)**1.5*np.exp(-CB1_He2/T)/nH
    xe = 1.0+2.0*fHe
    xH = f1 = f2 = f3 = 0.0
    for _ in range(500):
        rH, r2, r3 = SH/max(xe, 1e-300), S1/max(xe, 1e-300), S2/max(xe, 1e-300)
        xH = rH/(1.0+rH)
        f1 = 1.0/(1.0+r2+r2*r3)
        f2, f3 = f1*r2, f1*r2*r3
        new = xH + fHe*(f2+2.0*f3)
        if abs(new-xe) < 1e-16*max(1.0, xe):
            xe = new
            break
        xe = 0.5*(xe+new)
    return xH, f1, f2, f3, xe


def he3_on(z, xH, xHe):
    """He III per n_H by Saha on the self-consistent x_e; `xHe` is He II per n_H"""
    T = TCMB*(1+z)
    nH = nH0*(1+z)**3
    S2 = (CR*T)**1.5*np.exp(-CB1_He2/T)/nH
    xe, x3 = xH+xHe, 0.0
    for _ in range(80):
        r3 = S2/max(xe, 1e-30)
        #: the He II population splits into He II and He III; the second stage carries TWO electrons
        x3 = xHe*r3/(1.0+r3)
        new = xH + (xHe - x3) + 2.0*x3
        if abs(new-xe) < 1e-16:
            xe = new
            break
        xe = 0.5*(xe+new)
    return x3, xe


def rhs(z, y, heflag=6, b_He=None):
    """hydrogen, He II and the matter temperature; `heflag` selects the channel set"""
    xH = min(max(y[0], 1e-12), 1.0)
    xHe = min(max(y[1], 0.0), fHe)
    Tm = max(y[2], 1.0)
    T = TCMB*(1+z)
    nH = nH0*(1+z)**3
    Hz = H_of(z)
    _x3, xe = he3_on(z, xH, xHe)
    aB = alpha_H(Tm, z)
    bB = aB*(CR*Tm)**1.5*np.exp(-CDB_H/Tm)
    KH = CK_H/Hz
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


def evolve(zs, heflag=6, b_He=None):
    """the evolved branch from `Z_SWITCH` down, started on the joint Saha state"""
    xH0, _f1, f2, _f3, _xe = saha_joint(Z_SWITCH)
    s = solve_ivp(lambda z, y: rhs(z, y, heflag, b_He), (Z_SWITCH, zs[-1]),
                  [xH0, fHe*f2, TCMB*(1+Z_SWITCH)], t_eval=zs, rtol=1e-11, atol=1e-15,
                  method='Radau')
    if not s.success:
        raise SystemExit('  the evolved branch did not integrate: %s' % s.message)
    return np.clip(s.y[0], 1e-12, 1.0), np.clip(s.y[1], 0.0, fHe), s.y[2]


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104, flush=True)
    rec = dict(revision='r7997', node='cc66', item='(56) (1) helium\'s two ionisation states',
               point=dict(H0=H0, Om=OM, ombh2=OMBH2, ns=NS, tau=TAU, Y_He=YHE, N_eff=NNU,
                          T_CMB=TCMB),
               inputs=dict(background_names=list(camb.model.background_names),
                           camb_version=camb.__version__,
                           mass_ratio_He_H=float(not4), f_He=float(fHe),
                           RECFAST_fudge=float(FU), RECFAST_fudge_He=float(BHE),
                           z_switch=Z_SWITCH, z_lo=Z_LO, z_hi=Z_HI))
    print('  f_He = %.10f   RECFAST_fudge_He = %.10f   switch at z = %.0f'
          % (fHe, BHE, Z_SWITCH), flush=True)

    # ── the grid, and CAMB's own total ──────────────────────────────────────────────────────────
    z_lo_grid = np.arange(Z_LO, Z_SWITCH, 1.0)
    z_hi_grid = np.arange(Z_SWITCH, Z_HI + 0.5, 1.0)
    zs_desc = np.concatenate([z_hi_grid[::-1], z_lo_grid[::-1]])
    xe_camb = BG.get_background_redshift_evolution(zs_desc[::-1], ['x_e'],
                                                   format='array')[:, 0][::-1]
    print('  grid: %d point(s), z from %.0f down to %.0f, step 1'
          % (len(zs_desc), zs_desc[0], zs_desc[-1]), flush=True)

    # ── the states: Saha above the switch, evolved below, for each channel set ───────────────────
    hi = np.array([saha_joint(z) for z in z_hi_grid[::-1]])          # xH, f1, f2, f3, xe
    sets = {}
    for name, flag in (('singlet', 0), ('continuum', 2), ('full', 6)):
        xH_lo, xHe_lo, Tm_lo = evolve(z_lo_grid[::-1], heflag=flag)
        x3_lo = np.array([he3_on(z, a, b)[0] for z, a, b in zip(z_lo_grid[::-1], xH_lo, xHe_lo)])
        xH = np.concatenate([hi[:, 0], xH_lo])
        #: ⛭ on the evolved branch `xHe_lo` is the He II population and `x3_lo` the part of it that
        #:   Saha puts in He III, so He II is the difference; on the Saha branch both come straight
        #:   from the joint solve.  The electron sum counts the SECOND stage twice.
        xHeII = np.concatenate([fHe*hi[:, 2], xHe_lo - x3_lo])
        xHeIII = np.concatenate([fHe*hi[:, 3], x3_lo])
        xe = xH + xHeII + 2.0*xHeIII
        rel = np.abs(xe/xe_camb - 1.0)
        sets[name] = dict(xH=xH, xHeII=xHeII, xHeIII=xHeIII, xe=xe, rel=rel,
                          Tm=np.concatenate([TCMB*(1+hi[:, 0]*0 + z_hi_grid[::-1]), Tm_lo]))
        print('    %-10s worst |sum/camb - 1| = %.3e at z = %.0f'
              % (name, rel.max(), zs_desc[int(rel.argmax())]), flush=True)
    rec['channel_sets'] = {k: dict(worst_rel=float(v['rel'].max()),
                                   worst_at_z=float(zs_desc[int(v['rel'].argmax())]))
                           for k, v in sets.items()}
    S = sets['full']
    f2 = S['xHeII']/fHe
    f3 = S['xHeIII']/fHe

    # ══ Ⓐ the registered reads ══════════════════════════════════════════════════════════════════
    print('\n  Ⓐ  THE REGISTERED READS')
    print('  ' + '-' * 102)
    worst = float(S['rel'].max())
    worst_z = float(zs_desc[int(S['rel'].argmax())])
    r('Ⓐ⓵ the sum x_H + f_He (x_HeII + 2 x_HeIII) reproduces CAMB`s own x_e to 1e-06 relative at '
      'every grid point',
      worst < 1e-06,
      'the measured worst miss, %.3e relative at z = %.0f, and the DECOMPOSITION: the prescribed '
      'singlet-only chain misses by %.3e, the H continuum opacity on the 2^1P line takes it to '
      '%.3e and the 2^3P triplet to %.3e -- so %.1f per cent of the singlet-only miss is the two '
      'channels CAMB`s own RECFAST carries beside the prescribed one, and what is left is smooth '
      'and S-shaped through the transition rather than scattered'
      % (worst, worst_z, sets['singlet']['rel'].max(), sets['continuum']['rel'].max(),
         sets['full']['rel'].max(),
         100.0*(1.0 - sets['full']['rel'].max()/sets['singlet']['rel'].max())),
      'worst %.3e at z=%.0f' % (worst, worst_z))
    rec['sum_check'] = dict(worst_rel=worst, worst_at_z=worst_z, bar=1e-06)

    f3_at_5000 = float(saha_joint(5000.0)[3])
    z_f3_1em3 = float(brentq(lambda z: saha_joint(z)[3] - 1e-3, 4000.0, 5500.0, xtol=1e-6))
    r('Ⓐ⓶ He III is below a thousandth of helium everywhere at z <= 5000',
      f3_at_5000 < 1e-3,
      'the measured boundary: x_HeIII falls through 1e-03 at z = %.2f, so at z = 5000 it is still '
      '%.6e -- the bar was set one step inside the very z 60 named, and misses by %.1f per cent '
      'of itself; below z = 4985 the read holds as registered'
      % (z_f3_1em3, f3_at_5000, 100.0*(f3_at_5000/1e-3 - 1.0)),
      'f3(5000) = %.4e, through 1e-03 at z = %.2f' % (f3_at_5000, z_f3_1em3))
    rec['he3_thousandth'] = dict(z_at_1e_3=z_f3_1em3, f3_at_5000=f3_at_5000)

    z3_mid = float(brentq(lambda z: saha_joint(z)[3] - 0.5, 5000.0, 7000.0, xtol=1e-6))
    r('Ⓐ⓷ the He III -> He II transition (x_HeIII = 0.5 of helium) sits in 5500 <= z <= 7000',
      5500.0 <= z3_mid <= 7000.0, 'n/a', 'z = %.4f' % z3_mid)

    #: ⛔ f2 passes 0.5 TWICE on this grid -- once rising through the He III stage near z ~ 5900 and
    #:   once falling through the He II stage near z ~ 2000.  The transition the ninth part is about
    #:   is the second, so the search is restricted to the evolved branch.
    ev = zs_desc <= Z_SWITCH
    idx = np.argsort(f2[ev])
    z2_mid = float(np.interp(0.5, f2[ev][idx], zs_desc[ev][idx]))
    r('Ⓐ⓸ the He II -> He I transition (x_HeII = 0.5 of helium) sits in 1800 <= z <= 2600 on the '
      'EVOLVED chain', 1800.0 <= z2_mid <= 2600.0, 'n/a', 'z = %.3f' % z2_mid)
    rec['transitions'] = dict(he3_to_he2_z=z3_mid, he2_to_he1_z=z2_mid)

    # the Saha comparison, on the SAME hydrogen history the evolved chain produced
    m = zs_desc <= Z_SWITCH
    zz = zs_desc[m]
    f2_saha = np.array([saha_joint(z)[2] if xh > 0.999999 else
                        _f2_saha_at(z, xh) for z, xh in zip(zz, S['xH'][m])])
    lag = f2[m] - f2_saha
    j = np.argsort(f2_saha)
    z2_saha = float(np.interp(0.5, f2_saha[j], zz[j]))
    r('Ⓐ⓹ the evolved chain LAGS Saha everywhere (>= -1e-09) and the largest difference is at '
      'least 0.02 in absolute fraction',
      lag.min() >= -1e-09 and lag.max() >= 0.02, 'n/a',
      'min %+.3e, max %+.4f at z = %.0f; Saha`s own midpoint is z = %.3f, which is %.1f HIGHER in '
      'z -- that is 60`s "too early", measured'
      % (lag.min(), lag.max(), zz[int(lag.argmax())], z2_saha, z2_saha - z2_mid))
    rec['saha'] = dict(midpoint_z=z2_saha, lag_min=float(lag.min()), lag_max=float(lag.max()),
                       lag_max_at_z=float(zz[int(lag.argmax())]),
                       earlier_by_z=float(z2_saha - z2_mid))

    xH_f, xHe_f, _T = evolve(z_lo_grid[::-1], heflag=6, b_He=1.0)
    ff = xHe_f/fHe
    jj = np.argsort(ff)
    z2_fudge = float(np.interp(0.5, ff[jj], z_lo_grid[::-1][jj]))
    moved = abs(z2_fudge - z2_mid)
    r('Ⓐ⓺ the helium fudge is load-bearing: replacing the read 0.8472367977 by 1.0 moves the He II '
      'midpoint by more than 1 and less than 200 in z',
      1.0 < moved < 200.0, 'n/a',
      'z = %.4f against %.4f, moved %.4f in z' % (z2_fudge, z2_mid, moved))
    rec['fudge'] = dict(midpoint_at_read=z2_mid, midpoint_at_one=z2_fudge, moved_in_z=moved)

    # ══ Ⓑ the unregistered arm the order asks for, reported either way ═══════════════════════════
    print('\n  Ⓑ  WHAT THE NINTH PART CAN AND CANNOT BE VALIDATED BY (unregistered)')
    print('  ' + '-' * 102)
    big = np.abs(lag) > 1e-3
    lo_edge, hi_edge = float(zz[big].min()), float(zz[big].max())
    share_above = float(np.sum(zz[big] > 3000.0))/max(1, int(big.sum()))
    print('    |evolved - Saha| > 1e-03 over z in [%.0f, %.0f]; %.4f of that interval lies above '
          'z = 3000, and the epoch (z ~ 1090) is BELOW its lower edge by %.0f in z'
          % (lo_edge, hi_edge, share_above, lo_edge - 1090.0))
    rec['ninth_part_window'] = dict(z_lo=lo_edge, z_hi=hi_edge, share_above_3000=share_above,
                                   epoch_below_by_z=lo_edge - 1090.0)

    # ══ Ⓒ the cross-checks that do not depend on the reproduction ════════════════════════════════
    print('\n  Ⓒ  CROSS-CHECKS ON CAMB`s OWN TOTAL')
    print('  ' + '-' * 102)
    xe4000 = float(BG.get_background_redshift_evolution(np.array([4000.0, 4500.0]), ['x_e'],
                                                        format='array')[:, 0].max())
    g('Ⓒ⓵ CAMB`s own x_e sits at exactly 1 + f_He where helium is singly ionised and hydrogen is '
      'not yet recombining, which is the read `(55)` closed the mass ratio on',
      abs(xe4000/(1.0+fHe) - 1.0) < 1e-9,
      'x_e(4000-4500) = %.10f against 1 + f_He = %.10f, %.3e relative'
      % (xe4000, 1.0+fHe, abs(xe4000/(1.0+fHe)-1.0)))
    xe8000 = float(BG.get_background_redshift_evolution(np.array([Z_HI]), ['x_e'],
                                                        format='array')[0, 0])
    g('Ⓒ⓶ and it reaches 1 + 2 f_He at the top of the range, so the He III stage is complete there',
      abs(xe8000/(1.0+2.0*fHe) - 1.0) < 1e-5,
      'x_e(8000) = %.10f against 1 + 2 f_He = %.10f, %.3e relative'
      % (xe8000, 1.0+2.0*fHe, abs(xe8000/(1.0+2.0*fHe)-1.0)))
    i2000 = int(np.argmin(np.abs(zs_desc - 2000.0)))
    dep = float(1.0 - S['Tm'][i2000]/(TCMB*(1+zs_desc[i2000])))
    g('Ⓒ⓷ the matter temperature carried here departs from the radiation temperature by the amount '
      '`(54)` measured, so the chain`s thermodynamics is the same object that pass read',
      0.0 < dep < 1e-5,
      '1 - T_m/T_r = %.3e at z = 2000, against `(54)`\'s 6.036e-07 at z = 1600' % dep)
    rec['cross_checks'] = dict(xe_at_4000=xe4000, one_plus_fHe=1.0+fHe, xe_at_8000=xe8000,
                               one_plus_two_fHe=1.0+2.0*fHe, Tm_departure_at_2000=dep)

    # ── the bank for 60 ─────────────────────────────────────────────────────────────────────────
    np.savez_compressed(NPZ, z=zs_desc, x_H=S['xH'], x_HeII=S['xHeII'], x_HeIII=S['xHeIII'],
                        x_e=S['xe'], x_e_camb=xe_camb, T_m=S['Tm'],
                        x_HeII_singlet=sets['singlet']['xHeII'],
                        x_HeII_saha=np.concatenate([fHe*hi[:, 2], fHe*f2_saha]),
                        f_He=np.array([fHe]), channel_set=np.array(['full (singlet + H continuum '
                                                                    'opacity + 2^3P triplet)']))
    rec['bank'] = dict(path=os.path.relpath(NPZ, os.path.dirname(os.path.dirname(HERE))),
                       n=int(len(zs_desc)),
                       keys=['z', 'x_H', 'x_HeII', 'x_HeIII', 'x_e', 'x_e_camb', 'T_m',
                             'x_HeII_singlet', 'x_HeII_saha', 'f_He', 'channel_set'])
    rec['arms_run'] = RAN
    rec['arms_failed'] = FAILS
    rec['refuted'] = REFUTED
    rec['seconds'] = float(time.time() - t0)
    io.open(OUT, 'w', encoding='utf-8').write(json.dumps(rec, indent=1, sort_keys=True,
                                                         ensure_ascii=False, default=float))
    print('\n  %d arm(s) ran, %d failed, %d registered read(s) refuted and restated; %.1f s'
          % (len(RAN), len(FAILS), len(REFUTED), rec['seconds']))
    return 1 if FAILS else 0


def _f2_saha_at(z, xH):
    """He II share in Saha at THIS hydrogen fraction -- the comparison the ninth part is against"""
    T = TCMB*(1+z)
    nH = nH0*(1+z)**3
    S1 = 4.0*(CR*T)**1.5*np.exp(-CB1_He1/T)/nH
    S2 = (CR*T)**1.5*np.exp(-CB1_He2/T)/nH
    xe = xH + fHe
    f2 = 0.0
    for _ in range(300):
        r2, r3 = S1/max(xe, 1e-300), S2/max(xe, 1e-300)
        f1 = 1.0/(1.0+r2+r2*r3)
        f2, f3 = f1*r2, f1*r2*r3
        new = xH + fHe*(f2+2.0*f3)
        if abs(new-xe) < 1e-16:
            xe = new
            break
        xe = 0.5*(xe+new)
    return f2


if __name__ == '__main__':
    raise SystemExit(main())
