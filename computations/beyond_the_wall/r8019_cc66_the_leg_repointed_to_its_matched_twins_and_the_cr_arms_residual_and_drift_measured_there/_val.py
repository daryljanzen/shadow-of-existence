# -*- coding: utf-8 -*-
"""r8019 (cc66) (65) ② -- THE Σ-DRIFT OF δ_cr's RESPONSE AT THE MATCHED N_eff, SAME BAR.

Order `r8019` (69) `(65)` `②`: `(64)` run AS REGISTERED on the repointed leg.  This file is
`r8013`'s verbatim but for this header and the revision string, because `(64)`'s READING ② says
the definitions carry over unchanged.  What moved is the leg underneath: `(65)` `①` repointed it
onto the `_r8002` twins, so the `Σ = 0` end of the drift is now banked at the SAME `N_eff` as the
`Σ = 0.30` end, where `r8013` compared one at `DNEFF = None` with one at `0.04437234493939579`.

Order `r8015` (69) restates `r8013` ②: *the Σ-drift of δ_cr's response against the bar shape that
sank ⒥ on `lcdm`*.  The bar itself is ⓪ᵇ of `PREDICTION.md`, registered at `b74a5ec06` before any of
this existed, and it is COPIED here, not re-chosen: ACCEPT needs `max_b |Δδ_b|/σ_b ≤ 0.10` AND
`chi2(Δδ) ≤ 1.0` AND `≤ 0.10` bandpower sigma AT EVERY POINT; REJECT at `> 0.30 σ` or `> 9.0` χ²;
between the two, δ_cr is *not much smaller* unless it beats the full-`cr`-spectrum emulator's own
error at the same point by `≥ 5` in the max norm AND `≥ 10` in χ².

** THE CONSTRUCTION IS `r8011`'s ⒤ AND ⒥, VERBATIM, ON THE OTHER ARM. **  `Model3` writes the series
multiplicatively, so "expand δ exactly as 60's emulator expands the full spectrum" has the same two
faithful readings it had on `lcdm`, and both are run:

  ⒤ **FRACTIONAL** -- `δ(x,s) = δ_base(s) · (1 + Σ g^δ_k x_k + ½ h^δ_k x_k²)`, `g^δ`/`h^δ` from the
     eight `Σ = 0` points divided by `δ(S000)`.
  ⒥ **ABSOLUTE** -- `δ(x,s) = δ_base(s) + Σ [ (δ⁺-δ⁻)/2 · x_k + ½ (δ⁺-2δ₀+δ⁻) · x_k² ]`.

⒤ divides by a quantity that changes sign -- δ is a difference and crosses zero inside the 555 --
and that is a property of residual emulation, so it is measured, not regularised away.  On `lcdm`
⒥ was sunk not by its quadratic but by δ's OWN Σ-dependence: the first-order response moved 2.58
times its own size between `Σ = 0` and `Σ = 0.30`, and neither reading carries that.  Bar **(h)**
asks whether the same holds on `cr`, and bar **(i)** whether ⓪ᵇ returns ACCEPT on either reading.

** WHAT 60's `r8014` SUPPLIES. **  `bank/pol_grid_bvel1_nuhier_crdirs_S030_r8014` and
`bank/phiphi_grid_eta4000_bvel1_primnorm1_nuhier_crdirs_S030_r8014`, the eight `cr` directions
re-solved at `Σ = 0.30` at `r7884`'s `cr` centre and steps.  `_dcr.py` reads them by name and has
already written the eight `*_S030` records into `_d65/`; this file adds NO CAMB work of its own.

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
SUM_TAGS = (('S000', 0.00), ('S006', 0.06), ('S015', 0.15),
            ('S030', 0.30), ('S045', 0.45), ('S060', 0.60))
#: ⓪ᵇ's bar, copied from `PREDICTION.md` and not re-chosen here
ACCEPT_SIGMA, ACCEPT_CHI2, ACCEPT_BP = 0.10, 1.0, 0.10
REJECT_SIGMA, REJECT_CHI2 = 0.30, 9.0
FACTOR_SIGMA, FACTOR_CHI2 = 5.0, 10.0
#: bar (h)'s own threshold, and `lcdm`'s measured value for the comparison it asks for
DRIFT_BAR, LCDM_DRIFT_RATIO = 1.0, 2.58


def _amp(m, F, d):
    den = float(m @ F @ m)
    return float(m @ F @ d) / den if den > 0 else float('nan')


def main():
    print(__doc__)
    print('=' * 104)
    D = json.load(io.open(os.path.join(HERE, 'delta_cr.json'), encoding='utf-8'))
    P = D['points']
    missing = [t for t in ('%s%s_S030' % (k, s) for k in KEYS4 for s in ('p', 'm'))
               if t not in P]
    if missing:
        print("  ⛔ 60's cr Σ = 0.30 points are not all in delta_cr.json: %s" % ', '.join(missing))
        print('     ② stays NOT MEASURED, exactly as READING ③ registered it.')
        return 1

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
            #: ── the FULL-SPECTRUM `cr` emulator's own error at the same point ───────────────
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

    print('\n  ── ② δ_cr EXPANDED AND READ AT THE EIGHT Σ = 0.30 DIRECTIONS ' + '─' * 32)
    print('  %-12s | %-26s | %-26s | %s'
          % ('point', 'δ_cr, fractional ⒤', 'δ_cr, absolute ⒥', 'the full cr spectrum'))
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
        print('\n  %s %s: worst max|Δδ|/σ = %.4f (bar %.2f / reject %.2f), worst chi2 = %.3f '
              '(bar %.1f / reject %.1f),\n      worst bandpower miss = %.4f sigma (bar %.2f), '
              'worst factor against the full spectrum = %.2f in max and %.2f in chi2'
              % (mode.upper(), verdict[mode]['call'], ms, ACCEPT_SIGMA, REJECT_SIGMA, mc,
                 ACCEPT_CHI2, REJECT_CHI2, mb, ACCEPT_BP, fs, fc))

    #: ── ②'s OWN QUANTITY: THE Σ-DRIFT OF δ_cr's RESPONSE, BAR (h) ───────────────────────────
    print('\n  ── ② THE Σ-DRIFT OF δ_cr\'s RESPONSE, BAR (h) ' + '─' * 48)
    drift = []
    for k in KEYS4:
        r0 = (dc('%sp' % k) - dc('%sm' % k)) / 2.0
        r30 = (dc('%sp_S030' % k) - dc('%sm_S030' % k)) / 2.0
        c0 = (dc('%sp' % k) - 2.0 * d0c + dc('%sm' % k)) / 2.0
        c30 = (dc('%sp_S030' % k) - 2.0 * base_c(0.30) + dc('%sm_S030' % k)) / 2.0
        l0 = (dl('%sp' % k) - dl('%sm' % k)) / 2.0
        l30 = (dl('%sp_S030' % k) - dl('%sm_S030' % k)) / 2.0
        d_s = float(np.max(np.abs(r30 - r0) / sig))
        s_s = float(np.max(np.abs(r0) / sig))
        drift.append(dict(key=k, first_order_drift_sigma=d_s, first_order_scale_sigma=s_s,
                          first_order_ratio=(d_s / s_s if s_s else None),
                          second_order_drift_sigma=float(np.max(np.abs(c30 - c0) / sig)),
                          second_order_scale_sigma=float(np.max(np.abs(c0) / sig)),
                          lens_drift_bp_sigma=float(np.max(np.abs(l30 - l0) / bp_sig)),
                          lens_scale_bp_sigma=float(np.max(np.abs(l0) / bp_sig))))
        print('  %-4s first order: the response moves %.4f sigma between Σ = 0 and 0.30 on a '
              'response of %.4f  (ratio %.4f);\n       second order: %.4f on %.4f;  lensing: '
              '%.4f on %.4f bandpower sigma'
              % (k, d_s, s_s, drift[-1]['first_order_ratio'],
                 drift[-1]['second_order_drift_sigma'], drift[-1]['second_order_scale_sigma'],
                 drift[-1]['lens_drift_bp_sigma'], drift[-1]['lens_scale_bp_sigma']))
    #: ── ②'s EVIDENCE THAT THE MISS IS ONE COMMON VECTOR AND NOT A PARAMETER RESPONSE ────────
    #: *A response that does not depend on WHICH parameter moved is not a parameter response.  The
    #: even part of each +/- pair, minus the Sigma = 0.30 centre, is recorded here for all four
    #: directions, with their pairwise correlations and their common mean, and the CONTROL's own
    #: even part beside it -- the control being live CAMB, the same code at every point.*
    ev = {}
    for k in KEYS4:
        ev[k] = ((dc('%sp_S030' % k) + dc('%sm_S030' % k)) / 2.0 - base_c(0.30)) / sig
    cvec = np.mean([ev[k] for k in KEYS4], axis=0)
    cors = []
    for i, a in enumerate(KEYS4):
        for b in KEYS4[i + 1:]:
            cors.append(dict(pair='%s-%s' % (a, b),
                             corr=float(np.dot(ev[a], ev[b]) / np.linalg.norm(ev[a])
                                        / np.linalg.norm(ev[b])),
                             max_diff=float(np.max(np.abs(ev[a] - ev[b])))))
    common = dict(max_sigma=float(np.max(np.abs(cvec))), rms_sigma=float(np.sqrt(np.mean(cvec ** 2))),
                  corr_lo=min(c['corr'] for c in cors), corr_hi=max(c['corr'] for c in cors),
                  pairs=cors,
                  residual_after_common={k: dict(max_sigma=float(np.max(np.abs(ev[k] - cvec))),
                                                 rms_sigma=float(np.sqrt(np.mean((ev[k] - cvec) ** 2))),
                                                 even_max_sigma=float(np.max(np.abs(ev[k]))))
                                        for k in KEYS4})
    #: the control's own even part, at both sums -- physics, with no leg in it
    ctl = {}
    for k in KEYS4:
        def mc(t):
            return P[t]['amp_camb'] * np.asarray(P[t]['m_camb'], float)
        e0 = ((mc('%sp' % k) + mc('%sm' % k)) / 2.0 - mc('S000')) / sig
        e3 = ((mc('%sp_S030' % k) + mc('%sm_S030' % k)) / 2.0 - mc('S030')) / sig
        ctl[k] = dict(even_S000=float(np.max(np.abs(e0))), even_S030=float(np.max(np.abs(e3))))
    print('\n  ── ②\'s EVIDENCE: IS THE MISS A PARAMETER RESPONSE AT ALL? ' + '─' * 42)
    print('  the four even parts at Σ = 0.30 are pairwise correlated %.4f to %.4f, and their common '
          'mean is %.4f σ in max, %.4f rms'
          % (common['corr_lo'], common['corr_hi'], common['max_sigma'], common['rms_sigma']))
    for k in KEYS4:
        r = common['residual_after_common'][k]
        print('  %-4s even part %.4f σ; after the common vector is removed %.4f σ max, %.4f rms; '
              'the CONTROL\'s own even part %.4f at Σ = 0 and %.4f at Σ = 0.30'
              % (k, r['even_max_sigma'], r['max_sigma'], r['rms_sigma'],
                 ctl[k]['even_S000'], ctl[k]['even_S030']))

    worst_ratio = max(d['first_order_ratio'] for d in drift)
    worst_drift = max(d['first_order_drift_sigma'] for d in drift)
    worst_abs = max(r['absolute']['max_sigma'] for r in rows)
    print('\n  bar (h)\'s quantity: the worst first-order drift RATIO is %.4f against its bar of '
          '%.2f (on `lcdm` it was %.2f), and it sits %.1f%% ABOVE its own bar. ⚭ BOTH ENDS '
          'OF THIS DRIFT NOW SIT AT THE SAME N_eff -- `(65)` `①` repointed the Σ = 0 end onto '
          'the matched `_r8002` twins -- so the straddle that made `r8013` record this NOT '
          'MEASURED is gone and `_bars.py` adjudicates it AS MEASURED, though not here.'
          % (worst_ratio, DRIFT_BAR, LCDM_DRIFT_RATIO,
             100.0 * abs(worst_ratio - DRIFT_BAR)))
    print('  the worst first-order drift is %.4f sigma and the absolute reading\'s worst miss is '
          '%.4f: %s' % (worst_drift, worst_abs,
                        'the drift ACCOUNTS for the miss' if worst_drift >= 0.5 * worst_abs
                        else 'the drift does NOT account for the miss -- the quadratic does'))

    out = dict(revision='r8019', arm=ARM,
               item='② the Σ-drift of δ_cr\'s response, and ⓪ᵇ read at the eight Σ = 0.30 points',
               bank=D.get('cr_S030_bank'),
               drift=drift, worst_drift_sigma=float(worst_drift),
               worst_first_order_ratio=float(worst_ratio),
               drift_bar=DRIFT_BAR, lcdm_drift_ratio=LCDM_DRIFT_RATIO,
               bar=dict(accept_sigma=ACCEPT_SIGMA, accept_chi2=ACCEPT_CHI2, accept_bp=ACCEPT_BP,
                        reject_sigma=REJECT_SIGMA, reject_chi2=REJECT_CHI2,
                        factor_sigma=FACTOR_SIGMA, factor_chi2=FACTOR_CHI2),
               rows=rows, verdict=verdict, common_even=common, control_even=ctl)
    with io.open(os.path.join(HERE, 'validation_cr.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    print('\n  written: validation_cr.json')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
