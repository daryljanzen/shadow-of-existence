# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE RULER WAS NEVER FROZEN AND IS NOT WHAT SEPARATES THE TWO LIMITS -- THE LENSING HALF
DIFFERS BY FIVE TIMES A LIMIT ACROSS THE SAME FOUR SUMS.

COMPUTES: nothing physical, and it pins no model parameter.  The limit was read elsewhere, twice,
one closed envelope per column; what is re-derived here is which ruler each column evaluates -- read
off the parse trees of the modules that build the columns -- and a set of identities over four
committed records.
⛭ ** IT READS ONLY TRACKED BYTES. **
** IT PINS AS RESULTS: ** that `RDFIX`, the frozen-ruler mode, is named in none of the three modules
that assemble and read the limit, so the information the order priced as discarded was never
discarded; that the calibrated column has carried a ruler already responsive in the sum and the
parameters, whose BAO term spans `0.959285` of `chi2` across the four ordered sums where the
minimised column`s spans `0.021161`, a factor of `45`; that the split which made the term look flat
makes `0` `attach` calls and so read a model with no ruler on it; that `attach` ASSIGNS `chi2` on the
model instance, so the calibrated column cannot reach `model3.chi2_bao` and comes back at
`0.000e+00` node for node with the switch on, while the two rulers differ by `1.433658` Mpc at the
control`s own point; that the column the switch DOES reach moves `+8.8629` meV -- inside the band
registered at `1` to `30` and OPPOSITE to the registered direction -- because that column was
minimising over `r_d` and a computed ruler can only cost it `chi2`; and that all three rulers put
the crossing inside `9.6438` meV of each other against `146.0354` meV of distance to the
reference`s, while the reference`s lensing term gains `+14.11` of `chi2` where this instrument`s
gains `-0.707123`, a difference of more than five times the `2.71` that a limit is.
⛔ ** AND THE THREE REGISTERED CALLS THAT FAILED ARE THE RESULT: ** the direction of the move, which
is up and not down; the rise of the BAO term, which falls over the first three sums because the gap
between the ruler the BAO data prefer and the one the anchored ruler supplies shrinks with the sum
and changes sign; and the calibrated column`s move, which is exactly zero by construction.
⚠ ** AND WHAT IS NOT CLAIMED: ** the drag epoch is still borrowed and the anchor removes its
`2.6536` per cent level error by construction rather than repairing it; one arm, one configuration;
a crossing on a closed envelope is an envelope crossing and never a limit; and the reference`s
numbers are read as the order states them, so they are the target and not a measurement of this
line`s.

    python3 <this file>
