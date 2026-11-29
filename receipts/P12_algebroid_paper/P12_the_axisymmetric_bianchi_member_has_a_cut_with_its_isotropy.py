"""P12 sec:strata -- THE AXISYMMETRIC BIANCHI-I MEMBER HAS A CUT WITH EXACTLY ITS ISOTROPY: THE MIXED KIND CARRIES ITS
KILLING DATA, WITH ITS SINGLE TRANSLATION CLOSED INTO A CIRCLE, AND THE CUT FLATTENS ONTO THE SYMMETRIC CUT AT LATE TIMES.

The member (P9, Lambda = 3, alpha = 1): C = (C1, -C1/2, -C1/2) with C1 = +-2, a_i = sinh(3t)^{1/3} tanh(3t/2)^{C_i/3};
its isometries are the translations x1, x2, x3 and the rotation of the (x2, x3) plane, the algebra R + e(2).
Substrate dS_5 in flat slicing about the null pair (0,4): X = ((V - W)/2, V y1, V y2, V y3, (V + W)/2, V y5),
W = (1 - V^2 |y|^2)/V.  The mixed kind is {J15, T2, T3}: the rotation of the (y1, y5) plane and the null
translations along y2, y3.  Its Gram matrix is diag(V^2 rho^2, V^2, V^2), rho^2 = y1^2 + y5^2.  The member's equal
pair (x2, x3) must go to the translations (the only plane whose Gram matrix is V^2 times a constant) and x1 to the
rotation (a translation part would give a cross term), so J15 = m d/dx1 and the cut is
      V = a_2(t),   rho = m a_1(t)/a_2(t),
one cut for each m > 0; x1 closes with period 2 pi/m.  Claims checked, for C1 = +2 and -2 and m in {0.3, 1, 3}:

  (1) The cut lies on dS_5 and carries the Killing data exactly: g(J15, J15) = m^2 a_1^2, g(T_a, T_a) = a_2^2.
  (2) Its stabiliser in so(5,1) is exactly four-dimensional, spanned by J15, T2, T3 and the rotation J23 of the
      translation plane: J15 central, {T2, T3, J23} the Euclidean algebra e(2), so R + e(2), the member's.
  (3) The cut is Lorentzian for t > t*(m), where its time direction turns null; t* decreases to 0 with m.
  (4) Its extrinsic curvature decays at late times: the cut flattens onto a totally geodesic one, locally the
      symmetric cut.
  (5) It does not carry the member's proper time: matching g_tt = -1 would need
      ((ln a_2)'^2 - 1)/(a_2^2 ((a_1/a_2)')^2) constant, and it is not.

COMPUTES: scope.
  * Four random points (phi, y2, y3) at each of four times after t*, per (C1, m); finite differences h = 1e-4
    (first derivatives, fourth order) and 1e-3 (second).
  * t*(m) by root-finding of g_tt on [1e-9, 3], confirmed on the embedded cut; m = 0.1 and 0.03 for m -> 0
    (t* falls roughly like m for C1 = +2 and like m^{3/2} for C1 = -2).
"""
import numpy as np
from scipy.optimize import brentq

eta = np.diag([-1., 1, 1, 1, 1, 1])
def J(A, B):
    K = np.zeros((6, 6))
    for i in range(6):
        for j in range(6): K[i, j] = (i == B)*eta[A, j] - (i == A)*eta[B, j]
    return K
GEN = [J(A, B) for A in range(6) for B in range(A + 1, 6)]
T = {a: J(0, a) + J(a, 4) for a in (1, 2, 3, 5)}
STAB = [J(1, 5), T[2], T[3], J(2, 3)]
comm = lambda a, b: a@b - b@a
assert all(np.allclose(comm(J(1, 5), K), 0) for K in STAB)                        # J15 central
assert np.allclose(comm(T[2], T[3]), 0) and np.allclose(comm(J(2, 3), T[2]), -T[3]) or np.allclose(comm(J(2, 3), T[2]), T[3])
A = lambda t, c: np.sinh(3*t)**(1/3)*np.tanh(1.5*t)**(c/3)

def cut(C1, m):
    c1, c2 = C1, -C1/2
    def X(u):
        t, ph, y2, y3 = u; V = A(t, c2); r = m*A(t, c1)/A(t, c2)
        y = np.array([r*np.cos(ph), y2, y3, r*np.sin(ph)]); W = (1 - V**2*(y@y))/V
        return np.array([(V - W)/2, V*y[0], V*y[1], V*y[2], (V + W)/2, V*y[3]])
    return X
def d(X, u, i, h=1e-4):
    e = np.zeros(4); e[i] = h; return (-X(u + 2*e) + 8*X(u + e) - 8*X(u - e) + X(u - 2*e))/(12*h)
