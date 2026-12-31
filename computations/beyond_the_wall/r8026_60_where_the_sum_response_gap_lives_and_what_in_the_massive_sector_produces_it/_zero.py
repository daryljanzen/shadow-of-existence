# -*- coding: utf-8 -*-
"""r8026 (0): the parameterisation, no solves of the instrument.

Reads the lcdm arm's own centre off model3, builds CAMB's parameter object EXACTLY as cc66's
_live.solve builds it (set_cosmology only -- no get_results, so no spectrum is solved), and
compares the two codes' omega_nu, omega_cb and the implied Sigma-axis map at every ladder node.
"""
import glob, io, json, os, sys
import numpy as np

BW = '/home/user/shadow-of-existence/computations/beyond_the_wall'
R02 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
LEG = os.path.join(R02, '_legs', 'repaired')
os.environ.setdefault('POL_DIR', os.path.join(LEG, 'pol_full'))
os.environ.setdefault('PPGRID', os.path.join(LEG, 'pp_full'))
for pat in ('r8005_cc66_*', 'r7853_cc66_*', 'r7846_60_*', 'r7842_60_*', 'r7749_70_*'):
    sys.path.insert(0, glob.glob(os.path.join(BW, pat))[0])
import model3 as M3
import profile_likeforlike as PL
import camb

TAU = PL.X0[4]
SUM6 = (0.00, 0.06, 0.15, 0.30, 0.45, 0.60)
NEW = (0.375, 0.525)
EV_INST = 93.14                      # ACOUSTIC_two_arm.py:953, ONU = MNU / 93.14 / h^2
EV_CC66 = 92.98510749970866          # the figure carried since r7983 and named in r8025's order

print('== the two arms\' centres, off model3.ARMS ==')
for arm in ('lcdm', 'cr'):
    print('  %-5s %s' % (arm, dict(M3.ARMS[arm]['centre'])))

c = dict(M3.ARMS['lcdm']['centre'])
h0, om, wb, ns = c['H0'], c['OM'], c['WB'], c['NS']
h = h0 / 100.0
print('\n== the point the comparison runs at (lcdm centre), tau = %.17g ==' % TAU)
print('  H0 = %.6f  Omega_m = %.6f  omega_b = %.6f  n_s = %.6f  h^2 = %.10f'
      % (h0, om, wb, ns, h * h))
print('  Omega_m h^2 = %.10f' % (om * h * h))

def camb_onu(mnu):
    """omega_nu h^2 as cc66's _live.solve's own build() obtains it -- set_cosmology only"""
    p = camb.CAMBparams()
    p.set_cosmology(H0=h0, ombh2=wb, omch2=max(om * h * h - wb - 0.0, 1e-4), mnu=mnu,
                    num_massive_neutrinos=3, neutrino_hierarchy='normal', tau=TAU)
    return float(p.omnuh2)

def camb_omch2(mnu):
    """the omch2 _live.solve actually hands CAMB on its second build"""
    onu = camb_onu(mnu)
    return max(om * h * h - wb - onu, 1e-4), onu

rows = []
print('\n== omega_nu, omega_cb and the axis map, node by node ==')
print('  %-7s %-14s %-14s %-11s %-13s %-13s %-11s' %
      ('Sigma', 'onu_inst', 'onu_camb', 'eV/onu_camb', 'ocb_inst', 'ocb_camb', 'd(ocb)'))
for s in sorted(set(SUM6) | set(NEW)):
    onu_i = s / EV_INST
    ocb_c, onu_c = camb_omch2(s)
    ocb_c = ocb_c + wb
    ocb_i = om * h * h - onu_i
    ev_c = (s / onu_c) if onu_c else float('nan')
    rows.append(dict(sum=s, onu_inst=onu_i, onu_camb=onu_c, ev_camb=ev_c,
                     ocb_inst=ocb_i, ocb_camb=ocb_c, d_ocb=ocb_i - ocb_c))
    print('  %-7.3f %-14.10f %-14.10f %-11.6f %-13.10f %-13.10f %+.3e'
          % (s, onu_i, onu_c, ev_c, ocb_i, ocb_c, ocb_i - ocb_c))

print('\n== the axis map: the CAMB sum carrying the instrument\'s own omega_nu ==')
print('  %-7s %-13s %-13s %-13s' % ('Sigma', 'Sigma*', 'Sigma/Sigma*-1', 'per cent'))
amap = []
for r in rows:
    s = r['sum']
    if s == 0.0:
        amap.append(dict(sum=0.0, star=0.0, rel=None))
        print('  %-7.3f %-13s %-13s %-13s' % (s, '0.000', '--', 'zero at zero'))
        continue
    lo, hi = 0.5 * s, 1.5 * s
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if camb_onu(mid) < r['onu_inst']:
            lo = mid
        else:
            hi = mid
    star = 0.5 * (lo + hi)
    rel = s / star - 1.0
    amap.append(dict(sum=s, star=star, rel=rel))
    print('  %-7.3f %-13.9f %-13.3e %+.6f %%' % (s, star, rel, 100.0 * rel))

