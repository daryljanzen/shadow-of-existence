#!/bin/bash
# r8028+60, on order `r8027` (69) item ②: ** ONE BASE-LADDER NODE AT Σ = 0.10, BOTH ARMS AND BOTH
# LEGS. **  Four solves, plus ONE control re-solve.  Nothing is read from them in this revision.
#
# ⚑ NOT RETYPED: every switch, both arms' centres and the sum tag convention are `r7884`'s own
#   `gen_pol_nuhier.sh` and `gen_phiphi_nuhier.sh` `run()`, unchanged.  TWO things differ:
#     ⒜ the sum is `0.10`, tagged `S010`, named in `PREDICTION.md` before anything ran;
#     ⒝ `DNEFF` is passed EXPLICITLY, as `r8018`'s `⓪` requires of any new point -- a point whose
#        setting comes from a default is a point whose setting moves when the default does.  The
#        banked `_r8002` ladder records this same literal on the `pol` leg; on the `pp` leg it
#        records env strings only, so typing it ADDS a recorded key there and changes NO number
#        (the instrument resolves the unset knob to `NEFF_DEFAULT - _n0_file`, which is this value).
#
# ⛭⛭ ** THE CONTROL, AND WHY IT IS HERE RATHER THAN ASSERTED. **  The ladder these points join was
#   solved on instrument blob `3b163851` (`8b49949ab`); this tree's is `d3ccd438` (`b8897721b`).
#   ONE commit separates them and its whole diff is `+19` lines INSIDE `_SWITCH_SNAPSHOT` -- four
#   recorded parameter keys and their comment, no line on any physics path.  ⇒ *A diff that looks
#   inert is not a measurement that it is, so `lcdm_S015_ctl` re-solves an EXISTING ladder node on
#   THIS tree and the revision reports its agreement with the banked one.  If it does not reproduce,
#   the Σ = 0.10 node is not on the ladder and the revision says so instead of using it.*
#
# ⛔ NO LIMIT IS READ FROM THESE POINTS.  The order gives the node to `⒥` so that `⒤` has a locus;
#   ⚠ and `PREDICTION.md` registers what the node CANNOT deliver: the instrument carries three EQUAL
#   eigenstates of `Σ/3` at every sum (`ACOUSTIC_two_arm.py:1095`), so no choice of sum gives it the
#   two CAMB's `'normal'` build carries here.  The node is the LOCUS, not the agreement.
#
# ⚑ OUTPUT IS KEYED BY CONFIGURATION, in the DIRECTORY and in the TAG.
# ⚑ IDEMPOTENT: a completed point is skipped.  ⚠ A leg is NOT checkpointed, so `MAXB` runs one
#   batch per invocation and each point is committed as it lands.
set -u
LEG=${LEG:-pol}                     # pol | pp
JOBS=${JOBS:-3}                     # ⌗ r8008 ② measured: pol three-wide, lensing ONE-wide
BW="$(cd "$(dirname "$0")/.." && pwd)"
R7846="$BW/r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers"
ETAREF=${ETAREF:-4000}; export ETAREF

#: the matched setting, typed rather than defaulted
DNEFF=${DNEFF:-0.04437234493939579}

#: r7884's own centres
CR_H0=68.570730; CR_OM=0.291246; CR_WB=0.021643; CR_NS=1.015066
LC_H0=67.40;     LC_OM=0.3150;   LC_WB=0.0224;   LC_NS=0.965

if [ "$LEG" = pol ]; then
  OUT=${OUT:-"$BW/bank/pol_grid_bvel1_nuhier_node010_r8028"}
else
  OUT=${OUT:-"$BW/bank/phiphi_grid_eta${ETAREF}_bvel1_primnorm1_nuhier_node010_r8028"}
fi
mkdir -p "$OUT"

