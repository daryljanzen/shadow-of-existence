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
# ⌗ *Nine names at `r7996`, eight of them ON; the ninth, `HEEVOLVE`, was OFF because this tree had
#  no banked reference for a `He I` chain to be validated against.  ⛭⛭ **AT `r8000` IT HAS ONE** --
#  `cc66`'s `(56)` ① banked the two states on 6501 points from `z` 8000 to 1500 -- and `69`'s ruling
#  1 of `r7999` lands the chain it found: He III by Saha, He II evolved with the He fudge, **and the
#  two channels RECFAST carries beside the prescribed singlet one** (the hydrogen-continuum opacity
#  on the He I 2¹P line, and the 2³P triplet).  The ninth part is now ON, and a tenth name,
#  `RBSOLV`, carries `69`'s ruling 2: this module's own `Rb_rec`, from its own photon density rather
#  than the rounded literal the file coded twice.*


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
HEEVOLVE = _recsw('HEEVOLVE')    # helium's two stages: He III by Saha, He II EVOLVED, both channels
RBSOLV = _recsw('RBSOLV')        # R's loading coefficient from this module's own photon density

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

# ⛭⛭ ** RECFAST's HELIUM ATOMIC DATA -- r8000+60, 69's RULING 1 OF r7999. **
# *The wavenumbers, the two Einstein A coefficients and the two 2P cross sections RECFAST carries,
#  in m^-1, s^-1 and m^2.  `cc66`'s `(56)` ① reproduced CAMB's own helium on exactly these and found
#  that the prescribed singlet chain misses CAMB's total by `1.666e-02` while the two extra channels
#  take the miss to `1.166e-03`, so the chain landed here is the one with both channels.  ⌗ Nothing
#  in this block is reached with `HEEVOLVE=0`.*
L_He1_ion, L_He2_ion = 1.98310772e7, 4.389088863e7    # He I and He II ionisation levels
L_He_2s, L_He_2p = 1.66277434e7, 1.71134891e7         # the He I singlet 2s and 2p levels
L_He_2Pt, L_He_2St = 1.690871466e7, 1.5985597526e7    # the 2^3P and 2^3S triplet levels
L_He2St_ion = 3.8454693845e6                          # the triplet's own ionisation level
A2P_s, A2P_t = 1.798287e9, 177.58                     # the 2^1P and 2^3P Einstein A, s^-1
sigma_He_2Ps, sigma_He_2Pt = 1.436289e-22, 1.484872e-22
Lambda_He = 51.3                                      # He I 2s->1s two-photon, s^-1
RECFAST_FUDGE_HE = 0.8472367977                       # CAMB's own `RECFAST_fudge_He`, cc66-read
Z_HE_SWITCH = 3500.0                                  # where the evolved branch starts, cc66's own

#: ⛭ `69`'s RULING 2 of `r7999`: this module coded `31500*ombh2/(T0/2.7)**4/(1+z_rec)` TWICE, the
#:   same rounded literal `r7998` ① repaired in the instrument.  The repair is the same one -- R's
#:   coefficient is `3/(4 omega_gamma)` on the module's OWN photon density -- and the construction
#:   below is BYTE-FOR-BYTE the instrument's `og_h2_phys()`, on the very constants that function
#:   imports from here, so the two sides cannot differ on `R`.  ⌗ *Gated, not assumed: `r8000`'s
#:   receipt measures the two coefficients bit-identical.*
_G_N = 6.67430e-11                   # m^3 kg^-1 s^-2, CODATA 2018 -- the one new literal
_OG_H2_PHYS_CACHE = [None]


