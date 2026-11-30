#!/usr/bin/env python3
"""Checks for 'de Sitter's light cones in Euclid's quantity': every identity the paper states, on random data.

dS_2 is the hyperboloid -x0^2 + x^2 + y^2 = a^2 in Minkowski R^{1,2}; the throat is its waist x0 = 0, the
circle of radius a; a point P = (x0, X) projects to its foot X in the plane x0 = 0.
Run: python3 euclid_checks.py
"""
import numpy as np

rng = np.random.default_rng(36)          # III.36
a = 1.0
eta = lambda u, v: -u[0] * v[0] + u[1] * v[1] + u[2] * v[2]
fails = []


def check(name, ok):
    print(f"  {'ok  ' if ok else 'FAIL'} {name}")
    if not ok:
        fails.append(name)


def point(x0, phi):
    r = np.sqrt(a * a + x0 * x0)
    return np.array([x0, r * np.cos(phi), r * np.sin(phi)])


def tangency(X):
    """the two points where the tangents from the foot X touch the throat"""
    d = np.linalg.norm(X)
    th, dth = np.arctan2(X[1], X[0]), np.arccos(a / d)
    return [a * np.array([np.cos(th + s * dth), np.sin(th + s * dth)]) for s in (1, -1)]


P = [point(rng.uniform(-3, 3), rng.uniform(0, 2 * np.pi)) for _ in range(500)]

# 1. power of the foot = square of the height; the tangent length is the height
err = max(abs((P_[1] ** 2 + P_[2] ** 2 - a * a) - P_[0] ** 2) for P_ in P)
check(f'power of the foot w.r.t. the throat equals x0^2 (max error {err:.1e})', err < 1e-12)
err = max(abs(np.linalg.norm(P_[1:] - T) - abs(P_[0])) for P_ in P for T in tangency(P_[1:]))
check(f'tangent length from the foot equals |x0| (max error {err:.1e})', err < 1e-12)

# 2. the tangent is null: P to its point of tangency, and the whole line is a ruling on the hyperboloid
err = max(abs(eta(P_ - np.r_[0, T], P_ - np.r_[0, T])) for P_ in P for T in tangency(P_[1:]))
check(f'P to each point of tangency is a null displacement (max |ds^2| {err:.1e})', err < 1e-12)
err = 0.0
for P_ in P[:50]:
    for T in tangency(P_[1:]):
        for s in np.linspace(-4, 4, 41):
            Q = np.r_[0, T] + s * (P_ - np.r_[0, T])
            err = max(err, abs(eta(Q, Q) - a * a))
check(f'the line through P and its point of tangency lies on the hyperboloid: a ruling (max error {err:.1e})', err < 1e-11)

# 3. the light cone's trace on the plane x0 = 0 is the circle about the foot of radius |x0|; it is orthogonal
#    to the throat and meets it at the two points of tangency
ok = True
for P_ in P[:200]:
    X, h = P_[1:], abs(P_[0])
    ok &= abs(np.linalg.norm(X) ** 2 - (h * h + a * a)) < 1e-12          # orthogonal circles: d^2 = r1^2 + r2^2
    for T in tangency(X):
        ok &= abs(np.linalg.norm(T - X) - h) < 1e-12
check('the light cone of P meets the plane x0 = 0 in the circle about the foot of radius |x0|, orthogonal to the throat, through both points of tangency', ok)

# 4. pole-polar, radical axis, inversion: three routes to one line, the chord of contact
ok = True
for P_ in P[:200]:
    X = P_[1:]
    T1, T2 = tangency(X)
    # polar of X w.r.t. the throat: {Y : X.Y = a^2}
    ok &= abs(X @ T1 - a * a) < 1e-12 and abs(X @ T2 - a * a) < 1e-12
    # radical axis of the throat and the light-cone circle |Y - X|^2 = x0^2: subtract the two equations
    #   |Y|^2 - a^2 = |Y - X|^2 - x0^2  <=>  2 X.Y = |X|^2 - x0^2 + a^2 = 2 a^2   (since |X|^2 = a^2 + x0^2)
    ok &= abs((np.linalg.norm(X) ** 2 - P_[0] ** 2 + a * a) - 2 * a * a) < 1e-12
    # inversion in the throat sends the circle on OX as diameter (through O, X, T1, T2) to the polar line
    for _ in range(5):
        t = rng.uniform(0, 2 * np.pi)
        Y = X / 2 + np.linalg.norm(X) / 2 * np.array([np.cos(t), np.sin(t)])   # on the circle with diameter OX
        if np.linalg.norm(Y) < 1e-6:
            continue
        Yi = a * a * Y / (Y @ Y)
        ok &= abs(X @ Yi - a * a) < 1e-10
