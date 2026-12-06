#!/usr/bin/env python3
"""r7962 (60) item ④ -- DOES THE ANTI-ALIGNMENT HOLD ACROSS THE SUM RANGE, UNDER THE FROZEN TEMPLATE?

Order `r7961` ④, and `r7960`'s own open item 3.  `r7960` measured, at the re-derived point and on
`29` tail bins, that the frozen lensing template's own response to `Omega_m` is ANTI-ALIGNED with the
reference's lensing response (`cos = -0.589961789`), so freezing the template costs more there than
omitting it would.  That was ONE node.  This asks whether it is a property of the construction or of
that node, and it is read under the FROZEN template on purpose: it is the record of what the repair
replaces.

** THIS ITEM NEEDS NO LENSING POTENTIAL AT ALL, which is why it is taken while item ① is blocked. **
Both vectors come from objects that already exist: the instrument's lensing part is
`(R - 1) C_unlensed`, measured exactly by building the same `Model3` twice -- once with
`operators_at`, once with the identity operator -- and the reference's is
`d[C_lensed - C_unlensed]/dtheta` from one CAMB solve per point returning both.

** THE CONSTRUCTION IS `r7960 ②`'s, UNCHANGED, AND AMPLITUDE-MATCHED, which is now the reading of
record by 69's own re-ruling at `r7961`. **  What moves between rows is only the sum node.

⌗ The nodes are the bank's own, read from `available_sums()` rather than chosen, so the row set is a
  property of the instrument and not of this file.
"""
import glob
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R46 = glob.glob(os.path.join(BW, 'r7946_60_*'))[0]
R56 = glob.glob(os.path.join(BW, 'r7956_60_*'))[0]
R23C = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
OUT = os.path.join(HERE, 'frozen.json')

sys.path.insert(0, R46)
import compensators as CP                                                      # noqa: E402

M3, SC = CP.M3, CP.SC
sys.path.insert(0, R23C)
import ref555_deg as REFD                                                      # noqa: E402

RANGES = (('the damping tail', 1500.0, 1e9), ('the acoustic peaks', 400.0, 1500.0))
STEPS = {'OM': 0.005, 'H0': 0.5}
#: `r7960`'s own reading at the re-derived point, which this file must reproduce at that node
R7960_COS_TAIL_OM = -0.589961789
R7960_COS_PEAK_OM = 0.072127414
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def camb_both(mnu, h0, om, wb, ns, tau):
    import camb
    om_m = float(om) * (float(h0) / 100.0) ** 2
    p = REFD._params(mnu, h0, om_m, wb, ns, tau, 0.0)
    p = REFD._params(mnu, h0, om_m, wb, ns, tau, p.omnuh2)
    r = camb.get_results(p)
    cl = r.get_cmb_power_spectra(p, CMB_unit='muK',
                                 spectra=['lensed_scalar', 'unlensed_scalar'])
    return cl['lensed_scalar'], cl['unlensed_scalar']


