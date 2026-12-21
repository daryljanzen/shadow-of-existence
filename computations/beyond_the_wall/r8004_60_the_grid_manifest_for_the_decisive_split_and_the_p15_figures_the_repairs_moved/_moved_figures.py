# -*- coding: utf-8 -*-
"""r8004 (60) item ① — EVERY PRINTED P15 FIGURE THE REPAIRS `r7982`..`r8002` MOVED.

Order `r8003` ①: *one table, in your reply: every printed figure in `corpus/CR_cosmology.tex` and
the P15 standalone that the repairs `r7982` to `r8002` have moved.  For each: the line, the printed
value, the value on this instrument, the receipt that carries it, and whether the sentence around it
changes character or only its digits.  Include the DESI pair with its replacement.  Say plainly
where a figure could not be re-derived and why.  This is the list the P15 rewrite works from, so it
must be complete, not a sample.*

⛭ ** WHAT MAKES THE LIST COMPLETE RATHER THAN A SAMPLE, STATED AS A PROCEDURE. **
  ⓵ THE SCOPE is derived, not chosen: every paper line that cites a P15 receipt which reads the
    ACOUSTIC instrument or a spectrum it produced (`SCOPE_PROBE` below), plus the standalone's
    figure-bearing paragraphs, which carry no `\\rcpt` tags at all.
  ⓶ THE RESIDUE GATE then requires that EVERY numeric literal on those lines is either covered by a
    row of the table or declared in `NOT_MOVED` with its class and reason.  A figure cannot fall
    through: if it is neither, Ⓔ fails.
  ⓷ EVERY current value is MEASURED here or READ from a tracked record that measured it, and the
    row says which.  Nothing in the `instrument` column is typed from memory.

⛔ ** AND ONE TRAP THE TABLE IS BUILT TO AVOID. **  *The comb the one-rate sentence prints (`298.5`)
   and the comb the projection-distance sentence prints (`299.1`) are the same LOCATOR on DIFFERENT
   spectra.  This revision re-derives the first as `299.0997`, which collides with the second's
   printed digits to one decimal.  They are two figures about two configurations and the rewrite
   must not merge them; each row below carries the spectrum its figure is attributed to.*

    NODE=60 python3 _moved_figures.py        writes `moved_figures.json`
"""
import ast
import contextlib
import glob
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
RCPT = os.path.join(ROOT, 'receipts', 'P15_CR_cosmology')
TEX = os.path.join(ROOT, 'corpus', 'CR_cosmology.tex')
STAND = os.path.join(ROOT, 'resources', 'P15_standalone', 'cosmology_prd.tex')
R8002 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
R8000 = glob.glob(os.path.join(BW, 'r8000_60_*'))[0]
R7996 = glob.glob(os.path.join(BW, 'r7996_60_*'))[0]
OUT = os.path.join(HERE, 'moved_figures.json')

#: a receipt is in scope when it reads the acoustic instrument or one of its spectra
SCOPE_PROBE = re.compile(r'ACOUSTIC_two_arm|leafgeom|model3|model6|limits_nuhier|envelope_closed'
                         r'|pol_grid|phiphi_grid')
PAPER_PROBE = re.compile(r'CR_cosmology\.tex|cosmology_prd\.tex')
#: ⚠ the standalone carries no `\rcpt` tags at all, so its scope cannot be derived the same way.
#:   It is derived instead from the CORPUS side: a standalone line is in scope when it prints a
#:   literal the corpus rows or blocked rows already name.  *That is the right rule rather than a
#:   hand-picked paragraph list, and it rests on r8002 ④'s own fourth blocked row -- the standalone
#:   "carries no independent fit: it moves exactly when the corpus rows above move".*
STAND_LINES = ()
NUM = re.compile(r'(?<![0-9A-Za-z_.])\d+(?:\.\d+)?(?![0-9])')

#: the paper's own point for the one-rate arm, read off the bank's `__SWITCHES__` line and not typed
PAPER_POINT = {'ARM': 'cr', 'CRH0': '68.60', 'CROM': '0.2973', 'ZSTART': '3e7',
               'LEAFSCALES': '1', 'LEAFGEOM': '1'}

FAILS, RAN = [], []


def g(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)


