"""P15 ⌗ r7980 (60) — THE REFERENCE'S PULL PEAKS IN THE **SAME** `ℓ` RANGE AS THE INSTRUMENT'S, THE
ONE THERMODYNAMIC QUANTITY ON WHICH THE TWO CODES DIFFER IS THE **SOUND HORIZON**, AND THE TEMPLATE
FOR THAT QUANTITY CARRIES NEARLY HALF OF `Δ` AND **NINETEEN MILLIONTHS** OF THE PULL.

COMPUTES: nothing physical.  This receipt imports no model, spends no CAMB solve, runs no background,
forms no response and pins no parameter.  Every figure is RE-DERIVED from `r7980`'s own committed
record, and each numeric literal is written INLINE in its own two-sided comparison, because a
module-level name is not a literal the figure gate can see and a one-sided inequality is not a pin.

⛭ WHY IT READS A RECORD.  The projections need `model3` wired with the lensing switch, `RUNG` and
`POL_DIR` read at IMPORT, the `555`-bin Cholesky factors of the whole mask and of four sub-blocks, and
one CAMB solve plus one instrument background run bounded at `2400` s.  ⇒ The receipt rebuilds every
reading from the record so it runs where the suite runs it.

⛭⛭ ** WHAT IT ASSERTS, AND FOUR OF THE ARMS ARE THIS SEAT'S OWN REGISTERED CALLS COMING BACK AGAINST
IT. **
  ⒜ ⛔ `Ⓟ⓵` REFUTED, and the refutation is the answer: under the dense whitening BOTH pulls peak in
    `ℓ 500`-`800` (`+0.80171166` and `+0.56786254`), so `r7978` ②'s two peaks were the pull against
    the SHAPE DIFFERENCE and not against the reference's pull.
  ⒝ The block-diagonal form moves the reference's peak and keeps mine -- and the inference is gated
    **INDETERMINATE** with its reason measured, because within one range the compensators absorb
    essentially all of `Σ` (`6.93e-07` to `7.02e-05` surviving against the whole mask's `0.025956`,
    between `370x` and `37452x` smaller), so the per-range direction is NOT the dense one restricted.
  ⒞ ONE quantity differs: `r_s(z_*)` at `+0.19579` per cent, the damping length agreeing `63x`
    tighter and the timing nearly exact -- and `θ_*` INHERITS it, exactly and not approximately,
    once the projection it is actually built from is the one used.  ⛔ The instrument carries TWO
    projections where CAMB has one -- `D_M` (`+0.00273886` per cent), which `θ_*` is formed from, and
    the damping partner `proj_peak` (`+0.00297` per cent), `2.30073755e-06` apart -- and against
    `D_M` the inheritance is multiplicative at `2.220e-14` and additive to `5.287e-06` per cent.  ⛔ `Ⓣ⓶` REFUTED: `θ_D/θ_*` differs by LESS than `θ_*`, and only because `θ_*` does.
    ⛔ `Ⓣ⓹` REFUTED: the equivalent `N_eff` shift is `+0.002790`, twenty times below the registered
    `0.05`, so `cc66`'s `㊻` ranking of `N_eff` cannot be a thermodynamic `N_eff` difference.
  ⒟ ⛔ **THE TEMPLATE IS CHOSEN BY THE BANK AND NOT BY ITS LABEL.**  `㊻`'s member called `theta*`
    moves the ANGLE at FIXED sound horizon (`r_s` by `3.20e-06` per cent against `θ_*` by
    `+0.10017`), so the acoustic-scale reading of its name is not what it does; selected by each
    member's own banked motion in `(r_s, z_*, projection)` against the direction ② measured, the one
    for the quantity that differs is `N_eff` at `\lvert\cos\rvert = 0.995703`.
  ⒠ It takes `0.458123` of `Δ` and `1.9014e-05` of the pull -- and the near-nothing is the
    RESIDUAL's own (a cosine of `0.000629` against `Δ`'s `0.676848`), not two larger numbers
    cancelling.  ⛔ `Ⓝ⓷` REFUTED: above a survival floor declared before any share was looked at the
    largest is RECFAST's Gaussian correction.

⛔ AND THREE NON-IMPLICATIONS ARE ASSERTED AS GUARDS rather than mentioned:
  ⓵ a template's share is read BESIDE the fraction of its own norm it keeps once the amplitude is
    projected out -- the raw ranking's winner keeps `1.1` per cent of itself, so that ranking is read
    on a REMAINDER and not on a quantity;
  ⓶ the shares are one-at-a-time cosines against a NON-ORTHOGONAL bank, summing to `4.605030` over
    fourteen members, and the members above `N_eff` are not separate directions from it (`H0`
    `0.991454`, `Ω_m` `0.989989`, `theta*` `0.970935`), so the two readings name different members of
    a bank whose members are not independent and NOT two causes; and
  ⓷ three identities are ASSERTED rather than trusted -- CAMB's `θ_* = r_s/`projection, the
    instrument's `θ_* = R_S/D_M`, and `θ_D/θ_* = r_D/r_s`, all three at `0.000e+00` -- which is why
    the table's `0.196` per cent is a sound-horizon difference and not a unit convention.
"""
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R80 = glob.glob(os.path.join(BW, 'r7980_60_*'))[0]
READ, ARMS, FAILS = [], [], []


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


