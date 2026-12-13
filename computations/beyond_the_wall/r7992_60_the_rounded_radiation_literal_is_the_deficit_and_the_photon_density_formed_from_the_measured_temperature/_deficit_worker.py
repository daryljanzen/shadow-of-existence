# -*- coding: utf-8 -*-
"""r7992+60 — the worker for item ①'s Ⓐ, Ⓑ and Ⓒ: which radiation component is short.

⛔ **IT DOES NOT EDIT THE INSTRUMENT.**  It imports the live background, reads the three densities
the background actually carries, and compares each against the construction from the measured
photon temperature.  The `H(z)` leg is measured against the reference's expansion rate RECOVERED
from cc66's banked conformal time — the same derivative `r7990` used, with the same smoothness
check — because no seat has banked the reference's `rho_gamma` and `rho_nu` themselves.

⛭ **THE CONSTRUCTION, stated before it is used.**  `rho_gamma = a_rad T^4 / c^2` with
`a_rad = pi^2 k_B^4 / (15 hbar^3 c^3)`; `rho_c,100 = 3 H_100^2 / (8 pi G)` with
`H_100 = 1e5 / Mpc_m`; and `omega_nu = N_eff * (7/8) * (4/11)^(4/3) * omega_gamma`.  Nothing here
is a remembered coefficient: `2.47282e-5` appears ONCE, as the standard value `Ⓑ⑤` checks the
construction against, and never as an input.

    python3 <this file>          # prints '@@' + one JSON object
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.getcwd())
sys.path.insert(0, os.path.join(os.path.dirname(os.getcwd()), '..', 'storyboard_receipts'))
import ACOUSTIC_two_arm as A                                               # noqa: E402
import RD_diffusion_direct as RD                                           # noqa: E402

import glob                                                               # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
CC66 = glob.glob(os.path.join(BW, 'r7987_cc66_*'))[0]

#: the one remembered number in this file, and it is a TARGET and not an input: the standard
#: `Omega_gamma h^2` at `T_CMB = 2.7255 K`, which `Ⓑ⑤` checks the construction against.
OMEGA_GAMMA_H2_STANDARD = 2.47282e-5

T_CMB = 2.7255                       # K, the measured photon temperature (Fixsen 2009)
G_NEWTON = 6.67430e-11               # m^3 kg^-1 s^-2, CODATA 2018
C_SI = A.C * 1.0e3                   # m/s, from the instrument's own `C`
NU_PER_PHOTON = 7.0 / 8.0 * (4.0 / 11.0) ** (4.0 / 3.0)
FNU_CONST_IN_FILE = 0.22710731766    # what the file codes for the same quantity

# ---- the construction -----------------------------------------------------------------------
A_RAD = np.pi ** 2 * RD.k_B ** 4 / (15.0 * RD.hbar ** 3 * C_SI ** 3)
RHO_GAMMA = A_RAD * T_CMB ** 4 / C_SI ** 2                 # kg/m^3 today
H_100 = 1.0e5 / RD.Mpc_m                                   # s^-1
RHO_C100 = 3.0 * H_100 ** 2 / (8.0 * np.pi * G_NEWTON)     # kg/m^3 at h = 1
OG_H2 = RHO_GAMMA / RHO_C100                               # omega_gamma

# ---- what the background carries ------------------------------------------------------------
H0, OM, OL = float(A.H0), float(A.OM), float(A.OL)
h = H0 / 100.0
OR_FILE, FNU_FILE, N_EFF = float(A.OR), float(A.FNU), float(A.N_EFF)
OG_FILE_H2 = (1.0 - FNU_FILE) * OR_FILE * h ** 2
ONU_FILE_H2 = FNU_FILE * OR_FILE * h ** 2
OR_FILE_H2 = OR_FILE * h ** 2

ONU_H2 = NU_PER_PHOTON * N_EFF * OG_H2
OR_H2 = OG_H2 + ONU_H2

# ---- Ⓐ② the DNEFF block holds the photon share: read it by re-forming the pre-DNEFF split ----
#: ⌗ `FNU = 0.4052` is the file's literal before the block runs, and `0.22710731766` is the
#:   constant the block divides by.  The photon share the block preserves is `(1 - 0.4052) * OR0`,
#:   so recovering `OR0` from today's `OR` and comparing the two photon shares reads the block's
#:   invariant off the numbers rather than off the text.
_FNU0 = 0.4052
_N0_FILE = _FNU0 / (1.0 - _FNU0) / FNU_CONST_IN_FILE
_OR0 = 4.15e-5 / h ** 2
_OG0 = (1.0 - _FNU0) * _OR0
PHOTON_SHARE_HELD = abs(OG_FILE_H2 / (_OG0 * h ** 2) - 1.0)

# ---- Ⓒ the reference's H(z), recovered from cc66's banked conformal time --------------------
_H = np.load(os.path.join(CC66, 'history.npz'), allow_pickle=True)
_CZ = np.asarray(_H['z'], float)
_ord = np.argsort(_CZ)
CZ = _CZ[_ord]
CETA = np.asarray(_H['eta'], float)[_ord]
CAMB_ASCENDS = bool(np.all(np.diff(CZ) > 0))
HCAMB_invMpc = -1.0 / np.gradient(CETA, CZ)
#: the derivative's own smoothness, on every fifth node, over the window the three redshifts sit in
_m5 = (CZ[::5] >= 200) & (CZ[::5] <= 1500)
STENCIL = float(np.max(np.abs(((-1.0 / np.gradient(CETA[::5], CZ[::5]))
                               / np.interp(CZ[::5], CZ, HCAMB_invMpc) - 1.0)[_m5])))


def _H_inst(z):
    """the instrument's H in km/s/Mpc, on the rate the geometry is built on"""
    return float(A.Hgeom(1.0 / (1.0 + z)))