print('\n== what the rescale is worth in meV, on the reads (66) printed ==')
ladder = [a for a in amap if a['rel'] is not None]
for name, meV in (('camb_cmb_free', 46.289), ('lcdm_cmb_free', 102.790),
                  ('the displacement lcdm - camb', 56.501)):
    s = meV / 1000.0
    rel = float(np.interp(s, [a['sum'] for a in ladder], [a['rel'] for a in ladder]))
    print('  %-30s %8.3f meV  x %.9f  ->  %+8.4f meV' % (name, meV, 1.0 + rel, meV * rel))

print('\n== the figure the order quotes, against the invocation the comparison runs ==')
print('  instrument         eV per omega_nu h^2 = %.8f  (ACOUSTIC_two_arm.py:953)' % EV_INST)
print('  r7983/r8025 figure eV per omega_nu h^2 = %.8f  (no neutrino_hierarchy argument)' % EV_CC66)
print('  _live.solve        eV per omega_nu h^2 = %.8f at Sigma = 0.15' % rows[2]['ev_camb'])
print('                                         = %.8f at Sigma = 0.30' % rows[4]['ev_camb'])
print('  gap 93.14 vs the quoted figure  = %+.6f %%' % (100.0 * (EV_INST / EV_CC66 - 1.0)))
print('  gap 93.14 vs _live at Sigma=0.30 = %+.6f %%' % (100.0 * (EV_INST / rows[4]['ev_camb'] - 1.0)))

json.dump(dict(centre=c, tau=TAU, rows=rows, axis=amap, ev_inst=EV_INST, ev_cc66=EV_CC66),
          io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'zero.json'), 'w',
                  encoding='utf-8'),
          indent=1)


# ⛭ ** THE ENUMERATION THE GUARD ASKS FOR.  **  A defence against a PARAMETERISATION difference has
#   to enumerate the differences it may contain, not test the one the order named and stop.  Each row
#   below is read off the arm's OWN banked configs and off CAMB itself -- never retyped.
R23 = glob.glob(os.path.join(BW, 'r8023_cc66_*'))[0]
print('\n== the OTHER parameterisation differences, read off the banked configs and costed ==')
cfgs = {}
for f in sorted(glob.glob(os.path.join(R23, '_d66_lcdm', '*.json'))):
    j = json.load(io.open(f, encoding='utf-8'))
    cfgs[os.path.basename(f)[:-5]] = j['cfg']
keys = ('DNEFF', 'KFAC', 'YHE', 'NUHIER', 'blob')
for k in keys:
    vals = sorted(set(repr(c.get(k)) for c in cfgs.values()))
    print('  %-8s %s' % (k, ' | '.join(vals)))

p = camb.CAMBparams()
p.set_cosmology(H0=h0, ombh2=wb, omch2=max(om * h * h - wb, 1e-4), mnu=0.0,
                num_massive_neutrinos=3, neutrino_hierarchy='normal', tau=TAU)
yhe_c, neff_c = float(p.YHe), float(p.N_eff)
yhe_i = float(cfgs['S030']['YHE'])
dneff_i = float(cfgs['S030']['DNEFF'])
#: `ACOUSTIC_two_arm.py:249-256`: DNEFF is DEFINED as NEFF_DEFAULT - _n0_file and ADDS to the N_eff
#: the file's own FNU codes, so the instrument's total is NEFF_DEFAULT itself.
neff_i = 3.044
print('\n  N_eff   instrument %.6f (= 3.044 by construction, DNEFF = %.17g on top of _n0_file)'
      % (neff_i, dneff_i))
print('          CAMB       %.6f (its default; _live.solve passes no nnu)' % neff_c)
print('          gap        %+.3e  -- Sigma-INDEPENDENT (the same DNEFF at every node)'
      % (neff_i - neff_c))
print('  Y_He    instrument %.16f' % yhe_i)
print('          CAMB       %.16f (its own BBN table at the same omega_b)' % yhe_c)
print('          gap        %+.3e absolute, %+.3e relative -- Sigma-INDEPENDENT'
      % (yhe_i - yhe_c, yhe_i / yhe_c - 1.0))
print('  NUHIER  False at Sigma = 0 and True at every nonzero sum -- FORCED, not chosen:')
print('          ACOUSTIC_two_arm.py:1083 refuses NUHIER=1 at MNU = 0, so BOTH codes\' zero node')
print('          is fully massless and the sum response carries no hierarchy switch at its base.')
print('\n  => of the four, only omega_nu carries any Sigma-dependence at all.')

