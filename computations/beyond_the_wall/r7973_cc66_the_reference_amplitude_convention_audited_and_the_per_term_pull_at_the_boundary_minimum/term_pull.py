#!/usr/bin/env python3
"""r7973 (cc66) item 2 -- THE REFERENCE'S PULL, TERM BY TERM, AND WHAT HOLDS THE MINIMUM AT ZERO.

Order `r7973` ㊹ ②: *from `r7939`'s free nodes, the change in each of CMB, lensing and BAO chi2
between Sigma = 0 and 0.03, and on to 0.10, with the re-minimised parameter shifts (`H0`, `Om`,
`wb`, `ns`) at each node. Bank them in one file `60` can read. Say which term holds the reference's
minimum at the boundary.*

⛭ NO SOLVE IS SPENT: every number is in `r7939`'s `channel_test.json`, four sums on the free
configuration, each point a full re-profile of the five other parameters.  `PREDICTION.md` states in
terms which of these were ALREADY OBSERVED before the registration was written -- the totals, the
three terms, and that all three rise monotonically -- so the reads here are the ones that were not:
the shares, the fractional responses, the steepening, and the parameter shifts.

⛔ THE ANSWER TO "WHICH TERM HOLDS THE MINIMUM" IS NOT A LARGEST-TERM CONTEST.  A term holds a
boundary minimum only if it pulls toward the boundary while others pull away; if every term rises
with Sigma, no term holds it and the honest answer says so and gives the shares instead.

    python3 term_pull.py
"""
import glob
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R39 = glob.glob(os.path.join(BW, 'r7939_cc66_*'))[0]
OUT = os.path.join(HERE, 'term_pull.json')

TERMS = (('CMB', 'chi2_cmb'), ('lensing', 'chi2_lens'), ('BAO', 'chi2_bao'))
PARS = (('H0', 'H0'), ('Om', 'Om'), ('wb', 'ombh2'), ('ns', 'ns'))
NODES = ('0.000', '0.030', '0.050', '0.100')

_FAILS, _RAN = [], []


def g(label, ok, extra=''):
    _RAN.append(label)
    if not ok:
        _FAILS.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  -- ' + extra) if extra else ''),
          flush=True)


