#!/usr/bin/env python3
"""make_receipt_appendix.py -- generate 'Appendix R -- Computational Receipts' from receipts/INDEX.md.
Single source of truth: the paper's appendix can never drift from the ledger, because it is regenerated.
Usage:  python3 make_receipt_appendix.py <PAPER|corpus> <out.tex>
  <PAPER> e.g. P1 -> that paper's rows, PLUS any receipt that paper's .tex actually cites with
          \rcpt{} but which is registered to another paper (marked 'borrowed from Pn').
  corpus  -> every row, deduplicated by stem (the book appendix).
  Cross-paper support added r1620: before it, a \rcpt{} marker naming another paper's receipt
  had no label in a standalone build, and the only fixes available were a hand-added appendix
  entry (which drifts from the ledger and is destroyed by the next regeneration -- this happened
  at r1612) or a duplicate ledger row (which multiply-defines the label in the book build).
  Both were workarounds for this gap; the ledger stays the single source of truth instead.
Each row -> a labelled \\item[...]{rcpt:<stem>} so \\rcpt{<stem>} in the body links to it."""
import sys, re, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import index_rows        # ** c54.222: the row filter lives ONCE now.  See its head. **
def parse_index(path):
    """The INDEX carries TWO row formats and this reads both.
       (a) | paper | label | claim | path | status | computes | bound | origin |
       (b) | `stem` | paper §label -- claim | detail | path | status | computes | bound | origin |
    Format (b) -- twenty rows, the storyboard bake -- was INVISIBLE to every reader of this
    file until r2376+c54.36, because the filter was ln.startswith('| P') and (b) opens with a
    backtick.  Those receipts were registered, on disk, and absent from every appendix."""
    # ** r2533+c54.203: SAME CASE-SENSITIVITY HOLE AS check_receipts, in the generator. **  The
    # ** filter was `ln.startswith('| P')` and the geometric core paper is written `p0` in
    # ** LOWERCASE, so all nine of its INDEX rows were dropped from every appendix.  The comment
    # ** twenty lines above records this filter causing exactly this class of loss once before
    # ** (r2376+c54.36, the '| `stem`' format) -- and the fix then did not cover the case. **
    #
    # ** \u26ed\u26ed c54.222, AND IT IS THE SAME FILTER A THIRD TIME. **  The paper column also holds an
    # ** EM-DASH for a receipt supporting no paper, and those twenty rows were dropped here too.
    # ** The predicate is gone rather than patched again -- `corpus/index_rows.py` holds it once. **
    #
    # ** \u26d4 AND A GENERATOR-SPECIFIC HALF: THIS FILE EMITTED A ROW'S STATUS CELL AS THE VERDICT AND
    # ** NEVER LOOKED FOR THE FILE. **  Two rows carrying `\u2714\u2714` and `run rNNNN, rc=0` named a `.py`
    # ** that has never existed in any commit, and both were printed into P3's, P7's and the corpus
    # ** appendix marked `[OK]`.  *** A generated appendix inherits the ledger's errors and dresses
    # ** them as verification. ***  Unresolvable rows are now REFUSED here, loudly, as well as being
    # ** failed by `check_receipts`: a generator that can print a false `[OK]` is a second mouth. **
    rows=[]
    _root=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(path)),'..'))
    _missing=[]
    for r in index_rows.rows(index=path, resolve_paths=True, root=_root):
        cells=r.cells
        if len(cells) < 6: continue
        if r.paper.startswith('`'):                    # format (b): cell 0 is the stem
            head = cells[1]
            m = re.match(r'\s*(p0|P\d+)\b[\s]*(.*)', head)
            paper = m.group(1) if m else ''
            label = (m.group(2) if m else head).lstrip(' \u00a7').strip()
            claim, rcpt, status, computes = head, cells[3], cells[4], cells[5]
        else:
            paper,label,claim,rcpt,status,computes = cells[0],cells[1],cells[2],cells[3],cells[4],cells[5]
        bound = cells[6] if len(cells)>6 else ''
        stem = r.stem
        if r.runnable and not r.paths:
            _missing.append((r.lineno, r.token)); continue
        _pth=r.token
        if _pth.startswith('receipts/'): _pth=_pth[len('receipts/'):]
        rows.append(dict(paper=paper,label=label,claim=claim,stem=stem,status=status,computes=computes,bound=bound,path=_pth))
    if _missing:
        sys.stderr.write('\n  \u26d4 REFUSING TO EMIT %d ROW(S) WHOSE FILE DOES NOT EXIST:\n' % len(_missing))
        for lineno, tok in _missing:
            sys.stderr.write('     receipts/INDEX.md line %d: %s\n' % (lineno, tok))
        sys.stderr.write('     ** A reproducibility appendix that lists a computation nobody can run is'
                         ' worse than one that omits it. **\n\n')
    return rows
