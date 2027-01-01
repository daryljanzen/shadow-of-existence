#!/usr/bin/env python3
# COMPUTES: nothing
r"""r8028 (60) — the reference has NO single eV per `ω_ν h²`, `92.98510750` is a `'degenerate'`
LADDER MEAN and not a conversion, and in the damping tail half of `δ(0)` answers to no ingredient
the bank holds.

** THE CLAIM, IN ONE SENTENCE. **  Under the build the comparison actually runs — `_live.solve`'s
`num_massive_neutrinos = 3`, `neutrino_hierarchy = 'normal'`, camb `2.0.4` — CAMB returns
`93.035377` to `93.042077` eV per `ω_ν h²` across the ladder of record's five sums and DRIFTS with
the sum, no setting of that interface returns `92.98510750` at any rung, and that figure is
reproduced to `1e-12` as `1/mean(ω_ν/Σ)` over four rungs of cc66's `r7983` `'degenerate'` ladder;
the conclusion it served survives at `0.049` to `0.116` meV, and `r7988`'s bracketing clause is
STRENGTHENED, the derivation now sitting `3.16` to `3.45` times further from the reference than the
coded literal where the superseded figure made it `1.81`.

⛔ ** THIS RECEIPT PINS NO PARAMETER. **  `COMPUTES: nothing`.  Every arm asserts either a fact
about a SOURCE TREE (what a comment says, what literal a statement carries, which files mention a
switch) or an internal consistency of the JSON this revision wrote beside it.  No limit is read
off the instrument, nothing is re-solved, and no quote-pin key is minted.

⚠ ** WHAT THIS RECEIPT DELIBERATELY DOES NOT IMPORT. **  `_limit`, `model3`, `model6` and `_live`
all require `POL_DIR` / `PPGRID` to point at `r8002_60_*/_legs/repaired`, a DERIVED assembly farm
excluded by `.gitignore` — the class that reddened `r7916`'s receipt at CI where the data is
present locally.  Every arm reads a tracked bank, a parse tree, or this revision's own committed
JSON, and never the farm.

⚠ ** WHICH `δ(0)`.  **  `Ⓔ` is in the stem because the label is MANY-TO-ONE and the hedge is
load-bearing: `r7977 (cc66)` banked a `δ(0)` whose whitened norm is `7.331` and the live one's is
`1.383`, at a cosine of `0.154` over all bins and `−0.337` on the tail.  They are two objects under
one name, separated by `r7982`'s `N_eff`, `r7986`'s epoch and `Y_He`, `r7996`'s recombination
chain, `r8000`'s helium channels and `r8002`'s epoch retirement.  An arm that fitted the banked
vector and called the shares `δ(0)`'s would be describing an object the repairs removed.

⚠ ** THE BLOB MOVED AND THE CLASS WAS SWEPT, NOT ASSUMED. **  `⓪` edits a COMMENT, which still
changes the instrument's git object name.  `Ⓐ④` enumerates the receipts that recompute that name
live, over BOTH spellings of doing so.

⚠ ITS FIRST FORM WAS WRONG AND CI FOUND THE MEMBER IT MISSED.  It matched `hash-object` alone and
so counted three, while `P15_the_composite_...` builds the same name from the same bytes with
`hashlib.sha1` and was never looked at; two of that receipt's arms and one pin-board figure went
red on this revision's comment edit, after this arm had reported the class enumerated.  The sweep
now covers both spellings and reads SIX -- it had missed THREE, not one.  ⛔ And the claim that followed it -- that none of the
class requires the name to equal a banked digest -- was FALSE and is withdrawn: one of them did,
and the repair was to ask whether the two files are the same PROGRAM, by parse tree, rather than
whether they are the same bytes.  *Counting a class is not clearing it; only running it is.*
"""
import ast
import glob
import io
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
INSTR = os.path.join(BW, 'ACOUSTIC_two_arm.py')
R28 = glob.glob(os.path.join(BW, 'r8028_60_*'))
R23 = glob.glob(os.path.join(BW, 'r8023_cc66_*'))
R77 = glob.glob(os.path.join(BW, 'r7977_cc66_*'))

fails = []
_RAN = []


def arm(name, ok, detail=''):
    print('  %s %s%s' % ('PASS' if ok else 'FAIL', name, ('   [%s]' % detail) if detail else ''))
    _RAN.append(name)
    if not ok:
        fails.append(name)


def src(path):
    return io.open(path, encoding='utf-8', errors='replace').read()


def jload(path):
    return json.load(io.open(path, encoding='utf-8'))


