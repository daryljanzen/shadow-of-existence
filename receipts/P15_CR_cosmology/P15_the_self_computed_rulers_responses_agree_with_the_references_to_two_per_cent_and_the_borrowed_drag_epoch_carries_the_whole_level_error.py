# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE SELF-COMPUTED RULER's RESPONSES AGREE WITH THE REFERENCE's TO TWO PER CENT, AND THE
BORROWED DRAG EPOCH CARRIES THE WHOLE LEVEL ERROR AS A PURE OFFSET.

COMPUTES: nothing physical, and it pins no model parameter.  The ruler was integrated elsewhere, on
the instrument's own background, one process per point; what is re-derived here is the provenance of
the endpoint, the arithmetic of the comparison, and a set of identities over one committed record.
⛭ ** IT READS ONLY TRACKED BYTES. **
** IT PINS AS RESULTS: ** that the integral IS the instrument's own, because integrated to
recombination instead of to the drag epoch it reproduces the module's own sound horizon
`143.493299598` Mpc exactly at every point; that the drag epoch is BORROWED from a fitting formula
to a recombination calculation this instrument does not do, and that the instrument's own source
says it carries none; that the ruler's three elasticities `-0.528779`, `-0.264391` and `-0.131345`
agree with the reference's in sign and to `1.88`, `1.69` and `1.82` per cent, inside a band
registered at twenty; and that the sum trend `0.525725` per cent over `0.30` eV agrees with the
reference's `0.530739` to about one per cent of itself, monotonically over four nodes.
⛔ ** AND THE TWO REGISTERED CALLS THAT FAILED ARE THE RESULT: ** the LEVEL is `2.65` per cent above
the reference against a band of two — but it is the SAME `2.65` per cent at all four sums, a spread
of `5.12e-05`, so it is a pure offset carrying no sum dependence; and it is the ENDPOINT that
carries it, since this instrument's own recombination ruler sits `1.5875` per cent from the
reference's drag ruler where its own drag ruler sits `2.6536` per cent from it.  The second: the
drag trend was registered as SHALLOWER than the recombination ruler's and is STEEPER, so the
interval between the two epochs carries more of the sum's response and not less — and the steeper
one is the closer to the reference.
⚠ ** AND WHAT IS NOT CLAIMED: ** no switch is wired into any likelihood and no limit is re-read;
one arm, one configuration and one point, with the total matter density held across the four sums;
and the reference's four values and three elasticities are read as the order states them, so they
are the target and not a measurement of this line's.

    python3 <this file>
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
R7842 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R7932 = glob.glob(os.path.join(BW, 'r7932_60_*'))[0]
SUMS = ('0.0', '0.06', '0.15', '0.3')

ARMS, FAILS = [], []


def arm(name, ok, got=None):
    ARMS.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return ok


print(__doc__)
print('=' * 100)

R = json.loads(io.open(os.path.join(R7932, 'ruler.json'), encoding='utf-8').read())
RD = {k: float(v) for k, v in R['r_d'].items()}
RS = {k: float(v) for k, v in R['r_s'].items()}
REF = {k: float(v) for k, v in R['reference_r_d'].items()}
EL = {k: float(v) for k, v in R['elasticities'].items()}
REL = {k: float(v) for k, v in R['elasticity_relative'].items()}
REFEL = {k: float(v) for k, v in R['reference_elasticities'].items()}

