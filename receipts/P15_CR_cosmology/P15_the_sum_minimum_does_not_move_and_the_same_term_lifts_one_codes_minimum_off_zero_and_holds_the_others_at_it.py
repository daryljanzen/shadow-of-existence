"""P15 ⌗ r7974 (60) — THE INSTRUMENT'S `Σ` MINIMUM DOES NOT MOVE WHEN THE MESH IS HALVED EITHER SIDE
OF IT, AND THE TERM THAT LIFTS IT OFF ZERO IS THE SAME TERM THAT HOLDS THE REFERENCE'S AT ZERO.

COMPUTES: nothing physical.  This receipt imports no model, spends no CAMB solve, forms no response
and pins no parameter.  Every figure is RE-DERIVED from `r7974`'s own two committed records, and each
numeric literal is written INLINE in its own two-sided comparison, because a module-level name is not
a literal the figure gate can see and a one-sided inequality is not a pin.

⛭ WHY IT READS RECORDS.  The profile costs one `1024` s closed-envelope run whose bound was
registered at ONE, and the term split needs `model6` wired with the lensing switch and the FOURPI
halving that are both read at IMPORT -- so the receipt rebuilds every reading from the records and
runs where the suite runs it.

⛭⛭ ** WHAT IT ASSERTS, AND FOUR OF THE ARMS ARE THIS SEAT'S OWN CALLS COMING BACK AGAINST IT. **
  ⒜ ⛔ The REGISTERED STOP FIRED, and the arm asserts both the firing and the measurement that
    explains it: the totals agree to `9.902e-09` relative while the pairwise `Δχ²` differences agree
    only to `1.471e-05`, and the ABSOLUTE discrepancies -- `5.550e-06` and `7.554e-06` in `χ²` -- are
    the same size, so the relative threshold divided a fixed error by a near-cancelling difference.
  ⒝ ⛔ The minimum does NOT move: `0.0600` eV on a `0.015` mesh either side, which refutes the
    DIRECTION half of this seat's own `Ⓜ⓶` and lands in a state its enumeration did not name.
  ⒞ The curvature at it, `844.5900` per eV², agrees with BOTH earlier estimates inside `5.2` per cent.
  ⒟ ⛔ The term that lifts the instrument's minimum is the CMB and not the BAO this seat registered,
    by `14` per cent -- and the CMB is also the largest riser on the reference side, so ONE term
    carries both, with the sign reversed.
  ⒠ `Ω_m` moves in opposite directions in the two codes, as registered, while NOT being the largest
    mover in either.

⛔ AND ONE NON-IMPLICATION IS ASSERTED AS A GUARD rather than mentioned: the reference's interval is
EMPTY -- its minimum IS `Σ = 0` -- so its column is its FIRST SEGMENT and not the same construction
as the instrument's, and the two columns may not be read as one table.  A split across a zero-length
interval is `0 = 0` four times, which is why the segment is named in the arm rather than in a note.
"""
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R74 = glob.glob(os.path.join(BW, 'r7974_60_*'))[0]
R72 = glob.glob(os.path.join(BW, 'r7972_60_*'))[0]
READ, ARMS, FAILS = [], [], []
TERMS = ('cmb', 'lens', 'bao', 'tau')


def rd(path):
    READ.append(os.path.relpath(path, ROOT))
    return json.loads(io.open(path, encoding='utf-8').read())


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    ARMS.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


LO = rd(os.path.join(R74, 'locate.json'))
PU = rd(os.path.join(R74, 'pull.json'))
L72 = rd(os.path.join(R72, 'location.json'))


