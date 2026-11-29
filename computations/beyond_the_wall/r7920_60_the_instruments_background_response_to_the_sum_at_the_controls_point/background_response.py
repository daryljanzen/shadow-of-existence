#!/usr/bin/env python3
"""⛭⛭⛭ THE INSTRUMENT'S BACKGROUND RESPONSE TO Σ AT THE CONTROL'S POINT, AT THE TOTAL ω_m HELD.

Order `r7919` (69) item ①.  `PREDICTION.md` committed and pushed before the first number existed.

COMPUTES: `z_*`, `r_s(z_*)`, `D_M(z_*)`, `θ_* = r_s/D_M`, `H(z_*)` and the matter--radiation
equality redshift, at Σ = 0, 0.06, 0.15 and 0.30 eV, with the TOTAL `ω_m`, `ω_b`, `H0` and `n_s`
held -- read out of `ACOUSTIC_two_arm.py`'s own module-level objects, one subprocess per point
because that file reads its environment at import.  Reported as derivatives per eV from zero, both
absolute and fractional.  Two configurations: the REPAIRED stack (`NUFD=1 BVEL=1`, the switches the
bank the limit reads was written with) and the unrepaired DEFAULT, which is the control.

⛔ ** IT PINS THE BINDING CONTROL FIRST: ** every point reports the switches it ran under, whether
the instrument's own `_NU_ON` is set, and `Onu_of(1.0)` beside `ONU_EARLY`, so no row is a claim
about a background this file did not hold.
⛭ ** AND TWO OF THE SIX CANNOT RESPOND AT ALL, which is a fact about the SOURCE: ** `Z_REC` is a
literal on the control arm's branch and the leaf equality as coded is `OM/OR − 1`, a ratio of two
quantities this comparison holds.  They are measured anyway -- a registration that dropped its inert
members would be reporting a selection.

    python3 <this file>
"""
import io
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.join(HERE, 'bg_probe.py')
SUMS = (0.0, 0.06, 0.15, 0.30)
#: the switches the carried leg and the eight parameter directions of `r7884`'s composite were
#: written with, established by blob in `r7916`; `NUHIER` is the newer leg's and is a perturbation
#: hierarchy, so it is out of scope for a background reading and is named here rather than assumed.
REPAIRED = {'NUFD': '1', 'BVEL': '1'}
DEFAULT = {}
KEYS = ('z_rec', 'r_s', 'D_M', 'theta_star', 'H_rec_geom', 'z_eq_stack', 'z_eq_leaf_as_coded')

FAILS = []
NARMS = 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    print(('  [PASS] ' if ok else '  [FAIL] ') + name + ('   (%s%s)' % ('' if ok else 'got ', got)
                                                         if got is not None else ''))
    if not ok:
        FAILS.append(name)


def probe(mnu, switches):
    env = dict(os.environ, ARM='lcdm', MNU=repr(float(mnu)))
    for k in ('NUFD', 'BVEL', 'NUPERT', 'NUHIER'):
        env.pop(k, None)
    env.update(switches)
    p = subprocess.run((sys.executable, PROBE), cwd=HERE, env=env,
                       capture_output=True, text=True, timeout=1800)
    for line in p.stdout.splitlines():
        if line.startswith('__BG_JSON__'):
            return json.loads(line[len('__BG_JSON__'):])
    raise SystemExit('  ⛔ the probe printed no record at MNU=%s %s\n%s' % (mnu, switches, p.stderr[-2000:]))


print(__doc__)
print('=' * 100)

R = {'repaired': {s: probe(s, REPAIRED) for s in SUMS},
     'default': {s: probe(s, DEFAULT) for s in SUMS}}

# ---------------------------------------------------------------------------------------------- Ⓑ
print('\nⒷ  THE BINDING CONTROL: WHICH BACKGROUND EACH POINT ACTUALLY HELD')

