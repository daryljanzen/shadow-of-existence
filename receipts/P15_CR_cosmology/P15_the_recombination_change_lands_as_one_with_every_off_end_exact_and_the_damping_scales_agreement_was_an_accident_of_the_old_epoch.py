# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE RECOMBINATION CHANGE LANDS IN THE SOLVER AS ONE -- NINE PARTS, EACH WITH ITS OWN OFF
END, AND WITH ALL NINE OFF THE SOLVER IS THE PRE-CHANGE ONE BIT FOR BIT -- AND THE DAMPING SCALE'S
AGREEMENT WITH THE REFERENCE'S BANK TURNS OUT TO HAVE BEEN AN ACCIDENT OF THE OLD EPOCH.

COMPUTES: nothing physical.  It reads `r7996`'s record -- the full-precision identity panel measured
against the module as `origin/main` carries it, the epoch at the landed configuration and with all
nine parts off, the per-part split, the composition, and `k_D` read at two epochs on both sides --
and it checks their teeth.  No spectrum and no reference solve.
⛔ ** IT PINS THE BINDING CONTROL FIRST: ** that with all nine parts OFF today's solver reproduces
the PRE-CHANGE one bit for bit, on both arms, over every background figure, ruler and grid sum the
instrument's own panel reads.  That is the clause the landing REASONS FROM -- that every row banked
before `r7996` stays reproducible from the command that made it -- and without it the change would
be a silent re-coding rather than a landing.
** IT PINS AS RESULTS: ** the module's own `tau = 1` at `-0.003653` in `z` from the reference's own
crossing, reproducing `r7994`'s worker to `2.25e-04`; `+1.101200` with all nine off; the eight
part worths, which SUM to `-1.112280` where the epoch moves `-1.104853`, leaving `+0.007427` in
their interaction; the mass ratio at `3.971422314506`, which is CAMB's own to `-9.0e-07`; and the
cost of retiring the literal epoch, `-0.001211` per cent on `r_s`.
=> ** AND THE FINDING THE CHANGE EXPOSED, WHICH IS NOT WHAT IT WAS LANDED FOR. ** Against the
reference's banked `k_D`, the pre-change instrument read `-0.00012` per cent at the reference's own
epoch and `+0.46250` per cent at its own crossing -- one quantity with two readings 3800 times
apart, because the epoch was `+1.10` too high and the history's error cancelled against it.  After
the change the two readings agree with each other to `0.00154` per cent and BOTH sit at `-0.15662`.
So an accidental agreement has become an honest, epoch-independent residual.
⛭⛭ ** TWO REGISTERED EXPECTATIONS ARE REFUTED AND RESTATED IN THE RECORD'S OWN `refuted` MAP, AND
THIS RECEIPT PINS THE RESTATEMENTS RATHER THAN THE EXPECTATIONS: ** `r_s` does NOT move across the
change, because it is integrated to the LITERAL epoch; and the two measured hydrogen levels ARE in
the `3:4` ratio, to `1.024264e-06`, because the reduced-mass correction cancels between them -- so
what the measured pair buys is the ABSOLUTE scale and not the ratio.
⌗ *Every figure here is pinned by COMPARISON against a value parsed out of the record, and every
figure that is a difference is bound to a local first, because nested arithmetic inside the
comparison is not recognised as a pin.*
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
R7996 = glob.glob(os.path.join(BW, 'r7996_60_*'))[0]
MODEL = os.path.join(BW, 'ACOUSTIC_two_arm.py')
SOLVER = os.path.join(ROOT, 'storyboard_receipts', 'RD_diffusion_direct.py')
GATE = os.path.join(ROOT, 'corpus', 'check_recombination_change.py')

RAN, FAILS = [], []