check('pole-polar, the radical axis with the light-cone circle, and inversion in the throat each give the chord of contact', ok)

# 5. a secant through the foot: the near meeting point is timelike from P, the far one spacelike, and the
#    interval vanishes at the geometric mean of the two segments, the tangent length (III.36)
ok = True
for P_ in P[:200]:
    X, h = P_[1:], P_[0]
    d = np.linalg.norm(X)
    phi = rng.uniform(-0.9, 0.9) * np.arcsin(a / d)        # a direction that cuts the throat
    u = -X / d
    c, s_ = np.cos(phi), np.sin(phi)
    u = np.array([c * u[0] - s_ * u[1], s_ * u[0] + c * u[1]])
    # |X + t u|^2 = a^2  ->  t^2 + 2 (X.u) t + (|X|^2 - a^2) = 0
    b, cc = X @ u, d * d - a * a
    t1, t2 = -b - np.sqrt(b * b - cc), -b + np.sqrt(b * b - cc)
    ok &= abs(t1 * t2 - h * h) < 1e-10                                         # III.36: product = power
    near, far = np.r_[0, X + t1 * u], np.r_[0, X + t2 * u]
    ok &= eta(P_ - near, P_ - near) < 0 < eta(P_ - far, P_ - far)
    tm = np.sqrt(t1 * t2)
    ok &= abs(-h * h + tm * tm) < 1e-10
check('on every secant the near meeting point is timelike from P and the far one spacelike, the interval vanishing at the geometric mean', ok)

# 6. one circle only: the power with respect to any other circle is not the height
X = P[0][1:]
other = [(np.linalg.norm(X - c) ** 2 - r * r, P[0][0] ** 2) for c, r in ((np.array([0.3, 0.0]), 1.0), (np.zeros(2), 1.4))]
check('the power with respect to another circle (shifted centre or other radius) is not the height', all(abs(p - h2) > 1e-3 for p, h2 in other))

# 7. the polar plane of P with respect to the light cone, eta(P, Y) = 0, is Lorentzian and cuts the hyperboloid in a
#    timelike geodesic (a totally geodesic dS_1): the plane's points of the hyperboloid have unit timelike tangents
ok = True
for P_ in P[:100]:
    # an eta-orthonormal basis of the plane eta(P, Y) = 0: one spacelike u, one timelike v
    w = np.array([1.0, 0.0, 0.0])
    v = w + eta(w, P_) / eta(P_, P_) * P_ * (-1)            # remove the P-component: eta(v, P) = 0
    v = v / np.sqrt(-eta(v, v))
    ok &= abs(eta(v, P_)) < 1e-12 and eta(v, v) < 0
    u = np.cross(np.array([-P_[0], P_[1], P_[2]]), np.array([-v[0], v[1], v[2]]))   # eta-orthogonal to P and v
    u = u / np.sqrt(eta(u, u))
    ok &= abs(eta(u, P_)) < 1e-12 and abs(eta(u, v)) < 1e-12
    for s_ in np.linspace(-3, 3, 13):
        Q = a * (np.cosh(s_) * u + np.sinh(s_) * v)
        dQ = a * (np.sinh(s_) * u + np.cosh(s_) * v)
        ok &= abs(eta(Q, Q) - a * a) < 1e-9 and abs(eta(dQ, dQ) + a * a) < 1e-9 and abs(eta(P_, Q)) < 1e-9
check('the polar plane of P w.r.t. the light cone is Lorentzian and meets the hyperboloid in a timelike geodesic (dS_1)', ok)

# 8. Cayley-Klein: for timelike-separated points the proper time is (a/2)|log cross-ratio| against the absolute
ok = True
for _ in range(200):
    t1_, t2_ = sorted(rng.uniform(-2, 2, 2))
    phi = rng.uniform(0, 2 * np.pi)
    e = np.array([0.0, np.cos(phi), np.sin(phi)])
    f = np.array([1.0, 0.0, 0.0])
    p1 = a * (np.cosh(t1_) * e + np.sinh(t1_) * f)
    p2 = a * (np.cosh(t2_) * e + np.sinh(t2_) * f)     # same timelike geodesic, proper time a (t2 - t1)
    # the line p1 + s (p2 - p1) meets the absolute eta(Y,Y) = 0 at two s; cross-ratio of (0, 1; s+, s-)
    A, B, C = eta(p2 - p1, p2 - p1), 2 * eta(p1, p2 - p1), eta(p1, p1)
    disc = B * B - 4 * A * C
    if disc <= 0:
        ok = False
        continue
    sp, sm = (-B + np.sqrt(disc)) / (2 * A), (-B - np.sqrt(disc)) / (2 * A)
    cr = ((0 - sp) * (1 - sm)) / ((0 - sm) * (1 - sp))
    ok &= abs(a / 2 * abs(np.log(abs(cr))) - a * (t2_ - t1_)) < 1e-9
