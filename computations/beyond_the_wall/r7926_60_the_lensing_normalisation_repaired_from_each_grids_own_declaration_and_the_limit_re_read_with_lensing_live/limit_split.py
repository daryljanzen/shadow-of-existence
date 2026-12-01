#!/usr/bin/env python3
"""** ITEM ③: THE RE-READ LIMIT's chi^2 SPLIT BY TERM, AND WHERE THE MINIMUM NOW SITS. **

Order `r7925` ③: *the control's limit re-read on the composite with lensing live, calibrated and
minimised, against `30.56` and `54.00`; the split by term at `0`, `0.06`, `0.15` and `0.30` beside
`cc66`'s `㉕②`; and say where the minimum now sits.*

The limit itself is read by `limits_nuhier.py`, **imported whole and unmodified** — the file of
record, whose five plumbing gates this read passes.  This module reads its record and splits the
total at the four ordered sums, at that profile's OWN banked points.

⛭ ** THE ONE CONVENTION THAT HAS TO BE CARRIED ACROSS, OR THE SPLIT IS NOT THE LIMIT's. **
`limits_nuhier.main()` scores through a wrapper that HALVES `amp_cmb`.  The repaired lensing
prediction is proportional to that same fitted amplitude, so the halving reaches the lensing half
too — and it must, because the lensing term is `AMP`'s and not a second amplitude's.  *A split
computed on the raw model would be a different object, which is the `r7924` bite one level down:
which amplitude a half reads is a fact to be carried, not a default to be inherited.*
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
_R84 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
COMPOSITE = os.path.join(_R84, '_legs', 'pol_full')
PPFULL = os.path.join(_R84, '_legs', 'pp_full')
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7888 = glob.glob(os.path.join(BW, 'r7888_60_*'))[0]
NEWREC = os.path.join(_R84, 'limits_nuhier.json')
SUMS = (0.0, 0.06, 0.15, 0.30)
#: `cc66`'s `㉕②`, quoted from `69`'s own relay in `FOR_60.md` at `r7925` -- the reference's
#: lensing term at the same four sums, which RISES where this instrument's falls
CC66_LENS = (8.98, 9.73, 12.85, 23.09)
#: the two numbers the order says to read against, and the limit of record this replaces
REF_MEV = (30.56, 54.00)
OLD_CALIB_MEV = 193.54530379137307
OLD_MIN_AT = 0.06

os.environ['POL_DIR'] = COMPOSITE
os.environ['PPGRID'] = PPFULL
sys.path.insert(0, R7846)
sys.path.insert(0, HERE)
import lensing_like as LL                                                    # noqa: E402
import model6 as M6                                                          # noqa: E402

FAILS, RAN = [], []


def g(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return ok


def halved():
    """`limits_nuhier.main()`'s own scorer: `Model6` with `amp_cmb` halved, and nothing else"""
    m = M6.Model6('lcdm')
    raw = m.amp_cmb
    m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
    return m


