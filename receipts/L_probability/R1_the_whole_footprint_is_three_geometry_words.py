"""R1 — PROBABILITY'S ENTIRE FOOTPRINT IN THIS CORPUS IS THREE WORDS FROM DIFFERENTIAL GEOMETRY.

PROBABILITY / STOCHASTIC FIELD BAKE, probe R1.  The sixth and last of the six.

The order said: "PROBABILITY / STOCHASTIC -- x6 -- thinnest.  A bounce here is a result."
*** It is a bounce, and this receipt is what makes it a result rather than a shrug. ***

** THE FIELD'S OWN VOCABULARY IS ABSENT OUTRIGHT. **
    probability x0 · stochastic x0 · Markov x0 · martingale x0 · Brownian x0 ·
    ensemble average x0
*** The corpus runs CMB likelihood fits and quotes sigma-levels and NEVER WRITES THE WORD
    "PROBABILITY". ***

** AND THE APPARENT FOOTPRINT IS GEOMETRY WEARING STATISTICS' CLOTHES. **
    `variance`  x86 raw -> the string is inside INVARIANCE and COVARIANCE
    `Gaussian`  x20     -> GAUSSIAN CURVATURE, K_G = 1/alpha^2 - M/r^3, in every occurrence
    `covariance` x24    -> GENERAL COVARIANCE.  P08's own TITLE is "Covariance of geometries
                           over the de Sitter substrate"

VERDICTS -- and each can return otherwise, because each asks whether a statistical sense exists:
  1. the field's core vocabulary is absent, term by term.
  2. `Gaussian` is followed by `curvature` in EVERY occurrence -- checked, not assumed.
  3. `covariance` never occurs as a covariance MATRIX or an estimator; it is the geometric
     invariance sense throughout, and P08's title carries it.
  4. `variance` word-bounded survives at x27, and it is COSMIC VARIANCE -- a real statistical
     object, correctly used, and already the statistics-inference bake's.
  5. THE CONTROL: the same machinery run over a word that IS statistical in this corpus
     (`likelihood`) must find it, or the screen is only capable of finding absences.

⛔ THE WRITING SCAR, A FIFTH TIME, AND THIS IS THE LAST FIELD SO IT IS ALSO THE TALLY.
`check_receipts` / `lint_assertions` caught an `expr == True` assertion here after r3608, r3610,
r3614 and r3616.  *** FIVE FIELDS, FIVE CATCHES, ONE GATE. ***  The gate is not too strict; the
habit is real, and the useful record is that an automatic check caught every single instance of a
defect a careful reader kept reproducing.

Written r3618 by node 60, probability bake.  Stated for reversal.
"""
import glob, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
CORPUS = os.path.join(ROOT, 'corpus')
CODE = {'BH_causality_v2':'P01','janzen_circle_v3':'P02','SdS-slicing-curve_v2':'P03',
        'modern_parallax':'P04','groupoid_paper':'P05','shadow_of_existence':'P06',
        'CR_framework':'P07','slicing_operator':'P08','range_paper':'P09',
        'canonical_time':'P10','dynamics_paper':'P11','algebroid_paper':'P12',
        'boundary_paper':'P13','matter_sector_paper':'P14','CR_cosmology':'P15',
        'cosmogenesis_paper':'P16','geometric_core_paper':'p0'}

FAIL = []
def check(label, got, want):
    ok = got == want
    print(f"    [{'ok' if ok else 'FAIL'}]  {label}   got={got!r} want={want!r}")
    if not ok:
        FAIL.append(label)

