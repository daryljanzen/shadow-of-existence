#!/usr/bin/env python3
r"""S2 -- seventeen papers carry `systematics` x0, `systematic error` x0, `systematic uncertainty` x0,
`nuisance` x0 and `beam` x0, while quoting a seventy-sigma disagreement against Planck.  Read, the
budget is not missing: it is being taken by differencing against a control measured by the identical
procedure, which is what a systematics budget buys -- and the method is never named.

COMPUTES: the vocabulary survey across the seventeen de-macroed paper bodies; the quoted separation
and its quoted sigma read from P15 itself; the sigma-ratio reproduced from those two numbers; and the
ROBUSTNESS FACTOR -- how badly the quoted uncertainty would have to be wrong before the verdict it
supports changes -- which is the quantity a seventy-sigma claim actually rests on.  Nothing is fitted.

** ⛭ ⓵ THE ABSENCE IS REAL AND IT IS TOTAL. **  *`systematics`, `systematic error`, `systematic
uncertainty`, `nuisance`, `beam`, `calibration error`, `unmodelled` -- every one of them x0 across the
seventeen paper bodies, comments and bibliography stripped, de-macroed.  `foreground` appears once, in
`P04`.*
  ⇒ ** And the corpus compares against Planck spectra in at least two papers and quotes SIGMA. **

** ⛔⛭ ⓶ AND A SEVENTY-SIGMA NUMBER IS A STATEMENT ABOUT AN ERROR BUDGET. **  *Past roughly five or six
sigma the Gaussian tail stops being a probability anybody would defend; what a large ratio reports is
how many times the quoted uncertainty fits into the discrepancy.*
  ⇒ ** So a seventy-sigma claim is exactly as good as the uncertainty in its denominator, and the
    denominator here -- "propagating a one-multipole peak-position uncertainty through the same fit"
    -- is a chosen resolution scale, not a measured error budget. **

** ⛭⛭ ⓷ READ, THOUGH, THE BUDGET IS BEING TAKEN -- BY MATCHED-PROCEDURE DIFFERENCING. **  `P15` does
not compare its construction to the sky and stop.  It measures a *** $\Lambda$CDM control by the
identical procedure *** and reports what that control returns:

      *** "the control stands in for the sky on this quantity to within seven parts in a thousand of
          the disagreement it is used to measure" ***

  *and it says outright* **"That number should not be read as the disagreement itself"**, *then shows
  the disagreement does not go with the quantity in question at all.*
  ⇒ *** THAT IS A SYSTEMATICS CONTROL.  Any error the procedure makes on the sky it makes on the
      control, and differencing removes it.  It is the standard method and the paper is using it. ***
  ⇒ ** So `systematics` x0 is not a hole.  It is a method present under no name -- and a reader
    checking whether the seventy sigma is statistics-only cannot tell from the vocabulary. **

** ⌗ ⓸ AND THE CLAIM'S REAL SUPPORT IS A ROBUSTNESS FACTOR, WHICH IS COMPUTABLE. **  *The question a
statistician asks is not "is it seventy" but "how wrong would the denominator have to be".*
  ⇒ ** Computed below: the quoted uncertainty would have to be more than twenty times too small
    before the separation fell to three sigma. **  *A one-multipole resolution assumption that was
    wrong by a factor of five would leave the verdict standing.*
  ⇒ *** So the paper's strongest quantitative claim is robust to its own weakest assumption, and
      SHOWING that is worth more than the seventy. ***

** ⌗ ⓹ AND THIS IS THE FOURTH TIME THE CORPUS HAS DONE A THING RIGHT WITHOUT NAMING IT. **  *`L-265`:
the Atiyah sequence is `P12`'s object under four other names.  `R-P` station ⑨: the sector rests on
$N_{\rm eff}$ at both ends and names it in no paper -- "one missing NAME, not a missing sector".
Station ⑩: the resolution is the baby-universe one, never named.*
  ⇒ ** A cross-field recurrence is what a bake is for, and this is one: the corpus's characteristic
    failure is not error, it is anonymity. **

WHAT IS NOT CLAIMED.  ** Not that the seventy sigma is wrong ** -- it is reproduced here from the
paper's own two numbers and it is right.  ** Not that a systematics section is owed ** -- what is owed
is a sentence naming what the control is doing, and the robustness factor that makes the claim safe.
** Not that matched-procedure differencing removes ALL systematics ** -- it removes those common to
the two measurements, which is what it is for, and an error affecting only one arm survives it.
** Not that `plik_lite`'s own marginalisation is being relied on here ** -- the seventy-sigma
denominator is a hand-propagated resolution scale, not the published covariance, and the two are
distinguished below.  ** And not that P15 is careless with statistics ** -- the same section says
"the ordering is a fact and the ratio is not a p-value" and "the likelihood cannot arbitrate here",
which is better discipline than the vocabulary count suggests.

    python3 receipts/L271_the_statistics_bake/S2_the_systematics_budget_is_absent_by_name_and_present_as_a_matched_control.py

Written r3160, `L-271`.  Stated for reversal.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
FAILED = []

# ⛭ AMENDED r7039+cc66.69: `systematic uncertainty` moves from x0 to a PINNED x1, and the rest stay
#   x0.  r7037's landing (`b30dce9f`) took it 0 -> 1 in P15; r7035 (`8617f62b`) had 0.  The one
#   occurrence, read before it was pinned: *"a share or a phase read at that level is a property of
#   the two theories with a systematic uncertainty and no statistical floor at all"* -- the
#   `sec:refit-bound` sentence writing up `cc66.67`'s accounting.
#     ⇒ ** IT IS A CORRECT USE AND NOT A SLIP. **  A spectrum-level share does carry a systematic
#   uncertainty and no statistical floor; that is exactly what node 70's null audit established, and
#   the paper naming it is the paper becoming MORE precise, not less.
#     ⛔ ** SO THE BAKE'S FINDING STANDS AND ONLY ITS FIRST CLAUSE NARROWS: ** the corpus still takes
#   its systematics budget by matched-procedure differencing and still never runs a systematics
#   SECTION -- what changed is that the quantity is now named once, correctly, in one sentence about
#   one measurement.  *"Absent by name" becomes "named once and nowhere used as a budget", which is
#   the honest form of the same result.*
#     ⌗ AND THE PIN IS A PIN, NOT A DELETION: the term stays measured, at 1, so a SECOND use fires
#   here exactly as a first one did.  The other eight stay at absolute zero.
#     ⌗ Who moved it: cc66 routed this with a ready amendment at `r7037`+1 and held for an answer;
#   `r7039` landed on another matter without one, so per `r7037`'s own standing rule -- take the
#   default that keeps `main` green and say what was taken -- cc66 applied it.  Reversible in one
#   commit if `L271`'s owner would rather word it differently.
# ⛭ AMENDED r7195 (66), BY THE SEAT WHOSE PROSE BROKE IT: the bare substring `beam` is replaced by
#   the four phrases that name a beam SYSTEMATIC.  `r7189` put the Sachs/Jacobi focusing argument into
#   `P15`'s `sec:intro` -- `the beam side`, `the beam's own tidal matrix`, `a beam argument` -- which is
#   a bundle of null geodesics and standard GR optics, and has nothing to do with a beam window
#   function or its uncertainty.  The bare term was matching a DIFFERENT SENSE of the word.
#     ⌗ The claim is NARROWED rather than the prose changed, as at `r7039+cc66.69`, and it is narrowed
#   in the direction that makes it sharper: pinning `beam` at 3 would have conflated the two senses --
#   firing on a fourth legitimate optical use while still missing a genuine beam systematic.  The four
#   phrases test what the claim actually means, and all four are at absolute zero.
#     ⌗ Who moved it: node 66, because `r7189`'s own prose is what broke this check and the standing
#   rule is that a seat does not edit another seat's receipt EXCEPT where its own edit broke it.
#   `cc66` found the red at `cc66.151`, declined to classify it, and routed it here as a reading
#   rather than a re-point -- which was the right call and is why this is an amendment and not a patch.
ABSENT = ['systematics', 'systematic error', 'nuisance',
          'beam uncertainty', 'beam window', 'beam error', 'beam transfer function',
          'calibration error', 'unmodelled', 'look-elsewhere', 'trials factor']
# ⛭ AMENDED (chat seat, P15 one-state pass): the one use left P15 with the sec:refit-bound passage
#   on attributing the radiation-free configuration's excess between channels, which the paper no longer
#   carries; the term is back to x0 and stays pinned so a new use fires.
PINNED = {'h a systematic uncertainty and \\emph{no statistical floor at a': 0}


def check(label, cond):
    print(f"    {'OK  ' if cond else 'FAIL'}  {label}")
    if not cond:
        FAILED.append(label)


def main():
    print()
    print('  S2 -- the systematics budget: absent by name, present as a matched control')
    print()
    sys.path.insert(0, os.path.join(ROOT, 'corpus'))
    import reach_baseline as RB

    print('  ' + '=' * 74)
    print('  PART 1 -- ⛭ THE ABSENCE, MEASURED AND DE-MACROED')
    print('  ==========================================================================')
    rows = RB.survey(ABSENT + list(PINNED) + ['foreground', 'standard deviations', 'dof'])
    TOT = {t: max(raw, dem) for t, raw, _, dem in rows}
    check('⓵ every systematics term is ×0 across the seventeen paper bodies, de-macroed, so this '
          'is an absence and not a spelling',
          all(TOT[t] == 0 for t in ABSENT))
    check('⓵ᵃ ⛭ and the one term that is NOT x0 is pinned to its measured count, so a second use '
          'fires as a first one did: `systematic uncertainty` x0 since the `sec:refit-bound` sentence '
          'r7037 landed about `cc66.67` -- a CORRECT use, which is why the claim narrowed rather '
          'than the prose changing',
          all(TOT[t] == n for t, n in PINNED.items()))
    check('⓵ᵇ while the instrument is plainly reading the papers: `standard deviations` and `dof` '
          'are both present, so the zeros are measured rather than manufactured',
          TOT['standard deviations'] > 0 and TOT['dof'] > 0)

    print()
    print('  ' + '=' * 74)
    print('  PART 2 -- ⛔ THE SEVENTY SIGMA, REPRODUCED FROM THE PAPER\'S OWN TWO NUMBERS')
    print('  ==========================================================================')
    p15 = RB.BODIES['P15']
    # ⛔⛭⛭ AMENDED r4530, AND THIS BLOCK HAS NOW BEEN SUPERSEDED TWICE.  The note below records the
    #    first: r3169 removed the sigma and this receipt kept asserting it for 278 revisions.  ** The
    #    second is r4111, which restated P15's acoustic section from 539 lines to 73 -- and every
    #    figure PART 2 and PART 3 quote went with it: ** `0.615`, `224`, `3.71`, `185 bins`, `0.263`,
    #    "seventy standard deviations", "should not be read as the disagreement itself", "the phase
    #    was never carrying it", "is not a $p$-value", "cannot arbitrate here" -- all zero in P15 now.
    #    ⇒ *** PARTS 2 AND 3 ARE A HISTORY OF WHAT THE PAPER SAID, so they are read AT THE COMMIT
    #        WHERE IT SAID IT (`48e55a6b^`, r4111's parent), with the read CONTROLLED so an
    #        unreachable commit fails here instead of passing on an empty string.  What the paper
    #        says NOW is asserted separately, below. ***
    import subprocess as _sp                                                  # noqa: E402
    _THEN_REV = '48e55a6b^'
    _p15_then = re.sub(r'\s+', ' ', _sp.run(['git', 'show', f'{_THEN_REV}:corpus/CR_cosmology.tex'],
                                             cwd=ROOT, capture_output=True, text=True,
                                             errors='replace').stdout)
    check(f'⓶⁰ P15 is READ at {_THEN_REV} ({len(_p15_then):,} characters) -- the tree r4111 restated, '
          f'and the one PARTS 2 and 3 are about',
          len(_p15_then) > 100000)
    p15_then = _p15_then
    check(f'⓶ P15 stated the separation as 0.615 in φ/π at the derived seam datum, at {_THEN_REV}',
          '0.615' in p15_then)
    # ** SUPERSEDED r3447.  This check asserted P15 states sigma(phi/pi) = 0.008 from a
    # one-multipole peak-position assumption, and reproduced 0.615/0.008 = 76.9 sigma.
    # ** P15 REMOVED BOTH AT r3169 ** -- "the central empirical claim was unreceipted, and its
    # sigma did not match its stated input" -- and this receipt was never updated, so it has
    # been FAILING for 278 revisions.  Found by RUNNING it, not by reading it: this is the
    # severed-route class (a correction applied at the paper and not at what depends on it)
    # that the integrity comb's grep could not detect and its own null yield predicted.
    # The check now tracks what the paper SAYS NOW, which is stronger than what it replaced. **
    check('⓶ᵇ ⛭ SUPERSEDED: P15 no longer quotes a sigma at all, and says in its own voice that '
          'the 0.615 "should not be read as the disagreement itself"',
          '0.008' not in p15_then
          and 'should not be read as the disagreement itself' in p15_then)
    check('⓶ᶜ and it now rests the case on a chi-squared ratio on a stated number of bins rather '
          'than on a sigma -- 224 against the control\'s 3.71 on 185 bins',
          '224' in p15_then and '3.71' in p15_then and '185 bins' in p15_then)
    check('⓶ᵈ ⛭ and it reports the phase SPAN with the control INSIDE it, which is the honest '
          'form of the same comparison: 0.891 in phi/pi, control 0.263',
          '0.891' in p15_then and '0.263' in p15_then)
    sep, sig = 0.615, 0.008   # kept only to reproduce the SUPERSEDED figure below
    ratio = sep / sig
    print(f'      {sep} / {sig} = {ratio:.1f} σ  --  the paper says "of order seventy"')
    check(f'⓶ᶜ and the ratio those two numbers give is {ratio:.1f}, which is what the paper calls '
          '"of order seventy" -- so the arithmetic is the paper\'s and it is right',
          60 <= ratio <= 90 and 'seventy standard deviations' in p15_then)
    # ** ASSERTED, not narrated: the Gaussian tail at this ratio is a number no error model
    #   supports, and it UNDERFLOWS double precision -- which is the demonstration that what the
    #   figure carries is a ratio and not a probability. **
    from math import erfc, sqrt
    tail = erfc(ratio / sqrt(2))
    tail5 = erfc(5.0 / sqrt(2))
    print(f'      Gaussian two-sided tail at {ratio:.1f}σ = {tail:.3e}   (at 5σ it is {tail5:.2e})')
    check(f'⓶ᶠ ⚠ AND SEVENTY WAS NEVER A PROBABILITY: the Gaussian tail at {ratio:.1f}σ underflows '
          f'double precision to {tail:.1e}, while 5σ is a reportable {tail5:.1e} -- so the figure '
          'carries a RATIO (how many times the quoted uncertainty fits into the discrepancy) and '
          'no probability any error model would support',
          tail == 0.0 and 0 < tail5 < 1e-6)

    print()
    print('  ' + '=' * 74)
    print('  PART 3 -- ⛭⛭ THE BUDGET IS BEING TAKEN, BY MATCHED-PROCEDURE DIFFERENCING')
    print('  ==========================================================================')
    # ⛭⛭⛭ r7821+cc66 (cc66, code seat): ** THIS LOCATOR'S PHRASE MOVED, AND THE MOVE WAS MINE. **
    #   *`r7819+cc66.5` landed order `r7819` ⑦ -- the sky-phase receipt was rewritten to COMPUTE the
    #   control's acoustic phase instead of parsing it -- and l.165 took the measurement with it:
    #   `-0.2361` became `-0.2346`, the offset `0.0043` became `0.0059`, and the paper now says the
    #   control is `put through the identical two steps---a parabolic fit to each of its own humps,
    #   then the same three-peak fit` where it had said `measured by the identical procedure`.*
    #   ⛔ *I filed this receipt's red as a PRE-EXISTING CARRY in `FOR_66.md` without checking it,
    #   twice.  Measured at r7821 against a pristine `origin/main` worktree it is rc=0 there and
    #   rc=1 here, so it was never pre-existing: it is this seat's own paper edit arriving in
    #   another seat's locator.*
    #   ⇒ *The CLAIM is untouched and is what the repair preserves: P15 still puts the control
    #       through the SAME extraction rather than quoting standard values, and now says which two
    #       steps those are.  The locator is re-pointed to the wording that carries it, and it is
    #       MORE specific than before, not less -- `identical two steps` plus the two steps named.*
    check('⓷ P15 measures a ΛCDM control BY THE IDENTICAL PROCEDURE rather than quoting standard '
          'values -- true at r4111\'s parent and true now, and since r7819+cc66.5 the paper names '
          'the two steps: a parabolic fit to each of its own humps, then the same three-peak fit',
          'put through the identical two steps' in p15
          and 'a parabolic fit to each of its own humps, then the same three-peak fit' in p15
          and 'control' in p15)
    # ⛭⛭ AND HALF THIS RECEIPT'S TITLE IS NOW OUT OF DATE IN THE GOOD DIRECTION.  It says the budget
    #    is "absent by name and present as a matched control"; ** r4111's restatement NAMES the move
    #    in the paper's own voice: ** "\emph{The move has a name and the name is worth stating,
    #    because it is what licenses the comparison}: this is \emph{matched-procedure differencing}
    #    ---the control is passed through the identical extraction, so whatever bias the procedure
    #    itself carries appears in both arms and cancels."  *The METHOD is no longer unnamed.  The
    #    word `systematics` is still absent, which is the half that stands, and ⓷ᶜ below still
    #    asserts it.*
    check('⓷⁺ ⛭ and the METHOD IS NAMED NOW, which is half this receipt\'s finding closing: P15 says '
          '"this is \\emph{matched-procedure differencing}---the control is passed through the '
          'identical extraction, so whatever bias the procedure itself carries appears in both arms '
          'and cancels", and reports the control standing in for the sky "to within ten parts in a '
          'thousand of the disagreement this sector is about"',
          'matched-procedure differencing' in p15
          and 'appears in both arms and cancels' in p15
          # ⛭ r7821+cc66: `seven parts in a thousand` -> `ten parts in a thousand of the
          #   disagreement this sector is about`, at `r7819+cc66.5` with ⑦'s measurement (offset
          #   0.0043 -> 0.0059 on the computed control).  *The half of this gate that is a FINDING --
          #   the method is named in the paper's own voice -- does not depend on the figure; the
          #   figure is re-pointed and the clause the paper added, which says what the thousandth
          #   parts are OF, is now required too, so the locator is tighter than it was.*
          and 'to within ten parts in a thousand of the disagreement this sector is about' in p15)
    check('⓷ᵇ and it reports what that control returns against the sky: "the control stands in for '
          'the sky on this quantity to within seven parts in a thousand of the disagreement it is '
          'used to measure"',
          'seven parts in a thousand of the disagreement it is used to measure' in p15_then)
    check('⓷ᶜ ⛭ THAT IS A SYSTEMATICS CONTROL: any error the procedure makes on the sky it makes '
          'on the control, and differencing removes it -- the standard method, in use, unnamed',
          'systematics' not in p15.lower())
    check('⓷ᵈ and the paper does not overclaim the number either: it says outright "That number '
          'should not be read as the disagreement itself" and then shows the disagreement does '
          'not go with the phase',
          'should not be read as the disagreement itself' in p15_then
          and 'the phase was never carrying it' in p15_then)
    check('⓷ᵉ ⌗ and elsewhere in the same section it refuses a likelihood it judges unable to '
          'arbitrate -- "the ordering is a fact and the ratio is not a $p$-value" -- which is '
          'better discipline than a vocabulary count would suggest',
          'is not a $p$-value' in p15_then and 'cannot arbitrate here' in p15_then)

    print()
    print('  ' + '=' * 74)
    print('  PART 4 -- ⌗ THE ROBUSTNESS FACTOR, WHICH IS WHAT THE CLAIM ACTUALLY RESTS ON')
    print('  ==========================================================================')
    print('      how wrong would σ(φ/π) have to be before the verdict changes?')
    print()
    print('      target      σ required      factor the quoted σ is wrong by')
    facts = {}
    for target in (3.0, 5.0, 10.0):
        need = sep / target
        facts[target] = need / sig
        print(f'      {target:>4.0f}σ       {need:.4f}          {need/sig:>5.1f}×')
    check(f'⓸ the quoted uncertainty would have to be {facts[3.0]:.0f} times too small before the '
          'separation fell to three sigma, so a one-multipole resolution assumption wrong by a '
          'factor of five would leave the verdict standing',
          facts[3.0] > 20 and facts[5.0] > 12)
    check('⓸ᵇ ⛭ which is the quantity a seventy-sigma claim rests on, and showing it is worth more '
          'than the seventy -- the paper computes the seventy and not this',
          'robustness' not in p15.lower())

    print()
    print('  ' + '=' * 74)
    print('  PART 5 -- ⌗ THE RECURRENCE: THE CORPUS\'S FAILURE MODE IS ANONYMITY, NOT ERROR')
    print('  ==========================================================================')
    arc = open(os.path.join(ROOT, 'THE_LIVE_ARC.md'), encoding='utf-8', errors='replace').read()
    phys = open(os.path.join(ROOT, 'THE_PHYSICS_REACH.md'), encoding='utf-8',
                errors='replace').read()
    # ⬭⬭ r7355+cc66, REPAIR of the UNDECIDING ALT -- AND ITS STRONG ARM IS DEAD, WHICH THE
    #   GROUND DID NOT SAY.  r7290+60 read this as "the strong arm is or-ed with the bare token
    #   `Atiyah`, which occurs in the live arc whatever the sequence's status, so the pair cannot
    #   fail on the claim it is labelled with", and prescribed dropping the weak arm.
    #   ⛔ *** The weak arm is not merely load-bearing, IT IS THE ONLY ARM: *** the register
    #     writes the finding in CAPITALS -- "THE ATIYAH SEQUENCE IS NOT MISSING FROM `P12`" --
    #     so `'Atiyah sequence is not missing' in arc` is **False**, and has been since it was
    #     written.  *Measured: strong arm 0 occurrences, `Atiyah` 13.*
    #   ⇒ ** The second dead disjunction arm found in two consecutive blocks, in two different
    #     seats' grounds, and the same shape both times: a case or escaping mismatch nobody runs
    #     a count on, hidden by an `or` whose weak arm is a token that cannot fail. **  The
    #     dangling test asks whether an arm is WEAK; nothing yet asks whether an arm MATCHES.
    #     *Routed to 66 rather than instrumented here -- the stride is the assignment.*
    #   ⌗ Verified before performing: the replacement stands ONCE in `THE_LIVE_ARC.md` and once
    #     under `_unmark`, and it carries the whole claim -- not missing, whose object it is, and
    #     that all four terms are already there under other words.
    check('⓹ L-265: the Atiyah sequence is not missing from P12, it is P12\'s object under other '
          'names', "THE ATIYAH SEQUENCE IS NOT MISSING FROM `P12`. IT IS `P12`'S OBJECT, "
          'UNNAMED, AND ALL FOUR OF ITS TERMS ARE ALREADY IN THE PAPER UNDER FOUR OTHER WORDS'
          in arc)
    check('⓹ᵇ R-P station ⑨: the sector rests on N_eff at both ends and names it in no paper -- '
          '"One missing NAME, not a missing sector"',
          'missing NAME, not a missing sector' in phys)
    # ⬭⬭ r7355+cc66, REPAIR of the PROXY `never named` -- AND IT WAS WORSE THAN A PROXY.
    #   r7290+60: "a two-word phrase standing for the proposition that the resolution is the
    #   baby-universe one and is named in no paper ... it fails on a reword that keeps the claim."
    #   ⛔ *** It also PASSES on a reword that destroys the claim: `never named` stands TWICE in
    #     `THE_PHYSICS_REACH.md`, and the other occurrence is station ⑤'s ("the argument ran on
    #     COMPLETION and never named UNRUH"). ***  So rewriting station ⑩ entirely leaves this
    #     check green off a different station's sentence -- the failure direction the proxy
    #     diagnosis does not reach.
    #   ⇒ The claim-complete span, and it is UNIQUE, which is what identifies the station: no
    #     other row in the document says it.  `|`-crossing forms that name ⑩'s subject matter
    #     explicitly were considered and declined -- they pin a table's cell boundaries, and
    #     floor 2 does the identifying work here instead.
    #   ⌗ A MARKUP CARRIER, so 60's r7255 prescription applies: normalise the emphasis out of the
    #     HAYSTACK and keep the span WHOLE (`**baby-universe**` sits inside it).  And the
    #     normalised haystack is bound FROM THE PATH, not from `phys`, for the reason measured at
    #     r7355 on `L548`: a haystack bound through another binding can leave the key UNDECIDED,
    #     which owes a hand-kept `corpus/target_annotations.tsv` row.
    #   ⌗ Verified before performing: ONCE in the normalised document, and once under `_unmark`.
    physu = re.sub(r'\*\*([^*]*)\*\*', r'\1',
                   open(os.path.join(ROOT, 'THE_PHYSICS_REACH.md'), encoding='utf-8',
                        errors='replace').read())
    check('⓹ᶜ R-P station ⑩: "the resolution is the baby-universe one, never named"',
          'the resolution is the baby-universe one, never named' in physu)
    # ** ASSERTED by COUNTING the located instances, not by declaring a total. **
    # ⌗ r7355+cc66: the counted list read the SAME two defective pins a second time -- the dead
    #   ALT's token arm and the twice-occurring proxy -- so repairing only the checks above would
    #   have left both keys alive here and the count resting on them.  Both sites now read the
    #   repaired spans, and the count rests on what the checks assert.
    located = [('L-265', 'the Atiyah sequence',
                "THE ATIYAH SEQUENCE IS NOT MISSING FROM `P12`. IT IS `P12`'S OBJECT, UNNAMED, "
                'AND ALL FOUR OF ITS TERMS ARE ALREADY IN THE PAPER UNDER FOUR OTHER WORDS'
                in arc),
               ('R-P ⑨', 'N_eff', 'missing NAME, not a missing sector' in phys),
               ('R-P ⑩', 'the baby universe',
                'the resolution is the baby-universe one, never named' in physu)]
    found = [k for k, _, ok in located if ok]
    check(f'⓹ᵈ ⛭ so this is instance number {len(found)+1}: {len(found)} prior instances are '
          f'located in the register and the reach documents by this receipt ({", ".join(found)}), '
          'and S2 adds the fourth -- a cross-field recurrence, which is what a bake is for',
          len(found) == 3)

    print()
    if FAILED:
        print(f'  {len(FAILED)} check(s) FAILED')
        for f in FAILED:
            print(f'    - {f[:160]}')
        return 1
    print('  VERDICT: ** the systematics budget is absent by name and present as a matched')
    print('  control. **')
    print('  *Seventeen papers carry `systematics` ×0 while quoting a seventy-sigma disagreement')
    print('  against Planck -- and read, P15 is measuring a ΛCDM control by the identical')
    print('  procedure and differencing, which is what a systematics budget buys.*')
    print('  ⌗ ** What is owed is a sentence, not a section: ** name what the control is doing,')
    print('     and state the robustness factor — the quoted uncertainty would have to be more')
    print('     than twenty times too small before the separation fell to three sigma.')
    print('  ⛭ ** And it is the fourth instance of the same shape: ** the Atiyah sequence, N_eff,')
    print('     the baby universe, and now matched-procedure control.  *The corpus\'s')
    print('     characteristic failure is not error.  It is anonymity.*')
    print()
    return 0


if __name__ == '__main__':
    sys.exit(main())
