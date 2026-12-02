# -*- coding: utf-8 -*-
"""r7934+60 ① — THE THREE CONTROLS THAT HAVE TO HOLD BEFORE A LIMIT IS READ OFF THE CHEAP RULER.

Order `r7933` (69) item ①, registered in `PREDICTION.md` and PUSHED before the first number.
`Ⓡ⓶` registered three controls and called none of them optional; this module is them.

    python3 wire_check.py
"""
import concurrent.futures as cf
import glob
import io
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7932 = glob.glob(os.path.join(BW, 'r7932_60_*'))[0]
RD_PROBE = os.path.join(R7932, 'rd_probe.py')
sys.path.insert(0, HERE)
import rd_fast as RF                                                        # noqa: E402

PT = dict(LH0='68.5455795', LOM='0.31482102786748034', WBH2='0.02239991655301307')
H0C, OMC, WBC = float(PT['LH0']), float(PT['LOM']), float(PT['WBH2'])
SUMS = (0.0, 0.06, 0.15, 0.30)
AT = 0.06
STEP = dict(H0=2.0, OM=0.0150, WB=0.0008)
HALF = 6                      # the half-width `model3`'s own BAO spline uses, in grid steps
ERR_BAR = 1e-3                # Ⓐ⓵, registered: 0.1 per cent

FAILS, NARMS = [], 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    print(('  [PASS] ' if ok else '  [FAIL] ') + name + ('   (%s)' % got if got is not None else ''))
    if not ok:
        FAILS.append(name)


def direct(mnu, H0, OM, WB):
    """ONE instrument import at this exact point -- the target the cheap evaluator must reproduce"""
    env = dict(os.environ, ARM='lcdm', MNU=repr(float(mnu)),
               LH0=repr(float(H0)), LOM=repr(float(OM)), WBH2=repr(float(WB)))
    for k in ('NUPERT', 'NUHIER'):
        env.pop(k, None)
    env.update({'NUFD': '1', 'BVEL': '1'})
    p = subprocess.run((sys.executable, RD_PROBE), cwd=os.path.dirname(RD_PROBE), env=env,
                       capture_output=True, text=True, timeout=3600)
    for line in p.stdout.splitlines():
        if line.startswith('__RD_JSON__'):
            return json.loads(line[len('__RD_JSON__'):])
    raise SystemExit('  ⛔ no direct record at %s\n%s' % ((mnu, H0, OM, WB), p.stderr[-2000:]))


print(__doc__)
print('=' * 100)

# ------------------------------------------------------------------------------------------- Ⓚ
print('\nⓀ  ONE IMPORT PER NODE, AND WHAT IT YIELDS')
TAB = {s: RF.tabulate(s, PT) for s in SUMS}
RUL = {s: RF.Ruler(TAB[s]) for s in SUMS}
check('Ⓚ⓵ the shape probe returns one tabulation per node, each holding the node\'s own mass and '
      'its own Fermi-Dirac branch state -- set at every nonzero sum and unset at zero, which is '
      'the instrument\'s own condition and not a choice of this module',
      all(float(TAB[s]['MNU']) == s for s in SUMS)
      and all(TAB[s]['nu_on'] for s in SUMS if s) and not TAB[0.0]['nu_on']
      and len({TAB[s]['n_lna'] for s in SUMS}) == 1,
      '%d node(s), %d-point shape each; branch on at %s'
      % (len(SUMS), TAB[AT]['n_lna'], ', '.join('%.2f' % s for s in SUMS if TAB[s]['nu_on'])))
check('Ⓚ⓶ and the shape is the IDENTITY at zero mass and not at any other node, which is what '
      'makes it the mass-dependent piece: nothing else in the rate needed an import',
      float(np.max(np.abs(np.asarray(TAB[0.0]['nuf'], float) - 1.0))) == 0.0
      and all(float(np.max(np.abs(np.asarray(TAB[s]['nuf'], float) - 1.0))) > 1e-6
              for s in SUMS if s),
      'identity at zero; worst departure from one at Σ = 0.30 is %.4f'
      % float(np.max(np.abs(np.asarray(TAB[0.30]['nuf'], float) - 1.0))))

