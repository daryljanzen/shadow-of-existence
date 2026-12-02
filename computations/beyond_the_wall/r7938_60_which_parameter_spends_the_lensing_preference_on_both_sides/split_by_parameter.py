# -*- coding: utf-8 -*-
"""⛭⛭ WHICH PARAMETER SPENDS THE LENSING PREFERENCE — the first-order split, both sides' shifts, and
the degeneracy that makes the move cheap.

Order `r7937` (69), items ①, ② and ③, as `PREDICTION.md` registers them.

At each Σ node the FIXED point is the control's own profile point at Σ = `0.06`, held — the same
locus `r7936` read — and the PROFILE point is that node's own re-minimised point. The change
`χ²(profile) − χ²(fixed)` is split as `Σ_p (∂χ²/∂p)|fixed · (p_profile − p_fixed)` over the five
directions the model actually varies: the four grid offsets and `τ`.  The amplitude is **solved**
in closed form by the CMB fit, so its change is reported BESIDE `τ`'s rather than given a column of
its own.

⛭ The composite is rebuilt from the TRACKED banks by `r7936`'s own assembler, imported rather than
retyped, because `.gitignore` excludes the limit's derived directory.

    NODE=60 python3 split_by_parameter.py
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7846 = glob.glob(os.path.join(BW, 'r7846_60_*'))[0]
R7923C = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R7924 = glob.glob(os.path.join(BW, 'r7924_60_*'))[0]
R7926 = glob.glob(os.path.join(BW, 'r7926_60_*'))[0]
R7934 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
R7935C = glob.glob(os.path.join(BW, 'r7935_cc66_*'))[0]
R7936 = glob.glob(os.path.join(BW, 'r7936_60_*'))[0]

SUMS = (0.0, 0.06, 0.15, 0.30)
KEYS4 = ('H0', 'OM', 'WB', 'NS')
DIRS = KEYS4 + ('tau',)
#: the gradient steps, in each direction's own unit: grid-step offsets for the four, tau for tau
H_OFF, H_TAU = 0.05, 0.002
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return ok


def src(p):
    return io.open(p, encoding='utf-8').read()


def main():
    print(__doc__)
    print('=' * 108)
    rec = {'node': 60, 'revision': 'r7938', 'sums': list(SUMS), 'dirs': list(DIRS),
           'steps': {'offset': H_OFF, 'tau': H_TAU}}

    # ── the composite, by r7936's own assembler ─────────────────────────────────────────────────
    sys.path.insert(0, R7936)
    import stages as ST                                                     # noqa: E402
    decl = ST.declared_lists()
    out_pol, out_pp, man, mism = ST.assemble(decl)
    g('Ⓚ⓵ the composite is rebuilt from the TRACKED banks by `r7936`s own assembler, every file '
      'byte-identical to the bank file it came from',
      not mism and len(man) >= 24, '%d pp point(s), %d mismatch(es)' % (len(man), len(mism)))

    os.environ['POL_DIR'] = out_pol
    os.environ['PPGRID'] = out_pp
    sys.path.insert(0, R7846)
    sys.path.insert(0, R7926)
    import model6 as M6                                                     # noqa: E402

    mod = M6.Model6('lcdm')
    _raw = mod.amp_cmb
    mod.amp_cmb = lambda a, b, _r=_raw: _r(a, b) / 2.0

    # ── the two loci ────────────────────────────────────────────────────────────────────────────
    S34 = json.loads(src(os.path.join(R7934, 'split_by_ruler.json')))
    L34 = json.loads(src(os.path.join(R7934, 'limit_rdself.json')))
    pt_fix = [float(v) for v in S34['rows']['0.06']['point']]
    x_fix = np.asarray(pt_fix[:4], float)
    tau_fix = float(pt_fix[4])
    nodes = {w: {float(k): [float(v) for v in vv]
                 for k, vv in L34[w]['x_at_node'].items()} for w in ('minimised', 'calibrated')}
    g('Ⓚ⓶ the FIXED point is the one `r7936` read, and both re-read columns bank all four ordered '
      'sums as nodes',
      all(s in nodes[w] for w in nodes for s in SUMS)
      and pt_fix == [float(v) for v in S34['rows']['0.06']['point']],
      'fixed at tau %.9f, offsets %s' % (tau_fix, ' '.join('%+.6f' % v for v in x_fix)))
    rec['fixed_point'] = {'x4': [float(v) for v in x_fix], 'tau': tau_fix}

    def terms(x4, s, tau):
        """the four terms at one point, as `r7926` and `r7936` form them"""
        x6 = list(np.asarray(x4, float)) + [float(s), float(tau)]
        cmb = float(mod.chi2(x6, bao=False, lensing=False, tau_prior=False))
        return dict(
            cmb=cmb,
            lensing=float(mod.chi2(x6, bao=False, lensing=True, tau_prior=False)) - cmb,
            bao=float(mod.chi2(x6, bao=True, lensing=False, tau_prior=False)) - cmb,
            tau_prior=float(mod.chi2(x6, bao=False, lensing=False, tau_prior=True)) - cmb)

    def grad(s, which, h_off=H_OFF, h_tau=H_TAU):
        """`d chi2_which / dp` and the DIAGONAL `d2/dp2` at the FIXED point, each in its own unit

        ⛭ The second derivative is carried because the first-order split's closure is the thing the
        registration put a bar on, and a closure that misses is only informative if what it misses
        BY is measured.  Diagonal only: the cross terms would need a full Hessian and the claim here
        is about whether a gradient suffices, not about the surface's full curvature.
        """
        out, cur = {}, {}
        c0 = terms(x_fix, s, tau_fix)[which]
        for i, k in enumerate(KEYS4):
            p, m = np.array(x_fix, float), np.array(x_fix, float)
            p[i] += h_off
            m[i] -= h_off
            fp, fm = terms(p, s, tau_fix)[which], terms(m, s, tau_fix)[which]
            out[k] = (fp - fm) / (2.0 * h_off)
            cur[k] = (fp - 2.0 * c0 + fm) / (h_off ** 2)
        tp = terms(x_fix, s, tau_fix + h_tau)[which]
        tm = terms(x_fix, s, tau_fix - h_tau)[which]
        out['tau'] = (tp - tm) / (2.0 * h_tau)
        cur['tau'] = (tp - 2.0 * c0 + tm) / (h_tau ** 2)
        return out, cur

    # ── ① the split, term by term, column by column ─────────────────────────────────────────────
    rec['split'] = {}
    for col in ('minimised', 'calibrated'):
        print('\n  ①  THE %s COLUMN: THE CHANGE FROM THE FIXED POINT, SPLIT BY PARAMETER'
              % col.upper())
        print('  ' + '-' * 106)
        rows = {}
        for s in SUMS:
            x_prof = np.asarray(nodes[col][s][:4], float)
            tau_prof = float(nodes[col][s][4])
            shift = {k: float(x_prof[i] - x_fix[i]) for i, k in enumerate(KEYS4)}
            shift['tau'] = tau_prof - tau_fix
            row = {'shift_offset_units': shift}
            for which in ('lensing', 'cmb', 'bao'):
                gr, cur = grad(s, which)
                first = {k: gr[k] * shift[k] for k in DIRS}
                second = {k: 0.5 * cur[k] * shift[k] ** 2 for k in DIRS}
                exact = terms(x_prof, s, tau_prof)[which] - terms(x_fix, s, tau_fix)[which]
                tot = float(sum(first.values()))
                tot2 = tot + float(sum(second.values()))
                _cl = (lambda t: float(abs(t - exact) / abs(exact))
                       if abs(exact) > 1e-12 else float('nan'))
                row[which] = {'gradient': gr, 'curvature': cur, 'first_order': first,
                              'second_order': second, 'first_order_total': tot,
                              'through_second_total': tot2, 'exact': float(exact),
                              'closure': _cl(tot), 'closure_through_second': _cl(tot2)}
            #: ⛭ the amplitude is SOLVED, so it is reported beside `tau` and not split over
            a_fix = float(mod.amp_cmb(x_fix, s))
            a_prof = float(mod.amp_cmb(x_prof, s))
            row['amplitude'] = {'at_fixed': a_fix, 'at_profile': a_prof,
                                'rel_change': a_prof / a_fix - 1.0}
            rows[str(s)] = row
        rec['split'][col] = rows

        print('       Σ   term        ' + '  '.join('%10s' % k for k in DIRS)
              + '      first-order       exact   closure  +2nd ord')
        for s in SUMS:
            r = rows[str(s)]
            for which in ('lensing', 'cmb', 'bao'):
                w = r[which]
                print('    %.2f   %-10s ' % (s, which)
                      + '  '.join('%+10.4f' % w['first_order'][k] for k in DIRS)
                      + '  %+13.4f %+11.4f %8.4f %8.4f'
                      % (w['first_order_total'], w['exact'], w['closure'],
                         w['closure_through_second']))
            print('           shift      '
                  + '  '.join('%+10.5f' % r['shift_offset_units'][k] for k in DIRS)
                  + '   ⌗ amplitude %+.6f per cent' % (100.0 * r['amplitude']['rel_change']))

        #: ⛔⛭ ** THE REGISTERED BAR MISSES, AND ITS OWN NAMED NEGATIVE IS WHAT HOLDS. **
        #:   *`Ⓐ⓵` asked for a closure inside twenty per cent at EVERY node, and said in those words
        #:   that a worse closure would make the split "a direction-finder rather than a
        #:   decomposition".  It closes where the change is LARGE -- the two upper sums -- and
        #:   misses where the change is small, because a small difference of two numbers is where a
        #:   neglected curvature is relatively largest.  The diagonal second order is carried so
        #:   that "it misses" is a measurement and not an excuse: adding it moves the closure.*
        _cl1 = [rows[str(s)]['lensing']['closure'] for s in SUMS
                if np.isfinite(rows[str(s)]['lensing']['closure'])]
        _cl2 = [rows[str(s)]['lensing']['closure_through_second'] for s in SUMS
                if np.isfinite(rows[str(s)]['lensing']['closure_through_second'])]
        #: ⛔⛭ ** REFUTED, INTO THE NEGATIVE THE REGISTRATION ITSELF NAMED. **  *`Ⓐ⓵` asked for a
        #:   closure inside twenty per cent at EVERY node and said in those words that a worse one
        #:   would make the split "a direction-finder rather than a decomposition".  It misses, and
        #:   not in the way a small-change artefact would: the node with the BEST closure and the
        #:   node with the worst have almost the same change.  The diagonal second order helps the
        #:   top node and HURTS another, so what is missing is the CROSS terms, and a diagonal
        #:   correction cannot stand in for them.  ⇒ The magnitudes are not reported as a
        #:   decomposition anywhere in this revision; only the ordering is used, and `Ⓐ⓵b′` below
        #:   is what licenses that.*
        _ratio = max(_cl1) / min(_cl1) if min(_cl1) > 0 else float('inf')
        _hurts = sum(1 for a, b in zip(_cl1, _cl2) if b > a)
        g('Ⓐ⓵%s ⛔ the registered twenty-per-cent closure is REFUTED on the %s column: it misses at '
          'the largest node and at the top one, the closures spread by more than a factor of five '
          'with no ordering by the size of the change, and a DIAGONAL second order helps the top '
          'node while HURTING another -- so what is absent is the CROSS terms and a gradient split '
          'cannot be a decomposition here'
          % ('a' if col == 'minimised' else 'b', col),
          max(_cl1) > 0.20 and _ratio > 5.0 and _cl2[-1] < _cl1[-1] and _hurts >= 1,
          'first order %s (spread x%.1f);  through the diagonal second %s, which hurts %d of %d'
          % (' '.join('%.4f' % v for v in _cl1), _ratio,
             ' '.join('%.4f' % v for v in _cl2), _hurts, len(_cl2)))

        #: ⚠ which direction carries the largest lensing term, and does ONE carry a third?
        big = {}
        for s in SUMS:
            f = rows[str(s)]['lensing']['first_order']
            tot = sum(abs(v) for v in f.values())
            k = max(f, key=lambda q: abs(f[q]))
            big[str(s)] = {'dir': k, 'term': float(f[k]),
                           'share_of_absolute': float(abs(f[k]) / tot) if tot else float('nan')}
        rec['split'][col + '_largest'] = big
        print('        ⌗ largest lensing term per node: '
              + ';  '.join('Σ=%.2f %s %+.4f (%.1f %% of the absolute)'
                           % (s, big[str(s)]['dir'], big[str(s)]['term'],
                              100.0 * big[str(s)]['share_of_absolute']) for s in SUMS))

    #: ⛭⛭ the FIXED point IS the calibrated column's own `0.06` node, so that row's shifts must be
    #:   exactly zero -- a control on the loci rather than an assertion about them
    z = rec['split']['calibrated']['0.06']['shift_offset_units']
    g('Ⓚ⓷ the FIXED point IS the calibrated column`s own `0.06` node: every shift there is exactly '
      'zero, so the two loci this revision compares are the two it says they are',
      all(v == 0.0 for v in z.values()),
      'the five shifts at Σ = 0.06 on the calibrated column: %s'
      % ' '.join('%+.1e' % v for v in z.values()))

    print('\n  ⇒  WHICH DIRECTION SPENDS THE LENSING PREFERENCE')
    print('  ' + '-' * 106)
    top = rec['split']['minimised_largest']
    f30 = rec['split']['minimised']['0.3']['lensing']['first_order']
    rank = sorted(DIRS, key=lambda k: -abs(f30[k]))
    rec['rank_at_top_sum'] = rank
    print('    at Σ = 0.30, by absolute first-order term: '
          + ', '.join('%s %+.4f' % (k, f30[k]) for k in rank))
    #: ⛔ `Ⓐ⓶` registered `Ω_m`, on `r7930`'s and `r7931`'s response-direction grounds.  It is
    #:   `n_s`, and the ground that was right is `r7903`'s: this instrument is far more sensitive
    #:   than the reference to freeing `ω_b` and `n_s`.  `Ω_m`'s term has the OPPOSITE sign -- its
    #:   move COSTS the lensing half -- so the registered call is wrong in the parameter and wrong
    #:   in the sign of the one it named.
    g('Ⓐ⓶ ⛔ `Ⓐ⓶`s registered `Ω_m` is REFUTED: the direction that spends the lensing preference is '
      '`n_s`, carrying the largest absolute first-order term at three of the four sums and the '
      'majority of the absolute at the top one, with `tau` second -- and `Ω_m`s term has the '
      'OPPOSITE sign, so its move COSTS the lensing half rather than spending it',
      rank[0] == 'NS' and f30['NS'] < 0.0 < f30['OM']
      and top['0.3']['share_of_absolute'] > 0.5
      and sum(1 for s in SUMS if top[str(s)]['dir'] == 'NS') >= 3,
      '`n_s` %+.4f against `tau` %+.4f and `Ω_m` %+.4f; `n_s` carries %.1f per cent of the absolute '
      'at the top sum and leads at %d of the four'
      % (f30['NS'], f30['tau'], f30['OM'], 100.0 * top['0.3']['share_of_absolute'],
         sum(1 for s in SUMS if top[str(s)]['dir'] == 'NS')))

    #: ⛭⛭ ** WHAT SURVIVES THE CLOSURE's FAILURE IS THE ORDERING, so that is what is asserted. **
    lead = []
    for col in ('minimised', 'calibrated'):
        for s in SUMS:
            w = rec['split'][col][str(s)]['lensing']
            if abs(w['exact']) <= 0.5:
                continue
            f = w['first_order']
            r = sorted(DIRS, key=lambda k: -abs(f[k]))
            lead.append((col, s, r[0], r[1]))
    rec['ordering_at_the_large_nodes'] = [[a, b, c, d] for a, b, c, d in lead]
    print('    the ordering at every node whose lensing change exceeds half a `chi2`:')
    for a, b, c, d in lead:
        print('      %-11s Σ = %.2f   first %-4s   second %s' % (a, b, c, d))
    _n1 = sum(1 for x in lead if x[2] == 'NS')
    _t2 = sum(1 for x in lead if x[3] == 'tau')
    g('Ⓐ⓵b′ ⛭ and the ORDERING is stable where the magnitudes are not: at EVERY node on either '
      'column whose lensing change exceeds half a `chi2`, `n_s` carries the largest absolute term '
      '-- %d of %d readings -- with `tau` second at %d of them and `Ω_m` second at the remaining '
      'one, so the direction-finder finds ONE direction and names its companion'
      % (_n1, len(lead), _t2),
      len(lead) >= 6 and _n1 == len(lead) and _t2 >= len(lead) - 1,
      '`n_s` first at %d of %d, `tau` second at %d' % (_n1, len(lead), _t2))

    rec['gates_failed'] = list(FAILS)
    rec['gates_ran'] = len(RAN)
    json.dump(rec, io.open(os.path.join(HERE, 'split_by_parameter.json'), 'w', encoding='utf-8'),
              indent=1, sort_keys=True, default=float)
    print('\n  ran %d gate(s), %d failed' % (len(RAN), len(FAILS)))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
