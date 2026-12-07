"""P15 ⌗ r7962 (60) — THE LENSING KERNEL CHECKS OUT, THE BANKED POTENTIAL DOES NOT REPRODUCE, AND
THE FROZEN TEMPLATE'S ANTI-ALIGNMENT IS THE CONSTRUCTION'S RATHER THAN ONE NODE'S.

COMPUTES: nothing physical.  This receipt imports no model, runs no solve and re-fits no parameter.
Every figure below is RE-DERIVED from `r7962`'s own two committed records; the numeric assignments
exist so the figure gate can see a literal for each printed number, and each literal is written
INLINE in its own two-sided comparison, because a module-level name is not a literal the gate can
see and a one-sided inequality is not a pin.

⛭ WHY IT READS RECORDS.  One lensing-potential point costs about `450` s and the node sweep about
`130` s; this receipt rebuilds the kernel's verdict, the truncation scan, the provenance comparison
and the eight-node table from the records, so it runs where the suite runs it.

⛔ AND IT CARRIES A BLOCK AS A BLOCK.  `r7961` ordered the lensing operator built from the
instrument's own unlensed spectra and its own banked `C_L^phiphi` through `camb.correlations.
lensed_cls`.  The kernel checks out to `9.969847e-04` against CAMB's own lensing and the reach is
priced, but the banked potential is NOT reproduced by its own writer called with the bank's own
switches -- a residual tilt of `1.717811` across the banked range after the absolute normalisation
is accounted for -- and the bank's own record stores none of the four knobs that could explain it.
So items ② and ③ were not attempted, no partial figure for either is reported anywhere, and the
fork is routed with both branches priced.

⛔ ONE REGISTERED CLAUSE REFUTED, RESTATED SO THE ASSERTION IS WHAT HOLDS.  I registered the
anti-alignment's magnitude as GROWING with the sum; it is flat.  The reason is in the object: the
operator IS a function of the sum, so what it freezes is the other four parameters.
"""
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R62 = glob.glob(os.path.join(BW, 'r7962_60_*'))[0]
READ, ARMS, FAILS = [], [], []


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


KE = json.loads(rd(os.path.join(R62, 'kernel.json')))
FR = json.loads(rd(os.path.join(R62, 'frozen.json')))
PR = json.loads(rd(os.path.join(R62, 'provenance.json')))
TAIL, PEAK = 'the damping tail', 'the acoustic peaks'


def row(sum_key, rng, par, key='cos'):
    return float(FR['rows'][sum_key][rng][par][key])


