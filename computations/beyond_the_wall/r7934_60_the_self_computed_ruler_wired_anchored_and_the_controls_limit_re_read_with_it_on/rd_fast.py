# -*- coding: utf-8 -*-
"""r7934+60 — THE CHEAP RULER: THE INSTRUMENT's OWN INTEGRAL, WITH ONE SHAPE INTERPOLATED.

⛔ **NOT A SURROGATE IN ANYTHING THE LIMIT SCANS.**  The sound-horizon integrand needs the rate and
the baryon loading, and both are closed form in `(H0, Ω_m, ω_b, Σ)` once `NUF_of` is known — and
that shape depends on the species' mass alone.  So `NUF_of` is tabulated once per node from the
instrument itself (`nuf_probe.py`) and everything else is rebuilt from the instrument's **own
expressions**, branch for branch.

The three controls `PREDICTION.md` registered are run by `wire_check.py`, and nothing may read a
limit off this module until they hold.
"""
import json
import os
import subprocess
import sys

import numpy as np
from scipy.integrate import quad
from scipy.interpolate import CubicSpline

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.join(HERE, 'nuf_probe.py')
#: Eisenstein & Hu (1998), ApJ 496, 605, eq. (4) -- BORROWED, as `r7932` declared it
EH_B1 = (0.313, -0.419, 0.607, 0.674)
EH_B2 = (0.238, 0.223)
#: the anchor `69` ruled at `r7933`: the reference's drag ruler at the control's own point
REF_RD_AT_CONTROL = 145.808


def z_drag_eh98(omega_m, omega_b):
    b1 = EH_B1[0] * omega_m ** EH_B1[1] * (1.0 + EH_B1[2] * omega_m ** EH_B1[3])
    b2 = EH_B2[0] * omega_m ** EH_B2[1]
    return (1291.0 * omega_m ** 0.251 / (1.0 + 0.659 * omega_m ** 0.828)
            * (1.0 + b1 * omega_b ** b2))


def tabulate(mnu, point, switches=None):
    """one instrument import for this node: the mass-dependent shape and the scalars"""
    env = dict(os.environ, ARM='lcdm', MNU=repr(float(mnu)))
    for k in ('NUFD', 'BVEL', 'NUPERT', 'NUHIER'):
        env.pop(k, None)
    env.update(switches or {'NUFD': '1', 'BVEL': '1'})
    env.update(point)
    p = subprocess.run((sys.executable, PROBE), cwd=HERE, env=env,
                       capture_output=True, text=True, timeout=3600)
    for line in p.stdout.splitlines():
        if line.startswith('__NUF_JSON__'):
            return json.loads(line[len('__NUF_JSON__'):])
    raise SystemExit('  ⛔ the shape probe printed no record at MNU=%s\n%s' % (mnu, p.stderr[-2000:]))


class Ruler(object):
    """the instrument's sound-horizon integral, evaluable at any `(H0, Ω_m, ω_b)` on this node

    ⛭ Every expression below is the instrument's own, branch for branch -- including the one that
    looks redundant: at zero mass the instrument does NOT take its Fermi-Dirac branch with the
    shape equal to one, it takes the landed expression, and *splitting a sum and adding it back is
    not the identity in floating point*.  That is the instrument's own note and it is obeyed here,
    which is what lets the control reproduce `R_S` to round-off rather than to a few last bits.
    """

    def __init__(self, tab):
        self.t = tab
        self.nu_on = bool(tab['nu_on'])
        self.fnu = float(tab['FNU'])
        self.mnu = float(tab['MNU'])
        self.a_rec = float(tab['A_REC'])
        self.z_rec = float(tab['Z_REC'])
        self.c = float(tab['C'])
        self.rad_in_rate = bool(tab['RAD_IN_RATE'])
        self.rsfrom = str(tab['rsfrom'])
        self.z_start = tab['Z_START']
        lna = np.linspace(float(tab['lna_lo']), float(tab['lna_hi']), int(tab['n_lna']))
        self._nuf = CubicSpline(lna, np.asarray(tab['nuf'], float))
        self._lna_lo, self._lna_hi = lna[0], lna[-1]

    # ── the instrument's own closed forms ───────────────────────────────────────────────────────
    def _budget(self, H0, OM, WB):
        h = H0 / 100.0
        OR = 4.15e-5 / h ** 2
        OL = 1.0 - OM
        ONU_EARLY = (self.mnu / 93.14 / h ** 2) if self.nu_on else 0.0
        RB_REC = 31500.0 * WB / (2.7255 / 2.7) ** 4 / (1.0 + self.z_rec)
        return OR, OL, ONU_EARLY, RB_REC

    def H(self, a, H0, OM, WB):
        OR, OL, ONU_EARLY, _ = self._budget(H0, OM, WB)
        a = np.asarray(a, float)
        if self.nu_on:
            onu = self.fnu * OR / a ** 4 * self._nuf(np.log(a))
            t = (OM - ONU_EARLY) / a ** 3 + OL
            t = t + (1.0 - self.fnu) * OR / a ** 4 + onu if self.rad_in_rate \
                else t + onu - self.fnu * OR / a ** 4
            return H0 * np.sqrt(t)
        t = OM / a ** 3 + OL
        if self.rad_in_rate:
            t = t + OR / a ** 4
        return H0 * np.sqrt(t)

    def _a_lo(self):
        z = self.z_start if self.rsfrom == 'start' else 1e8
        return 1.0 / (1.0 + float(z))

    def rs_to(self, a_up, H0, OM, WB):
        _, _, _, RB = self._budget(H0, OM, WB)
        f = lambda a: (self.c / (a ** 2 * self.H(a, H0, OM, WB)
                                 * np.sqrt(3 * (1 + RB * a / self.a_rec))))
        return float(quad(f, self._a_lo(), float(a_up), limit=250)[0])

    # ── the two rulers ──────────────────────────────────────────────────────────────────────────
    def r_s(self, H0, OM, WB):
        return self.rs_to(self.a_rec, H0, OM, WB)

    def z_drag(self, H0, OM, WB):
        return z_drag_eh98(OM * (H0 / 100.0) ** 2, WB)

    def r_d(self, H0, OM, WB):
        return self.rs_to(1.0 / (1.0 + self.z_drag(H0, OM, WB)), H0, OM, WB)
