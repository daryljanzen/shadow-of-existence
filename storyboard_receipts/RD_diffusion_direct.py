"""RD — THE DIFFUSION LENGTH, COMPUTED DIRECTLY, WITH A REAL IONISATION HISTORY.

WHY THIS EXISTS (r2120).  `LEAF_spectrum_first_principles.py` obtains r_D by ANCHORING to LambdaCDM,
  rD = (D_LCDM/1362) sqrt(I/I_LCDM),
because its integral I = int da [R^2/(1+R) + 8/9] / [6(1+R)] / H carries NO Thomson opacity.  The
anchoring supplies the missing n_e sigma_T a -- and in doing so it imposes LambdaCDM's own damping
multipole (the 1362).  The ledger's A.154 reports a direct value r_D = 7.987 Mpc which reproduces its
headline exactly, but that derivation is in no file in the bundle.  This receipt writes it.

WHAT IS COMPUTED.  The standard photon diffusion length,
    1/k_D^2 = int_0^eta  d eta' / [6(1+R) tau']  *  [ R^2/(1+R) + 8/9 ],     r_D = 1/k_D,
with the Thomson opacity tau' = n_e sigma_T a carried explicitly, n_e = x_e n_H, and x_e from a
Peebles effective three-level atom (Saha-initialised, case-B recombination, Lyman-alpha escape and
2s-1s two-photon decay).  Nothing is anchored.

THE CONTROL COMES FIRST.  The same machinery is run on LambdaCDM, where l_D is known independently:
if it does not land near the standard value the CR number means nothing.
"""
import os

import numpy as np
from scipy.integrate import quad, solve_ivp

# ⛭⛭⛭ ** THE RECOMBINATION CHANGE -- r7996+60, AT 69's ORDER r7996 ① AND ITS RULING 1 OF r7991. **
# *`r7990` measured the instrument's ionisation history against the reference's term by term and
#  `r7994` landed the epoch at `-0.003878` in `z` on `r7990`'s WORKER.  This block moves that worker's
#  terms INTO the solver, so the instrument itself carries them.  ⛔ **Each part is its own switch and
#  each OFF end reaches the pre-change solver EXACTLY**, which is the clause the adoption reasons
#  from -- every row banked before `r7996` stays reproducible from the command that made it -- and
#  not the presence of any one default.*
# ⌗ *Nine names, eight of them ON: the `-0.003878` was measured on those eight.  `HEEVOLVE` is the
#  ninth and is OFF, because this tree has no banked reference for a `He I` chain to be validated
#  against and the measurement shows helium cannot reach the epoch; it is routed, not assumed.*


def _recsw(name, default='1'):
    """one recombination switch, read from the environment, default stated per name"""
    return os.environ.get(name, default) == '1'


RECLEV = _recsw('RECLEV')        # the hydrogen levels from RECFAST's measured WAVENUMBERS
RECALPHA = _recsw('RECALPHA')    # the Pequignot fit RECFAST encodes, wired right, fudge 1.125
RECGAUSS = _recsw('RECGAUSS')    # the double Gaussian, on the ESCAPE RATE K where it belongs
RECSTART = _recsw('RECSTART')    # the Saha start with helium's electrons present
RECNE = _recsw('RECNE')          # helium's electrons in the recombination term's n_e
RECTM = _recsw('RECTM')          # the matter temperature EVOLVED, not set to the radiation's
RECMH = _recsw('RECMH')          # RECFAST's hydrogen mass
HEMASS = _recsw('HEMASS')        # m_He4/m_H in f_He, against the flat 4 the file coded
HEEVOLVE = _recsw('HEEVOLVE', '0')   # helium evolved rather than Saha -- NOT landed, see above

