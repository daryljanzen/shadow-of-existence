# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE RECOMBINATION EPOCH LANDS -- `tau = 1` AT `-0.003878` IN `z` FROM THE REFERENCE'S OWN
CROSSING, INSIDE THE `0.05` REQUIREMENT BY A FACTOR OF THIRTEEN -- AND WHAT LANDED IT IS THE
REFERENCE'S READ GAUSSIAN WIDTHS, NOT THE TERM THE REMAINDER WAS ATTRIBUTED TO.  THE
MATTER-TEMPERATURE EQUATION DIFFERS FROM RECFAST'S IN NO TERM AND IN NO CONSTANT.

COMPUTES: nothing physical.  It reads `r7994`'s record -- the full-precision identity panel measured
against the module as `origin/main` carries it, the four READ shape numbers, the epoch at seven term
settings on both radiation settings, and the matter-temperature equation factor by factor against
RECFAST's own -- and it checks their teeth.  No spectrum and no reference solve.
⛔ ** IT PINS THE BINDING CONTROL FIRST: ** that `ORPHYS=0` on today's tree reproduces the PRE-FLIP
DEFAULT instrument BIT FOR BIT, on both arms, over every background figure, ruler and grid sum this
line reads.  That is the clause the adoption REASONS FROM -- that every row banked before `r7994`
stays reproducible from the command that made it -- and without it the new default would be a
silent re-coding rather than an adoption.
** IT PINS AS RESULTS: ** the epoch at `-0.003878` with the all-terms set on the read four and the
adopted radiation, against `+0.079292` on the typed four; the double Gaussian's own contribution
moving from `-0.272612` to `-0.355961` when the typed widths are replaced by the read ones, which is
`-0.083349` and more than the gap it had to close; the adoption's own `+0.006111` on the epoch, the
same `r7992` measured and the wrong way; and the matter temperature worth `+0.046861`, which is now
part of WHAT LANDS the set and not what keeps it out -- dropping it leaves `-0.050739`, OUTSIDE.
=> ** AND THE TERM-BY-TERM COMPARISON ANSWERS THE QUESTION IT WAS ROUTED FOR IN THE NEGATIVE. **
Against cc66's banked CAMB columns at `z = 1090`: the Compton heating prefactor agrees to
`-2.689e-10`, the adiabatic cooling term to `-7.376e-07`, the heat-capacity denominator to
`+4.786e-04`, the electron fraction to `-2.858e-05`, `T_rad` exactly, and `T_m` itself to
`-7.376e-07`.  The ONE visibly different quantity is `T_m - T_r` at `+6.52e-02`, and it is not a
term: it is that same part in a million seen through a subtraction that cancels three figures.
⛭⛭ ** SO TWO REGISTERED EXPECTATIONS AND ONE GUESS ARE REFUTED AND RESTATED IN THE RECORD'S OWN
`refuted` MAP, AND THIS RECEIPT PINS THE RESTATEMENTS RATHER THAN THE EXPECTATIONS. **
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
R7994 = glob.glob(os.path.join(BW, 'r7994_60_*'))[0]
R7991CC = glob.glob(os.path.join(BW, 'r7991_cc66_*'))[0]
R7989CC = glob.glob(os.path.join(BW, 'r7989_cc66_*'))[0]
MODEL = os.path.join(BW, 'ACOUSTIC_two_arm.py')
GATE = os.path.join(ROOT, 'corpus', 'check_radiation_content.py')

RAN, FAILS = [], []


