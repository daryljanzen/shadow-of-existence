# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE SEVEN RESPONSE VECTORS BANK AT THE CONTROL'S POINT, AND THE τ COLUMN IS IDENTICALLY
ZERO ON THE MASK — SO THE SUM's RESPONSE IS STRONGLY BUT NOT SINGLY ALIGNED.

COMPUTES: nothing physical, and it pins no model parameter.  The spectra were solved elsewhere and
the seven columns were differenced elsewhere; what is re-derived here is the provenance of every
byte they were built on, the structural reason one of them is zero, and a set of identities over
this revision's committed record.
⛭ ** IT READS ONLY TRACKED BYTES. **  The grid the columns were differenced on is assembled into a
directory `.gitignore` excludes, so nothing here opens it: every one of the twenty-four files is
located in the TRACKED banks BY `sha256`, and the columns themselves are read from this revision's
own committed `npz`.
** IT PINS AS RESULTS: ** that all seven columns bank at `Σ = 0.06` eV with none refused; that the
`τ` column is identically zero on the `555`-bin mask, because the combination the CMB half fits is
`AMP·exp(-2τ)` and it is SOLVED IN CLOSED FORM, which is read off the scorer's own parse tree and
not assumed; that the amplitude column is the prediction itself to the stencil's own truncation;
and that the sum's response is strongly but NOT SINGLY aligned — its largest single cosine is
`0.932993552` on `H0`, where `n_s` is the LEAST aligned at `-0.245181428`.
⇒ ** AND THE ONE-SIDED NUMBER ITEM ② WILL NEED: ** the cosine of this seat's `Σ` vector with the
span of its own other five is `0.983608848`, on a span of rank FOUR and not five because the `τ`
column contributes none, leaving `3.2514` per cent of the sum's information orthogonal to
everything this instrument's other parameters can do.
⛔ ** AND ONE CONSEQUENCE STATED BEFORE THE COMPARISON IT CONSTRAINS: ** a cosine against a
reference `dC/dτ` is UNDEFINED on this mask — not small, not zero, undefined — because one of the
two vectors has no direction, so `τ` cannot be one of the seven cosines a comparison asks for.
⚠ ** AND WHAT IS NOT CLAIMED: ** nothing about any reference pipeline's vectors, and no comparison;
one point only, at `Σ = 0.06` eV; the sum stencil is inside the rung but the instrument's sum
interpolant is a GLOBAL cubic over all eight nodes; the lensing half's parameter response is still
carried `Sum`-independent; and the instrument's `49.8` per cent normalisation drift stands.

    python3 <this file>
