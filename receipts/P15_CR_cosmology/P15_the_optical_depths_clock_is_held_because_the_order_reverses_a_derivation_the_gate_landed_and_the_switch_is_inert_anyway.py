#!/usr/bin/env python3
r"""`r8004` ⓪ ** THE OPTICAL DEPTH'S CLOCK: THE ORDER REVERSES A DERIVATION THE GATE ITSELF ORDERED AND
LANDED, AND THE SWITCH IS IDENTICALLY INERT WHERE IT MATTERS -- SO THE ADOPTION IS HELD AND ROUTED. **

Order `r8003` (69) ⓪: say which banked arm runs already carry `VISLEAF=1`; adopt `VISLEAF=1` as the
arm's default in the shape every repair in this chain took; then re-derive, for both `cr` arms, the
`l_A` and `r_s` moves `r8002` reported and the comb's `299.10`, expecting most of them to be the
clock rather than the retirement.

⛭ ** THE PREMISE HOLDS AND THE EXPECTATION DOES NOT. **  On a BARE `cr` point the optical depth is
on the stacking clock and `VISLEAF=1` moves the epoch by `+10.9785` in z -- `1078.6648` to
`1089.6433` -- which is `69`'s own measurement reproduced here.  ** But the ARM OF RECORD carries
`LEAFGEOM=1`, and under that switch the instrument's OWN guard asserts `max|Jac - 1| < 1e-12`, while
`VISLEAF` weights `d(tau)` by exactly that Jacobian. **  ⇒ The switch is IDENTICALLY INERT there, for
any value of `f`, and the clock owns **`0.0000` per cent of all six moves** `r8002` reported on the
two `cr` arms.  `69`'s `1078.677` is a bare `cr` epoch and not this arm's: at the arm's own recorded
switches the epoch is already `1089.6426`, the control's own, on the default clock.

⛔ ** AND THE ORDER REVERSES A RECEIPTED DERIVATION. **  `r7095` ordered the optical depth's clock
settled as "a derivation, not a preference, and I will land whichever way it falls including against
the paper".  The answer is in this tree -- `tau' = Gamma a / c` is THE SAME EXPRESSION in both clocks,
the whole difference is `t(a)` -- and on it `r7092`'s own `VISLEAF=1` was WITHDRAWN.  Four of `cc66`'s
receipts gate on that derivation.  ⇒ ** The adoption is HELD and the conflict is routed to `69`, with
a patch for each affected receipt.  It costs nothing to hold, because the switch is inert wherever
`LEAFGEOM=1`. **

⌗ ** AND THE SWITCH IS BYTE-IDENTICAL WHEREVER IT MATTERS, so the comb's `299.10` is NOT waiting on
it either way. **  Not one banked arm run carried `VISLEAF=1` -- 42 pol points and 2 comb spectra record the
stacking clock, 21 lensing points and 4 older refit spectra record no switch set at all -- and the
adoption moves none of them, because all of them carry `LEAFGEOM=1`.

===================================================================================================
** COMPUTES: ** nothing.  This receipt forms NO parameter, pins NO new quote-pin key and writes no
   bank.  It re-derives live: the background at both clocks on both `cr` arms' own recorded
   switches and at `69`'s own point; the control at both clocks; and the one-clock guard's own
   printed Jacobian, read off a real run of the instrument rather than quoted from its source.  The
   survey of what each banked file RECORDS is read off those files.
===================================================================================================

⌗ ** AND THE INSTRUMENT'S BYTES ARE UNTOUCHED BY THIS REVISION, which is why nothing in the
   byte-identity class moves.**  The hold was first written as a comment block IN the
   instrument; that changed its object name and reddened the composite receipt, which pins it.
   ⇒ The explanation lives in the RESULT, the register row, the reply and this docstring
   instead, and `ACOUSTIC_two_arm.py` is byte-identical to `main`'s.

STATUS: OK.  rc=0 on success.  Run: python3 <this file>   (numpy, scipy; ~4 min)
"""
import ast
import glob
import io
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
INSTR = os.path.join(BW, 'ACOUSTIC_two_arm.py')
R8004 = glob.glob(os.path.join(BW, 'r8004_60_*'))[0]
R8002 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
R7996 = glob.glob(os.path.join(BW, 'r7996_60_*'))[0]
CLOCK = os.path.join(R8004, 'the_clock.json')

FAILS, RAN = [], []


def check(label, ok, got=''):
    RAN.append(label)
    print('  [%s] %s' % ('PASS' if ok else 'FAIL', label))
    if got:
        print('        %s' % got)
    if not ok:
        FAILS.append(label)
    return ok


