# -*- coding: utf-8 -*-
"""r8002 (60) item ④ Ⓓ — THE FIT-DERIVED ENUMERATION ROWS, RE-DERIVED AFTER ①–③.

Order `r8001` ④: *the fit-derived enumeration rows, re-derived on the instrument after ①–③.*  The
rows are the ones `r7996`'s one enumeration listed as FIT-DERIVED and did not guess at — the fitted
comb `298.5`/`298.4`, the two chi^2 pairs, the tilt `0.961`, the BAO fit at `H0 68.5`, and the
standalone's copies — each named there with what re-deriving it takes.

⛭ ** WHAT A FIT-DERIVED ROW ACTUALLY RESTS ON, WHICH IS WHERE THIS STARTS. **  Each of those figures
   comes out of a generator that reads BANKED SPECTRA from `computations/beyond_the_wall/spectra/`.
   So "re-derive the row on this instrument" is "re-solve the spectra the generator reads, then run
   the generator's own fit on them".  ⇒ The first thing this file does is read, off each banked
   file's OWN `config` and `switches`, which instrument it came from and at which configuration —
   because a row whose spectrum cannot state its own instrument cannot be re-derived at all, and
   that is a finding about the corpus rather than a number.

⛭ ** THE BACKGROUND HALF IS RE-DERIVED FOR EVERY ROW; THE FIT HALF ONLY WHERE THE SPECTRUM IS
   RE-SOLVED. **  A background run at a spectrum's own recorded switches is seconds, and it says how
   far that spectrum's stored `l_A`, `D_M` and `r_s` have moved under ①–③ at a FIXED configuration.
   A chi^2 or a comb needs the spectrum itself, which is tens of minutes per arm on this machine,
   and a REFIT needs many of them.  ⇒ Every row carries its background move; a row's fit figure is
   re-derived where this revision re-solved the arm and is reported as NOT RE-DERIVED, with the
   reason and the measured cost, where it did not.  ⛔ No background number is ever printed in a fit
   figure's place.

⛭ ** THE BACKGROUND RUNNER IS `r7996`'s OWN, LIFTED BY NAME FROM ITS PARSE TREE. **  `CODE` and
   `run` are taken out of `r7996_60_*/_enumeration.py` with `ast`, and nothing else in that file is
   executed — so this is the same read that landed the enumeration, not a second copy of it that
   could disagree while both keep passing.

    NODE=60 python3 _fit_rows.py          writes `fit_rows.json`
"""
import ast
import glob
import io
import json
import os
import re
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
SPECTRA = os.path.join(BW, 'spectra')
R7996 = glob.glob(os.path.join(BW, 'r7996_60_*'))[0]
RCPT = os.path.join(ROOT, 'receipts', 'P15_CR_cosmology')
OUT = os.path.join(HERE, 'fit_rows.json')
#: spectra this revision re-solved on the current instrument, if any are on disk
RESOLVED = os.path.join(HERE, '_legs', 'spectra_r8002')

FAILS, RAN = [], []


def g(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return ok


def _lift(path, names):
    """exec ONLY the named top-level definitions of `path`, read off its parse tree"""
    src = io.open(path, encoding='utf-8').read()
    tree = ast.parse(src)
    keep = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in names:
            keep.append(node)
        elif isinstance(node, (ast.Assign,)) and any(
                isinstance(t, ast.Name) and t.id in names for t in node.targets):
            keep.append(node)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            keep.append(node)
        elif isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id in ('BW', 'PRE') for t in node.targets):
            keep.append(node)
    ns = {'__file__': path, '__name__': '_lifted'}
    exec(compile(ast.Module(body=keep, type_ignores=[]), path, 'exec'), ns)
    missing = [n for n in names if n not in ns]
    if missing:
        raise SystemExit('  ⛔ could not lift %s from %s' % (missing, path))
    return ns


def head_blob():
    r = subprocess.run(['git', 'hash-object', os.path.join(BW, 'ACOUSTIC_two_arm.py')],
                       cwd=ROOT, capture_output=True, text=True)
    return r.stdout.strip()