"""
import ast
import glob
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R7842 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R7864 = glob.glob(os.path.join(BW, 'r7864_60_*'))[0]
R7870 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R7926 = glob.glob(os.path.join(BW, 'r7926_60_*'))[0]
R7934 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
SUMS = ('0.0', '0.06', '0.15', '0.3')

ARMS, FAILS = [], []


def arm(name, ok, got=None):
    ARMS.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return ok


def src(path):
    return io.open(path, encoding='utf-8').read()


def tree(path):
    return ast.parse(src(path))


def calls_named(path, name):
    """how many CALLS to `name` (bare or as an attribute) the file makes"""
    n = 0
    for node in ast.walk(tree(path)):
        if not isinstance(node, ast.Call):
            continue
        f = node.func
        if (isinstance(f, ast.Name) and f.id == name) or \
           (isinstance(f, ast.Attribute) and f.attr == name):
            n += 1
    return n


def constructs(path, cls):
    """how many times the file CONSTRUCTS `cls` -- `Ruler(...)` or `X.Ruler(...)`"""
    return calls_named(path, cls)


def assigns_attr_in(path, fn_name, attr):
    """inside function `fn_name`, is there an assignment whose target is `*.attr`?"""
    fns = [n for n in ast.walk(tree(path))
           if isinstance(n, ast.FunctionDef) and n.name == fn_name]
    if len(fns) != 1:
        return None
    for node in ast.walk(fns[0]):
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Attribute) and t.attr == attr:
                    return True
    return False


print(__doc__)
print('=' * 100)

S = json.loads(src(os.path.join(R7934, 'split_by_ruler.json')))
W = json.loads(src(os.path.join(R7934, 'wire_check.json')))
#: ⛭⛭ ** THE CONTROL RECORD ITSELF IS GITIGNORED BY CORPUS POLICY, so it is NOT read here. **
#:   *`.gitignore` excludes `computations/beyond_the_wall/*/limits_nuhier.json`, because the limit
#:   module rewrites it on every run and a file like that is not a committed artefact.  A receipt
#:   that read it would be reading an untracked byte while claiming otherwise.  What IS tracked is
#:   `r7926`'s own record, written by a module that REFUSES to report off an unstamped one -- so the
#:   stamp and the control's two crossings are attested there.  And the two records were written by
#:   different modules on different days from the same source, so their agreement is a cross-check
#:   rather than a restatement.*
R26 = json.loads(src(os.path.join(R7926, 'limit_split.json')))
#: `DCHI2` read off the ENVELOPE module's own parse tree -- tracked, and the definition rather than
#: a number retyped from a record that quotes it
_DCHI2 = [float(n.value.value) for n in ast.walk(tree(os.path.join(R7870, 'envelope_closed.py')))
          if isinstance(n, ast.Assign) and len(n.targets) == 1
          and isinstance(n.targets[0], ast.Name) and n.targets[0].id == 'DCHI2'
          and isinstance(n.value, ast.Constant)][0]

LIMIT_MODULES = (os.path.join(R7884, 'limits_nuhier.py'),
                 os.path.join(R7870, 'envelope_closed.py'),
                 os.path.join(R7864, 'limits.py'))

# ── ⓿ ① the frozen mode is named in none of the modules that read the limit ───────────────────────
print('\n  ⓿  WHICH RULER EACH COLUMN EVALUATES')
print('  ' + '-' * 98)
named = {os.path.basename(p): ('RDFIX' in src(p)) for p in LIMIT_MODULES}
arm('Ⓕ⓵ `RDFIX` -- the FROZEN ruler -- is named in none of the three modules that assemble and read '
    'the limit, so neither column of the limit of record ever evaluated a frozen ruler',
    not any(named.values()),
    ', '.join('%s: %s' % (k, 'names it' if v else 'does not') for k, v in sorted(named.items())))
#: ⛭ and the mode EXISTS, so the arm above is a fact about the limit and not about a missing feature
arm('Ⓕ⓶ and the mode it does not use is real: `model3` defines `RDFIX` and takes it from the '
    'environment, so the limit`s silence about it is a CHOICE of the limit and not an absence in '
    'the instrument',
    'RDFIX' in src(os.path.join(R7842, 'model3.py')),
    'model3 names RDFIX: %s' % ('RDFIX' in src(os.path.join(R7842, 'model3.py'))))

# the calibrated column's ruler: built once, attached once, and `attach` replaces `chi2`
nb = constructs(os.path.join(R7884, 'limits_nuhier.py'), 'Ruler')
na = calls_named(os.path.join(R7884, 'limits_nuhier.py'), 'attach')
arm('Ⓕ⓷ the limit module BUILDS a ruler and ATTACHES it -- exactly one of each -- so the calibrated '
    'column`s ruler is a parse-tree fact and not an inference from its numbers',
    nb == 1 and na == 1, '%d Ruler construction(s), %d attach call(s)' % (nb, na))
arm('Ⓕ⓸ `attach` ASSIGNS `chi2` on the model instance, so everything `model3.chi2_bao` decides -- '
    'the frozen mode, the spline, and this revision`s switch -- is BYPASSED on that column',
    assigns_attr_in(os.path.join(R7864, 'limits.py'), 'attach', 'chi2') is True,
    'attach assigns chi2: %s' % assigns_attr_in(os.path.join(R7864, 'limits.py'), 'attach',
                                                'chi2'))
arm('Ⓕ⓹ the control the whole chain reads is the POST-REPAIR limit, attested by `r7926`s own '
    'TRACKED record -- whose module refuses to report off an unstamped one -- and the units it '
    'names are the absolute ones',
    R26.get('units') == 'DECLARED_ABSOLUTE', 'units %r' % R26.get('units'))

# ── ⓿ ② the split that made the term look flat read an unattached model ──────────────────────────
print('\n  ⓿  THE SPLIT THAT MADE THE TERM LOOK FLAT')
print('  ' + '-' * 98)
sp = os.path.join(R7926, 'limit_split.py')
n_at, n_chi = calls_named(sp, 'attach'), calls_named(sp, 'chi2')
arm('Ⓖ⓵ `r7926`s split makes ZERO `attach` calls while calling `chi2`, so the BAO column it printed '
    'is the UNATTACHED model`s and not the one the limit scored',
    n_at == 0 and n_chi > 0, '%d attach call(s), %d chi2 call(s)' % (n_at, n_chi))
arm('Ⓖ⓶ the three rulers` BAO terms are three different objects at the same four sums, and the gap '
    'is not marginal: the attached grid`s term spans a factor of %d more than the minimised one'
    % round(S['spans']['banked_grid'] / S['spans']['minimised']),
    S['spans']['banked_grid'] > 20.0 * S['spans']['minimised'],
    'banked grid %.6f, minimised %.6f, RDSELF %.6f'
    % (S['spans']['banked_grid'], S['spans']['minimised'], S['spans']['rdself']))
#: ⛭ the arithmetic of the span, re-derived from the per-node values rather than taken from the
#:   record's own summary -- a summary that agreed with itself would prove nothing
for k, key in (('banked grid', 'chi_grid'), ('minimised', 'chi_min'), ('RDSELF', 'chi_self')):
    v = [float(S['rows'][s][key]) for s in SUMS]
    tag = {'banked grid': 'banked_grid', 'minimised': 'minimised', 'RDSELF': 'rdself'}[k]
    arm('Ⓖ⓷ %s: the span in the record is the span of its own four node values' % k,
        abs((max(v) - min(v)) - float(S['spans'][tag])) < 1e-12,
        '%s -> span %.9f' % (' '.join('%.6f' % x for x in v), max(v) - min(v)))

# ── ⓿ ③ the banked ruler is the better ruler, unanchored ─────────────────────────────────────────
print('\n  ⓿  AND THE BANKED RULER IS THE BETTER ONE, WITH NO ANCHOR ON IT')
print('  ' + '-' * 98)
tr = S['fixed_point_trend']
d_bank = abs(tr['banked grid'] / tr['the reference'] - 1.0)
d_self = abs(tr['RDSELF'] / tr['the reference'] - 1.0)
arm('Ⓗ⓵ at the control`s FIXED point the banked grid`s own sum trend is CLOSER to the reference`s '
    'than the self-computed ruler`s is -- and both are inside a per cent',
    d_bank < d_self and d_self < 0.01,
    'banked %.4f per cent from the reference, self-computed %.4f per cent'
    % (100.0 * d_bank, 100.0 * d_self))
arm('Ⓗ⓶ and the banked grid`s LEVEL sits inside a fifth of a per cent of the reference`s at every '
    'node with NO anchoring, where the self-computed ruler needs an anchor of over two per cent',
    float(S['level_departure_banked']) < 2e-3
    and (float(S['rd_self_at_control']) / float(S['anchor']) - 1.0) > 2e-2,
    'banked %.4f per cent unanchored;  self-computed needs %.4f per cent'
    % (100.0 * float(S['level_departure_banked']),
       100.0 * (float(S['rd_self_at_control']) / float(S['anchor']) - 1.0)))
#: ⛭⛭ ** ON THE LOCI THE OBJECT ITSELF DISTINGUISHES, AND NOT ON THE ONES THE PROFILE PICKS. **
#:   *A first form of this arm compared the anchored ruler AT EACH NODE'S OWN FITTED POINT with the
#:   reference's four values, and went red at `9.758e-02` Mpc.  Those are two different points: the
#:   profile moves `H0` and `Ω_m` between nodes, and the reference's table is a function of the sum
#:   at ONE cosmology.  The comparison the anchor is about is at the control's FIXED point, which
#:   `split_by_ruler.py` banks separately -- and there it holds.*
_fx = S['fixed_point_rd']['rdself']
_worst = max(abs(float(_fx[s]) / float(S['rows'][s]['reference']) - 1.0) for s in SUMS)
arm('Ⓗ⓷ at the control`s FIXED point the anchored self-computed ruler matches the reference`s four '
    'values to better than a part in ten thousand, which is what the anchor is FOR and is not '
    'evidence about the unanchored integral',
    _worst < 1e-4, 'worst relative departure %.3e, and at the profile`s own moving points it is '
    '%.3e Mpc instead -- two different loci'
    % (_worst, max(abs(float(S['rows'][s]['rd_self']) - float(S['rows'][s]['reference']))
                   for s in SUMS)))
arm('Ⓗ⓸ the evaluator those readings come from failed none of its own fourteen wiring controls',
    not W.get('failed') and int(W.get('arms', 0)) >= 14,
    '%d arm(s), %s failed' % (int(W.get('arms', 0)), W.get('failed') or 'none'))

# ── ⓶ the limit re-read, and the three registered calls that failed ──────────────────────────────
L = json.loads(src(os.path.join(R7934, 'limit_rdself.json')))

print('\n  ⓶  THE LIMIT RE-READ WITH THE SWITCH ON')
print('  ' + '-' * 98)
arm('Ⓘ⓵ the re-read`s own module failed no gate of its own, and the control it read back agrees '
    'EXACTLY with the one `r7926`s independent module recorded -- two modules, two days, one '
    'source, so the control is not a number this revision retyped',
    not L.get('gates_failed') and int(L.get('gates_ran', 0)) >= 20
    and float(L['control']['calibrated']['crossing_meV'])
    == float(R26['calibrated']['crossing_meV'])
    and float(L['control']['minimised']['crossing_meV'])
    == float(R26['minimised']['crossing_meV']),
    '%d gate(s), %s failed; calibrated %.13f and minimised %.13f meV, both exactly'
    % (int(L.get('gates_ran', 0)), L.get('gates_failed') or 'none',
       float(R26['calibrated']['crossing_meV']), float(R26['minimised']['crossing_meV'])))

#: ⛭ the inertness is a CONTROL and not a coincidence: the two rulers are shown to differ first
_r = L['ruler_at_control']
arm('Ⓘ⓶ with the switch ON the calibrated column comes back at `0.000e+00` node for node AND in its '
    'crossing, while the two rulers differ by over a megaparsec at the control`s own point -- so '
    'the zero is `attach`s doing and not a want of difference',
    float(L['calibrated_worst_abs_change']) == 0.0
    and abs(float(L['calibrated']['crossing_meV'])
            - float(L['control']['calibrated']['crossing_meV'])) == 0.0
    and abs(float(_r['banked_grid']) - float(_r['anchored'])) > 1.0,
    'worst node %.3e, crossing %.6f against %.6f; rulers %.6f against %.6f Mpc'
    % (float(L['calibrated_worst_abs_change']), float(L['calibrated']['crossing_meV']),
       float(L['control']['calibrated']['crossing_meV']), float(_r['anchored']),
       float(_r['banked_grid'])))

_mv = float(L['minimised_move_meV'])
arm('Ⓘ⓷ ⛔ the column the switch DOES reach moved, and UP: the registered direction is refuted and '
    'the limit LOOSENS, while the minimum stays where it was',
    _mv > 0.0 and float(L['minimised_worst_abs_change']) > 1e-3
    and float(L['min_at']['minimised']) == float(L['min_at']['was_minimised']),
    '%+.4f meV: %.4f against %.4f; minimum %.3f eV, unmoved'
    % (_mv, float(L['minimised']['crossing_meV']),
       float(L['control']['minimised']['crossing_meV']), float(L['min_at']['minimised'])))
arm('Ⓘ⓸ and the registered BAND held where the direction did not -- the move is inside `1` to `30` '
    'meV',
    1.0 <= abs(_mv) <= 30.0, '|%.4f| meV' % _mv)

#: ⛭ a split is a decomposition only if its parts RECONSTRUCT the total, and both columns` do
_rec = max(abs(float(r['reconstruction'])) for w in ('minimised', 'calibrated')
           for r in L['split'][w])
arm('Ⓘ⓹ both columns` splits RECONSTRUCT their own totals exactly, so each is a decomposition and '
    'not four differences that happen to land near a total',
    _rec == 0.0, 'worst residual over both columns %.3e' % _rec)

_gap = [float(v) for v in L['r_d_preferred_minus_used']]
_bao = [float(r['bao']) for r in L['split']['minimised']]
_kt = _bao.index(min(_bao))
_kg = [abs(v) for v in _gap].index(min(abs(v) for v in _gap))
arm('Ⓘ⓺ ⛔ the registered RISE of the BAO term is refuted, and the mechanism is an identity rather '
    'than a story: the gap between the ruler the BAO data prefer at each node and the one the '
    'anchored ruler supplies SHRINKS with the sum, CHANGES SIGN, and the term is least at exactly '
    'the node where that gap is smallest',
    all(b < a for a, b in zip(_gap, _gap[1:])) and _gap[0] > 0.0 and _gap[-1] < 0.0
    and _kt == _kg,
    'gap %s Mpc;  term %s;  both least at Σ = %s'
    % (' '.join('%+.4f' % v for v in _gap), ' '.join('%.6f' % v for v in _bao), SUMS[_kt]))

#: ⛭ the anchor must touch the LEVEL and nothing else, or the ruler's shape is partly the anchor's
_rat = [float(v) for v in L['anchor_ratio']]
arm('Ⓘ⓻ the anchor is a pure LEVEL shift: its ratio is ONE constant across the four nodes to the '
    'last bit, so the ruler`s shape in the parameters is the unanchored integral`s',
    (max(_rat) - min(_rat)) < 4.44e-16,
    'ratio %.12f, spread %.3e' % (_rat[0], max(_rat) - min(_rat)))

print('\n  ⇒  WHAT THE RULER WAS WORTH, AND WHERE THE GAP IS')
print('  ' + '-' * 98)
_three = [float(v) for v in L['three_crossings_meV']]
_ref = float(L['reference_meV'][1])
arm('Ⓙ⓵ ⛭ all three rulers -- banked grid, minimised, anchored self-computed -- put the crossing '
    'inside ten meV of each other, against over a hundred and forty meV of distance to the '
    'reference`s own number: the ruler is NOT what separates the two limits',
    (max(_three) - min(_three)) < 10.0 and (min(_three) - _ref) > 140.0,
    '%s meV, a spread of %.4f against a gap of %.4f to %.2f'
    % (' / '.join('%.4f' % v for v in _three), max(_three) - min(_three),
       min(_three) - _ref, _ref))
_g, _gcc = float(L['lensing_gain']), float(L['lensing_gain_cc66'])
arm('Ⓙ⓶ ⛭ and across the same four sums the reference`s lensing term GAINS where this instrument`s '
    'LOSES, by a difference of more than five times the `2.71` that a limit is',
    _gcc > 0.0 > _g and (_gcc - _g) > 5.0 * 2.71,
    'this %+.6f against the reference`s %+.2f, a difference of %.4f against 2.71'
    % (_g, _gcc, _gcc - _g))
#: ⛭⛭ ⛔ ** AND THE TWO ARE NOT DIVIDED. **  *A `chi2` is not a meV.  `Ⓙ⓵` compares meV with meV and
#:   `Ⓙ⓶` compares `chi2` with `chi2`; the receipt asserts that separation rather than leaving a
#:   reader to notice it, because the one bar this line has set wrongly twice is a ratio between
#:   two quantities that do not share a unit.
arm('Ⓙ⓷ the two comparisons are kept inside their own units -- the rulers` reach in meV, the '
    'lensing halves in `chi2` -- and the record carries both without a ratio between them',
    'three_crossings_meV' in L and 'lensing_gain' in L
    and 'lensing_gain_cc66' in L and not any(k.endswith('_per_chi2') or k.endswith('_per_meV')
                                             for k in L),
    'the record holds %d key(s) and none divides a chi2 by a meV' % len(L))

# ── every figure a citing sentence prints, held by its own literal ───────────────────────────────
#: ⛭ ONE EXPLICIT COMPARISON PER FIGURE.  *A loop over a table pins nothing: the literal has to be
#:   in the source beside the quantity it is a figure for, or the sentence that prints it would not
#:   fail when it is wrong.  `check_figures_pinned` is the gate and this is what satisfies it.*
print('\n  Ⓟ  THE FIGURES THE CITING SENTENCES PRINT')
print('  ' + '-' * 98)
_bg = float(S['spans']['banked_grid'])
_mn = float(S['spans']['minimised'])
arm('Ⓟ the banked grid`s BAO span is `0.959285`', abs(_bg - 0.959285) < 5e-7, '%.9f' % _bg)
arm('Ⓟ the minimised column`s BAO span is `0.021161`', abs(_mn - 0.021161) < 5e-7, '%.9f' % _mn)
arm('Ⓟ the banked grid`s trend sits `0.2717` per cent from the reference`s',
    abs(100.0 * d_bank - 0.2717) < 5e-5, '%.6f per cent' % (100.0 * d_bank))
arm('Ⓟ the self-computed ruler`s trend sits `0.9448` per cent from it',
    abs(100.0 * d_self - 0.9448) < 5e-5, '%.6f per cent' % (100.0 * d_self))
_lvl = 100.0 * float(S['level_departure_banked'])
arm('Ⓟ the banked grid`s unanchored level departure is `0.1220` per cent',
    abs(_lvl - 0.1220) < 5e-5, '%.6f per cent' % _lvl)
_anc = 100.0 * (float(S['rd_self_at_control']) / float(S['anchor']) - 1.0)
arm('Ⓟ the anchor the self-computed ruler needs is `2.6536` per cent',
    abs(_anc - 2.6536) < 5e-5, '%.6f per cent' % _anc)
_d1 = abs(float(_r['banked_grid']) - float(_r['anchored']))
arm('Ⓟ the two rulers differ by `1.433658` Mpc at the control`s own point',
    abs(_d1 - 1.433658) < 5e-7, '%.9f Mpc' % _d1)
_c_cal = float(L['calibrated']['crossing_meV'])
_c_min_was = float(L['control']['minimised']['crossing_meV'])
_c_min = float(L['minimised']['crossing_meV'])
arm('Ⓟ the calibrated crossing is `200.0354` meV', abs(_c_cal - 200.0354) < 5e-5,
    '%.6f meV' % _c_cal)
arm('Ⓟ the control`s minimised crossing was `200.8163` meV', abs(_c_min_was - 200.8163) < 5e-5,
    '%.6f meV' % _c_min_was)
arm('Ⓟ the re-read minimised crossing is `209.6792` meV', abs(_c_min - 209.6792) < 5e-5,
    '%.6f meV' % _c_min)
_spread = max(_three) - min(_three)
arm('Ⓟ the three crossings spread `9.6438` meV', abs(_spread - 9.6438) < 5e-5,
    '%.6f meV' % _spread)
_gapmev = min(_three) - float(L['reference_meV'][1])
arm('Ⓟ the distance to the reference`s number is `146.0354` meV',
    abs(_gapmev - 146.0354) < 5e-5, '%.6f meV' % _gapmev)
arm('Ⓟ the reference`s own number is `54.00` meV',
    abs(float(L['reference_meV'][1]) - 54.00) < 5e-3, '%.4f meV' % float(L['reference_meV'][1]))
arm('Ⓟ this instrument`s lensing gain is `0.707123` of `chi2`, and it is a LOSS',
    abs(float(L['lensing_gain']) + 0.707123) < 5e-7, '%+.6f' % float(L['lensing_gain']))
_ldiff = float(L['lensing_gain_cc66']) - float(L['lensing_gain'])
arm('Ⓟ the difference between the two lensing halves is `14.8171` of `chi2`',
    abs(_ldiff - 14.8171) < 5e-5, '%.6f' % _ldiff)
arm('Ⓟ a limit is `2.71` of `chi2`, read off the envelope module`s own definition',
    abs(_DCHI2 - 2.71) < 5e-3, '%.4f' % _DCHI2)
arm('Ⓟ the gap`s magnitude at the top node is `0.2055` Mpc',
    abs(abs(_gap[-1]) - 0.2055) < 5e-5, '%.6f Mpc' % abs(_gap[-1]))
arm('Ⓟ both the term and the gap are least at Σ = `0.15` eV',
    abs(float(SUMS[_kt]) - 0.15) < 5e-3 and _kt == _kg, 'Σ = %s' % SUMS[_kt])
#: ⛭ and the two numbers `r7926`'s split printed, which are the UNATTACHED model's and are quoted
#:   here as the thing being corrected rather than as a reading of the limit
_u0 = float(S['rows']['0.0']['chi_min'])
_u3 = float(S['rows']['0.3']['chi_min'])
arm('Ⓟ `r7926`s BAO column at the zero node is `14.484`, on the UNATTACHED model',
    abs(_u0 - 14.484) < 5e-4, '%.6f' % _u0)
arm('Ⓟ and at `0.30` eV it is `14.463`, on the same unattached model',
    abs(_u3 - 14.463) < 5e-4, '%.6f' % _u3)

print('\n  ran %d arm(s), %d failed' % (len(ARMS), len(FAILS)))
if FAILS:
    print('  ⛔ ' + '; '.join(FAILS))
sys.exit(1 if FAILS else 0)