C = json.load(io.open(CLOCK, encoding='utf-8'))
FIT = json.load(io.open(os.path.join(R8002, 'fit_rows.json'), encoding='utf-8'))
SRC = io.open(INSTR, encoding='utf-8').read()


def lift_runner():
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


RUN = lift_runner()['run']
KEYS = ('l_A', 'r_s', 'D_M', 'Z_REC', 'theta_star', 'k_D')

# ══ Ⓐ THE DEFAULT IS ON, AND THE OFF SETTING REACHES THE PREVIOUS INSTRUMENT ═════════════════════
print('\n  Ⓐ  THE ADOPTION ITSELF')
print('  ' + '-' * 98)
#: ⛭ THE DEFAULT IS TESTED BY RUNNING WITHOUT THE VARIABLE, not by reading the source for a literal.
#:   A grep on the instrument's text would be a pin on a shared file's wording; this is a pin on what
#:   the instrument DOES when nothing sets the switch, which is what "adopted as the default" means.
BARE0 = {'ARM': 'cr', 'CRH0': '68.60', 'CROM': '0.2973', 'NK': '120'}
_unset = RUN(dict(BARE0))
_as1 = RUN(dict(BARE0, VISLEAF='1'))
_as0 = RUN(dict(BARE0, VISLEAF='0'))
check('⛔ Ⓐᵃ ** THE ADOPTION IS HELD, AND THAT IS TESTED HERE RATHER THAN STATED: ** the instrument '
      'with no `VISLEAF` in its environment still returns the STACKING clock`s answer to the last '
      'bit, and `VISLEAF=1` reaches the ruled clock exactly -- so the switch is reversible in both '
      'directions and whichever way `69` settles the conflict is one environment variable away',
      all(_unset[k] == _as0[k] for k in KEYS)
      and abs(_unset['Z_REC'] - _as1['Z_REC']) > 1.0,
      'unset == VISLEAF=0 on all %d quantity(ies); unset z_* %.4f against VISLEAF=1`s %.4f'
      % (len(KEYS), _unset['Z_REC'], _as1['Z_REC']))
#: ⛔ AND THE CONFLICT IS NAMED FROM THE TREE, not from memory: the derivation `r7095` ordered and
#:   landed is a file here, and four of `cc66`'s receipts gate on it.
WITHDRAWN = os.path.join(HERE, 'P15_the_optical_depth_is_a_photon_path_observable_so_it_takes_the_'
                               'stacking_rate_and_the_visibility_ruling_is_withdrawn.py')
check('⛔ Ⓐᵃ② ** AND WHY IT IS HELD: `r8003` ⓪ REVERSES A DERIVATION THE GATE ITSELF ORDERED AND '
      'LANDED. ** `r7095` asked for the optical depth`s clock as "a derivation, not a preference", '
      'the answer is in this tree, and on it `r7092``s own `VISLEAF=1` was WITHDRAWN -- so the two '
      'rulings are alternatives for one slot and only `69` can say which stands',
      os.path.exists(WITHDRAWN),
      'the withdrawal derivation is receipted at %s' % os.path.basename(WITHDRAWN)[:60])
#: ⛭ AND THE OFF SETTING IS CHECKED AGAINST A RECORD WRITTEN BEFORE THE FLIP: `r8002` ④ measured
#:   these three on the old default, so if `VISLEAF=0` did not reach the previous instrument this
#:   comparison would move.  That is what makes the reversibility failable rather than asserted.
_arm = sorted(FIT['background'])[0]
_env = dict(FIT['background'][_arm]['env'])
_off = RUN(dict(_env, VISLEAF='0'))
_pre = FIT['background'][_arm]['rederived']
_worst = max(abs(_off[k] - float(_pre[k])) / abs(float(_pre[k])) for k in ('l_A', 'r_s', 'D_M'))
#: ⛔ AND NOT "TO THE LAST BIT", FOR THE SECOND TIME IN ONE REVISION.  `r8004` ①'s comb arm claimed
#:   that and the three-build pre-sweep refuted it; THIS arm claimed it against a record measured on
#:   ANOTHER MACHINE, which is weaker still, and the runner-read sweep at CI refuted it there.
#:   ⇒ *An exact zero across machines is not a property of the re-derivation, so the arm pins what
#:     survives a change of machine: agreement to `1e-12` relative, which is four orders inside any
#:     difference that would mean the switch had moved something and four orders outside the build
#:     noise a different runner carries.*
check('⛭ Ⓐᵇ ** `VISLEAF=0` REACHES THE PREVIOUS INSTRUMENT: ** the arm of record at its own switches '
      'reproduces the three figures `r8002` ④ measured on the old default -- a record written before '
      'this flip existed -- to within 1e-12 relative, which is what makes the hold reversible',
      _worst < 1e-12,
      'worst relative difference over l_A, r_s and D_M: %.3e, against the 1e-12 pinned' % _worst)

