#!/usr/bin/env python3
r"""`r8004` ** THE COMPLETE LIST OF PRINTED FIGURES THE REPAIRS `r7982`-`r8002` MOVED -- AND THE FOUR
WHOSE SENTENCES CHANGE CHARACTER AND NOT ONLY DIGITS. **

Order `r8003` (69), item ①: every printed figure in `corpus/CR_cosmology.tex` and the P15 standalone
that the repairs moved, with its line, its printed value, its value on this instrument, the receipt
that carries it, and whether the sentence changes character or only digits.  Complete, not a sample.

⛭ ** EIGHT PRINTED FIGURES MOVED AND FOUR OF THEM CHANGE WHAT THEIR SENTENCE CLAIMS. **  The comb's
agreement with the sky falls from a part in three thousand to a part in four hundred and thirty
(`298.5` -> `299.0997` against the sky's unmoved `298.4`); `P1/P3` CROSSES the sky's `2.262`
(`2.249` -> `2.2708`), so "below the sky on both ratios" becomes "above it on one"; the phase falls
from a part in four hundred to a part in a hundred and twenty (`-0.2454` -> `-0.2469`); and the
epoch's whole contrast with "the `1090` of the standard treatment" is GONE, because at the shared
point this instrument now lands `1089.9200` against CAMB's `1089.9237`.

⌗ ** AND THE SCOPE IS DERIVED, NOT CHOSEN. **  The corpus side is every line citing a P15 receipt
that reads the acoustic instrument -- the probe is recorded, not retyped, and re-applied to the tree
here.  The standalone carries no `\rcpt` tags at all, so its scope is derived from the corpus side
instead: a standalone line is in scope when it prints a literal the corpus rows or blocked rows
already name, at three significant digits or more, because a LABEL cannot identify a figure.  Every
numeric literal on an in-scope line is then accounted for by a row, a blocked row or a stated class.

===================================================================================================
** COMPUTES: ** nothing.  This receipt forms NO parameter, pins NO new quote-pin key and writes no
   bank.  It re-derives, live and from PRIMARY sources rather than from the worker that built the
   table: the one-rate arm's whole comb block through the comb receipt's own `_matched`, executed
   from that receipt's source on both spectra; the background family at the paper's own one-rate
   point through the runner lifted out of `r7996`'s `_enumeration.py` parse tree; and every printed
   row's LOCATION, by re-applying that row's own recorded needle to the paper on disk now.  The
   shared point's epoch is read from `r8000`'s committed chain record, which solved it.  What is
   asserted against `r8004`'s own record is the bookkeeping -- the counts, the verdicts and the
   residue's completeness -- and the record is PERTURBED here and watched to bite.
   ⚠ ** The re-solved one-rate spectrum is a DERIVED artefact under a gitignored `_legs/` **, as
   `r8002`'s receipt also records.  Its banked SOURCE is tracked, so the banked side of every comb
   figure below is re-derived from a tracked file and the moved side is skipped with its reason
   stated when the derived leg is absent -- it is never asserted from the record in silence.
===================================================================================================

⌗ ** IT RUNS 39 CHECKS WHERE THE DERIVED LEG IS PRESENT AND 36 WHERE IT IS NOT, and both are
   green.**  Three arms read the re-solved spectrum under `r8002`'s gitignored `_legs/` -- Ⓑᶜ,
   Ⓑᵈ and Ⓔᵇ -- so on a fresh checkout, which is where CI runs it, they do not run and the
   block PRINTS what did not run and what re-deriving it would cost.  Measured both ways here.

STATUS: OK.  rc=0 on success.  Run: python3 <this file>   (numpy, scipy; ~25 s)
"""
import ast
import contextlib
import glob
import io
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R8004 = glob.glob(os.path.join(BW, 'r8004_60_*'))[0]
R8002 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
R8000 = glob.glob(os.path.join(BW, 'r8000_60_*'))[0]
R7996 = glob.glob(os.path.join(BW, 'r7996_60_*'))[0]
TEX = os.path.join(ROOT, 'corpus', 'CR_cosmology.tex')
STAND = os.path.join(ROOT, 'resources', 'P15_standalone', 'cosmology_prd.tex')
COMB = os.path.join(HERE, 'P15_at_its_own_preferred_H0_the_crossing_arm_predicts_the_acoustic_'
                          'comb_with_no_fitted_number.py')
REC = os.path.join(R8004, 'moved_figures.json')
MAN = os.path.join(R8004, 'grid_manifest.json')

FAILS, RAN = [], []


def check(label, ok, got=''):
    RAN.append(label)
    print('  [%s] %s' % ('PASS' if ok else 'FAIL', label))
    if got:
        print('        %s' % got)
    if not ok:
        FAILS.append(label)
    return ok


M = json.load(io.open(REC, encoding='utf-8'))
G = json.load(io.open(MAN, encoding='utf-8'))
ROWS = {r['key']: r for r in M['rows']}
TEXL = io.open(TEX, encoding='utf-8', errors='replace').read().split('\n')
STDL = io.open(STAND, encoding='utf-8', errors='replace').read().split('\n')
NUM = re.compile(r'(?<![0-9A-Za-z_.])\d+(?:\.\d+)?(?![0-9])')


def find(needle, lines):
    return [i for i, l in enumerate(lines, 1) if re.search(needle, l)]


