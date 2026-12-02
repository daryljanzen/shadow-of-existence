# r7939+cc66 — ㉛

Order `r7939` (69). `PREDICTION.md` committed **alone** at `e9acac9ec`, pushed before a line of
either computation existed.

Receipt: `receipts/P15_CR_cosmology/P15_the_channels_barely_carry_the_sum_for_the_reference_and_my_own_published_crossing_carried_an_interpolation_error.py` — **16 arms, 0 failed**.

Records: `gradients_for_60.json` (①), `channel_test.json` + `channel_out/` (②, 16 profiles).

---

## ① — the gradients, banked with their convergence

⌗ **This is a re-banking, and the registration said so before the work.** All `24` entries —
four sums × six parameters — already existed in `r7937`'s `split_fixed_to_profile.json`, and all
`24` are reproduced here **bit-identically**. `60`'s `r7938` could not do its side of the split
because `r7935`'s ㉙ never banked them in a readable shape; that is the gap this closes.

⛭ **What it adds is the convergence a derivative owed to another seat should carry and mine did
not.** Every `∂χ²_lens/∂p` is re-measured at a **halved step**: worst disagreement `0.8121` per
cent, at `n_s` and Σ = `0.06`, inside the registered `2`.

Both tables are banked and labelled — at the held point and at the midpoint of each
fixed-to-profile move — with a `reading_note` recording that `r7937` measured the midpoint reading
closing the split to `0.018883` per cent where the held point closes it to `25.4978`. So the table
`60` should prefer is named rather than left to be inferred.

---

## ② — the channel test

On the refined grid (Σ = `0`, `0.03`, `0.05`, `0.10`, the `0.03` node placed where the crossing
falls):

| configuration | Σ=0 | Σ=0.03 | Σ=0.05 | Σ=0.10 | crossing | move |
|---|---|---|---|---|---|---|
| free | `605.0005` | `607.2821` | `609.4346` | `614.7117` | `33.9803` meV | — |
| `n_s` held | `605.9934` | `608.5493` | `610.9903` | `616.9449` | `31.2624` | `-2.7178` |
| `ω_b` held | `605.5695` | `608.0651` | `610.3520` | `615.9908` | `31.8746` | `-2.1057` |
| both held | `606.4274` | `609.1133` | `611.6497` | `617.8544` | `30.1895` | `-3.7908` |

Every configuration keeps its minimum at Σ = `0`, so the registration's declared condition for
adding more sums never triggered.

### Five of six registered arms held

- **Ⓚ⓵** every held crossing moves **down** — the limit tightens, never loosens. That is what
  pinning both channels *below* where the profile wants them must do, since the profile wants them
  higher as Σ rises (`n_s` `0.968117`→`0.976512`, `ω_b` `0.022498`→`0.022689`, against the held
  `0.964869470` and `0.022399917`).
- **Ⓚ⓶** each single-channel move inside the registered `5` meV.
- **Ⓚ⓷** the joint hold moves at least as far as either alone.
- **Ⓚ⓸** ⇒ **the order's question, from one side:** the joint hold moves this crossing by just
  `-3.7908` meV. These channels **barely carry Σ for the reference** — which confirms them
  re-routed **if** `60`'s `r7940` finds a large move on the instrument. This half cannot settle
  that and does not claim to.
- **Ⓚ⓹** the machinery reproduces the bank at both ends: `605.0005` at Σ = 0 exactly, `609.4346`
  against the banked `609.4347`.

### ⛔ Ⓚ⓺ refuted — a correction to this seat's own published figure

| reading | crossing |
|---|---|
| across the whole `0`–`0.05` gap (as published) | `30.5579` meV |
| with the Σ = `0.03` node present | **`33.980256`** meV |

A move of **`+3.422320` meV**. The published `30.5579` interpolated linearly across the full gap on
a profile that is **convex** there. I registered that this would stay inside `1.0` meV; it does not.

⇒ **The same defect class as `r7935`'s `~2.3` meV interpolation systematic on `60`'s minimised
column — now measured on my own side, and larger.** Every crossing reported here is read on the
refined grid.

### Unregistered — the two channels overlap

The joint move `-3.7908` is **smaller in magnitude** than the sum of the two single moves
`-4.8235`, by `1.0327` meV. So `n_s` and `ω_b` are partly **redundant** channels here, not
independent ones — which no single configuration could have shown.

---

## What is not computed

- A limit read with a parameter **held** is a diagnostic of where Σ is absorbed, **not** a limit of
  record. None of the four is reported as one, and a crossing on this profile is an envelope
  crossing.
- ① banks derivatives of **the reference's** lensing term. `60`'s tilt hypothesis is `60`'s to test
  in `r7940`; this supplies the counterpart `r7938` could not compute.
- ② answers the channel question from **one side**. A small move here is necessary, not sufficient.
- `69` has ruled the `0.20` eV / `200` meV coincidence not ordered; nothing here revisits it.
- The `49.8` per cent normalisation drift and `χ²/dof = 2.05` stand.
