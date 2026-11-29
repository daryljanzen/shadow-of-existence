"""Figures for the P3--P5 standalone (sds_one_slicing.tex).  alpha = 1.

fig_swing.pdf   the swing: the plane X0 = 0 viewed from X0 > 0, three hinges at 2 alpha, 120 degrees apart, and the
                three parallel planes through them at four swing angles; each plane's signed distance from the axis
                over sqrt(3) alpha is one root of p_mu at mu = (2/(3 sqrt3)) sin 3w (Proposition prop:parallel).
fig_locus.pdf   the horizon locus in the (x0, x) plane: the line x = x0 and the ellipse E, with the degenerate
                configurations and the three roots of one member (Proposition prop:locus).
"""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({'font.family': 'serif', 'mathtext.fontset': 'cm', 'font.size': 10, 'savefig.bbox': 'tight'})
S3 = np.sqrt(3)
p = lambda x, mu: x**3 - x + mu        # p_mu(x) = x^3 - x + mu, the standalone's horizon cubic in x = r/alpha

# ---------------------------------------------------------------- the swing
frames = [(0.0, r'$w=0$'), (20.0, r'$w=20^{\circ}$'), (30.0, r'$w=30^{\circ}$'), (45.0, r'$w=45^{\circ}$'),
          (60.0, r'$w=60^{\circ}$'), (90.0, r'$w=90^{\circ}$')]
notes = ['de Sitter, root $0$ designated', 'the plane cuts the throat', 'Nariai $\\mu>0$, merged root',
         'the plane misses the throat', 'de Sitter, root $1$ designated', 'Nariai $\\mu<0$, lone root']
cols = ['#1f3b73', '#2a8c82', '#d9822b']
fig, axs = plt.subplots(2, 3, figsize=(11.4, 8.0)); axs = axs.ravel()
tc = np.linspace(0, 2*np.pi, 400)
H = [2*np.array([np.cos(2*np.pi*k/3), np.sin(2*np.pi*k/3)]) for k in range(3)]
for ax, (wd, title), note in zip(axs, frames, notes):
    w = np.radians(wd); nrm = np.array([np.sin(w), np.cos(w)]); tdir = np.array([-np.cos(w), np.sin(w)])
    mu = 2/(3*S3)*np.sin(3*w)
    ax.set_aspect('equal'); ax.axis('off')
    tri = np.array(H + [H[0]]); ax.plot(tri[:, 0], tri[:, 1], ':', color='0.55', lw=0.8)
    ax.plot(np.cos(tc), np.sin(tc), color='firebrick', lw=1.8)
    ax.plot(0, 0, 'k+', ms=6)
    for k in range(3):
        d = nrm @ H[k]; x = d/S3
        assert abs(p(x, mu)) < 1e-12                       # the offset over sqrt3 is a root of p_mu
        L = np.array([H[k] - 5.0*tdir, H[k] + 5.0*tdir])
        ax.plot(L[:, 0], L[:, 1], color=cols[k], lw=2.2 if k == 0 else 1.1, zorder=3 if k == 0 else 2)
        F = d*nrm
        ax.plot([0, F[0]], [0, F[1]], '--', color=cols[k], lw=0.8)
        ax.plot(*F, 'o', color=cols[k], ms=3)
        ax.plot(*H[k], 'ko', ms=4, zorder=4)
        ax.text(0.36 + 0.22*k, -0.03, f'{x:+.2f}', color=cols[k], fontsize=11, ha='center', transform=ax.transAxes,
                fontweight='bold' if k == 0 else 'normal')
    ax.text(0.08, -0.03, 'roots:', fontsize=10, ha='left', transform=ax.transAxes, color='0.3')
    ax.set_xlim(-2.4, 2.4); ax.set_ylim(-2.3, 2.4)
    ax.set_title(title + f',  $\\mu={mu:+.3f}$\n' + note, fontsize=11)
axs[0].text(H[0][0] - 0.1, H[0][1] - 0.4, 'hinge', fontsize=10, ha='center')
axs[0].text(-0.62, 0.68, 'throat', color='firebrick', fontsize=10, ha='center')
plt.subplots_adjust(wspace=0.06, hspace=0.28)
plt.savefig('figs/fig_swing.pdf'); plt.savefig('figs/fig_swing.png', dpi=180); plt.close()

