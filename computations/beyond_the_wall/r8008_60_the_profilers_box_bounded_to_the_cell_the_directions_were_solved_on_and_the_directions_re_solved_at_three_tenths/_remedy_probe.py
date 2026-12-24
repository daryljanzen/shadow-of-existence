# -*- coding: utf-8 -*-
"""r8008 (60) item ② THIRD PART — WHY THE REMEDY MOVES THE LIMIT SO LITTLE: THE POINTWISE TEST.

The remedy takes only `5.65` meV off the unbounded limit of record and `4.72` off the hull-bounded
one, where `cc66`'s `r8005` localisation credits the carried response with `82` per cent of a
`+31.4` shortfall at `Σ = 0.30`.  *Those two statements are about DIFFERENT THINGS and this file
measures both on the same instrument, so that `③` is proposed from a measurement and not from the
gap between two numbers that were never the same quantity:*

  ⓐ **the correction's size against the coefficient it corrects**, direction by direction, at the
    sum it was measured at -- because `2.4e-07` is a quarter of its coefficient or a millionth of
    it, and nothing in `remedy.json` says which;
  ⓑ **`Δχ² = remedied − plain` AT THE PROFILER'S OWN LANDED POINTS**, node by node, which is the
    quantity `cc66` measured -- no re-profiling, the recorded `x_at_node` read back;
  ⓒ the same at the hull-bounded landed points, which is where `②`'s own reads stand.

⌗ If ⓑ is large where the limit barely moved, the limit's stillness is the PROFILER RE-OPTIMISING,
  not the remedy failing to bite -- and that is `③`'s own candidate, measured rather than guessed.

    NODE=60 python3 _remedy_probe.py          writes `remedy_probe.json`
"""
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import _box as B                                                             # noqa: E402
import _remedy as R                                                          # noqa: E402


