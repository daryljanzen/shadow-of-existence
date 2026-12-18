#!/usr/bin/env python3
"""L-832 — THE UNPOLARIZED CUT'S PROPAGATING MEMBER, BUILT: THE INHOMOGENEOUS, TWO-MODE GOWDY WAVE,
AND ITS HANDEDNESS AS THE AREA ITS POLARIZATION LOOP ENCLOSES.

COMPUTES: an explicit inhomogeneous solution of the two-polarization Gowdy equations (Lambda = 0, areal
gauge R = t), and the invariant that gives it a handedness.

L-163 built the unpolarized Gowdy--de Sitter cut and its homogeneous reduction, which is polarized:
a Bianchi I member's principal axes are fixed, so a constant change of torus basis makes it diagonal.
Handedness needs z-dependence.  The inhomogeneous member is built here.

** FOUR RESULTS. **

  ① ** THE $(P,Q)$ WAVE MAP IS UNCONSTRAINED; $\gamma$ IS FIXED BY QUADRATURE, CONSISTENTLY. **  In
     areal gauge $R=t$ the vacuum torus-block equations ARE the harmonic-map system for $(P,Q)$ into
     $\mathbb H^2$ (rederived here, residuals identically zero).  The two remaining Einstein
     equations give $\gamma_z,\gamma_t$ as first-order quadratures, and their integrability
     $\partial_t\gamma_z=\partial_z\gamma_t$ holds IDENTICALLY on shell, so every $(P,Q)$ Cauchy
     datum integrates to a vacuum member.

  ② ** AN EXPLICIT INHOMOGENEOUS PROPAGATING MEMBER, TO MACHINE PRECISION. **  A circularly-polarized
     travelling wave is evolved (spectral in $z$, RK4 in $t$).  It is genuinely $z$-dependent; the
     RK4 self-convergence ratio is $\approx16$ and the field-equation residual sits at roundoff.

  ③ ** THE HANDEDNESS IS THE SIGNED AREA OF THE POLARIZATION LOOP. **  The spatial circle maps to a
     closed loop in $\mathbb H^2$, and
        $H=\oint e^{P}\,dQ$,
     the signed area it encloses, is invariant under every constant unimodular change of torus basis,
     zero whenever the image lies on a geodesic (every polarized member, in any basis), of one sign
     for one helicity whichever way the wave travels, and it changes only through the pulled-back area
     form, $dH/dt=\oint e^{P}(P_tQ_z-P_zQ_t)\,dz$.  On the circular member $H=\pi a^2>0$ throughout.
     The winding of the frame strains $(P_t,e^{P}Q_t)$ at a point is not invariant: it is nonzero on a
     polarized member seen in a tilted basis.

  ④ ** THE PARITY $Q\mapsto-Q$ REVERSES IT. **  $H\mapsto-H$ exactly, at every time: the reflection
     $x\mapsto-x$, the target's disconnected component, read off a propagating wave.

  PART 1  ** THE CONSTRAINT SECTOR: the wave map, and $\gamma$ by consistent quadrature. **
  PART 2  ** THE EXPLICIT PROPAGATING MEMBER: convergence and residual. **
  PART 3  ** THE HANDEDNESS: the enclosed area, its invariance, and the controls. **
  PART 4  ** THE PARITY, on the propagating wave. **

CHECKS THAT COULD HAVE FAILED.  The wave-map residuals and the quadrature's integrability are exact
symbolic zeros; the convergence ratio must fall in (12, 20); H must agree with pi a^2 at t0, keep one
sign, survive the basis change to 1e-9, reverse exactly under Q -> -Q and under h -> -h, keep its sign
for the left-mover, and its rate must match the integrated Jacobian; the polarized member in a tilted
basis must have varying Q' and H' = 0; and the old point winding must be nonzero there.

STATUS: ✔✔ (torus block solved and matched to the (P,Q) wave map, residuals asserted zero; the
  constraint integrability asserted identically zero on shell; RK4 self-convergence asserted 4th
  order; PDE residual asserted at roundoff; the enclosed area asserted definite-signed, basis-invariant,
  parity-odd, direction-independent and zero on the tilted polarized control)
RUN: python3 P11_propagating_chiral_member.py   RUNTIME: ~1 min (sympy ~6s, then numpy evolution)
ORIGIN: built r3099 (c54); extends receipts/P11_dynamics_paper/P11_unpolarized_gowdy_cut.py (L-163,
  r2376), which built the homogeneous reduction.
"""
import numpy as np
import sympy as sp
import time