def check(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


REC = json.load(io.open(os.path.join(R7996, 'the_change_lands.json'), encoding='utf-8'))
SRC = io.open(MODEL, encoding='utf-8').read()
TREE = ast.parse(SRC)
SOL = io.open(SOLVER, encoding='utf-8').read()
SOLTREE = ast.parse(SOL)
CELLS = REC['cells']
ON, OFF = CELLS['eight_on'], CELLS['all_off']
PARTS = REC['parts']

print('\n  ' + '=' * 96)
print('  P15 — the recombination change lands as one, and k_D`s agreement was an accident')
print('  ' + '=' * 96 + '\n')

# ---------------------------------------------------------------- Ⓒ the binding control first
print('  Ⓒ the binding control: the pre-change solver is still exactly reachable')
_fields = REC['fields_per_arm']
check('Ⓒ① with all nine parts OFF today`s solver reproduces the PRE-CHANGE one bit for bit, on '
      'both arms, over every background figure, ruler and grid sum the instrument`s own panel '
      'reads — measured against the module as `origin/main` carries it, in a detached worktree, so '
      'the claim is reproducible and not remembered',
      REC['off_end_identical_both_arms'] is True and _fields >= 24,
      '%d full-precision fields per arm' % _fields)
_pre, _now = CELLS['panel_pre'], CELLS['panel_all_off']
check('Ⓒ② and the panel is not vacuous: it was taken on BOTH arms and the two arms are DIFFERENT '
      'objects, so the identity is an identity between programs and not between a thing and itself',
      sorted(_pre) == sorted(_now) == ['cr', 'lcdm'] and _pre['lcdm'] != _pre['cr'],
      'both arms present, and the two arms` panels differ')
_sw = REC['switches']
_bound = {n.targets[0].id for n in SOLTREE.body
          if isinstance(n, ast.Assign) and len(n.targets) == 1
          and isinstance(n.targets[0], ast.Name) and n.targets[0].id in _sw}
#: ⛔ *THE NINE ARE NAMED HERE AND THE LIVE SET IS READ MONOTONICALLY, not counted: an equality
#:   on the solver's switch set is an equality on a set another seat can move, and it would redden
#:   this arm the day a tenth recombination knob lands -- a red that would say nothing about this
#:   revision.  What the arm needs is that each of THESE nine is its own module-level switch.*
_NINE = ('RECLEV', 'RECALPHA', 'RECGAUSS', 'RECSTART', 'RECNE', 'RECTM', 'RECMH',
         'HEMASS', 'HEEVOLVE')
check('Ⓒ③ and each of the nine this revision landed is its OWN module-level switch in the solver, '
      'read off that file`s parse tree rather than taken from the record, so "nine parts" is a '
      'count of knobs and not a description',
      set(_NINE) == set(_sw) and set(_NINE) <= _bound,
      'the nine named here are the nine the record carries, and all are bound at module level: %s'
      % ', '.join(sorted(_NINE)))

# ---------------------------------------------------------------- Ⓔ the epoch
print('\n  Ⓔ the epoch, and the number the module had to reproduce')
_gap = REC['module_gap']
_worker = REC['worker_gap']
_apart = abs(_gap - _worker)
check('Ⓔ① the module`s own `tau = 1` lands `-0.003653` in `z` from the reference`s own crossing',
      abs(_gap - (-0.003653)) < 5e-07,
      '%+.9f against the reference`s %.10f' % (_gap, REC['z_camb_tau1']))
check('Ⓔ② and it reproduces the `-0.003878` `r7994` measured in `r7990``s WORKER to `2.25e-04` in '
      '`z`, inside the `5e-04` registered — so the terms moved into the solver are the terms the '
      'worker had, and not a second repair that happens to land',
      abs(_apart - 2.25e-04) < 5e-07 and _apart < 5e-04,
      'module %+.9f, worker %+.9f, apart %.3e' % (_gap, _worker, _apart))
_allout = REC['all_off_gap']
check('Ⓔ③ while all nine off is `+1.101200` out — so the change is worth `1.10` in `z` and the '
      'landing is not a tightening of something already close',
      abs(_allout - 1.101200) < 5e-05,
      'all nine off %+.6f' % _allout)
check('Ⓔ④ and the criterion is well posed on BOTH configurations: `tau` from today is monotone and '
      'crosses one exactly once each, so the epoch is a crossing and not a nearest grid point',
      ON['criterion']['tau_crossings_of_one'] == 1 and ON['criterion']['tau_monotone'] is True
      and OFF['criterion']['tau_crossings_of_one'] == 1 and OFF['criterion']['tau_monotone'] is True,
      'one crossing and monotone on each')

# ---------------------------------------------------------------- Ⓟ the split
print('\n  Ⓟ the split, part by part, and that it does not add up')
#: ⛔ *UNROLLED ON PURPOSE AND NOT A LOOP: a comparison whose constant is a loop variable does
#:   not pin anything -- `check_figures_pinned` reads the literal in the expression, and so does a
#:   reader.  Each worth is NEGATED INSIDE THE COMPARISON (`abs(x - (-c))`) rather than written as
#:   `abs(x + c)`, because the second form is not recognised as a pin either.*
_w = {k: PARTS[k]['worth_in_z'] for k in PARTS}
_lev = _w['RECLEV']
check('Ⓟ①ᵃ the two measured hydrogen levels, turned off ALONE, are worth `-0.506769` in `z` — the '
      'largest single part, and more than the whole gap the change had to close',
      abs(_lev - (-0.506769)) < 5e-06, '%+.9f' % _lev)
_gau = _w['RECGAUSS']
check('Ⓟ①ᵇ the double Gaussian on the escape rate, off alone, `-0.360987`',
      abs(_gau - (-0.360987)) < 5e-06, '%+.9f' % _gau)
_alp = _w['RECALPHA']
check('Ⓟ①ᶜ the Pequignot coefficient with v1.5`s fudge, off alone, `-0.289131`',
      abs(_alp - (-0.289131)) < 5e-06, '%+.9f' % _alp)
_tm = _w['RECTM']
check('Ⓟ①ᵈ the matter temperature evolved, off alone, `+0.046861` — the one part that pushes the '
      'other way, and the same figure `r7994` measured in the worker',
      abs(_tm - 0.046861) < 5e-06, '%+.9f' % _tm)
_mh = _w['RECMH']
check('Ⓟ①ᵉ RECFAST`s own hydrogen mass, off alone, `-0.002278`',
      #: ⛭ tightened to `5e-07` because this worth is small enough that `0.05` per cent of it
      #:   (`1.1e-06`) is the coarser of the gate's two rules, and `5e-06` was looser than that
      abs(_mh - (-0.002278)) < 5e-07, '%+.9f' % _mh)
_hm = _w['HEMASS']
check('Ⓟ①ᶠ and the helium-to-hydrogen mass ratio, off alone, `+0.000023` — three orders under the '
      'parts above it, which is what Ⓗ goes on to make an argument out of',
      abs(_hm - 0.000023) < 5e-06, '%+.9f' % _hm)
_he1, _he2 = _w['RECSTART'], _w['RECNE']
check('Ⓟ② and the two HELIUM-ELECTRON parts are inert to under `2e-09` in `z` each — this solver`s '
      'own round-off floor and NOT an exact zero, which is stated in those terms because the epoch '
      'sits where helium is already neutral and a cancellation is not what is being claimed',
      abs(_he1) < 2e-09 and abs(_he2) < 2e-09 and _he1 != 0.0 and _he2 != 0.0,
      'the Saha start %+.3e, the recombination term`s n_e %+.3e' % (_he1, _he2))
_sum, _whole = REC['parts_sum_in_z'], REC['whole_change_in_z']
_cross = REC['parts_cross_term_in_z']
check('Ⓟ③ ⛔ AND IT IS NOT ADDITIVE: the eight worths sum to `-1.112280` where the whole change '
      'moves the epoch `-1.104853`, leaving `+0.007427` in their interaction — so no figure above '
      'is a share of a total, and each is read with the other seven standing',
      abs(_sum - (-1.112280)) < 5e-06 and abs(_whole - (-1.104853)) < 5e-06
      and abs(_cross - 0.007427) < 5e-06,
      'sum %+.6f, whole %+.6f, cross term %+.6f' % (_sum, _whole, _cross))

# ---------------------------------------------------------------- Ⓚ the composition
print('\n  Ⓚ the composition, and the ratio that was left too cautious')
_ratio = float(REC['composition']['on']['he_h_mass_ratio'])
_rgap = _ratio / 3.971425883512839 - 1.0
check('Ⓚ① the helium-to-hydrogen mass ratio is FORMED from the solver`s own atomic masses and '
      'lands at `3.971422314506`, which is CAMB`s own `3.971425883512839` to `-9.0e-07` relative — '
      'so it is the reference`s ratio and not a number fitted to agree with it',
      abs(_ratio - 3.971422314506) < 5e-12 and abs(_rgap - (-9.0e-07)) < 5e-09,
      '%.12f, %+.3e from CAMB`s' % (_ratio, _rgap))
_fhe = float(REC['composition']['on']['f_He'])
_fgap = _fhe / 0.08196825 - 1.0
check('Ⓚ② and `f_He` lands on `69``s measured `0.08196825` to `+6.4e-06`, while the OFF end is the '
      'flat `4` the file coded — so `r7994``s `Ⓜ③ᵣ` ("neither CAMB`s ratio nor a flat 4") was too '
      'cautious, and the residual it was reporting was the `Y_P` difference between the two sides',
      abs(_fgap - 6.4e-06) < 5e-08 and float(REC['composition']['off']['he_h_mass_ratio']) == 4.0,
      'f_He %.17g, %+.3e from 69`s; the off end is %.1f'
      % (_fhe, _fgap, float(REC['composition']['off']['he_h_mass_ratio'])))
_b1_on = float(REC['composition']['on']['levels_J'][0])
_b1_off = float(REC['composition']['off']['levels_J'][0])
_lvl = _b1_on / _b1_off - 1.0
check('Ⓚ③ the ionisation level moves `-5.334654e-04` relative off the Rydberg the file codes, which '
      'is the reduced-mass correction a MEASURED wavenumber carries and an infinite-nuclear-mass '
      'Rydberg does not',
      abs(_lvl - (-5.334654e-04)) < 5e-10,
      'B1 on/off - 1 = %+.9e' % _lvl)
_lya_on = float(REC['composition']['on']['levels_J'][2])
_three_quarters = 0.75 * _b1_on
_lya_ratio = _lya_on / _three_quarters - 1.0
check('Ⓚ④ ⛭ AND THE RESTATEMENT, NOT THE EXPECTATION: the two measured levels ARE in the `3:4` '
      'ratio, to `1.024264e-06` — the reduced-mass correction CANCELS between them. ⇒ *So what the '
      'measured pair buys is the ABSOLUTE scale and not the ratio, and this arm pins that instead '
      'of the separation the registered call asked for*',
      abs(_lya_ratio - 1.024264e-06) < 5e-12,
      'E_Lya/(3/4 B1) - 1 = %+.9e' % _lya_ratio)

# ---------------------------------------------------------------- Ⓓ the finding
print('\n  Ⓓ the finding: the damping scale`s agreement was an accident of the old epoch')
_ref_kd = float(OFF['reference']['k_D'])
_off_ref = OFF['damping']['k_D_gap_at_the_reference_epoch'] * 100.0
_off_own = OFF['damping']['k_D_gap_at_this_side_own_epoch'] * 100.0
_on_ref = ON['damping']['k_D_gap_at_the_reference_epoch'] * 100.0
_on_own = ON['damping']['k_D_gap_at_this_side_own_epoch'] * 100.0
print('      against the reference`s k_D = %.17g' % _ref_kd)
print('      before: %+.5f per cent at the reference`s epoch, %+.5f at this side`s own'
      % (_off_ref, _off_own))
print('      after : %+.5f per cent at the reference`s epoch, %+.5f at this side`s own'
      % (_on_ref, _on_own))
check('Ⓓ① BEFORE the change, `k_D` read at the REFERENCE`s own epoch agreed to `-0.00012` per cent '
      'while the SAME quantity at this side`s own crossing was `+0.46250` per cent out',
      abs(_off_ref - (-0.00012)) < 5e-06 and abs(_off_own - 0.46250) < 5e-06,
      '%+.6f against %+.6f per cent' % (_off_ref, _off_own))
_spread_before = _off_own / _off_ref
check('Ⓓ② ⇒ which is ONE quantity with two readings `3861` times apart, because the epoch was '
      '`+1.10` too high and the old history`s error cancelled against the old epoch`s. *An '
      'agreement that survives only at one epoch is a coincidence, and this arm is what makes that '
      'sayable rather than suspected*',
      abs(abs(_spread_before) - 3861.0) < 1.5,
      'the two readings are %.0f times apart' % abs(_spread_before))
_agree_after = abs(_on_ref - _on_own)
check('Ⓓ③ AFTER the change the two readings agree WITH EACH OTHER to `0.00154` per cent and BOTH '
      'sit at `-0.15662` — so the accident is gone and what is left is an epoch-independent '
      '`0.157` per cent residual, which is a quantity to chase where before there was nothing to '
      'see',
      abs(_agree_after - 0.00154) < 5e-06 and abs(_on_ref - (-0.15662)) < 5e-06
      and abs(_on_own - (-0.15816)) < 5e-06,
      'after: %+.6f and %+.6f per cent, apart by %.6f' % (_on_ref, _on_own, _agree_after))

# ---------------------------------------------------------------- Ⓡ the rulers and the literal
print('\n  Ⓡ the rulers, and the literal epoch that is NOT retired')
_rs_on = float(REC['rulers']['on']['R_S'])
_rs_off = float(REC['rulers']['off']['R_S'])
check('Ⓡ① ⛭ THE RESTATEMENT, NOT THE EXPECTATION: `r_s` does NOT move across the change — it is '
      'integrated to the LITERAL epoch, so the change reaches the history, the epoch and `k_D` but '
      'cannot reach a ruler read at a number that was never computed',
      _rs_on == _rs_off,
      '%.17g both ways' % _rs_on)
_rs_at = float(REC['rulers']['at_the_computed_epoch']['R_S'])
_cost = (_rs_at / _rs_on - 1.0) * 100.0
check('Ⓡ② and the cost of retiring the literal is MEASURED before it is paid: read at the '
      'instrument`s own crossing instead, `r_s` moves `-0.001211` per cent',
      abs(_cost - (-0.001211)) < 5e-07,
      'r_s %.17g at the literal, %.17g at the computed crossing' % (_rs_on, _rs_at))
_la_on = float(REC['rulers']['on']['L_A'])
_la_at = float(REC['rulers']['at_the_computed_epoch']['L_A'])
_dla = _la_at - _la_on
check('Ⓡ③ and `l_A` moves `+0.003741` with it, which is what makes the retirement a question about '
      'the PROJECTION and not only about a ruler',
      abs(_dla - 0.003741) < 5e-07,
      'l_A %.12f -> %.12f' % (_la_on, _la_at))


def _zrec_knob(tree):
    """the module`s own bare-name binding of the epoch, read off the parse tree

    ⛭ *Read structurally rather than matched in the text: the literal`s own two bindings are
    elements of a TUPLE target, and only this revision`s is a bare name -- so the label `Z_REC` is
    three-to-one over the file and the reader has to say which one it means.*"""
    bare, tuples = [], 0
    for n in ast.walk(tree):
        if not isinstance(n, ast.Assign):
            continue
        for t in n.targets:
            if isinstance(t, ast.Name) and t.id == 'Z_REC':
                bare.append(n.value)
            elif isinstance(t, ast.Tuple) and any(isinstance(e, ast.Name) and e.id == 'Z_REC'
                                                  for e in t.elts):
                tuples += 1
    return bare, tuples


_bare, _tuples = _zrec_knob(TREE)
# ⛭⛭⛭ ** THE TWO FORMS THE KNOB HAS BEEN LANDED IN, ENUMERATED RATHER THAN PINNED -- r8002+60. **
# *This arm used to pin the ONE form `r7996` landed, whose default is the name already holding the
#  literal; `r8002` RETIRED that literal at 69`s order `r8001` ②, so unset the knob is now the
#  instrument`s own `tau = 1` crossing and the literal is one keyword away.  A pin on the first form
#  reads the second as a defect, which it is not -- so the arm names BOTH forms, each on its exact
#  value expression (a MOVED default is still red in either), and says which consequence each one
#  carries.  Every figure in this file is measured on the state where unset IS the literal: under
#  `r7996`s form that is the default, and under `r8002`s it is `ZREC=literal`, which `r7994` and
#  `r8002` both measured bit-identical to the pre-retirement instrument.*
_ZREC_FORMS = {
    'r7996': "float(os.environ.get('ZREC', Z_REC))",
    'r8002': ("Z_REC_LITERAL if _zrec_k in ('literal', 'coded') "
              "else Z_REC_COMPUTED if _zrec_k == '' else float(_zrec_env)"),
}
_zform = next((k for k, v in _ZREC_FORMS.items()
               if len(_bare) == 1 and ast.unparse(_bare[0]) == v), None)
check('Ⓡ④ the knob is ONE bare-name binding and it is one of the TWO forms this corpus has landed, '
      'read off the parse tree on its EXACT value expression: `r7996`s, whose default is the name '
      'already holding the literal, so unset NOTHING about the epoch can respond to a background; '
      'or `r8002`s retirement, where unset it is the instrument`s own crossing and the literal is '
      'reachable at `ZREC=literal` -- the state this file`s figures are read on either way; the '
      'literal`s own two bindings are TUPLE targets and are untouched under both',
      len(_bare) == 1 and _tuples == 2 and _zform is not None,
      '1 bare-name binding in the `%s` form, beside %d tuple-target literal(s)'
      % (_zform, _tuples))
_readers = REC['z_rec_readers']
check('Ⓡ⑤ and every reader of the epoch was ENUMERATED off the parse tree BEFORE the knob was '
      'placed, which is what makes the measurement a measurement of the whole chain rather than of '
      'one line',
      sorted(_readers) == ['A_REC', 'RB_REC', 'Z_REC'] and len(REC['z_rec_lines']) >= 5,
      '%d line(s) name it; the names it feeds are %s'
      % (len(REC['z_rec_lines']), ', '.join(sorted(_readers))))

# ---------------------------------------------------------------- Ⓗ the ninth part
print('\n  Ⓗ the ninth part, not landed, and the reason measured rather than asserted')
_nohe = CELLS['he_mass_off']
_he_worth = ON['gap_to_camb'] - _nohe['gap_to_camb']
check('Ⓗ① helium`s WHOLE contribution to the composition is worth `+0.0000232` in `z` at the '
      'epoch, three orders under the `0.05` margin, because the epoch sits where helium is already '
      'neutral',
      abs(_he_worth - 0.0000232) < 5e-08,
      'the whole helium composition is worth %+.9f in z' % _he_worth)
check('Ⓗ② ⇒ so no `He I` chain can be validated by anything the epoch can SEE, and the ninth part '
      'is wired, defaulted OFF and ROUTED rather than guessed. *The measurement is what makes that '
      'a disposal and not a postponement*',
      ON['in_module']['HEEVOLVE'] is False and 'HEEVOLVE' in _sw,
      'HEEVOLVE is present and off in the landed configuration')

# ---------------------------------------------------------------- Ⓖ the gate
print('\n  Ⓖ the gate, and that it asserts the clause the change reasons from')
#: ⛔ *READ OFF THE GATE'S PARSE TREE AND NOT ITS TEXT.  A source-text match MINTS A
#:   QUOTE-PIN KEY on another file's wording, which is a pin on prose rather than on
#:   behaviour -- `r7994` made exactly that mistake on this instrument and six keys had to be
#:   withdrawn.  What this arm needs is that the gate NAMES each of the nine and REACHES the
#:   off end, and both of those are structural.*
_g = io.open(GATE, encoding='utf-8').read()
_gtree = ast.parse(_g)
_gstr = {n.value for n in ast.walk(_gtree)
         if isinstance(n, ast.Constant) and isinstance(n.value, str)}
_gzero = [n for n in ast.walk(_gtree)
          if isinstance(n, ast.Constant) and n.value == '0']
check('Ⓖ① the change carries its own gate in `corpus/`, and that gate NAMES all nine parts '
      'and reaches the OFF END rather than asserting the presence of any one default — which '
      'is the clause the landing reasons from',
      os.path.exists(GATE) and set(_NINE) <= _gstr and bool(_gzero),
      '%d bytes; the gate names all nine and sets `0` at %d site(s)'
      % (len(_g), len(_gzero)))
_decl = [n for n in SOLTREE.body
         if isinstance(n, ast.FunctionDef) and n.name == '_recsw']
check('Ⓖ② and every switch is read through ONE helper with its default stated per name, so a '
      'default cannot be moved in one place and missed in another',
      len(_decl) == 1,
      'one `_recsw` helper for all nine')

print('\n  ' + '=' * 96)
print('  %d arm(s), %d failed' % (len(RAN), len(FAILS)))
if FAILS:
    print('  ⛔ ' + '; '.join(FAILS))
print('  ' + '=' * 96 + '\n')
sys.exit(1 if FAILS else 0)
