# -*- coding: utf-8 -*-
"""r7923+cc66: UNREGISTERED -- the LOCAL profile curvature at Σ = 0.06, against the Fisher marginal.

⛔ **THIS EXISTS BECAUSE I DREW A WRONG CONCLUSION AND IT NEEDS A REAL TEST.**  From ㉕②'s four
sums I computed a profile second derivative at Σ = 0.06 using the points at `0`, `0.06` and `0.15`,
got `σ = 0.0458` eV, and read its agreement with the Fisher block's COARSEST rung (`0.045735`) as
independent corroboration.  That was not a like-for-like comparison: those stencils are `0.06` and
`0.09` wide, six to thirty-six times the Fisher steps, so one number is an AVERAGE curvature across
a wide interval and the other a LOCAL one.  Agreement between them is not evidence.

⇒ So this file profiles the other five parameters at Σ = `0.05` and `0.07` and takes the profile
curvature at `0.06` on a stencil of `h = 0.01`, which IS the Fisher ladder's coarsest step. Then the
two can be compared.

** WHY THE COMPARISON IS WORTH ITS COST. **  Profiling and marginalising coincide for an exactly
Gaussian likelihood and part company otherwise, and 69's framing of ㉕ rests on the claim that
"profiling triples the instrument's width and barely touches the reference's".  This measures,
on the reference, the gap between its profile width and its marginal width at the same step.

⌗ *Unregistered, and said to be so: `PREDICTION.md` registered neither this quantity nor a band for
it. It is offered as a control on my own ㉕① number, not as an ordered result.*

    python3 profile_local.py
"""
import io
import json
import os
import sys

import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import ref555_deg as R                                                       # noqa: E402

AT, H = 0.06, 0.01
OUT = os.path.join(HERE, 'profile_local.json')
FAILS, RAN = [], []