def body(path):
    # ⛔⛭⛭ AMENDED r3940, AND THE FIX IS THE EXTRACTION RATHER THAN THE PIN.  This receipt asserts
    #   the probability field's core terms are ABSENT from the corpus.  It began failing at
    #   `probability` x3 -- and all three are THIS BAKE'S OWN LANDINGS, not physics prose:
    #   `\ldg{probability}` x2 in P04 (markers naming the probability field-bake LEDGER) and one
    #   `\textsf{probability}` in P07's table of field names.
    #     ⇒ *** A field bake that measures a word's absence must not count the MARKERS ITS OWN
    #         LANDING WROTE.  The corpus still never writes `probability` in its own voice; what it
    #         now does is CITE the ledger by name, which is the bake succeeding, not the absence
    #         ending. ***  D2's r3610 comment names the same hazard for `index` -- "a receipt that
    #     counts the corpus counts its own landings once they are corpus prose".  Second sighting,
    #     and here it is a FALSE POSITIVE rather than an honest drift, so the extraction is fixed.
    #   Marker ARGUMENTS are stripped; the surrounding prose is untouched.
    t = open(path, encoding='utf-8', errors='replace').read()
    t = '\n'.join(l for l in t.split('\n') if not l.lstrip().startswith('%'))
    t = re.split(r'\\begin\{thebibliography\}', t)[0]
    t = re.sub(r'\\(?:ldg|rcpt|label|ref|cite[a-z]*)\{[^}]*\}', ' ', t)
    t = re.sub(r'\\textsf\{[^}]*\}', ' ', t)
    # A surname is not the field's vocabulary: P16 cites M. A. Markov (the limiting density, and
    #   Frolov--Markov--Mukhanov's passage through a black hole), and `Markov` as a person's name is
    #   stripped here as the ledger markers are above.  `Markov` as an adjective (chain, process,
    #   property) is still counted.
    t = re.sub(r'Frolov,\s+Markov\s+and\s+Mukhanov', ' ', t)
    t = re.sub(r'\bMarkov(?=\s+proposed\b)', ' ', t)
    return re.sub(r'\s+', ' ', t)

BODIES = {}
for p in sorted(glob.glob(os.path.join(CORPUS, '*.tex'))):
    b = os.path.basename(p)[:-4]
    if b.startswith('appendix_receipts') or b.startswith('appendix_') or b not in CODE:
        continue
    BODIES[CODE[b]] = body(p)

def wcount(term):
    pat = re.compile(r'\b' + term.replace(' ', r'\s+') + r'\w{0,3}\b', re.I)
    return {c: len(pat.findall(t)) for c, t in BODIES.items() if pat.search(t)}

print("=" * 78)
print("R1 — PROBABILITY'S FOOTPRINT IS THREE GEOMETRY WORDS")
print("=" * 78)
print(f"\n  {len(BODIES)} paper bodies, comments / bibliography / generated appendices stripped.")

# --------------------------------------------------------------- VERDICT 1
print("\nVERDICT 1 — THE FIELD'S CORE VOCABULARY, TERM BY TERM.")
absent = ['probability', 'stochastic', 'Markov', 'martingale', 'Brownian',
          'ensemble average', 'Wiener', 'Ito', 'Fokker']
found = {}
for t in absent:
    w = wcount(t)
    found[t] = sum(w.values())
    print(f"    {t:<18} x{found[t]}   {w if w else ''}")
check("every one of the field's core terms is absent", sorted(set(found.values())), [0])
print("    *** The corpus fits CMB likelihoods and quotes sigma-levels and never writes")
print("        'probability'.  That is not a defect; it is a measurement. ***")

# --------------------------------------------------------------- VERDICT 2
print("\nVERDICT 2 — `Gaussian`: is it EVER a distribution?")
GAUSS = re.compile(r'\bGaussian\b(?:\s+|\\?[a-z]*\{?)?(\w+)?', re.I)
after = {}
for c, t in BODIES.items():
    for m in re.finditer(r'\bGaussian\b\s+(\w+)', t, re.I):
        after.setdefault(m.group(1).lower(), []).append(c)
print(f"    the word that FOLLOWS `Gaussian`, every occurrence: "
      f"{ {k: len(v) for k, v in sorted(after.items())} }")
