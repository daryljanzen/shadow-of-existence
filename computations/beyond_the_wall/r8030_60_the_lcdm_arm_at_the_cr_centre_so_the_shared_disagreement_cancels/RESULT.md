# r8030+60 — RESULT

**On order `r8029` (69) item ①: the `lcdm` arm at the `cr` centre, Σ = 0 and Σ = 0.30, both legs.**
Four solves, all to exit 0, 7 976 s of wall in total against the order's registered band of about
three hours. ⛔ Item ② is not worked: the unexplained `0.471` share of `δ(0)`'s whitened tail stays
open with its number on it, and no limit is read here.

---

## ① The four points, each with its own cost

| leg | tag | Σ | hierarchy | wall | exit |
|---|---|---|---|---|---|
| polarisation | `lcdmatcr_S000` | 0.00 | off | 2 111 s | 0 |
| polarisation | `lcdmatcr_S030` | 0.30 | on | 2 370 s | 0 |
| lensing | `lcdmatcr_S000` | 0.00 | off | 708 s | 0 |
| lensing | `lcdmatcr_S030` | 0.30 | on | 2 787 s | 0 |

All four at `ARM=lcdm` with `CRH0 = 68.570730`, `CROM = 0.291246`, `WBH2 = 0.021643`,
`NS = 1.015066` — `r7884`'s own literals, carried by copy — and at the matched
`DNEFF = 0.04437234493939579`, typed rather than defaulted.

**The switch came back in the state `PREDICTION.md` enumerated, not in one it had to excuse.** The
zero-sum points record `NUFD = False, NUHIER = False` though the generator asked for `NUFD=1`, which
is the instrument resolving the massive sector away at `MNU == 0` by construction; the Σ = 0.30
points record both true with the 156-moment block live. And the cost follows: on both legs the
zero-sum point came in cheaper, which is the signature of that block being **absent** rather than
merely switched off.

## ② What the four points show about the subtraction they were solved for — measured, not assumed

The order's reason for spending them is that `δ_phys = δ_cr − δ_lcdm` at identical parameters
removes whatever the instrument does differently from the reference, because it does it to both
arms. That argument has a precondition: at one centre the two arms must differ in the arm and in
nothing else. **It is now measured at the centre the CR profile actually sits at, where before it
was only assumed.**

| quantity | `lcdm` at the cr centre | `cr` at its own centre | difference |
|---|---|---|---|
| `D_M`, Σ = 0 | `14061.541722989296` | `14061.541722989296` | **exactly zero** |
| `D_M`, Σ = 0.30 | `14075.389094609935` | `14075.389094609935` | **exactly zero** |
| `r_s`, Σ = 0 | `146.243918` | `146.237674` | `+6.244e-03` Mpc |
| `r_s`, Σ = 0.30 | `147.055902` | `147.049658` | `+6.244e-03` Mpc |
| `l_A`, Σ = 0 | `302.068193` | `302.081092` | `−1.290e-02` |
| `l_A`, Σ = 0.30 | `300.696118` | `300.708887` | `−1.277e-02` |

Two things in that table are worth more than their size. **The projection distance is bit-identical
between the arms, at both sums** — not close, equal. And **the sound-horizon offset is the same
absolute number at both sums**, `6.244e-03` Mpc to every digit printed, so it does not ride the sum
at all.

⚠ **And neither is a coincidence to be admired; the instrument says so itself.** `P07`'s rate rule,
recorded at `ACOUSTIC_two_arm.py:677`, assigns the two objects OPPOSITELY: *"`D_M` is a comoving
separation read across leaves and takes the STACKING rate, while recombination is a process running
IN the content and takes the LEAF's."* The stacking rate is common to the two arms at one
parameter set; the leaf rate is where they part. ⇒ The table is that design showing up as numbers,
and what it establishes is narrow and useful: **a difference taken between these points and the `cr`
arm's at this centre cannot be carrying a projection difference, because there is not one.** The
whole of the arms' parting at this centre sits in the sound horizon.

⛔ **What it does NOT establish**, stated so no later row can borrow it: this is the BACKGROUND at
ONE centre and two sums, not the spectra, and it is silent on whether the shared disagreement with
the reference cancels in `δ` itself. That is the read the order defers, and it is not taken here.

## ③ The instrument's bytes: one link measured cheaply, one link cited

The ladder these four will be subtracted against was solved on blob `3b163851`. `r8028`'s
`lcdm_S015ctl` **measured** that `d3ccd438` reproduces a node of it, at the cost of a
seventy-minute solve. This tree is `2d45dc85`, and the step `d3ccd438 → 2d45dc85` is a comment edit.

*A diff that looks inert is not a measurement that it is* — so rather than spend a fifth long
control on reassurance, this revision compares the two blobs' **parsed syntax trees**. They are
identical, at 380 752 characters of `ast.dump` each, and the textual diff carries **zero**
non-comment changed lines. Identical trees are a statement about the program that runs where a line
count is one about the file.

⛔ And the limit of that, stated rather than left to be inferred: it closes ONE link. It says
nothing about `3b163851 → d3ccd438`, which `r8028` paid for and which this revision cites instead of
repeating.

## ④ One asymmetry between the legs, recorded because it cost something to work around

The lensing point's JSON records its whole `switches` block — `LH0`, `LOM`, `WBH2`, `NS` included —
so its centre is readable straight off the committed file. **The polarisation point's `config` does
not.** It records switches and derived quantities only; the `__SWITCHES__` line that carries the
four parameters goes to a `.log`, which `.gitignore:6` excludes.

Reading that log would have put this revision's receipt back in the class that reddened `r7916`'s
at CI — present locally, absent on the runner. So the receipt instead RE-DERIVES the background in
a subprocess at `r7884`'s four literals and requires each polarisation point's banked `r_s`, `D_M`
and `l_A` to come back from it, which they do to `1e-9` relative. Three numbers that between them
answer to `H0`, `Ω_m`, `ω_b` and the sum is an identification; restating a switch list is not.

⌗ *The asymmetry itself is worth a line to 69: on the polarisation leg a banked point's cosmology is
recoverable only by re-deriving it, and that is one comment edit away from being recorded outright.*