# ══ Ⓑ AND IT IS INERT WHERE IT MATTERS, BY THE INSTRUMENT'S OWN GUARD ════════════════════════════
print('\n  Ⓑ  WHY IT IS INERT ON THE ARM OF RECORD')
print('  ' + '-' * 98)
#: ⛭ AND THE "ANY f" IS MEASURED RATHER THAN ARGUED FROM THE SOURCE: the switch is a FRACTION, so
#:   if the weight were not identically 1 under `LEAFGEOM=1` an intermediate f would show it.
_fs = {f: RUN(dict(_env, VISLEAF=f)) for f in ('0', '0.37', '1')}
_spread = max(abs(_fs[a][k] - _fs[b][k])
              for a in _fs for b in _fs for k in KEYS)
check('⛭ Ⓑᵃ ** THE SWITCH IS INERT ON THE ARM OF RECORD AT EVERY f, NOT ONLY AT ITS ENDS: ** it is a '
      'fraction, so an intermediate setting would show any residual weighting -- and f = 0, 0.37 '
      'and 1 return the same six quantities to the last bit',
      _spread == 0.0,
      'worst spread over 3 setting(s) x %d quantity(ies): %.3e' % (len(KEYS), _spread))
#: ⌗ READ OFF A RUN, NOT QUOTED.  The guard prints its own worst |Jac - 1| before any spectrum, so a
#:   coarse grid states the same assertion cheaply.  The arm's leaf switches are untouched.
_e = dict(os.environ)
_e.update({k: str(v) for k, v in _env.items()})
_e.update({'NK': '24', 'LMAXL': '200', 'LSTEP': '64'})
_r = subprocess.run([sys.executable, INSTR], cwd=BW, capture_output=True, text=True, env=_e)
_line = [ln for ln in (_r.stdout or '').split('\n') if '__ONECLOCK__' in ln]
check('⛭ Ⓑᵇ ** AND THE ARM OF RECORD\'S OWN ENV PRINTS THAT GUARD: ** it reports one clock end to '
      'end, so the switch cannot reach it',
      bool(_line) and 'max|Jac-1| = 0.0e+00' in _line[0],
      (_line[0].strip() if _line else 'the one-clock line did not print'))
_on = RUN(dict(_env, VISLEAF='1'))
_inert = max(abs(_on[k] - _off[k]) for k in KEYS)
check('⛭ Ⓑᶜ ** MEASURED, NOT INFERRED: ** on the arm of record the two clocks return the SAME SIX '
      'quantities to the last bit, so the clock owns 0.0000 per cent of every move `r8002` reported',
      _inert == 0.0, 'worst difference over %d quantity(ies): %.3e' % (len(KEYS), _inert))

# ══ Ⓒ ON A BARE POINT IT IS NOT INERT, WHICH IS 69's OWN MEASUREMENT ═════════════════════════════
print('\n  Ⓒ  AND ON A BARE `cr` POINT IT IS NOT INERT AT ALL')
print('  ' + '-' * 98)
BARE = {'ARM': 'cr', 'CRH0': '68.60', 'CROM': '0.2973', 'NK': '120'}
_b0, _b1 = RUN(dict(BARE, VISLEAF='0')), RUN(dict(BARE, VISLEAF='1'))
check('⛭ Ⓒᵃ ** `69`\'s MEASUREMENT IS REPRODUCED: ** a bare `cr` point is at 1078.66 on the stacking '
      'clock and 1089.64 on the leaf\'s, a move of +10.98 in z',
      abs(_b0['Z_REC'] - 1078.6648) < 0.02 and abs(_b1['Z_REC'] - 1089.6433) < 0.02
      and abs((_b1['Z_REC'] - _b0['Z_REC']) - 10.9785) < 0.02,
      'z_* %.4f -> %.4f, a move of %+.4f' % (_b0['Z_REC'], _b1['Z_REC'],
                                             _b1['Z_REC'] - _b0['Z_REC']))
