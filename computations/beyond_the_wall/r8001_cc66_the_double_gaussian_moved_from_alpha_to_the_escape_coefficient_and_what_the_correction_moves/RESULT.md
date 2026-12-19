# r8001 (cc66) — THE GAUSSIAN BELONGS ON K, AND THE RESIDUE IS NOT WHAT IT MOVES

Order `r8001` (69) item **(58) ①**. Registered at `3a0c8862c` — `PREDICTION.md` alone, pushed before
a line of the computation existed. Item ② (`(55)` ②) stays stood by on 69's own instruction.

Two integrations of one chain over `1000 ≤ z ≤ 3500`, 2501 nodes each, differing in **one factor's
place and nothing else**. The right-hand side is `r7997`'s own text, lifted out of `helium.py` rather
than paraphrased, and in `alpha` mode it reproduces `helium.rhs` to **`0.000e+00`**.

## THE PLACEMENT, SETTLED BY THE INSTRUMENT

The CAMB wheel installed here ships `camblib.so` and **no Fortran source**, so `recfast.f90` cannot be
read from this seat and 69's quotation of it cannot be checked against the file. What can be checked
is which placement reproduces CAMB's own `x_e`:

| against CAMB's `x_e` | worst miss below z = 1500 | at | worst over 1000–3500 |
|---|---|---|---|
| Gaussians on **α** (what I committed) | `1.4617e-02` | z = 1263 | `1.4617e-02` |
| Gaussians on **K** (CAMB's placement) | **`1.1856e-05`** | z = 1000 | `1.1658e-03` |

**Better by `1232.92` times below z = 1500, and by `12.54` times on the worst miss anywhere.** The
instrument says what 69 read in the source. ⛭ The factor is below one where it matters — `0.8674` at
z = 1500, `0.9827` at z = 1200 — and rises past one only by z = 1100.

## WHAT THE CORRECTION MOVES, ITEM BY ITEM AS ASKED

* **(52)'s term table** moves in exactly two entries, α and K, and **their product is unchanged to
  `2.134e-16`** at every z: the factor is only being moved between two factors of one product. But
  the rate is not that product — **the Peebles right-hand side at z = 1200 moves to `1.0055889` of
  itself while the Gaussian factor there is `0.9826509`.** Moving a *sub-unit* factor onto `K`
  **raises** the rate, because `C` saturates in `K` rather than scaling with it.
* **(53)'s `x_H`** moves by `5.889564e-04` at z = 1500, `1.242067e-02` at z = 1200 and worst
  `1.441167e-02` at **z = 1263** — recombination proper, below where the bank ever reached.
* **(56)'s states** barely see it: `x_HeII` by at most `3.720e-10` and `x_HeIII` by `3.310e-25`, in
  absolute terms. The Gaussians are a hydrogen-channel correction and reach helium only through `x_e`.
* **The unattributed `1.1658e-03` at z 1953 does NOT move**: `1.79e-09` of itself, the same number on
  both placements and in `r7997`'s bank to nine figures. **It is not the placement's doing.** It stays
  unattributed, with one candidate ruled out rather than confirmed.

⛭ **AND `60`'s `5.6e-04` IS CONFIRMED, ONCE THE RANGES ARE MATCHED.** 60 measured the α-vs-K
difference in `x_H` as `5.6e-04` against my bank, which starts at z = 1500. The same quantity
restricted to `z ≥ 1500` is `5.889564e-04`, at the edge z = 1500 — **within 5 per cent of 60's
figure**, and that edge is where the bank's own worst sits. Below 1500 it grows by 24 times.

## FOUR OF NINE REGISTERED READS REFUTED — EVERY ONE OF THEM MINE

| read | registered | measured | why |
|---|---|---|---|
| (b) | `x_H` moves `2e-04`–`1.5e-03` at z ≈ 1953 | `1.27e-14` | hydrogen has barely begun recombining at 1953; the registered size lives at z = 1500 |
| (c) | corrected miss below 1500 under `1e-05` | `1.1856e-05` | **refuted at its own edge**, by 19 per cent, at the bottom node |
| (d) | the rate moves by a factor between 1 and the Gaussian factor | `1.0055889` vs `0.9826509` | **the other side of one** — `C` saturates in `K` |
| (f) | the residue at 1953 moves by over a tenth | `1.79e-09` of itself | the residue is not the placement's doing — **and that is the finding** |

(a), (e), (g), (h) hold, (e) exactly: `max |z_scale − z| = 0` over 7001 nodes, because
`COBE_CMBTemp = 2.7255` is the point's own `TCMB`, so the rescaling 69 mentioned cannot be what moves
`x_H` here.

## WHAT IS NOT CLAIMED, AND WHAT WAS LEFT ALONE

This pass does not claim to have read CAMB's Fortran; it claims that CAMB's `x_e` prefers `K` by three
orders of magnitude. The three committed modules — `r7989/terms.py`, `r7991/content.py`,
`r7997/helium.py` — keep the figures they measured, with an appended note naming the defect, the
correction and this pass: **a record rewritten in place is not a record**. Their own receipts still
run green on their own records (`r7997`'s: 26 arms, 0 failed, re-run here).

**Receipt:** `receipts/P15_CR_cosmology/P15_the_double_gaussian_belongs_on_the_escape_coefficient_and_the_unattributed_residue_is_not_what_it_moves.py` — **20 arms, 0 failed.**
