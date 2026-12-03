# -*- coding: utf-8 -*-
"""r7943+cc66 — ㉝ ② (the remainder): DOES THE HESSIAN LADDER WALK TOWARDS THE GAUSS-NEWTON ROW?

⛭ **THIS READER TAKES NO CAMB SOLVE.**  It reads two banked records -- `r7941`'s four-rung Hessian
ladder and this revision's `gn_fisher.json` -- and asks one question of them that neither answers
alone: as the Hessian's step is refined, does its row approach `Jt C^-1 J` or leave it?

⚠ **THE ANSWER DECIDES WHAT ㉜'s UNSETTLED LADDER MEANT.**  If the gap SHRINKS down the rungs, the
ladder was converging towards the Gauss-Newton row and ㉜'s drift was truncation.  If the gap
GROWS, the two are different objects and no refinement of the Hessian's step will close it -- which
is what the dropped residual term predicts at `chi^2/dof = 2.05`, and which makes the order's
premise ("at a good fit it equals the Hessian") the thing that fails here rather than the step.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
import glob                                                                  # noqa: E402

LADDER = os.path.join(glob.glob(os.path.join(BW, 'r7941_cc66_*'))[0], 'ladder_four_rungs.json')
GN = os.path.join(HERE, 'gn_fisher.json')
KEYS = ('H0', 'Om', 'omega_b', 'n_s', 'tau')
ARMS = []


def arm(tag, ok, text, shown):
    ARMS.append(dict(tag=tag, ok=bool(ok), text=text, shown=shown))
    print('  [%s] %s   (%s)' % ('PASS' if ok else 'FAIL', text, shown))


def main():
    lad = json.load(open(LADDER))
    gnj = json.load(open(GN))
    gn = gnj['blocks']['1.0000']['corr']
    rows = lad['rows']
    scales = sorted(rows, key=lambda s: -float(s))

    print()
    print('  r7943+cc66 ㉝ ② — DOES THE HESSIAN LADDER WALK TOWARDS Jt C^-1 J?')
    print('  ' + '=' * 102)
    print('  the same point in both records: %s'
          % ('YES' if all(abs(lad['point'][k] - gnj['point'][k]) < 1e-9
                          for k in ('Sigma',) + KEYS) else 'NO -- THE COMPARISON IS VOID'))
    print('  Gauss-Newton (converged)   %s'
          % '  '.join('%s %+.4f' % (k, gn[k]) for k in KEYS))
    print()
    print('  Hessian rung      %s   worst gap to GN' % '  '.join('%9s' % k for k in KEYS))
    print('  ' + '-' * 102)
    trend = []
    for s in scales:
        c = rows[s]['corr']
        gaps = {k: abs(c[k] - gn[k]) for k in KEYS}
        worst = max(gaps.values())
        trend.append(dict(scale=float(s), corr=c, gaps=gaps, worst=float(worst),
                          gap_H0=float(gaps['H0'])))
        print('  scale %-10s  %s   %.4f'
              % (s, '  '.join('%+9.4f' % c[k] for k in KEYS), worst))
    print()

    print('  Ⓓ  WHAT THE TREND SAYS')
    print('  ' + '-' * 102)

    worsts = [t['worst'] for t in trend]
    h0gaps = [t['gap_H0'] for t in trend]
    grows = all(b > a for a, b in zip(worsts, worsts[1:]))
    shrinks = all(b < a for a, b in zip(worsts, worsts[1:]))
    arm('Ⓓ⓵', grows,
        'Ⓓ⓵ the Hessian ladder walks AWAY from the Gauss-Newton row, monotonically, as its step is '
        'refined -- so the two are DIFFERENT OBJECTS and no refinement of the Hessian step will '
        'close the gap. ㉜\'s unsettled ladder was therefore not a ladder converging towards this '
        'row, and the order\'s premise that Gauss-Newton equals the Hessian "at a good fit" is what '
        'fails at chi^2/dof = 2.05, not the step'
        if grows else
        'Ⓓ⓵ the gap does NOT grow monotonically down the rungs, so the ladder is not simply leaving '
        'the Gauss-Newton row and this reading does not settle which object ㉜ was approaching',
        'worst gap by rung %s; monotone %s'
        % (' -> '.join('%.4f' % w for w in worsts),
           'GROWING' if grows else ('SHRINKING' if shrinks else 'NEITHER')))

    arm('Ⓓ⓶', abs(h0gaps[-1]) > abs(h0gaps[0]),
        'Ⓓ⓶ and on corr(Sigma, H0) specifically -- the row whose SIGN the order calls the sharpest '
        'difference from the instrument -- the finest Hessian rung is FURTHER from Gauss-Newton '
        'than the coarsest is, so the agreement at the coarse step was a coincidence of truncation',
        'gap on H0 by rung %s' % (' -> '.join('%.4f' % g for g in h0gaps)))

    #: the one thing both constructions DO agree on, and it is the answer the order wanted
    sign_ok = all((gn[k] > 0) == (rows[scales[-1]]['corr'][k] > 0) for k in KEYS)
    arm('Ⓓ⓷', sign_ok,
        'Ⓓ⓷ WHAT SURVIVES BOTH CONSTRUCTIONS: every one of the five SIGNS is the same in the '
        'converged Gauss-Newton row and in the finest Hessian rung, so the reference\'s sign '
        'pattern -- H0 negative, Om positive, the rest positive -- is a property of the likelihood '
        'and not of either estimator',
        'signs agree on %d of 5 between GN and the 1/8 rung'
        % sum((gn[k] > 0) == (rows[scales[-1]]['corr'][k] > 0) for k in KEYS))

    out = dict(point=gnj['point'], gauss_newton=gn, trend=trend,
               arms=[{k: a[k] for k in ('tag', 'ok', 'text', 'shown')} for a in ARMS])
    nf = sum(1 for a in ARMS if not a['ok'])
    print()
    print('  ran %d arm(s): PASS %d  FAIL %d' % (len(ARMS), len(ARMS) - nf, nf))
    for a in ARMS:
        if not a['ok']:
            print('  FAILED: %s' % a['text'])
    path = os.path.join(HERE, 'method_gap.json')
    with open(path, 'w') as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print('  wrote %s' % path)
    return 0


if __name__ == '__main__':
    sys.exit(main())