def main():
    import limits_nuhier as LN                                               # noqa: E402
    print(__doc__)
    print('=' * 104)
    os.makedirs(B.WORK, exist_ok=True)
    LN.CARRY_POL = os.path.join(LN.BANK, B.BANKS['carry_pol'])
    LN.CARRY_PP = os.path.join(LN.BANK, B.BANKS['carry_pp'])
    LN.NEW_POL = os.path.join(LN.BANK, B.BANKS['new_pol'])
    LN.NEW_PP = os.path.join(LN.BANK, B.BANKS['new_pp'])
    LN.WORK = B.WORK
    LN.OUT_POL = os.path.join(B.WORK, 'pol_full')
    LN.OUT_PP = os.path.join(B.WORK, 'pp_full')
    os.environ['POL_DIR'] = LN.OUT_POL
    os.environ['PPGRID'] = LN.OUT_PP
    LN.assemble()

    sys.path.insert(0, B.R7846)
    import model6 as M6                                                      # noqa: E402
    import model3 as M3                                                      # noqa: E402
    sys.path.insert(0, B.R7870)
    import envelope_closed as EC                                             # noqa: E402
    B.M6 = M6

    def _mod():
        m = M6.Model6('lcdm')
        raw = m.amp_cmb
        m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
        return m

    plain, fixed = _mod(), _mod()
    g_before = {k: np.asarray(plain.cmb.g[k](R.SREF), float) for k in R.KEYS4}
    h_before = {k: np.asarray(plain.cmb.h[k](R.SREF), float) for k in R.KEYS4}
    ppg_before = {k: np.asarray(plain.pp_g[k], float) for k in R.KEYS4}
    moved = R.remedy(fixed, M3)

    rec = {'revision': 'r8008', 'item': '② third part: the pointwise test',
           'sref': R.SREF, 'scale': {}, 'pointwise': {}, 'gates': {}}

    # ── the two registered gates, re-derived here so a receipt can pin them from a TRACKED file ──
    x0 = [0.3566, -0.5766, 0.0402, -0.0421]
    rec['gates']['inert_at_zero'] = {'plain': float(plain.cmb.chi2_cmb(x0, 0.0)),
                                     'remedied': float(fixed.cmb.chi2_cmb(x0, 0.0))}
    worst = 0.0
    for j, k in enumerate(R.KEYS4):
        v = [0.0, 0.0, 0.0, 0.0]
        v[j] = 1.0
        m_series = np.asarray(fixed.cmb.binned(v, R.SREF), float)
        pt = R._load_pol(R.POL30, 'lcdm', '%sp_S030' % k)
        ops_p = M3.operators_at(R.SREF, {k: +1.0}) if M3.LIVELENS else M3.operators_at(R.SREF)
        m_bank = np.asarray(M3._bin_through(ops_p, *pt), float)[fixed.cmb.ok]
        den = np.maximum(np.abs(m_bank), 1e-300)
        worst = max(worst, float(np.max(np.abs(m_series - m_bank) / den)))
    rec['gates']['vertex_identity_worst_rel'] = worst
    print('\n  the two gates, re-derived: inert at zero %r == %r;  vertex identity %.3e'
          % (rec['gates']['inert_at_zero']['plain'],
             rec['gates']['inert_at_zero']['remedied'], worst))

    # ── ⓐ the correction against the coefficient it corrects ─────────────────────────────────────
    print('\n  ⓐ THE CORRECTION AGAINST THE COEFFICIENT IT CORRECTS, AT Σ = 0.30')
    print('  ' + '-' * 104)
    print('    %-4s %14s %14s %10s   %14s %14s %10s'
          % ('dir', 'max|g|', 'max|dg|', 'ratio', 'max|pp_g|', 'max|d pp_g|', 'ratio'))
    for k in R.KEYS4:
        gb = float(np.max(np.abs(g_before[k])))
        hb = float(np.max(np.abs(h_before[k])))
        pb = float(np.max(np.abs(ppg_before[k])))
        dg = moved['cmb_dg'][k]
        dh = moved['cmb_dh'][k]
        dp = moved['pp_dg'][k]
        rec['scale'][k] = {'max_g': gb, 'max_dg': dg, 'ratio_g': dg / gb if gb else None,
                           'max_h': hb, 'max_dh': dh, 'ratio_h': dh / hb if hb else None,
                           'max_pp_g': pb, 'max_d_pp_g': dp,
                           'ratio_pp_g': dp / pb if pb else None}
        print('    %-4s %14.6e %14.6e %9.3f%%   %14.6e %14.6e %9.3f%%'
              % (k, gb, dg, 100.0 * dg / gb if gb else float('nan'),
                 pb, dp, 100.0 * dp / pb if pb else float('nan')))

    # ── ⓑ,ⓒ Δχ² at the recorded landed points, with NO re-profiling ─────────────────────────────
    import lensing_like as LL                                                # noqa: E402
    box = json.load(io.open(os.path.join(HERE, 'box.json'), encoding='utf-8'))
    #: `r8002`'s own UNBOUNDED landed points, which is where `cc66`'s `r8005` read the shortfall,
    #: and `①`'s hull-bounded ones, which is where `②`'s own reads stand
    srcs = {'r8002 unbounded, CMB half': box['r8002']['cmb']['x_at_node'],
            '① hull-bounded, full score': box['whole']['hull']['x_at_node']}

    for label, xs in srcs.items():
        print('\n  Δχ² = REMEDIED − PLAIN AT THE RECORDED LANDED POINTS (%s)' % label)
        print('  ' + '-' * 104)
        print('    %8s %16s %16s %16s' % ('Sum', 'CMB half', 'lensing half', 'the whole score'))
        out = {}
        for key in sorted(xs, key=lambda t: float(t)):
            s = float(key)
            rawx = list(xs[key])
            #: the recorded vector is `x4` and `tau`; the node itself carries `s`
            x4 = rawx[:4]
            x6 = list(x4) + [s, float(rawx[4])]
            row = {}
            for which in ('cmb', 'lens'):
                a = B.Half(plain, which, LL, bound='none')
                b = B.Half(fixed, which, LL, bound='none')
                row[which] = float(b.chi2(x6)) - float(a.chi2(x6))
            wa, wb = B.Whole(plain, bound='none'), B.Whole(fixed, bound='none')
            row['whole'] = float(wb.chi2(x6)) - float(wa.chi2(x6))
            row['l1'] = float(np.sum(np.abs(x4)))
            out[key] = row
            print('    %8.3f %16.4f %16.4f %16.4f' % (s, row['cmb'], row['lens'], row['whole']))
        rec['pointwise'][label] = out

    with io.open(os.path.join(HERE, 'remedy_probe.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  written: remedy_probe.json')
    return 0


if __name__ == '__main__':
    sys.path.insert(0, B.R7884)
    sys.exit(main())
