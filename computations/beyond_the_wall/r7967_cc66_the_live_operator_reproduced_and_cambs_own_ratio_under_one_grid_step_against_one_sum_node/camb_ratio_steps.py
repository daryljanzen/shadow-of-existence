#!/usr/bin/env python3
"""r7967 (cc66) item 41(5) -- CAMB's OWN LENSED/UNLENSED RATIO UNDER ONE GRID STEP AND ONE SUM NODE.

Order `r7967` 41(5): at my point, for one grid step in H0, Omega_m, omega_b and n_s (60's step
sizes) and for one sum node (0.06 eV), give how far CAMB's own lensed/unlensed ratio moves on the
555-bin mask, whitened as 60 does.  That tests whether "a grid step moves lensing more than a sum
node" is the PHYSICS, which CAMB should share, or the INSTRUMENT.

** THE WHITENING IS 60's OWN, REACHED THROUGH ITS OWN MODULE. **  `compensators` binds `model3`,
`score_ttteee` and `ref555_deg`; the mask is `Model3('lcdm').ok` intersected with the finite bins of
the base model, the Fisher is `SC.fisher_for(mask)`, and the factor is `CP.whiten(F)`, which is the
lower Cholesky transposed.  ⛔ A per-bin diagonal error is NOT substituted: PREDICTION.md Ⓑ⓹
registered that as a different and weaker instrument, to be refused rather than quietly used.

** THE BASE SUM IS A CHOICE THE REGISTRATION DID NOT PIN, SO BOTH ARE MEASURED. **  60's ratios
compare its S000 and S006 nodes, i.e. a sum move of 0 -> 0.06.  My own point of record sits AT
0.06.  Taking only one base would have made the answer rest on an unstated choice, so this file
measures BOTH: base at sum 0 with the node 0 -> 0.06 (which is 60's own construction, on my
point's four parameters), and base at sum 0.06 with the node 0.06 -> 0.12.

Registered reads (PREDICTION.md, committed alone at 6c0f06ebe before this file existed):
  B1  the ordering H0 > Omega_m > omega_b > n_s, as the instrument gives
  B2  CAMB's H0 ratio against the 0.06 eV node is above 1
  B3  each of the four CAMB ratios within a factor of 3 of 60's instrument ratio  <- the arm that
      separates "physics" from "the instrument"
  B4  CAMB's n_s ratio is below 1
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
OUT = os.path.join(HERE, 'camb_ratio_steps.json')

sys.path.insert(0, glob.glob(os.path.join(BW, 'r7946_60_*'))[0])
import compensators as CP                                                      # noqa: E402
M3, SC, REFD = CP.M3, CP.SC, CP.R

#: this seat's own point of record -- r7923's Sigma = 0.06 profile minimum
X0 = dict(SUM=0.06, H0=68.398611536, OM=0.301316597, WB=0.022526822,
          NS=0.968718454, TAU=0.058107579)
#: 60's four one-step sizes, read off r7966's live_operator.json
STEP = dict(H0=2.0, OM=0.015, WB=0.0008, NS=0.02)
#: 60's instrument ratios, as r7967 states them
SIXTY = dict(H0=16.1, OM=8.4, WB=3.1, NS=0.64)
NODE = 0.06
BAR = 3.0

_FAILS, _RAN, _SOLVES = [], [], [0]


def g(label, ok, extra=''):
    _RAN.append(label)
    if not ok:
        _FAILS.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  -- ' + extra) if extra else ''),
          flush=True)


def camb_both(mnu, h0, om, wb, ns, tau):
    """ONE CAMB solve returning the lensed and unlensed scalar spectra -- 60's own call"""
    import camb
    om_m = float(om) * (float(h0) / 100.0) ** 2
    p = REFD._params(mnu, h0, om_m, wb, ns, tau, 0.0)
    p = REFD._params(mnu, h0, om_m, wb, ns, tau, p.omnuh2)
    r = camb.get_results(p)
    cl = r.get_cmb_power_spectra(p, CMB_unit='muK',
                                spectra=['lensed_scalar', 'unlensed_scalar'])
    _SOLVES[0] += 1
    return np.array(cl['lensed_scalar'], float), np.array(cl['unlensed_scalar'], float)


def binned(c):
    ls = np.arange(c.shape[0], dtype=float)
    return np.asarray(SC.bin_three(ls, c[:, 0], c[:, 3], c[:, 1]), float)