check('proper time between timelike-separated points is (a/2)|log CR| against the light cone', ok)

# 8b. Laguerre: the point (x0, X) is the circle about X of radius |x0|; the points of one ruling are circles that all pass
#     through the point of tangency T and share their tangent line there (the radius OT): a pencil in mutual contact
ok = True
for P_ in P[:100]:
    for T in tangency(P_[1:]):
        tt = np.array([-T[1], T[0]]) / a
        for sg in (1, -1):
            for s_ in np.linspace(-2, 2, 9):
                C, r = T + sg * s_ * tt, abs(s_)
                ok &= abs(np.linalg.norm(C) ** 2 - (a * a + r * r)) < 1e-12        # orthogonal to the throat
                ok &= abs(np.linalg.norm(T - C) - r) < 1e-12                        # passes through T
                ok &= abs((C - T) @ T) < 1e-12                                       # tangent there is the line OT
check('each ruling is a pencil of throat-orthogonal circles touching one another at its point of tangency', ok)

# 8c. a point Y of the hyperboloid with eta(P,Y) > a^2 lies on a timelike geodesic through P:
#     Z(t) = P cosh(t/a) + a V sinh(t/a), V unit timelike, eta(P,V) = 0, reaching Y at cosh(t/a) = eta(P,Y)/a^2
ok = True
for P_ in P[:100]:
    for _ in range(5):
        Y = point(rng.uniform(-3, 3), rng.uniform(0, 2 * np.pi))
        c = eta(P_, Y) / a ** 2
        if c <= 1:
            continue
        t = a * np.arccosh(c) * (1 if Y[0] >= P_[0] else -1)
        V = (Y - P_ * np.cosh(t / a)) / (a * np.sinh(t / a))
        Z = P_ * np.cosh(t / a) + a * V * np.sinh(t / a)
        ok &= abs(eta(P_, V)) < 1e-9 and abs(eta(V, V) + 1) < 1e-9 and np.allclose(Z, Y, atol=1e-9)
check('every point with eta(P,Y) > a^2 lies on a timelike geodesic through P, and eta(P,Z) = a^2 cosh along it', ok)

# 8d. problem 2: at height x0 = a the tangents meet at 90 degrees and the waist arc in causal contact is a quarter
X2 = np.array([np.sqrt(2.0) * a, 0.0])
T2 = tangency(X2)
ang = np.degrees(np.arccos(((T2[0] - X2) @ (T2[1] - X2)) / (np.linalg.norm(T2[0] - X2) * np.linalg.norm(T2[1] - X2))))
arc = np.degrees(np.arccos((T2[0] @ T2[1]) / a ** 2)) / 360
check(f'problem 2: tangents at {ang:.6f} degrees, causal arc {arc:.6f} of the waist', abs(ang - 90) < 1e-9 and abs(arc - 0.25) < 1e-9)

# 9. the Schwarzschild-de Sitter horizon cubic r^3 - a^2 r + 2 M a^2 = 0 below the Nariai mass: three real roots,
#    the trigonometric (Viete) form, and a positive discriminant (casus irreducibilis)
ok = True
for m in rng.uniform(0.01, 0.99, 200) / (3 * np.sqrt(3)):      # 2M/a in (0, 2/(3 sqrt3))
    disc = 4 - 27 * (2 * m) ** 2                               # of x^3 - x + 2m, x = r/a
    roots = np.sort(np.roots([1, 0, -1, 2 * m]).real)
    viete = np.sort([2 / np.sqrt(3) * np.cos(np.arccos(-3 * np.sqrt(3) * m) / 3 - 2 * np.pi * k / 3) for k in range(3)])
    ok &= disc > 0 and np.allclose(np.sort(np.roots([1, 0, -1, 2 * m]).imag), 0, atol=1e-9)
    ok &= np.allclose(roots, viete, atol=1e-9)
check('below the Nariai mass the horizon cubic has three real roots, given by the trigonometric (Viete) form', ok)

print('\n  all checks hold' if not fails else f'\n  FAILED: {fails}')
raise SystemExit(1 if fails else 0)
