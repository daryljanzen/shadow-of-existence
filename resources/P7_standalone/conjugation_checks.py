"""
conjugation_checks.py -- supplementary checks for Sec. VI ("Charge conjugation across the branch point") of
"Gravitational collapse continued as an expanding universe".

Checks: (1) R:(r,M)->(-r,-M) leaves the charged metric function and the comoving law invariant, and is blind to Q;
(2) R pulls the potential A_t = Q/r back to that of charge -Q; (3) K (complex conjugation) maps solutions of
r^3 = r0^3 sinh^2(3 tau/2 alpha) to solutions, fixes the real tau axis, and exchanges the two continuations of
Theorem 1 (Im tau = -/+ pi alpha/3); (4) R and K commute and R o K is an involution; (5) on a mode,
K exchanges positive and negative frequency; (6) along the curve the Kretschmann scalar is
(12/alpha^4)(sinh^-4 + 2), with no M; (7) the Friedmann rate 2M/r^3 + 1/alpha^2 is R-invariant.
"""
import sympy as sp, mpmath as mp
r, M, Q, a, t, w = sp.symbols('r M Q alpha tau omega')
f = 1 - 2*M/r + Q**2/r**2 - r**2/a**2
ok = 0
R = {r: -r, M: -M}
assert sp.simplify(f.subs(R, simultaneous=True) - f) == 0; ok += 1                  # (1) metric function
assert sp.simplify(f.subs(Q, -Q) - f) == 0; ok += 1                                  # Q only via Q^2
law = 2*M/r + r**2/a**2
assert sp.simplify(law.subs(R, simultaneous=True) - law) == 0; ok += 1              # comoving law (dr/dtau)^2
H2 = 2*M/r**3 + 1/a**2
assert sp.simplify(H2.subs(R, simultaneous=True) - H2) == 0; ok += 1                # (7) Friedmann rate
At = Q/r
assert sp.simplify(At.subs(r, -r) - (-Q)/r) == 0; ok += 1                            # (2) relocation reads -Q
# (3) K on the curve, numerically on the two continuations of Theorem 1
mp.mp.dps = 30
al, Mm = mp.mpf(1), mp.mpf('0.19245')
r0 = (2*Mm*al**2)**(mp.mpf(1)/3)
F = lambda rr, tt: rr**3 - r0**3*mp.sinh(3*tt/(2*al))**2
for rr in [mp.mpf('-0.3'), mp.mpf('-0.6'), mp.mpf('-1.5'), mp.mpf('-4')]:
    u = (abs(rr)/r0)**mp.mpf(1.5)
    for s in (+1, -1):
        tt = (-s*2*al/3*1j*mp.asin(u)) if abs(rr) <= r0 else (-2*al/3*(mp.acosh(u) + s*1j*mp.pi/2))
        assert abs(F(rr, tt)) < 1e-20; ok += 1
        assert abs(F(mp.conj(rr), mp.conj(tt))) < 1e-20; ok += 1                   # K maps solution to solution
        if abs(rr) > r0:
            assert abs(abs(mp.im(tt)) - mp.pi*al/3) < 1e-20; ok += 1
    # the two continuations are each other's conjugates
    t1 = (-2*al/3*1j*mp.asin(u)) if abs(rr) <= r0 else (-2*al/3*(mp.acosh(u) + 1j*mp.pi/2))
    t2 = (+2*al/3*1j*mp.asin(u)) if abs(rr) <= r0 else (-2*al/3*(mp.acosh(u) - 1j*mp.pi/2))
    assert abs(mp.conj(t1) - t2) < 1e-25; ok += 1
for tt in [mp.mpf('0.7'), mp.mpf('2.1')]:                                            # K fixes the real axis
    assert mp.conj(tt) == tt; ok += 1
# (4) R and K commute, R o K involution, on (r, tau, M)
Rm = lambda x: (-x[0], x[1], -x[2]); Km = lambda x: (mp.conj(x[0]), mp.conj(x[1]), x[2])
x = (mp.mpc('-0.4', '0.2'), mp.mpc('0.3', '-1.1'), Mm)
assert Rm(Km(x)) == Km(Rm(x)) and Rm(Km(Rm(Km(x)))) == x; ok += 1
# (5) frequency exchange
mode = sp.exp(-sp.I*w*t)
assert sp.simplify(sp.conjugate(mode.subs(t, sp.conjugate(t))).subs(t, t) - sp.exp(sp.I*sp.conjugate(w)*t)) == 0; ok += 1
# (6) Kretschmann along the curve
s = sp.symbols('s', positive=True)
Kr = 48*M**2/r**6 + 24/a**4
r6 = (2*M*a**2)**2*s**4
assert sp.simplify(Kr.subs(r**6, r6) - 12/a**4*(s**-4 + 2)) == 0; ok += 1
assert sp.limit(sp.series(12/a**4*(sp.sinh(3*t/(2*a))**-4 + 2), t, 0, 1).removeO()*t**4, t, 0) == sp.Rational(64, 27); ok += 1
print(f"ALL {ok} CHECKS PASS")