_ASCII=[('\\',r'\textbackslash{}'),('{',r'\{'),('}',r'\}'),('#',r'\#'),('&',r'\&'),('%',r'\%'),('$',r'\$'),('_',r'\_'),('^',r'\textasciicircum{}'),('|',r'\textbar{}'),('~',r'\textasciitilde{}')]
_UNI={'§':r'\S{}','°':r'\ensuremath{^\circ}','¹':r'\textsuperscript{1}','²':r'\textsuperscript{2}','³':r'\textsuperscript{3}','⁴':r'\textsuperscript{4}','⁶':r'\textsuperscript{6}','¼':r'\ensuremath{\tfrac14}','½':r'\ensuremath{\tfrac12}','¾':r'\ensuremath{\tfrac34}','⅓':r'\ensuremath{\tfrac13}','×':r'\ensuremath{\times}','—':'---','′':r'\ensuremath{{}^\prime}','−':r'\ensuremath{-}','Λ':r'\ensuremath{\Lambda}','α':r'\ensuremath{\alpha}','β':r'\ensuremath{\beta}','η':r'\ensuremath{\eta}','θ':r'\ensuremath{\theta}','π':r'\ensuremath{\pi}','ρ':r'\ensuremath{\rho}','σ':r'\ensuremath{\sigma}','τ':r'\ensuremath{\tau}','ψ':r'\ensuremath{\psi}','₀':r'\ensuremath{_0}','₂':r'\ensuremath{_2}','→':r'\ensuremath{\to}','↔':r'\ensuremath{\leftrightarrow}','↦':r'\ensuremath{\mapsto}','⇒':r'\ensuremath{\Rightarrow}','⟺':r'\ensuremath{\iff}','∀':r'\ensuremath{\forall}','∅':r'\ensuremath{\emptyset}','∘':r'\ensuremath{\circ}','·':r'\ensuremath{\cdot}','√':r'\ensuremath{\surd}','∞':r'\ensuremath{\infty}','⋆':r'\ensuremath{\star}','◐':'(partial)','✔':'','✗':'(x)','✘':'(x)','†':r'\textdagger{}','̃':'', '–':'--', '⊢':r'\ensuremath{\vdash}', 'κ':r'\ensuremath{\kappa}', 'λ':r'\ensuremath{\lambda}', '∓':r'\\ensuremath{\\mp}', '±':r'\ensuremath{\pm}', 'γ':r'\ensuremath{\gamma}', 'δ':r'\ensuremath{\delta}', 'μ':r'\ensuremath{\mu}', 'ν':r'\ensuremath{\nu}', 'φ':r'\ensuremath{\varphi}', 'ω':r'\ensuremath{\omega}', 'Δ':r'\ensuremath{\Delta}', 'Ω':r'\ensuremath{\Omega}', '≤':r'\ensuremath{\le}', '≥':r'\ensuremath{\ge}', '≠':r'\ensuremath{\ne}', '≡':r'\ensuremath{\equiv}', '⊂':r'\ensuremath{\subset}', '∈':r'\ensuremath{\in}', '→':r'\ensuremath{\to}', '‘':"`", '’':"'", '“':"``", '”':"''", '₊':r'\ensuremath{_+}', '₋':r'\ensuremath{_-}', '₁':r'\ensuremath{_1}', '₃':r'\ensuremath{_3}', '₄':r'\ensuremath{_4}', '₅':r'\ensuremath{_5}', '₆':r'\ensuremath{_6}', '⁵':r'\textsuperscript{5}', '⁷':r'\textsuperscript{7}', '⁰':r'\textsuperscript{0}', '⁻':r'\ensuremath{^-}', '⁺':r'\ensuremath{^+}', '∂':r'\ensuremath{\partial}', '∇':r'\ensuremath{\nabla}', '⊗':r'\ensuremath{\otimes}', '⊕':r'\ensuremath{\oplus}', 'Σ':r'\ensuremath{\Sigma}', 'ε':r'\ensuremath{\epsilon}', 'ζ':r'\ensuremath{\zeta}', 'χ':r'\ensuremath{\chi}', 'Γ':r'\ensuremath{\Gamma}', 'ℓ':r'\ensuremath{\ell}', 'ℏ':r'\ensuremath{\hbar}', '∫':r'\ensuremath{\int}', '…':r'\ldots{}', ' ':' ',
# ** THE REGISTERS' OWN MARKER GLYPHS, ADDED r2441+c54.188. **  They are emphasis in a register and
# carry no content a paper needs, so they degrade to nothing rather than to a symbol.  Before this
# the generator emitted them verbatim and LaTeX failed three hundred lines into a log with 'Unicode
# character not set up for use with LaTeX' -- a failure whose cause is nowhere near its report.
'⌗':'', '⚠':'', '⛭':'', '⛔':'', '⚑':'', '⌘':'', '⟐':'',
# ⛭ EXTENDED r7185+cc66.147: ** `⌈` IS A REGISTER MARKER TOO -- 406 USES CORPUS-WIDE AND THE FIRST
# ** ONE EVER TO REACH AN INDEX ROW, WHICH REFUSED `appendix_receipts_corpus.tex` AT ALL.
# *It is the aside/indent marker in every forwarding file and in `PO13_WORKING_STATE`; it carries no
# content a paper needs, so it degrades to nothing exactly as `⌗` does.  And by this table's own
# lesson -- cover the FAMILY, not the glyph that was used -- the other three corners go in with it,
# unused today and certain to be used the moment someone needs a closing marker.  A floor or ceiling
# meant as MATHEMATICS arrives inside `$...$` and never reaches this map.*
'⌈':'', '⌉':'', '⌊':'', '⌋':'',
'⓵':'(1)', '⓶':'(2)', '⓷':'(3)', '⓸':'(4)', '⓹':'(5)',
'①':'(1)', '②':'(2)', '③':'(3)', '④':'(4)', '⑤':'(5)',
'⛯':'', '❓':'', '⇑':'', '⇓':'', '⇐':r'\ensuremath{\Leftarrow}',
# ** CIRCLED LATIN LETTERS, ADDED r2501+c54.197. **  The mathematics-reach stations (r2490-2493)
# label themselves Ⓐ-Ⓗ, so they are CONTENT and not register emphasis: a station's letter is how
# every cross-reference names it, and degrading it to nothing would leave 'station  walked'.
# ** The phase-3 guard caught these -- which is the guard doing exactly its job, four appendices
# ** before pdflatex would have. **
'Ⓐ':'(A)', 'Ⓑ':'(B)', 'Ⓒ':'(C)', 'Ⓓ':'(D)', 'Ⓔ':'(E)', 'Ⓕ':'(F)', 'Ⓖ':'(G)', 'Ⓗ':'(H)',
'Ⓘ':'(I)', 'Ⓙ':'(J)', 'Ⓚ':'(K)', 'Ⓛ':'(L)', 'Ⓜ':'(M)', 'Ⓝ':'(N)', 'Ⓞ':'(O)', 'Ⓟ':'(P)'}
# ⛔⛭⛭ ADDED r3144 (`L-262`): ** THE MAP COVERED PART OF A CONVENTION THE CORPUS USES WHOLE. **
# *The circled check numerals above stop at `⓹` and the superscript check suffixes (`ᵃ ᵇ ᶜ ᵈ ᵉ ᶠ`)
# are absent entirely, while every receipt in the corpus labels its checks `⓵`..`⓾` with exactly
# those suffixes.  The gap surfaced only when an INDEX row happened to use `⓺ᶜ`, and the generator
# then refused to produce `appendix_receipts_corpus.tex` at all.*
#   ⇒ *** A TRANSLATION TABLE THAT COVERS PART OF A FAMILY FAILS ON THE REST OF IT, at whatever
#       later moment someone uses the rest -- `L-252`'s half-covered class-fix reached through a
#       map instead of a script, and `check_row_matchers`' one-spelling hole reached through a
#       table.  The two entries above (`⓵`-`⓹`, `①`-`⑤`) are each half of a family. ***
#   ⇒ ** So the families are GENERATED rather than listed, and the guard below fails at import if
#     either is ever partial again -- which is the difference between a fix and a fix that holds. **
_CIRCLED = {chr(0x24F5 + _i): '(' + str(_i + 1) + ')' for _i in range(10)}    # ⓵..⓾
_CIRCLED.update({chr(0x2460 + _i): '(' + str(_i + 1) + ')' for _i in range(20)})  # ①..⑳
# ⛔⛭ EXTENDED r7091 (66): ** THE SAME PARTIAL-FAMILY FAILURE AGAIN, ONE SLOT EARLIER THAN EITHER
# ** RANGE BEGINS.  Both generations above start at ONE, and Unicode puts the circled ZERO outside
# ** the run of digits in each case -- `⓪` at `U+24EA`, below `①`, and `⓿` at `U+24FF`, above `⓾`.
# *An INDEX row labelling a receipt's check `⓪` -- which this revision's does, for the check that
# reads the grid's own configuration BEFORE the grid is used -- refused to generate
# `appendix_receipts_corpus.tex` at all, exactly as `⓺ᶜ` did at `L-262` and the script capitals at
# `L-267`.*
#   ⇒ *** A FAMILY GENERATED FROM ITS SECOND MEMBER IS STILL A PARTIAL TABLE, and `r3144`'s own
#       lesson -- cover the family, generated, not the glyph that was used -- was itself written
#       from `range(10)` and `range(20)` starting at one.  The repair is the lesson applied to the
#       repair. ***  ⌗ *And a receipt numbering a check from zero is not a quirk: it is the form for
#       a check that establishes what the later checks are ABOUT, which is why the glyph will recur.*
_CIRCLED[chr(0x24EA)] = '(0)'          # ⓪ -- the ①..⑳ family's zero, in a different code point
_CIRCLED[chr(0x24FF)] = '(0)'          # ⓿ -- the ⓵..⓾ family's zero, likewise
_partial0 = [c for c in '⓪⓿①⓵' if c not in _CIRCLED]
if _partial0:
    raise SystemExit('make_receipt_appendix: the circled families are PARTIAL AT ZERO -- '
                     + repr(_partial0))
