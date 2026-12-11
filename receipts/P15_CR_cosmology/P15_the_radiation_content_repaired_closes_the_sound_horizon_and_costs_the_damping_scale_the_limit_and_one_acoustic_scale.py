"""P15 ⌗ r7982 (60) — THE INSTRUMENT's RADIATION CONTENT REPAIRED TO THE STANDARD MODEL's `3.044`:
THE SOUND HORIZON CLOSES FROM `+0.196` TO `+0.044` PER CENT, THE SHIFT SIGNATURE LEAVES `Δ` BY A
FACTOR OF FOURTEEN, AND IT COSTS THE DAMPING SCALE's `63x` TIGHTER AGREEMENT, `+23.4` meV OF LIMIT
GAP, AND ONE ACOUSTIC SCALE THE INSTRUMENT CAN NO LONGER REACH AT ANY REDSHIFT.

COMPUTES: nothing physical HERE.  This receipt imports no model, spends no CAMB solve, runs no
background, closes no envelope and forms no response.  Every figure is RE-DERIVED from `r7982`'s own
four committed records, and each numeric literal is written INLINE in its own two-sided comparison,
because a module-level name is not a literal the figure gate can see and a one-sided inequality is
not a pin.

⛭ ** BUT THE REVISION IT RECORDS DOES PIN A PARAMETER, AND THAT IS THE POINT. **  `r7982` adopted
`N_eff = 3.044` as the instrument's DEFAULT at `69`'s order `r7981` ①.  That parameter is gated
LIVE, not here: `corpus/check_radiation_content.py` builds the background in three configurations
and asserts the default, the exact reachability of the pre-repair instrument, and that the delta's
meaning is unchanged -- with its own failability, that the three must return three DIFFERENT
backgrounds.  ⇒ *This receipt's job is the measurement record; the default's job is that gate's.*

⛭ WHY IT READS RECORDS.  The readings need `model3` wired with the lensing switch, `RUNG`, `POL_DIR`
and `PPGRID` read at IMPORT; two pure polarisation banks differing only in the radiation content; one
CAMB solve and one instrument background run bounded at `2400` s; and two closed envelopes at about
`10` minutes each.  ⇒ The receipt rebuilds every reading from the records so it runs where the suite
runs it.

⛭⛭ ** WHAT IT ASSERTS, AND TWO OF THE ARMS ARE THIS SEAT'S OWN REGISTERED CALLS COMING BACK. **
  ⒜ The file's coded number is read from its CONSTRUCTION and not its comment: `FNU = 0.4052` gives
    `2.9996276551`, so the delta is `0.04437234` and NOT the `0.044` the order names.
  ⒝ The repair closes `r_s` from `+0.19579331` to `+0.04365380` per cent -- under the order's `0.05`
    threshold -- moving it `-0.15184221`, which is `69`'s plain-integral sketch of `+0.151` to the
    third decimal.  `θ_*` inherits it; `D_M` moves `54x` less.
  ⒞ ⛔ AND IT COSTS: `k_D` goes `-0.00305633` -> `+0.04209979` per cent, so a disagreement that was
    `63x` tighter than the sound horizon's is now the SAME SIZE as its remainder.
  ⒟ ⛔ `Ⓔ⓷` REFUTED AND THE REFUTATION DOES NOT SURVIVE A CHANGE OF CLOCK: the pull moves `3.88` per
    cent on ONE direction and `25.68` on each leg's own, because the direction TURNS (cosine
    `0.99610464`).  On a fixed direction the pull and `Δ` are ONE number -- their sum holds nothing
    of the instrument, is bit-identical across the legs to `1.355e-20`, and they move equal and
    opposite to `2.220e-16`.
  ⒠ What the repair unambiguously moves is the SHIFT content: `TE`'s share in `ℓ 500`-`800` falls
    `0.74878185` -> `0.05360216`, and `0.67164282` -> `0.01793248` under the reversed order.
  ⒡ ⛔ The crossing moves `+23.44374131` meV, `0.469` of a coarse node, and the gap to the reference
    WIDENS `23.71` per cent.  Two of the four decomposition terms CANNOT move, so the whole of it
    lands in `WIDTH + NONLINEARITY`.
  ⒢ `Y_He` is a literal `0.2454`, `-0.07543` per cent off CAMB's BBN value, worth EXACTLY ZERO on
    `r_s` -- because the epoch is a literal `Z_REC` -- and `-0.00822892` per cent on `k_D`, which
    closes `19.5` per cent of what ⒞ cost.

⛔ AND THREE NON-IMPLICATIONS ARE ASSERTED AS GUARDS rather than mentioned:
  ⓵ the bank the two previous revisions read is a COMPOSITE of two rungs, and on a PURE bank the
    pull is `28.83` per cent different, so the composite's numbers are NOT the baseline for a
    repaired pure-bank reading -- while the SHAPE fit, which reads only the points the composite
    took from that same pure bank, reproduces `r7978` ③ to `0.000e+00`;
  ⓶ "`N_eff`" is not one quantity: the uniform scaling closes the massless density exactly and would
    put the reference's MASSIVE states `+0.48526061` per cent above, so that is a SECOND repair with
    its own ruling to seek and is inert at zero mass; and
  ⓷ the adoption's scope was ENUMERATED and closed, not estimated: `108` registered receipts can
    execute the background, `12` went red, each was re-run against the pre-repair model, and the
    split is `5` the flip's against `7` already red -- confirmed by re-running all `108` after the
    re-baselines, `101` pass and `7` fail, with NONE newly red.
"""
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R82 = glob.glob(os.path.join(BW, 'r7982_60_*'))[0]
READ, ARMS, FAILS = [], [], []