_on = {s: R['repaired'][s]['nu_on'] for s in SUMS}
check('Ⓑ① the repaired configuration has the instrument\'s own `_NU_ON` SET at every nonzero sum '
      'and UNSET at zero — which is the instrument\'s condition, not a choice of this file, and is '
      'what makes a derivative from zero well posed: at Σ = 0 the two configurations are the SAME '
      'object and the baseline is shared',
      all(_on[s] for s in SUMS if s) and not _on[0.0]
      and not any(R['default'][s]['nu_on'] for s in SUMS),
      'repaired %s; default all unset' % ([_on[s] for s in SUMS],))

check('Ⓑ② and the switches each point ran under are read back OUT of the process that ran it, so no '
      'row is a claim about a background this file did not hold',
      all(R['repaired'][s]['env']['NUFD'] == '1' and R['repaired'][s]['env']['BVEL'] == '1'
          for s in SUMS)
      and all(R['default'][s]['env']['NUFD'] is None for s in SUMS)
      and all(float(R[c][s]['MNU']) == s for c in R for s in SUMS),
      'every point reports its own switches and its own Σ')

_held = ('OM', 'OR', 'OL', 'H0', 'FNU')
check('Ⓑ③ the TOTAL ω_m, the radiation, the vacuum term, H0 and the massless fraction are held '
      'IDENTICAL across every sum and both configurations — so what moves below moves at the total '
      'held, which is what the order asked for',
      all(R[c][s][k] == R['repaired'][0.0][k] for c in R for s in SUMS for k in _held),
      'OM = %.6f, OR = %.9e, H0 = %.4f on every point' % (R['repaired'][0.0]['OM'],
                                                          R['repaired'][0.0]['OR'],
                                                          R['repaired'][0.0]['H0']))

# ---------------------------------------------------------------------------------------------- Ⓒ
print('\nⒸ  Ⓒ⓵ — THE TWO THAT CANNOT RESPOND, AND THEY DO NOT')

check('Ⓒ① `z_*` is BIT-IDENTICAL across all four sums and both configurations, because it is a '
      'literal on the control arm\'s branch — the registered Ⓒ⓵, and a fact about the source',
      len({R[c][s]['z_rec'] for c in R for s in SUMS}) == 1,
      'z_* = %.1f everywhere' % R['repaired'][0.0]['z_rec'])

check('Ⓒ② and the leaf equality AS CODED is bit-identical too, being `OM/OR − 1` on quantities Ⓑ③ '
      'has just shown held',
      len({R[c][s]['z_eq_leaf_as_coded'] for c in R for s in SUMS}) == 1,
      'z_eq(leaf, as coded) = %.6f everywhere' % R['repaired'][0.0]['z_eq_leaf_as_coded'])

check('Ⓒ③ ⛭ and the SPLIT this file solves the other equality from invents nothing: with the repair '
      'unset the massive species IS the strictly massless one inside `OR`, so the solved crossing '
      'and the coded ratio agree to round-off on every default point',
      all(abs(R['default'][s]['z_eq_stack'] / R['default'][s]['z_eq_leaf_as_coded'] - 1.0) < 1e-12
          for s in SUMS),
      'worst departure %.3e over the four default points'
      % max(abs(R['default'][s]['z_eq_stack'] / R['default'][s]['z_eq_leaf_as_coded'] - 1.0)
            for s in SUMS))

# ---------------------------------------------------------------------------------------------- Ⓓ
print('\nⒹ  Ⓓ⓵ — THE CONTROL: WITH NO REPAIR THERE IS NO Σ TERM IN THE STACK AT ALL')

_dflt_same = {k: len({R['default'][s][k] for s in SUMS}) == 1 for k in KEYS}
check('Ⓓ① every one of the six is BIT-IDENTICAL across all four sums at the default — so the '
      'unrepaired background cannot separate at any sum, and every number in Ⓔ below is a property '
      'of the REPAIR and not of adding mass',
      all(_dflt_same.values()),
      '%d of %d quantities identical across the four sums' % (sum(_dflt_same.values()), len(KEYS)))

