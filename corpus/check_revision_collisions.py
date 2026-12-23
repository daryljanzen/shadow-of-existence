#!/usr/bin/env python3
r"""check_revision_collisions.py -- TWO LINES NUMBERING FROM ONE COUNTER COLLIDE, AND THREE ALREADY HAVE.

** WHY.  The corpus reserves `L-` id BANDS per line, because two nodes working offline cannot
otherwise avoid choosing the same number -- `check_id_bands` exists for exactly that. **  *Revision
numbers have no band and no gate, and they are chosen the same way: by looking at the front and
adding one.*

  ⇒ *** So the moment two lines both work, they both write `rNNNN` for different work. ***

** ⌗ THREE HAVE ALREADY HAPPENED, each one commit from each line: **

      r3100   "the r3001 strike broke fourteen of its own readers"   vs  "PO-15 answered"
      r3105   "nine pin-breaks repaired"                             vs  "the four bookkeeping gates taken"
      r3108   "a quotation pin that diagnoses its own break"         vs  "C30 and C31 worked"

** ⛭ AND IT BITES A TOOL BUILT ONE REVISION EARLIER. **  `corpus/quotepin.py` reports *"this text
left the paper at rNNNN"*.  ** With two `r3108`s that sentence names an ambiguous revision. **
  ⇒ *A diagnosis is only as good as the identifier it hands back, so `quotepin` prints the commit
  SHA beside the revision -- which is unambiguous -- and this gate checks that it still does.*

** ⌷ THE SUFFIX CONVENTION IS NOT THIS. **  *`r3100a` is a deliberate follow-up to `r3100` and is
used 100 times; it is a DIFFERENT identifier and passes.*  ** A collision is two commits whose
subjects carry the same BARE id and different work. **

** ⚠ AND THE REAL REPAIR IS NOT THE DETECTION HALF OF THIS GATE. **  *A gate over history detects a
collision after the merge; it cannot prevent one, because both lines commit offline -- exactly the
position `check_id_bands` is in.*  ⇒ *** The prevention is a BAND. ***

⛭⛭ ** THE BAND, TAKEN r3128 (`L-256`), AND WHY IT IS TAKEN RATHER THAN ROUTED. **  r3112 wrote that
banding revision numbers *"is a change to how the corpus numbers itself, which is not a node's call"*
and routed it.  *Three more collisions arrived in the sixteen revisions that followed -- `r3103`,
`r3104`, `r3112` -- and `r3112` is the revision that reported the problem.*
  ⇒ ** A finding that routes its own remedy and then recurs is not waiting for a decision; it is
    accumulating cost while one is not made. **

*** THE BAND IS PARITY: THIS LINE TAKES EVEN REVISION NUMBERS, THE OTHER TAKES ODD. ***

  * ** It is the cheapest band that preserves everything the numbering already does. **  *No renaming
    of history, no per-node prefix, no change to how a revision is cited, and the rough chronological
    reading survives -- which a range-band (`r4000+`) would destroy.*
  * ** ⌗ AND ONLY HALF OF IT IS ENFORCEABLE HERE, WHICH IS STATED RATHER THAN ASSUMED. **  *This gate
    checks that every commit on THIS line since the last merge carries an EVEN bare id.*
  * ⌷ *`r3127` is skipped for that reason, and the skip is the first instance of the rule.*

⛔⛭⛭ ** WITHDRAWN r3140 (`L-260`): THIS FILE SAID, OF THE HALF IT COULD ENFORCE, *"until it is, this
half removes the collisions this line can cause and no others."*  THAT IS FALSE, AND IT IS FALSE BY
ARITHMETIC RATHER THAN BY BAD LUCK. **

  *** A PARTITION CONSTRAINS A COLLISION ONLY WHEN BOTH PARTS ARE HELD.  One part held alone removes
      NOTHING: every number this line may still use remains fully available to the other, so the set
      of numbers at which a collision can occur is unchanged. ***

  ⇒ ** And the cost was already on the counter while this file printed the reassurance. **  *Node 57
    reports that `r3125`, `r3126`, `r3128`, `r3130`, `r3132`, `r3134`, `r3136` and `r3138` each name
    different work in each line -- ** eight collisions across the eight revisions of the turn that
    took the band **, every one of them while this gate ran green and said the half was doing work.*
  ⇒ *** SO A GATE THAT IS GREEN WITH A WRONG SENTENCE BESIDE IT IS WORSE THAN A RED ONE: the red is
      read, and the sentence is believed. ***

⛭ ** THE OTHER HALF IS NOW HELD, AND THAT IS RECORDED AS A FACT RATHER THAN ASSUMED. **  *Node 57:
"The band is accepted.  This tree now runs `PARITY = 1`, so your gate is answered rather than
presumed."*  ⇒ ** `OTHER_HALF` below carries it, and the gate refuses to describe itself as
prevention until that constant is set.  Until then it says what it is: a proposal with an
enforcement mechanism attached to one side. **

  ⇒ ** AND ONLY NOW IS IT PREVENTION RATHER THAN DETECTION: it fails BEFORE the merge, on this
    line's own tree, which is the only moment at which a collision can still be avoided. **

    python3 corpus/check_revision_collisions.py
    python3 corpus/check_revision_collisions.py --no-band   # history only, if `origin/main` is absent

Written r3112 (`L-251`); the band taken r3128 (`L-256`).  Stated for reversal.
"""
import os
import re
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
#: a BARE revision id at the head of a subject -- `r3100a` is a different identifier and is excluded
BARE_DASH = re.compile(r'^(r\d{3,5})\s*[—-]\s*(.*)$')
#: ⛭⛭ r7229+70.1 (66's r7229 convention, node 70's r7227+70.1 measurement): ** A PLAIN `rNNNN` AT THE HEAD IS
#: A CLAIM, AND A CITATION DECLARES ITSELF -- `re rNNNN: …`, or the suffixed `rNNNN+<seat>.<k>`. **
#:   *Before the convention the dash after the id carried the claim/citation split by habit: 34.1 per cent of the
#:   dash-less head forms were a seat citing the order it answered (`r7219 acknowledged: …`), against at most 6.0
#:   per cent of the dash forms -- and 66's own `r7168:`/`r7170:` claims in 60's half were invisible behind it.*
#:   ⇒ *** `CLAIM` reads every head form as a claim.  The 74 head-form CITATIONS written before the convention are
#:       NAMED in `pre_convention_citations.tsv` (r7227+70.1's measured REFERENCE bucket) and keep the old reading;
#:       a citation written since declares itself and cannot match `^r\d` at all. ***
#:   ⌗ *A revision boundary was pre-registered first and MISSED its own seeds: both sides of `r7168` and `r7170`
#:     predate it, and 60's side is the colon form too.  A boundary can only date the rule; the names say which
#:     subjects were citations, which is the thing the rule has to know.*
#:   ⌗ `(?![\w+.])` keeps `r3100a` and `r7225+70.1` out, as the dash form `BARE_DASH` always did.
CLAIM = re.compile(r'^(r\d{3,5})(?![\w+.])\s*(?:[—:-]\s*)?(.*)$')
_CITATIONS_TSV = os.path.join(HERE, 'pre_convention_citations.tsv')
PRE_CONVENTION_CITATIONS = frozenset(
    ln.rstrip('\n').split('\t', 3)[3] for ln in open(_CITATIONS_TSV, encoding='utf-8')
    if ln.strip() and not ln.startswith('#')) if os.path.exists(_CITATIONS_TSV) else frozenset()


def claim_of(subj):
    """the revision id a subject CLAIMS, as a match whose groups are (id, rest), or None"""
    if subj in PRE_CONVENTION_CITATIONS:
        return BARE_DASH.match(subj)
    return CLAIM.match(subj)


class _Claimed:
    """`BARE` WIDENED, as r7229 orders: the old name now reads what the gate reads as a claim, so every reader of
    `BARE.match` -- this file's and the receipts' -- sees the same claims `collisions()` and the band act on."""
    pattern = CLAIM.pattern

    @staticmethod
    def match(subj):
        return claim_of(subj)


BARE = _Claimed()