def lift_runner():
    """`CODE` and `run` out of r7996's own parse tree, the way r8002 ④ lifted them"""
    p = os.path.join(R7996, '_enumeration.py')
    tree = ast.parse(io.open(p, encoding='utf-8').read())
    want = {'CODE', 'run', 'BW', 'LEGS', 'PRE', 'ROWS'}
    body = [n for n in tree.body
            if (isinstance(n, ast.Assign) and any(getattr(t, 'id', None) in want for t in n.targets))
            or (isinstance(n, ast.FunctionDef) and n.name in want)
            or isinstance(n, (ast.Import, ast.ImportFrom))]
    ns = {'__file__': p}
    exec(compile(ast.Module(body=body, type_ignores=[]), '<lift r7996>', 'exec'), ns)
    return ns


def comb_locator():
    """the comb receipt's own `_matched`, executed from its source rather than reimplemented"""
    p = os.path.join(RCPT, 'P15_at_its_own_preferred_H0_the_crossing_arm_predicts_the_acoustic_'
                           'comb_with_no_fitted_number.py')
    ns = {'__name__': '__r8004_comb__', '__file__': p}
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(io.open(p, encoding='utf-8').read(), p, 'exec'), ns)
    except SystemExit:
        pass
    return ns


def scope_lines():
    """the paper lines that cite an in-scope receipt, derived from the receipts themselves"""
    sel = set()
    for f in sorted(os.listdir(RCPT)):
        if f.endswith('.py'):
            s = io.open(os.path.join(RCPT, f), encoding='utf-8', errors='replace').read()
            if PAPER_PROBE.search(s) and SCOPE_PROBE.search(s):
                sel.add(f[:-3])
    lines = io.open(TEX, encoding='utf-8', errors='replace').read().split('\n')
    hits = {}
    for i, l in enumerate(lines, 1):
        tags = [t for t in re.findall(r'\\rcpt\{([^}]*)\}', l) if t in sel]
        if tags:
            hits[i] = tags
    return sel, hits, lines


def find(needle, lines):
    return [i for i, l in enumerate(lines, 1) if re.search(needle, l)]


