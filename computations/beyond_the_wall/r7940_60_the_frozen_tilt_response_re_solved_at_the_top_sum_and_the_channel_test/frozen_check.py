#!/usr/bin/env python3
"""r7940+60, order `r7939` items ① and ③: ** THE FROZEN RESPONSE RE-SOLVED AT Σ = 0.30. **

`model6.Model6.__init__` builds the lensing half's parameter responses as

    pp_g[k] = (g[kp] - g[km]) / 2 / g['S000']        pp_h[k] = (g[kp] - 2 b0 + g[km]) / b0

and `pp_shape` applies them at EVERY sum.  Every `kp`/`km` in the bank the limit reads carries
`mnu = 0.0`.  This module re-solves the tilt's and the baryon density's directions at `Σ = 0.30`
from `gen_phiphi_off030.sh`'s eight points and asks three things, in this order:

  Ⓡ  per bandpower, how far the re-solved direction is from the carried one;
  Ⓖ  what that does to `d χ²_lens/dx` AT THE `Σ = 0.30` PROFILE POINT, against the `χ²` bar
      `PREDICTION.md` registered -- `505.9238` per unit `x_NS` and `22026.0232` per unit `x_WB`;
  Ⓞ  the same change decomposed by parameter on the MIDPOINT split, `69`'s ruling.

** EVERY DERIVATIVE HERE IS READ WITH A STEP THAT REFUSES NOTHING. **  `model3.chi2_cmb` returns
`1e12` when a binned bandpower goes non-positive, and `Model6.chi2` passes that straight through,
so a central difference taken across the refusal is `(1e12 - 1e12)/2h = 0` -- a reading of zero that
is the model declining to be evaluated.  `r7938`'s whole `ω_b` column is that zero.  So `_step`
halves until neither probe refuses AND halving again moves the derivative by less than `0.1` per
cent, and the step it chose is banked beside every number it produced.

⚠ `r7884/_legs/pp_full` is DERIVED and `.gitignore`d; `RESULT.md` discloses it and the receipt reads
  this module's RECORD plus the TRACKED banks, never the farm.
"""
import ast
import glob
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R84 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R46 = glob.glob(os.path.join(BW, 'r7846_60_*'))[0]
R34 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
R26 = glob.glob(os.path.join(BW, 'r7926_60_*'))[0]
NEW = os.path.join(BW, 'bank', 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_off030')
OUT = os.path.join(HERE, 'frozen_check.json')

#: the two bars `PREDICTION.md` registered, and the `χ²` they came from
ABSORPTION_CHI2 = 7.4274
BAR = {'NS': 505.9238022906978, 'WB': 22026.023207730930}
#: the two directions the order names, and their index in `x6`
IDX = {'WB': 2, 'NS': 3}
DIRS5 = ('H0', 'OM', 'WB', 'NS', 'tau')
TOP_SUM = 0.30
FIXED_NODE, TOP_NODE = '0.06', '0.3'

os.environ['RUNG'] = 'nufd_only'
os.environ['POL_DIR'] = os.path.join(R84, '_legs', 'pol_full')
os.environ['PPGRID'] = os.path.join(R84, '_legs', 'pp_full')
sys.path.insert(0, R46)
sys.path.insert(0, R26)

FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return ok


def bank(d, arm):
    """`model6._load`'s shape, on a directory of its own: tag -> bandpowers"""
    out, src = {}, {}
    for p in sorted(glob.glob(os.path.join(d, '%s_*.json') % arm)):
        j = json.load(io.open(p, encoding='utf-8'))
        out[j['tag']] = np.asarray(j['bandpowers'], float)
        src[j['tag']] = j
    return out, src


def builds_over_b0():
    """the four `pp_g`/`pp_h` assignments formed over `b0 = g['S000']`, off the parse tree

    ⛭ `r7938`'s `Ⓢ⓵` restated: 4 of 4, and 2 of them DIVIDING.  Counting them here is what makes
    `Ⓐ⓷` a statement about the module under test rather than about this docstring.
    """
    src = io.open(os.path.join(R46, 'model6.py'), encoding='utf-8').read()
    tree = ast.parse(src)
    over, dividing = 0, 0
    for node in ast.walk(tree):
        if not isinstance(node, ast.Assign):
            continue
        tgt = node.targets[0]
        if not (isinstance(tgt, ast.Subscript) and isinstance(tgt.value, ast.Attribute)
                and tgt.value.attr in ('pp_g', 'pp_h')):
            continue
        names = {n.id for n in ast.walk(node.value) if isinstance(n, ast.Name)}
        if 'b0' not in names:
            continue
        over += 1
        for sub in ast.walk(node.value):
            if isinstance(sub, ast.BinOp) and isinstance(sub.op, ast.Div):
                if any(isinstance(n, ast.Name) and n.id == 'b0' for n in ast.walk(sub.right)):
                    dividing += 1
                    break
    return over, dividing


def _step(f, start=0.05, floor=1e-6, tol=1e-3):
    """the largest step at or below `start` whose central difference REFUSES NOTHING and is stable

    Returns `(h, derivative, pair, halved)`.  `f(h)` must return `(fp, fm, refused)`.
    """
    h = float(start)
    prev = None
    while h >= floor:
        fp, fm, ref = f(h)
        if ref:
            h *= 0.5
            prev = None
            continue
        der = (fp - fm) / (2.0 * h)
        fp2, fm2, ref2 = f(0.5 * h)
        if ref2:
            h *= 0.5
            prev = None
            continue
        der2 = (fp2 - fm2) / h
        if abs(der) < 1e-12 or abs(der2 - der) <= tol * abs(der):
            return h, der, (fp, fm), der2
        h *= 0.5
        prev = der
    return None, None, None, None


def main():
    t0all = time.time()
    print(__doc__)
    print('=' * 104)

    if not os.path.isdir(NEW):
        print('  ⛔ %s does not exist: run gen_phiphi_off030.sh first.' % NEW)
        return 2

    import units as UN                                                         # noqa: E402
    import model6 as M6                                                        # noqa: E402

    rec34 = json.load(io.open(os.path.join(R34, 'limit_rdself.json'), encoding='utf-8'))
    x_fix5 = [float(v) for v in rec34['calibrated']['x_at_node'][FIXED_NODE]]
    x_top5 = [float(v) for v in rec34['calibrated']['x_at_node'][TOP_NODE]]
    #: `x_at_node` is `(H0, OM, WB, NS, tau)`; `x6` is `(H0, OM, WB, NS, Σ, tau)`
    x_fix = x_fix5[:4] + [TOP_SUM, x_fix5[4]]
    x_top = x_top5[:4] + [TOP_SUM, x_top5[4]]

    out = dict(revision='r7940', node=60, items=[1, 3], absorption_chi2=ABSORPTION_CHI2,
               bar=dict(BAR), new_grid=os.path.relpath(NEW, BW),
               carried_grid=os.path.basename(os.environ['PPGRID']),
               x_fixed=x_fix, x_top=x_top, top_sum=TOP_SUM)

    print('\n  Ⓐ  THE TWO BANKS, AND THAT THEY DIFFER IN THE SUM AND NOT IN THE METHOD')
    print('  ' + '-' * 102)
    carried, csrc = {}, {}
    new, nsrc = {}, {}
    for arm in ('lcdm', 'cr'):
        carried[arm], csrc[arm] = bank(os.environ['PPGRID'], arm)
        new[arm], nsrc[arm] = bank(NEW, arm)
    want = ('NSp030', 'NSm030', 'WBp030', 'WBm030')
    g('Ⓐ⓵ all eight re-solved points are present, four per arm, and every one carries `mnu = 0.30`',
      all(t in new[a] for a in ('lcdm', 'cr') for t in want)
      and all(abs(float(nsrc[a][t]['mnu']) - TOP_SUM) < 1e-12
              for a in ('lcdm', 'cr') for t in want),
      'tags %s' % {a: sorted(new[a]) for a in ('lcdm', 'cr')})
    g('Ⓐ⓶ the CARRIED offsets this bank splines carry `mnu = 0.0` -- the frozen approximation '
      'located in the bytes and not in a reading of the source',
      all(abs(float(csrc[a][t]['mnu'])) < 1e-12
          for a in ('lcdm', 'cr') for t in ('NSp', 'NSm', 'WBp', 'WBm')),
      'carried mnu %s' % sorted({float(csrc[a][t]['mnu'])
                                 for a in ('lcdm', 'cr')
                                 for t in ('NSp', 'NSm', 'WBp', 'WBm')}))
    #: ⛔ the offsets are the SAME OFFSETS: one step of the landed grid, in the one parameter
    offs = {}
    for a in ('lcdm', 'cr'):
        for d, key in (('NS', 'NS'), ('WB', 'WBH2')):
            c = (float(csrc[a]['%sp' % d]['switches'][key]),
                 float(csrc[a]['%sm' % d]['switches'][key]))
            n = (float(nsrc[a]['%sp030' % d]['switches'][key]),
                 float(nsrc[a]['%sm030' % d]['switches'][key]))
            offs['%s_%s' % (a, d)] = dict(carried=list(c), resolved=list(n))
    out['offsets'] = offs
    g('Ⓐ⓷ every re-solved point sits at the SAME offset value as the carried point it replaces, so '
      'the difference between the two directions is the SUM',
      all(abs(v['carried'][i] - v['resolved'][i]) < 1e-12
          for v in offs.values() for i in (0, 1)),
      'worst %.3e' % max(abs(v['carried'][i] - v['resolved'][i])
                         for v in offs.values() for i in (0, 1)))
    over, dividing = builds_over_b0()
    g('Ⓐ⓸ `model6` forms 4 of 4 `pp_g`/`pp_h` assignments over `b0 = g[\'S000\']`, 2 of them '
      'DIVIDING by it -- so the responses really are referred to the ZERO node',
      (over, dividing) == (4, 2), 'over b0 %d, dividing %d' % (over, dividing))
    res = {}
    for a in ('lcdm', 'cr'):
        for t in want:
            res['%s_%s' % (a, t)] = UN.resolve(nsrc[a][t], NEW,
                                               path=os.path.join(NEW, '%s_%s.json' % (a, t)))
    out['units_new'] = {k: dict(state=v['state'], amp_prim=float(v['amp_prim']))
                        for k, v in res.items()}
    amps_c = {float(UN.resolve(csrc[a]['S030'], os.environ['PPGRID'],
                               path=os.path.join(os.environ['PPGRID'], '%s_S030.json' % a)
                               )['amp_prim']) for a in ('lcdm', 'cr')}
    #: ⛔ ** Ⓐ⓹ AS REGISTERED IS REFUTED, AND BY CONSTRUCTION RATHER THAN BY A READING. **
    #:   `units.resolve` forms `amp_prim = (4/9) A_s k_p^(1 - ns)` from the file's OWN `ns`, so the
    #:   TILT offsets cannot share one factor with the sum nodes: they are the files that move
    #:   `ns`.  The registration asked for a single-valued thing that the definition forbids.
    #:   `model6._units` already says so in its own words and takes its base factor from the SUM
    #:   nodes alone.  ⇒ The call is reported refuted and replaced by the three statements that
    #:   are true and that carry what it was for.
    g('Ⓐ⓹ ⛔ REFUTED AS REGISTERED: the re-solved points do NOT share one primordial factor, '
      'because `amp_prim` carries `k_p^(1 - ns)` and the tilt offsets are the files that move '
      '`ns` -- a single-valued factor across them is forbidden by the definition, not absent by '
      'accident',
      len({'%.9e' % float(v['amp_prim']) for v in res.values()}) > 1,
      'six distinct factors %s against the carried sum nodes` %s'
      % (sorted({'%.9e' % float(v['amp_prim']) for v in res.values()}),
         sorted('%.9e' % v for v in amps_c)))
    g('Ⓐ⓹ᵃ what IS single-valued and was the point of it: all eight re-solved points resolve to '
      'ONE units state',
      len({v['state'] for v in res.values()}) == 1,
      'state %s' % sorted({v['state'] for v in res.values()}))
    wb_ok = []
    for a in ('lcdm', 'cr'):
        ca = float(UN.resolve(csrc[a]['S030'], os.environ['PPGRID'],
                              path=os.path.join(os.environ['PPGRID'], '%s_S030.json' % a)
                              )['amp_prim'])
        for t in ('WBp030', 'WBm030'):
            wb_ok.append(abs(float(res['%s_%s' % (a, t)]['amp_prim']) - ca))
    g('Ⓐ⓹ᵇ and the `ω_b` offsets, which do NOT move `ns`, carry EXACTLY the carried `S030` node`s '
      'factor arm by arm -- so the spread above is the tilt and nothing else',
      max(wb_ok) < 1e-24, 'worst difference %.3e' % max(wb_ok))
    form = []
    for k, v in sorted(res.items()):
        ns = float(v['ns'])
        form.append(abs(float(v['amp_prim'])
                        - (4.0 / 9.0) * 2.1e-9 * 0.05 ** (1.0 - ns)) / float(v['amp_prim']))
    g('Ⓐ⓹ᶜ every re-solved point`s factor is `(4/9) A_s k_p^(1 - ns)` at its OWN `ns` with the '
      'SAME `A_s` and pivot the carried bank is adjudicated at, so the only thing that differs is '
      '`ns`',
      max(form) < 1e-15, 'worst relative difference %.3e' % max(form))

    print('\n  Ⓡ  THE RE-SOLVED DIRECTION AGAINST THE CARRIED ONE, PER BANDPOWER')
    print('  ' + '-' * 102)
    L_av = None
    try:
        L_av = json.load(io.open(os.path.join(
            glob.glob(os.path.join(BW, 'r7936_60_*'))[0], 'stages.json'), encoding='utf-8'))['L_av']
    except Exception:
        pass
    ratio = {}
    for a in ('lcdm', 'cr'):
        b0 = carried[a]['S000']
        b30 = carried[a]['S030']
        print('\n    arm %s' % a)
        for d in ('NS', 'WB'):
            gf = (carried[a]['%sp' % d] - carried[a]['%sm' % d]) / 2.0 / b0
            hf = (carried[a]['%sp' % d] - 2.0 * b0 + carried[a]['%sm' % d]) / b0
            gr = (new[a]['%sp030' % d] - new[a]['%sm030' % d]) / 2.0 / b30
            hr = (new[a]['%sp030' % d] - 2.0 * b30 + new[a]['%sm030' % d]) / b30
            r = gr / gf
            ratio['%s_%s' % (a, d)] = dict(
                pp_g_carried=[float(v) for v in gf], pp_g_resolved=[float(v) for v in gr],
                pp_h_carried=[float(v) for v in hf], pp_h_resolved=[float(v) for v in hr],
                ratio=[float(v) for v in r],
                departure_pct=[float(100.0 * (v - 1.0)) for v in r],
                worst_departure_pct=float(np.max(np.abs(100.0 * (r - 1.0)))),
                first_departure_pct=float(abs(100.0 * (r[0] - 1.0))),
                last_departure_pct=float(abs(100.0 * (r[-1] - 1.0))))
            print('      %s  %8s %12s %12s %10s' % (d, 'L', 'carried', 're-solved', 'ratio'))
            for i in range(len(gf)):
                print('           %8s %12.6e %12.6e %10.6f'
                      % (('%.1f' % L_av[i]) if L_av else i, gf[i], gr[i], r[i]))
    out['ratio'] = ratio

    worst = {a: ratio['%s_NS' % a]['worst_departure_pct'] for a in ('lcdm', 'cr')}
    g('Ⓡ⓵ the tilt`s re-solved direction departs from the carried one by more than 1 per cent in at '
      'least one bandpower, on BOTH arms',
      min(worst.values()) > 1.0,
      '; '.join('%s worst %+.4f %%' % (a, worst[a]) for a in ('lcdm', 'cr')))
    ends = {a: (ratio['%s_NS' % a]['first_departure_pct'],
                ratio['%s_NS' % a]['last_departure_pct']) for a in ('lcdm', 'cr')}
    g('Ⓡ⓶ and the departure is LARGER at the small scales than at the large, on both arms',
      all(v[1] > v[0] for v in ends.values()),
      '; '.join('%s first %.4f %% against last %.4f %%' % (a, ends[a][0], ends[a][1])
                for a in ('lcdm', 'cr')))
    #: ⛔ ** A RATIO IS ILL-CONDITIONED WHERE ITS DENOMINATOR CROSSES ZERO, and the carried tilt
    #:   direction DOES cross zero inside this band.  So `Ⓡ⓵`'s worst departure is reported with
    #:   the crossing located, and the call is checked again with that one bandpower removed --
    #:   otherwise the figure is about the conditioning and not about the response.
    cross, away = {}, {}
    for a in ('lcdm', 'cr'):
        gf = np.asarray(ratio['%s_NS' % a]['pp_g_carried'], float)
        dep = np.abs(np.asarray(ratio['%s_NS' % a]['departure_pct'], float))
        sgn = np.sign(gf)
        idx = [i for i in range(1, len(gf)) if sgn[i] != sgn[i - 1]]
        cross[a] = idx
        keep = [i for i in range(len(gf))
                if not any(abs(i - j) <= 0 for j in idx)]
        away[a] = dict(worst=float(np.max(dep[keep])), least=float(np.min(dep[keep])),
                       dropped=[int(i) for i in idx],
                       at_crossing=[float(dep[i]) for i in idx])
    out['sign_crossing'] = {a: dict(index=cross[a], **away[a]) for a in cross}
    g('Ⓡ⓸ the carried tilt direction CHANGES SIGN inside the band, so `Ⓡ⓵`s worst figure is read '
      'at a near-zero denominator; with that one bandpower removed the departure still clears the '
      'one per cent bar on both arms',
      all(len(cross[a]) == 1 for a in cross) and min(away[a]['worst'] for a in away) > 1.0,
      '; '.join('%s crosses at bandpower %s (departure there %.4f %%), away from it %.4f to '
                '%.4f %%' % (a, away[a]['dropped'], away[a]['at_crossing'][0],
                             away[a]['least'], away[a]['worst']) for a in sorted(away)))

    print('\n    ⌗ no call was registered on `ω_b``s ratio or on any sign; reported only:')
    for a in ('lcdm', 'cr'):
        w = ratio['%s_WB' % a]
        print('      %s  ω_b worst departure %+.4f %%   first %.4f %%   last %.4f %%'
              % (a, w['worst_departure_pct'], w['first_departure_pct'], w['last_departure_pct']))

    print('\n  Ⓖ  THE GRADIENT AT THE Σ = 0.30 PROFILE POINT, FROZEN AGAINST RE-SOLVED')
    print('  ' + '-' * 102)

    def model(resolved):
        m = M6.Model6('lcdm')
        raw = m.amp_cmb
        m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
        if resolved:
            b30 = carried['lcdm']['S030']
            for d in ('NS', 'WB'):
                m.pp_g[d] = (new['lcdm']['%sp030' % d] - new['lcdm']['%sm030' % d]) / 2.0 / b30
                m.pp_h[d] = (new['lcdm']['%sp030' % d] - 2.0 * b30
                             + new['lcdm']['%sm030' % d]) / b30
        return m

    #: ⛭ `_mod()`'s arm and amplitude halving are `r7938`'s, so the gradient this module reads is
    #:   comparable with the one it corrects.  ⚠ `PREDICTION.md`'s disclosure probed `Model6('cr')`
    #:   WITHOUT the halving -- a different model -- and `Ⓔ⓶` says so where the numbers are.
    def lens_at(m, x6):
        c = float(m.chi2(x6, bao=False, lensing=False, tau_prior=False))
        if c >= 1e11:
            return None
        return float(m.chi2(x6, bao=False, lensing=True, tau_prior=False)) - c

    def probe(m, x6, i):
        def f(h):
            p, q = list(x6), list(x6)
            p[i] += h
            q[i] -= h
            a, b = lens_at(m, p), lens_at(m, q)
            if a is None or b is None:
                return 0.0, 0.0, True
            return a, b, False
        return f

    grad = {}
    for tag, resolved in (('carried', False), ('resolved', True)):
        m = model(resolved)
        for d, i in sorted(IDX.items()):
            h, der, pair, der2 = _step(probe(m, x_top, i))
            grad['%s_%s' % (tag, d)] = dict(h=h, gradient=der, pair=list(pair) if pair else None,
                                            halved=der2)
            print('    %-9s %-3s  step %-10s gradient %+16.6f   at half-step %+16.6f'
                  % (tag, d, ('%.3g' % h) if h else 'NONE',
                     der if der is not None else float('nan'),
                     der2 if der2 is not None else float('nan')))
    out['gradient'] = grad

    g('Ⓖ⓶ every gradient above was read with a step that REFUSED NOTHING and that is stable under '
      'halving to better than 0.1 per cent',
      all(v['h'] is not None and v['gradient'] is not None for v in grad.values())
      and all(abs(v['halved'] - v['gradient']) <= 1e-3 * max(abs(v['gradient']), 1e-12)
              for v in grad.values()),
      '; '.join('%s h=%.3g drift %.3e' % (k, v['h'],
                                          abs(v['halved'] - v['gradient'])
                                          / max(abs(v['gradient']), 1e-12))
                for k, v in sorted(grad.items()) if v['h']))

    delta, reach = {}, {}
    for d in sorted(IDX):
        gc = grad['carried_%s' % d]['gradient']
        gr = grad['resolved_%s' % d]['gradient']
        if gc is None or gr is None:
            continue
        delta[d] = float(gr - gc)
        reach[d] = float(abs(delta[d]) / BAR[d])
        move = ABSORPTION_CHI2 / BAR[d]
        print('    %-3s carried %+14.6f   re-solved %+14.6f   change %+14.6f   bar %14.6f '
              '(%.4f of it)  ⇒ %+.6f of χ² over the refit`s own move of %.9f'
              % (d, gc, gr, delta[d], BAR[d], reach[d], delta[d] * move, move))
    out['gradient_change'] = delta
    out['bar_reached_fraction'] = reach
    out['chi2_moved'] = {d: float(delta[d] * ABSORPTION_CHI2 / BAR[d]) for d in delta}

    g('Ⓖ⓵ NEITHER bar is reached: re-solving the direction at the top sum moves less `χ²` over the '
      'displacement the refit makes than the %.4f the absorption costs' % ABSORPTION_CHI2,
      len(reach) == len(IDX) and max(reach.values()) < 1.0,
      '; '.join('%s %.6f of its bar, %+.6f of χ²' % (d, reach[d], out['chi2_moved'][d])
                for d in sorted(reach)))

    print('\n  Ⓔ  THE ERRATUM `PREDICTION.md` DISCLOSED, RE-READ ON THE RIGHT MODEL')
    print('  ' + '-' * 102)
    m38 = model(False)
    x_fix38 = x_fix5[:4] + [0.0, x_fix5[4]]
    wall = {}
    for s in (0.0, TOP_SUM):
        xs = x_fix5[:4] + [s, x_fix5[4]]
        p, q = list(xs), list(xs)
        p[IDX['WB']] += 0.05
        q[IDX['WB']] -= 0.05
        cp = float(m38.chi2(p, bao=False, lensing=False, tau_prior=False))
        cq = float(m38.chi2(q, bao=False, lensing=False, tau_prior=False))
        h, der, pair, der2 = _step(probe(m38, xs, IDX['WB']))
        wall['%.2f' % s] = dict(cmb_at_plus=cp, cmb_at_minus=cq, refused=bool(cp >= 1e11
                                                                              and cq >= 1e11),
                                h=h, lensing_gradient=der, halved=der2)
        print('    Σ = %.2f   at `r7938`s step both CMB probes read %.6g / %.6g  ⇒ refused %s;  '
              'inside the box the lensing gradient is %+.6f at step %.3g'
              % (s, cp, cq, cp >= 1e11 and cq >= 1e11, der if der is not None else float('nan'),
                 h if h else float('nan')))
    out['r7938_wb_wall'] = wall
    g('Ⓔ⓵ `r7938`s `ω_b` step REFUSES on both probes at both sums on the model `r7938` itself ran, '
      'so its `gradient = 0.0` is the refusal differenced against itself and not a response',
      all(v['refused'] for v in wall.values()),
      '; '.join('Σ=%s refused %s' % (k, v['refused']) for k, v in sorted(wall.items())))
    g('Ⓔ⓶ and inside the box that direction is NOT inert, so `r7938`s `rank_at_top_sum` is wrong in '
      'its last place -- the numbers `PREDICTION.md` disclosed were on `Model6(\'cr\')` without the '
      'amplitude halving and these replace them',
      all(v['lensing_gradient'] is not None and abs(v['lensing_gradient']) > 1.0
          for v in wall.values()),
      '; '.join('Σ=%s gradient %+.6f' % (k, v['lensing_gradient'])
                for k, v in sorted(wall.items())))
    out['x_fixed_at_zero_sum'] = x_fix38

    #: ⛭ `r7938`'s RANKING is a landed claim and it was read at one step for all five directions.
    #:   Re-read here at the SAME locus -- its own `Σ = 0.30` fixed point -- with each direction's
    #:   step chosen to refuse nothing, so the correction is a comparison and not a new quantity.
    I5r = dict(H0=0, OM=1, WB=2, NS=3, tau=5)
    xs30 = x_fix5[:4] + [TOP_SUM, x_fix5[4]]
    rank = {}
    for d in DIRS5:
        i = I5r[d]
        h, der, _p, d2 = _step(probe(m38, xs30, i), start=(0.002 if d == 'tau' else 0.05))
        rank[d] = dict(h=h, gradient=der, halved=d2)
        print('    %-4s step %-10s lensing gradient %+14.6f   at half-step %+14.6f'
              % (d, ('%.3g' % h) if h else 'NONE', der if der is not None else float('nan'),
                 d2 if d2 is not None else float('nan')))
    out['rank_at_top_sum_reread'] = rank
    order = [d for d in sorted(rank, key=lambda k: -abs(rank[k]['gradient'] or 0.0))]
    out['rank_at_top_sum_order'] = order
    R7938 = ['NS', 'tau', 'OM', 'H0', 'WB']
    g('Ⓔ⓷ the re-read ranking at `r7938`s own locus is %s against its %s: the first three places '
      'stand and the last two SWAP, which is the whole of the correction'
      % (order, R7938),
      order[:3] == R7938[:3] and order[3:] == ['WB', 'H0'],
      '; '.join('%s %+.4f' % (d, rank[d]['gradient']) for d in order))
    #: ⛔ and the ORDERING surviving is not the magnitudes surviving: `r7938` read all five at one
    #:   step, and three of the five move once the step is chosen per direction.
    R38G = {'H0': -14.744296494889113, 'OM': -452.08265069215486,
            'NS': -568.475653516266, 'WB': 0.0, 'tau': -461.40477090094123}
    repro, moved = [], []
    for d in DIRS5:
        a, b = R38G[d], rank[d]['gradient']
        (repro if abs(a - b) <= 1e-6 * max(abs(a), 1.0) else moved).append(
            (d, a, b, (abs(b - a) / abs(a) * 100.0) if a else float('inf')))
    out['r7938_gradient_reproduced'] = [r[0] for r in repro]
    out['r7938_gradient_moved'] = {r[0]: dict(r7938=r[1], reread=r[2], pct=r[3]) for r in moved}
    g('Ⓔ⓸ `r7938`s MAGNITUDES do not all survive the step: %d of 5 reproduce exactly and %d move, '
      'so what `r7938` established is the ORDERING and not the numbers'
      % (len(repro), len(moved)),
      len(repro) >= 2 and len(moved) >= 1,
      'reproduced %s; moved %s'
      % ([r[0] for r in repro],
         '; '.join('%s %+.4f to %+.4f (%.2f %%)' % (r[0], r[1], r[2], r[3]) for r in moved)))

    print('\n  Ⓞ  THE MIDPOINT SPLIT OF THE LENSING CHANGE, FIXED POINT TO THE 0.30 PROFILE POINT')
    print('  ' + '-' * 102)
    mid = [0.5 * (a + b) for a, b in zip(x_fix, x_top)]
    move = [b - a for a, b in zip(x_fix, x_top)]
    I5 = dict(H0=0, OM=1, WB=2, NS=3, tau=5)
    split = {}
    for tag, resolved in (('carried', False), ('resolved', True)):
        m = model(resolved)
        f0, fT = lens_at(m, x_fix), lens_at(m, x_top)
        act = (fT - f0) if (f0 is not None and fT is not None) else None
        first, steps = {}, {}
        for d in DIRS5:
            i = I5[d]
            h, der, _p, _d2 = _step(probe(m, mid, i))
            steps[d] = h
            first[d] = (der * move[i]) if der is not None else None
        tot = sum(v for v in first.values() if v is not None)
        close = (100.0 * abs(tot - act) / abs(act)) if act not in (None, 0.0) else None
        split[tag] = dict(fixed=f0, top=fT, actual=act, first_order_mid=first,
                          first_order_mid_total=float(tot), closure_pct=close,
                          steps=steps, move=move, mid=mid)
        print('    %-9s actual %+12.6f   midpoint total %+12.6f   closure %s'
              % (tag, act if act is not None else float('nan'), tot,
                 ('%.6f %%' % close) if close is not None else '--'))
        print('      ' + '  '.join('%s %+10.5f' % (d, first[d]) for d in DIRS5
                                   if first[d] is not None))
    out['midpoint_split'] = split
    cl = [v['closure_pct'] for v in split.values() if v['closure_pct'] is not None]
    g('Ⓞ⓵ the MIDPOINT split closes the lensing change to better than 1 per cent on both response '
      'sets, which is what `69` ruled it is for',
      len(cl) == 2 and max(cl) < 1.0,
      '; '.join('%s %.6f %%' % (k, v['closure_pct']) for k, v in sorted(split.items())))
    dNS = (split['resolved']['first_order_mid']['NS']
           - split['carried']['first_order_mid']['NS'])
    dWB = (split['resolved']['first_order_mid']['WB']
           - split['carried']['first_order_mid']['WB'])
    out['midpoint_share_change'] = dict(NS=float(dNS), WB=float(dWB))
    print('    ⌗ the re-solution moves the tilt`s midpoint share by %+.6f of χ² and the baryon '
          'density`s by %+.6f, against the %.4f the absorption costs' % (dNS, dWB,
                                                                         ABSORPTION_CHI2))

    out['gates_ran'] = len(RAN)
    out['gates_failed'] = list(FAILS)
    out['seconds'] = time.time() - t0all
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  %d gate(s) ran, %d failed%s' % (len(RAN), len(FAILS),
                                               (': ' + '; '.join(FAILS)) if FAILS else ''))
    print('  record: %s   (%.1f s)' % (os.path.relpath(OUT, BW), out['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
