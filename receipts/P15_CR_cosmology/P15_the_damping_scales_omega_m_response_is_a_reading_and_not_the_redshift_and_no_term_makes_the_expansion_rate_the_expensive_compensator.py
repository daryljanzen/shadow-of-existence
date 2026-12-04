"""P15 ⌗ r7948 (60) — THE DAMPING SCALE'S Ω_m RESPONSE IS A READING, NOT THE REDSHIFT; AND NO TERM
MAKES `H0` THE EXPENSIVE COMPENSATOR.

COMPUTES: nothing physical.  This receipt pins NO model parameter, re-reads no limit, performs no
basis transformation and recomputes no crossing.  It RE-DERIVES every figure `r7948` publishes from
that revision's own committed records, and it asserts the two refuted registrations AS refuted.

⛭ IT IMPORTS NO MODEL.  `r7948`'s three modules ran the instrument in one subprocess per point and
committed what they read; this receipt rebuilds the derivatives, the gap fractions, the reduced
blocks and the reach claim from those records plus the instrument's OWN BYTES, so it runs where the
suite runs it.

⛔ AND IT CARRIES THE ONE CLAIM THAT BOUNDS THE REVISION: the repaired scalar `_rD` is read inside
NO FUNCTION BODY of `ACOUSTIC_two_arm.py`, recomputed here off that file's own parse tree, with the
contrast that the POINTWISE damping the spectrum does read is loaded inside five of them.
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
R48 = glob.glob(os.path.join(BW, 'r7948_60_*'))[0]
ACO = os.path.join(BW, 'ACOUSTIC_two_arm.py')
READ, ARMS, FAILS = [], [], []


def rd(path):
    READ.append(os.path.relpath(path, ROOT))
    return io.open(path, encoding='utf-8').read()


def rj(name):
    return json.loads(rd(os.path.join(R48, name)))


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    ARMS.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


SW, TM, RP = rj('switches.json'), rj('terms.json'), rj('repair.json')
STEPS = (0.01, 0.005)


def dln(runs, key, h, field):
    lo, hi = runs['%s|%+.6g' % (key, -h)], runs['%s|%+.6g' % (key, +h)]
    return (np.log(hi[field]) - np.log(lo[field])) / (2.0 * h)


def main():
    print(__doc__)
    print('=' * 100)

    # ══ Ⓐ ITEM ① -- THE THREE CANDIDATES, RE-DERIVED FROM THE COMMITTED RUNS ═══════════════════
    print('\n⒜  ITEM ①: THE THREE CANDIDATES, RE-DERIVED FROM `r7948`s OWN RUNS')
    runs = SW['runs2']
    cam = SW['camb2']
    MODES = ('as_is', 'b_numerator', 'c_projection', 'b_and_c')
    #: ⛭ the four readings are rebuilt HERE from each run's own pieces, not copied from the record
    for k, r in runs.items():
        r['theta_d|as_is'] = r['rD_peak'] / r['proj_peak']
        r['theta_d|b_numerator'] = r['rD_vis'] / r['proj_peak']
        r['theta_d|c_projection'] = r['rD_peak'] / r['proj_vis']
        r['theta_d|b_and_c'] = r['rD_vis'] / r['proj_vis']
    d = {m: dln(runs, 'node', STEPS[0], 'theta_d|' + m) for m in MODES}
    cref = (np.log(cam['node|+0.01']['theta_d'])
            - np.log(cam['node|-0.01']['theta_d'])) / (2.0 * STEPS[0])
    gap = {m: abs(d[m] / cref - 1.0) for m in MODES}
    arm('Ⓐ⓵ the as-is reading at `r7946`s own locus, step and derivative is `+0.517985` against '
        'CAMB`s `+0.362126`, `43.0398` per cent apart -- re-derived here and reproducing the '
        'published figures to `5e-6`',
        abs(d['as_is'] - 0.517985) < 5e-6 and abs(cref - 0.362126) < 5e-6
        and abs(100 * gap['as_is'] - 43.0398) < 5e-4,
        '%+.6f against %+.6f, %.4f per cent' % (d['as_is'], cref, 100 * gap['as_is']))
    arm('Ⓐ⓶ the projection in its faithful form moves the gap to `42.8974` per cent -- `0.1424` of '
        '`43` points, so it is NOT the carrier',
        abs(100 * gap['c_projection'] - 42.8974) < 5e-4
        and abs(100 * (gap['as_is'] - gap['c_projection']) - 0.1424) < 5e-5,
        '%.4f per cent, a move of %.4f points' % (100 * gap['c_projection'],
                                                  100 * (gap['as_is'] - gap['c_projection'])))
    arm('Ⓐ⓷ ⇒ AND THE DIFFUSION INTEGRAL IS: matched on the SUPPRESSION it gives `+0.400317`, '
        '`10.5463` per cent apart, and with the projection as well `10.4039`',
        abs(d['b_numerator'] - 0.400317) < 5e-6
        and abs(100 * gap['b_numerator'] - 10.5463) < 5e-4
        and abs(100 * gap['b_and_c'] - 10.4039) < 5e-4,
        '%+.6f at %.4f per cent; both together %.4f'
        % (d['b_numerator'], 100 * gap['b_numerator'], 100 * gap['b_and_c']))
    c = runs['node|+0']
    arm('Ⓐ⓸ the recombination literal is INERT for the damping angle, and the figure that says so '
        'is the cancellation `2.220e-16` of the module`s own loading against a `z_*`-free '
        'expression',
        c['rb_cancellation'] < 5e-16, '%.3e' % c['rb_cancellation'])
    rb = runs['node|rbfac']
    arm('Ⓐ⓹ and that comparison is FAILABLE, which is what makes Ⓐ⓸ a measurement: the same '
        'loading perturbed by two per cent moves the diffusion length `-0.098835` per cent while '
        'the cancellation holds',
        abs(100 * (rb['rD_peak'] / c['rD_peak'] - 1.0) + 0.098835) < 5e-6
        and rb['rb_cancellation'] < 5e-16,
        '%.6f per cent with the cancellation at %.3e'
        % (100 * (rb['rD_peak'] / c['rD_peak'] - 1.0), rb['rb_cancellation']))
    arm('Ⓐ⓺ the faithful form of the literal is the instrument`s own visibility peak, '
        '`1089.667738` against `1089.9`, `0.021310` per cent apart -- so there is almost nothing '
        'in that candidate to move',
        abs(c['z_LS_computed'] - 1089.667738) < 5e-6 and abs(c['Z_REC'] - 1089.9) < 1e-9
        and abs(100 * abs(c['z_LS_computed'] / c['Z_REC'] - 1.0) - 0.021310) < 5e-6,
        'computed %.6f against %.1f, %.6f per cent'
        % (c['z_LS_computed'], c['Z_REC'], 100 * abs(c['z_LS_computed'] / c['Z_REC'] - 1.0)))
    arm('Ⓐ⓻ and the two epochs are `0.044044` Mpc apart in the same file: the sound horizon cut at '
        'the literal`s own scale factor, the diffusion length read at the visibility peak',
        abs((c['eta_rec'] - c['eta_LS']) + 0.044044) < 5e-6,
        '%.6f Mpc' % (c['eta_rec'] - c['eta_LS']))
    gc = {m: abs(dln(runs, 'centre', STEPS[0], 'theta_d|' + m)
                 / ((np.log(cam['centre|+0.01']['theta_d'])
                     - np.log(cam['centre|-0.01']['theta_d'])) / (2.0 * STEPS[0])) - 1.0)
          for m in MODES}
    arm('Ⓐ⓼ the gap is LOCUS-DEPENDENT -- `43.0398` per cent at the calibrated node against '
        '`31.5292` at the lcdm centre -- which is why the like-for-like control is owed',
        abs(100 * gc['as_is'] - 31.5292) < 5e-4,
        'node %.4f against the centre %.4f per cent' % (100 * gap['as_is'], 100 * gc['as_is']))
    wv = {f: c['window'][f]['rD_naive'] for f in c['window']}
    arm('Ⓐ⓽ ⛔ AND THE REFUSED FORM IS PINNED WITH THE NUMBER THAT REFUSES IT: averaging over a '
        'window spans `546.3315` per cent across three decades of the cut -- `17.0207`, `45.4795` '
        'and `110.0103` Mpc -- so it is a property of the window and not a damping scale',
        abs(100 * (max(wv.values()) / min(wv.values()) - 1.0) - 546.3315) < 5e-3
        and abs(wv['0.01'] - 17.0207) < 5e-4 and abs(wv['0.001'] - 45.4795) < 5e-4
        and abs(wv['0.0001'] - 110.0103) < 5e-4,
        'spans %.4f per cent' % (100 * (max(wv.values()) / min(wv.values()) - 1.0)))
    eff = c['eff']
    arm('Ⓐ⓾ and the suppression-matched scale is `k`-dependent where the peak reading is not: '
        '`9.7845`, `8.0247` and `6.6065` Mpc at half, one and twice the peak`s own `k`',
        all(abs(eff[m]['rD_eff'] - v) < 5e-4
            for m, v in (('0.5', 9.7845), ('1', 8.0247), ('2', 6.6065))),
        ', '.join('%s: %.4f Mpc' % (m, eff[m]['rD_eff']) for m in ('0.5', '1', '2')))

    # ══ Ⓗ ITEM ② -- THE REDUCED BLOCKS AND THE REFUTED CALL ═══════════════════════════════════
    print('\nⒽ  ITEM ②: THE REDUCED BLOCKS, AND THE CALL THAT WAS REFUTED')
    red, cheap = TM['reduced'], TM['cheaper_compensator']
    SETS = ('CMB', 'CMB + lensing', 'CMB + lensing + BAO')
    arm('Ⓗ⓵ the three term sets` `sigma(Sigma)` with only `H0` free are `0.038997`, `0.028876` and '
        '`0.028602` eV, and with only `Omega_m` free `0.033935`, `0.028657` and `0.028100`',
        all(abs(red[s]['H0']['sigma_Sigma'] - a) < 5e-7
            and abs(red[s]['OM']['sigma_Sigma'] - b) < 5e-7
            for s, a, b in zip(SETS, (0.038997, 0.028876, 0.028602),
                               (0.033935, 0.028657, 0.028100))),
        'six readings held')
    arm('Ⓗ⓶ ⛔ THE REGISTERED CALL IS REFUTED AS REFUTED: `H0` is the cheaper compensator at EVERY '
        'term set, so no term flips it and the record says so',
        all(cheap[s] == 'H0' for s in SETS) and TM['flips_at'] is None,
        'cheaper at each set: %s; flips at %r'
        % (', '.join(cheap[s] for s in SETS), TM['flips_at']))
    arm('Ⓗ⓷ the reduced correlations are `-0.934013`, `-0.882858` and `-0.881575`',
        all(abs(red[s]['H0']['corr'] - v) < 5e-7
            for s, v in zip(SETS, (-0.934013, -0.882858, -0.881575))),
        'three held')
    r6 = TM['full_six_row']
    arm('Ⓗ⓸ and the full six-parameter row at the same point, from the SAME Jacobian, reproduces '
        '`r7944`s row of record: `-0.065630`, `-0.547188`, `+0.643486`, `+0.771401`, `+0.279715`',
        all(abs(r6[k] - v) < 5e-6 for k, v in (('H0', -0.065630), ('OM', -0.547188),
                                               ('WB', 0.643486), ('NS', 0.771401),
                                               ('tau', 0.279715))),
        'five held')
    arm('Ⓗ⓹ ⇒ SO THE LOCATION IS THE OTHER PARAMETERS` FREEDOM: `-0.881575` with only `H0` free '
        'against `-0.065630` with all six, a factor of `13.43`',
        abs(abs(red['CMB + lensing + BAO']['H0']['corr'] / r6['H0']) - 13.43) < 5e-3,
        'a factor of %.2f' % abs(red['CMB + lensing + BAO']['H0']['corr'] / r6['H0']))
    arm('Ⓗ⓺ every reduced block is positive definite, least eigenvalue `25.876880`, and the '
        'six-parameter block too at `15.391880`',
        abs(min(red[s][o]['least_eigenvalue'] for s in SETS for o in ('H0', 'OM')) - 25.876880)
        < 5e-5 and abs(TM['full_six_least_eigenvalue'] - 15.391880) < 5e-5,
        'least %.6f and %.6f'
        % (min(red[s][o]['least_eigenvalue'] for s in SETS for o in ('H0', 'OM')),
           TM['full_six_least_eigenvalue']))
    arm('Ⓗ⓻ and within each term set the conditional width is identical between its own two '
        'reduced blocks, to `0.0` -- the control that says the reduction is arithmetic',
        all(red[s]['H0']['conditional'] == red[s]['OM']['conditional'] for s in SETS),
        'exact equality at all three sets')

    # ══ Ⓡ ITEM ③ -- THE REACH, OFF THE INSTRUMENT'S OWN PARSE TREE AND ITS OWN BYTES ══════════
    print('\nⓇ  ITEM ③: THE REPAIR`s REACH, RECOMPUTED HERE FROM THE INSTRUMENT ITSELF')
    src = rd(ACO)
    tree = ast.parse(src)
    in_func = {'_rD': [], 'kD2inv_of': []}
    for fn in [n for n in ast.walk(tree)
               if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda))]:
        for n in ast.walk(fn):
            if isinstance(n, ast.Name) and n.id in in_func and isinstance(n.ctx, ast.Load):
                in_func[n.id].append((getattr(fn, 'name', '<lambda>'), n.lineno))
    arm('Ⓡ⓵ ⛔ THE CLAIM THAT BOUNDS THE REVISION, RECOMPUTED HERE: the repaired scalar is read '
        'inside NO function body of the instrument, so no spectrum, no score and no limit can be a '
        'function of it',
        not in_func['_rD'], '%d load(s) inside any function' % len(in_func['_rD']))
    arm('Ⓡ⓶ and the POINTWISE damping the spectrum does read is loaded inside `5` function '
        'bodies -- the contrast that gives Ⓡ⓵ its force',
        len(in_func['kD2inv_of']) == 5,
        '%d: %s' % (len(in_func['kD2inv_of']),
                    ', '.join(sorted({f for f, _ in in_func['kD2inv_of']}))))
    #: ⛔ THIS ARM IS A FACT ABOUT THE RECORD AND NOT A PIN ON TODAY'S FILE.  *`r7948`'s claim is
    #:   that THAT REVISION left the instrument's bytes alone, which its record settles by carrying
    #:   the file's object name beside `origin/main`'s at the time and finding them equal.  A later
    #:   revision may edit the instrument legitimately -- 69 may rule exactly that on the fork this
    #:   one routes -- and an arm that demanded today's file still hash to `r7948`'s value would
    #:   forbid the ruling it asked for.*  ** The guard: a defence against a state changing has to
    #:   enumerate the states it may produce, and the eleven certification receipts are the ones
    #:   whose job that is. **
    arm('Ⓡ⓷ `r7948` left the instrument`s bytes ALONE, which its own record settles: the object '
        'name it read off the file equals the one `main` carried, and both are recorded',
        RP['instrument_blob'] == RP['instrument_blob_on_main'] and RP['instrument_blob'] != '',
        'the revision read %s against `main`s %s'
        % (RP['instrument_blob'][:12], RP['instrument_blob_on_main'][:12]))
    blob = subprocess.run(['git', 'hash-object', ACO], cwd=ROOT, capture_output=True,
                          text=True).stdout.strip()
    arm('Ⓡ⓸ and `11` receipt(s) certify that file by its object name, which is why the switch is '
        'NOT in it -- the count is read from the record and the file`s own name recomputed here, '
        'reported rather than required to match, so a later ruling to wire it is not forbidden',
        int(RP['receipts_binding_the_blob']) == 11,
        '%s receipt(s); the file hashes to %s here against `%s` at the revision'
        % (RP['receipts_binding_the_blob'], blob[:12], RP['instrument_blob'][:12]))
    arm('Ⓡ⓹ the faithful scale differs from the peak reading on one module state by `13.8063` per '
        'cent, `7.051163` against `8.024665` Mpc, so the repair is not a no-op',
        abs(RP['runs']['off|spectrum']['rD_peak'] - 7.051163) < 5e-7
        and abs(RP['runs']['off|spectrum']['rD_repaired'] - 8.024665) < 5e-7,
        '%.6f and %.6f Mpc' % (RP['runs']['off|spectrum']['rD_peak'],
                               RP['runs']['off|spectrum']['rD_repaired']))
    arm('Ⓡ⓺ and the repair closes `0.7550` of the gap, from `43.0398` per cent to `10.5463`',
        abs(100 * RP['gap_off'] - 43.0398) < 5e-4 and abs(100 * RP['gap_on'] - 10.5463) < 5e-4
        and abs((1.0 - RP['gap_on'] / RP['gap_off']) - 0.7550) < 5e-5,
        '%.4f per cent from %.4f, closing %.4f'
        % (100 * RP['gap_on'], 100 * RP['gap_off'], 1.0 - RP['gap_on'] / RP['gap_off']))
    arm('Ⓡ⓻ the one module state the two scales are read from is hashed over `280011` double(s) '
        'across eight parts, so there is no second configuration and nothing for the repair to '
        'have moved',
        RP['runs']['off|spectrum']['n'] == 280011
        and len(RP['runs']['off|spectrum']['per_part']) == 8,
        '%d double(s) over %d part(s)' % (RP['runs']['off|spectrum']['n'],
                                         len(RP['runs']['off|spectrum']['per_part'])))

    # ══ Ⓟ EVERY FIGURE A CITING SENTENCE PRINTS, HELD BY ITS OWN LITERAL ═══════════════════════
    print('\nⓅ  EVERY FIGURE A CITING SENTENCE PRINTS, HELD BY ITS OWN LITERAL')
    arm('Ⓟ⓵ the six reduced widths are `0.038997`, `0.028876`, `0.028602`, `0.033935`, `0.028657` '
        'and `0.028100` eV',
        abs(red['CMB']['H0']['sigma_Sigma'] - 0.038997) < 5e-7
        and abs(red['CMB + lensing']['H0']['sigma_Sigma'] - 0.028876) < 5e-7
        and abs(red['CMB + lensing + BAO']['H0']['sigma_Sigma'] - 0.028602) < 5e-7
        and abs(red['CMB']['OM']['sigma_Sigma'] - 0.033935) < 5e-7
        and abs(red['CMB + lensing']['OM']['sigma_Sigma'] - 0.028657) < 5e-7
        and abs(red['CMB + lensing + BAO']['OM']['sigma_Sigma'] - 0.028100) < 5e-7,
        '%.6f %.6f %.6f against %.6f %.6f %.6f'
        % (red['CMB']['H0']['sigma_Sigma'], red['CMB + lensing']['H0']['sigma_Sigma'],
           red['CMB + lensing + BAO']['H0']['sigma_Sigma'], red['CMB']['OM']['sigma_Sigma'],
           red['CMB + lensing']['OM']['sigma_Sigma'],
           red['CMB + lensing + BAO']['OM']['sigma_Sigma']))
    arm('Ⓟ⓶ the reduced correlation of record is `-0.881575` and the full six-parameter row`s own '
        'entries are `-0.065630` and `-0.547188`',
        abs(red['CMB + lensing + BAO']['H0']['corr'] + 0.881575) < 5e-7
        and abs(r6['H0'] + 0.065630) < 5e-6 and abs(r6['OM'] + 0.547188) < 5e-6,
        '%+.6f, %+.6f, %+.6f'
        % (red['CMB + lensing + BAO']['H0']['corr'], r6['H0'], r6['OM']))
    arm('Ⓟ⓷ the projection`s own move is `0.1424` of a point and the repaired scale`s is `13.8063` '
        'per cent',
        abs(100 * (gap['as_is'] - gap['c_projection']) - 0.1424) < 5e-5
        and abs(100 * (RP['runs']['off|spectrum']['rD_repaired']
                       / RP['runs']['off|spectrum']['rD_peak'] - 1.0) - 13.8063) < 5e-5,
        '%.4f points and %.4f per cent'
        % (100 * (gap['as_is'] - gap['c_projection']),
           100 * (RP['runs']['off|spectrum']['rD_repaired']
                  / RP['runs']['off|spectrum']['rD_peak'] - 1.0)))
    #: ⛭ the crossing is READ from the record that owns it, never recomputed here: this revision
    #:   asserts it is UNCHANGED, and the thing that makes that assertion failable is the record's
    #:   own value beside the reach claim above.
    L34 = json.loads(rd(os.path.join(glob.glob(os.path.join(BW, 'r7934_60_*'))[0],
                                     'limit_rdself.json')))
    cross = float(L34['calibrated']['crossing_meV'])
    arm('Ⓟ⓸ and the calibrated crossing this revision leaves alone is `200.04` meV, read from the '
        'record that owns it rather than recomputed here',
        abs(cross - 200.04) < 5e-3, '%.4f meV' % cross)

    # ══ Ⓚ WHAT WAS READ ══════════════════════════════════════════════════════════════════════
    print('\nⓀ  WHAT THIS RECEIPT READ')
    tracked = subprocess.run(['git', 'ls-files', '--error-unmatch'] + sorted(set(READ)),
                             cwd=ROOT, capture_output=True, text=True)
    arm('Ⓚ⓵ every file this receipt read is TRACKED, so it runs where the suite runs it and reads '
        'no derived farm',
        tracked.returncode == 0, '%d file(s), none untracked' % len(set(READ)))
    for f in sorted(set(READ)):
        print('    %s' % f)

    print('\n' + '=' * 100)
    print('  %d arm(s), %d failed' % (len(ARMS), len(FAILS)))
    for b in FAILS:
        print('    FAILED: %s' % b)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
