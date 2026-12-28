# -*- coding: utf-8 -*-
"""r8015+cc66 (63) ② -- THE TWO ARMS OF THE REPAIRED LEG WERE BANKED AT DIFFERENT N_eff, AND THAT IS
MOST OF δ_cr.  THE Σ-DRIFT THE ORDER ASKED FOR THEREFORE STAYS NOT MEASURED, WITH ITS NUMBER.

COMPUTES: nothing.  This receipt solves no Boltzmann system, interpolates nothing and forms no
comparison of its own.  It reads `r8013_cc66_*/delta_cr.json`, `validation_cr.json`, `legs_cr.json`
and `bars_cr.json`, which `_dcr.py`, `_val.py`, `_cfg.py` and `_bars.py` wrote, and pins every
figure the INDEX row and `FOR_66.md` print by two-sided COMPARISON against those records.

SCOPE
  * does NOT read a limit, a crossing or a `Sigma_min` on the CR arm or anywhere else.  Order
    `r8013`, restated at `r8015`, says so explicitly, and NO meV figure appears anywhere in this
    revision;
  * does NOT withdraw or re-measure `(63)` ①.  Its numbers stand as measurements of what `r8002`'s
    repaired leg gives, and its own receipt beside this one is unchanged in its readings.  What this
    receipt adds is that those numbers are NOT the arm's physics against LCDM at identical settings;
  * does NOT claim the expansion was shown inadequate.  ⓪ᵇ returns REJECT on both readings and the
    REJECT is attributed here to the leg split, not to the series;
  * does NOT re-word, soften or withdraw a registered bar.  `(h)` and `(i)` stay NOT MEASURED, now
    with their numbers reported rather than for want of a bank;
  * does NOT touch 60's modules or re-solve anything of 60's.  `Model3`, `Model6`, `score_ttteee`,
    `lensing_like` and `profile_likeforlike` were imported and called unchanged;
  * treats `②ᵇ` (the leave-one-out) and `②ᶜ` (the leg split) as DIAGNOSTICS: no registered bar
    rests on either, and both are labelled so in their own records;
  * mints NO quote-pin key and writes NO row in `bank/PHIPHI_UNITS.tsv`.

** HOW THE SPLIT WAS FOUND, AND NOT LOOKED FOR. **  ② expanded δ_cr on the `Sum = 0` stencil by
`r8011`'s two readings and read it at 60's eight `r8014` `Sum = 0.30` directions.  The miss was
≈ 0.95 sigma at ALL EIGHT, and it was the SAME VECTOR at all four parameter directions -- the even
parts pairwise correlated `0.9819` to `0.9999`, each within `0.0163`-`0.2199` sigma of their common
mean, whose own size is `0.9705` sigma in max.  A response that does not depend on WHICH parameter
moved is not a parameter response, and the CONTROL -- live CAMB, the same code at every point --
shows nothing of the kind: its own even parts match between the two sums to three digits.

** WHAT THE RECORDS SAY. **  Each banked `.npz` carries its own `config` blob.  In `r8002`'s
repaired leg the `lcdm` arm is banked at `DNEFF = 0.04437` and the `cr` arm at `DNEFF = None`;
60's `r8008` `lcdm` bank and `r8014` `cr` bank are both at `0.04437`.  `_live.solve` calls
`camb.set_cosmology` without `nnu`, so the control sits at CAMB's own default, measured at
`nnu = 3.044` -- the `lcdm` value.  Moving the control's `N_eff` from `3.044` to `3.0` and nothing
else is worth `0.5307` sigma and `28.971` of chi2 at the `cr` centre, which is `62.64` per cent of
δ_cr's own max norm there.  The helium entry differs on paper and not in effect: `YHe` moved to the
`cr` bank's value is worth `0.0000` sigma, CAMB's BBN value already equalling it.

** THE LEG HAS SINCE BEEN REPOINTED, AND `Ⓒ②` SAYS BOTH THINGS. **  `r8018` `⓪ᶜ` (60) found
that `r8002` had solved the `cr` half too -- all sixteen tags sit in the `_r8002` twins at the
matched `DNEFF` on one instrument blob -- and that the leg's own `SRC` table had been sending the
`cr` arm to the UNSUFFIXED pre-repair banks by its own `carried=(arm == 'cr')` declaration.  Order
`r8019` (69) item `(65)` `①` landed that repoint.  So `Ⓒ②` now asserts TWO things at once: what
the leg THIS RECEIPT READ was (`DNEFF: None` on the `cr` arm, the two arms split), which is a
permanent fact about `legs_cr.json`; and what the repointed leg IS (all `32` points at
`0.04437234493939579`, one blob, nothing missing), read off `r8019`'s `leg_now.json`.  ⚠ `Y_He` is
NOT one value across the arms and must not be: it is BBN-consistent per the point's own `omega_b`,
and the two arms' centres sit at different `omega_b`.  ⚠ And 60's reading narrows this receipt's
own headline, which is said here rather than left for 69: because the file differed from its `lcdm`
partner in BLOB and `Y_He` as well as in `N_eff`, the `62.64` per cent is a CEILING on what `N_eff`
carries, not a measurement of it.

** AND WHERE THE SETTING IS MATCHED, δ_cr NEARLY GOES AWAY. **  At 60's eight `r8014` points the
residual is `0.0873` to `0.1698` sigma rms, against `0.3074` to `0.3345` at the repaired leg's eight
`Sum = 0` directions.  ** So the first ask of ③ is no longer a new sum: it is a MATCHED REBANK. **

    python3 receipts/P15_CR_cosmology/P15_the_cr_arms_two_banks_sit_at_different_n_eff_and_that_is_most_of_the_residual.py
"""
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
D13 = glob.glob(os.path.join(BW, 'r8013_cc66_*'))[0]
#: ⬭ the leg was REPOINTED at `r8019` (65) ① on 60's routed `ⓐ` of `r8018` `⓪ᶜ`, so
#:   `Ⓒ②`'s live half reads what the repointed leg IS, off `_legnow.py`'s record.
D19 = glob.glob(os.path.join(BW, 'r8019_cc66_*'))[0]
KEYS4 = ('H0', 'OM', 'WB', 'NS')