run_pol() {   # run_pol <arm> <tag> <MNU> <H0> <OM> <WB> <NS>
  local arm=$1 tag=$2 mnu=$3 h0=$4 om=$5 wb=$6 ns=$7
  local f="$OUT/${arm}_${tag}.npz"
  if [ -s "$f" ]; then echo "  [have] $arm $tag"; return 0; fi
  local t0=$SECONDS
  if [ "$arm" = cr ]; then
    env BVEL=1 NUFD=1 NUHIER=1 NQ=12 LMAXNU=12 QMAXNU=20 ARM=cr CRH0="$h0" CROM="$om" WBH2="$wb" NS="$ns" MNU="$mnu" \
        DNEFF="$DNEFF" HIER=1 LEAFGEOM=1 LEAFSCALES=1 LMAXL=2000 LSTEP=8 ZSTART=3e7 \
        SAVE="$OUT/${arm}_${tag}_tt.npz" POLSAVE="$f" \
        python3 ACOUSTIC_two_arm.py > "$OUT/${arm}_${tag}.log" 2>&1
  else
    env BVEL=1 NUFD=1 NUHIER=1 NQ=12 LMAXNU=12 QMAXNU=20 ARM=lcdm LH0="$h0" LOM="$om" WBH2="$wb" NS="$ns" MNU="$mnu" \
        DNEFF="$DNEFF" HIER=1 LMAXL=2000 LSTEP=8 \
        SAVE="$OUT/${arm}_${tag}_tt.npz" POLSAVE="$f" \
        python3 ACOUSTIC_two_arm.py > "$OUT/${arm}_${tag}.log" 2>&1
  fi
  echo "  $arm $tag rc=$? wall=$((SECONDS-t0))s" >> "$OUT/done.txt"
  echo "  [done] $arm $tag  $((SECONDS-t0))s"
}

run_pp() {    # run_pp <arm> <tag> <MNU> <H0> <OM> <WB> <NS>
  local arm=$1 tag=$2 mnu=$3 h0=$4 om=$5 wb=$6 ns=$7
  local f="$OUT/${arm}_${tag}.json"
  if [ -s "$f" ]; then echo "  [have] $arm $tag"; return 0; fi
  local t0=$SECONDS
  if [ "$arm" = cr ]; then
    env BVEL=1 NUFD=1 NUHIER=1 NQ=12 LMAXNU=12 QMAXNU=20 PRIMNORM=1 PPARM="$arm" PPTAG="$tag" PPOUT="$OUT" \
        ARM=cr CRH0="$h0" CROM="$om" WBH2="$wb" NS="$ns" MNU="$mnu" \
        DNEFF="$DNEFF" HIER=1 LEAFGEOM=1 LEAFSCALES=1 LMAXL=2000 LSTEP=8 ZSTART=3e7 NOPROJ=1 \
        python3 phiphi_point.py > "$OUT/${arm}_${tag}.log" 2>&1
  else
    env BVEL=1 NUFD=1 NUHIER=1 NQ=12 LMAXNU=12 QMAXNU=20 PRIMNORM=1 PPARM="$arm" PPTAG="$tag" PPOUT="$OUT" \
        ARM=lcdm LH0="$h0" LOM="$om" WBH2="$wb" NS="$ns" MNU="$mnu" \
        DNEFF="$DNEFF" HIER=1 LMAXL=2000 LSTEP=8 NOPROJ=1 \
        python3 phiphi_point.py > "$OUT/${arm}_${tag}.log" 2>&1
  fi
  echo "  $arm $tag rc=$? wall=$((SECONDS-t0))s" >> "$OUT/done.txt"
  echo "  [done] $arm $tag  $((SECONDS-t0))s"
}

JOBLIST=()
JOBLIST+=("lcdm S010 0.10 $LC_H0 $LC_OM $LC_WB $LC_NS")
JOBLIST+=("cr   S010 0.10 $CR_H0 $CR_OM $CR_WB $CR_NS")
#: ⌗ the control is on the POLARISATION leg only -- it tests the INSTRUMENT's bytes, which both legs
#:   share, and the lensing leg costs forty per cent more per point for the same answer.
if [ "$LEG" = pol ]; then
  JOBLIST+=("lcdm S015ctl 0.15 $LC_H0 $LC_OM $LC_WB $LC_NS")
fi

if [ "$LEG" = pol ]; then cd "$BW"; else cd "$R7846"; fi

TODO=()
for j in "${JOBLIST[@]}"; do
  set -- $j
  if [ "$LEG" = pol ]; then [ -s "$OUT/$1_$2.npz" ] || TODO+=("$j")
  else [ -s "$OUT/$1_$2.json" ] || TODO+=("$j"); fi
done
echo "  leg=$LEG  ${#JOBLIST[@]} point(s) in the list, ${#TODO[@]} outstanding, into $OUT"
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
    if [ "$LEG" = pol ]; then run_pol "$1" "$2" "$3" "$4" "$5" "$6" "$7" & else run_pp "$1" "$2" "$3" "$4" "$5" "$6" "$7" & fi
    pids+=($!)
    i=$((i+1))
  done
  for p in "${pids[@]}"; do wait "$p"; done
  B=$((B+1))
  echo "  --- batch $B done, $((SECONDS-START))s elapsed in this invocation"
  if [ "$MAXB" -gt 0 ] && [ "$B" -ge "$MAXB" ]; then echo "  stopping after $B batch(es), as asked"; break; fi
done
echo "ALL DONE in $((SECONDS-START))s"
