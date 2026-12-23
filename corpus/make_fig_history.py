#!/usr/bin/env python3
"""make_fig_history.py -- P16 fig_history, faithful to its caption (built r1334, Arthur).
Local temperature of the infalling matter along its worldline: adiabatic contraction heats it above the
deuterium bottleneck T_D and every binding threshold above it on the way to the regulated peak, which lies
far off the top of the plot (a density, rho_Planck/6pi, at the branch point); past the branch point the
expansion cools it back through the window (deuterium freeze-out, open circle); the observable expansion
history begins later at the ~1.6 eV onset. Kept in bundle."""
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'serif','mathtext.fontset':'cm','font.size':10})
Tpeak=1e14; TD=7e4; TB=2.83e7; Tonset=1.6  # eV : schematic peak (off scale), deuterium bottleneck, He-4 binding, onset
# adiabatic bounce: scale factor a ~ cosh(tau) (min at turnaround), T ~ 1/a
tau=np.linspace(-36,36,3000); T=Tpeak/np.cosh(tau)
fig,ax=plt.subplots(figsize=(6.4,4.3))
ax.semilogy(tau,T,color='steelblue',lw=2)
# deuterium bottleneck (dashed) and the observable onset (dotted)
ax.axhline(TD,ls='--',color='0.45',lw=1); ax.text(35,TD*1.25,r'$T_{\mathrm{D}}\simeq0.07$ MeV',ha='right',fontsize=8,color='0.35')
ax.axhline(Tonset,ls=':',color='indianred',lw=1.2); ax.text(35,Tonset*1.3,r'$\sim1.6$ eV onset',ha='right',fontsize=8,color='indianred')
# helium-4 binding (dash-dot); the peak lies off the top of the plot
ax.axhline(TB,ls='-.',color='0.55',lw=1); ax.text(35,TB*1.25,r'$^4$He binding, $28.3$ MeV',ha='right',fontsize=8,color='0.4')
ax.annotate('to the regulated peak\n$\\rho_{\\rm Planck}/6\\pi$ (off scale)',(0,8e7),(2.5,1.5e7),fontsize=8,color='firebrick',ha='left',va='top',
            arrowprops=dict(arrowstyle='->',color='firebrick'))
# deuterium freeze-out on the COOLING leg (T back down through T_D)
tf=np.arccosh(Tpeak/TD)                  # cooling-leg crossing of T_D
ax.plot(tf,TD,'o',mfc='white',mec='seagreen',mew=1.8,ms=8); ax.annotate('deuterium\nfreeze-out',(tf,TD),(tf+2.0,TD*3),fontsize=8,color='seagreen')
# annotate legs + completion
ax.text(-11,3e2,'contraction\n(adiabatic heating)',fontsize=8,color='0.4',ha='right')
to=np.arccosh(Tpeak/Tonset)
ax.text(11,3e2,'expansion (cooling);\nBBN complete\nbelow onset',fontsize=8,color='0.4',ha='left')
ax.set_xlabel('proper time along worldline  (branch point at 0)'); ax.set_ylabel('local temperature  $T$  [eV]')
ax.set_ylim(1.0,1e8); ax.set_xlim(-36,36); ax.set_title('Temperature history of the infalling matter',fontsize=10)
ax.grid(alpha=.2,which='both')
plt.savefig('fig_history.pdf',bbox_inches='tight')
# r4607: PNG beside the PDF so the HTML chapter can show the
# figure; the PDF is what the typeset paper uses.
plt.savefig('fig_history.png', dpi=180); print("built fig_history.pdf")
