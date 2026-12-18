"""
C51_the_gravitons_helicity_is_a_flux_that_splits_the_chiral_spectra_and_its_change_sinks_one_chirality
=====================================================================================================

COMPUTES: the gauge-invariant content of the twist's coupling to a massless Dirac field on the
two-polarization Gowdy member, in the transverse zero mode.  The twist enters the reduced operator as
i b_z g5 g1 + i b_t g5 g0 (C50).  Here that term is shown to be a U(1) connection, opposite for the two
transverse spins, whose only local invariant is the pulled-back area form of the hyperbolic plane and
whose holonomy round the spatial circle is a quarter of the signed area enclosed by the image loop --
the graviton's helicity invariant (P11_propagating_chiral_member).  That flux splits the two
chiralities' zero-mode spectra into mirror images, and as it changes, every level crossing zero in one
direction carries one chirality.

--------------------------------------------------------------------------------------------------
(1) THE TWIST IS A CONNECTION FOR THE TRANSVERSE SPIN.  With J = i g2 g3 (twice the spin along the
    circle direction) and Sigma = g0 g1:  J^2 = 1, J commutes with g0 and g1, g5 = Sigma J, and
          i b_z g5 g1 + i b_t g5 g0  =  i J (b_z g0 + b_t g1)      (exact).
    So on each J-eigenspace the twist is the U(1) connection A_J = J (b_z dt + b_t dz).

(2) A FRAME ROTATION SHIFTS IT BY A GRADIENT, SO ITS CURVATURE IS ALL THAT IS PHYSICAL.  The spinor
    rotation S = exp(theta g2 g3 / 2) about the circle direction, theta(t,z) arbitrary, conjugates
    g0 d_t + g1 d_z into itself plus  -(i/2) theta_t g5 g1 - (i/2) theta_z g5 g0  (exact).  The twist
    term is removable by a frame rotation exactly when  F = d_t b_t - d_z b_z  vanishes, and with
    C50's b_z = c_t e^{-2 psi}/4, b_t = c_z e^{-2 psi}/4, c_a = R e^{2P} Q_a, P = 2 psi - ln R,
          F = (1/4) e^{P} (P_t Q_z - P_z Q_t)                        (exact),
    a quarter of the hyperbolic plane's area form e^P dP ^ dQ pulled back by the wave map.  It vanishes
    identically on every homogeneous member (no z) and on every member whose image is a curve.  On the
    homogeneous members, then, the splitting E = +/-(k -/+ b) is the spin--rotation coupling of a
    frame turning against the fixed principal axes, and it is removed by turning the frame back (C50).

(3) THE HOLONOMY IS THE ENCLOSED AREA.  Round the spatial circle the J-holonomy is J W with
          W = oint b_t dz = (1/4) oint e^{P} dQ = H/4,
    H the signed area enclosed by the image of the circle, which P11_propagating_chiral_member shows
    is invariant under every constant unimodular change of torus basis, reversed by Q -> -Q, zero on
    the polarized and homogeneous members, and of the helicity's sign.  A single-valued frame rotation
    shifts W by a multiple of 2 pi (theta winding by 4 pi), so W mod 2 pi is the invariant.

(4) THE FLUX SPLITS THE CHIRAL SPECTRA.  In temporal gauge (b_z = 0) the zero-mode Hamiltonian on a
    circle of length L is H = -(k Sigma + b_t g5).  With k in (2 pi Z + s)/L, s in {0, pi} the spin
    structure, and b_t made uniform by a z-dependent rotation, computed:
          chirality +1 : E in (2 pi Z + s - W)/L ,     chirality -1 : E in (2 pi Z + s + W)/L .
    The two spectra are mirror images, E -> -E, and coincide exactly when W is a multiple of pi.

(5) ITS CHANGE SINKS ONE CHIRALITY.  As W increases, every chirality +1 level moves down and every
    chirality -1 level moves up.  Over one flux quantum, W -> W + 2 pi, two levels cross zero
    downward, both of chirality +1, and two cross upward, both of chirality -1; each J sector keeps its
    number.  dW/dt = oint F dz, so the sign of the change of the graviton's helicity invariant decides
    which chirality's levels sink.

  ==> On the homogeneous members the twist is a frame effect and the two chiralities are not
      distinguished.  On the propagating members the graviton's helicity invariant is, up to the factor
      1/4, the flux the fermion's transverse zero mode sees: it splits the chiralities' spectra, and its
      change moves levels of one chirality across zero.

--------------------------------------------------------------------------------------------------
CHECKS THAT COULD HAVE FAILED.  Every identity in (1) and (2) is asserted as an exact symbolic zero; a
wrong coefficient (theta/3, or F built with the wrong sign) is asserted to fail.  The spectra in (4) are
read off the 4x4 Hamiltonian's eigenvalues with each eigenvector's g5 measured, not assumed, and the
coincidence at W = 0 and W = pi is asserted alongside the failure to coincide at generic W.  The level
flow in (5) is counted by tracking eigenvalues across zero over a sweep of W.

NOT CLAIMED.  Transverse momenta: on k_x, k_y != 0 a frame rotation also turns the two transverse
masses into each other, and the spectrum there is not computed.  The filled-sea (quantised) chirality
is not computed; (5) is a statement about single-particle levels.  A test field only: no back-reaction.
"""

