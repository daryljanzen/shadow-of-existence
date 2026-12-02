# -*- coding: utf-8 -*-
"""⛭⛭⛭ NEITHER COLUMN OF THE LIMIT OF RECORD CARRIED A FROZEN RULER, AND THE SELF-COMPUTED ONE
REACHES ONLY THE MINISED COLUMN.

COMPUTES: nothing physical, and it pins no model parameter.  The limit was read elsewhere; what is
re-derived here is which ruler each column of it evaluates, read off the parse trees of the modules
that build the columns, and a set of identities over three committed records.
⛭ ** IT READS ONLY TRACKED BYTES. **
** IT PINS AS RESULTS: ** that `RDFIX` -- the frozen-ruler mode -- is named in none of the three
modules that assemble and read the limit, so the information the order priced as discarded was never
discarded; that the calibrated column has carried a ruler which is already a function of the sum and
of the parameters, whose BAO term spans `0.959285` of `χ²` across the four ordered sums where the
minimised column's spans `0.021161`, a factor of `45`; that the split which made the term look flat
makes `0` `attach` calls and so read a model with no ruler on it; that the banked ruler's own
fixed-point sum trend sits `0.2717` per cent from the reference's where the self-computed one sits
`0.9448` per cent from it, and that its level sits inside `0.1220` per cent of the reference's with
no anchoring at all; and that `attach` ASSIGNS `chi2` on the model instance, so the calibrated
column cannot reach `model3.chi2_bao` and cannot see the switch this revision wired.
⚠ ** AND WHAT IS NOT CLAIMED: ** the drag epoch is still borrowed and the anchor removes its level
error by construction rather than repairing it; one arm, one configuration; and the reference's
numbers are read as the order states them, so they are the target and not a measurement of this
line's.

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
REC = json.loads(src(os.path.join(R7884, 'limits_nuhier.json')))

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
arm('Ⓕ⓹ and the record this reads is the post-repair one, stamped by the module that wrote it',
    (REC.get('plumbing') or {}).get('lensing_units') == 'DECLARED_ABSOLUTE'
    and not REC.get('gates_failed'),
    'stamped %s, failed %s' % ((REC.get('plumbing') or {}).get('lensing_units'),
                               REC.get('gates_failed') or 'none'))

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

print('\n  ran %d arm(s), %d failed' % (len(ARMS), len(FAILS)))
if FAILS:
    print('  ⛔ ' + '; '.join(FAILS))
sys.exit(1 if FAILS else 0)
