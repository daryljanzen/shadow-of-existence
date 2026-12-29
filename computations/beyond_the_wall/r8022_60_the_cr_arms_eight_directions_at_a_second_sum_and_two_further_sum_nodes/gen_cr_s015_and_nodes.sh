#!/bin/bash
# r8022+60, on order `r8021` (69): ** ① THE `cr` ARM'S EIGHT DIRECTIONS AT Σ = 0.15, AND ② TWO
# FURTHER `cr` SUM NODES BETWEEN 0.30 AND 0.60. **  Twenty solves, both legs, nothing read.
#
# ⚑ NOT RETYPED: every switch, the arm's centre and the four step sizes are `r7884`'s own
#   `gen_pol_nuhier.sh` and `gen_phiphi_nuhier.sh` `run()` for the `cr` arm, by way of `r8014`'s
#   `gen_cr_dirs_at_030.sh`, unchanged -- including `LEAFGEOM=1 LEAFSCALES=1 ZSTART=3e7`, which the
#   `lcdm` arm does not carry and which the arm of record does.  THREE things differ from `r8014`'s:
#     ⒜ the sum is `0.15` for `①` and `0.375`/`0.525` for `②`, and the tag says so;
#     ⒝ `MODE=node` runs the arm's CENTRE at a sum, where `MODE=dirs` runs the eight directions;
#     ⒞ `DNEFF` is passed EXPLICITLY on the `ARM=cr` line.
#
# ⛭⛭ WHY `DNEFF` IS PASSED RATHER THAN LEFT TO THE DEFAULT, which already resolves to the same
#   number.  `r8018`'s `⓪` found that NO generator in the corpus ever gave the `cr` arm the knob --
#   every `cr` point in every bank sat at the instrument's default of its day, which is why the
#   polarisation banks split exactly at `r7982+60.5`.  A point whose setting comes from a default is
#   a point whose setting moves when the default does.  ⇒ The order pins `DNEFF =
#   0.04437234493939579`, so it is TYPED here and the point records it, and these twenty stay at
#   `3.044` whatever a later default does.  *Passing it changes no number against the default: the
#   instrument resolves the unset knob to `NEFF_DEFAULT - _n0_file`, which is this literal.*
#
# ⛔ NO LIMIT IS READ FROM THESE POINTS.  The order: *"Read no limit. `cc66`'s `(66)` validates, and
#   reads only if the validation passes."*  This file BANKS and stops.
#
# ⚑ OUTPUT IS KEYED BY CONFIGURATION, in the DIRECTORY and in the TAG.
# ⚑ IDEMPOTENT: a completed point is skipped.  ⚠ A leg is NOT checkpointed -- a killed leg loses all
#   of its work -- so `MAXB` runs ONE batch per invocation and each point is committed as it lands.
set -u
LEG=${LEG:-pol}                     # pol | pp
MODE=${MODE:-dirs}                  # dirs (the eight directions) | node (the arm's centre)
JOBS=${JOBS:-3}                     # ⌗ r8008 ② measured: pol three-wide, lensing ONE-wide
MNU=${MNU:-0.15}
TAGSFX=${TAGSFX:-S015}
BW="$(cd "$(dirname "$0")/.." && pwd)"
R7846="$BW/r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers"
ETAREF=${ETAREF:-4000}; export ETAREF

#: the matched setting the order pins, typed rather than defaulted
DNEFF=${DNEFF:-0.04437234493939579}

#: r7884's own numbers, arm of record and steps
CR_H0=68.570730; CR_OM=0.291246; CR_WB=0.021643; CR_NS=1.015066
S_H0=2.0; S_OM=0.0150; S_WB=0.0008; S_NS=0.020

if [ "$MODE" = dirs ]; then KIND=crdirs_${TAGSFX}; else KIND=crnodes; fi
if [ "$LEG" = pol ]; then
  OUT=${OUT:-"$BW/bank/pol_grid_bvel1_nuhier_${KIND}_r8022"}
else
  OUT=${OUT:-"$BW/bank/phiphi_grid_eta${ETAREF}_bvel1_primnorm1_nuhier_${KIND}_r8022"}
fi
mkdir -p "$OUT"

run_pol() {   # run_pol <tag> <H0> <OM> <WB> <NS> <MNU>
  local tag=$1 h0=$2 om=$3 wb=$4 ns=$5 mnu=$6
  local f="$OUT/cr_${tag}.npz"
  if [ -s "$f" ]; then echo "  [have] cr $tag"; return 0; fi
  local t0=$SECONDS
  env BVEL=1 NUFD=1 NUHIER=1 NQ=12 LMAXNU=12 QMAXNU=20 ARM=cr CRH0="$h0" CROM="$om" WBH2="$wb" NS="$ns" MNU="$mnu" \
      DNEFF="$DNEFF" \
      HIER=1 LEAFGEOM=1 LEAFSCALES=1 LMAXL=2000 LSTEP=8 ZSTART=3e7 \
      SAVE="$OUT/cr_${tag}_tt.npz" POLSAVE="$f" \
      python3 ACOUSTIC_two_arm.py > "$OUT/cr_${tag}.log" 2>&1
  echo "  cr $tag rc=$? wall=$((SECONDS-t0))s" >> "$OUT/done.txt"
  echo "  [done] cr $tag  $((SECONDS-t0))s"
}

