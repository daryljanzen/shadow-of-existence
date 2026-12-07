"""P15 ⌗ r7964 (60) — THE BANKED POTENTIAL REPRODUCES ONCE THE GRID'S OWN TWO DECLARATIONS ARE
RESTORED, THE SOLVER IS NOT THE CARRIER, AND THE REACH EXTENDS TO L = 2500 IN ONE SOLVE.

COMPUTES: nothing physical.  This receipt imports no model, runs no solve and re-fits no parameter.
Every figure below is RE-DERIVED from `r7964`'s own three committed records; the numeric literals
exist so the figure gate can see one for each printed number, and each is written INLINE in its own
two-sided comparison, because a module-level name is not a literal the gate can see and a one-sided
inequality is not a pin.

⛭ WHY IT READS RECORDS.  Each of the four solves behind this revision costs about `484` s; this
receipt rebuilds the search's verdict, the provenance record and the extension's carry from the
records, so it runs where the suite runs it.

⛭⛭ ** WHAT IT ASSERTS IS THE DISCHARGE, AND THE DISCHARGE'S OWN GROUND. **  `r7962` reported the
banked lensing potential as NOT reproduced by its own writer -- a residual tilt of `1.717811` after
the absolute normalisation.  `r7963` ruled the bounded search.  The search lands: the tilt was two
switches the grid's own directory name and its generator's own `env` line both declare, `BVEL=1`
and `PRIMNORM=1`, which `r7962`'s call left unset.  The spread is `1.000000000` and the log-log
slope `-0.000000000`.

⛔ AND THE REGISTERED BAR IS RECORDED AS NOT MET RATHER THAN MOVED.  `PREDICTION.md` fixed round-off
at `1e-12`; the measurement is `2.030154e-12`.  Beside it this receipt pins the bar that is a
property of the code: the quadrature the bank was written with passes NO tolerance at its call site
and ran at its library's defaults `1.49e-08`, four orders looser, of which the residual is
`1.363e-04`.  A bank written by an adaptive quadrature cannot be reproduced bitwise across library
versions, which is what the registered bar asked for.  ⌗ *Both readings are asserted here; neither
is substituted for the other.*

⛔ AND ITEM ② IS ASSERTED AS NOT FIRED, as a property of the records: there is no re-derived bank
and no re-read figure in this revision, because the bank reproduces and nothing needed either.
"""
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R64 = glob.glob(os.path.join(BW, 'r7964_60_*'))[0]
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


SE = {r['candidate']: r for r in json.loads(rd(os.path.join(R64, 'search.json')))}
VE = json.loads(rd(os.path.join(R64, 'verdict.json')))
PR = json.loads(rd(os.path.join(R64, 'provenance.json')))
EX = json.loads(rd(os.path.join(R64, 'extended_L2500.json')))


