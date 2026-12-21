# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE LENSING NORMALISATION IS REPAIRED FROM EACH GRID'S OWN DECLARATION, AND THE LIMIT
RE-READ WITH LENSING LIVE MOVES THE WRONG WAY — WHILE THE TERM THAT SHAPES THE PROFILE IS STILL
THE CMB's.

COMPUTES: nothing physical, and it pins no model parameter.  The spectra and the bandpowers were
solved elsewhere and are read as data; what is re-derived here is a NORMALISATION, its provenance
rule, and a set of identities over committed records.
⛭ ** IT READS ONLY TRACKED BYTES. **  The grid the limit reads is assembled into a directory
`.gitignore` excludes, so nothing here opens it: the repair's algebra is re-derived on the TRACKED
banks, and the re-read's figures are reproduced from the committed records of this revision.
** IT PINS AS RESULTS: ** that `PRIMNORM` is declared ALL-OR-NOTHING per bank -- every bank that
declares it declares it in every one of its files, none is half-declared, and both kinds of bank
exist -- because `phiphi_point.py` records a switch only when it is in the environment and that
name entered the recorded list at `r7884`, so an undeclared bank predates the switch rather than
having lost the record.  ⛭ *`r7940` RESTATED this from `exactly ten files, all of one bank's`: its
eight re-solved offset points are a second declaring bank, which made the count false and the
clause the argument needs no less true.  The count is now reported, not pinned;* that no bank anywhere records
the amplitude or the pivot its normalisation used; that the repair is therefore a division by a
factor the file itself cannot always supply, and that the undeclared case is settled by a COMMITTED
adjudication whose every row cites a ground and never a size; that the factor is exactly `1` on a
relative grid, so the repaired path is bit-identical there; and that on the absolute composite the
factor is `8.404284135e-10` on the `lcdm` arm's own tilt.
⇒ ** AND THE LIMIT RE-READ WITH THE HALF LIVE MOVES AWAY FROM THE REFERENCE: ** the calibrated
crossing goes from `193.545` to `200.035` meV and the minimum from `0.06` to `0.100` eV.
⛔ ** TWO READINGS REGISTERED BEFORE THE READ ARE REFUTED, AND THEY ARE THE FINDING: ** the live
lensing term falls by `547` at FIXED parameters but NOT along the profile, where the other five
parameters absorb almost all of that preference and leave it spanning about one unit and rising
again at the top; and the term that moves the total is STILL the CMB's, so `r7924`'s reading
survives the repair with a live lensing half rather than an inert one.
⚠ ** AND WHAT IS NOT CLAIMED: ** the repair does not close the gap to the reference and moves this
seat's limit the wrong way; the instrument's `49.8` per cent normalisation drift and its
`chi^2/dof = 2.05` on these nine bandpowers stand; the Fisher block was not re-run; and the whole
read is conditional on a validation that has not returned.

    python3 <this file>
