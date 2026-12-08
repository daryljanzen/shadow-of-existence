#!/usr/bin/env python3
"""r7967 (cc66) item 41(5), THE CONTROL THAT DECIDES WHETHER THE GAP IS THE METRIC OR THE PHYSICS.

⛔ ** NOT REGISTERED. ** `PREDICTION.md` registered four reads about CAMB and this file is none of
them: it was written AFTER `camb_ratio_steps.py` returned and refuted three, because the refutation
is ambiguous without it and saying so is better than reporting an ambiguous number.

THE AMBIGUITY.  `camb_ratio_steps.py` measures how far CAMB's binned lensed/unlensed ratio moves,
whitened by `60`'s own Cholesky factor on `60`'s own 555-bin mask, and gets ratios to the `0.06` eV
node of `H0` `0.52`, `Omega_m` `0.67`, `omega_b` `1.36`, `n_s` `0.14` -- against `60`'s instrument
ratios of `16.1`, `8.4`, `3.1`, `0.64`.  Three are outside the registered factor of 3.  **But that
compares two different constructions of "how far the ratio moves", so the gap could be the metric
and not the physics, and a result that cannot tell those apart is not a result.**

THE CONTROL.  `60`'s banked operator carries all sixteen tags, including the eight one-step offsets
and `S000`/`S006`.  So the instrument's own ratios can be computed THROUGH MY OWN METRIC, with no
CAMB solve: form each tag's dense lensed spectra from `60`'s banked ratio objects and its banked
unlensed spectra, bin both on the scorer's axis, take the binned ratio, and measure the same
whitened move.

  ⇒ If the instrument's ratios through my metric REPRODUCE `60`'s `16.1 / 8.4 / 3.1 / 0.64`, the
    metric is faithful and the disagreement with CAMB is real.
  ⇒ If they do NOT, the gap is my metric, the CAMB numbers say nothing about `60`'s claim, and
    item 41(5) is reported as not yet answered rather than as a refutation.
"""
import glob
import io
import json
import os
import sys
import time

import numpy as np
from scipy.interpolate import CubicSpline

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
OUT = os.path.join(HERE, 'instrument_same_metric.json')

sys.path.insert(0, glob.glob(os.path.join(BW, 'r7946_60_*'))[0])
import compensators as CP                                                      # noqa: E402
M3, SC = CP.M3, CP.SC

LMAX = 4000
SIXTY = dict(H0=16.1, OM=8.4, WB=3.1, NS=0.64)
PAIRS = dict(H0=('H0p', 'H0m'), OM=('OMp', 'OMm'), WB=('WBp', 'WBm'), NS=('NSp', 'NSm'))
BAR = 3.0
_FAILS, _RAN = [], []


def g(label, ok, extra=''):
    _RAN.append(label)
    if not ok:
        _FAILS.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  -- ' + extra) if extra else ''),
          flush=True)


def banked_unlensed_dense(tag):
    """the instrument's banked unlensed TT/EE/TE, splined onto the dense axis across its OWN range

    ⛭ Only the bank's own `[100, 1996]` is used here and the dense axis is zero outside it: the
    scorer's bins live inside that range, so no extension rule enters this control at all -- which
    keeps the control free of the one choice that `㊶ ②` had to take from `60`.
    """
    p = glob.glob(os.path.join(BW, 'r7884_60_*', '_legs', 'pol_full', 'lcdm_%s.npz' % tag))
    if not p:
        return None
    z = np.load(p[0], allow_pickle=True)
    ls_b = np.asarray(z['ls'], float)
    out = np.zeros((LMAX + 1, 4), float)
    ls = np.arange(LMAX + 1, dtype=float)
    inside = (ls >= ls_b[0]) & (ls <= ls_b[-1])
    for col, key in ((0, 'Dl'), (1, 'Dl_EE'), (3, 'Dl_TE')):
        out[inside, col] = CubicSpline(np.log(ls_b), np.asarray(z[key], float))(np.log(ls[inside]))
    return out