def _H_camb(z):
    return float(np.interp(z, CZ, HCAMB_invMpc)) * A.C


def _f_r(z):
    """the radiation share of the instrument's OWN total at z"""
    a = 1.0 / (1.0 + z)
    rad = OR_FILE / a ** 4
    return float(rad / (OM / a ** 3 + OL + rad))


ZS = [200.0, 1090.0, 1500.0]
DRHO_R = OR_FILE_H2 / OR_H2 - 1.0            # the fractional radiation deficit, one number
rows = []
for z in ZS:
    hi, hc = _H_inst(z), _H_camb(z)
    meas = hi / hc - 1.0
    fr = _f_r(z)
    pred = 0.5 * fr * DRHO_R
    rows.append({'z': z, 'H_instrument_km_s_Mpc': hi, 'H_reference_km_s_Mpc': hc,
                 'measured_dH_over_H': meas, 'radiation_share_f_r': fr,
                 'predicted_dH_over_H': pred,
                 'miss_as_fraction_of_measured': abs(pred / meas - 1.0) if meas else None})

out = {
    'item': 'r7992 ① Ⓐ Ⓑ Ⓒ — which radiation component is short',
    'arm': os.environ.get('ARM', 'lcdm'),
    'construction': {
        'T_CMB_K': T_CMB, 'G_newton': G_NEWTON, 'c_m_s': C_SI,
        'a_rad_J_m3_K4': A_RAD, 'rho_gamma_kg_m3': RHO_GAMMA,
        'H_100_per_s': H_100, 'rho_c100_kg_m3': RHO_C100,
        'omega_gamma': OG_H2, 'omega_gamma_standard': OMEGA_GAMMA_H2_STANDARD,
        'omega_gamma_vs_standard': OG_H2 / OMEGA_GAMMA_H2_STANDARD - 1.0,
        'nu_per_photon_exact': NU_PER_PHOTON,
        'nu_per_photon_in_file': FNU_CONST_IN_FILE,
        'nu_per_photon_relative_error': FNU_CONST_IN_FILE / NU_PER_PHOTON - 1.0,
        'omega_nu_at_N_eff': ONU_H2, 'omega_r_target': OR_H2},
    'background': {
        'H0': H0, 'OM': OM, 'OL': OL, 'FNU': FNU_FILE, 'N_eff': N_EFF,
        'Omega_r': OR_FILE, 'omega_r': OR_FILE_H2,
        'omega_gamma': OG_FILE_H2, 'omega_nu': ONU_FILE_H2,
        'FNU_literal_before_DNEFF': _FNU0,
        'N_eff_the_literal_codes': _N0_FILE,
        'omega_r_before_DNEFF': _OR0 * h ** 2,
        'photon_share_held_by_DNEFF_rel': PHOTON_SHARE_HELD},
    'deficits': {
        'photon_rel': OG_FILE_H2 / OG_H2 - 1.0,
        'neutrino_rel': ONU_FILE_H2 / ONU_H2 - 1.0,
        'total_rel': DRHO_R,
        'photon_minus_neutrino_rel': abs((OG_FILE_H2 / OG_H2) - (ONU_FILE_H2 / ONU_H2)),
        'total_minus_photon_rel': abs((OR_FILE_H2 / OR_H2) - (OG_FILE_H2 / OG_H2)),
        'N_eff_vs_3044': N_EFF - 3.044},
    'hubble': {'camb_grid_ascends': CAMB_ASCENDS, 'stencil_check': STENCIL, 'rows': rows},
}
print('@@' + json.dumps(out))
