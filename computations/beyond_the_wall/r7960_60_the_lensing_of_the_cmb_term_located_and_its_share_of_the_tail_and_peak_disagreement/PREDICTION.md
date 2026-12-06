# r7960 (60) — REGISTERED BEFORE ANYTHING RUNS

Order `r7959` (69). Four items: ① state how lensing of the TT/TE/EE spectra enters the CMB score,
off the code with file and line; ② lensing's share of the `Omega_m` and `H0` tail disagreement on
`r7958 ②`'s own construction, beside the damping's `0.180316` / `0.111333`, and the combined share;
③ the same share construction on the acoustic peaks, damping and lensing separately; ④ if ① is (a)
or (b) and ② carries most of the remainder, what a live lensing of the CMB term would take and
cost — **scoped, not built**.

**THE POINT IS FIXED AND NOT RE-DERIVED.** Every measurement below sits at `r7956`'s re-derived
fixed point of record, read out of `r7956/fixedpoint.json`, with the `r7954` units repair in force.
Nothing here re-fits anything.

---

## THE READS THAT INFORM THESE CALLS, NAMED BEFORE THEY ARE USED

* `r7842_60_*/lensing_operator3.py:41` — `H0, OMBH2, OM = 67.40, 0.02237, 0.3150`, and `:44`
  `TAU, AS, NS = 0.054, 2.1e-9, 0.965`: the cosmology the operator is formed at, as constants.
* `r7842_60_*/lensing_operator3.py:53-66` — `spectra_at(sum_ev)`, which varies the sum ALONE and
  returns `lensed` and `unlensed_scalar` at those constants.
* `r7842_60_*/model3.py:104-110` — `operators_at(sum_ev)`: one argument, the sum.
* `r7842_60_*/model3.py:119-129` — `_bin_through`, which applies the three operators on the
  spectrum's own axis and bins the result: TT and EE multiplicative, TE additive as a ratio to TT.
* `r7923_cc66_*/ref555_deg.py:91` — the reference asks CAMB for `lensed_scalar` and scores that.
* `r7842_60_*/score_ttteee.py:51` — the data vector is the Planck binned likelihood's own `X_data`.
* `r7946_60_*/compensators.py:65` — the three `ell` ranges, `the acoustic peaks` being `400` to
  `1500`, which is where `r7946` put `Omega_m`'s worst departure. Item ③ uses THAT range and does
  not invent one.
* `r7852_60_*/terms.py:168-256` — the lensing half's own per-cosmology `C_L^phiphi`: its source
  `Delta^2(k, a)` and its Limber projection. Item ④ is scoped against this and nothing else.
* `r7958_60_*/share.json` — the damping shares, the `29` TT bins, the whitening and the steps that
  item ② must reproduce before it is allowed to add anything.

---

## Ⓛ — ITEM ①: WHERE LENSING ENTERS, AND WHAT IT IS A FUNCTION OF

* **Ⓛ⓵ (STRONG).** The verdict is **(b)**: lensing enters the instrument's CMB term through an
  operator formed at ONE cosmology, named above, and applied to the instrument's own spectra.
  Not (a), because the operator is there and is not the identity; not (c), because none of
  `H0`, `Omega_m`, `omega_b`, `n_s` reaches it.
  *Reachable negative:* `operators_at` taking any parameter besides the sum, or the banked spectra
  being lensed at the trial cosmology, or the operator being the identity to machine precision.
* **Ⓛ⓶ (STRONG).** The operator's ONE live argument is the sum, and it is a real function of it:
  the TT ratio at `Sum = 0.30` differs from the ratio at `Sum = 0` by more than `1e-4` somewhere in
  the scored range. *Negative:* no multipole differs by that much, which would make it (a) in
  everything but name.
* **Ⓛ⓷ (STRONG).** The two sides are not the same object: the reference scores `lensed_scalar`
  (`ref555_deg.py:91`) and the data are a lensed sky, while the instrument scores its own unlensed
  spectra through a fixed template. *Negative:* the reference's call asking for `unlensed_scalar`,
  or the instrument's bank carrying lensed spectra.
* **Ⓛ⓸ (WEAK).** The instrument's banked spectra are UNLENSED. The operator's own definition —
  a ratio of CAMB's lensed to CAMB's unlensed — only makes sense applied to an unlensed spectrum,
  but that is an argument from intent and the code is what settles it.
  *Negative:* any lensing construction on the generator's saved `Dl` path.
* **Ⓛ⓹ (STRONG) — THE LABEL IS TWO-VALUED, AND THE GUARD SAYS CHECK THAT FIRST.** The order's
  parenthesis reads "the instrument's lensing part is whatever ① finds (zero under (a) or (b))".
  Under (b) there are TWO objects that label names, and they are not equal:
  * the **POTENTIAL** reading — the part of `dC/dtheta` carried by the lensing potential's OWN
    response to `theta`. Under (b) this is **identically zero**, because the template cannot see
    `theta`. This is the object the order's parenthesis is about, and for it the parenthesis holds.
  * the **TEMPLATE** reading — the part of `dC/dtheta` carried by the lensing term as the code
    actually writes it, `d[(R - 1) C_unlensed]/dtheta = (R - 1) dC_unlensed/dtheta`, because `R`
    multiplies. This is **not zero**: the fixed template carries the instrument's own response.
  I register that both are nonzero-distinguishable here, i.e. the TEMPLATE reading's whitened tail
  vector has norm above `1e-12` relative to the total. *Negative:* it comes out at zero, which
  would make the two readings one object and the guard call wrong.