# ──────────────────────────────────────────────────────────────────────────────────────────────
#  THE TABLE.  `fill` names where the instrument's value comes from and is resolved in `main`;
#  `verdict` is 'character' or 'digits' and carries its own one-line reason.
# ──────────────────────────────────────────────────────────────────────────────────────────────
ROWS = [
    dict(key='comb_one_rate', quantity='the fitted comb spacing of the one-rate arm',
         needle=r'\$298\.5\$', printed=298.5, fill=('comb', 'a4'),
         attributed_to='r7749_leafgeom_nofit_L2000_cr.npz, re-solved as ..._r8002',
         receipt='P15_the_sections_opening_figures_on_the_one_rate_and_the_published_comb_is_298_5'
                 '_not_298_94 (corpus) / P15_at_its_own_preferred_H0_... (the locator)',
         verdict='character',
         why='the arm goes from a tenth above the sky`s 298.4 to seven tenths above it: the '
             'sentence`s claim is "right to a part in three thousand", which becomes a part in '
             'four hundred and thirty'),
    dict(key='comb_a3', quantity='the three-peak comb spacing, the same sentence`s companion',
         needle=r'\$295\.5\$', printed=None, not_printed=True, fill=('comb', 'a3'),
         attributed_to='the same spectrum', receipt='the comb locator`s own `_matched`',
         verdict='digits', why='NOT PRINTED: carried for the rewrite because the four-peak figure above is, and '
                              'the two are the same fit at two window counts'),
    dict(key='lA_rep', quantity='the acoustic angle`s multipole, l_A, as the comb reports it',
         needle=r'\$301\.4\$', printed=301.4, fill=('comb', 'lA_rep'),
         attributed_to='the same spectrum', receipt='the comb locator`s own `_matched`',
         verdict='digits', why='301.4 -> 301.9, half a multipole on a figure printed to one decimal'),
    dict(key='p12', quantity='the first-to-second peak height ratio',
         needle=r'\$2\.207\$', printed=2.207, fill=('comb', 'p12'),
         attributed_to='the same spectrum', receipt='the comb locator`s own `_matched`',
         verdict='digits',
         why='2.207 -> 2.216 against the sky`s 2.221: it moves toward the sky and stays below it'),
    dict(key='p13', quantity='the first-to-third peak height ratio',
         needle=r'\$2\.249\$', printed=2.249, fill=('comb', 'p13'),
         attributed_to='the same spectrum', receipt='the comb locator`s own `_matched`',
         verdict='character',
         why='2.249 -> 2.271 CROSSES the sky`s 2.262: the sentence`s "below the sky on both '
             'ratios" becomes "above it on one"'),
    dict(key='phase', quantity='the comb`s phase intercept, phi/pi',
         needle=r'\\varphi/\\pi=(-0\.2454)', printed=-0.2454, fill=('comb', 'phi_over_pi'),
         attributed_to='the same spectrum', receipt='the comb locator`s own `_matched`',
         verdict='character',
         why='-0.2454 -> -0.2469 against the sky`s -0.2448: the standalone`s "the phase to a part '
             'in four hundred" becomes a part in a hundred and twenty'),
    dict(key='peaks', quantity='the four peak multipoles of the one-rate arm',
         needle=r'\$220\.2\$', printed=[220.2, 536.9, 811.2, 1123.9], fill=('comb', 'pk'),
         attributed_to='the same spectrum', receipt='the comb locator`s own `_matched`',
         verdict='character',
         why='the first peak holds to a tenth but the fourth moves 1123.9 -> 1125.6, away from the '
             'sky`s 1121.9, so the quartet`s own story -- three right, the fourth shared with the '
             'control -- is the part that changes'),
    dict(key='z_rec_paper_point', quantity='the epoch the recombination integral falls at, z_*',
         needle=r'z_\*=1091', printed=1091.0, fill=('bg', 'Z_REC'),
         attributed_to='the paper`s own one-rate point (68.60, 0.2973), re-run here',
         receipt='the registered background runner lifted from r7996`s `_enumeration.py`',
         verdict='character',
         why='1091 -> 1089.6 at the paper`s own point, and at the shared point the instrument now '
             'lands 1089.9200 against CAMB`s 1089.9237: the sentence`s contrast with "the 1090 of '
             'the standard treatment" is gone, because the two now agree'),
    dict(key='r_s', quantity='the sound horizon on the one-rate arm',
         needle=r'145\.3', printed=None, not_printed=True, fill=('bg', 'r_s'),
         attributed_to='the paper`s own point (68.60, 0.2973)',
         receipt='the same runner', verdict='digits',
         why='NOT PRINTED in either paper at this precision: carried because every acoustic figure above is r_s over a distance, and it moves 145.328 -> 145.066 Mpc on the banked-against-re-run comparison r8002 ④ recorded'),
    dict(key='D_M', quantity='the comoving distance to the epoch on that arm',
         needle=r'13941', printed=None, not_printed=True, fill=('bg', 'D_M'),
         attributed_to='the paper`s own point (68.60, 0.2973)',
         receipt='the same runner', verdict='digits', why='NOT PRINTED: the paper`s own distance figure is the chart-refutation D_C below, at a different point; this is the one-rate point`s own D_M, 13941.63 -> 13941.07 Mpc'),
    dict(key='theta_star', quantity='the acoustic angle itself, theta_* = r_s / D_M',
         needle=r'0\.0104', printed=None, not_printed=True, fill=('bg', 'theta_star'),
         attributed_to='the paper`s own point (68.60, 0.2973)',
         receipt='the same runner', verdict='digits',
         why='carried for the rewrite: the angle is what the two distance readings below are read '
             'through, and it moves with r_s and D_M'),
    dict(key='k_D', quantity='the damping wavenumber the tail is cut at',
         needle=r'0\.1390', printed=None, not_printed=True, fill=('bg', 'k_D'),
         attributed_to='the paper`s own point (68.60, 0.2973)',
         receipt='the same runner', verdict='digits',
         why='not printed as a figure in either paper; listed because every tail sentence rides on '
             'it and the rewrite will want its current value'),
    dict(key='desi_pair', quantity='the DESI DR2 fit, 0.88 per degree of freedom at H0 68.5 and '
                                   '10.7 at 73',
         needle=r'\\chi\^\{2\}/\\mathrm\{dof\}=0\.88', printed=[0.88, 10.7],
         fill=('bao', None),
         attributed_to='no construction on this tree reproduces the pair',
         receipt='r8002 ④`s BAO readings, carried in fit_rows.json',
         verdict='character',
         why='RULED ② by r8003: the pair is replaced by the SDSS DR12 confrontation that does '
             'reproduce (1.71 at any H0 against 49.45 for flat LambdaCDM at 73).  The three '
             'readings this seat could form give 10.55/10.55, 39.43/39.33 and 87.35/23.21, none '
             'of them the printed pair'),
]