# ---------------------------------------------------------------- the locus
fig, ax = plt.subplots(figsize=(5.0, 5.0)); ax.set_aspect('equal')
L = 1.45
# shade where r is timelike: f = -p_mu(x)/x < 0 for the member designated by x0, mu = x0 - x0^3
xs0 = np.linspace(-L, L, 701); xs = np.linspace(-L, L, 701)
G0, G = np.meshgrid(xs0, xs)
F = -p(G, G0 - G0**3)/np.where(abs(G) < 1e-12, 1e-12, G)
ax.contourf(G0, G, (F < 0).astype(float), levels=[0.5, 1.5], colors=['0.88'], zorder=0)
t = np.linspace(0, 2*np.pi, 1200)
u, v = np.sqrt(2)*np.cos(t), np.sqrt(2/3)*np.sin(t)       # semi-axes sqrt2 on the anti-diagonal, sqrt(2/3) on the diagonal
X0, X = (u + v)/np.sqrt(2), (-u + v)/np.sqrt(2)
assert np.max(abs(X**2 + X*X0 + X0**2 - 1)) < 1e-12
ax.plot(X0, X, color='#1f3b73', lw=1.8, label=r'$E:\ x^{2}+x\,x_{0}+x_{0}^{2}=1$', zorder=2)
ax.plot([-L, L], [-L, L], color='#2a8c82', lw=1.8, label=r'$x=x_{0}$', zorder=2)
ax.axhline(0, color='0.6', lw=0.5, zorder=1); ax.axvline(0, color='0.6', lw=0.5, zorder=1)
# de Sitter: designations x0 = 0, 1, -1, each with the three roots 0, +-1
for x0 in (0.0, 1.0, -1.0):
    rts = np.sort(np.roots([1, 0, -1, x0 - x0**3]).real); assert np.allclose(rts, [-1, 0, 1], atol=1e-9)
    ax.plot([x0, x0], [-L, L], ':', color='0.5', lw=0.8, zorder=1)
    ax.plot([x0]*3, rts, 'o', color='#d9822b', ms=5.5, zorder=5, label='de Sitter roots' if x0 == 0 else None)
# Nariai: designations +-1/sqrt3 (merged root designated) and +-2/sqrt3 (lone root designated)
for x0 in (1/S3, -2/S3, -1/S3, 2/S3):
    mu = x0 - x0**3; assert abs(abs(mu) - 2/(3*S3)) < 1e-12
    merged = np.sign(mu)/S3; lone = -2*np.sign(mu)/S3
    assert abs(p(merged, mu)) < 1e-12 and abs(3*merged**2 - 1) < 1e-12 and abs(p(lone, mu)) < 1e-12
    ax.plot([x0, x0], [-L, L], ':', color='0.5', lw=0.8, zorder=1)
    ax.plot(x0, merged, 's', color='k', ms=9, zorder=6, label='Nariai merged root' if x0 == 1/S3 else None)
    ax.plot(x0, lone, 's', color='k', ms=4.5, zorder=6, label='Nariai lone root' if x0 == 1/S3 else None)
ax.set_xlim(-L, L); ax.set_ylim(-L, L); ax.set_xlabel(r'$x_{0}$'); ax.set_ylabel(r'$x$')
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.13), ncol=3, fontsize=7.5, frameon=False)
plt.savefig('figs/fig_locus.pdf'); plt.savefig('figs/fig_locus.png', dpi=180); plt.close()
print('built figs/fig_swing.pdf, figs/fig_locus.pdf')

# ---------------------------------------------------------------- the residue frame's holonomy
import itertools
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
from mpl_toolkits.mplot3d.art3d import Line3DCollection
muN = 2/(3*S3)
def follow(prev, new):
    best = min(itertools.permutations(range(3)), key=lambda q: sum(abs(prev[i] - new[q[i]]) for i in range(3)))
    return np.array([new[best[i]] for i in range(3)])
def loop(center, mu0=0.1, rad=0.15, n=1500):
    a = center - rad*np.sign(center - mu0); th0 = np.angle(a - center)
    path = list(np.linspace(mu0, a, n)) + [center + rad*np.exp(1j*(th0 + t)) for t in np.linspace(0, 2*np.pi, 4*n)] \
        + list(np.linspace(a, mu0, n))
    r = np.sort(np.roots([1, 0, -1, mu0]).real).astype(complex); s = np.sqrt(1/(3*r**2 - 1) + 0j)
    rs, frame = [r.copy()], None
    for c in path:
        rn = follow(r, np.roots([1, 0, -1, c])); sn = np.sqrt(1/(3*rn**2 - 1) + 0j)
        sn = np.where(abs(sn - s) < abs(sn + s), sn, -sn); r, s = rn, sn; rs.append(r.copy())
    r0 = np.sort(np.roots([1, 0, -1, mu0]).real).astype(complex); s0 = np.sqrt(1/(3*r0**2 - 1) + 0j)
    M = np.zeros((3, 3))
    for i in range(3):
        j = int(np.argmin(abs(r0 - r[i]))); M[j, i] = np.real(s[i]/s0[j]).round(6)
    return np.array(path), np.array(rs), M
