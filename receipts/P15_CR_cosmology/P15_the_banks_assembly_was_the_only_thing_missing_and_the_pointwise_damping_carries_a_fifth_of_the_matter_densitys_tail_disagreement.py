"""P15 ⌗ r7958 (60) — THE BANK'S ASSEMBLY WAS THE ONLY THING MISSING, AND THE POINTWISE DAMPING
CARRIES A FIFTH OF THE MATTER DENSITY'S TAIL DISAGREEMENT.

COMPUTES: nothing physical.  This receipt imports no model, runs no solve and re-fits no parameter.
Every figure below is RE-DERIVED from `r7958`'s own three committed records; the numeric assignments
exist so that the figure gate can see a literal for each printed number, and they are written INLINE
in their own comparisons rather than behind names, because a name is not a literal the gate can see.

⛭ WHY IT READS RECORDS.  The suppression runs and the reference's spectra cost about forty seconds
between them and the bank hashing another two; this receipt rebuilds the share, the row, the
per-directory bank table and the symlink repair from the records, so it runs where the suite runs it.

⛔ AND IT CARRIES FOUR REFUTED REGISTRATIONS AS REFUTED.  `r7958` registered twelve calls before
measuring and four failed: the count of tracked paths under any leg, the peer line's per-file
counts, the first share's size, and which of the two shares is larger.  Each is asserted here in the
form the arithmetic supports, with the registration's fate named beside it.

⛔ AND IT CARRIES A CORRECTION TO THE ORDER'S OWN PREMISE.  `r7957` ruled on the understanding that
the bank the crossings read held files version control did not.  It does not: all ninety-six are
byte-identical to committed bytes, spanning two committed rungs.  The ruling's OUTCOME stands — the
figures of record are unchanged — and its diagnosis is corrected here rather than passed on.
"""
import glob
import io
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R58 = glob.glob(os.path.join(BW, 'r7958_60_*'))[0]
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


BK = json.loads(rd(os.path.join(R58, 'bank.json')))
SH = json.loads(rd(os.path.join(R58, 'share.json')))
GN = json.loads(rd(os.path.join(R58, 'gn.json')))
PRED = rd(os.path.join(R58, 'PREDICTION.md'))