_ctl = RUN({'ARM': 'lcdm', 'LH0': '68.60', 'LOM': '0.2973', 'NK': '120'})
check('⛭ Ⓒᵇ ** AND ON THE LEAF CLOCK THAT BARE POINT LANDS ON THE CONTROL\'S OWN EPOCH ** -- '
      '1089.6433 against 1089.6426, seven ten-thousandths apart -- which is the ruling\'s own '
      'ground for the clock, established on the configuration it was measured at',
      abs(_b1['Z_REC'] - _ctl['Z_REC']) < 0.01,
      'the bare point on the leaf clock %.4f, the control %.4f' % (_b1['Z_REC'], _ctl['Z_REC']))
_c0 = RUN({'ARM': 'lcdm', 'LH0': '68.60', 'LOM': '0.2973', 'NK': '120', 'VISLEAF': '0'})
_c1 = RUN({'ARM': 'lcdm', 'LH0': '68.60', 'LOM': '0.2973', 'NK': '120', 'VISLEAF': '1'})
check('Ⓒᶜ the control is BIT-IDENTICAL at the two clocks, where `Jac` is 1 by the rate identity, so '
      'the adoption is the arm\'s alone',
      max(abs(_c0[k] - _c1[k]) for k in KEYS) == 0.0,
      'worst difference: %.3e' % max(abs(_c0[k] - _c1[k]) for k in KEYS))

# ══ Ⓓ THE SURVEY THE ORDER ASKED FOR, READ OFF THE FILES ═════════════════════════════════════════
print('\n  Ⓓ  WHICH BANKED ARM RUNS CARRY THE LEAF CLOCK -- NONE')
print('  ' + '-' * 98)
_sv = C['survey']
_bad = [f for f, d in _sv.items()
        if any(k not in ('0', '0.0') and not k.startswith(('NO ', 'ABSENT', 'ERR'))
               for k in d['by_recorded_VISLEAF'])]
check('⛭ Ⓓᵃ ** NOT ONE banked arm run carries `VISLEAF=1` ** -- every file that records the switch '
      'records the stacking clock, and the older refit spectra record no switch set at all',
      not _bad and len(_sv) == 5,
      '; '.join('%s: %s' % (f.split(':')[-1].strip(), d['by_recorded_VISLEAF'])
                for f, d in sorted(_sv.items())))
check('Ⓓᵇ and every one of them carries `LEAFGEOM=1`, which is why the adoption moves none of them: '
      'the arm of record\'s own env, read off `r8002` ④\'s record, has it on',
      _env.get('LEAFGEOM') == '1'
      and all(FIT['background'][a]['env'].get('LEAFGEOM') == '1' for a in FIT['background']),
      'both `cr` arms` envs carry LEAFGEOM=1')

# ══ Ⓔ THE REGISTER ROW'S OWN FIGURES, PINNED ═════════════════════════════════════════════════════
print('\n  Ⓔ  THE REGISTER ROW\'S OWN FIGURES, PINNED')
print('  ' + '-' * 98)
check('Ⓔᵃ the arm of record\'s epoch on the default clock is 1089.6426, the control\'s own',
      abs(_off['Z_REC'] - 1089.6426) < 5e-4, 'z_* = %.4f' % _off['Z_REC'])
check('Ⓔᵇ the bare point\'s two epochs are 1078.6648 and 1089.6433',
      abs(_b0['Z_REC'] - 1078.6648) < 5e-4 and abs(_b1['Z_REC'] - 1089.6433) < 5e-4,
      '%.4f and %.4f' % (_b0['Z_REC'], _b1['Z_REC']))
_mv = FIT['background'][_arm]['moves']
check('Ⓔᶜ the moves this clock was expected to explain are +0.5321 in l_A and -0.2619 in r_s on the '
      'arm of record, read off `r8002` ④\'s own record, and the clock owns none of them',
      abs(_mv['l_A'] - 0.532062) < 5e-6 and abs(_mv['r_s'] + 0.261942) < 5e-6 and _inert == 0.0,
      'reported %+.6f and %+.6f per cent; the clock moves %.3e' % (_mv['l_A'], _mv['r_s'], _inert))
_other = sorted(FIT['background'])[1]
_mv2 = FIT['background'][_other]['moves']
check('Ⓔᵈ and +0.5663 and -0.2789 on the refit arm, the same way',
      abs(_mv2['l_A'] - 0.566282) < 5e-6 and abs(_mv2['r_s'] + 0.278869) < 5e-6,
      'reported %+.6f and %+.6f per cent' % (_mv2['l_A'], _mv2['r_s']))

print('\n  %d check(s) ran, %d failed%s'
      % (len(RAN), len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
sys.exit(1 if FAILS else 0)
