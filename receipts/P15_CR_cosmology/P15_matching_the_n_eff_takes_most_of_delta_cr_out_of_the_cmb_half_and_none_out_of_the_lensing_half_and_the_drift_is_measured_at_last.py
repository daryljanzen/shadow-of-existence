# -*- coding: utf-8 -*-
"""r8019+cc66 (65) ② -- MATCHING N_eff TAKES 56 PER CENT OF δ_cr OUT OF THE CMB HALF AND 0.11 PER
CENT OUT OF THE LENSING HALF, AND THE Σ-DRIFT `(h)` ASKED FOR IS MEASURED AT LAST.

COMPUTES: nothing.  This receipt solves no Boltzmann system, interpolates nothing and forms no
comparison of its own.  It reads `r8019_cc66_*/delta_cr.json`, `flatness_cr.json`,
`validation_cr.json`, `bars_cr.json` and `leg_now.json`, which `_dcr.py`, `_flat.py`, `_val.py`,
`_bars.py` and `_legnow.py` wrote, and `r8013_cc66_*`'s own records for the unmatched baselines, and
pins every figure the INDEX row and `FOR_66.md` print by two-sided COMPARISON against those records.

SCOPE
  * does NOT read a limit, a crossing or a `Sigma_min`.  Order `r8019` (69) `(65)` `②` says so in
    its own words -- *"No limit read"* -- and NO meV figure appears anywhere in this revision;
  * does NOT re-register or re-word `(64)`.  The register is `r8017_cc66_*/PREDICTION.md` at commit
    `5bf9f182f`, 69 forbade re-registering it, and every bar below is quoted from it;
  * does NOT withdraw or re-measure `(63)` `①`.  Its numbers stand as measurements of what the
    PRE-REPOINT leg gave, and this receipt is the matched measurement beside them;
  * does NOT claim that `(63)` `②`'s 54 per cent was wrong.  69 ruled it a CEILING on `N_eff`'s
    share and this receipt reads it as one: the repoint matched blob and `Y_He` too, so what is
    measured here is the removal by ALL THREE;
  * does NOT touch 60's modules or re-solve anything of 60's.  `Model3`, `Model6`, `score_ttteee`
    and `lensing_like` were imported and called unchanged, and `r8014`'s bank is read by name;
  * mints NO quote-pin key and writes NO row in `bank/PHIPHI_UNITS.tsv`.

** WHAT MOVED, AND IT IS NOT THE READER. **  `_dcr.py`, `_flat.py` and `_val.py` are `r8013`'s
verbatim but for their headers, their revision strings and the record directory, as `(64)`'s READING
② requires -- δ_b, the 555-bin ladder, the data sigmas, `chi2` without refit, the halved lensing
half, `cr`'s `amp_prim` and `refit.CENTRE`/`STEP` all carry over unchanged.  What moved is the leg
underneath: `(65)` `①` repointed `r8002`'s `_leg.py` onto the `_r8002` twins, so the `cr` arm is
banked at `DNEFF = 0.04437234493939579` on the same instrument blob as its `lcdm` partner, where
`r8013` read one at `DNEFF = None`.  Two spellings of one measurement is how two numbers come to be
compared that were never the same quantity.

** THE REGISTER'S CONDITION WAS MET AT ZERO SOLVES. **  `(64)` made every `⟨①⟩` bar conditional on
60's matched `Σ = 0` rebank -- 28 instrument solves, 17 to 19 hours -- and said each would be
adjudicated NOT MEASURED until it landed.  `r8018` `⓪` (60) then found the ordered
fourteen-on-one-rung CANNOT exist (`ACOUSTIC_two_arm.py:1082` refuses `NUHIER=1` with `MNU == 0`)
and that all sixteen tags already sat matched in tracked banks.  So the rebank is not needed and
should not be run, and ALL THIRTEEN BARS ARE MEASURED: 11 HELD, 2 REFUTED, 0 NOT MEASURED.

** THE TWO HALVES PART COMPANY, AND THAT IS THE FINDING. **  The CMB half loses `56.3` per cent of
its worst bin and `84.4` per cent of its `chi2`; the lensing half loses `0.11` per cent.  Whatever
the nine bandpowers are seeing was never the `N_eff` split.  ⚠ And δ_cr does NOT survive at twice
`lcdm`'s residual: `1.856` times it, so `(m)` is REFUTED by one part in fourteen of its own bar.

** `(h)` IS MEASURED BECAUSE BOTH ENDS NOW SIT AT ONE SETTING. **  `r8013` recorded `(h)` and `(i)`
NOT MEASURED because its `Σ = 0` stencil was banked at `DNEFF = None` while its `Σ = 0.30` points
were not, and the even common vector that straddle produced was `0.9705` sigma in max.  It is now
`0.1121`, and the first-order response drifts `1.9746` times its own size across the sum against
`lcdm`'s `2.58`.  The Σ-dependence is real rather than an artefact of the split.

    python3 receipts/P15_CR_cosmology/P15_matching_the_n_eff_takes_most_of_delta_cr_out_of_the_cmb_half_and_none_out_of_the_lensing_half_and_the_drift_is_measured_at_last.py
"""
import ast
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
D19 = glob.glob(os.path.join(BW, 'r8019_cc66_*'))[0]
D13 = glob.glob(os.path.join(BW, 'r8013_cc66_*'))[0]
D17 = glob.glob(os.path.join(BW, 'r8017_cc66_*'))[0]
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
    D = _read(D19, 'delta_cr.json')
    F = _read(D19, 'flatness_cr.json')
    V = _read(D19, 'validation_cr.json')
    B = _read(D19, 'bars_cr.json')
    NOW = _read(D19, 'leg_now.json')
    F0 = _read(D13, 'flatness_cr.json')
    G0 = _read(D13, 'legs_cr.json')
    V0 = _read(D13, 'validation_cr.json')
    P, P0 = D['points'], _read(D13, 'delta_cr.json')['points']
    c, c0 = F['size']['centre'], F0['size']['centre']
    fac = {k: F['directions'][k]['factor'] for k in KEYS4}
    fac0 = {k: F0['directions'][k]['factor'] for k in KEYS4}
    f14 = {k: v for k, v in P.items() if not k.endswith('_S030')}
    f14_0 = {k: v for k, v in P0.items() if not k.endswith('_S030')}
    bars = {b['bar']: b for b in B['bars']}
    drift = {d['key']: d for d in V['drift']}
    va, vf = V['verdict']['absolute'], V['verdict']['fractional']
    RC = B['recommendation']

    # ── Ⓐ  THE SETTING THE MEASUREMENT WAS TAKEN AT ────────────────────────────────────────────
    print('\n\u24b6  THE SETTING, READ OFF THE LEG\'S OWN config BLOBS')
    arm('Ⓐ① the repointed leg is 32 points over 16 tags and 2 arms, nothing missing',
        NOW['n_points'] == 32 and NOW['n_tags'] == 16
        and not NOW['missing_pol'] and not NOW['missing_pp'],
        '%d point(s), %d tag(s)' % (NOW['n_points'], NOW['n_tags']))
    arm('Ⓐ② every source is an _r8002 twin and every point sits at DNEFF = 0.04437234493939579',
        NOW['every_source_is_an_r8002_twin'] is True
        and NOW['all_points_at_matched_dneff'] is True
        and abs(NOW['matched_dneff'] - 0.04437234493939579) <= 5.0e-18,
        'DNEFF = %.17f' % NOW['matched_dneff'])
    arm('Ⓐ③ one instrument blob over both arms, and the arms split on NEITHER DNEFF nor blob',
        NOW['one_blob_over_both_arms'] is True and NOW['arms_split_on_dneff'] is False
        and NOW['arms_split_on_blob'] is False,
        'blob %s' % sorted(NOW['blob_by_arm'].values())[0][:16])
    arm('Ⓐ④ and Y_He is per-omega_b and so is NOT one value -- which is what matched means here',
        NOW['yhe_is_per_omega_b'] is True
        and len(set(tuple(v) for v in NOW['yhe_by_arm'].values())) == 2,
        'lcdm %s / cr %s' % (len(NOW['yhe_by_arm']['lcdm']), len(NOW['yhe_by_arm']['cr'])))
    arm('Ⓐ⑤ the reader is r8013\'s own: 555 kept bins, 9 bandpowers, tau = 0.054, cr amp_prim',
        D['kept_bins'] == 555 and D['bandpowers'] == 9 and abs(D['tau'] - 0.054) <= 5.0e-4
        and abs(D['amp_prim'] - 9.764232106803493e-10) <= 5.0e-25,
        '%d bins, %d bandpowers' % (D['kept_bins'], D['bandpowers']))
    arm('Ⓐ⑥ the same two negative sums are excluded, for the same stated reason',
        sorted(e['tag'] for e in D['excluded']) == ['Sm06', 'Sm12']
        and all('negative' in e['why'] for e in D['excluded']) and len(f14) == 14,
        '%d of the 14 solvable, Sm06 and Sm12 excluded' % len(f14))

    # ── Ⓑ  THE SIZE OF δ_cr AT THE MATCHED CENTRE, AGAINST THE UNMATCHED ONE ────────────────────
    print('\n\u24b7  THE SIZE AT THE cr CENTRE, MATCHED AGAINST UNMATCHED')
    arm('Ⓑ① the matched centre is 0.3699 sigma in max norm against the unmatched 0.8471',
        abs(c['max_sigma'] - 0.3699) <= 5.0e-5 and abs(c0['max_sigma'] - 0.8471) <= 5.0e-5,
        '%.4f against %.4f' % (c['max_sigma'], c0['max_sigma']))
    arm('Ⓑ② and 8.319 of chi2 on the 555 bins against the unmatched 53.496',
        abs(c['chi2'] - 8.319) <= 5.0e-4 and abs(c0['chi2'] - 53.496) <= 5.0e-4,
        '%.3f against %.3f' % (c['chi2'], c0['chi2']))
    arm('Ⓑ③ so the repair removes 56.3 per cent of the worst bin and 84.4 per cent of the chi2',
        abs(100.0 * (1.0 - c['max_sigma'] / c0['max_sigma']) - 56.3) <= 5.0e-2
        and abs(100.0 * (1.0 - c['chi2'] / c0['chi2']) - 84.4) <= 5.0e-2,
        '%.1f per cent and %.1f per cent'
        % (100.0 * (1.0 - c['max_sigma'] / c0['max_sigma']),
           100.0 * (1.0 - c['chi2'] / c0['chi2'])))
    #: (63) ②'s own two shares, READ from its record, so the ceiling they are compared against is
    #: pinned where it is printed and not merely typed into the comparison
    ceil_max = 100.0 * G0['moves'][0]['share_of_delta_max']
    ceil_chi2 = 100.0 * G0['moves'][0]['share_of_delta_chi2']
    arm('Ⓑ④ (63) ②\'s ceiling is 62.64 per cent of the max norm and 54.16 of the chi2, and the '
        'max-norm removal sits UNDER it, as a ceiling requires',
        abs(ceil_max - 62.64) <= 5.0e-3 and abs(ceil_chi2 - 54.16) <= 5.0e-3
        and 100.0 * (1.0 - c['max_sigma'] / c0['max_sigma']) < ceil_max,
        '56.3 against a ceiling of %.2f' % ceil_max)
    arm('Ⓑ⑤ and the chi2 removal sits ABOVE its 54.16 per cent, which the ceiling ruling permits '
        'because the repoint matched blob and Y_He as well as N_eff',
        100.0 * (1.0 - c['chi2'] / c0['chi2']) > ceil_chi2
        and abs(ceil_chi2 - 54.16) <= 5.0e-3
        and NOW['arms_split_on_blob'] is False and NOW['yhe_is_per_omega_b'] is True,
        '84.4 against %.2f, all three matched at once' % ceil_chi2)
    arm('Ⓑ⑥ the residual is 1.856 times lcdm\'s own centre of 0.1993, so (m) is REFUTED',
        abs(F['size']['lcdm']['centre_max_sigma'] - 0.1993) <= 5.0e-5
        and abs(c['max_sigma'] / F['size']['lcdm']['centre_max_sigma'] - 1.856) <= 5.0e-4
        and bars['m']['verdict'] == 'REFUTED',
        '%.3f times lcdm, short of 2 by %.4f sigma'
        % (c['max_sigma'] / 0.1993, 2.0 * 0.1993 - c['max_sigma']))
    arm('Ⓑ⑦ the worst of the fourteen is 0.7662 at H0m against the unmatched 0.9855 at H0p',
        abs(max(r['max_sigma'] for r in f14.values()) - 0.7662) <= 5.0e-5
        and max(f14.values(), key=lambda r: r['max_sigma'])['key'] == 'H0m'
        and abs(max(r['max_sigma'] for r in f14_0.values()) - 0.9855) <= 5.0e-5,
        '%.4f (H0m) against %.4f (%s)'
        % (max(r['max_sigma'] for r in f14.values()),
           max(r['max_sigma'] for r in f14_0.values()),
           max(f14_0.values(), key=lambda r: r['max_sigma'])['key']))
    arm('Ⓑ⑧ and the smallest is 0.2865 at S060 against the unmatched 0.7959',
        abs(min(r['max_sigma'] for r in f14.values()) - 0.2865) <= 5.0e-5
        and min(f14.values(), key=lambda r: r['max_sigma'])['key'] == 'S060'
        and abs(min(r['max_sigma'] for r in f14_0.values()) - 0.7959) <= 5.0e-5,
        '%.4f (S060) against %.4f' % (min(r['max_sigma'] for r in f14.values()),
                                      min(r['max_sigma'] for r in f14_0.values())))
    arm('Ⓑ⑨ eleven of the fourteen now fall at or below lcdm\'s worst of 22, 0.4585 sigma, where '
        'not one unmatched point did: (63)\'s (c) is REFUTED at the matched setting',
        abs(F['size']['lcdm']['worst_max_sigma'] - 0.4585) <= 5.0e-5
        and sum(1 for r in f14.values()
                if r['max_sigma'] <= F['size']['lcdm']['worst_max_sigma']) == 11
        and sum(1 for r in f14_0.values()
                if r['max_sigma'] <= F['size']['lcdm']['worst_max_sigma']) == 0
        and bars['n']['verdict'] == 'HELD',
        '11 of 14 against 0 of 14')

    # ── Ⓒ  THE LENSING HALF DID NOT MOVE ───────────────────────────────────────────────────────
    print('\n\u24b8  THE LENSING HALF -- THE HALF THE REPAIR DID NOT TOUCH')
    arm('Ⓒ① the matched centre is 0.3507 bandpower sigma against the unmatched 0.3336',
        abs(c['bp_sigma'] - 0.3507) <= 5.0e-5 and abs(c0['bp_sigma'] - 0.3336) <= 5.0e-5,
        '%.4f against %.4f' % (c['bp_sigma'], c0['bp_sigma']))
    arm('Ⓒ② the worst of the fourteen is 1.2084 at NSm against the unmatched 1.2071 at NSm',
        abs(max(r['max_bp_sigma'] for r in f14.values()) - 1.2084) <= 5.0e-5
        and max(f14.values(), key=lambda r: r['max_bp_sigma'])['key'] == 'NSm'
        and abs(max(r['max_bp_sigma'] for r in f14_0.values()) - 1.2071) <= 5.0e-5
        and max(f14_0.values(), key=lambda r: r['max_bp_sigma'])['key'] == 'NSm',
        '%.4f against %.4f, both at NSm' % (max(r['max_bp_sigma'] for r in f14.values()),
                                            max(r['max_bp_sigma'] for r in f14_0.values())))
    arm('Ⓒ③ a change of 0.11 per cent, against the CMB half\'s 56.3 and 84.4',
        abs(100.0 * (max(r['max_bp_sigma'] for r in f14.values())
                     / max(r['max_bp_sigma'] for r in f14_0.values()) - 1.0) - 0.11) <= 5.0e-3,
        '%+.2f per cent' % (100.0 * (max(r['max_bp_sigma'] for r in f14.values())
                                     / max(r['max_bp_sigma'] for r in f14_0.values()) - 1.0)))
    arm('Ⓒ④ so (o) is REFUTED -- NSm passes one bandpower sigma at the matched setting too',
        bars['o']['verdict'] == 'REFUTED'
        and sorted(k for k, r in f14.items() if r['max_bp_sigma'] >= 1.0) == ['NSm'],
        'exactly one of the fourteen at or past 1.0')
    arm('Ⓒ⑤ and the lensing residual is the recorded difference of the two absolute sides at '
        'every one of the fourteen, to 1e-12 -- the record is internally consistent',
        all(max(abs(d - (i - cb)) for d, i, cb
                in zip(r['delta_lens'], r['bp_inst'], r['bp_camb'])) <= 1.0e-12
            for r in f14.values())
        and all(len(r['bp_inst']) == 9 and r['amp_inst'] > 0.0 for r in f14.values()),
        '14 points x 9 bandpowers, delta_lens == bp_inst - bp_camb')

    # ── Ⓓ  FLATNESS -- EVERY FACTOR ROSE AND Σ BARELY MOVED ────────────────────────────────────
    print('\n\u24b9  FLATNESS BY r8011/_bars.py\'s OWN DEFINITION')
    arm('Ⓓ① the four matched factors are 32.08, 42.46, 50.38 and 210.97',
        abs(fac['H0'] - 32.08) <= 5.0e-3 and abs(fac['OM'] - 42.46) <= 5.0e-3
        and abs(fac['WB'] - 50.38) <= 5.0e-3 and abs(fac['NS'] - 210.97) <= 5.0e-3,
        ' / '.join('%.2f' % fac[k] for k in KEYS4))
    arm('Ⓓ② against the unmatched 20.39, 18.64, 30.04 and 72.67',
        abs(fac0['H0'] - 20.39) <= 5.0e-3 and abs(fac0['OM'] - 18.64) <= 5.0e-3
        and abs(fac0['WB'] - 30.04) <= 5.0e-3 and abs(fac0['NS'] - 72.67) <= 5.0e-3,
        ' / '.join('%.2f' % fac0[k] for k in KEYS4))
    arm('Ⓓ③ so every one of the four ROSE, which is (p) and it HOLDS',
        all(fac[k] > fac0[k] for k in KEYS4) and bars['p']['verdict'] == 'HELD',
        'rises of %s' % ', '.join('%.0f%%' % (100.0 * (fac[k] / fac0[k] - 1.0)) for k in KEYS4))
    arm('Ⓓ④ the matched Sigma factor is 44.06 against the unmatched 42.95 -- larger by 2.58 '
        'per cent where the directions rose by 57 to 190, so (r) HOLDS and the sum axis barely moved',
        abs(F['sum']['factor'] - 44.06) <= 5.0e-3 and abs(F0['sum']['factor'] - 42.95) <= 5.0e-3
        and abs(100.0 * (F['sum']['factor'] / F0['sum']['factor'] - 1.0) - 2.58) <= 5.0e-3
        and bars['r']['verdict'] == 'HELD',
        '%.2f against %.2f, +%.2f per cent'
        % (F['sum']['factor'], F0['sum']['factor'],
           100.0 * (F['sum']['factor'] / F0['sum']['factor'] - 1.0)))
    arm('Ⓓ⑤ δ_cr moves 0.0581 sigma across the sum against 0.0582 before -- the sum response is '
        'what the split was NOT contaminating',
        abs(F['sum']['delta'] - 0.0581) <= 5.0e-5 and abs(F0['sum']['delta'] - 0.0582) <= 5.0e-5,
        '%.4f against %.4f' % (F['sum']['delta'], F0['sum']['delta']))
    arm('Ⓓ⑥ no matched factor falls below 10, so (63)\'s (e) stays REFUTED and (q) HOLDS',
        min(fac.values()) >= 10.0 and bars['q']['verdict'] == 'HELD',
        'smallest %.2f on %s' % (min(fac.values()), min(KEYS4, key=lambda k: fac[k])))
    arm('Ⓓ⑦ and the ratio reading tightens to 0.829842 .. 1.128164, median 0.999003, over the '
        'same 524 usable bins with 31 within a sigma of zero',
        abs(F['ratio']['S000']['lo'] - 0.829842) <= 5.0e-7
        and abs(F['ratio']['S000']['hi'] - 1.128164) <= 5.0e-7
        and abs(F['ratio']['S000']['median'] - 0.999003) <= 5.0e-7
        and F['ratio']['S000']['n_usable'] == 524 and F['ratio']['S000']['n_near_zero'] == 31
        and abs(F0['ratio']['S000']['lo'] - 0.697374) <= 5.0e-7
        and abs(F0['ratio']['S000']['hi'] - 1.404166) <= 5.0e-7,
        '%.6f .. %.6f against %.6f .. %.6f'
        % (F['ratio']['S000']['lo'], F['ratio']['S000']['hi'],
           F0['ratio']['S000']['lo'], F0['ratio']['S000']['hi']))

    # ── Ⓔ  (h) -- THE Σ-DRIFT, MEASURED ────────────────────────────────────────────────────────
    print('\n\u24ba  (h) THE \u03a3-DRIFT OF \u03b4_cr\'s OWN RESPONSE, MEASURED AT ONE SETTING')
    arm('Ⓔ① the four first-order drift ratios are 1.3451, 1.9746, 1.4152 and 1.5484',
        abs(drift['H0']['first_order_ratio'] - 1.3451) <= 5.0e-5
        and abs(drift['OM']['first_order_ratio'] - 1.9746) <= 5.0e-5
        and abs(drift['WB']['first_order_ratio'] - 1.4152) <= 5.0e-5
        and abs(drift['NS']['first_order_ratio'] - 1.5484) <= 5.0e-5,
        ' / '.join('%.4f' % drift[k]['first_order_ratio'] for k in KEYS4))
    arm('Ⓔ② the worst is 1.9746 on Om, past its bar of 1.00 by 97.5 per cent and under lcdm\'s 2.58',
        abs(V['worst_first_order_ratio'] - 1.9746) <= 5.0e-5
        and abs(100.0 * (V['worst_first_order_ratio'] - 1.0) - 97.5) <= 5.0e-2
        and V['worst_first_order_ratio'] < 2.58 and abs(V['drift_bar'] - 1.0) <= 5.0e-4,
        '%.4f against a bar of %.2f' % (V['worst_first_order_ratio'], V['drift_bar']))
    arm('Ⓔ③ on Om the response moves 0.1324 sigma on a response of 0.0671',
        abs(drift['OM']['first_order_drift_sigma'] - 0.1324) <= 5.0e-5
        and abs(drift['OM']['first_order_scale_sigma'] - 0.0671) <= 5.0e-5,
        '%.4f on %.4f' % (drift['OM']['first_order_drift_sigma'],
                          drift['OM']['first_order_scale_sigma']))
    arm('Ⓔ④ and the worst drift of 0.2361 sigma accounts for the absolute reading\'s worst miss '
        'of 0.2617',
        abs(V['worst_drift_sigma'] - 0.2361) <= 5.0e-5
        and abs(va['worst_max_sigma'] - 0.2617) <= 5.0e-5
        and V['worst_drift_sigma'] >= 0.5 * va['worst_max_sigma'],
        '%.4f of drift against %.4f of miss' % (V['worst_drift_sigma'], va['worst_max_sigma']))
    arm('Ⓔ⑤ THE REASON r8013 COULD NOT CALL IT IS GONE: its own ratios were 1.0062, 1.0119, '
        '0.9436 and 1.0647 across a setting change, the worst only 6.5 per cent above the bar',
        abs(max(d['first_order_ratio'] for d in V0['drift']) - 1.0647) <= 5.0e-5
        and abs(100.0 * (max(d['first_order_ratio'] for d in V0['drift']) - 1.0) - 6.5) <= 5.0e-2,
        'r8013 worst %.4f against r8019 worst %.4f'
        % (max(d['first_order_ratio'] for d in V0['drift']), V['worst_first_order_ratio']))
    arm('Ⓔ⑥ and the even common vector that forced the withholding fell from 0.9705 sigma to '
        '0.1121, its rms from 0.2980 to 0.0189',
        abs(V0['common_even']['max_sigma'] - 0.9705) <= 5.0e-5
        and abs(V['common_even']['max_sigma'] - 0.1121) <= 5.0e-5
        and abs(V0['common_even']['rms_sigma'] - 0.2980) <= 5.0e-5
        and abs(V['common_even']['rms_sigma'] - 0.0189) <= 5.0e-5,
        '%.4f -> %.4f in max, %.4f -> %.4f rms'
        % (V0['common_even']['max_sigma'], V['common_even']['max_sigma'],
           V0['common_even']['rms_sigma'], V['common_even']['rms_sigma']))
    arm('Ⓔ⑦ so (h) is HELD and it is MEASURED, not NOT MEASURED',
        bars['h']['verdict'] == 'HELD' and B['not_measured'] == 0,
        '%d HELD, %d REFUTED, %d NOT MEASURED of %d'
        % (B['held'], B['refuted'], B['not_measured'], len(B['bars'])))

    # ── Ⓕ  (i) AND (s) -- ⓪ᵇ READ AT THE EIGHT Σ = 0.30 DIRECTIONS ─────────────────────────────
    print('\n\u24bb  \u24ea\u1d47 READ ON BOTH EXPANSIONS AT THE EIGHT \u03a3 = 0.30 DIRECTIONS')
    arm('Ⓕ① the bar is copied from the register, not re-chosen: ACCEPT at 0.10 / 1.0 / 0.10, '
        'REJECT past 0.30 / 9.0, the middle band at 5 and 10',
        abs(V['bar']['accept_sigma'] - 0.10) <= 5.0e-4
        and abs(V['bar']['accept_chi2'] - 1.0) <= 5.0e-4
        and abs(V['bar']['accept_bp'] - 0.10) <= 5.0e-4
        and abs(V['bar']['reject_sigma'] - 0.30) <= 5.0e-4
        and abs(V['bar']['reject_chi2'] - 9.0) <= 5.0e-4
        and abs(V['bar']['factor_sigma'] - 5.0) <= 5.0e-4
        and abs(V['bar']['factor_chi2'] - 10.0) <= 5.0e-4,
        'accept 0.10 / 1.0 / 0.10, reject 0.30 / 9.0, factors 5 and 10')
    arm('Ⓕ② the fractional reading is REJECT at 0.7858 sigma, 3.280 chi2 and 29.8509 bandpower sigma',
        vf['call'] == 'REJECT' and abs(vf['worst_max_sigma'] - 0.7858) <= 5.0e-5
        and abs(vf['worst_chi2'] - 3.280) <= 5.0e-4
        and abs(vf['worst_bp_sigma'] - 29.8509) <= 5.0e-5,
        '%s at %.4f / %.3f / %.4f'
        % (vf['call'], vf['worst_max_sigma'], vf['worst_chi2'], vf['worst_bp_sigma']))
    arm('Ⓕ③ the absolute reading is NEITHER at 0.2617 sigma, 1.980 chi2 and 0.1264 bandpower sigma',
        va['call'] == 'NEITHER' and abs(va['worst_max_sigma'] - 0.2617) <= 5.0e-5
        and abs(va['worst_chi2'] - 1.980) <= 5.0e-4
        and abs(va['worst_bp_sigma'] - 0.1264) <= 5.0e-5,
        '%s at %.4f / %.3f / %.4f'
        % (va['call'], va['worst_max_sigma'], va['worst_chi2'], va['worst_bp_sigma']))
    arm('Ⓕ④ neither is ACCEPT, so (i) HOLDS -- and it misses on all three legs at once, 2.62x '
        'sigma, 1.98x chi2 and 1.26x bandpower',
        vf['call'] != 'ACCEPT' and va['call'] != 'ACCEPT' and bars['i']['verdict'] == 'HELD'
        and abs(va['worst_max_sigma'] / 0.10 - 2.62) <= 5.0e-3
        and abs(va['worst_chi2'] / 1.0 - 1.98) <= 5.0e-3
        and abs(va['worst_bp_sigma'] / 0.10 - 1.26) <= 5.0e-3,
        'REJECT and NEITHER, neither ACCEPT')
    arm('Ⓕ⑤ (s) HOLDS: the middle band, with a factor of 3.26 in the max norm -- BELOW 5 -- and '
        '17.33 in chi2',
        bars['s']['verdict'] == 'HELD' and abs(va['worst_factor_sigma'] - 3.26) <= 5.0e-3
        and abs(va['worst_factor_chi2'] - 17.33) <= 5.0e-3
        and va['worst_factor_sigma'] < 5.0,
        '%.2f in max, %.2f in chi2' % (va['worst_factor_sigma'], va['worst_factor_chi2']))
    arm('Ⓕ⑥ so δ_cr is NOT much smaller than the full-cr-spectrum emulator -- though against '
        'r8013\'s unmatched 0.97 it is 3.35 times better in the max norm',
        abs(V0['verdict']['absolute']['worst_factor_sigma'] - 0.97) <= 5.0e-3
        and abs(va['worst_factor_sigma']
                / V0['verdict']['absolute']['worst_factor_sigma'] - 3.35) <= 5.0e-3,
        '%.2f against %.2f' % (va['worst_factor_sigma'],
                               V0['verdict']['absolute']['worst_factor_sigma']))

    # ── Ⓖ  THE THIRTEEN BARS, AS REGISTERED ────────────────────────────────────────────────────
    print('\n\u24bc  THE THIRTEEN BARS OF (64), ADJUDICATED AND NOT RE-WORDED')
    arm('Ⓖ① all thirteen of (64)\'s bars are adjudicated: (h), (i) and (k) through (u)',
        sorted(bars) == sorted(['h', 'i', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u']),
        '%d bars' % len(bars))
    arm('Ⓖ② 11 HELD, 2 REFUTED, 0 NOT MEASURED',
        B['held'] == 11 and B['refuted'] == 2 and B['not_measured'] == 0,
        '%d / %d / %d' % (B['held'], B['refuted'], B['not_measured']))
    arm('Ⓖ③ the two REFUTED are exactly (m) and (o), both bars this seat expected to HOLD',
        sorted(b for b, v in bars.items() if v['verdict'] == 'REFUTED') == ['m', 'o'],
        '(m) the factor-2 floor, (o) the lensing ceiling')
    arm('Ⓖ④ (k) and (l) are HELD at 0.3699 against 0.4236 and 8.319 against 26.75',
        bars['k']['verdict'] == 'HELD' and bars['l']['verdict'] == 'HELD'
        and abs(0.5 * c0['max_sigma'] - 0.4236) <= 5.0e-5
        and abs(0.5 * c0['chi2'] - 26.748) <= 5.0e-4,
        'bars of %.4f and %.3f' % (0.5 * c0['max_sigma'], 0.5 * c0['chi2']))
    arm('Ⓖ⑤ the register is r8017\'s PREDICTION.md and it is READ, not rewritten',
        os.path.exists(os.path.join(D17, 'PREDICTION.md'))
        and '5bf9f182f' in B['register']
        and not os.path.exists(os.path.join(D19, 'PREDICTION.md')),
        B['register'])
    arm('Ⓖ⑥ and every ⟨①⟩ bar is MEASURED although 60\'s rebank never ran, because the matched '
        'tags were already banked and (65) ① repointed the leg onto them',
        B['not_measured'] == 0 and NOW['every_source_is_an_r8002_twin'] is True
        and 'NOT needed' in RC['rebank_no_longer_needed'],
        '0 NOT MEASURED, 0 instrument solves paid')

    # ── Ⓗ  ② -- THE CONSTRUCTION AND THE FITTING / VALIDATION SPLIT ────────────────────────────
    print('\n\u24bd  \u2461 THE CONSTRUCTION, THE SPLIT AND ITS COST')
    arm('Ⓗ① the construction is the ABSOLUTE residual with a Sigma-dependent response, and the '
        'answer is YES',
        RC['construction'].startswith('YES') and 'ABSOLUTE residual' in RC['construction']
        and 'Sigma-dependent' in RC['construction'],
        RC['construction'][:58] + '...')
    arm('Ⓗ② and the Sigma-dependence is justified by (h) at the matched setting, not by r8013',
        '(h) HOLDS' in RC['why_sigma_dependent'] and '1.97' in RC['why_sigma_dependent'],
        RC['why_sigma_dependent'][:58] + '...')
    arm('Ⓗ③ (t) HOLDS: Sigma = 0.30 is the fitting set and Sigma = 0.15 the validation set, '
        'and both are banked nodes of the leg -- 0.30 with its eight directions, 0.15 at the centre alone',
        bars['t']['verdict'] == 'HELD' and RC['fitting_set'].startswith('Sigma = 0.30')
        and RC['validation_set'].startswith('Sigma = 0.15')
        and abs(P['S015']['sum'] - 0.15) <= 5.0e-4
        and abs(P['S030']['sum'] - 0.30) <= 5.0e-4
        and all(abs(P['%s%s_S030' % (ky, g)]['sum'] - 0.30) <= 5.0e-4
                for ky in KEYS4 for g in ('p', 'm')),
        'fit at 0.30 with eight directions, validate at 0.15')
    arm('Ⓗ④ (u) HOLDS: 16 instrument solves and 8 CAMB solves, plus 4 more for two further sum '
        'nodes -- the same numbers (63) ③ stated',
        bars['u']['verdict'] == 'HELD' and RC['validation_instrument_solves'] == 16
        and RC['validation_camb_solves_here'] == 8 and RC['also_instrument_solves'] == 4
        and RC['unchanged_from_63'] is True,
        '%d + %d + %d' % (RC['validation_instrument_solves'],
                          RC['validation_camb_solves_here'], RC['also_instrument_solves']))
    arm('Ⓗ⑤ and it is NOT ordered and NOT started',
        RC['not_ordered'] is True,
        'not ordered by r8019, not started')

    # ── Ⓘ  THE SCOPE, TESTED ───────────────────────────────────────────────────────────────────
    print('\n\u24be  THE SCOPE, TESTED ON WHAT THIS RECEIPT AND ITS RECORDS DO')
    arm('Ⓘ① NO meV figure, crossing or Sigma_min appears in any record this item wrote',
        not any('meV' in json.dumps(x) for x in (D, F, V, B, NOW)),
        'no limit read anywhere in (65)')
    #: read off this file's OWN parse tree, never off a list retyped here, so the arm cannot be
    #: satisfied by its own words
    mods = set()
    for node in ast.walk(ast.parse(io.open(__file__, encoding='utf-8').read())):
        if isinstance(node, ast.Import):
            mods |= set(a.name.split('.')[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            mods.add(node.module.split('.')[0])
    arm('Ⓘ② this receipt imports NOTHING but the standard library, read off its own parse tree',
        mods == set(['ast', 'glob', 'io', 'json', 'os'])
        and not (mods & set(['camb', 'numpy', 'scipy', 'model3', 'model6', 'score_ttteee',
                             'lensing_like', '_live', 'refit', 'profile_likeforlike'])),
        ', '.join(sorted(mods)))
    arm('Ⓘ③ the reader\'s definition string is r8013\'s own, unchanged',
        D['definition'] == 'delta_b = A_cr * m_cr,b - A_camb * m_camb,b on the 555 kept bins'
        and F['definition'].endswith('r8011/_bars.py verbatim'),
        'definitions carried over verbatim')
    arm('Ⓘ④ and the two revisions\' records are distinct files, so nothing was overwritten',
        D['revision'] == 'r8019' and _read(D13, 'delta_cr.json')['revision'] == 'r8013'
        and os.path.realpath(D19) != os.path.realpath(D13),
        'r8019 beside r8013, both kept')

    print('\n  %d arm(s) ran, %d failed' % (len(_ran), len(_failed)))
    if _failed:
        print('  \u26d4 FAILED: %s' % '; '.join(_failed))
        raise SystemExit(1)
    print('  \u21d2 every arm green: matching N_eff takes 56.3 per cent of \u03b4_cr out of the CMB '
          'half (0.8471 \u2192 0.3699 sigma, 53.496 \u2192 8.319 of chi2) and 0.11 per cent out of '
          'the lensing half (1.2071 \u2192 1.2084 at NSm), every flatness factor rises, the '
          '\u03a3-drift is 1.9746 times its own size against lcdm\'s 2.58, and 11 of 13 registered '
          'bars HELD with (m) and (o) REFUTED and NONE left NOT MEASURED.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
