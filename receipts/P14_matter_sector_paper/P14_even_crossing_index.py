"""
even_crossing_index.py  --  L5/L6 shared line (built r1328, Arthur): the even-crossing rule on a closed
loop, and where it puts the partners of P14's three wall modes.

P14 sec:count: each vantage's signed radius vanishes twice on its closed bead, at the front and the
back of the throat circle; the second zero, on the conjugate (r<0, 2M<0) branch, reverses the sign
change and binds the opposite chirality.  The three walls are zeros of three DIFFERENT signed radii,
so the rule binds each vantage's bead separately and imposes nothing among the three.

WHAT IS COMPUTED HERE:
  (A) The Jackiw-Rebbi fact: a domain wall in m(x) binds ONE normalizable zero-mode; its chirality
      (sigma_y eigenvalue) is the SIGN of the crossing (m: -to+ binds one sign, +to- the other);
      the conjugate branch grows and is rejected.
  (B) THE EVEN-CROSSING CONSTRAINT: for a continuous SINGLE-VALUED periodic m on a loop S^1, the
      crossing-signs SUM TO ZERO -- m must return to itself, so #(-to+) = #(+to-).  The closed
      loop's net chirality index is 0.
  (C) P14's geometry: vantage j's signed radius on the throat circle is r_j = alpha sin(phi -
      theta_j), single-valued, with two zeros of opposite crossing sign.  Over the three vantages
      the matter walls (one per vantage) carry three modes of one chirality and the reversed walls
      three of the other: each bead balances, 1 - 1, and the generation count is the sum of the
      three matter walls' local indices, 3.
The deformation invariance of those local indices, on P14's own leaf operator, is
P14_the_three_are_gapped_wall_indices_and_the_closed_bead_balances_them."""
import numpy as np
from scipy.integrate import quad

def check(tag,cond): print(f"  [{'PASS' if cond else 'FAIL'}] {tag}"); return bool(cond)
ok=True
print("="*80); print("even_crossing_index -- three same-chirality walls => net index 3, via the branch point")
print("="*80)

# ---- (A) Jackiw-Rebbi: a wall binds ONE normalizable mode, chirality = sign of crossing ----------
# H = -i sigma_x d/dx + m(x) sigma_z ; zero-mode psi = exp(-\int_0^x m) chi_+, chi_+ the sigma_y=+1 eigenspinor.
# tanh wall m(x)=tanh(x): -to+ crossing.  bound branch exp(-\int tanh)=cosh^{-1} normalizable; conj grows.
m_wall=lambda x: np.tanh(x)
amp_bound = lambda x: np.exp(-quad(m_wall,0,x)[0])      # ~ 1/cosh(x): decays both sides -> bound
amp_conj  = lambda x: np.exp(+quad(m_wall,0,x)[0])      # ~ cosh(x): grows -> rejected
ok&=check("JR wall binds a normalizable mode (exp(-int m) ~ 1/cosh -> 0 at +/-inf)",
          amp_bound(6)<1e-2 and amp_bound(-6)<1e-2)
ok&=check("the conjugate branch grows (exp(+int m) ~ cosh -> inf) and is rejected",
          amp_conj(6)>1e2 and amp_conj(-6)>1e2)
# chirality = sign of the crossing: encode chi = +1 for a (-to+) wall, -1 for a (+to-) wall
def wall_chirality(mfun, x0, h=1e-4): return int(np.sign(mfun(x0+h)-mfun(x0-h)))
ok&=check("chirality of the mode = sign of the crossing (m'-sign at the zero)", wall_chirality(m_wall,0)==+1)

# ---- (B) EVEN-CROSSING CONSTRAINT on a single-valued loop: crossing-signs sum to zero -------------
def crossing_signs(mfun, xs):
    vals=mfun(xs); z=[]
    for i in range(len(xs)-1):
        if vals[i]==0 or vals[i]*vals[i+1]<0:               # a sign change between samples
            z.append(int(np.sign(vals[i+1]-vals[i])))
    return z