def main():
    print(__doc__)
    print('=' * 100)

    # ── Ⓢ  the stop, and the amendment ─────────────────────────────────────────────────────────
    print('\n  Ⓢ  THE REGISTERED STOP, WHICH FIRED, AND THE DERIVED TEST THAT REPLACED IT')
    print('  ' + '-' * 98)
    st = LO['stop']
    print('    relative: totals %.3e, pairwise %.3e;  absolute: totals %.3e, pairwise %.3e; '
          'the propagation bound %.3e'
          % (st['worst_relative_total'], st['worst_relative_pairwise_delta'],
             st['worst_absolute_total'], st['worst_absolute_pairwise_delta'],
             st['propagation_bound']))
    arm('Ⓢ⓵ ⛔ THE STOP AS REGISTERED FIRED, and the record says so rather than rewording it: it '
        'demanded `1e-6` relative on BOTH the totals and the pairwise `Δχ²` differences at the four '
        'shared landed nodes, the totals came in at `9.902e-09` and the pairwise half at '
        '`1.471e-05`',
        st['as_registered_passes'] is False and st['reported_fired'] is True
        and abs(st['worst_relative_total'] - 9.902e-09) < 5e-12
        and abs(st['worst_relative_pairwise_delta'] - 1.471e-05) < 5e-09,
        'totals %.3e, pairwise %.3e, as_registered_passes %s'
        % (st['worst_relative_total'], st['worst_relative_pairwise_delta'],
           st['as_registered_passes']))
    arm('Ⓢ⓶ AND THE CAUSE IS MEASURED, NOT ASSERTED: the worst ABSOLUTE discrepancy is `5.550e-06` '
        'in `χ²` on the totals and `7.554e-06` on the pairwise differences -- the same size, as a '
        'difference of two totals each off by at most the first must be -- so the relative '
        'threshold divided a fixed `χ²` error by a `Δχ²` of `0.513442`, and `5e-07` absolute was '
        'ten times tighter than the minimiser`s own reproducibility',
        abs(st['worst_absolute_total'] - 5.550e-06) < 5e-10
        and abs(st['worst_absolute_pairwise_delta'] - 7.554e-06) < 5e-10
        and st['worst_absolute_pairwise_delta'] <= st['propagation_bound'],
        'absolute %.3e and %.3e against the bound %.3e'
        % (st['worst_absolute_total'], st['worst_absolute_pairwise_delta'],
           st['propagation_bound']))

    # ── Ⓜ  the minimum ─────────────────────────────────────────────────────────────────────────
    print('\n  Ⓜ  THE MINIMUM ON THE ENRICHED MESH')
    print('  ' + '-' * 98)
    print('    minimum %.4f eV;  mesh %s below and %s above;  curvature %.4f per eV^2  -> sigma '
          '%.8f;  dips %s;  %d closing pass(es) in %.1f s'
          % (LO['min_node'], LO['spacing_below'], LO['spacing_above'], LO['curvature'],
             LO['sigma_from_curvature'], LO['dips'] or 'none', LO['passes'],
             LO['seconds_for_the_envelope']))
    arm('Ⓜ⓵ ⛔ THE MINIMUM DOES NOT MOVE, which refutes the DIRECTION half of this seat`s own `Ⓜ⓶`: '
        'it sits at `0.0600` eV on a mesh of `0.015` either side where the old mesh was `0.03` and '
        '`0.04`, with NO dip above it, after `4` closing passes -- so the containment half holds and '
        'the state reached is one the enumeration did not name',
        abs(LO['min_node'] - 0.0600) < 5e-5 and LO['minimum_moved'] is False
        and LO['dipped'] is False
        and abs(LO['spacing_below'] - 0.015) < 5e-5 and abs(LO['spacing_above'] - 0.015) < 5e-5
        and int(LO['passes']) == 4,
        'min %.4f eV, mesh %.3f/%.3f, dips %s'
        % (LO['min_node'], LO['spacing_below'], LO['spacing_above'], LO['dips'] or 'none'))
    arm('Ⓜ⓶ the curvature there is `844.5900` per eV² -- `σ 0.04866223` -- and it agrees with BOTH '
        'estimates of record inside `5.2` per cent: `0.9826` of `r7972`s coarse three-point '
        '`0.04952290` and `0.9480` of its FOURPI-halved Fisher `0.05133056`',
        abs(LO['curvature'] - 844.5900) < 5e-5
        and abs(LO['sigma_from_curvature'] - 0.04866223) < 5e-9
        and abs(LO['against']['ratio_to_coarse'] - 0.9826) < 5e-5
        and abs(LO['against']['ratio_to_fisher'] - 0.9480) < 5e-5,
        'sigma %.8f; ratios %.4f and %.4f'
        % (LO['sigma_from_curvature'], LO['against']['ratio_to_coarse'],
           LO['against']['ratio_to_fisher']))
    arm('Ⓜ⓷ and because it did not move, `r7972` ③`s figures STAND rather than being restated: its '
        '`LOCATION` term `+60.000000` meV and its `105.218638` meV between the two minima are '
        're-derived here on the enriched mesh and are the same numbers',
        abs(LO['r7972_figures']['location_meV'] - 60.000000) < 5e-7
        and abs(LO['r7972_figures']['minimum_separation_meV'] - 105.218638) < 5e-7
        and abs(float(L72['decomposition']['location_meV']) - 60.000000) < 5e-7
        and LO['r7972_figures']['restated'] is False,
        'location %+.6f meV, separation %.6f meV'
        % (LO['r7972_figures']['location_meV'],
           LO['r7972_figures']['minimum_separation_meV']))

    # ── Ⓤ  the pull ────────────────────────────────────────────────────────────────────────────
    print('\n  Ⓤ  THE PULL, TERM BY TERM, ON EACH CODE`S OWN INTERVAL')
    print('  ' + '-' * 98)
    ip, rp = PU['instrument']['pull'], PU['reference']['pull']
    print('    %-12s %14s %14s' % ('term', 'instrument', 'reference'))
    for k in TERMS:
        print('    %-12s %+14.8f %+14.8f' % (k, ip[k], rp[k]))
    print('    %-12s %+14.8f %+14.8f   (the profile`s drop %+.8f; the segment`s step %+.8f)'
          % ('total', PU['instrument']['pull_total'], PU['reference']['pull_total'],
             PU['instrument']['profile_drop'], PU['reference']['delta_step']))
    arm('Ⓤ⓵ the instrument`s four terms across `Σ = 0` to its own minimum are `-1.163584` CMB, '
        '`-1.021306` BAO, `+0.718706` lensing and `+0.230295` `τ`, and they sum to the profile`s own '
        'drop of `-1.235871` to `1.8e-05`',
        abs(ip['cmb'] + 1.163584) < 5e-7 and abs(ip['bao'] + 1.021306) < 5e-7
        and abs(ip['lens'] - 0.718706) < 5e-7 and abs(ip['tau'] - 0.230295) < 5e-7
        and abs(PU['instrument']['profile_drop'] + 1.235871) < 5e-7
        and abs(PU['instrument']['pull_total'] - PU['instrument']['profile_drop']) < 1e-4,
        'sum %+.8f against the drop %+.8f'
        % (PU['instrument']['pull_total'], PU['instrument']['profile_drop']))
    arm('Ⓤ⓶ ⛔ AND THE GUARD, ASSERTED AND NOT MENTIONED: the reference`s interval is EMPTY -- its '
        'minimum IS `Σ = 0` -- so its column is its FIRST SEGMENT `0 → 0.030` and NOT the same '
        'construction as the instrument`s, and the two columns may not be read as one table.  Its '
        'four terms there are `+1.332764` CMB, `+0.519451` BAO, `+0.307465` lensing and `+0.121934` '
        '`τ`, summing to its own `Δχ²` step `+2.281614` exactly',
        PU['reference']['interval_is_empty'] is True
        and abs(rp['cmb'] - 1.332764) < 5e-7 and abs(rp['bao'] - 0.519451) < 5e-7
        and abs(rp['lens'] - 0.307465) < 5e-7 and abs(rp['tau'] - 0.121934) < 5e-7
        and abs(PU['reference']['pull_total'] - 2.281614) < 5e-7
        and abs(PU['reference']['pull_total'] - PU['reference']['delta_step']) < 1e-9,
        'sum %+.8f against its step %+.8f, empty interval %s'
        % (PU['reference']['pull_total'], PU['reference']['delta_step'],
           PU['reference']['interval_is_empty']))
    arm('Ⓤ⓷ ⛭⛭ ONE TERM CARRIES BOTH, WITH THE SIGN REVERSED, AND IT REFUTES THIS SEAT`S OWN CALL: '
        'the CMB is the largest FALLER on the instrument side (`-1.163584`, where `BAO` was '
        'registered and comes `14` per cent behind at `-1.021306`) and the largest RISER on the '
        'reference side (`+1.332764`, where the CMB WAS registered).  Nothing on the reference side '
        'pulls up at all -- all four of its terms rise out of zero',
        PU['verdict']['instrument_lifts'] == 'cmb'
        and PU['verdict']['reference_holds'] == 'cmb'
        and PU['verdict']['held_instrument'] is False
        and PU['verdict']['held_reference'] is True
        and all(rp[k] > 0.0 for k in TERMS)
        and abs(abs(ip['cmb'] / ip['bao']) - 1.13931) < 5e-6,
        'instrument lifts %s, reference holds %s; CMB over BAO %.5f'
        % (PU['verdict']['instrument_lifts'], PU['verdict']['reference_holds'],
           abs(ip['cmb'] / ip['bao'])))

    # ── Ⓦ  the parameter ───────────────────────────────────────────────────────────────────────
    print('\n  Ⓦ  THE RE-MINIMISED SHIFTS, AND WHAT THE CORRELATION RECORD CAN BEAR')
    print('  ' + '-' * 98)
    sh = PU['instrument_shifts']
    rsh = PU['reference_shifts']['d']
    for k in ('H0', 'OM', 'WB', 'NS'):
        print('    %-4s offset %+10.6f steps -> physical %+12.6g' % (k, sh[k]['d_offset'],
                                                                     sh[k]['d_physical']))
    print('    the reference: Om %+12.6g, H0 %+12.6g, ombh2 %+12.6g, ns %+12.6g'
          % (rsh['Om'], rsh['H0'], rsh['ombh2'], rsh['ns']))
    arm('Ⓦ⓵ `Ω_m` moves in OPPOSITE directions in the two codes as registered -- `-0.000698` in the '
        'instrument against `+0.001317` in the reference -- and so does `H0` (`+0.016541` against '
        '`-0.131099`); ⛭ but `Ω_m` is NOT the largest mover in either, which in the instrument is '
        '`n_s` at `+0.151681` grid steps',
        PU['omega_m']['opposite_signs'] is True
        and abs(sh['OM']['d_physical'] + 0.000698) < 5e-7
        and abs(rsh['Om'] - 0.001317) < 5e-7
        and abs(sh['H0']['d_physical'] - 0.016541) < 5e-7
        and abs(rsh['H0'] + 0.131099) < 5e-7
        and PU['omega_m']['largest_offset_mover'] == 'NS'
        and abs(sh['NS']['d_offset'] - 0.151681) < 5e-7,
        'OM %+.6g against %+.6g, opposite %s; largest mover %s'
        % (sh['OM']['d_physical'], rsh['Om'], PU['omega_m']['opposite_signs'],
           PU['omega_m']['largest_offset_mover']))
    arm('Ⓦ⓶ AND THE CORRELATION-LEVEL FORM IS CONFIRMED TOO, WITH ONE CAVEAT ASSERTED BESIDE IT: '
        'the instrument`s `ρ(Σ, Ω_m)` of record is `-0.590281` and the reference`s is `+0.496315`, '
        'derived from `cc66`s `r7951` banked `7×7` in its own declared order -- opposite signs, the '
        'same way round as the profile shifts.  ⛔ The caveat: the instrument`s side is `r7924`s, '
        'which `r7972` ③ showed is PRE-REPAIR and UNHALVED, so the correlation form rests on a '
        'superseded block on one side while the profile form rests on neither.  ⌗ *A first form of '
        'the module asserted the reference`s row was not banked at all, which was false about '
        'another seat`s records and is withdrawn in the module itself*',
        abs(PU['correlation_record']['instrument_rho_sigma_om'] + 0.590281) < 5e-7
        and abs(PU['correlation_record']['reference_rho_sigma_om'] - 0.496315) < 5e-7
        and PU['correlation_record']['reference_rho_sigma_om_banked'] is True
        and PU['correlation_record']['opposite_at_correlation_level'] is True
        and PU['correlation_record']['reference_order'][0] == 'Sigma'
        and 'PRE-REPAIR' in PU['correlation_record']['caveat'],
        'instrument %+.6f (pre-repair, unhalved) against the reference`s %+.6f, opposite %s'
        % (PU['correlation_record']['instrument_rho_sigma_om'],
           PU['correlation_record']['reference_rho_sigma_om'],
           PU['correlation_record']['opposite_at_correlation_level']))

    # ── the addendum, and the probe's own internal check ───────────────────────────────────────
    ad = PU['bao_addendum']
    print('\n  ⛭  THE ADDENDUM, NOT REGISTERED -- REVERTING ONE PARAMETER AT A TIME')
    print('  ' + '-' * 98)
    for k in ('H0', 'OM', 'WB', 'NS'):
        print('    revert %-4s undoes %+12.8f of the BAO term`s own %+.8f'
              % (k, ad['revert'][k]['undoes'], ip['bao']))
    arm('⛭ THE ADDENDUM IS LABELLED NOT REGISTERED in its own record, and it carries its own '
        'internal check: reverting `n_s` changes the BAO term by EXACTLY `0.000000`, which is the '
        'right answer for a term blind to the tilt; `Ω_m` undoes `+0.145266` and `H0` `+0.113876`, '
        'about an eighth each, while `ω_b` DEEPENS the fall by `-0.401955`.  ⇒ No single parameter '
        'carries it, and reverting one at a time is not a decomposition when the four are correlated',
        ad['registered'] is False
        and abs(ad['revert']['NS']['undoes']) < 1e-12
        and abs(ad['revert']['OM']['undoes'] - 0.145266) < 5e-7
        and abs(ad['revert']['H0']['undoes'] - 0.113876) < 5e-7
        and abs(ad['revert']['WB']['undoes'] + 0.401955) < 5e-7,
        'NS %+.8f, OM %+.6f, H0 %+.6f, WB %+.6f'
        % (ad['revert']['NS']['undoes'], ad['revert']['OM']['undoes'],
           ad['revert']['H0']['undoes'], ad['revert']['WB']['undoes']))

    arm('Ⓥ⓵ AND NOT ONE CAMB SOLVE IS SPENT BY ANY PART OF THIS REVISION, nor by this receipt: the '
        'enriched profile is bank interpolation in `Σ` plus the envelope`s own minimisation inside '
        'its registered budget (`1024.3` s of `3000`), and the splits are evaluations at its own '
        'banked minimiser',
        abs(LO['seconds_for_the_envelope'] - 1024.3) < 0.05
        and LO['over_budget'] is False and float(LO['budget_s']) == 3000.0
        and LO['failed'] == [] and PU['failed'] == [],
        '%.1f s of %.0f; 0 failed gate(s) across both records'
        % (LO['seconds_for_the_envelope'], LO['budget_s']))

    print('\n' + '=' * 100)
    print('  %d arm(s), %d failed; %d record(s) read' % (len(ARMS), len(FAILS), len(READ)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    for p in sorted(set(READ)):
        print('    read: %s' % p)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
