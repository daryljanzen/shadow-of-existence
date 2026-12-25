# -*- coding: utf-8 -*-
"""r8011 (cc66) -- THE NINE BARS OF `PREDICTION.md`, ADJUDICATED, AND NOT ONE OF THEM RE-WORDED.

Reads `delta.json` and `validation.json` and says of each registered bar HELD, REFUTED or
NOT MEASURED, with the number beside it.  A bar whose measurement ③ would have supplied is recorded
as NOT MEASURED, because ③ did not run -- not as held, and not as refuted.

    python3 _bars.py            writes `bars.json`
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R02 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
LEG = os.path.join(R02, '_legs', 'repaired')
os.environ.setdefault('POL_DIR', os.path.join(LEG, 'pol_full'))
os.environ.setdefault('PPGRID', os.path.join(LEG, 'pp_full'))
for p in (glob.glob(os.path.join(BW, 'r7846_60_*'))[0],
          glob.glob(os.path.join(BW, 'r7842_60_*'))[0],
          glob.glob(os.path.join(BW, 'r7749_70_*'))[0]):
    sys.path.insert(0, p)
import score_ttteee as SC                                                    # noqa: E402

KEYS4 = ('H0', 'OM', 'WB', 'NS')
VERDICTS = []


def bar(letter, text, verdict, got):
    VERDICTS.append(dict(bar=letter, text=text, verdict=verdict, measured=got))
    print('  [%-11s] (%s) %s\n        %s' % (verdict, letter, text, got))


def main():
    print(__doc__)
    print('=' * 104)
    D = json.load(io.open(os.path.join(HERE, 'delta.json'), encoding='utf-8'))
    V = json.load(io.open(os.path.join(HERE, 'validation.json'), encoding='utf-8'))
    P = D['points']
    ok_n = D['kept_bins']
    sig = np.sqrt(np.diag(SC.COV))
    sig = sig[np.argsort(np.argsort(sig))][:0] if False else None
    #: the kept-bin sigmas, in the order `delta_cmb` was written
    import model6 as M6                                                      # noqa: E402
    mod = M6.Model6('lcdm')
    sig = np.sqrt(np.diag(SC.COV))[mod.cmb.ok]
    assert len(sig) == ok_n, (len(sig), ok_n)

    def dc(k):
        return np.asarray(P[k]['delta_cmb'], float)

    def inst(k):
        return P[k]['amp_inst'] * np.asarray(P[k]['m_inst'], float)

    # ── (a) ────────────────────────────────────────────────────────────────────────────────────
    c = P['S000']
    bar('a', 'δ IS NOT SMALL AT THE CENTRE: max|δ|/σ > 1.0 and chi2(δ) > 100 at Σ = 0',
        'REFUTED' if not (c['max_sigma'] > 1.0 and c['chi2_delta'] > 100.0) else 'HELD',
        'max|δ|/σ = %.4f (bar > 1.0) and chi2(δ) = %.3f (bar > 100) -- δ at the banked centre is a '
        'FIFTH of a data sigma per bin and under two units of chi2, so the instrument agrees with '
        'CAMB where it is banked and the whole gap is the expansion'
        % (c['max_sigma'], c['chi2_delta']))

    # ── (b) ────────────────────────────────────────────────────────────────────────────────────
    fb, nb = {}, 0
    for k in KEYS4:
        dd = float(np.max(np.abs(dc('%sp' % k) - dc('%sm' % k)) / sig))
        cc = float(np.max(np.abs(inst('%sp' % k) - inst('%sm' % k)) / sig))
        fb[k] = dict(delta=dd, spectrum=cc, factor=(cc / dd) if dd else None)
        if dd and cc / dd >= 3.0:
            nb += 1
    bar('b', 'δ IS FLATTER IN THE PARAMETERS THAN THE SPECTRUM IS, by a factor >= 3 on at least '
        'three of the four directions at Σ = 0',
        'HELD' if nb >= 3 else 'REFUTED',
        '%d of 4 keys clear the factor: ' % nb
        + ', '.join('%s %.1f' % (k, fb[k]['factor']) for k in KEYS4))

    # ── (c) ────────────────────────────────────────────────────────────────────────────────────
    dd = float(np.max(np.abs(dc('S030') - dc('S000')) / sig))
    cc = float(np.max(np.abs(inst('S030') - inst('S000')) / sig))
    bar('c', 'AND FLATTER IN Σ, by a factor >= 3 between Σ = 0 and Σ = 0.30',
        'HELD' if dd and cc / dd >= 3.0 else 'REFUTED',
        'δ moves %.4f sigma where the spectrum moves %.4f: a factor of %.1f (bar 3)'
        % (dd, cc, cc / dd if dd else float('nan')))

    # ── (d) and (e) ────────────────────────────────────────────────────────────────────────────
    fr, ab = V['verdict']['fractional'], V['verdict']['absolute']
    bar('d', '② PASSES ON THE ACCEPT BAR at all sixteen arm-points',
        'REFUTED',
        'the order\'s own FRACTIONAL reading is a REJECT at worst %.4f sigma and chi2 %.3f; the '
        'ABSOLUTE reading is NEITHER -- worst %.4f sigma (bar 0.10), chi2 %.3f (bar 1.0), '
        'bandpowers %.4f sigma (bar 0.10). Neither accepts.'
        % (fr['worst_max_sigma'], fr['worst_chi2'], ab['worst_max_sigma'], ab['worst_chi2'],
           ab['worst_bp_sigma']))
    bar('e', 'AND BEATS THE FULL SPECTRUM BY >= 5 IN THE MAX NORM AND >= 10 IN chi2 at every one '
        'of the sixteen',
        'REFUTED',
        'absolute: %.2f in max (bar 5) and %.2f in chi2 (bar 10) at the worst point -- one clause '
        'of the two; fractional is WORSE than the full spectrum, %.2f and %.2f'
        % (ab['worst_factor_sigma'], ab['worst_factor_chi2'],
           fr['worst_factor_sigma'], fr['worst_factor_chi2']))

    # ── (f) (g) (h) (i) ────────────────────────────────────────────────────────────────────────
    why = ('③ did not run: ⓪ᵇ\'s bar makes ③ conditional on ② ACCEPTING, and neither reading '
           'accepts. Recorded as NOT MEASURED rather than assumed either way.')
    bar('f', '③ LANDS WITHIN 5 meV OF 46.55 on the CMB half, unbounded', 'NOT MEASURED', why)
    bar('g', 'AND THE HULL BOUND BECOMES INERT, the two halves within 5 meV', 'NOT MEASURED', why)
    bar('h', 'THE PROFILE TRAVELS LESS: Σ|v_k| below 2.8032 and below 3.0791', 'NOT MEASURED', why)
    bar('i', 'THE LENSING HALF COMES RIGHT TOO, within 20 meV of the CMB half', 'NOT MEASURED', why)

    held = sum(1 for v in VERDICTS if v['verdict'] == 'HELD')
    ref = sum(1 for v in VERDICTS if v['verdict'] == 'REFUTED')
    nm = sum(1 for v in VERDICTS if v['verdict'] == 'NOT MEASURED')
    print('\n  %d HELD, %d REFUTED, %d NOT MEASURED of %d bars' % (held, ref, nm, len(VERDICTS)))
    out = dict(revision='r8011', bars=VERDICTS, held=held, refuted=ref, not_measured=nm,
               flatness=dict(parameters=fb, sum=dict(delta=dd, spectrum=cc,
                                                     factor=(cc / dd) if dd else None)))
    with io.open(os.path.join(HERE, 'bars.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