## Ⓝ — ITEM ②: LENSING'S SHARE OF THE TAIL DISAGREEMENT

All of it on the SAME `29` TT bins of the shared mask above `ell = 1500`, the SAME `W` (that
block's own Cholesky factor), and the SAME steps (`Omega_m 0.005`, `H0 0.5`) as `r7958 ②`.
CAMB's lensing part is `d[C_lensed - C_unlensed]/dtheta` from one solve per point returning both.

* **Ⓝ⓵ (STRONG).** The carry gate: this revision reproduces `r7958 ②`'s damping shares at
  `0.180316` (`Omega_m`) and `0.111333` (`H0`) to `1e-6`, and its `29` bins and `ell` range exactly,
  before any lensing number is reported. *Negative:* any of them moving.
* **Ⓝ⓶ (STRONG).** Under the POTENTIAL reading, lensing's `Omega_m` share **exceeds the damping's
  `0.180316`**. *Negative:* a share at or below it, which would make lensing the smaller of the two
  located contributions and sink the order's premise.
* **Ⓝ⓷ (WEAK).** Under the POTENTIAL reading, lensing's `Omega_m` share is above `0.30`.
  *Negative:* below.
* **Ⓝ⓸ (WEAK).** Under the TEMPLATE reading the share is SMALLER than under the POTENTIAL reading,
  because the fixed template already carries part of the smoothing into the instrument's response.
  *Negative:* larger or equal.
* **Ⓝ⓹ (STRONG).** Damping and lensing do not between them account for the whole tail disagreement:
  the combined share — reported BOTH as the norm of the summed difference vector and as the sum of
  the two norms, because those are two numbers and only the first is a share — stays below `1`.
  *Negative:* at or above `1`, which would mean the two account for everything and the remainder is
  cancellation.
* **Ⓝ⓺ (STRONG) — THE CLAUSE ITEM ④ HANGS ON.** The combined `Omega_m` share under the POTENTIAL
  reading, taken as the norm of the summed difference vector, **exceeds `0.5`**: most of the
  remainder is lensing. *Negative:* `0.5` or below, in which case item ④'s condition is NOT met and
  I say so instead of scoping a repair the measurement does not license.

## Ⓟ — ITEM ③: THE SAME CONSTRUCTION ON THE ACOUSTIC PEAKS

On the TT bins of the same mask with `400 <= ell < 1500` (`r7946`'s own range), whitened by THAT
block's own Cholesky factor — not the tail's, because a whitening belongs to its block.

* **Ⓟ⓵ (STRONG).** The peak block is non-empty and its whitening is well conditioned enough to
  reproduce a vector's `chi^2` through the factor to `1e-10`. *Negative:* it does not.
* **Ⓟ⓶ (WEAK).** Lensing's `Omega_m` share on the peaks EXCEEDS its tail share, because smoothing
  acts on peak contrast and the peaks are where `r7946` put the worst departure. *Negative:*
  smaller.
* **Ⓟ⓷ (WEAK).** The damping's `Omega_m` share on the peaks is SMALLER than its tail share
  `0.180316` — the suppression is a tail object. *Negative:* larger.
* **Ⓟ⓸ (WEAK).** On the peaks the combined share of damping and lensing also stays below `1`.
  *Negative:* at or above.

## Ⓒ — ITEM ④: WHAT A LIVE LENSING WOULD TAKE, SCOPED AND PRICED, NOT BUILT

Taken only if Ⓛ lands on (b) and Ⓝ⓺ holds; otherwise this item reports that its condition failed.

* **Ⓒ⓵ (STRONG).** The three pieces a live lensing of the CMB term needs are named against existing
  code, each with its file: the per-cosmology `C_L^phiphi` (`r7852_60_*/terms.py`), the unlensed
  spectra the bank already holds, and a lensing convolution that this tree does **not** have at any
  path — which is the one piece that would be new. *Negative:* a convolution already present.
* **Ⓒ⓶ (WEAK).** The added cost is dominated by what the instrument already pays per point, not by
  the new convolution: the measured wall time of one `C_L^phiphi` evaluation is under a quarter of
  one spectrum solve's at the same point. *Negative:* a quarter or more. ⌗ Both numbers are
  MEASURED in this revision and stated as measurements; no estimate is reported as a cost.
* **Ⓒ⓷ (STRONG).** Nothing in the instrument is changed by this revision: the four parameters'
  banked rows, `model3.py` and the operator grid are byte-identical to their committed blobs at the
  end of the run. *Negative:* any of them differing.

---

## WHAT WOULD MAKE THIS REVISION WRONG RATHER THAN SURPRISING

If Ⓛ lands on (c) — lensing live in the instrument's CMB term after all — then the order's whole
premise is void and `r7952`'s reading that "model3 names lensing nowhere" was a bad read of the
same tree, which I would have to say plainly. If Ⓝ⓶ is refuted, lensing is not where four fifths of
the `Omega_m` tail disagreement lives and the next candidate has to be found elsewhere; the order's
standing rule picked lensing, and the measurement is allowed to reject it.