def main():
    if not os.path.isfile(NEWREC):
        print('  ⛔ %s does not exist yet: the limit read has not finished.' % NEWREC)
        print('     ** NOTHING IS REPORTED. ** This module reads a record; it does not guess one.')
        return 2
    new = json.load(io.open(NEWREC, encoding='utf-8'))
    #: ⛔⛭ ** THE RECORD MUST SAY THE REPAIR WAS IN FORCE, OR IT IS REFUSED. **  *`limits_nuhier.py`
    #:   writes its record BESIDE ITSELF and rewrites it on every run, including runs that predate
    #:   this repair — and a first form of this module read exactly such a byproduct and printed a
    #:   split off it.  So the record is required to carry the lensing units `r7926` added to its
    #:   plumbing stamp, and an unstamped record is a stale one by construction.*
    st = (new.get('plumbing') or {})
    if 'lensing_units' not in st:
        print('  ⛔ %s carries NO lensing-units stamp, so it is a PRE-REPAIR record.' % NEWREC)
        print('     ** NOTHING IS REPORTED. ** Re-run limits_nuhier.py on the repaired scorer.')
        return 2
    if st.get('lensing_units') != 'DECLARED_ABSOLUTE':
        print('  ⛔ %s was read on a %r grid, not the absolute composite.'
              % (NEWREC, st.get('lensing_units')))
        return 2
    old = json.load(io.open(os.path.join(R7888, 'limit_on_runner_grid.json'), encoding='utf-8'))

    mod = halved()
    out = dict(amp_prim=mod.pp_amp_prim, units=mod.pp_units,
               reference_meV=list(REF_MEV), old_calibrated_meV=OLD_CALIB_MEV,
               old_min_at=OLD_MIN_AT, cc66_lensing_at_four_sums=list(CC66_LENS))

    g('Ⓛ⓵ the record ITSELF stamps the repaired, ABSOLUTE grid, and all its plumbing gates passed',
      st.get('lensing_units') == 'DECLARED_ABSOLUTE' and not new.get('gates_failed')
      and abs(float(st.get('lensing_amp_prim', 0.0)) - mod.pp_amp_prim) < 1e-24,
      'stamped %s at amp_prim %.9e, failed %s'
      % (st.get('lensing_units'), float(st.get('lensing_amp_prim', float('nan'))),
         new.get('gates_failed') or 'none'))

    for which in ('calibrated', 'minimised'):
        c, o = new[which], old[which]
        out[which] = dict(crossing_meV=float(c['crossing_meV']), min_at=float(c['min_at']),
                          passes=int(c['passes']), monotonic_above_min=bool(
                              c.get('monotonic_above_min')), dips=c.get('dips'),
                          totals=[float(v) for v in c['totals']],
                          sums=[float(v) for v in c['sums']],
                          was_crossing_meV=float(o['crossing_meV']), was_min_at=float(o['min_at']))
        print('\n  %s:  crossing %.4f meV (was %.4f),  minimum at %.3f eV (was %.3f)'
              % (which.upper(), c['crossing_meV'], o['crossing_meV'], c['min_at'], o['min_at']))

    cal = out['calibrated']
    #: ⚠ THE REGISTERED DIRECTION, Ⓑ⓵.  *Registered STRONG as the reading that makes this seat's
    #:   limit WORSE against the reference, on Ⓐ⓶'s sign alone.*
    g('Ⓑ⓵ the calibrated crossing moved UP, away from the reference`s numbers',
      cal['crossing_meV'] > OLD_CALIB_MEV,
      '%.4f meV against %.4f, and against the reference`s %.2f / %.2f'
      % (cal['crossing_meV'], OLD_CALIB_MEV, REF_MEV[0], REF_MEV[1]))
    g('Ⓑ⓶ the minimum left 0.06 eV upward',
      cal['min_at'] > OLD_MIN_AT + 1e-9, 'now %.3f eV, was %.3f' % (cal['min_at'], OLD_MIN_AT))

    # ── the split by term, at the NEW profile's own banked points ────────────────────────────────
    NODES = {float(k): [float(v) for v in vv] for k, vv in new['calibrated']['x_at_node'].items()}
    g('Ⓣ⓵ the four ordered sums are banked nodes of the RE-READ profile',
      all(s in NODES for s in SUMS), 'nodes %s' % ', '.join('%.2f' % k for k in sorted(NODES)))
    rows = []
    for s in SUMS:
        x = NODES[s]
        x4, tau = np.asarray(x[:4], float), float(x[4])
        x6 = list(x[:4]) + [float(s), tau]
        tot = float(mod.chi2(x6, bao=True, lensing=True, tau_prior=True))
        cmb = float(mod.chi2(x6, bao=False, lensing=False, tau_prior=False))
        lens = float(mod.chi2(x6, bao=False, lensing=True, tau_prior=False)) - cmb
        bao = float(mod.chi2(x6, bao=True, lensing=False, tau_prior=False)) - cmb
        tau_t = float(mod.chi2(x6, bao=False, lensing=False, tau_prior=True)) - cmb
        m = np.asarray(mod.pp_model(x4, s, tau), float)
        rows.append(dict(sum=s, total=tot, cmb=cmb, lensing=lens, bao=bao, tau=tau_t,
                         reconstruction=cmb + lens + bao + tau_t - tot,
                         pred_over_data_median=float(np.median(m / LL.DATA))))
        print('    Sum %.2f  total %.6f  CMB %.6f  lensing %.6f  BAO %.6f  tau %.6f   pred/data %.6f'
              % (s, tot, cmb, lens, bao, tau_t, rows[-1]['pred_over_data_median']))
    out['split'] = rows

    g('Ⓣ⓶ the four terms RECONSTRUCT the total at every node, so the split is a decomposition',
      max(abs(r['reconstruction']) for r in rows) < 1e-6,
      'worst residual %.3e' % max(abs(r['reconstruction']) for r in rows))

    lens = np.array([r['lensing'] for r in rows])
    cc = np.asarray(CC66_LENS, float)
    out['lensing_span'] = float(lens.max() - lens.min())
    out['lensing_monotone_on_profile'] = bool(np.all(np.diff(lens) < 0.0))
    #: ⛭⛭ ⛔ **TWO DIFFERENT OBJECTS, AND THE REGISTERED READING IS REFUTED ON THE SECOND.**
    #:   *`repair_check.py` measured this term AT FIXED PARAMETERS, on `r7888`'s banked points: it
    #:   falls `547.04` across `0` to `0.30 eV`, monotonically, which is what made `Ⓑ⓵`'s direction
    #:   predictable.  ALONG THE RE-READ PROFILE it does not: the other five parameters are
    #:   re-optimised at every node with lensing live, and they absorb almost the whole of that
    #:   preference.  What is left spans about one unit and is NOT monotone -- it falls to `0.15`
    #:   and rises again at `0.30`.*
    #:   ⇒ So "the live lensing half prefers more mass" is TRUE of the response at fixed parameters
    #:   and FALSE of the term's value along the profile, and the two were one sentence in the
    #:   registration.  The gate asserts the pair rather than the sentence.
    g('Ⓣ⓷ the lensing term is LIVE -- it spans about a unit where it spanned 5.4e-07 -- and it is '
      'NOT monotone along the profile, which REFUTES the registered reading of its own direction',
      (lens.max() - lens.min()) > 0.5 and not bool(np.all(np.diff(lens) < 0.0)),
      'this: %s   the reference`s, which rises: %s'
      % (' -> '.join('%.3f' % v for v in lens), ' -> '.join('%.2f' % v for v in cc)))
    g('Ⓣ⓷b and the reference`s own term RISES across the same four sums, so the two instruments` '
      'lensing halves still run opposite ways at FIXED parameters',
      bool(np.all(np.diff(cc) > 0.0)), ' -> '.join('%.2f' % v for v in cc))
    #: ⛭ the size at the zero node is the independent check that the repair is RIGHT and not merely
    #:   different: with the limit read's own halving the prediction should sit ON the data
    g('Ⓣ⓸ at the limit`s own amplitude convention the absolute prediction sits ON the data, with '
      'nothing fitted to it',
      abs(rows[0]['pred_over_data_median'] - 1.0) < 0.05,
      'median pred/data at the zero node = %.6f' % rows[0]['pred_over_data_median'])

    tot = np.array([r['total'] for r in rows])
    cmbv = np.array([r['cmb'] for r in rows])
    tauv = np.array([r['tau'] for r in rows])
    dro = np.array([r['lensing'] for r in rows]) - rows[0]['lensing']
    out['lensing_drop_from_zero'] = [float(v) for v in dro]
    out['total_from_zero'] = [float(v) for v in (tot - tot[0])]
    out['cmb_from_zero'] = [float(v) for v in (cmbv - cmbv[0])]
    #: ⛔ **AND THE SECOND REGISTERED READING IS REFUTED TOO, IN THE SAME DIRECTION.**  *The
    #:   registration expected the live lensing term to become what moves the total.  It does not:
    #:   the total moves `8.34` from zero to `0.30` and the CMB term moves `8.48` of it, while the
    #:   lensing term moves `-0.37`.  ⇒ `r7924`'s `Ⓒ⓵` finding -- that the CMB term is what shapes
    #:   this profile -- SURVIVES the repair, and it now survives it with a live lensing half
    #:   rather than an inert one, which is the stronger statement.*
    g('Ⓣ⓹ the term that moves the total is STILL the CMB`s, which refutes the registered expectation '
      'and carries `r7924``s own finding through the repair',
      abs(cmbv[-1] - cmbv[0]) > 5.0 * abs(dro[-1]),
      'CMB moves %+.4f and lensing %+.4f while the total moves %+.4f'
      % (cmbv[-1] - cmbv[0], dro[-1], tot[-1] - tot[0]))
    #: ⛭ Ⓑ⓷, registered WEAK: `r7924` measured `tau`'s hold restoring EXACTLY one and named that a
    #:   property of the defect.  Along this profile the `tau` term is no longer zero and MOVES.
    out['tau_term'] = [float(v) for v in tauv]
    g('Ⓑ⓷ `tau` stops decoupling: its term is nonzero and moves across the sums, where at `r7924` '
      'it was 0.000000 at every node',
      float(np.max(np.abs(tauv))) > 1e-3 and float(tauv.max() - tauv.min()) > 1e-3,
      ' -> '.join('%.6f' % v for v in tauv))

    json.dump(out, io.open(os.path.join(HERE, 'limit_split.json'), 'w', encoding='utf-8'),
              indent=1, sort_keys=True, default=float)
    print('\n  ran %d gate(s), %d failed' % (len(RAN), len(FAILS)))
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
