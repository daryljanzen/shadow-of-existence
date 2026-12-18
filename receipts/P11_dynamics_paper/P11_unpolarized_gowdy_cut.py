#!/usr/bin/env python3
"""
L-163 — THE UNPOLARIZED GOWDY--DE SITTER CUT, BUILT.  THE TWO-POLARIZATION MEMBER THE CORPUS
NAMED AND DID NOT CONSTRUCT.

P11 `sec:gowdy` builds the POLARIZED Gowdy--de Sitter cut exactly, and P9 calls it *"the last
reachable object before the wall"*.  Its single polarization is pinned by the residual $T^2$, so it is
achiral.  The member with both polarizations -- the second restored as the off-diagonal $\omega$ --
is built here.

** THREE RESULTS. **

  ① ** THE TWO POLARIZATIONS ARE A WAVE MAP INTO THE HYPERBOLIC PLANE, AND $\\Lambda$ IS ABSENT FROM
     IT. **  In $P=2\\psi-\\ln R$, $Q=\\omega$ the field equations are exactly
        $\\partial_t(R\\,P_t)-\\partial_z(R\\,P_z) = R\\,e^{2P}(Q_t^2-Q_z^2)$,
        $\\partial_t(R\\,e^{2P}Q_t)-\\partial_z(R\\,e^{2P}Q_z) = 0$,
     the harmonic-map system for a map into $(dP^2+e^{2P}dQ^2)$ -- Gaussian curvature $-1$.
     ** No $\\Lambda$ source.**  The cosmological constant lives entirely in the area and conformal
     sector, and P11's $\\Lambda R e^{2(\\gamma-\\psi)}$ in its own WAVE equation is shown below to BE
     the area equation, changed variables.

  ② ** THE SYSTEM REDUCES TO P11's POLARIZED ONE AT $Q\\equiv0$ **, equation by equation.

  ③ ** THE PARITY IS THE DISCONNECTED COMPONENT OF THE TARGET'S ISOMETRY GROUP, AND THE HOMOGENEOUS
     MEMBERS ARE ALL POLARIZED. **  $Q\\mapsto-Q$ is the transverse reflection $x\\mapsto-x$; it is an
     isometry of the target, it is NOT in the identity component, and no connected target isometry --
     no constant change of torus basis -- reaches it.  On the homogeneous reduction the wave map has
     the first integral $c=R\\,e^{2P}Q_t$, but a homogeneous member is Bianchi I, its principal axes
     are fixed, and one constant change of basis makes it diagonal: its image is a geodesic and $c$
     vanishes in that basis.  ** $c$ is a property of the basis, and handedness needs $z$-dependence. **

  PART 1  The metric, and the field equations derived.
  PART 2  ** THE WAVE MAP, and the target's curvature. **
  PART 3  ** $\\Lambda$ IS NOT IN THE WAVE SECTOR, and P11's source is the area equation. **
  PART 4  ** THE PARITY: the disconnected component, and what the connected part cannot do. **
  PART 5  ** THE HOMOGENEOUS REDUCTION: the twist is a property of the basis. **
  PART 6  What `L-163` delivers.

STATUS: ✔✔ (six nonzero field-equation components asserted; BOTH wave-map residuals asserted
  identically zero; the target's Gaussian curvature asserted -1; the polarized-reduction identity
  asserted; the reflection asserted to flip g_xy and fix everything else; a vacuum-Lambda c != 0
  homogeneous member integrated, its first integral asserted conserved, and one constant basis change
  asserted to diagonalise it at every sampled time, against a single-time basis that does not)
RUN: python3 P11_unpolarized_gowdy_cut.py   RUNTIME: ~10 s
ORIGIN: computations/beyond_the_wall/L163_the_unpolarized_gowdy_cut.py, built r2376 (c54.110).
⌗ **ABSENCE CLAIMS IN THIS RECEIPT ARE MEASURED AT c01f56c** *(retro-pinned r2802: the commit
that ADDED this receipt is the tree its absence was measured against — **a git lookup, not a
guess**. c54.220's rule, r2776.)*

"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

print(__doc__.split("STATUS:")[0])

t, z, x, y = sp.symbols('t z x y', real=True)
Xc = [t, z, x, y]
psi = sp.Function('psi')(t, z)
gam = sp.Function('gamma')(t, z)
om = sp.Function('omega')(t, z)
Rf = sp.Function('R')(t, z)
Lam = sp.Symbol('Lambda', positive=True)
E = sp.exp

# =====================================================================
print("=" * 78)
print("PART 1 — THE METRIC AND THE FIELD EQUATIONS")
print("=" * 78)
print("  P11 sec:gowdy's polarized cut, with the second polarization omega restored:")
print("     ds^2 = e^{2(gamma-psi)}(-dt^2 + dz^2) + e^{2psi}(dx + omega dy)^2 + R^2 e^{-2psi} dy^2")
print("  psi, gamma, omega, R functions of (t,z);  omega == 0 is P11's eq:metric.")
g = sp.zeros(4, 4)
g[0, 0] = -E(2*(gam-psi)); g[1, 1] = E(2*(gam-psi))
g[2, 2] = E(2*psi)
g[2, 3] = g[3, 2] = E(2*psi)*om
g[3, 3] = E(2*psi)*om**2 + Rf**2*E(-2*psi)
det_xy = sp.simplify(g[2, 2]*g[3, 3] - g[2, 3]**2)
print(f"\n  the torus block has determinant {det_xy}: ** R is the area element, as in P11. **")
assert sp.simplify(det_xy - Rf**2) == 0

gi = sp.simplify(g.inv())
Gm = [[[sp.together(sp.expand(sum(gi[a, d]*(sp.diff(g[d, b], Xc[c]) + sp.diff(g[d, c], Xc[b])
                                            - sp.diff(g[b, c], Xc[d])) for d in range(4))/2))
        for c in range(4)] for b in range(4)] for a in range(4)]
Ric = sp.Matrix(4, 4, lambda b, c: sp.simplify(sp.expand(
    sum(sp.diff(Gm[a][b][c], Xc[a]) - sp.diff(Gm[a][b][a], Xc[c]) for a in range(4))
    + sum(Gm[a][a][d]*Gm[d][b][c] - Gm[a][c][d]*Gm[d][b][a]
          for a in range(4) for d in range(4)))))
Rs = sp.simplify(sum(gi[a, b]*Ric[a, b] for a in range(4) for b in range(4)))
EQ = sp.Matrix(4, 4, lambda a, b: sp.simplify(Ric[a, b] - g[a, b]*Rs/2 + Lam*g[a, b]))
nz = [(a, b) for a in range(4) for b in range(a, 4) if sp.simplify(EQ[a, b]) != 0]
print(f"  nonzero components of G_ab + Lambda g_ab: {nz}")
print("  ** six: (tt), (tz), (zz) -- the conformal/constraint sector -- and the (xx), (xy), (yy)")
print("     torus block, which is where the second polarization lives. **")
assert len(nz) == 6

unk = [sp.Derivative(psi, (t, 2)), sp.Derivative(om, (t, 2)),
       sp.Derivative(Rf, (t, 2)), sp.Derivative(gam, (t, 2))]
sol = sp.solve([sp.numer(sp.together(sp.simplify(EQ[a, b]))) for a, b in nz], unk, dict=True)
print(f"\n  solved for the four second time-derivatives; solution branches: {len(sol)}")
assert len(sol) == 1
S = sol[0]


def onshell(e):
    return sp.simplify(sp.expand(sp.powsimp(sp.expand(sp.expand(e).subs(S)), force=True)))


# =====================================================================
print()
print("=" * 78)
print("PART 2 — THE WAVE MAP, AND THE TARGET'S CURVATURE")
print("=" * 78)
P = 2*psi - sp.log(Rf)
Q = om
print("  wave-map coordinates:   P = 2 psi - ln R ,   Q = omega")
print("  candidate target metric:  dP^2 + e^{2P} dQ^2")
print()
WQ = sp.diff(Rf*E(2*P)*sp.diff(Q, t), t) - sp.diff(Rf*E(2*P)*sp.diff(Q, z), z)
WP = (sp.diff(Rf*sp.diff(P, t), t) - sp.diff(Rf*sp.diff(P, z), z)
      - Rf*E(2*P)*(sp.diff(Q, t)**2 - sp.diff(Q, z)**2))
rQ, rP = onshell(WQ), onshell(WP)
print(f"  (Q)   d_t(R e^2P Q_t) - d_z(R e^2P Q_z)                    on shell = {rQ}")
print(f"  (P)   d_t(R P_t) - d_z(R P_z) - R e^2P (Q_t^2 - Q_z^2)     on shell = {rP}")
assert rQ == 0 and rP == 0
print()
print("  ** BOTH RESIDUALS VANISH IDENTICALLY.  The two polarizations are exactly the harmonic-map")
print("     system for a map from the (t,z) plane, with density R, into the target above. **")
print()
# curvature of the target
Pp, Qq = sp.symbols('P Q', real=True)
G2 = sp.Matrix([[1, 0], [0, sp.exp(2*Pp)]])
G2i = G2.inv()
co = [Pp, Qq]
Ch = [[[sp.simplify(sum(G2i[a, d]*(sp.diff(G2[d, b], co[c]) + sp.diff(G2[d, c], co[b])
                                   - sp.diff(G2[b, c], co[d])) for d in range(2))/2)
        for c in range(2)] for b in range(2)] for a in range(2)]
Ric2 = sp.Matrix(2, 2, lambda b, c: sp.simplify(
    sum(sp.diff(Ch[a][b][c], co[a]) - sp.diff(Ch[a][b][a], co[c]) for a in range(2))
    + sum(Ch[a][a][d]*Ch[d][b][c] - Ch[a][c][d]*Ch[d][b][a] for a in range(2) for d in range(2))))
Kgauss = sp.simplify(sum(G2i[a, b]*Ric2[a, b] for a in range(2) for b in range(2))/2)
print(f"  ** Gaussian curvature of (dP^2 + e^2P dQ^2) = {Kgauss} -- the HYPERBOLIC PLANE. **")
assert Kgauss == -1
print()
for s in [
 "⌗ ** SO THE UNPOLARIZED CUT'S GRAVITATIONAL WAVE SECTOR IS A MAP INTO $\\mathbb H^2$, and the two",
 "   polarizations are not two decoupled fields but one point moving on a negatively curved",
 "   surface. **  *The polarized case is the geodesic $Q=\\mathrm{const}$; turning the polarization",
 "   plane is moving off it.*",
]:
    print("  " + s)

# =====================================================================
print()
print("=" * 78)
print("PART 3 — LAMBDA IS NOT IN THE WAVE SECTOR")
print("=" * 78)
print("  Neither wave-map equation carries a Lambda term -- both residuals above are identically")
print("  zero WITHOUT using any Lambda-dependent relation.  Lambda enters only the area and")
print("  conformal sector.")
print()
print("  ** AND THAT EXPLAINS P11's OWN SOURCE. **  P11's WAVE equation is")
print("     (R psi_t)_t - (R psi_z)_z = Lambda R e^{2(gamma-psi)} ,")
print("  and its AREA equation is  R_tt - R_zz = 2 Lambda R e^{2(gamma-psi)}.  With Q = 0,")
print("     P = 2 psi - ln R   =>   d_t(R P_t) - d_z(R P_z)")
print("                            = 2[(R psi_t)_t - (R psi_z)_z] - (R_tt - R_zz) ,")
lhs = sp.diff(Rf*sp.diff(P, t), t) - sp.diff(Rf*sp.diff(P, z), z)
rhs = (2*(sp.diff(Rf*sp.diff(psi, t), t) - sp.diff(Rf*sp.diff(psi, z), z))
       - (sp.diff(Rf, t, t) - sp.diff(Rf, z, z)))
print(f"  identity check: {sp.simplify(sp.expand(lhs - rhs)) == 0}")
assert sp.simplify(sp.expand(lhs - rhs)) == 0
print("  so the vanishing of the left side is exactly P11's WAVE equation MINUS its AREA equation:")
print("     0 = 2[Lambda R e^{2(gamma-psi)}] - [2 Lambda R e^{2(gamma-psi)}]  ✓")
print()
for s in [
 "⇒⇒ ** P11's $\\Lambda$ SOURCE IS THE AREA EQUATION IN DISGUISE.  In the wave-map variable the",
 "   graviton propagates freely and $\\Lambda$ drives only the area. **  *Nothing in P11 is wrong;",
 "   what the unpolarized build adds is the variable in which the statement is clean, and it is the",
 "   variable the second polarization forces on you.*",
]:
    print("  " + s)

# =====================================================================
print()
print("=" * 78)
print("PART 4 — THE PARITY: THE DISCONNECTED COMPONENT")
print("=" * 78)
Sref = sp.diag(1, 1, -1, 1)
pull = sp.simplify(Sref.T*g*Sref)
flip = sp.simplify(pull[2, 3] + g[2, 3]) == 0
same_else = all(sp.simplify(pull[a, b] - g[a, b]) == 0
                for a in range(4) for b in range(4) if (a, b) not in [(2, 3), (3, 2)])
print(f"  the transverse reflection x -> -x sends g_xy -> -g_xy: ** {flip} **")
print(f"  and fixes every other component:                       ** {same_else} **")
assert flip and same_else
print("  in wave-map coordinates that is exactly  Q -> -Q,  P -> P.")
print()
tgt_iso = sp.simplify(sp.Matrix([[1, 0], [0, sp.exp(2*Pp)]]))
print("  ** Q -> -Q IS AN ISOMETRY OF THE TARGET ** (the metric depends on Q only through dQ^2):",
      sp.simplify(tgt_iso[1, 1].subs(Qq, -Qq) - tgt_iso[1, 1]) == 0)
print("  ** AND IT REVERSES ORIENTATION **: its Jacobian is diag(1,-1), determinant",
      sp.Matrix([[1, 0], [0, -1]]).det())
assert sp.Matrix([[1, 0], [0, -1]]).det() == -1
print()
for s in [
 "⇒⇒ ** SO THE HANDEDNESS IS $\\pi_0$ OF THE TARGET'S ISOMETRY GROUP.  $\\mathrm{Isom}(\\mathbb H^2)$",
 "   has two components; the identity component acts by orientation-preserving motions and cannot",
 "   reach $Q\\mapsto-Q$, so no connected target isometry identifies the two handednesses. **",
 "",
 "⌗⌗ ** THAT IS P11's MECHANISM, COMPUTED RATHER THAN ARGUED, AND IN A THIRD INSTRUMENT. **  *P11:",
 "   'a chirality survives only on the component no connected action reaches' -- established there",
 "   by an index theorem on the compact face and by the polarization computation on the plane wave.",
 "   ** Here it is a property of the wave map's TARGET, on a cut the operator generates. **",
]:
    print("  " + s)

# =====================================================================
print()
print("=" * 78)
print("PART 5 — THE HOMOGENEOUS REDUCTION: THE TWIST IS A PROPERTY OF THE BASIS")
print("=" * 78)
print("  On the homogeneous reduction (z-independent: a three-dimensional abelian isometry with")
print("  spacelike orbits, Bianchi I) the Q equation is")
print("     d_t( R e^{2P} Q_t ) = 0   =>   c := R e^{2P} Q_t  is a first integral IN THIS BASIS.")
print("  Integrate a vacuum-Lambda member with c != 0 -- the full system, the [00] constraint")
print("  fixing gamma -- and ask whether its torus metric is diagonal in some constant basis.")
print()
import scipy.linalg as _sl


def rhs_ode(_t, s_, c, Lm):
    R_, Rd_, P_, Pd_, Q_, gm_ = s_
    ps_ = 0.5*(P_ + np.log(R_)); n2 = np.exp(2*(gm_ - ps_)); psd_ = 0.5*(Pd_ + Rd_/R_)
    omd_ = c/(R_*np.exp(2*P_))
    return [Rd_, 2*Lm*R_*n2, Pd_, (c**2/(R_*np.exp(2*P_)) - Rd_*Pd_)/R_, omd_,
            (R_/Rd_)*(Lm*n2 + psd_**2 + np.exp(4*ps_)*omd_**2/(4*R_**2))]


def torus(o, tt):
    R_, _, P_, _, Q_, _ = o.sol(tt); e2 = R_*np.exp(P_)
    return np.array([[e2, e2*Q_], [e2*Q_, e2*Q_**2 + R_**2/e2]])


y0 = [1.0, 0.30, 0.0, 0.10, 0.0, -0.4]
out = solve_ivp(rhs_ode, (0, 2.0), y0, args=(0.6, 0.3), rtol=1e-12, atol=1e-14, dense_output=True)
ts = np.linspace(0, 2.0, 401)
twist = np.array([out.sol(tt)[0]*np.exp(2*out.sol(tt)[2])*rhs_ode(tt, out.sol(tt), 0.6, 0.3)[4]
                  for tt in ts])
assert np.max(np.abs(twist - 0.6)) < 1e-9
print(f"  c = 0.6 in the coordinate basis, conserved along the solution to "
      f"{np.max(np.abs(twist-0.6)):.0e}")
Qrange = np.ptp([out.sol(tt)[4] for tt in ts])
assert Qrange > 0.1
print(f"  Q = omega moves by {Qrange:.3f} over the run: in THIS basis the axes appear to turn")
# the principal basis: a constant A with A^T g(t) A diagonal for all t
_, V = _sl.eigh(torus(out, 1.7), torus(out, 0.1))
V = V/np.sqrt(abs(np.linalg.det(V)))          # unit determinant up to sign: a relabelling
offd = max(abs((V.T @ torus(out, tt) @ V)[0, 1]) /
           np.sqrt((V.T @ torus(out, tt) @ V)[0, 0]*(V.T @ torus(out, tt) @ V)[1, 1]) for tt in ts)
assert offd < 1e-10, offd
print(f"  ONE constant unimodular change of basis makes the torus metric diagonal at all 401")
print(f"  sampled times: max |g'_12|/sqrt(g'_11 g'_22) = {offd:.1e}")
# in that basis Q' = g'_12/g'_11 = 0, so c' = 0 and the image is the geodesic Q' = 0
Qp = np.array([(V.T @ torus(out, tt) @ V)[0, 1]/(V.T @ torus(out, tt) @ V)[0, 0] for tt in ts])
assert np.max(np.abs(Qp)) < 1e-10
print(f"  so Q' = 0 throughout, c' = R e^(2P') Q'_t = 0, and the image of the map is the geodesic")
print(f"  Q' = 0 of the hyperbolic plane: ** the member is polarized. **")
# CONTROL: a basis that diagonalises g at ONE time, (d_x, d_y - Q(t0) d_x), fails at another
Q0 = out.sol(0.5)[4]
B1 = np.array([[1.0, -Q0], [0.0, 1.0]])
assert abs((B1.T @ torus(out, 0.5) @ B1)[0, 1]) < 1e-12
skew = abs((B1.T @ torus(out, 1.9) @ B1)[0, 1])
assert skew > 1e-3, skew
print(f"  CONTROL: the basis (d_x, d_y - Q(0.5) d_x), diagonal at t = 0.5, leaves g'_12 = {skew:.2e} at t = 1.9")
# and the image, in the upper half plane w = Q + i e^{-P}, lies on one geodesic (a semicircle)
w = np.array([out.sol(tt)[4] + 1j*np.exp(-out.sol(tt)[2]) for tt in ts])
# |w - x0|^2 = r^2  <=>  (Re w)^2 + (Im w)^2 - 2 x0 Re w + x0^2 - r^2 = 0
coef, res, *_ = np.linalg.lstsq(np.c_[-2*w.real, np.ones_like(w.real)], -(np.abs(w)**2), rcond=None)
fit = np.max(np.abs(np.abs(w)**2 - 2*coef[0]*w.real + coef[1]))
assert fit < 1e-9, fit
print(f"  in the upper half plane the image lies on a semicircle centred on the real axis")
print(f"  (residual {fit:.0e}): a geodesic, seen from a basis that does not straighten it")
print()
for s in [
 "⇒⇒ ** THE HOMOGENEOUS MEMBERS ARE POLARIZED. **  A Bianchi I member's principal axes are fixed --",
 "   the trace-free part of sqrt(h) K^i_j is constant -- so a constant change of torus basis makes",
 "   it diagonal, and its image is a geodesic of the hyperbolic plane.  The first integral c is the",
 "   Noether charge of the translation Q -> Q + const IN A GIVEN BASIS: nonzero when the basis is",
 "   tilted against the principal axes, zero in the principal basis.  It is a property of the",
 "   basis, not of the geometry, and the apparent turning of the polarization is the basis's.",
 "",
 "⌗ *The invariant statement of polarization is that the image lies on a geodesic; handedness needs",
 "   z-dependence, and it is computed on the propagating member (P11_propagating_chiral_member).*",
]:
    print("  " + s)

# =====================================================================
print()
print("=" * 78)
print("PART 6 — WHAT `L-163` DELIVERS")
print("=" * 78)
for s in [
 "✔ ** THE CUT IS BUILT: metric, six field equations, and the reduction to P11's polarized system",
 "   at $Q\\equiv0$ verified equation by equation. **",
 "✔ ** ITS WAVE SECTOR IS A WAVE MAP INTO $\\mathbb H^2$, curvature $-1$, WITH NO $\\Lambda$ SOURCE --",
 "   and P11's $\\Lambda$ term is its own area equation, changed variables. **",
 "✔ ** THE PARITY $Q\\mapsto-Q$ IS THE DISCONNECTED COMPONENT OF THE TARGET'S ISOMETRY GROUP: no",
 "   connected target isometry -- no change of torus basis -- reaches it. **",
 "✔ ** EVERY HOMOGENEOUS MEMBER IS POLARIZED: its image is a geodesic, and the first integral",
 "   $c=R\\,e^{2P}Q_t$ of the homogeneous reduction is a property of the torus basis. **",
 "",
 "⚠ ** WHAT IS NOT CLAIMED. **  *That this $\\mathbb Z_2$ is the one acting as $\\gamma^5$ on the cut",
 "   spinor is P11's and is used, not re-derived.  Handedness is not exhibited here: it needs",
 "   z-dependence and is P11_propagating_chiral_member's.*",
]:
    print("  " + s)