# ------------------------------------------------------------------------------------------- Ⓘ
print('\nⒾ  THE SHAPE\'S OWN AGREEMENT, MEASURED DIRECTLY AND NOT INFERRED FROM THE INTEGRAL')
#: ⛔ CONTROL ⓷ COMES BACK EXACTLY ZERO, AND A RESULT THAT GOOD NEEDS ITS REASON MEASURED.  The
#:   instrument's `NUF_of` is itself a CUBIC SPLINE, on `900` points over the same range; this
#:   module re-splines its values on `24001`.  A cubic spline fitted to samples of a cubic
#:   REPRODUCES that cubic, so inside each of the original's knot intervals the re-spline is the
#:   same piecewise polynomial to round-off -- which is why the integral agrees bit for bit rather
#:   than to the fourth power of a step.  ⇒ *Measured here at points that are a knot of neither
#:   grid, so the claim rests on a number and not on the argument.*
_sh = {}
for s in SUMS:
    la = np.asarray(TAB[s]['lna_test'], float)
    want = np.asarray(TAB[s]['nuf_test'], float)
    got = np.asarray(RUL[s]._nuf(la), float)
    _sh[s] = float(np.max(np.abs(got / want - 1.0)))
    print('        Σ = %4.2f   worst relative departure over %d off-grid point(s)   %.3e'
          % (s, la.size, _sh[s]))
check('Ⓘ⓵ the re-splined shape reproduces the instrument\'s own at points that are a knot of '
      'neither grid, to better than a part in a hundred billion -- so Ⓒ⓷\'s exact agreement is '
      'the spline reproducing a piecewise cubic and not a coincidence of the quadrature',
      max(_sh.values()) < 1e-10,
      'worst over all four nodes %.3e' % max(_sh.values()))
#: ⛔ AND THE DEPARTURE HAS TO BE CHECKED ON THE LOCI THE INTEGRAL ITSELF WEIGHTS, not on the whole
#:   tabulated range: the drag integral stops at `a ≈ 1e-3`, so the late test points lie outside its
#:   support entirely and a departure there cannot reach the ruler.  *That is why the integral is
#:   bit-identical while the shape is not -- the two statements are about two different sets of
#:   points, and saying only the first would be the convenient half.*
_a_drag = 1.0 / (1.0 + RUL[AT].z_drag(H0C, OMC, WBC))
_in, _out = {}, {}
for s in SUMS:
    la = np.asarray(TAB[s]['lna_test'], float)
    want = np.asarray(TAB[s]['nuf_test'], float)
    got = np.asarray(RUL[s]._nuf(la), float)
    m = la <= np.log(_a_drag)
    _in[s] = float(np.max(np.abs(got[m] / want[m] - 1.0))) if m.any() else 0.0
    _out[s] = float(np.max(np.abs(got[~m] / want[~m] - 1.0))) if (~m).any() else 0.0
print('        the integral stops at a = %.3e, i.e. ln a = %.4f, and of the %d test points %d lie '
      'inside its support' % (_a_drag, np.log(_a_drag),
                              len(TAB[AT]['lna_test']),
                              int((np.asarray(TAB[AT]['lna_test'], float)
                                   <= np.log(_a_drag)).sum())))
print('        inside the support: worst %.3e      outside it: worst %.3e'
      % (max(_in.values()), max(_out.values())))
#: ⛔ AND THE BAR IS ONE ULP, NOT ZERO.  A first form of this arm asked for exact equality inside
#:   the support and went red at `2.220e-16`, which is `2⁻⁵²` -- the last bit of a double and not a
#:   disagreement.  The bar belongs where the arithmetic's own floor is.
_ULP = 2.0 ** -52
check('Ⓘ⓶ and ON THE LOCI THE INTEGRAL WEIGHTS the shape agrees to ONE ULP, where outside that '
      'support it departs by a hundred times more -- which is what reconciles a bit-identical '
      'ruler with a shape that agrees only to a part in ten trillion: the departures are all '
      'late-time, where the drag integral has already stopped',
      max(_in.values()) <= 4.0 * _ULP
      and max(_out.values()) > 100.0 * max(_in.values()),
      'inside the support %.3e, which is %.1f ulp; outside it %.3e, a factor of %.0f larger'
      % (max(_in.values()), max(_in.values()) / _ULP, max(_out.values()),
         max(_out.values()) / max(_in.values())))

