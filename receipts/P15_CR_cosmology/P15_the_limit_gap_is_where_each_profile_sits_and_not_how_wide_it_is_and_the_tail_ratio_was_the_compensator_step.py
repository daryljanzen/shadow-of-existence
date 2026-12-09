"""P15 ⌗ r7972 (60) — THE `4.2×` BETWEEN THE TWO LIMITS IS WHERE EACH PROFILE SITS AND NOT HOW WIDE
IT IS: LOCATION AND A PHYSICAL BOUNDARY CARRY `92` PER CENT OF IT, WIDTH CARRIES `8`; AND MY OWN
TAIL RATIO WAS THE COMPENSATOR STEP.

COMPUTES: nothing physical.  This receipt imports no model, spends no CAMB solve, forms no response
and pins no parameter.  Every figure is RE-DERIVED from `r7972`'s own four committed records (and,
for one cross-revision identity, from `r7970`'s), and each numeric literal is written INLINE in its
own two-sided comparison, because a module-level name is not a literal the figure gate can see and a
one-sided inequality is not a pin.

⛭ WHY IT READS RECORDS.  Items ⓶ and ⓸ need `model6` wired in three mutually exclusive ways -- the
lensing switch and the FOURPI halving are both read at IMPORT -- so the measurement is four separate
invocations and the receipt rebuilds every reading from their records, which is what lets it run where
the suite runs it.

⛭⛭ ** WHAT IT ASSERTS, AND FOUR OF THE ARMS ARE REFUTATIONS OF THIS SEAT'S OWN CALLS. **
  ⒜ ⛔ `r7970`'s tail ratio is WITHDRAWN: at one point, the compensator STEP alone moves the tail's
    residual fraction by `61.5×`, to within `1.1` per cent of `cc66`'s disputed figure, while the
    whole-mask reading moves by `0.07` per cent.  A residual fraction of `3e-4` on a `29`-bin block
    is below the precision of the construction that produced it.
  ⒝ ⛔ The control I wrote for item ⓶ is UNREACHABLE and the receipt asserts why: three repairs moved
    the score itself after `r7924` banked its width, so that width is a pre-repair fact.
  ⒞ ⛔ Item ⓶'s own width was taken on the WRONG MODEL.  Every module that produces a crossing halves
    `amp_cmb`; no Fisher module does.  Re-taken on the halved model the instrument's width lands on
    its own profile's curvature to `3.7` per cent and on its crossing to `0.3` per cent -- so the
    `4.86×` looseness item ⓶ first reported was a cross-model comparison and is withdrawn.
  ⒟ The gap decomposes EXACTLY, to `0.000e+00` meV, into location, a physical boundary, width and
    nonlinearity -- and the enumeration I registered named only two of those four.
  ⒠ ⛔ The term split is INVERTED against my call: the CMB leads at the reference's crossing and
    lensing at the instrument's, and the instrument's BAO term is in CREDIT.

⛔ AND ONE NON-IMPLICATION IS ASSERTED AS A GUARD: the two widths being within `12` per cent does NOT
make the two limits comparable, and the two limits differing by `4.24×` does NOT make the widths
differ.  A limit is a place -- a minimum plus a rise -- and this revision's whole finding is that the
two codes' minima sit `105.2` meV apart while their rises differ by `9.2`.
"""
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R72 = glob.glob(os.path.join(BW, 'r7972_60_*'))[0]
R70 = glob.glob(os.path.join(BW, 'r7970_60_*'))[0]
READ, ARMS, FAILS = [], [], []

TAIL = 'the damping tail'
PEAKS = 'the acoustic peaks'
WHOLE = 'the whole 555 mask'
BLOCKS = (TAIL, PEAKS, WHOLE)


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


TR = rd(os.path.join(R72, 'tail_reconcile.json'))
FL = rd(os.path.join(R72, 'fisher_live.json'))
FH = rd(os.path.join(R72, 'fisher_halved.json'))
FC = rd(os.path.join(R72, 'fisher_control.json'))
LO = rd(os.path.join(R72, 'location.json'))
TM = rd(os.path.join(R72, 'terms.json'))
LV70 = rd(os.path.join(R70, 'residual.json'))

A = TR['cells']['A my point, my step']
B = TR['cells']['B my point, cc66 step']
C = TR['C cc66 point, cc66 step (read from its record)']