def og_h2_phys():
    """`omega_gamma / h^2` at this module's measured `T0`: `a_rad T0^4 / c^2` over the critical
    density for `h = 1`, from this module's own `T0`, `k_B`, `hbar` and `Mpc_m`."""
    if _OG_H2_PHYS_CACHE[0] is None:
        _C_SI = c_km * 1.0e3
        _a_rad = np.pi ** 2 * k_B ** 4 / (15.0 * hbar ** 3 * _C_SI ** 3)
        _rho_c100 = 3.0 * (1.0e5 / Mpc_m) ** 2 / (8.0 * np.pi * _G_N)
        _OG_H2_PHYS_CACHE[0] = _a_rad * T0 ** 4 / _C_SI ** 2 / _rho_c100
    return _OG_H2_PHYS_CACHE[0]


def rb_rec_of(ombh2, z_rec):
    """`R = 3 rho_b / 4 rho_gamma` at recombination.  ⛔ *`RBSOLV=0` reaches the rounded literal
    the file coded at both sites, character for character.*"""
    if RBSOLV:
        return 3.0 * ombh2 / (4.0 * og_h2_phys()) / (1 + z_rec)
    return 31500 * ombh2 / (T0 / 2.7) ** 4 / (1 + z_rec)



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
    """n_e / n_H  -- the quantity the opacity actually needs.

    ⛭ *With `HEEVOLVE` on the helium states are SOLVED, not a function of `(z, x_H)`, so inside the
    range of the track the last `xe_history` laid down this reads that track; outside it, and for a
    cosmology the track does not belong to, it falls back to the JOINT Saha of both stages, which is
    where helium is in Saha equilibrium anyway.  ⛔ With `HEEVOLVE` off this is the pre-change
    expression, statement for statement.*"""
    if not helium: return xH
    if HEEVOLVE:
        t = _HE_TRACK
        if t['key'] == (nH0, Yp) and t['z'] is not None and t['z'][-1] <= z <= t['z'][0]:
            zz = t['z'][::-1]
            x2 = float(np.interp(z, zz, t['xHeII'][::-1]))
            x3 = float(np.interp(z, zz, t['xHeIII'][::-1]))
            return xH + x2 + 2.0*x3
        _xH_s, _f1, f2, f3, _xe = _saha_joint(z, nH0, Yp)
        return xH + f_He(Yp)*(f2 + 2.0*f3)
    return xH + f_He(Yp)*x_HeII_of(z, xH, nH0, Yp)


# ⛭⛭ ** THE NINTH PART: RECFAST's HELIUM CHAIN, r8000+60. **
# *He III -> He II by Saha on a self-consistent `x_e`, He II -> He I EVOLVED with the He fudge, and
#  BOTH of the channels RECFAST carries beside the prescribed singlet one.  The chain is `cc66`'s
#  `(56)` ① reproduction of CAMB's own, written here on THIS module's constants; `r8000`'s worker
#  measures it against `cc66`'s bank state by state.  ⌗ None of it is reached with `HEEVOLVE=0`.*
_HE_TRACK = {'key': None, 'z': None, 'xHeII': None, 'xHeIII': None}
_HE_CONST_CACHE = [None]


def _he_consts():
    """RECFAST's helium temperatures and escape constants, from this module's own atomic data"""
    if _HE_CONST_CACHE[0] is None:
        cl = c_km*1e3
        hP = 2.0*np.pi*hbar
        K = hP*cl/k_B
        _HE_CONST_CACHE[0] = dict(
            CB1_He1=K*L_He1_ion, CB1_He2=K*L_He2_ion,
            CDB_He=K*(L_He1_ion - L_He_2s), CL_He=K*L_He_2s,
            Bfact=K*(L_He_2p - L_He_2s), CL_PSt=K*(L_He_2Pt - L_He_2St),
            CL_He2St_ion=K*L_He2St_ion, CL_He_2St=K*L_He_2St,
            CK_He=1.0/(8.0*np.pi*L_He_2p**3), cl=cl)
    return _HE_CONST_CACHE[0]