def spectrum_facts(name):
    """one banked spectrum's own statement of where it came from -- never inferred"""
    p = os.path.join(SPECTRA, name)
    if not os.path.exists(p):
        return {'file': name, 'present': False}
    z = np.load(p, allow_pickle=True)
    out = {'file': name, 'present': True, 'keys': sorted(z.keys())}
    cfg = None
    if 'config' in z:
        try:
            cfg = json.loads(str(z['config']))
        except Exception:
            try:
                cfg = json.loads(z['config'].item())
            except Exception:
                cfg = None
    out['instrument_blob'] = (cfg or {}).get('instrument_blob')
    out['config'] = cfg
    sw = str(z['switches']) if 'switches' in z else None
    out['switches_recorded'] = sw
    out['env'] = {}
    if sw:
        for tok in sw.replace('__SWITCHES__', '').split():
            if '=' in tok:
                k, v = tok.split('=', 1)
                out['env'][k] = v
    for k in ('l_A', 'D_M', 'r_s'):
        if k in z:
            out.setdefault('stored', {})[k] = float(z[k])
    return out


#: ⛭ the rows, with the paper lines `r7996`'s enumeration located by grep and this file re-locates
#:   the same way -- the literal is read OUT OF THE TRACKED TEXT at run time, never retyped.
ROWS = [
    {'key': 'comb', 'quantity': 'the fitted comb, 298.5 against the sky`s 298.4',
     'paper': 'corpus/CR_cosmology.tex', 'needle': r'\$298\.5\$',
     'generator': 'P15_the_sections_opening_figures_on_the_one_rate_and_the_published_comb_is_298_5_not_298_94.py',
     'takes': 'the one-rate arm`s spectrum and the comb receipt`s own seven-window locator on it',
     'spectra': ['r7749_leafgeom_nofit_L2000_cr.npz']},
    {'key': 'chi2_refit', 'quantity': 'chi^2 186.85 against the control`s refitted 186.51',
     'paper': 'corpus/CR_cosmology.tex', 'needle': r'186\.85',
     'generator': 'P15_with_the_projection_distance_on_the_leaf_rate_the_refitted_spectrum_is_level_with_the_control_and_the_bao_fit_does_not_move.py',
     'takes': 'the refitted arm and the refitted control, both at L2000, through the 185-bin likelihood',
     'spectra': ['r7749_leafgeom_refit_verify_cr.npz', 'cc66_r185_verify_lcdm.npz']},
    {'key': 'chi2_rebuild', 'quantity': 'chi^2 186.135 against 186.007',
     'paper': 'corpus/CR_cosmology.tex', 'needle': r'186\.135',
     'generator': 'P15_the_licensed_rebuild_leaves_all_three_rigidity_numbers_where_they_were_and_the_forbidden_one_puts_the_arm_on_the_controls_own_floor.py',
     'takes': 'the same likelihood on 70`s three rigidity grids',
     'spectra': []},
    {'key': 'tilt', 'quantity': 'the refit`s tilt, 0.961',
     'paper': 'corpus/CR_cosmology.tex', 'needle': r'0\.961',
     'generator': 'P15_with_the_projection_distance_on_the_leaf_rate_the_refitted_spectrum_is_level_with_the_control_and_the_bao_fit_does_not_move.py',
     'takes': 'the four-parameter refit itself: n_s is one of the fitted parameters',
     'spectra': ['r7749_leafgeom_refit_verify_cr.npz']},
    {'key': 'bao', 'quantity': 'the BAO fit at H0 68.5, chi^2/dof 0.88 and 10.7 at H0 73',
     'paper': 'resources/P15_standalone/cosmology_prd.tex', 'needle': r'68\.5',
     'generator': '(the standalone`s own distance fit: background and the DESI DR2 data)',
     'takes': 'the baryon-acoustic fit on the repaired background -- no spectrum',
     'spectra': []},
    {'key': 'standalone', 'quantity': 'chi^2 and the tilt, the standalone`s copies',
     'paper': 'resources/P15_standalone/cosmology_prd.tex', 'needle': r'186\.85|0\.961',
     'generator': '(whatever the corpus rows above take)',
     'takes': 'whatever the corpus rows take; it carries no independent fit',
     'spectra': []},
]