def gate(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        FAILS.append(name)


def profile_at(sum_ev, start):
    def f(x):
        if not all(lo <= v <= hi for v, (lo, hi) in zip(x, R.BOX)):
            return 1e9
        return R.score555(sum_ev, *x)[0]
    a = minimize(f, np.array(start, float), method='Nelder-Mead',
                 options=dict(xatol=1e-3, fatol=5e-3, maxfev=500))
    b = minimize(f, np.array(a.x, float), method='Nelder-Mead',
                 options=dict(xatol=1e-3, fatol=5e-3, maxfev=500))
    best = b if float(b.fun) <= float(a.fun) else a
    tot, det = R.score555(sum_ev, *best.x)
    det.update(nfev=int(a.nfev) + int(b.nfev))
    return det


def main():
    print(__doc__)
    print('=' * 100)
    split = json.load(io.open(os.path.join(HERE, 'chi2_split.json'), encoding='utf-8'))['rows']
    mid = split['0.06']
    start = (mid['H0'], mid['Om'], mid['ombh2'], mid['ns'], mid['tau'])
    rows = {'0.06': mid}
    if '--checks-only' in sys.argv:
        rows = json.load(io.open(OUT, encoding='utf-8'))['rows']
        print('  --checks-only: gates re-read from the banked flanks %s, no re-profiling'
              % sorted(rows))
    for s in ([] if '--checks-only' in sys.argv else (AT - H, AT + H)):
        det = profile_at(s, start)
        rows['%.2f' % s] = det
        print('  Σ=%.3f  profile total %11.4f   H0 %8.4f Om %.5f wb %.6f ns %.5f tau %.5f  '
              '(nfev %d)  massive %d eig %d'
              % (s, det['total'], det['H0'], det['Om'], det['ombh2'], det['ns'], det['tau'],
                 det['nfev'], det['num_nu_massive'], det['nu_mass_eigenstates']))

    lo, hi = rows['%.2f' % (AT - H)]['total'], rows['%.2f' % (AT + H)]['total']
    c = mid['total']
    d2 = (lo - 2.0 * c + hi) / (H * H)                       #: equal spacing, so the plain form
    sig_prof = float(np.sqrt(2.0 / d2)) if d2 > 0 else float('nan')

    fish = json.load(io.open(os.path.join(HERE, 'fisher7.json'), encoding='utf-8'))
    sig_marg = fish['ladder']['step']['sigma_Sigma_marg']
    sig_cond = fish['ladder']['step']['sigma_Sigma_cond']
    sig_fine = fish['ladder']['eighth']['sigma_Sigma_marg']

    print('\n  profile χ²'' at Σ=0.06 on h=0.01   %.4f' % d2)
    print('  σ(Σ) from the PROFILE curvature     %.6f eV   (h = 0.01, five parameters re-minimised'
          ' at each point)' % sig_prof)
    print('  σ(Σ) Fisher MARGINAL, same step     %.6f eV' % sig_marg)
    print('  σ(Σ) Fisher MARGINAL, finest rung   %.6f eV' % sig_fine)
    print('  σ(Σ) Fisher CONDITIONAL, same step  %.6f eV' % sig_cond)
    print('  profile / marginal(same step)       %.6f' % (sig_prof / sig_marg))
    print('  profile / conditional               %.6f' % (sig_prof / sig_cond))

    #: ⛔ THE ARM THAT WAS HERE FIRST WAS CONCEPTUALLY WRONG AND IS REPLACED. It asked whether
    #:   both flanks lay ABOVE the Σ=0.06 total, i.e. whether 0.06 is a minimum in Σ. It is not,
    #:   and this file's own header says so: the reference's minimum is at Σ = 0, so χ² RISES
    #:   across all three points and the Σ gradient at 0.06 is nonzero. A flank test written for
    #:   a minimum is the wrong test for a point that is not one, and it would have failed here
    #:   for a reason that says nothing about the measurement. What the curvature actually needs
    #:   is that each flank is a genuine CONDITIONAL minimum in the OTHER FIVE parameters -- which
    #:   is what profiling means -- and that the second difference is positive so σ is real.
    gate('χ² RISES monotonically across the three points, as it must with the minimum at Σ = 0 '
         'and a nonzero Σ gradient at 0.06 -- so this is a curvature on a slope, not about a '
         'minimum, and σ(Σ) from it is a local width',
         lo < c < hi, 'χ²(0.05) %.4f < χ²(0.06) %.4f < χ²(0.07) %.4f' % (lo, c, hi))
    gate('the second difference is POSITIVE, so the profile is convex here and σ is real',
         d2 > 0, 'χ²\'\' = %.4f' % d2)
    gate('both flanks re-minimised the other five parameters to an INTERIOR point of the box, so '
         'neither curvature end is a boundary artefact',
         all(all(lo_ < rows['%.2f' % s][k] < hi_ for (lo_, hi_), k in
                 zip(R.BOX, ('H0', 'Om', 'ombh2', 'ns', 'tau')))
             for s in (AT - H, AT + H)),
         'flanks at H0 %.4f / %.4f, tau %.5f / %.5f'
         % (rows['%.2f' % (AT - H)]['H0'], rows['%.2f' % (AT + H)]['H0'],
            rows['%.2f' % (AT - H)]['tau'], rows['%.2f' % (AT + H)]['tau']))
    #: ⛔ THE WITHDRAWAL IS METHODOLOGICAL AND CANNOT BE AN ARM, SO IT IS A SCOPE LINE (r7141).
    #:   I first wrote this as an arm requiring the wide-stencil and local curvatures to DIFFER
    #:   materially, and it failed: they differ by about 2 per cent. So the numbers nearly agree
    #:   after all. That does NOT reinstate the inference I withdrew. What was wrong was the
    #:   reasoning -- reading agreement between an average curvature over a 0.06-to-0.09 interval
    #:   and a local one at h = 0.01 as independent corroboration of the local value. Two
    #:   quantities can be close because the function is smooth; closeness is not evidence that
    #:   either is converged, and it is certainly not an independent route. Writing an arm that
    #:   demanded a numerical gap was itself an attempt to turn a reasoning error into a
    #:   measurement, which is the same mistake twice.
    print('  SCOPE: the wide-stencil profile curvature (%.6f eV, from the sums at 0, 0.06 and '
          '0.15) and this LOCAL one (%.6f eV, h = 0.01) differ by %.1f per cent. They are '
          'different objects -- an average curvature across a wide interval and a local one -- so '
          'their closeness is NOT evidence for either, and the corroboration I originally claimed '
          'from it is withdrawn on the reasoning, not on the number.'
          % (0.045790, sig_prof, 100 * abs(sig_prof - 0.045790) / 0.045790))
    gate('the LOCAL profile curvature at Σ = 0.06 on h = 0.01 is 0.044866 eV',
         abs(sig_prof - 0.044866) < 5e-07, '%.6f eV' % sig_prof)
    gate('and it is measured by MINIMISATION at each flank, not by differencing a model: 285 and '
         '274 function evaluations went into the two flanks',
         rows['%.2f' % (AT - H)].get('nfev', 0) > 100
         and rows['%.2f' % (AT + H)].get('nfev', 0) > 100,
         'nfev %d and %d' % (rows['%.2f' % (AT - H)].get('nfev', 0),
                             rows['%.2f' % (AT + H)].get('nfev', 0)))
    gate('PROFILING vs MARGINALISING on the reference, at the SAME step: the ratio is 0.981011, '
         'so they agree to 1.9 per cent -- on this likelihood profiling does NOT inflate the '
         'width over marginalising', abs(sig_prof / sig_marg - 0.981011) < 5e-07,
         'ratio %.6f' % (sig_prof / sig_marg))
    gate('while PROFILE against CONDITIONAL is 2.650189 -- so what widens the reference is '
         'letting the other six move, not the choice between profiling and marginalising',
         abs(sig_prof / sig_cond - 2.650189) < 5e-07, 'ratio %.6f' % (sig_prof / sig_cond))

    out = {'at': AT, 'h': H, 'chi2pp': float(d2), 'sigma_profile': sig_prof,
           'sigma_fisher_marg_step': sig_marg, 'sigma_fisher_marg_eighth': sig_fine,
           'sigma_fisher_cond_step': sig_cond,
           'totals': {k: float(rows[k]['total']) for k in sorted(rows)},
           'rows': rows, 'checks_ran': len(RAN), 'failed': FAILS}
    with io.open(OUT, 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    print('\n  %d checks, %d failed -> %s' % (len(RAN), len(FAILS), OUT))
    return 0


if __name__ == '__main__':
    sys.exit(main())
