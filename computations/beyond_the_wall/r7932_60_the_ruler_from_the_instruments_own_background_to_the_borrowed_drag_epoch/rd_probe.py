#!/usr/bin/env python3
"""ONE background, ONE ruler -- read out of the instrument itself, one process per point.

The environment is read at IMPORT time by `ACOUSTIC_two_arm.py`, so one process holds exactly one
background; the driver spawns this file once per `(Σ, H0, Ω_m, ω_b)`.  ⛭ `r7920`'s pattern.

⛔ **THE INTEGRAND IS THE INSTRUMENT's OWN, UNCHANGED.**  `rs_from` integrates
`C / (a² H(a) √(3(1 + RB_REC·a/A_REC)))` on the clock its own switches select, from the lower limit
its own `R_S` uses, to `A_REC`.  This file integrates THE SAME EXPRESSION to a different upper
limit.  The binding check it prints is the whole point: to `A_REC` it must reproduce the module's
own `R_S` to round-off, or what it computes is a second ruler wearing the first one's name.

⛔ **AND THE ENDPOINT IS BORROWED, WHICH IS DECLARED AND NOT HIDDEN.**  This instrument carries no
drag epoch -- `model3.py`'s own `RDFIX` note says so -- so `z_drag` comes from Eisenstein & Hu
(1998), ApJ 496, 605, equation (4).  The integrand is the instrument's; the endpoint is theirs.
"""
import importlib.util
import json
import os
import sys

import numpy as np
from scipy.integrate import quad

HERE = os.path.dirname(os.path.abspath(__file__))
INSTRUMENT = os.path.join(os.path.dirname(HERE), 'ACOUSTIC_two_arm.py')

_spec = importlib.util.spec_from_file_location('_acoustic_rd', INSTRUMENT)
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)


def z_drag_eh98(omega_m, omega_b):
    """Eisenstein & Hu (1998), ApJ 496, 605, eq. (4) -- the drag redshift, BORROWED

    `z_d = 1291 ω_m^0.251 / (1 + 0.659 ω_m^0.828) · [1 + b1 ω_b^b2]`, with
    `b1 = 0.313 ω_m^(-0.419) [1 + 0.607 ω_m^0.674]` and `b2 = 0.238 ω_m^0.223`.
    ⚠ A fitting formula to a recombination calculation this instrument does not do.
    """
    b1 = 0.313 * omega_m ** -0.419 * (1.0 + 0.607 * omega_m ** 0.674)
    b2 = 0.238 * omega_m ** 0.223
    return (1291.0 * omega_m ** 0.251 / (1.0 + 0.659 * omega_m ** 0.828)
            * (1.0 + b1 * omega_b ** b2))


#: ⛭ THE CLOCK IS THE INSTRUMENT'S CHOICE, NOT THIS FILE'S -- the same conditional `rs_from` makes.
_H = M.Hleaf if M.LEAFSCALES else M.Hgeom
#: ⛭ AND THE LOWER LIMIT IS THE ONE THE MODULE'S OWN `R_S` USED, read off its own switch.
_Z_LO = (M.Z_START if getattr(M, '_rsfrom', 'zero') == 'start' else 1e8)
_A_LO = 1.0 / (1.0 + _Z_LO)


def rs_to(a_up):
    """the instrument's own sound-horizon integrand, to an upper limit this file chooses"""
    return quad(lambda a: M.C / (a ** 2 * _H(a) * np.sqrt(3 * (1 + M.RB_REC * a / M.A_REC))),
                _A_LO, float(a_up), limit=250)[0]


_h = float(M.H0) / 100.0
_om_phys = float(M.OM) * _h ** 2
_ob_phys = float(M.OMBH2)
_zd = z_drag_eh98(_om_phys, _ob_phys)
_ad = 1.0 / (1.0 + _zd)

out = {
    'env': {k: os.environ.get(k) for k in ('ARM', 'MNU', 'NUFD', 'BVEL', 'NUPERT', 'NUHIER',
                                           'LH0', 'LOM', 'WBH2')},
    'nu_on': bool(getattr(M, '_NU_ON', False)),
    'H0': float(M.H0), 'OM': float(M.OM), 'OR': float(M.OR), 'OL': float(M.OL),
    'OMBH2': _ob_phys, 'MNU': float(M.MNU), 'FNU': float(M.FNU),
    'omega_m': _om_phys, 'omega_b': _ob_phys,
    'z_rec': float(M.Z_REC), 'a_rec': float(M.A_REC),
    'rb_rec': float(M.RB_REC),
    'leafscales': bool(M.LEAFSCALES), 'leafgeom': bool(M.LEAFGEOM),
    'rsfrom': str(getattr(M, '_rsfrom', 'zero')), 'z_lo': float(_Z_LO),
    # ── the instrument's own ruler, and this file's reproduction of it: the binding check
    'R_S_module': float(M.R_S),
    'R_S_here': float(rs_to(M.A_REC)),
    # ── and the one the order asks for
    'z_drag': float(_zd), 'a_drag': _ad,
    'r_d': float(rs_to(_ad)),
}
print('__RD_JSON__' + json.dumps(out))
sys.exit(0)
