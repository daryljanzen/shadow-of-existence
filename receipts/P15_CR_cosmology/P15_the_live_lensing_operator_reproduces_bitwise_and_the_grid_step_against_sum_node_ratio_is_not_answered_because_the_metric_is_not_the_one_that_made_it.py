#!/usr/bin/env python3
"""r7967 (cc66) items 41(2) and 41(5) -- READ BACK OFF THEIR OWN RECORDS.

COMPUTES: the reproduction of node 60's live lensing operator at the reference node by this seat's
own kernel and its own reader -- the pinned bank digest, the two banks' axes, and the worst
scale-relative deviation against 60's banked operator, with its failability; and, for the
grid-step-against-sum-node ratio, the whitened moves of CAMB's own binned lensed/unlensed ratio on
60's 555-bin mask under one grid step in each of four parameters and one sum node, together with
the control that measures 60's OWN banked operator through the same metric.

SCOPE -- what this receipt does NOT compute.  It does not re-derive 60's limit columns, its
alignment cosines, its operator identity at the reference node, or any of its instrument ratios; it
forms no limit and no share; it does not adjudicate whether a grid step moves lensing more than a
sum node, because the control in this very pass shows the metric used here is not the metric that
produced 60's figures -- that question is reported UNANSWERED and the receipt pins the control
rather than a verdict.  It mints no quote-pin key.
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'computations', 'beyond_the_wall',
                   'r7967_cc66_the_live_operator_reproduced_and_cambs_own_ratio_under_one_grid_'
                   'step_against_one_sum_node')

_bad, _ran = [], []


def arm(label, ok):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label)
    if not ok:
        _bad.append(label)


def main():
    OP = json.load(io.open(os.path.join(DIR, 'reproduce_operator.json'), encoding='utf-8'))
    CA = json.load(io.open(os.path.join(DIR, 'camb_ratio_steps.json'), encoding='utf-8'))
    CT = json.load(io.open(os.path.join(DIR, 'instrument_same_metric.json'), encoding='utf-8'))

    # ---- item 41(2) ------------------------------------------------------------------------------
    arm('the bank the operator is built on is the pinned one: the digest over node 60`s own '
        'reduction of its tracked files is %s, which is the pinned value, and the manifest covers '
        'ninety-six files' % OP['bank_digest'][:16],
        OP['bank_digest'] == OP['pinned_digest'] and OP['bank_manifest_files'] == 96)
    arm('and every one of those files was FOUND on disk and hashes to what the manifest says, so '
        'the check cannot have passed by measuring nothing: the found count equals the manifest '
        'size and nothing differs',
        OP['manifest_checked'] == OP['bank_manifest_files'] and not OP['manifest_bad']
        and OP['manifest_missing'] == 0)
    arm('the instrument`s banked unlensed spectra span the bank`s own axis and its extended '
        'potential its own reach, and the dense axis is built to four thousand',
        tuple(OP['bank_axis']) == (100.0, 1996.0)
        and tuple(OP['potential_reach']) == (8.0, 2500.0) and OP['lmax'] == 4000)
    #: the figure the INDEX row prints, pinned by a comparison against the record and not a regex
    _W = float(OP['worst_overall'])
    arm('the operator reproduces node 60`s banked one with a worst scale-relative deviation of '
        '%.6e, below the bar of 1e-10 registered before the operator existed' % _W, _W < 1e-10)
    arm('and the reproduction is EXACT, not merely inside the bar: the worst deviation is zero on '
        'each of the three objects separately',
        all(float(v['worst_over_rms']) == 0.0 for v in OP['worst'].values()))
    arm('each of those three objects was compared over the whole dense axis, four thousand and one '
        'multipoles, and not over a sub-range',
        all(int(v['n']) == 4001 for v in OP['worst'].values()))
    _P = float(OP['perturbed_worst_overall'])
    arm('the bar is FAILABLE and that is measured: perturbing the banked input by one part in a '
        'million moves the worst to %.6e, above the bar' % _P, _P > 1e-10)

    # ---- item 41(5), and the control that governs it ---------------------------------------------
    _B0 = CA['bases']['base_sum_0']
    arm('the grid-step measurement uses node 60`s own mask of five hundred and fifty-five bins at '
        'both bases, and its own Cholesky factor reproduces a vector`s chi-squared, so no diagonal '
        'stood in for it',
        all(int(b['bins']) == 555 and float(b['chi2_through_the_factor_rel']) < 1e-8
            for b in CA['bases'].values()))
    arm('both base sums were measured rather than one chosen silently, since the registration did '
        'not pin which: the node moves from zero and from the seat`s own point of record',
        sorted(CA['bases']) == ['base_sum_0', 'base_sum_0.06'])
    arm('CAMB`s own ratios to the sum node, on node 60`s construction, are not within a factor of '
        'three of the instrument`s for three of the four parameters',
        sum(1 for v in CA['within_factor_3'].values() if not v) == 3)
    #: AND THIS IS THE ARM THAT GOVERNS THE ONE ABOVE, WHICH IS WHY IT IS HERE
    arm('BUT THE METRIC IS NOT THE ONE THAT PRODUCED THE INSTRUMENT`S FIGURES, measured and not '
        'supposed: applied to node 60`s OWN banked operator the same metric misses its own '
        'published ratios for three of four parameters, so the CAMB comparison cannot adjudicate '
        'the claim and is reported unanswered',
        CT['metric_faithful'] is False
        and sum(1 for v in CT['within_factor_3'].values() if not v) == 3)
    arm('the control ran on the same mask and the same factor as the measurement it governs, so it '
        'is a comparison of metrics and not of masks',
        int(CT['bins']) == int(_B0['bins']) and float(CT['chi2_through_the_factor_rel']) < 1e-8)
    arm('and the metric`s disagreement is parameter-dependent rather than a scale: it recovers the '
        'baryon-density ratio to within a few per cent while missing the expansion-rate one by '
        'about an order of magnitude',
        abs(CT['ratios']['WB'] / CT['sixty']['WB'] - 1.0) < 0.05
        and (CT['sixty']['H0'] / CT['ratios']['H0']) > 5.0)
    arm('the control needed no solve of its own, having read the instrument`s sixteen banked tags, '
        'while the CAMB measurement took twelve',
        int(CA['solves']) == 12 and 'solves' not in CT)

    print()
    print('  %d arm(s), %d failed' % (len(_ran), len(_bad)))
    assert len(_bad) == 0, 'arms failed: %s' % _bad
    return 0


if __name__ == '__main__':
    sys.exit(main())