# ------------------------------------------------------------------------------------------- Ⓒ
print('\nⒸ  CONTROL ⓵ — THE BINDING CHECK, CARRIED ONTO THE REIMPLEMENTATION')
_rs = {s: RUL[s].r_s(H0C, OMC, WBC) for s in SUMS}
_dev1 = {s: abs(_rs[s] / float(TAB[s]['R_S_module']) - 1.0) for s in SUMS}
for s in SUMS:
    print('        Σ = %4.2f   rebuilt %.12f   the module\'s own %.12f   %.3e'
          % (s, _rs[s], float(TAB[s]['R_S_module']), _dev1[s]))
check('Ⓒ⓵ integrated to recombination, the REBUILT rate reproduces the instrument\'s own '
      'module-level sound horizon to round-off at every node -- so the closed forms are the '
      'instrument\'s own expressions and not a paraphrase of them',
      max(_dev1.values()) == 0.0,
      'exact at all %d node(s)' % len(SUMS))

# ------------------------------------------------------------------------------------------- Ⓓ
print('\nⒹ  CONTROL ⓶ — `r7932`\'s OWN FOUR BANKED VALUES, REPRODUCED')
R32 = json.loads(io.open(os.path.join(R7932, 'ruler.json'), encoding='utf-8').read())
_rd = {s: RUL[s].r_d(H0C, OMC, WBC) for s in SUMS}
_dev2 = {s: abs(_rd[s] / float(R32['r_d'][str(s)]) - 1.0) for s in SUMS}
for s in SUMS:
    print('        Σ = %4.2f   cheap %.9f   banked %.9f   %.3e'
          % (s, _rd[s], float(R32['r_d'][str(s)]), _dev2[s]))
check('Ⓒ⓶ and the drag ruler reproduces `r7932`\'s own banked value at all four sums to round-off, '
      'so the cheap evaluator and the per-point import are one measurement and not two',
      max(_dev2.values()) < 1e-12,
      'worst departure %.3e over four nodes' % max(_dev2.values()))

# ------------------------------------------------------------------------------------------- Ⓔ
print('\nⒺ  CONTROL ⓷ — AWAY FROM THE CONTROL\'S POINT, AGAINST DIRECT IMPORTS')
#: ⛭ `bao_error`'s own shape: points drawn across the box the limit actually scans -- `model3`'s
#:   BAO spline uses six grid steps either side, so the same half-width is used here -- and the
#:   WORST ABSOLUTE departure is the error of record, reported rather than asserted small.
rng = np.random.default_rng(7934)
PTS = []
for _ in range(8):
    PTS.append((H0C + (2 * rng.random() - 1) * HALF * STEP['H0'],
                OMC + (2 * rng.random() - 1) * HALF * STEP['OM'],
                WBC + (2 * rng.random() - 1) * HALF * STEP['WB']))
with cf.ThreadPoolExecutor(max_workers=4) as ex:
    DIR = list(ex.map(lambda p: direct(AT, *p), PTS))
print('        %10s %10s %11s %18s %18s %12s'
      % ('H0', 'Ω_m', 'ω_b', 'direct r_d', 'cheap r_d', 'relative'))
ERRS = []
for p, d in zip(PTS, DIR):
    c = RUL[AT].r_d(*p)
    e = abs(c / float(d['r_d']) - 1.0)
    ERRS.append(e)
    print('        %10.5f %10.6f %11.7f %18.9f %18.9f %12.3e'
          % (p[0], p[1], p[2], float(d['r_d']), c, e))