# ⛔⛭ EXTENDED r7109 (cc66): ** AND A THIRD CIRCLED FAMILY, ABSENT ENTIRELY: THE CIRCLED LETTERS. **
# *`ⓐ`..`ⓩ` at `U+24D0`..`U+24E9` and `Ⓐ`..`Ⓩ` at `U+24B6`..`U+24CF`.  An INDEX row labelling its
# three findings `ⓐ ⓑ ⓒ` -- which this revision's does, for a cell that is a sign, an abstention and
# a comparison -- refused to generate BOTH appendices, exactly as `⓺ᶜ`, `⓪` and the script capitals
# did before it.*
#   ⇒ *** THE LESSON IS NOW ON ITS THIRD APPLICATION AND IT WAS STILL WRITTEN NARROWLY EACH TIME:
#       `L-262` covered one glyph, `r3144` covered the circled DIGITS, `r7091` covered their ZEROS,
#       and none of the three asked what else `U+24xx` holds.  "Cover the family" was read as "cover
#       the family that broke" three times running. ***  ⌗ *A letter label is not a quirk either: it
#       is the form for findings that are not ORDERED, where `⓵ ⓶ ⓷` would imply a sequence.*
_CIRCLED.update({chr(0x24D0 + _i): '(' + chr(0x61 + _i) + ')' for _i in range(26)})   # ⓐ..ⓩ
_CIRCLED.update({chr(0x24B6 + _i): '(' + chr(0x41 + _i) + ')' for _i in range(26)})   # Ⓐ..Ⓩ
_partialL = [c for c in 'ⓐⓩⒶⓏ' if c not in _CIRCLED]
if _partialL:
    raise SystemExit('make_receipt_appendix: the circled LETTER families are PARTIAL -- '
                     + repr(_partialL))