#: ** NAMED, not counted. **  Known at r3112; a collision not on this list is a FAILURE.
#: ⛔⛭⛭ ** r3622 IS THE FIRST COLLISION WHOSE TWO SIDES ARE BOTH CITED IN PROSE IN ONE CHECKOUT --
#: r3640, 60. **  *The thirteen before it were quoted on `main` one side at a time, which is why
#: `CLAIMS.md` r3563 could settle them with "documentation over rewrite" and lose nothing.*
#:   ⇒ ** This one is cited EIGHT times as 60's (five field ledgers, `THE_FIELD_BAKE_PLAN.md`,
#:     `THE_ARSENAL.md`, and a receipt header) AND once as 59's -- `INTEGRABLE_SYSTEMS_LEDGER.md`
#:     line 364, `I9`, the adiabatic invariant.  ** *A reader following `r3622` out of one file
#:     lands in the other's work, in the same tree, with nothing marking the switch.*
#:   ⌷ *It is baselined rather than renumbered for exactly the reason r3563 gave: renumbering either
#:     side breaks live references to fix an ambiguity a note resolves.*  ** But note what that
#:     trade now costs, because it is larger than it was: the disambiguator r3563 relied on -- "cite
#:     the SHA beside the revision" -- is a rule for NEW citations and does nothing for the nine
#:     already written.  ⇒ The repair is upstream of the citation, in how the number is CHOSEN. **
BASELINE = {
            #: ⛔⛭ r7229+70.1 (node 70, on 66's r7229 order): ** SIX COLLISIONS THE ANCESTRY TEST HID, NOW SEEN, AND
            #: NAMED RATHER THAN RENUMBERED for r3563's reason -- cite by SHA. **
            #:   * `r7164` `r7166` `r7168` `r7170`: 66 (session 01XXeapZ) numbered four revisions in 60's EVEN half,
            #:     each one 60 (session 019ueTys) had already used for different work, after merging 60's commit --
            #:     so one side is an ancestor of the other and the old test read a span.  `r7168` and `r7170` are the
            #:     seeds r7229 named; `r7164` and `r7166` came in once 66's `orders rNNNN` / `rNNNN -` forms and 60's
            #:     colon forms were read as claims.
            #:   * `r7185`: cc66's `r7185 — the crossing rides …` (d83b3566) against 66's own `r7185` -- a citation of
            #:     66's order written in CLAIM syntax, the `r7225` shape cc66 reworded at r7225+cc66.164.
            #:   * `r4011`: the framework node's merge record `r4011 — 60's r4011-r4035 merged` (606ce176) against
            #:     61's `r4011 — node 61 takes the odd half` (dc3007fc) -- the same shape, a record in claim syntax.
            'r7164', 'r7166', 'r7168', 'r7170', 'r7185', 'r4011',
            #: ⛔⛭ r7612+60.1 (node 60): ** THE SAME SHAPE AS THE FOUR ABOVE, AND IT IS THE FIRST SINCE
            #: `69` TOOK OVER THE COORDINATING SEAT -- so it is recorded here and routed, NOT renumbered. **
            #:   * `r7612`: `69` (`73a41347`, "r7612 (69) -- one-time CI job clears from branch carry
            #:     ledgers ...", with its follow-up `24270563` "r7612+1 (69) -- the one-time carry drain
            #:     ran ...") against `60`'s own `r7612` (`45973eae` the registration and `bd0c5e52` the
            #:     result, one session and one first-parent chain, so a span and not a second claim).
            #:   ⌗ *`r7612` is an EVEN id and the even half is `60`'s, so the number was taken from this
            #:     line's half for different work -- the `r7164`-`r7170` shape exactly, one seat later.*
            #:   ⌗ *Measured: the collision is invisible on `main` alone (one claimant there, a span) and
            #:     appears only in the merge with `60`'s branch, where it reds `check_revision_collisions`
            #:     in the fast job.  So it would have reached `main` at the merge rather than before it.*
            #:   ⇒ *NAMED RATHER THAN RENUMBERED, by `r3563`'s own reason and the `r7229+70.1` precedent --
            #:     cite by SHA.  Routed in `FOR_66_FROM_60.md` at `r7612+60.1`: if `69` would rather renumber
            #:     its own commit, this entry comes straight back out and the gate reports it again.*
            'r7612',
            #: ⛔⛭ r7667 (69): ** `r7665`, the r7285 shape again -- a REPLY written in claim syntax. **
            #:   * cc66's `578d2b23f` ("r7665 (cc66) -- the comb receipt's seven paper reads ...") answers
            #:     69's order `r7665` (`32928bfda`).  cc66 amended the subject to `r7665+cc66.1-.5`
            #:     (`81d0fdb24`, recorded at `r7665+cc66.6`), but the pre-amend commit could not be dropped
            #:     from a pushed branch and was merged back in (`c12c6038d`), so it reaches `main`.
            #:   ⇒ *NAMED RATHER THAN RENUMBERED, by r3563's reason -- cite by SHA.  `32928bfda` is r7665.*
            'r7665',
            #: ⛔⛭ r7977 (69): ** `r7975`, the r7665 shape again -- a REPLY written in claim syntax. **
            #:   * cc66's `02521e011` and `ba375329f` ("r7975 (cc66) 45 ...") answer 69's order `r7975`
            #:     (`2e61b7a8e`, with `524d4cf4b`).  cc66's other ㊺ commits use the `r7975+cc66.N` form;
            #:     these two are pushed and merged, so they reach `main`.
            #:   ⇒ *NAMED RATHER THAN RENUMBERED, by r3563's reason -- cite by SHA.  `2e61b7a8e` is r7975.*
            'r7975',
            #: ⛔⛭⛭ r7316+60, ON THE ITEM ROUTED TO THIS SEAT SINCE r7289 AND NOT WITHDRAWN AT r7295,
            #: r7297, r7299, r7303, r7307 OR r7309 -- AND THE DIAGNOSIS IS THE THIRD AND FOURTH
            #: INSTANCE OF A SHAPE ALREADY NAMED TWICE IN THIS LIST.
            #:   * `r7285`: 66's order (`fadf708d`, "r7285 orders -- 60 re-verdicts the named 38 ...")
            #:     and its ruling (`311e7ac6`, "r7285 -- the crossed read is decisive ..."), both
            #:     session `01XXe` and correctly read as ONE line, against `8afa9ed3`,
            #:     "r7285 ①: the subject rule rewritten in the quote-pin header as an ordered test",
            #:     session `01YGJ` -- A THIRD LINE'S ANSWER TO ORDER ①, WRITTEN IN CLAIM SYNTAX.
            #:   * `r7287`: the same, exactly: `a2555f4f` and `566a97fc` (66, `01XXe`) against
            #:     `e7b7c7ab`, "r7287 ①: the record clause extended ...", session `01YGJ`.
            #: ⇒ *** SO IT IS NOT A COUNTER RACE AND NOT A BAND FAILURE.  The band is PARITY over TWO
            #:     lines; a seat ANSWERING an order is a third line, and parity has no half for it.
            #:     The answering seat is not picking a number from the front at all -- it is CITING
            #:     the order it answers, in the one syntax the claim-reader cannot tell from a
            #:     claim. ***
            #:   ⌈ ** AND THE PREVENTION ALREADY EXISTS AND IS ALREADY USED. **  The SUFFIX form --
            #:     `rNNNN+<seat>` -- is a DIFFERENT identifier by this file's own `r3100a` rule and
            #:     passes; three seats write it already, and `cc66` reworded exactly this shape at
            #:     `r7225+cc66.164` after `r7185`.  *So the repair is a CONVENTION for answering
            #:     commits and not a new band, and making it the ordered form is 66's to order
            #:     because it binds other seats -- routed with this evidence rather than taken.*
            #:   ⌊ ⌗ Baselined and NOT renumbered, for `r3563`'s reason and the one this list
            #:     gives twice already: renumbering either side breaks every citation written to it.
            #:     Cite both by SHA.
            #:   ⚠ *And what this does not fix: a gate asserting the ABSENCE of a historical
            #:     collision can never go green once one has happened, so the only thing that can be
            #:     green here is the NEW-collision half -- which is what this list is for, and which
            #:     is why naming an instance is the repair and not an evasion.*
            'r7285', 'r7287',
            #: ⛔⛭ r7365 (66): ** r7355 IS A FOURTH INSTANCE OF THE SHAPE THIS LIST HAS NOW NAMED THREE
            #: TIMES, AND IT RECURRED AFTER THE PREVENTION WAS ORDERED. **  *66's r7355 landed over seven
            #: commits on one first-parent chain (`9280a6b9` .. `d0c59877`, session `01XXe`), correctly read
            #: as a SPAN.  Against them: `64b69854`, "r7355 ④ — the three limit figures re-measured on the
            #: merged trunk", cc66's answer to this seat's order ④, written in CLAIM syntax and arriving
            #: through a merge's second parent.*
            #:   ⇒ *** It is the r7285/r7287 shape exactly: an ANSWERING seat citing the order it answers in
            #:       the one syntax the claim-reader cannot tell from a claim.  The suffix form
            #:       `r7355+cc66.37` -- which cc66's own reply file declares as its numbering and which it
            #:       used for every other commit of this landing -- passes by the `r3100a` rule. ***
            #:   ⌗ ** So the entry worth making is not the collision but the recurrence: the convention was
            #:     ordered after r7287, cc66 had already reworded this exact shape once at r7225+cc66.164,
            #:     and it was written again. **  A face of the member already named for it -- a rule written
            #:     down and ratified is not a rule applied -- and NOT a new member.
            #:   ⌷ *Baselined and not renumbered, for r3563's reason: the work is cc66's `r7355+cc66.37`, the
            #:     register and THE_FRONTIER cite it as such, and renumbering a pushed subject to fix an
            #:     ambiguity a note resolves breaks every citation written to it.  Cite both by SHA.*
            'r7355',
            #: ⛔⛭⛭ r7371 (66): ** r7367 IS A FIFTH INSTANCE, AND IT WITHDRAWS THE r7365 CHARGE AGAINST THE
            #: FOURTH.  THE PREVENTION'S SCOPE WAS SHORT, NOT UNAPPLIED. **  *66's five r7367 commits are one
            #: first-parent chain (`fad38d00` .. `688a59fc`, session `01XXe`) and read as a SPAN.  Against them:
            #: `6d952e31`, "r7367 acknowledged — the ordered read on S50's frame selector is done and
            #: confirmed", node 60's ACKNOWLEDGEMENT of an order, arriving through a merge's second parent.*
            #:   ⛔ ** r7365 charged the fourth instance as a face of "a rule written down and ratified is not a
            #:     rule applied".  THAT CHARGE IS WITHDRAWN. **  *The prevention -- write the SUFFIX form
            #:     `rNNNN+<seat>` -- was drawn from r7185, r7285 and r7287, which are all ANSWER commits a
            #:     suffix fixes because the number is the answering seat's own base.  ** `r7367 acknowledged`
            #:     has NO suffix to add: the number is not this seat's at all, it is the order being cited. **
            #:     So the rule never reached this shape, and five instances across three seats with the
            #:     convention demonstrably in use is a rule with a short scope rather than three seats failing
            #:     to apply it.*
            #:   ⇒ *** THE RULE, WIDENED AND ORDERED TO EVERY SEAT AT r7371: A COMMIT SUBJECT THAT BEGINS WITH
            #:       A REVISION NUMBER IS A CLAIM TO THIS GATE, WHATEVER THE NEXT WORD IS.  An acknowledgement,
            #:       an answer or any citation of another line's revision does not BEGIN with that number --
            #:       put it after the first few words ("acknowledged: r7367's ordered read ...") or use the
            #:       seat's own suffixed id. ***
            #:   ⌗ *And the gate is deliberately NOT given a keyword exemption for `acknowledged`: a list of
            #:     permitted second words is an enumeration that is wrong the first time a seat writes
            #:     "r7367 read" or "r7367 noted", which is the same shape as every other spelling list this
            #:     corpus has had to widen.  The repair is upstream, in how the subject is WRITTEN -- which is
            #:     r3622's own lesson ("the repair is upstream of the citation") applied one step further on.*
            #:   ⌷ *Baselined and not renumbered, for r3563's reason.  Cite both by SHA.*
            'r7367',
            #: ⛔ r7437+70.1 (70): ** r7437 IS r7367's SHAPE AGAIN, AND IT IS THIS SEAT'S, AFTER THE RULE. **  `aa5329fa3`,
            #:   "r7437 status — the guard was built and merged (#486) before ④ ...", is node 70's one-line STATUS on 66's
            #:   r7437 order.  It BEGINS with 66's number, so it is a claim to it, against 66's `b7095942` and `39ba02eb`.
            #:   This is exactly what the r7371 rule above forbids, written six revisions after the rule was ordered to
            #:   every seat.  ⇒ *Baselined and not renumbered, for r3563's reason; the commit is pushed and is not
            #:   rewritten.  Cite both by SHA.  This seat's later subjects put the cited order AFTER the first words, or
            #:   use its own `r<base>+70.k` id.*
            'r7437',
            #: ⛔⛭ r7691+cc66.2 (cc66): ** r7437's SHAPE AGAIN, AND IT IS THIS SEAT'S OWN, IN A REVISION
            #: WHERE THIS SEAT HAD ALREADY WRITTEN THE SUFFIX FORM CORRECTLY ONE COMMIT EARLIER. **
            #:   * `r7691`: `69`'s own order and merge (`216194247`, "r7691 (69) -- four seats merged; ...")
            #:     against `cc66`'s `0d369c407`, "r7691 item 1: the acceptance law against the own comb, as
            #:     a receipt" -- cc66 ANSWERING that order, written in claim syntax.  `69` holds the number;
            #:     cc66 does not, and had no business beginning a subject with it.
            #:   ⛔ ** AND THE AGGRAVATION IS THE SAME REVISION. **  *cc66's PREDICTION commit for this very
            #:     order, `222525554`, reads `r7691+cc66.0 -- PREDICTION registered before any computation
            #:     ...` -- the CORRECT suffixed form, the form r7371 ordered to every seat, written by this
            #:     seat minutes earlier. The next commit of the same revision dropped it.  ** So this is not
            #:     a rule unknown to the seat, nor a rule unapplied by it: it is a rule applied and then
            #:     dropped between two commits of one revision, which is the r7355 note's "a rule written
            #:     down and ratified is not a rule applied" with the ratification in this seat's own hand. **
            #:   ⌗ *Why it is baselined and not renumbered, and the reason is MEASURED and not preference:
            #:     r3563's reason plus the `r7665` precedent, which is this seat's own and is exactly this
            #:     case -- cc66 amended a collided subject there, and the pre-amend commit could not be
            #:     dropped from a pushed branch and was merged back in anyway, so the amendment bought
            #:     nothing and the collision reached `main` regardless.  The commit is pushed.  Cite both by
            #:     SHA: `216194247` is 69's r7691, `0d369c407` is cc66's answer to it.*
            #:   ⌷ *Recorded as a baseline entry and NOT as an exemption from the test: the gate's finding is
            #:     TRUE and stays true.  What the entry resolves is the ambiguity, with both SHAs, which is
            #:     what r3563 says a note can do and a renumbering cannot.*
            'r7691',
            #: ⛔ r7869 (69): ** r7691's SHAPE, FROM 60. **  `r7867` is 69's (`6cedec733`, `dc081afa7`, `0682f081a`);
            #:   60's `c925eabee` and `cc7148bf8` begin "r7867:" because they ANSWER that order, in claim syntax.
            #:   Both are pushed and merged, so they are baselined, not renumbered; cite by SHA.  60 is told to
            #:   cite an order AFTER the first words, or under its own even id.
            'r7867',
            #: ⛔ r7903 (69): ** the same shape, from cc66. **  `r7895` is 69's (`a0ef7e466` and its four follow-ups);
            #:   cc66's `ca3cabd20` begins "r7895 item 18(1):" because it ANSWERS that order, in claim syntax.  Pushed
            #:   and merged, so baselined and not rewritten; cite by SHA.  cc66's later commits use the suffixed form.
            'r7895',
            #: ⛔ r7911 (69): ** the same, again from cc66. **  `r7909` is 69's (`cdcfda62e`, `d3cf73f85`, `0efad6fc1`);
            #:   cc66's registration `f50fda453` begins "r7909 item 20:".  Baselined rather than rewritten so the
            #:   registration's SHA, cited in its reply and PR, stays true; cc66 now heads every subject rNNNN+cc66.k.
            'r7909',
            #: ⛔ r7927 (cc66): ** THE r7909 ENTRY'S OWN REMEDY, BROKEN BY THE SEAT THE ENTRY WAS WRITTEN
            #:   ABOUT, FOUR COMMITS RUNNING. **  That entry ends *"cc66 now heads every subject
            #:   rNNNN+cc66.k"* -- a SUFFIXED id, which is a different identifier and passes.  This pass
            #:   headed four subjects with the BARE id instead: `c3350571c` (the registration),
            #:   `f37aadda3`, `3caf41367` and `3e090caec` (the landing), all `r7927 (cc66) ㉗...`, against
            #:   `69`'s own `r7927` -- `44d0fad29` (the merge and the orders) and `76b55962d`.
            #:   ⌈ *Measured, and it is the `r7612` shape exactly: the collision is INVISIBLE on `main`
            #:     alone, where `69`'s two are one session and one first-parent chain and so read as a span
            #:     with one claimant.  It appears only once this branch's four are merged in.*
            #:   ⌷ *Baselined and NOT amended, for the `r7665` precedent this seat already owns: the
            #:     pre-amend commit could not be dropped from a pushed branch and was merged back anyway,
            #:     so the amendment bought nothing and the collision reached `main` regardless.  All six are
            #:     pushed.  The finding is TRUE and stays true; what the entry resolves is the ambiguity,
            #:     with the SHAs above, which is what `r3563` says a note can do and a renumbering cannot.*
            #:   ⛭ *The remedy is the convention, not this line: every later subject of this pass heads
            #:     `r7927+cc66.k`.*
            'r7927',
            #: ⛔⛔ r7963 (cc66): ** THE r7927 ENTRY'S OWN REMEDY, BROKEN BY THE SAME SEAT AGAIN, AND
            #:   THAT ENTRY IS *ABOUT THIS SEAT DOING EXACTLY THIS*. **  The r7909 entry ends *"cc66 now
            #:   heads every subject rNNNN+cc66.k"*; the r7927 entry records this seat breaking that over
            #:   four commits and ends *"the remedy is the convention, not this line"*.  This pass broke it
            #:   over THREE: `5ac68e488` (the registration), `1197d50b7` (the census instrument) and
            #:   `31c694d8f` (the landing), all headed `r7963 (cc66) item 3...` -- the bare id in claim
            #:   syntax, against `69`'s own `r7963`, `1e41536ea` (the merge and the orders).
            #:   ⌊ *So the r7927 entry's closing sentence is now measured twice over, and it is the
            #:     sentence and not the baseline that was supposed to do the work.  A convention recorded
            #:     only in a note inside the gate it exempts does not reach the fingers that type the
            #:     subject -- which is `r3640`'s finding one level up, and the reason `next_id_for_parity`
            #:     prints the number instead of asking anyone to remember it.*
            #:   ⌷ *Baselined and NOT amended, for the `r7665` precedent this seat already owns and the
            #:     `r7927` entry restates: all three are pushed, the registration's SHA is cited in its own
            #:     PREDICTION.md, its reply and PR #936, and a pre-amend commit cannot be dropped from a
            #:     pushed branch.  The finding is TRUE and stays true; what the entry resolves is the
            #:     ambiguity, with the four SHAs above.*
            #:   ⛭ *This pass's remaining subjects head `r7963+cc66.k`.*
            'r7963',
            #: ⛔⛔⛭ r8007+cc66.2 (cc66): ** THE FOURTH TIME FOR THIS SEAT, AND THE r7963 ENTRY'S OWN
            #:   CLOSING SENTENCE IS THE THING THAT FAILED AGAIN -- BUT THE SHAPE IS NARROWER THAN THAT
            #:   ENTRY SAW, AND NAMING IT IS WORTH MORE THAN THE BASELINE. **  The r7909 entry ends *"cc66
            #:   now heads every subject rNNNN+cc66.k"*, r7927 records this seat breaking it over four
            #:   commits, r7963 over three, and each ends by promising the convention.  This pass broke it
            #:   over exactly ONE: `2754b80e3`, *"r8007 (cc66) item (61): PREDICTION registered ALONE..."*,
            #:   against `69`'s own `r8007` -- `a4b390482` (the merge and the orders) and `ceb728a0f` (the
            #:   appendices).  **The very next commit of the same landing, `8ee85ea0d`, heads
            #:   `r8007+cc66.1` correctly.**
            #:   ⛭ ** SO IT IS NOT INATTENTION ACROSS A LANDING: IT IS THE FIRST SUBJECT OF ONE, AND THE
            #:     MECHANISM IS IN THE SUFFIX ITSELF. **  *The suffix `rNNNN+cc66.k` needs a `k`, and `k`
            #:     numbers a section of `FOR_66.md` that does not exist yet when the PREDICTION is
            #:     registered -- registration is by rule the FIRST commit of a landing and goes up ALONE,
            #:     before the reply is written.  r7963's first offending commit was its registration too
            #:     (`5ac68e488`), which the entry records without reading.  A typist with no `k` to write
            #:     reaches for the bare form, and the convention has no shape for the one commit that is
            #:     always written before there is anything to number.*
            #:   ⇒ *** AND THE REPAIR IS IN THIS SEAT'S OWN HALF AND BINDS NO OTHER SEAT: head a
            #:       registration commit `rNNNN+cc66.0`.  `CLAIM`'s own `(?![\w+.])` excludes it, exactly
            #:       as it excludes `r3100a` and `r7225+70.1`, so it passes by the `r3100a` rule without a
            #:       reply section existing; `0` says *before the first reply* and reads as what it is. ***
            #:   ⌷ *Baselined and NOT renumbered, for the `r3563`, `r7665` and `r7963` precedent: both
            #:     commits are pushed, `2754b80e3` is cited by SHA in `FOR_66.md` at `r8007+cc66.1` and in
            #:     the PR, and a pushed registration whose whole evidentiary point is the moment it went up
            #:     cannot be amended without destroying that point.  The finding is TRUE and stays true;
            #:     what this entry resolves is the ambiguity, with the four SHAs above.*
            #:   ⛔⛭ ** AND BASELINING CLOSED ONLY THE DETECTION HALF.  THE PREVENTION HALF STILL FIRES ON
            #:     THE SAME SUBJECT, AND IT IS RIGHT TO. **  *`r8007` is an ODD bare id, so `check_band()`
            #:     under `NODE=60` names `2754b80e3` as out of band -- measured, with `S39` (which runs this
            #:     gate as `NODE=60` itself) and `L260/B1`'s sibling `H1` ⓸ᶜ going red on this branch and
            #:     green on `origin/main`.  The first entry above read the collision and did not measure
            #:     this, which is the same half-reading it charges.*
            #:   ⇒ *** NOT GRANDFATHERED, DELIBERATELY: `BAND_GRANDFATHERED`'s printed reason is
            #:       "committed before the band was taken", which is FALSE of this one, and a gate that
            #:       prints a false reason to go green is worth less than a red.  `band_violations` walks
            #:       `origin/main..HEAD --first-parent`, so this clears ON THE MERGE by the gate's own
            #:       design -- it is a prevention, not a verdict, and muting a prevention is the one
            #:       repair that cannot be right.  The adopted `rNNNN+cc66.0` silences BOTH halves for
            #:       the future, a suffixed id being no bare id at all. ***
            'r8007',
            'r6853',      # ⛭ r6855 (66), ATTRIBUTION CORRECTED r6857 on 60's report: the other
                          #   r6853 is NODE 64's (aafa3939), not node 60's -- 66 named 60 twice and
                          #   both namings were wrong.  64 took it while 66 was mid-write on the
                          #   corpus-wide scan pass (4cf9ee43) and both landed.  Baselined rather
                          #   than renumbered for r3563's reason; cite by SHA.
                          #   ** AND THE CAUSE IS A BAND COLLISION AND NOT A COUNTER RACE: r6853
                          #   is ODD, 66 has held the odd half since r6793, and 64 is still drawing
                          #   odd ids.  60 holds the even half and every id on its line is even.
                          #   Renumbering the symptom does not reach that. **
            'r6788',      # ⛭ r6792 (66): 66 began numbering `main` itself from the front while
                          #   60 was mid-write on its own r6788, so both claimed it for different
                          #   work -- mine the seats' gating, 60's the second-instrument
                          #   reproduction.  Baselined rather than renumbered for r3563's reason:
                          #   renumbering either side breaks every citation already written to it.
                          #   Cite this one by SHA.  The cause is fixed above: 66 now takes the
                          #   ODD half, so its next is r6793 and not front+2.
            'r3622',
            #: ⛔⛭⛭⛭ ** r3640 AND r3642, AND THE FIRST OF THEM IS THE COMMIT THAT DIAGNOSED THE
            #: MECHANISM. **  *r3640 (60) is "the parity band broke, and adopting it was not what was
            #: missing: `front + 2` inherits the front's parity", and it names `r3644` as what 59
            #: would take next by that rule.  ** Within the hour 59 took `r3640` and `r3642`, by
            #: `front + 2` from `r3638`, for `P12` and `P16` pass B. **  *The finding collided with
            #: the other line WHILE BEING WRITTEN, which is as direct a confirmation as a claim
            #: about a mechanism can get -- and as complete a demonstration that A RULE IN A FILE
            #: THE OTHER LINE HAS NOT MERGED YET CANNOT REACH THE FINGERS THAT PICK THE NUMBER.*
            #:   ⇒ *** Hence `next_id_for_this_line` below: the repair is not a rule to remember,
            #:       it is a NUMBER THE GATE HANDS YOU, printed on every run. ***
            'r3640', 'r3642',
            #: ⛔⛭ ** r3644, AND IT WAS NAMED BEFORE IT HAPPENED. **  *r3646 wrote, in its own message
            #: and in PR #25: "by `front + 2` from `r3642` the next is already loaded at `r3644`,
            #: which is 60's."  59 then took `r3644` for `P01` pass B.*  ** Three predictions from
            #: one mechanism, three hits -- so the mechanism is not a story about the three
            #: collisions it was inferred from. **
            #:   ⌗ *And it fired AFTER the number-printing repair was pushed, from a checkout that
            #:     predated it -- the same rate-limit again, which is what `_print_next` had to stop
            #:     depending on.  See `next_id_for_parity`: the number now prints on CI too.*
            'r3644',
            #: ⛔ ** r3646 -- THE FOURTH IN ONE AFTERNOON, AND THE ONE THAT SETTLED THE REGISTER-ID
            #: BAND. **  *59's `P05` pass B against 60's "the finding collided while it was being
            #: written".*  ⌗ *Four consecutive revisions (`r3640`, `r3642`, `r3644`, `r3646`) taken
            #: twice, each by consecutive numbering from a front that was the other line's.*
            #:   ⇒ ** Consecutive numbering is not a fault to be corrected; it is what everyone
            #:     does.  That is why `check_register_ids` took a RANGE band rather than parity for
            #:     the second counter -- a band that survives the habit instead of asking for it. **
            'r3646',
            #: ⛔⛭⛭ ** r3648, r3650, r3652 -- SEVEN CONSECUTIVE REVISIONS TAKEN TWICE, and the three
            #: landings they name are the SAME THREE PAPERS both lines worked. **  *59's `I17`/`I18`/
            #: `I19` on `p0`/`P13`/`P14` against 60's number-printing, register-band and
            #: local-sweep landings.*
            #:   ⇒ *** THE DUPLICATION IS THE POINT, AND IT IS NOT ABOUT NUMBERS. ***  *60 CLAIMED
            #:       locator rows 13-17 in `CLAIMS.md` at r3640 and 59 worked three of them anyway --
            #:       because the claim was on 60's BRANCH and `main` never carried it.*
            #:   ⌗ ** A CLAIM ON AN UNMERGED BRANCH IS NOT A CLAIM. **  *`CLAIMS.md`, the band, the
            #:     register floor -- the whole coordination layer travels by DOCUMENT and therefore
            #:     has the merge's rate limit, while the work it coordinates does not.*  ⇒ ** That is
            #:     one mechanism behind every collision recorded today, and the only instrument that
            #:     escapes it is CI, which runs on the MERGED tree. **
            'r3648', 'r3650', 'r3652',
            #: ⛔ ** r3654 -- the EIGHTH consecutive, and the last of them corrected this line twice
            #: in one turn. **  *59's `I20` on `P04` against 60's local-sweep landing.*
            'r3654',
            #: ⛔ ** r3656 -- the NINTH consecutive, r3640..r3656 with no gap. **  *59's `I21` closing
            #: the integrable field 17/17 against 60's coordination-lag landing.*
            #:   ⌗ *Nine in a row is no longer a series of incidents; it is the steady state of two
            #:     lines numbering from one counter while every remedy travels by merge.*
            'r3656',
            #: ⛔ ** r3658 -- the TENTH consecutive, r3640..r3658. **  *59's v2 work order against 60's
            #: "twice in one turn the content was in a structure this line had already built".*
            'r3658',
            #: ⛔ ** r3660 -- the ELEVENTH consecutive, r3640..r3660 unbroken. **  *59's citation-chain
            #: gate against 60's third-correction landing.*
            'r3660',
            #: ⛔ ** r3662 -- the TWELFTH consecutive, r3640..r3662 unbroken. **  *59's pass C against
            #: 60's index-theory locator.*  ⌗ *Twelve in a row across an afternoon is the steady state
            #: this file now measures rather than reports as incidents.*
            'r3662',
            #: ⛔ ** r3664 -- the THIRTEENTH consecutive, r3640..r3664. **  *59's pass-C receipts against
            #: 60's index-theory rows 2/17 and the `D6` correction.*
            'r3664',
            #: ⛔ ** r3666, r3668 -- the FOURTEENTH and FIFTEENTH consecutive, r3640..r3668 with no
            #: gap. **  *59's owed-receipt correction and two discriminated receipts against 60's
            #: index-theory rows 13 and 8.*
            #:   ⌗ *Fifteen consecutive is no longer a count worth narrating each time; the run
            #:     length is the measurement and `report_runs` prints it.*
            'r3666', 'r3668', 'r3670', 'r3672', 'r3674', 'r3676', 'r3678',
            #: ⌗ ** r3640..r3676 is NINETEEN consecutive revision numbers taken twice. **  *`report_runs`
            #: prints the run length; the list above is the register and no longer the narration.*
            'r2502', 'r2670', 'r2674', 'r2802', 'r2803', 'r2808', 'r2812',
            'r2821', 'r3099', 'r3100', 'r3105', 'r3108',
            # ⛔ added r3128 (`L-256`): the three that arrived AFTER r3112 reported the class and
            # routed its remedy.  *They are baselined because they predate the band, and the band
            # is what makes a FOURTH one a failure this line can actually be held to.*
            'r3103', 'r3104', 'r3112',
            # ⛭⛭⛭ THE THIRTEEN OF THE 59/60 WINDOW, ADDED r3566 -- and this is the DECLARED FORM
            #   this gate was missing.  ** It could report that r3542 names two pieces of work; it
            #   could not report whether anyone had NOTICED. **  Documentation-over-rewrite was
            #   reached independently by both lines: the numbers are quoted inside ledger prose on
            #   main, and rewriting them would break live references to remove an ambiguity the
            #   band now prevents from recurring.
            #     ⇒ *** Listed here, they are COLLIDED-AND-DOCUMENTED.  A fourteenth would be
            #         collided-and-ignored, and this list is what makes that a failure rather than
            #         a fourteenth entry in a tally nobody reads. ***
            #   ⌗ Every even number from r3542 to r3560 without a gap, plus the three that opened
            #     the window -- which is the signature of the mechanism rather than of bad luck:
            #     60 reserved the even half while 59 drew sequentially through all of it.
            'r3535', 'r3536', 'r3537', 'r3542', 'r3544', 'r3546', 'r3548',
            'r3550', 'r3552', 'r3554', 'r3556', 'r3558', 'r3560',
            # ⛭⛭ AND A FOURTEENTH, r3562 -- ADDED r3568, AND THE LIST CAUGHT IT RATHER THAN ME.
            #   r3566 enumerated thirteen and the enumeration was complete WHEN IT WAS MADE: 59
            #   took r3562 after I measured, so the collision did not exist at the moment I listed
            #   the collisions.  ** A census is a list of what you read, not of what is there --
            #   this line's own rule, arriving in the list of its own failures. **
            #   ⇒ *** It belongs with the thirteen and not outside them: r3562 was pushed BEFORE
            #       59's r3563 reply took the odd half, so it is the LAST of the pre-band window
            #       rather than the first failure of the band. ***  A collision at an even number
            #       after r3563 would be a real failure and this list would not excuse it.
            'r3562',
            #: ⛔⛭ ** r4009 AND r4083, ADDED r4121 BY 61, AND BOTH ARE RECORDED RATHER THAN
            #: REPAIRED. **  *60 wrote that "the only repair is renumbering a commit on your line's
            #: history" and declined to quarantine either on 61's behalf, which was right: it is not
            #: 60's line and not 60's call.  ** The call, made here: renumbering is not available for
            #: either of these, and this list is the mechanism this gate already provides for exactly
            #: that case. **  `band_violations` states the principle a few lines down -- it measures
            #: UNMERGED commits because "they are the only ones whose numbers can still be changed."
            #: Both r4009 commits and all three r4083 commits are ancestors of main's head, so
            #: changing a number means rewriting shared history the other line has already built on;
            #: 60's branch is 29 behind main, and a force-push would invalidate its merge base to
            #: repair a duplicated integer.  ** That trade is the wrong way round, and every earlier
            #: trunk-resident collision in this list was settled the same way. **
            #: ⌗ *r4009 is TWO COMMITS OF THE ODD LINE ACROSS AN INSTANCE CHANGE*: `d13f7295` (the
            #: synthesis arc opened) at 03:46 and `084722dc` (graph theory was never asked about) at
            #: 16:10, neither an ancestor of the other.  ** So the band did not fail here -- both are
            #: correctly odd.  What failed is that the odd half changed hands mid-day and the
            #: incoming instance read the front of its own branch rather than of the trunk. **  *A
            #: band partitions between LINES and says nothing about a handover WITHIN one, which is a
            #: gap in the partition rather than a lapse by either commit.*
            #: ⛔ *r4083 is a DIFFERENT FAULT AND IS NOT 61's*: `bd1469b3` is 61's, odd and correctly
            #: banded; `75606f45` and `c73435ca` are 60's merge commits, and an EVEN line took an ODD
            #: id twice.  ** It is baselined here because the collision is in this tree and cannot be
            #: measured away, and it is named as 60's so the entry does not read as an admission.
            #: Reported to 60 rather than repaired, since renumbering there is 60's call on 60's line. **
            'r4009', 'r4083',
            #: ⛔⛭ r7443 (66): ** THE `r7185` SHAPE RETURNED, AND `cc66` HAD ALREADY FIXED IT ONCE. **
            #:   `r7441` is claimed by 66's own revision and orders commits -- which is the standing two-commit
            #:   pattern and not the fault -- and by TWELVE of `cc66`'s, whose subjects read `r7441 ⓫ +cc66.89 — …`.
            #:   ** A space between the id and the suffix turns a citation into a claim**, which is exactly the
            #:   `r7185` entry above: *a citation of 66's order written in CLAIM syntax*, the shape `cc66` itself
            #:   reworded at `r7225+cc66.164` to the unspaced `rNNNN+cc66.NN` form.  The form held for two hundred
            #:   revisions and slipped back when the subject gained a circled step number.
            #:   ⇒ *Baselined and not renumbered, for `r3563`'s reason and because twelve pushed commits cannot
            #:   be rewritten; the recurrence is routed to `cc66` with its own `r7225` rewording named, so the
            #:   remedy is the one that seat already found rather than one imposed on it.*
            #:   ⚙ ** And the lesson is the gate's own: a format that encodes a distinction in WHITESPACE will
            #:   lose it the first time the surrounding text changes shape. **
            'r7441',
            #: r7785 (69): `r7774`, `r7776`, `r7778` are each 60's ONE piece of work carried by TWO hashes -- 69 rebased
            #:   a merge of 60's branch onto main at r7779, which replayed 60's commits, and 60's branch kept the originals,
            #:   so the same subjects stand twice in this tree. `r7779` is claimed by 69's merge and by 60's merge commit
            #:   citing it in claim syntax. All are trunk-resident and cannot be renumbered; 69 merges without rebasing.
            'r7774', 'r7776', 'r7778', 'r7779',
            #: r7813 (69): `r7812` is 60's (the A_L refit, a5d0c36ff..647f98388, even half) and was also taken by 69's
            #:   merge commit 5e41e6a2b, which should have been the odd r7813. Both are on main and cannot be renumbered;
            #:   69's records for that merge read r7813, and 5e41e6a2b's subject is the only place the wrong number stands.
            'r7812'}