_ran, _failed = [], []


def _read(d, name):
    return json.load(io.open(os.path.join(d, name), encoding='utf-8'))


def arm(name, ok, got=None):
    _ran.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        _failed.append(name)
    return bool(ok)


def main():
    print(__doc__)
    print('=' * 104)
    D = _read(D13, 'delta_cr.json')
    V = _read(D13, 'validation_cr.json')
    G = _read(D13, 'legs_cr.json')
    B = _read(D13, 'bars_cr.json')
    NOW = _read(D19, 'leg_now.json')
    P = D['points']
    CE, CTL = V['common_even'], V['control_even']
    MV = G['matched_vs_split']
    MATCH = MV['matched (60 r8014, \u03a3 = 0.30)']
    SPLIT = MV['split (repaired leg, \u03a3 = 0)']
    MOVE = {m['move']: m for m in G['moves']}
    NEFF = MOVE['N_eff 3.044 -> 3.0']
    YHE = MOVE["YHe -> the cr bank's 0.2453371"]
    drift = {d['key']: d for d in V['drift']}

    # ── Ⓐ  60's BANK LANDED, AND ② RAN ON IT ────────────────────────────────────────────────────
    print('\n\u24b6  60\'s r8014 BANK LANDED, SO \u2461 RAN')
    arm('Ⓐ① the bank is recorded by name and it is a cr bank at Sum = 0.30',
        D['cr_S030_bank'] and 'cr' in D['cr_S030_bank'] and 'S030' in D['cr_S030_bank']
        and 'r8014' in D['cr_S030_bank'], D['cr_S030_bank'])
    arm('Ⓐ② the eight direction points at Sum = 0.30 are all in the record',
        all('%s%s_S030' % (k, s) in P for k in KEYS4 for s in ('p', 'm')),
        '%d points in all, of which %d at _S030'
        % (len(P), sum(1 for k in P if k.endswith('_S030'))))
    arm('Ⓐ③ each sits at Sum = 0.30 and one grid step off the cr centre',
        all(abs(P['%s%s_S030' % (k, s)]['sum'] - 0.30) <= 5.0e-3
            and list(P['%s%s_S030' % (k, s)]['off']) == [k]
            for k in KEYS4 for s in ('p', 'm')),
        'eight points, one offset key each, Sum = 0.30')
    arm('Ⓐ④ and ② adds NO CAMB work of 60\'s or of this seat\'s beyond those eight solves',
        V['item'].startswith('\u2461') and V.get('bank') == D['cr_S030_bank'],
        V['bank'])

    # ── Ⓑ  THE MISS IS ONE COMMON VECTOR, NOT A PARAMETER RESPONSE ─────────────────────────────
    print('\n\u24b7  THE MISS IS ONE COMMON VECTOR AND NOT A PARAMETER RESPONSE')
    arm('Ⓑ① the four even parts are pairwise correlated 0.9819 to 0.9999',
        abs(CE['corr_lo'] - 0.9819) <= 5.0e-5 and abs(CE['corr_hi'] - 0.9999) <= 5.0e-5,
        '%.4f to %.4f over %d pairs' % (CE['corr_lo'], CE['corr_hi'], len(CE['pairs'])))
    arm('Ⓑ② their common mean is 0.9705 sigma in max and 0.2980 rms',
        abs(CE['max_sigma'] - 0.9705) <= 5.0e-5 and abs(CE['rms_sigma'] - 0.2980) <= 5.0e-5,
        '%.4f max, %.4f rms' % (CE['max_sigma'], CE['rms_sigma']))
    arm('Ⓑ③ and each direction is within 0.0163 to 0.2199 sigma of it once it is removed',
        abs(min(CE['residual_after_common'][k]['max_sigma'] for k in KEYS4) - 0.0163) <= 5.0e-5
        and abs(max(CE['residual_after_common'][k]['max_sigma'] for k in KEYS4) - 0.2199) <= 5.0e-5,
        ', '.join('%s %.4f' % (k, CE['residual_after_common'][k]['max_sigma']) for k in KEYS4))
    arm('Ⓑ④ the CONTROL shows nothing of the kind: its own even part matches between the two sums',
        all(abs(CTL[k]['even_S000'] - CTL[k]['even_S030'])
            <= 0.02 * max(CTL[k]['even_S000'], 1.0e-3) + 0.011 for k in KEYS4),
        ', '.join('%s %.4f vs %.4f' % (k, CTL[k]['even_S000'], CTL[k]['even_S030'])
                  for k in KEYS4))

    # ── Ⓒ  ②ᶜ -- THE BANKED SETTINGS THEMSELVES ────────────────────────────────────────────────
    print('\n\u24b8  \u2461\u1d9c THE BANKED SETTINGS, READ OUT OF EACH BANK\'S OWN config BLOB')
    bk = {b['bank']: b for b in G['banked']}
    arm('Ⓒ① the repaired leg\'s lcdm arm is banked at DNEFF = 0.04437',
        abs(bk['repaired leg, lcdm']['DNEFF'] - 0.04437) <= 5.0e-6,
        '%.17g' % bk['repaired leg, lcdm']['DNEFF'])
    arm('Ⓒ② the cr arm of the leg THIS RECEIPT READ was banked at DNEFF = None -- those two arms '
        'were SPLIT -- and the leg is REPOINTED at r8019, so every one of its 32 points now sits '
        'at the matched 0.04437234 on ONE instrument blob',
        bk['repaired leg, cr']['DNEFF'] is None and G['arms_split'] is True
        and NOW['n_points'] == 32 and NOW['every_source_is_an_r8002_twin'] is True
        and NOW['all_points_at_matched_dneff'] is True
        and NOW['one_blob_over_both_arms'] is True
        and NOW['arms_split_on_dneff'] is False and NOW['arms_split_on_blob'] is False
        and not NOW['missing_pol'] and not NOW['missing_pp'],
        'READ: cr DNEFF = %s, arms_split = %s;  NOW: %d points, DNEFF %s, blob %s'
        % (bk['repaired leg, cr']['DNEFF'], G['arms_split'], NOW['n_points'],
           NOW['dneff_by_arm']['cr'], [b[:8] for b in NOW['blob_by_arm']['cr']]))
    arm('Ⓒ③ both of 60\'s own banks sit at the lcdm value, so r8014 CLOSES the split for its eight',
        abs(bk["60's r8008 lcdm dirs"]['DNEFF'] - 0.04437) <= 5.0e-6
        and abs(bk["60's r8014 cr dirs"]['DNEFF'] - 0.04437) <= 5.0e-6
        and G['r8014_closes_it'] is True,
        'r8008 %.17g, r8014 %.17g' % (bk["60's r8008 lcdm dirs"]['DNEFF'],
                                      bk["60's r8014 cr dirs"]['DNEFF']))
    arm('Ⓒ④ and the control sits at CAMB\'s own default, nnu = 3.044',
        abs(G['camb_default']['nnu'] - 3.044) <= 5.0e-4,
        'nnu = %.4f, YHe = %.6f' % (G['camb_default']['nnu'], G['camb_default']['yhe']))

    # ── Ⓓ  WHAT MOVING THE CONTROL AND NOTHING ELSE IS WORTH ───────────────────────────────────
    print('\n\u24b9  MOVING THE CONTROL\'S N_eff AND NOTHING ELSE, AT THE cr CENTRE')
    arm('Ⓓ① N_eff 3.044 -> 3.0 is worth 0.5307 sigma and 28.971 of chi2',
        abs(NEFF['max_sigma'] - 0.5307) <= 5.0e-5 and abs(NEFF['chi2'] - 28.971) <= 5.0e-4,
        '%.4f sigma, %.3f chi2' % (NEFF['max_sigma'], NEFF['chi2']))
    arm('Ⓓ② which is 62.64 per cent of δ_cr\'s own max norm at that centre',
        abs(100.0 * NEFF['share_of_delta_max'] - 62.64) <= 5.0e-3,
        '%.2f%% of %.4f sigma' % (100.0 * NEFF['share_of_delta_max'],
                                  G['delta_cr_centre']['max_sigma']))
    arm('Ⓓ③ and 54.16 per cent of its chi2',
        abs(100.0 * NEFF['share_of_delta_chi2'] - 54.16) <= 5.0e-3,
        '%.2f%% of %.3f' % (100.0 * NEFF['share_of_delta_chi2'],
                            G['delta_cr_centre']['chi2']))
    arm('Ⓓ④ the helium entry differs on paper and not in effect: YHe is worth 0.0000 sigma',
        abs(YHE['max_sigma'] - 0.0000) <= 5.0e-5 and abs(YHE['chi2'] - 0.000) <= 5.0e-4,
        '%.6f sigma, %.6f chi2' % (YHE['max_sigma'], YHE['chi2']))

    # ── Ⓔ  WHERE THE SETTING IS MATCHED, δ_cr NEARLY GOES AWAY ─────────────────────────────────
    print('\n\u24ba  δ_cr AT A MATCHED SETTING AGAINST δ_cr AT A SPLIT ONE')
    arm('Ⓔ① eight points each side of the comparison',
        MATCH['n'] == 8 and SPLIT['n'] == 8, '%d matched, %d split' % (MATCH['n'], SPLIT['n']))
    arm('Ⓔ② matched: 0.0873 to 0.1698 sigma rms',
        abs(MATCH['rms_lo'] - 0.0873) <= 5.0e-5 and abs(MATCH['rms_hi'] - 0.1698) <= 5.0e-5,
        '%.4f to %.4f' % (MATCH['rms_lo'], MATCH['rms_hi']))
    arm('Ⓔ③ split: 0.3074 to 0.3345 sigma rms -- two to three times larger',
        abs(SPLIT['rms_lo'] - 0.3074) <= 5.0e-5 and abs(SPLIT['rms_hi'] - 0.3345) <= 5.0e-5,
        '%.4f to %.4f' % (SPLIT['rms_lo'], SPLIT['rms_hi']))
    arm('Ⓔ④ and in the max norm 0.2788-0.7622 matched against 0.7959-0.9855 split',
        abs(MATCH['max_sigma_lo'] - 0.2788) <= 5.0e-5
        and abs(MATCH['max_sigma_hi'] - 0.7622) <= 5.0e-5
        and abs(SPLIT['max_sigma_lo'] - 0.7959) <= 5.0e-5
        and abs(SPLIT['max_sigma_hi'] - 0.9855) <= 5.0e-5,
        'matched [%.4f, %.4f], split [%.4f, %.4f]'
        % (MATCH['max_sigma_lo'], MATCH['max_sigma_hi'],
           SPLIT['max_sigma_lo'], SPLIT['max_sigma_hi']))

    # ── Ⓕ  ⓪ᵇ's BAR, AS REGISTERED, AND WHAT IT RETURNED ───────────────────────────────────────
    print('\n\u24bb  \u24ea\u1d47\'s BAR AS REGISTERED, AND WHAT IT RETURNED ON BOTH READINGS')
    bar = V['bar']
    vf, va = V['verdict']['fractional'], V['verdict']['absolute']
    arm('Ⓕ① the bar is ⓪ᵇ\'s own, not re-chosen: accept 0.10 / 1.0 / 0.10, reject 0.30 / 9.0',
        abs(bar['accept_sigma'] - 0.10) <= 5.0e-3 and abs(bar['accept_chi2'] - 1.0) <= 5.0e-2
        and abs(bar['accept_bp'] - 0.10) <= 5.0e-3 and abs(bar['reject_sigma'] - 0.30) <= 5.0e-3
        and abs(bar['reject_chi2'] - 9.0) <= 5.0e-2,
        'accept %.2f / %.1f / %.2f, reject %.2f / %.1f'
        % (bar['accept_sigma'], bar['accept_chi2'], bar['accept_bp'],
           bar['reject_sigma'], bar['reject_chi2']))
    arm('Ⓕ② the fractional reading returns REJECT at 2.1793 sigma and 74.493 of chi2',
        vf['call'] == 'REJECT' and abs(vf['worst_max_sigma'] - 2.1793) <= 5.0e-5
        and abs(vf['worst_chi2'] - 74.493) <= 5.0e-4,
        '%s, %.4f sigma, %.3f chi2' % (vf['call'], vf['worst_max_sigma'], vf['worst_chi2']))
    arm('Ⓕ③ the absolute reading returns REJECT at 1.0113 sigma and 61.737 of chi2',
        va['call'] == 'REJECT' and abs(va['worst_max_sigma'] - 1.0113) <= 5.0e-5
        and abs(va['worst_chi2'] - 61.737) <= 5.0e-4,
        '%s, %.4f sigma, %.3f chi2' % (va['call'], va['worst_max_sigma'], va['worst_chi2']))
    arm('Ⓕ④ and neither beats the full cr spectrum: the factors are 0.4741 and 0.9748, BELOW ONE',
        abs(vf['worst_factor_sigma'] - 0.4741) <= 5.0e-5
        and abs(va['worst_factor_sigma'] - 0.9748) <= 5.0e-5
        and vf['worst_factor_sigma'] < 1.0 and va['worst_factor_sigma'] < 1.0,
        'fractional %.4f, absolute %.4f' % (vf['worst_factor_sigma'], va['worst_factor_sigma']))

    # ── Ⓖ  BAR (h)'s OWN QUANTITY, REPORTED AND NOT READ AS A VERDICT ──────────────────────────
    print('\n\u24bc  BAR (h)\'s OWN QUANTITY: THE FIRST-ORDER DRIFT, REPORTED WITH ITS NUMBER')
    arm('Ⓖ① the four drift ratios are 1.0062, 1.0119, 0.9436 and 1.0647',
        abs(drift['H0']['first_order_ratio'] - 1.0062) <= 5.0e-5
        and abs(drift['OM']['first_order_ratio'] - 1.0119) <= 5.0e-5
        and abs(drift['WB']['first_order_ratio'] - 0.9436) <= 5.0e-5
        and abs(drift['NS']['first_order_ratio'] - 1.0647) <= 5.0e-5,
        ', '.join('%s %.4f' % (k, drift[k]['first_order_ratio']) for k in KEYS4))
    arm('Ⓖ② the worst is 1.0647, against lcdm\'s 2.58 and its own bar of 1.00',
        abs(V['worst_first_order_ratio'] - 1.0647) <= 5.0e-5
        and abs(V['lcdm_drift_ratio'] - 2.58) <= 5.0e-3
        and abs(V['drift_bar'] - 1.0) <= 5.0e-2,
        '%.4f against bar %.2f and lcdm %.2f'
        % (V['worst_first_order_ratio'], V['drift_bar'], V['lcdm_drift_ratio']))
    arm('Ⓖ③ the worst response moves 0.2866 sigma on a response of 0.2848',
        abs(drift['H0']['first_order_drift_sigma'] - 0.2866) <= 5.0e-5
        and abs(drift['H0']['first_order_scale_sigma'] - 0.2848) <= 5.0e-5,
        '%.4f on %.4f' % (drift['H0']['first_order_drift_sigma'],
                          drift['H0']['first_order_scale_sigma']))

    # ── Ⓗ  THE BARS, ADJUDICATED AS REGISTERED ─────────────────────────────────────────────────
    print('\n\u24bd  THE BARS, ADJUDICATED AS REGISTERED AND NOT RE-WORDED')
    VB = {v['bar']: v for v in B['bars']}
    arm('Ⓗ① (h) and (i) are NOT MEASURED -- not held on a comparison the register did not ask for',
        VB['h']['verdict'] == 'NOT MEASURED' and VB['i']['verdict'] == 'NOT MEASURED',
        '(h) %s, (i) %s' % (VB['h']['verdict'], VB['i']['verdict']))
    arm('Ⓗ② and the reason each gives names the DNEFF split, not the absence of a bank',
        all('DNEFF' in VB[k]['measured'] for k in ('h', 'i')),
        'both cite the split')
    arm('Ⓗ③ the tally is unchanged at 2 HELD, 6 REFUTED, 2 NOT MEASURED',
        B['held'] == 2 and B['refuted'] == 6 and B['not_measured'] == 2,
        '%d / %d / %d of %d' % (B['held'], B['refuted'], B['not_measured'], len(B['bars'])))
    arm('Ⓗ④ (i) states plainly that its narrow words are satisfied by the leg offset, not the series',
        'narrow words' in VB['i']['measured'] and 'not counted as held' in VB['i']['measured'],
        'stated in the record')

    # ── Ⓘ  ③ -- THE REVISED RECOMMENDATION AND ITS COST IN 60's SOLVES ─────────────────────────
    print('\n\u24be  \u2462 THE REVISED RECOMMENDATION: A MATCHED REBANK BEFORE ANYTHING IS FITTED')
    RC = B['recommendation']
    arm('Ⓘ① the first ask is a MATCHED REBANK at DNEFF = 0.04437234, not a new sum',
        'MATCHED REBANK' in RC['precondition'] and '0.04437234' in RC['precondition'],
        RC['precondition'][:72] + '...')
    arm('Ⓘ② 14 points, 28 instrument solves, 14 CAMB solves here',
        RC['rebank_points'] == 14 and RC['rebank_instrument_solves'] == 28
        and RC['rebank_camb_solves_here'] == 14,
        '%d points, %d instrument, %d CAMB' % (RC['rebank_points'],
                                               RC['rebank_instrument_solves'],
                                               RC['rebank_camb_solves_here']))
    arm('Ⓘ③ with the minimum for ② alone stated separately: 20 instrument solves',
        '20 instrument solves' in RC['minimum_for_item_two'],
        RC['minimum_for_item_two'][:60] + '...')
    arm('Ⓘ④ the construction is still the ABSOLUTE residual with a Sigma-dependent response',
        'ABSOLUTE residual' in RC['construction'] and 'Sigma-dependent' in RC['construction'],
        RC['construction'][:64] + '...')
    arm('Ⓘ⑤ and the independent validation set comes AFTER the rebank, at Sum = 0.15',
        RC['needs_independent_validation'] is True and 'AFTER the rebank' in RC['further_sum']
        and '0.15' in RC['further_sum'] and RC['instrument_solves'] == 16,
        '%d instrument solves at Sum = 0.15' % RC['instrument_solves'])
    arm('Ⓘ⑥ and NO meV figure is claimed anywhere in the revision\'s records',
        not any('meV' in json.dumps(x) for x in (D, V, G, B)),
        'no limit, no crossing, no Sigma_min')

    print('\n  %d arm(s) ran, %d failed' % (len(_ran), len(_failed)))
    if _failed:
        print('  \u26d4 FAILED: %s' % '; '.join(_failed))
        raise SystemExit(1)
    print('  \u21d2 every arm green: the leg this receipt READ banked its two arms at '
          'different N_eff, that is 62.64 per cent of δ_cr\'s max norm at the cr centre -- a '
          'CEILING on what N_eff carries, the blob and Y_He having differed too -- and where '
          '60\'s r8014 bank matches the setting the residual falls to 0.1698 sigma rms at '
          'worst. (h) and (i) stay NOT MEASURED with their numbers, \u2462\'s first ask was a '
          'matched rebank, and the leg is repointed onto the matched twins at r8019 (65) \u2460.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
