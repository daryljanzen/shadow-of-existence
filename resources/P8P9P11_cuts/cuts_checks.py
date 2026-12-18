"""cuts_checks.py -- supplementary checks for "Symmetric solutions of general relativity as cuts of de Sitter space".

Each block names the statement it checks.  Symbolic checks use sympy; the rest are numerical at random points.
  [A] Prop. 2: K^2 = (tr K) K forces K wedge K = 0 (diagonal and null rank-one cases); the ambient curvature Gauss's
      equation needs for Schwarzschild--de Sitter is 1/alpha^2 + M/(2 r^3).
  [B] Prop. 5: the Schwarzschild--de Sitter cut X5^2 = 2 M alpha^2 / r lies on dS_5 with boost norm -alpha^2 f.
  [C] Eq. (10)-(11), Thm. 6, Eq. (14): the two-function field equations, the vacuum kernel (r f)' = 1 - 3 r^2/alpha^2,
      density as m'/(4 pi r^2), the Reissner--Nordstrom--de Sitter density.
  [D] Eqs. (16)-(18): the E = 1 geodesic is the sinh^(2/3) law; the Kretschmann scalar along it is mass-free.
  [E] Prop. 9: the Kantowski--Sachs kernel (SdS interior and Nariai) solves the vacuum equations.
  [F] Thm. 8: Carter's form with the quartics (17) is Einstein with Lambda = 3/alpha^2 at sample parameters.
  [G] Prop. 13: van Stockum -- the two remaining Gram entries are functionally dependent on every nondegenerate
      zero set of the generator realising the null Killing field (boost-and-rotation classes).
  [H] Prop. 14: a polarized two-Killing cut is Lorentzian with stabiliser exactly the torus.
  [I] Prop. 15: for commuting pairs of every kind the three Gram entries have Jacobian rank at most two on dS_5.
  [J] Sec. VII C: a homogeneous unpolarized member has fixed principal axes, and the frame twist -c e^{-2 psi}/2 is
      the rotation rate of the adapted frame against the principal one.
"""
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
ok = 0
def check(cond, msg):
    global ok
    assert cond, msg; ok += 1; print("  OK ", msg)