# --- constants (SI) ---
c_km   = 299792.458          # km/s
sigT   = 6.6524587e-29       # m^2
m_H    = 1.6737e-27          # kg
m_e    = 9.1093837e-31       # kg
k_B    = 1.380649e-23        # J/K
hbar   = 1.054571817e-34     # J s
eV     = 1.602176634e-19     # J
Mpc_m  = 3.0856775814913673e22
rho_c100 = 1.878347e-26      # kg/m^3, critical density for h=1
T0     = 2.7255              # K
B1     = 13.605693*eV        # H ground-state binding
B2     = B1/4.0              # n=2
lam_a  = 121.5682e-9         # m, Lyman-alpha
Lam2s  = 8.2245809           # s^-1, 2s->1s two-photon

# ⛭ RECFAST's own atomic data, added at r7996.  The two hydrogen levels are WAVENUMBERS, which is
#   how RECFAST carries them: the ionisation level and Lyman-alpha SEPARATELY, the second NOT three
#   quarters of the first, because the measured levels carry the reduced-mass correction the Rydberg
#   (infinite nuclear mass) does not.  The He-4 ATOM mass is the one new mass: with RECFAST's m_H it
#   gives m_He4/m_H = 3.971422, which is CAMB's own `mass_ratio_He_H` to 9e-07 relative (69's
#   ruling 2 of r7995 measured 3.971425883512839 off CAMB's fully ionised x_e).
L_H_ion = 1.096787737e7      # m^-1, hydrogen's measured ionisation level
L_H_alpha = 8.225916453e6    # m^-1, hydrogen's measured Lyman-alpha level
m_H_recfast = 1.673575e-27   # kg, the hydrogen mass RECFAST carries
m_He4 = 6.6464731e-27        # kg, the helium-4 ATOM mass (CODATA)
_hc = 2*np.pi*hbar*c_km*1e3  # J m, for a wavenumber to an energy


def m_H_in_force():
    """the hydrogen mass this configuration carries"""
    return m_H_recfast if RECMH else m_H


def he_h_mass_ratio():
    """m_He4/m_H on the mass in force -- the flat 4 the file coded is the OFF end"""
    return (m_He4 / m_H_in_force()) if HEMASS else 4.0


def levels():
    """(B1, B2, E_Lyalpha) in joules: RECFAST's measured pair, or the Rydberg and three quarters"""
    if RECLEV:
        b1 = _hc * L_H_ion
        return b1, b1/4.0, _hc * L_H_alpha
    return B1, B2, B1 - B2


def n_H0_of(ombh2, Yp):
    """Present-day hydrogen number density, m^-3."""
    return (1.0-Yp)*ombh2*rho_c100/m_H_in_force()

# ---- helium: He II -> He I by Saha.  n_e = n_H (x_H + f_He x_HeII), f_He = Yp/(4(1-Yp)).
# He III is already gone by z ~ 3000 where the hydrogen history starts, so only the FIRST
# helium ionisation matters here.  Omitting it makes n_e low by ~8% between He II and H
# recombination, hence tau' low, hence 1/k_D^2 too LARGE -- too much damping (r2133).
chi_HeI = 24.58741*eV
def f_He(Yp): return Yp/(he_h_mass_ratio()*(1.0-Yp))
def x_HeII_of(z, xH, nH0, Yp):
    """Fraction of helium that is singly ionised, from Saha with the electrons hydrogen supplies."""
    T = T0*(1+z); nH = nH0*(1+z)**3; fHe = f_He(Yp)
    K = 4.0*(m_e*k_B*T/(2*np.pi*hbar**2))**1.5 * np.exp(-chi_HeI/(k_B*T))
    if K <= 0.0: return 0.0
    # x/(1-x) = K/n_e with n_e = nH (xH + fHe x)  ->  fHe nH x^2 + (xH nH + K) x - K = 0
    a = fHe*nH; b = xH*nH + K; c_ = -K
    x = (-b + np.sqrt(b*b - 4*a*c_))/(2*a) if a > 0 else -c_/b
    return float(min(max(x, 0.0), 1.0))
def xe_total(z, xH, nH0, Yp, helium=True):
    """n_e / n_H  -- the quantity the opacity actually needs."""
    if not helium: return xH
    return xH + f_He(Yp)*x_HeII_of(z, xH, nH0, Yp)

