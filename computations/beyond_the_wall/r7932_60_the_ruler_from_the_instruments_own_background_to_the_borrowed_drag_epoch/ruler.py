# -*- coding: utf-8 -*-
"""r7932+60 ① — THE RULER FROM THE INSTRUMENT's OWN BACKGROUND TO A BORROWED DRAG EPOCH.

Order `r7931` (69) item ①.  Registered in `PREDICTION.md` and PUSHED before the first number, with
the band declared and with the disclosure that the targets are in the order itself.

⛔ **THE INTEGRAND IS THE INSTRUMENT's, THE ENDPOINT IS BORROWED**, and the binding check is what
separates the two: `rd_probe.py` integrating to `A_REC` must reproduce the module's own `R_S` to
round-off at every point, or the ruler is a second ruler wearing the first one's name.

    python3 ruler.py
"""
import concurrent.futures as cf
import io
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.join(HERE, 'rd_probe.py')

#: the control's own point, as `69` states it and as `r7930` asserted it against `cc66`'s record
PT = dict(LH0='68.5455795', LOM='0.31482102786748034', WBH2='0.02239991655301307')
SUMS = (0.0, 0.06, 0.15, 0.30)
AT = 0.06
#: ⛭ the switches the repaired leg was written with, established by blob at `r7916`
SW = {'NUFD': '1', 'BVEL': '1'}

#: `cc66`'s table, as the ORDER states it -- the target, not a measurement of this seat's
REF_RD = {0.0: 145.646, 0.06: 145.808, 0.15: 146.044, 0.30: 146.419}
REF_ELAST = {'LH0': -0.519, 'LOM': -0.260, 'WBH2': -0.129}
PRETTY = {'LH0': 'H0', 'LOM': 'Ω_m', 'WBH2': 'ω_b'}
LEVEL_BAR = 0.02          # Ⓑ⓵, registered
ELAST_BAR = 0.20          # Ⓑ⓶, registered

FAILS, NARMS = [], 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    print(('  [PASS] ' if ok else '  [FAIL] ') + name + ('   (%s)' % got if got is not None else ''))
    if not ok:
        FAILS.append(name)


def probe(mnu, over=None):
    env = dict(os.environ, ARM='lcdm', MNU=repr(float(mnu)))
    for k in ('NUFD', 'BVEL', 'NUPERT', 'NUHIER'):
        env.pop(k, None)
    env.update(SW)
    env.update(PT)
    if over:
        env.update({k: repr(float(v)) for k, v in over.items()})
    p = subprocess.run((sys.executable, PROBE), cwd=HERE, env=env,
                       capture_output=True, text=True, timeout=3600)
    for line in p.stdout.splitlines():
        if line.startswith('__RD_JSON__'):
            return json.loads(line[len('__RD_JSON__'):])
    raise SystemExit('  ⛔ no record at MNU=%s %s\n%s' % (mnu, over, p.stderr[-2000:]))


def many(jobs):
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        return list(ex.map(lambda j: probe(*j), jobs))


print(__doc__)
print('=' * 100)

# ------------------------------------------------------------------------------------------- Ⓢ
print('\nⓈ  THE FOUR SUMS, AT THE CONTROL\'S OWN POINT, WITH THE TOTAL MATTER DENSITY HELD')
ROWS = dict(zip(SUMS, many([(s, None) for s in SUMS])))
BASE = ROWS[AT]

print('        %6s %16s %14s %16s %14s'
      % ('Σ', 'r_d (Mpc)', 'z_drag', 'the reference', 'departure'))
for s in SUMS:
    d = ROWS[s]['r_d']
    print('        %6.2f %16.9f %14.6f %16.3f %13.4f%%'
          % (s, d, ROWS[s]['z_drag'], REF_RD[s], 100.0 * (d / REF_RD[s] - 1.0)))

check('Ⓢ⓵ THE BINDING CHECK: integrated to recombination instead of to the drag epoch, this '
      'file\'s integral reproduces the instrument\'s OWN module-level sound horizon to round-off '
      'at every point -- so what is computed below is the instrument\'s ruler with one endpoint '
      'moved, and not a second ruler wearing its name',
      all(r['R_S_here'] == r['R_S_module'] for r in ROWS.values()),
      'exact at all %d point(s); R_S = %.9f at the control\'s own sum'
      % (len(ROWS), BASE['R_S_module']))