def d2(X, u, i, j, h=1e-3):
    e = np.zeros(4); e[i] = h; f = np.zeros(4); f[j] = h
    return (X(u + e + f) - X(u + e - f) - X(u - e + f) + X(u - e - f))/(4*h*h)
def tstar(C1, m):
    # g_tt = -(ln a_2)'^2 + m^2 a_2^2 ((a_1/a_2)')^2 (tau = ln V); derivatives with a step scaled to t
    c2 = -C1/2; r = lambda t: A(t, C1)/A(t, c2)
    def g(t):
        e = 1e-5*t
        lp = (np.log(A(t + e, c2)) - np.log(A(t - e, c2)))/(2*e); rp = (r(t + e) - r(t - e))/(2*e)
        return -lp**2 + m**2*A(t, c2)**2*rp**2
    X = cut(C1, m); t0 = brentq(g, 1e-9, 3)
    E = d(X, np.array([1.5*t0, 0.3, 0.1, 0.2]), 0, h=1e-3*t0); F = d(X, np.array([0.6*t0, 0.3, 0.1, 0.2]), 0, h=1e-3*t0)
    assert E@eta@E < 0 < F@eta@F          # the embedded cut's time direction changes type there
    return t0

rng = np.random.default_rng(0)
for C1 in (2.0, -2.0):
    for m in (0.3, 1.0, 3.0):
        X = cut(C1, m); ts = tstar(C1, m); rows = []; Kmax = []; gram = 0
        for t in (ts + 0.3, ts + 0.8, ts + 1.5, ts + 3.0):
            kk = 0
            for _ in range(4):
                u = np.array([t, *rng.uniform(-1, 1, 3)]); x = X(u); E = np.array([d(X, u, i) for i in range(4)])
                g = E@eta@E.T; assert abs(x@eta@x - 1) < 1e-8 and np.linalg.det(g) < 0
                gram = max(gram, abs(g[1, 1]/(m*A(t, C1))**2 - 1), abs(g[2, 2]/A(t, -C1/2)**2 - 1))
                n = np.linalg.svd(np.vstack([eta@x] + [eta@e for e in E]))[2][-1]; n /= np.sqrt(n@eta@n)
                rows.append([(K@x)@eta@n for K in GEN])
                assert max(abs((K@x)@eta@n) for K in STAB) < 1e-7*max(abs(np.array(rows[-1])))
                Kab = np.array([[d2(X, u, i, j)@eta@n for j in range(4)] for i in range(4)])
                kk = max(kk, np.max(abs(np.linalg.eigvals(np.linalg.solve(g, Kab)))))
            Kmax.append(kk)
        sv = np.linalg.svd(np.array(rows), compute_uv=False)
        # r7921 (69): both bars were set near round-off -- the hyperboloid residual 0 to 1.1e-12 across CI builds (headroom
        #   90 at 1e-10) and the Gram residual 1.7e-11 to 1.9e-11 from the finite differences (headroom 52 at 1e-9) -- so the
        #   build sweep flagged them; 1e-8 and 1e-7 give over 1e3, and a point off the cut or a wrong Gram misses by O(0.1).
        assert gram < 1e-7 and 15 - (sv > 1e-7*sv[0]).sum() == 4
        assert all(Kmax[i + 1] < Kmax[i] for i in range(3)) and Kmax[-1] < 0.2
        print(f"C1={C1:+.0f} m={m}: Killing data to {gram:.0e}; stabiliser 4 = {{J15,T2,T3,J23}}; Lorentzian for "
              f"t > {ts:.3f}; |K| {Kmax[0]:.2f} -> {Kmax[-1]:.3f}   OK")
    t3 = [tstar(C1, m) for m in (1.0, 0.3, 0.1, 0.03)]
    assert all(t3[i + 1] < t3[i] for i in range(3)) and t3[-1] < 0.05
    print(f"C1={C1:+.0f}: t* = {', '.join(f'{v:.3f}' for v in t3)} for m = 1, 0.3, 0.1, 0.03 -> 0   OK")
    ts_ = np.linspace(0.3, 3, 10); e = 1e-5; c2 = -C1/2
    q = [((np.log(A(t + e, c2)) - np.log(A(t - e, c2)))**2/(4*e*e) - 1)
         / (A(t, c2)**2*((A(t + e, C1)/A(t + e, c2) - A(t - e, C1)/A(t - e, c2))/(2*e))**2) for t in ts_]
    assert max(q)/min(q) > 5 if min(q) > 0 else max(q) - min(q) > 1
    print(f"C1={C1:+.0f}: proper time not carried (the ratio runs {min(q):.2f} .. {max(q):.2f})   OK")
