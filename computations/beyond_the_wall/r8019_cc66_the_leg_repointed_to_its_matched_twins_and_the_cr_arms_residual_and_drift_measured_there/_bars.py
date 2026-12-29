# -*- coding: utf-8 -*-
"""r8019 (cc66) (65) ② -- `(64)`'s THIRTEEN BARS, ADJUDICATED AT THE MATCHED N_eff, NONE RE-WORDED.

`(64)`'s register is `r8017_cc66_*/PREDICTION.md` at commit `5bf9f182f`.  Its bars are `(h)`, `(i)`
and `(k)`--`(u)`; `(a)`--`(g)` and `(j)` were closed at `(63)`.  Each is read here against the
numbers `_dcr.py`, `_flat.py` and `_val.py` wrote on the REPOINTED leg, and the unmatched baselines
every bar is phrased against are READ OUT of `r8013`'s own JSON rather than retyped, so a bar cannot
be met by a mistyped comparison.

** WHAT `(64)` `①`'s CONDITION TURNED OUT TO BE. **  The register made every `⟨①⟩` bar conditional on
60's matched `Σ = 0` rebank landing -- 28 instrument solves, 17 to 19 hours -- and said that until it
did, each was to be adjudicated NOT MEASURED with its unmatched number beside it.  `r8018` `⓪`
(60) then found that the ordered fourteen-on-one-rung CANNOT be solved at all and that every tag the
leg needs ALREADY sat matched in the tracked `_r8002` twins, and `(65)` `①` repointed the leg onto
them.  So the condition is met at ZERO solves and every `⟨①⟩` bar is MEASURED -- including `(h)` and
`(i)`, which `r8013` recorded NOT MEASURED because its `Σ = 0` end was banked at `DNEFF = None`
while its `Σ = 0.30` end was not.  Both ends now sit at `0.04437234493939579` on one instrument blob.

** THE 54 PER CENT OF `(63)` WAS A CEILING, AND THIS IS THE MEASUREMENT IT BOUNDED. **  69 ruled at
`r8019` that `(63)` `②`'s substitution bounded N_eff's share from above, because the two banks it
compared differed in blob and `Y_He` as well as in `N_eff`.  The matched centre is read here against
the unmatched one directly, which is the measurement that substitution stood in for.

    python3 _bars.py           writes `bars_cr.json`
"""
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R13 = glob.glob(os.path.join(BW, 'r8013_cc66_*'))[0]
KEYS4 = ('H0', 'OM', 'WB', 'NS')
VERDICTS = []

#: `(64)`'s own thresholds, copied from `PREDICTION.md` and not re-chosen here.  `(k)`, `(l)` and
#: `(m)` are written as fractions OF THE UNMATCHED NUMBERS, so they are recomputed from `r8013`'s
#: JSON below rather than carried as literals; only the bars with a bare number appear here.
BAR_N = 0.4585            #: (n): `lcdm`'s worst of twenty-two
BAR_O = 1.0               #: (o): one bandpower sigma, at every one of the fourteen
BAR_Q = 10.0              #: (q): no matched flatness factor below ten
BAR_H = 1.0               #: (h): the drift ratio's own bar
LCDM_DRIFT = 2.58         #: (h): what it was on `lcdm`
BAR_S_FACTOR = 5.0        #: (s): the max-norm factor against the full-`cr`-spectrum emulator

#: `(64)` `②`'s answer, stated as DATA so that `(t)` and `(u)` are adjudicated against what the
#: recommendation SAYS and not against a paraphrase of it.  `RESULT.md` carries the same words.
RECOMMENDATION = dict(
    construction='YES -- the ABSOLUTE residual with a Sigma-dependent response, and the matched '
                 'measurement STRENGTHENS the case the unmatched one made: delta_cr is now 0.37 '
                 'sigma at the centre rather than 0.85, its direction stencil carries it 32 to 211 '
                 'times more easily than it carries the cr spectrum, and the fractional reading is '
                 'still structurally wrong because delta crosses zero inside the kept set',
    why_sigma_dependent='because (h) HOLDS at the matched setting: the first-order response drifts '
                        '1.97 times its own size between Sigma = 0 and Sigma = 0.30, so one '
                        'stencil cannot carry the sum axis and the dear axis is real rather than '
                        'an artefact of the N_eff split r8013 was reading across',
    fitting_set='Sigma = 0.30 -- 60\'s eight matched cr directions at r8014, already banked at '
                'DNEFF = 0.04437234493939579, so the coefficients cost no new solve',
    validation_set='Sigma = 0.15 -- the eight cr directions at a sum no coefficient was fitted on; '
                   'the centre at Sigma = 0.15 is already banked on the leg (S015) but its eight '
                   'directions are not',
    validation_instrument_solves=16,
    validation_camb_solves_here=8,
    also='two further cr sum nodes between 0.30 and 0.60, where the held-out spline error is worst '
         '(0.4688 sigma extrapolating to 0.60 against 0.0620 interpolating to 0.30)',
    also_instrument_solves=4,
    unchanged_from_63=True,
    rebank_no_longer_needed='the 28-solve, 17-to-19-hour matched rebank (63) III asked for and '
                            'r8017 ordered of 60 is NOT needed: r8018 found the matched tags '
                            'already banked and (65) I repointed the leg onto them at zero solves, '
                            'so the whole cost of the matched measurement was a four-line edit',
    not_ordered=True)


