"""P12 sec:strata -- THE KILLING TENSOR FIXES THE KERR--DE SITTER CUT; CONTINUITY ALONE DOES NOT.

The Kerr--de Sitter cut matches the Killing data and keeps X4 = r cos(theta) "at its M = 0 value" (receipt
P12_the_kerr_de_sitter_stratum_has_a_cut_with_its_isotropy_and_no_cut_carries_its_frame_dragging).  Claims:

  (1) Carter's Killing tensor, K^{ab} = [r^2 (theta part) - a^2 cos^2(theta) (r part)]/Sigma of the separated inverse
      metric, satisfies the Killing equation nabla_(a K_bc) = 0 for M = 0.1 and for M = 0 (de Sitter in oblate
      coordinates), and its eigenvalues relative to g are r^2 and -a^2 cos^2(theta), each twice.  So r and a cos(theta)
      are invariant functions on every member of the family, the de Sitter member included, and
      X4 = r cos(theta) = (sign cos theta) sqrt(lambda_+) sqrt(-lambda_-)/a is the same function of them at every M.
  (2) In other functions "the M = 0 value" means something else: X4' = (1 - 2M) r cos(theta) agrees at M = 0, and with
      the same Killing data gives a cut on dS_5 with X5'^2 > 0 on the static region, X5' -> 0 as M -> 0, stabiliser
      exactly so(1,1) + so(2), and X5' != X5.  Continuity with the same Killing data and isotropy does not fix the cut.

COMPUTES: scope.
  * (1): alpha = ell = 1, a = 0.3; symbolic Christoffels, Killing equation evaluated at two points per mass; eigenvalues
    at one point.
  * (2): c = 2, M = 0.1, a = 0.1; X5'^2 on a 200 x 101 grid of the static region; stabiliser from 30 points (finite
    differences h = 1e-5, rank threshold 1e-7); M -> 0 at nine points, X5'^2 linear in M
    (M = 1e-3 against 1e-4).
"""
import numpy as np, sympy as sp

t, r, th, ph = sp.symbols('t r theta phi', real=True); xs = [t, r, th, ph]
def kerr(M, a):
    Xi = 1 + a**2; Dr = (r**2 + a**2)*(1 - r**2) - 2*M*r; Dt = 1 + a**2*sp.cos(th)**2
    S = r**2 + a**2*sp.cos(th)**2; s2 = sp.sin(th)**2
    gtt = -(Dr - Dt*a**2*s2)/(S*Xi**2); gtp = a*s2*(Dr - Dt*(r**2 + a**2))/(S*Xi**2)
    gpp = s2*(Dt*(r**2 + a**2)**2 - Dr*a**2*s2)/(S*Xi**2)
    g = sp.Matrix([[gtt, 0, 0, gtp], [0, S/Dr, 0, 0], [0, 0, S/Dt, 0], [gtp, 0, 0, gpp]])
    R1 = sp.Matrix([0, 1, 0, 0]); R2 = sp.Matrix([r**2 + a**2, 0, 0, a])
    T1 = sp.Matrix([0, 0, 1, 0]); T2 = sp.Matrix([a*s2, 0, 0, 1])
    rp = Dr*R1*R1.T - Xi**2/Dr*R2*R2.T; tp = Dt*T1*T1.T + Xi**2/(Dt*s2)*T2*T2.T
    return g, (rp + tp)/S, (r**2*tp - a**2*sp.cos(th)**2*rp)/S
a = sp.Rational(3, 10)
for M in (sp.Rational(1, 10), sp.Integer(0)):
    g, ginv, Kup = kerr(M, a); gi = g.inv()
    assert max(abs(float(v)) for v in (gi - ginv).subs({r: 0.55, th: 0.9}).evalf()) < 1e-12
    Kl = g*Kup*g
    Gam = [[[sum(gi[al, d]*(sp.diff(g[d, b], xs[c]) + sp.diff(g[d, c], xs[b]) - sp.diff(g[b, c], xs[d])) for d in range(4))/2
             for c in range(4)] for b in range(4)] for al in range(4)]
    nab = lambda i, j, k: sp.diff(Kl[j, k], xs[i]) - sum(Gam[e][i][j]*Kl[e, k] + Gam[e][i][k]*Kl[j, e] for e in range(4))
    mx = 0.0
    for P in ({r: 0.55, th: 0.9}, {r: 0.7, th: 2.1}):
        for i in range(4):
            for j in range(i, 4):
                for k in range(j, 4):
                    mx = max(mx, abs(float(sp.N((nab(i, j, k) + nab(j, k, i) + nab(k, i, j)).subs(P)))))
    ev = np.sort(np.linalg.eigvals(np.array((gi*Kl).subs({r: 0.55, th: 0.9}).evalf(), dtype=float)).real)
    target = np.sort([-0.09*np.cos(0.9)**2]*2 + [0.55**2]*2)
    assert mx < 1e-10 and np.allclose(ev, target, atol=1e-12)
    lp, lm = ev[-1], ev[0]
    assert abs(np.sqrt(lp)*np.sqrt(-lm)/0.3 - 0.55*np.cos(0.9)) < 1e-12
    print(f"(1) M = {M}: Carter's tensor is Killing (max |nabla_(a K_bc)| {mx:.0e}); eigenvalues r^2, -a^2 cos^2 twice;"
          " X4 = sqrt(lambda+) sqrt(-lambda-)/a   OK")

