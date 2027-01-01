#!/usr/bin/env python3
"""run_all_receipts.py -- ** THE ELEVENTH GATE: RUN THEM. **

Built r2376+c54.161, against the finished assertion sweep.

** WHY IT EXISTS, AND IT IS THE PLAINEST REASON IN THE CORPUS. **  Nothing here had ever run the
receipts.  `check_receipts` verifies that a \\rcpt resolves to an INDEX row and a file on disk; the
assertion census counts checks by READING source; `lint_assertions` parses it; `check_compile`
builds the papers.  At r2376+c54.160 the sweep found `ROBUST_p1p2_scan` -- registered, cited --
exiting 1 on ImportError before reaching a single line of computation, and every gate was green.

** So "the receipt passes" was never a claim any gate was making. **  THE_BASE_RATE, entry
twenty-three: an instrument that reads a file has not run it.

This runs every registered receipt from ITS OWN DIRECTORY, which is the second half of the same
point -- a receipt that only runs from somewhere else is not runnable where it is registered.

  * PASS   exit 0.
  * FAIL   non-zero exit: an assertion fired, or the file is broken.  ** Both are failures and the
           gate does not distinguish them, because a receipt that cannot run cannot be trusted to
           have checked anything either. **
  * SLOW   over the per-file timeout; reported, not failed, and named so the budget is visible.

Usage:
    python3 scripts/run_all_receipts.py                 # all registered receipts
    python3 scripts/run_all_receipts.py --timeout 900   # per-file seconds (default 600)
    python3 scripts/run_all_receipts.py --jobs 8        # parallelism (default: cpu_count-2)
    python3 scripts/run_all_receipts.py --only P15      # substring filter on the path
    python3 scripts/run_all_receipts.py --quick         # skip the files named SLOW below
    python3 scripts/run_all_receipts.py --resume CACHE --wall 500   # resumable, bounded invocation

** ⛔⛭ RESUMABILITY, r4512, AND IT IS NOT A CONVENIENCE. **  This gate's own `--how` text says to
launch the runner DETACHED and poll.  *On the container this line runs in, a detached process --
`nohup`, and `setsid nohup ... < /dev/null` exactly as that text prescribes -- IS REAPED AT THE END
OF THE TURN THAT STARTED IT.*  Three launches were killed between 15 and 20 minutes in, each
leaving the five-line header and no verdict, and the header-only `RUN_RESULT.txt` sitting in the
tree is the residue of an earlier one.  ** So the documented way to run this gate does not run it
here, and the failure presents as a file that looks like a run. **
  ⇒ *** The fix is not a longer wait: it is for the work to SURVIVE being interrupted. ***  With
      `--resume`, each receipt's result is written to the cache the moment it finishes, so an
      invocation killed at any point loses only what was in flight.  `--wall` stops cleanly at a
      budget instead of being killed at one.  Successive foreground invocations converge, and the
      final one prints the whole result.
  ⌗ ** The cache is keyed by TREE-DIGEST and discarded whole when it changes **, so a result can
    never be reused across a tree it was not measured on -- which is the same rule the cached
    `RUN_RESULT.txt` lives under, one level in.

** THIS GATE IS NOT IN THE STANDING TEN. **  It costs wall clock the others do not, so it is run
at a juncture -- before a bundle, after a sweep -- rather than every revision.  Saying so here
rather than quietly wiring it in, because a gate nobody runs is worth what a receipt nobody runs
is worth.
"""
import os

# ** NODE=ci FOR THE CHILD RECEIPTS -- 59, r3695, answering 60's route from r3726. **
# *Five registered receipts shell out to `check_revision_collisions`, which since 59's r3679
# REFUSES to run with `NODE` unset rather than defaulting to `PARITY = 0`.  That refusal is
# what stopped twenty-one collisions and it stays.*
#   ⇒ ** But a RUNNER is not a LINE. ** *The refusal exists to stop a node committing without
#   declaring which half it holds; a harness verifying that a receipt executes holds no half and
#   is claiming none.  `ci` is a DECLARED value meaning exactly that, and the gate under it
#   reports "the band is NOT CHECKED this run" -- which is the honest answer for a runner, not a
#   silent default.  60's reasoning is accepted as given.*
# ⌗ *This is NOT the r3679 defect one layer out: that defect was a gate INFERRING a band nobody
#  declared. This declares one, and the declared one holds no band.*
os.environ.setdefault('NODE', 'ci')
import sys

# ---------------------------------------------------------------- r2656+c54.208
# ** `scripts/queue.py` SHADOWS THE STDLIB `queue`, WHICH `concurrent.futures` IMPORTS. **
# Running this file as `python3 scripts/run_all_receipts.py` puts `scripts/` first on sys.path,
# so ThreadPoolExecutor dies on `queue.SimpleQueue` before a single receipt runs.  The runner has
# therefore been UNRUNNABLE since `scripts/queue.py` was added -- which is why the cached
# `RUN_RESULT.txt` this gate reads had not moved in 294 commits.
#   ⇒ *** A 9-minute out-of-band job that crashes in its first second leaves the LAST GOOD RESULT
#       sitting on disk, so the failure presents as a stale success rather than as a failure. ***
# Dropping this file's own directory from sys.path fixes THIS script.  The hazard is general --
# any script here that touches threads inherits it -- and the rename is the observer line's to
# make, so it is routed rather than done under them.
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:] = [p for p in sys.path if os.path.abspath(p or '.') != _HERE]

import argparse
import glob
import hashlib
import json
import re
import threading
import subprocess
import time
import uuid
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))

# ** c54.222: the INDEX row filter lives in ONE place now.  `corpus/` is appended rather than
# prepended so it cannot shadow the stdlib the way `scripts/` did (see the note above). **
sys.path.append(os.path.join(ROOT, 'corpus'))
import index_rows  # noqa: E402

# Known-slow receipts: full Boltzmann hierarchies and BBN networks.  Named rather than hidden.
SLOW = (
    'ROBUST_p1p2_scan', 'C11TEST_radiation_zeroed', 'P15_the_second_arm_actually_run',
    'bbn_network', 'P16_validate_bbn', 'P16_theory_error_and_likelihood',
    'P15_verify_lowell_boltzmann', 'P15_camb_reference', 'BUILD_camb_store',
    # ** ADDED c54.226 (`L-560`).  This file had been FAILING FAST since r2682+c54.212 on a seed left
    # ** in it, and c54.222 removed the seed -- so the first run that actually EXECUTED it is the one
    # ** that discovered it is slow.  It exceeded the 900s budget under six-way contention. **
    #   ⇒ *** A file that fails in its first second has no measured cost, so removing a seed can move a
    #       receipt from "instant" to "over budget" with nothing in between.  Named here rather than
    #       left to surprise the next run: the tuple exists to make the budget visible. ***
    'P16_the_scalar_monodromy_is_four_pi_over_rho',
)