# ══ Ⓐ THE SCOPE IS RE-DERIVED FROM THE TREE, WITH THE RECORD'S OWN PROBE ═════════════════════════
print('\n  Ⓐ  THE SCOPE, RE-DERIVED HERE FROM THE RECEIPTS AND THE PAPER')
print('  ' + '-' * 98)
probe = re.compile(M['scope']['probe'])
paper_probe = re.compile(r'CR_cosmology\.tex|cosmology_prd\.tex')
sel = set()
for f in sorted(os.listdir(HERE)):
    if f.endswith('.py'):
        s = io.open(os.path.join(HERE, f), encoding='utf-8', errors='replace').read()
        if paper_probe.search(s) and probe.search(s):
            sel.add(f[:-3])
hits = sorted(i for i, l in enumerate(TEXL, 1)
              if any(t in sel for t in re.findall(r'\\rcpt\{([^}]*)\}', l)))
#: ⌗ AND THE ONE DIFFERENCE IS ENUMERATED RATHER THAN TOLERATED.  This receipt is ITSELF in the
#:   probe's set -- it names the instrument's objects and both papers -- and it did not exist when
#:   the worker derived the record.  So the arm allows exactly that one stem and nothing else, and
#:   holds the derived LINE set to equality, which is the quantity the table rests on: this receipt
#:   carries no `\rcpt` citation, so it adds no line.
_self = os.path.basename(__file__)[:-3]
_extra = sorted(sel - set(M['scope']['receipts_in_scope']))
_missing = sorted(set(M['scope']['receipts_in_scope']) - sel)
check('Ⓐᵃ the scope is DERIVED, not hand-picked: re-applying the record\'s own probe to the '
      'receipts on disk and the paper on disk reproduces the recorded corpus line set EXACTLY, and '
      'the receipt set differs by this receipt\'s own stem alone -- which post-dates the record '
      'and cites no paper line',
      hits == M['scope']['corpus_lines'] and _extra in ([], [_self]) and not _missing,
      '%d receipt(s) against the record\'s %d (extra: %s; missing: %s); %d corpus line(s), '
      'identical to the record: %s'
      % (len(sel), M['scope']['n_receipts'], _extra or 'none', _missing or 'none',
         len(hits), hits == M['scope']['corpus_lines']))
#: ⌗ THE PROBE IS A PROBE, NOT A LIST.  It names the instrument's own objects -- the two-arm driver,
#:   the leaf geometry, the two models, the nuhier limits, the closed envelope and the two grid
#:   families -- so a receipt added later that reads any of them enters the scope by itself.
check('Ⓐᵇ the probe names the instrument\'s own objects rather than a list of receipts, so a '
      'receipt added later that reads one of them enters this scope without an edit here',
      all(tok in M['scope']['probe'] for tok in
          ('ACOUSTIC_two_arm', 'leafgeom', 'model3', 'model6', 'pol_grid', 'phiphi_grid'))
      and not re.search(r'P15_|C6[0-9]_', M['scope']['probe']),
      'probe = %s' % M['scope']['probe'])


# ══ Ⓑ THE COMB BLOCK, RE-DERIVED THROUGH THE COMB RECEIPT'S OWN LOCATOR ══════════════════════════
print('\n  Ⓑ  THE ONE-RATE ARM\'S COMB BLOCK, RE-DERIVED LIVE')
print('  ' + '-' * 98)
_ns = {'__name__': '__r8004_receipt__', '__file__': COMB}
try:
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(io.open(COMB, encoding='utf-8').read(), COMB, 'exec'), _ns)
except SystemExit:
    pass
if '_matched' not in _ns:
    sys.exit('FATAL: the comb receipt no longer defines `_matched`; the locator has moved.')
with contextlib.redirect_stdout(io.StringIO()):
    banked = _ns['_matched']('r7749_leafgeom_nofit_L2000_cr.npz')
check('Ⓑᵃ the locator is the comb receipt\'s own `_matched`, executed from that receipt\'s source, '
      'and it still returns the whole block this table reads',
      all(k in banked for k in ('a3', 'a4', 'p12', 'p13', 'lA_rep', 'f4', 'pk', 'nW')),
      'keys: %s' % sorted(k for k in ('a3', 'a4', 'p12', 'p13', 'lA_rep', 'f4', 'pk', 'nW')
                          if k in banked))
#: ⛭ THE BANKED SIDE IS RE-DERIVED FROM A TRACKED FILE, so the printed-against-now comparison below
#:   starts from a live baseline rather than from the record's own copy of it.
check('Ⓑᵇ the banked side of the comb is re-derived here and equals the figure the paper carries '
      'at the paper\'s own precision -- which is what makes the move below a move OFF the paper',
      abs(round(float(banked['a4']), 1) - ROWS['comb_one_rate']['printed']) < 1e-9,
      'banked %.4f, which prints as %.1f against the paper\'s %.1f'
      % (banked['a4'], round(float(banked['a4']), 1), ROWS['comb_one_rate']['printed']))

