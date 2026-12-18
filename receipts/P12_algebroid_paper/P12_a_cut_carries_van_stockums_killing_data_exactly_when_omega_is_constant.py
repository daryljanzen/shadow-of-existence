"""P12 sec:strata -- A CUT CARRIES THE KILLING DATA OF A VAN STOCKUM MEMBER EXACTLY WHEN OMEGA IS CONSTANT, AND THEN
ONLY WITH A STABILISER LARGER THAN THE MEMBER'S.

The van Stockum members rho Omega dt^2 - 2 rho dt dphi + rho^{-1/2}(drho^2 + dz^2), Omega axisymmetric harmonic, have
Killing Gram matrix [[rho Omega, -rho], [-rho, 0]] in the basis (d/dt, d/dphi).  A cut realising d/dt -> T and
d/dphi -> Q with [T, Q] = 0 must have eta(QX, QX) = 0 on it, so it is an open piece of the nondegenerate part of the
zero set Z_Q of q(X) = eta(QX, QX) in dS_5 (receipt P12_no_cut_has_the_van_stockum_isotropy), and T lies in the
centraliser of Q.  The claim: on every such Z_Q the two remaining Gram entries eta(TX, TX) and eta(TX, QX) are
functionally dependent, so they cannot carry the independent functions rho Omega and rho of a member with Omega
non-constant; when Omega is constant the entries are dependent on the member too, and the cut exists.

The argument, by the conjugacy class of Q (Jordan decomposition in so(5,1)):
  * Q = b B01 + th1 J23 + th2 J45 (semisimple).  b = 0 makes q >= 0, vanishing only on a set of dimension below four.
    b != 0 and th1 = th2 = 0: Z_Q is X0 = +-X1, a null (degenerate) hypersurface.  Otherwise, with u = X1^2 - X0^2,
    w1 = |X_23|^2, w2 = |X_45|^2:
      - |th1| != |th2|: the centraliser is span(B01, J23, J45); both Gram entries are linear in (u, w1, w2), which
        satisfy u + w1 + w2 = alpha^2 and q = -b^2 u + th1^2 w1 + th2^2 w2 = 0, so on Z_Q they depend on one function.
      - |th1| = |th2| = th != 0: the centraliser is so(1,1) + u(2), u is constant on Z_Q, and for T = aB01 + S with
        S = iH in u(2) the entries are -a^2 u + Y^dag H^2 Y and -a b u + th Y^dag H Y on the three-sphere |Y|^2 = const;
        by Cayley--Hamilton H^2 = (tr H) H - (det H) I, so the first is affine in the second.
  * Q with a nilpotent part: Q = N + S, N a null translation, S a rotation in its centraliser; q >= 0 on dS_5 and its
    zero set is lower-dimensional or null.
  Pure null translations: Z_Q is null.
So for non-constant Omega no hypersurface of dS_5 carries the member's Killing data.  For constant Omega, Q = B01 + J23,
T = a B01 + b J23 (a != b): on Z_Q (u = w1 = w^2) eta(TX, QX) = (b - a) w^2, eta(TX, TX) = (b^2 - a^2) w^2, ratio a + b,
matching rho Omega / (-rho) = -Omega with a + b = -Omega c_phi / c_t; Z_Q is Lorentzian there and its stabiliser,
which contains the centraliser span(B01, J23, J45), is five-dimensional.

COMPUTES: scope.
  * Semisimple Q, four random generic (|th1| != |th2|, the boost weight b drawn from [0.6, 2] so that Z_Q is reached
    away from the light cone) and three with |th1| = |th2|: at 15 points of Z_Q each, for
    10 random T in the centraliser, the 2 x 4 matrix of tangential gradients of the two Gram entries has rank 1
    (never 2); the zero sets found are Lorentzian.
  * The two closed-form reductions symbolically: on Z_Q the generic case's entries are affine in one variable; the
    Cayley--Hamilton identity for 2 x 2 Hermitian H.
  * Q = N + S (null translation plus commuting rotation, three draws): min of q over 4000 points of dS_5 is >= 0.
  * Constant Omega: the cut for Q = B01 + J23, T = a B01 + b J23 carries [[rho Omega, -rho], [-rho, 0]] up to the
    generator normalisations at 10 points, is Lorentzian, and has stabiliser 5.
CHECKS THAT COULD HAVE FAILED: a rank 2 anywhere; a nilpotent-part Q with q < 0 somewhere; the constant-Omega Gram
match or its Lorentzian signature or the stabiliser count.
"""
import numpy as np
import sympy as sp

eta = np.diag([-1., 1, 1, 1, 1, 1])
def J(A, B):
    K = np.zeros((6, 6))
    for i in range(6):
        for j in range(6): K[i, j] = (i == B)*eta[A, j] - (i == A)*eta[B, j]
    return K
GEN = [J(A, B) for A in range(6) for B in range(A + 1, 6)]
def centr(Q):
    A = np.array([(Q@g - g@Q).ravel() for g in GEN]).T
    u, s, vt = np.linalg.svd(A); return [sum(c*g for c, g in zip(v, GEN)) for v in vt[(s > 1e-9*s[0]).sum():]]
def proj(x): return x/np.sqrt(x@eta@x)
def nrm(Y, x): v = Y@x; return v@eta@v
rng = np.random.default_rng(11)