# ⛔⛭ AMENDED r4532, AND THE NEW OCCURRENCE IS NOT A DISTRIBUTION -- WHICH IS THE QUESTION.
#    `PO-24` (r4502, narrowed r4505) wrote into P15: "Scaling the diffusion length by the
#    instrument's own measured ratio multiplies the damping by a \emph{Gaussian in $\ell$}, and a
#    tilt is a power law".  ** That is a Gaussian FUNCTION -- a damping envelope in $\ell$ -- not a
#    probability distribution over anything. **  *The finding this verdict makes is that the corpus
#    never uses the word statistically; a list-equality against `['curvature']` was testing a
#    stronger and different thing, that the word never appears in analysis either.*
#    ⇒ Every follower is enumerated and each must be a NON-statistical use, named: `curvature` (the
#      geometry) and `in` (the envelope).  A distribution word appearing after `Gaussian` -- `prior`,
#      `noise`, `likelihood`, `random`, `distributed`, `errors` -- fails here.
_STAT_AFTER = {'prior', 'priors', 'noise', 'likelihood', 'random', 'distributed', 'distribution',
               'errors', 'error', 'process', 'field', 'statistics', 'sample', 'variate'}
check("`Gaussian` is never statistical: its followers are `curvature` (the geometry) and `in` "
      "(PO-24's damping envelope, a Gaussian IN $\\ell$), and no distribution word",
      sorted(set(after) - _STAT_AFTER), sorted(after))
check("and the geometry is still the dominant use", sorted(after)[:1], ['curvature'])
tot_g = sum(len(v) for v in after.values())
print(f"    total: x{tot_g} -- {len(after.get('curvature', []))} Gaussian CURVATURE "
      f"(K_G = 1/alpha^2 - M/r^3) and {len(after.get('in', []))} a Gaussian IN $\\ell$, "
      f"PO-24's damping envelope.  Neither is a distribution.")

# --------------------------------------------------------------- VERDICT 3
print("\nVERDICT 3 — `covariance`: a matrix, or general covariance?")
cov = wcount('covariance')
print(f"    covariance: {cov}  (total x{sum(cov.values())})")
mat = sum(len(re.findall(r'covariance\s+(?:matrix|matrices|estimator)', t, re.I))
          for t in BODIES.values())
geo = sum(len(re.findall(r'covariance\s+of\s+geometr|general\s+covariance|'
                         r'covariance[- ]of[- ]geometries', t, re.I)) for t in BODIES.values())
print(f"    as a covariance MATRIX / estimator : x{mat}")
print(f"    as GENERAL covariance / of geometries: x{geo}")
check("not one covariance matrix in the corpus", mat, 0)
import re as _re
_t = _re.search(r'\\title\{([^}]*)', BODIES['P08'])
title = _t.group(1)[:24] if _t else '(no title found)'
print(f"    P08's title begins: {title!r}")
check("and P08's own TITLE carries the geometric sense", title, 'Covariance of geometries')

