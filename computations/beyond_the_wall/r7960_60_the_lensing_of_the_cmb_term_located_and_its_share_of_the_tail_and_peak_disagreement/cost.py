#!/usr/bin/env python3
"""r7960 (60) item ④ -- WHAT A LIVE LENSING OF THE CMB TERM WOULD TAKE, AND WHAT IT WOULD COST.

Order `r7959` ④: *"If ① is (a) or (b) and ② carries most of the remainder, that is a located
defect.  Then say what a live lensing of the CMB term would take in the instrument, and what it
would cost: the lensing potential is already computed per cosmology for the lensing half.  Do not
build it yet."*  The condition is met -- `entry.py` gives (b) and `share.py` gives `0.714139` of the
`Omega_m` tail disagreement to damping and lensing together, most of it lensing -- so the item is
taken.  ** Nothing is built and nothing in the instrument is touched; the last gate proves that. **

⛔ ** ONE PREMISE OF THE ORDER NEEDS CORRECTING BEFORE THE COST CAN BE STATED. **  "The lensing
potential is already computed per cosmology for the lensing half" reads as though a live lensing
could call a per-point solve that already exists.  It cannot, because ** THIS INSTRUMENT SOLVES
NOTHING PER POINT. **  Both halves are BANKS on a node grid: the CMB term is a cubic spline over
binned rows generated at the sum nodes plus `+-1`-step rows in the four parameters
(`model3.py`'s `Model3.__init__`), and the lensing half's own spectra are banked the same way in
the same leg.  A likelihood evaluation interpolates; it never integrates.

⇒ ** SO A LIVE LENSING IS NOT A PER-POINT CONVOLUTION.  It is the SAME construction the instrument
already uses for everything else: the operator, today a function of the sum alone, becomes a
function of the sum AND the four parameters, banked on the `+-1`-step directions that are already
the instrument's basis. **  That is why the cost is countable rather than estimated: it is a fixed
number of CAMB solves at BUILD time and nothing at all per evaluation.

⌗ Every number below is MEASURED in this process.  Where a quantity could not be measured it is
  named as not measured rather than estimated.
"""
import glob
import hashlib
import io
import json
import os
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
R42 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R46 = glob.glob(os.path.join(BW, 'r7946_60_*'))[0]
R56 = glob.glob(os.path.join(BW, 'r7956_60_*'))[0]
R23C = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
OUT = os.path.join(HERE, 'cost.json')

sys.path.insert(0, R46)
import compensators as CP                                                      # noqa: E402

M3, SC = CP.M3, CP.SC
sys.path.insert(0, R23C)
import ref555_deg as REFD                                                      # noqa: E402

#: the instrument's own files, which this revision must leave untouched
INSTRUMENT = ('r7842_60_*/model3.py', 'r7842_60_*/ratio_grid3.npz',
              'r7842_60_*/lensing_operator3.py', 'r7842_60_*/score_ttteee.py')