print(__doc__.split("STATUS:")[0])
T0 = time.time()

# =====================================================================
print("=" * 78)
print("PART 1 — THE CONSTRAINT SECTOR: THE WAVE MAP, AND gamma BY CONSISTENT QUADRATURE")
print("=" * 78)
print("  Areal gauge R = t (R harmonic: R_tt = R_zz = 0, the vacuum area equation), Lambda = 0.")
print("  The wave-map equations carry no explicit Lambda term, but their density is the area R, and at")
print("  Lambda > 0 R is not harmonic; so the member built here is a Lambda = 0 member.")
print()
t, z = sp.symbols('t z', real=True)
psi = sp.Function('psi')(t, z)
gam = sp.Function('gamma')(t, z)
om = sp.Function('omega')(t, z)
E = sp.exp
X = [t, z, sp.Symbol('x'), sp.Symbol('y')]
Rf = t

g = sp.zeros(4, 4)
g[0, 0] = -E(2*(gam-psi)); g[1, 1] = E(2*(gam-psi))
g[2, 2] = E(2*psi); g[2, 3] = g[3, 2] = E(2*psi)*om
g[3, 3] = E(2*psi)*om**2 + Rf**2*E(-2*psi)
print("  ds^2 = e^{2(gamma-psi)}(-dt^2+dz^2) + e^{2psi}(dx+omega dy)^2 + t^2 e^{-2psi} dy^2")
print(f"  torus-block determinant = {sp.simplify(g[2,2]*g[3,3]-g[2,3]**2)}  (= t^2, the area, as in P11)")
gi = g.inv()


def d(f, i):
    return sp.diff(f, X[i])


Gm = [[[sp.simplify(sum(gi[a, dd]*(d(g[dd, b], c)+d(g[dd, c], b)-d(g[b, c], dd))
                        for dd in range(4))/2)
        for c in range(4)] for b in range(4)] for a in range(4)]


def Ric(b, c):
    return sp.simplify(sum(d(Gm[a][b][c], a) - d(Gm[a][b][a], c) for a in range(4))
                       + sum(Gm[a][a][dd]*Gm[dd][b][c] - Gm[a][c][dd]*Gm[dd][b][a]
                             for a in range(4) for dd in range(4)))


Rtt, Rzz, Rtz = Ric(0, 0), Ric(1, 1), Ric(0, 1)
Rxx, Rxy, Ryy = Ric(2, 2), Ric(2, 3), Ric(3, 3)
Rs = sp.simplify(sum(gi[a, b]*Ric(a, b) for a in range(4) for b in range(4)))
print(f"  [{time.time()-T0:.0f}s] Ricci computed")

# --- the torus block is the (P,Q) wave map ---
sol = sp.solve([sp.simplify(Rxx), sp.simplify(Rxy)],
               [sp.Derivative(psi, (t, 2)), sp.Derivative(om, (t, 2))], dict=True)[0]
P = 2*psi - sp.log(t)
Q = om
WP = (sp.diff(Rf*sp.diff(P, t), t) - sp.diff(Rf*sp.diff(P, z), z)
      - Rf*E(2*P)*(sp.diff(Q, t)**2 - sp.diff(Q, z)**2))
WQ = sp.diff(Rf*E(2*P)*sp.diff(Q, t), t) - sp.diff(Rf*E(2*P)*sp.diff(Q, z), z)
rP, rQ = sp.simplify(WP.subs(sol)), sp.simplify(WQ.subs(sol))
print(f"  the vacuum torus block (Ric_xx=Ric_xy=0), in P=2psi-ln t, Q=omega, is the wave map:")
print(f"     (R P_t)_t - (R P_z)_z - R e^2P (Q_t^2-Q_z^2)  on shell = {rP}")
print(f"     (R e^2P Q_t)_t - (R e^2P Q_z)_z               on shell = {rQ}")
assert rP == 0 and rQ == 0
print("  ** the two propagating modes ARE the harmonic map into H^2 (target dP^2+e^2P dQ^2). **")
print()

