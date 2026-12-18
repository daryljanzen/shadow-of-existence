# -*- coding: utf-8 -*-
"""r8000+60 — ONE probe of the solver, read on whatever configuration the environment sets.

The parent runs this in child processes so that each switch configuration is a fresh import of the
module: the recombination switches are read at import, so no in-process flip can be trusted.

    python3 <this file>          # prints '@@' + one JSON object
"""
import glob
import io
import json
import os
import sys

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS',
           'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'

import numpy as np                                                           # noqa: E402
from scipy.integrate import quad                                             # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
sys.path.insert(0, os.path.join(ROOT, 'storyboard_receipts'))
import RD_diffusion_direct as R                                              # noqa: E402

WHAT = os.environ.get('PROBE', 'legs')
BANK = glob.glob(os.path.join(BW, 'r7997_cc66_*', 'helium_for_sixty.npz'))[0]
CC66_JSON = glob.glob(os.path.join(BW, 'r7997_cc66_*', 'helium.json'))[0]
out = {'probe': WHAT,
       'switches': {k: bool(getattr(R, k)) for k in
                    ('RECLEV', 'RECALPHA', 'RECGAUSS', 'RECSTART', 'RECNE', 'RECTM', 'RECMH',
                     'HEMASS', 'HEEVOLVE', 'RBSOLV')}}


def _cross_from_low(zz, y, lev):
    """the crossing of `lev` nearest the LOW-z end, linear between the two bracketing points"""
    d = np.asarray(y, float) - lev
    for i in range(len(zz)-2, -1, -1):
        if d[i]*d[i+1] <= 0 and d[i] != d[i+1]:
            return float(zz[i] - d[i]*(zz[i+1]-zz[i])/(d[i+1]-d[i]))
    return float('nan')


# ───────────────────────────── the coefficient, on both sides ─────────────────────────────────────
if WHAT == 'coeff':
    og = R.og_h2_phys()
    src = io.open(os.path.join(BW, 'ACOUSTIC_two_arm.py'), encoding='utf-8').read()
    ns = {'__file__': os.path.join(BW, 'ACOUSTIC_two_arm.py')}
    #: the instrument's own `og_h2_phys` body, executed from its own source rather than re-typed
    _lo = src.index('def og_h2_phys():')
    _hi = src.index('ORPHYS = os.environ.get', _lo)
    exec(compile('import numpy as np, os, sys\nC = 299792.458\n_OG_H2_PHYS_CACHE = [None]\n'
                 + src[_lo:_hi], 'ACOUSTIC_og_h2_phys', 'exec'), ns)          # noqa: S102
    og_instr = ns['og_h2_phys']()
    coded = 31500/(R.T0/2.7)**4
    exact = 3.0/(4.0*og)
    out.update(og_h2_phys_solver=repr(og), og_h2_phys_instrument=repr(og_instr),
               bit_identical=bool(og == og_instr),
               coeff_coded=repr(coded), coeff_exact=repr(exact),
               relative_fall=repr(1.0 - exact/coded),
               sites=[{'ombh2': 0.02237, 'z_rec': 1089.9}, {'ombh2': 0.02218, 'z_rec': 1092.0}])
    for s in out['sites']:
        lit = 31500*s['ombh2']/(R.T0/2.7)**4/(1+s['z_rec'])
        rep = 3.0*s['ombh2']/(4.0*og)/(1+s['z_rec'])
        s['literal'] = repr(lit)
        s['repaired'] = repr(rep)
        s['in_force'] = repr(R.rb_rec_of(s['ombh2'], s['z_rec']))
        s['off_is_literal'] = bool(R.rb_rec_of(s['ombh2'], s['z_rec']) == lit) if not R.RBSOLV \
            else None
        s['on_is_repaired'] = bool(R.rb_rec_of(s['ombh2'], s['z_rec']) == rep) if R.RBSOLV else None
        s['relative_fall'] = repr(1.0 - rep/lit)

