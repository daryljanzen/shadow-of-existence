"""
P07_at_the_Nariai_limit_the_photon_sphere_is_the_degenerate_horizon_and_the_Lyapunov_exponent_and_both_surface_gravities_run_to_one_rate_in_every_dimension.py

COMPUTES: for D-dimensional Schwarzschild--de Sitter, f = 1 - mu/r^(D-3) - r^2/alpha^2, at D = 4..9:
(i) why the eikonal ratio lambda/Omega_c is alpha-free (alpha enters f/r^2 only as an additive
constant); (ii) that at the Nariai member the photon sphere is the degenerate horizon; (iii) the
leading near-Nariai rates of kappa_b, kappa_c and lambda, and the horizon separation; (iv) the
first-order splitting of the three rates in the horizon separation Delta; (v) that the eikonal
formula reproduces the large-ell limit of Molina's exact near-Nariai Poschl--Teller spectrum,
including the factor 1/sqrt(D-3) in the real part.

** WHAT IS ESTABLISHED. **
  1. f/r^2 = r^-2 - mu r^-(D-1) - 1/alpha^2.  Its derivatives carry no alpha, so the photon sphere
     r_c^(D-3) = (D-1) mu / 2 is alpha-free, and lambda^2/Omega_c^2 = -(r_c^4/2)(f/r^2)''|_{r_c}
     is alpha-free; its value is D - 3.
  2. At the Nariai member f = f' = 0 at r_N, so r f' - 2f = 0 there: the degenerate horizon IS the
     photon sphere, in every dimension.  r_N^2 = alpha^2 (D-3)/(D-1).
  3. With mu = mu_N (1 - eps): f''(r_N) = -2(D-1)/alpha^2, d f/d eps = 2/(D-1), so
     kappa_b, kappa_c, lambda = sqrt(2 eps)/alpha + O(eps), with a D-INDEPENDENT coefficient, and
     Delta = r_c - r_b = 2 sqrt(2 eps) alpha/(D-1) + O(eps).
  4. To first order in Delta:  lambda/kappa_b = 1 - (D-2) Delta/(6 r_N),
     kappa_c/kappa_b = 1 - (D-2) Delta/(3 r_N);  so lambda = (kappa_b + kappa_c)/2 + O(Delta^2).
     (At D = 4, r_N = alpha/sqrt3 and these are 1 - Delta/(sqrt3 alpha) and 1 - 2Delta/(sqrt3 alpha).)
     The arithmetic, geometric and harmonic means differ at second order; none is exact.
  5. Molina (PRD 68, 064007): near Nariai V_0/kappa^2 = ell(ell+D-3) alpha^2/((D-1) r_N^2), which is
     ell(ell+D-3)/(D-3).  So Re omega -> kappa ell/sqrt(D-3) at large ell, Im omega = kappa (n+1/2).
     The eikonal formula gives Omega_c ell and lambda (n+1/2), with Omega_c = lambda/sqrt(D-3) and
     lambda -> kappa: the two independent approximations agree in their overlap in every D.

CHECKS THAT COULD HAVE FAILED: the alpha-independence of (f/r^2)'' (symbolic); the photon-sphere
radius equalling the Nariai root (symbolic, each D); the curvature and eps-derivative at r_N
(symbolic); the sqrt(2 eps)/alpha rates and the first-order coefficients against 40-digit root
finding at eps = 1e-12 (tolerance 1e-4 relative on the coefficients); Molina's ratio (symbolic).

ORIGIN: written for the optical note resources/P7_optical/ and P7's optical paragraph.
"""
import sympy as sp
import mpmath as mp

print(__doc__)
r, mu, al, eps = sp.symbols('r mu alpha epsilon', positive=True)
mp.mp.dps = 40
ok = 0