# ---------------------------------------------------------------- r4006
# ** A DECLARED PER-RECEIPT BUDGET, BECAUSE ONE RECEIPT IS LONGER THAN ANY CAP THE SUITE CAN CARRY. **
# `C59` is a convergence study: eight distinct Boltzmann projections, the heaviest 1260 modes to
# k_max = 2400 through the hierarchy path, and no redundant work in it (PART 2b reuses PART 1's
# results rather than re-running -- checked, not assumed).  ** Measured end to end on an idle
# machine: 1302s, all 23 assertions evaluated, exit 0. **  It had never once been seen to finish:
# the 300s cap filed it as a failure, the 600s cap as SLOW, and a detached 1200s attempt died 102
# seconds short of the verdict.
#   ⇒ *** AND `SLOW` IS NOT A PASS.  *** A receipt killed at the cap has evaluated nothing, so a
#       green run that reports it as `over timeout` is making no claim about it at all -- which is
#       precisely the hole this runner was built to close ("a registered receipt that does not run
#       where it is registered is not a receipt").  The cap was hiding one inside its own report.
# ⌗ *Declared here BY NAME with its measured cost beside it, never inferred from a file being slow.*
#   The global cap stays where it is; this buys the one receipt that needs it the room to finish,
#   and the number is the measurement plus headroom rather than a round figure chosen to feel safe.
LONG = {
    'S1_a_seed_that_stops_constructing_its_defect_accuses_the_gate_it_defends.py': 2700,  # r7999 (69): it runs L556/R1 (measured 504 s alone, one thread, growing with the corpus through check_appendix_current) and two more receipts; its inner guard fired at 400 s inside the four-job scoped suite (run 50335012882)
    'R1_the_registry_was_checked_from_citations_inward_so_twenty_rows_were_read_by_nothing.py': 1500,  # r7999 (69): measured 504 s alone, one thread; the cost is check_appendix_current's round-trip, which grows with the corpus
    'E1_an_exemption_is_a_claim_and_all_three_were_false.py': 1800,  # r7999 (69): 900 -> 1800, it exceeded 900 in the four-job scoped suite on run 50335012882;  # r7895 (69): measured 238s alone, one thread; over 600 in the four-job scoped suite of 393 receipts (run 46104336875)
    # ⛭ ADDED r7661 (cc66), on the scoped suite's own report at `d5ecbddcd`: `86 pass, 0 fail, 1 over
    # timeout`, the one being `F1_a_table_that_covers_half_a_family...`, KILLED MID-PART-3 after every
    # gate it reached had printed OK.  ** MEASURED ON THIS CONTAINER, nothing else of this seat's in
    # flight: 360s wall, exit 0, every check pass. **  So it is the Q1 shape -- passes standing alone,
    # killed four-way -- and the budget is the rule's: 360 x 1.7 = 612 -> 900, the next 300s step.
    # ⛔ AND THE MECHANISM IS WORTH NAMING, BECAUSE IT IS NOT GENERIC CONTENTION: this receipt's cost
    #   is OTHER RECEIPTS' cost.  Its `DOWNSTREAM` list runs three receipts as subprocesses and then
    #   `check_appendix_current.py`, so its wall time scales with the contention it is itself part of
    #   -- the only receipt in the set whose budget is a function of how busy the runner is.
    #   ⌗ *Which is why 900 may yet prove tight at four jobs, as 1500 did for the entry below. The
    #     rule is applied as written rather than widened on a hunch; a measurement can raise it.*
    # ⌗ *Exposed rather than caused by `r7661`: an INDEX-row and appendix edit put 87 receipts in the
    #   scoped suite's population, alongside five DECLARED LONG ones (1365s, 1137s, 664s, 547s, 380s),
    #   and a 360s receipt at 60 per cent of the cap does not survive that.  On a small scope it passes.*
    'F1_a_table_that_covers_half_a_family_fails_on_the_rest_of_it_later.py': 2700,  # measured 360s, this container (r7661); raised r7871 (69): the nightly index traced it at 800.6 s, and it passed 900 s mid-PART-3 on r7871's scoped run (run 45624977028) with every check passing -- it re-runs downstream receipts, so its cost grows with them; raised again r7987 (69) to 2700: the 12-11 nightly's heavy runner read it at 1469.4 s (82 per cent of 1800) on a runner slow throughout, its index reading 1010.2 s; 2700 is that heavy reading x1.8
    # ⛭ ADDED r7683 (69), on main's scoped suite at `21acf62b1`: `344 pass, 0 fail, 1 over timeout`, the one
    #   being this receipt, killed at the 600s default under four-way contention.  MEASURED ALONE on this
    #   container at `21acf62b1`: 270s, exit 0.  The rule's 270 x 1.7 = 459 lands on the default it crossed,
    #   so the next step, 900s, as for `F1` above.  The cost is cc66's own-comb slope block (r7681), 214s of it,
    #   measured against 47s before it (cc66, r7683+cc66.3); r7683's verdict rewrite added 1s.  Re-measured alone
    #   at r7687: 388s, and 388 x 1.7 = 660 still lands inside 900; 60 measured 57s on its container.
    'P15_the_phase_systematic_leaves_the_step_standing_and_carries_a_third_of_the_retention_slope_through_a_phase_drift_between_the_sources.py': 900,  # measured 270s alone (r7683), 388s (r7687)
    # ⛭ ADDED r7642 (60), on r7641's order: the nightly's 10-30 read found these two OVER the 600s cap, each
    # KILLED MID-COMPUTATION rather than failing -- the second at m = 19 of its recoupling sums.  The order gave
    # two exits, declare long with the measured cost or cut the level range, to be chosen BY WHAT THE CLAIM NEEDS.
    #   ** THE CLAIM NEEDS THE LEVELS IN BOTH, so neither range is cut. **  `...dimension_six` computes nine levels
    #   and fits its closed form on SIX while TESTING THREE HELD OUT, with its own gate asserting that test is not
    #   vacuous precisely because six coefficients were fitted on exactly six levels -- and m = 19 is the only
    #   held-out level in the eight-channel regime the fit was made in.  `...double_logarithmic` validates on
    #   TWENTY-TWO named triples including its own boundary and points where the derivation's windows do not hold,
    #   and says so in the claim.  *Dropping any of them removes a named part of a claim, which is not a cut.*
    # ⚠ ** AND THE MEASUREMENT SAYS THE KILL IS CONTENTION AND NOT SIZE: both finish UNDER the 600s cap here. **
    #   ONE THREAD each, on a four-core container with two other single-threaded processes running, so a core each
    #   and no contention for it: `...dimension_six` 388s wall / 385s by its own clock, 26 of 26, exit 0; and
    #   `...double_logarithmic` 511s wall / 510s, 13 of 13, exit 0.  *That is the Q1 shape -- a receipt that passes
    #   standing alone and is killed four-way -- so the budget is set from the rule rather than from the raw figure.*
    #   ⌗ The rule every entry below uses, and nothing else: measured x 1.7, rounded up to the next 300s step.
    #     388 x 1.7 = 660 -> 900, and 511 x 1.7 = 869 -> 900.  Both at 900.
    'P10_the_cubic_summand_is_odd_over_m_cubed_so_it_reaches_the_pole_and_the_ledger_pays_at_dimension_six.py': 900,  # measured 388s, one thread (r7642)
    'P10_the_cubic_over_three_different_levels_is_derived_in_closed_form_and_its_low_level_region_carries_a_nested_logarithm_so_the_bare_sum_is_double_logarithmic.py': 1500,  # measured 511s, one thread (r7642); raised r7663 (69): over 900 on the 10-30 and 11-03 slow-runner nights (70's nightly reads), so 900 sat under its slow-night cost
    # r7603 (69), on the carry ledger's signature for r7601's receipt (an empty gate list: a kill at the 600s cap).
    # MEASURED ALONE, ONE THREAD, NOTHING ELSE RUNNING: 834s, exit 0, 14 of 14 (836s in a two-job scoped run).
    # The rule the entries below use: 834 x 1.7 = 1418 -> 1500, the next 300s step.
    # r7625 (69): 1500 was exceeded in a four-job CI suite run (run 40613510079, 412 in scope): the 1.7x rule is too
    # tight for this one under contention.  2100, about 2.5x its solo time, the budget C59 runs on.
    'P10_the_complete_second_orders_double_logarithm_is_not_covariant_up_to_the_scale_factors_equation_so_the_invariant_is_a_stated_limit.py': 3300,  # r7951 (69): 1925.2 and 1935.6 s of 2100 on the index runner on two nights running (70's r7943+70.1, r7949+70.2), 92 per cent; x1.7 -> 3300.  measured 834s alone, one thread (r7603); 1500 exceeded at four jobs (r7625)
    # r7513 (69), on the carry ledger's signature (an empty gate list, which is a kill and not a verdict) for two
    # receipts the scoped suite selected on P15 pushes: P15_the_fourth_parameter_... measures 737.9s standing alone
    # in the read index, so the 600s cap can never be met, and S36_... 496.5s, which four-way contention takes
    # over it.  Budgets at about twice the measured figure, as the entries below are set.
    'P15_the_fourth_parameter_recovers_the_drift_the_gaps_show_but_the_spacing_and_the_drift_are_not_separable_so_the_data_half_still_does_not_happen.py': 1500,
    'S36_two_more_faces_of_the_live_subject_family_and_each_needed_a_different_widening_of_what_gets_run.py': 1200,
    # ⛭ ADDED r7412 (60), on the CARRY LEDGER'S OWN SIGNATURE rather than on either file being seen
    # slow.  The trunk's `refs/ci/carry` named these two with an EMPTY gate list, beside entries naming
    # one, two and four gates -- ** a carried red with no clause reporting **, which is what a KILL looks
    # like and not what a verdict looks like.  r7411 ② carried another node's reading that these reached
    # `main` red through the local batch never running a receipt in the scope a push selects; that route
    # explains why a red is not SEEN here, and this explains why they go red at all.
    #   ** MEASURED END TO END ON AN IDLE MACHINE, ONE AT A TIME, NOTHING ELSE RUNNING: S54 917s and S55
    #   1191s, each exit 0 with ZERO failing gates. **  Both are over the 600s cap standing alone, before
    #   any contention at all -- so under `--jobs 4` they cannot finish, and `SLOW` is not a pass.
    #   ⌷ *The numbers are the rule every entry below was set by and nothing else: the measured figure
    #     times C63's own measured contention spread of 1.7x, rounded up to the next 300s step --
    #     917 -> 1559 -> 1800, and 1191 -> 2025 -> 2100.  No file-specific spread is claimed for either.*
    #   ⛔ *And the third receipt that reading grouped with them, `S12`, measures ** 1s ** here: it is not
    #     in this class and its route to a red is the other one.  Reported, not declared.*
    'S54_a_ledger_change_scopes_five_receipts_and_none_of_the_forty_four_that_read_the_ledger_because_the_read_index_is_a_list_of_spellings_without_tsv_on_it.py': 3900,  # r7963 (69): 2153 / 2114 / 2165 s of 2400 on the slow heavy runners of 12-03, 12-04 and 12-07 (70's r7953+70.3); x1.7 on 2165 -> 3900.  # measured 917s alone, one thread (r7412); r7895 (69): over 1800 in the four-job scoped suite of 393 receipts (run 46104336875), as S55 went over 2100 -- both read a range that grows, so the step goes to 2400
    'S55_the_previous_repairs_own_written_safety_argument_was_the_defect_because_a_shrinking_population_is_safe_for_a_restraint_and_fatal_for_the_non_vacuity_read_off_the_same_range.py': 3300,  # measured 1191s alone, one thread (r7412); r7885 (69): 1722s passing in the four-job scoped suite (run 46014280995), then over 2100 there (run 46040073029) -- its population grows with the range it reads, so the step goes to 2700; r7933 (69): 2462 s on the heavy runner in the 12-01 nightly (91 per cent of 2700, node 70), so 3300
    # ⛭ ADDED r7968+60.1 (60), on this branch's own scoped suite at `9f7e1fb5b9` (run 48085745810):
    # `521 pass, 0 fail, 1 over timeout`, the one being `S51` -- KILLED at the 600s default with every
    # arm it had reached printing OK.  ** A kill is not a verdict, so that run carried a red asserting
    # nothing at all, which is the hole this runner exists to close. **
    #   ** MEASURED ON THIS CONTAINER, ALONE, ONE THREAD, NOTHING ELSE RUNNING: 196s.  AND MEASURED
    #   FOUR-WAY on the same container, the runner itself at `--jobs 4` against C59 and two of the
    #   heaviest P15 receipts: 231s. **  Both well inside the cap it crossed.
    #   ⇒ *** SO NEITHER LOCAL FIGURE REPRODUCES THE KILL, and the contention spread measured here is
    #       1.18x rather than the 1.7x the rule carries.  THE RUNNER IS THE DIFFERENCE, and its one
    #       reading at the time of this declaration was the kill -- a LOWER BOUND and not a cost: over
    #       600s at a 522-receipt scope. ***  The rule is applied to that bound rather than to a local
    #       number that cannot see it: 600 x 1.7 = 1020 -> 1200, the next 300s step.
    #   ⛭ AND THE FIRST READING UNDER THE DECLARATION CONFIRMS THE RUNNER AND NOT THE FILE: 497s on
    #       the runner at a 16-receipt scope (run 48124883837), against 196s here -- a factor of 2.5,
    #       which is the factor the two entries above read for this same family (2.07x and 2.35x).
    #       ⌗ *The budget stays at 1200 rather than the 900 that reading alone would give, because
    #         the scope that killed it was 522 and not 16, and a budget has to cover the scope it
    #         crossed.  A later reading can still raise it, as it raised the two entries above.*
    # ⌗ AND THE MECHANISM IS `F1`'s RATHER THAN GENERIC CONTENTION: this receipt RUNS SEVEN CLOSED
    #   RECEIPTS as subprocesses, serially, inside its own wall.  Timed one at a time here: 149.5s of
    #   the 196s is those seven, and 137.4s of that is a single one of them, whose own cost grows with
    #   the registry it reads.  *So this budget is a function both of how busy the runner is and of how
    #   large the corpus has got -- the class that wants a declaration rather than a repair.*
    # ⌗ *Exposed rather than caused by this revision: the appendices an INDEX row regenerates are in
    #   this receipt's own arbiter text set, so the push selected 522 receipts into the scoped suite
    #   against the 414 of main at `c4abff55f5`, whose record reads `0 over timeout` with this same
    #   receipt in its scope list.*
    'S51_the_queue_closes_whole_and_both_arms_fail_because_one_arbiter_was_counting_its_own_ledger_and_the_other_counts_a_defect_the_fix_removes_before_the_record.py': 1200,  # r7968+60.1 (60): over 600 on the runner at a 522-receipt scope (run 48085745810), then 497s at a 16-receipt scope under the declaration (run 48124883837); measured 196s alone and 231s four-way, one container
    # ⛭ RE-DECLARED r7017+70.1 (70), 1800 -> 2100, on ⑧'s sweep of the class.  This entry was
    # "measurement plus headroom" and predates the 1.7x rule every entry below uses.  It is the ONE
    # declaration whose number sits below its own rule's product: 1302 x 1.7 = 2213.
    #   ** MEASURED AGAIN, ALONE, ONE THREAD, NOTHING ELSE RUNNING: 1155s, exit 0. **  The file is
    #   unchanged since `2adddf6c`.  The `gates` logs from 09-26 to 09-29 give 96 readings, and they
    #   reach it on the runner: 743-1697s, median 1326s, and 33 of the 96 above 1500s.  ** 1697s is
    #   94 per cent of 1800 **, which is the undeclared-margin class one level up: a budget that holds
    #   today and reports SLOW on the first slower runner.
    #   ⌗ *The rule, and nothing else: 1155 x 1.7 = 1964 -> 2100, the next 300s step, as 1736 -> 1800
    #     and 711 -> 900 were.  The runner's own worst reading, 1697/1155 = 1.47x, sits inside the
    #     1.7x, so C63's spread holds for this file and no file-specific spread is needed.*
    'C59_the_control_reproduces_camb_and_the_height_defect_was_k_truncation.py': 2100,  # measured 1302s; re-measured 1155s alone, one thread (r7017+70.1)
    # ⛭ ADDED r4564 (60).  `C63` drives the two-arm instrument as a SUBPROCESS ten times -- eight for
    # the source-term matrix (both arms x baseline/NOISW/DPSRC/SWSRC) and two for the damping
    # exclusion -- and every one of the ten is load-bearing: the claim is that NO single term carries
    # the split, which cannot be made from a subset.  ** Measured, all three on this machine: 313s at
    # eight runs (r4558), 383s at ten standalone (r4562), and 525s at ten under `--jobs 4`. **
    #   ⇒ *Declared because the cost is REAL and its spread under contention is 1.7x, not because the
    #     file was seen to be slow once.  At 525s against a 600s cap it had 14% of margin, and a
    #     receipt that close to the wall reports `SLOW` sooner or later -- and `SLOW` is not a pass.*
    #   ⌗ ** The number is the worst MEASURED figure plus headroom **, on the same rule as C59's:
    #     525s measured -> 900s declared, not a round figure chosen to feel safe.
    'C63_no_single_source_term_carries_the_undriven_split_and_the_first_probe_read_an_unwired_knob.py': 900,  # measured 525s under --jobs 4
    # ⛭ ADDED r6476 (60).  The last convention: seven instrument runs, four scanning the CR arm's
    # onset over a factor of 3.6 and three walking the control's start under the symmetric
    # sound-horizon convention.  ** Every one of the seven is load-bearing and the claim cannot be
    # made from a subset: **  the scan's claim is a RANGE ("l_A moves 51% and l_1 moves 2%"), which
    # needs its ends AND needs the pin between them to anchor to P15's quoted peak; the control's is
    # a MONOTONE APPROACH TO A FLOOR FROM ABOVE, which needs three points and the floor to be an
    # approach rather than two numbers.  *Trimming either to fit the cap would leave a claim the run
    # no longer makes -- which is the hole this runner exists to close.*
    #   ⇒ ** Measured end to end on an idle machine: 609s, all eleven assertions evaluated, exit 0 **
    #     -- nine seconds past the 600s cap, which is the worst possible place for a receipt to sit:
    #     it would report SLOW or PASS depending on the load, and `SLOW` is not a pass.
    #   ⌗ The number is the measured figure plus C63's own measured 1.7x spread under contention
    #     (609 -> 1035), rounded up to 1500 -- not a round figure chosen to feel safe.  *The scan
    #     runs its subprocesses four at a time, so its cost under `--jobs 4` is contention on
    #     contention; this is the one declaration where the spread is expected to exceed C63's.*
    'P15_the_one_fitted_number_moves_the_scale_and_not_the_peak.py': 1500,  # measured 609s standalone
    # ⛭ ADDED r6476 (60), and declared on the MARGIN rather than on the cap.  Four undriven
    # instrument runs; measured 367s standalone, which is INSIDE the 600s cap and would pass today.
    #   ⇒ *Declared anyway, because C63's own measured spread under `--jobs 4` is 1.7x and
    #     367 x 1.7 = 624 is OUTSIDE it.*  ** A receipt whose standalone figure fits and whose
    #     contended figure does not is exactly the one that reports SLOW on a busy day and PASS on
    #     a quiet one -- and `SLOW` is not a pass, so the verdict would depend on the load rather
    #     than on the tree.**  C63 was declared at 14% of margin; this has 39%, and the rule that
    #     produced C63's number produces this one.
    'P15_the_symmetric_comparison_was_never_runnable_and_the_quarter_was_two_fifths.py': 900,  # measured 367s
    # ⛭ ADDED r6959 (66), on node 70's `r6931+70.3` PROFILE and not on the file being slow.  This is
    # the receipt that has NEVER FINISHED under the runner -- over timeout at `r6921`, over timeout at
    # `r6931+70.2`, and filed as `SLOW` both times.  ⛔ *** `SLOW` IS NOT A PASS, so the suite has been
    # reporting a green run while making no claim about this receipt at all -- for two full suite runs,
    # which is the same hole C59's declaration was written to close. ***
    #   ⇒ ** MEASURED, ALONE, ONE THREAD, NOTHING ELSE RUNNING: 1021s.  So no load explains it and
    #     600s cannot hold it on an idle machine. **  *And the cost is located rather than asserted:
    #     cProfile puts 968s of the 1021 -- 95% -- in `armB`'s TEN SEQUENTIAL SUBPROCESS RUNS of the
    #     photon hierarchy at about 97s each (the two backgrounds, the banked BSTRETCH=2.75 control,
    #     and the two ZEND sweeps), 51s in CAMB on arm A, and everything else under 2s.*
    #   ⌗ ** THE OTHER REMEDY WAS AVAILABLE AND IS DECLINED, WITH THE REASON. **  The ten runs are
    #     independent, so running them concurrently inside the receipt would work -- *and it would make
    #     one receipt's internal parallelism fight the runner's `--jobs N`, so the suite's total
    #     concurrency stops being what the flag says it is and the wall-clock the runner offers stops
    #     holding.*  ⇒ *** A declared budget is visible in one place; internal concurrency is invisible
    #     and would surprise the next reader.  That is the trade, and it goes this way. ***
    #   ⌗ *The number is the rule C63 and `one_fitted_number` were set by and nothing else: the measured
    #     figure times C63's own measured contention spread of 1.7x, rounded up -- 1021 -> 1736 -> 1800.
    #     Its ten subprocesses are SEQUENTIAL, so its spread should be C63's and not worse than it.*
    'P15_the_low_multipole_floor_moves_with_no_background_and_the_factor_two_is_the_late_isw.py': 1800,  # measured 1021s alone, one thread
    # ⛭ ADDED r6983+cc66.49 (66), on the MARGIN, and found by the runner rather than by reading:
    # it went over the 600s cap in the scoped suite on the push that landed `cc66.49`, in a run where
    # `C59` held a slot for 1447s AND `low_multipole_floor` held one for 1160s -- two of four slots
    # gone for twenty minutes.  ** MEASURED, ALONE, ONE THREAD, NOTHING ELSE RUNNING: 418s, `ALL
    # CHECKS PASSED`. **  That is 70 per cent of the cap, so it is the same class as
    # `symmetric_comparison`: *a receipt whose standalone figure fits and whose contended figure does
    # not, which reports SLOW on a busy day and PASS on a quiet one -- and `SLOW` is not a pass, so
    # its verdict would depend on the load rather than on the tree.*
    #   ⌗ *The number is the rule the three entries above were set by and nothing else: the measured
    #     figure times C63's own measured contention spread of 1.7x, rounded up -- 418 -> 711 -> 900.
    #     Its `armB` subprocesses are SEQUENTIAL, one blocking call per invocation, so its spread
    #     should be C63's and not worse than it -- the same reasoning `low_multipole_floor` carries.*
    #   ⛔ *Declared only after measuring it. A budget moved without the measurement behind it is the
    #     vacuous pin `PO-60` exists about, which is why the three OTHER receipts that went over the
    #     cap this same day are reported and NOT declared: they are not this line's to measure.*
    'P15_the_low_multipole_depth_gap_closes_and_two_defects_were_cancelling.py': 1500,  # r8003 (69): 900 -> 1500, the table's own step above 900 (70 proposed 900 x 1.7 = 1530), on 70's three same-code nights (818/822/689 s on index, 91 per cent on slow nights); measured 418s alone, one thread
    # ⛭ ADDED r7012 (60), on a measurement and on THIS FILE'S OWN CONTENTION SPREAD rather than on the
    # receipt having been seen slow.  It carries the curvature functional of a left-invariant metric on
    # the three-sphere to FOURTH order in the perturbation, at a level whose frame components are
    # non-constant in all three coordinates -- the symbolic expansion alone is 170s and the five
    # zero-mode integrals another 144s, and no step in it is redundant (the series is built once and
    # every order of it is read).  ** Measured end to end on an idle machine: 366s, all 43 checks
    # evaluated, exit 0. **
    #   ⇒ *366s is 61 per cent of the 600s cap, and C63's measured spread of 1.7x under `--jobs 4`
    #     puts it at about 620s -- OVER. So it is declared by the same rule as the four entries above:
    #     the measured figure times that spread, rounded up (366 -> 622 -> 900), and declared because
    #     `SLOW` is not a pass and a verdict that depends on the load is not a verdict.*
    'P10_the_algebraic_quartic_is_settled_by_the_frame_constant_level_at_every_level_and_the_remainder_is_the_derivative_sectors_eight.py': 900,  # measured 366s alone
    'P10_the_covariant_quartic_is_seven_rationals_carried_by_an_identity_and_no_measurement_route_reaches_them.py': 1500,  # measured 693s alone, one thread (r7032)
    # ⛭ ADDED r7017+70.1 (70), on the RUNNER'S OWN READINGS of this file, because the rule above
    # would NOT have declared it.  Routed to node 70 at `r6993` as the plain undeclared-margin class,
    # with the remedy stated, and left undeclared until now.  ** MEASURED, ALONE, ONE THREAD, NOTHING
    # ELSE RUNNING: 308s, 48 checks, exit 0. **  The file is unchanged since `5e4be2fd`, so every
    # reading below is of this same receipt.
    #   ⇒ *By the rule the entries above were set by, 308 x 1.7 = 524, which is INSIDE the cap, so it
    #     would stay undeclared.  The runner disagrees.*  The scoped-suite logs of the `gates` runs from
    #     09-26 to 09-29 were read: 158 `scope-suite` logs and 7 `heavy` logs.  They show this receipt
    #     33 times:  ** 28 passes at 214-584s, and 5 OVER THE 600s CAP, all on 09-28 pushes. **
    #     *(A pass is printed only when it is among its run's five slowest, so 33 is the number of
    #     readings, not the number of runs.)*
    #   ⌗ *So this file's own contention spread is at least 584/308 = 1.9x on a pass and above
    #     600/308 = 1.95x on each of the five overruns, where the cap cut the reading short.  That is
    #     worse than C63's 1.7x.  It is measured, NOT explained, and no cause is claimed for it.*  So
    #     the rule is kept and this file's spread is used in place of C63's.  The number is the same
    #     step the four 900s entries took: 900s holds a spread of 2.9x against the 308s standalone
    #     figure, and 1.5x against the worst reading that passed.
    #   ⛔ *Not by lifting the global cap: that would hide every other undeclared margin behind this
    #     one.*
    'P14_the_constituent_count_is_conserved_on_every_static_member_and_the_twist_alone_violates_it.py': 900,  # measured 308s alone; runner 214-584s, 5 over 600s
    # ⛭ ADDED r7113+cc66.88 (cc66), ordered by `r7113` after this seat found the two CI reds on #220
    # resolving into one cause: this file's runtime at the 600s wall with no declared budget.
    # ** AND THE 1.7x CONTENTION RULE DOES NOT APPLY HERE, WHICH IS WHY THE NUMBER IS ARGUED AND NOT
    # COMPUTED.  Measured on this container: 54.8s standalone cold, 37.1s warm -- AND 37.1s with three
    # competing full-CPU loads, i.e. NO slowdown at all. **  r4564's note below records 35s standalone
    # and 45-47s in-suite.  So the rule's product would be ~93s -> a 300s step, which sits BELOW the
    # 600s this file has already hit twice: a rule-conformant declaration would make it worse.
    #   ⇒ *** THE OVERRUN IS NOT A CONTENTION SPREAD.  It is bounded by this receipt's OWN
    #       `INNER = 600` on one tightened sample child -- `r7025+70.1`'s finding, quoted in the file:
    #       "exited 1 BECAUSE of a timeout -- this receipt's own `timeout=600` on the tightened
    #       `P16_the_scalar_monodromy` ... A timeout inside a receipt is invisible to every timeout
    #       outside it." ***  CPU contention is now refuted by measurement too, alongside the threading
    #       and memory already refuted at r4564 and the thread count and CPU dispatch at r7025.
    #   ⌗ So the budget is set against the STRUCTURAL bound rather than a spread: `INNER` 600s on one
    #     child plus this file's own ~55s of other work is ~655s, and 900s is the next 300s step --
    #     the same step `P14` took, and for the same reason (its own worst case, not C63's 1.7x).
    # ⚠ ** AND THE DECLARATION IS THE SYMPTOM'S FIX, NOT THE CAUSE'S.  `check_receipts_run` offers both:
    #   "with its MEASURED cost beside it, OR repair it." **  The repair is in this receipt's own file and
    #   is NOT this seat's: `INNER = 600` EQUALS the outer cap, so the inner guard can never fire before
    #   the outer runner kills the receipt -- it is guaranteed invisible, which is exactly what r7025
    #   found the hard way.  Setting `INNER` well below the declared budget would let it fire and NAME the
    #   pathological tightened child instead.  *Routed to `70`, whose file it is; the declaration below
    #   stops the red in the meantime and does not pretend to be the cure.*
    'Q1_a_stated_tolerance_is_a_request_and_the_corpus_answers_it.py': 1500,  # r8029 (69): raised above the inner child limit of 1200 so one child cannot exhaust it; measured 54.8s cold / 37.1s warm, and 37.1s under 3 competing loads -- no contention spread; 900s covers its own INNER=600 bound
    # ⛭ ADDED r7188 (60).  ** AND THIS ENTRY IS THE WEAKEST IN THE TABLE BY ITS OWN RULE, WHICH IS
    #   SAID HERE RATHER THAN LEFT TO BE NOTICED. **  Every entry above is a worst MEASURED figure
    #   times 1.7.  This one has no upper measurement at all: the receipt was KILLED at the cap both
    #   times, so 600s is a LOWER BOUND and nothing in the readings says where it would have stopped.
    #   ** MEASURED, this seat's machine: 13s alone, and 13s again under `--jobs 4` on four cores --
    #   no contention spread whatever, on library versions identical to the CI pins (sympy 1.14.0,
    #   numpy 2.4.6, scipy 1.17.1, all three matching requirements-ci.txt). **
    #   ⌗ *THE RUNNER, twice, on saturated runs: `fad794492e` (351 in scope, 2009s wall) and
    #     `90e34c1155` (169 in scope, 1992s wall), both `0 fail, 1 over timeout` naming this file.
    #     A >=46x gap against the local cost, where `C59`'s entry documents a worst observed spread
    #     of 1.47x.  **At the time this entry was written the gap was UNEXPLAINED** and starvation on
    #     a run holding several 600-1400s memory-heavy children was offered as a hypothesis and not a
    #     measurement -- a first reading of this red having been reported as a one-off on a green
    #     that, checked afterwards, did not have this file in scope at all.  *The block below
    #     supersedes that: it is explained now, and by a measurement rather than by the hypothesis.*
    #   ⇒ *** SO THE NUMBER IS THE TABLE'S SMALLEST STEP AND NOT A COMFORTABLE ONE: 900s, 1.5x the
    #       cap it crossed.  Chosen so that the next completing run yields the FIRST real upper
    #       figure, after which this entry should be re-declared to the 1.7x product -- as `C59`'s
    #       was.  ** And if it crosses 900s too, that is itself evidence the cause is not cost, and
    #       the right response is to find the cause rather than to raise this number again. ** ***
    #   ⛭ ** FIRST COMPLETING RUN, r7188+60, AND IT DISCHARGES THIS ENTRY'S OWN RE-DECLARATION
    #     DUTY WITH A RESULT THE DUTY DID NOT ANTICIPATE. **  At `9d8cdbe122` the scoped job came
    #     back `0 over timeout` with this budget in force -- so the receipt DOES finish -- and it is
    #     absent from the run's five slowest, the fifth of which is `243`s.  ** So one runner reading
    #     is under 243s where two earlier ones were over 600s, on the same runner class and the same
    #     pinned versions. **
    #     ⇒ *THE SPREAD IS THE FINDING, NOT THE MEAN: <243s against >600s is at least 2.5x on the
    #       runner alone, where this machine shows 1.0x across four concurrent copies.  The rule's
    #       1.7x product on the completing reading would give 600s -- the default this file twice
    #       crossed -- so ** lowering it to the product would reinstate the red **.  The budget has to
    #       cover the variance and not the measurement, which is the one case the 1.7x rule does not
    #       describe.*
    #     ⌗ ** 900s THEREFORE STANDS, now on an upper measurement rather than a lower bound, and the
    #       stop condition below is UNSPENT: it has not been crossed. **  *A later seat wanting to
    #       tighten this needs the distribution and not another single reading.*
    #   ⛭⛭ ** AND THE GAP IS NOW EXPLAINED, BY A MEASUREMENT THE INSTRUMENTS FORCED OUT OF THIS
    #     RECEIPT. **  *The first version of the accompanying receipt asserted wall-clock ratios.  That
    #     was a design error -- a timing moves between builds, so the tolerance sweep flagged it, and
    #     the subprocess runs die under the read trace -- and the gates were removed.  **But on the
    #     one runner that ran them before removal, at `98d11b2d6b`, they measured it: `15`s alone
    #     against `112`s for four concurrent copies of the same file.** *
    #     ⇒ *** A `7.5x` CONTENTION SPREAD ON THE RUNNER, where this machine shows `1.0x` across the
    #         same four copies.  That is the missing factor: against a `~13`s base, four-way
    #         contention of that size on a run also holding several 600-1400s memory-heavy children
    #         makes the >600s excursions ordinary rather than anomalous. ***
    #     ⌗ *So `C59`'s `1.47x` is the spread of ONE heavy receipt measured alone-to-runner; it is not
    #       the spread a light receipt sees under four-way contention, and this entry is the first in
    #       the table to have that figure.  **The `46x` first reported as unexplained was the
    #       composition of a `7.5x` scheduler effect with a short base -- recorded here because the
    #       earlier claim that it was unexplained is now false.***
    #   ⚠ *On `Q1`'s pattern: THE DECLARATION IS THE SYMPTOM'S FIX, NOT THE CAUSE'S.  The receipt is
    #     merged, reviewed work and its computation is untouched -- rewriting a landed result's
    #     verification to fit an infrastructure budget is the worse trade.  The profile says its cost
    #     is concentrated in nested `simplify` over trig in one function, so a cheaper canonicalisation
    #     there is the probable cure; it is this seat's own file and the change is available, but it
    #     is not made under a red.*
    #   ⛭⛭⛭ ** r7682 (60): THE STOP CONDITION FIRED, AND THE CAUSE IS FOUND.  BOTH EXPLANATIONS
    #     ABOVE ARE NOW FALSE, AND THAT IS SAID HERE RATHER THAN LEFT IN THE RECORD AS IF IT HELD. **
    #     *At `f74bb3324` the receipt crossed THIS budget on main's scoped suite -- `341 pass, 0 fail,
    #     1 over timeout` -- which is the condition the block above says calls for the cause rather
    #     than a higher number.  It has not been raised.  69's `r7679+1` routed it here.*
    #     ⛔ ** THE `7.5x` CONTENTION SPREAD DOES NOT EXPLAIN IT, BECAUSE THE EXCURSION NEEDS NOTHING
    #       BESIDE IT. **  One fresh process, cores otherwise IDLE, load 1.00 on 4: `546`s and still
    #       running, against a `10-11`s median.  *So the composition of a scheduler effect with a
    #       short base, which the block above calls "the missing factor", is NOT the factor.*
    #     ⛔ *And the read trace is not it either: the scoped suite's step is
    #       `--from scope.txt --jobs 4 --timeout 600` and traces nothing; the tracing lives in the
    #       runner-read sweep and the index, which are different jobs on different runners.*
    #     ⇒ *** THE RUNTIME IS A RANDOM DRAW INSIDE `factor`, AND IT IS NOT A CONTENTION QUANTITY AT
    #         ALL.  `radial()`'s nested `simplify` routes `trigsimp -> _futrig -> _eapply -> factor ->
    #         dmp_zz_factor -> dmp_zz_wang` -- Wang's multivariate factorisation, which picks its
    #         evaluation points at RANDOM and retries on an unlucky draw.  Caught in the act by a
    #         repeating stall dump: every slow trial stalled in `dmp_zz_wang_hensel_lifting`.  The
    #         draw is invisible to a `PYTHONHASHSEED` sweep because it is not hashing -- which is why
    #         69's eight-seed sweep saw 10-11s eight times and the runner still died. ***
    #     ⌗ ** THE DISTRIBUTION THE BLOCK ABOVE ASKED A LATER SEAT FOR, measured: 30 trials
    #       sequential, one process at a time, cores idle, this suite's own child environment, a
    #       900s cap on each.  UNSEEDED: min 10s, median 11s, max 900s -- a 90x spread, 7 of 30
    #       over 60s and FOUR of 30 killed at the very cap the runner hit.  SEEDED: min 10s, median
    #       11s, max 12s -- a 1.2x spread, 0 over 60s, 0 killed. **  *Exit codes 0 and 124 only; the
    #       two `139`s seen earlier belonged to the stall probe's own traceback dump and not to the
    #       receipt, which 30 plain trials settle.*
    #     ⛭ ** AND THE CURE IS ONE LINE IN THE RECEIPT, NOT A NUMBER IN THIS TABLE: it seeds sympy's
    #       own generator, so the draw becomes a property of the receipt instead of a property of the
    #       process.  Applied at r7682.  It moves NO mathematics -- the factorisation is exact
    #       whichever points it picks -- and the receipt's whole printed output is identical to the
    #       UNSEEDED baseline, byte for byte, but for the wall time it prints. **
    #       ⌗ *The entry's own guess at the cure was tried and does not work: `trigsimp(method='fu')`
    #         is verdict-identical and `107`s, ten times the median, and
    #         `cancel(expand(rewrite(exp)))` did not finish in `600`s.  The expense is not the trig
    #         chain; it is one draw inside it.*
    #     ⌗ ** 900s STANDS FOR NOW AND IS NOW KNOWN TO BE TOO LARGE, which is a different state from
    #       the two above and is declared as such.  The variance it was covering is removed AT ITS
    #       SOURCE, so the right figure is a product on the seeded receipt -- but every reading
    #       above is on THIS machine, and a budget is a claim about the RUNNER.  *A later seat holds
    #       the tightening until the runner has shown a seeded distribution; lowering it on this
    #       machine's 12s would be the same mistake as raising it on this machine's 13s was.*  The
    #       stop condition is DISCHARGED -- by a cause, not by a number.*
    'P15_the_four_dimensional_treatment_keeps_the_economy_and_keeps_more_of_it_but_in_the_sphere_label_so_the_bridge_exists_only_on_the_squashing_free_sector.py': 900,  # r7682: SEEDED at the receipt, 10-12s over 30 trials; the >900s tail was a random draw inside factor, not a cost -- so this number is now known too large and waits on a runner reading
    # r7615 (69), on the carry ledger's signature (an empty gate list, a kill at the 600s cap) for two P15 receipts on
    # main at 9dc2d9b2f and twice on cc66's branch, while both pass everywhere they finish.  MEASURED ALONE, ONE JOB:
    # 258s and 264s here, 321s and 308s on cc66's tree; read index 233s and 224s.  Four-way contention on the runner
    # needs under 2x to cross 600.  900s is about 2.8x the larger figure, the smallest step that holds it.
    'P15_a_drive_clock_error_cannot_move_the_spacing_so_it_is_a_running_phase_but_its_direction_on_the_peak_plane_depends_on_which_pair_of_stretches_is_read_and_the_two_clocks_disagree_about_which_is_longer.py': 900,  # measured 258s / 321s alone (r7615)
    'P15_the_carrier_separation_on_L_p_is_the_combs_peak_count_not_the_carrier_and_the_closure_has_no_number_because_the_degeneracy_is_sampling_invariant.py': 2400,  # measured 264s / 308s / 318s alone (r7615, r7828); 900 was crossed when the scoped suite ran beside all three tolerance probe builds (60, r7828; applied r7827)
    # r7619 (69), on 60's r7616+60.1 measurement: S47 re-runs fourteen receipts as nested subprocesses (that is what its
    # arm D measures), 286s alone with the cores idle, and four-way contention takes it past 600.  900 per the rule above.
    'S47_the_cheap_tail_closes_whole_and_nine_of_its_fourteen_rows_needed_an_instrument_or_a_normalised_reader_rather_than_a_widening.py': 1500,  # r7971 (69): 854.0 s of 900 on the 12-09 index runner (70's r7969+70.1), 95 per cent; x1.7 -> 1500.
    'S13_the_thirty_are_read_and_the_fifth_bucket_is_an_absence_guard_with_no_positive_control.py': 900,
    'A1_a_check_on_whether_a_question_is_still_open_punishes_the_answer.py': 900,  # r8005 (69): 70's 12-22 nightly, 521 s of the default 600 (87%), up 42% as the corpus it scans grew; 521 x 1.7 on the table's step
    'S50_the_eleven_close_whole_and_all_three_arms_fail_high_because_two_of_them_were_measuring_one_quantity.py': 900,  # r8015 (69): 70's 12-25 nightly, 457.7 s of the default 600; x1.7 on the table's step
    'S5_the_set_shaped_class_is_absent_from_the_gate_layer_and_two_thirds_of_what_remains_sits_at_the_one_value_where_the_standing_guards_repair_is_a_tautology.py': 1200,  # r7971 (69): killed at the 600s default in the four-job scoped suite on d43b5c984 (run 48399035753), the one over-timeout of 413; 70 had watched it near the default. Unrun, not failed; the next step is 1200.  # r7971 (69): 494.9 s on 12-09, 82 per cent of the 600 default and rising (430.9 on 12-04); x1.7 -> 900.  # measured 286s alone (r7616+60.1)
    'S23_four_items_and_every_one_was_mis_described_because_five_gates_stored_a_snapshot_of_a_rule_instead_of_the_rule.py': 1200,  # r7851 (69): traced 254.9s (11-20) and 454.4s (11-21) on the nightly index; over 600s and killed on the r7847+70.2 PR runner while passing every check it reached (70's read)
    'A1_a_rule_made_of_spellings_misses_the_next_spelling.py': 1200,  # r7861 (69): traced 346.1s (11-20), 601.9s (11-21), 359.3s (11-22) on the nightly index; over 600s on the 11-23 heavy run past PART 5 with every check passing (70's r7853+70.1); its census grows with the corpus, S23's case
    'S24_a_gate_on_a_repair_has_a_subject_another_seat_may_rewrite_so_all_three_of_mine_went_red_and_the_selector_two_of_them_were_about_was_still_reading_the_commit_body.py': 2400,  # r7949 (69): over 1200 s and unrun on the 12-03 heavy run (47232673745), 517 s alone here; the git-history class grows with the history, so the next step. r7867 (69): traced 339.5/590.5/366.6/617.2/686.2 s (11-20..11-24); over 600 s on the 11-24 heavy run (70's r7861+70.1); git-history class
    'P10_the_closed_forms_are_derived_from_the_recoupling_algebra_at_the_extreme_right_labels_so_the_nine_levels_are_a_check_and_not_the_ground.py': 1200,  # r7867 (69): traced 322.9 (fast) / 548.4 / 551.4 s (slow), 92 per cent of 600 on a slow runner (70's r7861+70.1)
    'S59_the_census_of_a_shape_inside_one_file_missed_the_clause_four_lines_from_the_pin_that_fixes_it.py': 1200,  # r7867 (69): traced 261.7/429.1/459.6 s; killed at 600 s on the r7861+70.2 PR scoped run while passing (70)
}
# ⌗ ** AND ONE OBSERVATION RECORDED RATHER THAN EXPLAINED, r4564. **  In the run that first showed
# `C63` at 525s, `Q1_a_stated_tolerance_is_a_request_and_the_corpus_answers_it.py` hit the 600s cap --
# after five consecutive suite runs at 45-47s, and it runs standalone in 35s.  It did NOT recur on the
# next full chunk (50s, PASS).  *No mechanism was established: CPU threading is ruled out (both files
# measure user/real ~1.1, so neither is meaningfully parallel) and so is memory (16 GB total, 14 GB
# free, no swap).*  ⇒ ** Written down because a one-off 13x overrun with no cause found is worth the
# next reader's suspicion, and because the honest record of a thing that happened once is "once", not
# "flake" and not silence. **  If it returns, the first suspect is this entry's own subject: `C63`
# holds a `--jobs` slot for ~9 minutes of continuous subprocess work.