def alpha_B(T):
    """Case-B recombination coefficient, m^3/s (Pequignot fit, RECFAST fudge F=1.14)."""
    t = T/1e4
    return 1.14 * 1e-6 * 1.14e-13 * t**(-0.8) * 4.309 / (1.0 + 0.6166*t**0.5300) * t**(-0.1052)

def _alpha_B_simple(T):
    """Simpler standard fit, m^3/s: 2.6e-13 (T/1e4)^-0.8 cm^3/s with the 1.14 fudge."""
    return 1.14 * 2.6e-19 * (T/1e4)**(-0.8)

#: ⛭ RECFAST v1.5's hydrogen fudge and the double Gaussian that rides the ESCAPE RATE.  The four
#:   shape numbers are cc66's `(53)` READ values -- what CAMB itself holds -- and not typed guesses;
#:   `r7994` measured that the typed widths were 8.9 and 15.6 per cent too wide and that replacing
#:   them is what lands the epoch.  The two amplitudes are read from the same record.
RECFAST_FUDGE_V15 = 1.125
GAUSS_A1, GAUSS_Z1, GAUSS_W1 = -0.1395272483, 7.2813061282, 0.163896641
GAUSS_A2, GAUSS_Z2, GAUSS_W2 = 0.0729891952, 6.7667038679, 0.2785834127
#: ⛭ the Compton heating prefactor, built from this module's OWN constants and not typed: `r7994`
#:   measured it against the reference's to `-2.7e-10` relative at the crossing.
_A_RAD = 8.0*np.pi**5*k_B**4 / (15.0*(c_km*1e3)**3*(2*np.pi*hbar)**3)
_COMPTON_CT = (8.0/3.0)*(sigT/(m_e*c_km*1e3))*_A_RAD


def _alpha_B_v15(T):
    """the Pequignot fit RECFAST encodes, with its parameters the way round RECFAST has them and
    v1.5's fudge.  ⛔ *`r7988` found this fit sitting dead in the file with `a` and `d` transposed,
    which is why the OFF end is the power law the solve was actually calling.*"""
    t = T/1e4
    return RECFAST_FUDGE_V15 * 1e-6 * 1e-13 * 4.309 * t**(-0.6166) \
        / (1.0 + 0.6703 * t**0.5300)


def _k_gauss(z):
    """the double Gaussian in ln(1+z), 1 when it is off"""
    if not RECGAUSS:
        return 1.0
    L = np.log(1.0+z)
    return (1.0 + GAUSS_A1*np.exp(-((L-GAUSS_Z1)/GAUSS_W1)**2)
            + GAUSS_A2*np.exp(-((L-GAUSS_Z2)/GAUSS_W2)**2))