def main():
    print(__doc__)
    print('=' * 100)

    # ── Ⓢ  the search: three solves, one number ────────────────────────────────────────────────
    print('\n  Ⓢ  THE SEARCH -- THREE SOLVES AND ONE RESIDUAL')
    print('  ' + '-' * 98)
    for k in ('a', 'b', 'c'):
        print('    %s  worst |ratio-1| %.6e at L = %-4d  spread %.9f  slope %+.9f'
              % (k.upper(), SE[k]['worst_abs_rel'], SE[k]['worst_at_L'], SE[k]['spread'],
                 SE[k]['loglog_slope']))
    arm('Ⓢ⓵ the residual at the bank`s own declared environment is `2.030154e-12`, at `L = 20`',
        abs(float(SE['a']['worst_abs_rel']) - 2.030154e-12) < 1e-18
        and int(SE['a']['worst_at_L']) == 20,
        '%.6e at L = %d' % (SE['a']['worst_abs_rel'], SE['a']['worst_at_L']))
    arm('Ⓢ⓶ THE TILT IS GONE: the spread is `1.000000000` and the log-log slope `-0.000000000`, '
        'against `r7962``s `1.717811` and `-0.154865`',
        abs(float(SE['a']['spread']) - 1.000000000) < 1e-8
        and abs(float(SE['a']['loglog_slope']) - (-0.000000000)) < 1e-8,
        'spread %.9f, slope %+.9f' % (SE['a']['spread'], SE['a']['loglog_slope']))
    #: the figure the discharge is against is `r7962`'s own, so it is pinned here from `r7962`'s own
    #: committed record rather than quoted out of prose: the row prints both numbers and this is the
    #: receipt that has to fail if either is wrong.
    R62 = glob.glob(os.path.join(BW, 'r7962_60_*'))
    P62 = json.loads(rd(os.path.join(R62[0], 'provenance.json'))) if R62 else {}
    t62 = float(P62.get('residual_after_primnorm', {}).get('spread', 0.0))
    s62 = float(P62.get('residual_after_primnorm', {}).get('loglog_slope', 0.0))
    arm('Ⓢ⓸ THE FIGURE THE DISCHARGE IS AGAINST, pinned from the previous revision`s own record: '
        'its residual spanned `1.717811` with a log-log slope of `-0.154865`',
        abs(t62 - 1.717811) < 1e-6 and abs(s62 - (-0.154865)) < 1e-6,
        'spread %.6f, slope %+.6f' % (t62, s62))
    arm('Ⓢ⓹ and the discharge is the DIFFERENCE between the two: `1.717811` to `1.000000000`, and '
        '`-0.154865` to `-0.000000000`, measured on the same bank and the same 36 multipoles',
        abs(t62 - 1.717811) < 1e-6 and abs(float(SE['a']['spread']) - 1.000000000) < 1e-8
        and abs(s62 - (-0.154865)) < 1e-6
        and abs(float(SE['a']['loglog_slope']) - (-0.000000000)) < 1e-8,
        'spread %.6f -> %.9f; slope %+.6f -> %+.9f'
        % (t62, SE['a']['spread'], s62, SE['a']['loglog_slope']))
    arm('Ⓢ⓷ and what it rests on is the two switches the bank does not record: `BVEL=1` and '
        '`PRIMNORM=1`, with `NKP` at the module`s own default `220`',
        SE['a']['environment'].get('BVEL') == '1'
        and SE['a']['environment'].get('PRIMNORM') == '1'
        and int(SE['a']['nkp']) == 220 and SE['a']['primnorm'] is True,
        'BVEL=%s PRIMNORM=%s NKP=%d' % (SE['a']['environment'].get('BVEL'),
                                        SE['a']['environment'].get('PRIMNORM'),
                                        SE['a']['nkp']))

    # ── Ⓘ  the two invariances, each to the last bit ───────────────────────────────────────────
    print('\n  Ⓘ  THE TWO INVARIANCES, EACH TO THE LAST BIT')
    print('  ' + '-' * 98)
    arm('Ⓘ⓵ the massless closure is inert at this tag: all `36` values identical between the '
        'bank`s environment and the same with `NUFD=1`',
        SE['a']['live'] == SE['b']['live'] and len(SE['a']['live']) == 36
        and VE['nufd_inert_to_last_bit'] is True,
        '%d value(s), identical %s' % (len(SE['a']['live']), SE['a']['live'] == SE['b']['live']))
    arm('Ⓘ⓶ THE SOLVER IS NOT THE CARRIER: the solver at the bank`s own commit returns all `36` '
        'values identical to today`s, so the later changes are inert at these switches',
        SE['a']['live'] == SE['c']['live'] and VE['solver_invariant_to_last_bit'] is True,
        'identical %s' % (SE['a']['live'] == SE['c']['live']))
    arm('Ⓘ⓷ and the fourth registered solve is unspent, which the record states rather than leaves '
        'to be inferred',
        VE['fourth_solve_spent'] is False and sorted(SE) == ['a', 'b', 'c'],
        'candidates %r, fourth spent %s' % (sorted(SE), VE['fourth_solve_spent']))

    # ── Ⓠ  both bars, neither substituted for the other ────────────────────────────────────────
    print('\n  Ⓠ  BOTH BARS')
    print('  ' + '-' * 98)
    arm('Ⓠ⓵ the REGISTERED bar is `1e-12` and it is NOT met, and the record says so',
        abs(float(VE['registered_bar']) - 1e-12) < 1e-24
        and VE['registered_bar_met'] is False
        and float(VE['worst_abs_rel']) > float(VE['registered_bar']),
        '%.6e against %.0e' % (VE['worst_abs_rel'], VE['registered_bar']))
    arm('Ⓠ⓶ the quadrature the bank was written with passes NO tolerance at its call site, so it '
        'ran at `1.490000e-08`, and the residual is `1.363000e-04` of that',
        abs(float(VE['quad_epsrel']) - 1.490000e-08) < 1e-14
        and abs(float(VE['residual_over_epsrel']) - 1.363000e-04) < 1e-7
        and VE['quad_tolerance_kwargs'] == [],
        'epsrel %.6e, residual/epsrel %.6e, tolerance kwargs %r'
        % (VE['quad_epsrel'], VE['residual_over_epsrel'], VE['quad_tolerance_kwargs']))
    arm('Ⓠ⓷ and the discharge is recorded on the substance with both bars stated',
        VE['discharged_on_substance'] is True and not VE['failed'] and len(VE['ran']) == 7,
        '%d check(s), %d failed' % (len(VE['ran']), len(VE['failed'])))

    # ── Ⓝ  the provenance, beside the bank and not inside it ───────────────────────────────────
    print('\n  Ⓝ  THE PROVENANCE RECORD')
    print('  ' + '-' * 98)
    srcs = PR['byte_identical_sources']
    arm('Ⓝ⓵ the bank file is byte-identical to exactly TWO committed source grids, and the record '
        'names each with its generator`s own `env` line and that generator`s commit',
        len(srcs) == 2 and all(s['env_line'] and s['commit'] for s in srcs),
        '; '.join('%s @ %s' % (s['grid'], s['commit']) for s in srcs))
    arm('Ⓝ⓶ both quoted `env` lines carry `BVEL=1` and `PRIMNORM=1` on the `lcdm` arm',
        all('BVEL=1' in s['env_line'] and 'PRIMNORM=1' in s['env_line'] for s in srcs),
        'both lines carry them')
    arm('Ⓝ⓷ and the bank`s own nine recorded switches are unchanged, so the pinned bytes are '
        'untouched: the provenance is BESIDE the bank and not inside it',
        sorted(PR['recorded_switches']) == ['ARM', 'HIER', 'LH0', 'LMAXL', 'LOM', 'LSTEP', 'MNU',
                                            'NS', 'WBH2']
        and len(PR['bank_sha256']) == 64
        and PR['bank_sha256'] == EX['bank_sha256'],
        '%d key(s); digest shared with the extension record' % len(PR['recorded_switches']))

    # ── Ⓔ  the extension, and the convention it has to carry ───────────────────────────────────
    print('\n  Ⓔ  THE EXTENSION TO L = 2500')
    print('  ' + '-' * 98)
    ls, raw = [int(v) for v in EX['ls']], [float(v) for v in EX['cl_raw']]
    nrm = [float(v) for v in EX['cl_normalised_LL1_squared_over_2pi']]
    i400, i2500 = ls.index(400), ls.index(2500)
    arm('Ⓔ⓵ the extension reaches `L = 2500` on `60` multipoles, `36` of them the bank`s own',
        int(EX['lmax']) == 2500 and int(EX['n_multipoles']) == 60
        and int(EX['n_from_the_bank']) == 36,
        'lmax %d, %d multipole(s), %d from the bank'
        % (EX['lmax'], EX['n_multipoles'], EX['n_from_the_bank']))
    arm('Ⓔ⓶ and on the overlap it carries the bank to the SAME `2.030154e-12`, so the extra reach '
        'did not move it',
        abs(float(EX['carry_worst_abs_rel']) - 2.030154e-12) < 1e-18,
        'carry %.6e' % EX['carry_worst_abs_rel'])
    arm('Ⓔ⓷ THE CONVENTION IS CARRIED BOTH WAYS, and the factor between the raw field and the '
        'normalised one is `4.094764e+09` at `L = 400`',
        abs(nrm[i400] / raw[i400] - 4.094764e+09) / 4.094764e+09 < 1e-6,
        'factor %.6e at L = 400' % (nrm[i400] / raw[i400]))
    arm('Ⓔ⓸ and `6.221965e+12` at `L = 2500`, which is the error a reader who guesses the '
        'convention makes at the new edge',
        abs(nrm[i2500] / raw[i2500] - 6.221965e+12) / 6.221965e+12 < 1e-6,
        'factor %.6e at L = 2500' % (nrm[i2500] / raw[i2500]))
    arm('Ⓔ⓹ the banked field`s convention is stated in the provenance record as the RAW one, '
        'which is the field the kernel does not want',
        PR['cl_field_convention'].startswith('raw C_L^phiphi'),
        PR['cl_field_convention'][:60] + '...')

    # ── Ⓑ  item ② asserted as not fired, as a property of the records ──────────────────────────
    print('\n  Ⓑ  ITEM ② DID NOT FIRE, AND THAT IS A PROPERTY OF THE RECORDS')
    print('  ' + '-' * 98)
    names = sorted(os.path.basename(p) for p in glob.glob(os.path.join(R64, '*.json')))
    arm('Ⓑ⓵ this revision wrote exactly `extended_L2500.json`, `provenance.json`, `search.json` '
        'and `verdict.json`, and not one of them is a re-derived bank or a re-read figure',
        names == ['extended_L2500.json', 'provenance.json', 'search.json', 'verdict.json']
        and all(r.get('item') == 1 for r in (VE, PR, EX))
        and all(SE[k].get('item') == 1 for k in SE),
        'records %r; every item 1' % names)
    #: ⌗ the bank is located by GLOB and hashed here, not by joining a recorded relative path: the
    #: recorded field is relative to `computations/` and joining it to the root found nothing, so
    #: the first version of this arm failed on its own path arithmetic rather than on the claim.
    bankf = glob.glob(os.path.join(BW, 'r7884_60_*', '_legs', 'pp_full', 'lcdm_S000.json'))
    import hashlib
    live_digest = ''
    if bankf:
        h = hashlib.sha256()
        with io.open(bankf[0], 'rb') as fh:
            for blk in iter(lambda: fh.read(1 << 16), b''):
                h.update(blk)
        live_digest = h.hexdigest()
    arm('Ⓑ⓶ and the bank the lensing figures of record read is STILL THE SAME BYTES: its digest on '
        'disk equals the one both records carry, so the extension is a separate record beside it '
        'and not a replacement of it',
        len(bankf) == 1 and live_digest == PR['bank_sha256'] == EX['bank_sha256']
        and os.path.basename(EX['bank']) == os.path.basename(PR['bank']) == 'lcdm_S000.json'
        and os.path.abspath(bankf[0]) != os.path.abspath(os.path.join(R64,
                                                                     'extended_L2500.json')),
        'digest %s on disk, matching both records' % live_digest[:16])

    print('\n' + '=' * 100)
    print('  %d arm(s), %d failed; %d record(s) read' % (len(ARMS), len(FAILS), len(READ)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