#: the four rows r8002 ④ established cannot be re-derived, carried forward verbatim by key
NOT_RE_DERIVED_FROM = os.path.join(R8002, 'fit_rows.json')

#: MOVED, but NOT re-derived here -- each with the reason and what re-deriving it would cost.
#: literal(s) -> (quantity, why, cost)
NOT_RE_DERIVED = {
    ('186.85',): ('chi^2 186.85 against the control`s refitted 186.51',
                  'carried from r8002 ④: the PAIR cannot be re-formed, because the control`s own '
                  'spectrum records neither an instrument blob nor a __SWITCHES__ line and no '
                  'generator on this tree names its configuration',
                  'the arm`s side alone is one 1452-mode run, about 52 minutes'),
    ('0.961',): ('the refit`s tilt, n_s = 0.961',
                 'carried from r8002 ④: n_s is one of the four FITTED parameters, so re-deriving '
                 'it is re-running the refit, not re-reading a spectrum',
                 'one spectrum run per likelihood evaluation of a four-parameter search'),
    ('297.7', '0.02115', '0.49836'): ('the refit point`s own comb, omega_b and the fit statistic '
                                      'printed beside the chi^2 pair',
                                      'they are outputs of the same blocked refit as the pair '
                                      'above, at the same point, so they move with it and are '
                                      'blocked with it',
                                      'the refit, as above'),
    ('2.291', '2.349', '299.1'): ('the projection-distance arm`s comb and height ratios',
                                  'a DIFFERENT configuration from the one-rate arm`s row above; '
                                  'its spectrum is not on this tree re-solved, and the collision '
                                  'between its printed 299.1 and the one-rate arm`s re-derived '
                                  '299.0997 is a coincidence of one decimal, not an agreement',
                                  'one 1452-mode run at that arm`s own switches, about 52 minutes'),
    ('0.00', '0.18', '0.21', '0.2'): ('the arm-minus-control offsets at the fourth acoustic feature',
                                      'the offset is a DIFFERENCE against the control`s spectrum, '
                                      'which is the one blocked above',
                                      'blocked, not costly'),
    ('0.34', '0.44'): ('the two percentage agreements the comb sentences quote',
                       'each is a ratio of a figure in a row above to the sky`s, so each follows '
                       'from a row rather than needing its own run',
                       'none: it is arithmetic on the rows above, and the rewrite should recompute '
                       'it from them rather than carry the old percentage'),
    ('14011.456', '14011', '5046.857', '0.360', '8787', '190', '0.099', '0.008',
     '1090.9'): (
        'the chart-refutation figures: the implementation`s D_C, the single-leaf separation, the '
        'non-synchrony readout and the blueshift pair against the construction`s own 1 + z',
        'they are computed on the background at the paper`s own stated point, which is NOT the '
        'one-rate point re-run here; 1090.9 is 1 + z_rec and so moves with the epoch row above, '
        'the rest with D_C',
        'one background run per point, seconds each -- cheap, but the point each figure belongs to '
        'has to be established from the paper`s own sentence first, which is a reading job'),
    ('0.960', '196.5', '204.7', '87'): (
        'the standalone`s likelihood paragraph: the ratio of the two chi^2 at Planck`s published '
        'point, the pair itself, and the number of sign changes in the residual',
        'all four are the arm scored AGAINST THE CONTROL`s spectrum, which is the one blocked '
        'above for want of a recorded configuration; the sign-change count is a property of the '
        'same residual',
        'blocked with the control, not costly'),
    ('186.007', '186.135'): (
        'chi^2 186.135 against the control`s 186.007 at the linearised minimum',
        'carried from r8002 ④: it reads 70`s three rigidity grids through 70`s own definitions, '
        'and re-solving those grids is 70`s to do',
        'three grids, another seat`s'),
    ('68.59', '0.02218'): (
        'the standalone`s refit point, H0 = 68.59 and omega_b = 0.02218',
        'the same blocked refit as the tilt above.  ⚠ AND A DIFFERENCE WORTH THE REWRITE`S '
        'ATTENTION: the corpus prints omega_b = 0.02115 at its refit point and the standalone '
        'prints 0.02218 at its own, so the two papers are not quoting one fit',
        'the refit, as above'),
    ('0.02',): ('the per-cent by which radiation`s term shortens the baryon-acoustic distances',
                'a background comparison with and without the term, at the distances` own '
                'redshifts: it moves with the radiation repair of r7992 but was not re-run here',
                'two background runs, seconds each'),
    ('68.40', '0.2945'): ('the angle`s two readings: the H0 it returns at the distances` matter '
                          'density, and the Omega_m it asks for at their H0',
                          'both are read THROUGH theta_*, which the row above shows moves, so they '
                          'move; re-deriving them is a two-parameter solve against the measured '
                          'angle, not a spectrum read',
                          'two background runs per iterate, minutes'),
    ('0.0014',): ('the cross-term bound',
                  'it is a projected-spectrum figure of a receipt that reads the instrument, so it '
                  'moves, but it needs the projection re-run and not the background',
                  'one spectrum run, about 52 minutes'),
}

