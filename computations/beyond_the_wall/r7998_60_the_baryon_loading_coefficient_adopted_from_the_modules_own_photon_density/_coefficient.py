# -*- coding: utf-8 -*-
"""r7998+60 ① Ⓐ/Ⓒ — `R`'s COEFFICIENT ADOPTED, AND WHAT IT MOVES.

⛭ **Every row is one import of the module in a child process**, so the switch combinations cannot
leak into one another through module state.

⛭ **The off end is tested against the PRE-REPAIR FILE ITSELF, not against `RBPHYS=0` alone.**  A
switch that is byte-identical to its own off branch proves nothing about the file that was there; the
pre-repair module is materialised from git at the registration commit, at the SAME directory depth
so its `sys.path` arithmetic resolves identically, run, and removed in a `finally` whose removal is
asserted.

    OMP_NUM_THREADS=1 python3 <this file>        # prints '@@' + one JSON object
"""
import glob
import io
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
CC66 = glob.glob(os.path.join(BW, 'r7983_cc66_*'))[0]
REC = json.load(io.open(os.path.join(CC66, 'integrand_resolved.json'), encoding='utf-8'))
PT = REC['point']
#: the registration commit of this revision -- the module as it stood before the repair
PRE_REF = os.environ.get('PREREF', '2535e61c7')
PRE_NAME = '_tmp_pre_r7998_ACOUSTIC_two_arm'
PRE_PATH = os.path.join(BW, PRE_NAME + '.py')

#: the shared point of `r7996` ③, so Ⓐ③ is like for like with the counterfactual it reproduces
BASE = {
    'ARM': 'lcdm', 'LH0': repr(float(PT['H0'])), 'LOM': repr(float(PT['Om'])),
    'WBH2': repr(float(PT['ombh2'])), 'NS': repr(float(PT['ns'])), 'MNU': '0.0',
    'OMP_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1',
}
ZSTAR_REF = float(REC['z_star_camb'])
KD_REF = float(REC['k_D_camb'])

CODE = (
    'import os, sys, json\n'
    'import numpy as np\n'
    'sys.path.insert(0, %r)\n' % BW +
    'import MODNAME as A\n'
    'o = {}\n'
    'for n in ("RB_REC", "A_REC", "Z_REC", "OMBH2", "OR", "R_S", "L_A", "D_M", "eta_rec",\n'
    '          "H0", "OM", "N_EFF"):\n'
    '    o[n] = repr(float(getattr(A, n)))\n'
    'o["ORPHYS"] = repr(bool(A.ORPHYS))\n'
    'o["RBPHYS"] = repr(bool(getattr(A, "RBPHYS", False)))\n'
    'o["OG_H2_PHYS"] = (repr(float(A.OG_H2_PHYS)) if hasattr(A, "OG_H2_PHYS") else None)\n'
    'o["rs_1e9"] = repr(float(A.rs_from(1.0e9)))\n'
    'o["rs_1e8"] = repr(float(A.rs_from(1.0e8)))\n'
    'o["cs_rec"] = repr(float(1.0 / np.sqrt(3.0 * (1.0 + float(A.RB_REC)))))\n'
    'o["rD"] = repr(float(A._rD))\n'
    'o["kD2_at_eta_rec"] = repr(float(A.kD2inv_of(float(A.eta_rec))))\n'
    '_es = float(np.interp(1.0 / (1.0 + %r), np.asarray(A.ag, float), np.asarray(A.eg, float)))\n'
    % ZSTAR_REF +
    'o["eta_star_ref"] = repr(_es)\n'
    'o["kD2_at_eta_star_ref"] = repr(float(A.kD2inv_of(_es)))\n'
    'o["kD_at_eta_star_ref"] = repr(float(1.0 / np.sqrt(float(A.kD2inv_of(_es)))))\n'
    '_zz = [0.0, 1.0, 10.0, 100.0, 1.0e3, 1089.9, 3.0e3, 1.0e4, 1.0e5, 1.0e6]\n'
    'o["H_of_z"] = [repr(float(A.Hphys(1.0 / (1.0 + z)))) for z in _zz]\n'
    'o["Hleaf_of_z"] = [repr(float(A.Hleaf(1.0 / (1.0 + z)))) for z in _zz]\n'
    'print("@@" + json.dumps(o, sort_keys=True))\n')