# --- gamma by quadrature, and its integrability ---
Gtz = sp.simplify(Rtz - g[0, 1]*Rs/2)
Gtt = sp.simplify(Rtt - g[0, 0]*Rs/2)
gz = sp.solve(Gtz, sp.Derivative(gam, z))[0]
gt = sp.solve(Gtt, sp.Derivative(gam, t))[0]
print("  the remaining Einstein equations give gamma as a first-order quadrature:")
print("     G_tz = 0  ->  gamma_z = (function of P,Q first derivatives)")
print("     G_tt = 0  ->  gamma_t = (function of P,Q first derivatives)")
integ = (sp.diff(gz, t) - sp.diff(gt, z)).doit()
integ = integ.subs({sp.Derivative(gam, t): gt, sp.Derivative(gam, z): gz}).subs(sol)
integ = sp.simplify(integ)
print(f"  [{time.time()-T0:.0f}s] integrability  d_t(gamma_z) - d_z(gamma_t)  on shell = {integ}")
assert integ == 0
for s in [
 "⇒⇒ ** SO THE (P,Q) WAVE MAP CARRIES NO HIDDEN CONSTRAINT.  The two Einstein constraints determine",
 "   gamma by quadrature, and that quadrature is consistent for EVERY (P,Q) solution -- the",
 "   integrability holds identically.  Any Cauchy datum (P,Q) integrates to a genuine vacuum Gowdy",
 "   member. **  *This is what licenses the explicit propagating datum chosen below: it does not have",
 "   to satisfy anything beyond the wave map itself.*",
]:
    print("  " + s)

# =====================================================================
print()
print("=" * 78)
print("PART 2 — THE EXPLICIT PROPAGATING MEMBER: CONVERGENCE AND RESIDUAL")
print("=" * 78)
print("  Evolve the (P,Q) wave map (areal gauge R=t): spectral in z (periodic), RK4 in t.")
print("     P_tt = P_zz - P_t/t + e^{2P}(Q_t^2 - Q_z^2)")
print("     Q_tt = Q_zz - Q_t/t - 2(P_t Q_t - P_z Q_z)")
print("  Initial datum: a single-helicity circularly-polarized travelling wave,")
print("     P = a cos(kz), Q = h a sin(kz), P_t = a w sin(kz), Q_t = -h a w cos(kz),  w=k.")
print()


def dz_(f, k):
    return np.real(np.fft.ifft(1j*k*np.fft.fft(f)))


def dzz_(f, k):
    return np.real(np.fft.ifft(-(k**2)*np.fft.fft(f)))


def rhs(tt, y, k):
    N = len(k)
    Pv, Qv, Pt, Qt = y[:N], y[N:2*N], y[2*N:3*N], y[3*N:]
    Pz, Qz, Pzz, Qzz = dz_(Pv, k), dz_(Qv, k), dzz_(Pv, k), dzz_(Qv, k)
    e2P = np.exp(2*Pv)
    return np.concatenate([Pt, Qt,
                           Pzz - Pt/tt + e2P*(Qt**2 - Qz**2),
                           Qzz - Qt/tt - 2*(Pt*Qt - Pz*Qz)])


def init(Nz, amp, kk, hel):
    zz = 2*np.pi*np.arange(Nz)/Nz
    k = np.fft.fftfreq(Nz, d=1.0/Nz)
    w = kk
    return np.concatenate([amp*np.cos(kk*zz), hel*amp*np.sin(kk*zz),
                           amp*w*np.sin(kk*zz), -hel*amp*w*np.cos(kk*zz)]), zz, k


def step(tt, y, k, dt):
    k1 = rhs(tt, y, k)
    k2 = rhs(tt+dt/2, y+dt/2*k1, k)
    k3 = rhs(tt+dt/2, y+dt/2*k2, k)
    k4 = rhs(tt+dt, y+dt*k3, k)
    return y + dt/6*(k1 + 2*k2 + 2*k3 + k4)


def evolve(Nz, t0, t1, dt, amp, kk, hel):
    y, zz, k = init(Nz, amp, kk, hel)
    tt = t0
    n = int(round((t1-t0)/dt))
    Y = [y.copy()]
    Tg = [tt]
    for _ in range(n):
        y = step(tt, y, k, dt)
        tt += dt
        Y.append(y.copy())
        Tg.append(tt)
    return np.array(Tg), np.array(Y), zz, k


Nz, t0, t1, amp, kk = 64, 5.0, 8.0, 0.05, 1
# genuinely inhomogeneous: Q_z != 0
_, Yf, _, kf = evolve(Nz, t0, t1, 0.005, amp, kk, +1)
Qz_end = dz_(Yf[-1, Nz:2*Nz], kf)
print(f"  z-dependence at end:  range(Q_z) = {np.ptp(Qz_end):.3e}  (nonzero => two PROPAGATING modes)")
assert np.ptp(Qz_end) > 1e-2

