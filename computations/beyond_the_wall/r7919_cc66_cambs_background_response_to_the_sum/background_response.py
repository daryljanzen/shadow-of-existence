"""r7919 cc66 item 23 -- CAMB's background response to Sigma, with the TOTAL omega_m held.

Registered in PREDICTION.md before this file existed (r7919+cc66.0, 055730a1c).

What is held, following my own r7853 profile_likeforlike.py convention exactly:
    om_m  = Om * (H0/100)**2          <- the TOTAL, held
    omch2 = om_m - ombh2 - omnuh2     <- what falls as Sigma rises
    mnu = Sigma, num_massive_neutrinos = 3, ombh2 / H0 / ns held, omk = 0.

Nothing here touches the instrument. 60 computes the same six off its background.
"""
import json
import os
import sys

import camb
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7853 = 'r7853_cc66_the_repaired_transfer_and_the_like_for_like_reference'

SUMS = (0.0, 0.06, 0.15, 0.30)
LMAX = 2600

# ---------------------------------------------------------------- reference point
ref = json.load(open(os.path.join(BW, R7853, 'out5', 'rd_camb_0.000.json')))
H0, OM, WB, NS, TAU = ref['H0'], ref['Om'], ref['ombh2'], ref['ns'], ref['tau']
OM_M = OM * (H0 / 100.0) ** 2          # the TOTAL omega_m, held across every run
print('reference point, read from %s/out5/rd_camb_0.000.json' % R7853)
print('  H0=%.14f Om=%.14f ombh2=%.14f ns=%.14f tau=%.14f' % (H0, OM, WB, NS, TAU))
print('  derived total omega_m = %.9f' % OM_M)
print('camb %s' % camb.__version__)


def build(sum_ev):
    """the four parameter sets differ in mnu and in NOTHING else I set."""
    p = camb.CAMBparams()
    p.set_cosmology(H0=H0, ombh2=WB, omch2=1e-4, mnu=sum_ev,
                    num_massive_neutrinos=3, omk=0.0, tau=TAU)
    onu = p.omnuh2
    omch2 = max(OM_M - WB - onu, 1e-4)
    p.set_cosmology(H0=H0, ombh2=WB, omch2=omch2, mnu=sum_ev,
                    num_massive_neutrinos=3, omk=0.0, tau=TAU)
    p.InitPower.set_params(ns=NS, As=2e-9)
    p.set_for_lmax(LMAX, lens_potential_accuracy=1)
    return p


def background(sum_ev):
    p = build(sum_ev)
    r = camb.get_background(p)
    d = r.get_derived_params()
    zstar = d['zstar']
    out = {
        'sum': sum_ev,
        'omnuh2': float(p.omnuh2),
        'omch2': float(p.omch2),
        'ombh2': float(p.ombh2),
        'H0': float(p.H0),
        'ns': float(p.InitPower.ns),
        'omk': float(p.omk),
        'omega_m_total': float(p.ombh2 + p.omch2 + p.omnuh2),
        'zstar': float(zstar),
        'rstar': float(d['rstar']),                                  # Mpc
        'thetastar': float(d['thetastar']),                          # 100*theta_s
        'DAstar': float(d['DAstar']),                                # Gpc
        'zeq': float(d['zeq']),
        'keq': float(d['keq']),
        'Hzstar': float(r.hubble_parameter(zstar)),                   # km/s/Mpc
        'DM_zstar': float(r.comoving_radial_distance(zstar)),         # Mpc, = D_M at omk=0
    }
    return out, r, p


# ---------------------------------------------------------------- the four runs
runs = {}
objs = {}
for s in SUMS:
    o, r, p = background(s)
    runs['%.2f' % s] = o
    objs['%.2f' % s] = (r, p)
    print('  Sigma=%.2f  omnuh2=%.8e omch2=%.8f  zstar=%.5f rstar=%.5f DM=%.3f '
          'theta100=%.7f H(z*)=%.3f zeq=%.4f'
          % (s, o['omnuh2'], o['omch2'], o['zstar'], o['rstar'], o['DM_zstar'],
             o['thetastar'], o['Hzstar'], o['zeq']))

# ---------------------------------------------------------------- refusing controls
ctl = {}
tot = [runs['%.2f' % s]['omega_m_total'] for s in SUMS]
ctl['total_om_spread'] = float(max(tot) - min(tot))
ctl['total_om_held'] = bool(ctl['total_om_spread'] < 1e-12)
ctl['wb_identical'] = len({runs['%.2f' % s]['ombh2'] for s in SUMS}) == 1
ctl['H0_identical'] = len({runs['%.2f' % s]['H0'] for s in SUMS}) == 1
ctl['ns_identical'] = len({runs['%.2f' % s]['ns'] for s in SUMS}) == 1
ctl['omk_zero'] = all(runs['%.2f' % s]['omk'] == 0.0 for s in SUMS)
# CAMB's own omega_nu / Sigma, NOT assumed to be 1/93.14
ctl['omnuh2_over_sum'] = {('%.2f' % s): (runs['%.2f' % s]['omnuh2'] / s)
                          for s in SUMS if s > 0}
