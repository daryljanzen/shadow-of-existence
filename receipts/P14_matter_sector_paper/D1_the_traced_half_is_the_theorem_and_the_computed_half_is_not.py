"""D1 — WHAT THE INDEX THEOREM RETURNS ON A CLOSED LEAF, AND WHAT COUNTS THE GENERATIONS.

DIFFERENTIAL-TOPOLOGY / INDEX-THEORY FIELD BAKE, probe D1.

The model: a one-dimensional Dirac-type operator D = d/dtheta + W on a circle standing for one
closed leaf, zero modes psi_+ ~ exp(-int W) and psi_- ~ exp(+int W).  A wall is a sign change of
W.  The file name records the question the probe was built to ask -- which half of the index
theorem the count uses -- and the answer the model gives is the one below.

  1. ON A CLOSED DOMAIN THE CROSSINGS ALTERNATE.  W = sin(n theta) has n rising walls (W from - to
     +, where exp(-int W) binds a + mode) and n falling walls (W from + to -, where exp(+int W)
     binds a - mode).  So the closed leaf carries n modes of each chirality and the index the
     theorem returns is 0.  That is P14 sec:count's closed bead: each matter wall's + mode beside
     the reversed wall's - mode, its R-partner, the zero being the matter/antimatter balance.
  2. THE GENERATION COUNT IS THE NUMBER OF RISING WALLS -- the sum of the walls' LOCAL indices,
     +1 at each rising wall, read from the signs of W on either side and from nothing else.
  3. DEFORMATIONS KEEPING THE SIGNS LEAVE BOTH COUNTS FIXED; destroying walls moves them.  So the
     wall structure is a load-bearing hypothesis, and a receipt in which the count never moved
     would be measuring nothing.
  4. The local count tracks the wall number term by term, n = 1..7.

The computation on P14's own operator and bead -- the leaf measure, the l^(-2/3) wall, random
core deformations, both spin structures, the Nariai member -- is
P14_the_three_are_gapped_wall_indices_and_the_closed_bead_balances_them; this probe is the
smooth model of the same statement.

Written r3610 by node 60, index-theory bake.  Stated for reversal.
"""
import numpy as np

FAIL = []
def check(label, got, want):
    ok = got == want
    print(f"    [{'ok' if ok else 'FAIL'}]  {label}   got={got!r} want={want!r}")
    if not ok:
        FAIL.append(label)

N = 4096
theta = np.linspace(0.0, 2.0 * np.pi, N, endpoint=False)
dth = theta[1] - theta[0]

def superpotential(nwalls, phase=0.0, amp=1.0, wobble=0.0):
    """W with `nwalls` RISING and `nwalls` FALLING sign changes on the circle.

    ⛔ r3610: a first draft used sin(n*theta/2), which is not periodic on [0,2pi) for odd n and
    realised 2 rising walls when asked for 3.  *** The model has to REALISE the structure it
    claims to model, and the count is what caught it. ***  `wobble` adds a sign-keeping
    deformation: amp*(1 + 0.6 tanh(wobble*cos 5theta)) is positive, so it never moves a wall.
    """
    return amp * np.sin(nwalls * theta + phase) * (1 + 0.6*np.tanh(wobble*np.cos(5*theta)))

def wall_modes(W):
    """The bound modes on the closed domain, located at the walls.  exp(-int W) has a MAXIMUM at
    each rising wall (W from - to +), where a + mode is bound; exp(+int W) at each falling wall,
    where a - mode is bound.  Counted from the realised profile, never assumed."""
    # ⛔ r3610: a first detector counted an exact zero sample AND the crossing beside it.
    #   *** Count each crossing ONCE: carry the last nonzero sign forward. ***
    sgn = np.sign(W)
    last = sgn[np.nonzero(sgn)[0][0]] if np.any(sgn) else 1.0
    filled = np.empty_like(sgn)
    for i, v in enumerate(sgn):
        if v != 0:
            last = v
        filled[i] = last
    nxt = np.roll(filled, -1)
    rising = int(np.sum((filled < 0) & (nxt > 0)))
    falling = int(np.sum((filled > 0) & (nxt < 0)))
    return rising, falling

print("=" * 78)
print("D1 — THE CLOSED LEAF RETURNS ZERO; THE GENERATIONS ARE THE RISING WALLS")
print("=" * 78)

print("\nVERDICT 1 — THE CLOSED DOMAIN.  Three walls each way, computed from the realised profile.")
kp, km = wall_modes(superpotential(3))
print(f"    three-wall W: + modes = {kp}, - modes = {km}, closed-domain index = {kp - km}")
check("+ modes at the three rising walls", kp, 3)
check("- modes at the three falling walls, their R-partners", km, 3)
check("the closed-domain index is 0: the matter/antimatter balance", kp - km, 0)
F = np.cumsum(superpotential(3)) * dth
check("int W closes around the circle, so both exponentials are single-valued (to 1e-9)",
      round(float(abs(F[-1])), 9), 0.0)

print("\nVERDICT 2 — THE GENERATION COUNT IS THE SUM OF THE RISING WALLS' LOCAL INDICES.")
local = [int(0.5*(np.sign(np.sin(3*t + 1e-3)) - np.sign(np.sin(3*t - 1e-3))))
         for t in np.arange(3) * 2*np.pi/3]
print(f"    local index at each rising wall theta = 0, 120, 240 deg: {local}")
check("each rising wall contributes +1 and the three sum to 3", (local, sum(local)), ([1, 1, 1], 3))

print("\nVERDICT 3 — DEFORM, KEEPING THE SIGNS; then destroy walls.")
seen = sorted({wall_modes(superpotential(3, phase=ph, amp=a, wobble=w))
               for ph in np.linspace(0.0, 2.0*np.pi, 40) for a in (0.3, 1.0, 3.7) for w in (0.0, 2.5)})
print(f"    240 deformations (phase x amplitude x sign-keeping wobble): (+, -) counts observed {seen}")
check("the counts do not move under sign-keeping deformation", seen, [(3, 3)])
for n, want in ((1, (1, 1)), (5, (5, 5))):
    got = wall_modes(superpotential(n))
    print(f"    {n}-wall W -> (+, -) = {got}")
    check(f"{n} walls gives {want}", got, want)

print("\nVERDICT 4 — THE LOCAL COUNT TRACKS THE WALL NUMBER AND NOTHING ELSE.")
observed = [wall_modes(superpotential(n))[0] for n in range(1, 8)]
print(f"    rising walls for n = 1..7: {observed}")
check("the rising-wall count IS the wall number, term by term", observed, [1, 2, 3, 4, 5, 6, 7])

print("\n" + "=" * 78)
print("  WHAT THIS ESTABLISHES:")
print("    * on the closed leaf the index the theorem returns is 0, as n - n: each + mode has its")
print("      - partner at the reversed wall;")
print("    * the generation count is the sum of the rising walls' local indices, fixed by the signs")
print("      of W on either side of each wall and invariant under every deformation keeping them.")
if FAIL:
    print(f"\n  VERDICT: {len(FAIL)} CHECK(S) FAILED")
    for f in FAIL:
        print("   ", f)
    raise SystemExit(1)
print("  VERDICT: ALL PASS.")
print("=" * 78)