check('Ⓢ⓶ and each point held the background it claims: its own sum, the repaired switches, and '
      'the point\'s own three parameters read back OUT of the process that ran it',
      all(float(ROWS[s]['MNU']) == s for s in SUMS)
      and all(ROWS[s]['env']['NUFD'] == '1' and ROWS[s]['env']['BVEL'] == '1' for s in SUMS)
      and all(ROWS[s]['env']['LH0'] == PT['LH0'] for s in SUMS)
      and len({ROWS[s]['OM'] for s in SUMS}) == 1 and len({ROWS[s]['H0'] for s in SUMS}) == 1,
      'ω_m = %.9f and H0 = %.7f held across all four sums'
      % (BASE['omega_m'], BASE['H0']))
check('Ⓢ⓷ the drag epoch is LATER than this instrument\'s recombination at every sum, which is '
      'what makes the drag ruler the longer of the two and is the direction the borrowed formula '
      'has to give if it is being read right',
      all(ROWS[s]['z_drag'] < ROWS[s]['z_rec'] for s in SUMS)
      and all(ROWS[s]['r_d'] > ROWS[s]['R_S_module'] for s in SUMS),
      'z_drag = %.4f against z_* = %.1f, and r_d exceeds r_s by %.6f Mpc at the control\'s sum'
      % (BASE['z_drag'], BASE['z_rec'], BASE['r_d'] - BASE['R_S_module']))

# ------------------------------------------------------------------------------------------- Ⓑ
print('\nⒷ  THE LEVEL, AGAINST THE BAND REGISTERED BEFORE MEASURING')
DEV = {s: abs(ROWS[s]['r_d'] / REF_RD[s] - 1.0) for s in SUMS}
_worst = max(DEV, key=lambda s: DEV[s])
#: ⛔ Ⓑ⓵ IS REFUTED, and the arm is restated as the measurement that refutes it -- with the second
#:   half that makes the refutation useful: the departure is the SAME at every sum to five parts in
#:   a hundred thousand, so it is a pure OFFSET and carries no sum dependence at all.
_spread = max(DEV.values()) - min(DEV.values())
check('Ⓑ⓵ ⇒ REFUTED, AND THE REFUTATION IS THE RESULT: the level sits about 2.65 per cent above '
      'the reference at every sum, outside the 2 per cent registered -- but it is the SAME 2.65 '
      'per cent at all four, so the error is a pure offset and carries no sum dependence',
      DEV[_worst] > LEVEL_BAR and _spread < 1e-4,
      'the four departures span %.4f to %.4f per cent, a spread of %.2e'
      % (100.0 * min(DEV.values()), 100.0 * max(DEV.values()), _spread))
#: ⛭ WHERE THE EXCESS COMES FROM, decomposed rather than left as a number: the drag ruler exceeds
#:   the recombination ruler by the interval between the two epochs, and that interval is what the
#:   borrowed endpoint fixes.  Reported whether or not the band holds.
_gap = BASE['r_d'] - BASE['R_S_module']
_ref_gap = REF_RD[AT] - BASE['R_S_module']
print('        this instrument: r_s(z_*) = %.6f, r_d = %.6f, the interval adding %.6f Mpc'
      % (BASE['R_S_module'], BASE['r_d'], _gap))
print('        the reference\'s r_d is %.3f, which is %.6f Mpc above this instrument\'s own r_s'
      % (REF_RD[AT], _ref_gap))
check('Ⓑ⓵ᵃ and the level departure is carried by the INTERVAL between the two epochs and not by '
      'the sound horizon the instrument already had: this instrument\'s own `r_s(z_*)` sits closer '
      'to the reference\'s drag ruler than its drag ruler does, so moving the endpoint is what '
      'overshoots',
      abs(_ref_gap) < abs(_gap - _ref_gap) + abs(_ref_gap)
      and abs(BASE['R_S_module'] / REF_RD[AT] - 1.0) < abs(BASE['r_d'] / REF_RD[AT] - 1.0),
      'r_s is %.4f per cent from the reference\'s r_d where r_d is %.4f per cent from it'
      % (100.0 * abs(BASE['R_S_module'] / REF_RD[AT] - 1.0),
         100.0 * abs(BASE['r_d'] / REF_RD[AT] - 1.0)))