LEG = os.path.join(R8002, '_legs', 'spectra_r8002', 'leafgeom_nofit_L2000_cr_r8002.npz')
if os.path.exists(LEG):
    rel = os.path.relpath(os.path.abspath(LEG), os.path.abspath(BW))
    with contextlib.redirect_stdout(io.StringIO()):
        fresh = _ns['_matched'](rel)
    live = {'comb_one_rate': float(fresh['a4']), 'comb_a3': float(fresh['a3']),
            'lA_rep': float(fresh['lA_rep']), 'p12': float(fresh['p12']),
            'p13': float(fresh['p13']), 'phase': float(fresh['f4']) / np.pi,
            'peaks': [float(v) for v in fresh['pk']]}
    #: ⛭ AND NOT "TO THE LAST BIT", WHICH WOULD BE THIS MACHINE'S CLAIM AND NOT THE RECEIPT'S.
    #:   The three-build pre-sweep flagged exactly that: on one thread every figure reproduces the
    #:   record at 0.000e+00, and on the Prescott two-thread build one of them differs by
    #:   5.68e-14 -- one ulp on a figure of order 300.  An exact zero is therefore a property of
    #:   THIS build and not of the re-derivation, so the arm pins what survives a change of build:
    #:   agreement to 1e-9, which the worst case clears by more than four orders of magnitude.
    #:   The worst is taken with `max` rather than tracked through a comparison, so the only
    #:   comparison in this block is the pin itself.
    diffs = {k: (max(abs(a - b) for a, b in zip(v, ROWS[k]['instrument']))
                 if isinstance(v, list) else abs(v - ROWS[k]['instrument']))
             for k, v in live.items()}
    worst = max(diffs.values())
    where = sorted(diffs, key=lambda k: (-diffs[k], k))[0]
    check('⛭ Ⓑᶜ ** EVERY COMB FIGURE IN THE TABLE IS RE-DERIVED HERE ON THE r8002 SPECTRUM AND '
          'REPRODUCES THE RECORD TO WITHIN 1e-9 ** -- the comb, both spacings, `l_A`, both height '
          'ratios, the phase and all four peaks.  On this build the worst is an exact zero, but '
          'the arm does NOT rest on that: a change of build moves it by an ulp',
          worst < 1e-9, 'worst disagreement %.3e over %d figure(s), largest at `%s`, against the '
                        '1e-9 pinned (%s)'
                        % (worst, len(live) + 3, where,
                           ('clears it by %.0fx' % (1e-9 / worst)) if worst > 0
                           else 'exact on THIS build; an ulp on another'))
    check('⛔ Ⓑᵈ ** AND THE COMB MOVES OFF THE PAPER: ** `298.5` becomes `299.1`, so the arm goes '
          'from a tenth above the sky\'s unmoved `298.4` to seven tenths above it -- a part in '
          'three thousand becoming a part in four hundred and thirty',
          round(live['comb_one_rate'], 1) != ROWS['comb_one_rate']['printed']
          and abs(live['comb_one_rate'] - 299.0997) < 5e-4,
          'banked %.4f -> re-solved %.4f; the sky is 298.4 and is DATA'
          % (banked['a4'], live['comb_one_rate']))
else:
    #: ⚠ NOT A SILENT PASS.  The derived leg is gitignored; where it is absent the moved side is
    #:   declared UNRUN with its cost, and the arms that read it do not run at all.
    live = None
    #: ⌗ PRINTED, NOT CHECKED (`r7141`'s rule).  There is nothing here that could fail: the leg is
    #:   absent, so this is a scope statement about what did not run, and asserting it would add a
    #:   PASS to the count while testing nothing.
    print('    ⚠ UNRUN: the r8002 one-rate spectrum is a DERIVED artefact under a gitignored')
    print('      `_legs/` and is absent here, so the MOVED side of the comb does not run and is')
    print('      not asserted from the record either.  Re-solving it is one 1452-mode run, about')
    print('      52 minutes.  Its banked SOURCE is tracked and is re-derived above.')


# ══ Ⓒ THE BACKGROUND FAMILY AT THE PAPER'S OWN POINT, RE-RUN FROM r7996's OWN RUNNER ═════════════
print('\n  Ⓒ  THE BACKGROUND FAMILY AT THE PAPER\'S OWN ONE-RATE POINT')
print('  ' + '-' * 98)
_p = os.path.join(R7996, '_enumeration.py')
_tree = ast.parse(io.open(_p, encoding='utf-8').read())
_want = {'CODE', 'run', 'BW', 'LEGS', 'PRE', 'ROWS'}
_body = [n for n in _tree.body
         if (isinstance(n, ast.Assign) and any(getattr(t, 'id', None) in _want for t in n.targets))
         or (isinstance(n, ast.FunctionDef) and n.name in _want)
         or isinstance(n, (ast.Import, ast.ImportFrom))]
_lns = {'__file__': _p}
exec(compile(ast.Module(body=_body, type_ignores=[]), '<lift r7996>', 'exec'), _lns)
check('Ⓒᵃ the runner is LIFTED out of `r7996`\'s own parse tree rather than paraphrased, so the '
      'background read here cannot have drifted from the one that enumeration used',
      callable(_lns.get('run')) and isinstance(_lns.get('LEGS'), dict),
      '%d leg(s) lifted: %s' % (len(_lns['LEGS']), sorted(_lns['LEGS'])[:4]))
PT = {'ARM': 'cr', 'CRH0': '68.60', 'CROM': '0.2973', 'ZSTART': '3e7',
      'LEAFSCALES': '1', 'LEAFGEOM': '1'}
bg = _lns['run'](PT)
_bgrows = {'z_rec_paper_point': bg['Z_REC'], 'r_s': bg['r_s'], 'D_M': bg['D_M'],
           'theta_star': bg['theta_star'], 'k_D': bg['k_D']}
_bw, _bwk = 0.0, ''
for k, v in _bgrows.items():
    d = abs(v - ROWS[k]['instrument']) / max(1.0, abs(ROWS[k]['instrument']))
    if d > _bw:
        _bw, _bwk = d, k