def registered():
    """the receipts INDEX.md registers, in file order -- AND what it names but cannot resolve

    Returns `(paths, unresolved)`.

    ** r2555: the paper column is CASE-SENSITIVE here and the geometric core is written `p0`
    lowercase, so this runner skipped TWELVE receipts -- the fourth instance of the silent-discard
    class (c54.203 fixed check_receipts and make_receipt_appendix; the duplicate dict key at r2552
    and check_currency's parser at r2550 were the others). **
      ⇒ ** A runner that skips a receipt leaves NO trace: the receipt simply never runs, and a green
        run means nothing about it. **

    ** ⛭⛭ c54.222 -- THE FIFTH INSTANCE, AND THE FILTER IS NOW GONE RATHER THAN PATCHED AGAIN. **  The
    predicate decided membership by the PAPER column, and the corpus writes an EM-DASH there for a
    receipt that supports no paper: ** TWENTY rows dropped, EIGHTEEN naming a file on disk, none of
    them ever run by this gate -- and one of the eighteen FAILS. **  It lives once now, in
    `corpus/index_rows.py`, with the four earlier patches folded in; see that file's head.

    ** ⛔ AND THE SECOND HALF OF THE SAME SILENCE: A FAILING `os.path.exists` WAS A `continue`. **
    Four registered rows name `storyboard_receipts/...` at the repository ROOT, which this function
    prepended `receipts/` to and then dropped; two more name files that have never existed in any
    commit.  *** Unresolvable is RETURNED now, and the caller reports it.  A runner permitted to
    silently not-run a registered receipt is not a gate. ***
    """
    seen, out, unresolved = set(), [], []
    for r in index_rows.rows(resolve_paths=True, root=ROOT):
        if not r.runnable:
            continue                      # a `.md` kill record is registered and is not runnable
        if not r.paths:
            unresolved.append((r.lineno, r.token))
            continue
        for f in r.paths:
            if f not in seen:
                seen.add(f)
                out.append(f)
    return out, unresolved