def probe(env_extra, module='ACOUSTIC_two_arm'):
    e = dict(os.environ)
    e.update(BASE)
    for k, v in env_extra.items():
        if v is None:
            e.pop(k, None)
        else:
            e[k] = v
    r = subprocess.run([sys.executable, '-c', CODE.replace('MODNAME', module)],
                       capture_output=True, text=True, env=e, timeout=3600)
    for ln in r.stdout.splitlines():
        if ln.startswith('@@'):
            return json.loads(ln[2:])
    raise SystemExit('  ⛔ no output (%s, %s): %s' % (module, env_extra, r.stderr[-3000:]))


def rel(a, b):
    """a against b, relative."""
    return float(a) / float(b) - 1.0


out = {}
try:
    #: the pre-repair module, materialised at the SAME depth so `__file__` arithmetic agrees
    src = subprocess.run(['git', '-C', ROOT, 'show',
                          '%s:computations/beyond_the_wall/ACOUSTIC_two_arm.py' % PRE_REF],
                         capture_output=True, text=True, timeout=120)
    if src.returncode != 0:
        raise SystemExit('  ⛔ cannot read the pre-repair module: %s' % src.stderr[-500:])
    io.open(PRE_PATH, 'w', encoding='utf-8').write(src.stdout)

    PRE = probe({'RBPHYS': None}, module=PRE_NAME)
    OFF = probe({'RBPHYS': '0'})
    ON = probe({'RBPHYS': None})
    ON_NOORPHYS = probe({'RBPHYS': None, 'ORPHYS': '0'})
    OFF_NOORPHYS = probe({'RBPHYS': '0', 'ORPHYS': '0'})
    ON_RBFAC2 = probe({'RBPHYS': None, 'RBFAC': '2.0'})
finally:
    if os.path.exists(PRE_PATH):
        os.remove(PRE_PATH)
    for stale in glob.glob(os.path.join(BW, '__pycache__', PRE_NAME + '*')):
        os.remove(stale)
    out['pre_module_removed'] = not os.path.exists(PRE_PATH)

# ------------------------------------------------------------------ Ⓐ① the off end, byte for byte
_keys = sorted(k for k in PRE if k not in ('RBPHYS',))
_diff = {k: [PRE[k], OFF[k]] for k in _keys if PRE[k] != OFF[k]}
out['A1_off_end'] = {
    'rows_compared': len(_keys),
    'differing': _diff,
    'held': (len(_diff) == 0),
    'pre_ref': PRE_REF,
}

# ------------------------------------------------------------------ Ⓐ② R's move
_rb_rel = rel(ON['RB_REC'], OFF['RB_REC'])
_want = 1.0 / (1.0 + 3.209976368934164e-04) - 1.0
out['A2_R'] = {
    'RB_REC_off': OFF['RB_REC'], 'RB_REC_on': ON['RB_REC'],
    'relative': repr(_rb_rel), 'registered': repr(_want),
    'residual': repr(_rb_rel - _want), 'held': abs(_rb_rel - _want) < 2.0e-08,
}

# ------------------------------------------------------------------ Ⓐ③ the counterfactual reproduced
_CF = 145.12216372521738
_RS_REF_CONV = float(REC['r_s_converged'])
out['A3_counterfactual'] = {
    'rs_1e9_on': ON['rs_1e9'], 'r7996_counterfactual': repr(_CF),
    'relative': repr(rel(ON['rs_1e9'], _CF)),
    'held': abs(rel(ON['rs_1e9'], _CF)) <= 1.0e-12,
}
if True:
    out['A3_counterfactual']['against_the_reference_on'] = repr(rel(ON['rs_1e9'], _RS_REF_CONV))
    out['A3_counterfactual']['against_the_reference_off'] = repr(rel(OFF['rs_1e9'], _RS_REF_CONV))