def binned(c):
    ls = np.arange(c.shape[0], dtype=float)
    return np.asarray(SC.bin_three(ls, c[:, 0], c[:, 3], c[:, 1]), float)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    zp = os.path.join(glob.glob(os.path.join(BW, 'r7966_60_*'))[0], 'live_ratio_grid.npz')
    z = np.load(zp, allow_pickle=True)
    tags = [str(t) for t in np.asarray(z['tags'])]
    rec = dict(revision='r7967', node='cc66', item=5, part='control, NOT registered',
               against=os.path.relpath(zp, BW), sixty=dict(SIXTY), bar=BAR)

    def ratio_vec(tag):
        """the instrument's own binned lensed/unlensed ratio at this tag, through MY metric"""
        un = banked_unlensed_dense(tag)
        if un is None:
            return None
        i = tags.index(tag)
        le = np.zeros_like(un)
        le[:, 0] = un[:, 0] * np.asarray(z['ratio_tt'][i], float)[:LMAX + 1]
        le[:, 1] = un[:, 1] * np.asarray(z['ratio_ee'][i], float)[:LMAX + 1]
        le[:, 3] = un[:, 3] + un[:, 0] * np.asarray(z['dte_over_tt'][i], float)[:LMAX + 1]
        bl, bu = binned(le), binned(un)
        with np.errstate(divide='ignore', invalid='ignore'):
            r = np.where(np.abs(bu) > 0, bl / bu, 1.0)
        return np.nan_to_num(r, nan=1.0, posinf=1.0, neginf=1.0), bu

    base = ratio_vec('S000')
    r0, b0 = base
    mod = M3.Model3('lcdm')
    keep = np.asarray(mod.ok, bool) & np.isfinite(b0) & np.isfinite(r0)
    F = SC.fisher_for(keep)
    W = np.asarray(CP.whiten(F), float)
    v = np.asarray(b0[keep], float)
    rel = abs(float(np.linalg.norm(W @ v) ** 2) / float(v @ (F @ v)) - 1.0)
    rec.update(bins=int(keep.sum()), chi2_through_the_factor_rel=rel)
    g('Ⓒ⓵ the control uses the SAME mask of `%d` bin(s) and the SAME Cholesky factor, which '
      'reproduces a vector`s `chi^2` to `%.3e`' % (int(keep.sum()), rel),
      int(keep.sum()) == 555 and rel < 1e-8)

    node = ratio_vec('S006')
    g('Ⓒ⓶ the instrument`s `S000` and `S006` nodes are both in the banked operator, so its own '
      '`0.06` eV node is measurable through this metric without any solve',
      node is not None)
    mv_node = float(np.linalg.norm(W @ (node[0] - r0)[keep]))

    moves, ratios = dict(SUM=mv_node), {}
    print('\n    through MY metric, on 60`s OWN banked operator:')
    print('      %-6s %-16s %-14s %-14s %s'
          % ('par', 'whitened move', 'ratio to node', '60`s ratio', 'mine / 60`s'))
    for k, (tp, tm) in sorted(PAIRS.items()):
        #: 60's own tags are TWO-SIDED; its ratio is for ONE step, so the one-sided move is taken
        #: from the `p` tag, which is the same direction `camb_ratio_steps.py` steps in
        got = ratio_vec(tp)
        if got is None:
            continue
        moves[k] = float(np.linalg.norm(W @ (got[0] - r0)[keep]))
        ratios[k] = moves[k] / mv_node
        print('      %-6s %-16.6e %-14.4f %-14.2f %.3f'
              % (k, moves[k], ratios[k], SIXTY[k], ratios[k] / SIXTY[k]))
    print('      %-6s %-16.6e %-14s' % ('SUM', mv_node, '1 (the node)'))
    rec.update(whitened_moves=moves, ratios=ratios)

    within = {k: abs(np.log(ratios[k] / SIXTY[k])) <= np.log(BAR) for k in ratios}
    rec['within_factor_3'] = {k: bool(x) for k, x in within.items()}
    out_of = sorted(k for k, x in within.items() if not x)
    order = [ratios[k] for k in ('H0', 'OM', 'WB', 'NS') if k in ratios]
    inv = [p for p, (a, b) in zip((('H0', 'OM'), ('OM', 'WB'), ('WB', 'NS')),
                                  zip(order[:-1], order[1:])) if not a > b]
    rec['inversions'] = ['%s<=%s' % p for p in inv]
    print()
    print('  Ⓒ  ⇒ THE VERDICT ON THE METRIC')
    print('  ' + '-' * 100)
    g('Ⓒ⓷ the instrument`s own ratios, through MY metric, reproduce `60`s `16.1 / 8.4 / 3.1 / 0.64` '
      'within a factor of `%g`' % BAR, not out_of,
      ('outside: %s' % ', '.join('%s (mine %.3f vs 60`s %.2f, factor %.2f)'
                                 % (k, ratios[k], SIXTY[k],
                                    max(ratios[k] / SIXTY[k], SIXTY[k] / ratios[k]))
                                 for k in out_of)) if out_of else 'all of them')
    g('Ⓒ⓸ and it reproduces `60`s ORDERING `H0 > Omega_m > omega_b > n_s`', not inv,
      ('inverted: %s' % rec['inversions']) if inv else 'yes')
    rec['metric_faithful'] = (not out_of) and (not inv)
    print()
    if rec['metric_faithful']:
        print('  ⇒ ** THE METRIC IS FAITHFUL: it recovers `60`s own numbers from `60`s own operator. **')
        print('    So the disagreement `camb_ratio_steps.py` found is REAL and is about CAMB.')
    else:
        print('  ⇒ ⛔ ** THE METRIC IS NOT FAITHFUL: it does not recover `60`s numbers from `60`s own')
        print('    operator. ** So the CAMB ratios say nothing about `60`s claim, and item 41(5) is')
        print('    reported NOT YET ANSWERED with this as the reason -- not as a refutation.')
    rec['seconds'] = time.time() - t0
    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print()
    print('  %d arm(s) ran, %d failed, %.1fs -> %s'
          % (len(_RAN), len(_FAILS), time.time() - t0, os.path.basename(OUT)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