# ───────────────────────────── the two legs the module itself runs ────────────────────────────────
elif WHAT == 'legs':
    legs = {}
    for nm, (h, Om, ombh2, Yp, z_rec) in (
            ('control', (0.674, 0.315, 0.02237, 0.2454, 1089.9)),
            ('leaf', (0.69316, None, 0.02218, 0.2470, 1092.0))):
        if nm == 'control':
            Or = 4.15e-5/h**2
            Hub = (lambda z, h=h, Om=Om, Or=Or:
                   100*h*np.sqrt(Or*(1+z)**4 + Om*(1+z)**3 + (1-Om-Or)))
        else:
            x0 = 1.6648
            Om_cr = 2/(x0**3+2)
            Or_cr = 4.15e-5/h**2
            Hub = (lambda z, h=h, Om=Om_cr, Or=Or_cr:
                   100*h*np.sqrt(Or*(1+z)**4 + Om*(1+z)**3 + (1-Om)))
        Rb = R.rb_rec_of(ombh2, z_rec)
        Hub_SI = lambda z, f=Hub: f(z)*1e3/R.Mpc_m
        zg, xeg = R.xe_history(Hub_SI, ombh2, Yp)
        xe_of = lambda z: float(np.interp(z, zg[::-1], xeg[::-1]))
        nH0 = R.n_H0_of(ombh2, Yp)

        def integrand(z, Rb=Rb, z_rec=z_rec, xe_of=xe_of, nH0=nH0, Hub=Hub, Yp=Yp):
            a = 1.0/(1+z)
            Rr = Rb*a*(1+z_rec)
            xH = (xe_of(z) if (zg[-1] <= z <= zg[0]) else (1.0 if z > zg[0] else float(xeg[-1])))
            ne = R.xe_total(z, xH, nH0, Yp, helium=True)*nH0*(1+z)**3
            tp = ne*R.sigT*a*R.Mpc_m
            return (R.c_km/Hub(z)) * (Rr*Rr/(1+Rr) + 8.0/9.0) / (6.0*(1+Rr)*tp)

        val, _err = quad(integrand, z_rec, 1e5, limit=400)
        legs[nm] = dict(Rb_rec=repr(Rb), kD2inv=repr(val), r_D=repr(float(np.sqrt(val))),
                        x_H_at_z_rec=repr(xe_of(z_rec)),
                        x_e_at_z_rec=repr(float(R.xe_total(z_rec, xe_of(z_rec), nH0, Yp,
                                                           helium=True))))
    out['legs'] = legs

# ───────────────────────────── the chain against cc66's bank ──────────────────────────────────────
elif WHAT == 'chain':
    import camb                                                              # noqa: E402
    cc = json.load(io.open(CC66_JSON, encoding='utf-8'))
    PT = cc['point']
    H0, OM, OMBH2 = float(PT['H0']), float(PT['Om']), float(PT['ombh2'])
    NS_, TAU = float(PT['ns']), float(PT['tau'])
    YHE, NNU, TCMB = float(PT['Y_He']), float(PT['N_eff']), float(PT['T_CMB'])
    h = H0/100.0
    p = camb.CAMBparams()
    p.set_cosmology(H0=H0, ombh2=OMBH2, omch2=OM*h*h-OMBH2, omk=0.0, tau=TAU, nnu=NNU,
                    num_massive_neutrinos=0, mnu=0.0, YHe=YHE, TCMB=TCMB)
    p.InitPower.set_params(ns=NS_)
    bg = camb.get_background(p)
    Hub = lambda z: bg.hubble_parameter(z)*1e3/R.Mpc_m
    B = np.load(BANK)
    zb, fHe = B['z'], R.f_He(YHE)
    n = len(zb)

    def chain(flag=6, fudge=None):
        return R.xe_history(Hub, OMBH2, YHE, z_hi=float(zb[0]), z_lo=float(zb[-1]), n=n,
                            full=True, he_flag=flag, he_fudge=fudge)

    z, xH, x2, x3, Tm = chain(6)
    out['grid_is_the_banks'] = bool(np.allclose(z, zb, atol=1e-9))
    out['f_He'] = dict(solver=repr(float(fHe)), bank=repr(float(B['f_He'][0])),
                       relative=repr(float(fHe/float(B['f_He'][0]) - 1.0)))
    st = {}
    for nm, ours, theirs in (('x_H', xH, B['x_H']), ('x_HeII', x2, B['x_HeII']),
                             ('x_HeIII', x3, B['x_HeIII'])):
        d = np.abs(np.asarray(ours) - np.asarray(theirs))
        st[nm] = dict(worst_abs=repr(float(d.max())), at_z=repr(float(z[int(d.argmax())])))
    out['states'] = st
    xe = xH + x2 + 2.0*x3
    rel = np.abs(xe/B['x_e_camb'] - 1.0)
    rel_cc = np.abs(xe/B['x_e'] - 1.0)
    out['total'] = dict(worst_rel_vs_camb=repr(float(rel.max())),
                        at_z=repr(float(z[int(rel.argmax())])),
                        worst_rel_vs_cc66=repr(float(rel_cc.max())),
                        cc66_own=repr(float(cc['channel_sets']['full']['worst_rel'])))
    sets = {}
    for nm, fl in (('singlet', 0), ('continuum', 2), ('full', 6)):
        _z, _xH, _x2, _x3, _Tm = chain(fl)
        _rel = np.abs((_xH + _x2 + 2.0*_x3)/B['x_e_camb'] - 1.0)
        sets[nm] = dict(worst_rel=repr(float(_rel.max())),
                        at_z=repr(float(_z[int(_rel.argmax())])),
                        cc66_own=repr(float(cc['channel_sets'][nm]['worst_rel'])))
    sets['two_channels_share_per_cent'] = repr(
        100.0*(1.0 - float(sets['full']['worst_rel'])/float(sets['singlet']['worst_rel'])))
    out['channel_sets'] = sets
    mid2 = _cross_from_low(z, x2 + x3, 0.5*fHe)
    mid3 = _cross_from_low(z, x3, 0.5*fHe)
    out['transitions'] = dict(he2_to_he1=repr(mid2), he3_to_he2=repr(mid3),
                              cc66_he2=repr(float(cc['transitions']['he2_to_he1_z'])),
                              cc66_he3=repr(float(cc['transitions']['he3_to_he2_z'])))
    _z1, _xH1, _x21, _x31, _Tm1 = chain(6, 1.0)
    mid2_1 = _cross_from_low(_z1, _x21 + _x31, 0.5*fHe)
    out['fudge'] = dict(read=repr(float(R.RECFAST_FUDGE_HE)),
                        midpoint_at_read=repr(mid2), midpoint_at_one=repr(mid2_1),
                        moves_in_z=repr(mid2_1 - mid2),
                        cc66_moves_in_z=repr(float(cc['fudge']['moved_in_z'])))

    #: ⛭ the DIAGNOSTIC the `x_H` bar needs if it misses: `r7994` put the double Gaussian on the
    #:   ESCAPE RATE and `69` ruled that split right at `r7995`; `cc66`'s reproduction of CAMB puts
    #:   it on ALPHA, which is where RECFAST's own `Hswitch` fudge multiplies.  This runs the same
    #:   chain with the same numbers in the other place and reports what `x_H` does.
    _av = R._alpha_B_v15
    _A1, _Z1, _W1 = R.GAUSS_A1, R.GAUSS_Z1, R.GAUSS_W1
    _A2, _Z2, _W2 = R.GAUSS_A2, R.GAUSS_Z2, R.GAUSS_W2
    _box = {'z': 0.0}

    def _kg(zz):
        L = np.log(1.0+zz)
        return (1.0 + _A1*np.exp(-((L-_Z1)/_W1)**2) + _A2*np.exp(-((L-_Z2)/_W2)**2))

    R.RECGAUSS = False
    R._alpha_B_v15 = lambda T: _av(T)*_kg(_box['z'])

    def Hub2(zz):
        _box['z'] = zz
        return Hub(zz)

    _z, _xH, _x2, _x3, _Tm = R.xe_history(Hub2, OMBH2, YHE, z_hi=float(zb[0]),
                                          z_lo=float(zb[-1]), n=n, full=True)
    _d = np.abs(_xH - B['x_H'])
    _rel = np.abs((_xH + _x2 + 2.0*_x3)/B['x_e_camb'] - 1.0)
    out['gaussian_on_alpha'] = dict(x_H_worst_abs=repr(float(_d.max())),
                                    at_z=repr(float(_z[int(_d.argmax())])),
                                    total_worst_rel=repr(float(_rel.max())))
    R.RECGAUSS = True
    R._alpha_B_v15 = _av

