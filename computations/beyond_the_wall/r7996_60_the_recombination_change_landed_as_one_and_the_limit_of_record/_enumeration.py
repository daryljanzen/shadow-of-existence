# -*- coding: utf-8 -*-
"""r7996+60 ③ Ⓔ — THE ONE ENUMERATION: the corpus figures the r7982-r7996 repairs move.

⛭ **Every row is OLD and NEW off ONE tree.**  The old figure is not read out of a paper and trusted;
it is re-measured with the repairs switched off (`DNEFF=0 ORPHYS=0 YHE=0.2454`), which the earlier
revisions gated as byte-identical to the pre-repair instrument.  So a row's "old" is this
instrument's own pre-repair value and the paper's literal is compared against it, which is what
catches a paper figure that was never this instrument's in the first place.

⛭ **Fit-derived figures are NOT guessed.**  A figure that comes out of a likelihood or a spectrum fit
cannot be re-derived by a background run, and this file says so for each rather than printing a
background number in its place.

    python3 <this file>        # prints '@@' + one JSON object
"""
import json
import os
import subprocess
import sys

BW = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRE = {'DNEFF': '0', 'ORPHYS': '0', 'YHE': '0.2454'}

CODE = (
    'import json, numpy as np, sys\n'
    'sys.path.insert(0, %r)\n' % BW +
    'import ACOUSTIC_two_arm as A\n'
    'import RD_diffusion_direct as RD\n'
    '_rd = float(np.sqrt(float(A.kD2inv_of(A.ETA_LS))))\n'
    'out = {"l_A": float(A.L_A), "r_s": float(A.R_S), "D_M": float(A.D_M),\n'
    '       "r_D": _rd, "k_D": 1.0 / _rd, "r_D_over_r_s": _rd / float(A.R_S),\n'
    '       "theta_star": float(A.R_S) / float(A.D_M),\n'
    '       "theta_D": _rd / float(A.D_M),\n'
    '       "Y_P": float(A._YP), "N_EFF": float(A.N_EFF), "OR": float(A.OR),\n'
    '       "Z_REC": float(A.Z_REC), "eta_rec": float(A.eta_rec),\n'
    '       "Z_START": (None if A.Z_START is None else float(A.Z_START))}\n'
    'print("@@" + json.dumps(out))\n')


def run(env):
    e = dict(os.environ)
    e.update({'OMP_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1'})
    e.pop('ZSTART', None)
    e.update(env)
    r = subprocess.run([sys.executable, '-c', CODE], capture_output=True, text=True, env=e,
                       timeout=2400)
    for ln in r.stdout.splitlines():
        if ln.startswith('@@'):
            return json.loads(ln[2:])
    raise SystemExit('  ⛔ no output: %s' % r.stderr[-2000:])


LEGS = {
    'control_repaired': {'ARM': 'lcdm'},
    'control_pre_repair': dict({'ARM': 'lcdm'}, **PRE),
    #: ⛭ the arm as `sec:coherence` reads it: both lengths carried to the visibility peak, which is
    #:   where `r = 0.9918` is quoted, so the ratio is arm-over-control and not a bare `r_D/r_s`.
    'cr_repaired': {'ARM': 'cr'},
    'cr_pre_repair': dict({'ARM': 'cr'}, **PRE),
    #: ⛭ the REFIT GRID's base, at the configuration `70`'s own census names for it -- not guessed
    #:   from the arm's defaults, which is why the first pass could not reach `302.889` and listed
    #:   the figure as fit-derived.  `r7093_70_configuration_census/census_table.md` records the
    #:   command verbatim, and it is the only place on this tree that does.
    'cr_refit_base_repaired': {'ARM': 'cr', 'CRH0': '68.60', 'CROM': '0.2973',
                               'ZSTART': '3e7', 'LEAFSCALES': '1'},
    'cr_refit_base_pre_repair': dict({'ARM': 'cr', 'CRH0': '68.60', 'CROM': '0.2973',
                                      'ZSTART': '3e7', 'LEAFSCALES': '1'}, **PRE),
}
MEAS = {k: run(v) for k, v in LEGS.items()}

#: ⛭ the paper lines, located by `grep -n` on the tracked text and NOT retyped from memory.
#:   `quoted` is the literal as the paper has it; `measured_old` is this instrument's own
#:   pre-repair value for the same quantity, so a paper figure that never was this instrument's
#:   shows up as a mismatch in that column rather than being carried silently.
ROWS = [
    {'paper': 'corpus/CR_cosmology.tex', 'line': 1270, 'quantity': 'the control`s l_A',
     'quoted': '301.375', 'leg': 'control', 'key': 'l_A'},
    {'paper': 'corpus/CR_cosmology.tex', 'line': 483, 'quantity': 'r_s, this side against the reference',
     'quoted': '144.0 against 144.4', 'leg': 'control', 'key': 'r_s'},
    {'paper': 'corpus/CR_cosmology.tex', 'line': 693, 'quantity': 'r_s, the same pair restated',
     'quoted': '144.0 against 144.4', 'leg': 'control', 'key': 'r_s'},
    {'paper': 'corpus/CR_cosmology.tex', 'line': 922, 'quantity': 'Y_P as a literal',
     'quoted': '0.2454', 'leg': 'control', 'key': 'Y_P'},
    {'paper': 'resources/P15_standalone/cosmology_prd.tex', 'line': 197,
     'quantity': 'Y_P as a literal (standalone)', 'quoted': '0.2454', 'leg': 'control', 'key': 'Y_P'},
    {'paper': 'corpus/CR_cosmology.tex', 'line': 293, 'quantity': 'N_eff quoted as the reference`s',
     'quoted': '3.044', 'leg': 'control', 'key': 'N_EFF'},
    {'paper': 'corpus/CR_cosmology.tex', 'line': 1299,
     'quantity': 'the refit grid`s CR base l_A, at the configuration 70`s census names',
     'quoted': '302.889', 'leg': 'cr_refit_base', 'key': 'l_A'},
]
#: ⛭ the signature `r = 0.9918` at `sec:coherence` line 495: NOT a bare `r_D/r_s`, which is
#:   `0.049` on this instrument, but the ARM-over-CONTROL ratio of `theta_D/theta_*`.  The label
#:   was checked for how many-to-one it is before the two were identified.
_ratio = {}
for _tag in ('pre_repair', 'repaired'):
    _ratio[_tag] = (MEAS['cr_%s' % _tag]['r_D_over_r_s'] / MEAS['control_%s' % _tag]['r_D_over_r_s'])