def main():
    print(__doc__)
    print('=' * 100)

    # ── Ⓣ  item ⓵, the tail reconciliation ─────────────────────────────────────────────────────
    print('\n  Ⓣ  ITEM ⓵ -- THE `62×` IS THE COMPENSATOR STEP, AT ONE POINT, ON ONE BLOCK')
    print('  ' + '-' * 98)
    print('    %-34s %12s %12s %12s' % ('cell', TAIL, PEAKS, WHOLE))
    for nm, cell in (('A  my point, my step', A), ('B  my point, cc66`s step', B),
                     ('C  cc66`s point and step', C)):
        print('    %-34s %12.6f %12.6f %12.6f'
              % (nm, cell[TAIL]['residual_fraction'], cell[PEAKS]['residual_fraction'],
                 cell[WHOLE]['residual_fraction']))
    arm('Ⓣ⓵ the STOP, and it is a CROSS-REVISION identity: cell `A` -- my own point and my own step '
        'through this revision`s new function -- reproduces `r7970`s own banked tail fraction to '
        'better than `1e-9` relative, so what follows compares two CONSTRUCTIONS and not two codes '
        'of mine',
        abs(A[TAIL]['residual_fraction']
            - float(LV70['rows']['%s|reference' % TAIL]['residual_fraction']))
        <= 1e-9 * abs(float(LV70['rows']['%s|reference' % TAIL]['residual_fraction'])),
        'cell A %.9f against r7970`s %.9f'
        % (A[TAIL]['residual_fraction'],
           float(LV70['rows']['%s|reference' % TAIL]['residual_fraction'])))
    arm('Ⓣ⓶ ⛔ IT IS THE CONSTRUCTION AND NOT THE POINT: at MY OWN point the compensator step alone '
        'moves the tail fraction from `0.000308` to `0.018941`, a factor of `61.495103`, which is '
        'within `1.114881` per cent of `cc66`s `0.019155` -- so the point contributes about a per '
        'cent and the step contributes the factor of sixty',
        abs(A[TAIL]['residual_fraction'] - 0.000308) < 5e-7
        and abs(B[TAIL]['residual_fraction'] - 0.018941) < 5e-7
        and abs(C[TAIL]['residual_fraction'] - 0.019155) < 5e-7
        and abs(float(TR['tail']['factor_step_moves']) - 61.495103) < 5e-7
        and abs(100.0 * float(TR['tail']['relative_to_cc66']) - 1.114881) < 5e-7
        and TR['verdict'] == 'the CONSTRUCTION',
        'A %.6f, B %.6f, C %.6f' % (A[TAIL]['residual_fraction'], B[TAIL]['residual_fraction'],
                                    C[TAIL]['residual_fraction']))
    arm('Ⓣ⓷ ⛔ AND THE `60×` HEADLINE IS WITHDRAWN, while the whole mask`s reading survives the same '
        'perturbation: the mask fraction moves from `0.065999` to `0.065952`, which is `0.071086` per '
        'cent, against the tail`s `6049.510251` per cent -- the same step, two blocks, four orders '
        'of magnitude between the sensitivities',
        abs(A[WHOLE]['residual_fraction'] - 0.065999) < 5e-7
        and abs(B[WHOLE]['residual_fraction'] - 0.065952) < 5e-7
        and abs(100.0 * abs(B[WHOLE]['residual_fraction'] - A[WHOLE]['residual_fraction'])
                / A[WHOLE]['residual_fraction'] - 0.071086) < 5e-7
        and abs(100.0 * float(TR['tail']['relative_to_mine']) - 6049.510251) < 5e-7,
        'mask %.6f -> %.6f, tail %.6f -> %.6f'
        % (A[WHOLE]['residual_fraction'], B[WHOLE]['residual_fraction'],
           A[TAIL]['residual_fraction'], B[TAIL]['residual_fraction']))
    arm('Ⓣ⓸ ⛔ and the mechanism I registered -- a worsening Gram condition -- is REFUTED, with the '
        'measured one in its place: the condition READS LOWER at the full step '
        '(`285029884.876694` against `350211961.966215`), and what does separate the cells is a '
        'direction TILT of under two parts in ten thousand (`H0` `0.999722` on the tail)',
        B[TAIL]['gram_condition'] < A[TAIL]['gram_condition']
        and abs(B[TAIL]['gram_condition'] - 285029884.876694) < 5e-6
        and abs(A[TAIL]['gram_condition'] - 350211961.966215) < 5e-6
        and abs(float(TR['direction_tilt_cosines'][TAIL]['H0']) - 0.999722) < 5e-7,
        'condition %.6f at the full step against %.6f at a thousandth'
        % (B[TAIL]['gram_condition'], A[TAIL]['gram_condition']))
    arm('Ⓣ⓹ and `cc66`s `0.76` retention is reproduced and EXONERATED: `0.755083` at my point '
        'against its `0.759185`, and IDENTICAL in cells `A` and `B` -- it does not depend on the '
        'compensator step, so it is not what moves the tail',
        abs(A[TAIL]['projection_ratio'] - 0.755083) < 5e-7
        and abs(B[TAIL]['projection_ratio'] - 0.755083) < 5e-7
        and A[TAIL]['projection_ratio'] == B[TAIL]['projection_ratio']
        and abs(C[TAIL]['projection_ratio'] - 0.759185) < 5e-7,
        'mine %.6f in both cells, cc66`s %.6f'
        % (A[TAIL]['projection_ratio'], C[TAIL]['projection_ratio']))

    # ── Ⓕ  item ⓶, the width, and the control that cannot be reached ───────────────────────────
    print('\n  Ⓕ  ITEM ⓶ -- THE WIDTH, ON TWO MODELS, AND A CONTROL THE PAPER MOVED OUT FROM UNDER')
    print('  ' + '-' * 98)
    print('    halved %.8f   unhalved %.8f   the profile`s own curvature %.8f'
          % (FH['sigma_marginalised'], FL['sigma_marginalised'],
             LO['rows']['instrument']['sigma_from_curvature']))
    arm('Ⓕ⓵ the copied construction is checked AS A COPY, against `r7924`s own file and as syntax '
        'trees so comments and docstrings are out of it: `f_at`, `hessian`, `_inv` and `widths` are '
        'all four the same code',
        FL['copy_control'] == 'f_at same, hessian same, _inv same, widths same'
        and FH['copy_control'] == FL['copy_control'],
        FL['copy_control'])
    arm('Ⓕ⓶ ⛔ AND THE CONTROL AS I WROTE IT IS UNREACHABLE, WHICH IS A FACT ABOUT THE PAPER: at '
        '`r7924`s OWN point with the operator frozen the amplitude reads `11285.458482` against its '
        'recorded `10861.115327` and the CMB chi-square `2384.297360` against `537.507111`, and the '
        'block there is NOT positive definite -- `r7926` divided out the lensing grid`s primordial '
        'factor, `r7954` repaired `model3`s units and `r7956` re-derived the point because of it, '
        'so `LIVELENS=0` restores the OPERATOR and not the units',
        abs(float(FC['departure']['amplitude_now']) - 11285.458482) < 5e-7
        and abs(float(FC['departure']['amplitude_r7924']) - 10861.115327) < 5e-7
        and abs(float(FC['departure']['chi2_cmb_now']) - 2384.297360) < 5e-7
        and abs(float(FC['departure']['chi2_cmb_r7924']) - 537.507111) < 5e-7
        and 'refused' in FC and float(FC['smallest_eigenvalue']) < 0.0,
        'amplitude moved %.4f per cent, the CMB chi-square %.4f, smallest eigenvalue %.1f'
        % (100 * float(FC['departure']['rel_amplitude']),
           100 * float(FC['departure']['rel_chi2_cmb']), float(FC['smallest_eigenvalue'])))
    arm('Ⓕ⓷ ⛔ AND ITEM ⓶`s OWN WIDTH WAS TAKEN ON THE WRONG MODEL.  On the FOURPI-halved model -- '
        'the one every crossing is read on -- the same construction gives `0.05133056` where the '
        'unhalved gives `0.01802462`, a factor of `2.847802`; the halved one lands on the profile`s '
        'own curvature `0.04952290` to `1.036501` and puts `Σmin + 1.645 σ` at `144.431251` meV '
        'against the crossing of record `144.050000` -- `0.264666` per cent',
        abs(float(FH['sigma_marginalised']) - 0.05133056) < 5e-9
        and abs(float(FL['sigma_marginalised']) - 0.01802462) < 5e-9
        and abs(float(FH['against']['ratio_to_unhalved']) - 2.847802) < 5e-7
        and abs(float(FH['against']['profile_sigma_from_curvature']) - 0.04952290) < 5e-9
        and abs(float(FH['against']['ratio_to_profile']) - 1.036501) < 5e-7
        and abs(float(FH['against']['limit_from_the_node']) - 144.431251) < 5e-7
        and abs(float(FH['against']['crossing']) - 144.050000) < 5e-7
        and abs(100.0 * float(FH['against']['rel_to_crossing']) - 0.264666) < 5e-7,
        'halved %.8f, unhalved %.8f, limit %.6f against the crossing %.6f'
        % (FH['sigma_marginalised'], FL['sigma_marginalised'],
           FH['against']['limit_from_the_node'], FH['against']['crossing']))
    arm('Ⓕ⓸ so the two codes` widths are within `12.235237` per cent of each other on the model '
        'their own crossings are read on (`0.051331` against `0.045735`) while the crossings differ '
        'by `4.239226×` -- THE GAP IS NOT A WIDTH RATIO.  ⛔ And the guard: that they are close does '
        'NOT make the limits close, because a limit is a minimum plus a rise',
        abs(100.0 * abs(float(FH['sigma_marginalised'])
                        - float(FL['reference']['sigma_marg_step']))
            / float(FL['reference']['sigma_marg_step']) - 12.235237) < 5e-7
        and abs(float(FH['against']['crossing'])
                / float(TM['crossing']['reference']) - 4.239226) < 5e-7,
        '%.6f against %.6f, crossings %.6f and %.6f'
        % (FH['sigma_marginalised'], FL['reference']['sigma_marg_step'],
           FH['against']['crossing'], TM['crossing']['reference']))

    # ── Ⓟ  item ⓷, location against width ─────────────────────────────────────────────────────
    print('\n  Ⓟ  ITEM ⓷ -- WHERE EACH PROFILE SITS, AND THE GAP DECOMPOSED')
    print('  ' + '-' * 98)
    ri, rr = LO['rows']['instrument'], LO['rows']['reference']
    dec = LO['decomposition']
    for nm, r in (('instrument', ri), ('reference', rr)):
        print('    %-11s minimum %.3f eV   curvature %10.4f   vertex %+.6f eV   crossing %8.3f meV'
              % (nm, r['min_at_eV'], r['curvature'], r['vertex_eV'], r['crossing_meV']))
    print('    location %+.2f   boundary %+.2f   width %+.2f   nonlinearity %+.2f   = gap %+.2f meV'
          % (dec['location_meV'], dec['boundary_meV'], dec['width_meV'],
             dec['nonlinearity_meV'], dec['gap_meV']))
    arm('Ⓟ⓵ neither limit is a nonlinearity: each profile crosses within `5` per cent of where its '
        'own local parabola does -- the instrument at `144.052733` meV against `139.406306`, the '
        'reference at `33.980256` against `34.381786` -- so what separates them is where each '
        'parabola SITS',
        abs(float(ri['crossing_meV']) - 144.052733) < 5e-7
        and abs(float(ri['parabola_crossing_meV']) - 139.406306) < 5e-7
        and abs(float(rr['crossing_meV']) - 33.980256) < 5e-7
        and abs(float(rr['parabola_crossing_meV']) - 34.381786) < 5e-7
        and abs(float(ri['crossing_over_parabola']) - 1.033330) < 5e-7
        and abs(float(rr['crossing_over_parabola']) - 0.988321) < 5e-7,
        'instrument %.6fx, reference %.6fx'
        % (ri['crossing_over_parabola'], rr['crossing_over_parabola']))
    arm('Ⓟ⓶ THE GAP DECOMPOSES EXACTLY, to `0.000e+00` meV: `location` `+60.000000`, the '
        'reference`s physical BOUNDARY `+41.246788`, `width` `+9.204207` and `nonlinearity` '
        '`-0.378519` sum to the `+110.072477` meV between the two crossings',
        abs(float(dec['location_meV']) - 60.000000) < 5e-7
        and abs(float(dec['boundary_meV']) - 41.246788) < 5e-7
        and abs(float(dec['width_meV']) - 9.204207) < 5e-7
        and abs(float(dec['nonlinearity_meV']) + 0.378519) < 5e-7
        and abs(float(dec['gap_meV']) - 110.072477) < 5e-7
        and float(dec['residual_meV']) == 0.0,
        'location %+.6f, boundary %+.6f, width %+.6f, nonlinearity %+.6f, gap %+.6f, residual %.1e'
        % (dec['location_meV'], dec['boundary_meV'], dec['width_meV'], dec['nonlinearity_meV'],
           dec['gap_meV'], dec['residual_meV']))
    arm('Ⓟ⓷ ⛔ and `Ⓟ⓶`s registered enumeration ⒜/⒝/⒞ NAMED ONLY TWO OF THE FOUR TERMS: `location` '
        'carries `54.509539` per cent and `width` `8.361951`, so ⒜ holds on the two I registered -- '
        'but the second largest term is the one I did not name, the reference`s minimum pinned at '
        'the physical boundary, at `37.472391` per cent',
        abs(100.0 * float(dec['location_meV']) / float(dec['gap_meV']) - 54.509539) < 5e-7
        and abs(100.0 * float(dec['width_meV']) / float(dec['gap_meV']) - 8.361951) < 5e-7
        and abs(100.0 * float(dec['boundary_meV']) / float(dec['gap_meV']) - 37.472391) < 5e-7
        and abs(float(dec['boundary_meV'])) > abs(float(dec['width_meV']))
        and abs(float(dec['location_meV'])) > abs(float(dec['boundary_meV'])),
        'location %.6f%%, boundary %.6f%%, width %.6f%%'
        % (100 * dec['location_meV'] / dec['gap_meV'],
           100 * dec['boundary_meV'] / dec['gap_meV'],
           100 * dec['width_meV'] / dec['gap_meV']))
    arm('Ⓟ⓸ the boundary, in the terms the registration demanded: the reference`s minimum node IS '
        '`Σ = 0`, its `Δχ²` rises from there with slope `+57.109376` per eV and its own parabola '
        'puts the unconstrained vertex at `-0.045219` eV -- OUTSIDE the physical region -- so '
        '`1.291204` of the `2.71` is spent before `Σ` starts and the climb costs `33.980256` meV '
        'where an interior minimum of the same curvature would have cost `65.509559`.  The '
        'instrument`s minimum is INTERIOR at `0.060` eV',
        abs(float(rr['gradient_at_lowest']) - 57.109376) < 5e-7
        and abs(float(rr['vertex_eV']) + 0.045219) < 5e-7
        and abs(float(rr['dchi2_already_spent_at_the_minimum']) - 1.291204) < 5e-7
        and abs(float(rr['interior_counterfactual_meV']) - 65.509559) < 5e-7
        and LO['boundary']['vertex_below_zero']['reference'] is True
        and LO['boundary']['vertex_below_zero']['instrument'] is False,
        'vertex %+.6f eV, slope %+.6f per eV, spent %.6f of 2.71'
        % (rr['vertex_eV'], rr['gradient_at_lowest'], rr['dchi2_already_spent_at_the_minimum']))

    # ── Ⓚ  item ⓸, the term split ──────────────────────────────────────────────────────────────
    print('\n  Ⓚ  ITEM ⓸ -- WHAT EACH CODE PAYS FOR ITS OWN LIMIT')
    print('  ' + '-' * 98)
    ti, tr = TM['rows']['instrument'], TM['rows']['reference']
    print('    %-11s %9s %10s %10s %10s %10s' % ('', 'crossing', 'CMB', 'lensing', 'BAO', 'tau'))
    for nm, t in (('instrument', ti), ('reference', tr)):
        print('    %-11s %7.2f meV %s'
              % (nm, t['crossing_meV'],
                 ' '.join('%9.2f%%' % (100 * t['share'][k])
                          for k in ('cmb', 'lens', 'bao', 'tau'))))
    arm('Ⓚ⓵ the control the shares rest on: the split is taken at the record`s OWN banked minimiser '
        'with the ruler attached as the calibrated column attaches it, the four terms sum back to '
        'the total exactly, and they reconstruct `2.710000` at both crossings -- to `2.101e-05`, '
        'which is what makes them shares OF the crossing',
        abs(float(TM['control']['worst_total_difference'])) < 1e-3
        and float(TM['control']['worst_additivity']) == 0.0
        and abs(float(ti['total']) - 2.710000) < 5e-5
        and abs(float(tr['total']) - 2.710000) < 5e-5,
        'worst total difference %.3e, instrument total %.6f, reference total %.6f'
        % (TM['control']['worst_total_difference'], ti['total'], tr['total']))
    arm('Ⓚ⓶ ⛔ REFUTED AND EXACTLY INVERTED: I registered lensing at the reference`s crossing and '
        'the CMB at the instrument`s.  The CMB leads at the REFERENCE`s (`57.511161` per cent) and '
        'lensing at the INSTRUMENT`s (`96.101841`) -- each limit is paid for by the term I assigned '
        'to the other',
        abs(100.0 * float(tr['share']['cmb']) - 57.511161) < 5e-7
        and abs(100.0 * float(ti['share']['lens']) - 96.101841) < 5e-7
        and TM['largest']['reference'] == 'cmb' and TM['largest']['instrument'] == 'lens'
        and TM['as_registered']['held_instrument'] is False
        and TM['as_registered']['held_reference'] is False,
        'reference CMB %.6f%%, instrument lensing %.6f%%'
        % (100 * tr['share']['cmb'], 100 * ti['share']['lens']))
    arm('Ⓚ⓷ and ONE SHARE IS NEGATIVE, reported and not normalised away: along the instrument`s '
        'calibrated column the BAO term FALLS by `0.954608` out to its own crossing, a share of '
        '`-35.225667` per cent, where the same term COSTS the reference `+0.625646` '
        '(`+23.086584`).  BAO PAYS the instrument to raise `Σ`, and a share set with a negative '
        'member is a BALANCE and not a decomposition into causes',
        abs(float(ti['delta']['bao']) + 0.954608) < 5e-7
        and abs(100.0 * float(ti['share']['bao']) + 35.225667) < 5e-7
        and abs(float(tr['delta']['bao']) - 0.625646) < 5e-7
        and abs(100.0 * float(tr['share']['bao']) - 23.086584) < 5e-7,
        'instrument %+.6f, reference %+.6f' % (ti['delta']['bao'], tr['delta']['bao']))

    # ── Ⓥ  the verdict, and what it leaves standing ────────────────────────────────────────────
    print('\n  Ⓥ  THE VERDICT, AND THE `105` meV IT LEAVES STANDING')
    print('  ' + '-' * 98)
    vd = TM['verdict']
    print('    the gap sits in: %s' % vd['sits_in'])
    print('    and the two codes put the minimum %.6f meV apart' % vd['minimum_separation_meV'])
    arm('Ⓥ⓵ THE VERDICT: the gap sits in item ⓷ -- `location` and the physical `BOUNDARY` carry '
        '`91.981930` per cent of the `110.072477` meV between the two limits and `width` carries '
        '`8.361951`.  ⛔ AND WHAT REMAINS UNEXPLAINED IS UPSTREAM OF ALL FOUR ITEMS: the '
        'instrument`s profile minimises at `+0.060` eV and the reference`s unconstrained parabola '
        'at `-0.045219`, `105.218638` meV apart, and nothing in ⓵-⓸ says why two fits of the same '
        'data put `Σ` in two different places',
        abs(100.0 * (float(dec['location_meV']) + float(dec['boundary_meV']))
            / float(dec['gap_meV']) - 91.981930) < 5e-7
        and abs(float(vd['minimum_separation_meV']) - 105.218638) < 5e-7
        and vd['sits_in'] == 'item 3 -- location, and a physical boundary',
        'location plus boundary %.6f per cent; the minima %.6f meV apart'
        % (100 * (dec['location_meV'] + dec['boundary_meV']) / dec['gap_meV'],
           vd['minimum_separation_meV']))
    arm('Ⓥ⓶ and not one CAMB solve is spent by any part of items ⓷ and ⓸, nor by this receipt: '
        'both profiles, both term splits and every curvature here are read off committed records',
        int(TR['camb_solves_spent_here']) == 0
        and LO['item'] == 3 and TM['item'] == 4
        and LO['failed'] == [] and TM['failed'] == [] and FL['failed'] == []
        and FH['failed'] == [] and FC['failed'] == [],
        'items 3 and 4 spend 0 solves; 0 failed gate(s) across the four records')

    print('\n' + '=' * 100)
    print('  %d arm(s), %d failed; %d record(s) read' % (len(ARMS), len(FAILS), len(READ)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    for p in sorted(set(READ)):
        print('    read: %s' % p)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