def alpha_He_s(T):
    """Hummer's He I SINGLET case-B fit, m^3/s -- RECFAST's own parameters"""
    a_VF, T_0, T_1 = 10.0**(-16.744), 10.0**0.477121, 10.0**5.114
    sq0, sq1 = np.sqrt(T/T_0), np.sqrt(T/T_1)
    return a_VF/(sq0*(1.0+sq0)**(1.0-0.711)*(1.0+sq1)**(1.0+0.711))


def alpha_He_t(T):
    """the 2^3S TRIPLET fit, m^3/s -- the second of the two channels the prescribed chain omits"""
    a_t, b_t, T_0, T_1 = 10.0**(-16.306), 0.761, 10.0**0.477121, 10.0**5.114
    sq0, sq1 = np.sqrt(T/T_0), np.sqrt(T/T_1)
    return a_t/(sq0*(1.0+sq0)**(1.0-b_t)*(1.0+sq1)**(1.0+b_t))


def _saha_joint(z, nH0, Yp):
    """hydrogen and BOTH helium stages in joint Saha on one self-consistent `x_e`.

    Returns `(x_H, f_HeI, f_HeII, f_HeIII, x_e)` with the three helium fractions summing to 1 and
    `x_e = x_H + f_He (f_HeII + 2 f_HeIII)`."""
    hc = _he_consts()
    T = T0*(1+z); nH = nH0*(1+z)**3
    fHe = f_He(Yp)
    b1, _b2, _lya = levels()
    CRT = (m_e*k_B*T/(2*np.pi*hbar**2))**1.5
    SH = CRT*np.exp(-b1/(k_B*T))/nH
    S1 = 4.0*CRT*np.exp(-hc['CB1_He1']/T)/nH
    S2 = CRT*np.exp(-hc['CB1_He2']/T)/nH
    xe = 1.0 + 2.0*fHe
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


def _he3_of(z, xH, xHe, nH0, Yp):
    """He III per `n_H` by Saha on the self-consistent `x_e`; `xHe` is He II per `n_H`.

    The second stage carries TWO electrons, which is why `x_e` is not `x_H + x_HeII`."""
    hc = _he_consts()
    T = T0*(1+z); nH = nH0*(1+z)**3
    S2 = (m_e*k_B*T/(2*np.pi*hbar**2))**1.5*np.exp(-hc['CB1_He2']/T)/nH
    xe, x3 = xH + xHe, 0.0
    for _ in range(80):
        r3 = S2/max(xe, 1e-30)
        x3 = xHe*r3/(1.0+r3)
        new = xH + (xHe - x3) + 2.0*x3
        if abs(new-xe) < 1e-16:
            xe = new
            break
        xe = 0.5*(xe+new)
    return x3, xe