# ⛔⛭ EXTENDED r7261 (cc66): ** A FOURTH FAMILY IN THE SAME BLOCK, AND THE LESSON'S FOURTH NARROW
# ** READING: THE PARENTHESIZED LETTERS, `⒜`..`⒵` at `U+249C`..`U+24B5`. **
# *They sit between the parenthesized DIGITS and `Ⓐ` -- immediately before the circled capitals this
# table already covers -- and an INDEX row labelling its two sub-orders `⒜ ⒝`, which this revision's
# does because `66`'s own order names them that way, refused `appendix_receipts_corpus.tex` at all.
# The three previous extensions each asked what else their OWN family held and none asked what else
# the `U+24xx` BLOCK held, which is how a table that has been widened three times was still missing
# the range adjacent to the one it had just added.*
#   ⇒ *** These are CONTENT and not register emphasis -- they label sub-orders and sub-findings the
#       way `①` labels a check -- so they degrade to `(a)`, not to nothing. ***  ⌗ *The parenthesized
#       digits `⑴`..`⒇` at `U+2474` go in with them for the same reason, unused today and one row
#       away from being used.*
_CIRCLED.update({chr(0x249C + _i): '(' + chr(0x61 + _i) + ')' for _i in range(26)})   # ⒜..⒵
_CIRCLED.update({chr(0x2474 + _i): '(' + str(_i + 1) + ')' for _i in range(20)})      # ⑴..⒇
_partialP = [c for c in '⒜⒵⑴⒇' if c not in _CIRCLED]
if _partialP:
    raise SystemExit('make_receipt_appendix: the PARENTHESIZED families are PARTIAL -- '
                     + repr(_partialP))
