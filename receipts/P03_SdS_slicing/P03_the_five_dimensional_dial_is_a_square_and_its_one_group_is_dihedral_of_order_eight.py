"""
P03_the_five_dimensional_dial_is_a_square_and_its_one_group_is_dihedral_of_order_eight.py
-- P3 rem:dimension, P5 rem:galois: what the four-fold dial at D = 5 carries.

At D = 5, alpha = 1 and the scale varrho = 1 that rem:dimension forces, the designated root
is x0 = sin w and the horizon relation is mu5 = x0^2 - x0^4 = (1 - cos 4w)/8.  Verified:

  (1) the quartic x^4 - x^2 + mu5 has the roots +-sin w, +-cos w;
  (2) the dial's relabellings, w -> w + pi/2 and w -> -w, preserve mu5 and act on the four
      roots as a group of order 8, whose centre is the mass reflection r -> -r (w -> w + pi);
  (3) the MONODROMY of the four roots over the mu-plane, COMPUTED by continuation around the
      loops about mu = 0 and mu = 1/4 from one base point, generates a group of order 8, and
      it is the same permutation group as (2);
  (4) the Galois group of x^4 - x^2 + c over C(c) has order 8: for x^4 + a x^2 + b it is
      dihedral exactly when b, a^2 - 4b and b(a^2 - 4b) are not squares, and here they are c,
      1 - 4c, c(1 - 4c), squarefree in c;
  (5) the figure: the merged root is 1/sqrt2, so the hinge is forced at sqrt2 * alpha; four
      hinges at 90 degrees form a square whose sides touch the throat; points where adjacent
      hinges meet the hyperboloid at opposite heights are null separated; and the planes
      through the four hinges parallel to the slicing plane lie at signed distances
      sqrt2 sin(w + pi k / 2), which in units of sqrt2 are the four roots;
  (6) the charged family at D = 4, 2M = x + q^2/x - x^3 at a designated root x, has no
      single-harmonic chart: in x = rho sin w the q^2 term is unbounded as w -> 0 for every
      scale, and every finite sum of harmonics is bounded.

CHECKS THAT COULD HAVE FAILED.  (3) is computed rather than argued: had the two loops moved
overlapping pairs in the wrong way the group would have been of order 4 or 2.  (3) against
(2): the relabelling group and the monodromy group are compared as permutation groups on
the SAME labelled fibre, and they could have differed.  (5) the forced hinge distance comes
from the merged root alone, by the route P3 uses at D = 4, and the null separation and the
parallel distances are then checked against it rather than assumed.

COMPUTES: D = 5 at alpha = 1 and the forced varrho = 1, symbolic in the sky angle w for (1), (2),
(4), (5); the relabelling and monodromy permutations labelled at w0 = 0.3, the monodromy by
continuation about mu = 0 and mu = 1/4 from mu_b = mu5(w0); (4) over C(c) for symbolic c; (6) at
D = 4, symbolic in q and the scale rho -- the sentences citing it mean D = 5 and the charged
D = 4 family, which is what runs.

ORIGIN: resources/P3P5_standalone/dial_d5_checks.py (the P3--P5 standalone's checks),
extended here by the computed monodromy (3)."""

import numpy as np
import sympy as sp

FAILED = []
def check(label, ok, detail=''):
    print(f"  [{'ok' if ok else 'FAIL'}] {label}   {detail}")
    if not ok:
        FAILED.append(label)

w, x, c = sp.symbols('w x c')
mu5 = sp.sin(w)**2 - sp.sin(w)**4
check('mu5 = (1 - cos 4w)/8', sp.simplify(mu5 - (1 - sp.cos(4*w))/8) == 0)

# (1)
roots = [sp.sin(w), -sp.sin(w), sp.cos(w), -sp.cos(w)]
check('(1) the quartic x^4 - x^2 + mu5 has the roots +-sin w, +-cos w',
      all(sp.simplify(r**4 - r**2 + mu5) == 0 for r in roots))

# (2) relabellings acting on the roots, labelled at a generic w0
w0 = 0.3
base = np.array([float(r.subs(w, w0)) for r in roots])
def perm_of(transform):
    imgs = [float(r.subs(w, transform(w0))) for r in roots]
    return tuple(int(np.argmin(abs(base - im))) for im in imgs)
def compose(p, q):
    return tuple(p[q[i]] for i in range(4))
def closure(gens):
    G = {tuple(range(4))}
    frontier = list(G)
    while frontier:
        new = []
        for g in frontier:
            for h in gens:
                k = compose(h, g)
                if k not in G:
                    G.add(k); new.append(k)
        frontier = new
    return G
pres = all(sp.simplify(mu5.subs(w, T) - mu5) == 0 for T in (w + sp.pi/2, -w))
tau, sigma = perm_of(lambda t: t + np.pi/2), perm_of(lambda t: -t)
G_rel = closure([tau, sigma])
centre = [g for g in G_rel if all(compose(g, h) == compose(h, g) for h in G_rel)]
refl = perm_of(lambda t: t + np.pi)
check('(2) the relabellings preserve mu5 and generate a group of order 8 on the roots',
      pres and len(G_rel) == 8, f'order {len(G_rel)}')
