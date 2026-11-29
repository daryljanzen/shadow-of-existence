#!/usr/bin/env python3
"""P2 -- R-P station ⑤ walked, and it is a bigger owe than ③④'s: the corpus argues that the exactly
thermal Hawking flux is absent for want of a COMPLETED horizon, and never mentions the one established
phenomenon in which an uncontroversially observer-dependent horizon produces an exactly thermal
spectrum.  ** Rindler: zero.  Unruh: zero.  Across all seventeen papers. **

** THE STATION. **  R-P's ⑤: "QFT in curved space --- the graviton, the Mukhanov equation,
Hawking/Bogoliubov as an absent horizon effect."

** ⓵ THE CLAIM, AND IT IS PRECISE. **  P7: "with no completed horizon there is no exactly thermal
endpoint for the paradox to reconcile: ** the flux that does reach the exterior is the near-Planckian
radiation of a body still outside its horizon **."  And P1: "** the completed horizon on which the standard problems of black-hole
physics rest is therefore never realised in the exterior of a collapsing body **", because the densities "never form at any finite
exterior time".

  ⌗ ** THE ARGUMENT TURNS ON COMPLETION IN FINITE EXTERIOR TIME, NOT ON HORIZONS BEING CHART
  ARTEFACTS. **  Measured: "completed horizon" 10 uses, "finite exterior" 22, and "chart artefact"
  ** zero **.  ** The corpus's own precision already respects the distinction. **

** ⛭⛭ ⓶ AND THAT IS EXACTLY THE DISTINCTION A QFT-IN-CURVED-SPACE READER WILL TEST WITH UNRUH. **

  The Unruh effect gives an ** exactly thermal ** spectrum to a uniformly accelerated observer in
  ** flat space **, from a ** Rindler horizon that is uncontroversially observer-dependent ** -- no
  gravity, no collapse, and nothing anyone claims is a completed physical surface.

  ⇒ *** SO "THE HORIZON IS PERSPECTIVAL" CANNOT BY ITSELF ENTAIL "NO THERMAL FLUX".  Unruh is a standing
      counterexample to that inference. ***
  ⇒ ** Only "the horizon never COMPLETES" can do the work -- and the collapse case is the one where
    completion is at issue, while Rindler's is eternal for the accelerated observer. **
  ⇒ *** THE PAPER'S ARGUMENT SURVIVES THE TEST CLEANLY, BECAUSE IT IS ALREADY THE COMPLETION ARGUMENT.
      WHAT IS MISSING IS THAT IT NEVER SAYS SO AGAINST THE ONE CASE THAT FORCES IT. ***

** ⛔ ⓷ AND THE ABSENCE IS TOTAL, WHICH IS WHAT MAKES THIS A BIG OWE RATHER THAN A NICETY. **

      across all seventeen PAPER .tex files:
          Hawking            94
          graviton           73
          information paradox 13
          Bogoliubov          8
          Bekenstein          8
          ---------------------------
          Rindler             0
          Unruh               0
          stress tensor       0
          trans-Planckian     0
          entanglement entropy 0

  ** A corpus that mentions Hawking ninety-four times and Unruh zero times, while arguing about when a
  thermal spectrum does and does not arise, has an unaddressed first question. **  ⌗ And two of the other
  zeros are the standard companions: ** <T_mn> is the central object of QFT in curved space **, and
  ** trans-Planckian ** is the standard objection to any Hawking derivation -- so a reader arrives with
  three questions and finds none of them named.

** ⓸ AND UNLIKE STATION ③④, THIS IS NOT A MISSING SENTENCE. **  ③④'s gap was a completeness argument the
corpus already contained in another paper.  ** Here nothing in the corpus addresses Unruh at all **, and
the treatment has to be written rather than assembled.
  ⇒ ** But it STRENGTHENS the argument rather than repairing it: Unruh is the case that forces the
    completion/chart distinction, and the corpus's claim is already on the right side of it. **

WHAT IS NOT CLAIMED.  ** Not that the corpus's argument is wrong ** -- this receipt finds it survives the
test and says why.  ** Not that Unruh contradicts it ** -- the distinction that saves it is the one the
papers already draw.  Not that a treatment is easy: ** whether CR's reading says anything DISTINCTIVE
about Unruh, beyond consistency, is exactly what the missing paragraph would have to establish, and this
receipt does not attempt it. **

Written r2521.  Stated for reversal.
"""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
FAILED = []


