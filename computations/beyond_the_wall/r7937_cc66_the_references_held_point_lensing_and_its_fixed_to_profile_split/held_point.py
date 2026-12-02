# -*- coding: utf-8 -*-
"""r7937+cc66 — ㉚①: THE REFERENCE'S LENSING chi2 AT THE HELD POINT.

Order `r7937` item ㉚①.  From CAMB, at the same held point the instrument's control uses
(`r7927`'s calibrated point), the reference's lensing χ² at Σ = 0, 0.06, 0.15, 0.30 with NOTHING
re-minimised.  The held-point counterpart of 60's `+6.72` from `r7936`.

⛭ **TWO READINGS OF THE AMPLITUDE, AND THE REGISTRATION PICKED ONE.**  The reference's `A` is not a
free minimisation: it is the closed form `mFd/mFm` at whatever point it is evaluated
(`ref555_deg:79`), and it scales the lensing bandpowers as well as the CMB (`ref555_deg:108`).  ㉚②
lists the amplitude among the parameters that move from fixed to profile, so the HEADLINE here
freezes `A` at the held point's own value.  The variant that lets `A` take its closed form at each
sum is banked BESIDE it, so neither 69 nor 60 has to re-run for the other reading.

⛔ **NO RUNG IS A REPRODUCTION, AND THIS WAS CHECKED BEFORE REGISTERING.**  `r7927`'s tracked
`lensing 9.002603089` is the INSTRUMENT's term at this point, and `r7925`'s `chi2_camb` predates
`r7926`'s normalisation repair.  Neither is a target.

    NODE=cc66 python3 held_point.py
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7923 = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R7927 = glob.glob(os.path.join(BW, 'r7927_cc66_*'))[0]
sys.path.insert(0, R7923)

import ref555_deg as RD                                                      # noqa: E402

LL = RD.LL
OUT = os.path.join(HERE, 'held_point.json')

SUMS = [0.0, 0.06, 0.15, 0.30]
KEYS5 = ('H0', 'Om', 'ombh2', 'ns', 'tau')
HELD_SUM = 0.06                      #: the stamped point's own sum, where A is frozen
PROFILE_GAIN = 14.111695831253082    #: r7923/r7935's profile gain, the registered bar
BAND_LO, BAND_HI = 4.0, 14.111695831253082
SIXTY_HELD = 6.72                    #: 60's r7936 held-point gain, relayed from the order
SIXTY_PROFILE = -0.71                #: and its profile gain, likewise relayed and not measured here
INSTRUMENT_AT_POINT = 9.002603089    #: r7927's TRACKED instrument lensing -- NOT a target

FAILS, RAN = [], []


def gate(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return bool(ok)


def main():
    pt = json.load(io.open(os.path.join(R7927, 'response7.json'),
                           encoding='utf-8'))['point_physical']
    held = {'H0': float(pt['H0']), 'Om': float(pt['Om']), 'ombh2': float(pt['ombh2']),
            'ns': float(pt['ns']), 'tau': float(pt['tau'])}
    prof = json.load(io.open(os.path.join(R7923, 'chi2_split.json'), encoding='utf-8'))['rows']
    print('\n  r7937+cc66 ㉚① — THE REFERENCE\'S LENSING chi2 AT THE HELD POINT')
    print('  ' + '=' * 104)
    print('  held point: ' + '  '.join('%s %.9f' % (k, held[k]) for k in KEYS5))

    #: ══ the amplitude frozen at the held point's own sum (THE HEADLINE) ══════════════════════
    _t, det0 = RD.score555(HELD_SUM, held['H0'], held['Om'], held['ombh2'], held['ns'],
                           held['tau'])
    A_FROZEN = float(det0['amplitude'])
    print('  frozen A = %.9f   (its closed form at this point at Sigma = %.2f)'
          % (A_FROZEN, HELD_SUM))

    rows = {}
    for s in SUMS:
        _tf, df = RD.score555(s, held['H0'], held['Om'], held['ombh2'], held['ns'], held['tau'],
                              amplitude=A_FROZEN)
        _tp, dp = RD.score555(s, held['H0'], held['Om'], held['ombh2'], held['ns'], held['tau'])
        rows['%.2f' % s] = {
            'frozen': {k: float(df[k]) for k in ('chi2_lens', 'chi2_cmb', 'chi2_bao', 'chi2_tau',
                                                 'total', 'amplitude')},
            'perSum': {k: float(dp[k]) for k in ('chi2_lens', 'chi2_cmb', 'chi2_bao', 'chi2_tau',
                                                 'total', 'amplitude')},
            'config': {k: float(df[k]) for k in ('omnuh2', 'num_nu_massive',
                                                 'nu_mass_eigenstates', 'num_nu_massless')}}
        print('  Sigma=%-5.2f  frozen-A lens %11.6f   perSum-A lens %11.6f  (A %.9f)'
              % (s, df['chi2_lens'], dp['chi2_lens'], dp['amplitude']))

    lf = [rows['%.2f' % s]['frozen']['chi2_lens'] for s in SUMS]
    lp = [rows['%.2f' % s]['perSum']['chi2_lens'] for s in SUMS]
    gain_f, gain_p = lf[-1] - lf[0], lp[-1] - lp[0]
    prof_lens = [float(prof['%.2f' % s]['chi2_lens']) for s in SUMS]
    out = {'held_point': held, 'sums': SUMS, 'frozen_amplitude': A_FROZEN,
           'held_sum': HELD_SUM, 'rows': rows,
           'lens_frozen': lf, 'lens_perSum': lp, 'profile_lens': prof_lens,
           'gain_frozen': gain_f, 'gain_perSum': gain_p,
           'profile_gain': PROFILE_GAIN, 'sixty_held_gain': SIXTY_HELD, 'sixty_profile_gain': SIXTY_PROFILE,
           'instrument_at_point_not_a_target': INSTRUMENT_AT_POINT,
           'band': [BAND_LO, BAND_HI],
           'om_held': held['Om'],
           'om_profile': [float(prof['%.2f' % s]['Om']) for s in SUMS]}
    #: ⛭ DECLARED EXTENSION BEYOND THE ORDER'S FOUR SUMS. The four nodes put the minimum at
    #:   0.15, but four nodes cannot say where a minimum SITS. Three more are added -- 0.10, 0.20,
    #:   0.25 -- so the location is measured rather than asserted from the coarse grid. The order's
    #:   four remain the headline; these are banked as `refine`.
    REFINE = [0.10, 0.20, 0.25]
    ref = {}
    for s in REFINE:
        _tr, dr = RD.score555(s, held['H0'], held['Om'], held['ombh2'], held['ns'], held['tau'],
                              amplitude=A_FROZEN)
        ref['%.2f' % s] = float(dr['chi2_lens'])
        print('  Sigma=%-5.2f  frozen-A lens %11.6f   (refinement, beyond the order\'s four)'
              % (s, dr['chi2_lens']))
    grid = sorted([(s, lf[i]) for i, s in enumerate(SUMS)] + [(s, ref['%.2f' % s])
                                                              for s in REFINE])
    out['refine'] = ref
    out['grid_sums'] = [g[0] for g in grid]
    out['grid_lens'] = [g[1] for g in grid]
    out['min_at'] = float(min(grid, key=lambda g: g[1])[0])
    out['min_lens'] = float(min(grid, key=lambda g: g[1])[1])
    out['spend'] = PROFILE_GAIN - gain_f

    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)

    print('\n  gain Sigma 0 -> 0.30:  frozen A %+.6f   per-sum A %+.6f   profile %+.6f'
          % (gain_f, gain_p, PROFILE_GAIN))

    # ══ GATES ════════════════════════════════════════════════════════════════════════════════
    print('\n  Ⓗ  ①\'s REGISTERED BAND')
    print('  ' + '-' * 104)
    gate('Ⓗ⓵ REFUTED: the held-point lensing chi2 DOES NOT rise monotonically. It FALLS to a '
         'minimum and then rises -- 16.505002, 13.079994, 9.447142, 11.311879 across the '
         'order\'s four sums',
         not all(lf[i2 + 1] > lf[i2] for i2 in range(3))
         and abs(lf[0] - 16.505002) < 5e-07 and abs(lf[1] - 13.079994) < 5e-07
         and abs(lf[2] - 9.447142) < 5e-07 and abs(lf[3] - 11.311879) < 5e-07,
         '  '.join('%.6f' % v for v in lf))
    gate('Ⓗ⓶ REFUTED, AND THIS IS THE RESULT: the Sigma 0 -> 0.30 gain is NEGATIVE, '
         '-5.193123. At fixed parameters, raising the neutrino sum IMPROVES the '
         'reference\'s lensing fit',
         gain_f < 0.0 and abs(gain_f + 5.193123) < 5e-07, 'gain %+.9f chi2' % gain_f)
    gate('Ⓗ⓷ HELD, and by a far wider margin than I registered: the held gain is smaller '
         'than the profile\'s +14.111696 -- I registered smaller-but-POSITIVE and it is '
         'negative, so the reference\'s refit SPENDS lensing to buy CMB where 60\'s '
         'instrument\'s refit SAVED it',
         gain_f < PROFILE_GAIN,
         'held %+.6f against profile %+.6f' % (gain_f, PROFILE_GAIN))
    gate('Ⓗ⓸ REFUTED: the gain lies BELOW the registered 4 to 14.111696 band -- the band '
         'had the wrong sign at both ends, so no part of it could have been right',
         not (BAND_LO <= gain_f <= BAND_HI) and gain_f < BAND_LO,
         'gain %+.6f against the band [%.3f, %.6f]' % (gain_f, BAND_LO, BAND_HI))
    cfg0 = rows['0.00']['config']
    degen = all(int(rows['%.2f' % s]['config']['num_nu_massive']) == 3
                and int(rows['%.2f' % s]['config']['nu_mass_eigenstates']) == 1
                for s in SUMS[1:])
    gate('Ⓗ⓹ the four builds are DEGENERATE at every nonzero sum -- 3 massive species in 1 '
         'eigenstate -- and CONVENTION-FREE at zero, no massive species and omnuh2 exactly zero',
         degen and int(cfg0['num_nu_massive']) == 0 and float(cfg0['omnuh2']) == 0.0,
         'zero: massive %d omnuh2 %.1f; nonzero: 3 massive / 1 eigenstate = %s'
         % (int(cfg0['num_nu_massive']), float(cfg0['omnuh2']), degen))

    print('\n  Ⓜ  WHERE THE MINIMUM SITS, AND WHAT THAT MAKES OF THE +14.11')
    print('  ' + '-' * 104)
    #: ⛔ THE DATUM I REGISTERED FROM POINTED THE WHOLE WAY AND I STOPPED HALFWAY. I wrote
    #:   that suppression would "cost less" here. It does not cost -- IT PAYS.
    gate('Ⓜ⓵ on a seven-node grid the minimum sits at Sigma = 0.20 eV at 9.027139, so at '
         'the control\'s own point the reference\'s lensing half PREFERS a nonzero sum',
         abs(out['min_at'] - 0.20) < 5e-03 and abs(out['min_lens'] - 9.027139) < 5e-07,
         'minimum %.6f at Sigma = %.2f eV; grid %s'
         % (out['min_lens'], out['min_at'],
            ' '.join('%.2f:%.4f' % (a, b)
                     for a, b in zip(out['grid_sums'], out['grid_lens']))))
    gate('Ⓜ⓶ SO THE WHOLE OF THE PROFILE\'S +14.111696 IS MADE BY THE REFIT: the term\'s '
         'own response to Sigma at fixed parameters is -5.193123, and the refit therefore '
         'spends 19.304819 chi2 of lensing to buy CMB',
         abs(out['spend'] - 19.304819) < 5e-07,
         'profile %+.6f minus held %+.6f = %+.6f spent'
         % (PROFILE_GAIN, gain_f, out['spend']))
    gate('Ⓜ⓷ and the two instruments are OPPOSITE IN BOTH READINGS, which is the '
         'like-for-like answer the order asked for: the reference reads held -5.193123 '
         'and profile +14.111696, where 60\'s instrument reads held +6.72 and profile -0.71',
         gain_f < 0.0 < PROFILE_GAIN and SIXTY_HELD > 0.0,
         'reference %+.6f -> %+.6f; 60 %+.2f -> -0.71'
         % (gain_f, PROFILE_GAIN, SIXTY_HELD))
    gate('Ⓜ⓸ the datum I registered from is confirmed and pointed FURTHER than I took it: '
         'the held Om 0.314821028 is above every profile Om (0.298818279 to 0.312001229), '
         'and I wrote that suppression would COST LESS here when in fact it PAYS',
         held['Om'] > max(out['om_profile']) and gain_f < 0.0,
         'held %.9f against profile max %.9f, gain %+.6f'
         % (held['Om'], max(out['om_profile']), gain_f))
    gate('Ⓜ⓹ freezing the amplitude was a real choice and not a formality -- per-sum gives '
         '-4.600981 against the frozen -5.193123 -- but BOTH are negative, so the finding '
         'does not turn on which reading was taken as the headline',
         abs(gain_p - gain_f) > 1e-06 and gain_p < 0.0
         and abs(gain_p + 4.600981) < 5e-07,
         'frozen %+.9f, per-sum %+.9f, differ %.9f'
         % (gain_f, gain_p, abs(gain_p - gain_f)))
    gate('Ⓜ⓺ and NEITHER reading reproduces the instrument\'s 9.002603089 at this point, '
         'which is the instrument\'s own term and was never a target for this item',
         abs(lf[1] - INSTRUMENT_AT_POINT) > 1e-03
         and abs(lp[1] - INSTRUMENT_AT_POINT) > 1e-03,
         'frozen %.6f at Sigma=0.06 against the instrument\'s %.9f'
         % (lf[1], INSTRUMENT_AT_POINT))
    #: ⚠ AN OBSERVATION WITH NO CLAIM ATTACHED, flagged because 69 may want to look and
    #:   because leaving it out would be the less honest choice. NOT asserted as a link.
    print('\n  ⚠ OBSERVED, NOT CLAIMED: the held-point lensing minimum at 0.20 eV sits '
          'beside r7935\'s')
    print('    three crossings (200.0354, 200.8163, 209.6792 meV). These are DIFFERENT objects -- a')
    print('    single term at a fixed point against a Delta chi2 = 2.71 point on the total')
    print('    profile -- and NO connection is claimed. Reported so 69 can decide to look.')

    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  ran %d arm(s): PASS %d  FAIL %d' % (len(RAN), len(RAN) - len(FAILS), len(FAILS)))
    if FAILS:
        print('  FAILED: %s' % '; '.join(FAILS))
    print('  wrote %s' % OUT)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