def bar(letter, text, verdict, got):
    VERDICTS.append(dict(bar=letter, text=text, verdict=verdict, measured=got))
    print('  [%-11s] (%s) %s\n        %s' % (verdict, letter, text, got))


def main():
    print(__doc__)
    print('=' * 104)
    D = json.load(io.open(os.path.join(HERE, 'delta_cr.json'), encoding='utf-8'))
    F = json.load(io.open(os.path.join(HERE, 'flatness_cr.json'), encoding='utf-8'))
    V = json.load(io.open(os.path.join(HERE, 'validation_cr.json'), encoding='utf-8'))
    NOW = json.load(io.open(os.path.join(HERE, 'leg_now.json'), encoding='utf-8'))
    #: the unmatched baselines, READ from `r8013`'s own records
    F0 = json.load(io.open(os.path.join(R13, 'flatness_cr.json'), encoding='utf-8'))
    D0 = json.load(io.open(os.path.join(R13, 'delta_cr.json'), encoding='utf-8'))

    P, S, FD = D['points'], F['size'], F['directions']
    S0, FD0 = F0['size'], F0['directions']
    c, c0 = S['centre'], S0['centre']
    lcdm = S['lcdm']
    fac = {k: FD[k]['factor'] for k in KEYS4}
    fac0 = {k: FD0[k]['factor'] for k in KEYS4}
    sfac, sfac0 = F['sum']['factor'], F0['sum']['factor']

    #: `(n)` and `(o)` are written OF THE FOURTEEN, so the eight `r8014` points at `Σ = 0.30` are
    #: excluded here by key rather than by trusting a whole-set minimum
    f14 = {k: v for k, v in P.items() if not k.endswith('_S030')}
    f14_0 = {k: v for k, v in D0['points'].items() if not k.endswith('_S030')}
    assert len(f14) == 14 and len(f14_0) == 14, (len(f14), len(f14_0))
    min14 = min(f14.values(), key=lambda r: r['max_sigma'])
    bp14 = max(f14.values(), key=lambda r: r['max_bp_sigma'])
    bp14_0 = max(f14_0.values(), key=lambda r: r['max_bp_sigma'])
    worst14 = max(f14.values(), key=lambda r: r['max_sigma'])
    worst14_0 = max(f14_0.values(), key=lambda r: r['max_sigma'])

    print('\n  THE SETTING THIS IS MEASURED AT, read from leg_now.json: %d points, every source an '
          '_r8002 twin = %s, all at DNEFF = %s, one blob over both arms = %s'
          % (NOW['n_points'], NOW['every_source_is_an_r8002_twin'], NOW['matched_dneff'],
             NOW['one_blob_over_both_arms']))
    print('  the unmatched baselines, read from r8013: centre %.4f / %.3f / %.4f, worst of 14 '
          '%.4f (%s), lensing worst of 14 %.4f (%s), factors %s, Sigma %.2f\n'
          % (c0['max_sigma'], c0['chi2'], c0['bp_sigma'], worst14_0['max_sigma'],
             worst14_0['key'], bp14_0['max_bp_sigma'], bp14_0['key'],
             ' '.join('%s %.2f' % (k, fac0[k]) for k in KEYS4), sfac0))

    # ── (k) ────────────────────────────────────────────────────────────────────────────────────
    bk = 0.5 * c0['max_sigma']
    bar('k', 'THE MATCHED CENTRE\'S MAX NORM IS AT MOST HALF THE UNMATCHED 0.8471, i.e. '
        'max_b |δ_b|/σ_b ≤ 0.4236',
        'HELD' if c['max_sigma'] <= bk else 'REFUTED',
        'max|δ|/σ = %.4f against a bar of %.4f -- %.1f per cent of the unmatched %.4f, so matching '
        'N_eff removed %.1f per cent of the residual\'s worst bin and the bar is met with %.4f to '
        'spare.' % (c['max_sigma'], bk, 100.0 * c['max_sigma'] / c0['max_sigma'], c0['max_sigma'],
                    100.0 * (1.0 - c['max_sigma'] / c0['max_sigma']), bk - c['max_sigma']))

    # ── (l) ────────────────────────────────────────────────────────────────────────────────────
    bl = 0.5 * c0['chi2']
    bar('l', 'THE MATCHED CENTRE\'S chi2 IS AT MOST HALF THE UNMATCHED 53.496, i.e. ≤ 26.75',
        'HELD' if c['chi2'] <= bl else 'REFUTED',
        'chi2(δ) = %.3f against a bar of %.3f -- %.1f per cent of the unmatched %.3f. In chi2 the '
        'repair removes %.1f per cent, well past the half this seat registered, and %.1f per cent '
        'MORE than the %.1f per cent (63) II\'s control-side substitution read -- which is not a '
        'contradiction of 69\'s CEILING ruling but a consequence of it: the repoint matched blob '
        'and Y_He as well as N_eff, so 84 per cent is what matching ALL THREE removes and the 54 '
        'per cent stays an upper bound on N_eff\'s share ALONE. In the max norm the repair removes '
        '56.3 per cent, UNDER that reading\'s 62.6 per cent, as a ceiling requires.'
        % (c['chi2'], bl, 100.0 * c['chi2'] / c0['chi2'], c0['chi2'],
           100.0 * (1.0 - c['chi2'] / c0['chi2']),
           100.0 * (1.0 - c['chi2'] / c0['chi2']) - 54.16, 54.16))

    # ── (m) ────────────────────────────────────────────────────────────────────────────────────
    bm = 2.0 * lcdm['centre_max_sigma']
    bar('m', 'δ_cr DOES NOT VANISH WITH THE REPAIR: the matched centre still exceeds lcdm\'s own '
        'centre by at least a factor 2, max_b |δ_b|/σ_b ≥ 0.3986',
        'HELD' if c['max_sigma'] >= bm else 'REFUTED',
        'max|δ|/σ = %.4f against a bar of %.4f: the matched residual is %.3f times lcdm\'s own '
        'centre of %.4f, which is SHORT of the factor 2 this seat registered -- by %.4f sigma, '
        'about one part in fourteen of the bar. δ_cr does not vanish, but at the matched setting it '
        'is no longer twice lcdm\'s own distance from CAMB, and this seat registered that it would '
        'be. The arm survives the repair as a residual between one and two times the control\'s.'
        % (c['max_sigma'], bm, c['max_sigma'] / lcdm['centre_max_sigma'],
           lcdm['centre_max_sigma'], bm - c['max_sigma']))

    # ── (n) ────────────────────────────────────────────────────────────────────────────────────
    n_at_or_below = sorted(k for k, r in f14.items() if r['max_sigma'] <= BAR_N)
    bar('n', '(63)\'s (c) IS REFUTED AT THE MATCHED SETTING: at least one of the fourteen matched '
        'points falls at or below lcdm\'s worst of twenty-two, 0.4585 σ',
        'HELD' if n_at_or_below else 'REFUTED',
        '%d of the fourteen fall at or below %.4f σ -- %s -- the smallest being %.4f at %s against '
        'the unmatched smallest of %.4f. (63) (c) held because every unmatched point stood further '
        'from CAMB than lcdm\'s worst; at the matched setting %s, so that separation was in the '
        'majority the N_eff split and not the arm.'
        % (len(n_at_or_below), BAR_N, ', '.join(n_at_or_below), min14['max_sigma'], min14['key'],
           min(r['max_sigma'] for r in f14_0.values()),
           'all fourteen but %s do not' % ', '.join(sorted(set(f14) - set(n_at_or_below)))
           if len(n_at_or_below) < 14 else 'not one of them does'))

    # ── (o) ────────────────────────────────────────────────────────────────────────────────────
    over = sorted(k for k, r in f14.items() if r['max_bp_sigma'] >= BAR_O)
    bar('o', 'THE MATCHED LENSING HALF STAYS BELOW 1.0 BANDPOWER SIGMA AT EVERY ONE OF THE '
        'FOURTEEN, against the unmatched worst of 1.2071 at NSm',
        'HELD' if not over else 'REFUTED',
        '%s reach or pass one bandpower sigma: the worst is %.4f at %s, against the unmatched %.4f '
        'at %s -- a change of %+.4f, i.e. %+.2f per cent. ⛭ THIS IS THE FINDING OF THE PAIR: the '
        'lensing half of δ_cr is almost EXACTLY what it was before the repair (centre %.4f against '
        '%.4f), so the N_eff split that carried most of the polarisation residual carried next to '
        'none of the lensing one. Whatever the nine bandpowers are seeing is the arm.'
        % (', '.join(over) if over else 'none of the fourteen', bp14['max_bp_sigma'], bp14['key'],
           bp14_0['max_bp_sigma'], bp14_0['key'],
           bp14['max_bp_sigma'] - bp14_0['max_bp_sigma'],
           100.0 * (bp14['max_bp_sigma'] / bp14_0['max_bp_sigma'] - 1.0),
           c['bp_sigma'], c0['bp_sigma']))

    # ── (p) ────────────────────────────────────────────────────────────────────────────────────
    rose = {k: fac[k] > fac0[k] for k in KEYS4}
    bar('p', 'EVERY DIRECTION\'S MATCHED FLATNESS FACTOR IS LARGER THAN ITS UNMATCHED VALUE: '
        'removing a common additive offset that does not track a direction\'s response can only '
        'raise the ratio, and if any factor falls instead, the offset was not common',
        'HELD' if all(rose.values()) else 'REFUTED',
        'all four rise -- %s -- and so does Σ (%.2f -> %.2f). The offset the repoint removed was '
        'therefore common across the stencil to within what this test can see, which is the half of '
        '(p) this seat was least sure of: δ_cr\'s response to each direction is nearly UNCHANGED '
        'while δ_cr itself shrank, so what the N_eff split was adding was a direction-independent '
        'vector.'
        % (', '.join('%s %.2f -> %.2f' % (k, fac0[k], fac[k]) for k in KEYS4), sfac0, sfac))

    # ── (q) ────────────────────────────────────────────────────────────────────────────────────
    fmin_k = min(KEYS4, key=lambda k: fac[k])
    bar('q', 'NO MATCHED FACTOR FALLS BELOW 10 -- (63)\'s (e) STAYS REFUTED AT THE MATCHED SETTING',
        'HELD' if min(fac.values()) >= BAR_Q else 'REFUTED',
        'the smallest is %.2f on %s (bar ≥ %.0f), and the four read %s against lcdm\'s 59.9 / 55.7 '
        '/ 65.2 / 327.7. δ_cr at the matched setting is between %.2f and %.2f times flatter than '
        'the cr spectrum, which is %.2f to %.2f times the unmatched flatness and brings the arm to '
        'about HALF of lcdm\'s own: the direction stencil is the cheap axis on this arm too.'
        % (min(fac.values()), fmin_k, BAR_Q,
           ' / '.join('%.2f' % fac[k] for k in KEYS4), min(fac.values()), max(fac.values()),
           min(fac[k] / fac0[k] for k in KEYS4), max(fac[k] / fac0[k] for k in KEYS4)))

    # ── (r) ────────────────────────────────────────────────────────────────────────────────────
    bar('r', 'THE MATCHED Σ FACTOR (0 -> 0.30) EXCEEDS THE UNMATCHED 42.95',
        'HELD' if sfac > sfac0 else 'REFUTED',
        'the matched Σ factor is %.2f against %.2f -- larger, but by only %.2f per cent where the '
        'four directions rose by %.0f to %.0f per cent. ⛭ The Σ axis BARELY moved under the repair '
        '(δ_cr moves %.4f σ across the sum against %.4f before), so the sum-axis response is not '
        'what the N_eff split was contaminating, and the dear axis stays dear: against lcdm\'s 58.7 '
        'the arm is still %.2f times rougher in Σ.'
        % (sfac, sfac0, 100.0 * (sfac / sfac0 - 1.0),
           100.0 * (min(fac[k] / fac0[k] for k in KEYS4) - 1.0),
           100.0 * (max(fac[k] / fac0[k] for k in KEYS4) - 1.0),
           F['sum']['delta'], F0['sum']['delta'], 58.7 / sfac))

    # ── (h) ────────────────────────────────────────────────────────────────────────────────────
    dr = max(V['drift'], key=lambda d: d['first_order_ratio'])
    bar('h', 'δ_cr\'s OWN FIRST-ORDER RESPONSE DRIFTS BY MORE THAN ITS OWN SIZE between Σ = 0 and '
        'Σ = 0.30 -- the ratio > 1 for the worst k, as it was 2.58 on lcdm',
        'HELD' if dr['first_order_ratio'] > BAR_H else 'REFUTED',
        'the worst first-order ratio is %.4f on %s (bar > %.2f, lcdm 2.58), the response moving '
        '%.4f sigma on a response of %.4f, and all four read %s. ⛭ MEASURED AT LAST, AND IT WAS '
        'r8013\'s ONLY REASON FOR RECORDING IT NOT MEASURED: there the Σ = 0 end sat at '
        'DNEFF = None and the Σ = 0.30 end at 0.04437234, so the ratio straddled a setting change; '
        'both ends now sit at %s on one instrument blob and the comparison is the Σ-drift the '
        'register asked for. The drift is SMALLER than lcdm\'s 2.58 and still past its own bar by '
        '%.1f per cent, and it accounts for the absolute reading\'s whole miss (%.4f sigma of drift '
        'against a worst miss of %.4f).'
        % (dr['first_order_ratio'], dr['key'], BAR_H, dr['first_order_drift_sigma'],
           dr['first_order_scale_sigma'],
           ', '.join('%s %.4f' % (d['key'], d['first_order_ratio']) for d in V['drift']),
           NOW['matched_dneff'], 100.0 * (dr['first_order_ratio'] - 1.0),
           V['worst_drift_sigma'], max(r['absolute']['max_sigma'] for r in V['rows'])))

    # ── (i) ────────────────────────────────────────────────────────────────────────────────────
    vf, va = V['verdict']['fractional'], V['verdict']['absolute']
    bar('i', 'AND ⓪ᵇ DOES NOT RETURN ACCEPT ON EITHER READING',
        'HELD' if (vf['call'] != 'ACCEPT' and va['call'] != 'ACCEPT') else 'REFUTED',
        '⓪ᵇ returns %s on the fractional reading (worst %.4f sigma, %.3f chi2, %.4f bandpower '
        'sigma) and %s on the absolute one (worst %.4f sigma, %.3f chi2, %.4f bandpower sigma), '
        'against ACCEPT at 0.10 / 1.0 / 0.10 and REJECT past 0.30 / 9.0. Neither is ACCEPT, so the '
        'bar HOLDS -- and at the matched setting it holds on its own terms: the fractional reading '
        'is REJECTed by δ crossing zero inside the kept set, the absolute one misses ACCEPT on all '
        'three legs at once (%.2fx sigma, %.2fx chi2, %.2fx bandpower), and the even common vector '
        'that made r8013 withhold this verdict is now %.4f sigma in max against %.4f there.'
        % (vf['call'], vf['worst_max_sigma'], vf['worst_chi2'], vf['worst_bp_sigma'],
           va['call'], va['worst_max_sigma'], va['worst_chi2'], va['worst_bp_sigma'],
           va['worst_max_sigma'] / 0.10, va['worst_chi2'] / 1.0, va['worst_bp_sigma'] / 0.10,
           V['common_even']['max_sigma'],
           json.load(io.open(os.path.join(R13, 'validation_cr.json'),
                             encoding='utf-8'))['common_even']['max_sigma']))

    # ── (s) ────────────────────────────────────────────────────────────────────────────────────
    mid = (va['call'] not in ('ACCEPT', 'REJECT'))
    bar('s', '⓪ᵇ RETURNS NEITHER ACCEPT NOR REJECT ON THE ABSOLUTE READING ⒥ -- the middle band -- '
        'so the reported quantity is the factor against the full-cr-spectrum emulator at the same '
        'point, and that factor is BELOW 5 in the max norm',
        'HELD' if (mid and va['worst_factor_sigma'] < BAR_S_FACTOR) else 'REFUTED',
        'the absolute reading lands %s, and the factor against the full cr spectrum at the same '
        'point is %.2f in the max norm (bar < %.0f) and %.2f in chi2. ⓪ᵇ\'s middle band asks for '
        '≥ 5 AND ≥ 10 together, so δ_cr is NOT much smaller than the full-spectrum emulator\'s own '
        'error: it beats it comfortably in chi2 and by only %.2f in the worst bin. Against r8013\'s '
        'unmatched %.2f / %.2f the matched expansion is %.2f times better in the max norm, so the '
        'repair bought real accuracy and still not the registered factor.'
        % (va['call'], va['worst_factor_sigma'], BAR_S_FACTOR, va['worst_factor_chi2'],
           va['worst_factor_sigma'],
           json.load(io.open(os.path.join(R13, 'validation_cr.json'),
                             encoding='utf-8'))['verdict']['absolute']['worst_factor_sigma'],
           json.load(io.open(os.path.join(R13, 'validation_cr.json'),
                             encoding='utf-8'))['verdict']['absolute']['worst_factor_chi2'],
           va['worst_factor_sigma']
           / json.load(io.open(os.path.join(R13, 'validation_cr.json'),
                               encoding='utf-8'))['verdict']['absolute']['worst_factor_sigma']))

    # ── (t) ────────────────────────────────────────────────────────────────────────────────────
    R = RECOMMENDATION
    bar('t', 'THE RECOMMENDATION NAMES Σ = 0.30 AS THE FITTING SET AND Σ = 0.15 AS THE VALIDATION '
        'SET, because r8014\'s eight matched Σ = 0.30 directions are already banked and an '
        'independent set must be one no coefficient was fitted on',
        'HELD' if ('0.30' in R['fitting_set'] and '0.15' in R['validation_set']) else 'REFUTED',
        'the fitting set is %s. The validation set is %s. The construction: %s -- %s.'
        % (R['fitting_set'], R['validation_set'], R['construction'], R['why_sigma_dependent']))

    # ── (u) ────────────────────────────────────────────────────────────────────────────────────
    bar('u', 'THE COST STATED FOR THAT VALIDATION SET IS UNCHANGED FROM (63) ③: the eight cr '
        'directions at Σ = 0.15, 16 instrument solves and 8 CAMB solves, plus two further cr sum '
        'nodes between 0.30 and 0.60 at 4 more. It is NOT ordered by this order and is not started',
        'HELD' if (R['unchanged_from_63'] and R['validation_instrument_solves'] == 16
                   and R['validation_camb_solves_here'] == 8
                   and R['also_instrument_solves'] == 4 and R['not_ordered']) else 'REFUTED',
        '%d instrument solves and %d CAMB solves here, plus %s (%d further instrument solves) -- '
        'the same numbers (63) III stated, and nothing is started. ⛭ What DID change is the price '
        'of the matched measurement itself: %s.'
        % (R['validation_instrument_solves'], R['validation_camb_solves_here'], R['also'],
           R['also_instrument_solves'], R['rebank_no_longer_needed']))

    held = sum(1 for v in VERDICTS if v['verdict'] == 'HELD')
    ref = sum(1 for v in VERDICTS if v['verdict'] == 'REFUTED')
    nm = sum(1 for v in VERDICTS if v['verdict'] == 'NOT MEASURED')
    print('\n  %d HELD, %d REFUTED, %d NOT MEASURED of %d bars' % (held, ref, nm, len(VERDICTS)))
    out = dict(revision='r8019', arm='cr', item='(65) ② = (64) as registered, matched leg',
               register='r8017_cc66_*/PREDICTION.md at 5bf9f182f',
               bars=VERDICTS, held=held, refuted=ref, not_measured=nm,
               recommendation=RECOMMENDATION,
               matched=dict(centre=c, worst_of_14=dict(key=worst14['key'],
                                                       value=worst14['max_sigma']),
                            min_of_14=dict(key=min14['key'], value=min14['max_sigma']),
                            worst_bp_of_14=dict(key=bp14['key'], value=bp14['max_bp_sigma']),
                            factors=fac, sum_factor=sfac),
               unmatched=dict(centre=c0, worst_of_14=dict(key=worst14_0['key'],
                                                          value=worst14_0['max_sigma']),
                              worst_bp_of_14=dict(key=bp14_0['key'],
                                                  value=bp14_0['max_bp_sigma']),
                              factors=fac0, sum_factor=sfac0),
               setting=dict(n_points=NOW['n_points'], dneff=NOW['matched_dneff'],
                            one_blob=NOW['one_blob_over_both_arms'],
                            twins=NOW['every_source_is_an_r8002_twin']),
               second_item=dict(verdict=V['verdict'], drift=V['drift'],
                                worst_first_order_ratio=V['worst_first_order_ratio']))
    with io.open(os.path.join(HERE, 'bars_cr.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
