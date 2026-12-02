"""P12 sec:strata -- ONLY THE ERNST READING OF CARTER'S RADIUS CONTINUES TO KERR--DE SITTER, WHERE IT IS EXACT.

Off Kerr, Carter's radius has two readings (receipt
P12_the_ernst_complex_radius_reads_carters_radius_off_kerr_and_designates_a_different_cut): affine in the prolate
coordinate of the rod in Weyl's canonical coordinates, and the real part of the complex radius read from Ernst's
potential.  The strata the rule must cover include Schwarzschild--de Sitter and Kerr--de Sitter, with Lambda != 0.
Claims:

  (1) On Kerr--de Sitter the twist of d/dt is closed (R_ab = Lambda g_ab), so its twist potential chi exists: d chi/dr
      computed from chi = integral of w_theta matches w_r, and E = f + i chi, f = -g(d/dt, d/dt), is defined.
  (2) On Kerr--de Sitter, in Carter's normalisation, E is a fixed function of Carter's complex radius:
          Xi^2 E + a^2/l^2 = 1 - 2M/zeta - zeta^2/l^2,   zeta = r - i a cos(theta),   Xi = 1 + a^2/l^2
      (the sign of the imaginary part is the orientation convention of chi), to 1e-11 at four points for three
      parameter sets, the last with l = 1e6, where it is Kerr's E = 1 - 2M/zeta.  So Carter's radius is read from E
      across Lambda.
  (3) Weyl's rho = sqrt(-det of the Killing Gram matrix) is harmonic on the orbit space of Kerr and is not on
      Kerr--de Sitter or Schwarzschild--de Sitter (Laplacian in the orbit-space conformal class, nonzero at both points
      tested): with Lambda != 0 there is no harmonic conjugate z, no rod coordinates, and no affine reading.
  (4) The angular factor: on Kerr cos(theta) is the rod's prolate coordinate y(rho, z, sigma) at every (rho, z) and every
      sigma (Kerr covers every rod length), so the only function of the rod and the Weyl coordinates that is cos(theta)
      on Kerr is y.
  (5) The Ernst rule X4 = Re(zeta) y has the massless limit X4 -> z on Zipoy--Voorhees at fixed (rho, z), the cut of
      Minkowski space that carries its rotations.

COMPUTES: scope.  Metric derivatives by central differences h = 1e-5; chi by adaptive quadrature from the equator (where
it vanishes by reflection symmetry), tolerance 1e-12; harmonicity by nested central differences h = 1e-4.
"""
import itertools
import numpy as np
from scipy.integrate import quad
fails = []
def check(name, ok, detail=''):
    print(f"  {'OK  ' if ok else 'FAIL'} {name}{'   (' + detail + ')' if detail else ''}")
    if not ok: fails.append(name)

def g(r, th, M, a, l):
    c, s = np.cos(th), np.sin(th); S = r*r + a*a*c*c; Dr = (r*r + a*a)*(1 - r*r/l**2) - 2*M*r
    Dt = 1 + a*a*c*c/l**2; X = 1 + a*a/l**2; G = np.zeros((4, 4))
    G[0, 0] = (-Dr + Dt*a*a*s*s)/(X*X*S)
    G[0, 3] = G[3, 0] = (Dr*a*s*s - Dt*a*s*s*(r*r + a*a))/(X*X*S)
    G[3, 3] = (-Dr*a*a*s**4 + Dt*s*s*(r*r + a*a)**2)/(X*X*S)
    G[1, 1] = S/Dr; G[2, 2] = S/Dt
    return G
EPS = np.zeros((4,)*4)
for p in itertools.permutations(range(4)): EPS[p] = np.linalg.det(np.eye(4)[list(p)])
def twist(r, th, M, a, l, h=1e-5):
    G = g(r, th, M, a, l); Gi = np.linalg.inv(G); sq = np.sqrt(-np.linalg.det(G))
    D = np.zeros((4, 4))
    D[1] = (g(r + h, th, M, a, l)[:, 0] - g(r - h, th, M, a, l)[:, 0])/(2*h)
    D[2] = (g(r, th + h, M, a, l)[:, 0] - g(r, th - h, M, a, l)[:, 0])/(2*h)
    F = D - D.T; Fup = Gi@F@Gi.T
    return np.array([0.5*sq*np.einsum('cd,cd->', EPS[k, 0], Fup) for k in range(4)])
def chi(r, th, M, a, l):
    return quad(lambda u: twist(r, u, M, a, l)[2], np.pi/2, th, epsabs=1e-13)[0]