def _dxHe(z, xH, xHe, Tm, Hz, nH, xe, fHe, b_He=None, heflag=6):
    """He II's own right-hand side: the singlet chain, the hydrogen-continuum opacity on the 2^1P
    line, and the 2^3P triplet.  `xHe` and the return are per `n_H`.

    ⛭ *`heflag` is RECFAST's own `Heswitch`, and it is here so that the CHANNEL SET is a measurable
    of this module and not of a copy of it: `0` is the prescribed singlet chain on the plain Sobolev
    escape, `2` adds the hydrogen-continuum opacity on the 2¹P line, `6` adds the 2³P triplet with
    its own continuum.  The landed chain is `6`, which is CAMB's own default.*"""
    hc = _he_consts()
    cl = hc['cl']
    Rd = alpha_He_s(Tm)
    CRT = (m_e*k_B*Tm/(2*np.pi*hbar**2))**1.5
    Ru = 4.0*Rd*CRT*np.exp(-hc['CDB_He']/Tm)
    neutral = max(fHe - xHe, 0.0)
    qb = RECFAST_FUDGE_HE if b_He is None else b_He
    m_He = m_H_in_force()*he_h_mass_ratio()
    flag = 0 if (xHe < 5e-9 or xHe > 0.98*fHe or neutral <= 0.0) else heflag
    if flag == 0:
        K_He, HeB = hc['CK_He']/Hz, 1.0
    else:
        HeB = np.exp(hc['Bfact']/Tm)
        tau_s = A2P_s*hc['CK_He']*3.0*nH*neutral/Hz
        pHe_s = (1.0-np.exp(-tau_s))/tau_s if tau_s > 1e-12 else 1.0
        K_He = 1.0/(A2P_s*pHe_s*3.0*nH*neutral)
        if flag >= 2 and (1.0-xH) > 1e-12:
            dop = 2.0*k_B*Tm/(m_He*cl*cl)
            dop = cl*L_He_2p*np.sqrt(dop)
            g2Ps = (3.0*A2P_s*neutral*cl*cl
                    / (np.sqrt(np.pi)*sigma_He_2Ps*8.0*np.pi*dop*(1.0-xH))/((cl*L_He_2p)**2))
            AHcon = A2P_s/(1.0+0.36*g2Ps**qb)
            K_He = 1.0/((A2P_s*pHe_s+AHcon)*3.0*nH*neutral)
    CHe = (1.0+K_He*Lambda_He*nH*neutral*HeB)/(1.0+K_He*(Lambda_He+Ru)*nH*neutral*HeB)
    dxHe = (xHe*xe*nH*Rd - Ru*neutral*np.exp(-hc['CL_He']/Tm))*CHe/(Hz*(1+z))
    if flag >= 3 and neutral > 0.0 and xHe < 0.99999*fHe:
        Rdt = alpha_He_t(Tm)
        Rut = Rdt*(4.0/3.0)*CRT*np.exp(-hc['CL_He2St_ion']/Tm)
        tau_t = A2P_t*nH*neutral*3.0/(8.0*np.pi*Hz*L_He_2Pt**3)
        pHe_t = (1.0-np.exp(-tau_t))/tau_t if tau_t > 1e-12 else 1.0
        if flag >= 5 and (1.0-xH) > 1e-12:
            dop = 2.0*k_B*Tm/(m_He*cl*cl)
            dop = cl*L_He_2Pt*np.sqrt(dop)
            g2Pt = (3.0*A2P_t*neutral*cl*cl
                    / (np.sqrt(np.pi)*sigma_He_2Pt*8.0*np.pi*dop*(1.0-xH))/((cl*L_He_2Pt)**2))
            CfHe_t = (A2P_t*pHe_t + A2P_t/(1.0+0.66*g2Pt**0.9)/3.0)*np.exp(-hc['CL_PSt']/Tm)
        else:
            CfHe_t = A2P_t*pHe_t*np.exp(-hc['CL_PSt']/Tm)
        CfHe_t = CfHe_t/(Rut+CfHe_t)
        dxHe += (xHe*xe*nH*Rdt
                 - neutral*3.0*Rut*np.exp(-hc['CL_He_2St']/Tm))*CfHe_t/(Hz*(1+z))
    return dxHe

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


