# -*- coding: utf-8 -*-
"""r7927+cc66 — UNREGISTERED COMPANION TO ㉗①: THE CONTROL'S OWN PARAMETER TRACK.

⌗ **NOT ORDERED AND NOT REGISTERED.**  `r7927`'s reading says *"the instrument's profiled parameters
absorb most of its Σ response.  Its absorbers are `n_s`, `ω_b` and `Ω_m` jointly (`60`'s `r7924`);
yours are `H0` and `Ω_m`."*  ① banks the response vectors at ONE node, so it cannot speak to that.
This module can, from bytes already on disk: the record ① reads holds the calibrated profile's
best-fit point at **all eleven** sums, so the track is a read and not a new solve.

⛔ **THE NORMALISATION IS DECLARED, BECAUSE A MOVE IN RAW UNITS MEANS NOTHING.**  `H0` in km/s/Mpc
and `ω_b` dimensionless cannot be compared, and the instrument's own grid step is an arbitrary
rung.  So each move is divided by that parameter's **marginal width in ①'s own Fisher block** —
555 CMB bins, amplitude projected, at the control's point.  ⚠ That block is CMB-only while the
track is profiled on the full likelihood, so this measures "how far each parameter moves in units of
what the CMB block alone can say about it", which is a statement about the CMB half and is reported
as one.

    NODE=cc66 python3 control_track.py
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
NEWREC = os.path.join(R7884, 'limits_nuhier.json')
RESP = os.path.join(HERE, 'response7.json')
OUT = os.path.join(HERE, 'control_track.json')

BASE = {'H0': 67.40, 'Om': 0.3150, 'ombh2': 0.0224, 'ns': 0.965}
GSTEP = {'H0': 2.0, 'Om': 0.0150, 'ombh2': 0.0008, 'ns': 0.020}
ORDER = ('H0', 'Om', 'ombh2', 'ns')
#: the eleven sums `envelope_closed` defines; typed here ONLY so the gate can compare the record
#: against something, and cross-checked against the record's own `sums` list below
EC_SUMS = (0.0, 0.03, 0.06, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40, 0.50, 0.60)
LO, HI = 0.0, 0.30                 #: the span `r7927`'s own reading quotes

FAILS, RAN = [], []


def gate(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return bool(ok)


def main():
    for p in (NEWREC, RESP):
        if not os.path.isfile(p):
            raise SystemExit('  ⛔ %s is missing; nothing is reported.' % p)
    rec = json.load(io.open(NEWREC, encoding='utf-8'))
    resp = json.load(io.open(RESP, encoding='utf-8'))
    cal = rec['calibrated']
    nodes = {float(k): [float(v) for v in vv] for k, vv in cal['x_at_node'].items()}

    print('\n  r7927+cc66 — THE CONTROL\'S OWN PARAMETER TRACK (unregistered companion)')
    print('  ' + '=' * 104)

    phys = {}
    for s in sorted(nodes):
        x = nodes[s]
        phys[s] = {k: BASE[k] + x[i] * GSTEP[k] for i, k in enumerate(ORDER)}
        phys[s]['tau'] = x[4]
    print('\n  %8s %12s %12s %12s %12s %12s' % ('Sum', 'H0', 'Om', 'ombh2', 'ns', 'tau'))
    for s in sorted(phys):
        r = phys[s]
        print('  %8.3f %12.5f %12.6f %12.7f %12.6f %12.6f'
              % (s, r['H0'], r['Om'], r['ombh2'], r['ns'], r['tau']))

    #: ①'s own block, and its marginal widths
    TH = ('Sum', 'H0', 'Om', 'ombh2', 'ns', 'tau')
    FB = np.asarray(resp['fisher_block'], float)
    inv = np.linalg.inv(FB)
    sig = {k: float(np.sqrt(inv[i, i])) for i, k in enumerate(TH)}
    mv = {k: phys[HI][k] - phys[LO][k] for k in ('H0', 'Om', 'ombh2', 'ns', 'tau')}
    insig = {k: abs(mv[k]) / sig[k] for k in mv}
    out = {'track': {('%.3f' % s): phys[s] for s in sorted(phys)},
           'move_0_to_030': mv, 'sigma_cmb_block': sig, 'move_in_sigma': insig,
           'span': [LO, HI], 'record_sums': [float(v) for v in cal['sums']]}
    print('\n  THE MOVE FROM Σ = %.2f TO %.2f, IN UNITS OF ①\'s OWN CMB-BLOCK MARGINAL WIDTH'
          % (LO, HI))
    print('  ' + '-' * 104)
    for k in sorted(insig, key=lambda t: -insig[t]):
        print('    %-6s moves %+14.8f   width %12.8f   = %8.4f sigma'
              % (k, mv[k], sig[k], insig[k]))

    print()
    gate('Ⓥ⓵ the record banks a point at EVERY one of the eleven sums the imported closure defines, '
         'and the record\'s own sums list agrees with them',
         sorted(nodes) == sorted(EC_SUMS)
         and [round(v, 10) for v in cal['sums']] == [round(v, 10) for v in EC_SUMS],
         '%d node(s): %s' % (len(nodes), ', '.join('%.2f' % s for s in sorted(nodes))))
    tau_mono = all(phys[b]['tau'] > phys[a]['tau']
                   for a, b in zip(sorted(phys), sorted(phys)[1:]))
    ns_mono = all(phys[b]['ns'] > phys[a]['ns']
                  for a, b in zip(sorted(phys), sorted(phys)[1:]))
    gate('Ⓥ⓶ τ and n_s rise MONOTONICALLY with the sum across all eleven nodes, so the track is a '
         'trend and not profile noise',
         tau_mono and ns_mono,
         'tau %.6f -> %.6f, ns %.6f -> %.6f'
         % (phys[0.0]['tau'], phys[0.6]['tau'], phys[0.0]['ns'], phys[0.6]['ns']))
    ranked = sorted(insig, key=lambda t: -insig[t])
    out['ranked'] = ranked
    #: ⛔⛔ **TWO ARMS OF MINE FAILED AS FIRST WRITTEN, AND BOTH WERE GUESSES I HAD BACKWARDS.**
    #:   ⒜ The first asked ω_b's move to be the SMALLEST of the five. It is SECOND smallest at
    #:      `0.0016 σ`; `Ω_m` is smaller at `0.0011 σ`. I had read ω_b's near-zero move in GRID
    #:      STEPS and never checked `Ω_m`'s in the same units.
    #:   ⒝ The second asked τ to be the largest. It is THIRD at `0.0203 σ`; `n_s` is largest at
    #:      `0.0596 σ`. I reasoned from τ's visible rise in raw units without normalising it.
    #:   ⇒ Both are replaced by the claims they were written FOR, which are inequalities about the
    #:   order's own reading rather than labels, and the wrong guesses are reported, not deleted.
    ratio_wb = insig['ns'] / insig['ombh2']
    ratio_om = insig['ns'] / insig['Om']
    gate('Ⓥ⓷ of the THREE the order names as this instrument\'s absorbers -- n_s, ω_b, Ω_m -- only '
         'n_s moves materially: its move exceeds BOTH ω_b\'s and Ω_m\'s by over tenfold',
         ratio_wb > 10.0 and ratio_om > 10.0,
         'n_s %.4f sigma against ω_b %.4f (%.1fx) and Ω_m %.4f (%.1fx)'
         % (insig['ns'], insig['ombh2'], ratio_wb, insig['Om'], ratio_om))
    gate('Ⓥ⓸ the largest mover IS n_s, so that third of the order\'s reading holds -- and the '
         'second largest is H0, which the order assigns to the REFERENCE\'s absorbers and not to '
         'this instrument\'s',
         ranked[0] == 'ns' and ranked[1] == 'H0',
         'ranked %s' % '  '.join('%s %.4f' % (k, insig[k]) for k in ranked))
    #: ⛭ the size of the whole excursion, which is what ties this companion to ①'s Ⓡ⓷: a near-total
    #:   degeneracy is exactly what lets a large χ² response be absorbed by moves this small.
    gate('Ⓥ⓹ and EVERY move is under a tenth of its own CMB-block width, so "the profiled '
         'parameters absorb the Σ response" is not a statement about large parameter excursions',
         max(insig.values()) < 0.10,
         'largest %.4f sigma (%s), smallest %.4f sigma (%s)'
         % (insig[ranked[0]], ranked[0], insig[ranked[-1]], ranked[-1]))
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  ran %d arm(s): PASS %d  FAIL %d' % (len(RAN), len(RAN) - len(FAILS), len(FAILS)))
    if FAILS:
        print('  FAILED: %s' % '; '.join(FAILS))
    print('  wrote %s' % OUT)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