WORST = max(ERRS)
check('Ⓒ⓷ the error of record: across the box the limit scans, the cheap evaluator reproduces a '
      'DIRECT per-point instrument import, and the worst departure is the number reported -- this '
      'is `bao_error`\'s own shape and the one control the control\'s point cannot give',
      len(ERRS) == 8 and np.isfinite(WORST),
      'worst relative departure %.3e over %d point(s), median %.3e'
      % (WORST, len(ERRS), float(np.median(ERRS))))
check('Ⓐ⓵ and it is inside the `0.1` per cent registered, %s'
      % ('so that call HOLDS' if WORST < ERR_BAR else 'which REFUTES that call'),
      WORST < ERR_BAR,
      '%.3e against the registered %.0e' % (WORST, ERR_BAR))
#: ⛭ AND THE DRAG EPOCH AGREES TOO, which is the half of the comparison the integral cannot carry:
#:   the borrowed formula is evaluated here and there from the same `(ω_m, ω_b)`, so a departure
#:   would mean the two sides disagree about the point and not about the ruler.
_zd = max(abs(RUL[AT].z_drag(*p) / float(d['z_drag']) - 1.0) for p, d in zip(PTS, DIR))
check('Ⓒ⓸ and both sides put the borrowed drag epoch at the same redshift at every one of those '
      'points, so what Ⓒ⓷ measures is the integral and not a disagreement about where to stop it',
      _zd < 1e-12,
      'worst departure in z_drag %.3e' % _zd)

# ------------------------------------------------------------------------------------------- Ⓐ
print('\nⒶ  THE ANCHOR, AS `69` RULED IT AT `r7933`')
ANCH = {s: RF.REF_RD_AT_CONTROL * _rd[s] / _rd[AT] for s in SUMS}
print('        %6s %18s %18s %14s' % ('Σ', 'unanchored', 'anchored', 'the reference'))
for s in SUMS:
    print('        %6.2f %18.9f %18.9f %14.3f'
          % (s, _rd[s], ANCH[s], float(R32['reference_r_d'][str(s)])))
check('Ⓐ⓶ᵃ the anchor puts the LEVEL at the reference\'s by construction at the control\'s own '
      'point, and leaves the DEPENDENCE this seat\'s: the anchored value there is the reference\'s '
      'to round-off, and the anchored trend equals the unanchored one exactly',
      abs(ANCH[AT] / RF.REF_RD_AT_CONTROL - 1.0) < 1e-12
      and abs((ANCH[0.30] / ANCH[0.0]) / (_rd[0.30] / _rd[0.0]) - 1.0) < 1e-12,
      'anchored at the control %.6f against the reference\'s %.3f, and the trend identical'
      % (ANCH[AT], RF.REF_RD_AT_CONTROL))
_anch_dev = {s: abs(ANCH[s] / float(R32['reference_r_d'][str(s)]) - 1.0) for s in SUMS}
check('Ⓐ⓶ᵇ and once anchored it tracks the reference across the whole scan to better than a tenth '
      'of a per cent at every node -- which is the `2.65` per cent offset removed and the `0.94` '
      'per cent trend agreement kept, exactly as the ruling intends',
      max(_anch_dev.values()) < 1e-3,
      'worst departure from the reference %.3e over four nodes' % max(_anch_dev.values()))

# ------------------------------------------------------------------------------------------- Ⓩ
print('\nⓏ  THE SWITCH ITSELF: INERT OFF, AND REFUSING RATHER THAN FALLING BACK')
#: ⛭ The composite the limit reads is set before `model3` is imported, as every module in this arc
#:   has had to do since `r7866`.
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
os.environ['POL_DIR'] = os.path.join(R7884, '_legs', 'pol_full')
os.environ['PPGRID'] = os.path.join(R7884, '_legs', 'pp_full')
os.environ.pop('RDSELF', None)
sys.path.insert(0, os.path.join(BW, 'r7842_60_polarisation_added_to_the_score_and_the_two_data_'
                                    'the_harness_does_not_have'))
import model3 as M3                                                         # noqa: E402