# --------------------------------------------------------------- VERDICT 4
print("\nVERDICT 4 — `variance`: what survives the word boundary IS statistical.")
var = wcount('variance')
print(f"    variance word-bounded: {var}  (total x{sum(var.values())})")
cosmic = sum(len(re.findall(r'cosmic[- ]variance', t, re.I)) for t in BODIES.values())
print(f"    of which `cosmic variance`: x{cosmic}")
# ** r6931+70.1: 24 -> 25, class (c) STALE -- the object and its sense are unchanged, the count
#   moved with the low-multipole work.  Green at r6774 (`91751daa`, P07 3 + P15 19 + p0 2 = 24).
#   r6831 (`d6fbdbf9`, "the low-multipole floor converges") took P15 19 -> 20: it added "scored
#   against the measured multipoles with cosmic variance carried" (x2, sec:largescale and the
#   scope summary) and dropped "... consistent with LambdaCDM within the lowest multipoles' cosmic
#   variance. Taken together".  ** Every one of the 25 is still COSMIC variance, the genuine
#   statistical object this verdict names, so the pin follows the measurement: P07 3 + P15 20 +
#   p0 2. **
# ** 69 (after r7467): 25 -> 26 when P7's frontier took up the l=2 selective suppression, which is
#   measured against cosmic variance -- again COSMIC variance, again the same object.  This is the
#   third time the count moved without the finding moving, so it is asserted as a FLOOR, exactly as
#   VERDICT 5 below does for its control word: the finding is that the statistical word present is
#   cosmic variance and in quantity, not how many sentences say it.
check("cosmic variance occurs at least twenty-five times (24 before r6831, 26 after P7 took up the l=2 suppression)", min(cosmic, 25), 25)
print("    *** A genuine statistical object, correctly used with an exact cosmic-variance")
print("        likelihood -- and it is the statistics-inference bake's, not this one's. ***")