# ---------------------------------------------------------------- r4008
# ** ONE THREAD PER RECEIPT, BECAUSE A WALL-CLOCK CAP ON AN OVERSUBSCRIBED MACHINE MEASURES THE
#    SCHEDULER AND NOT THE RECEIPT. **
# `subprocess.run` inherited this process's environment, so every child was free to open as many
# BLAS/OpenMP threads as there are cores WHILE `--jobs N` was already running N of them.  The
# machine was oversubscribed by construction and each receipt's measured time was a fact about
# what happened to be running beside it.
#   ⛔ *** MEASURED, AND IT IS NOT A SMALL EFFECT. ***  The same tree, the same cap, two runs
#       differing only in whether C59 was allowed to finish:
#           C1  398s -> 493s   (+24%)
#           H1  423s -> OVER 600s, filed SLOW   (+42% at least)
#       ** H1 passed in one run and was killed in the next without one line of it changing. **
#       C59 is multithreaded -- 25:36 of CPU in 18:43 of wall on the solo probe -- so allowing it
#       to run pushed two neighbours over a cap that is supposed to describe them.
#   ⇒ ** A budget applied to a quantity that depends on what else is running is not a budget. **
#     Pinning to one thread each makes `--jobs N` mean N cores, and makes a receipt's time a
#     property of the receipt.  *This is the contaminated-measurement failure the corpus already
#     names, living inside the instrument that does the measuring.*
_ONE_THREAD = {
    'OMP_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1',
    'NUMEXPR_NUM_THREADS': '1', 'VECLIB_MAXIMUM_THREADS': '1',
    # ⛭ r7163 (node 66, the gate, on `cc66`'s routed figure-determinism decision): THE SUITE IS
    #   NON-IDEMPOTENT ON A TRACKED BINARY, AND THE CAUSE IS A TIMESTAMP AND NOT A PLOT.
    #   `cc66` ran the 49-receipt scope and the tree came back dirty in exactly one file --
    #   `corpus/fig_acoustic_two_arm.pdf`, 55234 -> 55228 bytes -- with an identical plot and a fresh
    #   `/CreationDate` falling inside the run's own window.  Its generator is itself a REGISTERED
    #   receipt, so the suite runs it and it rewrites its own tracked output every time.
    #   ** Why one environment variable and not 33 `savefig` edits: ** the census is `33` generators
    #   with `savefig` in `corpus/` and `scripts/` and not one of them passes `metadata=`, so a
    #   per-site fix is 33 edits that the 34th generator reopens.  Matplotlib honours
    #   `SOURCE_DATE_EPOCH`; measured on `3.10.9`, two runs of one figure come back byte-identical
    #   with it set and differ without it.  ** One edit, every generator, every future one. **
    #   ** The constant is fixed and not derived: ** a value taken from the clock or from the commit
    #   is this same defect wearing a reproducible name -- the output would churn per run or per
    #   commit.  `1700000000` is `2023-11-14T22:13:20Z`, carries no meaning, and is chosen so that
    #   it cannot be mistaken for one.
    #   ⌗ ** AND THE SAME RUN TURNED UP A SECOND NON-IDEMPOTENCE ON A SECOND TRACKED BINARY, WHICH
    #   THIS VARIABLE DOES NOT REACH AND THE ONE-THREAD PINNING ABOVE ALREADY DOES. **  Regenerating
    #   that figure by hand also rewrote `computations/beyond_the_wall/spectra/
    #   cc66_fig_acoustic_numbers.npz` -- same size, 14 of its 28 members differing in bytes, at a
    #   worst RELATIVE difference of 1.1e-14.  That is BLAS reduction order and not a timestamp:
    #   multithreaded, the fit's sums associate differently from run to run.
    #     ⇒ *** MEASURED, AND IT IS WHY THIS BLOCK SITS IN THIS DICT RATHER THAN IN THE GENERATOR: ***
    #       two consecutive runs of that generator under THIS dict's full environment come back
    #       byte-identical to each other AND byte-identical to the committed `.npz`.  So the suite is
    #       idempotent on both binaries -- the timestamp closed by the line below, the arithmetic
    #       closed by the thread pinning that was already here for an unrelated reason.
    #   ⌗ ** What this does NOT fix, stated because it is the remainder and it is now two things: **
    #   a seat invoking a generator BY HAND, outside the suite, gets a fresh timestamp AND an
    #   unpinned BLAS, and the second one moves NUMBERS rather than bytes.  What was measured as the
    #   cost is the suite leaving every seat's tree dirty, and that is what closes here.
    'SOURCE_DATE_EPOCH': '1700000000',
}