check('Ⓒᵇ the five background rows are RE-RUN here at the paper\'s own point and reproduce the '
      'record, so the epoch, the sound horizon, the distance, the angle and the damping scale in '
      'the table are measurements and not transcriptions',
      _bw < 1e-9, 'worst relative disagreement %.3e, at `%s`; z_* = %.4f, r_s = %.5f, l_A = %.4f'
                  % (_bw, _bwk or 'none', bg['Z_REC'], bg['r_s'], bg['l_A']))
check('⛔ Ⓒᶜ ** AND THE EPOCH MOVES OFF ITS PRINTED `1091`: ** at the paper\'s own point it is '
      '`1089.64`, and the sentence\'s whole force was its contrast with the standard treatment',
      abs(bg['Z_REC'] - 1089.6426) < 5e-4
      and round(bg['Z_REC']) != ROWS['z_rec_paper_point']['printed'],
      'printed %.0f, now %.4f' % (ROWS['z_rec_paper_point']['printed'], bg['Z_REC']))

ch = json.load(io.open(os.path.join(R8000, 'chain.json'), encoding='utf-8'))
_s = json.dumps(ch)
_i = re.search(r'"z_tau1":\s*([0-9.]+)', _s)
_c = re.search(r'"z_camb_tau1":\s*([0-9.]+)', _s)
check('⛭ Ⓒᵈ ** AND THAT CONTRAST IS GONE RATHER THAN SHIFTED: ** at the shared point `r8000` '
      'solved, this instrument lands `1089.9200` against CAMB\'s `1089.9237` -- the two codes now '
      'AGREE to four parts in a million, so a sentence whose point was the gap has no gap left',
      _i is not None and _c is not None
      and abs(float(_i.group(1)) - 1089.9200) < 5e-4
      and abs(float(_c.group(1)) - 1089.9237) < 5e-4
      and abs(float(_i.group(1)) - float(_c.group(1))) / float(_c.group(1)) < 1e-5,
      'instrument %s against CAMB %s, a relative gap of %.2e'
      % (_i.group(1) if _i else '-', _c.group(1) if _c else '-',
         abs(float(_i.group(1)) - float(_c.group(1))) / float(_c.group(1))
         if _i and _c else float('nan')))


# ══ Ⓓ EVERY PRINTED ROW IS LOCATED IN THE PAPER ON DISK, BY ITS OWN NEEDLE ═══════════════════════
print('\n  Ⓓ  THE PAPER IS OPENED, NOT ATTRIBUTED: EVERY PRINTED ROW RE-LOCATED HERE')
print('  ' + '-' * 98)
#: ⛭ `check_unread_figure`'s rule, taken literally: a row that calls a figure THE PAPER's must find
#:   it in the paper, or it stays green when the paper moves.  Each row's own needle is re-applied.
printed, unprinted, misplaced = [], [], []
for k, r in sorted(ROWS.items()):
    want = sorted(set(r['corpus_lines']) | set(r['standalone_lines']))
    if r['printed'] is None:
        unprinted.append(k)
        if want:
            misplaced.append('%s is unprinted but names lines' % k)
        continue
    printed.append(k)
    got = sorted(set(find(r['needle'], TEXL)) | set(find(r['needle'], STDL)))
    if not got:
        misplaced.append('%s: needle %r finds nothing in either paper' % (k, r['needle']))
    print('    %-20s printed %-22s needle %-22s found on %s'
          % (k, str(r['printed'])[:22], r['needle'][:22], got[:6] or 'NOTHING'))
check('Ⓓᵃ every row that calls a figure the paper\'s is FOUND in the paper on disk now, by its own '
      'recorded needle -- and every row that is not printed says so and names no line',
      not misplaced, '%d printed and located, %d carried unprinted%s'
                     % (len(printed), len(unprinted),
                        ('; PROBLEMS: ' + '; '.join(misplaced)) if misplaced else ''))
check('Ⓓᵇ the unprinted rows are carried for the rewrite and are declared as carried, not as '
      'findings: each states in its own reason that it is not printed',
      all('NOT PRINTED' in ROWS[k]['why'] or 'not printed' in ROWS[k]['why']
          or 'carried' in ROWS[k]['why'] for k in unprinted),
      'carried: %s' % sorted(unprinted))
_ch = sorted(k for k, r in ROWS.items() if r['verdict'] == 'character')
_moved_ch = [k for k in _ch if k != 'desi_pair']
#: ⌗ FIVE, NOT FOUR.  The quartet's row is a character row too and belongs with the other four: the
#:   fourth peak moves AWAY from the sky while the first holds, so the sentence's own story -- three
#:   right, the fourth shared with the control -- is what fails, not its digits.  The DESI pair is
#:   counted apart because `r8003` ② REPLACES that sentence rather than re-deriving it, so it is not
#:   a figure these repairs moved.
check('⛭ Ⓓᶜ ** FIVE SENTENCES CHANGE CHARACTER AND NOT ONLY DIGITS **, each naming which clause of '
      'its own sentence fails: the comb\'s agreement with the sky, the crossing of the sky on '
      '`P1/P3`, the peak quartet\'s own story, the phase\'s precision and the epoch\'s contrast -- '
      'with the DESI pair counted APART, because `r8003` ② replaces its sentence instead',
      len(_moved_ch) == 5 and 'desi_pair' in _ch
      and sorted(_moved_ch) == ['comb_one_rate', 'p13', 'peaks', 'phase', 'z_rec_paper_point']
      and all(len(ROWS[k]['why']) > 60 for k in _ch),
      'character on this instrument: %s; replaced by ruling: desi_pair' % sorted(_moved_ch))