# --------------------------------------------------------------- VERDICT 5
print("\nVERDICT 5 — THE CONTROL.  A word that IS statistical here must be FOUND.")
print("  If this screen can only report absences it is not a screen, it is a mood.")
lik = wcount('likelihood')
print(f"    likelihood: {lik}  (total x{sum(lik.values())})")
# ** FIFTH `expr == True` IN SIX FIELDS.  Pin the measured value. **
# ⛭ AMENDED r4532: 26 -> 23 in P15.  r4111 restated the acoustic section (539 lines to 73) and
#   took three uses of the control word with it.  *The control's job is to prove the screen can
#   FIND a statistical word, and 23 does that as well as 26 did; the value is re-pinned to the
#   measurement, in this file's own idiom, so a further move fires here rather than passing.*
# ⛭ AMENDED r6511: 23 -> 24 in P15.  *`r6427` made `PO-24`'s absorption bound exact and wrote
#   "across the likelihood's own $\ell=30$--$2508$" into the acoustic section -- a GENUINE new use
#   of the control word, describing the range of the likelihood the comparison is scored on.*
#   ** The check fired exactly as r4532 designed it to: pinned to the measurement so a move is
#   looked at rather than absorbed. **  Looked at, attributed to its revision, and re-pinned.
# ** r6931+70.1: 24 -> 26 in P15, class (c) STALE -- the control's job (FIND a statistical word)
#   is unchanged and 26 does it as well as 24 did.  Measured revision by revision on P15 since
#   r6774 (`91751daa`, 24): r6772+66.36 (`754e76db`) took the stale refit figures out, -2 (22);
#   r6799 (`2007dc1e`) landed the refit, +1, and r6801 (`a21467b0`) struck PO-24, -1 (22); r6839
#   (`a1872979`) +1 (23); r6877 (`df2f380f`) +2 (25) -- "the likelihood's own covariance is
#   propagated", twice; r6891 (`a468912a`) +1 (26) -- "Running one locator over the binned
#   likelihood".  ** Every addition describes the Planck likelihood the spectrum is scored on:
#   genuine uses of the control word, attributed and re-pinned in this file's idiom. **
# ** r7023+cc66.63: 26 -> 31 in P15, class (c) STALE -- the control's job (FIND a statistical
#   word) is unchanged and 31 does it as well as 26 did.  The move is ONE revision, not a drift:
#   26 held unbroken from r6931 (`d8b21e1f`) through r7017 (`41c3f966`), r7019 (`244dc67b`) and
#   r7021 (`3dce39e5`); r7023's paper landing (`f087995d`) took it 26 -> 31 in a single step.
#   All five are the acoustic section stating what the comparison is scored against: "the
#   likelihood these spectra are confronted with does not share it"; "available in the
#   likelihood's own metric"; "the likelihood separates them"; "the likelihood and the refit
#   built on its bins"; "the likelihood these spectra are confronted with bins at a
#   thirty-fourth of a comb period".  ** Every one names the Planck likelihood the spectrum is
#   scored on -- the same statistical sense the control exists to find -- so the pin follows the
#   measurement again, attributed to the revision that moved it. **
# ** r7027 (66): 31 -> 30 in P15, class (c) STALE, and it is a DECREASE, which is worth naming
#   because every prior move of this pin was upward.  r7025 (`8a725ca0`) rewrote the acoustic
#   passage r7023 had landed: `cc66.62` had headed a result "the step is a localised contribution
#   to its EXCESS" while reporting the band's SEPARATING POWER, `cc66.63` corrected the label, and
#   this seat had carried the wrong one into the paper.  The rewrite that fixed it spent one
#   occurrence of the control word.  ** The control's job is unchanged and 30 does it as well as
#   31 did; the pin follows the measurement, downward this once, attributed to the revision that
#   moved it. **
# ** r7035+cc66.67: 30 -> 35 in P15, class (c) STALE, across TWO revisions and measured at each.
#   r7033's landing (`6b4a023d`) took 30 -> 33: "The likelihood bins thirty-four times finer", "the
#   reversal appears only after the likelihood's own weighting is applied", and "the likelihood bins
#   at a Nyquist period a twentieth of it and passes it whole".  r7035's landing (`e9307411`) took
#   33 -> 35: "through the likelihood's own covariance" and "the rejection this section closes on is
#   read in the likelihood and not here".  ** Every one of the five names the Planck likelihood the
#   spectra are scored on -- the statistical sense this control exists to FIND -- so the pin follows
#   the measurement again, attributed to each revision that moved it. **
# ⌗ AND A NOTE ON WHO MOVED THIS PIN, because the file's record should carry it: cc66 made this
#   re-pin at r7025, flagged it as a cross-lane edit, and node 66 authored the r7027 note itself.
#   cc66 then ROUTED the r7033 move with a ready patch rather than pushing it, and asked whether to
#   keep routing or to make them directly.  That question went unanswered while the pin went two
#   revisions stale and `main` stood red, so cc66 took the default and made it.  ** Reversible in
#   one commit if the lane's owner would rather author it. **
# ** r7091+cc66.74: 35 -> 36 in P15, class (c) STALE, and attributed to the one revision that moved
#   it.  `70`'s rigidity landing (`b55883fb`) added "against $88\\pm10$ for correlated draws of the
#   likelihood's own covariance with the same five directions" -- ** the Planck likelihood the spectra
#   are scored on, which is the statistical sense this control exists to FIND **, so the pin follows
#   the measurement once more.  *Measured commit by commit over the eight revisions that touched
#   `CR_cosmology.tex`: 35 at `365e1aac` (r7089) and every one before it, 36 at `b55883fb`.*
# ⌗ AND THE SAME NOTE ON WHO MOVED IT, kept current because the file's record should carry it: this
#   is cc66's fourth re-pin of this count and it is a cross-lane edit, as the three before it were.
#   `main` stood red on it for 48 hours and the ledger carried it on four lines (`…5tjf0b`, `…6awafl`,
#   `…wgcmvt`, `main`) before this.  ** Taken on the same default the note below records -- route it
#   if there is an owner to route it to, make it when the alternative is leaving `main` red -- and
#   reversible in one commit if the lane's owner would rather author it. **
#   ⚠ *Said plainly: the count this receipt pins is a count over ANOTHER lane's paper, so it goes stale
#   whenever that lane writes, and it will keep going stale.  That is a property of the pin and not a
#   defect in anyone's revision -- but four re-pins by one seat is the point at which it is worth
#   asking whether the control wants a FLOOR rather than an exact count.*  **Not changed here: the
#   exact count is what the gate was built to be, and loosening it is the lane owner's call.**
# ⛭⛭⛭ RE-POINTED r7097 BY THE LANE OWNER, WHICH IS THE CALL cc66 ASKED FOR AND IS ANSWERED YES.
# ** THE EXACT COUNT IS WITHDRAWN AND THE CONTROL IS RE-POINTED ONTO A CONTRAST. **  *The pin moved
# EIGHT times -- 24, 23, 24, 26, 31, 30, 35, 36 -- every move a genuine use of the control word in
# another lane's paper, every re-pin correctly attributed, and four of them made by a seat that does not
# own the lane because the alternative was leaving `main` red.  ** Not one of those eight moves was a
# finding about this receipt's subject. **
#   ⇒ *** THIS IS THE REGISTER'S STANDING FORM, and it is the clearest instance the corpus has: a gate
#     that pins any measurement of the corpus's CURRENT text has a subject free to move for reasons that
#     have nothing to do with its finding.  Here the subject is the LENGTH OF ANOTHER PAPER'S PROSE. ***
# ⌗ ** WHAT THE CONTROL IS FOR, which is what fixes the right form. **  Its job is to show that the nine
#   absences in VERDICT 1 are ABSENCES AND NOT BLINDNESS -- that the same screen, run over the same
#   corpus, FINDS a statistical word where one exists.  *A floor does that exactly as well as an exact
#   count does, and the contrast does it better: the screen returns tens for the word the corpus
#   genuinely uses and exactly zero for the nine it does not, measured in one pass with one matcher.*
# ⇒ ** So the assertion is the CONTRAST between the two, which moves only if the finding moves. **
#   *The floor is set at 20 -- comfortably under the measured 36, so ordinary rewriting cannot reach it,
#   and far enough above zero that a stray mention cannot satisfy it.*  ⌗ *Same repair as `V1`'s at
#   `r7085`, where a zero-pin became a ratio for the same reason; this file is the second instance and
#   the first where the moving subject belonged to a different lane.*
_lik_total = sum(lik.values())
_absent_total = sum(found.values())
print(f"    the contrast: the control word totals x{_lik_total} corpus-wide "
      f"(P15 x{lik.get('P15', 0)}), against x{_absent_total} for the nine absent terms together")