#: ⛔ NEITHER READING LANDS.  A bare `r_D/r_s` on this instrument is `0.049`; the arm-over-control
#:   ratio of `theta_D/theta_*` is `1.156`.  `0.9918` is within 15 per cent of neither, so the
#:   sentence at line 495 -- "with both lengths carried to the visibility peak, r = 0.9918" -- does
#:   NOT fix which quantity `r` is.  The row is reported UNRESOLVED with both tried readings, so
#:   the next seat does not repeat them, and the enumeration is incomplete until it is settled.
UNRESOLVED = [{
    'paper': _pp, 'line': _ln, 'quoted': '0.9918',
    'quantity': 'the diffusion signature r, at sec:coherence',
    'reading_tried_1': {'what': 'a bare r_D/r_s on the control',
                        'old': repr(float(MEAS['control_pre_repair']['r_D_over_r_s'])),
                        'new': repr(float(MEAS['control_repaired']['r_D_over_r_s']))},
    'reading_tried_2': {'what': '(theta_D/theta_*)_cr over (theta_D/theta_*)_control',
                        'old': repr(float(_ratio['pre_repair'])),
                        'new': repr(float(_ratio['repaired']))},
    'why_unresolved': 'neither reading is within 15 per cent of the quoted 0.9918',
} for _ln, _pp in ((495, 'corpus/CR_cosmology.tex'), (573, 'corpus/CR_cosmology.tex'),
                   (595, 'corpus/CR_cosmology.tex'),
                   (201, 'resources/P15_standalone/cosmology_prd.tex'))]

for _r in ROWS:
    _old = MEAS['%s_pre_repair' % _r['leg']][_r['key']]
    _new = MEAS['%s_repaired' % _r['leg']][_r['key']]
    _r['measured_old'] = repr(float(_old))
    _r['measured_new'] = repr(float(_new))
    _r['moves'] = bool(_old != _new)
    _r['relative_move'] = repr(float(_new / _old - 1.0)) if _old else None

#: ⛭ the figures a background run CANNOT re-derive, named with what re-deriving each takes.
#:   Nothing is printed in their NEW column, because a background number there would be a
#:   different quantity wearing the same name.
FIT_DERIVED = [
    {'paper': 'corpus/CR_cosmology.tex', 'lines': [39, 235, 849, 850, 921, 997, 1110, 1745],
     'quantity': 'the fitted comb, 298.5 against 298.4',
     'takes': 'a spectrum run and the comb fit on it, per arm'},
    {'paper': 'corpus/CR_cosmology.tex', 'lines': [135, 1063],
     'quantity': 'chi2 186.85 against 186.51, both arms` parameters refitted',
     'takes': 'the full-spectrum likelihood with both arms refitted'},
    {'paper': 'corpus/CR_cosmology.tex', 'lines': [1058, 1060],
     'quantity': 'chi2 186.135 against 186.007',
     'takes': 'the same likelihood at the second configuration'},
    {'paper': 'corpus/CR_cosmology.tex', 'lines': [1063, 1519, 1778],
     'quantity': 'the tilt 0.961', 'takes': 'a refit: n_s is a fitted parameter'},
    {'paper': 'resources/P15_standalone/cosmology_prd.tex', 'lines': [108, 236],
     'quantity': 'the BAO fit at H0 68.5',
     'takes': 'the baryon-acoustic fit re-run on the repaired background'},
    {'paper': 'resources/P15_standalone/cosmology_prd.tex', 'lines': [20, 199],
     'quantity': 'chi2 and the tilt, standalone copies of the corpus figures',
     'takes': 'whatever the corpus rows above take'},
]

out = {
    'item': 'r7996 ③ Ⓔ — the one enumeration: the corpus figures r7982-r7996 move',
    'legs': {k: {kk: repr(float(vv)) if isinstance(vv, float) else vv for kk, vv in v.items()}
             for k, v in MEAS.items()},
    'rows': ROWS,
    'fit_derived_not_re_derived_here': FIT_DERIVED,
    'unresolved_identification': UNRESOLVED,
    'enumeration_is_complete': False,
    'why_incomplete': ('the diffusion signature r = 0.9918 is quoted four times and its own '
                       'sentences do not fix which quantity it is, and the refit grid`s 302.889 '
                       'needs its configuration read off refit_grid185 -- so by Ⓔ② and S9 the '
                       'Z_REC retirement does NOT land in this revision'),
    'papers_not_edited': True,
}
print('@@' + json.dumps(out, sort_keys=True))