import numpy as np
import sympy as sp

print(__doc__.split("CHECKS THAT COULD HAVE FAILED")[0])
BAR = "=" * 78

# ---------------------------------------------------------------- the Clifford algebra (C50's rep)
I2 = sp.eye(2); Z2 = sp.zeros(2)
sx = sp.Matrix([[0, 1], [1, 0]]); sy = sp.Matrix([[0, -sp.I], [sp.I, 0]]); sz = sp.Matrix([[1, 0], [0, -1]])
def blk(a, b, c, d): return sp.Matrix(sp.BlockMatrix([[a, b], [c, d]]))
G = [blk(Z2, I2, -I2, Z2)] + [blk(Z2, s, s, Z2) for s in (sx, sy, sz)]
G5 = sp.simplify(sp.I*G[0]*G[1]*G[2]*G[3])
ETA = sp.diag(-1, 1, 1, 1)
for a in range(4):
    for b in range(4):
        assert sp.simplify(G[a]*G[b] + G[b]*G[a] - 2*ETA[a, b]*sp.eye(4)) == sp.zeros(4)
Z4 = sp.zeros(4)

print(BAR); print("(1) THE TWIST IS A CONNECTION FOR THE TRANSVERSE SPIN"); print(BAR)
J = sp.I*G[2]*G[3]
SIG = G[0]*G[1]
assert sp.simplify(J*J - sp.eye(4)) == Z4
assert sp.simplify(J*G[0] - G[0]*J) == Z4 and sp.simplify(J*G[1] - G[1]*J) == Z4
assert sp.simplify(G5 - SIG*J) == Z4
assert sp.simplify(G5*G[1] - J*G[0]) == Z4 and sp.simplify(G5*G[0] - J*G[1]) == Z4
print("  J = i g2 g3:  J^2 = 1,  [J, g0] = [J, g1] = 0,  g5 = Sigma J               [exact]")
print("  i b_z g5 g1 + i b_t g5 g0 = i J (b_z g0 + b_t g1)                          [exact]")
# CONTROL: the identity is specific -- with g5 g1 -> g5 g0 swapped it fails.
assert sp.simplify(G5*G[1] - J*G[1]) != Z4
print("  CONTROL: g5 g1 = J g1 is FALSE -- the components are exchanged          [fires]")