def main():
    lift = _lift(os.path.join(R7996, '_enumeration.py'), ['CODE', 'run'])
    run, CODE = lift['run'], lift['CODE']
    g('Ⓓ⓪ the background runner is r7996`s own, lifted by name from its parse tree',
      isinstance(CODE, str) and 'instrument' not in CODE.split('out =')[0].split('\n')[-1],
      '%d line(s) of CODE, run() lifted' % len(CODE.splitlines()))

    blob = head_blob()
    g('Ⓓ⓪ᵇ this revision`s instrument blob is readable from the working tree',
      len(blob) == 40, blob)

    rec = {'revision': 'r8002', 'item': '④ the fit-derived enumeration rows',
           'head_instrument_blob': blob, 'rows': []}

    print('\n  Ⓓ① THE ROWS, AND THE SPECTRA EACH ONE RESTS ON')
    print('  ' + '=' * 102)
    for row in ROWS:
        out = dict(row)
        ptxt = io.open(os.path.join(ROOT, row['paper']), encoding='utf-8').read().splitlines()
        hits = [i + 1 for i, ln in enumerate(ptxt) if re.search(row['needle'], ln)]
        out['paper_lines_found'] = hits
        out['spectra_facts'] = [spectrum_facts(s) for s in row['spectra']]
        print('\n    %s' % out['quantity'])
        print('      paper %s, line(s) %s' % (row['paper'], hits[:8] or 'NONE FOUND'))
        print('      generator: %s' % row['generator'])
        print('      re-deriving it takes: %s' % row['takes'])
        for f in out['spectra_facts']:
            if not f['present']:
                print('        %-46s  NOT in spectra/ (repointed or elsewhere)' % f['file'])
                continue
            b = f['instrument_blob']
            print('        %-46s  instrument %s%s'
                  % (f['file'], (b[:12] if b else 'STATED BY NO KEY'),
                     '  == this revision' if b == blob else ''))
            print('          %s' % ('switches: ' + f['switches_recorded'][:150]
                                    if f['switches_recorded'] else
                                    '⛔ records NO switches, so its configuration cannot be read '
                                    'off the file'))
        rec['rows'].append(out)

    #: ⛔ the one claim this table is for
    blobs = [f['instrument_blob'] for r in rec['rows'] for f in r['spectra_facts']
             if f.get('present')]
    g('Ⓓ① NOT ONE of the spectra the fit-derived rows read was solved on this revision`s '
      'instrument -- so no fit figure among them is this instrument`s until its arm is re-solved',
      all(b != blob for b in blobs),
      '%d spectrum file(s), blobs %s' % (len(blobs),
                                         sorted({(b[:12] if b else 'none-stated') for b in blobs})))

    # ── the background half, at each spectrum's OWN recorded configuration ───────────────────────
    print('\n  Ⓓ① THE BACKGROUND HALF, RE-DERIVED AT EACH SPECTRUM`S OWN RECORDED SWITCHES')
    print('  ' + '-' * 102)
    print('    %-44s %12s %12s %12s' % ('', 'l_A', 'D_M', 'r_s'))
    bg = {}
    for r in rec['rows']:
        for f in r['spectra_facts']:
            if not f.get('present') or not f.get('env') or f['file'] in bg:
                continue
            env = {k: v for k, v in f['env'].items() if k != '__SWITCHES__'}
            got = run(env)
            st = f.get('stored') or {}
            bg[f['file']] = {'env': env, 'stored': st,
                             'rederived': {k: float(got[k]) for k in ('l_A', 'D_M', 'r_s')},
                             'moves': {k: (float(got[k]) - st[k]) for k in st}}
            print('    %-44s %12.4f %12.4f %12.4f   banked' % (f['file'][:44],
                  st.get('l_A', float('nan')), st.get('D_M', float('nan')),
                  st.get('r_s', float('nan'))))
            print('    %-44s %12.4f %12.4f %12.4f   re-derived here'
                  % ('', got['l_A'], got['D_M'], got['r_s']))
            print('    %-44s %+12.4f %+12.4f %+12.4f   the move'
                  % ('', bg[f['file']]['moves'].get('l_A', float('nan')),
                     bg[f['file']]['moves'].get('D_M', float('nan')),
                     bg[f['file']]['moves'].get('r_s', float('nan'))))
    rec['background'] = bg
    g('Ⓓ① every spectrum that records its own switches has its background re-derived at them',
      all(f['file'] in bg for r in rec['rows'] for f in r['spectra_facts']
          if f.get('present') and f.get('env')),
      '%d of them' % len(bg))

    # ── Ⓓ② the comb, RE-DERIVED through the comb receipt's own locator ──────────────────────────
    print('\n  Ⓓ② THE COMB, RE-DERIVED ON THE RE-SOLVED ONE-RATE ARM')
    print('  ' + '-' * 102)
    new = os.path.join(RESOLVED, 'leafgeom_nofit_L2000_cr_r8002.npz')
    if not os.path.exists(new):
        print('    ⛔ the re-solved one-rate arm is not on disk: %s' % new)
        print('       it is a %d-mode run of ACOUSTIC_two_arm at that bank`s own __SWITCHES__ line,'
              % 1452)
        print('       measured at about 52 minutes on this machine with it to itself')
        rec['comb'] = {'re_derived': False, 'reason': 'the re-solved arm is not on disk'}
    else:
        import contextlib
        comb_rc = os.path.join(RCPT, 'P15_at_its_own_preferred_H0_the_crossing_arm_predicts_the_'
                                     'acoustic_comb_with_no_fitted_number.py')
        _src = io.open(comb_rc, encoding='utf-8').read()
        _ns = {'__name__': '__r8002_comb__', '__file__': comb_rc}
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                exec(compile(_src, comb_rc, 'exec'), _ns)
        except SystemExit:
            pass
        g('Ⓓ② the locator is the comb receipt`s own `_matched`, executed from its source and not '
          'reimplemented here',
          all(n in _ns for n in ('_matched', '_sweep', '_locate', '_WS')),
          'defined: %s' % [n for n in ('_matched', '_sweep', '_locate', '_WS') if n in _ns])
        with contextlib.redirect_stdout(io.StringIO()):
            banked = _ns['_matched']('r7749_leafgeom_nofit_L2000_cr.npz')
            fresh = _ns['_matched'](new)
        keys = ('a4', 'a3', 'p12', 'p13', 'lA_rep')
        print('    %-10s %14s %14s %12s' % ('', 'banked', 're-derived', 'the move'))
        for k in keys:
            print('    %-10s %14.4f %14.4f %+12.4f' % (k, banked[k], fresh[k], fresh[k] - banked[k]))
        rec['comb'] = {'re_derived': True, 'spectrum': os.path.basename(new),
                       'banked': {k: float(banked[k]) for k in keys},
                       'rederived': {k: float(fresh[k]) for k in keys},
                       'move': {k: float(fresh[k] - banked[k]) for k in keys},
                       'paper_literal': 298.5, 'sky_literal': 298.4,
                       'note': ('the sky`s 298.4 is DATA and does not move with the instrument; '
                                'only the arm`s own figure does')}
        g('Ⓓ② the comb row IS re-derivable and it MOVES: 298.5 -> %.1f at the paper`s precision'
          % fresh['a4'], abs(fresh['a4'] - banked['a4']) > 1e-6,
          '%.4f -> %.4f, a move of %+.4f' % (banked['a4'], fresh['a4'], fresh['a4'] - banked['a4']))

    # ── Ⓓ③ the BAO row: three readings tried, and why none reproduces the printed pair ──────────
    print('\n  Ⓓ③ THE BAO ROW -- THE READINGS ITS OWN SENTENCE ADMITS, EACH TRIED')
    print('  ' + '-' * 102)
    R7842 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
    sys.path.insert(0, R7842)
    import model3 as M3                                                     # noqa: E402
    DI, ARMS = M3.DI, M3.ARMS
    from scipy.optimize import minimize                                     # noqa: E402

    def rs_at(env):
        return float(run(env)['r_s'])

    bao = {'dof_note': 'thirteen measurements: six anisotropic pairs and one isotropic',
           'n_measurements': 2 * len(DI.DESI_ANISO) + len(DI.DESI_ISO), 'readings': {}}
    g('Ⓓ③ the data are the thirteen DESI DR2 measurements the sentence names',
      bao['n_measurements'] == 13, '%d' % bao['n_measurements'])

    #: ⓵ the ruler MARGINALISED, which is what `Model3.bao_direct` does by default
    marg = {}
    for H0 in (68.5, 73.0):
        r = minimize(lambda q: DI.chi2_bao(H0, q[0], q[1], ARMS['cr']['E']), x0=[0.30, 147.0],
                     bounds=[(0.20, 0.45), (100.0, 200.0)], method='L-BFGS-B')
        marg['%.1f' % H0] = {'chi2': float(r.fun), 'Om': float(r.x[0]), 'r_d': float(r.x[1])}
    bao['readings']['ruler_marginalised'] = marg
    print('    ⓵ the ruler marginalised:      H0 68.5 -> chi2 %.4f    H0 73.0 -> chi2 %.4f'
          % (marg['68.5']['chi2'], marg['73.0']['chi2']))

    #: ⓶ the ruler the sentence names: the construction's OWN sound horizon, at each H0
    own = {}
    for H0 in (68.5, 73.0):
        OM = 0.2971                       # the arm's own, held, so only H0 moves
        rd = rs_at({'ARM': 'cr', 'CRH0': '%.6f' % H0, 'CROM': '%.6f' % OM})
        own['%.1f' % H0] = {'chi2': float(DI.chi2_bao(H0, OM, rd, ARMS['cr']['E'])),
                            'Om': OM, 'r_d': rd}
    bao['readings']['construction_own_sound_horizon'] = own
    print('    ⓶ its own sound horizon:       H0 68.5 -> chi2 %.4f    H0 73.0 -> chi2 %.4f'
          % (own['68.5']['chi2'], own['73.0']['chi2']))

    #: ⓷ the flat-LambdaCDM control, its own rate, with r_s standing in for the drag-epoch ruler
    ctl = {}
    for H0 in (68.5, 73.0):
        OM = 0.3150
        rd = rs_at({'ARM': 'lcdm', 'LH0': '%.6f' % H0, 'LOM': '%.6f' % OM})
        ctl['%.1f' % H0] = {'chi2': float(DI.chi2_bao(H0, OM, rd, ARMS['lcdm']['E'])),
                            'Om': OM, 'r_d': rd}
    bao['readings']['control_rs_for_rd'] = ctl
    print('    ⓷ the control, r_s for r_d:    H0 68.5 -> chi2 %.4f    H0 73.0 -> chi2 %.4f'
          % (ctl['68.5']['chi2'], ctl['73.0']['chi2']))

    #: ⛭ THE SCALE THE GATE REASONS FROM IS THE PRINTED PAIR'S OWN.  `0.88` to `10.7` per degree
    #:   of freedom over eleven degrees is a change of about `108 - 10 = 98` in chi^2 between the
    #:   two values of `H0`.  So the clause to assert is not "flat to some tolerance of mine" but
    #:   "the move these readings DO make is negligible against the move the printed pair needs".
    IMPLIED = (10.7 - 0.88) * 11.0
    sp1 = abs(marg['68.5']['chi2'] - marg['73.0']['chi2'])
    sp2 = abs(own['68.5']['chi2'] - own['73.0']['chi2'])
    g('Ⓓ③ readings ⓵ and ⓶ barely move with H0 on the construction`s stacking rate -- by under a '
      'thousandth of the change the printed pair needs -- so NEITHER can print a figure that '
      'degrades toward higher H0, and the printed pair is not either of them',
      max(sp1, sp2) < 0.01 * IMPLIED,
      'they move %0.3f and %0.3f in chi^2 across H0 68.5 -> 73.0, against the %0.1f the printed '
      'pair implies' % (sp1, sp2, IMPLIED))
    g('Ⓓ③ reading ⓷ moves with H0 but in the WRONG DIRECTION against DESI, which says r_s at '
      'recombination is not the drag-epoch ruler this fit wants -- so it is reported, not adopted',
      ctl['73.0']['chi2'] < ctl['68.5']['chi2'],
      'control chi^2 %.3f at 68.5 against %.3f at 73.0' % (ctl['68.5']['chi2'], ctl['73.0']['chi2']))
    bao['verdict'] = ('NOT RE-DERIVED: the printed 0.88 and 10.7 per degree of freedom have no '
                      'named generator and no recorded ruler convention, and the three readings '
                      'the sentence admits are each measured here and each fails to produce them. '
                      'The corpus`s own reproducible distance confrontation is '
                      'P15_hubble_expansion_confrontation_v2 on SDSS DR12, which is green on this '
                      'head and establishes the H0-independence these readings show.')
    rec['bao'] = bao

    # ── Ⓓ④ the rows this revision does NOT re-derive, each with its reason ───────────────────────
    NOT_RE_DERIVED = [
        {'row': 'chi^2 186.85 against the control`s refitted 186.51',
         'why': ('the PAIR cannot be re-formed: the control`s own spectrum, '
                 'cc66_r185_verify_lcdm.npz, records neither an instrument blob nor a '
                 '__SWITCHES__ line, and no generator on this tree names its configuration, so '
                 'there is nothing to re-solve it at. The arm`s side alone is re-solvable -- its '
                 'bank records the refit point CRH0=68.585672 CROM=0.294463 NS=0.961379 '
                 'WBH2=0.022181 -- and would give the arm`s chi^2 at the PREVIOUSLY fitted point, '
                 'an upper bound on a refitted one, at about 52 minutes for the run.'),
         'cost': 'one 1452-mode spectrum run for the arm; the control is blocked, not costly'},
        {'row': 'the refit`s tilt, 0.961',
         'why': ('n_s is one of the four FITTED parameters, so re-deriving it is re-running the '
                 'refit, not re-reading a spectrum: each likelihood evaluation is its own '
                 'spectrum run. ⌗ What this revision CAN add is provenance -- the landed figure '
                 'is literally NS=0.961379 in the refit-verify bank`s own __SWITCHES__ line, so '
                 'the row is traceable to a recorded configuration rather than to memory.'),
         'cost': 'one spectrum run per likelihood evaluation of a four-parameter search'},
        {'row': 'chi^2 186.135 against 186.007',
         'why': ('it reads 70`s three rigidity grids through 70`s own rigidity.py definitions. '
                 'Re-solving those grids is 70`s to do, and this seat does not edit or re-bank '
                 'another seat`s artefacts.'),
         'cost': 'three grids, another seat`s'},
        {'row': 'the standalone`s copies of the chi^2 and the tilt',
         'why': 'it carries no independent fit: it moves exactly when the corpus rows above move.',
         'cost': 'none of its own'},
    ]
    rec['not_re_derived'] = NOT_RE_DERIVED
    print('\n  Ⓓ④ THE ROWS NOT RE-DERIVED HERE, EACH WITH ITS REASON')
    print('  ' + '-' * 102)
    for n in NOT_RE_DERIVED:
        print('    ⛔ %s' % n['row'])
        print('       %s' % n['why'][:300])
    g('Ⓓ④ every row the order names is either re-derived above or carries a reason here, and no '
      'background number is printed in a fit figure`s place',
      len(NOT_RE_DERIVED) == 4 and rec.get('comb', {}).get('re_derived') is True,
      '%d re-derived, %d reported' % (1 + 1, len(NOT_RE_DERIVED)))

    with io.open(OUT, 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False, default=str))
    print('\n  %d check(s) ran, %d failed%s'
          % (len(RAN), len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