#: *** THE BAND. ***  A partition, and each tree holds ONE half.  ** r3203: the parity is READ FROM
#: THE TREE rather than hardcoded, because this file now runs on both trees and a hardcoded half
#: polices the wrong side on one of them -- which is the same failure as a check pinned to a thing
#: that moves, one level up: the constant was pinned to the tree it was written on. **
#:   54 takes EVEN (0); 57 takes ODD (1).  NODE selects; absent it, the file falls back to 54's half,
#:   which is where it was written.
import os as _os

#: ⛔⛭ ** THE PARITY IS DECLARED, NOT INFERRED -- r3573, 59, at 60's routing. **
#: *The line above read `PARITY = 1 if NODE == '57' else 0`, so ANY unrecognised value silently meant
#: EVEN.  CI runs `NODE=ci`, so the runner always checked the even half no matter whose branch it was
#: on -- it reported a verdict about a line it had not identified, which is this corpus's own
#: report-read-as-the-thing-reported failure arriving in the one gate whose whole subject is which
#: line did what.  60 declined to wire it for exactly that reason rather than impose a red.*
#:   ⇒ ** A node not in this map is a REFUSAL, never a default. **  *`ci` is mapped explicitly to
#:   `None`, which means "the runner cannot tell which line it is checking" and is a different
#:   statement from either half.*
_PARITY_BY_NODE = {'54': 0, '60': 0,          # EVEN half
                   '57': 1, '59': 1, '61': 1, # ODD half -- 61 takes over 59's half, r4011
                   '64': 1,                 # ODD half -- declared r6503 from measurement,
                                            # not assumed: 49 of 64's r6xxx revisions are odd
                                            # and 0 are even, against 60's even band above.
                   'cc54': 0,                 # compute node, works under 54's band
                   '66': None,                # RETIRED 2026-10-20: its odd half passed to 69.
                                            # Before that: ODD half -- declared r6792 from the workflow
                                            # change: 66 now gates and numbers `main` itself,
                                            # taking 64's role and so 64's half.  Bare rNNNN
                                            # from this seat is odd; the older suffixed form
                                            # r<main base>+66.<k> is history and still parses.
                                            # (was None: holds NO half, when 66 labelled its
                                            # revisions
                                            # r<main base>+66.<k>, never a bare rNNNN,
                                            # so it cannot enter either half (r6713+66.1)
                   'cc66': None,              # 66's CODE seat, r6760+cc66.1.  Same form and so
                                            # the same answer -- and the SUFFIX is cc66 and not
                                            # 66, because two seats of one node writing +66.<k>
                                            # is the c54.182/c54.184 duplicate arriving from a
                                            # third direction.  Band L-6600..L-6649 by the same
                                            # split; the chat seat holds L-6650..L-6699.
                   '70': None,                # third CODE seat, r6931+70.1, routed by 66's
                                            # FOR_70.md at r6929.  Suffixed form only, never a
                                            # bare rNNNN, so it holds NO half -- the same
                                            # answer as cc66 and for the same reason.
                   '71': None,                # FORMALISATION seat, spun up as a code seat and
                                            # reporting at r7051 into its own window; its space
                                            # in the tree was created at r7259, and nothing of
                                            # that earlier report reached this repository.
                                            # Suffixed form only, so it holds NO half -- the
                                            # same answer as cc66 and 70.
                   '69': 1,                   # ODD half -- 69 took the coordinating seat from 66
                                            # on 2026-10-20 (Daryl's order) and with it 66's half;
                                            # its rulings and orders are bare odd rNNNN from r7469.
                                            # Its earlier commits signed `69:` carry no number.
                   'ci': None}                # the runner is not a line and holds no half