rr, x, Ms, aa = sp.symbols('r x M a', positive=True)
S2 = 1 - x**2; Sig = rr**2 + aa**2*x**2; Xi_ = 1 + aa**2
Dr_ = (rr**2 + aa**2)*(1 - rr**2) - 2*Ms*rr; Dth = 1 + aa**2*x**2
gtt_ = -(Dr_ - Dth*aa**2*S2)/(Sig*Xi_**2); gtp_ = aa*S2*(Dr_ - (rr**2 + aa**2)*Dth)/(Sig*Xi_**2)
gpp_ = S2*((rr**2 + aa**2)**2*Dth - Dr_*aa**2*S2)/(Sig*Xi_**2)
q = sp.cancel(Xi_**2*(-gtt_ + gtp_**2/gpp_)); p = sp.cancel(gpp_)
q_, p_ = sp.lambdify((rr, x, Ms, aa), q), sp.lambdify((rr, x, Ms, aa), p)
cc = 2.0
X5sq = lambda R, X, M, A, c: 1 - q_(R, X, M, A) - p_(R, X, M, A) - ((1 - c*M)*R*X)**2
eta = np.diag([-1., 1, 1, 1, 1, 1])
def Kmat(A, B):
    K = np.zeros((6, 6))
    for i in range(6):
        for j in range(6): K[i, j] = (i == B)*eta[A, j] - (i == A)*eta[B, j]
    return K
gens = [Kmat(A, B) for A in range(6) for B in range(A + 1, 6)]
Mv, av = 0.1, 0.1
rts = sorted(z.real for z in np.roots([-1, 0, 1 - av**2, -2*Mv, av**2]) if abs(z.imag) < 1e-9 and z.real > 0)
rb, rc = rts[-2], rts[-1]
grid = [(R, X) for R in np.linspace(rb + 1e-3, rc - 1e-3, 200) for X in np.linspace(-0.999, 0.999, 101)]
assert min(X5sq(R, X, Mv, av, cc) for R, X in grid) > 0
assert max(abs(X5sq(R, X, Mv, av, cc) - X5sq(R, X, Mv, av, 0)) for R, X in grid) > 1e-3
pts = [(R, X) for R in (0.4, 0.6, 0.8) for X in (-0.7, 0.0, 0.5)]
for R, X in pts:                                               # X5'^2 vanishes linearly in M as M -> 0
    v3, v4 = X5sq(R, X, 1e-3, av, cc), X5sq(R, X, 1e-4, av, cc)
    assert abs(v3) < 0.02 and abs(v3/v4 - 10) < 0.1
def Xc(u):
    tt, R, X, P = u; qq, pp = q_(R, X, Mv, av), p_(R, X, Mv, av)
    return np.array([np.sqrt(qq)*np.sinh(tt), np.sqrt(qq)*np.cosh(tt), np.sqrt(pp)*np.cos(P), np.sqrt(pp)*np.sin(P),
                     (1 - cc*Mv)*R*X, np.sqrt(X5sq(R, X, Mv, av, cc))])
def dd(u, i, h=1e-5):
    e = np.zeros(4); e[i] = h; return (-Xc(u + 2*e) + 8*Xc(u + e) - 8*Xc(u - e) + Xc(u - 2*e))/(12*h)
rng = np.random.default_rng(4); rows = []
for _ in range(30):
    u = np.array([rng.uniform(-.5, .5), rng.uniform(rb + .05, rc - .05), rng.uniform(-.9, .9), rng.uniform(0, 6)])
    xx = Xc(u); E = np.array([dd(u, i) for i in range(4)]); assert abs(xx@eta@xx - 1) < 1e-12
    n = np.linalg.svd(np.vstack([eta@xx] + [eta@e for e in E]))[2][-1]; rows.append([(K@xx)@eta@n for K in gens])
sv = np.linalg.svd(np.array(rows), compute_uv=False); assert 15 - (sv > 1e-7*sv[0]).sum() == 2
print("(2) X4' = (1 - 2M) r cos(theta): same Killing data, X5'^2 > 0 on the static region, X5' -> 0 as M -> 0,"
      " stabiliser 2, and X5' != X5: continuity alone does not fix the cut   OK")
