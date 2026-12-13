# -*- coding: utf-8 -*-
"""r7994+60 — the worker for item ②: the epoch on cc66's READ Gaussian parameters, and the matter
temperature against RECFAST's own.

⛭ **IT MAKES NO COPY OF `r7990`'s SOLVE.**  Exactly as `r7992`'s terms worker did: `r7990`'s worker
is a prefix of definitions followed by a body of measurements, and everything up to its single
`out = {` line is constants and functions that measure nothing.  This file EXECUTES that prefix and
calls the same `solve`, `tau_unity`, `xe_total_of` and `helium_free_z`.  ⇒ no hand-ported duplicate
to drift, and the receipt pins the blob the prefix came from.

⛭ **THE FOUR SHAPE NUMBERS ARE READ, NOT TYPED.**  `r7990`'s `GAUSS_SHAPE` carries TYPED centres
and widths and says so; `r7991+cc66`'s record carries all four as READ from CAMB.  This file reads
them from that record and substitutes them INTO the executed prefix's own dict, in place, so the
prefix's `_gauss` sees the read values on its next call.  The typed four are kept beside them and
both readings are reported, because the order asks what the swap MOVES.

⛭ **THE MATTER TEMPERATURE IS COMPARED AT FIXED `z`.**  cc66's `(52)` record banks CAMB's own
`T_m` (its background name `T_b`), `T_rad`, `x_e`, `H` and `n_H` at ten redshifts.  RECFAST's own
`dT_m/dz` is reconstructed FROM THOSE COLUMNS and compared with this side's factor by factor, so
the comparison is of two numbers at the same label and not of two epochs.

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
R7991CC = glob.glob(os.path.join(BW, 'r7991_cc66_*'))[0]
R7989CC = glob.glob(os.path.join(BW, 'r7989_cc66_*'))[0]
PREFIX_SRC = os.path.join(R7990, '_compare_worker.py')

_lines = io.open(PREFIX_SRC, encoding='utf-8').read().splitlines(True)
_cut = [i for i, ln in enumerate(_lines) if ln.startswith('out = {')]
if len(_cut) != 1:
    raise SystemExit('  ⛔ r7990`s worker does not have exactly one `out = {` line: %r' % _cut)
PREFIX = ''.join(_lines[:_cut[0]])
NS = {'__file__': PREFIX_SRC, '__name__': 'r7990_prefix'}
exec(compile(PREFIX, PREFIX_SRC, 'exec'), NS)                              # noqa: S102

solve, tau_unity = NS['solve'], NS['tau_unity']
xe_total_of = NS['xe_total_of']
RD, A = NS['RD'], NS['A']
Z_CAMB = float(NS['Z_CAMB_TAU1'])
COMPTON_CT = float(NS['COMPTON_CT'])
A_RAD_HERE = float(NS['A_RAD'])
GAUSS_SHAPE = NS['GAUSS_SHAPE']                       # the live dict the prefix's `_gauss` reads
TYPED = dict(GAUSS_SHAPE)
ALL_TERMS = dict(alpha='peq15', gauss='K', electrons=True, tm=True, mH=True, fhe=True,
                 saha_he=True, b1=True)

#: ⛭ cc66's READ four, from its own record and not from any prose about it
_CC53 = json.load(io.open(os.path.join(R7991CC, 'content.json'), encoding='utf-8'))
_KR = _CC53['knobs_read']
READ = {'z1': float(_KR['zGauss1']), 'w1': float(_KR['wGauss1']),
        'z2': float(_KR['zGauss2']), 'w2': float(_KR['wGauss2'])}
READ_AMPLITUDES = {'AGauss1': float(_KR['AGauss1']), 'AGauss2': float(_KR['AGauss2'])}

#: ⛭ cc66's (52) term table: CAMB's own T_m beside T_rad, x_e, H and n_H at ten redshifts
_CC52 = json.load(io.open(os.path.join(R7989CC, 'terms.json'), encoding='utf-8'))
BANK = _CC52['baseline_table']
BANK_PROV = _CC52.get('provenance', {})


def _with(shape):
    GAUSS_SHAPE.clear()
    GAUSS_SHAPE.update(shape)


def epoch(**kw):
    zg, xH, nH0, fHe, Tm, xheg = solve(**kw)
    z1 = tau_unity(zg, xH, nH0, fHe)
    rec = {'z_tau1': z1, 'gap_to_camb': z1 - Z_CAMB,
           'lands_within_0p05': bool(abs(z1 - Z_CAMB) < 0.05)}
    if Tm is not None:
        Tr = RD.T0 * (1 + zg)
        rec['Tm_over_Tr_minus_one_at_the_crossing'] = float(
            np.interp(Z_CAMB, zg[::-1], (Tm / Tr - 1.0)[::-1]))
        rec['Tm_never_above_Tr'] = bool(np.all(Tm <= Tr * (1.0 + 1e-12)))
        rec['Tm_at_bank_redshifts'] = [
            {'z': float(row['z']),
             'Tm_here': float(np.interp(float(row['z']), zg[::-1], Tm[::-1])),
             'Tm_camb': float(row['T_m']), 'T_rad_camb': float(row['T_rad'])}
            for row in BANK if zg.min() <= float(row['z']) <= zg.max()]
        for e in rec['Tm_at_bank_redshifts']:
            e['relative'] = e['Tm_here'] / e['Tm_camb'] - 1.0
            e['lag_here'] = e['Tm_here'] / (RD.T0 * (1 + e['z'])) - 1.0
            e['lag_camb'] = e['Tm_camb'] / e['T_rad_camb'] - 1.0
    return rec


out = {
    'item': 'r7994 ② — the epoch on the read Gaussian parameters, and T_m against RECFAST`s',
    'orphys': os.environ.get('ORPHYS', '<unset>'),
    'orphys_in_module': bool(getattr(A, 'ORPHYS', False)),
    'point': {k: os.environ.get(k) for k in ('LH0', 'LOM', 'WBH2', 'NS', 'MNU', 'ARM')},
    'prefix': {'from': os.path.relpath(PREFIX_SRC, BW), 'lines_executed': _cut[0]},
    'z_camb_tau1': Z_CAMB,
    'shape': {'typed': TYPED, 'read': READ, 'read_amplitudes': READ_AMPLITUDES,
              'read_from': os.path.relpath(os.path.join(R7991CC, 'content.json'), BW)},
}

# ---------------------------------------------------------------- Ⓑ what the swap moves
_with(TYPED)
out['gauss_only_typed'] = epoch(gauss='K')
_with(READ)
out['gauss_only_read'] = epoch(gauss='K')
out['bare'] = epoch()

# ---------------------------------------------------------------- Ⓒ the all-terms set
_with(TYPED)
out['all_terms_typed'] = epoch(**ALL_TERMS)
_with(READ)
out['all_terms_read'] = epoch(**ALL_TERMS)
_no_tm = dict(ALL_TERMS)
_no_tm['tm'] = False
out['all_terms_read_without_tm'] = epoch(**_no_tm)
_with(TYPED)
out['all_terms_typed_without_tm'] = epoch(**_no_tm)

# ---------------------------------------------------------------- Ⓓ the matter temperature's terms
#: RECFAST's own dT_m/dz, reconstructed from the BANKED columns at each banked redshift, beside
#: this side's factors evaluated on the SAME banked state.  Every factor below is formed from the
#: bank's own numbers except the constant, which is this side's and is the thing being tested.
_with(READ)
_zg, _xH, _nH0, _fHe, _Tm, _xheg = solve(**ALL_TERMS)
_rows = []
for row in BANK:
    z = float(row['z'])
    Tm_c, Tr_c, xe_c, H_c, nH_c = (float(row['T_m']), float(row['T_rad']), float(row['x_e']),
                                   float(row['H_si']), float(row['n_H']))
    Tm_h = float(np.interp(z, _zg[::-1], _Tm[::-1]))
    xH_h = float(np.interp(z, _zg[::-1], _xH[::-1]))
    xhe_h = float(np.interp(z, _zg[::-1], _xheg[::-1]))
    xe_h = xH_h + _fHe * xhe_h
    Tr_h = RD.T0 * (1 + z)
    H_h = float(NS['_Hub'](z))
    #: ① the Compton heating rate's own constant, times T_r^4, divided by H(1+z) -- the whole
    #:    prefactor, so that a difference in the constant and a difference in H are separable
    comp_h = COMPTON_CT * Tr_h ** 4 / (H_h * (1 + z))
    comp_c = COMPTON_CT * Tr_c ** 4 / (H_c * (1 + z))
    #: ④ the heat-capacity denominator, on each side's own electron and helium counts
    den_h = 1.0 + xe_h + _fHe
    den_c = 1.0 + xe_c + float(_CC53['f_He'])
    #: ② the adiabatic cooling term, ③ the difference T_m - T_r
    _rows.append({
        'z': z,
        'Tm_here': Tm_h, 'Tm_camb': Tm_c, 'Tm_relative': Tm_h / Tm_c - 1.0,
        'Tm_minus_Tr_here': Tm_h - Tr_h, 'Tm_minus_Tr_camb': Tm_c - Tr_c,
        'Tm_minus_Tr_relative': (Tm_h - Tr_h) / (Tm_c - Tr_c) - 1.0,
        'adiabatic_here': 2.0 * Tm_h / (1 + z), 'adiabatic_camb': 2.0 * Tm_c / (1 + z),
        'adiabatic_relative': (2.0 * Tm_h / (1 + z)) / (2.0 * Tm_c / (1 + z)) - 1.0,
        'compton_prefactor_here': comp_h, 'compton_prefactor_camb': comp_c,
        'compton_prefactor_relative': comp_h / comp_c - 1.0,
        'H_here': H_h, 'H_camb': H_c, 'H_relative': H_h / H_c - 1.0,
        'T_rad_here': Tr_h, 'T_rad_camb': Tr_c, 'T_rad_relative': Tr_h / Tr_c - 1.0,
        'x_e_here': xe_h, 'x_e_camb': xe_c, 'x_e_relative': xe_h / xe_c - 1.0,
        'denominator_here': den_h, 'denominator_camb': den_c,
        'denominator_relative': den_h / den_c - 1.0,
        'n_H_here': _nH0 * (1 + z) ** 3, 'n_H_camb': nH_c,
        'n_H_relative': (_nH0 * (1 + z) ** 3) / nH_c - 1.0,
        #: the whole right-hand side, each side on its OWN state, so the factor split above is
        #: checked against the thing it is a split OF
        'dTmdz_here': (2.0 * Tm_h / (1 + z)
                       + comp_h * xe_h / den_h * (Tm_h - Tr_h)),
        'dTmdz_camb_reconstructed': (2.0 * Tm_c / (1 + z)
                                     + comp_c * xe_c / den_c * (Tm_c - Tr_c)),
    })
    _rows[-1]['dTmdz_relative'] = (_rows[-1]['dTmdz_here'] / _rows[-1]['dTmdz_camb_reconstructed']
                                   - 1.0)
out['terms'] = {
    'rows': _rows,
    'bank': {'from': os.path.relpath(os.path.join(R7989CC, 'terms.json'), BW),
             'read_from_camb': BANK_PROV.get('read_from_camb'),
             'derived': BANK_PROV.get('derived_from_cambs_parameters'),
             'f_He_cc66': float(_CC53['f_He']), 'f_He_here': float(_fHe)},
    'camb_Tm_below_Trad_everywhere': bool(all(float(r0['T_m']) < float(r0['T_rad'])
                                              for r0 in BANK)),
    'camb_Tm_equals_Trad_anywhere': bool(any(float(r0['T_m']) == float(r0['T_rad'])
                                             for r0 in BANK)),
    'constants': {'COMPTON_CT_here': COMPTON_CT, 'a_rad_here': A_RAD_HERE,
                  'a_rad_cc66_assumed': float(_CC53['constants']['A_RAD']),
                  'a_rad_relative': A_RAD_HERE / float(_CC53['constants']['A_RAD']) - 1.0},
}

# ---------------------------------------------------------------- Ⓓ⑤ the size of the named factor
#: what the all-terms set says the temperature is worth, so that no factor is credited with the
#: epoch unless its own correction reproduces that size
out['tm_worth'] = {
    'read': out['all_terms_read']['gap_to_camb'] - out['all_terms_read_without_tm']['gap_to_camb'],
    'typed': (out['all_terms_typed']['gap_to_camb']
              - out['all_terms_typed_without_tm']['gap_to_camb']),
}
print('@@' + json.dumps(out))