# ⛔⛭ EXTENDED r7851 (cc66): ** AND THE LESSON'S FIFTH NARROW READING, WHICH IS THE ONE WORTH
# ** RECORDING: EVERY EXTENSION SO FAR ASKED WHAT ELSE A *BLOCK* HELD, AND NONE ASKED WHERE THE
# ** FAMILY IT WAS COVERING ACTUALLY ENDS. **
# *The circled digits run `①`..`⑳` -- ONE to TWENTY -- and then STOP: Unicode continues the same
# family in a different block entirely, `㉑`..`㉟` for twenty-one to thirty-five and `㊱`..`㊿`
# for thirty-six to fifty.  A receipt with twenty-eight arms labels its last ones `㉒㉓㉗㉘`, and this
# generator refused BOTH `appendix_receipts_P15.tex` and `appendix_receipts_corpus.tex`.*
#   ⇒ *** `r3144` covered the circled digits, `r7091` their zeros, `r7109` the circled letters and
#       `r7261` the parenthesized ones -- four widenings, each inside `U+24xx`, and the range that
#       broke this time is the CONTINUATION of the very first family any of them covered.  A family
#       generated from `range(20)` is a partial table the moment a receipt has twenty-one arms, and
#       receipts on this line have been growing arm counts for hundreds of revisions. ***
#   ⌗ *So this extension is written to the END of the family and not to the glyph that was used:
#     all fifty circled numbers, in all three blocks they are spread across, plus the NEGATIVE
#     circled teens `⓫`..`⓴` that sit beside the zeros `r7091` added and were left behind for the
#     same reason.  The guard below checks BOTH ENDS of every range, which is the check none of the
#     four previous repairs had.*
_CIRCLED.update({chr(0x3251 + _i): '(' + str(_i + 21) + ')' for _i in range(15)})    # ㉑..㉟
_CIRCLED.update({chr(0x32b1 + _i): '(' + str(_i + 36) + ')' for _i in range(15)})    # ㊱..㊿
_CIRCLED.update({chr(0x24eb + _i): '(' + str(_i + 11) + ')' for _i in range(10)})    # ⓫..⓴
_partialN = [c for c in '㉑㉟㊱㊿⓫⓴' if c not in _CIRCLED]
if _partialN:
    raise SystemExit('make_receipt_appendix: the circled NUMBER family is PARTIAL PAST TWENTY -- '
                     + repr(_partialN))
#: every circled number one to fifty, generated and then CHECKED at every tenth, so a receipt
#: growing past a range boundary cannot refuse an appendix again
_missingN = [_n for _n in range(1, 51)
             if not any(_v == '(' + str(_n) + ')' for _v in _CIRCLED.values())]
if _missingN:
    raise SystemExit('make_receipt_appendix: circled numbers with NO translation -- '
                     + repr(_missingN))
_SUPER = {'\u1d43': r'\textsuperscript{a}', '\u1d47': r'\textsuperscript{b}',
          '\u1d9c': r'\textsuperscript{c}', '\u1d48': r'\textsuperscript{d}',
          '\u1d49': r'\textsuperscript{e}', '\u1da0': r'\textsuperscript{f}',
          '\u1d4d': r'\textsuperscript{g}', '\u02b0': r'\textsuperscript{h}',
          '\u2071': r'\textsuperscript{i}', '\u02b2': r'\textsuperscript{j}',
          '\u1d4f': r'\textsuperscript{k}', '\u02e1': r'\textsuperscript{l}',
          '\u1d50': r'\textsuperscript{m}', '\u207f': r'\textsuperscript{n}'}
for _k, _v in {**_CIRCLED, **_SUPER}.items():
    _UNI.setdefault(_k, _v)
# ⛔⛭⛭ EXTENDED r3154 (`L-267`): ** A SECOND FAMILY, FOUND THE SAME WAY -- BY A ROW USING THE PART
# ** THAT WAS NOT COVERED. **  *`L-265`'s row wrote the semidirect product, a script capital and a
# congruence sign; the generator refused, and the revision had ALREADY BEEN COMMITTED because the
# sweep that would have caught it never ran (`L-267`).*
#   ⇒ ** Same repair as `L-262`: cover the FAMILY, generated, not the three glyphs that were used. **
#   ⌗ *The script capitals are split across two Unicode blocks -- most in Mathematical Alphanumeric
#     Symbols, eight exiled to Letterlike Symbols -- which is exactly the partial range a
#     hand-written table gets wrong.*
_SCRIPT = {chr(0x1D49C + _i): '\\ensuremath{\\mathcal{' + chr(65 + _i) + '}}' for _i in range(26)}
for _cp, _L in ((0x212C, 'B'), (0x2130, 'E'), (0x2131, 'F'), (0x210B, 'H'),
                (0x2110, 'I'), (0x2112, 'L'), (0x2133, 'M'), (0x211B, 'R')):
    _SCRIPT[chr(_cp)] = '\\ensuremath{\\mathcal{' + _L + '}}'
