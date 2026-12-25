#!/bin/bash
# r8014+60, on order `r8013` item ①: ** THE `cr` ARM'S EIGHT DIRECTIONS RE-SOLVED AT Σ = 0.30, BOTH
# GRIDS. **
#
# ⚑ NOT RETYPED: every switch, the arm's centre and the four step sizes are `r7884`'s own
#   `gen_pol_nuhier.sh` and `gen_phiphi_nuhier.sh` `run()` for the `cr` arm, unchanged -- including
#   `LEAFGEOM=1 LEAFSCALES=1 ZSTART=3e7`, which the `lcdm` arm does not carry and which the arm of
#   record does.  ONE thing differs from those generators: the sum is `0.30` and the tag says so.
#
# ⛭ WHY THESE POINTS AND NOT A SECOND `lcdm` SUM.  `cc66`'s `(62)` found the instrument IS CAMB
#   where it is banked on `lcdm` -- `0.1993` data sigmas at the centre's worst bin, never above
#   `0.4585` at any of the 22 banked points -- so a second `lcdm` sum would re-validate a control
#   whose spectra already match.  What no construction can read without new solves is the `cr` arm's
#   PARAMETER RESPONSE at a second sum, and `r8008` ②'s sixteen points do not exist on `cr`.
#
# ⛔ NO LIMIT IS READ FROM THESE POINTS HERE.  The order's ② is "nothing else": `cc66`'s `(63)`
#   decides which construction reads the arm's limit off them.  This file BANKS and stops.
#
# ⚑ OUTPUT IS KEYED BY CONFIGURATION, in the DIRECTORY and in the TAG.
# ⚑ IDEMPOTENT: a completed point is skipped.  ⚠ A leg is NOT checkpointed -- a killed leg loses all
#   of its work -- so `MAXB` runs ONE batch per invocation and each point is committed as it lands.
set -u
LEG=${LEG:-pol}                     # pol | pp
JOBS=${JOBS:-3}                     # ⌗ r8008 ② measured: pol three-wide, lensing ONE-wide
MNU=${MNU:-0.30}
TAGSFX=${TAGSFX:-S030}
BW="$(cd "$(dirname "$0")/.." && pwd)"
R7846="$BW/r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers"
ETAREF=${ETAREF:-4000}; export ETAREF

#: r7884's own numbers, arm of record and steps
CR_H0=68.570730; CR_OM=0.291246; CR_WB=0.021643; CR_NS=1.015066
S_H0=2.0; S_OM=0.0150; S_WB=0.0008; S_NS=0.020

if [ "$LEG" = pol ]; then
  OUT=${OUT:-"$BW/bank/pol_grid_bvel1_nuhier_crdirs_${TAGSFX}_r8014"}
else
  OUT=${OUT:-"$BW/bank/phiphi_grid_eta${ETAREF}_bvel1_primnorm1_nuhier_crdirs_${TAGSFX}_r8014"}
fi
mkdir -p "$OUT"

run_pol() {   # run_pol <tag> <H0> <OM> <WB> <NS>
  local tag=$1 h0=$2 om=$3 wb=$4 ns=$5
  local f="$OUT/cr_${tag}.npz"
  if [ -s "$f" ]; then echo "  [have] cr $tag"; return 0; fi
  local t0=$SECONDS
  env BVEL=1 NUFD=1 NUHIER=1 NQ=12 LMAXNU=12 QMAXNU=20 ARM=cr CRH0="$h0" CROM="$om" WBH2="$wb" NS="$ns" MNU="$MNU" \
      HIER=1 LEAFGEOM=1 LEAFSCALES=1 LMAXL=2000 LSTEP=8 ZSTART=3e7 \
      SAVE="$OUT/cr_${tag}_tt.npz" POLSAVE="$f" \
      python3 ACOUSTIC_two_arm.py > "$OUT/cr_${tag}.log" 2>&1
  echo "  cr $tag rc=$? wall=$((SECONDS-t0))s" >> "$OUT/done.txt"
  echo "  [done] cr $tag  $((SECONDS-t0))s"
}