print('\n  ⌗ the default rows, printed so the identity is readable rather than asserted:')
for s in SUMS:
    d = R['default'][s]
    print('      Σ = %4.2f   r_s = %.9f   D_M = %.6f   H(z_*) = %.4f   z_eq = %.6f'
          % (s, d['r_s'], d['D_M'], d['H_rec_geom'], d['z_eq_stack']))

# ---------------------------------------------------------------------------------------------- Ⓔ
print('\nⒺ  THE MEASUREMENT: THE REPAIRED STACK, AS DERIVATIVES PER eV FROM ZERO')

MOVERS = ('z_eq_stack', 'H_rec_geom', 'r_s', 'theta_star', 'D_M')
base = R['repaired'][0.0]
frac = {k: {s: (R['repaired'][s][k] / base[k] - 1.0) / s for s in SUMS if s} for k in MOVERS}
absd = {k: {s: (R['repaired'][s][k] - base[k]) / s for s in SUMS if s} for k in MOVERS}

print('\n  | quantity | Σ = 0 | 0.06 | 0.15 | 0.30 | frac/eV at 0.06 | at 0.30 |')
print('  |---|---|---|---|---|---|---|')
for k in MOVERS:
    print('  | %-12s | %.9g | %.9g | %.9g | %.9g | %+.6e | %+.6e |'
          % (k, base[k], R['repaired'][0.06][k], R['repaired'][0.15][k], R['repaired'][0.30][k],
             frac[k][0.06], frac[k][0.30]))

_rank = sorted(MOVERS, key=lambda k: -abs(frac[k][0.06]))
_top = _rank[0]
check('\nⒺ① every one of the five movers is a SEPARATION and not round-off: each fractional '
      'derivative at 0.06 eV is above 1e-4 per eV, so the ranking below is between measured '
      'quantities and not between noise floors',
      all(abs(frac[k][0.06]) > 1e-4 for k in MOVERS),
      'smallest |frac/eV| at 0.06 is %s at %.4e' % (_rank[-1], abs(frac[_rank[-1]][0.06])))

check('Ⓔ② ⛔ THE REGISTERED Ⓐ⓵ IS REFUTED: `D_M` does NOT carry the largest separation at 0.06 eV — '
      'it carries the SMALLEST of the five, and the largest is the equality redshift with `H(z_*)` '
      'behind it. ⇒ *The late convention gap I expected to dominate is the weakest channel of the '
      'five; the response is early, where the species is still relativistic*',
      _top == 'z_eq_stack' and _rank[-1] == 'D_M',
      'ranked at 0.06: ' + ', '.join('%s %.3e' % (k, abs(frac[k][0.06])) for k in _rank))

_shape = abs(frac[_top][0.06]) / abs(frac[_top][0.30])
_fired = 'Ⓑ⓵' if _shape <= 1 / 1.5 else ('Ⓑ⓷' if _shape >= 1.5 else 'Ⓑ⓶')
check('Ⓔ③ ⛔ AND THE REGISTERED **STRONG** Ⓑ⓵ IS REFUTED TOO: on the largest-separating quantity the '
      'per-eV derivative is FLAT in Σ rather than growing — so the background separation has '
      'neither the shape the order\'s candidate would need nor the opposite shape I registered. ⇒ '
      '*The reason is that the dominant channel is LINEAR in Σ: the repair takes `ONU_EARLY ∝ Σ` '
      'out of the dust total, and that bookkeeping move swamps the Fermi--Dirac curvature my '
      'O(y²) argument was about*',
      _fired == 'Ⓑ⓶',
      '%s fires: d(0.06)/d(0.30) = %.6f on %s' % (_fired, _shape, _top))

