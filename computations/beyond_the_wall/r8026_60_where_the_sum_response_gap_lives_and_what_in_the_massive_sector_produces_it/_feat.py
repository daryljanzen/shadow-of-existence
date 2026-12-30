# -*- coding: utf-8 -*-
r"""r8026 (60) ① -- THE SUM RESPONSE'S SHARE OF THE `lcdm` CONTROL'S MISS, FEATURE BY FEATURE.

`r8025` (69) orders ①: *"put each feature's share of δ_lcdm's Σ-dependence through cc66's reader
with the rest zeroed; cc66's `_limit.py` is the reader."*  This file is that reader, driven -- it
IMPORTS `r8023_cc66_*/_limit.py` and subclasses its `Construction`.  Nothing of cc66's is edited.

** WHY THE SPLIT IS CLEAN, READ OFF `delta_lcdm.json` AND NOT ASSUMED. **  Every one of the
construction's eight direction points carries `sum = 0.0000` (`where: direction at Sum = 0`), so
`g_c` and `h_c` are Σ-INDEPENDENT and the whole of δ's Σ-dependence sits in the base spline:

    δ(x4, Σ)  =  base_c(0)  +  [base_c(Σ) - base_c(0)]  +  Σ_k [ g_k x_k + ½ h_k x_k² ]
                 \___________________________________/
                       Σ-INDEPENDENT        Δ(Σ), a pure 555-vector with no x4 in it

⇒ *A feature's share is therefore `Δ(Σ)` multiplied by that feature's bin mask, with the rest of
`Δ(Σ)` dropped and everything else in δ left exactly as built.*  `frozen` is the mask that keeps
nothing, and it is the control the ORDER's own premise needs: the order reasons FROM *"a residual
that small can only double a limit through its dependence on Σ"*, and `frozen` is the read in which
δ has no dependence on Σ at all.  If `frozen` already misses, the premise is false and the bands
cannot be read as shares of the miss.

** THE GRID IS TRUNCATED, AND THE TRUNCATION IS MEASURED, NOT ASSUMED. **  `SUMS` stops at `0.20`
rather than `0.60`.  Re-reading cc66's OWN banked `camb_cmb_free` and `lcdm_cmb_free` node totals
through `_limit.read_profile` on this grid returns `46.289` and `102.790` meV -- the same to the
printed digit as on all thirteen nodes -- because both profiles take their minimum at `Σ = 0` and
both crossings lie under `0.11` eV.  The controls below are those re-reads and cost no solve.

** WHAT IS HELD FIXED ACROSS EVERY READ HERE. **  cc66's arm, ladder, bounds, protocol, `MAXFEV`,
restart discipline and emulator start, `chi2_cmb + chi2_tau + chi2_bao` with five free parameters.
Only the masked vector added to the CMB half changes, so a difference between two columns is that
mask and nothing else.

Resumable: one JSON per `(variant, Σ)` under `_feat/`, an existing file skipped.

    python3 _feat.py frozen           one variant
    python3 _feat.py --bands          the band masks, in sequence
    python3 _feat.py --read           re-read what has finished, no solving
    python3 _feat.py --controls       cc66's two banked reads on this grid, no solving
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
R02 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
LEG = os.path.join(R02, '_legs', 'repaired')
os.environ.setdefault('POL_DIR', os.path.join(LEG, 'pol_full'))
os.environ.setdefault('PPGRID', os.path.join(LEG, 'pp_full'))
R23 = glob.glob(os.path.join(BW, 'r8023_cc66_*'))[0]
sys.path.insert(0, R23)

import _limit as LM                                                          # noqa: E402
import score_ttteee as SC                                                    # noqa: E402

OUT = os.path.join(HERE, '_feat')
#: the truncated grid, proved inert against cc66's own thirteen by `--controls`
SUMS = [0.0, 0.03, 0.06, 0.10, 0.15, 0.20]
ARM, HALF_LENSING, BOUND = 'lcdm', False, 'free'

_OK = LM._OK
_LMID = 0.5 * (SC.BIN_LO[_OK] + SC.BIN_HI[_OK])
_BLK = SC.BLOCK[_OK]

#: ⛭ ** THE FEATURE MASKS.  ** The order names *"peak heights, the damping tail, the peak smoothing
#:   by lensing, the early ISW rise"*.  Three of the four are bands in ℓ and are cut here; the
#:   fourth is NOT a band -- lensing smooths peaks across the whole tail -- and is read in `②`'s
#:   file by its own off-switch rather than by a mask that would stand for it falsely.
MASKS = {
    'frozen': lambda: np.zeros(_LMID.size, bool),
    'band_low': lambda: _LMID < 100.0,
    'band_peaks': lambda: (_LMID >= 100.0) & (_LMID < 800.0),
    'band_tail': lambda: _LMID >= 800.0,
    'band_low_tt': lambda: (_LMID < 100.0) & (_BLK == 0),
}
BANDS = ('frozen', 'band_low', 'band_peaks', 'band_tail')


class Feature(LM.Construction):
    """cc66's construction with δ's Σ-dependence kept on one bin mask and dropped elsewhere"""

    def __init__(self, arm, mask):
        LM.Construction.__init__(self, arm, zero_delta=False)
        self.mask = np.asarray(mask, bool)
        self.base0 = np.asarray(self.base_c(0.0), float)

    def delta(self, x4, s, half):
        out = LM.Construction.delta(self, x4, s, half)
        if half != 'cmb':
            return out
        dsig = np.asarray(self.base_c(float(s)), float) - self.base0
        return out - dsig + dsig * self.mask


def run_variant(name, maxfev=None):
    maxfev = LM.MAXFEV if maxfev is None else maxfev
    mask = np.asarray(MASKS[name](), bool)
    con = Feature(ARM, mask)
    os.makedirs(os.path.join(OUT, name), exist_ok=True)
    print('\n  %s: arm %s, CMB half, unbounded |x|<=6, delta as built with its '
          'Sigma-dependence kept on %d of %d bins (TT %d, TE %d, EE %d)'
          % (name, ARM, int(mask.sum()), mask.size, int((mask & (_BLK == 0)).sum()),
             int((mask & (_BLK == 1)).sum()), int((mask & (_BLK == 2)).sum())), flush=True)
    x0, t0, rows = [0.0, 0.0, 0.0, 0.0, LM.TAU0], time.time(), []
    for s in SUMS:
        path = os.path.join(OUT, name, '%.4f.json' % float(s))
        if os.path.exists(path):
            det = json.load(io.open(path, encoding='utf-8'))
            print('    [skip] Sum = %.4f  total %12.4f' % (float(s), det['total']), flush=True)
        else:
            xe, fe = LM.emulator_start(ARM, float(s), HALF_LENSING, BOUND)
            te = LM.chi2_point(con, float(s), xe, HALF_LENSING, None)[0]
            tp = (LM.chi2_point(con, float(s), x0, HALF_LENSING, None)[0]
                  if s != SUMS[0] else 1e9)
            start = list(xe) if te <= tp else list(x0)
            det = LM.profile_node(con, float(s), start, HALF_LENSING, BOUND, None, maxfev)
            det.update(start_emulator=[float(q) for q in xe], start_emulator_chi2=float(te),
                       start_previous_chi2=float(tp), emulated_chi2=float(fe),
                       start_from=('emulator' if te <= tp else 'previous node'),
                       variant=name, arm=ARM, bound=BOUND, lensing=HALF_LENSING,
                       mask_bins=int(mask.sum()))
            json.dump(det, io.open(path, 'w', encoding='utf-8'), indent=1, sort_keys=True)
            print('    Sum = %.4f  total %12.4f  cmb %11.4f  bao %8.4f  tau %6.4f  '
                  '|x4|max %5.3f  nfev %4d%s  [%.0f s]'
                  % (float(s), det['total'], det['chi2_cmb'], det['chi2_bao'], det['tau'],
                     det['x4_absmax'], det['nfev'], ' MAXFEV' if det['hit_maxfev'] else '',
                     time.time() - t0), flush=True)
        rows.append(det)
        x0 = list(det['x'])
    out = LM.read_profile([r['sum'] for r in rows], [r['total'] for r in rows])
    out.update(variant=name, arm=ARM, bound=BOUND, lensing=HALF_LENSING,
               mask_bins=int(mask.sum()), grid=[float(x) for x in SUMS], nodes=rows)
    json.dump(out, io.open(os.path.join(OUT, '%s.json' % name), 'w', encoding='utf-8'),
              indent=1, sort_keys=True)
    print('    => %s: Sigma_min = %.4f eV, the %.2f crossing = %s'
          % (name, out['min_at'], LM.CROSS,
             ('%.3f meV' % out['crossing_meV']) if out['crossing_meV'] is not None
             else 'NOT REACHED on this grid'), flush=True)
    return out


def controls():
    """cc66's own two banked reads, re-read on THIS grid -- no solve, and the truncation's proof"""
    rows = {}
    for v in ('camb_cmb_free', 'lcdm_cmb_free'):
        d = json.load(io.open(os.path.join(R23, '_lim', '%s.json' % v), encoding='utf-8'))
        tot = dict((round(n['sum'], 4), n) for n in d['nodes'])
        s = [x for x in SUMS if round(x, 4) in tot]
        assert len(s) == len(SUMS), 'cc66 did not bank every node of this grid for %s' % v
        out = LM.read_profile(s, [tot[round(x, 4)]['total'] for x in s])
        rows[v] = dict(crossing_meV=out['crossing_meV'], min_at=out['min_at'],
                       crossing_all13=d['crossing_meV'], min_at_all13=d['min_at'],
                       nodes=[tot[round(x, 4)] for x in s])
        print('  %-16s this grid %8.3f meV   all thirteen %8.3f meV   (min at %.4f)'
              % (v, out['crossing_meV'], d['crossing_meV'], out['min_at']))
    json.dump(dict((k, dict((kk, vv) for kk, vv in v.items() if kk != 'nodes'))
                   for k, v in rows.items()),
              io.open(os.path.join(HERE, 'controls.json'), 'w', encoding='utf-8'),
              indent=1, sort_keys=True)
    return rows


def main():
    os.makedirs(OUT, exist_ok=True)
    if '--controls' in sys.argv:
        controls()
        return 0
    if '--read' in sys.argv:
        for n in sorted(MASKS):
            p = os.path.join(OUT, '%s.json' % n)
            if os.path.exists(p):
                d = json.load(io.open(p, encoding='utf-8'))
                print('  %-14s bins %3d   Sigma_min %.4f   crossing %s meV'
                      % (n, d['mask_bins'], d['min_at'],
                         ('%8.3f' % d['crossing_meV']) if d['crossing_meV'] is not None
                         else '   none'))
        return 0
    if '--bands' in sys.argv:
        for n in BANDS:
            run_variant(n)
        return 0
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args:
        print(__doc__)
        print('  masks: %s' % ', '.join(sorted(MASKS)))
        return 2
    for n in args:
        if n not in MASKS:
            print('  unknown mask %r' % n)
            return 2
        run_variant(n)
    return 0


if __name__ == '__main__':
    sys.exit(main())