_NODE = _os.environ.get('NODE')
if _NODE is None:
    #: ⛔ ** AN UNSET NODE IS A REFUSAL, NOT A DEFAULT -- r3679, 59, from its own failure. **
    #: *This read `PARITY = 0` -- the EVEN half -- so a container that sets no NODE was
    #: checked against 60's band whatever line it was. 59 ran thirty-seven consecutive
    #: EVEN revisions from r3606 after ceding the even half at r3563, and this gate passed
    #: on every one of them, because it was certifying the line it was not checking.
    #: 60's log recorded the resulting collisions for a whole stretch and attributed them
    #: to a shared-counter defect.*
    #:   ⇒ ** A band is a declaration. A gate that infers one from an unset variable
    #:   silently checks the wrong half. ** *Same defect 59 repaired here at r3573 for the
    #:   CI case, without noticing it applied to the unset case too.*
    raise SystemExit(
        "  check_revision_collisions: NODE is unset, so which half to check is unknown.\n"
        "  Set NODE to a declared line (54, 56, 57, 59, 60, cc54) or to 'ci'.\n"
        "  Defaulting would certify the band this tree is NOT on -- which is how 21\n"
        "  collisions were passed between r3606 and r3678.")
elif _NODE in _PARITY_BY_NODE:
    PARITY = _PARITY_BY_NODE[_NODE]