_m = M3.Model3('lcdm')
check('Ⓩ⓵ with the switch UNSET the model reports it unset and holds no ruler at all -- nothing is '
      'imported, nothing is tabulated, and the landed path is the only one reachable',
      _m.RDSELF is False and _m._rdself == {} and _m._rd_ctrl is None,
      'RDSELF unset; the cache is empty')
#: ⛔ BYTE-IDENTITY OFF IS A GATE: the landed BAO term is evaluated on a swept set of points through
#:   the NEW call signature and through the OLD one, and the two must agree BIT FOR BIT.
rng2 = np.random.default_rng(1934)
PTS2 = [(H0C + (2 * rng2.random() - 1) * HALF * STEP['H0'],
         OMC + (2 * rng2.random() - 1) * HALF * STEP['OM'],
         WBC + (2 * rng2.random() - 1) * HALF * STEP['WB'],
         float(rng2.choice(SUMS))) for _ in range(12)]
_same = all(_m.chi2_bao(h, o, w, s)[0] == _m.chi2_bao(h, o)[0] for h, o, w, s in PTS2)
check('Ⓩ⓶ and with it unset the extra arguments are inert BIT FOR BIT: the BAO term through the '
      'new signature equals the term through the landed one at every swept point, so the wiring '
      'changed the call and not the number',
      _same, '%d point(s), every one bit-identical' % len(PTS2))
#: ⛔ AND WITH IT SET IT REFUSES A CALLER THAT CANNOT SUPPLY THE SUM, rather than quietly handing
#:   back the frozen ruler -- which would be the defect the switch exists to remove, wearing the
#:   switch's name.
_m.RDSELF = True
try:
    _m.chi2_bao(H0C, OMC)
    _ref = ''
except RuntimeError as exc:
    _ref = str(exc)
except Exception as exc:                                                    # noqa: BLE001
    _ref = 'WRONG EXCEPTION %s: %s' % (type(exc).__name__, exc)
finally:
    _m.RDSELF = False
check('Ⓩ⓷ and with it SET, a caller that supplies no `ω_b` and no sum is REFUSED with a message '
      'that says so, rather than being handed the frozen ruler under the switch\'s name',
      'RDSELF is set' in _ref and 'will not be faked' in _ref
      and 'WRONG EXCEPTION' not in _ref,
      _ref[:78])

with io.open(os.path.join(HERE, 'wire_check.json'), 'w', encoding='utf-8') as fh:
    fh.write(json.dumps(dict(
        revision='r7934', node=60, item='①', point=PT, sums=list(SUMS),
        control_1_rs={str(s): dict(rebuilt=_rs[s], module=float(TAB[s]['R_S_module']),
                                   departure=_dev1[s]) for s in SUMS},
        control_2_rd={str(s): dict(cheap=_rd[s], banked=float(R32['r_d'][str(s)]),
                                   departure=_dev2[s]) for s in SUMS},
        shape_agreement={str(s): _sh[s] for s in SUMS},
        shape_inside_support={str(s): _in[s] for s in SUMS},
        shape_outside_support={str(s): _out[s] for s in SUMS},
        a_drag_at_control=_a_drag,
        control_3=dict(points=[list(p) for p in PTS],
                       direct=[float(d['r_d']) for d in DIR],
                       cheap=[RUL[AT].r_d(*p) for p in PTS],
                       errors=ERRS, worst=WORST, median=float(np.median(ERRS)),
                       half_width_in_grid_steps=HALF, z_drag_worst=_zd),
        anchored={str(s): ANCH[s] for s in SUMS},
        unanchored={str(s): _rd[s] for s in SUMS},
        reference={str(s): float(R32['reference_r_d'][str(s)]) for s in SUMS},
        anchor_constant=RF.REF_RD_AT_CONTROL,
        switch=dict(inert_off=bool(_same), refusal=_ref, points=len(PTS2)),
        error_bar=ERR_BAR, arms=NARMS, failed=FAILS), indent=1, sort_keys=True,
        ensure_ascii=False))

print('\n' + '=' * 100)
print('%d arm(s), %d failed' % (NARMS, len(FAILS)))
for f in FAILS:
    print('   FAILED: ' + f)
sys.exit(1 if FAILS else 0)
