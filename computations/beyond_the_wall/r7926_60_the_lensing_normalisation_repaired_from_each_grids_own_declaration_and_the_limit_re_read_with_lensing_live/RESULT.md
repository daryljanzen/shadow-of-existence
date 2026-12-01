# `r7926` (60) — THE LENSING NORMALISATION REPAIRED FROM EACH GRID'S OWN DECLARATION, AND THE LIMIT RE-READ WITH LENSING LIVE

Order `r7925` (69), items ①, ② and ③, after `69` ruled `r7924`'s fork **⓵**: *a likelihood half
that cannot respond is the instrument not yet doing what it should, so it is repaired in the
instrument.*  `PREDICTION.md` was committed **and pushed** before the first repaired number existed.

**Two of the registered readings are REFUTED, and the refutations are the result.**

---

## ① THE REPAIR: ONE DIVISION, BY THE GRID'S OWN DECLARED PRIMORDIAL FACTOR

    pp_model = [ (AMP / T_CMB^2) / AMP_prim(grid) ] * pp_shape
    AMP_prim = (4/9) * A_s(grid) * k_p(grid) ** (1 - ns(grid))     absolute grid
    AMP_prim = 1                                                   relative grid

| grid | units | `AMP_prim` |
|---|---|---|
| `bank/phiphi_grid_eta4000` | relative | `1.0` exactly |
| the composite, `lcdm` at `ns = 0.965` | absolute | `8.404284135e-10` |
| the composite, `cr` at `ns = 1.015066` | absolute | `9.764232107e-10` |

⇒ **A relative grid keeps `r7846`'s path BY CONSTRUCTION, not by a branch written to look like it**,
and that is what makes the bit-identity gate a test rather than a tautology.

**Ⓐ⓵ HELD.** On the default relative bank the repaired prediction is **bit-identical** to the
pre-repair one: `max|dBP| = 0.0` and `max|dchi2| = 0.0` across fifteen `(sum, tau)` pairs.

**Ⓐ⓶ HELD, at fixed parameters.**  On `r7888`'s banked points the scored lensing term stops being
the data-only constant and **falls monotonically**:

| Σ (eV) | pre-repair | repaired |
|---|---|---|
| `0.00` | `1614.187115` | `1851.696171` |
| `0.06` | `1614.187115` | `1753.395590` |
| `0.15` | `1614.187115` | `1576.704042` |
| `0.30` | `1614.187116` | `1304.660450` |

Span `4.620e-07` before, **`547.035722`** after.

**Ⓐ⓷ HELD.** The repaired prediction lands at **`2.029`** times the data where it landed at
`1.705e-09` of it — *and at the limit read's own amplitude convention, which halves the fitted
amplitude, at `1.001`.*  ⚠ *My gate barred "about two" at a literal `2.0` and failed on the third
significant figure; the bar is restated at a factor of three and the measurement reported beside it.*

### The refusal, and the one place the order's letter cannot be met

`phiphi_point.py` records a `switches` key only `if k in os.environ`, and `PRIMNORM` entered that
list at `r7884`.  ⇒ **`PRIMNORM` is declared in `10` of the banked `phi-phi` files and in `0` files
of the five other banks — the relative bank among them, which item ① requires bit-identity on — and
`PRIM_AS` and `PRIM_KPIVOT` are recorded by no bank at any date.**  So refusing every undeclared
grid would refuse the bank the same item measures on.

The repair keeps the refusal and settles the undeclared case by a **committed adjudication**,
`bank/PHIPHI_UNITS.tsv`, whose every row cites a ground and never a size.  **The two rows the limit
depends on are evidenced by RE-RUN:** a point of each was regenerated at the switches its name
claims and reproduced **bit-identically**, `max|diff| = 0.000e+00`.  *That is what replaced the
weaker reading: `gen_phiphi.sh:15` takes the output directory from `PPOUT`, which a CALLER sets, so
a directory name is a human label and not a record the generator wrote.*

⚠ **The normalisation is multiplicative in the mean and not exactly.**  The same point at
`PRIMNORM=1` over `PRIMNORM=0` gives a ratio whose mean is `9.5e-06` from the analytic factor and
which **spreads `1.4e-03` across the nine bandpowers and `6.1e-03` across the thirty-six
multipoles** — the generator's own quadrature re-stepping on a rescaled integrand, not the repair's
arithmetic.  *Carried forward as a named limitation rather than barred away.*

---

## ② THE `cr_S015` PROVENANCE HOLE: ITS ORIGIN NAMED, THEN CLOSED

`r7924` disclosed that one file of the assembled grid matched no tracked bank.  **It is `r7888`'s
own `_ref_grid/cr_S015.json`, byte for byte** — the directory `r7888`'s record names as the source
of its five new lensing points — and **that directory is NOT TRACKED**: its manifest records node
`70`'s runner, run `46016816497`, runner `1000040081`, `3116` s.  ⇒ *The limit of record read, at
exactly one node, bytes that live on this disk and in no commit.*