print(); print(BAR); print("(2) A FRAME ROTATION SHIFTS IT BY A GRADIENT; F IS THE AREA FORM"); print(BAR)
t, z = sp.symbols('t z', real=True)
th = sp.Function('theta')(t, z)
G23 = G[2]*G[3]
S = sp.cos(th/2)*sp.eye(4) + sp.sin(th/2)*G23
Si = sp.cos(th/2)*sp.eye(4) - sp.sin(th/2)*G23
assert sp.simplify(S*Si - sp.eye(4)) == Z4
chi = sp.Matrix([sp.Function('f%d' % i)(t, z) for i in range(4)])
D = lambda v: G[0]*sp.diff(v, t) + G[1]*sp.diff(v, z)
shift = sp.simplify(Si*D(S*chi) - D(chi))
want = (-sp.I/2*sp.diff(th, t)*G5*G[1] - sp.I/2*sp.diff(th, z)*G5*G[0])*chi
assert sp.simplify(shift - want) == sp.zeros(4, 1)
print("  S^-1 (g0 d_t + g1 d_z) S = g0 d_t + g1 d_z - (i/2) th_t g5 g1 - (i/2) th_z g5 g0   [exact]")
wrong = (-sp.I/3*sp.diff(th, t)*G5*G[1] - sp.I/2*sp.diff(th, z)*G5*G[0])*chi
assert sp.simplify(shift - wrong) != sp.zeros(4, 1)
print("  CONTROL: the same identity with theta_t/3 is FALSE                    [fires]")
# so (b_z, b_t) -> (b_z - th_t/2, b_t - th_z/2): removable iff d_t b_t = d_z b_z
P = sp.Function('P')(t, z); Q = sp.Function('Q')(t, z); R = sp.Function('R')(t, z)
psi = (P + sp.log(R))/2
b_z = R*sp.exp(2*P)*sp.diff(Q, t)*sp.exp(-2*psi)/4
b_t = R*sp.exp(2*P)*sp.diff(Q, z)*sp.exp(-2*psi)/4
F = sp.simplify(sp.diff(b_t, t) - sp.diff(b_z, z))
F_claim = sp.exp(P)*(sp.diff(P, t)*sp.diff(Q, z) - sp.diff(P, z)*sp.diff(Q, t))/4
assert sp.simplify(F - F_claim) == 0
assert sp.simplify(sp.simplify(b_t) - sp.exp(P)*sp.diff(Q, z)/4) == 0
print("  b_t = e^P Q_z / 4,  b_z = e^P Q_t / 4,  F = d_t b_t - d_z b_z = (1/4) e^P (P_t Q_z - P_z Q_t)  [exact]")
assert sp.simplify(F + F_claim) != 0
print("  CONTROL: F = -(1/4) e^P (...) is FALSE                                 [fires]")
# homogeneous members: no z-dependence -> F = 0 identically
Ph = sp.Function('P')(t); Qh = sp.Function('Q')(t)
Fh = F_claim.subs({P: Ph, Q: Qh}).doit()
assert sp.simplify(Fh) == 0
# image a curve: P = p(u), Q = q(u), u(t,z) -> F = 0
u = sp.Function('u')(t, z); p_ = sp.Function('p'); q_ = sp.Function('q')
Fc = F_claim.subs({P: p_(u), Q: q_(u)}).doit()
assert sp.simplify(Fc) == 0
print("  F = 0 identically on every homogeneous member and every member whose image is a curve  [exact]")
# a genuinely two-dimensional image does not have F = 0
Fg = F_claim.subs({P: sp.sin(t - z), Q: sp.cos(t + z)}).doit()
assert sp.simplify(Fg) != 0
print("  CONTROL: a map with two-dimensional image has F != 0                  [fires]")