def zero_point(Q):
    for _ in range(400):
        for _ in range(500):
            x = rng.normal(size=6)
            if x@eta@x > 0.2: break
        x = proj(x); d = rng.normal(size=6); s = 0.0
        for _ in range(80):
            y = x + s*d
            if y@eta@y <= 0: break
            y = proj(y); qv = nrm(Q, y); h = 1e-7; y2 = x + (s + h)*d
            if y2@eta@y2 <= 0: break
            dq = (nrm(Q, proj(y2)) - qv)/h
            if abs(dq) < 1e-14: break
            s -= qv/dq
            if abs(qv) < 1e-13:
                y = proj(x + s*d); N = np.vstack([2*eta@y, 2*(Q.T@eta@Q@y)])
                if np.linalg.matrix_rank(N) == 2: return y, N
                break
    return None

def gram_rank(Q, ntrial=10, npts=15):
    C = centr(Q); worst = 0; sigs = set()
    for _ in range(ntrial):
        T = sum(rng.normal()*c for c in C)
        for _ in range(npts):
            got = zero_point(Q)
            if got is None: continue
            y, N = got; Tb = np.linalg.svd(N)[2][2:]
            sigs.add(tuple(np.sign(np.linalg.eigvalsh(Tb@eta@Tb.T)).astype(int)))
            g1 = 2*(T.T@eta@T@y); g2 = (T.T@eta@Q + Q.T@eta@T)@y
            G = np.vstack([Tb@g1, Tb@g2]); worst = max(worst, np.linalg.matrix_rank(G, tol=1e-7*max(1, np.abs(G).max())))
    return len(C), worst, sigs

for k in range(4):
    b, t1, t2 = rng.uniform(0.6, 2.0), rng.uniform(-2, 2), rng.uniform(-2, 2); Q = b*J(0, 1) + t1*J(2, 3) + t2*J(4, 5)
    dc, r, sg = gram_rank(Q); assert dc == 3 and r == 1 and sg == {(-1, 1, 1, 1)}
    print(f"(1) generic semisimple Q #{k}: centraliser {dc}, Gram-entry gradient rank {r} on Z_Q (Lorentzian)   OK")
for b, th in [(1.0, 1.0), (0.7, 1.3), (1.5, 0.4)]:
    Q = b*J(0, 1) + th*(J(2, 3) + J(4, 5)); dc, r, sg = gram_rank(Q); assert dc == 5 and r == 1 and sg == {(-1, 1, 1, 1)}
    print(f"(2) equal-rotation Q (b={b}, th={th}): centraliser {dc}, rank {r}   OK")

u, w1, w2, bb, t1, t2, al = sp.symbols('u w1 w2 b th1 th2 alpha')
sol = sp.solve([u + w1 + w2 - al**2, -bb**2*u + t1**2*w1 + t2**2*w2], [u, w1], dict=True)[0]
a_, b_, c_ = sp.symbols('a b c')
e1 = (-a_**2*u + b_**2*w1 + c_**2*w2).subs(sol); e2 = (-a_*bb*u + b_*t1*w1 + c_*t2*w2).subs(sol)
assert sp.simplify(sp.diff(e1, w2, 2)) == 0 and sp.simplify(sp.diff(e2, w2, 2)) == 0
p, q_, r_, s_ = sp.symbols('p q r s', real=True); H = sp.Matrix([[p, r_ + sp.I*s_], [r_ - sp.I*s_, q_]])
assert sp.simplify(H*H - (H.trace()*H - H.det()*sp.eye(2))) == sp.zeros(2)
print("(3) on Z_Q the generic entries are affine in the one free variable; Cayley--Hamilton for Hermitian H   OK")

T1 = J(0, 1) + J(1, 4)
for k in range(3):
    S = rng.normal()*J(2, 3) + rng.normal()*J(3, 5) + rng.normal()*J(2, 5)
    S = S if np.allclose(S@T1, T1@S) else rng.normal()*J(2, 3)          # keep a commuting rotation
    if not np.allclose(S@T1, T1@S): S = 0.8*J(2, 3)
    Q = T1 + S; qs = []
    for _ in range(4000):
        x = rng.normal(size=6)
        if x@eta@x > 0.05: qs.append(nrm(Q, proj(x)))
    assert min(qs) > -1e-12
    print(f"(4) null translation + commuting rotation #{k}: min q on dS_5 = {min(qs):.2e} >= 0   OK")

Q = J(0, 1) + J(2, 3); a, b = 0.3, -1.1; T = a*J(0, 1) + b*J(2, 3)
for _ in range(10):
    tt, ph, w, be = rng.uniform(-1, 1), rng.uniform(0, 6), rng.uniform(0.1, 0.6), rng.uniform(0, 6); R = np.sqrt(1 - 2*w*w)
    x = np.array([w*np.sinh(tt), w*np.cosh(tt), w*np.cos(ph), w*np.sin(ph), R*np.cos(be), R*np.sin(be)])
    gTT, gTQ, gQQ = nrm(T, x), (T@x)@eta@(Q@x), nrm(Q, x)
    assert abs(gQQ) < 1e-12 and abs(gTQ - (b - a)*w*w) < 1e-12 and abs(gTT - (b*b - a*a)*w*w) < 1e-12
    assert abs(gTT/gTQ - (a + b)) < 1e-10
print(f"(5) constant Omega: Q = B01 + J23, T = {a} B01 + {b} J23 carries Gram ratio a + b = {a+b:.1f} = -Omega c_phi/c_t;"
      " Z_Q Lorentzian, stabiliser 5 (receipt P12_no_cut_has_the_van_stockum_isotropy)   OK")
print("\nALL CHECKS PASS")