# ------------------------------------------------------------------------------------- Ⓔ
print('\nⒺ  THE ENDPOINT IS BORROWED, AND THE INSTRUMENT\'S OWN SOURCE IS WHAT SAYS SO')
#: ⛭ READ OFF THE PARSE TREE, not off a sentence: the instrument's BAO term takes its ruler either
#:   from a minimisation or from a number the CALLER supplies, and in neither branch does it derive
#:   a drag epoch.  That is the fact the borrowed formula stands in for.
_tree = ast.parse(io.open(os.path.join(R7842, 'model3.py'), encoding='utf-8').read())
_cls = [n for n in ast.walk(_tree) if isinstance(n, ast.ClassDef) and n.name == 'Model3']
_fn = [n for n in ast.walk(_cls[0]) if isinstance(n, ast.FunctionDef) and n.name == 'bao_direct']
_names = {n.attr for n in ast.walk(_fn[0]) if isinstance(n, ast.Attribute)}
arm('Ⓔ⓵ the instrument\'s BAO term reads its ruler from its own RDFIX attribute or from a bounded '
    'minimisation, and nothing in that function derives an epoch of any kind -- so a drag epoch is '
    'something it does not have, read off the parse tree rather than off a comment',
    _fn and 'RDFIX' in _names and 'RD_BOUNDS' in _names
    and not any('drag' in a.lower() for a in _names),
    'bao_direct reads %s' % ', '.join(sorted(a for a in _names if a.isupper() or '_' in a))[:70])
_de = R['drag_epoch']
arm('Ⓔ⓶ so the epoch is BORROWED and the record says whose it is, with the paper and the equation '
    'named, and flags itself as borrowed rather than presenting it as the instrument\'s own',
    bool(_de['borrowed']) and 'Eisenstein' in _de['source'] and 'eq. (4)' in _de['source']
    and 'no drag-epoch sound horizon' in _de['why'],
    _de['source'])
arm('Ⓔ⓷ and the borrowed epoch is 1021.177885, LATER than this instrument\'s recombination, which '
    'is the direction that makes the drag ruler the longer of the two and is what the formula has '
    'to give if it is being read right -- the drag ruler exceeds the recombination one at every sum',
    abs(float(_de['z_drag']) - 1021.177885) <= 5e-6
    and float(_de['z_drag']) < float(_de['z_rec'])
    and all(RD[s] > RS[s] for s in SUMS),
    'z_drag %.6f against z_* %.1f, and r_d exceeds r_s by %.6f Mpc at the control\'s sum'
    % (float(_de['z_drag']), float(_de['z_rec']), RD['0.06'] - RS['0.06']))
arm('Ⓔ⓸ and the recombination redshift it is later than is a LITERAL of this instrument\'s, 1089.9 '
    'on both arms -- not a solved epoch, which is the other half of why a drag epoch has to be '
    'borrowed rather than derived',
    abs(float(_de['z_rec']) - 1089.9) <= 5e-3,
    'z_* = %.1f' % float(_de['z_rec']))

# ------------------------------------------------------------------------------------- Ⓖ
print('\nⒼ  THE BINDING CHECK -- WITHOUT WHICH NOTHING BELOW IS ABOUT THIS INSTRUMENT')
_bc = R['binding_check']
arm('Ⓖ⓵ integrated to recombination instead of to the drag epoch, the same integral reproduces the '
    'instrument\'s OWN module-level sound horizon 143.493299598 Mpc EXACTLY at every point -- so '
    'the ruler is the instrument\'s with one endpoint moved and not a second ruler wearing its name',
    bool(_bc['exact_at_every_point'])
    and abs(float(_bc['R_S']) - 143.493299598) <= 5e-9
    and abs(float(_bc['R_S']) - RS['0.06']) == 0.0,
    '%.9f Mpc, and the four sums carry it as their own r_s' % float(_bc['R_S']))

# ------------------------------------------------------------------------------------- Ⓛ
print('\nⓁ  THE LEVEL: REFUTED, AND THE REFUTATION LOCALISES ITSELF')
DEV = {s: abs(RD[s] / REF[s] - 1.0) for s in SUMS}
for s in SUMS:
    print('        Σ = %-5s r_d = %16.9f   the reference %9.3f   %+8.4f per cent'
          % (s, RD[s], REF[s], 100.0 * (RD[s] / REF[s] - 1.0)))
arm('Ⓛ⓵ the level sits 2.6536 per cent above the reference at the control\'s own sum, outside the '
    'two per cent the registration set -- so that call is REFUTED and the refutation is the result',
    abs(100.0 * DEV['0.06'] - 2.6536) <= 5e-5
    and DEV['0.06'] > float(R['bands']['level']),
    '%.4f per cent against a band of %.0f' % (100.0 * DEV['0.06'],
                                              100.0 * float(R['bands']['level'])))