print(); print(BAR); print("(3) THE HOLONOMY IS A QUARTER OF THE ENCLOSED AREA"); print(BAR)
# d(e^P dQ) = e^P dP ^ dQ, so oint e^P dQ over the image loop is its signed enclosed area
pp, qq = sp.symbols('p q', real=True)
assert sp.simplify(sp.diff(sp.exp(pp), pp) - sp.exp(pp)) == 0
assert sp.simplify(sp.sqrt(sp.Matrix([[1, 0], [0, sp.exp(2*pp)]]).det()) - sp.exp(pp)) == 0
print("  d(e^P dQ) = e^P dP ^ dQ = the area form of dP^2 + e^{2P} dQ^2, so by Stokes")
print("  W = oint b_t dz = (1/4) oint e^P dQ = H/4, H the signed area the image loop encloses  [exact]")
# numerical: a loop around a hyperbolic disc of radius r encloses 2 pi (cosh r - 1)
for rr in (0.1, 0.7, 1.5):
    s_ = np.linspace(0, 2*np.pi, 20001)
    # disc about (P,Q) = (0,0) in the upper half plane w = Q + i e^{-P}: centre i, radius rr
    wc = 1j*np.cosh(rr) + np.sinh(rr)*np.exp(1j*s_)        # euclidean circle of the hyperbolic disc
    Qs = wc.real; Ps = -np.log(wc.imag)
    Hn = np.trapezoid(np.exp(Ps)*np.gradient(Qs, s_), s_)
    assert abs(abs(Hn) - 2*np.pi*(np.cosh(rr) - 1)) < 1e-6*max(1, Hn), (rr, Hn)
print("  oint e^P dQ round a hyperbolic disc of radius r = 2 pi (cosh r - 1) in modulus, r = .1, .7, 1.5  [measured]")

print(); print(BAR); print("(4) THE FLUX SPLITS THE CHIRAL SPECTRA"); print(BAR)
nG = [np.array(g, dtype=complex) for g in G]
nG5 = np.array(G5, dtype=complex)
nSIG = nG[0] @ nG[1]
L = 2*np.pi
def spectra(W, s, nmax=12):
    bt = W/L
    out = {+1: [], -1: []}
    for n in range(-nmax, nmax + 1):
        k = (2*np.pi*n + s)/L
        Hk = -(k*nSIG + bt*nG5)
        assert np.allclose(Hk, Hk.conj().T)
        ev, vec = np.linalg.eigh(Hk)
        for e, v in zip(ev, vec.T):
            ch = float(np.real(v.conj() @ nG5 @ v))
            assert abs(abs(ch) - 1) < 1e-12           # each eigenvector is a chirality eigenvector
            out[int(round(ch))].append(e)
    return {c: np.sort(np.array(v)) for c, v in out.items()}
def ladder(W, s, sign, nmax=12):
    # the predicted set (2 pi Z + s + sign*W)/L, each value twice, inside the computed window
    vals = [(2*np.pi*m + s + sign*W)/L for m in range(-4*nmax, 4*nmax)]
    return np.sort(np.array(vals))
for s in (0.0, np.pi):
    for W in (0.37, 1.9):
        sp_ = spectra(W, s)
        for c, sign in ((+1, -1), (-1, +1)):
            pred = ladder(W, s, sign)
            win = sp_[c][np.abs(sp_[c]) < 6]
            # every computed level is in the predicted ladder, with multiplicity two
            for e in win:
                assert np.min(np.abs(pred - e)) < 1e-12, (s, W, c, e)
            u_, cnt = np.unique(np.round(win, 9), return_counts=True)
            assert np.all(cnt == 2), cnt
        assert not np.allclose(sp_[+1][np.abs(sp_[+1]) < 6][:6], sp_[-1][np.abs(sp_[-1]) < 6][:6])
        assert np.allclose(np.sort(-sp_[+1]), sp_[-1])          # mirror images E -> -E
print("  chirality +1: E in (2 pi Z + s - W)/L,  chirality -1: E in (2 pi Z + s + W)/L,  each twice")
print("  (s = 0 and pi, W = 0.37 and 1.9; mirror images under E -> -E)                  [measured]")
for s in (0.0, np.pi):
    for W in (0.0, np.pi):
        sp_ = spectra(W, s)
        a_, b_ = sp_[+1][np.abs(sp_[+1]) < 5.7], sp_[-1][np.abs(sp_[-1]) < 5.7]
        assert len(a_) == len(b_) and np.allclose(a_, b_)