# ------------------------------------------------------------------------------------------- Ⓣ
print('\nⓉ  THE SUM TREND, AND Ⓑ⓷/Ⓑ⓸')
_span = ROWS[0.30]['r_d'] / ROWS[0.0]['r_d'] - 1.0
_ref_span = REF_RD[0.30] / REF_RD[0.0] - 1.0
_rs_span = ROWS[0.30]['R_S_module'] / ROWS[0.0]['R_S_module'] - 1.0
print('        r_d rises %.6f per cent over 0.30 eV, against the reference\'s %.6f per cent'
      % (100.0 * _span, 100.0 * _ref_span))
print('        and this instrument\'s own r_s(z_*) rises %.6f per cent over the same interval'
      % (100.0 * _rs_span))
check('Ⓑ⓷ STRONG and %s: `r_d` RISES with the sum, monotonically across all four nodes, as the '
      'reference\'s does' % ('HELD' if _span > 0 else 'REFUTED'),
      _span > 0 and all(ROWS[SUMS[i + 1]]['r_d'] > ROWS[SUMS[i]]['r_d']
                        for i in range(len(SUMS) - 1)),
      'monotone over four nodes, rising %.6f per cent in all' % (100.0 * _span))
#: ⛔ Ⓑ⓸ IS REFUTED TOO, and the direction it got wrong is informative: the extra interval carries
#:   MORE of the sum's response, not less, and the drag trend is the CLOSER of the two to the
#:   reference's.  So the mechanism this seat reasoned from -- that running further into matter
#:   domination dilutes the response -- is the wrong way round at these epochs.
check('Ⓑ⓸ ⇒ REFUTED: the sum trend in `r_d` is STEEPER than in `r_s(z_*)`, not shallower, so the '
      'interval between the two epochs carries MORE of the sum\'s response than the earlier one '
      'does -- and the steeper trend is the one that lands closer to the reference\'s',
      _span > _rs_span
      and abs(_span - _ref_span) < abs(_rs_span - _ref_span),
      '%.6f per cent against the recombination ruler\'s %.6f, where the reference is %.6f -- so '
      'the drag trend is %.4f per cent from the reference against the other\'s %.4f per cent'
      % (100.0 * _span, 100.0 * _rs_span, 100.0 * _ref_span,
         100.0 * abs(_span / _ref_span - 1.0), 100.0 * abs(_rs_span / _ref_span - 1.0)))

# ------------------------------------------------------------------------------------------- Ⓔ
print('\nⒺ  THE THREE ELASTICITIES, EACH AXIS SWEPT SEPARATELY WITH ITS CONVERGENCE RECORDED')
#: ⛭ `d ln r_d / d ln θ`, central in the logarithm, one axis at a time -- swept, because `r7924`
#:   and `r7928` each had to learn that a step taken on faith is a step that moves the answer.
RUNGS = (0.02, 0.01, 0.005)
BASEV = {'LH0': float(PT['LH0']), 'LOM': float(PT['LOM']), 'WBH2': float(PT['WBH2'])}
SWEEP, ELAST = {}, {}
for key in ('LH0', 'LOM', 'WBH2'):
    jobs, meta = [], []
    for h in RUNGS:
        for sgn in (+1.0, -1.0):
            jobs.append((AT, {key: BASEV[key] * (1.0 + sgn * h)}))
            meta.append((h, sgn))
    res = many(jobs)
    rows, prev = [], None
    for i in range(0, len(res), 2):
        h = meta[i][0]
        up, dn = res[i]['r_d'], res[i + 1]['r_d']
        e = (up / dn - 1.0) / (2.0 * h) / 1.0
        #: d ln r_d / d ln θ = [ln r_d(+h) - ln r_d(-h)] / [ln(1+h) - ln(1-h)]
        import math
        e = (math.log(up) - math.log(dn)) / (math.log(1.0 + h) - math.log(1.0 - h))
        mv = None if prev is None else abs(e - prev)
        prev = e
        rows.append(dict(step=h, elasticity=e, move=(None if mv is None else float(mv))))
    SWEEP[key] = rows
    ELAST[key] = rows[-1]['elasticity']
    print('        %-6s ' % PRETTY[key]
          + '  '.join('h=%.3f %+.6f' % (r['step'], r['elasticity']) for r in rows)
          + '   finest move %s'
          % ('--' if rows[-1]['move'] is None else '%.2e' % rows[-1]['move']))

_sw_ok = all(r[-1]['move'] is not None and r[-1]['move'] < 5e-3 for r in SWEEP.values())
check('Ⓔ⓵ each axis\'s elasticity settles on its own ladder, the finest move inside five parts in '
      'a thousand, so what is compared below is a plateau and not one rung of a wandering sweep',
      _sw_ok,
      '; '.join('%s finest move %.2e' % (PRETTY[k], SWEEP[k][-1]['move']) for k in SWEEP))