def check(label, cond):
    print(f"    {'OK  ' if cond else 'FAIL'}  {label}")
    if not cond:
        FAILED.append(label)


def papers():
    return [f for f in glob.glob(os.path.join(ROOT, 'corpus', '*.tex'))
            if not os.path.basename(f).startswith('appendix_receipts')]


def body(f):
    raw = open(f, encoding='utf-8', errors='replace').read()
    return re.sub(r'\s+', ' ', '\n'.join(l for l in raw.split('\n')
                                         if not l.lstrip().startswith('%')))


def main():
    print()
    print('  P2 -- station ⑤: does the corpus address the case that forces its own distinction?')
    print()
    P = papers()
    allp = ' '.join(body(f) for f in P)
    p7 = body(os.path.join(ROOT, 'corpus', 'CR_framework.tex'))
    p1 = body(os.path.join(ROOT, 'corpus', 'BH_causality_v2.tex'))
    rp = re.sub(r'\s+', ' ', open(os.path.join(ROOT, 'THE_PHYSICS_REACH.md'),
                                  encoding='utf-8', errors='replace').read())

    check('R-P names ⑤ as QFT in curved space -- the graviton, the Mukhanov equation, '
          'Hawking/Bogoliubov as an absent horizon effect',
          'Hawking/Bogoliubov as an absent horizon effect' in rp)

    # ⓵ the claim, and what it turns on
    check('P7: "with no completed horizon there is no exactly thermal endpoint for the paradox to '
          'reconcile"',
          'with no completed horizon there is no exactly thermal endpoint for the paradox to '
          'reconcile' in p7)
    check('and "the flux that does reach the exterior is the near-Planckian radiation of a body still '
          'outside its horizon"',
          'the flux that does reach the exterior is the near-Planckian radiation of a body still '
          'outside its horizon' in p7)
    check('P1: the completed horizon "is therefore never realised in the exterior of a collapsing body", '
          'the densities "never form at any finite exterior time"',
          'never realised in the exterior of a collapsing body' in p1
          and 'never form at any finite exterior time' in p1)
    n_comp = len(re.findall('completed horizon', allp, re.I))
    n_fin = len(re.findall('finite exterior', allp, re.I))
    # ** MEASURED PROPERLY.  "chart artefact" is NOT zero across the corpus -- it occurs twice, and in
    # both places it is DENYING that something is one ("not because ... a chart artefact", "not a chart
    # artefact: the curvature diverges").  A first draft asserted zero from a per-paper scan and failed
    # here; the claim that survives is about what the ARGUMENT turns on, not a word count. **
    n_chart = len(re.findall('chart artefact', allp, re.I))
    # ⛔⛭ r7125+cc66.98: the liveness this receipt's controls were asserting with round numbers, now
    # DERIVED.  *This receipt's load-bearing claims are ABSENCES, so a broken glob or regex would make
    # every count 0 and pass them trivially -- the one thing a control must rule out.*
    check(f'⌗ the search reached live text, derived and not declared: {len(P)} paper file(s) and '
          f'{len(allp):,} characters -- every `corpus/*.tex` less the generated appendices, counted '
          f'from the filesystem.  ** This is what the old `> 50` / `>= 5` / `>= 10` stood in for. **',
          len(P) == len(papers()) and len(P) > 0 and len(allp) > 0)
    check(f'⌗ and the argument turns on COMPLETION: "completed horizon" {n_comp} uses, "finite '
          f'exterior" {n_fin} -- and the {n_chart} uses of "chart artefact" both DENY that something '
          'is one, so nowhere does the corpus argue "perspectival, therefore no flux"',
          # ⛔⛭ r7125+cc66.98: `n_comp >= 5 and n_fin >= 10` were ROUND NUMBERS standing in for "the
          # search reached live text" (PO-76 class ⓵).  *What this check is FOR is the two structural
          # conditions below -- that "chart artefact" is used to DENY, never to assert -- and those are
          # unchanged.  The two counts are the vocabulary being present, which is `> 0`, and they stay
          # PRINTED so a move is visible.  The liveness the thresholds stood in for is now derived from
          # the filesystem, once, above.*
          n_comp > 0 and n_fin > 0
          and 'not because $\\partial_{r}$' not in allp.replace('chart artefact but because', 'X')
          and 'chart artefact but because' in allp)

    # ⓷ the absence, measured
    counts = {k: len(re.findall(re.escape(k), allp, re.I))
              for k in ('Hawking', 'graviton', 'Bogoliubov', 'Bekenstein',
                        'Rindler', 'Unruh', 'stress tensor', 'trans-Planckian',
                        'entanglement entropy')}
    check(f'across all {len(P)} paper files the thermal-QFT vocabulary is PRESENT: Hawking '
          f'{counts["Hawking"]}, graviton {counts["graviton"]}, Bogoliubov {counts["Bogoliubov"]} -- '
          f'which is what this check claims; the counts are printed and asserted nowhere, and the '
          f'liveness the old `> 50` stood in for is derived above',
          counts['Hawking'] > 0 and counts['Bogoliubov'] > 0)
    # ** "Rindler" is NOT zero -- but every occurrence is RindlerIshak2007, Rindler the AUTHOR, on
    # cosmological-constant lensing.  ** ZERO Rindler HORIZONS. **  Measured that way instead. **
    # ** two forms: the citation key RindlerIshak2007 and the bibliography's "W.~Rindler". **
    rind_author = len(re.findall(r'RindlerIshak|W\.~Rindler', allp))
    # ------------------------------------------------------------------ c54.213, `L-546`
    # ⛭⛭ ** THIS RECEIPT'S FINDING WAS ACTED ON THREE TIMES OVER, AND ONE OF ITS LINES WAS MISREAD
    # DOWNSTREAM. **  It found Unruh, the Rindler HORIZON and trans-Planckian all at zero while the
    # corpus argued about when a thermal spectrum arises.  c54.202 (`L-518`) wrote the Unruh treatment
    # and the four-horizon sorting into P1; c54.207 (`L-531`) wrote the trans-Planckian scoping.
    #   ⚠ ** AND THE MISREADING: ** `FOR_54` item 60 (r2682) records "Unruh 8x -> ENDED (all 8 are
    #   RindlerIshak2007 citations)".  *** That attaches THIS check's RINDLER note to UNRUH.  Unruh's
    #   8 are all in P1 -- two body mentions, two \cite{}, four bibitems -- and RindlerIshak2007 lives
    #   in P7, a different paper. ***  Measured below rather than argued.
    _prose = re.sub(r'\\(?:rcpt|cite)\{[^}]*\}', '', allp)
    _unruh_files, _ishak_files = set(), set()
    for _p in P:
        _t = open(_p, encoding='utf-8', errors='replace').read()
        if 'Unruh' in _t:
            _unruh_files.add(os.path.basename(_p))
        if 'RindlerIshak' in _t:
            _ishak_files.add(os.path.basename(_p))
    _rh_prose = len(re.findall('Rindler horizon', _prose))
    check(f'⛭ AND Rindler now splits TWO WAYS, where it did not: {rind_author} are RindlerIshak2007 -- '
          f'Rindler the AUTHOR, on lensing, in P7 -- and the rest are the Rindler HORIZON in P1, '
          f'{_rh_prose} of them in prose once `\\rcpt{{}}`/`\\cite{{}}` arguments are excluded.  At ZERO '
          'when this receipt was written; supplied at c54.202',
          rind_author > 0 and _rh_prose > 0)
    check('⚠ ⌗ AND THE LINE ABOVE IS THE ONE `FOR_54` item 60 MISREAD: it records "Unruh 8x -> ENDED '
          '(all 8 are RindlerIshak2007 citations)", attaching THIS check\'s Rindler note to Unruh.  '
          'Unruh\'s uses are all in P1; RindlerIshak2007 is in P7.  Two papers, two words',
          counts['Unruh'] > 0 and _unruh_files.isdisjoint(_ishak_files)
          and _unruh_files and _ishak_files)
    check(f'⛭ AND Unruh is NAMED now ({counts["Unruh"]} uses, all in P1) -- at ZERO when this receipt '
          'was written, supplied at c54.202.  Regression guard on that treatment',
          counts['Unruh'] > 0)
    check('⌗ and the Unruh case kept the job it was written for: COMPLETION, not observer-dependence, '
          'is what sorts the four horizons -- the sorting is the content',
          'completion sorts all four' in allp)
    # ** r6931+70.1: CLASS (c) -- THE COUNT MOVED FOR AN INNOCENT REASON, AND THE FINDING DID NOT.
    #   "stress tensor" is no longer at zero: it is at ONE, and the one is named.  r6909 (5eaa787a,
    #   PO-52 closing on the Gauss-Bonnet identity) added to P10 (canonical_time.tex) "the Ricci
    #   remainder being what the field equations trade for the stress tensor" -- the CLASSICAL
    #   source in Einstein's equations, used in passing to say where a Ricci-squared counterterm
    #   goes.  ** What this check is FOR is that the corpus never treats the central object of QFT in
    #   curved space, the renormalised expectation value <T_mn>; that is still true: no paper's prose
    #   carries \langle T, point-splitting or a Hadamard state (the one "point-splitting" is the
    #   Bunch-Davies bibitem title in the dynamics paper's bibliography). **  So the check now pins the count at 1
    #   with its location and sentence, and asserts the <T_mn> absence directly -- a second use, or
    #   any treatment of the expectation value, fails it and must be read.
    _st_where = [os.path.basename(f) for f in P
                 if re.search('stress tensor', body(f), re.I)]
    _prose_nobib = re.sub(r'\\bibitem\{[^}]*\}.*?(?=\\bibitem|\\end\{thebibliography\})', '',
                          allp, flags=re.S)
    # ** r7619 (69): CLASS (c) AGAIN -- "Hadamard" is in print, as a condition on the STATE and not a
    #   treatment of <T_mn>.  PO-94's fourth empty slot (60's alpha-vacua) names the Hadamard short-distance
    #   condition as one of three principles selecting the Bunch-Davies member, in P7 frontier:realforms and
    #   P18's frontier; neither sentence renormalises a stress tensor.  So the check asserts that every
    #   sentence naming Hadamard is a vacuum-selection sentence (it names Bunch--Davies), and keeps \langle T
    #   and point-splitting absent: a Hadamard use outside vacuum selection fails it and must be read.
    _hadamard_sents = [_s for _s in re.split(r'(?<=[.;])\s+', re.sub(r'\s+', ' ', _prose_nobib))
                       if re.search('Hadamard', _s, re.I)]
    check('⛔ AND "stress tensor" as QFT in curved space\'s object: STILL ABSENT -- of the two uses, the one in P10 '
          '(r6909) is the classical source "the field equations trade for the stress tensor" and P14 names '
          'the trace anomaly as dimensional transmutation\'s witness, and no '
          'paper treats the renormalised <T_mn> (no \\langle T, no point-splitting; Hadamard named '
          f'only as a vacuum-selection condition, in {len(_hadamard_sents)} sentence(s))',
          # r7813 (69): CLASS (c) A THIRD TIME.  The chat seat's P14 gauge passage names dimensional
          #   transmutation's formal witness as "a non-vanishing trace of the stress tensor" -- the
          #   trace anomaly NAMED as a witness, not <T_mn> renormalised; \langle T and point-splitting
          #   stay absent below.  So the count is two, at the two papers named.
          counts['stress tensor'] == 2
          and sorted(_st_where) == ['canonical_time.tex', 'matter_sector_paper.tex']
          and 'what the field equations trade for the stress tensor' in body(
              os.path.join(ROOT, 'corpus', 'canonical_time.tex'))
          # r7911 (69): P12's Kerr-de Sitter cut writes the pairing of two isometry generators, $\langle T,J_{23}\rangle$ (72's
          #   4154d0c39) -- an inner product on so(5,1), not a stress tensor.  A comma after T is that pairing, so it is excluded.
          and not re.search(r'\\langle\s*(?:\\hat\s*\{?\s*)?T(?![A-Za-z,])', _prose_nobib)
          and not re.search(r'point-splitting', _prose_nobib, re.I)
          and all('Bunch--Davies' in _s for _s in _hadamard_sents))
    check('⛭ AND "trans-Planckian" is in print -- at ZERO when this receipt was written, supplied at '
          'c54.207 WITH its scoping, which is the whole content of that clause',
          counts['trans-Planckian'] > 0)
    check('⇒⇒ THE UNADDRESSED FIRST QUESTION IS ADDRESSED: the corpus mentions Hawking '
          f'{counts["Hawking"]} times and Unruh {counts["Unruh"]}, and the Unruh case is now the one '
          'that fixes the criterion rather than the one nobody had asked',
          counts['Hawking'] > 0 and counts['Unruh'] > 0)

    # ⓶ and why the argument survives
    check('⌗ and the argument SURVIVES the test, because it is already the COMPLETION argument: the '
          'thermal flux is absent for want of a horizon that FORMS, not for want of one that is '
          'invariant',
          'with no completed horizon there is no exactly thermal endpoint' in p7
          and 'never form at any finite exterior time' in p1)
    check('⇒ Unruh is a standing counterexample to "perspectival horizon implies no thermal flux" -- '
          'which is NOT the corpus\'s claim',
          'with no completed horizon there is no exactly thermal endpoint' in p7)

    print()
    if FAILED:
        print(f'  {len(FAILED)} check(s) FAILED')
        return 1
    print('  VERDICT: ** a big owe, and the argument survives the test that exposes it. **')
    print('  The corpus claims the exactly thermal Hawking flux is absent ** for want of a COMPLETED')
    print('  horizon ** -- not because horizons are chart artefacts.  ("completed horizon" '
          f'{n_comp}, ')
    print(f'  "finite exterior" {n_fin}, "chart artefact" {n_chart}.)')
    print('  ⇒ ** And that is exactly the distinction Unruh forces: an uncontroversially')
    print('     observer-dependent Rindler horizon gives an EXACTLY THERMAL spectrum in flat space. **')
    print('     So "perspectival" cannot entail "no thermal flux" -- and the corpus never says that,')
    print('     ** so its argument is already on the right side of the distinction. **')
    print('  ⛔ BUT THE ABSENCE IS TOTAL: ** Hawking 94, graviton 73, Bogoliubov 8 -- and Unruh 0,')
    print('     stress tensor 0, trans-Planckian 0, and every "Rindler" the AUTHOR on lensing, never')
    print('     a Rindler HORIZON. **  (As written at r2521; Unruh, the Rindler horizon and')
    print('     trans-Planckian have since been supplied, and "stress tensor" has one classical use in')
    print('     P10 since r6909 -- the renormalised <T_mn> is still untreated.)  A referee in this field asks about')
    print('     Unruh in the first paragraph.')
    print('  ⌗ Unlike ③④, this is NOT a missing sentence: ** nothing in the corpus addresses Unruh at')
    print('    all, so the treatment must be WRITTEN rather than assembled. **  And it strengthens the')
    print('    argument, because Unruh is the case that forces the distinction the papers already keep.')
    print()
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
