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
frames = [(0.0, r'$w=0$'), (20.0, r'$w=20^{\circ}$'), (30.0, r'$w=30^{\circ}$'), (45.0, r'$w=45^{\circ}$')]
notes = ['de Sitter: roots $0,\\pm1$', 'one plane cuts the throat', 'Nariai: two planes merge in a side',
         'the designating plane misses']
cols = ['#1f3b73', '#2a8c82', '#d9822b']
fig, axs = plt.subplots(2, 2, figsize=(7.6, 8.0)); axs = axs.ravel()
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
    ax.set_xlim(-2.4, 2.4); ax.set_ylim(-2.2, 2.4)
    ax.set_title(title + f',  $\\mu={mu:+.3f}$\n' + note, fontsize=11)
axs[0].text(H[0][0] - 0.1, H[0][1] - 0.4, 'hinge', fontsize=10, ha='center')
axs[0].text(-0.62, 0.68, 'throat', color='firebrick', fontsize=10, ha='center')
plt.subplots_adjust(wspace=0.06, hspace=0.28)
plt.savefig('figs/fig_swing.pdf'); plt.savefig('figs/fig_swing.png', dpi=180); plt.close()

# ---------------------------------------------------------------- the locus
fig, ax = plt.subplots(figsize=(4.6, 4.6)); ax.set_aspect('equal')
L = 1.45
t = np.linspace(0, 2*np.pi, 1200)
u, v = np.sqrt(2)*np.cos(t), np.sqrt(2/3)*np.sin(t)       # semi-axes sqrt2 on the anti-diagonal, sqrt(2/3) on the diagonal
X0, X = (u + v)/np.sqrt(2), (-u + v)/np.sqrt(2)
assert np.max(abs(X**2 + X*X0 + X0**2 - 1)) < 1e-12
ax.plot(X0, X, color='#1f3b73', lw=1.8, label=r'$E:\ x^{2}+x\,x_{0}+x_{0}^{2}=1$')
ax.plot([-L, L], [-L, L], color='#2a8c82', lw=1.8, label=r'$x=x_{0}$')
ax.axhline(0, color='0.6', lw=0.5); ax.axvline(0, color='0.6', lw=0.5)
x0s = 0.35; mu = x0s - x0s**3
rts = np.sort(np.roots([1, 0, -1, mu]).real)
ax.plot([x0s, x0s], [-L, L], ':', color='0.45', lw=0.9)
ax.plot([x0s]*3, rts, 'o', color='#d9822b', ms=5, zorder=5, label=f'roots of the member $x_0={x0s}$')
for xs, ys, txt, ha in [(1/S3, 1/S3, 'Nariai,\nmerged root', 'left'), (-1/S3, -1/S3, '', 'left'),
                        (2/S3, -1/S3, 'Nariai,\nlone root', 'left'), (-2/S3, 1/S3, '', 'right')]:
    ax.plot(xs, ys, 'ks', ms=4.5, zorder=6)
    if txt: ax.text(xs + 0.07, ys + (0.06 if ys > 0 else -0.24), txt, fontsize=7.5, ha=ha)
ax.plot([0, 0, 0, 1], [0, 1, -1, 0], 'k^', ms=4, zorder=6)
ax.text(0.05, 1.05, 'de Sitter', fontsize=7.5); ax.text(1.03, 0.06, 'de Sitter', fontsize=7.5)
ax.set_xlim(-L, L); ax.set_ylim(-L, L); ax.set_xlabel(r'$x_{0}$'); ax.set_ylabel(r'$x$')
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.13), ncol=2, fontsize=7.5, frameon=False)
plt.savefig('figs/fig_locus.pdf'); plt.savefig('figs/fig_locus.png', dpi=180); plt.close()
print('built figs/fig_swing.pdf, figs/fig_locus.pdf')
