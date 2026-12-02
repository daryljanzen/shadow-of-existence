"""P12 sec:strata -- THE DIMENSION-SEVEN SYMMETRIC PAIRS ARE PRODUCT CUTS WHOSE METRICS ARE NOT EINSTEIN.

The symmetric-pair isotropy dimensions of so(5,1) are {6, 7, 10}.  Ten is the totally geodesic cut, six the Nariai
product cut.  Claims:

  (1) Both dimension-seven pairs are realised by cuts of dS_5 (radius alpha = 1, ambient eta = diag(-1,1,1,1,1,1)):
      the cut -X0^2 + X1^2 = c has stabiliser so(1,1) + so(4), dimension 7, and is R x S^3; the cut X4^2 + X5^2 = c has
      stabiliser so(3,1) + so(2), dimension 7, and is dS_3 x S^1.  Control: the Nariai cut X3^2 + X4^2 + X5^2 = 1/3
      has stabiliser dimension 6.  Stabiliser = the generators M with dF(M X) = 0 at every point of the cut, solved as
      a linear system over 40 random points of each cut.
  (2) Neither product metric is Einstein: on R x S^3 (radius a) Ric(d_tau, d_tau) = 0 while Ric = (2/a^2) g on the
      sphere; on dS_3 (radius b) x S^1, Ric = (2/b^2) g on dS_3 and 0 on the circle.  Computed symbolically.  A product
      with a one-dimensional factor is Einstein only if Ricci-flat, which a curved three-factor is not.
  (3) Membership in so(4,1) does not separate six from seven.  The Nariai isotropy so(2,1) + so(3) does not lie in
      so(4,1) either.  A compact so(3) in so(4,1) is conjugate into the maximal compact so(4) = su(2) + su(2), so it is
      one factor (up to the exchange of the two) or the diagonal so(3) rotating three of the four spatial axes.  The
      centraliser of the first in so(4,1) is the other su(2), compact (Killing form negative definite); the centraliser
      of the second is one-dimensional.  Neither contains so(2,1), which is three-dimensional and non-compact.
      Computed as linear systems on explicit matrices.
So the dimension-seven pairs are occupied by cuts, and those cuts carry no solution: no member of the strata has a
seven-dimensional isometry algebra, and the product metrics are not Einstein.  (Being non-Einstein does not by itself
separate seven from six: in the de Sitter space whose totally geodesic cut has the members' Lambda, the Nariai cut is a
product of unequal radii and not Einstein either; it carries the Nariai member's Killing data.)  Nor does membership
in so(4,1) separate them, by (3).

COMPUTES: scope.  Exact rational and symbolic arithmetic for (2); numerical rank with tolerance 1e-9 for (1) and (3).
"""
import itertools
import numpy as np
import sympy as sp

fails = []
def check(name, ok, detail=''):
    print(f"  {'OK  ' if ok else 'FAIL'} {name}{'   (' + detail + ')' if detail else ''}")
    if not ok: fails.append(name)

rng = np.random.default_rng(7)

def gens(eta):
    n = len(eta); out = []
    for i in range(n):
        for j in range(i + 1, n):
            X = np.zeros((n, n))
            for A in range(n):
                for B in range(n):
                    X[A, B] = (A == i)*eta[j, B] - (A == j)*eta[i, B]
            out.append(X)
    return out

eta6 = np.diag([-1., 1, 1, 1, 1, 1]); B6 = gens(eta6)

def stabiliser_dim(points, grad):
    rows = []
    for P in points:
        g = grad(P); rows.append([g @ (X @ P) for X in B6])
    return len(B6) - np.linalg.matrix_rank(np.array(rows), tol=1e-9)

def sphere(k):
    v = rng.normal(size=k); return v/np.linalg.norm(v)

# (1) the product cuts
c = 0.4
ptsA = []
for _ in range(40):
    t = rng.uniform(-2, 2); s = sphere(4)*np.sqrt(1 - c)
    ptsA.append(np.array([np.sqrt(c)*np.sinh(t), np.sqrt(c)*np.cosh(t), *s]))
gradA = lambda P: np.array([-2*P[0], 2*P[1], 0, 0, 0, 0])
ptsB = []
for _ in range(40):
    u = rng.uniform(-2, 2); w = sphere(3); b = np.sqrt(1 - c); ph = rng.uniform(0, 2*np.pi)
    ptsB.append(np.array([b*np.sinh(u), *(b*np.cosh(u)*w), np.sqrt(c)*np.cos(ph), np.sqrt(c)*np.sin(ph)]))
gradB = lambda P: np.array([0, 0, 0, 0, 2*P[4], 2*P[5]])
ptsN = []
for _ in range(40):
    u = rng.uniform(-2, 2); ph = rng.uniform(0, 2*np.pi); b = np.sqrt(2/3)
    ptsN.append(np.array([b*np.sinh(u), b*np.cosh(u)*np.cos(ph), b*np.cosh(u)*np.sin(ph), *(sphere(3)/np.sqrt(3))]))