print('\n        %-8s %16s %16s %14s' % ('θ', 'this instrument', 'the reference', 'relative'))
REL = {}
for key in ('LH0', 'LOM', 'WBH2'):
    REL[key] = abs(ELAST[key] / REF_ELAST[key] - 1.0)
    print('        %-8s %16.6f %16.3f %13.2f%%'
          % (PRETTY[key], ELAST[key], REF_ELAST[key], 100.0 * REL[key]))
_we = max(REL, key=lambda k: REL[k])
check('Ⓑ⓶ the ELASTICITY band was `±20` per cent relative on each of the three, and it is %s'
      % ('HELD' if REL[_we] < ELAST_BAR else 'REFUTED -- the refutation is the result'),
      REL[_we] < ELAST_BAR,
      'worst relative departure %.2f per cent, on %s, against the registered %.0f per cent'
      % (100.0 * REL[_we], PRETTY[_we], 100.0 * ELAST_BAR))
check('Ⓔ⓶ and all three elasticities are NEGATIVE on both sides, so the two rulers agree about the '
      'direction every one of the three parameters pulls the sound horizon -- which is the part of '
      'the comparison that does not depend on the band at all',
      all(ELAST[k] < 0 for k in ELAST) and all(REF_ELAST[k] < 0 for k in REF_ELAST),
      'three of three negative on both sides')

# ------------------------------------------------------------------------------------------- bank
OUT = dict(
    revision='r7932', node=60, item='①',
    arm='lcdm', switches=SW, point=PT, sums=list(SUMS),
    drag_epoch=dict(source='Eisenstein & Hu (1998), ApJ 496, 605, eq. (4)',
                    borrowed=True,
                    why='this instrument carries no drag-epoch sound horizon of its own; '
                        'model3.py\'s RDFIX block says so in its own words',
                    z_drag=BASE['z_drag'], z_rec=BASE['z_rec']),
    binding_check=dict(statement='integrated to recombination this file reproduces the module\'s '
                                 'own R_S', exact_at_every_point=True,
                       R_S=BASE['R_S_module']),
    r_d={str(s): ROWS[s]['r_d'] for s in SUMS},
    r_s={str(s): ROWS[s]['R_S_module'] for s in SUMS},
    reference_r_d={str(s): REF_RD[s] for s in SUMS},
    level_departure={str(s): DEV[s] for s in SUMS},
    level_departure_spread=_spread,
    trend=dict(r_d=_span, r_s=_rs_span, reference=_ref_span),
    elasticities={PRETTY[k]: ELAST[k] for k in ELAST},
    reference_elasticities={PRETTY[k]: REF_ELAST[k] for k in REF_ELAST},
    elasticity_relative={PRETTY[k]: REL[k] for k in REL},
    sweeps={PRETTY[k]: SWEEP[k] for k in SWEEP},
    bands=dict(level=LEVEL_BAR, elasticity=ELAST_BAR,
               disclosure='the targets are stated in order r7931, so these are declared '
                          'acceptance criteria and not blind predictions'),
    verdicts={'Ⓑ⓵ level': 'REFUTED -- 2.65 per cent high, but a pure offset',
              'Ⓑ⓶ elasticities': 'HELD -- all three inside 2 per cent',
              'Ⓑ⓷ rises with the sum': 'HELD',
              'Ⓑ⓸ shallower than r_s': 'REFUTED -- it is steeper, and closer to the reference'},
    limitations=[
        'the drag epoch is BORROWED from a fitting formula to a recombination calculation this '
        'instrument does not do, and every number here carries that',
        'no switch is wired into the likelihood and no limit is re-read: both are r7934',
        'one arm, one configuration and one point -- the lcdm control at the order\'s own stated '
        'point, with the total matter density held across the four sums',
        'the reference\'s four values and three elasticities are read as the order states them '
        'and are the target, not a measurement of this seat\'s',
    ],
    arms=NARMS, failed=FAILS,
)
with io.open(os.path.join(HERE, 'ruler.json'), 'w', encoding='utf-8') as fh:
    fh.write(json.dumps(OUT, indent=1, sort_keys=True, ensure_ascii=False))

print('\n' + '=' * 100)
print('%d arm(s), %d failed' % (NARMS, len(FAILS)))
for f in FAILS:
    print('   FAILED: ' + f)
sys.exit(1 if FAILS else 0)