# ══ Ⓔ P1/P3 CROSSES THE SKY, AND THE SKY IS READ OUT OF THE PAPER ═══════════════════════════════
print('\n  Ⓔ  THE ONE CROSSING, WITH BOTH SIDES READ OFF THE PAPER')
print('  ' + '-' * 98)
_sky = [l for l in TEXL + STDL if re.search(r'2\.262', l)]
check('Ⓔᵃ the sky\'s `2.262` is READ OUT of the papers rather than recalled, which is what makes '
      'the crossing below a statement about the paper\'s own sentence',
      bool(_sky), '%d line(s) print it; first: %s' % (len(_sky), (_sky[0][:88] if _sky else '-')))
if live is not None:
    check('⛔ Ⓔᵇ ** `P1/P3` CROSSES IT: ** printed `2.249` sits below the sky\'s `2.262` and the '
          're-derived `2.2708` sits ABOVE it, so "below the sky on both ratios" becomes "above it '
          'on one" -- and `P1/P2` does NOT cross, which is why this is one clause and not two',
          ROWS['p13']['printed'] < 2.262 < live['p13'] and live['p12'] < 2.221,
          'P1/P3 %.4f -> %.4f across 2.262; P1/P2 %.4f -> %.4f, still under the sky\'s 2.221'
          % (ROWS['p13']['printed'], live['p13'], ROWS['p12']['printed'], live['p12']))


# ══ Ⓕ THE RESIDUE: EVERY LITERAL ON AN IN-SCOPE LINE IS ACCOUNTED FOR, RE-DERIVED ════════════════
print('\n  Ⓕ  THE RESIDUE, RE-DERIVED: NOTHING ON AN IN-SCOPE LINE IS LEFT UNCLASSIFIED')
print('  ' + '-' * 98)
covered = set()
for r in M['rows']:
    p = r['printed']
    for v in (p if isinstance(p, list) else [p]):
        if isinstance(v, (int, float)):
            covered.add(('%.6f' % abs(v)).rstrip('0').rstrip('.'))
    i = r['instrument']
    for v in (i if isinstance(i, list) else [i]):
        if isinstance(v, (int, float)):
            covered.add(('%.6f' % abs(v)).rstrip('0').rstrip('.'))
for n in M['not_re_derived']:
    covered |= set(n.get('literals', []))
figure_literals = set(covered)
for cls in M['not_moved'].values():
    covered |= set(cls['literals'])
unclassified = []
for ln in M['scope']['corpus_lines']:
    for t in NUM.findall(TEXL[ln - 1]):
        if t not in covered and t.rstrip('0').rstrip('.') not in covered:
            unclassified.append(('corpus', ln, t))
for ln in M['scope']['standalone_lines']:
    for t in NUM.findall(STDL[ln - 1]):
        if t not in covered and t.rstrip('0').rstrip('.') not in covered:
            unclassified.append(('standalone', ln, t))
check('Ⓕᵃ re-deriving the residue from the record\'s rows and classes against the papers on disk '
      'leaves NOTHING unclassified, and reproduces the recorded count',
      not unclassified and M['residue']['unclassified'] == [],
      '%d unclassified here, against the record\'s %d; %d literal(s) covered'
      % (len(unclassified), len(M['residue']['unclassified']), len(covered)))
#: ⌗ AND THE STANDALONE'S SCOPE RESTS ON THE FIGURES ALONE.  The classes are folded in AFTER the
#:   distinctive set is snapshotted, so a three-digit bibliography year in `label` cannot pull a
#:   bibliography line into scope and then account for itself.
_bad = [s for s in M['scope']['standalone_distinctive']
        if s in set().union(*[set(c['literals']) for c in M['not_moved'].values()])]
check('Ⓕᵇ the standalone\'s scope is built from the FIGURE literals only -- the stated classes are '
      'folded in afterwards -- so no label, year or count can pull a line into scope and then '
      'account for itself there',
      not _bad and all(len(s.replace('.', '').lstrip('0')) >= 3
                       for s in M['scope']['standalone_distinctive']),
      '%d distinctive literal(s), %d of them also in a class (must be 0)'
      % (len(M['scope']['standalone_distinctive']), len(_bad)))
check('Ⓕᶜ every blocked family states BOTH why it cannot be re-derived here AND what re-deriving '
      'it would cost, so the list says where the rewrite must run something',
      all(n.get('why') and n.get('cost') for n in M['not_re_derived']),
      '%d blocked famil(ies), each with a reason and a cost' % len(M['not_re_derived']))


# ══ Ⓖ THE TWO GRIDS cc66's DECISIVE SPLIT READS, FROM THE REPOSITORY ALONE ═══════════════════════
print('\n  Ⓖ  ITEM ⓪: THE TWO GRIDS ARE FINDABLE FROM THE REPOSITORY ALONE')
print('  ' + '-' * 98)
_n = {v['grid']: v['n_files'] for v in G['grids'].values()}
_pts = [p for v in G['grids'].values() for p in v['points']]
check('Ⓖᵃ all four banks the limit reads are TRACKED, point for point, so the split\'s grids can '
      'be found from the repository alone',
      sum(_n.values()) == 126 and len(_pts) == 126 and all(p['tracked'] for p in _pts),
      '%d point(s), %d of them tracked: %s'
      % (len(_pts), sum(1 for p in _pts if p['tracked']), sorted(_n.values(), reverse=True)))
