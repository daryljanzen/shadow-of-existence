#!/usr/bin/env python3
"""** THE SIX-PARAMETER SCORE: 555 CMB BINS, NINE LENSING BANDPOWERS, AND `tau`. **

Order `r7845` ②-③.  `r7844`'s five-parameter model is reused WHOLE for the CMB half -- same bins,
same covariance, same analytic amplitude -- and two things are added: the nine banked lensing
bandpowers, scored with no amplitude fitted to them, and `tau`, which is what the lensing term makes
reachable.

    x = [H0, OM, WB, NS  (grid-step offsets),  Sum (eV),  tau]

** THE AMPLITUDE, WHICH IS THE WHOLE MECHANISM. **  Every mode of the instrument's solve starts at
`Phi = -1`, so the CMB spectra and the lensing potential share one primordial normalisation.  The
CMB fit determines `AMP * exp(-2 tau)` -- it is solved in closed form at each point, exactly as
`r7844` did -- and the lensing prediction is that same number times `exp(+2 tau) / T_CMB^2`.  So
nothing is fitted to the lensing data, and `tau` cannot cancel.  `r7846` measured the reach this
buys: `chi^2` moves by `355` across `tau = 0.02`-`0.20` where `r7844` measured `1.1e-12` without it.

⚠ ** THE ONE APPROXIMATION IN THE LENSING INTERPOLATION, NAMED. **  The `phi-phi` grid has its eight
sums at the arm's centre and its eight parameter directions at `Sum = 0`, so the parameter response
is carried as `Sum`-INDEPENDENT: `shape(x4, Sum) = base(Sum) * [1 + g.x + h.x^2/2]`.  The CMB half
does better than this -- `r7844`'s model takes its derivatives at every sum -- and the lensing half
cannot without eight more spectra per arm per sum.  *It is a separable approximation, it is stated
here rather than left for a reader to infer from the file layout, and the receipt reports it as a
limitation and not as a detail.*

⚠ ** AND THE SHAPE SYSTEMATIC THIS TERM CARRIES. **  Scored against the nine bandpowers with one
best-fit normalisation, this instrument's `phi-phi` gives `chi^2/dof = 2.048681`, and the
normalisation the nine bandpowers imply ONE AT A TIME -- `data_i / shape_i`, which would agree up to
noise if the shape were right -- spreads by `35.0760` per cent across `L = 28` to `377` on the bank
the limit reads.  That is a SHAPE systematic, not an amplitude one, and an amplitude fitted to the
bandpowers cannot remove it; it is a `35` per cent error on a signal of about `5` per cent.
⛔ *Corrected at `r7938` on order `r7937` ④.  This sentence used to state a MONOTONE `49.8` per cent
drift.  `r7936` measured the quantity those words describe: it is `+26.0313` per cent end to end on
`r7846`'s own default grid and `-14.3511` per cent on the bank the limit reads, and it is NOT
monotone on either -- while nothing committed anywhere in the tree ever computed the `49.8`.  The
figure and the word are withdrawn; the systematic is real and is stated above in the terms that
reproduce.*  `r7846` measured that the sum still moves
`chi^2_lens` by `94.5` across the banked range, far more than the systematic costs -- so the term
is informative -- but **any limit from it is confounded with that drift and with `tau`, and the
receipt says so beside the number rather than after it.**
"""
import glob
import json
import os
import sys

import numpy as np
from scipy.interpolate import CubicSpline

_HERE = os.path.dirname(os.path.abspath(__file__))
_BTW = os.path.dirname(_HERE)
_R44 = os.path.join(_BTW, 'r7842_60_polarisation_added_to_the_score_and_the_two_data_the_harness_'
                          'does_not_have')
sys.path.insert(0, _HERE)
sys.path.insert(0, _R44)

import lensing_like as LL                                                # noqa: E402
import model3 as M3                                                      # noqa: E402

#: ⛭⛭ `r7926`+60, on order `r7925` ① after `69` RULED `r7924`'s fork ⓵ — the units resolver.
#:   *`r7924` found this file's lensing half NORMALISED TWICE: the prediction below multiplies the
#:   grid's bandpowers by the CMB's fitted amplitude, which is right for a grid carrying a SHAPE
#:   and wrong for one already carrying `(4/9) A_s k_p^(1-ns)` — the form `phiphi.py` puts in at
#:   `PRIMNORM=1`, and the form every bank the limit reads is in.  The prediction landed at
#:   `1.7e-09` of the data and the term became the data-only constant `1614.187115`.*
#:   ⇒ The repair is ONE DIVISION by the grid's own declared primordial factor, and `units.py`
#:   is what says which grid is which — from the file's own `switches`, from a committed
#:   adjudication, or by REFUSING.  ⚠ It never reads a bandpower's size to decide.
sys.path.insert(0, os.path.join(_BTW, 'r7926_60_the_lensing_normalisation_repaired_from_each_'
                                      'grids_own_declaration_and_the_limit_re_read_with_lensing_'
                                      'live'))