def main():
    print('r8028 (60): the reference has no single conversion, and half the tail`s delta(0) '
          'answers to nothing the bank holds')
    if not (R28 and R23 and R77):
        arm('Ⓩ the revisions this receipt reads are present', False,
            'r8028 %d r8023 %d r7977 %d' % (len(R28), len(R23), len(R77)))
        return 1
    r28, r23, r77 = R28[0], R23[0], R77[0]
    CV = jload(os.path.join(r28, 'conv.json'))
    TL = jload(os.path.join(r28, 'tail.json'))
    S = src(INSTR)

    # ------------------------------------------------------- Ⓐ what the instrument now says
    print('\n  Ⓐ  THE INSTRUMENT`S OWN COMMENT, READ OFF THE FILE')
    print('  ' + '-' * 98)
    #: ⚠ THE COMMENT BLOCK IS LOCATED OFF THE PARSE TREE, NOT BY SEARCHING FOR ITS OWN WORDS.
    #:   `ONU`'s assignment is found as an AST node and the contiguous comment lines immediately
    #:   above it are the block; nothing about where the block STARTS is asserted by quoting it.
    #:   A receipt that sliced on `'`93.14` IS A PHYSICS VALUE'` would be pinning two sentences it
    #:   does not mean to make claims about just to find the one it does.
    tree = ast.parse(S)
    LINES = S.split('\n')
    _onu_ln = [n.lineno for n in ast.walk(tree)
               if isinstance(n, ast.Assign)
               and any(getattr(t, 'id', '') == 'ONU' for t in n.targets)]
    i = (_onu_ln[0] - 1) if _onu_ln else 0
    j = i
    while j > 0 and LINES[j - 1].lstrip().startswith('#'):
        j -= 1
    #: ⚠ and the block is then taken as a SLICE OF THE FILE'S OWN BYTES, `S[a:b]`, not as a
    #:   re-join of a line list: the corpus's quote-pin instrument follows a haystack back to the
    #:   `src(path)` that read it, and `'\n'.join(LINES[j:i])` breaks that trace -- which would
    #:   silently take the three string tests below OUT of the adjudicated class rather than put
    #:   them in it.  Measured, not assumed: with the re-join the instrument reported ONE pin in
    #:   this file; with the slice it reports all of them.
    a = sum(len(x) + 1 for x in LINES[:j])
    b = sum(len(x) + 1 for x in LINES[:i])
    head = S[a:b]
    arm('Ⓐ① the comment no longer calls `92.98510750` the reference`s own construction, and says '
        'in so many words that it is NOT the reference`s figure',
        ("the reference's own construction gives `92.98510750`" not in head)
        and ('IS NOT IT' in head) and ('LADDER STATISTIC' in head),
        '%d comment line(s) above the ONU assignment; the superseded clause is gone and the '
        'correction is stated' % (i - j))
    arm('Ⓐ② the comment carries BOTH endpoints of the measured interval and says the conversion '
        'DRIFTS, so no reader can take one number off it',
        ('93.035377' in head) and ('93.042077' in head) and ('DRIFT' in head.upper()),
        'the interval is stated as an interval')
    #: ⚠ the literal is read off the PARSE TREE, not the text: `r7989`'s ruling 2 is about the
    #:   value the code divides by, and a comment cannot satisfy or break it.
    onu = [n for n in ast.walk(tree)
           if isinstance(n, ast.Assign) and any(getattr(t, 'id', '') == 'ONU' for t in n.targets)]
    lits = [float(x.value) for a in onu for x in ast.walk(a)
            if isinstance(x, ast.Constant) and isinstance(x.value, float)]
    arm('Ⓐ③ ⛔ and the CODED literal is untouched -- `93.14` still divides `MNU`, by `r7989``s '
        'ruling 2, which `⓪` reinforces rather than revisits',
        len(onu) == 1 and any(abs(v - 93.14) < 5e-12 for v in lits),
        '%d ONU assignment(s); literals %s' % (len(onu), lits))
    #: the reddening class the comment edit opens, enumerated rather than assumed
    #: ⚠ THIS FILE IS EXCLUDED FROM ITS OWN SWEEP, and the exclusion is named rather than silent:
    #:   the sweep's own pattern occurs in the line that writes it, so a receipt that did not
    #:   exclude itself would be counting its own source as a member of the class it is auditing.
    SELF = os.path.basename(os.path.abspath(__file__))
    #: ⚠⚠ THIS SWEEP WAS WRONG WHEN IT FIRST RAN, AND CI FOUND THE MEMBER IT MISSED.  It looked for
    #:   `hash-object` alone, so it equated "recomputes the instrument's object name" with ONE
    #:   SPELLING of doing so -- and `P15_the_composite_...` computes the same name from the same
    #:   bytes with `hashlib.sha1(b'blob %d\x00' ...)`, which the pattern never looked for.  Two
    #:   of that receipt's arms and one of its pin-board figures then went red on `⓪`'s comment
    #:   edit, after this arm had reported the class enumerated.
    #:   ⛭ *Before two stretches are identified by a label, check how many-to-one the label is:*
    #:     the label was the behaviour, the pattern was one way of writing it, and the arm read
    #:     the second as the first.
    #:   ⛔ AND THE DEEPER CORRECTION IS THAT COUNTING IS NOT CLEARING.  An enumeration says which
    #:     receipts are in the class; only RUNNING them says whether the class is inert.  This arm
    #:     now claims the first and no longer implies the second -- `r8028`'s own record carries
    #:     the outcome of running them, which is where a claim of inertness belongs.
    SPELLINGS = ('hash-object', "b'blob %d")
    liveblob = []
    for p in sorted(glob.glob(os.path.join(HERE, '*.py'))):
        t = src(p)
        if os.path.basename(p) == SELF:
            continue
        if any(k in t for k in SPELLINGS) and 'ACOUSTIC_two_arm' in t:
            liveblob.append(os.path.basename(p))
    #: ⚠⚠ AND IT WAS WRONG A SECOND TIME, IN THE OTHER DIRECTION: the arm pinned `len(liveblob)`
    #:   to `6`, which is not the clause it reasons from.  The argument needs the enumeration to be
    #:   COMPLETE -- every member present is listed -- and this file excluded from it.  A count is
    #:   a proxy for completeness that answers a DIFFERENT question, and the two part company the
    #:   moment the class legitimately grows: `r8030`'s receipt recomputes the same name over the
    #:   same bytes, so it is a true member, and the count reddened on a correct enumeration.  The
    #:   class also grows from lines other than this one, so an exact count makes every seat's next
    #:   receipt a red here.
    #:   ⛭ *A gate must assert the clause its argument reasons FROM.*  So the six members this arm
    #:     was built against are pinned BY NAME, which still catches a member LEAVING the class --
    #:     the undercount CI caught the first time -- while a member arriving is reported and not
    #:     failed.  Naming them is also the thing the arm claims to do.
    FOUNDING = (
        'P15_the_calibrated_case_on_the_references_own_ruler_is_ninety_meV_and_the_damping_tail'
        '_carries_none_of_the_gap.py',
        'P15_the_composite_the_limit_reads_spans_two_instruments_and_the_zero_nodes_carries_neither'
        '_repair.py',
        'P15_the_damping_scales_omega_m_response_is_a_reading_and_not_the_redshift_and_no_term_makes'
        '_the_expansion_rate_the_expensive_compensator.py',
        'P15_the_epoch_retires_and_the_limit_reads_258_meV_on_the_cmb_half_while_the_lensing_half'
        '_cannot_bound_the_sum_at_all.py',
        'P15_the_fitted_comb_moves_nine_times_less_than_the_scale_that_rules_it_so_the_one_rate'
        '_takes_the_comb_from_299_1_to_298_94.py',
        'P15_the_recorded_parameter_widths_carry_the_step_once_too_many_and_the_bank_holds_the_total'
        '_matter_density.py',
    )
    absent = [q for q in FOUNDING if q not in liveblob]
    joined = [q for q in liveblob if q not in FOUNDING]
    arm('Ⓐ④ the receipts that recompute the instrument`s object name LIVE are enumerated over BOTH '
        'spellings of doing so -- the tool and the hash built by hand -- every one of the six this '
        'arm was built against is still in the class, and this receipt is not among them; the class '
        'is NAMED here, and whether it is inert is settled by running it',
        not absent and SELF not in liveblob,
        ('%d of the six founding member(s) have LEFT the class: %s'
         % (len(absent), ', '.join(q[:34] for q in absent))) if absent else
        ('%d receipt(s) over %d spelling(s), the six founding plus %d joined since: %s'
         % (len(liveblob), len(SPELLINGS), len(joined),
            ', '.join(q[:34] for q in joined) if joined else 'none')))

    # ------------------------------------------------------- Ⓑ the measurement's own arithmetic
    print('\n  Ⓑ  THE CONVERSION, AS MEASURED (conv.json)')
    print('  ' + '-' * 98)
    arm('Ⓑ① on the ladder of record`s own five rungs CAMB returns `93.03537717` to `93.04207716`, '
        'a rescale of `+0.10524575` to `+0.11245489` per cent against the coded `93.14`',
        abs(CV['ev_live_ladder_min'] - 93.03537716653207) < 5e-9
        and abs(CV['ev_live_ladder_max'] - 93.04207716373088) < 5e-9
        and abs(CV['rescale_ladder_per_cent_min'] - 0.10524575466732689) < 5e-11
        and abs(CV['rescale_ladder_per_cent_max'] - 0.11245489259494867) < 5e-11,
        '%.8f to %.8f' % (CV['ev_live_ladder_min'], CV['ev_live_ladder_max']))
    arm('Ⓑ② it DRIFTS: the nine rungs probed are not one value, and the spread is wider than the '
        'gap this revision is correcting',
        CV['ev_live_max'] - CV['ev_live_min'] > 1e-3
        and len(CV['ev_live']) == 9,
        '%d rung(s), spread %.8f eV' % (len(CV['ev_live']), CV['ev_live_max'] - CV['ev_live_min']))
    #: ⚠ ENUMERATED, not asserted: five interface settings x nine rungs, and the banked figure is
    #:   returned at NONE of them.  A defence against "some setting gives it" has to enumerate the
    #:   settings it may produce.
    allv = [v for row in CV['ev_variants'].values() for v in row] + \
           [r['ev'] for r in CV['ev_live']]
    arm('Ⓑ③ ⛭ and NO setting of that interface returns the banked figure at any rung -- five '
        'settings enumerated, not one asserted',
        len(CV['ev_variants']) == 5
        and min(abs(v - 92.98510749970866) for v in allv) > 1e-3,
        '%d setting(s), %d read(s); the closest comes within %.6e eV'
        % (len(CV['ev_variants']), len(allv),
           min(abs(v - 92.98510749970866) for v in allv)))
    arm('Ⓑ④ the figure IS reproduced, as `1/mean(omega_nu/Sigma)` over cc66`s own `r7983` ladder, '
        'to better than `1e-11` -- so it is a LADDER MEAN over a `degenerate` build',
        abs(CV['cc66_reciprocal_mean'] - 92.98510749970866) < 5e-12
        and len(CV['cc66_ladder']) == 4
        and all(int(r['eigen']) == 1 for r in CV['cc66_ladder']),
        'reciprocal mean %.14f over %d rung(s), every one at a single eigenstate'
        % (CV['cc66_reciprocal_mean'], len(CV['cc66_ladder'])))
    arm('Ⓑ⑤ and the `0.05026967` eV between it and the live floor is `74.65` per cent the one rung '
        'at `Sigma = 0.030` -- which the comparison`s ladder does not carry -- and `25.35` per cent '
        'the build',
        abs(CV['gap_to_the_ladder_floor'] - 0.05026967) < 5e-8
        and abs(CV['gap_share_lowest_rung'] - 0.7465406009700158) < 5e-10
        and abs(CV['gap_share_the_build'] - 0.25345939902998416) < 5e-10,
        '%.8f eV, %.4f / %.4f' % (CV['gap_to_the_ladder_floor'],
                                  CV['gap_share_lowest_rung'], CV['gap_share_the_build']))
    arm('Ⓑ⑥ the drift`s asymptote is the interface`s own `neutrino_mass_fac / (N_eff/3)^0.75` = '
        '`93.04250326` at `3.044`, and the banked figure implies `N_eff = 3.0465055`, which '
        'NEITHER code carries',
        abs(CV['asymptote_at_3p044'] - 93.04250326053935) < 5e-9
        and abs(CV['neutrino_mass_fac'] - 94.06410581217612) < 5e-9
        and abs(CV['implied_Neff_of_banked'] - 3.046505500389485) < 5e-12,
        'asymptote %.8f, implied N_eff %.9f'
        % (CV['asymptote_at_3p044'], CV['implied_Neff_of_banked']))
    arm('Ⓑ⑦ ⛭ `r7988``s bracketing clause SURVIVES and is strengthened: the live interval still '
        'sits between `92.704706` and `94.064375`, and the derivation is now `3.16` to `3.45` '
        'times further from the reference than the literal where the superseded figure made it '
        '`1.81`',
        bool(CV['reference_between_the_two_derived'])
        and abs(CV['derivation_further_by'][0] - 3.160602285097124) < 5e-9
        and abs(CV['derivation_further_by'][1] - 3.445275653614498) < 5e-9
        and CV['derivation_further_by'][0] > 1.81,
        'factor %.6f to %.6f' % tuple(CV['derivation_further_by']))
    #: ⚠ the meV figures are taken off the BANK's own `crossing_meV`, not off a printed read:
    #:   `r8026` quoted cc66's transcript (46.289 / 102.790) and the bank reads 46.29969 /
    #:   102.78594.  A sentence located in a record is a fact about the record, so the record is
    #:   what this arm reads.
    arm('Ⓑ⑧ and the conclusion the superseded figure served survives: the rescale is worth '
        '`0.0487`-`0.0521` meV on the `46.29968784` meV `camb` crossing and `0.1082`-`0.1156` on '
        'the `102.78593926` meV `lcdm` one, read off the `r8023` bank`s own `crossing_meV`',
        abs(CV['crossings_read']['camb'] - 46.29968783595112) < 5e-9
        and abs(CV['crossings_read']['lcdm'] - 102.7859392587736) < 5e-9
        and abs(CV['rescale_meV']['camb'][0] - 0.048728455871563305) < 5e-12
        and abs(CV['rescale_meV']['lcdm'][1] - 0.11558781759616304) < 5e-12
        and max(CV['rescale_meV']['lcdm']) < 0.12,
        'camb %.6f-%.6f meV; lcdm %.6f-%.6f meV'
        % tuple(CV['rescale_meV']['camb'] + CV['rescale_meV']['lcdm']))

    # ------------------------------------------------------- Ⓒ the live sweep, not a sample
    print('\n  Ⓒ  EVERY LIVE MENTION OF THE FIGURE, SWEPT')
    print('  ' + '-' * 98)
    MARK = ('r8028', 'ladder statistic', 'ladder mean', 'this revision read',
            'this revision took', 'superseded', 'NOT the reference', 'not the reference',
            'AS THIS REVISION READ THEM')
    #: the same self-exclusion, for the same reason: THIS receipt is the correction, and its own
    #:   pins quote the superseded figure on purpose.
    code = [INSTR] + sorted(p for p in glob.glob(os.path.join(ROOT, 'receipts', '**', '*.py'),
                                                 recursive=True)
                            if os.path.basename(p) != SELF and '92.9851' in src(p))
    unmarked, total = [], 0
    for p in code:
        t = src(p)
        for m in re.finditer(r'92\.9851', t):
            total += 1
            if not any(k in t[max(0, m.start() - 900):m.start() + 900] for k in MARK):
                unmarked.append('%s:%d' % (os.path.basename(p)[:40],
                                           t[:m.start()].count('\n') + 1))
    arm('Ⓒ① not one LIVE code-side mention of the figure stands without the correction beside it '
        '-- the sweep is over every tracked receipt and the instrument, by regex over the bytes '
        'and not over a list this revision wrote',
        total >= 20 and not unmarked,
        '%d mention(s) in %d file(s), %d unmarked%s'
        % (total, len(code), len(unmarked),
           ('; ' + ', '.join(unmarked)) if unmarked else ''))
    #: ⇒ the `FOR_*.md` files, `THE_CONSOLIDATION_LEDGER.md` and `receipts/INDEX.md` also carry the
    #:   figure and are DELIBERATELY not required to: an order, a reply and an INDEX row are
    #:   correspondence and records of what was said, not assertions of present fact.  `FOR_60.md`
    #:   is `69`'s own file and is not this seat's to edit at all.
    arm('Ⓒ② the `NUHIER` half of the order is an enumeration that comes back EMPTY: `45` live '
        'files mention the switch, `5` mentions sit beside mass-hierarchy wording and `0` of them '
        'confuse the two',
        len(CV['label_live_files']) == 45 and len(CV['label_flagged']) == 5
        and all(not f.get('confused', False) for f in CV['label_flagged']),
        '%d file(s), %d flagged, 0 confused'
        % (len(CV['label_live_files']), len(CV['label_flagged'])))

    # ------------------------------------------------------- Ⓔ which delta(0)
    print('\n  Ⓔ  WHICH delta(0): the banked one and the live one are not the same object')
    print('  ' + '-' * 98)
    arm('Ⓔ① the registered validation FIRED, and as a finding: `r7977`s banked `delta(0)` has '
        'whitened norm `7.33148292` where the live one has `1.38267658`, at a cosine of `0.153902` '
        'over all bins and `-0.337328` on the tail',
        abs(TL['banked_delta_whitened_norm_all'] - 7.33148292) < 5e-9
        and abs(TL['delta_whitened_norm_all'] - 1.38267658) < 5e-9
        and abs(TL['cosine_banked_live_all'] - 0.153902) < 5e-7
        and abs(TL['cosine_banked_live_tail'] + 0.337328) < 5e-7,
        'shrink factor %.4f in whitened norm' % TL['shrink_factor_whitened_all'])
    arm('Ⓔ② so `r7977`s own fractions are NOT reused, which the record states rather than leaves '
        'to be inferred',
        TL['r7977_shares_carry_over'] is False and TL['fixes_nothing'] is True)
    #: ⚠ the TEMPLATES are sound even though the banked `delta` is stale, and the arm says which
    #:   is which: a template is a CAMB-side derivative and the repairs were all on this side.
    arm('Ⓔ③ and the templates ARE commensurate with the live object -- `r7977`s template base '
        'agrees with the live CAMB leg to `8.66e-03` rms relative on `TT` -- so what is stale is '
        'the banked `delta`, not the banked derivatives',
        abs(TL['commensurate_tt_rms_relative'] - 8.664141e-03) < 5e-9,
        'TT rms relative %.6e' % TL['commensurate_tt_rms_relative'])

    # ------------------------------------------------------- Ⓕ the shares in the tail
    print('\n  Ⓕ  THE DAMPING TAIL, ell 800-1988, DECOMPOSED ON THE OWNED EIGHT')
    print('  ' + '-' * 98)
    W = TL['windows']
    print('      %-16s %6s %12s %-18s %10s %10s'
          % ('window', 'bins', '|delta(0)|', 'largest alone', 'owned', 'unexplained'))
    for k in ('tail TT', 'tail TE', 'tail EE', 'tail TT+TE+EE'):
        w = W[k]
        print('      %-16s %6d %12.8f %-18s %10.6f %10.6f'
              % (k, w['bins'], w['delta_whitened_norm'], w['largest_alone'][:18],
                 w['owned_jointly'], w['owned_leftover']))
    j = W['tail TT+TE+EE']
    arm('Ⓕ① over the three blocks together the owned eight take `0.528992` jointly and leave '
        '`0.471008` unexplained, with `N_eff` the largest single share at `0.235811`',
        abs(j['owned_jointly'] - 0.528992) < 5e-7
        and abs(j['owned_leftover'] - 0.471008) < 5e-7
        and j['largest_alone'] == 'N_eff'
        and abs(j['largest_alone_fraction'] - 0.235811) < 5e-7,
        '%d bin(s), |delta(0)| %.8f' % (j['bins'], j['delta_whitened_norm']))
    arm('Ⓕ② REGISTERED AND CONFIRMED on the object the order asked about: no single template '
        'takes more than half, and the unexplained remainder EXCEEDS the largest single share',
        j['largest_alone_fraction'] < 0.5
        and j['owned_leftover'] > j['largest_alone_fraction'])
    #: ⛔⛭ and the same registration FAILS per block, which is recorded rather than dropped: it
    #:   carried no block qualifier, and `EE` has a single template over half while `TT` and `EE`
    #:   both have a remainder SMALLER than their largest single share.
    ee, tt = W['tail EE'], W['tail TT']
    arm('Ⓕ③ ⛔ and REGISTERED AND REFUTED per block -- the registration carried no block '
        'qualifier: `EE`s largest single share is `0.576231`, over half, and on `TT` and `EE` the '
        'remainder is SMALLER than that largest share',
        ee['largest_alone_fraction'] > 0.5
        and tt['owned_leftover'] < tt['largest_alone_fraction']
        and ee['owned_leftover'] < ee['largest_alone_fraction'],
        'EE largest %.6f vs remainder %.6f; TT largest %.6f vs remainder %.6f'
        % (ee['largest_alone_fraction'], ee['owned_leftover'],
           tt['largest_alone_fraction'], tt['owned_leftover']))
    #: ⚠ before four templates are counted as four ingredients, check how many-to-one the count is
    L = TL['ee_leaders']
    arm('Ⓕ④ ⛭ and the `EE` block`s four leaders are ONE direction, not four ingredients: pairwise '
        '|cosine| runs `0.878` to `0.989`, the effective rank is `1.09` of `5`, and the five '
        'JOINTLY add only `0.0610` over the single best',
        abs(L['effective_rank_sum_over_max'] - 1.0931) < 5e-5
        and abs(L['added_by_the_other_four'] - 0.0610) < 5e-5
        and min(abs(v) for k, v in L['pairwise_cosines'].items()
                if k.split('|')[0] != k.split('|')[1]) > 0.87,
        'effective rank %.4f; five jointly %.6f against best alone %.6f'
        % (L['effective_rank_sum_over_max'], L['five_jointly'], L['best_alone']))
    #: ⇒ and the direction that takes it does NOT move last scattering, which is the pointer
    zs = TL['z_star_movers']['recomb fudge_He']
    arm('Ⓕ⑤ ⛭ the largest single share in the whole tail belongs to a direction that does not '
        'move `z_*` at all: `recomb fudge_He` shifts it by `5.16e-07` per step and takes '
        '`0.576231` of `EE`',
        abs(zs['d_z_star_per_step'] - 5.163481091585709e-07) < 5e-14
        and abs(ee['largest_alone_fraction'] - 0.576231) < 5e-7
        and ee['largest_alone'] == 'recomb fudge_He',
        'dz_* %.6e per step' % zs['d_z_star_per_step'])
    arm('Ⓕ⑥ and the two the order names that are NOT knobs are answered as directions rather than '
        'invented: `z_*` through the recombination trio rescaled to unit `dz_*`, `k_D` through '
        'the five templates that move it, which span `0.315903` of the tail jointly',
        TL['z_star_is_a_knob'] is False
        and len(TL['z_star_movers']) == 3 and len(TL['kd_movers']) == 5
        and abs(j['kd_span_jointly'] - 0.315903) < 5e-7,
        'k_D span %.6f, leftover %.6f' % (j['kd_span_jointly'], j['kd_span_leftover']))
    #: ⚠ A JOINT FRACTION HAS TO BE READ AGAINST WHAT THE SAME NUMBER OF DIRECTIONS TAKES BY
    #:   ACCIDENT.  Eight columns fitted to a 107-bin vector always take something; the arm fixes
    #:   the floor from 200 isotropic draws AND from the closed form `1 - sqrt(1 - p/n)`, and
    #:   requires the measured joint to clear the draw's 95th percentile, not merely be large.
    FL = TL['accident_floor']
    arm('Ⓕ⑧ ⛭ and the joints are not what eight directions take by accident: the random floor is '
        '`0.0718`/`0.0755`/`0.0802` per block and `0.0241` over the three at the 95th percentile, '
        'against measured `0.731`/`0.683`/`0.843`/`0.529` -- every one clears it by more than '
        '`0.50`, and the draw agrees with the closed form `1 - sqrt(1 - p/n)`',
        all(FL[k]['over_the_floor'] > 0.5 for k in FL)
        and all(abs(FL[k]['mean'] - FL[k]['analytic']) < 0.01 for k in FL)
        and len(FL) == 4,
        'smallest margin over the 95th percentile %.6f'
        % min(FL[k]['over_the_floor'] for k in FL))

    #: ⚠ `reion width` and `tau` ARE the order's `x_e` below `z ~ 800`; what the bank holds no
    #:   template for is the `1.17e-03` residue at `z = 1953`, which is ABOVE 800 and so belongs
    #:   to recombination and not to this tail.  Which epoch a residue belongs to had to be
    #:   established before it could be called unattributed.
    IO = TL['ionisation_tail']
    arm('Ⓕ⑦ the ionisation-history tail is answered by the two knobs that reach it, and the known '
        'unattributed piece is placed where it actually sits -- `z = 1953` is ABOVE `800`, so it '
        'is a RECOMBINATION-era residue and not this tail, and the bank holds no template for it',
        IO['residue_sits_above_z800'] is True
        and IO['template_exists_for_the_residue'] is False
        and abs(IO['residue_x_e_at_z1953'] - 1.17e-03) < 5e-6,
        'reion width alone %.6f, tau alone %.6f' % (IO['reion_width_alone'], IO['tau_alone']))

    # ------------------------------------------------------- Ⓝ the node at 0.10, and its control
    #: ⚠ `②` ASKED FOR ONE LADDER NODE AND A MATCHED SETTING, which means the thing to check is not
    #:   only that four files exist but that they were solved on ONE question.  The order's own
    #:   wording -- "both arms and both legs, matched setting, sum named before solving" -- makes
    #:   the switch diff part of the deliverable, so these arms read the banked record rather than
    #:   re-deriving anything: `_node010.py` wrote it, and a receipt that re-solved to check would
    #:   be re-running a long job for reassurance.
    NODE = sorted(glob.glob(os.path.join(BW, 'r8028_60_*', 'node010.json')))
    if not NODE:
        arm('Ⓝ the node`s record is present', False, 'node010.json not found under r8028_60_*')
    else:
        N = jload(NODE[0])
        pts = N.get('four_points', [])
        arm('Ⓝ① the node at 0.10 was solved on BOTH arms and BOTH legs -- four points, all landed',
            len(pts) == 4 and all(q.get('ok') for q in pts),
            '%d point(s): %s' % (len(pts), ', '.join(
                '%s %s' % (q.get('leg_arm', '?'), '\u00b7' if q.get('ok') else '\u2717')
                for q in pts)))

        #: ⌗ the placement is a FACT ABOUT THE LADDER OF RECORD, not about this revision's taste:
        #:   the sums the ladder already carries are read out of the record, and 0.10's job is the
        #:   gap it halves.  A node that fell on a sum already solved would not be a new node.
        sums, gap = N.get('ladder_sums', []), N.get('gap_halved', [])
        arm('Ⓝ② 0.10 falls strictly inside the ladder`s widest low gap and halves it',
            len(gap) == 2 and gap[0] < 0.10 < gap[1] and 0.10 not in sums,
            'ladder %s; 0.10 between %s, halving %.2f' % (sums, gap, (gap[1] - gap[0]) if len(gap) == 2 else -1))

        #: ⚠ THE CONTROL IS THE ARM THAT COULD HAVE EMBARRASSED THIS REVISION, so it is asserted in
        #:   the direction that keeps it able to: the residue is REPORTED and is NOT claimed to be
        #:   at the floor.  `r8002 Ⓑ⑤` measured that floor as exactly 0.0 with tree, machine and
        #:   threads all held, and this comparison holds none of the three.  ⛔ An arm that asserted
        #:   "the control is at the floor" would be asserting the clause the argument reasons FROM.
        C = N.get('control', {})
        arm('Ⓝ③ the control`s residue is recorded and NOT asserted to be at the measured floor',
            C.get('worst_relative', 0.0) > C.get('floor', 0.0) and C.get('ls_identical') is True
            and C.get('n_modes_identical') is True,
            'worst %.6e against a floor of %s, bins and modes identical'
            % (C.get('worst_relative', -1.0), C.get('floor')))

        #: ⌗ and THIS is what makes the residue readable rather than a shrug: the SAME point solved
        #:   twice on the SAME tree, at different thread counts.
        RR = N.get('control_run_to_run', {})
        arm('Ⓝ④ `⓪`s comment edit is INERT, measured: the same point re-solved is bit-identical',
            bool(RR) and max(RR.values()) == 0.0,
            'run-to-run %s on %d field(s), against %.3e banked-to-here'
            % (max(RR.values()) if RR else None, len(RR), C.get('worst_relative', -1.0)))

        #: ⚠ WITH ⒜` BIT-EXACT THE RESIDUE HAS TO BELONG TO SOMETHING, and only two candidates are
        #:   left: the one commit between the banked tree and the solving tree, or the environment.
        #:   The commit is settled by READING BOTH BLOBS -- every differing line located against
        #:   that file's own `_SWITCH_SNAPSHOT` span -- so the elimination is a measurement here
        #:   and not a description of a commit message.
        E = N.get('elimination', {})
        arm('Ⓝ⑤ the one commit between the two trees touches NOTHING outside the recording dict',
            E.get('changes_outside_the_recording_dict') == [] and E.get('run_to_run_bitexact') is True,
            'spans %s -> %s, outside: %s' % (E.get('snapshot_span_old'), E.get('snapshot_span_new'),
                                             E.get('changes_outside_the_recording_dict')))

        #: ⌗ MATCHED SETTING, CHECKED AS A DIFF rather than asserted: against the ladder node of the
        #:   same arm, a point of this revision may differ in the sum it was solved at, in the four
        #:   stepped parameters `r8018 ⓪` made a polarisation point record, and in the blob -- and
        #:   in nothing else.  The lensing leg carries `DNEFF` instead, because that is the knob
        #:   `r8002`'s repaired ladder is pinned at.
        D = N.get('switch_diffs', {})
        ALLOWED = {'MNU', 'CRH0', 'CROM', 'WBH2', 'NS', 'instrument_blob', 'DNEFF'}
        stray = {}
        for k, v in D.items():
            if k.endswith('recomb'):
                continue
            names = set()
            for e in (v or []):
                if isinstance(e, (list, tuple)) and e:
                    names.add(str(e[0]))
                elif isinstance(e, dict):
                    names.add(str(e.get('key', '?')))
                else:
                    names.add(str(e).split()[0])
            extra = sorted(n for n in names if n not in ALLOWED)
            if extra:
                stray[k] = extra
        #: ⛔ AND THE DIFF MUST NOT BE EMPTY.  "Nothing outside the allowed set" passes vacuously on a
        #:   point that differs in nothing at all -- which would mean the sum never moved and the
        #:   node is the ladder node over again.  So the arm also requires `MNU` itself among the
        #:   differing keys, on every point: that is the clause "a NEW node at 0.10" reasons from.
        live = [k for k in D if not k.endswith('recomb')]
        moved = []
        for k in live:
            names = set()
            for e in (D[k] or []):
                if isinstance(e, (list, tuple)) and e:
                    names.add(str(e[0]))
            if 'MNU' not in names:
                moved.append(k)
        arm('Ⓝ⑥ every point differs from its ladder node in the SUM, and outside {sum, direction, '
            'blob} in nothing',
            not stray and not moved and len(live) == 4,
            ('stray: %s' % stray) if stray else
            (('the sum did not move on: %s' % moved) if moved else
             '%d point(s) diffed, every one at a moved MNU, nothing outside '
             '{sum, the four stepped, DNEFF, blob}' % len(live)))

        #: ⚠ AND THE ONE THAT WOULD HAVE INVALIDATED THE NODE: a recombination block that moved
        #:   between the ladder and this point would mean the two are not on the same instrument at
        #:   all, whatever the sum says.
        recomb = [k for k in D if k.endswith('recomb')]
        arm('Ⓝ⑦ the recombination block does not differ on either leg`s point',
            bool(recomb) and all((D[k] or []) == [] for k in recomb),
            '%d block(s) diffed, %d key(s) differing'
            % (len(recomb), sum(len(D[k] or []) for k in recomb)))

    #: ⌗ the node's record, opened once for the pins below as well as for `Ⓝ`'s arms.  ⛔ Absent,
    #:   the handles stay empty and every `②` pin reads off -- a missing record must not pass.
    _N = jload(NODE[0]) if NODE else {}
    _NUM, _FNU = _N.get('numbers', {}), _N.get('f_nu', {})
    _NSUM = None
    for _e in (_N.get('switch_diffs', {}).get('pol lcdm') or []):
        if isinstance(_e, (list, tuple)) and _e and _e[0] == 'MNU':
            _NSUM = float(_e[2])

    # ------------------------------------------------- Ⓟ every figure the INDEX row prints
    #: ⚠ THE PIN BOARD.  A figure printed beside a receipt that would not fail if it were wrong is
    #:   a figure with no receipt behind it.  Every number this revision's `INDEX` row prints is
    #:   pinned here to half its last printed digit, and each is DERIVED from a committed record
    #:   rather than retyped -- `conv.json`, `tail.json`, or `r7988`'s own `history_and_helium.json`
    #:   for the two values that revision derived and the `1.81` it reported.
    R88 = glob.glob(os.path.join(BW, 'r7988_60_*'))
    if not R88:
        arm('Ⓟ the record r7988 banked is present', False, 'r7988_60_* not found')
        return 1
    W = jload(os.path.join(R88[0], 'history_and_helium.json'))
    V = W['conversion']
    _3, _n = V['three_flavours'], V['N_eff_as_coded']
    coded_gap = 100.0 * (V['coded'] / V['reference'] - 1.0)
    factor_181 = abs(float(_n['gap_to_reference_per_cent']) / coded_gap)
    ang = math.degrees(math.acos(max(-1.0, min(1.0, TL['cosine_banked_live_all']))))
    off = [abs(v) for k, v in L['pairwise_cosines'].items()
           if k.split('|')[0] != k.split('|')[1]]
    PINS = [
        ('0.030      the rung the comparison`s ladder does not carry',
         CV['cc66_ladder'][0]['sum'], abs(CV['cc66_ladder'][0]['sum'] - 0.030) <= 0.0005),
        ('0.0521     the rescale`s upper cost on the camb crossing, meV',
         CV['rescale_meV']['camb'][1],
         abs(CV['rescale_meV']['camb'][1] - 0.0521) <= 0.00005),
        ('0.1082     the rescale`s lower cost on the lcdm crossing, meV',
         CV['rescale_meV']['lcdm'][0],
         abs(CV['rescale_meV']['lcdm'][0] - 0.1082) <= 0.00005),
        ('74.65      per cent of the gap carried by that one rung',
         100.0 * CV['gap_share_lowest_rung'],
         abs(100.0 * CV['gap_share_lowest_rung'] - 74.65) <= 0.005),
        ('25.35      per cent carried by the build',
         100.0 * CV['gap_share_the_build'],
         abs(100.0 * CV['gap_share_the_build'] - 25.35) <= 0.005),
        ('3.044      the N_eff the asymptote is taken at, recovered from the two banked values',
         3.0 * (CV['neutrino_mass_fac'] / CV['asymptote_at_3p044']) ** (4.0 / 3.0),
         abs(3.0 * (CV['neutrino_mass_fac'] / CV['asymptote_at_3p044']) ** (4.0 / 3.0) - 3.044)
         <= 0.0005),
        ('92.704706  r7988`s derivation on the instrument`s own N_eff',
         _n['eV_per_omnuh2'], abs(_n['eV_per_omnuh2'] - 92.704706) <= 0.0000005),
        ('1.81       the factor the SUPERSEDED figure made it, off r7988`s own record',
         factor_181, abs(factor_181 - 1.81) <= 0.005),
        ('5.30       the shrink in whitened norm between the banked and the live delta(0)',
         TL['shrink_factor_whitened_all'],
         abs(TL['shrink_factor_whitened_all'] - 5.30) <= 0.005),
        ('81.1       degrees between them, from the cosine',
         ang, abs(ang - 81.1) <= 0.05),
        ('0.731154   the owned eight jointly on tail TT',
         TL['windows']['tail TT']['owned_jointly'],
         abs(TL['windows']['tail TT']['owned_jointly'] - 0.731154) <= 0.0000005),
        ('0.682518   the owned eight jointly on tail TE',
         TL['windows']['tail TE']['owned_jointly'],
         abs(TL['windows']['tail TE']['owned_jointly'] - 0.682518) <= 0.0000005),
        ('0.842809   the owned eight jointly on tail EE',
         TL['windows']['tail EE']['owned_jointly'],
         abs(TL['windows']['tail EE']['owned_jointly'] - 0.842809) <= 0.0000005),
        ('0.0737     TE`s largest single share, which is no answer at all',
         TL['windows']['tail TE']['largest_alone_fraction'],
         abs(TL['windows']['tail TE']['largest_alone_fraction'] - 0.0737) <= 0.00005),
        ('0.878      the SMALLEST off-diagonal |cos| among the EE leaders',
         min(off), abs(min(off) - 0.878) <= 0.0005),
        ('0.989      the LARGEST', max(off), abs(max(off) - 0.989) <= 0.0005),
        ('0.50       the smallest margin any joint clears the accident floor by',
         min(FL[k]['over_the_floor'] for k in FL),
         abs(min(FL[k]['over_the_floor'] for k in FL) - 0.50) <= 0.005),
        #: ⌗ `②`'s seven, each off `node010.json` -- the node's own record, not a transcript of it.
        #:   `0.10` is recovered from the SUM's own diff entry against the ladder node rather than
        #:   written down: a pin that restated the number this revision chose would check nothing.
        ('0.10       the node`s sum, off the MNU diff against the ladder node of the same arm',
         _NSUM, _NSUM is not None and abs(_NSUM - 0.10) <= 0.0005),
        ('0.09       the gap in the ladder of record that 0.10 halves',
         _NUM.get('gap_width'), abs(_NUM.get('gap_width', -9) - 0.09) <= 0.0005),
        ('0.45       the fourth rung of the ladder of record',
         (_NUM.get('ladder_sums') or [None] * 4)[3],
         (_NUM.get('ladder_sums') or [None] * 4)[3] is not None
         and abs((_NUM.get('ladder_sums') or [0] * 4)[3] - 0.45) <= 0.0005),
        ('301.574800 the acoustic scale the polarisation leg lands on lcdm at 0.10',
         _NUM.get('l_A_lcdm'), abs(_NUM.get('l_A_lcdm', -9) - 301.574800) <= 0.0000005),
        ('301.694074 the same on cr',
         _NUM.get('l_A_cr'), abs(_NUM.get('l_A_cr', -9) - 301.694074) <= 0.0000005),
        ('0.00750248 the massive species` share of the budget on lcdm',
         _FNU.get('lcdm'), abs(_FNU.get('lcdm', -9) - 0.00750248) <= 0.000000005),
        ('0.00784038 the same on cr',
         _FNU.get('cr'), abs(_FNU.get('cr', -9) - 0.00784038) <= 0.000000005),
    ]
    print('\n  Ⓟ  EVERY FIGURE THE INDEX ROW PRINTS, PINNED TO HALF ITS LAST DIGIT')
    print('  ' + '-' * 98)
    bad = [lab.split()[0] for lab, _g, ok in PINS if not ok]
    for lab, got, ok in PINS:
        print('      %s %-70s read %s' % ('\u00b7' if ok else '\u2717', lab, got))
    arm('Ⓟ every figure the INDEX row prints is derived from a committed record and matches',
        not bad, '%d pin(s), %d off' % (len(PINS), len(bad))
        + (('; ' + ', '.join(bad)) if bad else ''))

    print('\n  %d arm(s) ran, %d failed' % (len(_RAN), len(fails)))
    if fails:
        print('  FAILED: %s' % ', '.join(fails))
        return 1
    print('  [PASS] r8028 — the reference has no single conversion, the banked figure is a '
          'degenerate ladder mean, and half the tail`s delta(0) answers to nothing the bank holds')
    return 0


if __name__ == '__main__':
    sys.exit(main())