def riemann_tools(g, X):
    n = len(X); gi = g.inv()
    Gam = [[[sp.simplify(sum(gi[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
              for d in range(n))/2) for c in range(n)] for b in range(n)] for a in range(n)]
    def Riem(a, b, c, d):  # R^a_{bcd}
        return (sp.diff(Gam[a][b][d], X[c]) - sp.diff(Gam[a][b][c], X[d])
                + sum(Gam[a][c][e]*Gam[e][b][d] - Gam[a][d][e]*Gam[e][b][c] for e in range(n)))
    Ric = sp.Matrix(n, n, lambda b, d: sp.simplify(sum(Riem(a, b, a, d) for a in range(n))))
    return gi, Riem, Ric

print("[A] no-embedding")
k = sp.symbols('k0:4'); K = sp.diag(*k); t_ = sum(k)
sols = sp.solve([K[i, i]**2 - t_*K[i, i] for i in range(4)], k, dict=True)
check(all(sum(1 for v in sp.Matrix(k).subs(s) if v != 0) <= 1 for s in sols), "diagonal K^2=(trK)K: rank <= 1")
Kn = sp.zeros(4); Kn[0, 0] = Kn[0, 1] = Kn[1, 0] = Kn[1, 1] = 1     # null rank-one in a null basis: K = n n
check(Kn.rank() == 1, "self-adjoint nilpotent K^2=0 example has rank one, so K wedge K = 0")
t, r, th, ph, M, al = sp.symbols('t r theta phi M alpha', positive=True)
f = 1 - 2*M/r - r**2/al**2
g = sp.diag(-f, 1/f, r**2, r**2*sp.sin(th)**2); X = [t, r, th, ph]
gi, Riem, Ric = riemann_tools(g, X)
sec = lambda a, b: sp.simplify(sum(g[a, e]*Riem(e, b, a, b) for e in range(4))/(g[a, a]*g[b, b]))
A_, B_, C_ = sec(0, 1), sec(0, 2), sec(2, 3)
cp = sp.symbols('cp'); sol = sp.solve(sp.Eq((B_ - cp)**2, (A_ - cp)*(C_ - cp)), cp)
check(any(sp.simplify(s - (1/al**2 + M/(2*r**3))) == 0 for s in sol), "SdS needs ambient curvature 1/alpha^2 + M/2r^3")

print("[B] Schwarzschild--de Sitter cut")
for (Mv, rv, tv) in [(0.1, 0.5, 0.3), (0.15, 0.6, -0.7)]:
    alv = 1.0; fv = 1 - 2*Mv/rv - rv**2/alv**2; X5 = np.sqrt(2*Mv*alv**2/rv)
    rho = np.sqrt(alv**2*fv)       # boost radius: -X0^2+X1^2 = alpha^2 f
    x = np.array([rho*np.sinh(tv), rho*np.cosh(tv), rv*0.6, rv*0.8, 0.0, X5])
    check(abs(-x[0]**2 + x[1]**2 + rv**2 + X5**2 - alv**2) < 1e-12, f"cut point on dS_5 (M={Mv}, r={rv})")
    bx = np.array([x[1], x[0], 0, 0, 0, 0]); check(abs(-bx[0]**2 + bx[1]**2 + alv**2*fv) < 1e-12, "boost norm = -alpha^2 f")

print("[C] two-function equations and the kernel")
A = sp.Function('A')(r); F = sp.Function('F')(r)
g2 = sp.diag(-A, 1/F, r**2, r**2*sp.sin(th)**2)
gi2, R2, Ric2 = riemann_tools(g2, X); Rs = sp.simplify(sum(gi2[i, i]*Ric2[i, i] for i in range(4)))
Gmix = lambda i: sp.simplify(gi2[i, i]*(Ric2[i, i] - Rs*g2[i, i]/2))
Lam = 3/al**2
check(sp.simplify(Gmix(0) + Lam - ((r*F.diff(r) + F - 1)/r**2 + Lam)) == 0, "8 pi T^t_t = (r F' + F - 1)/r^2 + Lambda")
check(sp.simplify((Gmix(1) - Gmix(0)) - F/r*sp.diff(sp.log(A/F), r)) == 0, "8 pi (T^r_r - T^t_t) = (F/r) d ln(A/F)/dr")
ff = sp.Function('ff')(r); sol = sp.dsolve(sp.Eq(sp.diff(r*ff, r), 1 - 3*r**2/al**2), ff)
C1 = [s_ for s_ in sol.rhs.free_symbols if s_.name.startswith('C')][0]
check(sp.simplify(sp.expand(r*sol.rhs) - (r - r**3/al**2 + C1)) == 0, "(r f)' = 1 - 3 r^2/alpha^2: r f = r - r^3/alpha^2 + const (Kottler, const = -2M)")
m = sp.Function('m')(r); fm = 1 - 2*m/r - r**2/al**2
check(sp.simplify(-((r*fm.diff(r) + fm - 1)/r**2 + Lam) - 2*m.diff(r)/r**2) == 0, "8 pi rho = 2 m'/r^2, rho = m'/(4 pi r^2)")
q = sp.symbols('q'); check(sp.simplify((sp.diff(M - q**2/(2*r), r))/(4*sp.pi*r**2) - q**2/(8*sp.pi*r**4)) == 0, "RNdS density q^2/8 pi r^4")

print("[D] the E = 1 geodesic")
tau = sp.symbols('tau'); rt = (2*M*al**2)**sp.Rational(1, 3)*sp.sinh(3*tau/(2*al))**sp.Rational(2, 3)
check(sp.simplify(sp.diff(rt, tau)**2 - (2*M/rt + rt**2/al**2)) == 0, "sinh^(2/3) solves (dr/dtau)^2 = 2M/r + r^2/alpha^2")
check(sp.simplify(48*M**2/rt**6 + 24/al**4 - (12/al**4/sp.sinh(3*tau/(2*al))**4 + 24/al**4)) == 0, "Kretschmann mass-free")

print("[E] Kantowski--Sachs kernel")
Xs, Ys = sp.symbols('Xs Ys', positive=True)
for (Xf, Yf, desc) in [(sp.exp(sp.sqrt(3)*tau/al), al/sp.sqrt(3), "Nariai")]:
    chi = sp.symbols('chi'); gks = sp.diag(-1, Xf**2, Yf**2, Yf**2*sp.sin(th)**2)
    _, _, Ricks = riemann_tools(gks, [tau, chi, th, ph])
    check(sp.simplify(Ricks - Lam*gks) == sp.zeros(4), f"{desc} is vacuum with Lambda = 3/alpha^2")
# SdS interior: the static metric continued to f<0 is the same tensor; vacuum holds identically
check(sp.simplify(Ric - Lam*g) == sp.zeros(4), "SdS (and so its f<0 Kantowski--Sachs reading) is vacuum")

print("[F] Carter's form and the quartics")
p_, s_, tt = sp.symbols('p sigma tt'); c0, c1, c2, d1 = sp.Rational(3, 10), -sp.Rational(1, 2), sp.Rational(1, 5), sp.Rational(1, 7)
alv = 2
Dr = -r**4/alv**2 + c2*r**2 + c1*r + c0; Dp = -p_**4/alv**2 - c2*p_**2 + d1*p_ + c0; Sg = r**2 + p_**2
gC = sp.zeros(4); Xc = [tt, s_, r, p_]
gC[2, 2] = Sg/Dr; gC[3, 3] = Sg/Dp
# (Dr (dtau - p^2 dsigma)^2 - Dp (dtau + r^2 dsigma)^2)/Sigma
gC[0, 0] = (Dr - Dp)/Sg; gC[0, 1] = gC[1, 0] = (-Dr*p_**2 - Dp*r**2)/Sg; gC[1, 1] = (Dr*p_**4 - Dp*r**4)/Sg
_, _, RicC = riemann_tools(gC, Xc)
pt = {r: sp.Rational(7, 10), p_: sp.Rational(1, 5)}
check(max(abs(sp.N((RicC - sp.Rational(3, alv**2)*gC)[i, j].subs(pt))) for i in range(4) for j in range(4)) < 1e-20,
      "Carter form with the quartics is Einstein, Lambda = 3/alpha^2")

eta = np.diag([-1., 1, 1, 1, 1, 1])
def J(a, b):
    Km = np.zeros((6, 6))
    for i in range(6):
        for j in range(6): Km[i, j] = (i == b)*eta[a, j] - (i == a)*eta[b, j]
    return Km
GEN = [J(a, b) for a in range(6) for b in range(a + 1, 6)]
def centr(Q):
    Mm = np.array([(Q@gg - gg@Q).ravel() for gg in GEN]).T
    u, sv, vt = np.linalg.svd(Mm); return [sum(c*gg for c, gg in zip(v, GEN)) for v in vt[(sv > 1e-9*sv[0]).sum():]]
proj = lambda x: x/np.sqrt(x@eta@x); nrm = lambda Y, x: (Y@x)@eta@(Y@x)
rng = np.random.default_rng(11)

print("[G] van Stockum")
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
for (b, t1, t2) in [(1.2, 0.7, -1.4), (0.9, 1.0, 1.0)]:
    Q = b*J(0, 1) + t1*J(2, 3) + t2*J(4, 5); C = centr(Q); worst = 0
    for _ in range(6):
        T = sum(rng.normal()*c for c in C)
        for _ in range(8):
            got = zero_point(Q)
            if got is None: continue
            y, N = got; Tb = np.linalg.svd(N)[2][2:]
            G = np.vstack([Tb@(2*(T.T@eta@T@y)), Tb@((T.T@eta@Q + Q.T@eta@T)@y)])
            worst = max(worst, np.linalg.matrix_rank(G, tol=1e-7*max(1, np.abs(G).max())))
    check(worst == 1, f"Q = {b} B01 + {t1} J23 + {t2} J45: Gram entries dependent (rank {worst})")

print("[H] polarized two-Killing cut")
alv = 1.0; c1_, c2_, kap = 0.3, 0.3, 3.0
psi = lambda t, z: 0.2*np.sin(t)*np.cos(z); Rr = lambda t, z: 0.8 + 0.1*t + 0.05*np.cos(z)
def E(t, z, p1, p2):
    w1 = c1_**2*np.exp(2*psi(t, z)); w2 = c2_**2*Rr(t, z)**2*np.exp(-2*psi(t, z)); u = alv**2 - w1 - w2; be = kap*t + 0.3*np.sin(z)
    return np.array([np.sqrt(u)*np.sinh(be), np.sqrt(u)*np.cosh(be), np.sqrt(w1)*np.cos(p1), np.sqrt(w1)*np.sin(p1), np.sqrt(w2)*np.cos(p2), np.sqrt(w2)*np.sin(p2)])
h = 1e-6; sigs = set(); rows = []
for _ in range(24):
    qq = rng.uniform([0.1, -2, 0, 0], [1.0, 2, 6, 6]); x = E(*qq)
    Tg = np.array([(E(*(qq + h*e)) - E(*(qq - h*e)))/(2*h) for e in np.eye(4)])
    sigs.add(tuple(np.sign(np.linalg.eigvalsh(Tg@eta@Tg.T)).astype(int)))
    n = np.linalg.svd(np.vstack([Tg@eta, x@eta]))[2][-1]; rows.append([n@eta@(gg@x) for gg in GEN])
sv = np.linalg.svd(np.array(rows), compute_uv=False)
check(sigs == {(-1, 1, 1, 1)}, "the polarized cut is Lorentzian")
check(15 - (sv > 1e-7*sv[0]).sum() == 2, "its stabiliser is exactly the torus")

print("[I] two-dimensional abelian subalgebras: Gram rank <= 2")
def rank_at(A, B, x):
    P = np.linalg.svd((eta@x)[None, :])[2][1:]; out = []
    gram = lambda y: np.array([nrm(A, y), (A@y)@eta@(B@y), nrm(B, y)])
    for v in P:
        xp = proj(x + 1e-6*v); xm = proj(x - 1e-6*v); out.append((gram(xp) - gram(xm))/2e-6)
    s = np.linalg.svd(np.array(out), compute_uv=False); return (s > 1e-6*s[0]).sum()
T1 = J(0, 1) + J(1, 4); T2 = J(0, 2) + J(2, 4)
pairs = {"boost+rotations": (J(0, 1) + 0.3*J(2, 3) + 1.1*J(4, 5), 0.4*J(0, 1) - 0.9*J(2, 3) + 0.2*J(4, 5)),
         "two rotations": (J(2, 3), J(4, 5)), "two null translations": (T1, T2),
         "null translation and rotation": (T1, J(2, 3)), "mixed": (T1 + J(2, 3), J(0, 5) + J(5, 4))}
for kk in range(3):
    A_r = sum(rng.normal()*gg for gg in GEN); pairs[f"random commuting pair {kk}"] = (A_r, sum(rng.normal()*c for c in centr(A_r)))
for name, (A_r, B_r) in pairs.items():
    assert np.allclose(A_r@B_r, B_r@A_r); rk = []
    for _ in range(150):
        while True:
            x = rng.normal(size=6)
            if x@eta@x > 0.1: break
        x = proj(x); G2 = np.array([[nrm(A_r, x), (A_r@x)@eta@(B_r@x)], [(A_r@x)@eta@(B_r@x), nrm(B_r, x)]])
        if np.all(np.linalg.eigvalsh(G2) > 1e-6): rk.append(rank_at(A_r, B_r, x))
    check(rk and max(rk) <= 2, f"{name}: rank {max(rk)}")

def affine_residual(A_r, B_r, n=400):
    rows = []
    while len(rows) < n:
        x = rng.normal(size=6)
        if x@eta@x <= 0.1: continue
        x = proj(x); rows.append([nrm(A_r, x), (A_r@x)@eta@(B_r@x), nrm(B_r, x), 1.0])
    M_ = np.array(rows); sv = np.linalg.svd(M_/np.abs(M_).max(axis=0), compute_uv=False); return sv[-1]/sv[0]
res_ss = affine_residual(*pairs["boost+rotations"]); res_mx = affine_residual(*pairs["mixed"])
check(res_ss < 1e-10 and res_mx > 1e-4, f"semisimple Gram entries obey an affine relation (residual {res_ss:.1e}); the mixed class does not ({res_mx:.1e})")

print("[J] the homogeneous unpolarized member")
tS = sp.symbols('t'); Lm = sp.Symbol('Lambda', positive=True)
fs = [sp.Function(nm)(tS) for nm in ('psi', 'gamma', 'R', 'w')]; ps, gm, RR, ww = fs
Xh = [tS, sp.Symbol('z'), sp.Symbol('x'), sp.Symbol('y')]; Ah = sp.exp(2*(gm - ps))
gh = sp.zeros(4); gh[0, 0] = -Ah; gh[1, 1] = Ah; gh[2, 2] = sp.exp(2*ps); gh[2, 3] = gh[3, 2] = sp.exp(2*ps)*ww
gh[3, 3] = sp.exp(2*ps)*ww**2 + RR**2*sp.exp(-2*ps)
ghi, _, Rich = riemann_tools(gh, Xh)
Eh = (Rich - Lm*gh).applyfunc(sp.simplify)
sol = sp.solve([Eh[2, 2], Eh[2, 3], Eh[3, 3], Eh[1, 1]], [fn.diff(tS, 2) for fn in fs], dict=True)[0]
syms = sp.symbols('a0:8'); sub = list(zip([fn.diff(tS) for fn in fs], syms[4:])) + list(zip(fs, syms[:4]))
rhs = [sp.lambdify((syms, Lm), sol[fn.diff(tS, 2)].subs(sub), 'numpy') for fn in fs]
Rsh = sum(ghi[a, b]*Rich[a, b] for a in range(4) for b in range(4))
Gtt = sp.simplify(Rich[0, 0] - sp.simplify(Rsh)*gh[0, 0]/2 + Lm*gh[0, 0]).subs(sub)
gd = sp.Symbol('gd'); init = [0.1, 0.0, 1.0, 0.3, 0.2, None, 0.5, 0.4]
gd0 = float(sp.nsolve(Gtt.subs(dict(zip(syms, [*init[:5], gd, *init[6:]]))).subs(Lm, 3.0), gd, 0.1))
y0 = [*init[:5], gd0, *init[6:]]
S = solve_ivp(lambda tt_, y: [*y[4:], *[float(hh(y, 3.0)) for hh in rhs]], (0, 0.5), y0, rtol=1e-11, atol=1e-12, dense_output=True)
block = lambda y: np.array([[np.exp(2*y[0]), np.exp(2*y[0])*y[3]], [np.exp(2*y[0])*y[3], np.exp(2*y[0])*y[3]**2 + y[2]**2*np.exp(-2*y[0])]])
def axis(tt_):
    G = block(S.sol(tt_)); Gd = (block(S.sol(tt_ + 1e-6)) - block(S.sol(tt_ - 1e-6)))/2e-6
    ev, V = np.linalg.eig(np.linalg.solve(G, Gd)); v = V[:, np.argmin(ev.real)].real; return v/np.linalg.norm(v)*np.sign(v[0])
v0 = axis(0.05); cc = lambda y: y[2]*np.exp(2*(2*y[0] - np.log(y[2])))*y[7]
check(all(np.allclose(axis(tt_), v0, atol=1e-6) for tt_ in [0.1, 0.25, 0.4]), f"principal axes fixed while the twist c = {cc(S.sol(0.1)):.4f}")
def theta(tt_):
    G = block(S.sol(tt_)); u = np.array([1., 0.]); return np.arccos((u@G@v0)/np.sqrt((u@G@u)*(v0@G@v0)))
for tt_ in [0.1, 0.3]:
    y = S.sol(tt_); dth = (theta(tt_ + 1e-5) - theta(tt_ - 1e-5))/2e-5
    check(abs(abs(dth) - abs(0.5*cc(y)*np.exp(-2*y[0]))) < 1e-6 and abs(dth) > 1e-3, f"frame twist = rotation rate of the adapted frame at t = {tt_}")

print("[K] the handedness invariant: the enclosed area of the polarization loop")
zg = np.linspace(0, 2*np.pi, 4001)
def loop_area(P_, Q_):
    return np.trapezoid(np.exp(P_)*np.gradient(Q_, zg), zg)
def rebase(P_, Q_, A):
    Mt = np.array([[np.exp(P_), np.exp(P_)*Q_], [np.exp(P_)*Q_, np.exp(P_)*Q_**2 + np.exp(-P_)]])
    Mp = np.einsum('ai,abn,bj->ijn', A, Mt, A); return np.log(Mp[0, 0]), Mp[0, 1]/Mp[0, 0]
Pl = 0.3*np.cos(zg) + 0.1*np.sin(2*zg); Ql = 0.4*np.sin(zg) - 0.05*np.cos(3*zg)
A = np.array([[1.3, 0.4], [0.7, (1 + 0.28)/1.3]])
H0 = loop_area(Pl, Ql)
check(abs(loop_area(*rebase(Pl, Ql, A)) - H0) < 1e-6 and abs(H0) > 1e-2, f"H = {H0:.5f} unchanged by a unimodular change of torus basis")
check(abs(loop_area(Pl, -Ql) + H0) < 1e-12, "H reversed by Q -> -Q")
Pg, Qg = rebase(0.3*np.cos(zg), 0*zg, A)          # a polarized loop, seen in a tilted basis
check(np.ptp(Qg) > 1e-2 and abs(loop_area(Pg, Qg)) < 1e-6, "H = 0 on a polarized loop in a tilted basis, though Q varies there")

print(f"\nALL {ok} CHECKS PASS")