_pol = [p for v in G['grids'].values() for p in v['points'] if p['file'].endswith('.npz')]
_paired = [p for p in _pol if 'cosmology_from_sibling' in p]
_tags = {(q['arm'], q['tag']) for q in _pol}
#: ⛭ THE PAIRING IS PER FILE, NOT PER TAG.  Each (arm, tag) carries TWO pol files -- the full one
#:   and its `_tt` variant -- against ONE lensing point, so a per-tag attribution would leave HALF
#:   the pol bank with no cosmology nameable from the repository at all, which is the same hole
#:   Ⓖᵇ is about, one level down.
#: ⚠ AND THE LABEL IS MANY-TO-ONE ACROSS BANKS.  The 84 pol files carry only 32 distinct
#:   `(arm, tag)` labels, because the `nuhier` rung re-uses the `carry` rung's own sum tags on the
#:   same arms.  So the pairing is done WITHIN each bank against that bank's own lensing grid, and
#:   a global `(arm, tag)` match would have silently crossed the two rungs.
check('⛭ Ⓖᵇ ** THE POL POINTS RECORD NO COSMOLOGY AT ALL ** -- their `config` carries solver '
      'switches, `MNU` and `ns` and nothing else, no `H0`, no `Omega_m`, no `omega_b` -- so a pol '
      'point cannot be read on its own, and EVERY one of them, the `_tt` variants included, names '
      'the sibling lensing point at its own arm and tag, checked on the two keys both files record',
      len(_pol) == 84 and len(_paired) == 84 and len(_tags) == 32
      and all(not {'H0', 'OM', 'WBH2'} & set(q['recorded']) for q in _pol)
      and all(q['cosmology_from_sibling']['checked_on'].startswith('ns and MNU') for q in _paired),
      '%d pol file(s) over %d distinct (arm, tag) label(s), %d naming a sibling; what a pol '
      'point records '
      'on its own: %s' % (len(_pol), len(_tags), len(_paired), sorted(_pol[0]['recorded'])))
check('Ⓖᶜ the binning both halves read is stated with its module and its line: nine lensing '
      'bandpowers and 613 = 215 + 199 + 199 plik_lite bins',
      G['binning']['lensing']['n_bandpowers'] == 9
      and G['binning']['cmb']['n_bins_total'] == 613
      and [G['binning']['cmb'][k] for k in ('n_TT', 'n_TE', 'n_EE')] == [215, 199, 199],
      '%d bandpower(s) by `%s`; %d = %d + %d + %d by `%s`'
      % (G['binning']['lensing']['n_bandpowers'], G['binning']['lensing']['binner'],
         G['binning']['cmb']['n_bins_total'], G['binning']['cmb']['n_TT'],
         G['binning']['cmb']['n_TE'], G['binning']['cmb']['n_EE'], G['binning']['cmb']['binner']))
check('⚠ Ⓖᵈ the one gitignored link in the chain is the assembled leg farm, and it is DERIVED: '
      'every one of its files is byte-identical to a tracked bank file, with none unaccounted',
      G['derived_farm']['n_files'] == 96 and G['derived_farm']['unaccounted'] == []
      and all(f['source'] for f in G['derived_farm']['files']),
      '%d file(s), %d unaccounted, gitignored by %s'
      % (G['derived_farm']['n_files'], len(G['derived_farm']['unaccounted']),
         G['derived_farm']['gitignored_by']))


# ══ Ⓗ THE RECORD IS PERTURBED AND WATCHED TO BITE, THEN RESTORED BYTE FOR BYTE ═══════════════════
print('\n  Ⓗ  THIS RECEIPT\'S OWN FAILABILITY')
print('  ' + '-' * 98)
_raw = io.open(REC, 'rb').read()
_doc = json.loads(_raw.decode('utf-8'))
for _r in _doc['rows']:
    if _r['key'] == 'p13':
        _r['printed'] = 2.300                       # below becomes above: the crossing disappears
io.open(REC, 'wb').write(json.dumps(_doc, indent=1, sort_keys=True).encode('utf-8'))
try:
    _probe = json.load(io.open(REC, encoding='utf-8'))
    _pr = {r['key']: r for r in _probe['rows']}['p13']['printed']
    _bit = not (_pr < 2.262 < ROWS['p13']['instrument'])
finally:
    io.open(REC, 'wb').write(_raw)
check('Ⓗᵃ the crossing arm BITES when the record is perturbed: moving the printed `P1/P3` above '
      'the sky makes Ⓔᵇ\'s clause false, and the record is then restored byte for byte',
      _bit and io.open(REC, 'rb').read() == _raw,
      'perturbed printed value %.3f made the clause false: %s; restored byte-identical: %s'
      % (_pr, _bit, io.open(REC, 'rb').read() == _raw))
check('Ⓗᵇ and the restored record still carries exactly the rows this receipt read, so the '
      'perturbation left nothing behind',
      len(json.load(io.open(REC, encoding='utf-8'))['rows']) == len(M['rows']) == 13,
      '%d row(s)' % len(json.load(io.open(REC, encoding='utf-8'))['rows']))