for D in range(4, 10):
    n = D - 3
    f = 1 - mu/r**n - r**2/al**2
    g = sp.expand(f/r**2)
    # 1. alpha-free derivatives of f/r^2, photon sphere, ratio
    assert not sp.diff(g, r).has(al) and not sp.diff(g, r, 2).has(al); ok += 1
    rc = ((D-1)*mu/2)**sp.Rational(1, n)
    assert sp.simplify(sp.diff(g, r).subs(r, rc)) == 0; ok += 1
    ratio = sp.simplify((-(rc**4)/2*sp.diff(g, r, 2)).subs(r, rc))
    assert sp.simplify(ratio - (D-3)) == 0; ok += 1
    # 2. Nariai root is the photon sphere
    rN = al*sp.sqrt(sp.Rational(D-3, D-1))
    muN = sp.simplify(2*rN**n/(D-1))
    fN = f.subs(mu, muN)
    assert sp.simplify(fN.subs(r, rN)) == 0 and sp.simplify(sp.diff(fN, r).subs(r, rN)) == 0; ok += 1
    assert sp.simplify(rc.subs(mu, muN) - rN) == 0; ok += 1
    # 3. curvature and eps-derivative at r_N
    fe = f.subs(mu, muN*(1-eps))
    assert sp.simplify(sp.diff(fe, r, 2).subs({r: rN, eps: 0}) + 2*(D-1)/al**2) == 0; ok += 1
    assert sp.simplify(sp.diff(fe, eps).subs(r, rN) - sp.Rational(2, D-1)) == 0; ok += 1
    # 5. Molina's ratio alpha^2/((D-1) r_N^2) = 1/(D-3)
    assert sp.simplify(al**2/((D-1)*rN**2) - sp.Rational(1, D-3)) == 0; ok += 1

    # 3-4 numerically
    a = mp.mpf(1)
    rNn = mp.sqrt(mp.mpf(n)/(n+2)); muNn = 2*rNn**n/(n+2)
    e = mp.mpf('1e-12'); m = muNn*(1-e)
    F = lambda x: 1 - m/x**n - x**2
    Fp = lambda x: n*m/x**(n+1) - 2*x
    Fpp = lambda x: -n*(n+1)*m/x**(n+2) - 2
    rb = mp.findroot(F, rNn*(1-mp.sqrt(e))); rcn = mp.findroot(F, rNn*(1+mp.sqrt(e)))
    kb, kc = Fp(rb)/2, -Fp(rcn)/2
    rp = ((n+2)*m/2)**(mp.mpf(1)/n)
    lam = mp.sqrt(F(rp)*(2*F(rp) - rp**2*Fpp(rp))/(2*rp**2))
    Om = mp.sqrt(F(rp))/rp
    Dl = rcn - rb
    lead = mp.sqrt(2*e)
    for q in (kb, kc, lam):
        assert abs(q/lead - 1) < 1e-4; ok += 1
    assert abs(Dl/(2*mp.sqrt(2*e)/(D-1)) - 1) < 1e-4; ok += 1
    c1 = (1 - lam/kb)/Dl; c2 = (1 - kc/kb)/Dl
    assert abs(c1/((D-2)/(6*rNn)) - 1) < 1e-4; ok += 1
    assert abs(c2/((D-2)/(3*rNn)) - 1) < 1e-4; ok += 1
    assert abs(lam**2/Om**2 - (D-3)) < mp.mpf('1e-30'); ok += 1
    print(f"  D={D}: lambda^2/Omega_c^2 = {D-3};  r_c = r_N at Nariai;  "
          f"kappa_b a/sqrt(2eps) = {float(kb/lead):.6f};  lambda/kappa_b - 1 = -{float(c1*rNn*6/(D-2)):.5f}*(D-2)Delta/6r_N;  "
          f"kappa_c/kappa_b - 1 = -{float(c2*rNn*3/(D-2)):.5f}*(D-2)Delta/3r_N")

print(f"\nALL {ok} CHECKS PASS")