run_pp() {    # run_pp <tag> <H0> <OM> <WB> <NS> <MNU>
  local tag=$1 h0=$2 om=$3 wb=$4 ns=$5 mnu=$6
  local f="$OUT/cr_${tag}.json"
  if [ -s "$f" ]; then echo "  [have] cr $tag"; return 0; fi
  local t0=$SECONDS
  env BVEL=1 NUFD=1 NUHIER=1 NQ=12 LMAXNU=12 QMAXNU=20 PRIMNORM=1 PPARM=cr PPTAG="$tag" PPOUT="$OUT" \
      ARM=cr CRH0="$h0" CROM="$om" WBH2="$wb" NS="$ns" MNU="$mnu" \
      DNEFF="$DNEFF" \
      HIER=1 LEAFGEOM=1 LEAFSCALES=1 LMAXL=2000 LSTEP=8 ZSTART=3e7 NOPROJ=1 \
      python3 phiphi_point.py > "$OUT/cr_${tag}.log" 2>&1
  echo "  cr $tag rc=$? wall=$((SECONDS-t0))s" >> "$OUT/done.txt"
  echo "  [done] cr $tag  $((SECONDS-t0))s"
}

JOBLIST=()
if [ "$MODE" = dirs ]; then
  #: ① the eight directions, each ±1 grid step with the other three at the centre
  JOBLIST+=("H0p_${TAGSFX} $(python3 -c "print($CR_H0+$S_H0)") $CR_OM $CR_WB $CR_NS $MNU")
  JOBLIST+=("H0m_${TAGSFX} $(python3 -c "print($CR_H0-$S_H0)") $CR_OM $CR_WB $CR_NS $MNU")
  JOBLIST+=("OMp_${TAGSFX} $CR_H0 $(python3 -c "print($CR_OM+$S_OM)") $CR_WB $CR_NS $MNU")
  JOBLIST+=("OMm_${TAGSFX} $CR_H0 $(python3 -c "print($CR_OM-$S_OM)") $CR_WB $CR_NS $MNU")
  JOBLIST+=("WBp_${TAGSFX} $CR_H0 $CR_OM $(python3 -c "print($CR_WB+$S_WB)") $CR_NS $MNU")
  JOBLIST+=("WBm_${TAGSFX} $CR_H0 $CR_OM $(python3 -c "print($CR_WB-$S_WB)") $CR_NS $MNU")
  JOBLIST+=("NSp_${TAGSFX} $CR_H0 $CR_OM $CR_WB $(python3 -c "print($CR_NS+$S_NS)") $MNU")
  JOBLIST+=("NSm_${TAGSFX} $CR_H0 $CR_OM $CR_WB $(python3 -c "print($CR_NS-$S_NS)") $MNU")
else
  #: ② the two further sum nodes, at the arm's own centre.  ⛭ THE TAG CONVENTION IS EXTENDED to
  #: four digits, because a thousandth does not fit the banked three-digit form (`0.06` -> `S006`).
  JOBLIST+=("S0375 $CR_H0 $CR_OM $CR_WB $CR_NS 0.375")
  JOBLIST+=("S0525 $CR_H0 $CR_OM $CR_WB $CR_NS 0.525")
fi

if [ "$LEG" = pol ]; then cd "$BW"; else cd "$R7846"; fi

TODO=()
for j in "${JOBLIST[@]}"; do
  set -- $j
  if [ "$LEG" = pol ]; then [ -s "$OUT/cr_$1.npz" ] || TODO+=("$j")
  else [ -s "$OUT/cr_$1.json" ] || TODO+=("$j"); fi
done
echo "  leg=$LEG mode=$MODE  ${#JOBLIST[@]} point(s) in the list, ${#TODO[@]} outstanding, into $OUT"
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
    if [ "$LEG" = pol ]; then run_pol "$1" "$2" "$3" "$4" "$5" "$6" & else run_pp "$1" "$2" "$3" "$4" "$5" "$6" & fi
    pids+=($!)
    i=$((i+1))
  done
  for p in "${pids[@]}"; do wait "$p"; done
  B=$((B+1))
  echo "  --- batch $B done, $((SECONDS-START))s elapsed in this invocation"
  if [ "$MAXB" -gt 0 ] && [ "$B" -ge "$MAXB" ]; then echo "  stopping after $B batch(es), as asked"; break; fi
done
echo "ALL DONE in $((SECONDS-START))s"