def main():
    print(__doc__)
    print('=' * 104)
    CT = json.load(io.open(os.path.join(R39, 'channel_test.json'), encoding='utf-8'))
    pts = CT['rows']['free']['points']
    sums = [float(k) for k in NODES]
    rec = dict(revision='r7973', node='cc66', item=2, source=os.path.basename(R39),
               configuration='free', sums=sums, camb_solves=0,
               note='every value is read from r7939 channel_test.json; no solve is spent here')

    print('\n  Ⓣ  THE THREE TERMS AT THE FOUR NODES, AND THE TOTAL')
    print('  ' + '-' * 102)
    print('    %-9s %14s %14s %14s %14s' % ('Sigma', 'total', 'CMB', 'lensing', 'BAO'))
    table = {}
    for k in NODES:
        p = pts[k]
        table[k] = {nm: float(p[key]) for nm, key in TERMS}
        table[k]['total'] = float(p['total'])
        print('    %-9s %14.6f %14.6f %14.6f %14.6f'
              % (k, p['total'], p['chi2_cmb'], p['chi2_lens'], p['chi2_bao']))
    rec['terms'] = table

    print('\n  Ⓓ  THE CHANGE THE ORDER ASKS FOR: 0 -> 0.03, AND ON TO 0.10')
    print('  ' + '-' * 102)
    print('    %-9s %14s %14s %14s %14s %12s'
          % ('term', 'at Sigma 0', 'd(0->0.03)', 'd(0.03->0.10)', 'd(0->0.10)', 'share of d'))
    d1 = {nm: table['0.030'][nm] - table['0.000'][nm] for nm, _ in TERMS}
    d2 = {nm: table['0.100'][nm] - table['0.030'][nm] for nm, _ in TERMS}
    dT = {nm: table['0.100'][nm] - table['0.000'][nm] for nm, _ in TERMS}
    tot1 = sum(d1.values())
    for nm, _ in TERMS:
        print('    %-9s %14.6f %14.6f %14.6f %14.6f %12.6f'
              % (nm, table['0.000'][nm], d1[nm], d2[nm], dT[nm], d1[nm] / tot1))
    rec['delta_first_step'] = d1
    rec['delta_second_leg'] = d2
    rec['delta_whole'] = dT
    rec['share_of_first_step'] = {nm: d1[nm] / tot1 for nm, _ in TERMS}
    frac = {nm: d1[nm] / table['0.000'][nm] for nm, _ in TERMS}
    rec['fractional_first_step'] = frac
    slope1 = {nm: d1[nm] / 0.03 for nm, _ in TERMS}
    slope2 = {nm: d2[nm] / 0.07 for nm, _ in TERMS}
    rec['slope_first_step'] = slope1
    rec['slope_second_leg'] = slope2
    print('\n    %-9s %18s %18s %18s' % ('term', 'fractional rise', 'slope 0->0.03',
                                         'slope 0.03->0.10'))
    for nm, _ in TERMS:
        print('    %-9s %18.9f %18.6f %18.6f' % (nm, frac[nm], slope1[nm], slope2[nm]))

    print('\n  Ⓟ  THE RE-MINIMISED PARAMETERS AT EACH NODE')
    print('  ' + '-' * 102)
    print('    %-9s %16s %16s %16s %16s %14s' % ('Sigma', 'H0', 'Om', 'wb', 'ns', 'tau'))
    shifts = {}
    for k in NODES:
        p = pts[k]
        shifts[k] = {nm: float(p[key]) for nm, key in PARS}
        shifts[k]['tau'] = float(p['tau'])
        print('    %-9s %16.9f %16.9f %16.9f %16.9f %14.9f'
              % (k, p['H0'], p['Om'], p['ombh2'], p['ns'], p['tau']))
    rec['parameters'] = shifts
    rec['parameter_shift_from_zero'] = {
        k: {nm: shifts[k][nm] - shifts['0.000'][nm] for nm, _ in PARS} for k in NODES}
    print('\n    shifts from the Sigma = 0 node:')
    for k in NODES[1:]:
        print('      Sigma %-6s %s' % (k, ', '.join(
            '%s %+.9f' % (nm, shifts[k][nm] - shifts['0.000'][nm]) for nm, _ in PARS)))

    # -- the registered reads -------------------------------------------------------------------
    print('\n  Ⓥ  THE REGISTERED READS')
    print('  ' + '-' * 102)
    mono_terms = {nm: all(table[NODES[i + 1]][nm] > table[NODES[i]][nm]
                          for i in range(len(NODES) - 1)) for nm, _ in TERMS}
    rec['all_terms_monotone_up'] = all(mono_terms.values())
    g('Ⓑ⓵ all three terms pull the SAME WAY, so no term holds the minimum at the boundary against '
      'the others: each of CMB, lensing and BAO rises at every step',
      all(mono_terms.values()),
      ', '.join('%s %s' % (nm, 'rises' if mono_terms[nm] else 'DOES NOT') for nm, _ in TERMS))

    big = max(d1, key=lambda n: d1[n])
    rec['largest_absolute_first_step'] = big
    g('Ⓑ⓶ CMB is the largest single contributor to the pull on the first step in absolute chi2',
      big == 'CMB',
      ', '.join('%s %+.6f' % (nm, d1[nm]) for nm, _ in TERMS))

    small_frac = min(frac, key=lambda n: frac[n])
    rec['smallest_fractional_first_step'] = small_frac
    g('Ⓑ⓷ but NOT in share of its own size: measured against each term`s own value at Sigma = 0, '
      'CMB`s fractional rise is the SMALLEST of the three, so the term that dominates the '
      'chi-squared and the term that responds most sharply to Sigma are different terms',
      small_frac == 'CMB',
      ', '.join('%s %.6f' % (nm, frac[nm]) for nm, _ in TERMS))

    steeper = {nm: slope2[nm] > slope1[nm] for nm, _ in TERMS}
    rec['steepens'] = steeper
    g('Ⓑ⓸ the pull STEEPENS rather than flattening out to Sigma = 0.1: for each term the rise per '
      'unit Sigma over the second leg exceeds the first`s', all(steeper.values()),
      ', '.join('%s %.3f -> %.3f' % (nm, slope1[nm], slope2[nm]) for nm, _ in TERMS))

    mono_par = {}
    for nm, _ in PARS:
        vals = [shifts[k][nm] for k in NODES]
        up = all(vals[i + 1] > vals[i] for i in range(len(vals) - 1))
        dn = all(vals[i + 1] < vals[i] for i in range(len(vals) - 1))
        mono_par[nm] = 'up' if up else ('down' if dn else 'NOT MONOTONE')
    rec['parameter_monotonicity'] = mono_par
    g('Ⓑ⓹ the re-minimised parameters move monotonically in Sigma, and `H0` moves DOWN',
      mono_par['H0'] == 'down' and all(v != 'NOT MONOTONE' for v in mono_par.values()),
      ', '.join('%s %s' % (nm, mono_par[nm]) for nm, _ in PARS))

    print('\n  ⇒ WHICH TERM HOLDS THE MINIMUM AT THE BOUNDARY: %s'
          % ('none of them -- every term rises with Sigma, so the boundary minimum is the sum of '
             'three agreeing pulls, of which CMB supplies %.6f, BAO %.6f and lensing %.6f of the '
             'first step' % (rec['share_of_first_step']['CMB'], rec['share_of_first_step']['BAO'],
                             rec['share_of_first_step']['lensing'])
             if all(mono_terms.values()) else
             'the terms disagree; see the table above'))

    rec['arms_run'] = len(_RAN)
    rec['arms_failed'] = list(_FAILS)
    with open(OUT, 'w') as fh:
        json.dump(rec, fh, indent=1, sort_keys=True)
    print('\n  %d read(s), %d failed; 0 CAMB solve(s)' % (len(_RAN), len(_FAILS)))
    print('  written: %s' % os.path.basename(OUT))
    return 0


if __name__ == '__main__':
    sys.exit(main())