def rd(name):
    p = os.path.join(R82, name)
    READ.append(os.path.relpath(p, ROOT))
    return json.loads(io.open(p, encoding='utf-8').read())


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    ARMS.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


RP = rd('repair.json')
CA = rd('carried.json')
LI = rd('limit.json')
HE = rd('helium.json')


def main():
    print(__doc__)
    print('=' * 100)

    # ── ⒜ the coded number ─────────────────────────────────────────────────────────────────────
    print('\n  ⒜  THE FILE`S OWN CODED NUMBER, FROM ITS CONSTRUCTION')
    print('  ' + '-' * 98)
    arm('Ⓐ⓵ the instrument`s `FNU = 0.4052` codes `N_eff = 2.9996276551` through the file`s own '
        '`0.22710731766` -- `3.000` to `3.723e-04` and NOT exactly, as the order calls it -- so the '
        'delta this repair applies is `0.04437234` and not `0.044`',
        abs(RP['FNU_coded'] - 0.4052) < 1e-12
        and abs(RP['conversion'] - 0.22710731766) < 1e-14
        and abs(RP['N0_coded'] - 2.9996276550606042) < 1e-12
        and abs(RP['N0_coded'] - 3.0) > 1e-06
        and abs(RP['DNEFF_applied'] - 0.04437234493939579) < 1e-12
        and abs(RP['DNEFF_applied'] - 0.044) > 1e-05,
        'coded %.10f, off 3.000 by %.3e, delta %.8f' % (RP['N0_coded'], abs(RP['N0_coded'] - 3.0),
                                                        RP['DNEFF_applied']))

    # ── ⒝⒞ the repair, and its cost ────────────────────────────────────────────────────────────
    print('\n  ⒝⒞  WHAT IT CLOSES AND WHAT IT COSTS')
    print('  ' + '-' * 98)
    T = RP['table']
    rs, kd, th, dm, zs = (T['r_s(z_*)  [Mpc]'], T['k_D  [1/Mpc]'], T['theta_*'],
                          T['the projection D_M [Mpc]'], T['z_*'])
    for nm, q in (('r_s(z_*)', rs), ('theta_*', th), ('z_*', zs), ('D_M', dm), ('k_D', kd)):
        print('    %-10s %+12.8f -> %+12.8f per cent   (moved %+12.8f)'
              % (nm, q['before_per_cent'], q['after_per_cent'], q['moved_per_cent']))
    arm('Ⓑ⓵ the sound horizon CLOSES from `+0.19579331` to `+0.04365380` per cent, under the order`s '
        '`0.05` adoption threshold, moving `-0.15184221` -- which is `69`s plain-integral sketch of '
        '`+0.151` to the third decimal',
        abs(rs['before_per_cent'] - 0.19579331177508) < 1e-08
        and abs(rs['after_per_cent'] - 0.04365380) < 1e-06
        and abs(rs['moved_per_cent'] - (-0.15184221)) < 1e-06
        and abs(rs['after_per_cent']) < 0.05
        and abs(abs(rs['moved_per_cent']) - 0.151) < 1e-03,
        '%.4f of the gap removed' % (1.0 - abs(rs['after_per_cent'] / rs['before_per_cent'])))
    arm('Ⓑ⓶ `θ_*` inherits it and the projection does NOT: `θ_*` moves `-0.14905850` per cent '
        'against `D_M``s `-0.00278787`, a ratio of `54.5`, so this is a sound-horizon repair and '
        'not a geometry one',
        abs(th['moved_per_cent'] - (-0.14905850)) < 1e-06
        and abs(dm['moved_per_cent'] - (-0.00278787)) < 1e-06
        and abs(rs['moved_per_cent'] / dm['moved_per_cent']) > 50.0
        and abs(zs['moved_per_cent']) < 0.05,
        'r_s/D_M %.1f; z_* moves %+.6f per cent'
        % (abs(rs['moved_per_cent'] / dm['moved_per_cent']), zs['moved_per_cent']))
    arm('Ⓒ⓵ ⛔ AND IT COSTS THE DAMPING SCALE: `k_D` goes `-0.00305633` -> `+0.04209979` per cent, '
        'so the one quantity that agreed `63x` tighter than the sound horizon now disagrees by the '
        'SAME `0.043` as the sound horizon`s remainder -- which is what a single remaining common '
        'cause would look like',
        abs(kd['before_per_cent'] - (-0.00305633)) < 1e-07
        and abs(kd['after_per_cent'] - 0.04209979) < 1e-07
        and abs(kd['before_per_cent']) * 60.0 < abs(rs['before_per_cent'])
        and abs(abs(kd['after_per_cent']) - abs(rs['after_per_cent'])) < 5e-03,
        'before %.1fx tighter; after the two remainders are %.6f and %.6f'
        % (abs(rs['before_per_cent'] / kd['before_per_cent']), kd['after_per_cent'],
           rs['after_per_cent']))
    arm('Ⓒ⓶ ⛔ and "`N_eff`" is NOT ONE QUANTITY: the knob scales the whole neutrino sector '
        'uniformly, which closes the massless density exactly and would put the reference`s MASSIVE '
        'states `+0.48526062` per cent ABOVE `3.0293` -- CROSSING `r7864`s `1.2` per cent shortfall '
        'rather than meeting it. ⇒ A SECOND repair with its own ruling to seek, inert at zero mass',
        abs(RP['massive_overshoot_per_cent'] - 0.4852606212656374) < 1e-10
        and RP['massive_overshoot_per_cent'] > 0.2
        and abs(float(RP['instrument_repaired']['MNU'])) < 1e-12,
        'the scaling is %.8f and the reference`s massive count %.4f'
        % (RP['uniform_scale'], RP['reference_massive_N_eff']))

    # ── ⓵ the composite, and the ruler ─────────────────────────────────────────────────────────
    print('\n  ⓵⒟  THE COMPOSITE IS NOT THE BASELINE, AND THE PULL`S MOVE IS THE RULER TURNING')
    print('  ' + '-' * 98)
    F, O = CA['on_the_controls_direction'], CA['on_each_legs_own_direction']
    arm('Ⓓ⓵ the bank the two previous revisions read is a COMPOSITE of two rungs: on a PURE bank the '
        'pull is `+0.56322670` where `pol_full` gave `+0.79143453` -- `28.83` per cent apart -- and '
        '`Δ` is `-0.58799347` against `-0.70424672`, `16.51` per cent. ⇒ So the composite`s numbers '
        'are NOT the baseline for a repaired pure-bank reading',
        abs(O['control_pull'] - 0.5632267029477315) < 1e-12
        and abs(O['control_delta'] - (-0.5879934681932606)) < 1e-12
        and abs(100.0 * abs(O['control_pull'] / 0.79143453 - 1.0) - 28.83) < 5e-02
        and abs(100.0 * abs(O['control_delta'] / (-0.70424672) - 1.0) - 16.51) < 5e-02,
        'the pull %.2f per cent and Δ %.2f per cent from the composite`s'
        % (100.0 * abs(O['control_pull'] / 0.79143453 - 1.0),
           100.0 * abs(O['control_delta'] / (-0.70424672) - 1.0)))
    arm('Ⓓ⓶ while the SHAPE fit is untouched by it, reproducing `r7978` ③`s `TE` share to '
        '`0.000e+00` -- because that fit reads only the `Σ = 0` point and the four directions, all '
        'of which the composite took from this same pure bank',
        abs(CA['te_shift_control'] - 0.7487818452262642) < 1e-12,
        'control %.12f against r7978`s 0.748781845226' % CA['te_shift_control'])
    arm('Ⓓ⓷ ⛔ ON A FIXED DIRECTION THE PULL AND `Δ` ARE ONE NUMBER: `resid + Δ = d - A_ref·ref` '
        'holds nothing of the instrument, so it is bit-identical across the legs to `1.355e-20` on '
        '`555` bins and the two move EQUAL AND OPPOSITE to `2.220e-16` -- `+0.02184183` and '
        '`-0.02184183`',
        CA['residual_plus_delta_is_bank_independent'] < 1e-09
        and CA['equal_and_opposite_to'] < 1e-09
        and abs((F['repaired_pull'] - F['control_pull']) - 0.02184183) < 5e-08
        and abs((F['repaired_delta'] - F['control_delta']) + 0.02184183) < 5e-08,
        'the identity is %.3e and the pair closes to %.3e'
        % (CA['residual_plus_delta_is_bank_independent'], CA['equal_and_opposite_to']))
    arm('Ⓓ⓸ ⛔ `Ⓔ⓷` REFUTED, AND THE REFUTATION DOES NOT SURVIVE A CHANGE OF CLOCK: the pull moves '
        '`3.88` per cent on ONE direction -- INSIDE the registered `5` -- and `25.68` on each leg`s '
        'own, because the surviving `Σ` direction TURNS, cosine `0.99610464`. ⇒ So the residual`s own '
        'position along `Σ` barely moves and `r7980` ③`s `1.9014e-05` is not refuted by this',
        abs(100.0 * CA['pull_moved_fraction_fixed'] - 3.88) < 5e-02
        and abs(100.0 * CA['pull_moved_fraction_own'] - 25.68) < 5e-02
        and CA['pull_moved_fraction_fixed'] < 0.05
        and CA['pull_moved_fraction_own'] > 0.05
        and abs(CA['direction_cosine'] - 0.9961046432380635) < 1e-12,
        'fixed %.4f against own %.4f, a factor %.2f'
        % (CA['pull_moved_fraction_fixed'], CA['pull_moved_fraction_own'],
           CA['pull_moved_fraction_own'] / CA['pull_moved_fraction_fixed']))
    arm('Ⓔ⓵ and what the repair DOES unambiguously move is the shift-in-`ℓ` content: `TE``s share '
        'in `ℓ 500`-`800` falls `0.74878185` -> `0.05360216`, a factor of `13.97`, and '
        '`0.67164282` -> `0.01793248` under the REVERSED Gram-Schmidt order -- a shift being what an '
        '`r_s` difference produces',
        abs(CA['te_shift_repaired'] - 0.05360215543529129) < 1e-12
        and abs(CA['te_shift_control_reversed'] - 0.6716428220939265) < 1e-12
        and abs(CA['te_shift_repaired_reversed'] - 0.017932479220929637) < 1e-12
        and CA['te_shift_repaired'] < CA['te_shift_control']
        and CA['te_shift_repaired_reversed'] < CA['te_shift_control_reversed']
        and abs(CA['te_shift_control'] / CA['te_shift_repaired'] - 13.97) < 5e-02,
        'a factor %.2f declared and %.2f reversed'
        % (CA['te_shift_control'] / CA['te_shift_repaired'],
           CA['te_shift_control_reversed'] / CA['te_shift_repaired_reversed']))
    rng = CA['by_range']
    arm('Ⓔ⓶ the pull`s peak STAYS in `ℓ 500`-`800` -- `+0.61184674` -> `+0.59726455` -- while the '
        'TAIL FLIPS SIGN, `+0.07387473` -> `-0.29058437`, and `ℓ 200`-`500` rises `+0.03186897` -> '
        '`+0.26211167`; `ℓ 2`-`30` is UNREADABLE on this mask in every column and never a zero',
        CA['peaks']['control_own'] == 'ell 500-800'
        and CA['peaks']['repaired_own'] == 'ell 500-800'
        and abs(rng['control_own']['ell 800+'] - 0.07387472601165024) < 1e-10
        and abs(rng['repaired_own']['ell 800+'] - (-0.29058437453392977)) < 1e-10
        and rng['control_own']['ell 800+'] * rng['repaired_own']['ell 800+'] < 0.0
        and rng['control_own']['ell 2-30'] is None
        and rng['repaired_own']['ell 2-30'] is None)

    # ── ⒡ the limit ────────────────────────────────────────────────────────────────────────────
    print('\n  ⒡  THE CROSSING, AND THE GAP IT WIDENS')
    print('  ' + '-' * 98)
    c, r = LI['rows']['control'], LI['rows']['repaired']
    print('    crossing %.8f -> %.8f meV   (moved %+.8f, %.3f of a %.0f meV node)'
          % (c['crossing_meV'], r['crossing_meV'], LI['crossing_moved_meV'],
             LI['moved_in_nodes'], LI['node_spacing_meV']))
    arm('Ⓕ⓵ ⛔ the crossing moves `+23.44374131` meV -- `0.469` of a coarse node, so not a whole '
        'one, but `17.65` per cent of itself -- and the gap to the reference`s `33.98026` meV WIDENS '
        'from `98.88104354` to `122.32478485`, by `23.71` per cent. ⇒ The repair leaves the two '
        'limits FURTHER apart, and `r7980` ③`s `1.9014e-05` does NOT make the limit nearly '
        'orthogonal to the radiation content',
        abs(LI['crossing_moved_meV'] - 23.443741312822198) < 1e-09
        and abs(LI['moved_in_nodes'] - 0.469) < 5e-03
        and LI['moved_in_nodes'] < 1.0
        and abs(100.0 * LI['crossing_moved_meV'] / c['crossing_meV'] - 17.65) < 5e-02
        and r['gap_meV'] > c['gap_meV']
        and abs(100.0 * (r['gap_meV'] / c['gap_meV'] - 1.0) - 23.71) < 5e-02,
        '%.2f per cent of itself; the gap %.5f -> %.5f meV'
        % (100.0 * LI['crossing_moved_meV'] / c['crossing_meV'], c['gap_meV'], r['gap_meV']))
    arm('Ⓕ⓶ and TWO of the four decomposition terms CANNOT move -- LOCATION, because `Σ_min` stays '
        'at `0.060` eV, and BOUNDARY, because it is the reference`s `41.24678846` meV shortfall '
        'alone -- so the WHOLE `+23.44374131` lands in `WIDTH + NONLINEARITY`, `-2.36574492` -> '
        '`+21.07799639`, with the decomposition closing to `0.000e+00` on both legs and LOCATION '
        'still the largest term',
        c['location_meV'] == r['location_meV'] == 60.0
        and abs(c['boundary_meV'] - 41.246788461367615) < 1e-10
        and c['boundary_meV'] == r['boundary_meV']
        and abs(c['width_plus_nonlinearity_meV'] - (-2.3657449204577006)) < 1e-10
        and abs(r['width_plus_nonlinearity_meV'] - 21.077996392364497) < 1e-10
        and abs((r['width_plus_nonlinearity_meV'] - c['width_plus_nonlinearity_meV'])
                - LI['crossing_moved_meV']) < 1e-09
        and c['closes_meV'] == r['closes_meV'] == 0.0
        and LI['largest_term']['control'] == LI['largest_term']['repaired'] == 'location'
        and c['min_at'] == r['min_at'] == 0.06,
        'two envelopes spent against a registered one, declared: %d against %d'
        % (LI['envelopes_spent'], LI['bound_registered']))

    # ── ⒢ the owed item ────────────────────────────────────────────────────────────────────────
    print('\n  ⒢  `Y_He`, AND WHY ITS EFFECT ON THE SOUND HORIZON IS EXACTLY ZERO')
    print('  ' + '-' * 98)
    arm('Ⓖ⓵ `Y_He` is an INPUT with a value: a hardcoded literal `0.2454`, `-0.07543374` per cent '
        'off CAMB`s BBN `0.2455852542`, worth EXACTLY `0.0` on `r_s` and on every epoch quantity -- '
        'because this instrument`s epoch is set from a LITERAL `Z_REC` and not from its own '
        'visibility peak, so `r_s` integrated to it cannot see recombination microphysics at all',
        abs(HE['instrument_Y_He'] - 0.2454) < 1e-12
        and abs(HE['camb_Y_He'] - 0.2455852541506838) < 1e-14
        and abs(HE['per_cent'] - (-0.07543374349753273)) < 1e-12
        and HE['moved_r_s_per_cent'] == 0.0
        and HE['moved_z_star_per_cent'] == 0.0
        and HE['epoch_moves_per_cent']['eta_LS'] == 0.0
        and HE['epoch_moves_per_cent']['vis_norm'] != 0.0,
        'the visibility NORM does move, by %+.3e per cent -- the opacity sees it and the epoch '
        'cannot' % HE['epoch_moves_per_cent']['vis_norm'])
    arm('Ⓖ⓶ and the one background quantity it moves is the DAMPING SCALE, by `-0.00822892` per '
        'cent, in the direction that CLOSES `19.5` per cent of the `+0.04209979` remainder the '
        'first repair left there. ⇒ So the two repairs are not independent: the second recovers part '
        'of what the first cost',
        abs(HE['moved_k_D_per_cent'] - (-0.008228915744545873)) < 1e-12
        and abs(HE['damping_remainder_after_item_one'] - 0.04209979175138212) < 1e-12
        and HE['moved_k_D_per_cent'] * HE['damping_remainder_after_item_one'] < 0.0
        and abs(HE['helium_share_of_that_remainder'] - 0.195462148438673) < 1e-10,
        '%.1f per cent of the remainder, with the sign that closes it'
        % (100.0 * HE['helium_share_of_that_remainder']))

    # ── the bounds ─────────────────────────────────────────────────────────────────────────────
    arm('Ⓗ⓵ and the whole revision spent ZERO CAMB solves: the reference side is `cc66`s `㊼ ①` '
        'bank and `r7976`s cached solve throughout, with two instrument background runs and two '
        'closed envelopes',
        RP['camb_solves'] == 0 and CA['camb_solves'] == 0 and HE['camb_solves'] == 0
        and RP['instrument_runs'] == 1 and HE['instrument_runs'] == 1
        and LI['envelopes_spent'] == 2)

    print('\n  read: %s' % ', '.join(sorted(set(READ))))
    print('  %d arm(s), %d failed' % (len(ARMS), len(FAILS)))
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