P = [(1.5, .7), (2.2, 2.), (1.2, 1.1), (1.8, 0.3)]
worst = 0.0
for r, th in P[:3]:
    h = 1e-4; d = (chi(r + h, th, .3, .4, 3.) - chi(r - h, th, .3, .4, 3.))/(2*h)
    worst = max(worst, abs(d - twist(r, th, .3, .4, 3.)[1]))
check('(1) on Kerr--de Sitter the twist is closed: d chi/dr from the theta-integral matches w_r', worst < 1e-7,
      f'max mismatch {worst:.0e}')

rep = []
ok = True
for M, a, l in [(0.3, 0.4, 3.0), (0.2, 0.15, 2.0), (0.3, 0.4, 1e6)]:
    worst = 0.0
    for r, th in P:
        E = -g(r, th, M, a, l)[0, 0] + 1j*chi(r, th, M, a, l); X = 1 + a*a/l**2; z = r - 1j*a*np.cos(th)
        worst = max(worst, abs(X*X*E + a*a/l**2 - (1 - 2*M/z - z*z/l**2)))
    ok &= worst < 1e-10; rep.append(f'M={M}, a={a}, l={l:g}: {worst:.0e}')
check('(2) Xi^2 E + a^2/l^2 = 1 - 2M/zeta - zeta^2/l^2 with zeta = r - i a cos(theta), Carter\'s complex radius', ok,
      '; '.join(rep))

def rho(r, th, M, a, l):
    G = g(r, th, M, a, l); return np.sqrt(-(G[0, 0]*G[3, 3] - G[0, 3]**2))
def lap_rho(r, th, M, a, l, h=1e-4):
    Dr = lambda rr: (rr*rr + a*a)*(1 - rr*rr/l**2) - 2*M*rr; Dt = lambda tt: 1 + a*a*np.cos(tt)**2/l**2
    Fr = lambda rr, tt: np.sqrt(Dr(rr)/Dt(tt))*(rho(rr + h, tt, M, a, l) - rho(rr - h, tt, M, a, l))/(2*h)
    Ft = lambda rr, tt: np.sqrt(Dt(tt)/Dr(rr))*(rho(rr, tt + h, M, a, l) - rho(rr, tt - h, M, a, l))/(2*h)
    return ((Fr(r + h, th) - Fr(r - h, th))/(2*h) + (Ft(r, th + h) - Ft(r, th - h))/(2*h))*np.sqrt(Dr(r)*Dt(th))
lk = max(abs(lap_rho(r, th, .3, .4, 1e8)) for r, th in P[:2])
lkds = min(abs(lap_rho(r, th, .3, .4, 3.)) for r, th in P[:2])
lsds = min(abs(lap_rho(r, th, .3, 0., 3.)) for r, th in P[:2])
check('(3) Weyl\'s rho is harmonic on Kerr and not on Kerr--de Sitter or Schwarzschild--de Sitter',
      lk < 1e-5 and lkds > 0.1 and lsds > 0.1, f'Kerr {lk:.0e}; KdS {lkds:.2f}; SdS {lsds:.2f}')

rng = np.random.default_rng(4); worst = 0.0
for _ in range(200):
    M = rng.uniform(.5, 2); a = rng.uniform(0, .95)*M; s = np.sqrt(M*M - a*a)
    r, th = rng.uniform(M + s + .05, 10), rng.uniform(.05, np.pi - .05)
    rh, z = np.sqrt(r*r - 2*M*r + a*a)*np.sin(th), (r - M)*np.cos(th)
    Rp, Rm = np.hypot(rh, z + s), np.hypot(rh, z - s); worst = max(worst, abs((Rp - Rm)/(2*s) - np.cos(th)))
check('(4) on Kerr cos(theta) = y(rho, z, sigma) at 200 random points over random rods', worst < 1e-10, f'{worst:.0e}')

worst = 0.0
for rh, z in [(.3, -.6), (.8, .2), (1.5, 1.1)]:
    for g_ in (0.5, 2.0, 3.0):
        m = 1e-6; Rp, Rm = np.hypot(rh, z + m), np.hypot(rh, z - m); x, y = (Rp + Rm)/(2*m), (Rp - Rm)/(2*m)
        zeta = 2*g_*m/(1 - ((x - 1)/(x + 1))**g_); worst = max(worst, abs(zeta*y - z))
check('(5) as m -> 0 at fixed (rho, z) the Ernst rule tends to X4 = z on Zipoy--Voorhees', worst < 1e-5, f'{worst:.0e}')
print(f"\n  {'all checks hold' if not fails else 'FAILED: ' + '; '.join(fails)}")
raise SystemExit(1 if fails else 0)