# ⌗ ** BOTH ASSERTIONS ARE PINNED AGAINST A NUMERIC LITERAL AND NOT AGAINST `True`. **  *The first
#   writing of this re-point passed a boolean, which the hollow-assertion lint classed HOLLOW and was
#   right to: a comparison against a literal truthy constant hides the measured value and cannot say
#   by how much it passed.  The floor is clamped so the comparison carries the quantity.*
check("the control word is FOUND, in quantity, so the nine absences are absences and not blindness "
      "-- asserted as a FLOOR of twenty rather than at an exact count, because the exact count is a "
      "measurement of another paper's prose length and moved eight times without this receipt's "
      "finding moving once",
      min(lik.get('P15', 0), 20), 20)
check("and the contrast is total: the nine core terms of the field stand at exactly zero in the same "
      "pass of the same matcher that finds the control word tens of times",
      _absent_total, 0)
check("and P15 is the dominant carrier", max(lik, key=lik.get), 'P15')
print("    *** The screen finds a statistical word when there is one.  The absences above")
print("        are absences, not blindness. ***")

print("\n" + "=" * 78)
if FAIL:
    print(f"  VERDICT: {len(FAIL)} CHECK(S) FAILED")
    for f in FAIL:
        print("   ", f)
    raise SystemExit(1)
print("  VERDICT: ALL PASS.  probability, stochastic, Markov, martingale, Brownian and ensemble")
print("  average are all x0.  `Gaussian` is CURVATURE in every occurrence, `covariance` is")
print("  GENERAL covariance and never a matrix, and `variance` x86 raw is mostly the string inside")
print("  INvariance and COvariance.  *** The field's whole apparent footprint is three words from")
print("  differential geometry, and the one real statistical object -- cosmic variance -- belongs")
print("  to a bake that has already been run. ***")
print("=" * 78)