#: relations and products a register row reaches for when it states a group-theoretic fact
_RELOP = {}
for _cp, _cmd in ((0x2245, 'cong'), (0x2243, 'simeq'), (0x2248, 'approx'), (0x221D, 'propto'),
                  (0x22C9, 'ltimes'), (0x22CA, 'rtimes'), (0x22C8, 'bowtie'),
                  (0x2291, 'sqsubseteq'), (0x2294, 'sqcup'), (0x2293, 'sqcap'),
                  (0x22B4, 'unlhd'), (0x22B3, 'rhd'), (0x2260, 'neq'),
                  (0x2286, 'subseteq'), (0x2287, 'supseteq'), (0x222A, 'cup'),
                  (0x2229, 'cap'), (0x2203, 'exists')):
    _RELOP[chr(_cp)] = '\\ensuremath{\\' + _cmd + '}'
for _k, _v in {**_SCRIPT, **_RELOP}.items():
    _UNI.setdefault(_k, _v)
_partial2 = [c for c in list(_SCRIPT) + list(_RELOP) if c not in _UNI]
if _partial2:
    raise SystemExit('make_receipt_appendix: the script/relation families are PARTIAL -- '
                     + repr(_partial2))
#: ⛔⛭ ** THE MARKER VOCABULARY -- ADDED r3158 (`L-270`), AND THE POINT IS THAT IT WAS SURVEYED. **
#:   *`L-262` made this generator refuse loudly on an untranslatable glyph, and `L-267` recorded a
#:   revision committed red because the refusal was swallowed by a shell idiom.  Both repairs were
#:   correct and neither asked the question underneath:* ***how many glyphs are ALREADY in the
#:   register documents with no translation, waiting for the row that carries them into a build?***
#:   ⇒ ** Asked, r3158: EIGHTEEN, in 182 occurrences. **  *`⌷` alone appears seventy-one times.*
#:   ⇒ *** A TRANSLATION TABLE VALIDATED ONLY AGAINST WHAT IT WAS ASKED TO RENDER CARRIES ITS NEXT
#:       FAILURE ALREADY IN THE TREE. ***  *Every one of the eighteen was a build break scheduled
#:       for whenever a register row happened to reach for it -- which is how `★` arrived.*
#:   ⌷ *So the entries below are not a patch for `★`: they are the surveyed vocabulary, and
#:     `corpus/check_glyph_coverage.py` re-runs that survey as a gate so the set cannot fall behind
#:     the corpus again.*  ⚠ ** The loud refusal STAYS. **  *A glyph nobody surveyed must still stop
#:     a build rather than vanish silently -- a table this wide could otherwise swallow meaning.*
_MARKERS = {
    # structural bullets: they carry emphasis in the source and render as nothing
    '\u2337': '', '\u232b': '', '\u25a3': '', '\u2605': '', '\u2316': '', '\u2699': '',
    '\u2713': '',
    # ⛭ r3584: U+2705, the HEAVY WHITE CHECK MARK, found by check_glyph_coverage in OWED.md --
    #   three times, all of them the status bullet on a closed row (`- [x] (624) ✅ **CLOSED ...`).
    #   It is U+2713's emoji twin doing U+2713's job, and U+2713 has rendered as nothing since the
    #   survey.  ** The same mark in a second spelling, which is the hole this table keeps
    #   growing. **  Translated to its family's form, not to a new one.
    '\u2705': '',
    # things that are actually mathematics and must survive as mathematics
    '\u27e8': '\\ensuremath{\\langle}',
    '\u27e9': '\\ensuremath{\\rangle}',
    '\u27f6': '\\ensuremath{\\longrightarrow}',
    '\u21d4': '\\ensuremath{\\Leftrightarrow}',
    '\u222e': '\\ensuremath{\\oint}',
    '\u2124': '\\ensuremath{\\mathbb{Z}}',
    '\u2283': '\\ensuremath{\\supset}',
    '\u03a6': '\\ensuremath{\\Phi}',
    '\u0127': '\\ensuremath{\\hbar}',
    '\u0302': '',        # combining circumflex, as U+0303 already is
    # ⚠ a SMALL CAPITAL B used once as a check-label suffix where the rest of the corpus
    #   writes the superscript: the same label in a second spelling, which is exactly how a
    #   family-shaped table gets a hole.  Translated to its family's form, not to nothing.
    '\u0299': '\\textsuperscript{b}',
    # ⛭ r8030: U+2016, the DOUBLE VERTICAL LINE, found by check_glyph_coverage the first time a row
    #   quoted a WHITENED NORM in the source (`‖R‖ ≤ 0.35 ‖δ_meas‖`).  It is real mathematics, so it
    #   survives as mathematics rather than as nothing.  ** And it is translated to the spelling the
    #   corpus ALREADY uses, not to a new one: ** `\\|` appears 889 times against 107 for the
    #   `\\lVert`/`\\rVert` pair, and `\\|` is self-pairing where that pair is not -- which is what a
    #   table keyed on ONE character can honour.  *The hole this table keeps growing is the same mark
    #   in a second spelling, so the choice is made by counting the tree, not by taste.*
    '\u2016': '\\ensuremath{\\|}',
}
for _k, _v in _MARKERS.items():
    _UNI.setdefault(_k, _v)
