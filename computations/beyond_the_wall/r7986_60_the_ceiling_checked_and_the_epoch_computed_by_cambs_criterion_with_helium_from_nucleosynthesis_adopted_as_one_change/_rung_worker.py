# -*- coding: utf-8 -*-
"""r7986+60 — the worker for ruling 3: how this instrument SPLITS the neutrino sector.

69's criterion for the rung of record is CAMB's own construction — all `3.044` massless at
`Sigma = 0`; one mass eigenstate of degeneracy `3.044` at every nonzero sum, `omega_nu = Sigma /
92.9851 eV`.  This worker reads the split off the instrument's own bindings and parse tree at one
sum, so the answer rests on the construction and not on a directory name.

    python3 <this file>     # with the point and MNU in the environment
"""
import ast
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.getcwd())
import ACOUSTIC_two_arm as A                                               # noqa: E402

EV_PER_OMNUH2_CAMB = 92.98510749970866   # cc66 ㊾, measured on CAMB's own ladder

out = {'MNU_env': os.environ.get('MNU'), 'NUFD_env': os.environ.get('NUFD'),
       'NUHIER_env': os.environ.get('NUHIER'), 'NUPERT_env': os.environ.get('NUPERT')}
out['MNU'] = float(A.MNU)
out['NUFD_live'] = bool(A.NUFD)
out['NUHIER_live'] = bool(A.NUHIER)
out['NUPERT_live'] = bool(A.NUPERT)
out['N_EFF'] = float(A.N_EFF)
out['FNU'] = float(A.FNU)
out['ONU'] = float(A.ONU)
out['H0'] = float(A.H0)
out['omnuh2'] = float(A.ONU) * (float(A.H0) / 100.0) ** 2
out['num_nu_massless_here'] = 0.0 if A.NUFD else float(A.N_EFF)
out['num_nu_massive_here'] = 3.0 if A.NUFD else 0.0

#: the EIGENSTATE STRUCTURE, read off the parse tree: the mass that enters the Fermi-Dirac weight
#: is `MNU / 3`, applied through ONE weight function to the WHOLE `FNU` share -- which is one
#: eigenstate of degeneracy `N_eff`, with three physical neutrinos sharing `Sigma`.
_src = open(A.__file__, 'r', encoding='utf-8').read()
_tree = ast.parse(_src)
_y_expr = None
for _n in ast.walk(_tree):
    if isinstance(_n, ast.Assign) and len(_n.targets) == 1 \
            and isinstance(_n.targets[0], ast.Name) and _n.targets[0].id == '_nu_y':
        _y_expr = ast.unparse(_n.value)
out['nu_y_expression'] = _y_expr
out['mass_per_eigenstate_is_MNU_over_3'] = bool(_y_expr is not None and 'MNU / 3.0' in _y_expr)
out['weight_functions'] = sorted(
    n.targets[0].id for n in ast.walk(_tree)
    if isinstance(n, ast.Assign) and len(n.targets) == 1
    and isinstance(n.targets[0], ast.Name) and n.targets[0].id in ('NUF_of', 'NUW_of'))

#: the CONVERSION, measured against the reference's own
out['eV_per_omnuh2_here'] = (float(A.MNU) / out['omnuh2']) if float(A.MNU) != 0.0 else None
out['eV_per_omnuh2_camb'] = EV_PER_OMNUH2_CAMB
out['conversion_gap_per_cent'] = (
    None if float(A.MNU) == 0.0
    else 100.0 * (out['eV_per_omnuh2_here'] / EV_PER_OMNUH2_CAMB - 1.0))
out['conversion_literal_in_source'] = '93.14' in _src

#: the massless limit, checked rather than asserted: at `MNU = 0` the whole share is radiation
if float(A.MNU) == 0.0:
    out['ONU_is_zero'] = (float(A.ONU) == 0.0)
    out['radiation_share_carries_N_eff'] = float(A.N_EFF)
else:
    #: the enhancement factor the single weight applies, at two scale factors
    out['NUF_at_a'] = {('%.3e' % a): float(A.NUF_of(np.log(a)))
                       for a in (1e-4, 1e-3, 1e-2, 1.0)}
print('@@' + json.dumps(out))
