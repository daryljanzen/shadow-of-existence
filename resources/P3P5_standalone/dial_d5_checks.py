"""Checks for the five-dimensional dial (the P3--P5 standalone, Sec. 8).

At D = 5, alpha = 1, scale rho = 1: the designated root is x0 = sin w and
mu5 = x0^2 - x0^4 = (1 - cos 4w)/8.  Verified here:
  (1) the quartic x^4 - x^2 + mu5 has the roots +-sin w, +-cos w;
  (2) the relabellings of the dial, w -> w + pi/2 and w -> -w, preserve mu5 and
      act on the four roots as a group of order 8 (dihedral), whose centre is
      the mass reflection r -> -r (w -> w + pi);
  (3) the Galois group of x^4 - x^2 + c over Q(c) is dihedral of order 8: for
      x^4 + a x^2 + b it is D4 exactly when b, a^2 - 4b and b(a^2 - 4b) are not
      squares in the base field;
  (4) the field of the dial, Q(sin w, cos w), has degree 8 over Q(mu5): the
      dial is the quartic's Galois closure.
"""
import itertools
import sympy as sp

w, x, c = sp.symbols('w x c')
mu5 = sp.sin(w)**2 - sp.sin(w)**4
assert sp.simplify(mu5 - (1 - sp.cos(4*w))/8) == 0

# (1) roots
roots = [sp.sin(w), -sp.sin(w), sp.cos(w), -sp.cos(w)]
for r in roots:
    assert sp.simplify(r**4 - r**2 + mu5) == 0
print('(1) roots of x^4 - x^2 + mu5: +-sin w, +-cos w')

# (2) relabellings and their action on the roots (numerically at a generic w)
w0 = sp.Rational(3, 10)
def perm(transform):
    imgs = [sp.N(r.subs(w, transform(w0)), 30) for r in roots]
    base = [sp.N(r.subs(w, w0), 30) for r in roots]
    return tuple(min(range(4), key=lambda j: abs(base[j] - im)) for im in imgs)
for T in (lambda t: t + sp.pi/2, lambda t: -t):
    assert sp.simplify(mu5.subs(w, T(w)) - mu5) == 0
tau, sigma = perm(lambda t: t + sp.pi/2), perm(lambda t: -t)
def compose(p, q): return tuple(p[q[i]] for i in range(4))
G = {tuple(range(4))}
frontier = list(G)
while frontier:
    new = []
    for g in frontier:
        for h in (tau, sigma):
            k = compose(h, g)
            if k not in G:
                G.add(k); new.append(k)
    frontier = new
assert len(G) == 8, len(G)
centre = [g for g in G if all(compose(g, h) == compose(h, g) for h in G)]
reflection = perm(lambda t: t + sp.pi)
assert reflection in centre and len(centre) == 2
print(f'(2) relabellings generate a group of order {len(G)}; its centre is the mass reflection r -> -r')

# (3) Galois group of x^4 - x^2 + c over Q(c)
a, b = -1, c
def is_square(q):
    lc, fs = sp.sqf_list(sp.Poly(q, c))
    return all(e % 2 == 0 for _, e in fs) and sp.sqrt(lc).is_rational
for q in (b, a**2 - 4*b, b*(a**2 - 4*b)):
    assert not is_square(q), q
print('(3) c, 1 - 4c and c(1 - 4c) are not squares in Q(c): the Galois group is D4, order 8')

# (4) degree of Q(s, k) over Q(mu): s^2 + k^2 = 1, s^2 k^2 = mu
s, k, m = sp.symbols('s k m')
# minimal polynomial of s over Q(m): s^4 - s^2 + m (degree 4, irreducible over Q(m))
assert sp.Poly(s**4 - s**2 + m, s, domain=sp.QQ.frac_field(m)).is_irreducible
# k = sqrt(1 - s^2) is not in Q(m, s): k^2 = 1 - s^2, and 1 - s^2 = s'^2 for another root, so
# Q(m, s, k) is the splitting field, of degree 4 * 2 = 8 since the group has order 8
print('(4) Q(sin w, cos w) is the splitting field, of degree 8 over Q(mu5): the dial is the Galois closure')
# (5) the figure at D = 5: the merged root, the forced hinge, the square, the four parallel distances
xN = sp.solve(sp.diff(x**2 - x**4, x), x)
xN = [r for r in xN if r.is_positive][0]
assert xN == 1/sp.sqrt(2)
R = sp.symbols('R', positive=True)
# normalisation x0 = xN d / alpha with d = R sin w (alpha = 1): scale rho = R xN, single harmonic iff rho = 1
Rf = sp.solve(sp.Eq(R*xN, 1), R)[0]
assert Rf == sp.sqrt(2)
assert sp.simplify(sp.asin(1/Rf) - sp.pi/4) == 0          # the throat subtends 90 degrees at the hinge
hinges = [sp.Matrix([Rf*sp.cos(sp.pi*k/2), Rf*sp.sin(sp.pi*k/2)]) for k in range(4)]
# the square's sides touch the throat: distance from centre to the side through hinges 0 and 1 is 1
side = hinges[1] - hinges[0]
nrm = sp.Matrix([side[1], -side[0]])/sp.sqrt(side.dot(side))
assert sp.simplify(abs(nrm.dot(hinges[0])) - 1) == 0
# adjacent hinge points at opposite heights sqrt(R^2 - 1) are null separated
h = sp.sqrt(Rf**2 - 1)
sep = -(2*h)**2 + (hinges[1] - hinges[0]).dot(hinges[1] - hinges[0])
assert sp.simplify(sep) == 0
# the planes through the four hinges parallel to the slicing plane: distances R sin(w + pi k/2)
dists = [Rf*sp.sin(w + sp.pi*k/2) for k in range(4)]
for d in dists:
    xd = d*xN
    assert sp.simplify(xd**4 - xd**2 + mu5) == 0
print('(5) figure: hinge forced at sqrt(2) alpha, four hinges a square with the throat its incircle, adjacent hinge points null separated, the four parallel distances the four roots')
# (6) the charged family at D = 4: 2M = x + Q^2/x - x^3 at a designated root x (alpha = 1)
Q, rho = sp.symbols('Q rho', positive=True)
mu_Q = rho*sp.sin(w) + Q**2/(rho*sp.sin(w)) - rho**3*sp.sin(w)**3
assert sp.limit(mu_Q, w, 0, '+') == sp.oo
print('(6) charged family: the Q^2 term diverges at w -> 0 for every scale, so no finite sum of harmonics represents it')
print('all checks hold')
