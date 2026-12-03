#!/bin/bash
# r7942+60, on order `r7941` item ①: ** TWO POINTS AT `PRIMNORM = 0`, AT THE BANKED OFFSETS' OWN SWITCHES. **
#
# ⚑ NOT RETYPED: `r7870`'s `gen_phiphi_nufd_only.sh` `run()` and centres, with ONE switch removed --
#   `PRIMNORM` is not exported, so `phiphi.py:54`'s default OFF path is taken.  Everything else is
#   the switch set the banked `nufd_only` offsets were generated at.  ⇒ A difference between these
#   bandpowers and the banked ones is THE PRIMORDIAL NORMALISATION and nothing else.
#
# ⛔ WHY TWO AND NOT ONE.  The order says one spectrum settles it, and one does settle whether the
#   factor is THERE.  Two settle whether it carries the file's OWN `ns`, which is the whole of the
#   question: `S000` sits at `ns = 0.965` and `NSp` at `0.985`, so the ratio of the two implied
#   factors must be `k_p^(0.965 - 0.985) = 0.05^(-0.02)` EXACTLY if the factor is formed per file,
#   and `1` exactly if it is a single constant.  One point cannot tell those apart.
#
# ⚑ OUTPUT IS KEYED BY CONFIGURATION: `…_nufd_only_rel`, because a relative grid standing in for an
#   absolute one is the substitution `r7924` found had already happened once.
#
# ⌗ THREADS ARE PINNED TO ONE PER PROCESS, at `r7941` ③'s instruction: `r7940` measured four
#   processes on four cores thrashing at 0.92 of a core each, and the same batch finishing in 34
#   minutes once each was held to one thread.
set -u
ETAREF=${ETAREF:-4000}
OUT=${PPOUT:-"$(cd "$(dirname "$0")/../bank" && pwd)/phiphi_grid_eta${ETAREF}_bvel1_nufd_only_rel"}
export ETAREF
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1
JOBS=${JOBS:-2}
mkdir -p "$OUT"
cd "$(cd "$(dirname "$0")/.." && pwd)"/r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers

LC_H0=67.40; LC_OM=0.3150; LC_WB=0.0224; LC_NS=0.965
S_NS=0.020

run() {   # run <arm> <tag> <MNU> <H0> <OM> <WB> <NS>
  local arm=$1 tag=$2 mnu=$3 h0=$4 om=$5 wb=$6 ns=$7
  #: ⛔ `PRIMNORM` is ABSENT from this env, deliberately: that is the whole experiment.
  env BVEL=1 NUFD=1 PPARM="$arm" PPTAG="$tag" PPOUT="$OUT" ARM=lcdm LH0="$h0" LOM="$om" WBH2="$wb" NS="$ns" \
      MNU="$mnu" HIER=1 LMAXL=2000 LSTEP=8 NOPROJ=1 \
      python3 phiphi_point.py > "$OUT/${arm}_${tag}.log" 2>&1
  echo "  $arm $tag rc=$?" >> "$OUT/done.txt"
  tail -1 "$OUT/${arm}_${tag}.log"
}

JOBLIST=()
JOBLIST+=("lcdm S000 0.00 $LC_H0 $LC_OM $LC_WB $LC_NS")
JOBLIST+=("lcdm NSp 0.00 $LC_H0 $LC_OM $LC_WB $(python3 -c "print($LC_NS+$S_NS)")")

TODO=()
for j in "${JOBLIST[@]}"; do set -- $j; [ -s "$OUT/$1_$2.json" ] || TODO+=("$j"); done
echo "  ${#JOBLIST[@]} point(s) in the list, ${#TODO[@]} outstanding"
[ ${#TODO[@]} -eq 0 ] && { echo "  nothing outstanding"; exit 0; }
JOBLIST=("${TODO[@]}")

i=0
while [ $i -lt ${#JOBLIST[@]} ]; do
  for ((n=0; n<JOBS && i<${#JOBLIST[@]}; n++, i++)); do
    set -- ${JOBLIST[$i]}
    run "$@" &
  done
  wait
done
echo "ALL DONE"
echo "  relative points: $(ls "$OUT"/*.json 2>/dev/null | wc -l)"