def xe_history(Hub_SI, ombh2, Yp, z_hi=3000.0, z_lo=100.0, n=4000, full=False,
               he_flag=6, he_fudge=None):
    """Peebles three-level atom.  Hub_SI(z) returns H in s^-1.  Returns (z, x_e) descending in z.

    ⛭ *At r7996 the terms `r7990` compared against RECFAST's are carried here, each behind its own
    switch; with all of them off this is the pre-change solver statement for statement.  The
    returned first column is the HYDROGEN fraction, as it always was; `xe_total` adds helium's
    electrons for the opacity, which is a different object and stays a different object.*

    ⛭⛭ *At `r8000` the NINTH part is on: with `HEEVOLVE` the system carries He II as its own
    component, evolved from `Z_HE_SWITCH` on the joint Saha state of both stages, and He III stays
    Saha on the self-consistent `x_e` throughout.  `full=True` returns
    `(z, x_H, x_HeII, x_HeIII, T_m)`, every helium column per `n_H`; the two-column default is
    unchanged, which is what every existing reader gets.*"""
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

    def _dx(z, xe, T, xe_free=None):
        """the hydrogen equation's right-hand side at (z, x_H, T_m).

        ⛭ *`xe_free` is the SOLVED free-electron total, passed only by the `HEEVOLVE` branch, where
        helium's electrons are a solved state and not a function of `(z, x_H)`.  ⛔ Left `None` the
        body is the pre-change one, statement for statement.*"""
        nH = nH0*(1+z)**3; H = Hub_SI(z)
        aB = _alpha_B_v15(T) if RECALPHA else _alpha_B_simple(T)
        bB = aB * (m_e*k_B*T/(2*np.pi*hbar**2))**1.5 * np.exp(-b2/(k_B*T))
        K  = lam_a**3/(8*np.pi*H) * _k_gauss(z)         # Lyman-alpha escape, m^3 s
        C  = (1.0 + K*Lam2s*nH*(1-xe)) / (1.0 + K*(Lam2s+bB)*nH*(1-xe))
        #: ⛔ the OFF end keeps the file's own `xe**2`, statement for statement; the ON end is the
        #:   SAME product with helium's electrons in the free-electron factor and hydrogen alone in
        #:   the recombining one, which is the asymmetry `r7990` found and RECFAST carries.
        if xe_free is not None:
            rec = aB*nH*xe_free*xe
        else:
            rec = (aB*nH*(xe + fHe*_x_heii(z, xe))*xe) if RECNE else (aB*nH*xe**2)
        return C*(rec - bB*(1-xe)*np.exp(-e_lya/(k_B*T))) / (H*(1+z))

    zs = np.linspace(z_hi, z_lo, n)

    #: ⛭⛭ **THE NINTH PART.**  He II is its own component from `Z_HE_SWITCH` down, started on the
    #: joint Saha state of both stages; above that point helium is that same joint Saha, which is
    #: where it is in equilibrium anyway.  The dimension is one greater than the branch below it --
    #: two with `RECTM` off, three with it on -- and that is part of what `r8000` gates.
    if HEEVOLVE:
        z_start = min(z_hi, Z_HE_SWITCH)
        xH0, _f1, f2_0, _f3_0, _xe0 = _saha_joint(z_start, nH0, Yp)
        y0 = [xH0, fHe*f2_0] + ([T0*(1+z_start)] if RECTM else [])

        def rhs_he(z, y):
            xH = min(max(y[0], 1e-12), 1.0)
            xHe = min(max(y[1], 0.0), fHe)
            Tr = T0*(1+z)
            Tm = (min(max(y[2], 1.0), 1e6) if RECTM else Tr)
            H = Hub_SI(z); nH = nH0*(1+z)**3
            _x3, xe = _he3_of(z, xH, xHe, nH0, Yp)
            out = [_dx(z, xH, Tm, xe_free=xe),
                   _dxHe(z, xH, xHe, Tm, H, nH, xe, fHe, b_He=he_fudge, heflag=he_flag)]
            if RECTM:
                out.append(2.0*Tm/(1+z)
                           + _COMPTON_CT*Tr**4*xe/(1.0+xe+fHe)*(Tm-Tr)/(H*(1+z)))
            return out

        zs_ev = zs[zs <= z_start]
        if zs_ev.size:
            sv = solve_ivp(rhs_he, (z_start, zs_ev[-1]), y0, t_eval=zs_ev,
                           rtol=1e-11, atol=1e-15, method='Radau')
            z_ev = sv.t
            xH_ev = np.clip(sv.y[0], 1e-12, 1.0)
            xHe_ev = np.clip(sv.y[1], 0.0, fHe)
            Tm_ev = sv.y[2] if RECTM else T0*(1+z_ev)
            #: ⛭ the component the solve carries is helium that has lost AT LEAST one electron;
            #: He III is the part of it Saha puts in the second stage, so free He II is the
            #: difference and the electron sum counts the second stage twice.
            x3_ev = np.array([_he3_of(zz, xx, xx2, nH0, Yp)[0]
                              for zz, xx, xx2 in zip(z_ev, xH_ev, xHe_ev)])
            x2_ev = xHe_ev - x3_ev
        else:
            z_ev = np.array([])
            xH_ev = x2_ev = x3_ev = Tm_ev = np.array([])
        zs_hi = zs[zs > z_start]
        if zs_hi.size:
            #: above the switch BOTH stages come straight from the joint solve, which is where
            #: helium is in equilibrium -- `f2` is He II and `f3` He III, neither derived from the
            #: other
            _sa = np.array([_saha_joint(zz, nH0, Yp) for zz in zs_hi])
            xH_hi, x2_hi, x3_hi = _sa[:, 0], fHe*_sa[:, 2], fHe*_sa[:, 3]
            Tm_hi = T0*(1+zs_hi)
        else:
            xH_hi = x2_hi = x3_hi = Tm_hi = np.array([])
        zg = np.concatenate([zs_hi, z_ev])
        xHg = np.concatenate([xH_hi, xH_ev])
        x2g = np.concatenate([x2_hi, x2_ev])
        x3g = np.concatenate([x3_hi, x3_ev])
        Tmg = np.concatenate([Tm_hi, Tm_ev])
        _HE_TRACK.update(key=(nH0, Yp), z=zg, xHeII=x2g, xHeIII=x3g)
        if full:
            return zg, xHg, x2g, x3g, Tmg
        return zg, xHg

    #: ⛔ **THE SYSTEM'S DIMENSION IS PART OF THE OFF END.**  `solve_ivp`'s error norm is taken over
    #:   every component, so carrying a constant second component would move the first one in the
    #:   last bits.  With `RECTM` off the solve is the ONE-dimensional system the file had.
    if not RECTM:
        def rhs(z, y):
            xe = min(max(y[0], 1e-12), 1.0)
            return [_dx(z, xe, T0*(1+z))]
        s = solve_ivp(rhs, (z_hi, z_lo), [saha(z_hi)], t_eval=zs,
                      rtol=1e-8, atol=1e-12, method='Radau')
        if full:
            _xh = np.clip(s.y[0], 1e-12, 1.0)
            _x2 = np.array([f_He(Yp)*_x_heii(zz, xx) for zz, xx in zip(s.t, _xh)])
            return s.t, _xh, _x2, np.zeros_like(_x2), T0*(1+s.t)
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
    if full:
        _xh = np.clip(s.y[0], 1e-12, 1.0)
        _x2 = np.array([f_He(Yp)*_x_heii(zz, xx) for zz, xx in zip(s.t, _xh)])
        return s.t, _xh, _x2, np.zeros_like(_x2), s.y[1]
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
    Rb_rec_l = rb_rec_of(ombh2_l, z_rec)
    rD_l = r_D(Hl, ombh2_l, Yp_l, z_rec, Rb_rec_l, "LambdaCDM control")
    DM_l = quad(lambda z: c_km/Hl(z), 0, z_rec, limit=300)[0]
    print(f"      -> l_D = D_M/r_D = {DM_l/rD_l:.0f}     (standard LambdaCDM value ~1350;"
          f" D_M={DM_l:.0f} Mpc)")

    # ---------- CR: the LEAF rate ----------
    print()
    H0_cr, x0, ombh2_cr, Yp_cr, z_rec_cr = 69.316, 1.6648, 0.02218, 0.2470, 1092.0
    Om_cr = 2/(x0**3+2); Or_cr = 4.15e-5/(H0_cr/100)**2; OL_cr = 1-Om_cr
    Hleaf = lambda z: H0_cr*np.sqrt(Or_cr*(1+z)**4 + Om_cr*(1+z)**3 + OL_cr)   # CONTENT-CARRYING
    Rb_rec_c = rb_rec_of(ombh2_cr, z_rec_cr)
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