#: ⛔ A FIRST FORM OF THIS ARM TESTED THE WRONG PAIR.  It asked whether the STACK is radiation
#:   dominated at recombination, which it is not and cannot be -- `z_* = 1089.9` sits BELOW the
#:   equality at `3447`, so matter dominates there by construction and the arm was red on a true
#:   statement of the instrument.  What the arm's own sentence claims is about the SPECIES, so it is
#:   now read off the instrument's own equation of state for it, `NUW_of`, at `a_rec`.
#: ⌗ *The hedge was load-bearing and sat in the wrong clause.*
_w = {s: R['repaired'][s]['w_nu_at_rec'] for s in SUMS if s}
check('Ⓔ④ the mechanism is READ rather than inferred: the SPECIES is still relativistic at '
      'recombination at every sum measured — its own equation of state on this instrument is within '
      'a few per cent of 1/3 — so what moves the early stack is the repair taking `ONU_EARLY` out '
      'of the dust total, and NOT the species having become matter by then. ⌗ *The stack itself is '
      'matter dominated at `z_*`, as it must be with the equality above it; that is a different '
      'statement and this arm is not about it*',
      all(w is not None and abs(w - 1.0 / 3.0) < 0.05 for w in _w.values())
      and all(R['repaired'][s]['ONU_EARLY'] > 0 for s in SUMS if s)
      and all(R['repaired'][s]['y_nu_at_rec'] < 1.0 for s in SUMS if s),
      'w_nu(z_*) = %.6f at 0.06 and %.6f at 0.30, with the instrument\'s own y = %.4f and %.4f; '
      'and the STACK at z_* is matter dominated, rel/nonrel = %.4f at 0.06'
      % (_w[0.06], _w[0.30], R['repaired'][0.06]['y_nu_at_rec'],
         R['repaired'][0.30]['y_nu_at_rec'],
         R['repaired'][0.06]['rel_at_rec'] / R['repaired'][0.06]['nonrel_at_rec']))

check('Ⓔ⑤ and the two conventions for the species\' late density are PRICED rather than asserted, '
      'which is what the instrument keeps `ONU_FD` beside `ONU_EARLY` for: they differ by about a '
      'per cent at every nonzero sum, which is the size of the gap `D_M` could have carried and '
      'did not',
      all(0.002 < abs(R['repaired'][s]['ONU_FD_at_a1'] / R['repaired'][s]['ONU_EARLY'] - 1.0) < 0.05
          for s in SUMS if s),
      'ONU_FD/ONU_EARLY − 1 = %+.6f at 0.06 and %+.6f at 0.30'
      % (R['repaired'][0.06]['ONU_FD_at_a1'] / R['repaired'][0.06]['ONU_EARLY'] - 1.0,
         R['repaired'][0.30]['ONU_FD_at_a1'] / R['repaired'][0.30]['ONU_EARLY'] - 1.0))

# ---------------------------------------------------------------------------------------------- Ⓕ
print('\nⓕ  AND WHICH BACKGROUND THE BANK THE LIMIT READS ACTUALLY RAN — read out of its own arms')

#: ⛭ The order offers the dust approximation as a candidate for the halving at 0.06, on the ground
#:   that this seat's background "carries ω_ν inside the total Ω_m from the first rate function on,
#:   so the neutrinos are matter at all times".  ** That is a statement about a background, and
#:   r7916 established there is more than one. **  So it is checked against the arms the limit
#:   actually reads, whose own recorded configuration says which stack each one ran.
#: ⌗ *The banks are tracked; the assembled directory is not, so this reads the SOURCE banks and the
#:   limit module's declaration, as r7916's receipt now does.*
import ast                                                                    # noqa: E402
import glob                                                                   # noqa: E402

import numpy as np                                                            # noqa: E402

BW = os.path.dirname(HERE)
LEGS = {'carried': os.path.join(BW, 'bank', 'pol_grid_bvel1_nufd_only'),
        'new': os.path.join(BW, 'bank', 'pol_grid_bvel1_nuhier')}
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

_src = io.open(os.path.join(glob.glob(os.path.join(BW, 'r7884_60_*'))[0],
                            'limits_nuhier.py'), encoding='utf-8').read()