ctl['one_over_93_14'] = 1.0 / 93.14
# determinism
rep, _, _ = background(0.0)
ctl['determinism'] = all(rep[k] == runs['0.00'][k] for k in
                         ('zstar', 'rstar', 'DAstar', 'thetastar', 'zeq', 'Hzstar', 'DM_zstar'))
# consistency with the banked reference's drag-epoch ruler (a DIFFERENT epoch)
d0 = objs['0.00'][0].get_derived_params()
ctl['rdrag_here'] = float(d0['rdrag'])
ctl['rd_camb_banked'] = float(ref['rd_camb'])
ctl['rdrag_rel_gap'] = abs(ctl['rdrag_here'] - ctl['rd_camb_banked']) / ctl['rd_camb_banked']
print('\ncontrols: total_om_spread=%.3e held=%s  wb/H0/ns identical=%s/%s/%s  omk0=%s  '
      'determinism=%s' % (ctl['total_om_spread'], ctl['total_om_held'], ctl['wb_identical'],
                          ctl['H0_identical'], ctl['ns_identical'], ctl['omk_zero'],
                          ctl['determinism']))
print('  CAMB omnuh2/Sigma = %s   (1/93.14 = %.8f)'
      % ({k: round(v, 8) for k, v in ctl['omnuh2_over_sum'].items()}, ctl['one_over_93_14']))
print('  rdrag here %.6f vs banked rd_camb %.6f  rel gap %.3e'
      % (ctl['rdrag_here'], ctl['rd_camb_banked'], ctl['rdrag_rel_gap']))

# ------------------------------------------- THE REGISTERED CONTROL: what is CAMB's zeq?
# PREDICTION.md said I would read this out of CAMB's source. The wheel ships only
# camblib.so -- no .f90 -- so the plan is not available and I MEASURE the definition
# instead, against CAMB's OWN background densities. That is stronger than reading source.
#   candidate A (relativistic-aware): equality of (cdm+baryon) with (photon + ALL neutrino)
#   candidate B (massive-as-matter):  equality of (cdm+baryon+massive nu) with (photon + massless nu)
zdef = {}
for s in SUMS:
    r, p = objs['%.2f' % s]
    zz = np.logspace(2.5, 4.5, 20001)
    a = 1.0 / (1.0 + zz)
    rho = r.get_background_densities(a, vars=['cdm', 'baryon', 'photon', 'neutrino', 'nu'])
    # CAMB: 'neutrino' = massless (massless_neutrino), 'nu' = massive neutrinos
    cb = rho['cdm'] + rho['baryon']
    radA = rho['photon'] + rho['neutrino'] + rho['nu']
    matB = cb + rho['nu']
    radB = rho['photon'] + rho['neutrino']

    def cross(mat, rad):
        f = mat - rad
        i = np.where(np.sign(f[:-1]) != np.sign(f[1:]))[0]
        if len(i) == 0:
            return float('nan')
        i = i[0]
        # linear in log(1+z)
        x0, x1 = np.log(1 + zz[i]), np.log(1 + zz[i + 1])
        y0, y1 = f[i], f[i + 1]
        return float(np.exp(x0 - y0 * (x1 - x0) / (y1 - y0)) - 1.0)

    zdef['%.2f' % s] = {'camb_zeq': runs['%.2f' % s]['zeq'],
                        'A_relativistic_aware': cross(cb, radA),
                        'B_massive_as_matter': cross(matB, radB)}
print('\nwhich definition is CAMB\'s zeq?  (measured against CAMB\'s own densities)')
for s in SUMS:
    k = '%.2f' % s
    v = zdef[k]
    print('  Sigma=%s  CAMB zeq=%.4f   A (rel-aware)=%.4f   B (massive-as-matter)=%.4f'
          % (k, v['camb_zeq'], v['A_relativistic_aware'], v['B_massive_as_matter']))