import units as UN                                                      # noqa: E402

#: ⛔ ** THE BANK NO LONGER LIVES IN `/tmp`, AT `r7857`'s ORDER ③. **  *Three banks on this
#:   line were lost to a `/tmp` default -- the `555`-bin mask, the Phi bandpowers and this
#:   grid -- so what the scorers read is COMMITTED beside the instrument and this default
#:   points at it, computed from this file's own location rather than from an absolute path
#:   that would differ between containers.  The environment variable still overrides it.
_BANK = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                     'bank', 'phiphi_grid_eta4000')
assert os.path.isdir(_BANK), _BANK      # two dirnames: this file sits one below `beyond_the_wall`
GRID = os.environ.get('PPGRID', _BANK)
T_CMB_UK = 2.7255e6
KEYS4 = ('H0', 'OM', 'WB', 'NS')
TAU_LO, TAU_HI = 0.0, 0.40


def _load(arm):
    out = {}
    for p in sorted(glob.glob(os.path.join(GRID, f'{arm}_*.json'))):
        j = json.load(open(p))
        out[j['tag']] = np.asarray(j['bandpowers'], float)
    return out


def _units(arm):
    """the ONE units resolution this arm's grid carries, or a refusal

    ⛔ Every point of one arm's grid is resolved separately and they must AGREE.  A grid holding
    both kinds would be splined across a factor of `1e+09`, and that is exactly the class of
    silent error this repair exists to end -- so a mixed grid raises rather than taking a vote.
    """
    seen, amps = {}, {}
    for p in sorted(glob.glob(os.path.join(GRID, f'{arm}_*.json'))):
        r = UN.resolve(json.load(open(p)), GRID, path=p)
        seen[os.path.basename(p)] = r['state']
        amps[os.path.basename(p)] = r['amp_prim']
    if not seen:
        raise UN.UnitsRefused(f'{arm}: no grid point in {GRID}')
    states = set(seen.values())
    if len(states) != 1:
        raise UN.UnitsRefused(f'{arm}: {GRID} mixes units {sorted(states)}')
    #: ⌗ `ns` is each file's own, so the factor may differ across the parameter directions; the
    #:   SUM nodes share one tilt and the base spline is built from those, so the base factor is
    #:   taken from the sum nodes and must be single-valued across them.
    base = {v for k, v in amps.items() if k.split('_')[-1][:-5].startswith('S')}
    if len(base) != 1:
        raise UN.UnitsRefused(f'{arm}: {GRID} sum nodes carry {len(base)} primordial factors')
    return dict(state=sorted(states)[0], amp_prim=float(sorted(base)[0]), per_file=amps)