"""
import ast
import glob
import hashlib
import io
import json
import os
import re
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
BANK = os.path.join(BW, 'bank')
R7842 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7928 = glob.glob(os.path.join(BW, 'r7928_60_*'))[0]
REC = os.path.join(R7928, 'response_vectors.json')
NPZ = os.path.join(R7928, 'response_vectors.npz')

NAMES = ('Sigma', 'H0', 'OM', 'WB', 'NS', 'tau', 'lnAMP')
FIVE = ('H0', 'OM', 'WB', 'NS', 'tau')
NEW_RUNG = ('S006', 'S015', 'S030', 'S045', 'S060')
CARRIED = ('Sm12', 'Sm06', 'S000')
DIRS = tuple('%s%s' % (k, s) for k in ('H0', 'OM', 'WB', 'NS') for s in ('p', 'm'))

ARMS, FAILS = [], []


def arm(name, ok, got=None):
    ARMS.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return ok


def sha_of(path):
    h = hashlib.sha256()
    with io.open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def blob_of(path):
    z = np.load(path, allow_pickle=True)
    if 'config' not in z.files:
        return None
    raw = z['config']
    return str(json.loads(str(raw.item() if raw.shape == () else raw))['instrument_blob'])


print(__doc__)
print('=' * 100)

R = json.loads(io.open(REC, encoding='utf-8').read())
Z = np.load(NPZ)
COLS = {n: np.asarray(Z[n], float) for n in NAMES}
PRED = np.asarray(Z['prediction'], float)
NB = int(R['mask']['bins'])

# ------------------------------------------------------------------------------------- Ⓟ
print('\nⓅ  EVERY BYTE THE COLUMNS WERE BUILT ON, LOCATED IN THE TRACKED BANKS BY sha256')
#: ⛭ `r7926`'s lesson, one level down: the SAME spectrum is byte-identical in more than one tracked
#:   bank, so a first-wins NAME would report one bank for another.  Each file's match is therefore
#:   a SET, and the set is what is reported.
TRACKED = [p for p in subprocess.run(
    ['git', '-C', ROOT, 'ls-files', '--', 'computations/beyond_the_wall/bank'],
    capture_output=True, text=True).stdout.split() if p.endswith('.npz')]
IDX = {}
for rel in TRACKED:
    IDX.setdefault(sha_of(os.path.join(ROOT, rel)), set()).add(
        os.path.basename(os.path.dirname(rel)))
MATCH = {stem: sorted(IDX.get(v['sha256'], ())) for stem, v in R['provenance'].items()}

arm('Ⓟ⓵ every one of the grid files the 555-bin half read is byte-identical to a TRACKED bank '
    'file, so this receipt can stand on committed bytes although the directory those columns were '
    'differenced in is one `.gitignore` excludes',
    len(MATCH) == 24 and all(MATCH[s] for s in MATCH),
    '%d file(s), %d located in the tracked banks, %d not'
    % (len(MATCH), sum(1 for s in MATCH if MATCH[s]), sum(1 for s in MATCH if not MATCH[s])))
_multi = {s: MATCH[s] for s in MATCH if len(MATCH[s]) > 1}
arm('Ⓟ⓶ and the match is MANY-TO-ONE for some of them, which is why it is reported as a set: a '
    'first-wins name would name one bank where several hold the identical bytes',
    len(_multi) >= 1 and all(len(v) <= 4 for v in MATCH.values()),
    '%d file(s) match more than one tracked bank, the widest in %d of them'
    % (len(_multi), max(len(v) for v in MATCH.values())))

_new = {s: MATCH[s] for s in MATCH if s.split('_')[-1] in NEW_RUNG}
_old = {s: MATCH[s] for s in MATCH if s.split('_')[-1] in CARRIED}
_dir = {s: MATCH[s] for s in MATCH if s.split('_', 1)[1] in DIRS}
arm('Ⓟ⓷ the two rungs `r7916` named are visible in the trackedness itself: every node at the sum '
    'of 0.06 and above is the hierarchy bank\'s, and every node at or below zero -- together with '
    'all eight direction files -- is the fluid family\'s',
    len(_new) == 10 and all(v == ['pol_grid_bvel1_nuhier'] for v in _new.values())
    and len(_old) == 6 and all(all(b.startswith('pol_grid_bvel1_nufd') for b in v)
                               for v in _old.values())
    and len(_dir) == 8 and all(all(b.startswith('pol_grid_bvel1_nufd') for b in v)
                               for v in _dir.values()),
    '%d new-rung node(s) all in the hierarchy bank, %d carried node(s) and %d direction file(s) '
    'all in the fluid family' % (len(_new), len(_old), len(_dir)))

_blob_new = {blob_of(os.path.join(BANK, 'pol_grid_bvel1_nuhier', s + '.npz')) for s in _new}
_blob_old = {blob_of(os.path.join(BANK, MATCH[s][0], s + '.npz')) for s in _old}
arm('Ⓟ⓸ and the instrument blobs are read off the TRACKED bank files themselves, not off the '
    'assembled directory: exactly two across the twenty-four, one per rung, and they are the ones '
    'the record carries',
    len(_blob_new) == 1 and len(_blob_old) == 1 and _blob_new != _blob_old
    and {R['provenance'][s]['blob'] for s in _new} == _blob_new
    and {R['provenance'][s]['blob'] for s in _old} == _blob_old,
    'the new rung at %s and the carried one at %s'
    % (str(sorted(_blob_new)[0])[:12], str(sorted(_blob_old)[0])[:12]))

# ------------------------------------------------------------------------------------- Ⓢ
print('\nⓈ  WHY THE τ COLUMN IS ZERO: READ OFF THE SCORER\'S OWN PARSE TREE, NOT ASSUMED')


def fn_in(path, cls, name):
    tree = ast.parse(io.open(path, encoding='utf-8').read())
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef) and node.name == cls:
            for sub in node.body:
                if isinstance(sub, ast.FunctionDef) and sub.name == name:
                    return sub
    return None


M3P = os.path.join(R7842, 'model3.py')
M6P = os.path.join(R7846, 'model6.py')
_binned = fn_in(M3P, 'Model3', 'binned')
_amp = fn_in(M6P, 'Model6', 'amp_cmb')
_ppm = fn_in(M6P, 'Model6', 'pp_model')
_chic = fn_in(M3P, 'Model3', 'chi2_cmb')
arm('Ⓢ⓵ the two calls that BUILD the 555-bin prediction take the four deviations and the sum and '
    'no third argument, so `τ` is not in the CMB half\'s domain at all -- a fact about the '
    'scorer\'s source and not a property this receipt would like it to have',
    _binned is not None and _amp is not None
    and [a.arg for a in _binned.args.args] == ['self', 'x4', 'sum_ev']
    and [a.arg for a in _amp.args.args] == ['self', 'x4', 'sum_ev'],
    'binned%s and amp_cmb%s' % ([a.arg for a in _binned.args.args],
                                [a.arg for a in _amp.args.args]))
#: ⛔ THE SHAPE, NOT THE SPELLING.  A first form of these two arms matched the scorer's UNPARSED
#:   SOURCE for `m@F@d` and the like, and `check_quote_pins` was right to flag it: a pin on another
#:   file's wording fails when that file is reformatted although the claim still holds, and the
#:   claim here is not a spelling -- it is that the quantity formed is the least-squares
#:   coefficient `(x·W·y)/(x·W·x)`.  So the parse tree is read for that SHAPE, through the
#:   function's own assignments, with no literal of the scorer's text quoted anywhere.
def _assigns(fn):
    out = {}
    for node in ast.walk(fn):
        if isinstance(node, ast.Assign) and len(node.targets) == 1 \
                and isinstance(node.targets[0], ast.Name):
            out[node.targets[0].id] = node.value
    return out


def _unwrap(node, assigns, depth=0):
    """strip single-argument calls (`float(...)`) and follow a local name to its own value"""
    while depth < 8:
        if isinstance(node, ast.Call) and len(node.args) == 1 and not node.keywords:
            node, depth = node.args[0], depth + 1
            continue
        if isinstance(node, ast.Name) and node.id in assigns:
            node, depth = assigns[node.id], depth + 1
            continue
        break
    return node


def _leaves(node):
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.MatMult):
        return _leaves(node.left) + _leaves(node.right)
    return [node]


def ratio_of_projections(fn):
    """does this function form `(x·W·y) / (x·W·x)` -- the closed-form least-squares coefficient?"""
    assigns = _assigns(fn)
    for node in ast.walk(fn):
        if not (isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div)):
            continue
        num = [ast.dump(x) for x in _leaves(_unwrap(node.left, assigns))]
        den = [ast.dump(x) for x in _leaves(_unwrap(node.right, assigns))]
        if len(num) != 3 or len(den) != 3:
            continue
        if num[0] == den[0] and num[1] == den[1] and den[0] == den[2] and num[2] != num[0]:
            return True
    return False


arm('Ⓢ⓶ and the amplitude is SOLVED, not fitted: the model\'s own solve and the chi-square that '
    'scores it each form the SAME SHAPE on the parse tree -- a quotient whose denominator weights '
    'the model against itself and whose numerator weights it against the data, which is the '
    'least-squares coefficient and is why moving `τ` is absorbed exactly',
    ratio_of_projections(_amp) and ratio_of_projections(_chic),
    'the solve and the score each carry the projection quotient, read as a shape and not as text')


def _is_param(node, name):
    while isinstance(node, ast.Call) and len(node.args) == 1 and not node.keywords:
        node = node.args[0]
    return isinstance(node, ast.Name) and node.id == name


def enters_doubled(fn, param):
    """is `param` used exactly once in `fn`, and that use multiplied by the constant two?"""
    if len([n for n in ast.walk(fn) if isinstance(n, ast.Name) and n.id == param]) != 1:
        return False
    for node in ast.walk(fn):
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mult):
            sides = (node.left, node.right)
            if any(isinstance(s, ast.Constant) and s.value == 2.0 for s in sides) \
                    and any(_is_param(s, param) for s in sides):
                return True
    return False


arm('Ⓢ⓷ `τ` reaches the score through ONE door, and it is not this mask: the lensing half\'s nine '
    'bandpowers, where its single use in the predictor is multiplied by two -- so what the prior '
    'constrains and what the bandpowers carry are the same τ, and Ⓕ⓫ below MEASURES that doubling '
    'rather than taking the parse tree\'s word for it',
    _ppm is not None and 'tau' in [a.arg for a in _ppm.args.args]
    and enters_doubled(_ppm, 'tau'),
    'pp_model%s, its τ used once and doubled' % [a.arg for a in _ppm.args.args])

#: ⛭ A STRUCTURAL FAULT, NOT A BARE ASSERTION: the column lookup is asked for a name that is not
#:   in the bank, and the arm requires the refusal to NAME the key it could not find and the keys
#:   it has.  `r7926`'s `check_cannot_fail` repair is the reason this shape is used -- an `except`
#:   handler that asserts `True` proves only that something was raised.
def column(name):
    if name not in NAMES:
        raise KeyError('no column %r in this bank; the seven are %s' % (name, ', '.join(NAMES)))
    return COLS[name]


def refusal_of(name):
    try:
        column(name)
    except KeyError as exc:
        return str(exc)
    except Exception as exc:                                               # noqa: BLE001
        return 'WRONG EXCEPTION %s: %s' % (type(exc).__name__, exc)
    return ''


_ref = refusal_of('ns')
arm('Ⓢ⓸ and the bank\'s own lookup refuses a name it does not hold with a message that names both '
    'the name asked for and the seven it has, so a misspelling cannot silently return a neighbour',
    "no column 'ns'" in _ref and 'NS' in _ref and 'lnAMP' in _ref and 'WRONG EXCEPTION' not in _ref,
    _ref[:72])

# ------------------------------------------------------------------------------------- Ⓝ
print('\nⓃ  THE SEVEN COLUMNS THEMSELVES, OVER THIS REVISION\'S OWN COMMITTED BYTES')
arm('Ⓝ⓵ seven columns of the mask\'s own length, every entry finite, and the prediction they were '
    'differenced around banked beside them',
    len(COLS) == 7 and all(COLS[n].shape == (NB,) for n in NAMES)
    and all(np.all(np.isfinite(COLS[n])) for n in NAMES)
    and PRED.shape == (NB,) and bool(np.all(np.isfinite(PRED))) and NB == 555,
    '7 column(s) of %d finite bin(s)' % NB)
arm('Ⓝ⓶ THE τ COLUMN IS IDENTICALLY ZERO -- every bin exactly zero, not small -- which is what Ⓢ '
    'says the scorer forces, and the record banks it in the state the measurement found rather '
    'than dropping the column',
    float(np.max(np.abs(COLS['tau']))) == 0.0
    and R['columns']['tau']['state'] == 'IDENTICALLY_ZERO_ON_THIS_MASK'
    and all(float(np.max(np.abs(COLS[n]))) > 0.0 for n in NAMES if n != 'tau')
    and all(R['columns'][n]['state'] == 'CONVERGED' for n in NAMES if n != 'tau'),
    'max|dC/dτ| = %.1e over %d bin(s); 6 converged, 1 identically zero'
    % (float(np.max(np.abs(COLS['tau']))), NB))
_t = float(R['steps_of_record']['dlnAMP'])
_ratio = COLS['lnAMP'] / PRED
_dep = float(np.max(np.abs(_ratio - np.sinh(_t) / _t)))
arm('Ⓝ⓷ the amplitude column IS the prediction, bin for bin: their ratio is the central stencil\'s '
    'own `sinh(t)/t` in every bin to round-off, so the direction the order calls the amplitude\'s '
    'is the model and the residual is truncation and not disagreement',
    _dep < 1e-12 and abs(float(np.mean(_ratio)) - 1.0) < _t ** 2,
    'worst departure from sinh(t)/t = %.12f is %.3e' % (np.sinh(_t) / _t, _dep))
arm('Ⓝ⓸ and the record\'s own per-column summaries are the columns\': every banked maximum '
    'reproduces the `npz` exactly, so the record and the vectors are one measurement and not two',
    all(float(R['columns'][n]['max_abs']) == float(np.max(np.abs(COLS[n]))) for n in NAMES),
    'all 7 maxima exact')

print('\n       each axis\'s convergence, read back off the record:')
_sw_ok, _rows = True, []
for lab, key in (('dSigma', None), ('ddev', 'WB')):
    rows = R['sweeps'][lab]
    mv = [(r['move'] if key is None else r['move'][key]) for r in rows]
    live = [v for v in mv if v is not None]
    _rows.append((lab, live))
    print('        %-8s %d rung(s), moves %s' % (lab, len(rows),
                                                 ' -> '.join('%.2e' % v for v in live)))
    _sw_ok = _sw_ok and len(live) >= 3 and all(live[i + 1] < live[i] for i in range(len(live) - 1))
arm('Ⓝ⓹ each axis\'s sweep DESCENDS, rung by rung, with no rung bigger than the one before it, so '
    'what is reported as a plateau is a plateau and not one lucky rung in a wandering ladder',
    _sw_ok, '; '.join('%s falls %.2e to %.2e over %d live rung(s)'
                      % (lab, live[0], live[-1], len(live)) for lab, live in _rows))
arm('Ⓝ⓺ and the plateau each column banks is its own sweep\'s finest rung, so the banked column is '
    'the point its ladder ends at and not a further place',
    abs(float(R['columns']['Sigma']['plateau_move'])
        - float(R['sweeps']['dSigma'][-1]['move'])) == 0.0
    and all(abs(float(R['columns'][k]['plateau_move'])
                - float(R['sweeps']['ddev'][-1]['move'][k])) == 0.0
            for k in ('H0', 'OM', 'WB', 'NS'))
    and float(R['columns']['Sigma']['step']) == float(R['sweeps']['dSigma'][-1]['step']),
    'five columns on their own finest rungs')

# ------------------------------------------------------------------------------------- Ⓘ
print('\nⒾ  THE ANGLES, AND THE ONE IDENTITY THEY HAVE TO SATISFY')
COS = R['cosines_in_the_instrument_metric']
VS = R['sigma_against_singles']
PROJ = float(R['sigma_projection_on_its_own_other_five']['cosine'])
RANK = int(R['sigma_projection_on_its_own_other_five']['span_rank'])

_live = {n: float(VS[n]) for n in FIVE if VS[n] is not None}
_dead = [n for n in FIVE if VS[n] is None]
print('        Σ against each single parameter: '
      + ', '.join('%s %+.9f' % (n, _live[n]) for n in FIVE if n in _live)
      + ', and ' + ', '.join('%s UNDEFINED' % n for n in _dead))
arm('Ⓘ⓵ every cosine is a cosine: each live entry lies inside the closed unit interval, each '
    'column\'s cosine with itself is exactly one, and the entry that is not a number is reported '
    'UNDEFINED rather than as a zero, because a zero vector has no direction',
    all(abs(float(COS['%s|%s' % (n, m)])) <= 1.0 + 1e-12
        for n in NAMES for m in NAMES[NAMES.index(n):] if COS['%s|%s' % (n, m)] is not None)
    and all(abs(float(COS['%s|%s' % (n, n)]) - 1.0) < 1e-12 for n in NAMES if n != 'tau')
    and COS['tau|tau'] is None and _dead == ['tau'],
    '%d live entry(ies), %d undefined, and the undefined one is exactly the zero column'
    % (sum(1 for n in NAMES for m in NAMES[NAMES.index(n):]
           if COS['%s|%s' % (n, m)] is not None),
       sum(1 for n in NAMES for m in NAMES[NAMES.index(n):]
           if COS['%s|%s' % (n, m)] is None)))
arm('Ⓘ⓶ and the one identity the pair of measurements must satisfy holds: a projection on the SPAN '
    'of five vectors cannot be shorter than a projection on any ONE of them, so the span cosine is '
    'at least the largest single one -- which is what makes the two numbers one geometry and not '
    'two unrelated reads',
    all(PROJ >= abs(_live[n]) - 1e-12 for n in _live) and 0.0 <= PROJ <= 1.0,
    'the span cosine %.9f against the largest single %.9f on %s'
    % (PROJ, max(abs(v) for v in _live.values()),
       max(_live, key=lambda n: abs(_live[n]))))
arm('Ⓘ⓷ and the span\'s rank is the number of columns that actually span anything -- FOUR of the '
    'five, because the τ column is the zero vector -- so "the span of the other five" is named at '
    'the dimension it has and not at the count of its labels',
    RANK == 4 and RANK == sum(1 for n in FIVE if float(np.max(np.abs(COLS[n]))) > 0.0),
    'rank %d over %d labelled columns, %d of which are nonzero'
    % (RANK, len(FIVE), sum(1 for n in FIVE if float(np.max(np.abs(COLS[n]))) > 0.0)))

# ------------------------------------------------------------------------------------- Ⓕ
print('\nⒻ  THE FIGURES THIS RECEIPT IS CITED FOR, EACH PINNED TO ITS OWN LITERAL')
#: ⛔ ELEVEN EXPLICIT LITERAL PINS AND NOT A LOOP OVER A TABLE.  `r7926` learned this the hard way:
#:   a loop pins nothing to a detector that parses source for literals, and the detector was right
#:   -- the loop was the defect.  Each figure a citing sentence may print is held here by a
#:   comparison that FAILS if the figure is wrong.
_at = float(R['at_sum_ev'])
arm('Ⓕ⓵ the point is the sum of 0.06 eV', _at == 0.06, '%.2f eV' % _at)
_h0 = float(VS['H0'])
arm('Ⓕ⓶ the largest single cosine, on H0, is 0.932993552',
    abs(_h0 - 0.932993552) <= 5e-9, '%+.9f' % _h0)
_om = float(VS['OM'])
arm('Ⓕ⓷ the cosine against Ω_m is 0.911696632', abs(_om - 0.911696632) <= 5e-9, '%+.9f' % _om)
_wb = float(VS['WB'])
arm('Ⓕ⓸ the cosine against ω_b is -0.900856137', abs(_wb + 0.900856137) <= 5e-9, '%+.9f' % _wb)
_ns = float(VS['NS'])
arm('Ⓕ⓹ and the LEAST aligned of the four is n_s at -0.245181428',
    abs(_ns + 0.245181428) <= 5e-9 and abs(_ns) < abs(_wb) and abs(_ns) < abs(_om)
    and abs(_ns) < abs(_h0), '%+.9f' % _ns)
arm('Ⓕ⓺ the span cosine is 0.983608848', abs(PROJ - 0.983608848) <= 5e-9, '%.9f' % PROJ)
_orth = 100.0 * float(R['sigma_projection_on_its_own_other_five']['orthogonal_fraction'])
arm('Ⓕ⓻ so 3.2514 per cent of the sum\'s information is orthogonal to the span',
    abs(_orth - 3.2514) <= 5e-5, '%.4f per cent' % _orth)
_nsig = float(R['columns']['Sigma']['norm_F'])
arm('Ⓕ⓼ the sum column\'s own length in the instrument\'s metric is 71.96157716',
    abs(_nsig - 71.96157716) <= 5e-8, '%.8f' % _nsig)
_namp = float(R['columns']['lnAMP']['norm_F'])
arm('Ⓕ⓽ and the amplitude column\'s is 640.34312496',
    abs(_namp - 640.34312496) <= 5e-8, '%.8f' % _namp)
_fac = float(R['plumbing']['lensing_amp_prim'])
arm('Ⓕ⓾ the lensing half resolved ABSOLUTE at the primordial factor 8.404284135e-10, so the '
    'amplitude is applied exactly once after `r7926`\'s repair',
    R['plumbing']['lensing_units'] == 'DECLARED_ABSOLUTE'
    and abs(_fac / 8.404284135e-10 - 1.0) <= 5e-10, '%.9e' % _fac)
_bpw = np.asarray(R['tau']['on_the_nine_bandpowers'], float)
_bp0 = np.asarray(R['tau']['bandpowers_at_the_point'], float)
_dev = float(np.max(np.abs(_bpw / (2.0 * _bp0) - 1.0)))
arm('Ⓕ⓫ and where `τ` DOES act, on the nine bandpowers, its response is twice the prediction to '
    'within 6.667e-07 -- the multiplicative `exp(2·τ)` and nothing else',
    abs(_dev - 6.667e-07) <= 5e-11 and len(_bpw) == 9, '%.3e over %d bandpower(s)'
    % (_dev, len(_bpw)))

#: ⛭ THE BAR IS READ OUT OF THE REGISTRATION'S OWN BYTES, NOT TYPED HERE.  Register-before-measure
#:   is only auditable if the bar a later sentence quotes is the bar the registration stated, so
#:   this arm goes and gets it out of the committed `PREDICTION.md` rather than restating it.
_pred = io.open(os.path.join(R7928, 'PREDICTION.md'), encoding='utf-8').read()
_m = re.search(r'cosine above about `([0-9.]+)` on a single parameter', _pred)
_bar = float(_m.group(1)) if _m else float('nan')
_big = max(abs(float(VS[n])) for n in FIVE if VS[n] is not None)
arm('Ⓕ⓬ and the bar the reading is inside was 0.95, read out of the REGISTRATION\'s own committed '
    'bytes rather than typed here: the largest single cosine is inside it, and by two points of '
    'cosine and not by a margin',
    abs(_bar - 0.95) <= 5e-4 and _big < _bar and (_bar - _big) < 0.05,
    'the registered bar %.2f against the largest single %.9f, a margin of %.9f'
    % (_bar, _big, _bar - _big))

# ------------------------------------------------------------------------------------- Ⓛ
print('\nⓁ  WHAT THIS RECEIPT DOES NOT HOLD')
_lim = R['limitations']
arm('Ⓛ⓵ the record carries its own limitations in its own words, and the two that bound every '
    'figure above are among them: the sum interpolant is a GLOBAL cubic over all eight nodes '
    'although the stencil stays inside the rung, and the cosines are in the CMB half\'s own '
    'metric and not in the joint one',
    len(_lim) >= 5
    and any('GLOBAL cubic' in s for s in _lim)
    and any('not in the joint metric' in s for s in _lim)
    and any('Sum-independent' in s for s in _lim)
    and any('one point only' in s.lower() for s in _lim),
    '%d limitation(s) carried' % len(_lim))
arm('Ⓛ⓶ and the revision banked NO comparison against any reference pipeline: the record holds '
    'this seat\'s own geometry and nothing else, which is what the order\'s "when both are banked, '
    'not before" requires',
    not any('camb' in k.lower() for k in R)
    and not any('camb' in str(k).lower() for k in COS)
    and set(R['sigma_against_singles']) == set(FIVE),
    'the record\'s own five single cosines and its one span cosine, and no sixth comparison')

print('\n' + '=' * 100)
print('%d arm(s), %d failed' % (len(ARMS), len(FAILS)))
for f in FAILS:
    print('   FAILED: ' + f)
sys.exit(1 if FAILS else 0)