_partial3 = [c for c in _MARKERS if c not in _UNI]
if _partial3:
    raise SystemExit('make_receipt_appendix: the marker vocabulary is PARTIAL -- '
                     + repr(_partial3))

_partial = [c for c in list(_CIRCLED) + list(_SUPER) if c not in _UNI]
if _partial:
    raise SystemExit('make_receipt_appendix: the check-label families are PARTIAL again -- '
                     + repr(_partial) + ' have no _UNI translation.  A table that covers part of '
                     'a family fails on the rest of it, later, in whoever regenerates.')



def tex_escape(s):
    for a,b in _ASCII: s=s.replace(a,b)      # phase 1: ASCII specials -> text escapes
    for a,b in _UNI.items(): s=s.replace(a,b)      # phase 2: unicode -> LaTeX (inserted after, not re-escaped)
    # ** phase 3, added r2441+c54.188: NOTHING UNTRANSLATED LEAVES THIS FUNCTION. **  Any character
    # above Latin-1 that phase 2 did not handle reaches pdflatex verbatim and fails there, hundreds
    # of lines into a log, with a message that names the glyph but not the row it came from.
    # ** Failing HERE names both. **  Add the glyph to _UNI; do not delete this check.
    _left = sorted({c for c in s if ord(c) > 0xFF})
    if _left:
        raise SystemExit(
            'make_receipt_appendix: %d glyph(s) with no _UNI translation would reach LaTeX '
            'verbatim: %s\n  in: %s\n  Add them to _UNI (empty string if register emphasis).'
            % (len(_left), ' '.join('U+%04X %s' % (ord(c), c) for c in _left), s[:160]))
    return s
def one_state(s):
    """Print the row's CURRENT state only.

    The index is a ledger and keeps superseded readings on purpose (the dead branch
    is the shape of the maze).  A paper's appendix presents ONE state.  So the
    ledger keeps the 'Original claim:' tail and the generator stops printing it.
    """
    if not s:
        return s
    i = s.find('Original claim:')
    return s[:i].rstrip().rstrip(';,.') if i > 0 else s



NUMBERS = {}


def number_map(rows):
    """stem -> 'P3R7'.  A receipt is numbered BY ITS HOME PAPER, in INDEX order,
    so a receipt borrowed into another paper's appendix keeps one number
    everywhere.  Numbering by position in the appendix it appears in would give
    the same receipt a different number in each paper that cites it.

    ** The number is a RENDERING, not a key. **  Nothing stores it: `\rcpt{}`
    still takes the stem and links to `rcpt:<stem>`, so inserting a receipt
    renumbers its paper's display and breaks no reference anywhere."""
    # ** The home is the receipt's DIRECTORY, not the index's `paper` field. **
    # The pilot on P3 found that field is not a key: it holds compound values
    # ('P3 / P5 / P8 / P9'), sixty-six em-dashes, the deprecated `p0`, and in one
    # row a register id.  Numbering by it produced 'P3 / P5 / P8 / P9R1'.  The
    # directory is a filesystem fact and the prefix gate already enforces it.
    seen, out = {}, {}
    for r in rows:
        m = re.match(r'P(\d+)_', (r.get('path') or ''))
        if not m or r['stem'] in out:
            continue
        home = 'P%d' % int(m.group(1))          # P03_... and P3 are one paper
        seen[home] = seen.get(home, 0) + 1
        out[r['stem']] = '%sR%d' % (home, seen[home])
    return out