def main():
    print(__doc__)
    print('=' * 100)

    # ══ Ⓑ THE BANK ═════════════════════════════════════════════════════════════════════════════
    print('\nⒷ  THE BANK: WHAT WAS COMMITTED, AND WHAT TURNED OUT NOT TO BE MISSING')
    arm('Ⓑ⓵ the leg is `96` files and `668.7` KiB with NO symlink among them, so committing it owes '
        'no size routing and the exception is in the excepted rule`s own spirit -- that rule exists '
        'to keep absolute symlinks out',
        BK['n_files'] == 96 and abs(BK['total_bytes'] / 1024.0 - 668.7) < 0.05
        and BK['symlinks_in_leg'] == 0,
        '%d file(s), %.1f KiB, %d symlink(s)'
        % (BK['n_files'], BK['total_bytes'] / 1024.0, BK['symlinks_in_leg']))
    arm('Ⓑ⓶ and the exception tracks exactly those `96` and nothing outside them.  ⛔ The '
        'registration said the count under ANY leg would be `96`; it was `108` WHEN MEASURED, '
        'because one leg had carried `12` tracked paths since before the rule existed -- so the '
        'clause was REFUTED of the tree the revision began from and reads true of the tree it '
        'leaves ONLY because `Ⓑ⓹`s unrelated repair landed in the same revision.  The claim that '
        'was meant is the DELTA',
        BK['Bq2_as_registered_held_when_measured'] is False
        and BK['tracked_under_any_leg_before_repair'] == 108
        and BK['tracked_under_this_leg'] == 96
        and len(BK['tracked_under_other_legs']) == 0,
        '%d under this leg, %d elsewhere now, %d under some leg when the revision began'
        % (BK['tracked_under_this_leg'], len(BK['tracked_under_other_legs']),
           BK['tracked_under_any_leg_before_repair']))
    arm('Ⓑ⓷ ⛔ AND THE DIAGNOSIS IS CORRECTED: against the union of every committed bank directory, '
        '`0` of `64` CMB and `0` of `32` lensing files differ -- all `96` are byte-identical to '
        'committed bytes.  The peer line`s `20` and `10` are right about ONE rung: against '
        '`pol_grid_bvel1_nufd_only` alone exactly `20` CMB are unmatched, and `pol_grid_bvel1_nuhier` '
        'holds exactly those `20`.  "the committed rung bank" is many-to-one',
        BK['against_committed_bank']['CMB']['differing'] == 0
        and BK['against_committed_bank']['lensing']['differing'] == 0
        and BK['matches_by_bank_dir'][
            'computations/beyond_the_wall/bank/pol_grid_bvel1_nufd_only']['CMB'] == 44
        and BK['matches_by_bank_dir'][
            'computations/beyond_the_wall/bank/pol_grid_bvel1_nuhier']['CMB'] == 20
        and BK['differing_against_each_bank_alone'][
            'computations/beyond_the_wall/bank/pol_grid_bvel1_nufd_only']['CMB'] == 20,
        'union: 0 differing; `nufd_only` holds 44 and `nuhier` 20; against `nufd_only` alone 20 '
        'are unmatched')
    arm('Ⓑ⓸ the bank is hash-pinned by a manifest digest that is shown to REJECT rather than '
        'asserted to: perturbing one hex digit of one file`s hash changes it',
        BK['bank_digest'] == 'b871809ed80e558303929d1f9dcecb891d87a7bc96d11cc890f4427bd6f77daa'
        and BK['perturbed_digest'] != BK['bank_digest'] and len(BK['manifest']) == 96,
        'digest over %d file(s); the perturbed reduction differs' % len(BK['manifest']))
    arm('Ⓑ⓹ ⛔ an UNREGISTERED finding, repaired in the same revision: `12` tracked symlinks were in '
        'the index and ALL `12` were absolute, every one under this seat`s own earlier leg, carrying '
        'a checkout path as a literal.  No source file reads them, and the index now holds NO '
        'tracked symlink anywhere in the tree',
        len(BK['removed_from_index']) == 12 and BK['tracked_symlinks_now'] == 0
        and not BK['readers_of_those_paths'],
        '%d removed, %d tracked symlink(s) remain, %d source reader(s)'
        % (len(BK['removed_from_index']), BK['tracked_symlinks_now'],
           len(BK['readers_of_those_paths'])))

    # ══ Ⓓ THE SHARE ════════════════════════════════════════════════════════════════════════════
    print('\nⒹ  THE DAMPING`S SHARE OF THE TAIL DISAGREEMENT, CUT STATED')
    arm('Ⓓ⓵ the denominator is a comparable object for the first time: the instrument`s tail '
        '`d ln C/dOmega_m` reads `-2.637914` against the reference`s `-2.294672`, a ratio of '
        '`1.1496`, where the landed pair stood at `106.3768` -- so that factor was the units defect '
        'and nothing else, which is why this item could not be taken before',
        abs(SH['tail_total_dlnC']['instrument|OM'] + 2.637914) < 5e-6
        and abs(SH['tail_total_dlnC']['camb|OM'] + 2.294672) < 5e-6
        and abs(SH['OM_total_ratio_instrument_over_camb'] - 1.1496) < 5e-5,
        'instrument %.6f, CAMB %.6f, ratio %.4f'
        % (SH['tail_total_dlnC']['instrument|OM'], SH['tail_total_dlnC']['camb|OM'],
           SH['OM_total_ratio_instrument_over_camb']))
    arm('Ⓓ⓶ the share on the primary cut is `0.180316` for `Omega_m` and `0.111333` for `H0`, so '
        'the pointwise damping is a MINORITY contributor to both and about four fifths of the '
        '`Omega_m` tail disagreement is elsewhere.  ⛔ The registration put the first below `10` per '
        'cent: REFUTED',
        SH['Dq2_as_registered_holds'] is False
        and abs(SH['share']['visibility FWHM']['OM'] - 0.180316) < 5e-7
        and abs(SH['share']['visibility FWHM']['H0'] - 0.111333) < 5e-7,
        'Omega_m %.6f, H0 %.6f' % (SH['share']['visibility FWHM']['OM'],
                                   SH['share']['visibility FWHM']['H0']))
    arm('Ⓓ⓷ ⛔ and their ORDER is the reverse of the registration`s: `Omega_m`s share is the larger. '
        'REFUTED, and the reason is one label for two objects -- a "worst range by departure" ranks '
        'a parameter`s own departure ACROSS ranges, while this share ranks the damping`s part of it '
        'WITHIN the tail',
        SH['Dq3_as_registered_holds'] is False
        and SH['share']['visibility FWHM']['OM'] > SH['share']['visibility FWHM']['H0'],
        'Omega_m %.6f against H0 %.6f' % (SH['share']['visibility FWHM']['OM'],
                                          SH['share']['visibility FWHM']['H0']))
    arm('Ⓓ⓸ and the share is very nearly CUT-FREE: across five cuts the relative spread is '
        '`1.0000352` and `1.0000109`, because the cut dependence the peer line measured is on the '
        'suppression`s LEVEL and a log derivative of it is nearly free of that weighting',
        abs(SH['cut_spread_factor']['OM'] - 1.0000352) < 5e-8
        and abs(SH['cut_spread_factor']['H0'] - 1.0000109) < 5e-8,
        'spread Omega_m %.7f, H0 %.7f over %d cut(s)'
        % (SH['cut_spread_factor']['OM'], SH['cut_spread_factor']['H0'], len(SH['share'])))
    arm('Ⓓ⓹ the cut is the window where the visibility is at least half its maximum, which lands on '
        '`z` in `\\lvert 984.1, 1176.9\\rvert` with the peak at `1088.9` -- against the peer line`s '
        'banked `\\lvert 981.0, 1178.0\\rvert`, so two seats fix the same cut independently',
        abs(SH['fwhm_z_window'][0] - 984.1) < 0.05
        and abs(SH['fwhm_z_window'][1] - 1176.9) < 0.05
        and abs(SH['z_at_visibility_peak'] - 1088.9) < 0.05,
        'z in [%.1f, %.1f], peak %.1f' % (SH['fwhm_z_window'][0], SH['fwhm_z_window'][1],
                                          SH['z_at_visibility_peak']))
    arm('Ⓓ⓺ and the metric is the tail block`s own: `29` TT bins from `ell = 1504` to `1980`, with '
        'one step per parameter serving BOTH numerator and denominator so residual nonlinearity '
        'divides out of the ratio',
        SH['tail_bins'] == 29 and abs(SH['tail_ell_range'][0] - 1504.0) < 0.5
        and abs(SH['tail_ell_range'][1] - 1980.0) < 0.5
        and abs(SH['steps']['OM'] - 0.005) < 5e-9 and abs(SH['steps']['H0'] - 0.5) < 5e-9,
        '%d bin(s), ell %.0f to %.0f, steps Omega_m %.4f and H0 %.2f'
        % (SH['tail_bins'], SH['tail_ell_range'][0], SH['tail_ell_range'][1],
           SH['steps']['OM'], SH['steps']['H0']))

    arm('Ⓓ⓻ and the three quoted figures the comparison is read against are pinned as the records` '
        'own values rather than printed beside an inequality: the landed ratio `106.3768`, '
        'recomputed from the pair the earlier revision banked, and the peer line`s banked FWHM '
        'window `\lvert 981.0, 1178.0\rvert`',
        abs(SH['r7950_total']['instrument'] / SH['r7950_total']['camb'] - 106.3768) < 5e-5
        and abs(SH['cc66_fwhm_z'][0] - 981.0) < 5e-2
        and abs(SH['cc66_fwhm_z'][1] - 1178.0) < 5e-2,
        'landed ratio %.4f; peer window [%.1f, %.1f]'
        % (SH['r7950_total']['instrument'] / SH['r7950_total']['camb'],
           SH['cc66_fwhm_z'][0], SH['cc66_fwhm_z'][1]))

    # ══ Ⓖ THE ROW ══════════════════════════════════════════════════════════════════════════════
    print('\nⒼ  THE GAUSS-NEWTON ROW AT THE RE-DERIVED POINT')
    arm('Ⓖ⓵ the row reads `H0 -0.122028`, `Omega_m -0.403786`, `omega_b +0.580987`, '
        '`n_s +0.763561`, each within half a printed digit',
        abs(GN['gn_row']['H0'] + 0.122028) < 5e-7 and abs(GN['gn_row']['OM'] + 0.403786) < 5e-7
        and abs(GN['gn_row']['WB'] - 0.580987) < 5e-7
        and abs(GN['gn_row']['NS'] - 0.763561) < 5e-7,
        'H0 %+.6f, Omega_m %+.6f, omega_b %+.6f, n_s %+.6f'
        % (GN['gn_row']['H0'], GN['gn_row']['OM'], GN['gn_row']['WB'], GN['gn_row']['NS']))
    arm('Ⓖ⓶ THE SIGN SURVIVES: `Omega_m` is negative where the reference`s is `+0.56`, three of the '
        'four agree in sign, and the condition number is `4.154896e+02` -- readable, in the band the '
        'repair put it in and not the old stack`s eleven orders above',
        GN['gn_row']['OM'] < 0.0 and GN['sign_agreement']['OM'] is False
        and GN['sign_agreement']['NS'] is True
        and abs(GN['gn_condition'] - 4.154896e+02) < 5e-4,
        'Omega_m %+.6f against +0.56; condition %.6e' % (GN['gn_row']['OM'], GN['gn_condition']))
    arm('Ⓖ⓷ and the point barely matters: every entry moves in the SIXTH decimal against the same '
        'row at the stale vector, so the sign difference is a property of the two codes rather than '
        'of where either was evaluated',
        max(abs(GN['gn_row'][k] - GN['r7954_row'][k]) for k in ('H0', 'OM', 'WB', 'NS')) < 1e-5,
        'worst entry move %.3e' % max(abs(GN['gn_row'][k] - GN['r7954_row'][k])
                                      for k in ('H0', 'OM', 'WB', 'NS')))
    arm('Ⓖ⓸ the reduced blocks are re-read with the earlier revision`s own machinery and the '
        '`Omega_m` conditional at `CMB` TIGHTENS: `0.013856343` against `0.013931374`',
        abs(GN['OM_conditional_CMB'] - 0.013856343) < 5e-10
        and abs(GN['OM_conditional_CMB_r7948'] - 0.013931374) < 5e-10
        and GN['OM_conditional_tightens'] is True,
        '%.9f against %.9f' % (GN['OM_conditional_CMB'], GN['OM_conditional_CMB_r7948']))

    arm('Ⓖ⓹ and the reference`s four entries are pinned as the record`s own quoted values, so none '
        'of the comparison rides on a one-sided inequality: `-0.66`, `+0.56`, `+0.21`, `+0.29`',
        abs(GN['reference_row']['H0'] + 0.66) < 5e-3
        and abs(GN['reference_row']['OM'] - 0.56) < 5e-3
        and abs(GN['reference_row']['WB'] - 0.21) < 5e-3
        and abs(GN['reference_row']['NS'] - 0.29) < 5e-3,
        'H0 %+.2f, Omega_m %+.2f, omega_b %+.2f, n_s %+.2f'
        % (GN['reference_row']['H0'], GN['reference_row']['OM'],
           GN['reference_row']['WB'], GN['reference_row']['NS']))
    arm('Ⓖ⓺ and `r7954`s row at the stale vector is pinned too, since the move above is read '
        'against it: `-0.122030`, `-0.403788`, `+0.580988`, `+0.763560`',
        abs(GN['r7954_row']['H0'] + 0.122030) < 5e-7
        and abs(GN['r7954_row']['OM'] + 0.403788) < 5e-7
        and abs(GN['r7954_row']['WB'] - 0.580988) < 5e-7
        and abs(GN['r7954_row']['NS'] - 0.763560) < 5e-7,
        'H0 %+.6f, Omega_m %+.6f, omega_b %+.6f, n_s %+.6f'
        % (GN['r7954_row']['H0'], GN['r7954_row']['OM'],
           GN['r7954_row']['WB'], GN['r7954_row']['NS']))

    # ══ Ⓝ WHAT WAS READ ════════════════════════════════════════════════════════════════════════
    print('\nⓃ  WHAT THIS RECEIPT READ')
    tracked = subprocess.run(['git', 'ls-files', '--error-unmatch'] + sorted(set(READ)),
                             cwd=ROOT, capture_output=True, text=True)
    arm('Ⓝ⓵ every file this receipt read is TRACKED, so it runs where the suite runs it',
        tracked.returncode == 0, '%d file(s), none untracked' % len(set(READ)))
    for f in sorted(set(READ)):
        print('    %s' % f)
    total = BK['gates_ran'] + SH['gates_ran'] + GN['gates_ran']
    failed = BK['gates_failed'] + SH['gates_failed'] + GN['gates_failed']
    arm('Ⓝ⓶ `17` gates ran across the revision`s THREE modules with none failing -- `5` on the '
        'bank, `7` on the share and `5` on the row -- which is the figure the INDEX row prints',
        total == 17 and failed == 0 and BK['gates_ran'] == 5 and SH['gates_ran'] == 7
        and GN['gates_ran'] == 5,
        '%d + %d + %d = %d gate(s), %d failed'
        % (BK['gates_ran'], SH['gates_ran'], GN['gates_ran'], total, failed))
    #: the fate of each registered clause is recorded as DATA by the module that measured it, so
    #: this arm counts those flags rather than pinning a sentence of the registration's prose
    fates = [BK['Bq2_as_registered_held_when_measured'], SH['Dq2_as_registered_holds'],
             SH['Dq3_as_registered_holds'], BK['Bq2_as_registered_holds_now']]
    arm('Ⓝ⓷ and each refuted registration`s FATE is carried as data by the module that measured it '
        'rather than left to the prose: three flags read false -- the tracked-path count when '
        'measured, the first share`s size, and which share is larger -- and the fourth records that '
        'the first clause reads true of the tree the revision LEAVES, which is the distinction the '
        'label above turns on',
        fates[0] is False and fates[1] is False and fates[2] is False and fates[3] is True,
        'flags: when-measured %s, share size %s, share order %s, after-repair %s'
        % tuple(fates))

    print('\n' + '=' * 100)
    print('  %d arm(s), %d failed' % (len(ARMS), len(FAILS)))
    for b in FAILS:
        print('    FAILED: %s' % b)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