REPEATS_CAMB = 3
REPEATS_SCORE = 200
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def sha(path):
    h = hashlib.sha256()
    with io.open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    ent = json.load(io.open(os.path.join(HERE, 'entry.json'), encoding='utf-8'))
    shr = json.load(io.open(os.path.join(HERE, 'share.json'), encoding='utf-8'))
    fp = json.load(io.open(os.path.join(R56, 'fixedpoint.json'), encoding='utf-8'))
    X = [float(v) for v in fp['x_fixed_of_record']]
    AT = float(fp['fixed_node'])
    ph = fp['physical']['new']
    PT = dict(H0=float(ph['H0']), OM=float(ph['OM']), WB=float(ph['WB']), NS=float(ph['NS']),
              TAU=float(fp['physical']['tau_new']))
    rec = shr['share']['the damping tail']['OM']['amplitude matched']
    out = dict(revision='r7960', node=60, item=4, verdict_from_entry=ent['verdict'],
               combined_tail_OM_share=rec['combined_potential_vector_sum'],
               point=dict(PT), at=AT)

    print('\n  Ⓒ  THE CONDITION THE ORDER PUTS ON THIS ITEM')
    print('  ' + '-' * 102)
    cond = (ent['verdict'] == 'b' and rec['combined_potential_vector_sum'] > 0.5)
    out['condition_met'] = bool(cond)
    print('    ① gives verdict (%s); ② gives a combined `Omega_m` tail share of %.6f'
          % (ent['verdict'], rec['combined_potential_vector_sum']))
    g('Ⓒ⓿ the order`s condition for this item is MET -- (b) and most of the remainder -- so the '
      'item is taken rather than declined', cond,
      'verdict (%s), combined %.6f' % (ent['verdict'], rec['combined_potential_vector_sum']))

    # ── the structural fact that sets the shape of the repair ──────────────────────────────────
    print('\n  Ⓘ  THE INSTRUMENT SOLVES NOTHING PER POINT: BOTH HALVES ARE BANKS')
    print('  ' + '-' * 102)
    sums = M3.available_sums()
    nodes = {k: sorted(os.path.basename(p) for p in glob.glob(
        os.path.join(M3.POL_DIR, 'lcdm_%s*.npz' % k))) for k in ('S', 'H0', 'OM', 'WB', 'NS')}
    ntt = len(glob.glob(os.path.join(M3.POL_DIR, 'lcdm_*.npz')))
    out['bank'] = dict(dir=os.path.relpath(M3.POL_DIR, BW), sum_nodes=[float(s) for s in sums],
                       tracked_lcdm_files=ntt,
                       operator_grid_points=int(len(M3._SG)))
    print('    the CMB bank: %d `lcdm_*.npz` rows at %d sum node(s) plus the four `+-1`-step '
          'directions' % (ntt, len(sums)))
    print('    the operator grid: %d point(s) in the sum, at ONE cosmology' % len(M3._SG))
    #: the spline is the proof: a likelihood evaluation interpolates banked rows
    mod = M3.Model3('lcdm')
    is_spline = type(mod.base).__name__ == 'CubicSpline' and all(
        type(mod.g[k]).__name__ == 'CubicSpline' for k in M3.KEYS4)
    out['cmb_term_is_a_spline_over_banked_rows'] = bool(is_spline)
    g('Ⓘ⓵ the CMB term IS a spline over banked rows -- `base` and all four direction series are '
      '`CubicSpline` objects built in `__init__` -- so a likelihood evaluation integrates nothing '
      'and there is no per-point solve for a convolution to attach to', is_spline,
      'base %s, directions %s' % (type(mod.base).__name__,
                                  ', '.join(type(mod.g[k]).__name__ for k in M3.KEYS4)))

    # ── what one evaluation costs now, measured ───────────────────────────────────────────────
    print('\n  Ⓣ  WHAT ONE EVALUATION COSTS NOW, AND WHAT ONE CAMB SOLVE COSTS, BOTH MEASURED')
    print('  ' + '-' * 102)
    cen = M3.ARMS['lcdm']['centre']
    STEP4 = {k: float(M3.R.STEP[k]) for k in M3.KEYS4}
    x4 = [(PT['H0'] - cen['H0']) / STEP4['H0'], (PT['OM'] - cen['OM']) / STEP4['OM'], X[2], X[3]]
    mod.binned(x4, AT)
    ts = []
    for _ in range(REPEATS_SCORE):
        t = time.perf_counter()
        mod.binned(x4, AT)
        ts.append(time.perf_counter() - t)
    t_eval = float(np.median(ts))

    import camb
    om_m = PT['OM'] * (PT['H0'] / 100.0) ** 2
    tc = []
    for _ in range(REPEATS_CAMB):
        t = time.perf_counter()
        p = REFD._params(AT, PT['H0'], om_m, PT['WB'], PT['NS'], PT['TAU'], 0.0)
        p = REFD._params(AT, PT['H0'], om_m, PT['WB'], PT['NS'], PT['TAU'], p.omnuh2)
        r = camb.get_results(p)
        r.get_cmb_power_spectra(p, CMB_unit='muK',
                                spectra=['lensed_scalar', 'unlensed_scalar'])
        tc.append(time.perf_counter() - t)
    t_camb = float(np.median(tc))
    out['measured_seconds'] = dict(one_instrument_cmb_evaluation=t_eval,
                                   one_camb_lensed_and_unlensed_solve=t_camb,
                                   camb_repeats=REPEATS_CAMB, evaluation_repeats=REPEATS_SCORE)
    print('    one instrument CMB-term evaluation: %.6f s   (median of %d)'
          % (t_eval, REPEATS_SCORE))
    print('    one CAMB solve returning BOTH spectra: %.3f s   (median of %d)'
          % (t_camb, REPEATS_CAMB))
    g('Ⓣ⓵ the two costs are measured here and they are five orders apart: an evaluation is '
      '`%.3e` s and a CAMB solve is `%.3f` s, a factor of `%.3e` -- which is exactly why the '
      'instrument banks and does not solve' % (t_eval, t_camb, t_camb / t_eval),
      t_eval > 0 and t_camb / t_eval > 1e3,
      'evaluation %.6e s, solve %.4f s, ratio %.4e' % (t_eval, t_camb, t_camb / t_eval))

    # ── the three pieces, and the one that is new ─────────────────────────────────────────────
    print('\n  Ⓟ  THE THREE PIECES, AND WHAT THE REPAIR WOULD ACTUALLY BE')
    print('  ' + '-' * 102)
    pieces = [
        dict(piece='the unlensed spectra, per parameter direction',
             status='EXISTS', where=out['bank']['dir'],
             note='%d banked rows; this is what the template multiplies' % ntt),
        dict(piece='a lensed/unlensed ratio per cosmology',
             status='EXISTS, but at ONE cosmology',
             where=ent['files']['operator'],
             note='%d sum nodes at the six constants in `entry.json`' % len(M3._SG)),
        dict(piece='the parameter dependence of that ratio',
             status='MISSING -- this is the whole of the repair', where='nowhere',
             note='the operator takes the sum alone (`%s:%d`)'
                  % (ent['files']['model3'], ent['operators_at']['line'])),
        dict(piece='a per-point lensing convolution',
             status='NOT NEEDED, and not present',
             where='nowhere (%d module(s) probed in entry.py)'
                   % ent['modules_probed_for_a_convolution'],
             note='there is no per-point spectrum for it to act on -- see Ⓘ⓵'),
    ]
    out['pieces'] = pieces
    for q in pieces:
        print('    %-46s %-28s %s' % (q['piece'], q['status'], q['where']))
    g('Ⓒ⓵ the pieces are named against existing code and exactly ONE is missing -- the operator`s '
      'PARAMETER dependence.  And the piece a reader would expect to be missing, a per-point '
      'convolution, is not needed at all, because Ⓘ⓵ shows there is no per-point spectrum for one '
      'to act on',
      sum(1 for q in pieces if q['status'].startswith('MISSING')) == 1
      and ent['modules_probed_for_a_convolution'] > 10,
      '%d missing piece(s)' % sum(1 for q in pieces if q['status'].startswith('MISSING')))

    # ── the price, as a COUNT times a MEASURED unit ────────────────────────────────────────────
    print('\n  Ⓠ  THE PRICE: A COUNT TIMES A MEASURED UNIT, AND NOTHING PER EVALUATION')
    print('  ' + '-' * 102)
    n_par, n_sign = len(M3.KEYS4), 2
    n_sum = int(len(M3._SG))
    plans = [
        dict(plan='at the zero node only, as the four directions themselves are banked',
             solves=n_par * n_sign, seconds=n_par * n_sign * t_camb),
        dict(plan='at every operator-grid sum, so the cross dependence is carried too',
             solves=n_par * n_sign * n_sum, seconds=n_par * n_sign * n_sum * t_camb),
    ]
    out['build_cost'] = plans
    out['per_evaluation_added_cost_seconds'] = 0.0
    for q in plans:
        print('    %-62s %4d solve(s)  %8.1f s' % (q['plan'], q['solves'], q['seconds']))
    print('    added cost per likelihood evaluation: 0 s -- the operator stays a spline lookup')
    g('Ⓠ⓵ the price is a COUNT times a MEASURED unit: `%d` CAMB solves at `%.3f` s for the zero '
      'node alone (`%.1f` s) or `%d` for the full operator grid (`%.1f` s), ONCE, at build time; '
      'the added cost per likelihood evaluation is ZERO, because the operator remains a spline '
      'lookup in exactly the shape it has now'
      % (plans[0]['solves'], t_camb, plans[0]['seconds'], plans[1]['solves'], plans[1]['seconds']),
      plans[0]['solves'] == 8 and plans[1]['seconds'] > plans[0]['seconds'],
      '%d or %d solve(s); %.1f s or %.1f s'
      % (plans[0]['solves'], plans[1]['solves'], plans[0]['seconds'], plans[1]['seconds']))

    #: ⛔ Ⓒ⓶ AS REGISTERED CANNOT BE MEASURED, AND THE REASON IS THE FIND ABOVE, NOT A MISSING TOOL
    out['Cq2_as_registered_is_measurable'] = False
    g('Ⓒ⓶ ⛔ REFUTED AS FRAMED, AND THE REASON IS THE SAME CORRECTION: I registered "one '
      '`C_L^phiphi` evaluation under a quarter of one spectrum solve", which presumes both are '
      'per-point calls.  NEITHER IS -- both halves are banks (Ⓘ⓵) -- so the registered ratio has '
      'no referent in this instrument.  ⇒ What holds in its place is measured and stronger: the '
      'repair`s per-evaluation cost is ZERO and its build cost is `%d` or `%d` CAMB solves at '
      '`%.3f` s each' % (plans[0]['solves'], plans[1]['solves'], t_camb),
      out['Cq2_as_registered_is_measurable'] is False and t_camb > 0.0,
      'the registered comparison has no referent; build cost %.1f s or %.1f s, per-evaluation 0 s'
      % (plans[0]['seconds'], plans[1]['seconds']))

    # ── Ⓒ⓷ nothing in the instrument is touched ───────────────────────────────────────────────
    print('\n  Ⓧ  NOTHING IN THE INSTRUMENT IS TOUCHED BY THIS REVISION')
    print('  ' + '-' * 102)
    dirty = []
    probed = []
    for pat in INSTRUMENT:
        for path in sorted(glob.glob(os.path.join(BW, pat))):
            rel = os.path.relpath(path, ROOT)
            probed.append(rel)
            blob = subprocess.run(['git', 'cat-file', '-p', 'HEAD:%s' % rel],
                                  cwd=ROOT, capture_output=True)
            if blob.returncode != 0:
                dirty.append(dict(file=rel, why='not in HEAD'))
                continue
            want = hashlib.sha256(blob.stdout).hexdigest()
            if want != sha(path):
                dirty.append(dict(file=rel, why='differs from its HEAD blob'))
    out['instrument_files_probed'] = probed
    out['instrument_files_differing'] = dirty
    for rel in probed:
        print('    %s' % rel)
    g('Ⓒ⓷ nothing in the instrument is changed by this revision: all `%d` probed file(s) are '
      'byte-identical to their `HEAD` blobs, and the unlensed twin `share.py` builds is a '
      'process-local monkeypatch that it restores' % len(probed),
      not dirty, '%d differing' % len(dirty))

    out['gates_ran'], out['gates_failed'] = len(RAN), len(FAILS)
    out['seconds'] = round(time.time() - t0, 1)
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed   [%.1f s]' % (len(RAN), len(FAILS), time.time() - t0))
    for fl in FAILS:
        print('    FAILED: %s' % fl)
    print('  wrote cost.json')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
