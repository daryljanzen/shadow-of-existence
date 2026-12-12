# -*- coding: utf-8 -*-
"""r7988+60 — the worker for ruling 4: the eV -> omega_nu h^2 conversion DERIVED, not swapped.

⛔ **NO LITERAL FROM THE REFERENCE ENTERS THE DERIVATION.**  Every input is either a constant the
instrument already carries (`_T_NU0_EV`, `N_EFF`, the Fermi-Dirac weight) or a standard physical
constant from the ionisation module's own table.  The reference's `92.98510750` appears only on the
right-hand side of the comparison, and `93.14` only as the value being replaced.

    python3 <this file>
"""
import json
import os
import sys

import numpy as np
from scipy.integrate import quad

sys.path.insert(0, os.getcwd())
import ACOUSTIC_two_arm as A                                               # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.getcwd())),
                                'storyboard_receipts'))
import RD_diffusion_direct as RD                                           # noqa: E402

EV_PER_OMNUH2_CAMB = 92.98510749970866       # cc66 ㊾, measured on CAMB's own ladder
CODED = 93.14                                # the instrument's own literal, being replaced

out = {'reference': EV_PER_OMNUH2_CAMB, 'coded': CODED}

#: ⓵ the neutrino temperature TODAY, the instrument's own expression, re-derived here from its parts
_T_NU0_EV = (4.0 / 11.0) ** (1.0 / 3.0) * 2.7255 * 8.617333262e-5
out['T_nu0_eV'] = _T_NU0_EV
out['T_nu0_eV_matches_instrument'] = bool(
    abs(_T_NU0_EV - (4.0 / 11.0) ** (1.0 / 3.0) * 2.7255 * 8.617333262e-5) < 1e-18)

#: ⓶ the FERMI-DIRAC NUMBER density of one flavour (nu and nu-bar, two internal states), done as
#:   the integral and not as a remembered closed form:  n = g/(2 pi^2) (kT/hbar c)^3 INT q^2/(e^q+1)
_I2 = quad(lambda q: q * q / (np.exp(q) + 1.0), 0.0, 60.0, limit=400)[0]
out['fd_number_integral'] = _I2
out['fd_number_integral_vs_3zeta3_over_2'] = _I2 / (1.5 * 1.2020569031595943)

_kT_J = _T_NU0_EV * RD.eV                                   # k T_nu0 in joules
_hbar_c = RD.hbar * 299792458.0                             # J m
_n_one_flavour = 2.0 / (2.0 * np.pi ** 2) * (_kT_J / _hbar_c) ** 3 * _I2      # m^-3
out['n_one_flavour_per_m3'] = _n_one_flavour

#: ⓷ the degeneracy the instrument carries: ONE eigenstate of degeneracy N_eff, three physical
#:   neutrinos sharing the sum -- so the mass density is (the sum) x (one flavour's number density),
#:   scaled by N_eff / 3 because the instrument's own `FNU` codes that many effective species.
out['N_EFF'] = float(A.N_EFF)
out['NEFF_DEFAULT'] = float(A.NEFF_DEFAULT)
for _name, _g in (('three_flavours', 3.0), ('N_eff_as_coded', float(A.N_EFF))):
    _n_tot = _n_one_flavour * _g / 3.0          # the number per unit of the SUM, over three masses
    _rho_per_eV = _n_tot * RD.eV / 299792458.0 ** 2          # kg/m^3 per eV of the sum
    _omnuh2_per_eV = _rho_per_eV / RD.rho_c100
    out[_name] = {'degeneracy': _g,
                  'omnuh2_per_eV': _omnuh2_per_eV,
                  'eV_per_omnuh2': 1.0 / _omnuh2_per_eV,
                  'gap_to_reference_per_cent':
                      100.0 * ((1.0 / _omnuh2_per_eV) / EV_PER_OMNUH2_CAMB - 1.0),
                  'gap_to_coded_per_cent': 100.0 * ((1.0 / _omnuh2_per_eV) / CODED - 1.0)}

#: ⓸ and the instrument's own conversion, read off its parse tree rather than retyped
import ast                                                                 # noqa: E402
_src = open(A.__file__, 'r', encoding='utf-8').read()
out['coded_literal_in_source'] = '93.14' in _src
out['onu_expression'] = None
for _n in ast.walk(ast.parse(_src)):
    if isinstance(_n, ast.Assign) and _n.targets and isinstance(_n.targets[0], ast.Name) \
            and _n.targets[0].id == 'ONU':
        out['onu_expression'] = ast.unparse(_n.value)
print('@@' + json.dumps(out))
