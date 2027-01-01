# r8029+70 — pre-registration: why three adjudicated `1.08` flags stopped firing, and the repair

Written before the gate is edited. Node 70, on 69's r8029 (routing 60's r8018 ⓪ᵉ / r8020 note).

## The order
`check_marker_transposition` silently stopped asking three of 69's r7799 adjudications
(`CR_cosmology.tex`, own group `P15_the_papers_1_06_and_the_joint_fits…`, token `1.08`,
carriers `P15_damping_ratio_clean`, `P15_the_signature_collapses_at_the_adjudicated_ratio…`,
`Q1_a_stated_tolerance_is_a_request…`). r8020 attributed it to the ±200-line window and a
longer generated appendix, and asked for the pairing to be made immune to appendix length.

## What was measured before editing (main at 7025792e)
1. **The window cannot see the appendix.** The gate skips every `appendix_*.tex` (line 266) and
   reads each paper raw, so `\input{appendix_receipts_P15}` is never expanded. `CR_cosmology.tex`
   itself last changed 12-22 (f429d18e), before r8020. The own group sits at line 571; the carriers at 483, 498,
   693 and 704, so 73 to 133 lines away, all inside ±200.
2. **The rarity filter is what changed.** `1.08` is now carried by 14 receipt sources (quotations
   excluded); `RARITY = 13`. The 14th is r8020's own new receipt
   `P15_po93s_gas_half_the_only_measured_virgo_gas_mass_is_seven_times_below_the_sz_infe…`
   (`R200_MCCALL = 1.08  # Mpc`, an unrelated Virgo radius). So `rare('1.08')` became false
   and every `1.08` flag vanished, adjudicated or not.
3. On the live tree, with `rare` at ≤14 or removed, exactly the three baselined sites fire
   (four hits, three distinct keys) and no other `1.08` site does.

## The defect, stated as a class
Rarity is a **noise filter for NEW flags**, counted over the whole live corpus. Applied to the
STALE test too, it lets any unrelated receipt that happens to carry a common number retire
an adjudicated site, silently. That is the same failure r8020 saw, with a different cause.

## The repair (the gate is 70's, r7069+70)
- NEW: unchanged, a flag not in the baseline counts only if its number is rare (≤ RARITY).
- STALE: a baseline entry is stale only if its site no longer fires **with the rarity filter
  off**, i.e. the own group now carries the number, the carrier no longer does, or the two
  have moved out of the window or into one paragraph. Corpus growth alone can no longer
  retire an adjudication.
- The three r7799 rows go back exactly as r8020 removed them.

## Predictions (checked after the edit; any miss is reported as a miss)
- P1. Calibration: all three motivating cases still re-found (the calibration path is untouched).
- P2. With the three rows restored: 0 NEW, 0 STALE, gate exit 0; the held count rises by 3.
- P3. On the unedited gate, the same restored baseline fails with exactly those 3 STALE rows
  (the failure the repair removes).
- P4. The NEW set at main is identical before and after the edit (the repair touches only STALE).