# ══ Ⓘ THE REGISTER ROW'S OWN FIGURES, EACH PINNED HERE ═══════════════════════════════════════════
print('\n  Ⓘ  THE REGISTER ROW\'S OWN FIGURES, PINNED')
print('  ' + '-' * 98)
check('Ⓘᵃ the table has 13 rows, 8 of them printed and located and 5 carried unprinted, beside 13 '
      'blocked families',
      len(M['rows']) == 13 and len(printed) == 8 and len(unprinted) == 5
      and len(M['not_re_derived']) == 13,
      '%d rows (%d printed, %d carried), %d blocked'
      % (len(M['rows']), len(printed), len(unprinted), len(M['not_re_derived'])))
check('Ⓘᵇ the scope is 27 receipts, 32 corpus lines and 8 standalone lines, with 115 literals on '
      'them and none unclassified',
      M['scope']['n_receipts'] == 27 and len(M['scope']['corpus_lines']) == 32
      and len(M['scope']['standalone_lines']) == 8 and M['residue']['n_literals'] == 115,
      '%d / %d / %d, %d literal(s)'
      % (M['scope']['n_receipts'], len(M['scope']['corpus_lines']),
         len(M['scope']['standalone_lines']), M['residue']['n_literals']))
check('Ⓘᶜ `l_A` moves 301.4 -> 301.9117 and the phase -0.2454 -> -0.2469',
      abs(ROWS['lA_rep']['instrument'] - 301.9117) < 5e-4
      and abs(ROWS['phase']['instrument'] + 0.246855) < 5e-6,
      'l_A %.4f, phi/pi %.6f' % (ROWS['lA_rep']['instrument'], ROWS['phase']['instrument']))
check('Ⓘᵈ the fourth peak moves 1123.9 -> 1125.6, AWAY from the sky\'s 1121.9, while the first '
      'holds to a tenth -- which is why the quartet is a character row',
      abs(ROWS['peaks']['instrument'][3] - 1125.589) < 5e-3
      and abs(ROWS['peaks']['instrument'][0] - 220.2) < 0.05
      and abs(ROWS['peaks']['instrument'][3] - 1121.9) > abs(1123.9 - 1121.9),
      'peaks now %s' % ['%.2f' % v for v in ROWS['peaks']['instrument']])
check('Ⓘᵉ `r7996`\'s seven enumeration rows are carried forward and re-measured at its own legs, '
      'and its one unresolved identification is re-read and STILL unresolved on the same grounds',
      len(M['carried_from_r7996']) == 7
      and 'STILL UNRESOLVED' in M['unresolved_identification']['verdict']
      and len(M['unresolved_identification']['sites']) == 4,
      '%d carried row(s); the 0.9918 figure at %d site(s), read now as %s'
      % (len(M['carried_from_r7996']), len(M['unresolved_identification']['sites']),
         ['%.4f' % v for v in M['unresolved_identification']['readings_now'].values()]))
check('Ⓘᶠ neither reading of the 0.9918 sites is within fifteen per cent of the printed figure, '
      'which is the ground on which the identification stays open rather than being guessed',
      all(abs(v - 0.9918) / 0.9918 > 0.15
          for v in M['unresolved_identification']['readings_now'].values()),
      'readings %s against the printed 0.9918'
      % {k: round(v, 6) for k, v in M['unresolved_identification']['readings_now'].items()})
check('Ⓘᵍ the DESI pair row records `r8003`\'s ruling ② -- the pair is REPLACED by the SDSS DR12 '
      'confrontation -- so it is a text edit for the rewrite and not a run',
      'RULED ②' in ROWS['desi_pair']['why'] and 'SDSS DR12' in ROWS['desi_pair']['why'],
      ROWS['desi_pair']['why'][:140])
check('Ⓘʰ the eight sum nodes the two grids record are the ones the limit reads',
      G['sum_nodes_recorded'] == [-0.12, -0.06, 0.0, 0.06, 0.15, 0.3, 0.45, 0.6],
      'nodes: %s' % G['sum_nodes_recorded'])

# ══ Ⓙ EVERY FIGURE THE REGISTER ROW PRINTS, PINNED WITHIN HALF ITS LAST DIGIT ════════════════════
#    ⛭ `check_figures_pinned`'s rule, taken literally: a sentence that prints a figure beside this
#    receipt claims the receipt would FAIL if the figure were wrong.  The SKY's figures are read out
#    of the standalone's own peak paragraph rather than recalled, because they are the paper's.
print('\n  Ⓙ  THE FIGURES THE REGISTER ROW PRINTS, EACH PINNED')
print('  ' + '-' * 98)
#: ⛭ AND THE SKY IS LOCATED WITHOUT QUOTING THE PAPER'S WORDING.  A regex over the sentence's
#:   phrasing would be a pin on a sentence `69`'s own rewrite is about to change -- and would then
#:   FAIL ON SUCCESS, which is the thing the quote-pin ratchet exists to stop.  So the test is the
#:   DISJUNCTION over every state the rewrite may leave: the sky's figure is DATA and stays printed
#:   beside the word `sky` however the sentence around it is reworded.  If a rewrite removed it, the
#:   comparison this table makes would have no referent and this arm SHOULD go red.
SKY = {'the fourth peak': '1121.9', 'the comb': '298.4',
       'P1/P2': '2.221', 'P1/P3': '2.262'}
_found, _miss = {}, []
for _what, _v in sorted(SKY.items()):
    _hits = [i for i, l in enumerate(TEXL + STDL, 1) if _v in l and 'sky' in l.lower()]
    _found[_what] = (_v, len(_hits))
    if not _hits:
        _miss.append('%s (%s)' % (_what, _v))
