# r7999 (cc66) — THE REFERENCE'S OWN TWO HALVES, EACH PROFILED

**Order `r7999` (69) item (57) ①.** *CAMB's Σ profile with the CMB half only (temperature and
polarisation, lensing switched off in the likelihood) and the lensing half only, on the same data and
the same priors as the 33.98 crossing. For each give its 95 per cent crossing, Σ_min (with the vertex
below zero, if it has one) and the per-term split at its first segment. 60's instrument moves
`+80.0` meV on the CMB half and `−9.0` on the lensing half. Your halves say whether the reference's
33.98 is likewise set by its CMB half, or by lensing.*

**Registered before a line of the computation exists.** Item ② — `(55)` ② — stays stood by on 69's
own instruction until 60 re-banks Δ after the helium change (`r8000` ②); nothing here touches it.

## INPUTS, by blob, as they stand at registration

| file | blob |
|---|---|
| `r7853_cc66_*/profile_likeforlike.py` (the machinery that produced the 33.98) | `8561b61` |
| `r7853_cc66_*/out5/rd_camb_0.000.json` (the banked Σ = 0 node, the warm start) | `e1cb483` |
| `r7939_cc66_*/channel_test.json` (`baseline_refined_meV = 33.980256063513636`) | `8a6e62a` |
| `r7975_cc66_*/first_segment.json` (the per-term split convention, and the free nodes) | `32c911b` |
| `r7842_60_*/score_ttteee.py` (the CMB half's own scorer, 613 bins) | `6ba154c` |
| `r7846_60_*/lensing_like.py` (the lensing half's bandpowers, and the tau prior) | `2c27210` |
| `r7749_70_leafgeom_refit/distances.py` (BAO) | `21fa59f` |

## WHAT A HALF IS HERE, STATED BEFORE IT IS MEASURED

`profile_likeforlike.score` returns `total = chi2_cmb + chi2_lens + chi2_tau + chi2_bao`. The order
names ONE switch — "lensing switched off in the likelihood" — and says "the same data and the same
priors as the 33.98 crossing". So:

* **CMB half** — `chi2_cmb + chi2_tau + chi2_bao`, the lensing bandpowers dropped.
* **LENSING half** — `chi2_lens + chi2_tau + chi2_bao`, the TT/TE/EE term dropped.

⛭ **The tau prior and BAO stay in BOTH, and that is a READING, not a measurement.** They are the
reference's priors and data, not a half; dropping them would change the object the 33.98 was read on.
⛔ **The arithmetic consequence is registered too: the two halves DOUBLE-COUNT `chi2_tau + chi2_bao`,
so their Δχ² do NOT add to the full profile's**, and no arm here will claim they do. A `no_bao` arm
is recorded as a RE-SCORE of the lensing half's own minima (not a third profile) so that the
alternative reading is on the record with its own number rather than argued about.

Everything else is `r7939`'s machinery copied and NOT re-tuned: `mode='rd_camb'`, Nelder-Mead over
the five free parameters (`H0, Om, omega_b, n_s, tau`), `xatol=1e-3`, `fatol=5e-3`, `maxfev=500`,
warm-started from the banked Σ = 0 node, one JSON per (half, Σ) so a container restart resumes.
A node that exits on `maxfev` is not a node: `nfev` and `hit_maxfev` are recorded and the reads are
given on the nodes that converged.

**Nodes.** CMB half: `0.0, 0.010, 0.030, 0.050, 0.10, 0.15, 0.20`. Lensing half:
`0.0, 0.010, 0.030, 0.050, 0.10, 0.20, 0.30, 0.45, 0.60` — wider because lensing alone is the weaker
constraint and the crossing is expected further out. If a half's Δχ² has not reached `2.71` at its
last node, that is reported as NO CROSSING BELOW THAT NODE, not extrapolated into one.

**Readings.** Crossing: `r7939`'s own `crossing()` — Δχ² measured from the profile's own minimum
node, the first upcrossing of `2.71`, linear in Σ between the bracketing nodes, in meV. Σ_min: the
argmin node, plus the PARABOLIC VERTEX fitted to the three lowest nodes (`r7853`'s one-sided fit),
which is an extrapolation and is reported as one — a vertex below zero is reported with its sign and
never clipped. First segment: `r7975`'s convention — each term's rise from Σ = 0 to the first node
(0.010 eV) in absolute Δχ² and as a share of the summed rise.

## THE REGISTERED READS — bars fixed now, not widened afterwards

1. **(a)** The CMB half's crossing is **ABOVE** the reference's `33.980256` meV: dropping the lensing
   bandpowers can only remove constraining power from Σ at a profiled minimum. Band: **34–250 meV.**
2. **(b)** The lensing half's crossing is **above 100 meV**, OR there is none below 600 meV. Lensing
   alone, with geometry fixed by BAO, is the weaker of the two halves.
3. **(c)** The CMB half's crossing lies **nearer** `33.98` than the lensing half's does, in meV — this
   is the order's own question, and the read is registered in the direction 60's `+80.0 / −9.0` split
   predicts, so a contradiction is a real finding and not a shrug.
4. **(d)** Σ_min: the CMB half's minimum node is at **Σ = 0**, and its parabolic vertex is **at or
   below zero** (`vertex ≤ 1e-09` eV).
5. **(e)** The lensing half's minimum node is at **Σ = 0 or interior below 0.10 eV**, and if its
   vertex is positive it is **below 0.10 eV**.
6. **(f)** First segment, CMB half: the **CMB term** supplies the largest absolute rise of the three
   and **at least 0.50** of the summed rise.
7. **(g)** First segment, lensing half: the **lensing term** supplies the largest absolute rise of the
   three and **at least 0.50** of the summed rise.
8. **(h)** At every node common to both halves, each half's Δχ² is **at most** the full profile's
   Δχ² at that node plus `0.05` — a subset likelihood, re-profiled, should not rise faster than the
   whole. This is the arm most likely to be refuted, and it is registered because it is the one that
   would show a half is not a half.
9. **(i)** The tau prior is the **smallest** of the three terms by absolute rise on the first segment
   in BOTH halves (as it was on the full profile at `r7975`).
10. **(j)** Every node reported converged on its own tolerances: **`hit_maxfev` false** for every node
    a read is given on, and the count of nodes reported equals the count that converged.

**Budget.** Five free parameters at ~2.5 s a CAMB call (the figure `r7853` recorded), warm-started:
sixteen nodes at 80–500 evaluations. The runner is idempotent per (half, Σ) and will be relaunched
until the expected count exists rather than restarted.