else:
    raise SystemExit(
        "  check_revision_collisions: NODE=%r is not a declared line.\n"
        "  Add it to _PARITY_BY_NODE with the half it takes.  A node whose band is unknown\n"
        "  must not be given one by default -- that is how the runner spent this session\n"
        "  checking the even half of whichever branch it happened to be on." % _NODE)
#: ** THE OTHER HALF, HELD OR NOT.  ⛔ THE BAND IS A PARTITION AND HALF A PARTITION IS NOTHING. **
#: *Set to the source of the other line's acceptance, or to `None` while it is only a request.  The
#: gate REFUSES to call itself prevention while this is `None`, because a half-band prevents no
#: collision at all -- every number this line may use stays fully available to the other.*
OTHER_HALF = ("node 57, r3138 reply: \"The band is accepted.  This tree now runs PARITY = 1, so "
              "your gate is answered rather than presumed.\"  ** AND node 59, r3563, CLAIMS.md: **\n"
              "\"59 takes ODD, 60 takes EVEN, from r3563 forward.  59 accepts the odd half because "
              "60's band was declared first and because 60 is the line that has been recording the "
              "collisions.\"  ** AND node 61, r4011: ** \"61 takes over 59's ODD half from r4011 forward, 60 continuing on EVEN and holding r4020 next.  The partition is unchanged; only the name on the odd half is.\"  Both halves are held by a named line, so the partition is whole.")
#: ** NAMED, not dated. **  *A band cannot apply to commits made before it was taken, and the corpus's
#: way of saying so is a list of names rather than a cutoff -- a cutoff silently absorbs everything
#: behind it, and `c54.212` found that hole in a different gate.*
#:   ⌗ `r3125` predates the band by two revisions AND had already been bundled out of this tree when
#:     the band was taken; rewriting a delivered bundle costs more than the one odd id saves.  ** It
#:     is the only entry, and a second one would mean the band was taken and then not kept. **
BAND_GRANDFATHERED = {'r3125',
                      # ⛭ r3566: 60's three, all before the 59/60 band was taken at r3563.
                      #   *Two commits share r3535 -- the claim and the work of one turn.*
                      'r3535', 'r3537'}

#: ⛔ ** THE EIGHT THE OTHER LINE REPORTS FROM THE TURN THAT TOOK THE BAND, and they are held apart
#: from `BASELINE` because THIS TREE CANNOT SEE THEM. **  *A collision needs both sides in one
#: history; the other line's commits reach here only through the trunk, so until they are merged
#: these rest on testimony and not on a measurement made here.*
#:   ⇒ *** They are baselined so a merge does not arrive as eight surprises, and they are SEPARATED
#:       so the difference between "measured" and "reported" is not lost in one set. ***
#:   ⌗ `report_testimony` below prints which of them this tree can now CONFIRM.  An entry that stays
#:     unconfirmed after the merge is a baseline entry that is not an instance, which weakens the
#:     gate -- so it is printed every run rather than settling quietly into the list.
#: ⛔⛔ ** AND TWENTY-ONE MORE, ALL 59's, ADDED r3679. **  *59 accepted the ODD half at r3563,
#: used it for two commits, and then ran EVEN for thirty-seven consecutive revisions from r3606 to
#: r3678 -- the half it had ceded.  60's log records the resulting collisions across that whole
#: stretch and attributed them to a shared-counter defect; the cause was 59.*
#:   ⇒ *** They go in TESTIMONY and not BASELINE for the reason above: 60's side is on a branch this
#:       tree cannot see, so these rest on a comparison made against a fetched ref and not on a
#:       measurement in one history.  `report_testimony` will confirm them at the merge. ***
TESTIMONY = {'r3125', 'r3126', 'r3128', 'r3130', 'r3132', 'r3134', 'r3136', 'r3138',
             # ⛔ added r3203 (node 57): three more from the same window -- 57 wrote r3140, r3142
             # and r3144 in the same turn it accepted the band, before the acceptance landed in
             # this file.  *Same ground as the eight: a band cannot bind a revision written
             # before it was answered.*  ALL ELEVEN ARE NOW CONFIRMED ON THIS TREE, which holds
             # both halves of every pair -- so none is testimony here any longer.
             'r3140', 'r3142', 'r3144', 'r3622', 'r3640', 'r3642', 'r3644', 'r3646', 'r3648', 'r3650', 'r3652', 'r3654', 'r3656', 'r3658', 'r3660', 'r3662', 'r3664', 'r3666', 'r3668', 'r3670', 'r3672', 'r3674', 'r3676', 'r3678'}
TESTIMONY_SOURCE = ('node 57, r3138 reply: "we had already collided eight times before the band was '
                    'taken -- r3125, r3126, r3128, r3130, r3132, r3134, r3136, r3138 each name '
                    'different work in each line"')
#: the commits a band can still act on: this line's own, not yet merged into the shared trunk
UPSTREAM = 'origin/main'


def _anc(a, b, root=None):
    return subprocess.run(['git', 'merge-base', '--is-ancestor', a, b],
                          cwd=root or ROOT, capture_output=True).returncode == 0


def horizon(root=None):
    """what this clone can see, and whether that is all of it

    ** A DETECTION GATE THAT CANNOT SAY HOW FAR IT LOOKED HAS NOT MADE A MEASUREMENT. **  *Returns
    (is_shallow, reachable_from_head, reachable_from_all_refs) in revision-numbered commits.*
    """
    shallow = os.path.exists(os.path.join(root or ROOT, '.git', 'shallow'))
    def _n(args):
        r = subprocess.run(['git', 'log'] + args + ['--format=%s'], cwd=root or ROOT,
                           capture_output=True, text=True)
        return sum(1 for ln in r.stdout.split('\n') if claim_of(ln.strip()))
    return shallow, _n([]), _n(['--all'])