class Model6:
    """the joint score: `r7844`'s CMB half unchanged, plus the lensing bandpowers and `tau`"""

    def __init__(self, arm, blocks=(0, 1, 2)):
        self.arm = arm
        self.cmb = M3.Model3(arm, blocks=blocks)
        g = _load(arm)
        tags = {'Sm12': -0.12, 'Sm06': -0.06, 'S000': 0.0, 'S006': 0.06,
                'S015': 0.15, 'S030': 0.30, 'S045': 0.45, 'S060': 0.60}
        have = {t: v for t, v in tags.items() if t in g}
        if len(have) < 4:
            raise RuntimeError(f'{arm}: only {len(have)} lensing sum point(s) in {GRID}')
        sums = sorted(have.values())
        rows = np.array([g[[t for t, s in have.items() if s == v][0]] for v in sums])
        self.pp_sums = np.asarray(sums, float)
        self.pp_base = CubicSpline(self.pp_sums, rows, axis=0)
        self.s_lo, self.s_hi = float(sums[0]), float(sums[-1])

        b0 = g['S000']
        self.pp_g, self.pp_h = {}, {}
        for k in KEYS4:
            if f'{k}p' in g and f'{k}m' in g:
                self.pp_g[k] = (g[f'{k}p'] - g[f'{k}m']) / 2.0 / b0
                self.pp_h[k] = (g[f'{k}p'] - 2.0 * b0 + g[f'{k}m']) / b0
            else:
                self.pp_g[k] = np.zeros_like(b0)
                self.pp_h[k] = np.zeros_like(b0)
        self.n_dirs = sum(1 for k in KEYS4 if f'{k}p' in g and f'{k}m' in g)
        #: ⛭ `r7926`: resolved ONCE at construction, so a refusal is raised where the grid is
        #:   chosen and not inside a likelihood call a minimiser is already thousands deep into.
        u = _units(arm)
        self.pp_units = u['state']
        self.pp_amp_prim = u['amp_prim']

    # ── the lensing half ────────────────────────────────────────────────────────────────────────
    def pp_shape(self, x4, sum_ev):
        """the nine bandpowers' SHAPE at this point, in the instrument's own normalisation"""
        s = float(np.clip(sum_ev, self.s_lo, self.s_hi))
        base = self.pp_base(s)
        fac = np.ones_like(base)
        for j, k in enumerate(KEYS4):
            fac = fac + self.pp_g[k] * x4[j] + 0.5 * self.pp_h[k] * x4[j] ** 2
        return base * fac

    def amp_cmb(self, x4, sum_ev):
        """`AMP * exp(-2 tau)` as the CMB fit determines it, in closed form -- r7844's own solve"""
        m = self.cmb.binned(x4, sum_ev)
        F, d = self.cmb.F, self.cmb.d
        den = float(m @ F @ m)
        return (float(m @ F @ d) / den) if den > 0 else np.nan

    def pp_model(self, x4, sum_ev, tau):
        """the nine bandpowers PREDICTED, absolutely: the CMB's amplitude, undone of exp(-2 tau)

        ⛭ `r7926`, on order `r7925` ①: divided by the grid's OWN declared primordial factor, so
        the amplitude is applied exactly ONCE.  For a grid carrying a shape that factor is exactly
        `1.0` and this is `r7846`'s path unchanged, bit for bit; for a grid already carrying
        `(4/9) A_s k_p^(1-ns)` it is the ratio of the fitted primordial amplitude to the one the
        grid was computed at, which is what `r7924` found was being applied twice.
        """
        a = self.amp_cmb(x4, sum_ev)
        if not np.isfinite(a):
            return None
        return ((a / T_CMB_UK ** 2) * np.exp(2.0 * float(tau)) / self.pp_amp_prim
                * self.pp_shape(x4, sum_ev))

    # ── the joint chi^2 ─────────────────────────────────────────────────────────────────────────
    def chi2(self, x6, bao=True, lensing=True, tau_prior=True):
        x6 = np.asarray(x6, float)
        x4, s, tau = x6[:4], float(x6[4]), float(x6[5])
        if not (TAU_LO <= tau <= TAU_HI):
            return 1e12
        c = self.cmb.chi2(np.concatenate([x4, [s]]), bao=bao)
        if c >= 1e11:
            return c
        if lensing:
            m = self.pp_model(x4, s, tau)
            if m is None:
                return 1e12
            c += LL.chi2(m)
        if tau_prior:
            c += LL.chi2_tau(tau)
        return float(c)

    def chi2_barrier(self, x6, lo=None):
        """the SLOPED infeasible region r7838 needed, carried to six parameters

        A flat penalty let Powell report a plateau as a minimum at r7838; the slope is what stops
        that, and any result landing on the barrier is discarded by the caller rather than reported.
        """
        x6 = np.asarray(x6, float)
        lo = self.cmb.s_lo if lo is None else lo
        v = 0.0
        v += max(0.0, lo - x6[4]) + max(0.0, x6[4] - self.s_hi)
        v += max(0.0, TAU_LO - x6[5]) + max(0.0, x6[5] - TAU_HI)
        v += float(np.sum(np.maximum(0.0, np.abs(x6[:4]) - 6.0)))
        if v > 0:
            return 1e6 + 1e6 * v * v
        return self.chi2(x6)

    def describe(self):
        return dict(arm=self.arm, cmb_bins=int(self.cmb.ok.sum()), lensing_bandpowers=int(LL.NBP),
                    lensing_units=self.pp_units, lensing_amp_prim=self.pp_amp_prim,
                    lensing_sums=[float(v) for v in self.pp_sums],
                    lensing_directions=int(self.n_dirs),
                    parameter_response_is_sum_independent=True,
                    tau_range=[TAU_LO, TAU_HI],
                    tau_prior=dict(mean=LL.TAU_MEAN, sigma=LL.TAU_SIGMA))


if __name__ == '__main__':
    m = Model6(os.environ.get('ARM6', 'lcdm'))
    print(json.dumps(m.describe(), indent=1, sort_keys=True))
    x = np.array([0.0, 0.0, 0.0, 0.0, 0.0, LL.TAU_MEAN])
    print('\n  chi2 at the centre, Sum = 0, tau = %.3f: %.3f' % (LL.TAU_MEAN, m.chi2(x)))
    print('  CMB only                                : %.3f'
          % m.chi2(x, lensing=False, tau_prior=False))
    print('  + lensing                               : %.3f' % m.chi2(x, tau_prior=False))
    print('  + the tau prior                         : %.3f' % m.chi2(x))
