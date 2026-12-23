#!/bin/bash
# r8008+60, on order `r8007` item ②: ** THE EIGHT DIRECTIONS RE-SOLVED AT Σ = 0.30, BOTH lcdm GRIDS. **
#
# ⚑ NOT RETYPED: the polarisation leg is `r7884`'s own `gen_pol_nuhier.sh` `run()` and the lensing
#   leg is its `gen_phiphi_nuhier.sh` `run()`, each unchanged, with ONE thing different -- the sum
#   is `0.30` instead of `0.00` and the tag says so.  *Both of those generators state in their own
#   headers that the eight directions are carried from the zero-sum grid "without approximation"
#   because the hierarchy is inert at zero sum.  That is true of the HIERARCHY and it is what this
#   item does not dispute.  What cc66's `r8005` measured is the other half of the sentence: the
#   directions are carried to every NONZERO sum too, where the hierarchy is NOT inert, and the
#   response they carry is a Σ = 0 response.*
#
# ⛭ ONLY THE `lcdm` ARM IS HERE, AND THE ORDER SAYS SO: "your eight directions re-solved at Σ = 0.30
#   for each arm (lcdm polarisation and lensing)".  The two legs ARE the two grids.  *The `cr` arm's
#   own directions are a separate 8, not ordered here and not run here.*
#
# ⚑ OUTPUT IS KEYED BY CONFIGURATION, in the DIRECTORY and in the TAG.
# ⚑ IDEMPOTENT: a completed point is skipped.  ⚠ A leg is NOT checkpointed -- a killed leg loses all
#   of its work, which `r7884`'s COST.md recorded the hard way.
set -u
LEG=${LEG:-pol}                     # pol | pp
JOBS=${JOBS:-4}
MNU=${MNU:-0.30}
TAGSFX=${TAGSFX:-S030}
BW="$(cd "$(dirname "$0")/.." && pwd)"
R7884="$(echo "$BW"/r7884_60_*)"
R7846="$BW/r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers"
ETAREF=${ETAREF:-4000}; export ETAREF

LC_H0=67.40; LC_OM=0.3150; LC_WB=0.0224; LC_NS=0.965
S_H0=2.0; S_OM=0.0150; S_WB=0.0008; S_NS=0.020

if [ "$LEG" = pol ]; then
  OUT=${OUT:-"$BW/bank/pol_grid_bvel1_nuhier_dirs_${TAGSFX}_r8008"}
else
  OUT=${OUT:-"$BW/bank/phiphi_grid_eta${ETAREF}_bvel1_primnorm1_nuhier_dirs_${TAGSFX}_r8008"}
fi
mkdir -p "$OUT"

run_pol() {   # run_pol <tag> <H0> <OM> <WB> <NS>
  local tag=$1 h0=$2 om=$3 wb=$4 ns=$5
  local f="$OUT/lcdm_${tag}.npz"
  if [ -s "$f" ]; then echo "  [have] lcdm $tag"; return 0; fi
  local t0=$SECONDS
  env BVEL=1 NUFD=1 NUHIER=1 NQ=12 LMAXNU=12 QMAXNU=20 ARM=lcdm LH0="$h0" LOM="$om" WBH2="$wb" NS="$ns" MNU="$MNU" \
      HIER=1 LMAXL=2000 LSTEP=8 \
      SAVE="$OUT/lcdm_${tag}_tt.npz" POLSAVE="$f" \
      python3 ACOUSTIC_two_arm.py > "$OUT/lcdm_${tag}.log" 2>&1
  echo "  lcdm $tag rc=$? wall=$((SECONDS-t0))s" >> "$OUT/done.txt"
  echo "  [done] lcdm $tag  $((SECONDS-t0))s"
}

run_pp() {    # run_pp <tag> <H0> <OM> <WB> <NS>
  local tag=$1 h0=$2 om=$3 wb=$4 ns=$5
  local f="$OUT/lcdm_${tag}.json"
  if [ -s "$f" ]; then echo "  [have] lcdm $tag"; return 0; fi
  local t0=$SECONDS
  env BVEL=1 NUFD=1 NUHIER=1 NQ=12 LMAXNU=12 QMAXNU=20 PRIMNORM=1 PPARM=lcdm PPTAG="$tag" PPOUT="$OUT" \
      ARM=lcdm LH0="$h0" LOM="$om" WBH2="$wb" NS="$ns" MNU="$MNU" \
      HIER=1 LMAXL=2000 LSTEP=8 NOPROJ=1 \
      python3 phiphi_point.py > "$OUT/lcdm_${tag}.log" 2>&1
  echo "  lcdm $tag rc=$? wall=$((SECONDS-t0))s" >> "$OUT/done.txt"
  echo "  [done] lcdm $tag  $((SECONDS-t0))s"
}

JOBLIST=()
JOBLIST+=("H0p_${TAGSFX} $(python3 -c "print($LC_H0+$S_H0)") $LC_OM $LC_WB $LC_NS")
JOBLIST+=("H0m_${TAGSFX} $(python3 -c "print($LC_H0-$S_H0)") $LC_OM $LC_WB $LC_NS")
JOBLIST+=("OMp_${TAGSFX} $LC_H0 $(python3 -c "print($LC_OM+$S_OM)") $LC_WB $LC_NS")
JOBLIST+=("OMm_${TAGSFX} $LC_H0 $(python3 -c "print($LC_OM-$S_OM)") $LC_WB $LC_NS")
JOBLIST+=("WBp_${TAGSFX} $LC_H0 $LC_OM $(python3 -c "print($LC_WB+$S_WB)") $LC_NS")
JOBLIST+=("WBm_${TAGSFX} $LC_H0 $LC_OM $(python3 -c "print($LC_WB-$S_WB)") $LC_NS")
JOBLIST+=("NSp_${TAGSFX} $LC_H0 $LC_OM $LC_WB $(python3 -c "print($LC_NS+$S_NS)")")
JOBLIST+=("NSm_${TAGSFX} $LC_H0 $LC_OM $LC_WB $(python3 -c "print($LC_NS-$S_NS)")")

if [ "$LEG" = pol ]; then cd "$BW"; else cd "$R7846"; fi

TODO=()
for j in "${JOBLIST[@]}"; do
  set -- $j
  if [ "$LEG" = pol ]; then [ -s "$OUT/lcdm_$1.npz" ] || TODO+=("$j")
  else [ -s "$OUT/lcdm_$1.json" ] || TODO+=("$j"); fi
done
echo "  leg=$LEG  MNU=$MNU  ${#JOBLIST[@]} point(s) in the list, ${#TODO[@]} outstanding, into $OUT"
[ ${#TODO[@]} -gt 0 ] || { echo "  nothing outstanding"; exit 0; }
JOBLIST=("${TODO[@]}")

START=$SECONDS
# ⚠ MAXB: stop after this many batches.  *The runner this session has kills a background job at a
#   fixed wall limit, and a leg is not checkpointed, so a batch that straddles the limit loses every
#   point in it.  One batch per invocation keeps the loss at zero.*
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
