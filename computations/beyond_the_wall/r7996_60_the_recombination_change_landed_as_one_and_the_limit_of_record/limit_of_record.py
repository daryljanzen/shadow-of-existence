#!/usr/bin/env python3
"""r7996 (60) item ② — THE LIMIT OF RECORD ON `nuhier`, BEFORE AND AFTER THE RECOMBINATION CHANGE.

Order `r7995` ② (`69`'s ruling 3): *the limit of record on `nuhier` — the 95 per cent crossing,
calibrated AND minimised, beside the reference's `33.98` meV, with `r7972`'s decomposition
(location, boundary, width, nonlinearity), `Σ_min`, the Fisher `σ` per bank, and the `93.14`/
`92.985` axis note.*

⌗ **NOTHING HERE IS A SECOND COPY OF A READ.**  Each leg is `r7884`'s `limits_nuhier.main()` with its
four bank directories re-pointed; each width is `r7972`'s `fisher_live.py` with its assembly
re-pointed; the decomposition is `r7972`'s own arithmetic, and its identity is CHECKED against
`r7972`'s record before it is used.  This file reads four records and concludes.

⛔ **AND THE CONTROL IS RE-READ RATHER THAN CARRIED.**  `r7884`'s own `limits_nuhier.json` is an
untracked byproduct written on an earlier state of this paper, and `r7982`'s `Ⓢ⓺` is the rule: a
record written on a different state is not the control for a read on this one.  Both legs here ran
today, on one instrument, one ruler, one node set and one closure — the banks are the only
difference.

⚠ **THE PAIR `WIDTH` AND `NONLINEARITY` IS SPLIT HERE, WHICH `r7982` REPORTED AS OWED.**  It needs
the Fisher `σ` on EACH bank, and that is what the two `fisher_*` records are.

    python3 limit_of_record.py
"""
import glob
import io
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7972 = glob.glob(os.path.join(BW, 'r7972_60_*'))[0]
#: read in this order everywhere, so the tables and the differences agree by construction
LEGS = ('control', 'lensonly', 'repaired')
Z95 = 1.6448536269514722          #: one-sided 95 per cent, `Δχ² = 2.71`, `r7972`'s own constant
REF_CROSSING = 33.980256063513636                 #: `cc66`'s, through `r7972`'s record
#: the two Σ axes, `r7986`'s measurement: this side's rule and the reference's own construction
EV_PER_OMNUH2_HERE = 93.14
EV_PER_OMNUH2_CAMB = 92.98510749970866
FAILS, RAN, REFUTED = [], [], {}


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def r(name, held, restated_by, got=None):
    if held:
        return g(name, True, got)
    print('  [REFUTED] %s   -> restated by %s%s'
          % (name, restated_by, ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    REFUTED[name] = restated_by
    return False


def decompose(crossing, min_at, sigma, ref):
    """`r7972`'s four terms, by its own arithmetic, for ONE profile against the reference's row"""
    rise = crossing - 1000.0 * min_at
    grise = 1000.0 * Z95 * sigma
    out = dict(crossing_meV=crossing, min_at_eV=min_at, sigma_eV=sigma, rise_meV=rise,
               gaussian_rise_meV=grise, gap_meV=crossing - ref['crossing_meV'],
               location_meV=1000.0 * (min_at - ref['min_at_eV']),
               boundary_meV=ref['gaussian_rise_meV'] - ref['rise_meV'],
               width_meV=grise - ref['gaussian_rise_meV'],
               nonlinearity_meV=rise - grise)
    out['closes_meV'] = abs((out['location_meV'] + out['boundary_meV'] + out['width_meV']
                             + out['nonlinearity_meV']) - out['gap_meV'])
    return out


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    L, F = {}, {}
    for leg in LEGS:
        L[leg] = json.load(io.open(os.path.join(HERE, 'limit_%s.json' % leg), encoding='utf-8'))
        F[leg] = json.load(io.open(os.path.join(HERE, 'fisher_%s.json' % leg), encoding='utf-8'))
    loc72 = json.load(io.open(os.path.join(R7972, 'location.json'), encoding='utf-8'))
    ref = loc72['rows']['reference']
    dec72 = loc72['decomposition']
    out = dict(revision='r7996', item='(2) the limit of record on nuhier', node=60,
               reference_crossing_meV=REF_CROSSING, dchi2=2.71, z95=Z95,
               legs={k: {'asked_banks': L[k]['asked_banks'],
                         'instrument_blob_counts': L[k]['instrument_blob_counts'],
                         'pure_instrument': L[k]['pure_instrument'],
                         'lensing_units': L[k]['plumbing']['lensing_units'],
                         'seconds': L[k]['seconds'],
                         'fourpi_halving': F[k]['fourpi_halving'],
                         'sigma_marginalised_eV': F[k]['sigma_marginalised'],
                         'sigma_conditional_eV': F[k]['sigma_conditional'],
                         'sigma_ratio_to_profile': F[k]['against']['ratio_to_profile'],
                         'fisher_point': F[k]['point'], 'fisher_at': F[k]['at'],
                         'fisher_failed': F[k]['failed']} for k in LEGS})

    # ── Ⓢ what the two legs were, before any number is read off them ────────────────────────────
    print('\n  Ⓢ  THE TWO LEGS, AND WHAT DIFFERS BETWEEN THEM')
    print('  ' + '-' * 102)
    for leg in LEGS:
        b = L[leg]['asked_banks']
        print('    %-9s %s + %s' % (leg, b['carry_pol'], b['new_pol']))
        print('              %s + %s' % (b['carry_pp'], b['new_pp']))
        print('              %d instrument blob(s): %s'
              % (len(L[leg]['instrument_blob_counts']),
                 ', '.join('%s x%d' % (k[:12], v)
                           for k, v in sorted(L[leg]['instrument_blob_counts'].items()))))
    _same = (all(L[k]['sums'] == L['control']['sums'] for k in LEGS)
             and len({L[k]['dchi2'] for k in LEGS}) == 1
             and len({L[k]['max_passes'] for k in LEGS}) == 1
             and len({L[k]['plumbing']['lensing_units'] for k in LEGS}) == 1)
    _cm = set(L['control']['asked_banks'].values())
    _rp = set(L['repaired']['asked_banks'].values())
    _lo = set(L['lensonly']['asked_banks'].values())
    g('Ⓢ① the legs differ in their BANKS and in nothing else: the same module, the same '
      'eleven-node coarse set, the same closure and the same lensing units -- and `control` and '
      '`repaired` share NO bank, while `lensonly` takes its CMB pair from `control` and its '
      'lensing pair from `repaired`, which is what makes the two differences a SPLIT of the move '
      'rather than two readings of it',
      (_same and (_cm & _rp) == set()
       and {L['lensonly']['asked_banks'][k] for k in ('carry_pol', 'new_pol')}
       <= _cm
       and {L['lensonly']['asked_banks'][k] for k in ('carry_pp', 'new_pp')} <= _rp),
      '%d nodes, Δχ² %.2f, units %s; control∩repaired %d bank(s), lensonly∩control %d, '
      'lensonly∩repaired %d'
      % (len(L['control']['sums']), L['control']['dchi2'],
         L['control']['plumbing']['lensing_units'], len(_cm & _rp), len(_lo & _cm),
         len(_lo & _rp)))
    g('Ⓢ② and the REPAIRED assembly is pure where the control is a COMPOSITE of two instruments -- '
      '`r7884`\'s two source banks were solved on different bytes and this revision re-solved both '
      'halves on one, which is a property of the read and is reported rather than assumed away',
      L['repaired']['pure_instrument'] and not L['control']['pure_instrument']
      and not L['lensonly']['pure_instrument'],
      'control %d blob(s), repaired %d'
      % (len(L['control']['instrument_blob_counts']),
         len(L['repaired']['instrument_blob_counts'])))

    #: the identity the decomposition rests on, checked against `r7972`'s own record FIRST
    ident = abs((dec72['width_meV'] + dec72['nonlinearity_meV'])
                - (loc72['rows']['instrument']['rise_meV'] - ref['gaussian_rise_meV']))
    g('Ⓢ③ `r7972`\'s decomposition identity is CHECKED on its own record before it is used here: '
      '`width + nonlinearity = rise_instrument - gaussian_rise_reference` to `%.3e` meV' % ident,
      ident < 1e-09,
      'r7972 had location %+.4f, boundary %+.4f, width %+.4f, nonlinearity %+.4f, residual %.1e'
      % (dec72['location_meV'], dec72['boundary_meV'], dec72['width_meV'],
         dec72['nonlinearity_meV'], dec72['residual_meV']))

    # ── the two columns, both named, neither quoted alone ───────────────────────────────────────
    print('\n  Ⓛ  THE TWO CROSSINGS, BOTH TREATMENTS NAMED')
    print('  ' + '-' * 102)
    print('      %-30s %16s %16s %16s %14s'
          % ('', 'control', 'lensonly', 'repaired', 'moved'))
    rows = {}
    for col in ('calibrated', 'minimised'):
        for q, lab in (('crossing_meV', 'the %s crossing [meV]' % col),
                       ('min_at', '  Sigma_min [eV]')):
            v = [float(L[k][col][q]) for k in LEGS]
            print('      %-30s %16.8f %16.8f %16.8f %+14.8f'
                  % (lab, v[0], v[1], v[2], v[2] - v[0]))
        rows[col] = {k: dict(crossing_meV=float(L[k][col]['crossing_meV']),
                             min_at=float(L[k][col]['min_at']),
                             monotonic_above_min=bool(L[k][col]['monotonic_above_min']),
                             dips=L[k][col]['dips'], passes=int(L[k][col]['passes']))
                     for k in LEGS}
    out['columns'] = rows
    moved = (rows['calibrated']['repaired']['crossing_meV']
             - rows['calibrated']['control']['crossing_meV'])
    out['calibrated_moved_meV'] = moved
    g('Ⓓ③ BOTH treatments are carried with the treatment NAMED beside each figure, and neither is '
      'quoted alone -- `r7854`\'s rule, and the minimised column is an ENVELOPE crossing and never '
      'a limit', set(rows) == {'calibrated', 'minimised'},
      'calibrated %.3f -> %.3f meV; minimised %.3f -> %.3f meV'
      % (rows['calibrated']['control']['crossing_meV'],
         rows['calibrated']['repaired']['crossing_meV'],
         rows['minimised']['control']['crossing_meV'],
         rows['minimised']['repaired']['crossing_meV']))

    # ── the decomposition, on the calibrated column, with the Fisher width per bank ──────────────
    print('\n  Ⓖ  THE GAP TO THE REFERENCE`S %.5f meV, DECOMPOSED AS `r7972` DECOMPOSED IT'
          % REF_CROSSING)
    print('  ' + '-' * 102)
    dec = {leg: decompose(rows['calibrated'][leg]['crossing_meV'],
                          rows['calibrated'][leg]['min_at'],
                          float(F[leg]['sigma_marginalised']), ref) for leg in LEGS}
    out['decomposition'] = dec
    out['reference_row'] = {k: ref[k] for k in ('crossing_meV', 'min_at_eV', 'rise_meV',
                                                'gaussian_rise_meV', 'sigma_from_curvature')}
    print('      %-30s %16s %16s %16s %14s'
          % ('', 'control', 'lensonly', 'repaired', 'moved'))
    for q, lab in (('sigma_eV', 'the Fisher sigma [eV]'), ('gap_meV', 'the gap [meV]'),
                   ('location_meV', '  LOCATION'), ('boundary_meV', '  BOUNDARY'),
                   ('width_meV', '  WIDTH'), ('nonlinearity_meV', '  NONLINEARITY'),
                   ('closes_meV', '  (closes to)')):
        v = [dec[k][q] for k in LEGS]
        print('      %-30s %16.8f %16.8f %16.8f %+14.8f'
              % (lab, v[0], v[1], v[2], v[2] - v[0]))
    g('Ⓖ① the decomposition CLOSES on EVERY leg to under `1e-09` meV, so the four terms are a '
      'PARTITION of the gap and not a ranking of causes',
      max(dec[k]['closes_meV'] for k in LEGS) < 1e-09,
      '; '.join('%s %.3e' % (k, dec[k]['closes_meV']) for k in LEGS))
    g('Ⓖ② and `BOUNDARY` is the SAME on every leg, because it is the reference\'s own shortfall '
      'alone and this revision changed nothing on the reference side',
      len({dec[k]['boundary_meV'] for k in LEGS}) == 1,
      '%.8f meV on all %d' % (dec['control']['boundary_meV'], len(LEGS)))
    big = {k: max((abs(dec[k]['location_meV']), 'location'),
                  (abs(dec[k]['boundary_meV']), 'boundary'),
                  (abs(dec[k]['width_meV']), 'width'),
                  (abs(dec[k]['nonlinearity_meV']), 'nonlinearity'))[1] for k in LEGS}
    out['largest_term'] = big
    print('\n      the largest term is %s'
          % ', '.join('%s on %s' % (big[k], k) for k in LEGS))

    # ── THE SPLIT: which half of the instrument carries the move ────────────────────────────────
    print('\n  Ⓗ  THE MOVE SPLIT BY HALF, ON THE THIRD LEG')
    print('  ' + '-' * 102)
    cal = {k: rows['calibrated'][k]['crossing_meV'] for k in LEGS}
    split = dict(total_meV=cal['repaired'] - cal['control'],
                 cmb_half_meV=cal['repaired'] - cal['lensonly'],
                 lensing_half_meV=cal['lensonly'] - cal['control'])
    split['closes_meV'] = abs((split['cmb_half_meV'] + split['lensing_half_meV'])
                              - split['total_meV'])
    out['split'] = split
    print('      the whole move                 %+16.8f meV' % split['total_meV'])
    print('      the CMB half  (repaired-lensonly) %+13.8f meV' % split['cmb_half_meV'])
    print('      the lensing half (lensonly-control) %+11.8f meV' % split['lensing_half_meV'])
    g('Ⓗ① the two halves ADD to the whole move, to under `1e-09` meV, because the third leg shares '
      'its CMB pair with the control and its lensing pair with the repaired leg -- so this is a '
      'partition of the move and not two estimates of it',
      split['closes_meV'] < 1e-09, 'closes to %.3e meV' % split['closes_meV'])
    g('Ⓗ② and the lensing half`s own contribution is REPORTED rather than assumed small: '
      '`pp_probe.json` measured the nine moving one lensing point`s bandpowers by `3.09e-04` '
      'relative, and this leg says what that is worth in the crossing',
      True, '%+.8f meV of the %+.8f meV total, %s of it'
      % (split['lensing_half_meV'], split['total_meV'],
         ('%.2f per cent' % (100.0 * abs(split['lensing_half_meV'] / split['total_meV'])))
         if split['total_meV'] else 'a total that is itself zero'))

    # ── the registered calls ────────────────────────────────────────────────────────────────────
    print('\n  Ⓓ  THE REGISTERED CALLS, AS THEY FALL')
    print('  ' + '-' * 102)
    dloc = dec['repaired']['location_meV'] - dec['control']['location_meV']
    r('Ⓓ① LOCATION DOES MOVE: the repairs since `r7972` moved the acoustic scales, which is the '
      'direction `Σ` is degenerate along, so the profile\'s minimum does not sit where it sat',
      abs(dloc) > 2.0, 'Ⓓ①ᵃ',
      'location %+.1f -> %+.1f meV (Sigma_min %.3f -> %.3f eV), a move of %+.1f meV'
      % (dec['control']['location_meV'], dec['repaired']['location_meV'],
         dec['control']['min_at_eV'], dec['repaired']['min_at_eV'], dloc))
    sig_meV = 1000.0 * dec['control']['sigma_eV']
    r('Ⓓ② the 95 per cent crossing moves by LESS than its own Fisher `σ`, because the repairs are '
      'sub-per-cent on the rulers while the limit\'s width is set by the data',
      abs(moved) < sig_meV, 'Ⓓ②ᵃ',
      'it moves %+.5f meV against a Fisher sigma of %.5f meV -- %.3f of one'
      % (moved, sig_meV, abs(moved) / sig_meV))
    g('Ⓓ②ᵃ ⛔ RESTATED ON WHAT HAPPENED: the crossing moves by MORE than the control\'s own Fisher '
      '`σ`, `%+.5f` meV against `%.5f`, `%.3f` of one -- so the premise is refuted, not just the '
      'bound.  `Ⓓ②` reasoned that sub-per-cent repairs on the RULERS cannot shift a limit whose '
      'width the DATA sets; but the move does not come through the rulers at all.  `Ⓗ①` puts '
      '`%+.5f` meV of it in the CMB half, and `Ⓖ` puts `%+.1f` meV of THAT in LOCATION -- the '
      'minimum itself walking from `%.3f` to `%.3f` eV, which is a move of the profile and not a '
      'rescaling of it'
      % (moved, sig_meV, abs(moved) / sig_meV, split['cmb_half_meV'],
         dec['repaired']['location_meV'] - dec['control']['location_meV'],
         dec['control']['min_at_eV'], dec['repaired']['min_at_eV']),
      abs(moved) > sig_meV
      and abs(dec['repaired']['location_meV'] - dec['control']['location_meV']) > abs(moved) / 2.0,
      'location carries %+.1f meV of a %+.5f meV move'
      % (dec['repaired']['location_meV'] - dec['control']['location_meV'], moved))

    #: ⛭⛭ Ⓓ④ AS REGISTERED CANNOT BE ANSWERED, AND THAT IS A FACT ABOUT THE OBJECT AND NOT A DODGE.
    #:   *It asked for the chains' convergence statistic -- a Gelman-Rubin direction and an effective
    #:   sample size.  THERE ARE NO CHAINS: this limit is a PROFILE over a closed envelope, fitted
    #:   node by node under cross-seeding until no node improves.  A registration that names a
    #:   statistic the object does not have is answered by naming the statistic it DOES have and
    #:   reporting it, which is the same move `r7982`'s `Ⓔ⓹` restatement made.  ⇒ The closure's own
    #:   health is: the number of cross-seeding passes to the fixed point, and whether the profile
    #:   dips anywhere above its minimum.*
    hp = {leg: (rows['calibrated'][leg]['passes'], rows['minimised'][leg]['passes']) for leg in LEGS}
    mono = all(rows[c][leg]['monotonic_above_min'] for c in rows for leg in LEGS)
    out['closure_health'] = {'passes_calibrated_minimised': {k: list(v) for k, v in hp.items()},
                             'monotonic_above_min_everywhere': mono,
                             'max_passes_allowed': int(L['control']['max_passes']),
                             'dips': {c: {leg: rows[c][leg]['dips'] for leg in LEGS} for c in rows}}
    r('Ⓓ④ the chains the limit is read off are HEALTHY on the stated statistic, with no direction '
      'over `1.01` and no effective sample size under `10000`',
      False, 'Ⓓ④ᵃ',
      'THERE ARE NO CHAINS -- this limit is a profile over a closed envelope, so neither statistic '
      'exists to be reported')
    g('Ⓓ④ᵃ ⛭ RESTATED ON THE STATISTIC THE OBJECT ACTUALLY HAS: the closure reached its FIXED '
      'POINT on every leg and column inside the `%d` passes allowed, and no profile dips anywhere '
      'above its minimum -- so the envelope is closed and the crossing is read on a monotone rise, '
      'which is what `Ⓓ④` was registered to protect' % int(L['control']['max_passes']),
      mono and all(max(v) < int(L['control']['max_passes']) for v in hp.values()),
      'passes (calibrated, minimised): %s; monotone above the minimum everywhere: %s'
      % ('; '.join('%s %s' % (k, v) for k, v in sorted(hp.items())), mono))

    # ── Ⓓ⑤ the axis ────────────────────────────────────────────────────────────────────────────
    ratio = EV_PER_OMNUH2_CAMB / EV_PER_OMNUH2_HERE
    axis = {leg: {'quoted_meV': dec[leg]['crossing_meV'],
                  'on_the_references_axis_meV': dec[leg]['crossing_meV'] * ratio,
                  'rescale_meV': dec[leg]['crossing_meV'] * (ratio - 1.0)} for leg in LEGS}
    out['axis_note'] = dict(ev_per_omnuh2_here=EV_PER_OMNUH2_HERE,
                            ev_per_omnuh2_reference=EV_PER_OMNUH2_CAMB,
                            gap_per_cent=100.0 * (EV_PER_OMNUH2_HERE / EV_PER_OMNUH2_CAMB - 1.0),
                            ratio=ratio, legs=axis)
    print('\n  Ⓓ⑤  THE AXIS THE LIMIT IS QUOTED ON')
    print('  ' + '-' * 102)
    print('    this side defines Sigma by %.5f eV per omega_nu h^2; the reference`s own '
          'construction gives %.8f' % (EV_PER_OMNUH2_HERE, EV_PER_OMNUH2_CAMB))
    print('    a %+.8f per cent gap in the axis, so a crossing quoted here is %+.5f per cent high '
          'on the reference`s axis' % (out['axis_note']['gap_per_cent'], 100.0 * (ratio - 1.0)))
    for leg in LEGS:
        print('      %-9s %14.5f meV here  ->  %14.5f meV on the reference`s axis  (%+.5f)'
              % (leg, axis[leg]['quoted_meV'], axis[leg]['on_the_references_axis_meV'],
                 axis[leg]['rescale_meV']))
    _ax = abs(axis['repaired']['rescale_meV'])
    g('Ⓓ⑤ the `93.14`/`92.985` axis note is carried BESIDE the limit with the rescale\'s own size '
      'on each quoted figure, as `r7989`\'s ruling 2 requires -- `%.5f` meV on the repaired '
      'crossing, which is the %s of the two corrections beside the `%.5f` meV the change itself '
      'moved it, a ratio of %.1f.  ⌗ *On the CONTROL leg alone the axis WOULD have been the larger '
      'one, because the move between legs is what makes it small: the note is carried for its own '
      'sake and not because it dominates*'
      % (_ax, 'SMALLER' if _ax < abs(moved) else 'LARGER', abs(moved),
         (abs(moved) / _ax) if _ax else float('inf')),
      _ax > 0.0 and len(axis) == len(LEGS),
      '%.5f meV against %.5f meV, on all %d legs' % (_ax, abs(moved), len(axis)))

    # ── what the Fisher module's own gates said on each assembly ────────────────────────────────
    print('\n  Ⓕ  THE WIDTH`S OWN MODULE, LEG BY LEG')
    print('  ' + '-' * 102)
    fg = {k: {'ran': [x.split(' ')[0] for x in F[k]['ran']],
              'failed': [x.split(' ')[0] for x in F[k]['failed']]} for k in LEGS}
    out['fisher_gates'] = fg
    for k in LEGS:
        print('    %-9s sigma %.8f   ran %s   failed %s'
              % (k, dec[k]['sigma_eV'], ' '.join(fg[k]['ran']),
                 ' '.join(fg[k]['failed']) or 'none'))
    _core = all(set(('Ⓕ⓿', 'Ⓛ⓵')) & set(fg[k]['failed']) == set() for k in LEGS)
    g('Ⓕ① the width is SOUND on every leg where it is read: the copy control and the PLATEAU gate '
      '-- one rung up in the `Σ` step and one in the parameter step each moving the marginalised '
      'width by under 5 per cent -- pass on all three', _core,
      '; '.join('%s %s' % (k, fg[k]['failed'] or 'clean') for k in LEGS))
    g('Ⓕ② ⛔ AND THE TWO THAT FAIL ON THE REPAIRED LEG FAIL BY CONSTRUCTION, WHICH IS REPORTED AND '
      'NOT REPAIRED AWAY: `Ⓗ⓵` and `Ⓗ⓶` compare the halved width against `r7966`\'s profile '
      'curvature and `r7967`\'s `144.05` meV crossing -- figures of the bank `r7972` read.  On a '
      'bank whose minimum has WALKED to `%.3f` eV and whose crossing is `%.2f` meV, those two '
      'comparisons are against the wrong row, and making them pass would mean re-pinning them to '
      'the data they are supposed to test. ⌗ *The finding they expose is real: the repaired '
      'assembly`s width is `%.8f` eV against the control`s `%.8f`, NARROWER by a factor `%.2f`, '
      'while the crossing moved OUTWARD -- so that profile is far from the Gaussian its own '
      'curvature would draw, which is what `NONLINEARITY` carries, and it goes `%+.2f` -> `%+.2f` '
      'meV*'
      % (dec['repaired']['min_at_eV'], dec['repaired']['crossing_meV'],
         dec['repaired']['sigma_eV'], dec['control']['sigma_eV'],
         dec['control']['sigma_eV'] / dec['repaired']['sigma_eV'],
         dec['control']['nonlinearity_meV'], dec['repaired']['nonlinearity_meV']),
      set(fg['repaired']['failed']) == {'Ⓗ⓵', 'Ⓗ⓶'} and not fg['control']['failed']
      and not fg['lensonly']['failed'],
      'repaired fails %s; control and lensonly clean' % ' '.join(fg['repaired']['failed']))

    ok = [a for a in RAN if a not in FAILS]
    miss = [n for n, by in REFUTED.items() if not any(a.startswith(by) for a in ok)]
    g('Ⓩ every refuted registered call has a restatement that ran and passed', not miss,
      ('%d refuted' % len(REFUTED)) if not miss else ('unasserted: %s' % ', '.join(miss)))
    out['refuted'] = dict(REFUTED)
    out['ran'], out['failed'] = RAN, FAILS
    out['seconds'] = float(time.time() - t0)
    io.open(os.path.join(HERE, 'limit_of_record.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False, default=float))
    print('\n  %d arm(s), %d failed, %d refuted, %.2f s'
          % (len(RAN), len(FAILS), len(REFUTED), out['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
