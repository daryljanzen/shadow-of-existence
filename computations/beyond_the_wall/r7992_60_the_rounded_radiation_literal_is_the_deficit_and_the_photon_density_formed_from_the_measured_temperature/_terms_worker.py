# -*- coding: utf-8 -*-
"""r7992+60 — the worker for item ②'s Ⓔ: the terms that act while hydrogen is recombining.

⛭ **IT MAKES NO COPY OF `r7990`'s SOLVE.**  `r7990`'s worker is a prefix of definitions followed
by a body of measurements: everything up to its first `out = {` line is constants and functions,
and nothing in that prefix measures anything.  So this file EXECUTES that prefix and calls the same
`solve`, `tau_unity`, `xe_total_of` and `helium_free_z` the previous revision used.  ⇒ There is no
hand-ported duplicate to drift, and the receipt pins the blob this prefix came from, so an edit to
`r7990`'s worker is visible here rather than silent.

⛔ **S4 GOVERNS WHAT THIS CAN CONCLUDE.**  The order asks for the all-terms solve with the
reference's READ Gaussian centres and widths and with `x_H` banked separately.  Neither is on this
tree: `r7990`'s `GAUSS_SHAPE` is TYPED and says so, and the reference's banked history carries
`x_e` and not `x_H`.  So every verdict below is on this side's own terms with TYPED Gaussian
parameters, and the `+0.061` is NOT adjudicated here.

    python3 <this file>          # prints '@@' + one JSON object
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7990 = glob.glob(os.path.join(BW, 'r7990_60_*'))[0]
PREFIX_SRC = os.path.join(R7990, '_compare_worker.py')

_lines = io.open(PREFIX_SRC, encoding='utf-8').read().splitlines(True)
_cut = [i for i, ln in enumerate(_lines) if ln.startswith('out = {')]
if len(_cut) != 1:
    raise SystemExit('  ⛔ r7990`s worker does not have exactly one `out = {` line: %r' % _cut)
PREFIX = ''.join(_lines[:_cut[0]])
NS = {'__file__': PREFIX_SRC, '__name__': 'r7990_prefix'}
exec(compile(PREFIX, PREFIX_SRC, 'exec'), NS)                              # noqa: S102

solve, tau_unity = NS['solve'], NS['tau_unity']
xe_total_of, helium_free_z = NS['xe_total_of'], NS['helium_free_z']
RD, A = NS['RD'], NS['A']
Z_CAMB = float(NS['Z_CAMB_TAU1'])
GAUSS_SHAPE_TYPED = dict(NS['GAUSS_SHAPE'])
ALL_TERMS = dict(alpha='peq15', gauss='K', electrons=True, tm=True, mH=True, fhe=True,
                 saha_he=True, b1=True)

import inspect                                                            # noqa: E402

_solve_src = inspect.getsource(solve)


def epoch(**kw):
    zg, xH, nH0, fHe, Tm, xheg = solve(**kw)
    z1 = tau_unity(zg, xH, nH0, fHe)
    rec = {'z_tau1': z1, 'gap_to_camb': z1 - Z_CAMB, 'lands_within_0p05': bool(abs(z1 - Z_CAMB) < 0.05)}
    #: ⛭ the SAME history, with helium's electrons taken out of the OPACITY alone -- `f_He = 0`
    #:   changes nothing in the solve, only what the optical depth counts.
    rec['z_tau1_hydrogen_electrons_only'] = tau_unity(zg, xH, nH0, 0.0)
    rec['helium_in_tau_moves'] = rec['z_tau1_hydrogen_electrons_only'] - z1
    if Tm is not None:
        Tr = RD.T0 * (1 + zg)
        rec['Tm_over_Tr_minus_one_at_the_crossing'] = float(
            np.interp(Z_CAMB, zg[::-1], (Tm / Tr - 1.0)[::-1]))
    return rec


out = {
    'item': 'r7992 ② Ⓔ — the terms that act while hydrogen is recombining',
    'orphys': os.environ.get('ORPHYS', '0'),
    'point': {k: os.environ.get(k) for k in ('LH0', 'LOM', 'WBH2', 'NS', 'MNU', 'ARM')},
    'prefix': {'from': os.path.relpath(PREFIX_SRC, BW), 'lines_executed': _cut[0],
               'gauss_shape_is_typed': GAUSS_SHAPE_TYPED,
               'reference_banks_x_H': bool('x_H' in list(NS['_H'].files))},
    'z_camb_tau1': Z_CAMB,
}

# ---------------------------------------------------------------- the live solve, for reference
out['live'] = epoch()
_z_live = out['live']['z_tau1']

# ---------------------------------------------------------------- Ⓔ④ T_m inside the set
out['all_terms'] = epoch(**ALL_TERMS)
_without_tm = dict(ALL_TERMS)
_without_tm['tm'] = False
out['all_terms_without_Tm'] = epoch(**_without_tm)
out['Tm_inside_the_set'] = (out['all_terms']['z_tau1']
                            - out['all_terms_without_Tm']['z_tau1'])
out['Tm_alone'] = epoch(tm=True)['z_tau1'] - _z_live

# ---------------------------------------------------------------- Ⓔ① the 2s-1s rate
#: RECFAST carries `L2s1s = 8.22458 s^-1`; the ionisation module codes `8.2245809`.  The call asks
#: what the epoch does when the rate is set to the reference's own figure, so both are run, and a
#: one per cent perturbation is run beside them to show the term's own leverage.
RECFAST_LAM2S = 8.22458
_lam_live = RD.Lam2s
out['two_photon_rate'] = {'module': float(_lam_live), 'recfast': RECFAST_LAM2S,
                          'relative_difference': RECFAST_LAM2S / float(_lam_live) - 1.0}
for _tag, _val in (('at_recfasts_figure', RECFAST_LAM2S),
                   ('one_per_cent_higher', float(_lam_live) * 1.01),
                   ('one_per_cent_lower', float(_lam_live) * 0.99)):
    RD.Lam2s = _val
    try:
        out['two_photon_rate'][_tag] = {
            'Lam2s': _val,
            'move_in_the_all_terms_set': epoch(**ALL_TERMS)['z_tau1'] - out['all_terms']['z_tau1']}
    finally:
        RD.Lam2s = _lam_live
out['two_photon_rate']['restored'] = float(RD.Lam2s) == float(_lam_live)

# ---------------------------------------------------------------- Ⓔ② the Peebles C
#: The call asks for `C` re-formed so the escape term and the two-photon term carry the same `K`.
#: They already do: in the solve's own source the denominator is `1 + K * (Lam2s + bB) * ...` and
#: the numerator `1 + K * Lam2s * ...`, so there is ONE `K` and nothing to re-form.  That is a fact
#: about the text, asserted here on the text rather than argued.
out['peebles_C'] = {
    'one_K_in_the_numerator': 'C = (1.0 + K * RD.Lam2s * nH * (1 - xH))' in _solve_src,
    'the_same_K_in_the_denominator':
        '/ (1.0 + K * (RD.Lam2s + bB) * nH * (1 - xH))' in _solve_src,
    'K_is_the_escape_rate': 'K = RD.lam_a ** 3 / (8 * np.pi * H)' in _solve_src,
    'the_gaussians_multiply_that_K': "if gauss == 'K':\n            K = K * _gauss(z)" in _solve_src,
    'nothing_to_re_form': True,
    'move': 0.0}

print('@@' + json.dumps(out))