arm('Ⓛ⓶ but it is the SAME departure at all four sums -- 2.6493 at the top against 2.6545 at zero, '
    'a spread of 5.12e-05 -- so the error is a pure OFFSET and carries no sum dependence, which is '
    'what makes it separable from everything the ruler is for',
    abs(100.0 * DEV['0.3'] - 2.6493) <= 5e-5 and abs(100.0 * DEV['0.0'] - 2.6545) <= 5e-5
    and abs(float(R['level_departure_spread']) - 5.12e-05) <= 5e-8,
    'spread %.2e over the four sums' % float(R['level_departure_spread']))
_a = abs(RS['0.06'] / REF['0.06'] - 1.0)
arm('Ⓛ⓷ and the ENDPOINT carries it, not the integrand: this instrument\'s own recombination ruler '
    'sits 1.5875 per cent from the reference\'s DRAG ruler where its own drag ruler sits 2.6536 '
    'per cent from it, so moving the endpoint is what overshoots',
    abs(100.0 * _a - 1.5875) <= 5e-5 and _a < DEV['0.06'],
    'r_s %.4f per cent away against r_d\'s %.4f per cent' % (100.0 * _a, 100.0 * DEV['0.06']))

# ------------------------------------------------------------------------------------- Ⓣ
print('\nⓉ  THE RESPONSES: THE SUM TREND AND THE THREE ELASTICITIES')
T = {k: float(v) for k, v in R['trend'].items()}
arm('Ⓣ⓵ the ruler RISES with the sum, 0.525725 per cent over 0.30 eV against the reference\'s '
    '0.530739, which is agreement to about one per cent of the trend itself',
    abs(100.0 * T['r_d'] - 0.525725) <= 5e-6 and abs(100.0 * T['reference'] - 0.530739) <= 5e-6
    and T['r_d'] > 0
    and abs(100.0 * abs(T['r_d'] / T['reference'] - 1.0) - 0.9448) <= 5e-5,
    '%.6f against %.6f per cent, a relative %.4f per cent'
    % (100.0 * T['r_d'], 100.0 * T['reference'],
       100.0 * abs(T['r_d'] / T['reference'] - 1.0)))
arm('Ⓣ⓶ and it is monotone across all four nodes -- 0.00, 0.06, 0.15 and 0.30 eV -- so the trend '
    'is a trend and not two nodes with two others between them',
    all(RD[SUMS[i + 1]] > RD[SUMS[i]] for i in range(len(SUMS) - 1))
    and len(SUMS) == 4 and min(float(x) for x in SUMS) == 0.0
    and abs(max(float(x) for x in SUMS) - 0.30) <= 5e-4,
    'four nodes to %.2f eV, strictly increasing' % max(float(x) for x in SUMS))
arm('Ⓣ⓷ the drag trend is STEEPER than this instrument\'s own recombination trend 0.516183, not '
    'shallower -- so that registered call is REFUTED, the interval between the two epochs carries '
    'MORE of the sum\'s response, and the steeper one is the closer to the reference',
    abs(100.0 * T['r_s'] - 0.516183) <= 5e-6 and T['r_d'] > T['r_s']
    and abs(T['r_d'] - T['reference']) < abs(T['r_s'] - T['reference']),
    '%.6f against %.6f per cent' % (100.0 * T['r_d'], 100.0 * T['r_s']))

for k in ('H0', 'Ω_m', 'ω_b'):
    print('        %-6s %12.6f   the reference %8.3f   %6.2f per cent'
          % (k, EL[k], REFEL[k], 100.0 * REL[k]))