LC = rd(os.path.join(R80, 'locality.json'))
TH = rd(os.path.join(R80, 'thermo.json'))
SZ = rd(os.path.join(R80, 'size.json'))


def main():
    print(__doc__)
    print('=' * 100)

    # ── Ⓢ the stops ────────────────────────────────────────────────────────────────────────────
    print('\n  Ⓢ  THE STOPS, WHICH ARE WHAT MAKE ① A LIKE-FOR-LIKE COMPARISON')
    print('  ' + '-' * 98)
    arm('Ⓢ⓵ BOTH of `cc66`s banks are on THIS mask bin for bin and carry the same data EXACTLY -- '
        '`0.000e+00` relative on each -- and the projections rebuilt there reproduce `r7978`s four '
        'range numbers to `0.000e+00`',
        LC['bank75_bins_identical'] is True and LC['bank77_bins_identical'] is True
        and float(LC['bank75_data_relative']) == 0.0
        and float(LC['bank77_data_relative']) == 0.0
        and float(LC['reproduces_r7978_to']) == 0.0
        and int(LC['bins']) == 555,
        'r7975 %s/%.3e, r7977 %s/%.3e, r7978 %.3e, %d bins'
        % (LC['bank75_bins_identical'], LC['bank75_data_relative'],
           LC['bank77_bins_identical'], LC['bank77_data_relative'],
           LC['reproduces_r7978_to'], LC['bins']))
    arm('Ⓢ⓶ and `cc66`s `delta.npz` carries the objects ③ is about: the pull comes back at '
        '`+0.79143453` and ⒜`s `Δ` at `-0.70424672`, both `r7976`s own numbers',
        abs(SZ['pull'] - 0.79143453) < 1e-08
        and abs(SZ['delta_on_the_direction'] - (-0.70424672)) < 1e-08,
        'pull %+.8f, Δ %+.8f' % (SZ['pull'], SZ['delta_on_the_direction']))

    # ── ① the two pulls by range ───────────────────────────────────────────────────────────────
    print('\n  ①  THE TWO PULLS BY RANGE, AND WHY THE LOCALITY TEST IS INDETERMINATE')
    print('  ' + '-' * 98)
    md, rdn = LC['mine_dense'], LC['ref_dense']
    arm('Ⓐ⓵ ⛔ `Ⓟ⓵` REFUTED AND IT IS THE ANSWER: under the DENSE whitening both pulls peak in '
        '`ℓ 500`-`800` -- mine `+0.80171166`, the reference`s `+0.56786254` -- so `r7978` ②`s two '
        'peaks were the pull against the SHAPE DIFFERENCE and the parting is there, which is the '
        'branch `r7979` ① named as the one that would close the question',
        LC['dense_peak_mine'] == 'ell 500-800' and LC['dense_peak_ref'] == 'ell 500-800'
        and abs(md['ell 500-800'] - 0.80171166) < 5e-08
        and abs(rdn['ell 500-800'] - 0.56786254) < 5e-08
        and abs(LC['dense_total_ref'] - (-0.37377900)) < 5e-08,
        'mine %s %+.8f, reference %s %+.8f, totals %+.8f and %+.8f'
        % (LC['dense_peak_mine'], md['ell 500-800'], LC['dense_peak_ref'],
           rdn['ell 500-800'], LC['dense_total_mine'], LC['dense_total_ref']))
    arm('Ⓐ⓶ and the ranges that are NOT the peak part the two: mine pulls `-0.21858902` in '
        '`30`-`200` and `+0.04308195` in `200`-`500`, the reference `-0.12401890` and `-0.42935558` '
        '-- so the reference penalises in `200`-`500` where mine pays, and `ℓ 2`-`30` holds ZERO '
        'bins and is reported unreadable rather than as a projection of zero',
        abs(md['ell 30-200'] - (-0.21858902)) < 5e-08
        and abs(md['ell 200-500'] - 0.04308195) < 5e-08
        and abs(rdn['ell 30-200'] - (-0.12401890)) < 5e-08
        and abs(rdn['ell 200-500'] - (-0.42935558)) < 5e-08
        and md['ell 200-500'] > 0.0 > rdn['ell 200-500'],
        'mine %+.8f / %+.8f against %+.8f / %+.8f'
        % (md['ell 30-200'], md['ell 200-500'], rdn['ell 30-200'], rdn['ell 200-500']))
    sv, sm = LC['surviving_fraction_by_range'], LC['blockdiag_is_smaller_by']
    arm('Ⓐ⓷ ⛔ AND THE BLOCK-DIAGONAL TEST IS INDETERMINATE WITH ITS REASON MEASURED: within one '
        'range the compensators absorb essentially all of `Σ` -- `6.93e-07` surviving in `30`-`200` '
        'and `7.02e-05` in `800+` against the whole mask`s `0.025956`, between `369.513993x` and '
        '`37451.722714x` smaller -- so the per-range direction is NOT the dense one restricted, and '
        'the reference`s peak moving to `200`-`500` while mine holds is a fact about the RANGES',
        abs(sv['ell 30-200'] - 6.93050791602247e-07) < 1e-15
        and abs(sv['ell 800+'] - 7.024347261539758e-05) < 1e-13
        and abs(LC['whole_mask_surviving'] - 0.025955946074052386) < 1e-12
        and abs(sm['ell 30-200'] - 37451.722714356154) < 5e-06
        and abs(sm['ell 800+'] - 369.5139933665917) < 5e-08
        and LC['blockdiag_peak_mine'] == 'ell 500-800'
        and LC['blockdiag_peak_ref'] == 'ell 200-500'
        and LC['blockdiag_peaks_agree'] is False
        and min(sm.values()) > 369.0 and max(sm.values()) > 37000.0,
        'surviving %.3e..%.3e against %.6f; smaller by %.3fx..%.3fx; peaks %s and %s'
        % (min(sv.values()), max(sv.values()), LC['whole_mask_surviving'],
           min(sm.values()), max(sm.values()), LC['blockdiag_peak_mine'],
           LC['blockdiag_peak_ref']))

    # ── ② the one quantity that differs ────────────────────────────────────────────────────────
    print('\n  ②  ONE QUANTITY DIFFERS, AND THREE IDENTITIES ARE WHY THAT CAN BE SAID')
    print('  ' + '-' * 98)
    T = TH['table']
    DM = TH['instrument']['D_M']
    dDM = (DM / T['the projection [Mpc]']['camb'] - 1.0) * 100.0
    mult = ((1.0 + T['r_s(z_*)  [Mpc]']['per_cent'] / 100.0)
            / (1.0 + dDM / 100.0) - 1.0) * 100.0
    arm('Ⓑ⓵ the ONE quantity that differs is the SOUND HORIZON: `r_s(z_*)` at `+0.19579` per cent '
        'where the timing is `+0.01307`, the damping length `+0.00306` and the projection '
        '`+0.00297`, the damping length agreeing `63x` tighter than the sound horizon does',
        abs(T['r_s(z_*)  [Mpc]']['per_cent'] - 0.1957933117750832) < 1e-12
        and abs(T['z_*']['per_cent'] - 0.013068401456783896) < 1e-14
        and abs(T['r_D  = 1/k_D [Mpc]']['per_cent'] - 0.0030564277695876996) < 1e-15
        and abs(T['the projection [Mpc]']['per_cent'] - 0.0029689440697699965) < 1e-15
        and abs(T['theta_*']['per_cent'] - 0.19304916040778775) < 1e-13
        and TH['largest_difference'] == 'r_s(z_*)  [Mpc]'
        and abs(T['r_s(z_*)  [Mpc]']['per_cent']
                / T['r_D  = 1/k_D [Mpc]']['per_cent'] - 64.0) < 1.5,
        'r_s %+.5f, z_* %+.5f, r_D %+.5f, proj %+.5f, θ_* %+.5f per cent; r_s/r_D %.3fx'
        % (T['r_s(z_*)  [Mpc]']['per_cent'], T['z_*']['per_cent'],
           T['r_D  = 1/k_D [Mpc]']['per_cent'], T['the projection [Mpc]']['per_cent'],
           T['theta_*']['per_cent'],
           T['r_s(z_*)  [Mpc]']['per_cent'] / T['r_D  = 1/k_D [Mpc]']['per_cent']))
    arm('Ⓑ⓵ᵃ ⛔ AND `θ_*` INHERITS IT EXACTLY ONCE THE PROJECTION IT IS BUILT FROM IS THE ONE USED: '
        'the instrument carries TWO projections where CAMB has one -- `D_M = 13956.12709547`, which '
        '`θ_* = R_S/D_M` is formed from, and the damping partner `proj_peak = 13956.15920486`, '
        '`2.30073755e-06` apart -- and against `D_M` (`+0.00273886` per cent) the inheritance is '
        'MULTIPLICATIVE at `2.220e-14` and additive only to `5.287e-06` per cent, so the additive '
        'reading of the table`s own rows is first order and is not the identity',
        abs(DM - 13956.127095471105) < 1e-06
        and abs(TH['instrument']['proj_peak'] / DM - 1.0 - 2.3007375509198624e-06) < 1e-14
        and abs(dDM - 0.0027388640132963715) < 1e-14
        and abs(mult - T['theta_*']['per_cent']) < 1e-12
        and abs((T['r_s(z_*)  [Mpc]']['per_cent'] - dDM)
                - T['theta_*']['per_cent']) < 1e-05,
        'D_M %+.8f per cent; multiplicative apart %.3e, additive %.4e per cent'
        % (dDM, mult - T['theta_*']['per_cent'],
           (T['r_s(z_*)  [Mpc]']['per_cent'] - dDM) - T['theta_*']['per_cent']))
    arm('Ⓑ⓶ ⛔ `Ⓣ⓶` REFUTED: `θ_D/θ_*` differs by `-0.192590` per cent, LESS than `θ_*` does and far '
        'below one per cent -- and it differs ONLY because `θ_*` does, the identity `θ_D/θ_* = '
        '`r_D/r_s` holding at `0.000e+00`',
        abs(T['theta_D/theta_*']['per_cent'] - (-0.192589886147021)) < 1e-12
        and abs(T['theta_D/theta_*']['per_cent']) < abs(T['theta_*']['per_cent'])
        and abs(T['theta_D/theta_*']['per_cent']) < 1.0
        and float(TH['ratio_is_rD_over_rs']) == 0.0,
        'ratio %+.6f against θ_* %+.6f per cent, identity %.3e'
        % (T['theta_D/theta_*']['per_cent'], T['theta_*']['per_cent'],
           TH['ratio_is_rD_over_rs']))
    arm('Ⓑ⓷ ⛔ `Ⓣ⓹` REFUTED AND IT IS CONTENT: the equivalent `N_eff` shift is `+0.00279044`, '
        '`17.91831016x` below the registered `0.05` -- nearly EIGHTEEN times, not twenty -- on '
        'CAMB`s own `dθ_*/dN_eff = -3.53368679e-04` over a `0.1` step -- so `cc66`s `㊻` ranking of `N_eff` cannot be a thermodynamic `N_eff` '
        'difference',
        abs(TH['neff_equivalent'] - 0.002790441707921352) < 1e-14
        and abs(TH['camb_dthetastar_dNeff'] - (-0.00035336867876182773)) < 1e-16
        and abs(TH['camb_Neff_step'] - 0.1) < 1e-12
        and abs(0.05 / TH['neff_equivalent'] - 17.91831015787313) < 5e-08
        and TH['neff_equivalent'] * 17.9 < 0.05,
        'equivalent %+.8f, %.8fx below the registered 0.05'
        % (TH['neff_equivalent'], 0.05 / TH['neff_equivalent']))
    arm('Ⓑ⓸ and the three identities are ASSERTED, not trusted: CAMB`s `θ_* = r_s/`projection, the '
        'instrument`s `θ_* = R_S/D_M` and `θ_D/θ_* = r_D/r_s`, all three at `0.000e+00`, and the '
        'solve reproduces `cc66`s banked `DERIVED::base` `θ_*` at `0.000e+00` -- which is why the '
        '`0.196` per cent is a sound horizon and not a unit convention; `T_CMB` is `2.7255` on both '
        'sides and the instrument`s `N_eff` and `Y_He` are NOT EXPOSED and carried as owed',
        float(TH['camb_thetastar_identity']) == 0.0
        and float(TH['instrument_thetastar_identity']) == 0.0
        and float(TH['ratio_is_rD_over_rs']) == 0.0
        and float(TH['camb_vs_cc66_thetastar_relative']) == 0.0
        and abs(TH['radiation']['camb']['T_CMB'] - 2.7255) < 1e-12
        and abs(TH['radiation']['instrument']['T_CMB'] - 2.7255) < 1e-12
        and TH['radiation']['instrument']['N_eff'] is None
        and TH['radiation']['instrument']['Y_He'] is None
        and int(TH['camb_solves']) == 1 and int(TH['instrument_runs']) == 1,
        '%d solve, %d run; identities %.3e / %.3e / %.3e / %.3e'
        % (TH['camb_solves'], TH['instrument_runs'], TH['camb_thetastar_identity'],
           TH['instrument_thetastar_identity'], TH['ratio_is_rD_over_rs'],
           TH['camb_vs_cc66_thetastar_relative']))

    # ── ③ sizing it ────────────────────────────────────────────────────────────────────────────
    print('\n  ③  THE TEMPLATE FOR THAT QUANTITY, CHOSEN BY THE BANK, AND WHAT IT TAKES')
    print('  ' + '-' * 98)
    DV, PT = SZ['derived_motion'], SZ['per_template']
    arm('Ⓒ⓵ ⛔ THE LABEL WOULD HAVE PICKED THE WRONG MEMBER: `㊻`s `theta*` moves the ANGLE at FIXED '
        'sound horizon -- `r_s` by `3.20141909e-06` per cent against `θ_*` by `+0.10016681` -- so '
        'the acoustic-scale reading of its name is NOT what it does, and its direction agrees with '
        'the difference ② measured at only `0.015100`',
        abs(DV['theta*']['dr_s'] - 3.2014190862771076e-06) < 1e-16
        and abs(DV['theta*']['dtheta_star'] - 0.10016681351234434) < 1e-14
        and abs(DV['theta*']['cos_with_two'] - 0.015099614435183123) < 1e-14
        and abs(DV['theta*']['dr_s']) * 1000.0 < abs(DV['theta*']['dtheta_star']),
        'r_s %.8e, θ_* %+.8f, |cos| %.6f'
        % (DV['theta*']['dr_s'], DV['theta*']['dtheta_star'], DV['theta*']['cos_with_two']))
    arm('Ⓒ⓶ selected instead by each member`s OWN banked motion in `(r_s, z_*, projection)` against '
        'the direction ② measured, the one for the quantity that differs is `N_eff` at '
        '`0.99570272` -- it moves `r_s` by `-0.34594053` per cent with `θ_*` inheriting '
        '`-0.33982361` and the projection nearly flat at `-0.00611692`, the runner-up being `ombh2` '
        'at `0.96316165`',
        SZ['template_picked'] == 'N_eff'
        and abs(DV['N_eff']['cos_with_two'] - 0.9957027232248145) < 1e-14
        and abs(DV['N_eff']['dr_s'] - (-0.3459405333976362)) < 1e-13
        and abs(DV['N_eff']['dtheta_star'] - (-0.33982361292366275)) < 1e-13
        and abs(DV['N_eff']['dprojection'] - (-0.006116920473973442)) < 1e-15
        and abs(DV['ombh2']['cos_with_two'] - 0.9631616481746366) < 1e-14
        and DV['N_eff']['cos_with_two'] > DV['ombh2']['cos_with_two']
        and int(SZ['camb_solves']) == 0,
        'picked %s at %.8f, runner-up ombh2 %.8f, %d solve(s)'
        % (SZ['template_picked'], DV['N_eff']['cos_with_two'], DV['ombh2']['cos_with_two'],
           SZ['camb_solves']))
    arm('Ⓒ⓷ ** AND IT CARRIES NEARLY HALF OF `Δ` AND NINETEEN MILLIONTHS OF THE PULL: ** '
        '`0.45812344` of ⒜`s `Δ` -- `0.67684816` under the other reading of "norm", so the call '
        'does not turn on which was meant -- against `1.90140983e-05` of the instrument`s own pull',
        abs(PT['N_eff']['share_of_delta'] - 0.45812343598830985) < 1e-12
        and abs(PT['N_eff']['cosine_with_delta'] - 0.6768481631712608) < 1e-12
        and abs(PT['N_eff']['share_of_pull'] - 1.9014098347e-05) < 1e-14
        and PT['N_eff']['share_of_delta'] > 0.20
        and PT['N_eff']['cosine_with_delta'] > 0.20
        and abs(PT['N_eff']['share_of_pull']) * 10000.0 < PT['N_eff']['share_of_delta'],
        'Δ %.8f (cosine %.8f) against the pull %.8e'
        % (PT['N_eff']['share_of_delta'], PT['N_eff']['cosine_with_delta'],
           PT['N_eff']['share_of_pull']))
    arm('Ⓒ⓸ and the near-nothing is the RESIDUAL`s own, not two larger numbers cancelling: my '
        'residual`s component along that direction is `-0.01459427`, a cosine of `0.00062861`, '
        'where `Δ`s is `0.67684816`',
        abs(PT['N_eff']['resid_on_it'] - (-0.014594271047998127)) < 1e-12
        and abs(PT['N_eff']['cosine_resid_with_it'] - 0.0006286097513409575) < 1e-15
        and PT['N_eff']['cosine_resid_with_it'] < 0.02
        and PT['N_eff']['cosine_with_delta'] > 0.5,
        'component %+.8f, cosine %.8f against Δ`s %.8f'
        % (PT['N_eff']['resid_on_it'], PT['N_eff']['cosine_resid_with_it'],
           PT['N_eff']['cosine_with_delta']))
    tot = sum(v['share_of_delta'] for v in PT.values())
    arm('Ⓒ⓹ ⛔ `Ⓝ⓷` REFUTED, AND THE RANKING IS READ ON A REMAINDER AND IS MANY-TO-ONE: the largest '
        'share overall is `tau`s `0.95280316` on a direction keeping `0.01136442` of itself once '
        'the amplitude is removed; above a floor of `0.5` declared before any share was looked at '
        'the largest is RECFAST`s Gaussian correction at `0.66645714`, still not `N_eff`; and the '
        'shares sum to `4.60503000` over fourteen members so they partition nothing',
        SZ['largest_share_raw'] == 'tau'
        and abs(PT['tau']['share_of_delta'] - 0.952803157523231) < 1e-12
        and abs(PT['tau']['survives'] - 0.011364417446838807) < 1e-12
        and PT['tau']['survives'] < 0.02
        and SZ['largest_share_above_floor'] == 'recomb AGauss1'
        and abs(PT['recomb AGauss1']['share_of_delta'] - 0.6664571430995422) < 1e-12
        and SZ['largest_share_above_floor'] != SZ['template_picked']
        and abs(tot - 4.605030) < 5e-06 and tot > 1.5
        and int(SZ['templates']) == 14
        and abs(SZ['survive_floor'] - 0.50) < 1e-12,
        'raw `%s` %.8f keeping %.8f; above the floor `%s` %.8f; %d members summing to %.6f'
        % (SZ['largest_share_raw'], PT['tau']['share_of_delta'], PT['tau']['survives'],
           SZ['largest_share_above_floor'],
           PT[SZ['largest_share_above_floor']]['share_of_delta'], SZ['templates'], tot))
    OV = SZ['overlap_with_picked']
    arm('Ⓒ⓺ and the members ABOVE `N_eff` in that ranking are not separate directions from it -- '
        '`H0` at `0.99145395`, `Ω_m` at `0.98998873`, `theta*` at `0.97093454`, `ombh2` at '
        '`0.81447595` -- so the thermodynamic reading and the spectrum reading name different '
        'members of a bank whose members are NOT independent, which is why `Ⓝ⓷`s refutation is '
        'reported as the ranking being many-to-one and NOT as two causes',
        abs(OV['H0'] - 0.9914539523201077) < 1e-12
        and abs(OV['Om'] - 0.9899887268783778) < 1e-12
        and abs(OV['theta*'] - 0.970934540294861) < 1e-12
        and abs(OV['ombh2'] - 0.8144759528966798) < 1e-12
        and sum(1 for k, c in OV.items() if k != 'N_eff' and c > 0.5) >= 7,
        '%d of %d overlap above 0.5'
        % (sum(1 for k, c in OV.items() if k != 'N_eff' and c > 0.5), len(OV) - 1))

    print('\n  read: %s' % ', '.join(sorted(set(READ))))
    print('  %d arm(s), %d failed' % (len(ARMS), len(FAILS)))
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
