# -*- coding: utf-8 -*-
"""r7939+cc66 — ㉛①: THE LENSING GRADIENTS, BANKED FOR 60 WITH THEIR CONVERGENCE.

Order `r7939` item ㉛①.  `d chi2_lens / dp` at my held point for `H0`, `Om`, `omega_b`, `n_s`, `tau`
and the amplitude, at Sigma = 0, 0.06, 0.15 and 0.30, plus the same at the midpoint of each
fixed-to-profile move.  A record 60 can read without recomputing.

⌗ **THIS IS A RE-BANKING, NOT A NEW MEASUREMENT, AND THE REGISTRATION SAYS SO.**  `r7937`'s
`split_fixed_to_profile.json` already holds every one of these numbers.  60's `r7938` could not do
its side of the split because `r7935`'s ㉙ never banked them in a shape it could read; that is the
gap this closes.

⛭ **WHAT IT ADDS IS THE CONVERGENCE A DERIVATIVE OWED TO ANOTHER SEAT SHOULD CARRY AND MINE DID
NOT.**  Each entry is re-measured at a HALVED step and the two compared.  60 inherits a number with
its own convergence stated rather than a number to trust.

    NODE=cc66 python3 gradients_for_60.py
"""
import glob
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7923 = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R7937 = glob.glob(os.path.join(BW, 'r7937_cc66_*'))[0]
sys.path.insert(0, R7923)

import ref555_deg as RD                                                      # noqa: E402

OUT = os.path.join(HERE, 'gradients_for_60.json')
SUMS = ['0.00', '0.06', '0.15', '0.30']
KEYS5 = ('H0', 'Om', 'ombh2', 'ns', 'tau')
PARAMS = KEYS5 + ('amplitude',)
TOL_PCT = 2.0                                  #: the registered convergence band

FAILS, RAN = [], []


def gate(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return bool(ok)


def lens_at(pt, amp, s):
    _t, d = RD.score555(s, pt['H0'], pt['Om'], pt['ombh2'], pt['ns'], pt['tau'], amplitude=amp)
    return float(d['chi2_lens'])


def main():
    S = json.load(io.open(os.path.join(R7937, 'split_fixed_to_profile.json'), encoding='utf-8'))
    pt0, A0, STEP = S['fixed_point'], S['fixed_amplitude'], S['steps']
    print('\n  r7939+cc66 ㉛① — THE LENSING GRADIENTS, BANKED FOR 60')
    print('  ' + '=' * 104)
    print('  held point: ' + '  '.join('%s %.9f' % (k, pt0[k]) for k in KEYS5)
          + '  A %.9f' % A0)

    held, mid, halved, worst = {}, {}, {}, (0.0, None)
    for sk in SUMS:
        row = S['per_sum'][sk]
        held[sk] = {p: float(row['derivative'][p]['chi2_lens']) for p in PARAMS}
        mid[sk] = {p: float(row['derivative_mid'][p]['chi2_lens']) for p in PARAMS}
        s = float(sk)
        halved[sk] = {}
        print('\n  Sigma = %s' % sk)
        for p in PARAMS:
            h = 0.5 * float(STEP[p])           #: the HALVED step, the convergence test
            up, dn, aU, aD = dict(pt0), dict(pt0), A0, A0
            if p == 'amplitude':
                aU, aD = A0 + h, A0 - h
            else:
                up[p], dn[p] = pt0[p] + h, pt0[p] - h
            g = (lens_at(up, aU, s) - lens_at(dn, aD, s)) / (2.0 * h)
            halved[sk][p] = g
            den = max(abs(g), abs(held[sk][p]))
            pct = (100.0 * abs(g - held[sk][p]) / den) if den > 0 else 0.0
            if pct > worst[0]:
                worst = (pct, '%s at Sigma=%s' % (p, sk))
            print('    %-10s banked %+14.6f   halved step %+14.6f   differ %7.4f %%'
                  % (p, held[sk][p], g, pct))

    out = {'held_point': pt0, 'held_amplitude': A0, 'sums': [float(s) for s in SUMS],
           'parameters': list(PARAMS), 'steps': STEP,
           'steps_halved': {p: 0.5 * float(STEP[p]) for p in PARAMS},
           'dchi2_lens_dp_at_held_point': held,
           'dchi2_lens_dp_at_midpoint_of_move': mid,
           'dchi2_lens_dp_halved_step': halved,
           'convergence_pct': {sk: {p: (100.0 * abs(halved[sk][p] - held[sk][p])
                                        / max(abs(halved[sk][p]), abs(held[sk][p]))
                                        if max(abs(halved[sk][p]), abs(held[sk][p])) > 0 else 0.0)
                                    for p in PARAMS} for sk in SUMS},
           'source': 'r7937/split_fixed_to_profile.json, re-banked with a halved-step check',
           'reading_note': 'dchi2_lens_dp_at_held_point[sum][param] is d chi2_lens / d param at '
                           'r7927\'s calibrated point with the amplitude frozen at held_amplitude. '
                           'The midpoint table is the same derivative taken at the midpoint of '
                           'that sum\'s fixed-to-profile move, which r7937 showed closes the split '
                           'to 0.018883 per cent where the held point closes it to 25.4978.',
           'convergence_band_pct': TOL_PCT}
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)

    # ══ GATES ════════════════════════════════════════════════════════════════════════════════
    print('\n  Ⓖ  ①\'s REGISTERED BAND')
    print('  ' + '-' * 104)
    gate('Ⓖ⓵ every d chi2_lens/dp agrees between the banked step and a HALVED step to within the '
         'registered 2 per cent, over all 24 entries -- four sums by six parameters -- so 60 '
         'inherits gradients with their convergence stated and not merely asserted',
         worst[0] < TOL_PCT,
         'worst %.4f %% (%s) over %d entries' % (worst[0], worst[1], 4 * len(PARAMS)))
    same = all(out['dchi2_lens_dp_at_held_point'][sk][p]
               == float(S['per_sum'][sk]['derivative'][p]['chi2_lens'])
               for sk in SUMS for p in PARAMS)
    gate('Ⓖ⓶ and the record reproduces r7937\'s banked derivative entries at 0.000e+00, so this is '
         'a COPY of the measurement that already exists and not a recomputation that happens to '
         'agree with it',
         same, 'all %d entries bit-identical to r7937\'s record' % (4 * len(PARAMS)))
    gate('Ⓖ⓷ and the midpoint table is banked beside the held-point one, since r7937 measured that '
         'the midpoint reading closes the split to 0.018883 per cent where the held point closes '
         'it to 25.4978 -- so the table 60 should prefer is in the record and labelled',
         all(len(mid[sk]) == len(PARAMS) for sk in SUMS)
         and 'dchi2_lens_dp_at_midpoint_of_move' in out,
         'both tables present, %d entries each' % (4 * len(PARAMS)))

    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  ran %d arm(s): PASS %d  FAIL %d' % (len(RAN), len(RAN) - len(FAILS), len(FAILS)))
    if FAILS:
        print('  FAILED: %s' % '; '.join(FAILS))
    print('  wrote %s' % OUT)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