gradN = lambda P: np.array([0, 0, 0, 2*P[3], 2*P[4], 2*P[5]])
for P in ptsA + ptsB + ptsN: assert abs(P @ eta6 @ P - 1) < 1e-12
dA, dB, dN = stabiliser_dim(ptsA, gradA), stabiliser_dim(ptsB, gradB), stabiliser_dim(ptsN, gradN)
check('(1) the cut -X0^2+X1^2 = c (R x S^3) has stabiliser dimension 7, so(1,1)+so(4)', dA == 7, f'{dA}')
check('(1) the cut X4^2+X5^2 = c (dS_3 x S^1) has stabiliser dimension 7, so(3,1)+so(2)', dB == 7, f'{dB}')
check('(1) control: the Nariai cut X3^2+X4^2+X5^2 = 1/3 has stabiliser dimension 6', dN == 6, f'{dN}')

# (2) Ricci of the two products
def ricci(g, x):
    n = len(x); gi = g.inv()
    Gam = [[[sp.simplify(sum(gi[a, d]*(sp.diff(g[d, b], x[c_]) + sp.diff(g[d, c_], x[b]) - sp.diff(g[b, c_], x[d]))
             for d in range(n))/2) for c_ in range(n)] for b in range(n)] for a in range(n)]
    R = sp.zeros(n)
    for b in range(n):
        for c_ in range(n):
            R[b, c_] = sp.simplify(sum(sp.diff(Gam[a][b][c_], x[a]) - sp.diff(Gam[a][b][a], x[c_])
                       + sum(Gam[a][a][d]*Gam[d][b][c_] - Gam[a][c_][d]*Gam[d][b][a] for d in range(n)) for a in range(n)))
    return R
tau, ch, th, ph, a, bb = sp.symbols('tau chi theta phi a b', positive=True)
gA = sp.diag(-1, a**2, a**2*sp.sin(ch)**2, a**2*sp.sin(ch)**2*sp.sin(th)**2)
RA = ricci(gA, [tau, ch, th, ph])
okA = RA[0, 0] == 0 and all(sp.simplify(RA[i, i] - 2/a**2*gA[i, i]) == 0 for i in (1, 2, 3))
check('(2) R x S^3: Ric(tau,tau) = 0 and Ric = (2/a^2) g on the sphere, so not Einstein', okA)
u, w = sp.symbols('u w', real=True)
gB = sp.diag(-bb**2, bb**2*sp.cosh(u)**2, bb**2*sp.cosh(u)**2*sp.sin(w)**2, a**2)
RB = ricci(gB, [u, w, th, ph])
okB = RB[3, 3] == 0 and all(sp.simplify(RB[i, i] - 2/bb**2*gB[i, i]) == 0 for i in (0, 1, 2))
check('(2) dS_3 x S^1: Ric = (2/b^2) g on dS_3 and 0 on the circle, so not Einstein', okB)

# (3) so(2,1)+so(3) is not in so(4,1)
eta5 = np.diag([1., 1, 1, 1, -1]); B5 = gens(eta5)
def E(i, j):
    X = np.zeros((5, 5)); X[i, j], X[j, i] = 1, -1; return X
L = [E(0, 1) + E(2, 3), E(0, 2) - E(1, 3), E(0, 3) + E(1, 2)]
Rr = [E(0, 1) - E(2, 3), E(0, 2) + E(1, 3), E(0, 3) - E(1, 2)]
D = [E(0, 1), E(0, 2), E(1, 2)]
def centraliser(sub):
    A = np.array([np.concatenate([(X@Y - Y@X).flatten() for Y in sub]) for X in B5]).T
    _, s, Vt = np.linalg.svd(A); null = Vt[np.sum(s > 1e-9):]
    return [sum(v[k]*B5[k] for k in range(len(B5))) for v in null]
def is_alg(sub):
    for X, Y in itertools.combinations(sub, 2):
        Z = X@Y - Y@X
        if np.linalg.lstsq(np.array([S.flatten() for S in sub]).T, Z.flatten(), rcond=None)[1].sum() > 1e-12: return False
    return True
check('(3) the two su(2) factors and the diagonal so(3) close as subalgebras of so(4,1)', is_alg(L) and is_alg(Rr) and is_alg(D))
CL, CD = centraliser(L), centraliser(D)
kill = np.array([[np.trace(X@Y) for Y in CL] for X in CL]); ev = np.linalg.eigvalsh(kill)
check('(3) the centraliser of one su(2) factor is three-dimensional and compact (trace form negative definite)',
      len(CL) == 3 and ev.max() < -1e-9, f'dim {len(CL)}, eigenvalues {np.round(ev, 3)}')
check('(3) the centraliser of the diagonal so(3) is one-dimensional', len(CD) == 1, f'dim {len(CD)}')
print("  so no so(2,1) commutes with any so(3) in so(4,1): the Nariai isotropy does not lie in so(4,1)")
print(f"\n  {'all checks hold' if not fails else 'FAILED: ' + '; '.join(fails)}")
raise SystemExit(1 if fails else 0)
