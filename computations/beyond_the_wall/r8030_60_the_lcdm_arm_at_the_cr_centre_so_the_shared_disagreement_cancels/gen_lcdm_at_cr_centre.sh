#!/bin/bash
# r8030+60, on order `r8029` (69) item ①: ** THE `lcdm` ARM AT THE `cr` CENTRE, Σ = 0 AND Σ = 0.30,
# POLARISATION AND LENSING. **  Four solves.  Nothing is read from them in this revision.
#
# ⚑ WHY THESE FOUR POINTS EXIST.  The CR arm and the `lcdm` control run through ONE instrument, so
#   whatever that instrument does differently from CAMB at zero sum it does to BOTH arms to first
#   order.  `δ_phys = δ_cr − δ_lcdm` taken AT IDENTICAL PARAMETERS therefore removes the shared part
#   by construction -- but only if the `lcdm` arm has been solved at the `cr` arm's OWN centre, and
#   it never has.  These are that missing half.  ⛔ No limit is read here; see `PREDICTION.md`.
#
# ⚑ NOT RETYPED: every switch, the centre and the sum tag convention are `r7884`'s own
#   `gen_pol_nuhier.sh` / `gen_phiphi_nuhier.sh` `run()`, and the explicit `DNEFF` is `r8028`'s.
#   THREE things differ, each on purpose:
#     ⒜ the ARM is `lcdm` while the CENTRE is the `cr` arm's -- the whole point of the revision;
#     ⒝ the output PREFIX is `lcdmatcr`, not `lcdm`, so no reader can mistake one of these for a
#        point of the control's own ladder.  `PPARM` is a LABEL inside `phiphi_point.py:81` and does
#        not choose the arm, which `ARM` does, so the relabel changes no number;
#     ⒞ `S000` is solved with `NUHIER=0`.  That is EXACT, not a shortcut: `ACOUSTIC_two_arm.py:
#        1098-1100` refuses `NUHIER=1` at `MNU == 0`, and `:358-359` resolves `NUFD` itself to
#        `False` at `MNU == 0`, so at zero sum there is no massive species for a hierarchy to carry.
#        The banked ladder records exactly this split -- `pol_grid_bvel1_nufd_only_r8002/
#        lcdm_S000.npz` reads `NUFD=False NUHIER=False` though its generator asked for `NUFD=1`.
#
# ⛭ THE INSTRUMENT'S BYTES, AND WHY NO FIFTH SOLVE IS SPENT ON THEM.  The ladder these will be
#   subtracted against was solved on blob `3b163851`; `r8028`'s `lcdm_S015ctl` MEASURED that
#   `d3ccd438` reproduces a node of it.  This tree is `2d45dc85`, and `d3ccd438 → 2d45dc85` is
#   `+24/-8` lines of which ZERO are non-comment.  *A diff that looks inert is not a measurement
#   that it is* -- so the receipt MEASURES it, by comparing the two blobs' PARSED SYNTAX TREES,
#   which is a statement about the program that runs where a line count is one about the file.
#
# ⚑ OUTPUT IS KEYED BY CONFIGURATION, in the DIRECTORY and in the TAG.
# ⚑ IDEMPOTENT: a completed point is skipped.  ⚠ A leg is NOT checkpointed, so `MAXB` runs one
#   batch per invocation and each point is committed as it lands, with its own wall time.
set -u
LEG=${LEG:-pol}                     # pol | pp
#: ⌗ r8008 ② measured: pol runs three-wide, lensing ONE-wide.  Two here because the list is two.
JOBS=${JOBS:-2}
BW="$(cd "$(dirname "$0")/.." && pwd)"
R7846="$BW/r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers"
ETAREF=${ETAREF:-4000}; export ETAREF

#: the matched setting, typed rather than defaulted -- r8018 ⓪
DNEFF=${DNEFF:-0.04437234493939579}

#: r7884's own cr centre, gen_pol_nuhier.sh:29 -- the ARM below is lcdm, the CENTRE is this
CR_H0=68.570730; CR_OM=0.291246; CR_WB=0.021643; CR_NS=1.015066

if [ "$LEG" = pol ]; then
  OUT=${OUT:-"$BW/bank/pol_grid_bvel1_lcdmatcr_r8030"}
else
  OUT=${OUT:-"$BW/bank/phiphi_grid_eta${ETAREF}_bvel1_primnorm1_lcdmatcr_r8030"}
fi
mkdir -p "$OUT"

#: ⌗ the hierarchy switch is per-POINT and not per-directory, because the zero sum cannot carry it.
hier_of() { [ "$1" = "0.00" ] && echo 0 || echo 1; }

run_pol() {   # run_pol <name> <tag> <MNU> <H0> <OM> <WB> <NS>
  local name=$1 tag=$2 mnu=$3 h0=$4 om=$5 wb=$6 ns=$7
  local f="$OUT/${name}_${tag}.npz" nh; nh=$(hier_of "$mnu")
  if [ -s "$f" ]; then echo "  [have] $name $tag"; return 0; fi
  local t0=$SECONDS
  env BVEL=1 NUFD=1 NUHIER="$nh" NQ=12 LMAXNU=12 QMAXNU=20 ARM=lcdm \
      LH0="$h0" LOM="$om" WBH2="$wb" NS="$ns" MNU="$mnu" \
      DNEFF="$DNEFF" HIER=1 LMAXL=2000 LSTEP=8 \
      SAVE="$OUT/${name}_${tag}_tt.npz" POLSAVE="$f" \
      python3 ACOUSTIC_two_arm.py > "$OUT/${name}_${tag}.log" 2>&1
  echo "  $name $tag nuhier=$nh rc=$? wall=$((SECONDS-t0))s" >> "$OUT/done.txt"
  echo "  [done] $name $tag  $((SECONDS-t0))s"
}

run_pp() {    # run_pp <name> <tag> <MNU> <H0> <OM> <WB> <NS>
  local name=$1 tag=$2 mnu=$3 h0=$4 om=$5 wb=$6 ns=$7
  local f="$OUT/${name}_${tag}.json" nh; nh=$(hier_of "$mnu")
  if [ -s "$f" ]; then echo "  [have] $name $tag"; return 0; fi
  local t0=$SECONDS
  env BVEL=1 NUFD=1 NUHIER="$nh" NQ=12 LMAXNU=12 QMAXNU=20 PRIMNORM=1 \
      PPARM="$name" PPTAG="$tag" PPOUT="$OUT" ARM=lcdm \
      LH0="$h0" LOM="$om" WBH2="$wb" NS="$ns" MNU="$mnu" \
      DNEFF="$DNEFF" HIER=1 LMAXL=2000 LSTEP=8 NOPROJ=1 \
      python3 phiphi_point.py > "$OUT/${name}_${tag}.log" 2>&1
  echo "  $name $tag nuhier=$nh rc=$? wall=$((SECONDS-t0))s" >> "$OUT/done.txt"
  echo "  [done] $name $tag  $((SECONDS-t0))s"
}

JOBLIST=()
JOBLIST+=("lcdmatcr S000 0.00 $CR_H0 $CR_OM $CR_WB $CR_NS")
JOBLIST+=("lcdmatcr S030 0.30 $CR_H0 $CR_OM $CR_WB $CR_NS")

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