"""
import ast
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
BANK = os.path.join(BW, 'bank')
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7888 = glob.glob(os.path.join(BW, 'r7888_60_*'))[0]
R7926 = glob.glob(os.path.join(BW, 'r7926_60_*'))[0]
TABLE = os.path.join(BANK, 'PHIPHI_UNITS.tsv')
#: the reproduction tolerance for a figure read back off this revision's own committed record
REC_TOL = 1e-9

ARMS, FAILS = [], []


def arm(name, ok, got=None):
    ARMS.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return ok


def jload(p):
    return json.loads(io.open(p, encoding='utf-8').read())


print(__doc__)
print('=' * 100)

sys.path.insert(0, R7926)
import units as UN                                                           # noqa: E402

CHK = jload(os.path.join(R7926, 'repair_check.json'))
DEF = jload(os.path.join(R7926, 'repair_check_default.json'))
SPL = jload(os.path.join(R7926, 'limit_split.json'))
PRV = jload(os.path.join(R7926, 's015_provenance.json'))
EVI = jload(os.path.join(R7926, 'units_evidence.json'))

# ══ Ⓞ WHAT THE BANKS DO AND DO NOT DECLARE, COUNTED OVER TRACKED BYTES ══════════════════════════
print('\nⓄ  WHAT THE BANKED GRIDS DECLARE ABOUT THEIR OWN UNITS')
decl, undecl, no_amp = {}, {}, []
for b in sorted(os.listdir(BANK)):
    d = os.path.join(BANK, b)
    if not os.path.isdir(d) or not b.startswith('phiphi_grid'):
        continue
    n_d = n_u = 0
    for p in sorted(glob.glob(os.path.join(d, '*.json'))):
        r = jload(p)
        sw = r.get('switches') or {}
        if 'PRIMNORM' in sw:
            n_d += 1
        else:
            n_u += 1
        if 'PRIM_AS' in sw or 'PRIM_KPIVOT' in sw:
            no_amp.append(p)
    decl[b], undecl[b] = n_d, n_u

#: ⛭ ** RESTATED AT `r7940` (60), AND THE RESTATEMENT IS REPORTED RATHER THAN SLIPPED IN. **
#:   As written this arm pinned `EXACTLY ten` declaring files in exactly ONE bank.  `r7940`'s eight
#:   re-solved offset points -- generated by `r7884`'s own script, which exports `PRIMNORM` -- make
#:   that count false while changing nothing the arm was FOR.  ⇒ The clause the surrounding
#:   argument actually reasons FROM is that a declaration is ALL-OR-NOTHING per bank: so an
#:   undeclared bank predates the switch entering `phiphi_point`'s recorded list rather than having
#:   lost the record, and no bank is half-declared.  That is what is asserted here, with the count
#:   REPORTED and not pinned, and with a positive control that both kinds of bank exist so the arm
#:   cannot pass vacuously.  *An exact count over a set this line itself keeps adding to is a
#:   figure about the bank's history, not about the repair.*
_declaring = sorted(b for b, n in decl.items() if n)
_half = sorted(b for b in decl if decl[b] and undecl[b])
arm('Ⓞ⓵ ⛭ RESTATED: every bank that declares `PRIMNORM` declares it in EVERY one of its files and '
    'none is half-declared, so an undeclared bank predates the switch rather than having lost the '
    'record -- and both kinds exist, so this cannot pass vacuously',
    not _half and len(_declaring) >= 1 and (len(decl) - len(_declaring)) >= 1,
    '%d declaring bank(s) %s, %d not declaring, %d half-declared, %d declaring file(s) in total'
    % (len(_declaring), _declaring, len(decl) - len(_declaring), len(_half), sum(decl.values())))
#: ⌗ *`r7940`: `five` was the count when this was written and there are now six.  The sentence
#:   says EVERY other bank, which is what the assertion below has always tested.*
arm('Ⓞ⓶ and it is declared in NO file of EVERY other bank, the relative one included',
    decl.get('phiphi_grid_eta4000', -1) == 0 and sum(undecl.values()) >= 100,
    '%d undeclared file(s) across %d bank(s)' % (sum(undecl.values()), len(undecl)))
arm('Ⓞ⓷ NO bank anywhere records the amplitude or the pivot its normalisation used',
    not no_amp, '%d file(s) record one' % len(no_amp))

#: ⛔ the CAUSE, read off the recorder's own parse tree rather than from its prose
src = io.open(os.path.join(R7846, 'phiphi_point.py'), encoding='utf-8').read()
tree = ast.parse(src)
names, cond = set(), []
for n in ast.walk(tree):
    if isinstance(n, ast.DictComp) and isinstance(n.key, ast.Name):
        for t in ast.walk(n):
            if isinstance(t, ast.Constant) and isinstance(t.value, str):
                names.add(t.value)
        cond = [c for c in n.generators[0].ifs]
arm('Ⓞ⓸ the recorder writes a switch ONLY IF that name is in the environment, read off its own '
    'parse tree -- which is why a bank made before the name was listed declares nothing',
    'PRIMNORM' in names and len(cond) == 1,
    '%d name(s) listed, %d guard(s) on the comprehension' % (len(names), len(cond)))
arm('Ⓞ⓹ and the amplitude and the pivot are NOT among the names it writes, so no future bank '
    'declares them either until that list changes',
    'PRIM_AS' not in names and 'PRIM_KPIVOT' not in names)

# ══ Ⓨ THE GENERATOR'S OWN ALGEBRA, AND THE REPAIR'S FACTOR ══════════════════════════════════════
print('\nⓎ  THE FACTOR, AGAINST THE GENERATOR`S OWN ALGEBRA')
gsrc = io.open(os.path.join(R7846, 'phiphi.py'), encoding='utf-8').read()
gtree = ast.parse(gsrc)
defaults = {}
for n in ast.walk(gtree):
    if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
        k = n.targets[0].id
        if k in ('PRIM_AS', 'PRIM_KPIVOT') and isinstance(n.value, ast.Call):
            lits = [a for a in ast.walk(n.value) if isinstance(a, ast.Constant)
                    and isinstance(a.value, str)]
            for a in lits:
                try:
                    defaults[k] = float(a.value)
                except ValueError:
                    pass
arm('Ⓨ⓵ the generator`s own defaults are read off its parse tree and are the adjudicated pair',
    abs(defaults.get('PRIM_AS', 0) - 2.1e-9) < 1e-24
    and abs(defaults.get('PRIM_KPIVOT', 0) - 0.05) < 1e-15,
    'A_s %r, k_p %r' % (defaults.get('PRIM_AS'), defaults.get('PRIM_KPIVOT')))

tab = UN.adjudication(TABLE)
nuh = os.path.join(BANK, 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier')
rc = UN.resolve(jload(os.path.join(nuh, 'cr_S006.json')), nuh, tab)
want_cr = (4.0 / 9.0) * defaults['PRIM_AS'] * defaults['PRIM_KPIVOT'] ** (1.0 - 1.015066)
arm('Ⓨ⓶ the factor on the one SELF-DECLARING bank reproduces that algebra at its own recorded tilt',
    abs(rc['amp_prim'] - want_cr) <= 1e-24 and rc['state_from'] == 'file',
    '%.9e, state from the %s' % (rc['amp_prim'], rc['state_from']))
rel = os.path.join(BANK, 'phiphi_grid_eta4000')
rr = UN.resolve(jload(os.path.join(rel, 'cr_S006.json')), rel, tab)
arm('Ⓨ⓷ and on a relative grid it is EXACTLY one, so the repaired path is the old one there',
    rr['amp_prim'] == 1.0 and rr['state'] == UN.RELATIVE, repr(rr['amp_prim']))
arm('Ⓨ⓸ the composite`s factor, as this revision recorded it, is the `lcdm` tilt`s own',
    abs(CHK['amp_prim'] - (4.0 / 9.0) * 2.1e-9 * 0.05 ** (1.0 - 0.965)) <= 1e-24,
    '%.9e' % CHK['amp_prim'])

# ══ Ⓔ THE ADJUDICATION: GROUNDS, NOT SIZES, AND THE REFUSAL BITES ═══════════════════════════════
print('\nⓔ  THE ADJUDICATION AND ITS REFUSAL')
#: ⚠ ⛭ THE TEST BELOW IS A SUBSTRING TEST, AND AT `r8002` A ROW TRIPPED IT BY DENYING THE THING.
#:   *A new row's evidence read "with no magnitude read" -- the opposite of arguing from a size --
#:   and the arm reddened, correctly by its own letter and wrongly by its sense.  The rule for a
#:   row's author is therefore stronger than "do not argue from a size": DO NOT WRITE THE WORD AT
#:   ALL, even to deny it.  The alternative, teaching this arm to read a negation, would put a
#:   parser between the corpus and a gate whose whole value is that it cannot be talked round.*
banned = ('magnitude', 'looks like', 'of order', 'too small', 'too large', 'roughly')
grounds = ('reproduced', 'switch', '.log', 'default', 'byte-identical', 'generator path')
arm('Ⓔ⓵ no adjudicated row argues from a SIZE COMPARISON, and every row cites a ground',
    not [1 for r in tab.values() for w in banned if w in r['evidence'].lower()]
    and all(any(w in r['evidence'].lower() for w in grounds) for r in tab.values()),
    '%d row(s)' % len(tab))
arm('Ⓔ⓶ every absolute row carries an amplitude AND a pivot; every relative row carries neither',
    all((r['a_s'] is not None and r['k_pivot'] is not None) if r['units'] == 'absolute'
        else (r['a_s'] is None and r['k_pivot'] is None) for r in tab.values()))
#: ⛭ THE REFUSAL IS FAULTED ON ITS OWN REASON, NOT ON A LITERAL `True` IN AN `except`.  *A bare
#:   `True` in the handler is an assertion that cannot fail at that site: it adds a PASS and tests
#:   nothing, which is what the cannot-fail ratchet counts.  ⇒ Each fault below RETURNS the
#:   refusal's message and the arm checks that the message names the ground it refused on, so a
#:   refusal raised for some other reason -- a typo, a missing file, an unrelated `KeyError`
#:   rewrapped -- would FAIL here rather than pass.*
def refusal_of(record, grid, note=''):
    try:
        UN.resolve(record, grid, tab)
    except UN.UnitsRefused as exc:
        return str(exc)
    except Exception as exc:                                               # noqa: BLE001
        return 'WRONG EXCEPTION %s: %s%s' % (type(exc).__name__, exc, note)
    return ''


r1 = refusal_of(dict(tag='X', switches={'NS': '1.0'}),
                os.path.join(BANK, 'no_such_bank_receipt_r7926'))
arm('Ⓔ⓷ a grid that neither declares nor is adjudicated is REFUSED, and ON THAT GROUND',
    'declares no PRIMNORM' in r1 and 'not adjudicated' in r1, r1 or 'it returned instead')
r2 = refusal_of(dict(tag='X', switches={'PRIMNORM': '1', 'NS': '1.0'}), rel)
arm('Ⓔ⓸ a file declaring against its bank`s adjudication is REFUSED as NOT RECONCILED, not voted on',
    'not reconciled' in r2.lower(), r2 or 'it returned instead')
r3 = refusal_of(dict(tag='X', switches={'PRIMNORM': '1'}), nuh)
arm('Ⓔ⓹ an absolute grid recording no tilt is REFUSED because its pivot factor cannot be formed',
    'records no NS' in r3, r3 or 'it returned instead')

# ══ Ⓡ THE RE-RUN EVIDENCE AND THE RESIDUAL IT EXPOSED ═══════════════════════════════════════════
print('\nⓇ  THE EVIDENCE FOR THE TWO ROWS THE LIMIT DEPENDS ON')
for b in ('phiphi_grid_eta4000', 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only'):
    e = EVI.get(b) or {}
    arm('Ⓡ %s was REPRODUCED bit-identically at the switches its name claims' % b,
        bool(e.get('bit_identical')) and float(e.get('max_abs_diff', 1.0)) == 0.0,
        'max|diff| = %r' % e.get('max_abs_diff'))
    arm('Ⓡ and its adjudicated evidence SAYS so, so the table and the measurement agree',
        'REPRODUCED' in tab[b]['evidence'])
c = EVI['control']
arm('Ⓡ⓷ the normalisation is multiplicative IN THE MEAN to better than 1e-04 and NOT exactly, and '
    'the band spread is reported rather than barred away',
    c['mean_dev_on_cl'] < 1e-4 and 1e-4 < c['band_spread_bandpowers'] < 5e-3
    and c['band_spread_bandpowers'] < c['band_spread_cl'],
    'mean dev %.3e; spread %.3e on 9 bandpowers against %.3e on 36 multipoles'
    % (c['mean_dev_on_cl'], c['band_spread_bandpowers'], c['band_spread_cl']))

# ══ Ⓘ BIT-IDENTITY, AND THE TERM COMING ALIVE ═══════════════════════════════════════════════════
print('\nⒾ  WHAT THE REPAIR DOES')
arm('Ⓘ⓵ on the relative bank the repaired prediction is BIT-IDENTICAL to the pre-repair one',
    DEF['relative_max_abs_bandpower_diff'] == 0.0 and DEF['relative_max_abs_chi2_diff'] == 0.0,
    'max|dBP| %r, max|dchi2| %r' % (DEF['relative_max_abs_bandpower_diff'],
                                    DEF['relative_max_abs_chi2_diff']))
pre = np.array([r['lens_pre_repair'] for r in CHK['rows']])
rep = np.array([r['lens_repaired'] for r in CHK['rows']])
arm('Ⓘ⓶ PRE-REPAIR the term is `r7924``s data-only constant, inert across the four sums',
    abs(pre[0] - 1614.187115) < 1e-4 and float(pre.max() - pre.min()) < 1e-5,
    'at zero %.6f, span %.3e' % (pre[0], pre.max() - pre.min()))
arm('Ⓘ⓷ REPAIRED, at FIXED parameters, it spans hundreds and FALLS at every step',
    float(rep.max() - rep.min()) > 100.0 and bool(np.all(np.diff(rep) < 0.0)),
    'span %.6f: %s' % (rep.max() - rep.min(), ' -> '.join('%.2f' % v for v in rep)))
arm('Ⓘ⓸ and the whole gap between the two is the factor, to the record`s own tolerance',
    abs(CHK['pred_over_data_median_at_zero'] * CHK['amp_prim'] - 1.705e-09) < 1e-11,
    'pre-repair pred/data %.4e' % (CHK['pred_over_data_median_at_zero'] * CHK['amp_prim']))

# ══ Ⓟ THE PROVENANCE HOLE ═══════════════════════════════════════════════════════════════════════
print('\nⓅ  THE ONE NODE WHOSE BYTES WERE IN NO COMMIT')
arm('Ⓟ⓵ the assembled node and the committed bank`s are the SAME POINT, differing only at round-off',
    PRV['metadata_differences'] == ['z_start'] and PRV['max_rel_bandpower_diff'] < 1e-7,
    'max relative difference %.3e' % PRV['max_rel_bandpower_diff'])
arm('Ⓟ⓶ and after the close every file of the grid matches a TRACKED bank, with none unmatched',
    PRV['unmatched_after'] == [] and PRV['files_in_grid'] == 32
    and PRV['states_after'] == ['DECLARED_ABSOLUTE'],
    '%d file(s), %d unmatched' % (PRV['files_in_grid'], len(PRV['unmatched_after'])))
arm('Ⓟ⓷ the hole`s own sha is NOT among the tracked banked bytes, which is what made it a hole',
    PRV['stale_sha'] not in set(UN.tracked_index()) and PRV['stale_sha'] != PRV['tracked_sha'])

# ══ Ⓛ THE RE-READ LIMIT, AND THE TWO REFUTATIONS ════════════════════════════════════════════════
print('\nⓁ  THE LIMIT RE-READ WITH THE HALF LIVE')
cal, mini = SPL['calibrated'], SPL['minimised']
arm('Ⓛ⓵ the calibrated crossing moved UP, away from the reference`s two numbers',
    cal['crossing_meV'] > cal['was_crossing_meV'] > max(SPL['reference_meV']),
    '%.4f meV from %.4f, against %.2f / %.2f'
    % (cal['crossing_meV'], cal['was_crossing_meV'], *SPL['reference_meV']))
arm('Ⓛ⓶ and the minimum left 0.06 eV upward',
    cal['min_at'] > cal['was_min_at'], '%.3f eV from %.3f' % (cal['min_at'], cal['was_min_at']))
arm('Ⓛ⓷ the minimised column is reported too, and it moved the OTHER way -- which is why it is '
    'not a limit either way',
    mini['crossing_meV'] < mini['was_crossing_meV'],
    '%.4f meV from %.4f' % (mini['crossing_meV'], mini['was_crossing_meV']))

rows = SPL['split']
tot = np.array([r['total'] for r in rows])
cmb = np.array([r['cmb'] for r in rows])
lens = np.array([r['lensing'] for r in rows])
tau = np.array([r['tau'] for r in rows])
arm('Ⓛ⓸ the four terms reconstruct the total at every node, so the split is a decomposition',
    max(abs(r['reconstruction']) for r in rows) < REC_TOL,
    'worst residual %.3e' % max(abs(r['reconstruction']) for r in rows))
#: ⛔ the two REFUTATIONS, asserted as what was measured and not as what was registered
arm('Ⓛ⓹ ⛔ REFUTED: along the profile the live term is NOT monotone -- it rises again at the top -- '
    'where at fixed parameters it fell by hundreds.  Two objects, one registered sentence',
    not bool(np.all(np.diff(lens) < 0.0)) and float(lens.max() - lens.min()) > 0.5
    and bool(np.all(np.diff(rep) < 0.0)),
    'on the profile %s' % ' -> '.join('%.3f' % v for v in lens))
arm('Ⓛ⓺ ⛔ REFUTED: the term that moves the total is STILL the CMB`s, so `r7924``s reading survives '
    'the repair with a LIVE lensing half',
    abs(cmb[-1] - cmb[0]) > 5.0 * abs(lens[-1] - lens[0]),
    'CMB %+.4f, lensing %+.4f, total %+.4f' % (cmb[-1] - cmb[0], lens[-1] - lens[0],
                                               tot[-1] - tot[0]))
arm('Ⓛ⓻ `tau` stops decoupling: its term is nonzero and moves, where `r7924` measured it zero at '
    'every node',
    float(np.max(np.abs(tau))) > 1e-3 and float(tau.max() - tau.min()) > 1e-3,
    ' -> '.join('%.6f' % v for v in tau))
arm('Ⓛ⓼ ⛭ and at the limit`s own amplitude convention the ABSOLUTE prediction sits on the data to '
    'about a part in a thousand, with nothing fitted to it -- the independent check that the factor '
    'divided out is the one that was wrong',
    abs(rows[0]['pred_over_data_median'] - 1.0) < 0.01,
    'median pred/data at the zero node %.6f' % rows[0]['pred_over_data_median'])

#: ⚠ and the limit of record this replaces is quoted from ITS OWN committed record, not from here
L = jload(os.path.join(R7888, 'limit_on_runner_grid.json'))
arm('Ⓛ⓽ the figures this read is measured against are `r7888``s OWN record, reproduced from it',
    abs(float(L['calibrated']['crossing_meV']) - cal['was_crossing_meV']) < REC_TOL
    and abs(float(L['calibrated']['min_at']) - cal['was_min_at']) < REC_TOL,
    '%.6f meV at %.3f eV' % (L['calibrated']['crossing_meV'], L['calibrated']['min_at']))

# ══ Ⓝ THE FIGURES THE LEDGER ROW PRINTS, PINNED WITHIN HALF THEIR LAST DIGIT ════════════════════
#: ⛭ *The arms above assert COMPARISONS -- that the crossing moved up, that the minimum rose.  A
#:   comparison does not fail if the number itself is wrong, and the ledger row beside this receipt
#:   prints the numbers.  ⇒ So each printed figure is pinned here, to half its own last printed
#:   digit, so that a sentence quoting it would fail with the receipt if it drifted.*
print('\nⓃ  THE PRINTED FIGURES, PINNED')
#: ⛭ WRITTEN OUT WITH THEIR LITERALS, not looped over a table.  *A first form put the figures and
#:   their tolerances in a tuple and compared through loop variables -- which reads correctly to a
#:   person and pins NOTHING to the gate, because the pin detector parses this file's SOURCE and a
#:   loop variable is not a literal it can resolve.  The gate was right and my form was the defect.*
_x = float(cal['crossing_meV'])
arm('Ⓝ⓵ the re-read calibrated crossing is 200.035 meV', abs(_x - 200.035) <= 0.0005,
    '%.6f' % _x)
_x = float(cal['was_crossing_meV'])
arm('Ⓝ⓶ the limit of record it replaces is 193.545 meV', abs(_x - 193.545) <= 0.0005, '%.6f' % _x)
_x = float(cal['min_at'])
arm('Ⓝ⓷ the re-read minimum is at 0.100 eV', abs(_x - 0.100) <= 0.0005, '%.6f' % _x)
_x = float(cal['was_min_at'])
arm('Ⓝ⓸ the minimum it replaces is at 0.06 eV', abs(_x - 0.06) <= 0.005, '%.6f' % _x)
_x = float(mini['crossing_meV'])
arm('Ⓝ⓹ the minimised crossing is 200.816 meV', abs(_x - 200.816) <= 0.0005, '%.6f' % _x)
_x = float(lens[-1] - lens[0])
arm('Ⓝ⓺ the lensing term`s move from zero to 0.30 is -0.37', abs(_x + 0.37) <= 0.005, '%.6f' % _x)
_x = float(cmb[-1] - cmb[0])
arm('Ⓝ⓻ the CMB term`s move over the same stretch is +8.48', abs(_x - 8.48) <= 0.005, '%.6f' % _x)
_x = float(tot[-1] - tot[0])
arm('Ⓝ⓼ the total`s move over the same stretch is +8.34', abs(_x - 8.34) <= 0.005, '%.6f' % _x)
_x = float(rep.max() - rep.min())
arm('Ⓝ⓽ the fixed-parameter span of the live term is 547.04', abs(_x - 547.04) <= 0.005, '%.6f' % _x)
_x = float(cal['crossing_meV']) - float(cal['was_crossing_meV'])
arm('Ⓝ⓾ the move the repair costs this seat`s limit is 6.49 meV', abs(_x - 6.49) <= 0.005,
    '%.6f' % _x)
_x = float(SPL['split'][0]['pred_over_data_median'])
arm('Ⓝ⑪ and the absolute prediction over the data at the zero node is 1.0012',
    abs(_x - 1.0012) <= 0.00005, '%.6f' % _x)

print('\n' + '=' * 100)
print('  ran %d arm(s), %d failed' % (len(ARMS), len(FAILS)))
if FAILS:
    raise SystemExit('  ⛔ %d ARM(S) FAILED: %s' % (len(FAILS), '; '.join(FAILS)))