def xe_history(Hub_SI, ombh2, Yp, z_hi=3000.0, z_lo=100.0, n=4000):
    """Peebles three-level atom.  Hub_SI(z) returns H in s^-1.  Returns (z, x_e) descending in z.

    ⛭ *At r7996 the terms `r7990` compared against RECFAST's are carried here, each behind its own
    switch; with all of them off this is the pre-change solver statement for statement.  The
    returned first column is the HYDROGEN fraction, as it always was; `xe_total` adds helium's
    electrons for the opacity, which is a different object and stays a different object.*"""
    nH0 = n_H0_of(ombh2, Yp)
    b1, b2, e_lya = levels()
    fHe = f_He(Yp)

    def _x_heii(z, xH):
        """helium's singly ionised fraction on THIS configuration's f_He"""
        T = T0*(1+z); nH = nH0*(1+z)**3
        K = 4.0*(m_e*k_B*T/(2*np.pi*hbar**2))**1.5 * np.exp(-chi_HeI/(k_B*T))
        if K <= 0.0:
            return 0.0
        a_, b_, c_ = fHe*nH, xH*nH + K, -K
        x = (-b_ + np.sqrt(b_*b_ - 4*a_*c_))/(2*a_) if a_ > 0 else -c_/b_
        return float(min(max(x, 0.0), 1.0))

    def saha(z):
        T = T0*(1+z); nH = nH0*(1+z)**3
        S = (m_e*k_B*T/(2*np.pi*hbar**2))**1.5 * np.exp(-b1/(k_B*T)) / nH
        if S <= 0:
            return 0.0
        if not RECSTART:
            return 2.0/(1.0+np.sqrt(1.0+4.0/S))
        #: with helium's electrons present the balance is x(x + fHe x_He) = S(1 - x), solved by one
        #: fixed-point pass on x_He, which is 1 where this matters
        x = 2.0/(1.0+np.sqrt(1.0+4.0/S))
        for _ in range(40):
            extra = fHe*_x_heii(z, x)
            disc = (S+extra)**2 + 4.0*S
            x_new = 0.5*(-(S+extra) + np.sqrt(disc)) if disc > 0 else x
            if abs(x_new - x) < 1e-14:
                x = x_new
                break
            x = x_new
        return float(min(max(x, 0.0), 1.0))

    def _dx(z, xe, T):
        """the hydrogen equation's right-hand side at (z, x_H, T_m)"""
        nH = nH0*(1+z)**3; H = Hub_SI(z)
        aB = _alpha_B_v15(T) if RECALPHA else _alpha_B_simple(T)
        bB = aB * (m_e*k_B*T/(2*np.pi*hbar**2))**1.5 * np.exp(-b2/(k_B*T))
        K  = lam_a**3/(8*np.pi*H) * _k_gauss(z)         # Lyman-alpha escape, m^3 s
        C  = (1.0 + K*Lam2s*nH*(1-xe)) / (1.0 + K*(Lam2s+bB)*nH*(1-xe))
        #: ⛔ the OFF end keeps the file's own `xe**2`, statement for statement; the ON end is the
        #:   SAME product with helium's electrons in the free-electron factor and hydrogen alone in
        #:   the recombining one, which is the asymmetry `r7990` found and RECFAST carries.
        rec = (aB*nH*(xe + fHe*_x_heii(z, xe))*xe) if RECNE else (aB*nH*xe**2)
        return C*(rec - bB*(1-xe)*np.exp(-e_lya/(k_B*T))) / (H*(1+z))

    zs = np.linspace(z_hi, z_lo, n)
    #: ⛔ **THE SYSTEM'S DIMENSION IS PART OF THE OFF END.**  `solve_ivp`'s error norm is taken over
    #:   every component, so carrying a constant second component would move the first one in the
    #:   last bits.  With `RECTM` off the solve is the ONE-dimensional system the file had.
    if not RECTM:
        def rhs(z, y):
            xe = min(max(y[0], 1e-12), 1.0)
            return [_dx(z, xe, T0*(1+z))]
        s = solve_ivp(rhs, (z_hi, z_lo), [saha(z_hi)], t_eval=zs,
                      rtol=1e-8, atol=1e-12, method='Radau')
        return s.t, np.clip(s.y[0], 1e-12, 1.0)

    def rhs2(z, y):
        xe = min(max(y[0], 1e-12), 1.0)
        Tr = T0*(1+z)
        T = min(max(y[1], 1.0), 1e6)
        H = Hub_SI(z)
        xe_t = xe + fHe*_x_heii(z, xe)
        dT = (2.0*T/(1+z)
              + _COMPTON_CT*Tr**4*xe_t/(1.0+xe_t+fHe)*(T-Tr)/(H*(1+z)))
        return [_dx(z, xe, T), dT]

    s = solve_ivp(rhs2, (z_hi, z_lo), [saha(z_hi), T0*(1+z_hi)], t_eval=zs,
                  rtol=1e-8, atol=1e-12, method='Radau')
    return s.t, np.clip(s.y[0], 1e-12, 1.0)