# ───────────────────────────── the off end, against the file at the registration ──────────────────
elif WHAT == 'offend':
    import importlib.util
    PRE = os.environ['PRE_SOLVER']

    def _load(path, name):
        spec = importlib.util.spec_from_file_location(name, path)
        m = importlib.util.module_from_spec(spec)
        sys.modules[name] = m
        spec.loader.exec_module(m)
        return m

    pre = _load(PRE, 'pre_r8000_RD')
    Hub = lambda z: 67.4*np.sqrt(0.315*(1+z)**3 + 4.15e-5/0.674**2*(1+z)**4 + 0.685)*1e3/R.Mpc_m
    a = pre.xe_history(Hub, 0.02237, 0.2454)
    b = R.xe_history(Hub, 0.02237, 0.2454)
    nH0 = R.n_H0_of(0.02237, 0.2454)
    zz = np.linspace(100.0, 3000.0, 97)
    t_a = np.array([pre.xe_total(z, 0.5, nH0, 0.2454) for z in zz])
    t_b = np.array([R.xe_total(z, 0.5, nH0, 0.2454) for z in zz])
    out['off_end'] = dict(
        z_identical=bool(np.array_equal(a[0], b[0])),
        xH_identical=bool(np.array_equal(a[1], b[1])),
        xe_total_identical=bool(np.array_equal(t_a, t_b)),
        n_points=int(len(a[0])),
        nH0_identical=bool(pre.n_H0_of(0.02237, 0.2454) == nH0),
        f_He_identical=bool(pre.f_He(0.2454) == R.f_He(0.2454)))
    #: the SYSTEM's dimension, read off the solve rather than asserted
    dims = {}
    for tag in ('as_configured',):
        _seen = []
        _orig = R.solve_ivp

        def _spy(fun, span, y0, **kw):
            _seen.append(len(y0))
            return _orig(fun, span, y0, **kw)
        R.solve_ivp = _spy
        try:
            R.xe_history(Hub, 0.02237, 0.2454, n=200)
        finally:
            R.solve_ivp = _orig
        dims[tag] = _seen
    out['dimension'] = dims

print('@@' + json.dumps(out, sort_keys=True, ensure_ascii=False, default=float))
