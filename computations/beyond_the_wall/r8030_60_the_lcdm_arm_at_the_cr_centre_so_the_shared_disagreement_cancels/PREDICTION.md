# r8030+60 — PREDICTION, registered before any solve starts

**On order `r8029` (69) item ①: the `lcdm` arm at the `cr` centre, Σ = 0 and Σ = 0.30, both legs.**

The order's reason is a cancellation, not a measurement of the instrument against the reference:
the CR arm and the `lcdm` control run through ONE instrument, so whatever that instrument does
differently from CAMB at zero sum it does to both arms to first order, and
`δ_phys = δ_cr − δ_lcdm` taken **at identical parameters** removes the shared part by
construction. The `lcdm` arm has never been solved at the `cr` arm's own centre; that is the
missing half of the subtraction and it is all this revision produces.

⛔ **No limit is read from these four points in this revision, and item ② is not worked.** The
`0.471` unexplained share of δ(0)'s whitened tail stays open with its number on it.

---

## What is fixed before anything runs

| | fixed quantity | value, and where it comes from |
|---|---|---|
| ⓵ | the centre | `CRH0 = 68.570730`, `CROM = 0.291246`, `WBH2 = 0.021643`, `NS = 1.015066` — `r7884`'s own `gen_pol_nuhier.sh:29`, not retyped from a paper |
| ⓶ | the arm | `ARM = lcdm`. The centre is the `cr` arm's; the ARM is the control's. That pairing is the point of the revision and it is why the output prefix is `lcdmatcr` and not `lcdm` |
| ⓷ | the setting | `DNEFF = 0.04437234493939579`, typed EXPLICITLY, as `r8018`'s ⓪ requires of any new point |
| ⓸ | the sums | `0.00` tagged `S000` and `0.30` tagged `S030` |
| ⓹ | the legs | polarisation (`ACOUSTIC_two_arm.py`, `POLSAVE`) and lensing (`phiphi_point.py`, `PRIMNORM=1`, `ETAREF=4000`, `NOPROJ=1`) |

## The one structural read, registered rather than discovered

**The Σ = 0 point CANNOT carry the hierarchy, and that is exact rather than approximate.**
`ACOUSTIC_two_arm.py:1098-1100` REFUSES `NUHIER=1` at `MNU == 0` outright, and
`ACOUSTIC_two_arm.py:358-359` resolves `NUFD` itself to `False` whenever `MNU == 0`, so a zero-sum
point solved with the hierarchy asked for and a zero-sum point solved with it off are **the same
program on the same bytes**: at zero sum there is no massive species for a hierarchy to describe.
The banked ladder records exactly this split — `pol_grid_bvel1_nufd_only_r8002/lcdm_S000.npz`
records `NUFD = False, NUHIER = False` at `MNU = 0.0` though its generator asked for `NUFD=1`,
and `pol_grid_bvel1_nuhier_r8002` carries no zero node at all. ⇒ `S000` here is solved with
`NUHIER=0` and `S030` with `NUHIER=1`, and each point's OWN recorded config is the authority, not
the directory's name.

⚠ **Enumerate what the switch may produce, do not pin one state.** The states this revision's four
points may come back in are: ⒜ both sums solve, configs record the centre and the setting, and the
subtraction has its missing half; ⒝ `S030` solves and `S000` refuses on some switch this note has
not found, in which case the zero end of the subtraction is missing and the revision SAYS so
rather than substituting the existing `lcdm`-centre zero node, which is a different cosmology; ⒞ a
point solves but records a parameter this note did not fix, in which case the point is reported
and NOT used. The receipt reads the recorded configs and does not assume ⒜.

## The instrument's bytes, and why no fifth solve is spent on them

The ladder these points will be subtracted against was solved on blob `3b163851`. `r8028`'s
`lcdm_S015ctl` MEASURED that blob `d3ccd438` reproduces a ladder node solved on `3b163851`. This
tree's blob is `2d45dc85`, and `git diff d3ccd438 2d45dc85` is **`+24 / -8` lines of which ZERO are
non-comment** — so rather than spend a fifth ~70-minute control on reassurance, this revision
measures the inertness directly and cheaply: it compares the two blobs' **parsed syntax trees**.
Identical trees are a statement about the program that runs, where a line count is only a statement
about the file. ⛔ If the trees differ, the cheap control has failed and the revision says the four
points are NOT on the ladder instead of using them.

## Cost, registered before it is spent

`r8028` measured `lcdm` on this centre-and-setting at `4104` s on the polarisation leg and `6285` s
on the lensing leg, at Σ = 0.10. The Σ = 0 points drop the whole `NQ × (LMAXNU+1) = 156`-component
hierarchy block (`_NH = 0` at `ACOUSTIC_two_arm.py:1125`), so they are expected to come in well
under those, and the order's own estimate of about three hours for the four is the band this
revision is registering against. Polarisation runs two-wide and lensing ONE-wide, `r8008` ②'s
measurement. Each point is committed with its own wall time, per the order.