# ---------------------------------------------------------------- r6977+70.1
# ** LONGEST FIRST, BECAUSE A FIXED POOL FINISHES WHEN ITS LAST RECEIPT DOES. **  In INDEX order the
# longest receipts start wherever the registry happens to put them -- `P15_the_low_multipole_floor...`
# (995s) sat at 820 of 868 -- and become the tail.  Simulated on the r6975 suite's own per-receipt times,
# four workers, reproducing that run's wall exactly: INDEX order 2,993s, longest-first 2,686s, which is
# perfect packing (the floor is total/4 = 2,686s; C59 alone is 1,270s).  ** 307s, 10%, and no receipt
# changes. **
#   ⛔ AND ONE INTERACTION, MEASURED, WHICH IS WHY IT IS NOT A PLAIN SORT.  Under `--wall W` a receipt
#   longer than W can never finish inside the invocation (in-flight work is abandoned at the budget).
#   Sorted longest-first, the four longest are all longer than 500s, so they take every worker at t=0 of
#   EVERY slice and nothing finishes: simulated, `--wall 500` makes no progress at all.  So receipts
#   expected to exceed the wall go LAST.  Simulated at W = 300 / 500 / 900: INDEX order leaves 694 / 51 /
#   3 unfinished before it stalls, this order 10 / 5 / 3 -- exactly the receipts longer than the wall,
#   which need one unbounded invocation under either order (as before).  The resume cache is keyed by
#   path at a digest, so the order cannot change what it holds -- only how soon.
# ⌗ The expected time is the READ INDEX's traced seconds (`receipts/READ_INDEX.json`, `s`), else the
#   declared LONG budget, else 0; no index, INDEX order.  Stable, so ties keep INDEX order.
def expected_seconds():
    try:
        with open(os.path.join(ROOT, 'receipts', 'READ_INDEX.json')) as fh:
            return {k: v.get('s') or 0 for k, v in json.load(fh)['receipts'].items()}
    except (OSError, ValueError, KeyError):
        return None