gapA = sum(abs(zdef['%.2f' % s]['camb_zeq'] - zdef['%.2f' % s]['A_relativistic_aware']) for s in SUMS)
gapB = sum(abs(zdef['%.2f' % s]['camb_zeq'] - zdef['%.2f' % s]['B_massive_as_matter']) for s in SUMS)
zdef['total_abs_gap_to_A'] = gapA
zdef['total_abs_gap_to_B'] = gapB
zdef['camb_matches'] = 'A_relativistic_aware' if gapA < gapB else 'B_massive_as_matter'
print('  summed |gap|: to A = %.4f, to B = %.4f  -> CAMB matches %s'
      % (gapA, gapB, zdef['camb_matches']))

# ---------------------------------------------------------------- the derivatives per eV
QTY = ('zstar', 'rstar', 'DM_zstar', 'thetastar', 'Hzstar', 'zeq')
deriv = {}
base = runs['0.00']
for q in QTY:
    deriv[q] = {}
    for s in SUMS[1:]:
        k = '%.2f' % s
        x0, x1 = base[q], runs[k][q]
        deriv[q][k] = {'value': x1,
                       'abs_per_eV': (x1 - x0) / s,
                       'frac_per_eV': (x1 - x0) / x0 / s}
print('\nderivatives per eV from zero  (value at Sigma; d/dSigma absolute; fractional %/eV)')
print('  %-10s %14s   %14s %10s   %14s %10s   %14s %10s'
      % ('quantity', 'Sigma=0', '0.06', '%/eV', '0.15', '%/eV', '0.30', '%/eV'))
for q in QTY:
    print('  %-10s %14.6f   %14.6f %10.4f   %14.6f %10.4f   %14.6f %10.4f'
          % (q, base[q],
             deriv[q]['0.06']['value'], 100 * deriv[q]['0.06']['frac_per_eV'],
             deriv[q]['0.15']['value'], 100 * deriv[q]['0.15']['frac_per_eV'],
             deriv[q]['0.30']['value'], 100 * deriv[q]['0.30']['frac_per_eV']))

# the registered ordering, at 0.06
order = sorted(QTY, key=lambda q: -abs(deriv[q]['0.06']['frac_per_eV']))
print('\nordering by |fractional response per eV| at 0.06 (the registered reading):')
for i, q in enumerate(order):
    print('  %d. %-10s %+9.4f %%/eV' % (i + 1, q, 100 * deriv[q]['0.06']['frac_per_eV']))

# linearity of zeq's per-eV response across the three sums
zp = [deriv['zeq']['%.2f' % s]['frac_per_eV'] for s in SUMS[1:]]
lin = (max(zp) - min(zp)) / abs(np.mean(zp))
print('zeq per-eV response across the three sums: %s  spread/mean = %.4f'
      % ([round(100 * x, 4) for x in zp], lin))

# the predicted clustering-matter drop, restated at CAMB's own omega_nu/Sigma
pred = {}
for s in SUMS[1:]:
    k = '%.2f' % s
    wnu = runs[k]['omnuh2']
    pred[k] = {'omega_nu': wnu, 'clustering_drop_frac_per_eV': -wnu / OM_M / s}
print('predicted clustering-matter drop at CAMB\'s own omega_nu: %s %%/eV'
      % [round(100 * pred['%.2f' % s]['clustering_drop_frac_per_eV'], 4) for s in SUMS[1:]])

# ---------------------------------------------------------------- item 2: is there a switch?
# Registered: I expect NO clean switch, and I report the flag NAMES I find, not only absence.
p = build(0.06)
names = []
for obj, label in ((p, 'CAMBparams'), (p.Accuracy, 'Accuracy')):
    for f, _ in getattr(obj, '_fields_', []):
        names.append('%s.%s' % (label, f))
nu_like = sorted(n for n in names
                 if any(t in n.lower() for t in ('nu', 'neutrino', 'mass', 'therm', 'back')))
item2 = {'camb_version': camb.__version__,
         'fortran_source_shipped': any(f.endswith('.f90')
                                       for f in os.listdir(os.path.dirname(camb.__file__))),
         'neutrino_like_fields': nu_like,
         'num_fields_scanned': len(names)}
print('\nitem 2 -- scanned %d fields; neutrino/mass/background-like ones:' % len(names))
for n in nu_like:
    print('    %s' % n)

json.dump({'reference': {'H0': H0, 'Om': OM, 'ombh2': WB, 'ns': NS, 'tau': TAU,
                         'omega_m_total': OM_M, 'source': R7853},
           'camb_version': camb.__version__,
           'runs': runs, 'controls': ctl, 'zeq_definition': zdef,
           'derivatives': deriv, 'ordering_at_006': order,
           'zeq_linearity_spread_over_mean': float(lin),
           'predicted_clustering_drop': pred, 'item2_switch_scan': item2},
          open(os.path.join(HERE, 'background_response.json'), 'w'), indent=1, sort_keys=True)
print('\nwrote background_response.json')