pA, rA, MA = loop(muN); pB, rB, MB = loop(-muN)
assert np.array_equal(MA, [[1, 0, 0], [0, 0, -1], [0, 1, 0]]) and np.array_equal(MB, [[0, 1, 0], [-1, 0, 0], [0, 0, 1]])
cA, cB = '#1f3b73', '#d9822b'
fig = plt.figure(figsize=(8.6, 7.6))
ax1 = fig.add_axes([0.07, 0.60, 0.40, 0.34]); ax1.set_aspect('equal')
ax1.plot(pA.real, pA.imag, color=cA, lw=1.4); ax1.plot(pB.real, pB.imag, color=cB, lw=1.4)
ax1.plot([muN, -muN], [0, 0], 'kx', ms=7); ax1.plot(0.1, 0, 'ko', ms=4)
ax1.text(muN, -0.17, r'$+2/(3\sqrt{3})$', ha='center', va='top', fontsize=8); ax1.text(-muN, -0.17, r'$-2/(3\sqrt{3})$', ha='center', va='top', fontsize=8)
ax1.text(0.1, 0.035, r'$\mu=0.1$', ha='center', fontsize=8)
ax1.set_xlim(-0.65, 0.65); ax1.set_ylim(-0.32, 0.25); ax1.set_xlabel(r'Re $\mu$'); ax1.set_ylabel(r'Im $\mu$')
ax1.set_title('(a) loops about the Nariai values', fontsize=9)
ax2 = fig.add_axes([0.56, 0.60, 0.42, 0.34]); ax2.set_aspect('equal')
for rs, col in ((rA, cA), (rB, cB)):
    for i in range(3): ax2.plot(rs[:, i].real, rs[:, i].imag, color=col, lw=1.2)
r0 = np.sort(np.roots([1, 0, -1, 0.1]).real)
for i, x in enumerate(r0):
    ax2.plot(x, 0, 'ko', ms=4); ax2.text(x, -0.13, f'$x_{i+1}$', ha='center', va='top')
ax2.set_xlim(-1.35, 1.35); ax2.set_ylim(-0.6, 0.6); ax2.set_xlabel(r'Re $x$'); ax2.set_ylabel(r'Im $x$')
ax2.set_title(r'(b) the roots: $x_2\leftrightarrow x_3$ (blue), $x_1\leftrightarrow x_2$ (orange)', fontsize=9.5)
ax3 = fig.add_axes([0.22, 0.0, 0.56, 0.56], projection='3d')
V = np.array(list(itertools.product([-1, 1], repeat=3)), float)
E = [(a, b) for a in range(8) for b in range(a + 1, 8) if np.sum(abs(V[a] - V[b])) == 2]
ax3.add_collection3d(Line3DCollection([(V[a], V[b]) for a, b in E], colors='0.6', lw=0.8))
for k, col, lab in ((0, cA, r'$A$: axis $x_1$'), (2, cB, r'$B$: axis $x_3$')):
    d = np.zeros(3); d[k] = 1.0; ax3.plot(*np.array([-1.7*d, 1.7*d]).T, color=col, lw=2.0)
    t = np.linspace(0, np.pi/2, 40); u, v = [i for i in range(3) if i != k]
    arc = np.zeros((40, 3)); arc[:, k] = 1.45; arc[:, u] = 0.55*np.cos(t); arc[:, v] = 0.55*np.sin(t)
    ax3.plot(*arc.T, color=col, lw=1.6)
    ax3.text(*(1.8*d), lab, color=col, fontsize=8.5, ha='center')
ax3.plot(*np.array([[0, -1.7, 0], [0, 1.7, 0]]).T, color='0.35', lw=1.0, ls='--'); ax3.text(0, 1.8, 0, r'$x_2$', fontsize=8.5, color='0.35')
ax3.set_box_aspect((1, 1, 1), zoom=1.35); ax3.set_axis_off(); ax3.view_init(elev=22, azim=35)
ax3.set_xlim(-1.6, 1.6); ax3.set_ylim(-1.6, 1.6); ax3.set_zlim(-1.6, 1.6)
ax3.text2D(0.5, 0.04, '(c) quarter turns of the frame', transform=ax3.transAxes, ha='center', fontsize=9)
plt.savefig('figs/fig_cube.pdf'); plt.savefig('figs/fig_cube.png', dpi=180); plt.close()
print('built figs/fig_cube.pdf')