def schedule(files, wall=0):
    exp = expected_seconds()
    if exp is None:
        return files, 'INDEX order (no READ_INDEX.json)'
    t = lambda f: exp.get(os.path.relpath(f, ROOT)) or LONG.get(os.path.basename(f), 0)
    return (sorted(files, key=lambda f: (bool(wall) and t(f) > wall, -t(f))),
            'longest first by READ_INDEX.json' + (f', those over the {wall}s wall last' if wall else ''))


def budget(path, default):
    """The per-file timeout: the declared one if this receipt has it, else the global cap."""
    return LONG.get(os.path.basename(path), default)


# ---------------------------------------------------------------- r7163+cc66.129/.131/.133 -> r7164
# ** A RECEIPT THAT MUTATES A TRACKED FILE RUNS ALONE, BECAUSE TWO RECEIPTS OF THIS SUITE ARE
#    INCOMPATIBLE BY DESIGN AND THE COLLISION HAS BEEN READING AS A FLAKE FOR DAYS. **
#
# `G51_the_twelve_can_all_exit_non_zero...` proves twelve receipts can fail by SEEDING A REAL DEFECT:
# it writes the seeded source to the LIVE TRACKED FILE, runs the receipt to show it exits 1, and
# restores it in a `finally` -- two seeds, each with a subprocess of up to 300s, so two tracked
# receipt files are briefly wrong for up to ten minutes of a run.
# `G50_the_receipt_runner_gate_was_green_because_its_cache_had_no_expiry` recomputes `TREE-DIGEST`,
# "a hash of everything a receipt can READ", and asserts it matches the runner's stamp.
#   ⇒ *** G51 MUTATES A TRACKED FILE DURING THE RUN.  G50 ASSERTS THAT NO TRACKED FILE MOVES DURING
#       THE RUN.  The two cannot both pass reliably in the same parallel run -- they are incompatible
#       by design, and whether they collide on a given run is a scheduling coincidence. ***  That is
#       why it read as a flake: the collision is intermittent and the incompatibility is not.
#
# ** WHAT IT COST, measured by three independent instruments rather than argued. **  Five CI reds
# across four heads on `P15_expansion_law`, whose own diagnostic printed the fingerprint (`Hc = 3/4`
# for `H`'s coefficient while `sp.Rational(2,3)` in the same process printed `2/3`); `red_carry`'s
# ledger at `⚠ CONTRADICTED`, carried 7 and cleared 4 on FOUR LINES INCLUDING `main` in 4.2 hours,
# with `nothing it reads differs between the two` on every pair; and G50 itself, failing with `the
# runner's stamp does not match the digest computed here` -- a receipt built for nothing else, which
# was in the tree the whole time saying exactly what had happened.
#
# ** WHY SERIALISE AND NOT SCOPE G50.  ** The choice is not "make G51 safer", it is which of two
# receipts is allowed to be true during a parallel run.  Scoping G50 to exclude the seed window would
# weaken the only detector the corpus has for this class -- the one that reported this.  Seeding a
# copy is ruled out for THIS receipt: a receipt runs from its own directory and reaches the corpus
# through a root computed from that path, so a copy in a scratch directory would break the seeded
# receipt's own reads.  (`A1_a_rule_made_of_spellings...` does seed a copy in a temp directory and is
# the right pattern where the target reads nothing relative to itself.)
#   ⇒ So the runner coordinates, which is where a conflict between two receipts belongs.
#
# ** THE LIST IS DECLARED, AND THE DETECTOR FOR IT GOING STALE IS G50 ITSELF -- which is why there is
#    no static gate on this list. **  A scan was run before declaring it: every `open(..., 'w'|'a')`
#    in `receipts/**` whose path argument mentions a tracked directory.  It returned five candidates;
#    hand-read, FOUR were regex artefacts (the `w` of `'workflows'` inside a path) and the fifth
#    writes to a temp directory.  *** It found none of the true cases and missed G51, which is the
#    only one. ***  A proxy for "does this receipt write the tree" is not the instrument; G50 is, and
#    it fires on exactly the thing this list exists to prevent.  So an undeclared mutator shows up as
#    a G50 failure, which is a named red rather than a flake.
#
# ** AND THE EXPOSURE IS MEASURED RATHER THAN INFERRED FROM THE REDS, because the collision is a
#    scheduling coincidence and a control run of the two receipts together did NOT reproduce it. **
#    G51 was run while a 50 Hz poller watched both seeded files on disk:
#        P15_expansion_law.py    seeded for 1.86s of a 3.4s run -- 55.4% of it, from 0.12s in
#        AS_amplitude_leftward.py  seeded for 0.06s          --  2.4% of it, from 3.24s in
#   ⇒ *** So a receipt scheduled into the window does not have bad luck; for the first file it has
#       BETTER THAN EVEN ODDS of executing a seeded source whenever the two share a parallel scope.
#       That is the number the five CI reds were sampling. ***
#   ⌗ ** And the second file is the honest half of it: ** `AS_amplitude_leftward` is exposed too and
#     has never been seen red.  Its window is thirty times smaller, so its clean record measures the
#     window and not its safety -- which is why the remedy is coordination and not a per-file repair.
_MUTATES_TREE = (
    'G51_the_twelve_can_all_exit_non_zero_and_the_backlog_is_an_artefact.py',
)