check('(2) its centre has order 2 and is the mass reflection w -> w + pi (x -> -x)',
      len(centre) == 2 and refl in centre and refl == (1, 0, 3, 2), f'centre {sorted(centre)}')

# (3) monodromy by continuation, from the base point mu_b = mu5(w0), roots labelled as above
mu_b = float(mu5.subs(w, w0))
def continue_roots(path):
    cur = np.array(base, dtype=complex)
    for m in path[1:]:
        new = np.roots([1, 0, -1, 0, m])
        order = []
        avail = list(range(4))
        for z in cur:
            j = min(avail, key=lambda j: abs(new[j] - z))
            order.append(new[j]); avail.remove(j)
        cur = np.array(order)
    return tuple(int(np.argmin(abs(base - z))) for z in cur), cur
def loop_about(centre_pt, n=4000):
    r = abs(mu_b - centre_pt)
    ph0 = np.angle(mu_b - centre_pt)
    t = np.linspace(0, 2*np.pi, n + 1)
    return centre_pt + r*np.exp(1j*(ph0 + t))
p0, end0 = continue_roots(loop_about(0.0))
p1, end1 = continue_roots(loop_about(0.25))
closes = np.allclose(sorted(end0.real), sorted(base)) and np.allclose(sorted(end1.real), sorted(base))
# neither loop encloses the other branch point
sep_ok = abs(mu_b - 0.0) < 0.25 and abs(mu_b - 0.25) < 0.25
G_mon = closure([p0, p1])
check('(3) the loops about mu = 0 and mu = 1/4 each enclose one branch point and return to the fibre',
      closes and sep_ok, f'mu_b = {mu_b:.4f}')
check('(3) the loop about mu = 0 exchanges +-sin w alone', p0 == (1, 0, 2, 3), f'{p0}')
check('(3) the loop about mu = 1/4 exchanges sin w with cos w and their negatives together',
      p1 == (2, 3, 0, 1), f'{p1}')
check('(3) the computed monodromy group has order 8 and IS the relabelling group of (2)',
      len(G_mon) == 8 and G_mon == G_rel, f'order {len(G_mon)}')
# stability under the step count
p0b, _ = continue_roots(loop_about(0.0, 600)); p1b, _ = continue_roots(loop_about(0.25, 600))
check('(3) the permutations are unchanged at a sixth of the steps', (p0b, p1b) == (p0, p1))

# (4) Galois group over C(c): b, a^2 - 4b, b(a^2 - 4b) not squares
a, b = -1, c
def is_square_in_Cc(q):
    _, fs = sp.sqf_list(sp.Poly(sp.expand(q), c))
    return all(e % 2 == 0 for _, e in fs)
check('(4) c, 1 - 4c and c(1 - 4c) are not squares in C(c): the Galois group has order 8',
      not any(is_square_in_Cc(q) for q in (b, a**2 - 4*b, b*(a**2 - 4*b))))
s, m = sp.symbols('s m')
check('(4) x^4 - x^2 + m is irreducible over Q(m), so sin w has degree 4 and the dial Q(sin w, cos w) is the degree-8 splitting field',
      sp.Poly(s**4 - s**2 + m, s, domain=sp.QQ.frac_field(m)).is_irreducible)

# (5) the figure
xN = [r for r in sp.solve(sp.diff(x**2 - x**4, x), x) if r.is_positive][0]
R = sp.symbols('R', positive=True)
Rf = sp.solve(sp.Eq(R*xN, 1), R)[0]
check('(5) the merged root is 1/sqrt2 and the hinge is forced at sqrt2 * alpha', xN == 1/sp.sqrt(2) and Rf == sp.sqrt(2))
hinges = [sp.Matrix([Rf*sp.cos(sp.pi*k/2), Rf*sp.sin(sp.pi*k/2)]) for k in range(4)]
side = hinges[1] - hinges[0]
nrm = sp.Matrix([side[1], -side[0]])/sp.sqrt(side.dot(side))
check('(5) the square of hinges has the throat as its incircle', sp.simplify(abs(nrm.dot(hinges[0])) - 1) == 0)
h = sp.sqrt(Rf**2 - 1)
sep = -(2*h)**2 + side.dot(side)
check('(5) adjacent hinge points at opposite heights are null separated, 4 alpha^2 - 2 R^2 = 0', sp.simplify(sep) == 0)
dists = [Rf*sp.sin(w + sp.pi*k/2) for k in range(4)]
check('(5) the four parallel distances, in units of sqrt2 alpha, are the four roots',
      all(sp.simplify((d*xN)**4 - (d*xN)**2 + mu5) == 0 for d in dists))

# (6) the charged family
q, rho = sp.symbols('q rho', positive=True)
mu_q = rho*sp.sin(w) + q**2/(rho*sp.sin(w)) - rho**3*sp.sin(w)**3
check('(6) the q^2 term is unbounded as w -> 0 at every scale, so no single-harmonic chart exists for q != 0',
      sp.limit(mu_q, w, 0, '+') == sp.oo)

if FAILED:
    print(f'\nFAILED {len(FAILED)}:'); [print('  -', f) for f in FAILED]
    raise SystemExit(1)
print('\nall checks hold')