# RK4 self-convergence
finals = {}
for dt in (0.02, 0.01, 0.005):
    _, Y, _, _ = evolve(Nz, t0, t1, dt, amp, kk, +1)
    finals[dt] = Y[-1]
e1 = np.max(np.abs(finals[0.02]-finals[0.01]))
e2 = np.max(np.abs(finals[0.01]-finals[0.005]))
print(f"  RK4 self-convergence:  ||.02-.01||={e1:.2e}  ||.01-.005||={e2:.2e}  ratio={e1/e2:.1f}  (->16)")
assert 12.0 < e1/e2 < 20.0

# PDE residual on the fine solution (spectral z, 4th-order FD in t) -> roundoff
Tg, Y, zz, k = evolve(Nz, t0, t1, 0.0025, amp, kk, +1)
m = len(Tg)//2
dt = Tg[1]-Tg[0]
Pm, Qm = Y[:, :Nz], Y[:, Nz:2*Nz]
Ptt = (-Pm[m-2]+16*Pm[m-1]-30*Pm[m]+16*Pm[m+1]-Pm[m+2])/(12*dt**2)
Qtt = (-Qm[m-2]+16*Qm[m-1]-30*Qm[m]+16*Qm[m+1]-Qm[m+2])/(12*dt**2)
Pt = (Pm[m-2]-8*Pm[m-1]+8*Pm[m+1]-Pm[m+2])/(12*dt)
Qt = (Qm[m-2]-8*Qm[m-1]+8*Qm[m+1]-Qm[m+2])/(12*dt)
tm = Tg[m]
Pz, Qz, Pzz, Qzz = dz_(Pm[m], k), dz_(Qm[m], k), dzz_(Pm[m], k), dzz_(Qm[m], k)
e2P = np.exp(2*Pm[m])
resP = Ptt - (Pzz - Pt/tm + e2P*(Qt**2 - Qz**2))
resQ = Qtt - (Qzz - Qt/tm - 2*(Pt*Qt - Pz*Qz))
print(f"  field-equation residual (dt=0.0025):  max|res_P|={np.max(np.abs(resP)):.2e}  "
      f"max|res_Q|={np.max(np.abs(resQ)):.2e}  (roundoff floor)")
assert np.max(np.abs(resP)) < 1e-8 and np.max(np.abs(resQ)) < 1e-8
print(f"  fields finite: max|P|={np.max(np.abs(Pm)):.4f}, max|Q|={np.max(np.abs(Qm)):.4f}")
print("  ** A GENUINE, PROPAGATING SOLUTION OF THE VACUUM FIELD EQUATIONS. **")

# =====================================================================
print()
print("=" * 78)
print("PART 3 — THE HANDEDNESS: THE AREA THE POLARIZATION LOOP ENCLOSES")
print("=" * 78)
print("  At each time the spatial circle maps to a closed loop in the hyperbolic plane.  Its signed")
print("  enclosed area,  H = oint e^P dQ = oint e^P Q_z dz  (d(e^P dQ) = e^P dP ^ dQ, the area form),")
print("  is the handedness: a constant unimodular change of torus basis is an orientation-preserving")
print("  isometry of the target and changes e^P dQ by an exact form, so H does not move; Q -> -Q")
print("  reverses it; and a loop on a geodesic, retracing itself, encloses nothing.")
print()


def Harea(yy, k, N):
    return float(np.sum(np.exp(yy[:N])*dz_(yy[N:2*N], k))*2*np.pi/N)


def evolve_from(y0, k, dt=0.005):
    tt = t0
    Y = [y0.copy()]
    Tg = [tt]
    for _ in range(int(round((t1-t0)/dt))):
        y0 = step(tt, y0, k, dt)
        tt += dt
        Y.append(y0.copy())
        Tg.append(tt)
    return np.array(Tg), np.array(Y)