def ratio_vector(p):
    """CAMB's own lensed/unlensed ratio, binned on the scorer's own 613-bin axis

    The ratio is taken BIN BY BIN after binning each spectrum, which is the object 60's operator
    is: `RATIO_TT`, `RATIO_EE` and a TE term, read on the same bins the likelihood scores.
    """
    cl, cu = camb_both(p['SUM'], p['H0'], p['OM'], p['WB'], p['NS'], p['TAU'])
    bl, bu = binned(cl), binned(cu)
    with np.errstate(divide='ignore', invalid='ignore'):
        r = np.where(np.abs(bu) > 0, bl / bu, 1.0)
    return np.nan_to_num(r, nan=1.0, posinf=1.0, neginf=1.0), bl


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    rec = dict(revision='r7967', node='cc66', item=5, point=dict(X0), steps=dict(STEP),
               sixty=dict(SIXTY), bar=BAR, node_eV=NODE)

    mod = M3.Model3('lcdm')
    print('\n  Ⓦ  60`s OWN MASK AND ITS OWN CHOLESKY FACTOR')
    print('  ' + '-' * 100)
    bases = {}
    for base_sum, node_to in ((0.0, NODE), (X0['SUM'], X0['SUM'] + NODE)):
        key = 'base_sum_%g' % base_sum
        p0 = dict(X0, SUM=base_sum)
        r0, b0 = ratio_vector(p0)
        keep = np.asarray(mod.ok, bool) & np.isfinite(b0) & np.isfinite(r0)
        F = SC.fisher_for(keep)
        W = np.asarray(CP.whiten(F), float)
        #: the factor must reproduce a vector's own chi^2, or it is not this Fisher's factor
        v = np.asarray(b0[keep], float)
        rel = abs(float(np.linalg.norm(W @ v) ** 2) / float(v @ (F @ v)) - 1.0)
        bases[key] = dict(base_sum=base_sum, node_to=node_to, bins=int(keep.sum()),
                          chi2_through_the_factor_rel=rel)
        g('Ⓑ⓹ at base sum `%g` the mask is `%d` bin(s) of the scorer`s `%d`, and the block`s own '
          'Cholesky factor reproduces a vector`s `chi^2` to `%.3e` -- so it is this Fisher`s '
          'factor and not a diagonal standing in for one'
          % (base_sum, int(keep.sum()), keep.size, rel), int(keep.sum()) == 555 and rel < 1e-8)

        moves = {}
        for k, d in sorted(STEP.items()):
            rp, _ = ratio_vector(dict(p0, **{k: p0[k] + d}))
            moves[k] = float(np.linalg.norm(W @ (rp - r0)[keep]))
        rn, _ = ratio_vector(dict(p0, SUM=node_to))
        moves['SUM'] = float(np.linalg.norm(W @ (rn - r0)[keep]))
        bases[key]['whitened_moves'] = moves
        bases[key]['ratios'] = {k: (moves[k] / moves['SUM']) for k in STEP}
        print('\n    base sum %g, node %g -> %g :' % (base_sum, base_sum, node_to))
        print('      %-6s %-16s %-14s %-14s %s'
              % ('par', 'whitened move', 'ratio to node', '60`s ratio', 'mine / 60`s'))
        for k in ('H0', 'OM', 'WB', 'NS'):
            rr = bases[key]['ratios'][k]
            print('      %-6s %-16.6e %-14.4f %-14.2f %.3f'
                  % (k, moves[k], rr, SIXTY[k], rr / SIXTY[k]))
        print('      %-6s %-16.6e %-14s' % ('SUM', moves['SUM'], '1 (the node)'))
    rec['bases'] = bases

    #: the registered reads are adjudicated on 60's OWN construction -- base sum 0, node 0 -> 0.06
    main_key = 'base_sum_0'
    R = bases[main_key]['ratios']
    order = [R[k] for k in ('H0', 'OM', 'WB', 'NS')]
    print()
    print('  Ⓑ  THE REGISTERED READS, ON 60`s OWN CONSTRUCTION (base sum 0, node 0 -> 0.06)')
    print('  ' + '-' * 100)
    inversions = [p for p, (a, b) in zip((('H0', 'OM'), ('OM', 'WB'), ('WB', 'NS')),
                                         zip(order[:-1], order[1:])) if not a > b]
    rec['inversions'] = ['%s<=%s' % p for p in inversions]
    g('Ⓑ⓵ the ordering is `H0 > Omega_m > omega_b > n_s` in CAMB, the same ordering the instrument '
      'gives', not inversions,
      ('inverted pair(s): %s' % rec['inversions']) if inversions
      else '%.3f > %.3f > %.3f > %.3f' % tuple(order))
    g('Ⓑ⓶ CAMB`s `H0` ratio against the `%g` eV node is `%.4f`, above one -- so in CAMB too a '
      'single grid step moves lensing more than the sum node does' % (NODE, R['H0']),
      R['H0'] > 1.0)
    within = {k: abs(np.log(R[k] / SIXTY[k])) <= np.log(BAR) for k in STEP}
    rec['within_factor_3'] = {k: bool(v) for k, v in within.items()}
    out_of = sorted(k for k, v in within.items() if not v)
    g('Ⓑ⓷ each of the four CAMB ratios lies within a factor of `%g` of `60`s instrument ratio'
      % BAR, not out_of,
      ('outside: %s' % ', '.join('%s (mine %.3f vs 60`s %.2f, factor %.2f)'
                                 % (k, R[k], SIXTY[k], max(R[k] / SIXTY[k], SIXTY[k] / R[k]))
                                 for k in out_of)) if out_of else 'all four')
    g('Ⓑ⓸ CAMB`s `n_s` ratio is `%.4f`, below one -- so the sum node moves lensing more than an '
      '`n_s` step, the one qualitative inversion in `60`s set' % R['NS'], R['NS'] < 1.0)

    rec['solves'] = _SOLVES[0]
    rec['seconds'] = time.time() - t0
    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print()
    print('  %d arm(s) ran, %d failed, %d solve(s), %.1fs -> %s'
          % (len(_RAN), len(_FAILS), _SOLVES[0], time.time() - t0, os.path.basename(OUT)))
    return 1 if _FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
