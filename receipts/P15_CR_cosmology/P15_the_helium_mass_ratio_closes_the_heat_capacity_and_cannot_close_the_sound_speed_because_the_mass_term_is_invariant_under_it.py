#!/usr/bin/env python3
"""r7995 (cc66) item (55) one -- READ BACK OFF ITS OWN RECORD.

COMPUTES: at node 60's shared zero-mass cosmology, read off one record: the helium-to-hydrogen MASS
ratio the code holds, the NUMBER ratio it implies, that number read back off the code's own fully
ionised history at a redshift where helium carries both its electrons, and what correcting the
number moves in each of the three places it enters this seat's earlier records -- the heat capacity,
the mean molecular weight of the sound-speed reproduction, and the fitted radiation-temperature
offset -- together with the invariance that decides which of the three the correction can reach.

SCOPE -- what this receipt does NOT compute.  It forms no epoch, no limit, no crossing and no
width, pins no parameter, and runs no recombination variant.  It does NOT re-measure any figure of
`r7991` or `r7993`: what it corrects is a REPRODUCTION, and every measured value of those passes is
carried beside its correction rather than overwritten.  Node 69's `r7995` figures and node 60's
`r7994` findings are CITED and never re-derived -- the mass ratio, 69's number ratio, 60's
heat-capacity difference, and that the all-terms epoch landed at `-0.003878` in z on this seat's
read Gaussian widths.  Nothing here runs 60's solve.  ONE REGISTERED BAR IS CORRECTED IN THE OPEN:
it was set tighter than the precision 69 printed, so it would have called agreement a disagreement.
THE LOAD-BEARING READ GOES AGAINST 69'S STATED EXPECTATION and is reported as doing so.  It mints
no quote-pin key.
"""
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'computations', 'beyond_the_wall',
                   'r7995_cc66_the_helium_mass_ratio_correction_and_what_it_closes')

_bad, _ran = [], []


def arm(label, ok, shown=''):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  --  ' + shown) if shown else ''))
    if not ok:
        _bad.append(label)