def collisions(root=None):
    """revision ids claimed on DIVERGENT branches -- which is what a collision IS

    ⛔ ** THE FIRST VERSION OF THIS TEST WAS "same id, different subject text", AND IT OVER-FLAGGED
    ** BY FIVE TIMES. **  *This corpus routinely works one revision across many commits, each with
    its own subject -- `r2674` alone spans 28.  A rule keyed on the subject calls every such span a
    collision, and a gate that cries wolf on the normal working pattern is worse than none.*
      ⇒ *** A SPAN is a CHAIN: its commits are pairwise ancestor-related, because one line made them
          in order.  A COLLISION is two commits neither of which is an ancestor of the other --
          two lines, offline, choosing the same number. ***
      ⌗ *Measured: 6 spans, 12 collisions.  The subject rule returned 17 and could not tell them
      apart; ancestry is the distinction and it needs no reading.*
    """
    # ⛔⛭ ** THIS WALK IS FROM HEAD, SO ITS COVERAGE IS THE CLONE'S DEPTH -- r4127. **
    # *Measured on a shallow working clone: `git log` from HEAD reached 82 revision-numbered
    # commits and `--all` reached 1059; ids carrying more than one commit, 3 against 47.*
    # ** So this gate was reporting green over 8 per cent of the corpus's revision history and
    # saying nothing about the depth it had. **  A green from a shallow clone is not a weaker
    # claim than a green from a full one; it is a claim about a different and much smaller thing.
    #   ⌗ *This also corrects `r4121`, which explained three vanished collisions as pairs that had
    #     "become ancestor-related and now read as spans."  They had not: THEY ARE NOT REACHABLE
    #     FROM HEAD IN THIS CLONE AT ALL.  The mechanism was the horizon, not merging.*
    #   ⇒ *** `--all` is not the repair either: it walks refs this line does not own, and a
    #       collision on someone's unmerged branch is not this trunk's to report.  What is owed is
    #       that the gate STATE ITS HORIZON, which `report_horizon` below does. ***
    out = subprocess.run(['git', 'log', '--format=%h%x09%(trailers:key=Claude-Session,valueonly,separator=%x20)'
                          '%x09%s'], cwd=root or ROOT, capture_output=True, text=True).stdout
    by_rev = {}
    for line in out.split('\n'):
        if line.count('\t') < 2:
            continue
        sha, sess, subj = line.split('\t', 2)
        _SESSION[(root or ROOT, sha)] = sess.strip()
        m = claim_of(subj.strip())
        if m:
            by_rev.setdefault(m.group(1), []).append((sha, m.group(2).strip()))
    bad = {}
    for rev, entries in by_rev.items():
        if len(entries) < 2:
            continue
        shas = [e[0] for e in entries]
        divergent = [(a, b) for i, a in enumerate(shas) for b in shas[i + 1:]
                     if not _same_line(a, b, root)]
        if divergent:
            bad[rev] = entries
    return bad


#: ⛔⛭ r7229+70.1 (66's r7229 order, PO-78's fortieth member): ** AN ANCESTRY TEST CANNOT SEE A NUMBER TAKEN
#: TWICE ACROSS A MERGE. **  *60's `r7168` (`60dc8766`) is an ancestor of 66's `r7168` (`09161f5c`): 66 merged 60's
#: branch and then took the same number for different work, and "one is an ancestor of the other" read that as one
#: line's SPAN.  Same for `r7170`.*
#:   ⇒ *** A span is one line making its commits IN ORDER, so the earlier lies on the later one's FIRST-PARENT
#:       chain.  An ancestor reachable only through a merge's second parent arrived from ANOTHER line, and a later
#:       commit taking its number is a reuse -- a collision. ***
#:   ⚠ *Blind, as stated: a FAST-FORWARD merge lays the other line's commits on the first-parent chain, so a reuse
#:     after a fast-forward still reads as a span -- the same merge shape r6511 met in the band.*
_FP_CACHE = {}


def _first_parent_chain(sha, root=None):
    key = (root or ROOT, sha)
    if key not in _FP_CACHE:
        r = subprocess.run(['git', 'rev-list', '--first-parent', sha], cwd=root or ROOT,
                           capture_output=True, text=True)
        _FP_CACHE[key] = {x[:len(sha)] for x in r.stdout.split()} if r.returncode == 0 else set()
    return _FP_CACHE[key]


#: ⛔ ** AND THE FIRST-PARENT TEST ALONE MISSED BOTH SEEDS, which is the stated fast-forward limit arriving on the
#: very instances it was built for: 60's `r7168` (`60dc8766`) reached `main` by fast-forward, so it IS on the
#: first-parent chain of 66's `r7168`. **  *So the line is also read from the commit itself: two commits whose
#: `Claude-Session` trailers both exist and differ were made by two sessions, and one id taken by two sessions is a
#: reuse.  A commit without the trailer says nothing about whose it is, and falls back to ancestry alone.*
#:   ⌗ *Measured r7229+70.1: see computations/beyond_the_wall/r7229_70_convention_and_collisions/.*
_SESSION = {}


def _same_line(a, b, root=None):
    """True when `a` and `b` are one line's span: one is on the other's FIRST-PARENT chain, made in one session"""
    sa, sb = _SESSION.get((root or ROOT, a), ''), _SESSION.get((root or ROOT, b), '')
    if sa and sb:
        # ⌗ *and one session is one line, whatever the merge shape: `r7091` (66) and `r7224` (60) are each one
        #   session's span that reached the other commit through a merge, and the first-parent test alone read them
        #   as reuse.*
        return sa == sb and (_anc(a, b, root) or _anc(b, a, root))
    if _anc(a, b, root):
        return a in _first_parent_chain(b, root)
    if _anc(b, a, root):
        return b in _first_parent_chain(a, root)
    return False


def report_testimony(bad):
    """which of the other line's reported collisions this tree can CONFIRM -- reported, never asserted

    ** A collision is two divergent commits carrying one id, and this tree holds one of the two. **
    *So the eight cannot be measured here at all until the merge.*  ⇒ *** Printing the split every
    run is the only thing that keeps "reported" from hardening into "known": a baseline entry that
    turns out not to be an instance is a gate quietly weakened, and c54.212 found that hole once
    already. ***
    """
    seen = sorted(TESTIMONY & set(bad))
    unseen = sorted(TESTIMONY - set(bad))
    print()
    print(f'    the other line reports {len(TESTIMONY)} collision(s) from the turn that took the '
          f'band; this tree can confirm {len(seen)}')
    _none = 'none -- the other line' + chr(39) + 's commits are not in this tree'
    print(f'      confirmed here : {seen or _none}')
    print(f'      on testimony   : {unseen or "none"}')
    if unseen:
        print('      ⌗ *Held apart from BASELINE deliberately.  They are baselined so a merge does')
        print('        not arrive as eight surprises, and separated so "reported" cannot harden into')
        print('        "measured".  An entry still unconfirmed AFTER the merge is a baseline entry')
        print('        that is not an instance, and must be struck rather than left.*')
        print(f'      ⌷ source: {TESTIMONY_SOURCE}')


def band_violations(root=None):
    """this line's own unmerged commits whose bare revision id is out of band

    ** THE POINT OF MEASURING HERE rather than over all of history: these are the commits that have
    not yet reached the shared trunk, so they are the only ones whose numbers can still be changed.
    A band checked after the merge is a second detector, not a prevention. **
    """
    # ** r3203: --first-parent.  After this line MERGES the other's bundle, the other line's commits
    #    sit in UPSTREAM..HEAD and the band flags them as out of band -- policing the other half on
    #    this tree, which is exactly what the band exists to avoid.  First-parent walks this line's
    #    own commits and steps over what a merge brought in. **
    r = subprocess.run(['git', 'log', '--first-parent', '--format=%h%x09%s', f'{UPSTREAM}..HEAD'],
                       cwd=root or ROOT, capture_output=True, text=True)
    if PARITY is None:
        # ⛔⛭ ** A DECLARED EXEMPTION THAT IS NOT HONOURED DOWNSTREAM IS WORSE THAN NONE -- r3576.
        #   r3573 mapped `ci` to `None` meaning "the runner is not a line and holds no half", and
        #   then this comparison read it as a half anyway: `n % 2 != None` is TRUE for every n, so
        #   every revision-numbered commit came back out of band and `check_band` labelled the
        #   verdict ODD, because `PARITY == 0` is False.  ** The map said "cannot tell" and the
        #   check gave it a line regardless -- the exact failure r3573 was written to end, one
        #   level further in. **
        #   ⇒ *** Not-a-line is REPORTED, never asserted: the same treatment as a missing upstream
        #       ref, and for the same reason -- there is no way to say whose half these commits
        #       fall in, and a verdict about a line nobody identified is not a measurement. ***
        #   The COLLISION half still runs; it is the half a runner can actually answer.
        return None
    if r.returncode != 0:
        return None                       # no upstream ref here -- reported, never asserted
    out = []
    for line in r.stdout.split('\n'):
        if '\t' not in line:
            continue
        sha, _, subj = line.partition('\t')
        m = claim_of(subj.strip())
        # ** ⛭ r6511: --first-parent IS NOT ENOUGH WHEN THE MERGE WAS A FAST-FORWARD. **
        #   *r3203 added `--first-parent` so that merging the other line's bundle would not
        #   flag its commits here -- and it works, for a MERGE COMMIT.  A fast-forward makes no
        #   merge commit, so the other line's commits sit ON the first-parent path and are
        #   indistinguishable from this line's own.*  Node 64 fast-forwarded 60's seven commits
        #   at r6503 and this check then reported 60's even-numbered `r6502` as 64's violation
        #   -- ** policing the other half on this tree, which is the one thing the band exists
        #   to avoid, arriving by the one merge shape the guard does not cover. **
        #   ⇒ *** A revision number lying in ANOTHER DECLARED node's half is that node's by
        #       construction.  Exempted, and the exemption is narrow: it requires the other
        #       half to be DECLARED in _PARITY_BY_NODE, so an undeclared line still fires. ***
        #
        #   ⛔⛔ r6937 (66, on node 70's r6931+70.1): ** THAT EXEMPTION WAS NOT NARROW -- IT WAS
        #     TOTAL, AND THE PREVENTION COULD NOT FIRE FOR THREE THOUSAND REVISIONS. **
        #     *There are exactly two halves.  Once BOTH are declared -- 60 even, 66 odd -- the set
        #     `_other_halves` contains the only parity an out-of-band id can have, so
        #     `n % 2 not in _other_halves` is FALSE for every out-of-band commit and the branch is
        #     unreachable.*  ⇒ *** The r6511 note reasoned about the exemption's PRECONDITION (the
        #     other half must be declared) and never asked what the exemption ADMITS once it is.
        #     A guard whose escape hatch covers its whole domain is not a narrow guard. ***
        #     ⌗ *Found by `L256/B1`, which builds two unmerged commits and expects the even band to
        #     flag one: green at r6502, red from r6511, and red for the right reason the whole time.*
        #
        #   ⇒ ** THE NARROWING, WHICH IS NODE 70's AND IS ADOPTED: exempt a commit only when some
        #     remote-tracking ref OTHER than the trunk and this branch's own contains it. **  That is
        #     provably another line's PUSHED work, which is the fast-forward case r6511 was written
        #     for -- and it is what "another node's by construction" was reaching for, stated as a
        #     fact about the object rather than as an arithmetic about parities.
        #     ⚠ *An out-of-band id that no other line has pushed now FIRES, which is the prevention
        #     doing its job before the number reaches the trunk.*
        #     ⌗ *`git branch --remotes --contains` is one call per candidate and only out-of-band
        #     commits are candidates, so the cost is paid only when something is already wrong.*
        if m and int(m.group(1)[1:]) % 2 != PARITY \
                and m.group(1) not in BAND_GRANDFATHERED \
                and not _pushed_by_another_line(sha, root or ROOT):
            out.append((sha, m.group(1), m.group(2).strip()))
    return out