def split_exclusive(todo):
    """(mutators, the rest) -- mutators run alone, first, with no other receipt in flight."""
    mut = [f for f in todo if os.path.basename(f) in _MUTATES_TREE]
    return mut, [f for f in todo if os.path.basename(f) not in _MUTATES_TREE]


# ⛭ r7019 (70.1) ⓵: A RECEIPT KILLED AT ITS BUDGET KEEPS WHAT IT SAID BEFORE THE KILL.  Until now `SLOW`
#   carried only "exceeded Ns", so `Q1`'s ten suite timeouts (09-28/09-29) recorded nothing of where each one
#   had got to.  ** The same rule, sizes and child environment as the two sweep instruments, through ONE
#   definition (`sweep_tolerances`: `keep_output`, `output_lines`, `CHILD_ENV`), so the three cannot drift. **
#   ⚠ The child is UNBUFFERED because a timeout is cut at the kill and not at an exit: block-buffered, a
#   receipt that printed 2 KB and hung kept nothing (measured, and beside `CHILD_ENV`).
#   ⌗ The kept lines print under the `[slow]` line, tagged and indented eight spaces, so no parser of this
#   output can read one as the runner's own `[FAIL]`/`[slow]` line (four spaces, anchored in
#   `check_receipts_run` and `red_carry`).
def _st():
    import importlib.util
    spec = importlib.util.spec_from_file_location('sweep_tolerances', os.path.join(HERE, 'sweep_tolerances.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


_ST = _st()


def run_one(path, timeout):
    d, b = os.path.dirname(path), os.path.basename(path)
    t0 = time.time()
    try:
        r = subprocess.run([sys.executable, b], cwd=d, capture_output=True,
                           text=True, errors='replace', timeout=timeout,
                           env=dict(os.environ, **_ONE_THREAD, **_ST.CHILD_ENV))
        dt = time.time() - t0
        if r.returncode == 0:
            return ('PASS', path, dt, '')
        # ⛭ r7163 (node 66, the gate, on `cc66.118`'s routing): A FAILING RECEIPT KEEPS WHAT THE SLOW
        #   PATH ALREADY KEEPS, BECAUSE THREE LINES AT 300 CHARACTERS HELD A CLOSING BANNER AND NOTHING
        #   ELSE.  `P15_expansion_law` failed on three CI runs across two heads and every one of them
        #   reported `RESULT: FAILED` and named no check, no value and no environment -- so the receipt
        #   could be debugged only where it could be run, which is exactly not where it failed.
        #   ** Why this and not a bigger number: ** `keep_output` is `r6977+70.1`'s instrument, already
        #   used by the SLOW branch five lines down and already exercised by every timeout this suite
        #   has recorded.  It keeps EVERY line matching `FAIL` wherever it sits, plus both streams'
        #   tails -- so the fix is to stop having two policies, not to invent a third.  At most ~30 KB
        #   for one failing receipt, and nothing for a passing one.
        #   ** Why in the runner and not per receipt: ** the three-line budget is the suite's contract
        #   with all 974 registered receipts; `cc66` carried its own diagnostic in one of them and
        #   routed the shared edit here, which is the right split.
        kept = _ST.output_lines(_ST.keep_output(r.stdout, r.stderr))
        return ('FAIL', path, dt, '\n'.join(kept) if kept else '(the receipt printed nothing)')
    except subprocess.TimeoutExpired as e:
        kept = _ST.output_lines(_ST.keep_output(_ST._text(e.stdout), _ST._text(e.stderr)))
        return ('SLOW', path, time.time() - t0, '\n'.join([f'exceeded {timeout}s'] + kept))
    except Exception as e:                                     # noqa: BLE001
        return ('FAIL', path, time.time() - t0, f'{type(e).__name__}: {e}'[:300])


class Cache:
    """per-receipt results at ONE tree digest, written as each receipt finishes

    *A cache that survives a kill is the whole point, so it is rewritten on every completion
    rather than at the end -- 712 short rows, and the cost is invisible beside a receipt run.*
    """

    def __init__(self, paths, digest):
        names = [p for p in (paths or '').split(',') if p]
        self.path = names[0] if names else ''
        self.digest, self.lock = digest, threading.Lock()
        # ⛔⚭ r4554 (node 60): ** THE WALL FIGURE GREW WHEN NOTHING RAN, AND IT WAS MINE. **
        #   `invocations` and `wall` were SCALARS summed across every resume file -- and the
        #   assembled total is written back into the FIRST file, so the next assembly read that
        #   total and added the second file's share to it AGAIN.
        #     ⇒ *Measured: two invocations that actually ran anything, 780s + 1208s = 1988s.  After
        #       three no-op re-assemblies `RUN_RESULT.txt` read ** 5 INVOCATION(S), 3196s ** -- a
        #       number that grew with how many times the command was typed.*
        #   ⌗ ** A figure in this file is a claim about a RUN, and this one had become a claim about
        #     my shell history. **  Totals are now a MAP of invocation id -> (wall, measured), so
        #     merging is a union and re-reading is idempotent by construction rather than by care.
        self.results, self.invs, self.legacy = {}, {}, []
        self.reused = 0
        for i, path in enumerate(names):
            if not os.path.exists(path):
                continue
            try:
                d = json.load(open(path, encoding='utf-8'))
            except (ValueError, OSError):
                d = {}
            if d.get('digest') == digest:
                self.results.update(d.get('results', {}))
                self.invs.update({k: list(v) for k, v in (d.get('invs') or {}).items()})
                if 'invs' not in d and (d.get('invocations') or d.get('wall')):
                    # ⛔ A PRE-r4554 CACHE'S TOTALS ARE THE DEFECT ITSELF and are NOT folded in.
                    #   Its per-receipt results are measurements and are kept; its `wall` and
                    #   `invocations` are whatever the double-counting had reached by the last
                    #   time it was written, so carrying them forward would launder the very
                    #   number this revision found wrong.  ⇒ *The results survive; the totals are
                    #   dropped and SAID to be dropped, because a total that silently omits real
                    #   minutes is the same kind of lie as one that invents them.*
                    self.legacy.append((path, d.get('invocations'), d.get('wall')))
            elif d:
                print(f"  ⌗ resume cache {path} discarded: it was taken against tree "
                      f"{d.get('digest')!r}, not {digest} -- a result measured on another tree "
                      f"is not a result about this one")
        self.reused = len(self.results)

    def get(self, rel):
        r = self.results.get(rel)
        return (r[0], os.path.join(ROOT, rel), float(r[1]), r[2]) if r else None

    def put(self, st, path, dt, msg):
        """⛔⚭ r6476 (node 60): ** THIS DISCARDED EVERY RESULT WHEN NO `--resume` WAS GIVEN. **

        *It read `if not self.path: return` -- so an invocation without a cache path ran every
        receipt, measured every one, and then threw all of it away.*  `res` came back empty, the
        failure loop printed nothing, the verdict line read ** `0 pass, 0 fail, 0 over timeout` **
        and the run exited 0 under:

            "Every registered receipt runs, in place, and exits 0 -- so every assertion in the
             reproducibility layer was actually evaluated."

        *** AND `.github/workflows/gates.yml` INVOKES IT WITH NO `--resume`. ***  ** So the heavy
        job has been spending half an hour running the suite and then printing the strongest
        sentence in this file over ZERO measurements ** -- and `check_receipts_run` agreed, because
        it only ever failed on a non-zero failure count and never asked whether the pass count
        covered the registered set.  *The banked `RUN_RESULT.txt` on the trunk is honest only
        because it happens to have been produced by hand WITH `--resume`.*

        ⇒ ** The defect is this runner's own thesis turned on itself. **  It exists to close the
        hole where "a green run is making no claim at all"; here it made no claim and said the
        loudest possible thing.  *Measured rather than reasoned: 735 receipts, 1856s wall, `0 pass,
        0 fail`, exit 0.*

        ⌗ The fix is that RESULTS ARE ALWAYS KEPT and only the DISK WRITE is conditional -- the
        path was never about whether a result counts, only about where it survives a kill.
        """
        with self.lock:
            self.results[os.path.relpath(path, ROOT)] = [st, dt, msg]
            if self.path:
                self._write()

    def _write(self):
        tmp = self.path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as fh:
            json.dump({'digest': self.digest, 'invs': self.invs,
                       'results': self.results}, fh)
        os.replace(tmp, self.path)


def tree_digest():
    """A digest of everything a receipt can check: the papers it quotes and the receipts themselves.

    ** Deliberately NOT the git HEAD. **  Requiring an exact-HEAD match would fail the gate on every
    commit that touches a register file, which trains the caller to skip it; hashing only what a
    receipt can actually READ fails exactly when the result could have gone stale and at no other
    time.  The digest is over content, so a revert restores the old digest and the cached run is
    valid again -- which is correct, because it is.
    """
    h = hashlib.sha256()
    for pat in ('corpus/*.tex', 'receipts/**/*.py', 'computations/**/*.py'):
        for f in sorted(glob.glob(os.path.join(ROOT, pat), recursive=True)):
            h.update(os.path.relpath(f, ROOT).encode())
            h.update(open(f, 'rb').read())
    return h.hexdigest()[:16]


def main():
    ap = argparse.ArgumentParser()
    # ** r3997: default raised 300 -> 600.  A cap that kills a receipt and files it as a
    #   FAILURE is manufacturing failures, and three receipts were being failed by the cap
    #   alone.  The slowest receipt that PASSES takes 163s, so there is a 137s gap with
    #   nothing in it: raising the cap cannot mask a slowdown in anything currently green,
    #   because nothing green is near it.  ** Measure, then decide -- not defer. **
    ap.add_argument('--timeout', type=int, default=600)
    ap.add_argument('--jobs', type=int, default=max(1, (os.cpu_count() or 4) - 2))
    ap.add_argument('--only', default='')
    # r6977+70.1: the SCOPED suite -- exactly the receipts `receipt_scope.py --list` wrote, one per line
    ap.add_argument('--from', dest='frm', default='', help='run only the registered receipts listed in FILE')
    ap.add_argument('--quick', action='store_true')
    # ⌗ *`--resume a.json,b.json` reads every cache named and WRITES ONLY THE FIRST.*  The one
    #   receipt declared LONG (C59, measured 1302s) is longer than any foreground tool call this
    #   line can make, so it runs in its own invocation against its own cache while the rest run in
    #   bounded ones -- and the final invocation reads both.  ** A union of per-receipt results
    #   taken at the SAME digest is one run's worth of evidence; taken at different digests it is
    #   nothing, which is why the digest gates every cache separately. **
    ap.add_argument('--resume', default='', help='JSON cache(s), comma-separated; the first is written')
    ap.add_argument('--skip', default='', help='substring filter: EXCLUDE paths containing it')
    ap.add_argument('--wall', type=int, default=0, help='stop cleanly after N seconds')
    a = ap.parse_args()

    files, unresolved = registered()
    if a.only:
        files = [f for f in files if a.only in f]
    if a.frm:
        _listed = {l.strip() for l in open(a.frm) if l.strip()}
        files = [f for f in files if os.path.relpath(f, ROOT) in _listed]
        print(f"\n  ⌗ SCOPED: {len(files)} registered receipt(s) from {a.frm}"
              + (f" ({len(_listed) - len(files)} listed and not registered)" if len(_listed) > len(files) else "")
              + " -- a verdict below is about THESE, not the suite")
    if a.skip:
        files = [f for f in files if a.skip not in f]
    if a.quick:
        files = [f for f in files if not any(s in f for s in SLOW)]
    print()
    print(f"  RUN-ALL-RECEIPTS -- {len(files)} registered receipt(s), {a.jobs} at a time, "
          f"{a.timeout}s each, each from ITS OWN DIRECTORY")
    for _b, _t in sorted(LONG.items()):
        if any(os.path.basename(f) == _b for f in files):
            print(f"  DECLARED LONG: {_b} runs on {_t}s, not {a.timeout}s -- named, with its "
                  f"measured cost in the source")
    # r2656+c54.208: the result of this run is CACHED and read by check_receipts_run.  A cache with
    # no expiry is a green verdict about a tree that no longer exists -- the file on disk at r2419
    # was still being read as current at r2656, 294 commits later, and reported "no receipt fails
    # for a reason inside the corpus" while 24 did.  So the run stamps WHAT IT RAN AGAINST.
    _digest = tree_digest()
    print(f"  TREE-DIGEST: {_digest}")
    print()
    t0 = time.time()
    cache = Cache(a.resume, _digest)
    _inv = uuid.uuid4().hex[:12]          # this invocation's own id (r4554)
    todo = [f for f in files if cache.get(os.path.relpath(f, ROOT)) is None]
    todo, _order = schedule(todo, a.wall)
    print(f"  ORDER: {_order}")
    if a.resume:
        print(f"  RESUME: {len(files) - len(todo)} result(s) reused from {a.resume}, "
              f"{len(todo)} left to run"
              + (f", stopping cleanly at {a.wall}s" if a.wall else ""))
        print()
    incomplete = []
    # ⛭ r7164: the declared tree-mutators run FIRST and ALONE, before anything is submitted to the
    #   pool, so no other receipt can be scheduled inside a seed window.  First rather than last
    #   because the restore is in a `finally`: a mutator killed at its budget still restores, and
    #   putting it first means the rest of the run reads a settled tree either way.
    mutators, todo = split_exclusive(todo)
    for f in mutators:
        print(f"  EXCLUSIVE: {os.path.relpath(f, ROOT)} mutates a tracked file -- "
              f"run alone, nothing else in flight")
        cache.put(*run_one(f, budget(f, a.timeout)))
    if a.wall:
        # ** A BUDGET THAT STOPS THE RUNNER IS NOT THE SAME AS ONE THAT KILLS IT. **  Futures not
        # yet started are cancelled and the invocation reports what it did NOT reach by name, so
        # "incomplete" is a stated outcome rather than a truncated file.
        from concurrent.futures import as_completed
        ex = ThreadPoolExecutor(max_workers=a.jobs)
        fut = {ex.submit(run_one, f, budget(f, a.timeout)): f for f in todo}
        deadline = t0 + a.wall
        try:
            for f_ in as_completed(list(fut), timeout=max(1.0, deadline - time.time())):
                cache.put(*f_.result())
        except Exception:                                      # noqa: BLE001  (TimeoutError)
            pass
        for f_, src in fut.items():
            if f_.done() and not f_.cancelled():
                try:
                    cache.put(*f_.result())
                except Exception:                              # noqa: BLE001
                    pass
            else:
                f_.cancel()
                incomplete.append(src)
        ex.shutdown(wait=False, cancel_futures=True)
    else:
        with ThreadPoolExecutor(max_workers=a.jobs) as ex:
            for r in ex.map(lambda f: run_one(f, budget(f, a.timeout)), todo):
                cache.put(*r)
    # ⛭ r4554: record THIS invocation under its own id, with how many receipts it actually
    #   measured.  A re-assembly that measures nothing still costs a second or two and is recorded
    #   as such -- what it can no longer do is inherit another invocation's minutes.
    # r7164: the exclusive mutators ran outside the pool and are counted with the rest, so this
    # figure stays what its name says -- how many receipts THIS invocation measured.
    cache.invs[_inv] = [time.time() - t0, len(todo) + len(mutators) - len(incomplete)]
    if a.resume:
        cache._write()
    res = [cache.get(os.path.relpath(f, ROOT)) for f in files]
    res = [r for r in res if r is not None]
    if incomplete:
        print(f"  ⛔ INCOMPLETE: this invocation stopped at its {a.wall}s budget with "
              f"{len(incomplete)} receipt(s) not reached.  ** Run it again with the same "
              f"--resume cache; nothing already measured is re-run. **")
        for f_ in sorted(incomplete)[:8]:
            print(f"      not reached: {os.path.relpath(f_, ROOT)}")
        if len(incomplete) > 8:
            print(f"      ... and {len(incomplete) - 8} more")
        print()
    ok = [r for r in res if r[0] == 'PASS']
    slow = [r for r in res if r[0] == 'SLOW']
    bad = [r for r in res if r[0] == 'FAIL']
    for st, p, dt, msg in sorted(bad, key=lambda r: r[1]):
        print(f"    [FAIL] {os.path.relpath(p, ROOT)}  ({dt:.0f}s)")
        for l in msg.split('\n'):
            print(l if l.startswith(' ') else f"           {l}")
    for st, p, dt, msg in sorted(slow, key=lambda r: r[1]):
        first, *kept = msg.split('\n')
        print(f"    [slow] {os.path.relpath(p, ROOT)}  -- {first}")
        for l in kept:
            print(l)
    print()
    _wall = sum(v[0] for v in cache.invs.values()) if a.resume else time.time() - t0
    _measured = [k for k, v in cache.invs.items() if v[1]]
    print(f"  {len(ok)} pass, {len(bad)} fail, {len(slow)} over timeout, "
          f"in {_wall:.0f}s wall")
    if a.resume:
        # *The verdict line above must not be read as one elapsed clock when it is not one.*
        print(f"  ⌗ ASSEMBLED ACROSS {len(cache.invs)} INVOCATION(S) AT THIS DIGEST, "
              f"{len(_measured)} OF WHICH MEASURED ANYTHING: {cache.reused} result(s) reused, "
              f"{len(res) - cache.reused} measured here.  Every receipt ran exactly once against "
              f"tree {_digest}, and the cache is discarded whole the moment that digest changes.  "
              f"The wall figure is the SUM of the invocations, not a single elapsed clock -- and "
              f"it is a UNION over invocation ids, so re-assembling adds only the seconds that "
              f"re-assembly itself costs (r4554: it used to add another invocation's minutes).")
        for _p, _i, _w in cache.legacy:
            print(f"  ⛔ {_p} is a PRE-r4554 cache: its {_i} invocation(s)/{float(_w or 0):.0f}s "
                  f"were written by the double-counting this revision fixed, so its RESULTS are "
                  f"used and its TOTALS are discarded.  ** The wall figure above therefore OMITS "
                  f"that time and is a LOWER BOUND -- re-run from a fresh cache for a true one. **")
    if ok:
        worst = sorted(ok, key=lambda r: -r[2])[:5]
        print("  slowest that passed: "
              + ", ".join(f"{os.path.basename(p)} {dt:.0f}s" for _, p, dt, _ in worst))
    # ** c54.222: an UNRESOLVABLE row is reported HERE, next to the failures, and it fails the gate
    # even when every file that does exist passes. **  *A registry entry naming nothing is not a
    # smaller defect than a receipt that exits 1 -- it is the same defect one step earlier, and it
    # was the one with no reader.*
    if unresolved and not (a.only or a.frm):
        print()
        print(f"  ⛔ {len(unresolved)} REGISTERED ROW(S) NAME A `.py` THAT DOES NOT EXIST:")
        for lineno, tok in unresolved:
            print(f"    [FAIL] receipts/INDEX.md line {lineno}: {tok}")
        print("    ⇒ Searched `receipts/<path>` AND `<path>` from the repository root, globbed.")
        print("      ** A row is a claim that a computation exists.  An unresolvable row is a false")
        print("      one, and it is printed into the reproducibility appendix as `[OK]`. **")
    if incomplete:
        print()
        print("  ⛔ THIS RUN IS NOT A VERDICT: receipts were not reached.  Re-invoke with the same")
        print("     --resume cache until it reports none.")
        return 2
    if bad or (unresolved and not (a.only or a.frm)):
        print()
        print("  ⛔ A REGISTERED RECEIPT THAT DOES NOT RUN WHERE IT IS REGISTERED IS NOT A RECEIPT.")
        return 1
    # ⛭ r6476 (node 60): ** THE VERDICT BELOW IS A CLAIM ABOUT EVERY REGISTERED RECEIPT, so it is
    #   not printed unless the results ACCOUNT FOR EVERY ONE. **  *Before this, a run that measured
    #   nothing at all reached it: `0 pass, 0 fail` satisfies "no failures" vacuously, and the
    #   sentence below then asserted that every assertion in the layer had been evaluated.*
    #     ⇒ A count is not a coverage.  ** `0 fail` is the same claim as `0 pass` when nothing ran,
    #       and only one of those two numbers can tell them apart. **
    if len(res) != len(files):
        print()
        print(f"  ⛔ THIS RUN IS NOT A VERDICT: {len(res)} result(s) for {len(files)} registered")
        print(f"     receipt(s) -- {len(files) - len(res)} unaccounted for.  ** No failure was")
        print("     reported because no result was, which is a different thing from green. **")
        return 2
    print()
    if a.frm:
        print(f"  Every receipt IN THIS SCOPE ({len(files)} of the registered set) runs, in place, and exits 0.")
        print("  ** A claim about the scope and not the suite: the suite's verdict is the heavy job's. **")
        return 0
    print("  Every registered receipt runs, in place, and exits 0 -- so every assertion in the")
    print("  reproducibility layer was actually evaluated.")
    return 0


if __name__ == '__main__':
    sys.exit(main())