def rebase(yy, A, N, eps=1e-7):
    """the same member in the torus basis A (unit determinant): read P', Q' off A^T M A"""
    def pq(P_, Q_):
        M = np.array([[np.exp(P_), np.exp(P_)*Q_], [np.exp(P_)*Q_, np.exp(P_)*Q_**2 + np.exp(-P_)]])
        Mp = np.einsum('ai,abn,bj->ijn', A, M, A)
        return np.log(Mp[0, 0]), Mp[0, 1]/Mp[0, 0]
    P_, Q_, Pt_, Qt_ = yy[:N], yy[N:2*N], yy[2*N:3*N], yy[3*N:]
    P2, Q2 = pq(P_, Q_)
    P3, Q3 = pq(P_ + eps*Pt_, Q_ + eps*Qt_)
    return np.concatenate([P2, Q2, (P3-P2)/eps, (Q3-Q2)/eps])


A = np.array([[1.3, 0.4], [0.7, (1 + 0.4*0.7)/1.3]])
assert abs(np.linalg.det(A) - 1) < 1e-12
y0, zz, k = init(Nz, amp, kk, +1)
Tg, Yp = evolve_from(y0, k)
Hp = np.array([Harea(yy, k, Nz) for yy in Yp])
print(f"  circular right-mover, helicity label +1:  H(t0) = {Hp[0]:+.6f}  (pi a^2 = {np.pi*amp**2:.6f}),"
      f"  H(t1) = {Hp[-1]:+.6f}")
assert abs(Hp[0] - np.pi*amp**2) < 1e-5
assert np.all(Hp > 0)
print("  ** H > 0 throughout: a definite sign. **  (It decays as the area R = t grows.)")
Hrot = [Harea(rebase(yy, A, Nz), k, Nz) for yy in Yp[::100]]
dev = max(abs(h1 - h2) for h1, h2 in zip(Hrot, Hp[::100]))
assert dev < 1e-9, dev
print(f"  in the torus basis A = [[1.3, 0.4], [0.7, 0.985]] (det 1):  max |H' - H| = {dev:.1e}")
Hpar = [Harea(np.concatenate([yy[:Nz], -yy[Nz:2*Nz], yy[2*Nz:3*Nz], -yy[3*Nz:]]), k, Nz)
        for yy in Yp[::100]]
assert max(abs(h1 + h2) for h1, h2 in zip(Hpar, Hp[::100])) < 1e-15
print("  under the parity Q -> -Q:  H -> -H exactly")
# the same helicity travelling the other way has the same sign
yl = np.concatenate([amp*np.cos(kk*zz), amp*np.sin(kk*zz), -amp*kk*np.sin(kk*zz), amp*kk*np.cos(kk*zz)])
_, Yl = evolve_from(yl, k)
Hl = np.array([Harea(yy, k, Nz) for yy in Yl])
assert np.all(Hl > 0) and abs(Hl[-1] - Hp[-1]) < 1e-9
print(f"  the left-mover of the same helicity:  H(t1) = {Hl[-1]:+.6f}  -- the same sign, so H")
print("  measures helicity, not direction of travel")
# dH/dt is the integrated pulled-back area form
Tf, Yf = evolve_from(init(Nz, amp, kk, +1)[0], k, dt=0.0025)
Hf = np.array([Harea(yy, k, Nz) for yy in Yf])
Fint = np.array([np.sum(np.exp(yy[:Nz])*(yy[2*Nz:3*Nz]*dz_(yy[Nz:2*Nz], k)
                                         - dz_(yy[:Nz], k)*yy[3*Nz:]))*2*np.pi/Nz for yy in Yf])
err = np.max(np.abs(np.gradient(Hf, Tf) - Fint)[2:-2])
assert err < 1e-7 and np.max(np.abs(Fint)) > 1e-4
print(f"  dH/dt = oint e^P (P_t Q_z - P_z Q_t) dz to {err:.0e}: H changes only where the map's")
print(f"  Jacobian is nonzero -- the area form pulled back by the wave map")
print()
print("  CONTROLS:")
yc, _, _ = init(Nz, amp, kk, 0)
_, Yc = evolve_from(yc, k)
assert np.max(np.abs(Yc[:, Nz:2*Nz])) == 0.0
Ytilt = np.array([rebase(yy, A, Nz) for yy in Yc])
Htilt = max(abs(Harea(yy, k, Nz)) for yy in Ytilt)
Qtilt = np.ptp(Ytilt[:, Nz:2*Nz])
assert Htilt < 1e-15 and Qtilt > 1e-2
print(f"  the polarized member (Q = 0) seen in the tilted basis: Q' varies by {Qtilt:.3f} and")
print(f"  its twist is nonzero, but H' = {Htilt:.0e}: its loop lies on a geodesic          [fires]")


