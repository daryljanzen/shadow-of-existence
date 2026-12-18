#!/usr/bin/env python3
r"""B1 -- `L-247`, `PO-14`: THE BUILD THE ROW ASKS FOR WAS DONE AT r2419, AND P14's "NOT BUILT"
SENTENCE WAS FALSE WHEN IT WAS WRITTEN.

** `PO-14` IN THE REGISTER: ** *"THE UNBUILT CHIRAL MEMBER ... **Build it.** ⇒ THE STEP (1, THE
BUILD): extend P11's polarised Gowdy--de Sitter leaf to the unpolarised case -- two propagating
modes, coupled nonlinearly."*  `THE_FRONTIER` prices it at **5 turns, flagged ⚠**, the only flagged
item of the three.

  ⇒ *** P11 `sec:unpolarized` DOES EXACTLY THAT, AND HAS SINCE r2419. ***

** ⛔ AND THE PAPER-LEVEL CLAIM IS NOT MERELY STALE. **  P14 says the unpolarised member *"is named
in the companion development and not built."*  That sentence was written at r3006b.
`sec:unpolarized` entered `dynamics_paper.tex` at r2419.
  ⇒ ** 587 revisions apart -- 825 commits, counted below rather than inferred -- and the built
    section was in the tree at the moment the sentence denying it was written. **  *Both files are read at both SHAs below rather than argued about.*

** ⌗ WHAT THIS DOES NOT DO: strike the row. **  *`PO-14`'s substance survives and is re-specified by
`L-246` -- what is unbuilt is the MATTER SECTOR on the chiral cut, not the cut.*

Run:  python3 receipts/L247_the_build_already_stands/B1_...py

Written r3099 (`L-247`).  Stated for reversal.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
BUILD_SHA = 'c01f56c5bb061ae30483f2a1aeacd435c509a1f2'   # r2419
CLAIM_SHA = 'd929d6bf183de511f39f3ba534b374add98ac5c4'   # r3006b
fails = []


def check(msg, ok):
    print(f"    {'OK  ' if ok else 'FAIL'}  {msg}")
    if not ok:
        fails.append(msg)


def at(sha, path):
    r = subprocess.run(['git', 'show', f'{sha}:{path}'], cwd=ROOT,
                       capture_output=True, text=True)
    return r.stdout


print(__doc__)
print('=' * 78)
print('PART 1 -- WHAT THE ROW ASKS FOR, IN THE REGISTER\'S OWN WORDS')
print('=' * 78)
# ⛭⛭ ** THE PIN IS TO THE COMMIT THE ROW STOOD AT, NOT TO THE LIVE FILE -- AND THIS RECEIPT
# ** BROKE ITS OWN PIN ONCE BEFORE IT WAS WRITTEN THIS WAY. **  The finding below caused the row
# ** to be re-specified in the same revision, which moved the wording the check was quoting.
#   ⇒ *** THE PIN BROKE BECAUSE THE ARGUMENT WON.  So the historical wording is read at a SHA and
#       the current state is asserted separately -- the corpus's standing repair for this class. ***
PRE_SHA = 'c7c0fe2c3e4f94839312333254e9075198bb6164'    # origin/main before this revision's re-specification
reg_pre = at(PRE_SHA, 'THE_REGISTER.md')
fro_pre = at(PRE_SHA, 'THE_FRONTIER.md')
check('⓵ `THE_REGISTER` carried PO-14 as THE UNBUILT CHIRAL MEMBER at ' + PRE_SHA[:12],
      'THE UNBUILT CHIRAL MEMBER' in reg_pre)
check('⓵ᵇ and specified the step as extending the polarised leaf to the unpolarised case',
      'unpolarised' in reg_pre and 'two propagating modes' in reg_pre)
check('⓵ᶜ `THE_FRONTIER` priced it there as a BUILD at 5 turns, flagged -- the only flagged item '
      'of the three', 'PO-14' in fro_pre and 'BUILD' in fro_pre and '5 ⚠' in fro_pre)
# ** and the CURRENT state, asserted against the live files rather than assumed from the above **
reg = open(os.path.join(ROOT, 'THE_REGISTER.md'), encoding='utf-8', errors='replace').read()


def _row(text, rid):
    return next((l for l in text.split('\n') if l.startswith('|') and f'**{rid}**' in l[:30]), '')


fro = open(os.path.join(ROOT, 'THE_FRONTIER.md'), encoding='utf-8', errors='replace').read()
# ** r3101: the pins below tested for ONE disposition of the finding (re-specify `PO-14` in place).
#    The main line took the other, and it is the one the row's own text forces: `PO-14`'s stated
#    closure condition is "the unpolarised Gowdy--de Sitter cut, constructed as P11 constructs the
#    polarised one", and that WAS met at r2419 -- so the row STRIKES, with the r2419 provenance
#    recorded on it, and the Dirac-sector remainder becomes the successor row `PO-21`.  The pins
#    now test the SUBSTANCE (the finding landed, and no live row prices an already-standing build)
#    rather than which of the two dispositions carried it. **
check('⓵ᵈ ⛭ and the finding LANDED on the live register -- the r2419 provenance recorded on the row '
      'and the Dirac sector carried as the successor, not merely reported here',
      # r7349+70: scoped to the two ROWS the claim names (a locus-scoped conjunction: no single span
      #   carries it, since the provenance is on the struck PO-14 row and the successor is PO-21).
      'AND THE CONDITION WAS MET AT r2419, 587 REVISIONS BEFORE THE ROW WAS READ' in _row(reg, 'PO-14')
      and 'That sentence was FALSE WHEN WRITTEN, not stale.' in _row(reg, 'PO-14')
      and 'has built the unpolarised cut since r2419 (`PO-14`, struck)' in _row(reg, 'PO-21')
      and 'What is missing is the Dirac sector ON it.' in _row(reg, 'PO-21'))
check('⓵ᵉ and no live frontier row prices an already-standing build at 5 turns',
      'PO-14' not in fro or '5 ⚠' not in fro)

print()
print('=' * 78)
print('PART 2 -- WHAT P11 ALREADY CARRIES, READ OUT OF THE PAPER')
print('=' * 78)
p11 = open(os.path.join(ROOT, 'corpus', 'dynamics_paper.tex'), encoding='utf-8',
           errors='replace').read()
MARKS = [
    (r'\label{sec:unpolarized}', 'a section labelled sec:unpolarized'),
    (r'which we now build---restoring the second polarization as the off-diagonal $\omega$ of the torus block',
     'which restores the second polarisation'),
    ('The two polarizations are then shown to be a wave map into the hyperbolic plane',
     'and identifies the two polarisations as a wave map'),
    ('Gaussian curvature $-1$', 'into a target of Gaussian curvature -1'),
    ('determinant $-1$', 'with the exchanging map reversing orientation'),
    (r'so it lies in the component of $\mathrm{Isom}(\mathbb{H}^2)$ that the identity component does not reach',
     'so it lies outside the identity component'),
    # ⛔⛭ AMENDED r4524: P11 sets the twist as a DISPLAY with spacing macros --
    #    `c \;=\; R\,e^{2P}\,Q_t \;=\; \text{const}` at `eq:twist` -- and this needle was the
    #    unspaced inline form.  *Sixth typesetting break of this run; the physics is identical.*
    (r'c \;=\; R\,e^{2P}\,Q_t \;=\; \text{const}', 'and the twist c = R e^{2P} Q_t of the homogeneous reduction (eq:twist)'),
    (r'\label{eq:helicity}', 'and the handedness invariant, the enclosed area of the polarization loop (eq:helicity)'),
    (r'the parity $Q\mapsto-Q$ reverses it', 'which the parity reverses'),
]
for needle, what in MARKS:
    check(f'⓶ P11 {what}', needle in p11)

print()
print('=' * 78)
print('PART 3 -- ⛔ THE TWO SHAs, AND THE ORDER THEY FALL IN')
print('=' * 78)
p11_build = at(BUILD_SHA, 'corpus/dynamics_paper.tex')
p11_claim = at(CLAIM_SHA, 'corpus/dynamics_paper.tex')
p14_claim = at(CLAIM_SHA, 'corpus/matter_sector_paper.tex')
print(f'    {BUILD_SHA[:12]}  r2419    P11 sec:unpolarized ADDED')
print(f'    {CLAIM_SHA[:12]}  r3006b   P14 "named ... and not built" WRITTEN')
check('⓷ the built section is present at the build commit', r'\label{sec:unpolarized}' in p11_build)
check('⓷ᵇ ⛔ and STILL present in the very tree where P14 wrote "not built"',
      r'\label{sec:unpolarized}' in p11_claim)
check('⓷ᶜ and P14 does carry that sentence at that commit',
      'named in the companion development and not' in p14_claim.replace('\n', ' '))
# ** the ancestry, checked rather than inferred from revision numbers in commit subjects **
anc = subprocess.run(['git', 'merge-base', '--is-ancestor', BUILD_SHA, CLAIM_SHA],
                     cwd=ROOT, capture_output=True)
check('⓷ᵈ and the build commit is an ANCESTOR of the claim commit -- so the ordering is the '
      'repository\'s, not a reading of revision numbers', anc.returncode == 0)
n = subprocess.run(['git', 'rev-list', '--count', f'{BUILD_SHA}..{CLAIM_SHA}'],
                   cwd=ROOT, capture_output=True, text=True).stdout.strip()
print(f'    commits between them: {n}')

print()
print('=' * 78)
print('PART 4 -- WHAT IS ACTUALLY UNBUILT, WHICH IS NOT THE CUT')
print('=' * 78)
for s in [
    '· P11 builds the CHIRAL GEOMETRY.                                       ✔ r2419',
    '· P14 puts a Dirac spinor on the ACHIRAL geometry -> four classes.      ✔',
    '· C50 and C51 put a Dirac spinor on the two-polarization member.       ✔',
    '',
    '⇒ ** So the row is right about what matters and wrong about what is missing. **  `L-246`',
    '  shows the chiral cut is the ONLY place the fifth class could come from, which is why the',
    '  re-specification strengthens the item rather than dissolving it.',
    '',
    '⌗ ** AND P11 SPLITS THE BUILD IN TWO: ** the homogeneous members are polarized, so its',
    '  receipt for them says handedness needs z-dependence, and the propagating member that',
    '  carries the handedness is built by P11_propagating_chiral_member.',
]:
    print('  ' + s)
rc = open(os.path.join(ROOT, 'receipts', 'P11_dynamics_paper',
                       'P11_unpolarized_gowdy_cut.py'), encoding='utf-8', errors='replace').read()
check('⓸ P11\'s homogeneous receipt says the homogeneous members are polarized and that handedness '
      'needs z-dependence', 'EVERY HOMOGENEOUS MEMBER IS POLARIZED' in rc and 'handedness needs $z$-dependence' in rc)
check('⓸ᵇ and the propagating member is built by its own receipt',
      os.path.exists(os.path.join(ROOT, 'receipts', 'P11_dynamics_paper',
                                  'P11_propagating_chiral_member.py')))

print()
print('=' * 78)
if fails:
    print(f'  {len(fails)} check(s) FAILED')
    for m in fails:
        print(f'    - {m}')
    sys.exit(1)
print('  ⇒ ** ALL CHECKS PASS. **')
print('  ⌷ *** The register\'s own warning, at the head of the file this row is filed in: "for')
print('      eighty revisions the answer to \'has this been done?\' was usually YES, and the')
print('      register did not know it.  Look before declaring a build."  This is that once more,')
print('      and the 5-turn ⚠ estimate was an estimate to build something already standing. ***')
print()