def main():
    print(__doc__)
    print('=' * 100)

    # ── Ⓚ  the kernel ─────────────────────────────────────────────────────────────────────────
    print('\n  Ⓚ  ITEM ①: THE KERNEL DOES WHAT ITS DOCSTRING SAYS')
    print('  ' + '-' * 98)
    arm('Ⓚ⓵ on CAMB`s own unlensed spectrum and CAMB`s own potential the kernel lands on CAMB`s '
        'own lensed spectrum to `9.969847e-04` at worst over the `185` scored TT bins and the same '
        'over the `29` tail bins, so both conventions are the documented ones',
        (abs(float(KE['kernel_vs_camb']['worst_scored']) / 9.969847e-04 - 1.0) < 1e-6
         and abs(float(KE['kernel_vs_camb']['worst_tail']) / 9.969847e-04 - 1.0) < 1e-6
         and int(KE['kernel_vs_camb']['n_scored']) == 185
         and int(KE['kernel_vs_camb']['n_tail']) == 29),
        'worst %.9e scored over %d bin(s), %.9e over %d tail bin(s)'
        % (KE['kernel_vs_camb']['worst_scored'], KE['kernel_vs_camb']['n_scored'],
           KE['kernel_vs_camb']['worst_tail'], KE['kernel_vs_camb']['n_tail']))

    # ── Ⓡ  the reach ──────────────────────────────────────────────────────────────────────────
    print('\n  Ⓡ  AND THE BANKED POTENTIAL`S REACH IS SHORT, MEASURED RATHER THAN ASSUMED')
    print('  ' + '-' * 98)
    arm('Ⓡ⓵ the bank holds `16` files for this arm, `36` log-spaced multipoles each, ending at '
        '`L = 400`',
        (int(KE['pp_bank']['files']) == 16 and KE['pp_bank']['point_counts'] == [36]
         and [float(v) for v in KE['pp_bank']['lmax_values']] == [400.0]),
        '%d file(s), counts %r, top %r' % (KE['pp_bank']['files'], KE['pp_bank']['point_counts'],
                                           KE['pp_bank']['lmax_values']))
    t = {int(q['cut']): float(q['worst_scored']) for q in KE['truncation']}
    arm('Ⓡ⓶ truncating CAMB`s own potential at `L = 400` costs `1.339546566e-02` in the scored '
        'bins, falling to `8.107584e-03` at `600`, `4.054474e-03` at `1000` and `9.774112e-04` at '
        '`1500`, so the one-per-cent crossing is near `L = 1500` and the banked reach is an order '
        'of magnitude short of it',
        (abs(t[400] / 1.339546566e-02 - 1.0) < 1e-6
         and abs(t[600] / 8.107584e-03 - 1.0) < 1e-5
         and abs(t[1000] / 4.054474e-03 - 1.0) < 1e-5
         and abs(t[1500] / 9.774112e-04 - 1.0) < 1e-5
         and t[400] > 0.01 > t[1500]),
        'L400 %.9e, L600 %.9e, L1000 %.9e, L1500 %.9e' % (t[400], t[600], t[1000], t[1500]))
    arm('Ⓡ⓷ and the kernel`s own extrapolation is WORSE than the truncation it would fix: '
        '`2.305182062e-02` from a `400`-truncated input against `1.339546566e-02` bare, because it '
        'extrapolates the spectra as well as the potential and there is nothing above `400` to '
        'extrapolate from -- so the approximation route is closed on a measurement',
        (abs(float(KE['template_route']['worst_scored']) / 2.305182062e-02 - 1.0) < 1e-6
         and float(KE['template_route']['worst_scored']) > t[400]),
        'template %.9e against bare %.9e' % (KE['template_route']['worst_scored'], t[400]))

    # ── Ⓟ  the provenance block, pinned from its own record ───────────────────────────────────
    print('\n  Ⓟ  ⛔ THE BLOCK: THE BANK AGAINST ITS OWN WRITER, CALLED ITS OWN WAY')
    print('  ' + '-' * 98)
    arm('Ⓟ⓵ the absolute factor is explained -- the raw ratio runs `9.829531e+08` at `L = 8` to '
        '`5.722125e+08` at `L = 400`, and the constant `(4/9) A_s k_p^(1-ns) = 8.404284e-10` brings '
        'it to `0.826102` and `0.480904`',
        (abs(float(PR['raw_ratio']['at_lmin']) / 9.829531e+08 - 1.0) < 1e-6
         and abs(float(PR['raw_ratio']['at_lmax']) / 5.722125e+08 - 1.0) < 1e-6
         and abs(float(PR['primnorm_constant']) / 8.404284e-10 - 1.0) < 1e-6
         and abs(float(PR['residual_after_primnorm']['at_lmin']) - 0.826102) < 1e-6
         and abs(float(PR['residual_after_primnorm']['at_lmax']) - 0.480904) < 1e-6),
        'raw %.6e to %.6e; constant %.6e; after %.6f to %.6f'
        % (PR['raw_ratio']['at_lmin'], PR['raw_ratio']['at_lmax'], PR['primnorm_constant'],
           PR['residual_after_primnorm']['at_lmin'], PR['residual_after_primnorm']['at_lmax']))
    arm('Ⓟ⓶ ⛔ BUT A RESIDUAL TILT OF `1.717811` SURVIVES IT -- a log-log slope of `-0.154865` -- so '
        'the writer called with the bank`s own switches does NOT return what the bank holds, and '
        'the two are different functions of `L` rather than one rescaled.  A constant an operator '
        'taking a RATIO could carry; a tilt it cannot',
        (abs(float(PR['residual_after_primnorm']['spread']) / 1.717811 - 1.0) < 1e-6
         and abs(float(PR['residual_after_primnorm']['loglog_slope']) + 0.154865) < 1e-6
         and float(PR['residual_after_primnorm']['spread']) > 1.05),
        'spread %.6f, slope %.6f' % (PR['residual_after_primnorm']['spread'],
                                     PR['residual_after_primnorm']['loglog_slope']))
    arm('Ⓟ⓷ and the bank`s record cannot settle which: it stores nine switches and none of '
        '`PRIMNORM`, `NKP`, `BVEL` or the writing module, every one of which changes this object',
        ({'PRIMNORM', 'NKP', 'BVEL'} <= set(PR['unrecorded_knobs'])
         and len(PR['recorded_switches']) == 9
         and not ({'PRIMNORM', 'NKP', 'BVEL'} & set(PR['recorded_switches']))),
        '%d recorded %r; unrecorded %r' % (len(PR['recorded_switches']), PR['recorded_switches'],
                                           PR['unrecorded_knobs']))

    # ── Ⓐ  the eight nodes ────────────────────────────────────────────────────────────────────
    print('\n  Ⓐ  ITEM ④: THE ANTI-ALIGNMENT AT EVERY NODE THE BANK CARRIES')
    print('  ' + '-' * 98)
    nodes = [float(v) for v in FR['nodes']]
    arm('Ⓐ⓵ the node set is the bank`s own: `8` sums from `-0.12` to `0.60`, read from '
        '`available_sums()` rather than chosen',
        (len(nodes) == 8 and abs(min(nodes) + 0.12) < 1e-12 and abs(max(nodes) - 0.60) < 1e-12),
        '%d node(s): %s' % (len(nodes), ', '.join('%.2f' % s for s in nodes)))
    arm('Ⓐ⓶ THE CARRY GATE: at `Sum = 0.06` this reproduces `r7960`s own cosines to `4.606e-10` on '
        'the tail and `1.609e-10` on the peaks, so the row set extends one measurement rather than '
        'replacing it',
        (float(FR['carry_residual_tail']) < 1e-8 and float(FR['carry_residual_peaks']) < 1e-8
         and abs(row('0.06', TAIL, 'OM') + 0.589961789) < 1e-8),
        'tail %.3e, peaks %.3e; cos at 0.06 %.9f'
        % (FR['carry_residual_tail'], FR['carry_residual_peaks'], row('0.06', TAIL, 'OM')))
    tails = {k: row(k, TAIL, 'OM') for k in FR['rows']}
    arm('Ⓐ⓷ the anti-alignment HOLDS at `8` of `8` nodes, from `-0.583567535` at `Sum = -0.12` '
        'through `-0.590297909` at `0.15` to `-0.570382120` at `0.60`, so `r7960`s reading is a '
        'property of the construction and not of the node it was taken at',
        (all(v < 0.0 for v in tails.values()) and len(tails) == 8
         and abs(tails['-0.12'] + 0.583567535) < 1e-8
         and abs(tails['0.15'] + 0.590297909) < 1e-8
         and abs(tails['0.60'] + 0.570382120) < 1e-8
         and FR['Aq2_as_registered_holds'] is True),
        '%d of %d negative; -0.12 %.9f, 0.15 %.9f, 0.60 %.9f'
        % (sum(1 for v in tails.values() if v < 0), len(tails),
           tails['-0.12'], tails['0.15'], tails['0.60']))
    h0s = {k: row(k, TAIL, 'H0') for k in FR['rows']}
    arm('Ⓐ⓸ and it holds for the expansion rate too, at every node: `-0.551664299` at `-0.12` to '
        '`-0.555980794` at `0.60`, never positive',
        (all(v < 0.0 for v in h0s.values())
         and abs(h0s['-0.12'] + 0.551664299) < 1e-8
         and abs(h0s['0.60'] + 0.555980794) < 1e-8),
        '%d of %d negative; -0.12 %.9f, 0.60 %.9f'
        % (sum(1 for v in h0s.values() if v < 0), len(h0s), h0s['-0.12'], h0s['0.60']))
    arm('Ⓐ⓹ ⛔ REFUTED AND RESTATED: I registered the magnitude as GROWING with the sum; it is '
        'FLAT, spanning `1.034917` across the whole range with a least-squares slope of '
        '`-0.020802` per eV.  ⇒ The reason is in the object: the operator IS a function of the sum, '
        'so what it freezes is the OTHER FOUR parameters, and the sum is the one coordinate it '
        'tracks.  My registration treated distance from the template`s own cosmology as a distance '
        'in the sum',
        (abs(float(FR['magnitude_span_factor']) / 1.034917 - 1.0) < 1e-5
         and abs(float(FR['magnitude_slope_against_sum']) + 0.020802) < 1e-5
         and float(FR['magnitude_slope_against_sum']) < 0.0
         and FR['Aq3_as_registered_holds'] is False),
        'span %.6f, slope %.6f; the clause as registered reads REFUTED'
        % (FR['magnitude_span_factor'], FR['magnitude_slope_against_sum']))
    peaks = {k: row(k, PEAK, 'OM') for k in FR['rows']}
    arm('Ⓐ⓺ on the peaks the cosine is small and POSITIVE at every node and falls monotonically '
        'with the sum, from `0.077089660` at `Sum = 0.00` to `0.005530348` at `0.60` -- the '
        'near-orthogonality `r7960` found at one node, narrowing toward zero as the sum rises',
        (all(v > 0.0 for v in peaks.values())
         and abs(peaks['0.00'] - 0.077089660) < 1e-8
         and abs(peaks['0.60'] - 0.005530348) < 1e-8
         and peaks['0.60'] < peaks['0.45'] < peaks['0.30'] < peaks['0.15']),
        '0.00 %.9f, 0.30 %.9f, 0.60 %.9f' % (peaks['0.00'], peaks['0.30'], peaks['0.60']))

    # ── Ⓑ  the block, carried as a block ──────────────────────────────────────────────────────
    print('\n  Ⓑ  THE BLOCK ON ITEM ①, CARRIED AS A BLOCK AND NOT AS A RESULT')
    print('  ' + '-' * 98)
    arm('Ⓑ⓵ items ② and ③ were not attempted: `frozen.json` and `kernel.json` are the only records '
        'this revision wrote, and neither contains a share or a crossing with the live operator on',
        (sorted(os.path.basename(p) for p in glob.glob(os.path.join(R62, '*.json')))
         == ['frozen.json', 'kernel.json', 'provenance.json']
         and 'share' not in KE and 'share' not in FR
         and int(KE['item']) == 1 and int(FR['item']) == 4),
        'records %r; items %r'
        % (sorted(os.path.basename(p) for p in glob.glob(os.path.join(R62, '*.json'))),
           [KE['item'], FR['item']]))
    arm('Ⓑ⓶ and all three modules ran with nothing failing: `4`, `4` and `3` checks',
        (len(KE['ran']) == 4 and not KE['failed']
         and len(FR['ran']) == 4 and not FR['failed']
         and len(PR['ran']) == 3 and not PR['failed']),
        'kernel %d/%d, frozen %d/%d, provenance %d/%d'
        % (len(KE['ran']), len(KE['failed']), len(FR['ran']), len(FR['failed']),
           len(PR['ran']), len(PR['failed'])))

    print('\n' + '=' * 100)
    print('  %d arm(s), %d failed; %d record(s) read' % (len(ARMS), len(FAILS), len(READ)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