print("  CONTROL: at W = 0 and W = pi the two chiralities' spectra coincide     [fires]")

print(); print(BAR); print("(5) ITS CHANGE SINKS ONE CHIRALITY"); print(BAR)
Ws = np.linspace(0.013, 0.013 + 2*np.pi, 4001)
down = {+1: 0, -1: 0}; up = {+1: 0, -1: 0}
prev = None
for W in Ws:
    cur = spectra(W, 0.0, nmax=6)
    if prev is not None:
        for c in (+1, -1):
            a, b = prev[c], cur[c]
            down[c] += int(np.sum(a >= 0) - np.sum(b >= 0)) if np.sum(b >= 0) < np.sum(a >= 0) else 0
            up[c] += int(np.sum(b >= 0) - np.sum(a >= 0)) if np.sum(b >= 0) > np.sum(a >= 0) else 0
    prev = cur
print(f"  over W -> W + 2 pi:  chirality +1 crosses down {down[+1]}, up {up[+1]};"
      f"  chirality -1 crosses down {down[-1]}, up {up[-1]}")
assert down[+1] == 2 and up[+1] == 0 and down[-1] == 0 and up[-1] == 2
# each J sector keeps its number: label the levels by J = Sigma g5 and count the crossings per sector
nJ = 1j*nG[2] @ nG[3]
# the J- and g5-labels commute with H, so diagonalise H + small*J to separate degenerate pairs
def jlevels(W):
    out = {+1: [], -1: []}
    for n in range(-6, 7):
        Hk = -((2*np.pi*n)/L*nSIG + (W/L)*nG5)
        ev, vec = np.linalg.eigh(Hk + 1e-7*nJ + 1e-8*nG5)
        for v in vec.T:
            e = float(np.real(v.conj() @ Hk @ v)); jv = float(np.real(v.conj() @ nJ @ v))
            assert abs(abs(jv) - 1) < 1e-9
            out[int(round(jv))].append(e)
    return out
a0, a1 = jlevels(Ws[0]), jlevels(Ws[-1])
for jj in (+1, -1):
    assert np.sum(np.array(a0[jj]) < 0) == np.sum(np.array(a1[jj]) < 0)
    lv = np.array(a0[jj]); assert len(lv) == len(a1[jj])
print("  each J sector has as many levels below zero after the flux quantum as before    [measured]")
print("  two levels cross zero downward, both chirality +1; two cross upward, both chirality -1  [measured]")
# CONTROL: the flow reverses with the direction of the sweep
down2 = {+1: 0, -1: 0}; prev = None
for W in Ws[::-1]:
    cur = spectra(W, 0.0, nmax=6)
    if prev is not None:
        for c in (+1, -1):
            if np.sum(cur[c] >= 0) < np.sum(prev[c] >= 0):
                down2[c] += int(np.sum(prev[c] >= 0) - np.sum(cur[c] >= 0))
    prev = cur
assert down2[-1] == 2 and down2[+1] == 0
print("  CONTROL: sweeping W downward sinks chirality -1 instead               [fires]")

print(); print(BAR)
print("""ESTABLISHED.  The twist's coupling to the Dirac field's transverse zero mode is a U(1) connection,
opposite for the two transverse spins, whose curvature is a quarter of the hyperbolic area form pulled
back by the wave map and whose holonomy round the spatial circle is a quarter of the area the image loop
encloses.  On the homogeneous members it is a frame effect.  On the propagating members its holonomy is
the graviton's helicity invariant, H/4; it splits the two chiralities' zero-mode spectra into mirror
images, (2 pi Z + s -/+ W)/L, and as it changes the levels crossing zero downward all carry one
chirality, fixed by the sign of the change.""")
print(BAR)