xs=np.linspace(0,2*np.pi,20001, endpoint=True)
_sig={}                                 # r2376+c54.161: capture only; computes nothing new
# a generic single-valued periodic mass profile with several zeros:
for label,mfun in [("m=sin x (2 zeros)", np.sin),
                   ("m=sin 2x (4 zeros)", lambda x: np.sin(2*x)),
                   ("m=sin x + 0.3 sin 3x (still single-valued)", lambda x: np.sin(x)+0.3*np.sin(3*x))]:
    s=crossing_signs(mfun, xs)
    _sig[label]=s                       # r2376+c54.161: capture only; computes nothing new
    ok&=check(f"single-valued loop {label}: crossing-signs {s} sum to {sum(s)} = 0 (even, alternating)",
              sum(s)==0 and len(s)%2==0)
print("     => on ANY continuous single-valued periodic m, #(-to+)=#(+to-): NET chirality index = 0.")
print("     => a net of 3 (three SAME-sign crossings) is impossible for single-valued m on a simple loop.")

# ---- (C) P14's three vantages: each r_j single-valued on the throat circle, two zeros each --------
phi=np.linspace(0,2*np.pi,20001)
per_vantage=[]
for tj in (0.0, 2*np.pi/3, 4*np.pi/3):
    per_vantage.append(crossing_signs(lambda x, tj=tj: np.sin(x-tj), phi))
ok&=check(f"each vantage's signed radius has two zeros of opposite crossing sign: {per_vantage}",
          all(sorted(s)==[-1,1] for s in per_vantage))
matter=[max(s) for s in per_vantage]; reversed_=[min(s) for s in per_vantage]   # the two zeros of each r_j
ok&=check("each bead balances (1 - 1 = 0); the matter walls' local indices sum to 3",
          all(sum(s)==0 for s in per_vantage) and sum(matter)==3 and sum(reversed_)==-3)
cr_wall_signs=matter
print("="*80)
print("RESULT:", "ALL PASS -- (A) JR one-mode-per-wall, (B) even-crossing => net 0 on a closed loop,"
      "\n         (C) each vantage's bead pairs its matter wall with a reversed wall; the three matter walls give 3." if ok
      else "SOME FAILED -- see above.")
print("="*80)

# --- assertions added r2376+c54.161 (the file carried none: its OK certified only exit 0) ---
# (0) the checks above compute a PASS/FAIL boolean and only PRINT it.  Assert it.
assert ok, "a check in even_crossing_index FAILED -- see the [FAIL] line above"
# (1) PART (A), PINNED.  The Jackiw-Rebbi amplitude on the tanh wall is exp(-int tanh) = 1/cosh:
#     0.00495747 at |x| = 6 on BOTH sides (it decays symmetrically, so the mode is bound), while
#     the conjugate branch is cosh(6) = 201.7156 and is rejected.  Fires if the wall profile or
#     the sign in the exponent moves.
assert abs(amp_bound(6) - 0.00495747) < 1e-7, amp_bound(6)
assert abs(amp_bound(-6) - 0.00495747) < 1e-7, amp_bound(-6)
assert abs(amp_conj(6) - 201.71564) < 1e-4, amp_conj(6)
assert wall_chirality(m_wall, 0) == +1
assert wall_chirality(lambda x: -np.tanh(x), 0) == -1   # the reversed wall binds the other sign
# (2) PART (B), PINNED -- the even-crossing constraint, computed and not asserted: on each
#     single-valued periodic profile the crossing signs ALTERNATE, so their number is even and
#     their sum is zero.  sin 2x gives four crossings, [1,-1,1,-1]; that 4 is the pin.  The
#     lists asserted are the ones the loop above actually built, not a recomputation.
assert sorted(len(v) for v in _sig.values()) == [2, 2, 4], _sig
assert _sig["m=sin x (2 zeros)"] == [1, -1], _sig
assert _sig["m=sin 2x (4 zeros)"] == [1, -1, 1, -1], _sig
assert _sig["m=sin x + 0.3 sin 3x (still single-valued)"] == [1, -1], _sig
assert all(sum(s) == 0 and len(s) % 2 == 0 for s in _sig.values()), _sig
# (3) PART (C): every single-valued loop nets 0, and each vantage's bead is one -- so the 3 is
#     not a net index of any one loop but the sum of the three matter walls, one per vantage,
#     each bead carrying its reversed wall beside its matter wall.
_nets = {sum(s) for s in _sig.values()}
assert _nets == {0}, _nets
assert sum(cr_wall_signs) == 3 and 3 not in _nets
assert len(per_vantage) == 3 and all(sorted(v) == [-1, 1] for v in per_vantage), per_vantage