# ------------------------------------------------------------------ Ⓐ④ c_s at the epoch
_cs_rel = rel(ON['cs_rec'], OFF['cs_rec'])
out['A4_cs'] = {
    'relative': repr(_cs_rel), 'registered': repr(6.125754286390173e-05),
    'residual': repr(_cs_rel - 6.125754286390173e-05),
    'rose': _cs_rel > 0.0,
    'held': (_cs_rel > 0.0 and abs(_cs_rel - 6.125754286390173e-05) < 1.0e-08),
}

# ------------------------------------------------------------------ Ⓐ⑤ the two switches are independent
out['A5_independence'] = {
    'RB_REC_on_ORPHYS1': ON['RB_REC'], 'RB_REC_on_ORPHYS0': ON_NOORPHYS['RB_REC'],
    'OR_ORPHYS1': ON['OR'], 'OR_ORPHYS0': ON_NOORPHYS['OR'],
    'RB_REC_identical': ON['RB_REC'] == ON_NOORPHYS['RB_REC'],
    'OR_differs': ON['OR'] != ON_NOORPHYS['OR'],
    'off_end_also_reaches_ORPHYS0': (OFF_NOORPHYS['RB_REC'] == OFF['RB_REC']),
    'held': (ON['RB_REC'] == ON_NOORPHYS['RB_REC'] and ON['OR'] != ON_NOORPHYS['OR']),
}

# ------------------------------------------------------------------ Ⓐ⑥ RBFAC still composes
_ratio = float(ON_RBFAC2['RB_REC']) / float(ON['RB_REC'])
out['A6_RBFAC'] = {'ratio': repr(_ratio), 'held': _ratio == 2.0}

# ------------------------------------------------------------------ Ⓒ① the damping scale
_kd_on = rel(ON['kD_at_eta_star_ref'], KD_REF)
_kd_off = rel(OFF['kD_at_eta_star_ref'], KD_REF)
out['C1_kD'] = {
    'reference': repr(KD_REF),
    'relative_off_per_cent': repr(100.0 * _kd_off),
    'relative_on_per_cent': repr(100.0 * _kd_on),
    'move_per_cent': repr(100.0 * (_kd_on - _kd_off)),
    'kD2_move_relative': repr(rel(ON['kD2_at_eta_star_ref'], OFF['kD2_at_eta_star_ref'])),
    'held': abs(100.0 * (_kd_on - _kd_off)) < 0.01,
}

# ------------------------------------------------------------------ Ⓒ② H(z) does not move
_h_diff = [i for i, (a, b) in enumerate(zip(ON['H_of_z'], OFF['H_of_z'])) if a != b]
_hl_diff = [i for i, (a, b) in enumerate(zip(ON['Hleaf_of_z'], OFF['Hleaf_of_z'])) if a != b]
out['C2_H'] = {'differing_indices_phys': _h_diff, 'differing_indices_leaf': _hl_diff,
               'held': (len(_h_diff) == 0 and len(_hl_diff) == 0)}

# ------------------------------------------------------------------ Ⓒ③ l_A
out['C3_lA'] = {
    'L_A_off': OFF['L_A'], 'L_A_on': ON['L_A'],
    'relative': repr(rel(ON['L_A'], OFF['L_A'])),
    'R_S_relative': repr(rel(ON['R_S'], OFF['R_S'])),
    'D_M_identical': ON['D_M'] == OFF['D_M'],
}

# ------------------------------------------------------------------ Ⓒ④ the overshoot does not reverse
out['C4_overshoot'] = {
    'rs_1e8_on': ON['rs_1e8'], 'rs_1e9_on': ON['rs_1e9'],
}
if True:
    _o8 = rel(ON['rs_1e8'], _RS_REF_CONV)
    _o9 = rel(ON['rs_1e9'], _RS_REF_CONV)
    out['C4_overshoot'].update({
        'against_reference_1e8': repr(_o8), 'against_reference_1e9': repr(_o9),
        'held': (_o8 > 0.0 and _o9 > 0.0),
    })

out['rows'] = {'PRE': PRE, 'OFF': OFF, 'ON': ON, 'ON_NOORPHYS': ON_NOORPHYS,
               'OFF_NOORPHYS': OFF_NOORPHYS, 'ON_RBFAC2': ON_RBFAC2}
print('@@' + json.dumps(out, sort_keys=True))
