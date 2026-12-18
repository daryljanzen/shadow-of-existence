# -*- coding: utf-8 -*-
"""r7996+60 — the MODULE's own epoch, on the instrument's own history.

⛭ **IT MAKES NO COPY OF THE CRITERION.**  `r7990`'s worker is a prefix of definitions followed by a
body of measurements; this file executes that prefix and calls the same `tau_unity` on the
instrument's OWN `_zg`, `_xeg`, `_nH0` and `f_He`.  So what is measured is the module's history
through the criterion the previous revisions used, and no second implementation can drift from it.

⛭ The nine recombination switches are passed through the ENVIRONMENT, so the same file reads the
all-off instrument, the eight-on instrument and any one part off alone.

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
ROOT = os.path.dirname(os.path.dirname(BW))
R7990 = glob.glob(os.path.join(BW, 'r7990_60_*'))[0]
CC66 = glob.glob(os.path.join(BW, 'r7987_cc66_*'))[0]
PREFIX_SRC = os.path.join(R7990, '_compare_worker.py')

_lines = io.open(PREFIX_SRC, encoding='utf-8').read().splitlines(True)
_cut = [i for i, ln in enumerate(_lines) if ln.startswith('out = {')]
if len(_cut) != 1:
    raise SystemExit('  ⛔ r7990`s worker does not have exactly one `out = {` line: %r' % _cut)
NS = {'__file__': PREFIX_SRC, '__name__': 'r7990_prefix'}
exec(compile(''.join(_lines[:_cut[0]]), PREFIX_SRC, 'exec'), NS)            # noqa: S102

tau_unity = NS['tau_unity']
RD, A = NS['RD'], NS['A']
Z_CAMB = float(NS['Z_CAMB_TAU1'])

#: ⛭ `RBSOLV` joined the list at `r8000`, when `69`'s ruling 2 of `r7999` landed `R`'s loading
#:   coefficient in this module beside the ninth part; the tuple is what the gate and the receipts
#:   read the configuration from, so it has to carry every part the solver has.
SWITCHES = ('RECLEV', 'RECALPHA', 'RECGAUSS', 'RECSTART', 'RECNE', 'RECTM', 'RECMH',
            'HEMASS', 'HEEVOLVE', 'RBSOLV')

_fHe = RD.f_He(float(A._YP))
_z1 = tau_unity(np.asarray(A._zg, float), np.asarray(A._xeg, float), float(A._nH0), _fHe)

#: ⛭ the reference's OWN damping wavenumber and epoch, read from cc66's record and not typed
_CCK = json.load(io.open(glob.glob(os.path.join(BW, 'r7985_cc66_*', 'kd_and_epochs.json'))[0],
                         encoding='utf-8'))['configurations']['3.044 / BBN']
Z_STAR_REF, KD_REF, RS_REF = (float(_CCK['z_star']), float(_CCK['kd']), float(_CCK['r_star']))
_ag, _eg = np.asarray(A.ag, float), np.asarray(A.eg, float)
_eta_star = float(np.interp(1.0 / (1.0 + Z_STAR_REF), _ag, _eg))
_rD_ref_epoch = float(np.sqrt(float(A.kD2inv_of(_eta_star))))
_eta_own = float(np.interp(1.0 / (1.0 + _z1), _ag, _eg))
_rD_own = float(np.sqrt(float(A.kD2inv_of(_eta_own))))

#: ⛭ Ⓑ② the criterion's own well-posedness, measured on the module's grid rather than assumed:
#:   `tau` from today must be monotone and cross one exactly once.
_aa = np.logspace(np.log10(1.0 / (1.0 + 3e4)), 0.0, 4000)
_ea = np.array([float(np.interp(x, _ag, _eg)) for x in _aa])
_tp = np.array([float(A.taup_of(e)) for e in _ea])
_tau = np.concatenate([[0.0], np.cumsum(0.5 * (_tp[1:] + _tp[:-1]) * np.diff(_ea))])
_tau = _tau[-1] - _tau                      # from today, looking back
_cross = int(np.sum(np.diff(np.sign(_tau - 1.0)) != 0))

out = {
    'item': 'r7996 ① — the module`s own epoch, on the instrument`s own history',
    'switches': {k: (os.environ.get(k) if k in os.environ else '<unset>') for k in SWITCHES},
    'in_module': {k: bool(getattr(RD, k)) for k in SWITCHES},
    'point': {k: os.environ.get(k) for k in ('LH0', 'LOM', 'WBH2', 'NS', 'MNU', 'ARM')},
    'orphys_in_module': bool(getattr(A, 'ORPHYS', False)),
    'z_camb_tau1': Z_CAMB,
    'z_tau1': _z1,
    'gap_to_camb': _z1 - Z_CAMB,
    'lands_within_0p05': bool(abs(_z1 - Z_CAMB) < 0.05),
    'composition': {
        'he_h_mass_ratio': repr(float(RD.he_h_mass_ratio())),
        'm_H_in_force': repr(float(RD.m_H_in_force())),
        'f_He': repr(_fHe), 'Y_P': repr(float(A._YP)),
        'n_H0': repr(float(A._nH0)),
        'levels_J': [repr(float(v)) for v in RD.levels()],
    },
    'rulers': {k: repr(float(getattr(A, k))) for k in ('R_S', 'L_A', 'D_M', 'eta_rec', 'ETA_LS')},
    'reference': {'z_star': Z_STAR_REF, 'k_D': KD_REF, 'r_s': RS_REF},
    'damping': {
        'r_D_at_the_reference_epoch': repr(_rD_ref_epoch),
        'k_D_at_the_reference_epoch': repr(1.0 / _rD_ref_epoch),
        'k_D_gap_at_the_reference_epoch': (1.0 / _rD_ref_epoch) / KD_REF - 1.0,
        'r_D_at_this_side_own_epoch': repr(_rD_own),
        'k_D_at_this_side_own_epoch': repr(1.0 / _rD_own),
        'k_D_gap_at_this_side_own_epoch': (1.0 / _rD_own) / KD_REF - 1.0,
        'r_s_gap': float(A.R_S) / RS_REF - 1.0,
    },
    'criterion': {'tau_crossings_of_one': _cross,
                  'tau_monotone': bool(np.all(np.diff(_tau) <= 1e-12)),
                  'tau_today': repr(float(_tau[-1])), 'tau_at_3e4': repr(float(_tau[0]))},
    'history': {'n': int(len(A._zg)),
                'x_H_sum_of_squares': repr(float(np.dot(A._xeg, A._xeg))),
                'z_hi': repr(float(A._zg[0])), 'z_lo': repr(float(A._zg[-1]))},
    'literal_epoch': {'Z_REC': repr(float(A.Z_REC)), 'A_REC': repr(float(A.A_REC)),
                      'RB_REC': repr(float(A.RB_REC))},
}
print('@@' + json.dumps(out, sort_keys=True))
