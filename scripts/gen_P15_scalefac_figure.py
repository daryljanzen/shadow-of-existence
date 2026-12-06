#!/usr/bin/env python3
"""Draw P15's Fig. (fig:scalefac3d): the scale factor r(tau~) = A sinh^{2/3}(omega tau~) as one analytic curve.

The real expanding leg tau~ > 0 lies in the real plane; for tau~ < 0 the principal branch of sinh^{2/3} rides the
ray at phase 2 pi / 3; the two join at the branch point r = 0 (not a seam). The dashed curve is the forced-real
projection sign(sinh)|sinh|^{2/3}, which puts the tau~ < 0 branch on the negative axis with a cusp at the origin.

    python3 scripts/gen_P15_scalefac_figure.py      # writes corpus/r_of_tildetau_3D.png
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

A, OMEGA = 1.0, 1.0
t_pos = np.linspace(0.0, 3.0, 400)
t_neg = np.linspace(-3.0, -1e-9, 400)

s_pos = np.sinh(OMEGA * t_pos)
r_pos = A * s_pos ** (2.0 / 3.0)
s_neg = np.sinh(OMEGA * t_neg).astype(complex)
r_neg = A * np.exp((2.0 / 3.0) * np.log(s_neg))          # principal branch: phase 2*pi/3 for sinh < 0
r_forced = A * np.sign(np.sinh(OMEGA * t_neg)) * np.abs(np.sinh(OMEGA * t_neg)) ** (2.0 / 3.0)

fig = plt.figure(figsize=(12, 8.4), dpi=120)
ax = fig.add_subplot(111, projection="3d")
ax.plot(t_pos, r_pos, np.zeros_like(t_pos), color="#c0392b", lw=3, label=r"$\tilde\tau>0$: real expanding leg (Im $r=0$)")
ax.plot(t_neg, r_neg.real, r_neg.imag, color="#1f77b4", lw=3, label=r"$\tilde\tau<0$: conjugate branch (phase $2\pi/3$)")
ax.plot(t_neg, r_forced, np.zeros_like(t_neg), color="grey", lw=1.6, ls="--",
        label=r"forced-real projection, sign(sinh)$|\sinh|^{2/3}$")
ax.plot(t_neg, r_neg.real, np.zeros_like(t_neg), color="#1f77b4", lw=1.0, ls=":", alpha=0.6)
ax.scatter([0], [0], [0], color="k", s=40, depthshade=False)
ax.text(0.15, -1.2, 0.55, r"$r=0$ (branch point)", fontsize=11)
ax.set_xlabel(r"$\tilde\tau$ (tilted cosmic time)", fontsize=12)
ax.set_ylabel(r"Re $r$", fontsize=12)
ax.set_zlabel(r"Im $r$", fontsize=12)
ax.set_title(r"$r(\tilde\tau)=A\,\sinh^{2/3}(\omega\tilde\tau)$ as one analytic curve:" "\n"
             r"the real leg ($\tilde\tau>0$) and the conjugate branch ($\tilde\tau<0$) meet at the branch point $r=0$",
             fontsize=14)
ax.legend(loc="upper left", fontsize=10)
ax.view_init(elev=22, azim=-60)
fig.savefig("corpus/r_of_tildetau_3D.png", bbox_inches="tight")
print("wrote corpus/r_of_tildetau_3D.png")