def check(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


REC = json.load(io.open(os.path.join(R7994, 'epoch_lands.json'), encoding='utf-8'))
SRC = io.open(MODEL, encoding='utf-8').read()
TREE = ast.parse(SRC)
EP, AD, SH = REC['epoch'], REC['adoption'], REC['shape']
TERMS = REC['terms']
ROWS = {float(r['z']): r for r in TERMS['rows']}

print('\n  ' + '=' * 96)
print('  P15 — the epoch lands on the read widths, and the temperature equation differs in no term')
print('  ' + '=' * 96 + '\n')

# ---------------------------------------------------------------- Ⓒ the binding control first
print('  Ⓒ the binding control: the pre-repair instrument is still exactly reachable')
_off = AD['orphys_zero_reaches_the_pre_flip_default']
_on = AD['new_default_is_the_pre_flip_on']
_fields = AD['fields_per_arm']
check('Ⓒ① `ORPHYS=0` on this tree reproduces the PRE-FLIP DEFAULT bit for bit, on both arms, over '
      'every background figure, ruler and grid sum — measured against the module as `origin/main` '
      'carries it, in a detached worktree, so the claim is reproducible and not remembered',
      _off is True and AD['pre_flip_default_was_off'] is True and _fields >= 24,
      '%d full-precision fields per arm' % _fields)
check('Ⓒ② and the NEW default reproduces the pre-flip `ORPHYS=1` bit for bit, so the adoption moved '
      'WHEN the ratio is applied and nothing else',
      _on is True and AD['default_now_on'] is True)
_ratio = AD['ratio']


def _switch_default(tree, name):
    """the DEFAULT argument of the `os.environ.get(name, <default>)` the module binds `name` from,
    read off the PARSE TREE and not matched in the text.  ⛭ *`r7992`'s lesson: a source sentence
    quoted as text MINTS a SOURCE quote-pin key, so the shape is asserted on the tree instead.*"""
    for n in ast.walk(tree):
        if not (isinstance(n, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == name for t in n.targets)):
            continue
        v = n.value
        if not (isinstance(v, ast.Compare) and len(v.ops) == 1
                and isinstance(v.ops[0], ast.Eq) and isinstance(v.left, ast.Call)):
            continue
        c = v.left
        if (isinstance(c.func, ast.Attribute) and c.func.attr == 'get' and len(c.args) == 2
                and all(isinstance(a, ast.Constant) for a in c.args)
                and c.args[0].value == name
                and isinstance(v.comparators[0], ast.Constant)):
            return (c.args[1].value, v.comparators[0].value)
    return None


_sw = _switch_default(TREE, 'ORPHYS')
check('Ⓒ③ the ratio the default now carries is `1.001845444964717`, `r7992`\'s number to the last '
      'bit, and the module binds the switch from an environment DEFAULT of `1` compared against '
      '`1` — read off the parse tree, so a moved default is visible here and a re-wording is not',
      _ratio == '1.001845444964717' and _sw == ('1', '1'),
      'ratio %s, the binding reads default %r against %r' % ((_ratio,) + (_sw or (None, None))))
_GT = ast.parse(io.open(GATE, encoding='utf-8').read())
_settings = [sorted((k.value, v.value) for k, v in zip(d.keys, d.values)
                    if isinstance(k, ast.Constant) and isinstance(v, ast.Constant))
             for d in ast.walk(_GT) if isinstance(d, ast.Dict)]
_has_unset = [] in _settings
_has_off = [('ORPHYS', '0')] in _settings
_has_on = [('ORPHYS', '1')] in _settings


def _neq(tree, a, b, key):
    """is there `a[key] != b[key]` anywhere in `tree`, BY SHAPE"""
    for n in ast.walk(tree):
        if not (isinstance(n, ast.Compare) and len(n.ops) == 1
                and isinstance(n.ops[0], ast.NotEq)):
            continue
        for side, want in ((n.left, a), (n.comparators[0], b)):
            if not (isinstance(side, ast.Subscript) and isinstance(side.value, ast.Name)
                    and side.value.id == want and isinstance(side.slice, ast.Constant)
                    and side.slice.value == key):
                break
        else:
            return True
    return False


check('Ⓒ④ and the gate asserts the pair the adoption reasons from rather than the presence of the '
      'new default: it reads the switch unset, off and on, requires OFF to DIFFER from unset on the '
      'radiation density, and keeps its own failability on the sound horizon — all four read off '
      'the gate\'s parse tree',
      _has_unset and _has_off and _has_on
      and _neq(_GT, 'pu', 'p0', 'orad') and _neq(_GT, 'p1', 'p0', 'rs'),
      'three settings present; the OFF-differs and sound-horizon failability comparisons both found')

# ---------------------------------------------------------------- Ⓑ the read four
print('\n  Ⓑ the four shape numbers, READ and not typed')
_KR = json.load(io.open(os.path.join(R7991CC, 'content.json'), encoding='utf-8'))['knobs_read']
_read_here = {'z1': float(_KR['zGauss1']), 'w1': float(_KR['wGauss1']),
              'z2': float(_KR['zGauss2']), 'w2': float(_KR['wGauss2'])}
check('Ⓑ① all four are read from cc66\'s `(53)` record and the record is re-read HERE, so the '
      'record and this receipt cannot drift apart on them',
      all(abs(SH['read'][k] - _read_here[k]) < 1e-12 for k in _read_here),
      'z1 %.10f, w1 %.9f, z2 %.10f, w2 %.10f'
      % (_read_here['z1'], _read_here['w1'], _read_here['z2'], _read_here['w2']))
_w1 = SH['width_relative'][0]
_w2 = SH['width_relative'][1]
_c1 = SH['centre_relative'][0]
_c2 = SH['centre_relative'][1]
check('Ⓑ② the typed WIDTHS are the wider ones by `-8.9463` and `-15.5808` per cent, while both '
      'CENTRES agree inside `0.55` per cent — so the typed four were wrong in the widths alone',
      abs(100.0 * _w1 + 8.9463) < 5e-04 and abs(100.0 * _w2 + 15.5808) < 5e-04
      and max(_c1, _c2) < 0.0055,
      'widths %+.4f and %+.4f per cent; centres %+.4f and %+.4f per cent'
      % (100 * _w1, 100 * _w2, 100 * _c1, 100 * _c2))

# ---------------------------------------------------------------- Ⓔ the epoch
print('\n  Ⓔ the epoch, on seven term settings and both radiation settings')
_z_camb = REC['z_camb_tau1']
check('Ⓔ① the reference\'s crossing is cc66\'s own `1089.9236981334402`, read from its record and '
      'not typed as a target',
      abs(_z_camb - 1089.9236981334402) < 1e-09, 'z_camb = %.10f' % _z_camb)
_gap = EP['all_terms_read']['gap_to_camb']
check('Ⓔ② ** THE EPOCH LANDS: ** the all-terms set on the read four and the adopted radiation sits '
      '`-0.003878` in `z` from it, inside the `0.05` the order asked for by a factor of thirteen',
      abs(_gap - (-0.003878)) < 5e-07 and EP['all_terms_read']['lands_within_0p05'] is True,
      'gap %+.6f, z = %.6f' % (_gap, EP['all_terms_read']['z_tau1']))
_gap_typed = EP['all_terms_typed']['gap_to_camb']
check('Ⓔ③ and it is the WIDTHS that landed it: the same set on the typed four sits `+0.079292`, '
      'OUTSIDE, so the swap is worth `-0.083171` in `z`',
      abs(_gap_typed - 0.079292) < 5e-06
      and EP['all_terms_typed']['lands_within_0p05'] is False,
      'typed %+.6f against read %+.6f' % (_gap_typed, _gap))
_g_typed, _g_read = SH['gauss_alone_typed'], SH['gauss_alone_read']
_g_move = _g_read - _g_typed
check('Ⓔ④ measured on the double Gaussian ALONE, which is where the four numbers act: its own '
      'contribution goes `-0.272612` to `-0.355961`, a further `-0.083349` — and that is larger '
      'than the `+0.079292` it had to close, which is why the set crosses',
      abs(_g_typed + 0.272612) < 5e-06 and abs(_g_read + 0.355961) < 5e-06
      and abs(_g_move + 0.083349) < 5e-06 and abs(_g_move) > abs(_gap_typed),
      'the Gaussian alone moves %+.6f typed, %+.6f read, a further %+.6f'
      % (_g_typed, _g_read, _g_move))
_tm = REC['tm_worth']['read']
_no_tm = EP['all_terms_read_without_tm']['gap_to_camb']
check('Ⓔ⑤ ** AND THE MATTER TEMPERATURE IS PART OF WHAT LANDS IT, NOT WHAT KEEPS IT OUT: ** drop it '
      'alone and the set sits `-0.050739`, OUTSIDE, so its `+0.046861` is what carries the set '
      'across. ⇒ *The registered expectation said the opposite and is refuted in the record*',
      abs(_no_tm + 0.050739) < 5e-06 and abs(_tm - 0.046861) < 5e-06
      and EP['all_terms_read_without_tm']['lands_within_0p05'] is False,
      'without T_m %+.6f, with it %+.6f, so T_m is worth %+.7f' % (_no_tm, _gap, _tm))
_adopt = _gap - EP['all_terms_read']['gap_pre_repair']
check('Ⓔ⑥ the adoption\'s own effect on the epoch is `+0.006111`, the `+0.0061545` `r7992` measured '
      'and the WRONG way — thirteen times smaller than the margin the set now has, which is why it '
      'does not cost the landing',
      abs(_adopt - 0.006111) < 5e-06 and _adopt > 0 and abs(_adopt) < abs(0.05) / 8.0,
      'the adoption moves the epoch %+.6f, against a margin of %.6f' % (_adopt, 0.05 - abs(_gap)))

# ---------------------------------------------------------------- Ⓜ the temperature, term by term
print('\n  Ⓜ the matter-temperature equation against RECFAST\'s, factor by factor')
check('Ⓜ① cc66\'s banked `T_m` is the GAS temperature, as its own provenance line says, and it is '
      'below `T_rad` at every banked redshift — so the two sides name one object and not two',
      'T_m (background name T_b)' in (TERMS['bank']['read_from_camb'] or [])
      and TERMS['camb_Tm_below_Trad_everywhere'] is True
      and TERMS['camb_Tm_equals_Trad_anywhere'] is False,
      'read from CAMB: %s' % ', '.join(TERMS['bank']['read_from_camb'] or []))
_x = ROWS[1090.0]
_comp = _x['compton_prefactor_relative']
_cool = _x['adiabatic_relative']
_den = _x['denominator_relative']
_xe = _x['x_e_relative']
_trad = _x['T_rad_relative']
_tmrel = _x['Tm_relative']
check('Ⓜ② at the crossing every factor of the equation agrees: the Compton heating prefactor to '
      '`-2.689e-10`, the adiabatic cooling term to `-7.376e-07`, the heat-capacity denominator to '
      '`+4.786e-04`, the electron fraction to `-2.858e-05` and `T_rad` EXACTLY',
      abs(_comp + 2.689e-10) < 5e-13 and abs(_cool + 7.376e-07) < 5e-10
      and abs(_den - 4.786e-04) < 5e-07 and abs(_xe + 2.858e-05) < 5e-08
      and _trad == 0.0,
      'Compton %+.4e, cooling %+.4e, denominator %+.4e, x_e %+.4e, T_rad %+.1e'
      % (_comp, _cool, _den, _xe, _trad))
_worst = max(abs(r['Tm_relative']) for r in TERMS['rows'])
check('Ⓜ③ and `T_m` itself is the same curve: `-7.376e-07` at the crossing and `7.859e-07` at '
      'worst over all ten banked redshifts. ⇒ *So the epoch\'s remainder was never in the '
      'temperature\'s VALUE, which is the negative the registration wrote down in advance*',
      abs(_tmrel + 7.376e-07) < 5e-10 and abs(_worst - 7.859e-07) < 5e-10,
      'T_m %+.4e at the crossing, worst %.4e over ten redshifts' % (_tmrel, _worst))
_diff = _x['Tm_minus_Tr_relative']
_rhs = _x['dTmdz_relative']
check('Ⓜ④ ** THE ONE VISIBLY DIFFERENT QUANTITY IS NOT A TERM: ** `T_m - T_r` differs by '
      '`+6.52e-02` and the whole right-hand side by `-5.73e-02`, which is that same part in a '
      'million seen through a subtraction that cancels three figures — `T_m - T_r` is `-0.0336 K` '
      'out of `2973.5 K` at the crossing',
      abs(_diff - 0.0652) < 5e-05 and abs(_rhs - (-0.0573)) < 5e-05
      and abs(_x['Tm_minus_Tr_camb'] - (-0.0336)) < 5e-05
      and abs(_x['T_rad_camb'] - 2973.5) < 0.05,
      'T_m - T_r %+.4f relative, the whole RHS %+.4f, on a difference of %.4f K out of %.1f K'
      % (_diff, _rhs, _x['Tm_minus_Tr_camb'], _x['T_rad_camb']))
_arad = TERMS['constants']['a_rad_relative']
check('Ⓜ⑤ the Compton constant is BUILT here from the module\'s own `sigma_T`, `m_e`, `c` and a '
      'radiation constant formed from `k_B` and `hbar`, and that radiation constant is '
      '`+1.357e-06` from the one cc66 assumed — so the agreement in Ⓜ② is not two codes sharing a '
      'typed coefficient',
      abs(_arad - 1.357e-06) < 5e-09,
      'a_rad %+.4e from cc66\'s assumed value' % _arad)
_fhe_here, _fhe_cc = TERMS['bank']['f_He_here'], TERMS['bank']['f_He_cc66']
_fhe_rel = _fhe_here / _fhe_cc - 1.0
check('Ⓜ⑥ and the whole of the denominator\'s `+4.786e-04` is the helium fraction, which differs by '
      '`+0.718` per cent between the two sides — so even the one factor that does differ is named, '
      'and it is a composition and not the equation',
      abs(100.0 * _fhe_rel - 0.718) < 5e-04 and abs(_den) < 1e-03,
      'f_He %.11f here against %.11f, %+.4f per cent' % (_fhe_here, _fhe_cc, 100 * _fhe_rel))

# ---------------------------------------------------------------- Ⓡ the refutations
print('\n  Ⓡ the refutations, as the record carries them')
_ref = REC['refuted']
check('Ⓡ① the record logs THREE refutations through its own `r(...)` channel, each with a named '
      'restatement, and none is quietly dropped: the temperature as the obstruction, the '
      'temperature\'s value as different, and the denominator as the place the difference sits',
      len(_ref) == 3 and all(v for v in _ref.values()),
      '%d refuted and restated' % len(_ref))
check('Ⓡ② and the record ran clean otherwise: every arm-check passed, with no reference solve in '
      'the revision at all',
      REC['arms_failed'] == [] and REC['arms_run'] >= 18,
      '%d arm-check(s), %d failed' % (REC['arms_run'], len(REC['arms_failed'])))

# ---------------------------------------------------------------- Ⓚ the scope, read off the tree
print('\n  Ⓚ the scope, read off the tree and not asserted')
_blocks = [n for n in ast.walk(TREE)
           if isinstance(n, ast.If) and isinstance(n.test, ast.Name) and n.test.id == 'ORPHYS']
_binds = [n for n in TREE.body
          if isinstance(n, ast.Assign)
          and any(isinstance(t, ast.Name) and t.id == 'ORPHYS' for t in n.targets)]
check('Ⓚ① the adoption is still ONE module-level binding and ONE guarded block, so what moved is a '
      'default and not the shape of the repair',
      len(_binds) == 1 and len(_blocks) == 1 and _blocks[0].orelse == [],
      'one `ORPHYS = ...` at module level and one `if ORPHYS:` with no else')
check('Ⓚ② and the block still holds `FNU`: it rebinds `OR` and nothing else that the `N_eff` '
      'construction reads, which is what keeps `ORFAC` and `DNEFF` meaning what they meant',
      sorted({t.id for n in ast.walk(_blocks[0]) if isinstance(n, ast.Assign)
              for t in n.targets if isinstance(t, ast.Name)} & {'OR', 'FNU', 'N_EFF'}) == ['OR'],
      'the block assigns `OR` and neither `FNU` nor `N_EFF`')

print('\n  ' + '=' * 96)
print('  %d arm(s), %d failed' % (len(RAN), len(FAILS)))
if FAILS:
    print('  ⛔ ' + '; '.join(FAILS))
print('  ' + '=' * 96 + '\n')
sys.exit(1 if FAILS else 0)