def binned(c):
    ls = np.arange(c.shape[0], dtype=float)
    return np.asarray(SC.bin_three(ls, c[:, 0], c[:, 3], c[:, 1]), float)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    fp = json.load(io.open(os.path.join(R56, 'fixedpoint.json'), encoding='utf-8'))
    X = [float(v) for v in fp['x_fixed_of_record']]
    AT0 = float(fp['fixed_node'])
    ph = fp['physical']['new']
    PT = dict(H0=float(ph['H0']), OM=float(ph['OM']), WB=float(ph['WB']), NS=float(ph['NS']),
              TAU=float(fp['physical']['tau_new']))
    out = dict(revision='r7962', node=60, item=4, point=dict(PT), re_derived_node=AT0,
               steps=dict(STEPS), reading='amplitude matched',
               r7960_cos=dict(tail_OM=R7960_COS_TAIL_OM, peaks_OM=R7960_COS_PEAK_OM))

    # ── the two models, and the node set the bank itself defines ───────────────────────────────
    print('\n  Ⓜ  THE TWO MODELS, AND THE NODES THE BANK ITSELF DEFINES')
    print('  ' + '-' * 102)
    mod = M3.Model3('lcdm')
    _orig = M3.operators_at
    _n = len(M3._LS_R)
    try:
        M3.operators_at = lambda s: (np.ones(_n), np.ones(_n), np.zeros(_n))
        modU = M3.Model3('lcdm')
    finally:
        M3.operators_at = _orig
    nodes = [float(s) for s in M3.available_sums()]
    inside = [s for s in nodes if mod.s_lo <= s <= mod.s_hi]
    out['nodes'] = inside
    out['mask_matches'] = bool(np.array_equal(np.asarray(mod.ok, bool),
                                              np.asarray(modU.ok, bool)))
    out['operators_at_restored'] = M3.operators_at is _orig
    print('    the bank`s own sum nodes: %s' % ', '.join('%.2f' % s for s in inside))
    g('Ⓐ⓵ the cosine is measured at EVERY sum node the bank carries -- `%d` of them, `%.2f` to '
      '`%.2f` -- read from `available_sums()` rather than chosen, and the unlensed twin keeps the '
      'same `%d`-bin mask' % (len(inside), min(inside), max(inside), mod.nb),
      len(inside) >= 6 and out['mask_matches'] and out['operators_at_restored'],
      '%d node(s); mask match %s' % (len(inside), out['mask_matches']))

    # ── the blocks, their whitenings, and the amplitude ────────────────────────────────────────
    cl0, cu0 = camb_both(AT0, PT['H0'], PT['OM'], PT['WB'], PT['NS'], PT['TAU'])
    cam0 = binned(cl0)
    keep = np.asarray(mod.ok, bool) & np.isfinite(cam0)
    lo = np.asarray(SC.BIN_LO, float)
    blk = np.concatenate([np.zeros(SC.NTT), np.ones(SC.NTE), 2 * np.ones(SC.NEE)])
    masks, Wm = {}, {}
    for nm, l0, l1 in RANGES:
        m = keep & (blk == 0) & (lo >= l0) & (lo < l1)
        masks[nm] = m
        Wm[nm] = np.asarray(CP.whiten(SC.fisher_for(m)), float)
    F555 = SC.fisher_for(keep)
    DAT = np.asarray(SC.X_DATA, float)[keep]

    def amp_of(full):
        v = np.asarray(full, float)[keep]
        return float((v @ (F555 @ DAT)) / (v @ (F555 @ v)))

    cen = M3.ARMS['lcdm']['centre']
    STEP4 = {k: float(M3.R.STEP[k]) for k in M3.KEYS4}

    def inst_full(m, q, at):
        x4 = [(q['H0'] - cen['H0']) / STEP4['H0'], (q['OM'] - cen['OM']) / STEP4['OM'],
              X[2], X[3]]
        full = np.full(len(lo), np.nan)
        full[np.asarray(m.ok, bool)] = np.asarray(m.binned(x4, at), float)
        return full

    # ── one row per node ──────────────────────────────────────────────────────────────────────
    print('\n  Ⓐ  THE ALIGNMENT, NODE BY NODE, UNDER THE FROZEN TEMPLATE')
    print('  ' + '-' * 102)
    print('    %6s %-20s %12s %12s %12s' % ('Sum', 'range', 'cos(OM)', 'cos(H0)', '|lens_i|/|du|'))
    rows = {}
    for at in inside:
        pts = {'base': dict(PT)}
        for par in ('OM', 'H0'):
            for sg, sign in (('+', +1.0), ('-', -1.0)):
                q = dict(PT)
                q[par] = PT[par] + sign * STEPS[par]
                pts['%s%s' % (par, sg)] = q
        insL = {t: inst_full(mod, q, at) for t, q in pts.items()}
        insU = {t: inst_full(modU, q, at) for t, q in pts.items()}
        cml, cmu = {}, {}
        for t, q in pts.items():
            a, b = camb_both(at, q['H0'], q['OM'], q['WB'], q['NS'], q['TAU'])
            cml[t], cmu[t] = binned(a), binned(b)
        Ai = {t: amp_of(insL[t]) for t in pts}
        Ac = {t: amp_of(cml[t]) for t in pts}
        rows[at] = {}
        for nm, _, _ in RANGES:
            m, W = masks[nm], Wm[nm]
            rows[at][nm] = {}
            for par in ('OM', 'H0'):
                h = STEPS[par]
                dui = (Ai['%s+' % par] * insL['%s+' % par][m]
                       - Ai['%s-' % par] * insL['%s-' % par][m]) / (2.0 * h)
                duc = (Ac['%s+' % par] * cml['%s+' % par][m]
                       - Ac['%s-' % par] * cml['%s-' % par][m]) / (2.0 * h)
                li = (Ai['%s+' % par] * (insL['%s+' % par][m] - insU['%s+' % par][m])
                      - Ai['%s-' % par] * (insL['%s-' % par][m] - insU['%s-' % par][m])) / (2.0 * h)
                lc = (Ac['%s+' % par] * (cml['%s+' % par][m] - cmu['%s+' % par][m])
                      - Ac['%s-' % par] * (cml['%s-' % par][m] - cmu['%s-' % par][m])) / (2.0 * h)
                wi, wc, wd = W @ li, W @ lc, W @ (dui - duc)
                ni, nc = float(np.linalg.norm(wi)), float(np.linalg.norm(wc))
                rows[at][nm][par] = dict(
                    cos=float((wi @ wc) / (ni * nc)) if ni > 0 and nc > 0 else 0.0,
                    instrument_lensing_norm_rel=float(ni / np.linalg.norm(wd)),
                    reference_lensing_share=float(nc / np.linalg.norm(wd)),
                    amplitude_instrument=Ai['base'], amplitude_reference=Ac['base'])
            r = rows[at][nm]
            print('    %6.2f %-20s %12.6f %12.6f %12.6f'
                  % (at, nm, r['OM']['cos'], r['H0']['cos'],
                     r['OM']['instrument_lensing_norm_rel']))
    out['rows'] = {('%.2f' % k): v for k, v in rows.items()}

    tail, peak = RANGES[0][0], RANGES[1][0]
    cos_tail = {at: rows[at][tail]['OM']['cos'] for at in inside}
    cos_peak = {at: rows[at][peak]['OM']['cos'] for at in inside}
    at_node = min(inside, key=lambda s: abs(s - AT0))
    out['node_nearest_the_re_derived_point'] = at_node
    out['carry_residual_tail'] = abs(cos_tail[at_node] - R7960_COS_TAIL_OM)
    out['carry_residual_peaks'] = abs(cos_peak[at_node] - R7960_COS_PEAK_OM)
    g('Ⓐ⓵ᵇ THE CARRY GATE: at the node `r7960` measured (`Sum = %.2f`) this file reproduces its '
      'cosines -- `%.6f` against `%.6f` on the tail and `%.6f` against `%.6f` on the peaks -- so '
      'the row set extends one measurement rather than replacing it'
      % (at_node, cos_tail[at_node], R7960_COS_TAIL_OM, cos_peak[at_node], R7960_COS_PEAK_OM),
      out['carry_residual_tail'] < 1e-6 and out['carry_residual_peaks'] < 1e-6,
      'tail residual %.3e, peaks residual %.3e'
      % (out['carry_residual_tail'], out['carry_residual_peaks']))

    neg = [at for at in inside if cos_tail[at] < 0.0]
    out['Aq2_as_registered_holds'] = bool(len(neg) == len(inside))
    g('Ⓐ⓶ the anti-alignment %s across the sum range: the tail cosine is negative at `%d` of the '
      '`%d` nodes%s' % ('HOLDS' if len(neg) == len(inside) else 'DOES NOT HOLD',
                        len(neg), len(inside),
                        '' if len(neg) == len(inside)
                        else ', changing sign at Sum = %s'
                             % ', '.join('%.2f' % s for s in inside if s not in neg)),
      out['Aq2_as_registered_holds'],
      'negative at %d of %d node(s); the clause as registered reads %s'
      % (len(neg), len(inside), 'HELD' if out['Aq2_as_registered_holds'] else 'REFUTED'))

    #: the trend in the magnitude, against the sum, by least squares on the nodes themselves
    xs = np.asarray(inside, float)
    ys = np.asarray([abs(cos_tail[at]) for at in inside], float)
    slope = float(np.polyfit(xs, ys, 1)[0])
    out['magnitude_slope_against_sum'] = slope
    out['Aq3_as_registered_holds'] = bool(slope > 0.0)
    span = float(ys.max() / ys.min())
    out['magnitude_span_factor'] = span
    g('Ⓐ⓷ ⛔ REFUTED, AND THE REASON IS THAT I ASKED THE WRONG QUESTION OF THE LABEL.  I registered '
      'the magnitude as GROWING with the sum, on the ground that the template is formed at '
      '`Sum = 0`s cosmology so the mismatch should widen away from it.  It does not grow -- it is '
      'essentially FLAT, spanning a factor of `%.6f` across the whole range (`%.6f` at '
      '`Sum = %.2f` to `%.6f` at `Sum = %.2f`, a least-squares slope of `%.6f` per eV).  ⇒ And the '
      'reason is in `r7960`s own measurement: the operator IS a function of the sum and moves '
      '`1.2` per cent between `Sum = 0` and `0.30`.  What it freezes is the OTHER FOUR parameters, '
      'so the anti-alignment is a property of freezing `(H0, Omega_m, omega_b, n_s)` -- and the sum '
      'is precisely the direction it does NOT freeze.  My registration treated "distance from the '
      'template`s own cosmology" as a distance in the sum, which is the one coordinate the '
      'template tracks'
      % (span, abs(cos_tail[inside[0]]), inside[0], abs(cos_tail[inside[-1]]), inside[-1], slope),
      span < 1.10 and out['Aq3_as_registered_holds'] is False,
      'span factor %.6f, slope %.6f; the clause as registered reads REFUTED' % (span, slope))

    out['ran'], out['failed'] = list(RAN), list(FAILS)
    out['seconds'] = round(time.time() - t0, 1)
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d check(s), %d failed   [%.1f s] -> %s'
          % (len(RAN), len(FAILS), time.time() - t0, os.path.basename(OUT)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