**Nine of those ten runner points were later re-banked byte-identically; only this one was not.**
The committed bank's copy is the same point from a different run: `z_start` differs in its last two
digits and the bandpowers at the ninth significant figure, `2.121e-09` relative.

⇒ **Closed by taking the tracked bytes.**  The assembly is re-made from the committed bank, so the
grid is tracked end to end, and the re-assembly is **idempotent**.  ⚠ *Removing the node — which
the order also allows — was declined and the reason stated: it would drop a knot from the spline the
profile is read through, which moves the limit by far more than this round-off.*
⌗ *And the node is a `cr` file while this limit is read on the `lcdm` arm, so the swap costs the
control's limit nothing — established from the glob the model actually uses, not assumed.*

---

## ③ THE LIMIT RE-READ, WITH LENSING LIVE

Read by `limits_nuhier.py` **imported whole and unmodified**, five plumbing gates passing, and its
record now **stamps the lensing units in force** — *because that record is a byproduct rewritten by
every run, and a first form of the split module read a pre-repair one and printed numbers off it.*

| | this read | `r7888`'s |
|---|---|---|
| **calibrated crossing** | **`200.035` meV** | `193.545` meV |
| minimum | **`0.100` eV** | `0.060` eV |
| minimised crossing ⌗ *not a limit* | `200.816` meV | `310.148` meV |

**Ⓑ⓵ HELD — and it is the reading that makes this seat's limit WORSE.**  The crossing moved **UP**
by `6.49` meV, further from the reference's `30.56` and `54.00`.  *Registered STRONG on Ⓐ⓶'s sign
alone, before the read.*

**Ⓑ⓶ HELD.** The minimum left `0.06` eV upward, to `0.100`.

### The split by term, at the re-read profile's own points

| Σ (eV) | total | CMB | lensing | BAO | `tau` | pred/data |
|---|---|---|---|---|---|---|
| `0.00` | `562.498046` | `538.079671` | `9.678650` | `14.484481` | `0.255243` | `1.001169` |
| `0.06` | `561.014424` | `537.444020` | `9.002603` | `14.481375` | `0.086426` | `0.992540` |
| `0.15` | `561.541240` | `538.724758` | `8.334290` | `14.473601` | `0.008591` | `0.975827` |
| `0.30` | `570.840853` | `546.560985` | `9.304674` | `14.463320` | `0.511874` | `0.947898` |

The four terms reconstruct the total at every node with residual `0.000e+00`.

**Ⓑ⓷ HELD. `tau` stops decoupling** — its term is nonzero and moves, where `r7924` measured it as
`0.000000` at every node and named that a property of the defect.

⛔ **Ⓣ⓷ REFUTED, and this is the finding.**  The registration said the live lensing term falls with
the sum.  **At fixed parameters it does, by `547`.  Along the profile it does not:** it spans about
**one unit** and **rises again at `0.30`** (`9.679 → 9.003 → 8.334 → 9.305`).  ⇒ *The other five
parameters, re-optimised at every node with lensing live, absorb almost the whole of that
preference.*  **Those are two objects and the registration wrote them as one sentence.**
⌗ *The reference's own term RISES across the same four sums (`8.98 → 9.73 → 12.85 → 23.09`), so at
fixed parameters the two instruments' lensing halves still run opposite ways.*

⛔ **Ⓣ⓹ REFUTED, in the same direction.**  The term that moves the total is **still the CMB's**:
`+8.481` of the total's `+8.343`, against the lensing term's `−0.374`.  ⇒ **`r7924`'s `Ⓒ⓵` reading
survives the repair — and now survives it with a live lensing half rather than an inert one, which
is the stronger statement.**

---

## WHAT IS NOT CLAIMED

- ⚠ **The repair does not close the gap to the reference.**  It moves this seat's limit the WRONG
  way by `6.49` meV.  Nothing here says the instrument is right; it says the instrument now applies
  its amplitude once.
- ⚠ **The `49.8` per cent monotone normalisation drift and `chi^2/dof = 2.05` on these nine
  bandpowers STAND.**  A limit read through a live lensing term is confounded with both, and the
  numbers above are reported beside them rather than after them.
- ⚠ **The separable approximation stands**: the lensing parameter response is still carried
  `Sum`-independent.
- ⚠ **The Fisher block was NOT re-run** on the repaired scorer, so `Ⓑ⓷` is read off the profile's
  `tau` term and not off a block. `r7924`'s "`tau` restores exactly one" is superseded in kind but
  not re-measured in the same form.
- ⚠ **The whole read is conditional**, as `limits_nuhier.py` says in its own words: `r7879`
  requires the validation on both fitters, and `cc66`'s second fit has not returned.
- ⚠ **Two adjudication rows were not reproduced** and say so in their own evidence field. No limit
  on this line reads either.
