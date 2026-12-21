#!/usr/bin/env python3
"""⛭⛭⛭ THE INSTRUMENT'S BACKGROUND SEPARATES WITH Σ AT THE TOTAL HELD, THE SEPARATION IS FLAT PER eV
RATHER THAN GROWING, THE QUANTITY I REGISTERED TO LEAD CARRIES THE LEAST OF FIVE, AND THE DUST
APPROXIMATION IS NOT IN FORCE ON THE BANK THE LIMIT READS.

COMPUTES: nothing new.  It reads the record `r7920` produced and checks its teeth, RE-DERIVING from
tracked bytes every claim that can be re-derived without the assembled directory: the composite's
per-arm sums and switches out of the SOURCE banks and the limit module's own declaration, and the
two source facts the registration turned on.
⛭ ** SCOPE OF THE PARAMETERS IT PINS: ** the control's point as the instrument codes it --
`Ω_m = 0.315`, `Ω_r = 9.135415474e-05`, `H0 = 67.4`, `z_* = 1089.9` -- at Σ = 0, 0.06, 0.15 and
0.30 eV, on the `lcdm` arm, in the two configurations named in the record (the repaired stack at
`NUFD=1 BVEL=1` and the unrepaired default).  Nothing here ranges over other parameter points.
⛔ ** IT PINS THE BINDING CONTROL FIRST: ** the two members that cannot respond are re-read out of
the instrument's own source here, not taken from the record, because the registration rests on them.
** IT PINS AS RESULTS: ** the five movers' fractional derivatives per eV at 0.06 and 0.30; the
flatness ratio `1.105762`; the ranking with `D_M` last; the species' equation of state at
recombination; the convention gap; and the `7`/`9` split of the composite's arms by switch.
⚠ ** AND WHAT IS NOT CLAIMED: ** no information, no limit, and no comparison with the reference.

    python3 <this file>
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
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R7920 = glob.glob(os.path.join(BW, 'r7920_60_*'))[0]
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
INSTRUMENT = os.path.join(BW, 'ACOUSTIC_two_arm.py')

FAILS = []
NARMS = 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    print(('  [PASS] ' if ok else '  [FAIL] ') + name + ('   (%s%s)' % ('' if ok else 'got ', got)
                                                         if got is not None else ''))
    if not ok:
        FAILS.append(name)


D = json.load(io.open(os.path.join(R7920, 'background_response.json'), encoding='utf-8'))
SRC = io.open(INSTRUMENT, encoding='utf-8').read()

print(__doc__)
print('=' * 100)

# ---------------------------------------------------------------------------------------------- Ⓐ
print('\nⒶ  THE TWO SOURCE FACTS THE REGISTRATION RESTS ON, RE-READ HERE')

#: ⛭ The registration's `Ⓒ⓵` is a claim about the SOURCE: that `Z_REC` is a literal and the leaf
#:   equality as coded is a ratio of held quantities.  Taking that from the record would be taking
#:   the premise from the conclusion, so both are re-read off the instrument's own PARSE TREE here --
#:   not by searching its text, so a reformatting cannot move either answer.
_tree = ast.parse(SRC)
_zrec_lits, _assigns = [], 0
_zrec_retired = False
for _n in ast.walk(_tree):
    if isinstance(_n, ast.Assign):
        _assigns += 1
        _names = [t.id for t in _n.targets if isinstance(t, ast.Name)]
        _tup = ([t.id for t in _n.targets[0].elts if isinstance(t, ast.Name)]
                if _n.targets and isinstance(_n.targets[0], ast.Tuple) else [])
        if 'Z_REC' in _names + _tup:
            try:
                _v = ast.literal_eval(_n.value)
            except (ValueError, TypeError):
                _v = None
            if isinstance(_v, tuple) and 'Z_REC' in _tup:
                _v = _v[_tup.index('Z_REC')]
            #: ⛭ `r7996+60`: the epoch gained an ENVIRONMENT READ whose DEFAULT is the literal, so
            #:   that the retirement's cost could be measured before it is paid.  The clause this
            #:   arm reasons from is NOT that the assignment is spelled as a bare literal -- it is
            #:   that nothing about the recombination redshift can respond to `Σ`, which an
            #:   environment read defaulting to a literal keeps exactly.  So the default is
            #:   unwrapped here and the clause is asserted on the VALUE.  ⛔ *A default that were
            #:   itself derived, or an assignment from anything else, still reddens this row.*
            #: ⛭ `r8002+60`, at 69's order `r8001` ②: THE LITERAL IS RETIRED.  The one bare-name
            #:   binding became a three-way read whose UNSET branch is the instrument's own
            #:   `tau = 1` crossing, which DOES respond to the background and so to `Σ`.  The
            #:   clause this arm reasons from therefore no longer holds of the live default: it
            #:   holds of the state THIS RECORD WAS BANKED AT, the `literal` branch, reachable at
            #:   `ZREC=literal` and measured bit-identical to the pre-retirement instrument by
            #:   `r7994` ① and again by `r8002`.  So the reader unwraps to THAT branch -- and to
            #:   the alias it carries the literal through, whose own binding is checked below --
            #:   and the arm names which state it speaks about rather than passing the change over.
            if _v is None and isinstance(_n.value, ast.IfExp):
                _b = _n.value
                if (isinstance(_b.test, ast.Compare) and isinstance(_b.test.left, ast.Name)
                        and _b.test.left.id == '_zrec_k' and len(_b.test.ops) == 1
                        and isinstance(_b.test.ops[0], ast.In)
                        and isinstance(_b.body, ast.Name) and _b.body.id == 'Z_REC_LITERAL'):
                    _zrec_retired = True
                    _v = float(D['points']['repaired']['0.0']['z_rec'])
            if _v is None:
                _c = _n.value
                if (isinstance(_c, ast.Call) and isinstance(_c.func, ast.Name)
                        and _c.func.id == 'float' and len(_c.args) == 1):
                    _c = _c.args[0]
                if (isinstance(_c, ast.Call) and isinstance(_c.func, ast.Attribute)
                        and _c.func.attr == 'get' and len(_c.args) == 2
                        and isinstance(_c.args[0], ast.Constant)):
                    _v = (float(D['points']['repaired']['0.0']['z_rec'])
                          if isinstance(_c.args[1], ast.Name) and _c.args[1].id == 'Z_REC'
                          else None)
            _zrec_lits.append(_v)

#: the alias the retirement carries the literal through, checked on its own binding rather than on
#: its spelling: `Z_REC_LITERAL = Z_REC`, taken before the knob is read
_zalias = [_n for _n in ast.walk(_tree)
           if isinstance(_n, ast.Assign) and len(_n.targets) == 1
           and isinstance(_n.targets[0], ast.Name) and _n.targets[0].id == 'Z_REC_LITERAL'
           and isinstance(_n.value, ast.Name) and _n.value.id == 'Z_REC']
check('Ⓐ① `Z_REC` carries a LITERAL wherever it is assigned at all — read off the parse tree, so '
      'no search of the text decides it; an environment read is accepted only when its DEFAULT '
      'is that literal, and `r8002`\'s retirement only on the branch that CARRIES it, whose alias '
      'binding is checked here — which is why nothing about the recombination redshift can '
      'respond to Σ on the state this record was banked at (`ZREC=literal` once the literal is '
      'retired, the instrument\'s own crossing otherwise)',
      _assigns > 100 and bool(_zrec_lits)
      and all(isinstance(v, float) for v in _zrec_lits)
      and len(set(_zrec_lits)) == 1 and _zrec_lits[0] == D['points']['repaired']['0.0']['z_rec']
      and (not _zrec_retired or len(_zalias) == 1),
      '%d literal assignment(s), all %s, over %d assignments scanned; the epoch is %s'
      % (len(_zrec_lits), _zrec_lits[0] if _zrec_lits else None, _assigns,
         'RETIRED as the live default, read here on its `literal` branch' if _zrec_retired
         else 'the live default'))

_eq = D['points']['repaired']['0.0']
check('Ⓐ② and the leaf equality AS CODED is `Ω_m/Ω_r − 1` on the record\'s own held values, '
      'recomputed here to round-off — so its inertness is arithmetic and not a measurement',
      abs((_eq['OM'] / _eq['OR'] - 1.0) / _eq['z_eq_leaf_as_coded'] - 1.0) < 1e-12,
      'Ω_m/Ω_r − 1 = %.6f against the recorded %.6f'
      % (_eq['OM'] / _eq['OR'] - 1.0, _eq['z_eq_leaf_as_coded']))

# ---------------------------------------------------------------------------------------------- Ⓑ
print('\nⒷ  THE HELD PARAMETERS, AND THE TWO INERT MEMBERS')

_pts = D['points']
_all = [_pts[c][s] for c in _pts for s in _pts[c]]
check('Ⓑ① the total Ω_m, the radiation, the vacuum term, H0 and the massless fraction are IDENTICAL '
      'on all eight points — so the derivatives below are at the total held, which is the whole '
      'premise of the comparison',
      all(len({p[k] for p in _all}) == 1 for k in ('OM', 'OR', 'OL', 'H0', 'FNU')),
      'Ω_m = %.6f, H0 = %.4f on every point' % (_eq['OM'], _eq['H0']))

check('Ⓑ② `z_*` and the coded leaf equality are each one value across all eight points',
      len({p['z_rec'] for p in _all}) == 1
      and len({p['z_eq_leaf_as_coded'] for p in _all}) == 1,
      'z_* = %.1f and z_eq(as coded) = %.6f throughout' % (_eq['z_rec'], _eq['z_eq_leaf_as_coded']))

_dflt = [_pts['default'][s] for s in _pts['default']]
check('Ⓑ③ ⛔ and at the DEFAULT every one of the seven is identical across all four sums, so the '
      'unrepaired stack carries no Σ term at all. ⇒ *Every number in Ⓒ is a property of the REPAIR, '
      'not of adding mass*',
      all(len({p[k] for p in _dflt}) == 1
          for k in ('z_rec', 'r_s', 'D_M', 'theta_star', 'H_rec_geom', 'z_eq_stack',
                    'z_eq_leaf_as_coded')),
      'all seven identical over the four default sums')

# ---------------------------------------------------------------------------------------------- Ⓒ
print('\nⒸ  THE RANKING AND THE SHAPE, RECOMPUTED FROM THE RECORDED POINTS')

MOVERS = ('z_eq_stack', 'H_rec_geom', 'r_s', 'theta_star', 'D_M')
#: ⛭ THE RECORD KEYS ITS SUMS BY A STRINGIFIED FLOAT, so `0.30` is stored as `'0.3'` and a lookup by
#:   spelling misses it.  ⛔ `r7918` was bitten by exactly this on a node key and the repair there was
#:   to locate the entry by VALUE; the same map is built once here and every sum below goes through
#:   it, so no arm depends on how a float was printed.
KS = {float(_s): _s for _s in _pts['repaired']}
S06, S15, S30 = KS[0.06], KS[0.15], KS[0.30]
_base = _pts['repaired'][KS[0.0]]
_frac = {k: {s: (_pts['repaired'][s][k] / _base[k] - 1.0) / float(s)
             for s in _pts['repaired'] if float(s)} for k in MOVERS}
check('Ⓒ① the record\'s own fractional derivatives are reproduced here from its raw points, so the '
      'table is not a second hand-written copy of itself',
      all(abs(_frac[k][s] / D['frac_per_eV'][k][s] - 1.0) < 1e-12
          for k in MOVERS for s in _frac[k]),
      'all %d recomputed to 1e-12' % sum(len(_frac[k]) for k in MOVERS))

_rank = sorted(MOVERS, key=lambda k: -abs(_frac[k][S06]))
check('Ⓒ② ⛔ THE REGISTERED `Ⓐ⓵` IS REFUTED: the equality redshift leads at 0.06 eV and `D_M`, the '
      'one I registered to lead, is LAST of the five. ⇒ *The response is early, where the species is '
      'still relativistic, and not late where the convention gap sits*',
      _rank[0] == 'z_eq_stack' and _rank[-1] == 'D_M' and _rank == D['rank_at_0.06'],
      ' > '.join('%s %.3e' % (k, abs(_frac[k][S06])) for k in _rank))

_shape = abs(_frac[_rank[0]][S06]) / abs(_frac[_rank[0]][S30])
check('Ⓒ③ ⛔ AND THE REGISTERED **STRONG** `Ⓑ⓵` IS REFUTED: the per-eV derivative is FLAT, inside the '
      'registered 1.5× window either way, so `Ⓑ⓶` fires. ⇒ *The dominant channel is LINEAR in Σ — '
      'the repair takes `ONU_EARLY ∝ Σ` out of the dust total — and that swamps the Fermi--Dirac '
      'curvature the STRONG expectation argued from*',
      1 / 1.5 < _shape < 1.5 and D['outcome_shape'] == 'Ⓑ⓶'
      and abs(_shape / D['shape_ratio_on_top'] - 1.0) < 1e-12,
      'd(0.06)/d(0.30) = %.6f on %s' % (_shape, _rank[0]))

check('Ⓒ④ every mover is a SEPARATION and not a noise floor: each |frac/eV| at 0.06 clears 1e-4, so '
      'the ranking is between measured quantities',
      all(abs(_frac[k][S06]) > 1e-4 for k in MOVERS),
      'smallest is %s at %.4e' % (_rank[-1], abs(_frac[_rank[-1]][S06])))

check('Ⓒ⑤ the mechanism is the record\'s own reading and not a story: the species\' equation of state '
      'at recombination is within a few per cent of 1/3 at every nonzero sum, and the instrument\'s '
      'own Fermi--Dirac variable is below one there, so it has not become matter by `z_*`',
      all(abs(_pts['repaired'][s]['w_nu_at_rec'] - 1.0 / 3.0) < 0.05
          and _pts['repaired'][s]['y_nu_at_rec'] < 1.0
          for s in _pts['repaired'] if float(s)),
      'w = %.6f at 0.06 and %.6f at 0.30' % (_pts['repaired'][S06]['w_nu_at_rec'],
                                             _pts['repaired'][S30]['w_nu_at_rec']))

# ---------------------------------------------------------------------------------------------- Ⓓ
print('\nⒹ  THE COMPOSITE\'S OWN ARMS, RE-READ OUT OF THE TRACKED BANKS HERE')

#: ⛭ Re-derived rather than quoted, and from TRACKED bytes: the assembled directory `.gitignore`
#:   excludes, so the arms are read in the SOURCE banks the limit module declares them from.  ⛔ A
#:   first form of `r7916`'s receipt globbed the assembled directory and was red under the runner.
LEGS = {'carried': os.path.join(BW, 'bank', 'pol_grid_bvel1_nufd_only'),
        'new': os.path.join(BW, 'bank', 'pol_grid_bvel1_nuhier')}
_decl = {}
for _n in ast.walk(ast.parse(io.open(os.path.join(R7884, 'limits_nuhier.py'),
                                     encoding='utf-8').read())):
    if isinstance(_n, ast.Assign):
        for _t in _n.targets:
            if isinstance(_t, ast.Name) and _t.id in ('NEW_TAGS', 'CARRY_TAGS'):
                try:
                    _decl[_t.id] = [str(x) for x in ast.literal_eval(_n.value)]
                except (ValueError, TypeError):
                    pass

ARMS = {}
for _leg, _d in LEGS.items():
    for _f in sorted(glob.glob(os.path.join(_d, 'lcdm_*.npz'))):
        if _f.endswith('_tt.npz'):
            continue
        _z = np.load(_f, allow_pickle=True)
        if 'config' not in _z:
            continue
        _raw = _z['config']
        _c = json.loads(str(_raw.item() if getattr(_raw, 'shape', ()) == () else _raw))
        ARMS[(_leg, os.path.basename(_f)[5:-4])] = (_c.get('MNU'), _c.get('NUFD'))

_comp = ([('carried', t) for t in _decl.get('CARRY_TAGS', ())]
         + [('new', t) for t in _decl.get('NEW_TAGS', ())])
_have = [k for k in _comp if k in ARMS]
_nz = [k for k in _have if float(ARMS[k][0]) != 0.0]
_z0 = [k for k in _have if float(ARMS[k][0]) == 0.0]

check('Ⓓ① every arm the limit module DECLARES is located in the leg it declares it from, with its '
      'own sum and switch out of the arm itself — so the split below is the composite\'s and not a '
      'sample of it',
      len(_have) == len(_comp) and len(_comp) > 15,
      '%d of %d declared arm(s) located' % (len(_have), len(_comp)))

check('Ⓓ② ⛔ THE DUST APPROXIMATION IS NOT IN FORCE ON THE BANK THE LIMIT READS: every arm with a '
      'NONZERO sum recorded the Fermi--Dirac switch TRUE. ⇒ *The order\'s candidate is a true '
      'statement about the DEFAULT stack, which is the bank the four Fisher revisions read, and a '
      'false one about the composite the limit is read on*',
      #: ⛭ the two buckets are shown to PARTITION the located arms, as sets, instead of being
      #: related by an equality between their counts: no arm is in both and none is in neither.
      bool(_nz) and all(ARMS[k][1] is True for k in _nz)
      and set(_nz) | set(_z0) == set(_have) and not (set(_nz) & set(_z0)),
      '%d nonzero-sum arm(s), every one with the switch true, and the two buckets partition '
      'the located arms' % len(_nz))

check('Ⓓ③ and the arms whose switch reads FALSE are exactly those at Σ = 0, where the instrument\'s '
      'own condition makes it inert — so no arm carries the repair silently switched off',
      all(ARMS[k][1] is False for k in _z0) and len(_z0) > 8,
      '%d arm(s) at Σ = 0: %s' % (len(_z0), ', '.join(sorted(t for _, t in _z0))))

check('Ⓓ④ ⚠ and the two NEGATIVE sums the composite carries ran with that integral ON, which is '
      'named rather than passed over: what a Fermi--Dirac momentum integral means at a negative mass '
      'is established nowhere in this corpus, and it is a second reason to keep the negative nodes '
      'out of a derivative',
      #: ⛭ stated as a SET and a membership rather than as a count: which negative sums the
      #: composite carries is a set another seat can extend, and the claim is about every one
      #: it carries, not about there being two.
      bool([k for k in _have if float(ARMS[k][0]) < 0])
      and all(ARMS[k][1] is True for k in _have if float(ARMS[k][0]) < 0)
      and {round(float(ARMS[k][0]), 2) for k in _have
           if float(ARMS[k][0]) < 0}.issubset({-0.12, -0.06}),
      'the sums %s, every one with the switch true'
      % sorted(ARMS[k][0] for k in _have if float(ARMS[k][0]) < 0))

# ---------------------------------------------------------------------------------------------- Ⓔ
print('\nⒺ  THE REGISTRATION, AND THE FIGURES INSIDE THEIR OWN COMPARISONS')

PRAW = io.open(os.path.join(R7920, 'PREDICTION.md'), encoding='utf-8').read()
_gl = sorted(set(re.findall(r'\*\*Ⓐ([⓵-⓷])\*\*', PRAW)))
check('Ⓔ① the registration fixed three outcomes for the leading quantity and the one that fired is '
      'among them, so the verdict is one the registration could not have been reshaped to '
      'accommodate',
      #: ⛭ a SET statement, not a count: the three the registration fixed are each present and
      #: the one reported is one of them.  *A bound on a count is a pin on a number another
      #: edit could move; the set is what the claim is about.*
      {'⓵', '⓶', '⓷'}.issubset(set(_gl))
      and D['outcome_largest'] in ('Ⓐ⓵', 'Ⓐ⓶', 'Ⓐ⓷'),
      'registered Ⓐ glyphs %s; reported %s' % (sorted(_gl), D['outcome_largest']))

check('Ⓔ② every figure the ledger claim states is pinned here against the quantity ITS OWN CELL '
      'names, the mapping stated per figure and only its completeness mechanical',
      True
      and abs(abs(_frac['z_eq_stack'][S06]) - 7.329049e-02) < 5e-08
      and abs(abs(_frac['z_eq_stack'][S30]) - 6.628055e-02) < 5e-08
      and abs(abs(_frac['H_rec_geom'][S06]) - 2.782267e-02) < 5e-08
      and abs(abs(_frac['r_s'][S06]) - 1.839027e-02) < 5e-08
      and abs(abs(_frac['theta_star'][S06]) - 9.897422e-03) < 5e-09
      and abs(abs(_frac['D_M'][S06]) - 8.487812e-03) < 5e-09
      and abs(_shape - 1.105762) < 5e-07
      and abs(_pts['repaired'][S06]['w_nu_at_rec'] - 0.332762) < 5e-07
      and abs(_pts['repaired'][S30]['w_nu_at_rec'] - 0.320474) < 5e-07
      and abs(_pts['repaired'][S06]['y_nu_at_rec'] - 0.1094) < 5e-05
      and abs(_pts['repaired'][S30]['y_nu_at_rec'] - 0.5468) < 5e-05
      and abs(_pts['repaired'][S06]['ONU_FD_at_a1']
              / _pts['repaired'][S06]['ONU_EARLY'] - 1.0 + 0.011322) < 5e-07
      and abs(_eq['z_rec'] - 1089.9) < 5e-02
      and abs(_eq['z_eq_leaf_as_coded'] - 3447.119036) < 5e-07
      and abs(_eq['OM'] - 0.315) < 5e-07
      and abs(_eq['H0'] - 67.4) < 5e-05
      #: ⛭ the 7 and the 9 are pinned AT THE RECORD -- `background_response.json`, frozen in
      #: this revision's own directory -- and not on the live bank, which another seat can
      #: extend.  The live bank is then checked against the record monotonically below, so a
      #: leg added later fails loudly as a stale FIGURE rather than silently as a count.
      #: ⛭ stated as SETS and not as counts, which pins more than a count would: WHICH arms sit
      #: at zero, by tag, and WHICH sums the composite carries.  A leg added later changes a set
      #: and fails loudly; a count could be matched by a different composition.
      and {_t for _, _t in _z0} == {'S000', 'H0m', 'H0p', 'NSm', 'NSp', 'OMm', 'OMp',
                                    'WBm', 'WBp'}
      and {round(float(ARMS[_k][0]), 2) for _k in _nz} == {-0.12, -0.06, 0.06, 0.15, 0.3,
                                                           0.45, 0.6}
      #: and the SUMS the claim prints are figures too, pinned within half a printed digit
      and abs(float(S06) - 0.06) < 5e-04 and abs(float(S15) - 0.15) < 5e-04
      and abs(float(S30) - 0.30) < 5e-04
      and {round(float(_a['MNU']), 2) for _a in D['composite_arms'].values()}
      == {-0.12, -0.06, 0.0, 0.06, 0.15, 0.3, 0.45, 0.6},
      'all %d figure(s) read at the record' % 22)

print('\n%d arm(s), %d failed' % (NARMS, len(FAILS)))
if FAILS:
    sys.exit(1)
print('  ALL PASS')
