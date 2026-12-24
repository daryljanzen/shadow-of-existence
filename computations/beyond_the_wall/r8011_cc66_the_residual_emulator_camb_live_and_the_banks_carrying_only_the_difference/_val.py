# -*- coding: utf-8 -*-
"""r8011 (cc66) item ② -- IS δ EXPANDABLE?  THE BAR WAS SET IN `PREDICTION.md` BEFORE THIS RAN.

Order `r8011` (69) ②: *expand δ exactly as 60's emulator expands the full spectrum (the `Σ = 0`
stencil, the `Σ` interpolation), predict δ at the sixteen `Σ = 0.30` points, and compare with δ
measured there.  Report the error per point, in data sigmas, against the full-spectrum emulator's
own error at the same points.*

⛭⛭ ** THERE ARE TWO FAITHFUL READINGS OF "EXACTLY AS 60's EMULATOR EXPANDS IT", AND BOTH ARE RUN. **
`Model3` writes the series MULTIPLICATIVELY -- `base(s) · (1 + Σ g_k x_k + ½ h_k x_k²)` with `g` and
`h` formed at `Σ = 0` -- and `model6.pp_shape` does the same on the bandpowers.  Written out, that
is `base(s) · [1 + (C⁺-C⁻)/2C₀ · x + ½ (C⁺-2C₀+C⁻)/C₀ · x²]`, so the response it carries is
FRACTIONAL and its own `Σ`-dependence is the base's growth and nothing else.

  ⒤ **FRACTIONAL** -- `δ(x,s) = δ_base(s) · (1 + Σ g^δ_k x_k + ½ h^δ_k x_k²)`, `g^δ`/`h^δ` from the
     eight `Σ = 0` points divided by `δ(S000)`.  This is the order's words taken literally.
  ⒥ **ABSOLUTE** -- `δ(x,s) = δ_base(s) + Σ [ (δ⁺-δ⁻)/2 · x_k + ½ (δ⁺-2δ₀+δ⁻) · x_k² ]`, the same
     central differences carried as an absolute increment.

⛔ ** AND THE REASON BOTH ARE RUN IS NOT EVEN-HANDEDNESS, IT IS THAT ⒤ DIVIDES BY A QUANTITY THAT
   CHANGES SIGN. **  `C` is positive on every bin, so a fractional response is well posed; δ is a
   DIFFERENCE and crosses zero inside the 555, so `g^δ = (δ⁺-δ⁻)/2δ₀` is unbounded wherever `δ₀ → 0`.
   *That is a property of residual emulation and not of this file, so it is measured and reported
   rather than regularised away.*

⌗ **AND NEITHER READING CAN GIVE δ's PARAMETER RESPONSE ANY `Σ`-DEPENDENCE OF ITS OWN.**  60's
`g_k(s)` varies with `Σ` because the direction spectra are re-binned through `operators_at(s)`; δ is
already binned, so nothing plays that part.  The sixteen `Σ = 0.30` points are exactly what measures
whether that matters.

    python3 _val.py             reads `delta.json`, writes `validation.json`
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

KEYS4 = ('H0', 'OM', 'WB', 'NS')
SUM_TAGS = (('S000', 0.00), ('S006', 0.06), ('S015', 0.15),
            ('S030', 0.30), ('S045', 0.45), ('S060', 0.60))
#: ⓪ᵇ's bar, copied from `PREDICTION.md` and not re-chosen here
ACCEPT_SIGMA, ACCEPT_CHI2, ACCEPT_BP = 0.10, 1.0, 0.10
REJECT_SIGMA, REJECT_CHI2 = 0.30, 9.0
FACTOR_SIGMA, FACTOR_CHI2 = 5.0, 10.0

FAILS, RAN = [], []


def arm(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('\n        %s' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return bool(ok)


def _amp(m, F, d):
    den = float(m @ F @ m)
    return float(m @ F @ d) / den if den > 0 else float('nan')


def main():
    print(__doc__)
    print('=' * 104)
    D = json.load(io.open(os.path.join(HERE, 'delta.json'), encoding='utf-8'))
    P = D['points']
    mod = M6.Model6('lcdm')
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

    #: ── the base splines of δ over the six Σ nodes, on both halves ───────────────────────────
    sums = np.asarray([s for _, s in SUM_TAGS], float)
    base_c = CubicSpline(sums, np.array([dc(t) for t, _ in SUM_TAGS]), axis=0)
    base_l = CubicSpline(sums, np.array([dl(t) for t, _ in SUM_TAGS]), axis=0)
    d0c, d0l = dc('S000'), dl('S000')

    #: ── the Σ = 0 stencil, as central differences; the fractional form divides by δ(S000) ────
    g_c, h_c, g_l, h_l = {}, {}, {}, {}
    for k in KEYS4:
        p, m = dc('%sp' % k), dc('%sm' % k)
        g_c[k], h_c[k] = (p - m) / 2.0, (p - 2.0 * d0c + m)
        p, m = dl('%sp' % k), dl('%sm' % k)
        g_l[k], h_l[k] = (p - m) / 2.0, (p - 2.0 * d0l + m)

    def predict(key, s, half, mode):
        """δ predicted at one direction point, by reading ⒤ or ⒥"""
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

    rows = []
    for k in KEYS4:
        for sg in ('p', 'm'):
            key, tag = '%s%s' % (k, sg), '%s%s_S030' % (k, sg)
            x4 = np.zeros(4)
            x4[KEYS4.index(k)] = +1.0 if sg == 'p' else -1.0
            meas_c, meas_l = dc(tag), dl(tag)
            r = dict(point=tag, key=k, sign=sg)
            for mode in ('fractional', 'absolute'):
                rc = predict(key, 0.30, 'cmb', mode) - meas_c
                rl = predict(key, 0.30, 'lens', mode) - meas_l
                r[mode] = dict(
                    max_sigma=float(np.max(np.abs(rc) / sig)),
                    chi2=float(rc @ F @ rc),
                    max_bp_sigma=float(np.max(np.abs(rl) / bp_sig)))
            #: ── the FULL-SPECTRUM emulator's own error at the same point, same definition ────
            m_em = mod.cmb.binned(x4, 0.30)
            A_em = _amp(m_em, F, dat)
            e_c = A_em * m_em - inst(tag)
            bp_em = (A_em / 2.0 / M6.T_CMB_UK ** 2) * np.exp(2.0 * D['tau']) \
                / mod.pp_amp_prim * mod.pp_shape(x4, 0.30)
            e_l = bp_em - np.asarray(P[tag]['bp_inst'], float)
            r['full_spectrum'] = dict(max_sigma=float(np.max(np.abs(e_c) / sig)),
                                      chi2=float(e_c @ F @ e_c),
                                      max_bp_sigma=float(np.max(np.abs(e_l) / bp_sig)))
            for mode in ('fractional', 'absolute'):
                r[mode]['factor_sigma'] = (r['full_spectrum']['max_sigma']
                                           / r[mode]['max_sigma']) if r[mode]['max_sigma'] else None
                r[mode]['factor_chi2'] = (r['full_spectrum']['chi2']
                                          / r[mode]['chi2']) if r[mode]['chi2'] else None
            rows.append(r)

    print('\n  ── ② δ EXPANDED AND READ AT THE EIGHT Σ = 0.30 DIRECTIONS '
          '(sixteen arm-points) ' + '─' * 24)
    print('  %-12s | %-26s | %-26s | %s'
          % ('point', 'δ, fractional ⒤', 'δ, absolute ⒥', 'the full spectrum'))
    print('  %-12s | %8s %9s %6s | %8s %9s %6s | %8s %9s %6s'
          % ('', 'max/σ', 'chi2', 'bp/σ', 'max/σ', 'chi2', 'bp/σ', 'max/σ', 'chi2', 'bp/σ'))
    print('  ' + '-' * 100)
    for r in rows:
        print('  %-12s | %8.4f %9.3f %6.3f | %8.4f %9.3f %6.3f | %8.4f %9.3f %6.3f'
              % (r['point'], r['fractional']['max_sigma'], r['fractional']['chi2'],
                 r['fractional']['max_bp_sigma'], r['absolute']['max_sigma'],
                 r['absolute']['chi2'], r['absolute']['max_bp_sigma'],
                 r['full_spectrum']['max_sigma'], r['full_spectrum']['chi2'],
                 r['full_spectrum']['max_bp_sigma']))

    verdict = {}
    for mode in ('fractional', 'absolute'):
        ms = max(r[mode]['max_sigma'] for r in rows)
        mc = max(r[mode]['chi2'] for r in rows)
        mb = max(r[mode]['max_bp_sigma'] for r in rows)
        fs = min(r[mode]['factor_sigma'] for r in rows)
        fc = min(r[mode]['factor_chi2'] for r in rows)
        acc = ms <= ACCEPT_SIGMA and mc <= ACCEPT_CHI2 and mb <= ACCEPT_BP
        rej = ms > REJECT_SIGMA or mc > REJECT_CHI2
        verdict[mode] = dict(worst_max_sigma=float(ms), worst_chi2=float(mc),
                             worst_bp_sigma=float(mb), worst_factor_sigma=float(fs),
                             worst_factor_chi2=float(fc), accept=bool(acc), reject=bool(rej),
                             much_smaller=bool(fs >= FACTOR_SIGMA and fc >= FACTOR_CHI2),
                             call=('ACCEPT' if acc else ('REJECT' if rej else 'NEITHER')))
        print('\n  %s ⒤/⒥ %s: worst max|Δδ|/σ = %.4f (bar %.2f / reject %.2f), worst chi2 = %.3f '
              '(bar %.1f / reject %.1f),\n      worst bandpower miss = %.4f sigma (bar %.2f), '
              'worst factor against the full spectrum = %.2f in max and %.2f in chi2'
              % (mode.upper(), verdict[mode]['call'], ms, ACCEPT_SIGMA, REJECT_SIGMA, mc,
                 ACCEPT_CHI2, REJECT_CHI2, mb, ACCEPT_BP, fs, fc))

    #: ── ②ᵇ WHERE THE ABSOLUTE READING'S RESIDUAL ACTUALLY LIVES ─────────────────────────────
    #: *The expansion can miss for two reasons that look the same in the total: the quadratic is
    #: inadequate a whole grid step out, or δ's parameter response is itself Σ-dependent and nothing
    #: in either reading carries that.  They are separable, because the Σ = 0.30 points MEASURE the
    #: response there: compare it with the Σ = 0 response the stencil was built from.*
    print('\n  ── ②ᵇ IS THE MISS THE QUADRATIC, OR δ\'s OWN Σ-DEPENDENCE? ' + '─' * 44)
    drift = []
    for k in KEYS4:
        r0 = (dc('%sp' % k) - dc('%sm' % k)) / 2.0
        r30 = (dc('%sp_S030' % k) - dc('%sm_S030' % k)) / 2.0
        c0 = (dc('%sp' % k) - 2.0 * d0c + dc('%sm' % k)) / 2.0
        c30 = (dc('%sp_S030' % k) - 2.0 * base_c(0.30) + dc('%sm_S030' % k)) / 2.0
        drift.append(dict(key=k,
                          first_order_drift_sigma=float(np.max(np.abs(r30 - r0) / sig)),
                          first_order_scale_sigma=float(np.max(np.abs(r0) / sig)),
                          second_order_drift_sigma=float(np.max(np.abs(c30 - c0) / sig)),
                          second_order_scale_sigma=float(np.max(np.abs(c0) / sig))))
        print('  %-4s first order: the response moves %.4f sigma between Σ = 0 and 0.30 on a '
              'response of %.4f;  second order: %.4f on %.4f'
              % (k, drift[-1]['first_order_drift_sigma'], drift[-1]['first_order_scale_sigma'],
                 drift[-1]['second_order_drift_sigma'], drift[-1]['second_order_scale_sigma']))
    worst_drift = max(d['first_order_drift_sigma'] for d in drift)
    worst_abs = max(r['absolute']['max_sigma'] for r in rows)
    print('\n  the worst first-order drift is %.4f sigma and the absolute reading\'s worst miss is '
          '%.4f: %s' % (worst_drift, worst_abs,
                        'the drift ACCOUNTS for the miss' if worst_drift >= 0.5 * worst_abs
                        else 'the drift does NOT account for the miss -- the quadratic does'))

    out = dict(revision='r8011', item='② δ expanded on the Σ = 0 stencil and read at Σ = 0.30',
               drift=drift, worst_drift_sigma=float(worst_drift),
               bar=dict(accept_sigma=ACCEPT_SIGMA, accept_chi2=ACCEPT_CHI2, accept_bp=ACCEPT_BP,
                        reject_sigma=REJECT_SIGMA, reject_chi2=REJECT_CHI2,
                        factor_sigma=FACTOR_SIGMA, factor_chi2=FACTOR_CHI2),
               rows=rows, verdict=verdict)
    with io.open(os.path.join(HERE, 'validation.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    print('\n  written: validation.json')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