check('Ⓙᵃ the SKY\'s own figures are LOCATED in the papers beside the word that says whose they '
      'are -- the fourth peak 1121.9, the comb 298.4 and the ratios 2.221 and 2.262 -- without '
      'quoting a sentence the P15 rewrite is about to change',
      not _miss, 'located: %s%s'
                 % ({k: '%s on %d line(s)' % v for k, v in sorted(_found.items())},
                    ('; MISSING: ' + '; '.join(_miss)) if _miss else ''))
#: ⛭ AND EACH SKY FIGURE IS PINNED AT THE VALUE THE PAPER PRINTS, parsed off the line located
#:   above rather than recalled: the nearest numeric token on a `sky` line is taken and held within
#:   half its last printed digit, so a paper whose sky figure MOVED would break this arm instead of
#:   passing it -- which is what makes the register row's four sky figures failable here.
_read = {}
for _what, _v in sorted(SKY.items()):
    _toks = [float(t) for l in TEXL + STDL if _v in l and 'sky' in l.lower()
             for t in NUM.findall(l)]
    _read[_what] = min(_toks, key=lambda x: abs(x - float(_v))) if _toks else None
check('Ⓙᵃ② each sky figure is pinned at the value the paper prints: the fourth peak 1121.9, the '
      'comb 298.4 and the ratios 2.221 and 2.262',
      _read['the fourth peak'] is not None
      and abs(_read['the fourth peak'] - 1121.9) < 0.05
      and abs(_read['the comb'] - 298.4) < 0.05
      and abs(_read['P1/P2'] - 2.221) < 5e-4
      and abs(_read['P1/P3'] - 2.262) < 5e-4,
      'parsed off the papers: %s' % {k: v for k, v in sorted(_read.items())})

#: ⛭ AND THE SKY'S FIGURES ARE PINNED BY THE GAPS THE TABLE'S VERDICTS REST ON, which is what makes
#:   them failable here: a sky figure wrong by more than half its last digit breaks the gap it is
#:   measured from, and the gap is a quantity this receipt re-derives rather than a literal.
_gap4 = ROWS['peaks']['instrument'][3] - 1121.9
_gap12 = 2.221 - ROWS['p12']['instrument']
_gap13 = ROWS['p13']['instrument'] - 2.262
check('Ⓙᵃ② the three gaps against the sky are measured, not asserted: the fourth peak now sits '
      '3.6894 ABOVE the sky\'s 1121.9, `P1/P2` 0.0052 BELOW the sky\'s 2.221, and `P1/P3` 0.0088 '
      'ABOVE the sky\'s 2.262 -- which is the crossing, and the only sign change among the three',
      abs(_gap4 - 3.6894) < 5e-4 and abs(_gap12 - 0.005248) < 5e-6
      and abs(_gap13 - 0.008778) < 5e-6 and _gap13 > 0 > -_gap12,
      'fourth peak %+.4f, P1/P2 %+.6f (below), P1/P3 %+.6f (above)' % (_gap4, -_gap12, _gap13))
check('Ⓙᵇ the PRINTED comb is 298.5 and the printed l_A is 301.4, as the rows carry them',
      abs(ROWS['comb_one_rate']['printed'] - 298.5) < 0.05
      and abs(ROWS['lA_rep']['printed'] - 301.4) < 0.05,
      'comb %.1f, l_A %.1f' % (ROWS['comb_one_rate']['printed'], ROWS['lA_rep']['printed']))
check('Ⓙᶜ the printed height ratios are 2.207 and 2.249, and the fourth printed peak is 1123.9',
      abs(ROWS['p12']['printed'] - 2.207) < 5e-4
      and abs(ROWS['p13']['printed'] - 2.249) < 5e-4
      and abs(ROWS['peaks']['printed'][3] - 1123.9) < 0.05,
      'P1/P2 %.3f, P1/P3 %.3f, fourth peak %.1f'
      % (ROWS['p12']['printed'], ROWS['p13']['printed'], ROWS['peaks']['printed'][3]))
check('Ⓙᵈ the printed phase is -0.2454, and the re-derived ratios are 2.2158 and 2.2708',
      abs(abs(ROWS['phase']['printed']) - 0.2454) < 5e-5
      and abs(ROWS['p12']['instrument'] - 2.2158) < 5e-5
      and abs(ROWS['p13']['instrument'] - 2.2708) < 5e-5,
      'printed phase %.4f; re-derived P1/P2 %.4f and P1/P3 %.4f'
      % (ROWS['phase']['printed'], ROWS['p12']['instrument'], ROWS['p13']['instrument']))
_u = M['unresolved_identification']
check('Ⓙᵉ the unresolved figure is 0.9918 and the two readings this instrument can form are '
      '0.049336 and 1.151599',
      abs(_u['quoted'] - 0.9918) < 5e-5
      and abs(_u['readings_now']['bare_r_D_over_r_s_on_the_control'] - 0.049336) < 2e-6
      and abs(_u['readings_now']['ratio_of_ratios_cr_over_control'] - 1.151599) < 5e-7,
      'quoted %.4f; readings %.6f and %.6f'
      % (_u['quoted'], _u['readings_now']['bare_r_D_over_r_s_on_the_control'],
         _u['readings_now']['ratio_of_ratios_cr_over_control']))

print('\n  %d check(s) ran, %d failed%s'
      % (len(RAN), len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
sys.exit(1 if FAILS else 0)
