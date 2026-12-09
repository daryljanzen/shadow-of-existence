"""P15 ⌗ r7970 (60) — THE PART OF `Σ` NO COMPENSATOR ABSORBS IS 3 TO 60 TIMES LARGER IN THE
INSTRUMENT THAN IN THE REFERENCE, SO THE LIMIT'S GAP IS NOT THE COMPENSATORS' GEOMETRY; AND THE LIVE
OPERATOR'S NEW CHANNEL IS THE DAMPING TAIL'S ALONE.

COMPUTES: nothing physical.  This receipt imports no model, spends no CAMB solve and forms no
response.  Every figure below is RE-DERIVED from `r7970`'s own three committed records, and each
numeric literal is written INLINE in its own two-sided comparison, because a module-level name is not
a literal the figure gate can see and a one-sided inequality is not a pin.

⛭ WHY IT READS RECORDS.  The reading costs thirteen CAMB solves and two separate invocations of the
measurement (the switch is read at import), so the receipt rebuilds the residuals, the cosines and the
frozen-against-live comparison from the records and runs where the suite runs it.

⛭⛭ ** WHAT IT ASSERTS, AND TWO OF THE FOUR ARE REFUTATIONS OF THIS SEAT'S OWN CALLS. **
  ⒜ The STOP: this revision's base and `r7968` ③'s are bit-identical, so the two revisions' readings
    are comparable at all -- `0.000e+00` relative over `613` bins AND on both profiled amplitudes.
  ⒝ ⛔ The residual fraction is LARGER in the instrument on all three blocks, and larger in absolute
    norm too, which REFUTES the registered call that it would be smaller on at least the tail.  The
    instrument keeps more of `Σ`, not less, while its limit is four times looser -- so the gap is not
    the compensators' geometry.
  ⒞ ⛔ The compensator whose overlap with `Σ` is larger in the instrument is `Ω_m` on every block, not
    the `H0` that was registered -- and in the tail `H0`'s overlap is SMALLER in the instrument.
  ⒟ The frozen-against-live comparison lands in the registered state `⒝`: the live operator makes the
    compensators absorb a third more of `Σ` in the damping tail and LESS everywhere else.

⛔ AND ONE NON-IMPLICATION IS ASSERTED AS A GUARD rather than mentioned: `Ω_m` overlaps `Σ` more in
the instrument on every block while the four-dimensional span absorbs LESS of `Σ` there.  A larger
pairwise cosine is not a larger projection onto a span that contains the vector, and here the two
readings disagree in direction -- which is why the residual and the cosines are separate arms.
"""
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R70 = glob.glob(os.path.join(BW, 'r7970_60_*'))[0]
READ, ARMS, FAILS = [], [], []

TAIL = 'the damping tail'
PEAKS = 'the acoustic peaks'
WHOLE = 'the whole 555 mask'
BLOCKS = (TAIL, PEAKS, WHOLE)


def rd(path):
    READ.append(os.path.relpath(path, ROOT))
    return io.open(path, encoding='utf-8').read()


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    ARMS.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


LV = json.loads(rd(os.path.join(R70, 'residual.json')))
FR = json.loads(rd(os.path.join(R70, 'frozen.json')))
VD = json.loads(rd(os.path.join(R70, 'verdict.json')))


def frac(rec, block, which):
    return float(rec['rows']['%s|%s' % (block, which)]['residual_fraction'])


def norm(rec, block, which):
    return float(rec['rows']['%s|%s' % (block, which)]['residual_norm'])


def cos(rec, block, which, par):
    return float(rec['rows']['%s|%s' % (block, which)]['cosines'][par])


