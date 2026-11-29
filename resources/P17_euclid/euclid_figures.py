#!/usr/bin/env python3
"""The two figures of 'de Sitter's light cones in Euclid's quantity'.

fig_hyperboloid.pdf  the de Sitter hyperboloid with its two families of rulings, the throat, a point P and the two
                     rulings through it, which touch the throat where Euclid's tangents from the foot of P touch it
fig_overhead.pdf     the view from above: the throat, the foot X of P, the two tangents, the light-cone trace (the
                     circle about X of radius |x0|, orthogonal to the throat), the chord of contact, and a secant
                     with its near (timelike) and far (spacelike) meeting points
Run: python3 euclid_figures.py
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

a, x0, phiP = 1.0, 1.25, 0.0
X = np.sqrt(a * a + x0 * x0) * np.array([np.cos(phiP), np.sin(phiP)])
d = np.linalg.norm(X)
dth = np.arccos(a / d)
T = [a * np.array([np.cos(phiP + s * dth), np.sin(phiP + s * dth)]) for s in (1, -1)]
INK, GREY, ACC, ACC2 = '#1f2933', '#9aa5b1', '#c0392b', '#1f6fb2'

# ---- figure 1: the hyperboloid ---------------------------------------------------------------------------------
fig = plt.figure(figsize=(5.2, 5.2))
ax = fig.add_subplot(111, projection='3d')
ax.computed_zorder = False
u = np.linspace(-1.7, 1.7, 60)
v = np.linspace(0, 2 * np.pi, 90)
U, V = np.meshgrid(u, v)
ax.plot_surface(a * np.cosh(U) * np.cos(V), a * np.cosh(U) * np.sin(V), a * np.sinh(U),
                color='#e4e7eb', alpha=0.25, linewidth=0, shade=False, zorder=0)
s = np.linspace(-2.6, 2.6, 2)
for th in np.linspace(0, 2 * np.pi, 24, endpoint=False):
    for sgn in (1, -1):
        p0 = a * np.array([np.cos(th), np.sin(th), 0])
        t = a * np.array([-np.sin(th), np.cos(th), 0]) * sgn + np.array([0, 0, a])
        L = np.array([p0 + k * t for k in s])
        ax.plot(L[:, 0], L[:, 1], L[:, 2], color=GREY, lw=0.5)
th = np.linspace(0, 2 * np.pi, 200)
ax.plot(a * np.cos(th), a * np.sin(th), 0 * th, color=INK, lw=1.8, zorder=4)
P3 = np.array([X[0], X[1], x0])
for Ti, c in zip(T, (ACC, ACC)):
    L = np.array([np.r_[Ti, 0] + k * (P3 - np.r_[Ti, 0]) for k in (-0.6, 1.5)])
    ax.plot(L[:, 0], L[:, 1], L[:, 2], color=c, lw=1.8, zorder=5)
    ax.scatter(*Ti, 0, color=c, s=14, zorder=6)
ax.plot([X[0], X[0]], [X[1], X[1]], [0, x0], color=INK, lw=0.8, ls=':')
ax.scatter(*P3, color=INK, s=22, zorder=7)
ax.text(P3[0] + 0.15, P3[1] + 0.15, P3[2] + 0.1, r'$P$', fontsize=12)
ax.scatter(X[0], X[1], 0, color=INK, s=10)
ax.text(X[0] + 0.1, X[1], -0.3, r'$X$', fontsize=11)
ax.set_xlim(-2.4, 2.4); ax.set_ylim(-2.4, 2.4); ax.set_zlim(-2.4, 2.4)
ax.set_box_aspect((1, 1, 1))
ax.view_init(elev=14, azim=-18)
ax.set_axis_off()
fig.tight_layout()
fig.savefig('fig_hyperboloid.pdf', bbox_inches='tight')
plt.close(fig)

# ---- figure 2: the overhead view -------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(5.6, 4.4))
ax.plot(a * np.cos(th), a * np.sin(th), color=INK, lw=1.8)
ax.plot(X[0] + x0 * np.cos(th), X[1] + x0 * np.sin(th), color=ACC2, lw=1.2, ls='--')
for Ti in T:
    ax.plot([X[0], Ti[0]], [X[1], Ti[1]], color=ACC, lw=1.6)
    ax.plot(*Ti, 'o', color=ACC, ms=4)
ax.plot([T[0][0], T[1][0]], [T[0][1], T[1][1]], color=INK, lw=1.0)
# a secant through X
phi = 0.45 * np.arcsin(a / d)
uu = -X / d
uu = np.array([np.cos(phi) * uu[0] - np.sin(phi) * uu[1], np.sin(phi) * uu[0] + np.cos(phi) * uu[1]])
b, cc = X @ uu, d * d - a * a
t1, t2 = -b - np.sqrt(b * b - cc), -b + np.sqrt(b * b - cc)
N, F = X + t1 * uu, X + t2 * uu
ax.plot([X[0], F[0]], [X[1], F[1]], color=GREY, lw=1.0)
ax.plot(*N, 's', color=INK, ms=4); ax.plot(*F, 's', mfc='white', mec=INK, ms=4)
ax.plot(*X, 'o', color=INK, ms=4)
ax.plot(0, 0, '+', color=INK, ms=6)
ax.text(X[0] + 0.07, X[1] + 0.07, r'$X$', fontsize=12)
ax.text(N[0] + 0.05, N[1] - 0.17, r'$N$', fontsize=11)
ax.text(F[0] - 0.22, F[1] - 0.12, r'$F$', fontsize=11)
ax.text(T[0][0] - 0.05, T[0][1] + 0.1, r'$T_{+}$', fontsize=11)
ax.text(T[1][0] - 0.05, T[1][1] - 0.22, r'$T_{-}$', fontsize=11)
ax.text(X[0] + x0 * 0.72, X[1] + x0 * 0.78, r'$|XY|=|x_0|$', fontsize=9, color=ACC2)
ax.text(-0.95, 0.9, 'throat', fontsize=9, color=INK)
ax.set_aspect('equal'); ax.set_axis_off()
ax.set_xlim(-1.3, X[0] + x0 + 0.2); ax.set_ylim(-1.45, 1.45)
fig.tight_layout()
fig.savefig('fig_overhead.pdf', bbox_inches='tight')
fig.savefig('fig_overhead.png', dpi=110, bbox_inches='tight')
plt.close(fig)
print('wrote fig_hyperboloid.pdf, fig_overhead.pdf')