def winding(Tg, Y, N, z0=0):
    Pv = Y[:, :N]; Pt = Y[:, 2*N:3*N]; Qt = Y[:, 3*N:]
    ap = Pt[:, z0]; ax = np.exp(Pv[:, z0])*Qt[:, z0]
    dap, dax = np.gradient(ap, Tg), np.gradient(ax, Tg)
    return np.trapezoid((ap*dax - ax*dap)/(ap**2 + ax**2 + 1e-300), Tg)


wtilt = winding(Tg, Ytilt, Nz)
assert abs(wtilt) > 1e-2
print(f"  the frame-strain winding oint d arg(P_t + i e^P Q_t) at one point is {wtilt:+.3f} on")
print(f"  that same polarized member: it depends on the basis, so it is not the handedness  [fires]")
print()
print("  H varies with the ellipticity r (the Q-amplitude relative to the P-amplitude):")
Hs = []
for r in (0.0, 0.25, 0.5, 1.0):
    y0, _, _ = init(Nz, amp, kk, 1)
    y0[Nz:2*Nz] *= r
    y0[3*Nz:] *= r
    Hs.append(Harea(y0, k, Nz))
    print(f"     r = {r:.2f}:  H(t0) = {Hs[-1]:+.6f}   (pi a^2 r = {np.pi*amp**2*r:.6f})")
assert abs(Hs[0]) < 1e-15 and all(abs(h - np.pi*amp**2*r) < 1e-5 for h, r in zip(Hs, (0, .25, .5, 1)))

# =====================================================================
print()
print("=" * 78)
print("PART 4 — THE PARITY, ON THE PROPAGATING WAVE")
print("=" * 78)
print("  The transverse reflection x -> -x is Q -> -Q, the target's disconnected component.  On the")
print("  datum it is the helicity flip h -> -h, and it reverses H at every time:")
ym, _, _ = init(Nz, amp, kk, -1)
_, Ym = evolve_from(ym, k)
Hm = np.array([Harea(yy, k, Nz) for yy in Ym])
assert np.max(np.abs(Hm + Hp)) < 1e-15
print(f"     helicity +1:  H(t1) = {Hp[-1]:+.6f}")
print(f"     helicity -1:  H(t1) = {Hm[-1]:+.6f}     max_t |H_+ + H_-| = {np.max(np.abs(Hm+Hp)):.0e}")
print()
for s in [
 "⇒⇒ ** ON A PROPAGATING MEMBER THE HANDEDNESS IS THE SIGN OF THE AREA ITS POLARIZATION LOOP",
 "   ENCLOSES, and the orientation parity Q -> -Q reverses it. **  The loop is the image of the",
 "   spatial circle in the hyperbolic plane; H is invariant under every relabelling of the Killing",
 "   vectors, zero on every member whose image lies on a geodesic, of one sign for one helicity",
 "   whichever way the wave travels, and it changes only where the map's Jacobian is nonzero.",
]:
    print("  " + s)

# =====================================================================
print()
print("=" * 78)
print("WHAT L-832 DELIVERS")
print("=" * 78)
for s in [
 "✔ ** THE INHOMOGENEOUS, PROPAGATING, TWO-MODE MEMBER IS BUILT. ** The (P,Q) wave map is",
 "   unconstrained (gamma by consistent quadrature), so the explicit propagating datum is a genuine",
 "   vacuum Gowdy member, verified to the roundoff floor with 4th-order convergence.",
 "✔ ** ITS HANDEDNESS IS THE SIGNED AREA H OF ITS POLARIZATION LOOP ** -- invariant under changes",
 "   of torus basis, reversed by Q -> -Q, zero on the polarized members in any basis, of the",
 "   helicity's sign for either direction of travel, and changed only by the pulled-back area form.",
 "",
 "⚠ ** WHAT IS NOT CLAIMED. **  *No identification of this Z_2 with gamma^5 on the cut spinor here:",
 "   what the fermion sees of H is C51's. The member is a Lambda = 0 member: the wave-map equations",
 "   carry no explicit Lambda term, but their density R is not harmonic at Lambda > 0, so the (P,Q)",
 "   evolution there differs and is not integrated here. The solution is numerical (converged to",
 "   roundoff), not closed-form. H = 0 does not by itself make a member achiral; H != 0 makes it",
 "   chiral.*",
]:
    print("  " + s)
print()
print(f"[{time.time()-T0:.0f}s total]")