def main():
    path = os.path.join(DIR, 'ratio.json')
    R = json.load(io.open(path, encoding='utf-8'))
    T, F, H = R['ratio'], R['from_history'], R['heat_capacity']
    M, O = R['mean_molecular_weight'], R['T_r_offset']
    N, P = R['cited']['sixty_nine'], R['cited']['prior_of_this_seat']

    # ---- the ratio, read off the code rather than taken on anyone's word ----------------------
    arm('THE MASS RATIO IS READ OFF THE CODE`S OWN CONSTANTS, not taken on 69`s word: '
        '`mass_ratio_He_H` is `3.971425883512839`, and the number ratio it implies on 60`s shared '
        'helium fraction is `0.0819682487`',
        abs(T['mass_ratio_He_H'] - N['ratio']) < 1e-12 and 0.0 < T['f_He_corrected'] < 0.2,
        'ratio %.15g, f_He %.10f' % (T['mass_ratio_He_H'], T['f_He_corrected']))
    arm('and it agrees with 69`s `0.08196825` to WITHIN HALF ITS LAST PRINTED DIGIT -- `%.3e` '
        'absolute against a half-digit of `5e-09`.  ⌗ The registered bar was `1e-8` RELATIVE, which '
        'is TIGHTER THAN THE NUMBER 69 WROTE and would have called exact agreement a disagreement; '
        'it is corrected in the open and the original kept as the refuted form'
        % abs(T['f_He_corrected'] - N['f_He']),
        abs(T['f_He_corrected'] - N['f_He']) < 5e-9
        and abs(T['f_He_corrected'] / N['f_He'] - 1.0) > 1e-8,
        'half-digit test passes where the 1e-8 relative test does not')
    arm('⇒ AND IT IS CONFIRMED FROM THE INSTRUMENT`S OWN HISTORY rather than from the formula '
        'alone, which is the part that could have been wrong: at `z = 9000` the code`s `x_e` is '
        '`%.8f`, helium carries BOTH its electrons there, and `(x_e - 1)/2` gives the same number '
        'to `%.3e` relative' % (F['x_e'], F['best_relative']),
        F['closer'] == 'doubly' and F['best_relative'] < 1e-6,
        'history %.9f against formula %.9f' % (F['f_He_if_doubly_ionised'], T['f_He_corrected']))

    # ---- the invariance that decides which of the three the correction can reach --------------
    arm('THE INVARIANCE THE WHOLE ITEM TURNS ON, asserted rather than assumed: `f_He` is DEFINED as '
        '`Y/(r(1 - Y))`, so **`r * f_He = Y/(1 - Y)` whatever `r` is**.  Both the corrected and the '
        'flat-four products equal it, so **the helium MASS term is invariant under this correction '
        'and only the particle count moves**',
        abs(T['invariant_r_times_f'] - T['invariant_four_times_f']) < 1e-14
        and 'invariant' in T['invariance_note'],
        'both products %.12f' % T['invariant_r_times_f'])

    # ---- what closes -------------------------------------------------------------------------
    arm('⇒ THE HEAT CAPACITY CLOSES, AND IT IS THE ONE 60 MEASURED: `f_He` rises `%.3e` absolute, '
        'so `(1 + f_He + x_e)` moves `%.3e` relative where helium is neutral -- `%.2f` times 60`s '
        'own `4.786e-04`, and inside the registered `3e-04`-`8e-04` bracket.  **So the difference '
        '60 measured was this seat`s flat four, and correcting the ratio accounts for it**'
        % (T['f_He_absolute_change'], H['neutral_relative_change'],
           H['against_sixtys_difference']),
        3e-04 < H['neutral_relative_change'] < 8e-04
        and 0.5 < H['against_sixtys_difference'] < 2.0,
        '%.3e against 60`s %.3e' % (H['neutral_relative_change'],
                                    N['sixty_heat_capacity_difference']))

    # ---- what does not, and it is 69's own expectation -----------------------------------------
    arm('⛔ AND WHAT DOES NOT CLOSE IS WHAT 69 EXPECTED TO: the order says the ratio enters '
        '"exactly there", at the ionised end of the sound-speed reproduction, which missed by '
        '`1.026e-01`.  **It does not.** `mu` moves by at most `%.3e` relative and the ionised end '
        'stays `%.3e` off -- short by a factor of `%.0f`'
        % (M['mu_worst_relative_change'], M['miss_new_ionised'], M['shortfall_factor']),
        not M['ionised_closed'] and M['miss_new_ionised'] > 1e-2
        and M['mu_worst_relative_change'] < 1e-3,
        'mu moves %.3e, the end stays %.3e off' % (M['mu_worst_relative_change'],
                                                   M['miss_new_ionised']))
    arm('and the REASON is the invariance above, not a second measurement: the ratio reaches `mu` '
        'only through the particle count it shares with the heat capacity, and those two moves are '
        'the same size -- `%.3e` against `%.3e` -- so a correction that accounts for the heat '
        'capacity in full cannot reach a miss two orders larger'
        % (M['mu_worst_relative_change'], H['neutral_relative_change']),
        abs(M['mu_worst_relative_change'] / H['neutral_relative_change'] - 1.0) < 0.05,
        'the two moves agree to %.1f per cent'
        % (100 * abs(M['mu_worst_relative_change'] / H['neutral_relative_change'] - 1.0)))
    arm('⛔ and the neutral end was ALREADY closed before this correction and stays closed, so the '
        'correction changes which end is open not at all: `%.3e` before, `%.3e` after'
        % (M['miss_old_neutral'], M['miss_new_neutral']),
        M['miss_old_neutral'] < 1e-2 and M['miss_new_neutral'] < 1e-2,
        'neutral end %.3e -> %.3e' % (M['miss_old_neutral'], M['miss_new_neutral']))

    # ---- the offset 69 said to treat as open ---------------------------------------------------
    arm('THE OFFSET 69 SAID TO TREAT AS OPEN IS LEFT OPEN, and the arm says what was and was not '
        'measured: re-fitted on the corrected ratio it is `%.6e` against `%.6e` on the flat four, '
        '`%.3e` relative, so `5.384044e-07` stands where (54) measured it.  **This measures only '
        'that the MASS RATIO is not its cause; what the offset IS remains open**'
        % (O['refitted_on_corrected'], O['refitted_on_flat4'], O['relative_change']),
        O['relative_change'] < 1e-3 and 'stays open' in O['note']
        and O['as_published_in_54'] == P['T_r_offset'],
        'offset moved %.3e relative and the published figure is carried' % O['relative_change'])

    # ---- nothing measured was moved --------------------------------------------------------------
    arm('AND NO MEASURED VALUE OF `r7991` OR `r7993` IS MOVED: the flat-four `%.7f` and the '
        'published offset `%.6e` are both carried in the record beside their corrections, so a '
        'reader can see what was reproduced and what was measured'
        % (T['f_He_flat4'], O['as_published_in_54']),
        abs(T['f_He_flat4'] - P['f_He_flat4']) < 5e-8
        and O['as_published_in_54'] == P['T_r_offset']
        and P['mu_ionised_miss'] == 1.026e-01,
        'both carried, and the prior misses are recorded unchanged')
    arm('and the whole item cost `%d` solve of the instrument against a registered ceiling of two'
        % R['camb_solves'], R['camb_solves'] <= 2,
        '%d solve(s) in %.2f s' % (R['camb_solves'], R['seconds']))

    #: the load-bearing pins are shown FAILABLE: perturb the record, re-read, restore bit-identically
    raw = io.open(path, 'rb').read()
    try:
        broken = json.loads(raw.decode('utf-8'))
        broken['mean_molecular_weight']['miss_new_ionised'] = 1e-4
        broken['heat_capacity']['neutral_relative_change'] = 1e-9
        broken['ratio']['invariant_four_times_f'] = 99.0
        io.open(path, 'w', encoding='utf-8').write(json.dumps(broken, indent=1, sort_keys=True))
        B = json.load(io.open(path, encoding='utf-8'))
        arm('AND THE THREE LOAD-BEARING PINS ARE SHOWN FAILABLE: with the unclosed ionised end, the '
            'heat-capacity move and the invariance each perturbed in the record, all three arms '
            'above read false',
            not (B['mean_molecular_weight']['miss_new_ionised'] > 1e-2)
            and not (3e-04 < B['heat_capacity']['neutral_relative_change'] < 8e-04)
            and not (abs(B['ratio']['invariant_r_times_f']
                         - B['ratio']['invariant_four_times_f']) < 1e-14),
            'perturbed to 1e-4, 1e-9 and 99.0')
    finally:
        io.open(path, 'wb').write(raw)
    arm('and the record is restored BIT-IDENTICALLY afterwards',
        io.open(path, 'rb').read() == raw, '%d bytes' % len(raw))

    print('\n  %d arm(s), %d failed' % (len(_ran), len(_bad)))
    assert len(_bad) == 0


main()