arm('Ⓣ⓸ the expansion rate\'s elasticity is -0.528779 against the reference\'s -0.519, 1.88 per '
    'cent -- the worst of the three and still an order inside the band registered at twenty',
    abs(EL['H0'] + 0.528779) <= 5e-7 and abs(100.0 * REL['H0'] - 1.88) <= 5e-3
    and REL['H0'] == max(REL.values()),
    '%.6f, %.2f per cent' % (EL['H0'], 100.0 * REL['H0']))
arm('Ⓣ⓹ the matter density\'s is -0.264391 against -0.260, 1.69 per cent',
    abs(EL['Ω_m'] + 0.264391) <= 5e-7 and abs(100.0 * REL['Ω_m'] - 1.69) <= 5e-3,
    '%.6f, %.2f per cent' % (EL['Ω_m'], 100.0 * REL['Ω_m']))
arm('Ⓣ⓺ and the baryon density\'s is -0.131345 against -0.129, 1.82 per cent -- so the band HOLDS '
    'on all three, and holds by an order of magnitude rather than narrowly',
    abs(EL['ω_b'] + 0.131345) <= 5e-7 and abs(100.0 * REL['ω_b'] - 1.82) <= 5e-3
    and max(REL.values()) < float(R['bands']['elasticity']) / 10.0,
    '%.6f, %.2f per cent; worst of three %.2f against a band of %.0f'
    % (EL['ω_b'], 100.0 * REL['ω_b'], 100.0 * max(REL.values()),
       100.0 * float(R['bands']['elasticity'])))
arm('Ⓣ⓻ and every elasticity is negative on both sides, so the two rulers agree about the '
    'direction each of the three parameters pulls the sound horizon -- the part of the comparison '
    'that does not depend on any band',
    all(EL[k] < 0 for k in EL) and all(REFEL[k] < 0 for k in REFEL),
    'three of three negative on both sides')
_sw = R['sweeps']
arm('Ⓣ⓼ and each elasticity settled on its OWN ladder before it was compared, the finest move '
    'inside two parts in a hundred thousand on all three, so none is one rung of a wandering sweep',
    all(len(_sw[k]) >= 3 and float(_sw[k][-1]['move']) < 2e-5 for k in _sw)
    and all(float(_sw[k][-1]['move']) < float(_sw[k][-2]['move']) for k in _sw),
    '; '.join('%s %.2e' % (k, float(_sw[k][-1]['move'])) for k in sorted(_sw)))

# ------------------------------------------------------------------------------------- Ⓓ
print('\nⒹ  WHAT THIS RECEIPT DOES NOT HOLD')
_lim = R['limitations']
arm('Ⓓ⓵ the record carries its own limitations in its own words, and the two that bound every '
    'figure above are among them: the epoch is borrowed, and no switch is wired and no limit '
    're-read',
    len(_lim) >= 4 and any('BORROWED' in s for s in _lim)
    and any('no limit is re-read' in s for s in _lim)
    and any('one arm, one configuration and one point' in s for s in _lim),
    '%d limitation(s) carried' % len(_lim))
arm('Ⓓ⓶ and the verdicts are in the record -- two refuted, two held -- rather than left for a '
    'reader to infer, with the band disclosed as a declared acceptance criterion because the '
    'targets were stated in the order itself and not discovered here',
    sum(1 for v in R['verdicts'].values() if v.startswith('REFUTED')) == 2
    and sum(1 for v in R['verdicts'].values() if v.startswith('HELD')) == 2
    and 'not blind predictions' in R['bands']['disclosure'],
    '; '.join('%s %s' % (k.split()[0], v.split(' --')[0]) for k, v in sorted(R['verdicts'].items())))
arm('Ⓓ⓷ and nothing here re-derives the reference\'s ruler: its four values and three elasticities '
    'are carried as the target they are, and the record names them as such',
    len(REF) == 4 and len(REFEL) == 3
    and any('read as the order states them' in s for s in _lim),
    'four values and three elasticities, as the order states them')

print('\n' + '=' * 100)
print('%d arm(s), %d failed' % (len(ARMS), len(FAILS)))
for f in FAILS:
    print('   FAILED: ' + f)
sys.exit(1 if FAILS else 0)