run_pp() {    # run_pp <tag> <H0> <OM> <WB> <NS>
  local tag=$1 h0=$2 om=$3 wb=$4 ns=$5
  local f="$OUT/cr_${tag}.json"
  if [ -s "$f" ]; then echo "  [have] cr $tag"; return 0; fi
  local t0=$SECONDS
  env BVEL=1 NUFD=1 NUHIER=1 NQ=12 LMAXNU=12 QMAXNU=20 PRIMNORM=1 PPARM=cr PPTAG="$tag" PPOUT="$OUT" \
      ARM=cr CRH0="$h0" CROM="$om" WBH2="$wb" NS="$ns" MNU="$MNU" \
      HIER=1 LEAFGEOM=1 LEAFSCALES=1 LMAXL=2000 LSTEP=8 ZSTART=3e7 NOPROJ=1 \
      python3 phiphi_point.py > "$OUT/cr_${tag}.log" 2>&1
  echo "  cr $tag rc=$? wall=$((SECONDS-t0))s" >> "$OUT/done.txt"
  echo "  [done] cr $tag  $((SECONDS-t0))s"
}

JOBLIST=()
JOBLIST+=("H0p_${TAGSFX} $(python3 -c "print($CR_H0+$S_H0)") $CR_OM $CR_WB $CR_NS")
JOBLIST+=("H0m_${TAGSFX} $(python3 -c "print($CR_H0-$S_H0)") $CR_OM $CR_WB $CR_NS")
JOBLIST+=("OMp_${TAGSFX} $CR_H0 $(python3 -c "print($CR_OM+$S_OM)") $CR_WB $CR_NS")
JOBLIST+=("OMm_${TAGSFX} $CR_H0 $(python3 -c "print($CR_OM-$S_OM)") $CR_WB $CR_NS")
JOBLIST+=("WBp_${TAGSFX} $CR_H0 $CR_OM $(python3 -c "print($CR_WB+$S_WB)") $CR_NS")
JOBLIST+=("WBm_${TAGSFX} $CR_H0 $CR_OM $(python3 -c "print($CR_WB-$S_WB)") $CR_NS")
JOBLIST+=("NSp_${TAGSFX} $CR_H0 $CR_OM $CR_WB $(python3 -c "print($CR_NS+$S_NS)")")
JOBLIST+=("NSm_${TAGSFX} $CR_H0 $CR_OM $CR_WB $(python3 -c "print($CR_NS-$S_NS)")")

if [ "$LEG" = pol ]; then cd "$BW"; else cd "$R7846"; fi

TODO=()
for j in "${JOBLIST[@]}"; do
  set -- $j
  if [ "$LEG" = pol ]; then [ -s "$OUT/cr_$1.npz" ] || TODO+=("$j")
  else [ -s "$OUT/cr_$1.json" ] || TODO+=("$j"); fi
done
echo "  leg=$LEG  MNU=$MNU  ${#JOBLIST[@]} point(s) in the list, ${#TODO[@]} outstanding, into $OUT"
[ ${#TODO[@]} -gt 0 ] || { echo "  nothing outstanding"; exit 0; }
JOBLIST=("${TODO[@]}")

START=$SECONDS
MAXB=${MAXB:-0}; B=0
i=0
while [ $i -lt ${#JOBLIST[@]} ]; do
  pids=()
  for _ in $(seq 1 "$JOBS"); do
    [ $i -lt ${#JOBLIST[@]} ] || break
    set -- ${JOBLIST[$i]}
    if [ "$LEG" = pol ]; then run_pol "$1" "$2" "$3" "$4" "$5" & else run_pp "$1" "$2" "$3" "$4" "$5" & fi
    pids+=($!)
    i=$((i+1))
  done
  for p in "${pids[@]}"; do wait "$p"; done
  B=$((B+1))
  echo "  --- batch $B done, $((SECONDS-START))s elapsed in this invocation"
  if [ "$MAXB" -gt 0 ] && [ "$B" -ge "$MAXB" ]; then echo "  stopping after $B batch(es), as asked"; break; fi
done
echo "ALL DONE in $((SECONDS-START))s"