def main():
    print(__doc__)
    print('=' * 100)

    # ── Ⓢ  the STOP ────────────────────────────────────────────────────────────────────────────
    print('\n  Ⓢ  THE STOP: THE SAME REFERENCE SPECTRUM AS `r7968` ③, OR NOTHING IS COMPARABLE')
    print('  ' + '-' * 98)
    st = VD['stop']
    print('    vector worst relative %.3e over %d bin(s); amplitudes %.3e and %.3e; %d solve(s)'
          % (st['vector_worst_relative'], st['bins'], st['amplitude_relative'],
             st['instrument_amplitude_relative'], st['solves_total']))
    arm('Ⓢ⓵ the base is BIT-IDENTICAL to `r7968` ③s, re-solved through that revision`s own function '
        '-- worst relative difference `0.0` over `613` bins, and `0.0` on the reference`s and the '
        'instrument`s profiled amplitudes alike, inside the thirteen registered solves',
        st['vector_worst_relative'] == 0.0 and st['bins'] == 613
        and st['amplitude_relative'] == 0.0 and st['instrument_amplitude_relative'] == 0.0
        and st['solves_total'] == 13 and int(LV['camb_solves']) == 12,
        'worst %.1e over %d bins, %d solves' % (st['vector_worst_relative'], st['bins'],
                                                st['solves_total']))

    # ── Ⓡ  the residual ────────────────────────────────────────────────────────────────────────
    print('\n  Ⓡ  THE RESIDUAL AFTER THE COMPENSATORS` SPAN IS PROJECTED OUT')
    print('  ' + '-' * 98)
    print('    %-20s %12s %12s %8s %14s %14s'
          % ('block', 'instrument', 'reference', 'factor', 'norm, inst', 'norm, ref'))
    for b in BLOCKS:
        print('    %-20s %12.6f %12.6f %7.1fx %14.6e %14.6e'
              % (b, frac(LV, b, 'instrument'), frac(LV, b, 'reference'),
                 frac(LV, b, 'instrument') / frac(LV, b, 'reference'),
                 norm(LV, b, 'instrument'), norm(LV, b, 'reference')))
    arm('Ⓡ⓵ every residual is strictly positive and every projector is idempotent to `1e-10` in the '
        'whitened metric, so the construction is sound before any reading is taken off it',
        all(frac(LV, b, w) > 0.0 for b in BLOCKS for w in ('instrument', 'reference'))
        and all(float(LV['rows']['%s|%s' % (b, w)]['idempotence']) < 1e-10
                for b in BLOCKS for w in ('instrument', 'reference')),
        'smallest fraction %.6f' % min(frac(LV, b, w) for b in BLOCKS
                                       for w in ('instrument', 'reference')))
    arm('Ⓡ⓶ the three instrument fractions are `0.018499`, `0.080654` and `0.198679` and the three '
        'reference fractions are `0.000308`, `0.025634` and `0.065999`, on `29`, `122` and `555` bins',
        abs(frac(LV, TAIL, 'instrument') - 0.018499) < 5e-7
        and abs(frac(LV, PEAKS, 'instrument') - 0.080654) < 5e-7
        and abs(frac(LV, WHOLE, 'instrument') - 0.198679) < 5e-7
        and abs(frac(LV, TAIL, 'reference') - 0.000308) < 5e-7
        and abs(frac(LV, PEAKS, 'reference') - 0.025634) < 5e-7
        and abs(frac(LV, WHOLE, 'reference') - 0.065999) < 5e-7
        and int(LV['blocks'][TAIL]['bins']) == 29
        and int(LV['blocks'][PEAKS]['bins']) == 122
        and int(LV['blocks'][WHOLE]['bins']) == 555,
        'tail %.6f/%.6f, peaks %.6f/%.6f, whole %.6f/%.6f'
        % (frac(LV, TAIL, 'instrument'), frac(LV, TAIL, 'reference'),
           frac(LV, PEAKS, 'instrument'), frac(LV, PEAKS, 'reference'),
           frac(LV, WHOLE, 'instrument'), frac(LV, WHOLE, 'reference')))
    arm('Ⓡ⓷ ⛔ THE REGISTERED CALL IS REFUTED AND NOT NARROWLY: the instrument`s fraction is LARGER '
        'on all three blocks, by `60.06`, `3.15` and `3.01` times, and its absolute residual is '
        'larger too, by `75.77`, `3.98` and `3.77` -- so both readings agree against the call',
        abs(frac(LV, TAIL, 'instrument') / frac(LV, TAIL, 'reference') - 60.06) < 0.005
        and abs(frac(LV, PEAKS, 'instrument') / frac(LV, PEAKS, 'reference') - 3.15) < 0.005
        and abs(frac(LV, WHOLE, 'instrument') / frac(LV, WHOLE, 'reference') - 3.01) < 0.005
        and abs(norm(LV, TAIL, 'instrument') / norm(LV, TAIL, 'reference') - 75.77) < 0.005
        and abs(norm(LV, PEAKS, 'instrument') / norm(LV, PEAKS, 'reference') - 3.98) < 0.005
        and abs(norm(LV, WHOLE, 'instrument') / norm(LV, WHOLE, 'reference') - 3.77) < 0.005
        and LV['instrument_fraction_smaller_on'] == []
        and all(LV['instrument_absolute_residual_larger'][b] for b in BLOCKS),
        'smaller on %s' % (LV['instrument_fraction_smaller_on'] or 'no block'))
    arm('Ⓡ⓸ ⛭ and `r7969`s own `1.25` is reproduced on three separately whitened blocks rather than '
        'carried: `Σ`s norm ratio instrument over reference is `1.2617`, `1.2651` and `1.2523`',
        abs(float(LV['rows']['%s|instrument' % TAIL]['sigma_norm'])
            / float(LV['rows']['%s|reference' % TAIL]['sigma_norm']) - 1.2617) < 5e-5
        and abs(float(LV['rows']['%s|instrument' % PEAKS]['sigma_norm'])
                / float(LV['rows']['%s|reference' % PEAKS]['sigma_norm']) - 1.2651) < 5e-5
        and abs(float(LV['rows']['%s|instrument' % WHOLE]['sigma_norm'])
                / float(LV['rows']['%s|reference' % WHOLE]['sigma_norm']) - 1.2523) < 5e-5,
        'ratios %.4f, %.4f, %.4f'
        % (float(LV['rows']['%s|instrument' % TAIL]['sigma_norm'])
           / float(LV['rows']['%s|reference' % TAIL]['sigma_norm']),
           float(LV['rows']['%s|instrument' % PEAKS]['sigma_norm'])
           / float(LV['rows']['%s|reference' % PEAKS]['sigma_norm']),
           float(LV['rows']['%s|instrument' % WHOLE]['sigma_norm'])
           / float(LV['rows']['%s|reference' % WHOLE]['sigma_norm'])))

    # ── Ⓒ  which compensator ───────────────────────────────────────────────────────────────────
    print('\n  Ⓒ  WHICH COMPENSATOR OVERLAPS `Σ` MORE IN THE INSTRUMENT')
    print('  ' + '-' * 98)
    for b in BLOCKS:
        print('    %-20s instrument %s' % (b, '  '.join(
            '%s %+.6f' % (p, cos(LV, b, 'instrument', p)) for p in ('H0', 'OM', 'WB', 'NS'))))
        print('    %-20s reference  %s' % ('', '  '.join(
            '%s %+.6f' % (p, cos(LV, b, 'reference', p)) for p in ('H0', 'OM', 'WB', 'NS'))))
    arm('Ⓒ⓵ ⛔ THE COMPENSATOR IS `Ω_m`, NOT THE REGISTERED `H0`: its overlap with `Σ` is larger in '
        'the instrument on all three blocks -- `+0.999175` against `+0.956938` in the tail, '
        '`+0.922834` against `+0.879475` on the peaks, `+0.905325` against `+0.861142` on the mask',
        LV['compensator_named'] == 'OM'
        and abs(cos(LV, TAIL, 'instrument', 'OM') - 0.999175) < 5e-7
        and abs(cos(LV, TAIL, 'reference', 'OM') - 0.956938) < 5e-7
        and abs(cos(LV, PEAKS, 'instrument', 'OM') - 0.922834) < 5e-7
        and abs(cos(LV, PEAKS, 'reference', 'OM') - 0.879475) < 5e-7
        and abs(cos(LV, WHOLE, 'instrument', 'OM') - 0.905325) < 5e-7
        and abs(cos(LV, WHOLE, 'reference', 'OM') - 0.861142) < 5e-7,
        'named %s' % LV['compensator_named'])
    arm('Ⓒ⓶ and in the tail `H0` goes the OTHER way, which is the registered call`s own opposite: '
        '`+0.920249` in the instrument against `+0.967015` in the reference',
        abs(cos(LV, TAIL, 'instrument', 'H0') - 0.920249) < 5e-7
        and abs(cos(LV, TAIL, 'reference', 'H0') - 0.967015) < 5e-7
        and cos(LV, TAIL, 'instrument', 'H0') < cos(LV, TAIL, 'reference', 'H0'),
        'H0 tail %+.6f against %+.6f' % (cos(LV, TAIL, 'instrument', 'H0'),
                                         cos(LV, TAIL, 'reference', 'H0')))
    arm('Ⓒ⓷ ⛔ THE NON-IMPLICATION, ASSERTED: `Ω_m` overlaps `Σ` MORE in the instrument on every '
        'block and the four-dimensional span still absorbs LESS of `Σ` there -- a larger pairwise '
        'cosine is not a larger projection onto a span that contains the vector',
        all(cos(LV, b, 'instrument', 'OM') > cos(LV, b, 'reference', 'OM') for b in BLOCKS)
        and all(frac(LV, b, 'instrument') > frac(LV, b, 'reference') for b in BLOCKS),
        'OM larger on all three; residual fraction larger on all three')

    # ── Ⓕ  frozen against live ─────────────────────────────────────────────────────────────────
    print('\n  Ⓕ  THE FROZEN READING AGAINST THE LIVE ONE, THE INSTRUMENT ALONE')
    print('  ' + '-' * 98)
    for b in BLOCKS:
        print('    %-20s frozen %.6f   live %.6f   %+.1f per cent'
              % (b, frac(FR, b, 'instrument'), frac(LV, b, 'instrument'),
                 100.0 * (frac(LV, b, 'instrument') / frac(FR, b, 'instrument') - 1.0)))
    arm('Ⓕ⓵ the two readings are two SEPARATE invocations and they stand on the same reference side: '
        'the live one has the switch ON and twelve solves, the frozen one has it OFF and none, and '
        'all three reference rows are identical in the two records',
        LV['livelens'] is True and FR['livelens'] is False
        and int(LV['camb_solves']) == 12 and int(FR['camb_solves']) == 0
        and all(FR['rows']['%s|reference' % b] == LV['rows']['%s|reference' % b] for b in BLOCKS),
        'live 12 solve(s), frozen 0')
    arm('Ⓕ⓶ the registered state is `⒝`: the frozen fractions are `0.027266`, `0.066035` and '
        '`0.180485`, so going live takes the TAIL down by `32.2` per cent and puts the peaks UP by '
        '`22.1` and the whole mask UP by `10.1` -- smaller on exactly one block of the three',
        VD['state'] == '⒝'
        and abs(frac(FR, TAIL, 'instrument') - 0.027266) < 5e-7
        and abs(frac(FR, PEAKS, 'instrument') - 0.066035) < 5e-7
        and abs(frac(FR, WHOLE, 'instrument') - 0.180485) < 5e-7
        and abs(100.0 * (frac(LV, TAIL, 'instrument') / frac(FR, TAIL, 'instrument') - 1.0)
                + 32.2) < 0.05
        and abs(100.0 * (frac(LV, PEAKS, 'instrument') / frac(FR, PEAKS, 'instrument') - 1.0)
                - 22.1) < 0.05
        and abs(100.0 * (frac(LV, WHOLE, 'instrument') / frac(FR, WHOLE, 'instrument') - 1.0)
                - 10.1) < 0.05
        and VD['live_smaller_on'] == [TAIL],
        'state %s, live smaller on %s' % (VD['state'], VD['live_smaller_on']))
    arm('Ⓕ⓷ ⛭ and the one block the reading holds on is the DAMPING TAIL, the block `r7960` located '
        'the lensing disagreement in -- so the compensators` new channel is where the frozen '
        'template was wrong and nowhere else',
        VD['live_smaller_on'] == [TAIL] and float(LV['blocks'][TAIL]['ell_lo']) >= 1500.0,
        'tail from ell %.0f to %.0f' % (LV['blocks'][TAIL]['ell_lo'],
                                        LV['blocks'][TAIL]['ell_hi']))
    arm('Ⓕ⓸ what going live does to the tail`s overlaps: `Ω_m` rises `+0.996318` to `+0.999175`, '
        '`H0` falls `+0.962914` to `+0.920249`, `ω_b` falls `-0.951191` to `-0.922993` and `n_s` '
        'rises `+0.139740` to `+0.410430`',
        abs(cos(FR, TAIL, 'instrument', 'OM') - 0.996318) < 5e-7
        and abs(cos(FR, TAIL, 'instrument', 'H0') - 0.962914) < 5e-7
        and abs(cos(FR, TAIL, 'instrument', 'WB') + 0.951191) < 5e-7
        and abs(cos(LV, TAIL, 'instrument', 'WB') + 0.922993) < 5e-7
        and abs(cos(FR, TAIL, 'instrument', 'NS') - 0.139740) < 5e-7
        and abs(cos(LV, TAIL, 'instrument', 'NS') - 0.410430) < 5e-7,
        'OM %+.6f -> %+.6f, H0 %+.6f -> %+.6f'
        % (cos(FR, TAIL, 'instrument', 'OM'), cos(LV, TAIL, 'instrument', 'OM'),
           cos(FR, TAIL, 'instrument', 'H0'), cos(LV, TAIL, 'instrument', 'H0')))

    # ── Ⓦ  the step stability ──────────────────────────────────────────────────────────────────
    print('\n  Ⓦ  THE STEP STABILITY, A ONE-SIDED ESTIMATE AT TWICE THE STEP')
    print('  ' + '-' * 98)
    for b in BLOCKS:
        print('    %-20s central %.6f   one-sided %.6f'
              % (b, frac(LV, b, 'instrument'),
                 float(LV['wide']['%s|instrument' % b]['residual_fraction'])))
    arm('Ⓦ⓵ no conclusion moves under the wide estimate: the instrument`s fractions rise to '
        '`0.020068`, `0.082362` and `0.204478` and are still larger than the reference`s on every '
        'block, so `Ⓡ⓷`s refutation does not rest on the step',
        abs(float(LV['wide']['%s|instrument' % TAIL]['residual_fraction']) - 0.020068) < 5e-7
        and abs(float(LV['wide']['%s|instrument' % PEAKS]['residual_fraction']) - 0.082362) < 5e-7
        and abs(float(LV['wide']['%s|instrument' % WHOLE]['residual_fraction']) - 0.204478) < 5e-7
        and LV['instrument_fraction_smaller_on_wide'] == [],
        'smaller on %s under the wide estimate'
        % (LV['instrument_fraction_smaller_on_wide'] or 'no block'))

    print('\n' + '=' * 100)
    print('  %d arm(s), %d failed; %d record(s) read' % (len(ARMS), len(FAILS), len(READ)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    for p in sorted(set(READ)):
        print('    read: %s' % p)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