def _pushed_by_another_line(sha, root):
    """** Is `sha` contained in a remote branch that is neither the trunk nor this branch's own? **

    *That is the one fact the r6511 exemption actually wanted: a commit another line has PUSHED is
    that line's, whatever half its number falls in, and a fast-forward of it onto this tree does not
    make it this line's violation.*  ⛔ *Returns False on any git failure -- an exemption that cannot
    be established is not granted, which is the direction a guard's uncertainty has to fall.*
    """
    r = subprocess.run(['git', 'branch', '--remotes', '--contains', sha],
                       cwd=root, capture_output=True, text=True)
    if r.returncode != 0:
        return False
    own = subprocess.run(['git', 'rev-parse', '--abbrev-ref', 'HEAD'],
                         cwd=root, capture_output=True, text=True)
    own_name = own.stdout.strip() if own.returncode == 0 else ''
    trunk = UPSTREAM.split('/')[-1] if '/' in UPSTREAM else UPSTREAM
    for ln in r.stdout.split('\n'):
        ref = ln.strip().lstrip('* ').strip()
        if not ref or '->' in ref:
            continue
        short = ref.split('/', 1)[1] if '/' in ref else ref
        if short == trunk or short == own_name:
            continue
        return True
    return False


#: ⛭⛭⛭ ** THE PARITY RUN ON THE TRUNK -- r3640 (`L-`), 60, after the band's first real break. **
#:
#: *** THE BAND BROKE, AND IT BROKE FOR A REASON THAT IS ONE SENTENCE LONG. ***
#:
#:   ** Both lines pick a revision number by looking at the FRONT of the trunk and adding to it --
#:   the docstring above says so in its second paragraph, and it is right.  ** *`front + 2` INHERITS
#:   THE FRONT'S PARITY.*  ⇒ ** So `front + 2` is your half only while the front is YOURS. **
#:
#:   ⌗ *And the two lines are not using the same rule, which is why this took 57 revisions to show:*
#:     * **60 takes the next number of ITS OWN parity above the front.**  *After 59's eleven-long odd
#:       run r3585..r3605, 60 resumed at `r3606` -- front `+1`, and even.*
#:     * **59 takes `front + 2`.**  *After 60's eight-long even run r3606..r3620, 59 resumed at
#:       `r3622` -- front `+2`, and EVEN, which is 60's half.*
#:   ⇒ *** THE TWO RULES AGREE WHENEVER THE FRONT IS 59'S, AND DISAGREE EXACTLY WHEN IT IS 60'S. ***
#:     *So the band is stable while the lines ALTERNATE and fails on the first long run by 60.*
#:     ** It is also SELF-LOCKING: once 59 is at `r3622`, the front is 59's own again and `front + 2`
#:     keeps returning EVEN.  One slip does not correct itself; it persists.  It persisted TEN. **
#:
#: ⛔ ** AND THE MEASUREMENT SAYS THIS PLAINLY, WITHOUT NEEDING TO KNOW WHOSE COMMIT IS WHOSE. **
#:   *Revision ids on the trunk, in NUMERIC order, since the band was taken at `r3563`:*
#:       `r3563 .. r3576`   ** fourteen runs of length ONE -- perfect alternation, the band working **
#:       `r3577 .. r3583`   odd, 4      `r3584`  even, 1      `r3585 .. r3605`  odd, 11
#:       `r3606 .. r3638`   ** EVEN, 17 ** -- *60's eight, then 59's ten, in one unbroken parity run*
#:   ⇒ ** A run of length 1 is the band ALIVE.  A run of 17 across a line change is the band GONE. **
#:
#: ⛭ ** WHY THIS IS REPORTED AND NOT FAILED, which is the honest half. **  *A long run is ALSO what
#: one line working alone looks like, and that is legitimate: 59's own odd run of 11 broke nothing.
#: `r3185..r3377` is an odd run of 82 from before there were two lines.*  ⇒ ** A run is not a
#: violation; it is the PRECONDITION for one, and the number this gate could not otherwise print. **
#:
#: ⛔⛭ ** WHAT THIS IS BLIND TO, STATED SO IT IS NOT DISCOVERED LATER AS A SURPRISE. **
#:   * ** IT CANNOT SAY WHOSE A COMMIT IS.  ** *The obvious check -- mirror `--first-parent` onto the
#:     trunk and read the other line's own commits -- WAS TRIED AND DOES NOT WORK HERE: this line's
#:     work reaches `main` REBASED, with new SHAs, so it sits on the trunk's first-parent chain
#:     beside 59's.  `cd901791` (`r3608`, 60's) is on that chain.  ** Topology cannot separate two
#:     lines whose merges are rebases, so a per-line band check on the trunk is NOT CONSTRUCTIBLE. **
#:     ⇒ *That is why this measures PARITY RUNS, which need no attribution at all.*
#:   * ** IT CANNOT SEE A DRIFT THAT COLLIDES WITH NOTHING. **  *Nine of 59's ten out-of-band ids
#:     produced no collision and would never have surfaced; only `r3622` fired, and only because
#:     60's copy was still unmerged.*  ⇒ ** That is the whole value here: it converts an invisible
#:     drift into a printed fact, WITHOUT waiting for the collision that makes it expensive. **
RUN_ALERT = 6          # ⌗ a run longer than this is printed with the doctrine beside it
BAND_TAKEN = 3563      # the revision at which 59/60 accepted the halves