_decl = {}
for _n in ast.walk(ast.parse(_src)):
    if isinstance(_n, ast.Assign):
        for _t in _n.targets:
            if isinstance(_t, ast.Name) and _t.id in ('NEW_TAGS', 'CARRY_TAGS'):
                try:
                    _decl[_t.id] = [str(x) for x in ast.literal_eval(_n.value)]
                except (ValueError, TypeError):
                    pass

_comp = ([('carried', t) for t in _decl.get('CARRY_TAGS', ())]
         + [('new', t) for t in _decl.get('NEW_TAGS', ())])
_have = [k for k in _comp if k in ARMS]
_nonzero = [k for k in _have if float(ARMS[k][0]) != 0.0]
_zero = [k for k in _have if float(ARMS[k][0]) == 0.0]

check('Ⓕ① every arm the limit module DECLARES is found in the leg it declares it from, with its own '
      'sum and its own switch recorded — so the rows below are the composite\'s and not a '
      'sample',
      len(_have) == len(_comp) and len(_comp) >= 16,
      '%d of %d declared arm(s) located' % (len(_have), len(_comp)))

check('Ⓕ② ⛔ AND THE DUST APPROXIMATION IS NOT IN FORCE ON THE BANK THE LIMIT READS: every arm of '
      'the composite with a NONZERO sum recorded `NUFD` TRUE, so its background integrated the '
      'Fermi--Dirac density rather than carrying the species as dust. ⇒ *The order\'s candidate is '
      'a true statement about the DEFAULT stack — the bank the four Fisher revisions read — and a '
      'false one about the composite the limit is read on*',
      bool(_nonzero) and all(ARMS[k][1] is True for k in _nonzero),
      '%d nonzero-sum arm(s), all with NUFD recorded true' % len(_nonzero))

check('Ⓕ③ and the arms where the switch reads FALSE are exactly the ones at Σ = 0, where the '
      'instrument\'s own condition makes it inert — so no arm is carrying the repair silently '
      'switched off',
      all(ARMS[k][1] is False for k in _zero) and len(_zero) >= 9,
      '%d arm(s) at Σ = 0 with the switch inert: %s'
      % (len(_zero), ', '.join(sorted(t for _, t in _zero))))

print('\n  ⌗ the composite, arm by arm, out of the arms themselves:')
for _k in sorted(_have, key=lambda k: (k[0], k[1])):
    print('      %-8s %-6s  Σ = %-8s NUFD = %s' % (_k[0], _k[1], ARMS[_k][0], ARMS[_k][1]))

OUT = {'ordered_by': 'r7919', 'registered': 'PREDICTION.md, pushed before the first number',
       'sums': list(SUMS), 'switches_repaired': REPAIRED,
       'points': {c: {repr(s): R[c][s] for s in SUMS} for c in R},
       'frac_per_eV': {k: {repr(s): frac[k][s] for s in frac[k]} for k in MOVERS},
       'abs_per_eV': {k: {repr(s): absd[k][s] for s in absd[k]} for k in MOVERS},
       'rank_at_0.06': _rank, 'shape_ratio_on_top': _shape, 'outcome_shape': _fired,
       'outcome_largest': 'Ⓐ⓶' if _top != 'D_M' else 'Ⓐ⓵',
       'composite_arms': {'%s/%s' % k: {'MNU': ARMS[k][0], 'NUFD': ARMS[k][1]}
                          for k in _have},
       'nonzero_arms_all_nufd': all(ARMS[k][1] is True for k in _nonzero),
       'ran': NARMS, 'failed': FAILS}
io.open(os.path.join(HERE, 'background_response.json'), 'w', encoding='utf-8').write(
    json.dumps(OUT, indent=1, ensure_ascii=False) + '\n')

print('\n%d gate(s), %d failed' % (NARMS, len(FAILS)))
if FAILS:
    raise SystemExit(1)