def r_D(Hub_kms, ombh2, Yp, z_rec, Rb_rec, label):
    """Direct diffusion length in Mpc.  Hub_kms(z) in km/s/Mpc."""
    Hub_SI = lambda z: Hub_kms(z)*1e3/Mpc_m
    zg, xeg = xe_history(Hub_SI, ombh2, Yp)
    xe_of = lambda z: float(np.interp(z, zg[::-1], xeg[::-1]))
    nH0 = n_H0_of(ombh2, Yp)
    def integrand(z):
        a  = 1.0/(1+z)
        R  = Rb_rec*a*(1+z_rec)                                  # R = 3 rho_b/4 rho_g, prop to a
        ne = xe_of(z)*nH0*(1+z)**3                               # m^-3
        tp = ne*sigT*a*Mpc_m                                     # tau' in Mpc^-1
        deta_dz = c_km/Hub_kms(z)                                # d eta/dz in Mpc
        return deta_dz * (R*R/(1+R) + 8.0/9.0) / (6.0*(1+R)*tp)
    val, err = quad(integrand, z_rec, 1e5, limit=400)
    kD = 1.0/np.sqrt(val)
    print(f"  {label:22s} x_e(z_rec)={xe_of(z_rec):.4f}   1/k_D^2={val:8.3f} Mpc^2   "
          f"r_D={1/kD if False else np.sqrt(val):7.3f} Mpc")
    return np.sqrt(val)

if __name__ == "__main__":
    print("="*84); print("RD — THE DIFFUSION LENGTH, DIRECT.  Control first."); print("="*84)

    # ---------- CONTROL: LambdaCDM (Planck 2018) ----------
    h_l, Om_l, ombh2_l, Yp_l, z_rec = 0.674, 0.315, 0.02237, 0.2454, 1089.9
    Or_l = 4.15e-5/h_l**2
    Hl = lambda z: 100*h_l*np.sqrt(Or_l*(1+z)**4 + Om_l*(1+z)**3 + (1-Om_l-Or_l))
    Rb_rec_l = 31500*ombh2_l/(T0/2.7)**4/(1+z_rec)
    rD_l = r_D(Hl, ombh2_l, Yp_l, z_rec, Rb_rec_l, "LambdaCDM control")
    DM_l = quad(lambda z: c_km/Hl(z), 0, z_rec, limit=300)[0]
    print(f"      -> l_D = D_M/r_D = {DM_l/rD_l:.0f}     (standard LambdaCDM value ~1350;"
          f" D_M={DM_l:.0f} Mpc)")

    # ---------- CR: the LEAF rate ----------
    print()
    H0_cr, x0, ombh2_cr, Yp_cr, z_rec_cr = 69.316, 1.6648, 0.02218, 0.2470, 1092.0
    Om_cr = 2/(x0**3+2); Or_cr = 4.15e-5/(H0_cr/100)**2; OL_cr = 1-Om_cr
    Hleaf = lambda z: H0_cr*np.sqrt(Or_cr*(1+z)**4 + Om_cr*(1+z)**3 + OL_cr)   # CONTENT-CARRYING
    Rb_rec_c = 31500*ombh2_cr/(T0/2.7)**4/(1+z_rec_cr)
    rD_c = r_D(Hleaf, ombh2_cr, Yp_cr, z_rec_cr, Rb_rec_c, "CR, leaf rate")

    # D_M is measured ACROSS the foliation -> the STACKING rate (radiation-free)
    al_Mpc = 16.889*306.6
    Hfol = lambda z: c_km*np.sqrt(1+2*(1+z)**3/x0**3)/al_Mpc
    DM_c = quad(lambda z: c_km/Hfol(z), 0, z_rec_cr, limit=400)[0]
    print(f"      -> l_D = D_M/r_D = {DM_c/rD_c:.0f}     (D_M={DM_c:.0f} Mpc, stacking rate)")

    print()
    print("="*84)
    print(f"  ANCHORED value in LEAF_spectrum_first_principles.py : 10.200 Mpc  (l_D=1350)")
    print(f"  LEDGER A.154's direct value                         :  7.987 Mpc")
    print(f"  THIS RECEIPT, computed with explicit opacity        : {rD_c:6.3f} Mpc")
    print("="*84)