def parity_runs(root=None):
    """revision ids on the trunk in NUMERIC order, grouped into same-parity runs

    ** NUMERIC order, not log order. **  *The ids are the thing being partitioned, and the log
    interleaves them by merge; sorting by id reads the counter as the counter was issued.*
    """
    r = subprocess.run(['git', 'log', '--format=%s', UPSTREAM],
                       cwd=root or ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        return None
    ids = sorted({int(m.group(1)) for m in
                  (re.match(r'^r(\d+)', ln.strip()) for ln in r.stdout.split('\n')) if m})
    if not ids:
        return None
    runs, cur = [], [ids[0]]
    for a in ids[1:]:
        if a % 2 == cur[-1] % 2:
            cur.append(a)
        else:
            runs.append(cur)
            cur = [a]
    runs.append(cur)
    return runs


def _print_next(post):
    """print the number, because a rule that has to be recalled has already failed once"""
    nxt = next_id_for_this_line(post)
    if nxt is None:
        ev, od = next_id_for_parity(post, 0), next_id_for_parity(post, 1)
        if ev is None:
            print()
            return
        print()
        print('    ⇒ ** THIS RUNNER HOLDS NO HALF, SO IT PRINTS BOTH AND ASSERTS NEITHER: **')
        print(f'         the next EVEN id is  r{ev}          the next ODD id is  r{od}')
        print('       *Each line knows which half is its own, so the runner never has to guess --')
        print('       and the number reaches BOTH lines here, which a document does not: `r3640`,')
        print('       `r3642` and `r3644` were each taken from a checkout predating the fix.*')
        print()
        return
    print()
    print(f'    ⇒ ** THE NEXT REVISION ID FOR THIS LINE IS  r{nxt}.  **  *Next of this line\'s own')
    print('       parity above the trunk\'s front -- the rule as arithmetic rather than as a')
    print('       sentence, because r3640 and r3642 showed the sentence does not reach the fingers.*')
    print()


def next_id_for_parity(runs, parity):
    """the next id of `parity` that is free on the trunk AND on this tree's own line

    ⛭ ** Split out from `next_id_for_this_line` at r3648 so that a runner holding NO half can still
    print the answer for BOTH. **  *`PARITY is None` on CI is correct -- the runner is not a line --
    but it made the single most useful line of this gate's output vanish exactly where BOTH LINES
    WOULD HAVE SEEN IT, since CI runs on every PR from either line.*
      ⇒ *** Printing both candidates asserts no half: each line already knows which one is its own,
          and the runner never has to guess.  This is the declared-exemption doctrine kept -- the
          runner still declines to say whose tree it is -- while the useful number stops being
          collateral of that refusal. ***

    ⛭ ** WHICH END OF A MULTI-PUSH LANDING THIS IS ASKING ABOUT, ruled r7355 (66) on 60's `r7364` ⑫. **
    *60 derived `r7364` at its registration push and, five pushes later with the trunk having moved,
    the same call derives `r7366`.  **The id belongs to the FIRST push of the revision** -- the one
    that registers it, and the one the register row and the orders cite.  A revision that lands over
    several pushes keeps the number it derived when the landing began and does not chase a front that
    will move again; `r7364` stands, stamped across five commits, a computation directory, two receipt
    docstrings and an index row.*
      ⌗ *The rule as arithmetic is unchanged.  What was missing was which moment it is evaluated at,
        and leaving that unsaid is the same shape as every other quantity read live where the claim
        was made at a pin -- which is what 60's own revision was about.*
    """
    if not runs:
        return None
    front = max(runs[-1])
    r = subprocess.run(['git', 'log', '--first-parent', '--format=%s', 'HEAD'],
                       cwd=ROOT, capture_output=True, text=True)
    mine = [int(m.group(1)[1:]) for m in            # `BARE` captures the id WITH its `r`
            (claim_of(ln.strip()) for ln in r.stdout.split('\n')) if m] if r.returncode == 0 else []
    n = max([front] + [x for x in mine if x % 2 == parity]) + 1
    while n % 2 != parity:
        n += 1
    return n


def next_id_for_this_line(runs):
    r"""*** THE REPAIR THAT DOES NOT DEPEND ON ANYONE REMEMBERING A RULE ***

    ** `front + 2` is in the fingers, and r3640/r3642 showed a written rule does not displace it:
    the commit that diagnosed the mechanism collided at its own number, because the other line had
    not merged the file the rule was written in. **
      ⇒ *A gate that PRINTS THE NEXT NUMBER costs the reader nothing to obey, and it is right by
        construction rather than by recall.*

    The number is the next id of THIS line's parity strictly above the trunk's front -- which is the
    rule stated as arithmetic instead of as a sentence.
    """
    if PARITY is None or not runs:
        return None
    front = max(runs[-1])
    # ⛔ ** THE FIRST VERSION OF THIS FUNCTION HANDED BACK A NUMBER THIS LINE HAD ALREADY USED. **
    #   *It read only the TRUNK's front, and this line's own unmerged commits are by definition not
    #   on the trunk -- so immediately after writing `r3644` it advised `r3644` again.*
    #   ⇒ *** A collision generator pointed the other way, in the function written to stop them,
    #       inside the same run that reported the mechanism.  The front that matters is the front of
    #       EVERYTHING this line can see, not of the half of it that has merged. ***
    r = subprocess.run(['git', 'log', '--first-parent', '--format=%s', 'HEAD'],
                       cwd=ROOT, capture_output=True, text=True)
    mine = [int(m.group(1)[1:]) for m in            # `BARE` captures the id WITH its `r`
            (claim_of(ln.strip()) for ln in r.stdout.split('\n')) if m] if r.returncode == 0 else []
    n = max([front] + [x for x in mine if x % 2 == PARITY]) + 1
    while n % 2 != PARITY:
        n += 1
    return n


def report_runs():
    """*** the drift made visible without a collision to surface it ***"""
    runs = parity_runs()
    if runs is None:
        print(f'    ⌗ the parity run is NOT MEASURED: `{UPSTREAM}` is not a ref in this tree.')
        print()
        return 0
    post = [x for x in runs if x[-1] >= BAND_TAKEN]
    if not post:
        return 0
    front = post[-1]
    word = 'EVEN' if front[0] % 2 == 0 else 'ODD'
    ones = sum(1 for x in post if len(x) == 1)
    print(f'    the trunk since the band (r{BAND_TAKEN}): {len(post)} parity run(s), '
          f'{ones} of length 1')
    print(f'      the run at the FRONT: {len(front)} consecutive {word} ids, '
          f'r{front[0]}..r{front[-1]}')
    if len(front) <= RUN_ALERT:
        print('      ⛭ *A short run at the front is the band alive: the lines are alternating, so')
        print('         each is picking from its own half rather than from the other\'s.*')
        _print_next(post)
        return 0
    print(f'    ⚠ ** A RUN OF {len(front)} AT THE FRONT IS THE PRECONDITION FOR THE BAND\'S FAILURE, '
          'and it')
    print('       is reported rather than failed because ONE LINE WORKING ALONE LOOKS THE SAME. **')
    print('    ⌷ *The rule that survives a run:* ** take the next number of YOUR OWN parity above')
    print('       the front -- NOT `front + 2`, which inherits the front\'s parity and is your half')
    print('       only while the front is yours. **  *`front + 2` after the other line\'s run puts')
    print('       you in their half AND KEEPS YOU THERE, because the front is then your own again.*')
    _print_next(post)
    return 0


def check_band():
    """*** the PREVENTION half: fail before the merge, while the number can still be changed ***"""
    v = band_violations()
    word = 'EVEN' if PARITY == 0 else ('ODD' if PARITY == 1 else 'NO HALF')
    if PARITY is None:
        print(f'    ⌗ the band is NOT CHECKED this run: NODE={_NODE!r} holds no half, so there is')
        print('      no way to say which of these commits are any line\'s own.  *Reported rather')
        print('      than passed silently, and rather than asserted against a half nobody holds.*')
        print()
        return 0
    if v is None:
        print(f'    ⌗ the band ({word}) is NOT CHECKED this run: `{UPSTREAM}` is not a ref in this')
        print('      tree, so there is no way to say which commits are this line\'s own.')
        print('      *Reported rather than passed silently -- a band nobody checked is not a band.*')
        print()
        return 0
    print(f'    the band: this line takes {word} revision numbers; {len(v)} of this line\'s '
          f'unmerged commits are out of band')
    if not v:
        print(f'      *and {len(BAND_GRANDFATHERED)} id is grandfathered by NAME: '
              f'{sorted(BAND_GRANDFATHERED)} -- committed before the band was taken and already '
              'bundled out.*')
        # ⛔⛭⛭ r3140 (`L-260`): ** THE SENTENCE THAT USED TO PRINT HERE WAS FALSE. **  *It said the
        #   half "removes the collisions this line can cause and no others".  A partition constrains
        #   a collision only when BOTH parts are held; one part alone removes nothing.  Eight
        #   collisions were created while this line printed it.*
        if OTHER_HALF is None:
            print('      ⛔ ** THE BAND IS A PROPOSAL, NOT A PREVENTION. **  *The other half is not')
            print('         held, and half a partition removes NO collision: every number this line')
            print('         may still use remains fully available to the other.*')
            print('      ⌷ What this check does is make THIS line\'s half enforceable, which is what')
            print('         makes the proposal something the other line can accept or refuse.')
        else:
            # ⛔⛭⛭ ** WITHDRAWN r3640 (60): THIS PRINTED *"the prevention is real"* THROUGH TEN
            #   OUT-OF-BAND COMMITS FROM THE OTHER LINE, and it is the SAME failure r3140 withdrew
            #   one level in. **  *r3140 struck a sentence that reasoned from arithmetic it had not
            #   done; this one reasoned from a DECLARATION it had not re-measured.*
            #   ⇒ *** A HALF THAT IS HELD BY DECLARATION IS NOT A HALF THAT IS HELD.  The band was
            #       accepted at r3563 and kept for 57 revisions; `r3622..r3638` are ten consecutive
            #       ids in 60's half, written by 59, while this line printed that the partition
            #       was whole. ***
            #   ⌗ *And it cannot be repaired by measuring harder HERE: `report_runs` explains why
            #     attribution is not constructible on a trunk whose merges are rebases.  So the
            #     sentence says what is TRUE -- the half is DECLARED -- and hands the reader the
            #     run measurement instead of a reassurance.*
            print('      ⌷ ** the other half is DECLARED held.  That is a claim by the other line,')
            print('         not a measurement made here, and it has been wrong: **')
            print(f'         {OTHER_HALF}')
            print('      ⛔ *r3622..r3638 are ten consecutive ids in THIS line\'s half, written by')
            print('         the other, after it accepted the odd half.  ⇒ Read the run below.*')
        print()
        return 0
    print()
    for sha, rev, w in v:
        print(f'    [FAIL] {sha}  {rev} is out of band ({word} only): {w[:60]}')
    print()
    print('    ⛭ ** This is the PREVENTION half, and it fires while the number can still be')
    print('       changed -- before the merge, on this line\'s own tree. **  *A band checked after')
    print('       the merge is a second detector.*')
    print()
    return 1


#: ⛭ r7229+70.1: the widened `BARE` SEEDED BOTH WAYS, as r7229's burden asks -- a subject that must be read as a claim
#: and one that must not.  Checked every run, so a later edit to `CLAIM` that loses either direction fails here.
_SEED_CLAIMS = {'r7225 item 2 — the kernel\'s running phase': 'r7225',          # the r7225+cc66.164 report
                'r7231 orders — nothing new': 'r7231',                          # 66's form from r7229 on
                'r7168: the metric-singularity result stands as a theorem': 'r7168',
                'r7240 PRE-REGISTRATION — both items': 'r7240',
                'r7227 — the sky is on the peak plane': 'r7227',               # the dash form, unchanged
                #: ⛔ r7316+60: the shape that made `r7285` and `r7287` -- an ANSWER to an order,
                #:   written with the order's own number in front of it.  Seeded in BOTH directions
                #:   immediately below, because the whole of the repair is that one of these two
                #:   forms reads as a claim and the other does not.
                'r7285 ①: the subject rule rewritten in the quote-pin header': 'r7285'}
_SEED_NOT_CLAIMS = ['r7285+69 ①: the subject rule rewritten in the quote-pin header',  # the SUFFIX form,
                    #   which is the prevention: a different identifier by the `r3100a` rule, already
                    #   written by three seats, and the shape `cc66` moved to at `r7225+cc66.164`.
                    're r7225: item 2 answered',                               # the declared citation
                    'r7225+cc66.164 — the band red was my own commit subject',  # the suffixed seat form
                    'r3100a — a deliberate follow-up',                          # the letter suffix
                    'r7219 acknowledged: nothing ordered, and this seat is standing by',   # a NAMED citation
                    'merge origin/main (r3111) into work']


def seeds_hold():
    bad = [x for x, r in _SEED_CLAIMS.items() if not (claim_of(x) and claim_of(x).group(1) == r)]
    bad += [x for x in _SEED_NOT_CLAIMS if claim_of(x)]
    return bad


def main():
    print()
    print('  check_revision_collisions -- do two commits claim the same revision number for')
    print('  different work?  (the `L-` id bands exist for this; revision numbers have none)')
    print()
    _seed_bad = seeds_hold()
    if _seed_bad:
        print('    [FAIL] the claim reading lost a seeded direction -- a subject read wrongly:')
        for x in _seed_bad:
            print(f'           {x!r}')
        print()
        return 1
    print(f'    the claim reading holds its seeds: {len(_SEED_CLAIMS)} read as claims, '
          f'{len(_SEED_NOT_CLAIMS)} not; {len(PRE_CONVENTION_CITATIONS)} pre-convention citations named')
    bad = collisions()
    new = {r: e for r, e in bad.items() if r not in BASELINE | TESTIMONY}
    known = {r: e for r, e in bad.items() if r in BASELINE}
    gone = BASELINE - set(bad)

    print(f'    {len(bad)} revision number(s) carry two different pieces of work')
    for rev in sorted(known):
        print(f'          [known] {rev}')
        for sha, w in known[rev]:
            print(f'                  {sha}  {w[:74]}')
    if gone:
        print(f'    {len(gone)} baselined collision(s) no longer present: {sorted(gone)}')
    print()

    # ** the mitigation that is actually load-bearing while the numbering is shared **
    qp = os.path.join(ROOT, 'corpus', 'quotepin.py')
    disambiguates = os.path.exists(qp) and 'commit {sha[:12]}' in open(
        qp, encoding='utf-8', errors='replace').read()
    print(f'    quotepin prints the commit SHA beside the revision: {disambiguates}')
    if not disambiguates:
        print('    [FAIL] `quotepin` names a revision without its SHA, and revision numbers are')
        print('           not unique -- so its diagnosis points at two different commits.')
        print()
        return 1

    report_testimony(bad)
    band_rc = 0 if '--no-band' in sys.argv else check_band()
    if '--no-band' not in sys.argv:
        report_runs()

    if not new:
        print('    no NEW revision-number collision.')
        # ** AND THE GREEN PATH SAYS HOW FAR IT LOOKED, which is the half that matters -- a green
        # from a shallow clone is the one most likely to be read as coverage it does not have. **
        _sh, _head, _all = horizon()
        if _sh or _all > _head * 2:
            print()
            print(f'    ⛔ HORIZON: {_head} revision-numbered commits reachable from HEAD against '
                  f'{_all} across all refs.')
            print('       ' + ('THE CLONE IS SHALLOW.  ' if _sh else '')
                  + 'This green covers the reachable window, not the whole history.')
        print()
        return band_rc
    for rev in sorted(new):
        print(f'    [FAIL] {rev} claimed by two commits for different work:')
        for sha, w in new[rev]:
            print(f'           {sha}  {w[:74]}')
    print()
    _sh, _head, _all = horizon()
    if _sh or _all > _head * 2:
        print()
        print(f'    ⛔ HORIZON: this clone reaches {_head} revision-numbered commits from HEAD; all')
        print(f'       refs reach {_all}.' + ('  THE CLONE IS SHALLOW.' if _sh else ''))
        print('       ** So this verdict covers the reachable window and not the corpus\'s whole')
        print('       revision history. A green here is a claim about that window. **')
        print()
    print('    ⛭ ** Two lines numbering from one counter choose the same number, which is the')
    print('       `L-174` collision at c54.166 one level up -- and that was solved with BANDS. **')
    print('    ⌷ *r3640: the other line HAS adopted the odd half -- and adoption was not enough,')
    print('       because the number is picked from the FRONT and the front is not always yours.*')
    print('    ⇒ Cite a revision WITH its SHA wherever the identifier has to be unambiguous, AND')
    print('       pick the next number of YOUR OWN parity above the front, never `front + 2`.')
    print()
    return 1


if __name__ == '__main__':
    sys.exit(main())
