#!/bin/bash
# r7940+60, on order `r7939` item ①: ** THE FOUR PARAMETER-OFFSET DIRECTIONS RE-SOLVED AT Σ = 0.30. **
#
# ⚑ NOT RETYPED: this is `r7884`'s own `gen_phiphi_nuhier.sh` -- its `run()`, its centres, its step
#   sizes, its batching and its idempotence -- with ONE change: the offset points that the landed
#   grid runs at `MNU = 0.00` are run here at `MNU = 0.30` instead.  The offset lines themselves are
#   `r7870`'s `gen_phiphi_nufd_only.sh` lines with `0.00` replaced by `0.30`.  So a difference
#   between these points and the carried ones is THE SUM and not the method.
#
# ⛔ WHY THIS IS NOT A SHORTCUT AND NOT A REPAIR.  `model6.Model6.__init__` builds the parameter
#   responses as `pp_g[k] = (g[kp] - g[km]) / 2 / g['S000']` and carries them Σ-INDEPENDENTLY --
#   the separable approximation.  Every `kp`/`km` in the bank the limit reads is at `MNU = 0.00`,
#   and `r7884`'s own generator says why: at a zero sum the hierarchy is provably inert, so the
#   offsets are carried from the landed grid WITHOUT approximation *as spectra*.  That argument is
#   about the HIERARCHY SWITCH and it is sound.  It says nothing about whether the RESPONSE those
#   spectra define is the same response at a nonzero sum, which is a different question and the one
#   `r7939` ① orders measured.  ⇒ These eight points answer only that question.  They are NOT
#   wired into the limit and the bank the limit reads is not touched: `r7939` ④ says do not repair
#   yet.
#
# ⚑ OUTPUT IS KEYED BY CONFIGURATION, in the DIRECTORY and not only in a log -- and the key says
#   `off030`, because an offset grid at a nonzero sum standing in for the carried one is exactly
#   the substitution this revision exists to measure.
set -u
ETAREF=${ETAREF:-4000}
OUT=${PPOUT:-"$(cd "$(dirname "$0")/../bank" && pwd)/phiphi_grid_eta${ETAREF}_bvel1_primnorm1_nuhier_off030"}
export ETAREF
JOBS=${JOBS:-4}
MAXB=${MAXB:-99}
mkdir -p "$OUT"
cd "$(cd "$(dirname "$0")/.." && pwd)"/r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers

CR_H0=68.570730; CR_OM=0.291246; CR_WB=0.021643; CR_NS=1.015066
LC_H0=67.40;     LC_OM=0.3150;   LC_WB=0.0224;   LC_NS=0.965
S_H0=2.0; S_OM=0.0150; S_WB=0.0008; S_NS=0.020

run() {   # run <arm> <tag> <MNU> <H0> <OM> <WB> <NS>
  local arm=$1 tag=$2 mnu=$3 h0=$4 om=$5 wb=$6 ns=$7
  if [ "$arm" = cr ]; then
    env BVEL=1 NUFD=1 NUHIER=1 NQ=12 LMAXNU=12 QMAXNU=20 PRIMNORM=1 PPARM="$arm" PPTAG="$tag" PPOUT="$OUT" ARM=cr CRH0="$h0" CROM="$om" WBH2="$wb" NS="$ns" \
        MNU="$mnu" HIER=1 LEAFGEOM=1 LEAFSCALES=1 LMAXL=2000 LSTEP=8 ZSTART=3e7 NOPROJ=1 \
        python3 phiphi_point.py > "$OUT/${arm}_${tag}.log" 2>&1
  else
    env BVEL=1 NUFD=1 NUHIER=1 NQ=12 LMAXNU=12 QMAXNU=20 PRIMNORM=1 PPARM="$arm" PPTAG="$tag" PPOUT="$OUT" ARM=lcdm LH0="$h0" LOM="$om" WBH2="$wb" NS="$ns" \
        MNU="$mnu" HIER=1 LMAXL=2000 LSTEP=8 NOPROJ=1 \
        python3 phiphi_point.py > "$OUT/${arm}_${tag}.log" 2>&1
  fi
  echo "  $arm $tag rc=$?" >> "$OUT/done.txt"
  tail -1 "$OUT/${arm}_${tag}.log"
}

JOBLIST=()
for arm in lcdm cr; do
  if [ "$arm" = cr ]; then h0=$CR_H0; om=$CR_OM; wb=$CR_WB; ns=$CR_NS
  else h0=$LC_H0; om=$LC_OM; wb=$LC_WB; ns=$LC_NS; fi
  #: ⌗ *the TILT and the BARYON DENSITY only.  `r7939` ① names `n_s`, and `omega_b` because its
  #: lensing factor is built the same way at `Σ = 0` -- the same two lines of
  #: `Model6.__init__`, over the same `b0`.  `H0` and `Omega_m` are left carried: the order does
  #: not ask for them and eight points is what the box will run inside one window.*
  JOBLIST+=("$arm WBp030 0.30 $h0 $om $(python3 -c "print($wb+$S_WB)") $ns")
  JOBLIST+=("$arm WBm030 0.30 $h0 $om $(python3 -c "print($wb-$S_WB)") $ns")
  JOBLIST+=("$arm NSp030 0.30 $h0 $om $wb $(python3 -c "print($ns+$S_NS)")")
  JOBLIST+=("$arm NSm030 0.30 $h0 $om $wb $(python3 -c "print($ns-$S_NS)")")
done

TODO=()
for j in "${JOBLIST[@]}"; do set -- $j; [ -s "$OUT/$1_$2.json" ] || TODO+=("$j"); done
echo "  ${#JOBLIST[@]} point(s) in the list, ${#TODO[@]} outstanding"
#: ⛔ *guarded BEFORE the `:-` expansion: see `r7884`'s note.  `("${TODO[@]:-}")` on an empty array
#: yields ONE EMPTY element and the dispatch loop then calls `run` with no arguments.*
[ ${#TODO[@]} -eq 0 ] && { echo "  nothing outstanding"; exit 0; }
JOBLIST=("${TODO[@]}")

b=0
i=0
while [ $i -lt ${#JOBLIST[@]} ]; do
  b=$((b+1))
  for ((n=0; n<JOBS && i<${#JOBLIST[@]}; n++, i++)); do
    set -- ${JOBLIST[$i]}
    run "$@" &
  done
  wait
  if [ $b -ge $MAXB ]; then echo "  stopping after $b batch(es), as asked"; break; fi
done
echo "ALL DONE"
echo "  lensing-bandpower points: $(ls "$OUT"/*.json 2>/dev/null | wc -l)"