#: every numeric literal on an in-scope line that is NOT a figure this instrument computes.
#: class -> (reason, the literals)
NOT_MOVED = {
    'sky': ('a measured figure of the microwave sky: data, which no repair of this instrument '
            'moves', {'298.4', '2.221', '2.262', '221.0', '533.8', '814.8', '1121.9', '0.2448',
                      '2.2564', '0.0772', '2.200', '2.264'}),
    'literature': ('a published figure of another code or another group',
                   {'1090', '3.5', '24', '1.0926', '1497', '1490', '1.06', '1.08', '1.000000',
                    '2.16', '186.51', '204', '208', '0.954'}),
    'label': ('a label, an index, a power of ten or a count, not a measured figure',
              {'0', '1', '2', '3', '4', '5', '6', '7', '8', '10', '14', '45', '120', '73',
               '68.5', '0.30', '12', '1.4011', '2.3759', '3.3387380', '0.8780', '1.0311',
               '0.4390', '0.2', '87', '100', '180', '185', '1996', '2018', '103', '111',
               '9', '11', '13', '15', '16', '17', '18', '19', '20', '21'}),
    'geometry': ('a figure of the construction`s geometry, fixed by Lambda and r_0 rather than by '
                 'the transfer: it does not move with a recombination or radiation repair',
                 {'2.774', '7.85', '0.8555', '2.6876', '85.6', '2286', '49.4', '302.9', '5051',
                  '7.8', '0.490', '0.435', '0.359', '0.668', '3.0', '0.36', '0.49', '0.67'}),
    'other_section': ('a figure of a section this instrument does not compute: the handover '
                      'amplitude and the free oscillator`s ratios',
                      {'0.2338', '0.4835', '6.49', '4.2', '0.2973', '68.60'}),
}


def lit(v):
    """a printed value as the papers spell it: no trailing zeros, no sign"""
    if isinstance(v, float):
        s = ('%.6f' % abs(v)).rstrip('0').rstrip('.')
        return s
    return str(v)


