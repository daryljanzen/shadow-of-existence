# -*- coding: utf-8 -*-
"""r8023 (cc66) (66) ① -- THE VALIDATION OF THE ABSOLUTE CONSTRUCTION AT THE UNTOUCHED SUM.

Order `r8023` (69): *"Your order is (66) ① then ②, unchanged: the validation as registered."*  The
bar is `r8021_cc66_*/PREDICTION.md` ⓪ᵇ, committed at `d91042ec2` on 29 Dec at 01:08 -- BEFORE 60's
first `Σ = 0.15` point landed, which `r8023` states and 60's own `done.txt` timestamps confirm -- and
it is COPIED here, never re-chosen:

  T1  max_b |Δδ_b| / σ_b  ≤ 0.30      ⓪ᵇ's standing REJECT line, carried from `b74a5ec06`
  T2  χ²(Δδ)              ≤ 3.84      the TWO-sided one-parameter 95 % threshold (see below)
  T3  worst |Δbp| / bp σ  ≤ 0.30      the same shape as T1 on the lensing half
  T4  E_full / E_res      ≥ 2 in max AND ≥ 5 in χ²   -- better than what it replaces

PASS needs ALL FOUR at ALL EIGHT of 60's `Σ = 0.15` direction points.  FAIL is any one missed at any
one of the eight; there is no middle band, and on FAIL this seat reads NO LIMIT and claims no meV
figure anywhere in the revision.

** THE CONSTRUCTION IS NOT RE-CHOSEN. **  ⒥ is `r8011`'s absolute reading verbatim --
`δ(x,s) = δ_base(s) + Σ_k [ (δ⁺−δ⁻)/2 · x_k + ½ (δ⁺−2δ₀+δ⁻) · x_k² ]` -- with `δ_base` the cubic
spline of δ over the SIX banked Σ nodes (60's new `S0375`/`S0525` are ②'s ladder and enter nothing
here) and the stencil from the eight `Σ = 0` points.  ⒤, the fractional reading, is run beside it and
reported, because bar **(w)** asks after it; the BAR is on ⒥, which is what 69 accepted.

** WHAT THE ERROR IS MEASURED AGAINST (register READING ③). **  `E_full` is the full-spectrum `cr`
emulator's own error at the SAME point -- `model6`'s `cmb.binned(x4, 0.15)` amplitude-fitted against
that point's banked instrument spectrum, and its `pp_shape` bandpowers against the banked `bp_inst` --
computed by the same block that computed it at `Σ = 0.30` in `r8019/_val.py`, with only the sum moved.

** NOTHING HERE IS IN SAMPLE. **  Every coefficient of ⒥ comes from the `Σ = 0` stencil and the six-
node base spline.  The eight `Σ = 0.15` directions enter only as the thing predicted, never as a
thing fitted.  The `Σ = 0.15` SUM NODE is a base-spline knot, so the base passes through it exactly;
that is why the sum node alone measured nothing and the directions had to be waited for.

    python3 _val.py             reads `delta_cr.json`, writes `validation_cr.json`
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
for p in (glob.glob(os.path.join(BW, 'r8005_cc66_*'))[0],
          glob.glob(os.path.join(BW, 'r7853_cc66_*'))[0],
          glob.glob(os.path.join(BW, 'r7846_60_*'))[0],
          glob.glob(os.path.join(BW, 'r7842_60_*'))[0],
          glob.glob(os.path.join(BW, 'r7749_70_*'))[0]):
    sys.path.insert(0, p)
from scipy.interpolate import CubicSpline                                    # noqa: E402

import lensing_like as LL                                                    # noqa: E402
import model6 as M6                                                          # noqa: E402
import score_ttteee as SC                                                    # noqa: E402

ARM = 'cr'
KEYS4 = ('H0', 'OM', 'WB', 'NS')
#: the SIX nodes the register's base spline is defined over
SUM_TAGS = (('S000', 0.00), ('S006', 0.06), ('S015', 0.15),
            ('S030', 0.30), ('S045', 0.45), ('S060', 0.60))
#: the untouched sum the validation is read at, and the sum the coefficients were fitted on
S_VAL, S_FIT = 0.15, 0.30
#: ⓪ᵇ of `r8021`'s `PREDICTION.md`, copied verbatim and not re-chosen here
#: ⛔ ** A CORRECTION TO THIS SEAT'S OWN REGISTER, r8023. **  `r8021`'s ⓪ᵇ justifies `T2 = 3.84` as
#:   "the one-parameter 95 per cent threshold THE LIMIT ITSELF IS READ AT".  *The limit of record is
#:   read at `2.71`, not `3.84`* -- `r8005/_live.py:65` sets `CROSS = 2.71` and
#:   `r7870/envelope_closed.py:60` sets `DCHI2 = 2.71`; `2.71` is the one-sided threshold and `3.84`
#:   the two-sided one.  The VALUE IS NOT MOVED after the fact -- a bar is not re-chosen once the
#:   measurement is in -- and the verdict is invariant: the measured worst is `0.4659`, which clears
#:   `2.71` by `5.8x` as it clears `3.84` by `8.2x`.  Only the provenance was wrong, and it is
#:   corrected here and in `RESULT.md` ⒠ rather than left to be inherited.
T1_SIGMA, T2_CHI2, T3_BP = 0.30, 3.84, 0.30
T4_FACTOR_SIGMA, T4_FACTOR_CHI2 = 2.0, 5.0
#: bar (x)'s own threshold: twice `(65)` ②'s in-sample worst chi2 for the absolute reading
IN_SAMPLE_CHI2_ABS, BAR_X_CHI2 = 1.980, 3.960
#: bar (w)'s own in-sample number for the fractional reading
IN_SAMPLE_SIGMA_FRAC = 0.7858
#: bar (y)'s in-sample factor in the max norm
IN_SAMPLE_FACTOR_SIGMA_ABS = 3.26


def _amp(m, F, d):
    den = float(m @ F @ m)
    return float(m @ F @ d) / den if den > 0 else float('nan')


def main():
    print(__doc__)
    print('=' * 104)
    D = json.load(io.open(os.path.join(HERE, 'delta_cr.json'), encoding='utf-8'))
    P = D['points']
    need = ['%s%s_S015' % (k, s) for k in KEYS4 for s in ('p', 'm')]
    missing = [t for t in need if t not in P]
    if missing:
        print("  ⛔ 60's cr Σ = 0.15 directions are not all in delta_cr.json: %s"
              % ', '.join(missing))
        print('     ① stays NOT MEASURED, exactly as the register\'s READING ① put it.')
        raise SystemExit(1)

    mod = M6.Model6(ARM)
    ok = mod.cmb.ok
    F, dat = mod.cmb.F, mod.cmb.d
    sig = np.sqrt(np.diag(SC.COV))[ok]
    bp_sig = np.sqrt(np.diag(LL.COV))

    def dc(k):
        return np.asarray(P[k]['delta_cmb'], float)

    def dl(k):
        return np.asarray(P[k]['delta_lens'], float)

    def inst(k):
        return P[k]['amp_inst'] * np.asarray(P[k]['m_inst'], float)

    #: ── the base splines of δ_cr over the six Σ nodes, on both halves ────────────────────────
    sums = np.asarray([s for _, s in SUM_TAGS], float)
    base_c = CubicSpline(sums, np.array([dc(t) for t, _ in SUM_TAGS]), axis=0)
    base_l = CubicSpline(sums, np.array([dl(t) for t, _ in SUM_TAGS]), axis=0)
    d0c, d0l = dc('S000'), dl('S000')

    g_c, h_c, g_l, h_l = {}, {}, {}, {}
    for k in KEYS4:
        p, m = dc('%sp' % k), dc('%sm' % k)
        g_c[k], h_c[k] = (p - m) / 2.0, (p - 2.0 * d0c + m)
        p, m = dl('%sp' % k), dl('%sm' % k)
        g_l[k], h_l[k] = (p - m) / 2.0, (p - 2.0 * d0l + m)

    def predict(key, s, half, mode):
        """δ_cr predicted at one direction point, by reading ⒤ or ⒥"""
        k, sg = key[:-1], key[-1]
        x = +1.0 if sg == 'p' else -1.0
        if half == 'cmb':
            b, g, h, b0 = base_c(s), g_c[k], h_c[k], d0c
        else:
            b, g, h, b0 = base_l(s), g_l[k], h_l[k], d0l
        if mode == 'absolute':
            return b + g * x + 0.5 * h * x * x
        with np.errstate(divide='ignore', invalid='ignore'):
            fac = 1.0 + np.where(b0 != 0, g / b0, 0.0) * x \
                + 0.5 * np.where(b0 != 0, h / b0, 0.0) * x * x
        return b * fac

    def measure(s, suffix):
        """the three errors of each reading, and the full spectrum's, at the eight points of one sum
        """
        got = []
        for k in KEYS4:
            for sg in ('p', 'm'):
                key, tag = '%s%s' % (k, sg), '%s%s%s' % (k, sg, suffix)
                x4 = np.zeros(4)
                x4[KEYS4.index(k)] = +1.0 if sg == 'p' else -1.0
                meas_c, meas_l = dc(tag), dl(tag)
                r = dict(point=tag, key=k, sign=sg, sum=s)
                for mode in ('fractional', 'absolute'):
                    rc = predict(key, s, 'cmb', mode) - meas_c
                    rl = predict(key, s, 'lens', mode) - meas_l
                    r[mode] = dict(
                        max_sigma=float(np.max(np.abs(rc) / sig)),
                        chi2=float(rc @ F @ rc),
                        max_bp_sigma=float(np.max(np.abs(rl) / bp_sig)))
                #: ── the FULL-SPECTRUM `cr` emulator's own error at the same point ────────────
                m_em = mod.cmb.binned(x4, s)
                A_em = _amp(m_em, F, dat)
                e_c = A_em * m_em - inst(tag)
                bp_em = (A_em / 2.0 / M6.T_CMB_UK ** 2) * np.exp(2.0 * D['tau']) \
                    / mod.pp_amp_prim * mod.pp_shape(x4, s)
                e_l = bp_em - np.asarray(P[tag]['bp_inst'], float)
                r['full_spectrum'] = dict(max_sigma=float(np.max(np.abs(e_c) / sig)),
                                          chi2=float(e_c @ F @ e_c),
                                          max_bp_sigma=float(np.max(np.abs(e_l) / bp_sig)))
                for mode in ('fractional', 'absolute'):
                    r[mode]['factor_sigma'] = (r['full_spectrum']['max_sigma']
                                               / r[mode]['max_sigma']) if r[mode]['max_sigma'] \
                        else None
                    r[mode]['factor_chi2'] = (r['full_spectrum']['chi2']
                                              / r[mode]['chi2']) if r[mode]['chi2'] else None
                got.append(r)
        return got

    val = measure(S_VAL, '_S015')
    fit = measure(S_FIT, '_S030')

    def table(rows, title):
        print('\n  ── %s ' % title + '─' * max(2, 96 - len(title)))
        print('  %-14s | %-26s | %-26s | %s'
              % ('point', 'δ_cr, fractional ⒤', 'δ_cr, absolute ⒥', 'the full cr spectrum'))
        print('  %-14s | %8s %9s %6s | %8s %9s %6s | %8s %9s %6s'
              % ('', 'max/σ', 'chi2', 'bp/σ', 'max/σ', 'chi2', 'bp/σ', 'max/σ', 'chi2', 'bp/σ'))
        print('  ' + '-' * 102)
        for r in rows:
            print('  %-14s | %8.4f %9.3f %6.3f | %8.4f %9.3f %6.3f | %8.4f %9.3f %6.3f'
                  % (r['point'], r['fractional']['max_sigma'], r['fractional']['chi2'],
                     r['fractional']['max_bp_sigma'], r['absolute']['max_sigma'],
                     r['absolute']['chi2'], r['absolute']['max_bp_sigma'],
                     r['full_spectrum']['max_sigma'], r['full_spectrum']['chi2'],
                     r['full_spectrum']['max_bp_sigma']))

    table(val, '① THE VALIDATION SET: THE EIGHT Σ = 0.15 DIRECTIONS, NOTHING FITTED HERE')
    table(fit, 'FOR COMPARISON ONLY: THE EIGHT Σ = 0.30 DIRECTIONS, THE FITTING SET')

    def worst(rows, mode):
        return dict(max_sigma=max(r[mode]['max_sigma'] for r in rows),
                    chi2=max(r[mode]['chi2'] for r in rows),
                    bp_sigma=max(r[mode]['max_bp_sigma'] for r in rows),
                    factor_sigma=min(r[mode]['factor_sigma'] for r in rows),
                    factor_chi2=min(r[mode]['factor_chi2'] for r in rows))

    def argworst(rows, mode, field):
        return max(rows, key=lambda r: r[mode][field])['point']

    #: ── ⓪ᵇ's four thresholds, each at EVERY one of the eight ──────────────────────────────────
    print('\n  ── ⓪ᵇ ADJUDICATED POINT BY POINT ON THE ABSOLUTE READING ⒥ ' + '─' * 42)
    print('  %-14s | %-18s | %-18s | %-16s | %s'
          % ('point', 'T1 max/σ ≤ 0.30', 'T2 chi2 ≤ 3.84', 'T3 bp/σ ≤ 0.30', 'T4 ≥2 max / ≥5 chi2'))
    print('  ' + '-' * 102)
    per_point = []
    for r in val:
        a = r['absolute']
        t1 = a['max_sigma'] <= T1_SIGMA
        t2 = a['chi2'] <= T2_CHI2
        t3 = a['max_bp_sigma'] <= T3_BP
        t4 = (a['factor_sigma'] is not None and a['factor_sigma'] >= T4_FACTOR_SIGMA
              and a['factor_chi2'] is not None and a['factor_chi2'] >= T4_FACTOR_CHI2)
        per_point.append(dict(point=r['point'], T1=bool(t1), T2=bool(t2), T3=bool(t3),
                              T4=bool(t4), max_sigma=a['max_sigma'], chi2=a['chi2'],
                              max_bp_sigma=a['max_bp_sigma'],
                              factor_sigma=a['factor_sigma'], factor_chi2=a['factor_chi2'],
                              passes=bool(t1 and t2 and t3 and t4)))
        print('  %-14s | %8.4f %-9s | %9.3f %-8s | %7.3f %-8s | %5.2f / %6.2f %s'
              % (r['point'], a['max_sigma'], 'PASS' if t1 else 'FAIL',
                 a['chi2'], 'PASS' if t2 else 'FAIL',
                 a['max_bp_sigma'], 'PASS' if t3 else 'FAIL',
                 a['factor_sigma'], a['factor_chi2'], 'PASS' if t4 else 'FAIL'))

    wv_abs, wv_frac = worst(val, 'absolute'), worst(val, 'fractional')
    wf_abs, wf_frac = worst(fit, 'absolute'), worst(fit, 'fractional')
    n_pass = sum(1 for p in per_point if p['passes'])
    verdict = 'PASS' if n_pass == len(per_point) else 'FAIL'
    failed = sorted({t for p in per_point for t in ('T1', 'T2', 'T3', 'T4') if not p[t]})

    print('\n  ⇒ ① %s: %d of %d points clear all four thresholds.' % (verdict, n_pass, len(per_point)))
    for t, lab, got, bar, worse in (
            ('T1', 'max_b |Δδ_b| / σ_b', wv_abs['max_sigma'], T1_SIGMA, 'above'),
            ('T2', 'χ²(Δδ)', wv_abs['chi2'], T2_CHI2, 'above'),
            ('T3', 'worst |Δbp| / bp σ', wv_abs['bp_sigma'], T3_BP, 'above'),
            ('T4', 'E_full/E_res in max', wv_abs['factor_sigma'], T4_FACTOR_SIGMA, 'below'),
            ('T4', 'E_full/E_res in χ²', wv_abs['factor_chi2'], T4_FACTOR_CHI2, 'below')):
        bad = (got > bar) if worse == 'above' else (got < bar)
        print('     %-3s %-22s worst = %10.4f   bar = %6.2f   %s'
              % (t, lab, got, bar, 'MISSED by a factor of %.2f' % ((got / bar) if worse == 'above'
                                                                  else (bar / got))
                 if bad else 'met'))
    print('     the worst T1 point is %s, the worst T2 point is %s, the worst T3 point is %s'
          % (argworst(val, 'absolute', 'max_sigma'), argworst(val, 'absolute', 'chi2'),
             argworst(val, 'absolute', 'max_bp_sigma')))

    #: ── the bars the register wrote for ① ────────────────────────────────────────────────────
    bars = {}
    bars['(v)'] = dict(claim='the absolute reading ⒥ PASSES ⓪ᵇ at all eight Σ = 0.15 points',
                       verdict=('HELD' if verdict == 'PASS' else 'REFUTED'),
                       measured=dict(points_passing=n_pass, of=len(per_point),
                                     thresholds_missed=failed))
    bars['(w)'] = dict(claim='the fractional reading ⒤ fails T1 out of sample as it did in sample '
                             '(in sample %.4f σ against the 0.30 line)' % IN_SAMPLE_SIGMA_FRAC,
                       verdict=('HELD' if wv_frac['max_sigma'] > T1_SIGMA else 'REFUTED'),
                       measured=dict(out_of_sample_worst_max_sigma=wv_frac['max_sigma'],
                                     bar=T1_SIGMA,
                                     in_sample_worst_max_sigma=wf_frac['max_sigma']))
    bars['(x)'] = dict(claim='the out-of-sample worst χ²(Δδ) is no worse than twice the in-sample '
                             'worst, i.e. ≤ %.3f' % BAR_X_CHI2,
                       verdict=('HELD' if wv_abs['chi2'] <= BAR_X_CHI2 else 'REFUTED'),
                       measured=dict(out_of_sample_worst_chi2=wv_abs['chi2'], bar=BAR_X_CHI2,
                                     in_sample_worst_chi2=wf_abs['chi2'],
                                     registered_in_sample_chi2=IN_SAMPLE_CHI2_ABS,
                                     ratio_out_over_in=(wv_abs['chi2'] / wf_abs['chi2']
                                                        if wf_abs['chi2'] else None)))
    bars['(y)'] = dict(claim='the factor against the full-spectrum emulator stays ≥ 2 in the max '
                             'norm (it was %.2f in sample)' % IN_SAMPLE_FACTOR_SIGMA_ABS,
                       verdict=('HELD' if wv_abs['factor_sigma'] >= T4_FACTOR_SIGMA else 'REFUTED'),
                       measured=dict(out_of_sample_worst_factor_sigma=wv_abs['factor_sigma'],
                                     bar=T4_FACTOR_SIGMA,
                                     in_sample_worst_factor_sigma=wf_abs['factor_sigma']))
    print('\n  ── THE REGISTER\'S ⟨①⟩ BARS ' + '─' * 76)
    for b in ('(v)', '(w)', '(x)', '(y)'):
        print('  %-5s %-8s %s' % (b, bars[b]['verdict'], bars[b]['claim']))
        print('        measured: %s' % json.dumps(bars[b]['measured'], sort_keys=True))

    out = dict(revision='r8023', arm=ARM, item='(66) ① the validation at Σ = 0.15',
               register='r8021_cc66_*/PREDICTION.md @ d91042ec2',
               bank=D.get('cr_S015_bank'), fitting_bank=D.get('cr_S030_bank'),
               base_ladder=[t for t, _ in SUM_TAGS],
               bar=dict(T1_sigma=T1_SIGMA, T2_chi2=T2_CHI2, T3_bp=T3_BP,
                        T4_factor_sigma=T4_FACTOR_SIGMA, T4_factor_chi2=T4_FACTOR_CHI2),
               verdict=verdict, points_passing=n_pass, thresholds_missed=failed,
               per_point=per_point, validation_rows=val, fitting_rows=fit,
               worst=dict(validation=dict(absolute=wv_abs, fractional=wv_frac),
                          fitting=dict(absolute=wf_abs, fractional=wf_frac)),
               bars=bars)
    with io.open(os.path.join(HERE, 'validation_cr.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    print('\n  written: validation_cr.json   ⇒ ① = %s' % verdict)
    if verdict != 'PASS':
        print('  ⛔ ② IS NOT RUN.  The register: "on FAIL this seat reports the failing threshold, '
              'the failing\n     point, the measured numbers, and the cost of the two repairs -- '
              'and reads no limit and\n     claims no meV figure anywhere in the revision."')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
