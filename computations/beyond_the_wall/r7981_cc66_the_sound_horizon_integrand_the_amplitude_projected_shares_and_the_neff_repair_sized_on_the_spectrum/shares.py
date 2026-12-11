# -*- coding: utf-8 -*-
"""r7981 (cc66) ㊽ ② -- 60's ㊻ QUESTION ANSWERED: THE SHARES RE-READ WITH THE AMPLITUDE REMOVED.

60 asked whether ㊻'s template shares were read with the amplitude direction projected out of each
template.  **They were not.**  Each was a one-template least squares of 60's `Delta` on that
template alone, in the whitened metric, with nothing projected out -- which is why `r7979` finding
the `A_s` direction to be the model itself at a cosine of `+0.99947` matters to the ranking.

COMPUTES: the same fourteen members, the same `Delta`, the same metric and the same window as
`r7977` -- read from that revision's own records, ZERO new CAMB solves -- with the amplitude
direction removed from `Delta` AND from every template before each one-template fit, reported as
BOTH columns beside the originals.

⚠ The amplitude is removed from the TARGET as well as from the templates.  Projecting only the
templates would leave the part of `Delta` the amplitude explains sitting in the target, so every
share would be measured against a vector no template could reach, and the fractions would be
depressed for a reason that is bookkeeping rather than physics.

⛔ AND ONE REGISTERED READ IS UNEVALUABLE AS WRITTEN, which is this seat's error and is reported
rather than adapted away: `Ⓑ⓷` registered that "`A_s`'s own share falls below `0.05`, from
`0.724998`".  **`r7977` has NO `A_s` template.**  Its fourteen members are the six parameters,
`theta*`, three recombination knobs, `Y_He`, `N_eff`, `A_L` and the reionisation width -- the
primordial amplitude is not among them, and the `0.724998` written into the registration is
`r7979` item ②'s `ell >= 800` NORM SHARE for its own `A_s` response, at a different cosmology and
in a different table.  Two tables were conflated when the registration was written.  So `Ⓑ⓷` is
WITHDRAWN as unevaluable, and the nearest quantity that IS measurable here -- how much of `Delta`
the model direction itself explains before anything is removed -- is reported in its place and
labelled as a substitute, not as the read.

⚠ The amplitude direction is therefore the MODEL vector only, which is what profiling the
amplitude actually removes.  There is no `A_s` template in this table to offer as the alternative
reading, and none is invented.

No limit, no crossing and no width is formed, and nothing of 60's is recomputed.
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
R7977 = glob.glob(os.path.join(BW, 'r7977_cc66_*'))[0]
_bad, _ran = [], []


def arm(label, ok, got=None):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + ('' if got is None else '  --  ' + got))
    if not ok:
        _bad.append(label)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)

    z = np.load(os.path.join(R7977, 'delta.npz'), allow_pickle=True)
    delta, W = np.asarray(z['delta'], float), np.asarray(z['W'], float)
    keep, win = np.asarray(z['keep'], bool), np.asarray(z['win'], bool)
    tz = np.load(os.path.join(R7977, 'templates.npz'), allow_pickle=True)
    REC = json.load(io.open(os.path.join(R7977, 'templates.json'), encoding='utf-8'))
    STEPS, OLD = REC['steps'], REC['alone']
    base = np.asarray(tz['base'], float)

    names = sorted(k for k in tz.files if not k.startswith('DERIVED') and k != 'base')
    print('  %d template(s) read from r7977`s cache, %d bins in the window, 0 new solves'
          % (len(names), int(win.sum())))

    dw = (W @ delta)[win]
    cols = {k: (W @ ((np.asarray(tz[k], float) - base)[keep] / STEPS[k]))[win] for k in names}
    model = (W @ base[keep])[win]

    def unit(v):
        return v / np.linalg.norm(v)

    def perp(v, u):
        return v - float(v @ u) * u

    def frac(target, col):
        c = float((col @ target) / (col @ col))
        return 1.0 - float(np.linalg.norm(target - c * col)) / float(np.linalg.norm(target))

    raw = {k: frac(dw, cols[k]) for k in names}
    u_model = unit(model)
    d_p = perp(dw, u_model)
    proj = {k: frac(d_p, perp(cols[k], u_model)) for k in names}
    #: ⛔ there is NO `A_s` member in this table -- see the module header.  The nearest
    #: measurable quantity is what the MODEL direction itself takes of `Delta`, reported as a
    #: substitute for the withdrawn `Ⓑ⓷` and never as that read.
    model_raw = frac(dw, model)

    print('\n  Ⓢ  THE TWO COLUMNS, SAME FOURTEEN MEMBERS AND SAME Delta')
    print('  ' + '-' * 100)
    print('    %-18s %14s %14s %14s' % ('template', 'raw (r7977)', 'amp removed', 'change'))
    for k in sorted(names, key=lambda a: -raw[a]):
        print('    %-18s %14.6f %14.6f %+14.6f' % (k, raw[k], proj[k], proj[k] - raw[k]))
    print('    %-18s %14.6f %14.6f' % ('|Delta| in window', float(np.linalg.norm(dw)),
                                       float(np.linalg.norm(d_p))))

    #: the raw column must reproduce r7977's own record, or this is not a re-read of it
    worst = max(abs(raw[k] - float(OLD[k]['fraction'])) for k in names if k in OLD)
    arm('THE RAW COLUMN REPRODUCES r7977`s OWN RECORD, so this is a re-read of that table and not '
        'a new one', worst < 5e-12, 'worst %.3e over %d member(s)' % (worst, len(names)))

    top_raw = max(raw, key=lambda a: raw[a])
    top_proj = max(proj, key=lambda a: proj[a])
    six = [k for k in names if k in ('H0+', 'Om', 'ombh2', 'ns', 'tau', 'Sigma')]
    six = [k for k in names if k.rstrip('+-') in ('H0', 'Om', 'ombh2', 'ns', 'tau', 'Sigma')]

    def joint(target, keys):
        M = np.column_stack([perp(cols[k], u_model) if target is d_p else cols[k] for k in keys])
        sol, *_ = np.linalg.lstsq(M, target, rcond=None)
        return 1.0 - float(np.linalg.norm(target - M @ sol)) / float(np.linalg.norm(target))

    six_raw, six_proj = joint(dw, six), joint(d_p, six)
    all_raw, all_proj = joint(dw, names), joint(d_p, names)
    print('\n    the six parameters jointly: raw %.6f   amplitude removed %.6f'
          % (six_raw, six_proj))
    print('    all fourteen jointly:       raw %.6f   amplitude removed %.6f'
          % (all_raw, all_proj))
    print('    the top member: raw `%s` at %.6f   ->  amplitude removed `%s` at %.6f'
          % (top_raw, raw[top_raw], top_proj, proj[top_proj]))

    print('\n    the MODEL direction`s own alone-fraction of Delta, before anything is removed: '
          '%.6f' % model_raw)
    print('    ⛔ reported as the SUBSTITUTE for the withdrawn Ⓑ⓷, which named an `A_s` member '
          'this table does not have')
    print('    and the window norm of Delta falls %.6f -> %.6f when the model is removed, '
          '%.6f of it surviving'
          % (float(np.linalg.norm(dw)), float(np.linalg.norm(d_p)),
             float(np.linalg.norm(d_p) / np.linalg.norm(dw))))

    print('\n  THE REGISTERED READS')
    print('  ' + '-' * 100)
    arm('Ⓑ⓵ the ranking`s TOP MEMBER changes once the amplitude is removed',
        top_proj != top_raw, '`%s` becomes `%s`' % (top_raw, top_proj))
    arm('Ⓑ⓶ every member`s share falls or stays equal; none rises',
        all(proj[k] <= raw[k] + 1e-12 for k in names),
        'worst rise %+.3e' % max(proj[k] - raw[k] for k in names))
    arm('Ⓑ⓷ WITHDRAWN AS UNEVALUABLE, and the withdrawal is the arm: this table has NO `A_s` '
        'member, so the read naming one was written against the wrong table -- asserted here so '
        'the withdrawal cannot be mistaken for a pass',
        'A_s' not in cols and 'As+' not in cols and len(names) == 14,
        '%d members, none of them an amplitude: %s' % (len(names), ', '.join(sorted(names))))
    arm('Ⓑ⓸ the six-parameter joint share falls below the 0.631956 of record',
        six_proj < 0.631956, '%.6f from %.6f' % (six_proj, six_raw))

    out = dict(revision='r7981', item='(2) the ㊻ shares re-read with the amplitude removed',
               answer_to_sixty=('NO -- r7977`s shares were read WITHOUT the amplitude direction '
                                'removed; each was a one-template least squares with nothing '
                                'projected out'),
               camb_solves=0, window_bins=int(win.sum()),
               amplitude_direction='the model vector itself (what profiling the amplitude removes)',
               raw=raw, amplitude_removed=proj,
               delta_norm_in_window=float(np.linalg.norm(dw)),
               delta_norm_after_removal=float(np.linalg.norm(d_p)),
               six_parameter_joint=dict(raw=six_raw, amplitude_removed=six_proj),
               all_fourteen_joint=dict(raw=all_raw, amplitude_removed=all_proj),
               top_member=dict(raw=top_raw, amplitude_removed=top_proj),
               model_direction_raw_alone_fraction=model_raw,
               withdrawn=dict(read='Ⓑ⓷',
                              reason=('registered against an `A_s` member r7977 does not have; '
                                      'the 0.724998 in the registration is r7979 item 2`s '
                                      'ell >= 800 norm share for its own A_s response, a '
                                      'different table at a different cosmology'),
                              substitute='model_direction_raw_alone_fraction'),
               raw_reproduces_r7977=worst,
               seconds=time.time() - t0, arms_run=len(_ran), arms_failed=list(_bad))
    io.open(os.path.join(HERE, 'shares.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=2, sort_keys=True) + '\n')
    print('\n  %d read(s), %d failed; 0 solve(s) in %.1f s' % (len(_ran), len(_bad), out['seconds']))
    print('  written: shares.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