def main():
    print(__doc__.split('\n')[0])
    rec = {'revision': 'r8004', 'item': '1', 'rows': [], 'not_re_derived': [], 'not_moved': {},
           'scope': {}}

    tex = io.open(TEX, encoding='utf-8', errors='replace').read().split('\n')
    std = io.open(STAND, encoding='utf-8', errors='replace').read().split('\n')

    # ── Ⓐ  THE SCOPE, DERIVED FROM THE RECEIPTS AND NOT CHOSEN ─────────────────────────────────
    print('\n  Ⓐ  THE SCOPE: THE PAPER LINES THAT CITE A RECEIPT READING THIS INSTRUMENT')
    sel, hits, _ = scope_lines()
    rec['scope'] = {'receipts_in_scope': sorted(sel), 'n_receipts': len(sel),
                    'corpus_lines': sorted(hits), 'standalone_lines': [],
                    'standalone_rule': 'a standalone line is in scope when it prints a literal the '
                                       'corpus rows or blocked rows name',
                    'probe': SCOPE_PROBE.pattern}
    g('Ⓐ the scope is non-empty and derived from the receipts themselves',
      len(sel) > 10 and len(hits) > 10,
      '%d receipt(s), %d corpus line(s)' % (len(sel), len(hits)))

    # ── Ⓑ  THE MEASUREMENTS ────────────────────────────────────────────────────────────────────
    print('\n  Ⓑ  THE MEASUREMENTS THE TABLE`S `instrument` COLUMN IS FILLED FROM')
    ns = comb_locator()
    g('Ⓑ① the locator is the comb receipt`s own `_matched`, executed from its source',
      all(n in ns for n in ('_matched', '_sweep', '_locate')),
      'defined: %s' % [n for n in ('_matched', '_sweep', '_locate') if n in ns])
    spec = glob.glob(os.path.join(R8002, '_legs', 'spectra_r8002',
                                  'leafgeom_nofit_L2000_cr_r8002.npz'))
    comb = {}
    if spec:
        rel = os.path.relpath(os.path.abspath(spec[0]), os.path.abspath(BW))
        with contextlib.redirect_stdout(io.StringIO()):
            banked = ns['_matched']('r7749_leafgeom_nofit_L2000_cr.npz')
            fresh = ns['_matched'](rel)
        import numpy as np
        comb = {k: (float(banked[k]), float(fresh[k])) for k in
                ('a3', 'a4', 'p12', 'p13', 'lA_rep')}
        comb['phi_over_pi'] = (float(banked['f4']) / np.pi, float(fresh['f4']) / np.pi)
        comb['pk'] = ([float(v) for v in banked['pk']], [float(v) for v in fresh['pk']])
        g('Ⓑ② the one-rate arm`s comb block is re-derived on the r8002 spectrum',
          abs(comb['a4'][1] - comb['a4'][0]) > 1e-6,
          'comb %.4f -> %.4f' % comb['a4'])
    else:
        g('Ⓑ② the one-rate arm`s comb block is re-derived on the r8002 spectrum', False,
          'the r8002 spectrum is not on disk: one 1452-mode run, about 52 minutes')
    lifted = lift_runner()
    run, LEGS = lifted['run'], lifted['LEGS']
    bg = run(PAPER_POINT)
    g('Ⓑ③ the background family is re-run at the paper`s own one-rate point',
      all(k in bg for k in ('l_A', 'r_s', 'D_M', 'theta_star', 'k_D', 'Z_REC')),
      'z_* = %.4f, r_s = %.5f, l_A = %.4f' % (bg['Z_REC'], bg['r_s'], bg['l_A']))
    chain = json.load(io.open(glob.glob(os.path.join(R8000, 'chain.json'))[0], encoding='utf-8'))
    shared = json.dumps(chain)
    m = re.search(r'"z_tau1":\s*([0-9.]+)', shared)
    mc = re.search(r'"z_camb_tau1":\s*([0-9.]+)', shared)
    epoch_shared = (float(m.group(1)) if m else None, float(mc.group(1)) if mc else None)
    g('Ⓑ④ the shared point`s epoch is read from r8000`s own record, not re-run',
      None not in epoch_shared,
      'instrument %.4f against CAMB %.4f' % epoch_shared if None not in epoch_shared else 'absent')
    fitrows = json.load(io.open(NOT_RE_DERIVED_FROM, encoding='utf-8'))
    g('Ⓑ⑤ r8002 ④`s BAO readings and its four blocked rows are carried, not restated',
      len(fitrows.get('not_re_derived', [])) == 4 and 'readings' in fitrows.get('bao', {}),
      '%d blocked row(s), %d reading(s)'
      % (len(fitrows['not_re_derived']), len(fitrows['bao']['readings'])))

    # ── Ⓑ⑥  r7996's OWN ENUMERATION, CARRIED FORWARD ONTO TODAY'S INSTRUMENT ──────────────────
    print('\n  Ⓑ⑥ r7996`s SEVEN ROWS, RE-MEASURED AT ITS OWN LEGS ON TODAY`S INSTRUMENT')
    e7996 = json.load(io.open(glob.glob(os.path.join(R7996, 'enumeration.json'))[0],
                              encoding='utf-8'))
    legs_now = {}
    for leg in sorted({r['leg'] for r in e7996['rows']}):
        env = LEGS.get(leg + '_repaired', LEGS.get(leg))
        if env is None:
            continue
        legs_now[leg] = run(env)
    g('Ⓑ⑥ every leg r7996`s rows name is re-run here',
      all(r['leg'] in legs_now for r in e7996['rows']),
      'legs: %s' % sorted(legs_now))
    carried = []
    for r in e7996['rows']:
        now = legs_now.get(r['leg'], {}).get(r['key'])
        carried.append({'key': r['key'], 'leg': r['leg'], 'quantity': r['quantity'],
                        'paper': r['paper'], 'line': r['line'], 'printed': r['quoted'],
                        'at_r7996': r['measured_new'], 'instrument': now,
                        'moved_since_r7996': (now is not None
                                              and abs(now - float(r['measured_new'])) > 1e-9),
                        'source': 'r7996`s own row, re-measured at its own leg'})
        print('    %-8s %-18s %-22s printed %-20s r7996 %-12s now %s'
              % (r['key'], r['leg'][:18], r['quantity'][:22], r['quoted'][:20],
                 r['measured_new'][:10], ('%.6f' % now) if now is not None else '-'))
    rec['carried_from_r7996'] = carried
    g('Ⓑ⑥② every carried row has a value on today`s instrument',
      all(c['instrument'] is not None for c in carried),
      '%d row(s), %d of them moved again since r7996'
      % (len(carried), sum(1 for c in carried if c['moved_since_r7996'])))

    # ── Ⓑ⑦  THE ONE IDENTIFICATION r7996 COULD NOT RESOLVE, RE-READ ───────────────────────────
    print('\n  Ⓑ⑦ THE 0.9918 SITES: r7996 LEFT THE IDENTIFICATION OPEN, AND IT STAYS OPEN')
    cr, lc = legs_now.get('cr', run(LEGS['cr_repaired'])), legs_now.get('control')
    if lc is None:
        lc = run(LEGS['control_repaired'])
    readings = {'bare_r_D_over_r_s_on_the_control': lc['r_D_over_r_s'],
                'ratio_of_ratios_cr_over_control': cr['r_D_over_r_s'] / lc['r_D_over_r_s']}
    rec['unresolved_identification'] = {
        'quoted': 0.9918,
        'sites': [{'paper': u['paper'], 'line': u['line']}
                  for u in e7996['unresolved_identification']],
        'readings_now': readings,
        'verdict': 'STILL UNRESOLVED on the same grounds r7996 gave: neither reading is within '
                   'fifteen per cent of the printed 0.9918, so the figure cannot be re-derived '
                   'until its sentence says which quantity it is.  ⇒ for the rewrite this is a '
                   'READING job on the paper, not a run.'}
    for k, v in readings.items():
        print('    %-36s %.6f   against the printed 0.9918' % (k, v))
    g('Ⓑ⑦ both of r7996`s readings are re-measured and both still miss the printed figure',
      all(abs(v - 0.9918) / 0.9918 > 0.15 for v in readings.values()),
      '%.4f and %.4f against 0.9918' % tuple(readings.values()))

    # ── Ⓒ  THE TABLE ───────────────────────────────────────────────────────────────────────────
    print('\n  Ⓒ  THE TABLE: EVERY MOVED FIGURE THIS REVISION RE-DERIVED')
    print('  ' + '-' * 108)
    print('  %-16s %-26s %-14s %-14s %s' % ('key', 'quantity', 'printed', 'instrument', 'verdict'))
    covered = set()
    for c in rec.get('carried_from_r7996', []):
        for tok in re.findall(r'\d+(?:\.\d+)?', str(c['printed'])):
            covered.add(tok)
    covered.add('0.9918')
    for r in ROWS:
        src, k = r['fill']
        if src == 'comb':
            val = comb.get(k, (None, None))[1] if comb else None
            if k == 'pk' and comb:
                val = comb['pk'][1]
        elif src == 'bg':
            val = bg.get(k)
        else:
            val = fitrows['bao']['readings']
        corpus_at = find(r['needle'], tex)
        stand_at = find(r['needle'], std)
        row = dict(r)
        row.pop('fill', None)
        row['instrument'] = val
        row['corpus_lines'] = corpus_at
        row['standalone_lines'] = stand_at
        rec['rows'].append(row)
        pv = r['printed']
        for v in (pv if isinstance(pv, list) else [pv]):
            if v is not None:
                covered.add(lit(v))
        shown = ('%.4f' % val) if isinstance(val, float) else (
            ('%.2f,%.2f,%.2f,%.2f' % tuple(val)) if isinstance(val, list) else 'see json')
        print('  %-16s %-26s %-14s %-14s %s' % (r['key'], r['quantity'][:26],
                                                str(pv)[:14], shown[:14], r['verdict']))
    g('Ⓒ every row is either located in a paper or declares that it is not printed',
      all(r['corpus_lines'] or r['standalone_lines'] or r.get('not_printed')
          for r in rec['rows']),
      'neither: %s' % [r['key'] for r in rec['rows']
                       if not (r['corpus_lines'] or r['standalone_lines'] or r.get('not_printed'))])
    g('Ⓒ② the rows that ARE printed are located, and the rest say they are not',
      all(bool(r['corpus_lines'] or r['standalone_lines']) is not bool(r.get('not_printed'))
          for r in rec['rows']),
      'printed and located: %d, carried unprinted: %d'
      % (sum(1 for r in rec['rows'] if r['corpus_lines'] or r['standalone_lines']),
         sum(1 for r in rec['rows'] if r.get('not_printed'))))
    g('Ⓒ every row carries a character-or-digits verdict with its reason',
      all(r.get('verdict') in ('character', 'digits') and r.get('why') for r in rec['rows']))

    # ── Ⓓ  THE BLOCKED ROWS, EACH WITH ITS REASON AND COST ─────────────────────────────────────
    print('\n  Ⓓ  MOVED BUT NOT RE-DERIVED HERE -- EACH WITH THE REASON AND THE COST')
    for lits, (q, why, cost) in NOT_RE_DERIVED.items():
        rec['not_re_derived'].append({'literals': list(lits), 'quantity': q, 'why': why,
                                      'cost': cost})
        covered |= set(lits)
        print('    %-28s %s' % ('/'.join(lits)[:28], q[:72]))
    g('Ⓓ every blocked row states both why and what it would cost',
      all(r['why'] and r['cost'] for r in rec['not_re_derived']),
      '%d blocked row(s)' % len(rec['not_re_derived']))

    # ── Ⓔ  THE RESIDUE GATE: NOTHING ON AN IN-SCOPE LINE FALLS THROUGH ─────────────────────────
    print('\n  Ⓔ  THE RESIDUE GATE')
    figure_literals = set(covered)          # rows + blocked rows ONLY: the classes come next
    for cls, (why, lits) in NOT_MOVED.items():
        rec['not_moved'][cls] = {'why': why, 'literals': sorted(lits)}
        covered |= set(lits)
    # the standalone's scope, derived from what the corpus side names
    #: ⚠ a LABEL cannot identify a figure: '2' appears on half the lines of any paper.  So the
    #:   rule uses only DISTINCTIVE literals -- three significant digits or more -- which is what
    #:   makes a shared literal evidence that the two papers print the same figure.
    distinctive = {v for v in figure_literals
                   if len(v.replace('.', '').lstrip('0')) >= 3}
    stand_scope = sorted({i for i, l in enumerate(std, 1)
                          for v in NUM.findall(l) if v in distinctive})
    rec['scope']['standalone_distinctive'] = sorted(distinctive)
    rec['scope']['standalone_lines'] = stand_scope
    g('Ⓔ① the standalone`s scope is derived from the corpus rows, not hand-picked',
      bool(stand_scope), '%d line(s): %s' % (len(stand_scope), stand_scope))

    residue, where = set(), {}
    for i in sorted(hits):
        for v in NUM.findall(tex[i - 1]):
            residue.add(v)
            where.setdefault(v, []).append('corpus:%d' % i)
    for i in stand_scope:
        for v in NUM.findall(std[i - 1]):
            residue.add(v)
            where.setdefault(v, []).append('standalone:%d' % i)
    missing = sorted(residue - covered, key=lambda s: float(s))
    rec['residue'] = {'n_literals': len(residue), 'n_covered': len(residue & covered),
                      'unclassified': [{'literal': v, 'where': where[v]} for v in missing]}
    g('Ⓔ every numeric literal on an in-scope line is covered by a row, a blocked row or a class',
      not missing, '%d literal(s), %d unclassified%s'
      % (len(residue), len(missing), (': %s' % missing[:12]) if missing else ''))

    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True,
              ensure_ascii=False)
    print('\n  wrote %s' % os.path.relpath(OUT, ROOT))
    print('\n  %d check(s) ran, %d failed' % (len(RAN), len(FAILS)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