def emit(rows, scope, out):
    title = "Appendix R\\quad Computational Receipts" if scope=='corpus' else "Appendix R\\quad Computational Receipts"
    L=[]
    L.append("\\clearpage")
    L.append("\\section*{%s}\\label{app:receipts}" % title)
    L.append("\\addcontentsline{toc}{section}{Appendix R: Computational Receipts}")
    L.append("\\small\\noindent Each computation marked \\rcptmarker\\ in the text is verified by a runnable receipt in the \\texttt{receipts/} directory that ships with this work; status \\textsf{OK} = verified (traced, run, output matches the claim). This appendix is generated from the receipt index, not maintained by hand.\\par\\medskip")
    L.append("\\begingroup\\renewcommand{\\arraystretch}{1.25}")
    L.append("\\begin{description}")
    for r in rows:
        stem_tex = tex_escape(r['stem'])
        st = 'OK' if '✔' in r['status'] else tex_escape(r['status'])
        rn = NUMBERS.get(r['stem'], '')
        # \rcptlabel sets the label's printed form to the number, so the body's
        # \rcpt{stem} renders that same number rather than a bare marker.
        lab = ("\\rcptlabel{%s}{%s}" % (r['stem'], rn) if rn
               else "\\label{rcpt:%s}" % r['stem'])
        L.append("\\item[%s\\textbf{%s}\\quad\\texttt{%s}]"
                 "\\hfill\\textsf{[%s]}\\\\" % (lab, rn, stem_tex, st))
        L.append("\\textit{%s} \\ (%s). %s" % (tex_escape(r['label']), tex_escape(one_state(r['claim'])), ''))
        L.append("\\emph{Computes:} %s" % tex_escape(one_state(r['computes'])))
        if r['bound']:
            L.append(" \\emph{Bound:} %s" % tex_escape(one_state(r['bound'])))
        L.append("\\ \\emph{Run:} \\texttt{python3 receipts/%s}" % tex_escape(r['path']))
    L.append("\\end{description}\\endgroup")
    open(out,'w').write("\n".join(L)+"\n")
    print("wrote %s (%d receipts, scope=%s)" % (out, len(rows), scope))
if __name__=='__main__':
    scope, out = sys.argv[1], sys.argv[2]
    idx = os.path.join(os.path.dirname(__file__),'..','receipts','INDEX.md')
    rows = parse_index(idx)
    # Built from the WHOLE index before any scope filter, so a borrowed row
    # resolves to its home paper's number rather than to nothing.
    NUMBERS.clear()
    NUMBERS.update(number_map(rows))
    if scope!='corpus':
        own = [r for r in rows if r['paper']==scope]
        # cross-paper markers: include rows this paper's own source actually cites
        src = {'P1':'BH_causality_v2','P2':'janzen_circle_v3','P3':'SdS-slicing-curve_v2',
               'P4':'modern_parallax','P5':'groupoid_paper','P6':'shadow_of_existence',
               'P7':'CR_framework','P8':'slicing_operator','P9':'range_paper',
               'P10':'canonical_time','P11':'dynamics_paper','P12':'algebroid_paper',
               'P13':'boundary_paper','P14':'matter_sector_paper','P15':'CR_cosmology',
               'P16':'cosmogenesis_paper','p0':'geometric_core_paper',
               # r2376+c54.41: P17 was absent from this map, so the geometric-core paper's
               # appendix could borrow nothing and any cross-paper \rcpt{} in it rendered dead.
               'P17':'geometric_core_paper',
               # r4219: the synthesis paper, registered as P18.  It cites the corpus's papers
               # rather than receipts directly, so it borrows nothing here -- the entry exists so
               # that a cross-paper \rcpt{} in it would resolve rather than render dead.
               'P18':'CR_synthesis','SYN':'CR_synthesis'}.get(scope)
        cited=set()
        if src and os.path.exists(src+'.tex'):
            body='\n'.join(l for l in open(src+'.tex',encoding='utf-8',errors='replace')
                            .read().split('\n') if not l.lstrip().startswith('%'))
            cited={m.group(1) for m in re.finditer(r'\\rcpt\{([A-Za-z0-9_]+)\}', body)}
        have={r['stem'] for r in own}
        borrowed=[dict(r, claim=r['claim']+(' [borrowed from %s]'%r['paper']))
                  for r in rows if r['stem'] in cited and r['stem'] not in have]
        rows = own + borrowed
        if borrowed:
            print('  (+%d borrowed: %s)' % (len(borrowed), ', '.join(b['stem'] for b in borrowed)))
        # r2377: the corpus branch below has always deduped by stem; this one did not, so a
        # duplicate ledger row (or one stem borrowed from two papers) emitted \label{rcpt:<stem>}
        # twice and multiply-defined it -- \rcpt{} then resolved to whichever came last.  Same
        # rule, same place: first row for a stem wins.
        seen = set(); ded = []
        for r in rows:
            if r['stem'] in seen: continue
            seen.add(r['stem']); ded.append(r)
        if len(ded) != len(rows):
            print('  (deduped %d duplicate stem(s))' % (len(rows) - len(ded)))
        rows = ded
    else:
        seen=set(); ded=[]
        for r in rows:
            if r['stem'] in seen: continue
            seen.add(r['stem']); ded.append(r)
        if len(ded)!=len(rows):
            print('  (deduped %d duplicate stem(s))' % (len(rows)-len(ded)))
        rows = ded
    emit(rows, scope, out)
