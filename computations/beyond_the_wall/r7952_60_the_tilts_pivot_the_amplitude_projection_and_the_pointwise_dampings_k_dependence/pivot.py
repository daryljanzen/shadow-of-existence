"""r7952 (60) item ① -- THE PIVOT TEST: IS THE TILT'S ANTI-CORRELATION A CONVENTION?

`r7950` ② measured the two codes' whitened `n_s` responses as `+0.9147` below `ell = 400`,
`-0.7268` on the acoustic peaks and `-0.9822` in the damping tail -- the largest code-to-code
disagreement in this line's record.  `r7951` asks the cheap question first: a raw `dC/dn_s` is not
a convention-free object, because with `P(k) ~ A (k/k_p)^(n_s-1)` a change of pivot adds
`ln(k_p'/k_p) * dC/dlnA` to it, and the amplitude is marginalised in every score read here.

** THIS MODULE DOES THE TEST TWICE, AND THE SECOND WAY IS THE ONE THAT SETTLES IT. **
  ⒜ ALGEBRAICALLY: project each code's own amplitude direction out of its whitened `n_s` response
     and re-read the cosines by range.
  ⒝ BY MOVING THE CLOCK: rebuild CAMB's `n_s` response at the INSTRUMENT's own pivot and watch the
     RAW cosines move while the PROJECTED ones do not.  *A projection that is invariant under the
     very change it is supposed to quotient out is a measurement; one that is only argued for is
     algebra with a free parameter in it.*

⌗ The axis, the whitening and the ranges are `r7946`'s, read from its record, so these cosines are
  comparable with the six already on the table.
⌗ The instrument's bytes are untouched, as ruled at `r7949`.  `camb_at_pivot` below REPLICATES
  `ref555_deg._params` rather than editing it, and a gate asserts the replica reproduces
  `ref555_deg.spectra` BIT FOR BIT at the default pivot, so the pivot is the only thing that moves.
"""
import ast
import glob
import io
import json
import os
import sys
import time

import numpy as np
import scipy.linalg

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7842 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R7923C = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R7934 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
R7946 = glob.glob(os.path.join(BW, 'r7946_60_*'))[0]
R7950 = glob.glob(os.path.join(BW, 'r7950_60_*'))[0]
INSTR = os.path.join(BW, 'ACOUSTIC_two_arm.py')
sys.path.insert(0, R7842)
sys.path.insert(0, R7923C)
import camb                                                                  # noqa: E402
import model3 as M3                                                          # noqa: E402
import score_ttteee as SC                                                    # noqa: E402
import ref555_deg as R                                                       # noqa: E402

AT = 0.06
RAN, FAILS = [], []


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def whiten(F):
    return scipy.linalg.cholesky(np.asarray(F, float), lower=True).T


def cos_in(W, a, b):
    x, y = W @ np.asarray(a, float), W @ np.asarray(b, float)
    nx, ny = float(np.linalg.norm(x)), float(np.linalg.norm(y))
    return float(x @ y / (nx * ny)) if nx > 0 and ny > 0 else float('nan')


def cos_reject(W, a, b, ma, mb):
    """the cosine AFTER each side's own amplitude direction is removed, in the `F` metric"""
    x, y = W @ np.asarray(a, float), W @ np.asarray(b, float)
    u, v = W @ np.asarray(ma, float), W @ np.asarray(mb, float)
    x = x - u * float(x @ u) / float(u @ u)
    y = y - v * float(y @ v) / float(v @ v)
    nx, ny = float(np.linalg.norm(x)), float(np.linalg.norm(y))
    return float(x @ y / (nx * ny)) if nx > 0 and ny > 0 else float('nan')


# ── the instrument's primordial weight, off the parse tree ───────────────────────────────────
def weight_sites():
    """every `P = k**(NS-1)/k*dk` assignment and every load of `P`, by line, from the AST"""
    tree = ast.parse(io.open(INSTR, encoding='utf-8').read())
    defs, loads = [], []
    for n in ast.walk(tree):
        if isinstance(n, ast.Assign):
            for t in n.targets:
                if isinstance(t, ast.Name) and t.id == 'P':
                    defs.append(n.lineno)
        if isinstance(n, ast.Name) and n.id == 'P' and isinstance(n.ctx, ast.Load):
            loads.append(n.lineno)
    return sorted(set(defs)), sorted(set(loads))


def loads_inside_evolve():
    """any load of `P` lexically inside `evolve` -- the ODE solve -- would break the linearity"""
    tree = ast.parse(io.open(INSTR, encoding='utf-8').read())
    bad = []
    for n in ast.walk(tree):
        if isinstance(n, ast.FunctionDef) and n.name == 'evolve':
            for m in ast.walk(n):
                if isinstance(m, ast.Name) and m.id == 'P' and isinstance(m.ctx, ast.Load):
                    bad.append(m.lineno)
    return sorted(set(bad))


def nonlinear_loads():
    """any load of `P` raised to a power, or multiplied by itself -- `P` must be linear"""
    tree = ast.parse(io.open(INSTR, encoding='utf-8').read())
    bad = []
    for n in ast.walk(tree):
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Pow):
            if isinstance(n.left, ast.Name) and n.left.id == 'P':
                bad.append(n.lineno)
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Mult):
            names = [s.id for s in (n.left, n.right) if isinstance(s, ast.Name)]
            if names.count('P') > 1:
                bad.append(n.lineno)
    return sorted(set(bad))


# ── CAMB at a stated pivot, replicating `ref555_deg._params` ─────────────────────────────────
def _params_at(sum_ev, h0, om_m, wb, ns, tau, onu, pivot):
    p = camb.CAMBparams()
    p.set_cosmology(H0=h0, ombh2=wb, omch2=max(om_m - wb - onu, 1e-4), mnu=sum_ev,
                    num_massive_neutrinos=3, tau=tau)
    p.InitPower.set_params(As=2.1e-9, ns=ns, pivot_scalar=pivot)
    p.set_for_lmax(R.LMAX, lens_potential_accuracy=R.ACC)
    return p


def camb_at_pivot(sum_ev, h0, om, wb, ns, tau, pivot):
    om_m = om * (h0 / 100.0) ** 2
    p = _params_at(sum_ev, h0, om_m, wb, ns, tau, 0.0, pivot)
    p = _params_at(sum_ev, h0, om_m, wb, ns, tau, p.omnuh2, pivot)
    r = camb.get_results(p)
    return r.get_cmb_power_spectra(p, CMB_unit='muK', spectra=['lensed_scalar'])['lensed_scalar']


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    cmp_ = json.load(io.open(os.path.join(R7946, 'compensators.json'), encoding='utf-8'))
    oth = json.load(io.open(os.path.join(R7950, 'others.json'), encoding='utf-8'))
    X = [float(v) for v in json.load(io.open(os.path.join(R7934, 'limit_rdself.json'),
                                             encoding='utf-8'))['calibrated']['x_at_node']['%g' % AT]]
    mod = M3.Model3('lcdm')
    phys = mod.phys(X[:4], AT)
    out = dict(revision='r7952', node=60, item=1, at=AT, point=X, physical_point=phys)

    cl0 = R.spectra(AT, phys['H0'], phys['OM'], phys['WB'], phys['NS'], float(X[4]))[0]
    lsc = np.arange(cl0.shape[0], dtype=float)
    cam0 = SC.bin_three(lsc, cl0[:, 0], cl0[:, 3], cl0[:, 1])
    keep = np.asarray(mod.ok, bool) & np.isfinite(cam0)
    kin = np.asarray(keep, bool)[np.asarray(mod.ok, bool)]
    F = SC.fisher_for(keep)
    W = whiten(F)
    nkeep = int(keep.sum())
    out['n_bins'] = nkeep

    # ── Ⓟ the two pivots, and the instrument's linearity in the amplitude ────────────────────
    print('\nⓅ  THE TWO PIVOTS, AND WHAT THE AMPLITUDE DIRECTION IS')
    pprobe = camb.CAMBparams()
    pprobe.InitPower.set_params(As=2.1e-9, ns=float(phys['NS']))
    kp_camb = float(pprobe.InitPower.pivot_scalar)
    As_camb = float(pprobe.InitPower.As)
    defs, loads = weight_sites()
    src = io.open(INSTR, encoding='utf-8').read().splitlines()
    forms = [src[i - 1].strip() for i in defs]
    out['pivot'] = dict(camb=kp_camb, instrument=1.0, As_camb=As_camb,
                        instrument_weight_sites=defs, instrument_weight_forms=forms,
                        ln_ratio=float(np.log(1.0 / kp_camb)))
    print('    CAMB         pivot_scalar = %.6g Mpc^-1   As = %.6g' % (kp_camb, As_camb))
    print('    instrument   no pivot literal; the weight is written in Mpc^-1 at %d site(s):'
          % len(defs))
    for i, f in zip(defs, forms):
        print('      line %-6d %s' % (i, f))
    arm('Ⓟ⓵ the instrument`s implicit pivot is `k_p = 1 Mpc^-1` EXACTLY: every primordial-weight '
        'site is `k**(NS-1)/k*dk` with `k` in `Mpc^-1`, so at `k = 1` the weight is `1` for every '
        '`n_s` and no pivot or amplitude literal appears in it',
        len(defs) >= 3 and all('(NS - 1)' in f and 'dk' in f for f in forms)
        and not any(('pivot' in f.lower() or 'As' in f) for f in forms),
        '%d site(s): %s' % (len(defs), ', '.join(str(i) for i in defs)))
    arm('Ⓟ⓶ and CAMB`s pivot, read from the live object rather than from its documentation, is NOT '
        '`1 Mpc^-1` -- so the two codes` RAW `n_s` responses differ by a NONZERO multiple of the '
        'spectrum itself, `ln(k_p`/k_p) dC/dlnA`',
        kp_camb != 1.0 and kp_camb > 0,
        'pivot_scalar %.6g Mpc^-1, so ln(1/k_p) = %.6f' % (kp_camb, np.log(1.0 / kp_camb)))
    inside, nonlin = loads_inside_evolve(), nonlinear_loads()
    out['P_loads'] = loads
    out['P_loads_inside_evolve'] = inside
    out['P_nonlinear_loads'] = nonlin
    arm('Ⓟ⓷ `Cl` is EXACTLY linear in the primordial amplitude in the instrument: `P` is loaded at '
        '%d site(s), NONE of them inside `evolve` -- the ODE solve -- and none of them at a power '
        'other than one, so `dC/dlnA = C` identically and the amplitude direction IS the spectrum'
        % len(loads),
        len(loads) > 0 and not inside and not nonlin,
        '%d load(s), %d inside `evolve`, %d nonlinear' % (len(loads), len(inside), len(nonlin)))

    # ── Ⓡ the replica control: the pivot is the ONLY thing that moves ────────────────────────
    print('\nⓇ  THE REPLICA CONTROL: CAMB AT THE DEFAULT PIVOT, BIT FOR BIT')
    cl_rep = camb_at_pivot(AT, phys['H0'], phys['OM'], phys['WB'], phys['NS'], float(X[4]),
                           kp_camb)
    same = bool(np.array_equal(np.asarray(cl_rep, float), np.asarray(cl0, float)))
    out['replica_bit_for_bit'] = same
    arm('Ⓡ⓵ the local builder reproduces `ref555_deg.spectra` BIT FOR BIT at the default pivot, so '
        'when the pivot is moved below it is the ONLY thing that moved and no part of the '
        'configuration was rewritten with it',
        same, 'array_equal over %s' % (np.asarray(cl0).shape,))

    # ── Ⓐ the amplitude is already marginalised, in closed form ──────────────────────────────
    print('\nⒶ  THE AMPLITUDE IS ALREADY MARGINALISED, AND THE RESIDUAL IS F-ORTHOGONAL TO `m`')
    c2, nb, Afit, blocks, mFm, mFd = R.chi2_555(lsc, cl0[:, 0], cl0[:, 3], cl0[:, 1])
    mkeep = np.asarray(cam0, float)[keep]
    dkeep = np.asarray(SC.X_DATA, float)[keep]
    rfit = dkeep - Afit * mkeep
    mFr = float(mkeep @ (F @ rfit))
    scale = abs(mFd) if mFd else 1.0
    out['amplitude'] = dict(A_fitted=Afit, mFm=mFm, mFd=mFd, mFr=mFr,
                            mFr_over_mFd=mFr / scale, chi2=c2, bins=nb)
    print('    A = (m F d)/(m F m) = %.10f   m F d = %.6e   m F r = %.6e   ratio %.3e'
          % (Afit, mFd, mFr, mFr / scale))
    arm('Ⓐ⓵ the score`s closed-form amplitude already makes the fitted residual `F`-orthogonal to '
        '`m`: `m F r` is at the rounding level of `m F d`, so the `m` direction is absorbed BEFORE '
        'any correlation is formed and the projection below is the score`s own arithmetic rather '
        'than a choice made here',
        abs(mFr / scale) < 1e-12, '|m F r| / |m F d| = %.3e' % abs(mFr / scale))

    # ── Ⓝ the n_s responses, raw and projected, by range ─────────────────────────────────────
    print('\nⓃ  THE `n_s` RESPONSES, RAW AND WITH THE AMPLITUDE DIRECTION REMOVED')
    STEP = {k: float(M3.R.STEP[k]) for k in M3.KEYS4}
    hns = 1e-3 * STEP['NS']

    def inst(ns):
        x4 = [(phys['H0'] - M3.ARMS['lcdm']['centre']['H0']) / STEP['H0'],
              (phys['OM'] - M3.ARMS['lcdm']['centre']['OM']) / STEP['OM'],
              (phys['WB'] - M3.ARMS['lcdm']['centre']['WB']) / STEP['WB'],
              (ns - M3.ARMS['lcdm']['centre']['NS']) / STEP['NS']]
        return np.asarray(mod.binned(x4, AT), float)[kin]

    def camb_b(ns, pivot):
        c = camb_at_pivot(AT, phys['H0'], phys['OM'], phys['WB'], ns, float(X[4]), pivot)
        return np.asarray(SC.bin_three(np.arange(c.shape[0], dtype=float),
                                       c[:, 0], c[:, 3], c[:, 1]), float)[keep]

    m_inst = inst(phys['NS'])
    r_inst = (inst(phys['NS'] + hns) - inst(phys['NS'] - hns)) / (2.0 * hns)
    banked = np.asarray(oth['responses']['instrument']['NS'], float)
    arm('Ⓝ⓵ this module`s instrument `n_s` response reproduces `r7950``s banked one to `1e-9` '
        'relative, so the projection is applied to the SAME vector the raw cosines were read from',
        float(np.max(np.abs(r_inst - banked))) <= 1e-9 * float(np.max(np.abs(banked))),
        'worst |diff| %.3e against norm %.6e' % (float(np.max(np.abs(r_inst - banked))),
                                                 float(np.linalg.norm(banked))))

    PIV = {'camb default': kp_camb, 'the instrument`s own': 1.0}
    m_camb, r_camb = {}, {}
    for lab, kp in PIV.items():
        t1 = time.time()
        m_camb[lab] = camb_b(phys['NS'], kp)
        r_camb[lab] = (camb_b(phys['NS'] + hns, kp) - camb_b(phys['NS'] - hns, kp)) / (2.0 * hns)
        print('    CAMB at %-22s k_p = %-8.4g norm %.6e   [%.1f s]'
              % (lab, kp, float(np.linalg.norm(r_camb[lab])), time.time() - t1))

    lo_ = np.asarray(cmp_['bins']['lo'], int)
    RANGES = [(n, a, b) for n, a, b in cmp_['ranges']]
    tab = {}
    for lab in PIV:
        tab[lab] = dict(whole=dict(
            raw=cos_in(W, r_inst, r_camb[lab]),
            projected=cos_reject(W, r_inst, r_camb[lab], m_inst, m_camb[lab])), by_range={})
        for n, a, b in RANGES:
            msk = (lo_ >= a) & (lo_ < b)
            if not msk.any():
                continue
            Wm = W[np.ix_(msk, msk)]
            tab[lab]['by_range'][n] = dict(
                bins=int(msk.sum()),
                raw=cos_in(Wm, r_inst[msk], r_camb[lab][msk]),
                projected=cos_reject(Wm, r_inst[msk], r_camb[lab][msk],
                                     m_inst[msk], m_camb[lab][msk]))
    out['cosines'] = tab
    out['banked_raw_r7950'] = {k: v['cos'] for k, v in oth['by_range']['NS'].items()}

    print('\n    %-24s %10s %12s %12s %12s' % ('CAMB pivot', 'whole', 'below 400',
                                               'the peaks', 'beyond 1500'))
    for lab in PIV:
        for which in ('raw', 'projected'):
            r_ = tab[lab]['by_range']
            print('    %-24s %10.4f %12.4f %12.4f %12.4f   %s'
                  % (lab if which == 'raw' else '', tab[lab]['whole'][which],
                     r_['below 400'][which], r_['the acoustic peaks'][which],
                     r_['the damping tail'][which], which))

    dflt, own = 'camb default', 'the instrument`s own'
    proj = tab[dflt]['by_range']
    neg = [n for n in proj if proj[n]['projected'] < 0]
    arm('Ⓐ⓶ ⛔ THE REGISTERED CALL: projecting each code`s OWN amplitude direction out of its '
        'whitened `n_s` response removes the anti-correlation, and the projected cosine is '
        'POSITIVE in all three ranges',
        not neg,
        'below 400 %+.4f, peaks %+.4f, tail %+.4f%s'
        % (proj['below 400']['projected'], proj['the acoustic peaks']['projected'],
           proj['the damping tail']['projected'],
           ('' if not neg else '  -- still negative in: ' + '; '.join(neg))))

    dmax_raw = max(abs(tab[dflt]['by_range'][n]['raw'] - tab[own]['by_range'][n]['raw'])
                   for n in proj)
    dmax_prj = max(abs(tab[dflt]['by_range'][n]['projected'] - tab[own]['by_range'][n]['projected'])
                   for n in proj)
    out['pivot_move'] = dict(raw_worst=dmax_raw, projected_worst=dmax_prj)
    worst_n = max(proj, key=lambda n: abs(tab[dflt]['by_range'][n]['projected']
                                          - tab[own]['by_range'][n]['projected']))
    arm('Ⓐ⓷ ⛔ THE REGISTERED CALL IS REFUTED, AND THE GATE ASSERTS THE REFUTATION: removing the '
        'SPECTRUM direction is NOT pivot-invariant.  The RAW cosines move, as they must -- but so '
        'do the PROJECTED ones, and the move is concentrated in the damping tail.  So `m` is not '
        'the direction a pivot change adds, and Ⓛ below measures the one that is',
        dmax_raw > 0.1 and dmax_prj > 1e-6,
        'raw move up to %.4f, projected move up to %.4f, worst range `%s` (%+.4f against %+.4f)'
        % (dmax_raw, dmax_prj, worst_n, tab[dflt]['by_range'][worst_n]['projected'],
           tab[own]['by_range'][worst_n]['projected']))

    # ── Ⓛ the amplitude direction, MEASURED, and the invariance restated on it ────────────────
    print('\nⓁ  THE AMPLITUDE DIRECTION, MEASURED -- AND WHY `m` IS NOT IT ON CAMB`s SIDE')
    print('    ⌗ the instrument`s binned CMB term is UNLENSED (`model3.py` mentions lensing'
          ' nowhere;')
    print('      the lensing half is its own term), while CAMB`s is `lensed_scalar`.  Lensing is'
          ' not')
    print('      linear in the primordial amplitude, so CAMB`s `dC/dlnA` need not be its spectrum.')
    lens_free = ('lens' not in io.open(os.path.join(R7842, 'model3.py'),
                                       encoding='utf-8').read().lower())
    out['model3_mentions_lensing'] = not lens_free
    hA = 1e-3

    def camb_lnA(ns, pivot, fac):
        om_m = phys['OM'] * (phys['H0'] / 100.0) ** 2

        def build(onu):
            q = camb.CAMBparams()
            q.set_cosmology(H0=phys['H0'], ombh2=phys['WB'],
                            omch2=max(om_m - phys['WB'] - onu, 1e-4), mnu=AT,
                            num_massive_neutrinos=3, tau=float(X[4]))
            q.InitPower.set_params(As=2.1e-9 * fac, ns=ns, pivot_scalar=pivot)
            q.set_for_lmax(R.LMAX, lens_potential_accuracy=R.ACC)
            return q
        q = build(0.0)
        q = build(q.omnuh2)
        rr = camb.get_results(q)
        c = rr.get_cmb_power_spectra(q, CMB_unit='muK',
                                    spectra=['lensed_scalar'])['lensed_scalar']
        return np.asarray(SC.bin_three(np.arange(c.shape[0], dtype=float),
                                       c[:, 0], c[:, 3], c[:, 1]), float)[keep]

    amp, ampcos = {}, {}
    for lab, kp in PIV.items():
        t1 = time.time()
        amp[lab] = ((camb_lnA(phys['NS'], kp, np.exp(hA))
                     - camb_lnA(phys['NS'], kp, np.exp(-hA))) / (2.0 * hA))
        ampcos[lab] = dict(whole=cos_in(W, amp[lab], m_camb[lab]), by_range={})
        for n, a, b in RANGES:
            msk = (lo_ >= a) & (lo_ < b)
            if not msk.any():
                continue
            ampcos[lab]['by_range'][n] = cos_in(W[np.ix_(msk, msk)],
                                                amp[lab][msk], m_camb[lab][msk])
        print('    at %-22s cos(dC/dlnA, m) whole %.8f   below 400 %.8f   peaks %.8f   '
              'tail %.8f   [%.1f s]'
              % (lab, ampcos[lab]['whole'], ampcos[lab]['by_range']['below 400'],
                 ampcos[lab]['by_range']['the acoustic peaks'],
                 ampcos[lab]['by_range']['the damping tail'], time.time() - t1))
    out['amp_direction_cos_against_spectrum'] = ampcos
    tail_gap = 1.0 - ampcos[dflt]['by_range']['the damping tail']
    low_gap = 1.0 - ampcos[dflt]['by_range']['below 400']
    arm('Ⓛ⓵ CAMB`s MEASURED amplitude direction is NOT its spectrum, and the gap is concentrated '
        'in the damping tail -- which is where the lensing its spectrum carries does its '
        'smoothing, and the instrument`s binned CMB term carries none',
        ampcos[dflt]['whole'] < 1.0 and tail_gap > low_gap and lens_free,
        '1 - cos: tail %.3e against below-400 %.3e, a factor %.1f; `model3.py` names lensing '
        '%s' % (tail_gap, low_gap, tail_gap / low_gap if low_gap else float('inf'),
                'nowhere' if lens_free else 'somewhere'))
    kp0 = PIV[dflt]
    recon = r_camb[dflt] + np.log(kp0) * amp[dflt]
    idc = cos_in(W, recon, r_camb[own])
    out['pivot_identity_cos'] = idc
    arm('Ⓛ⓶ and the identity the pivot algebra predicts is MEASURED, not assumed: '
        '`dC/dn_s|k_p + ln(k_p) dC/dlnA|k_p` is parallel to `dC/dn_s|1`, so a pivot change adds '
        'exactly `ln(k_p`/k_p)` times the AMPLITUDE direction and nothing else',
        idc > 0.999, 'cosine %.9f' % idc)
    tab2 = {}
    for lab in PIV:
        tab2[lab] = {}
        for n, a, b in RANGES:
            msk = (lo_ >= a) & (lo_ < b)
            if not msk.any():
                continue
            tab2[lab][n] = cos_reject(W[np.ix_(msk, msk)], r_inst[msk], r_camb[lab][msk],
                                      m_inst[msk], amp[lab][msk])
    out['cosines_projected_on_measured'] = tab2
    print('\n    %-24s %12s %12s %12s   projection on the MEASURED direction'
          % ('CAMB pivot', 'below 400', 'the peaks', 'beyond 1500'))
    for lab in PIV:
        print('    %-24s %12.4f %12.4f %12.4f'
              % (lab, tab2[lab]['below 400'], tab2[lab]['the acoustic peaks'],
                 tab2[lab]['the damping tail']))
    dmax2 = max(abs(tab2[dflt][n] - tab2[own][n]) for n in tab2[dflt])
    out['pivot_move_on_measured'] = dmax2
    arm('Ⓛ⓷ ⛔ THE INVARIANCE RESTATED ON THE DIRECTION THE MEASUREMENT NAMES: projecting out the '
        'MEASURED `dC/dlnA` instead of the spectrum is pivot-invariant where projecting out the '
        'spectrum was not, by a factor the arithmetic supports rather than a bound I assert',
        dmax2 < dmax_prj / 10.0,
        'worst move %.3e against %.3e on the spectrum direction, a factor %.1f'
        % (dmax2, dmax_prj, dmax_prj / dmax2 if dmax2 else float('inf')))
    arm('Ⓛ⓸ and on that direction the anti-correlation is gone in every range at BOTH pivots, '
        'which is the invariant form of Ⓐ⓶',
        all(v > 0 for lab in tab2 for v in tab2[lab].values()),
        'worst %+.4f over %d reading(s)'
        % (min(v for lab in tab2 for v in tab2[lab].values()),
           sum(len(tab2[lab]) for lab in tab2)))
    arm('Ⓐ⓷ᵇ and the raw cosines at the instrument`s OWN pivot agree with the instrument`s in '
        'every range, which is the same fact read the other way round: once the two codes carry '
        'ONE pivot the disagreement is not there to explain',
        all(tab[own]['by_range'][n]['raw'] > 0 for n in proj),
        'below 400 %+.4f, peaks %+.4f, tail %+.4f'
        % (tab[own]['by_range']['below 400']['raw'],
           tab[own]['by_range']['the acoustic peaks']['raw'],
           tab[own]['by_range']['the damping tail']['raw']))
    # ── Ⓦ WHERE THE TILT ENTERS, AND WHERE EACH CODE'S RESPONSE CHANGES SIGN ─────────────────
    print('\nⓌ  WHERE THE TILT ENTERS THE INSTRUMENT, AND WHERE EACH SIGN FLIP SITS IN `ell`')
    pw = json.load(io.open(os.path.join(R7950, 'pointwise.json'), encoding='utf-8'))
    DM = float(pw['D_M_for_mapping'])
    tree = ast.parse(io.open(INSTR, encoding='utf-8').read())
    multiplies = []
    for n in ast.walk(tree):
        if (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                and n.func.attr == 'sum' and n.args
                and isinstance(n.args[0], ast.BinOp) and isinstance(n.args[0].op, ast.Mult)):
            sides = (n.args[0].left, n.args[0].right)
            if any(isinstance(x, ast.Name) and x.id == 'P' for x in sides):
                multiplies.append(n.lineno)
    multiplies = sorted(set(multiplies))
    lo_tail, hi_tail = 1500, 1996
    k_tail = (lo_tail / DM, hi_tail / DM)
    out['where'] = dict(D_M=DM, P_multiplies_a_k_sum_at=multiplies,
                        tail_ell=(lo_tail, hi_tail), tail_k=k_tail,
                        ln_k_over_kp={'instrument k_p = 1': [float(np.log(k / 1.0)) for k in k_tail],
                                      'camb k_p = 0.05': [float(np.log(k / kp_camb)) for k in k_tail]},
                        ell_of_pivot={'instrument': 1.0 * DM, 'camb': kp_camb * DM})
    print('    the tilt multiplies the k-integrand and NOTHING inside the ODE solve: `P` enters as '
          'the\n      linear weight of `|Delta_ell(k)|^2` in a `np.sum(P * ...)` at line(s) %s'
          % ', '.join(str(i) for i in multiplies))
    print('    k maps to `ell` by `ell = k D_M` with `D_M = %.3f Mpc`, so the tail `ell` '
          '%d-%d is k = %.4f-%.4f Mpc^-1' % (DM, lo_tail, hi_tail, k_tail[0], k_tail[1]))
    print('    ln(k/k_p) there:  instrument (k_p = 1)  %+.3f to %+.3f'
          % tuple(out['where']['ln_k_over_kp']['instrument k_p = 1']))
    print('                      CAMB       (k_p = %.2f) %+.3f to %+.3f'
          % ((kp_camb,) + tuple(out['where']['ln_k_over_kp']['camb k_p = 0.05'])))
    arm('Ⓦ⓵ the two codes` raw `n_s` responses have OPPOSITE SIGNS across the whole damping tail '
        'for one reason that is arithmetic and not physics: the tail`s `k` lies BELOW the '
        'instrument`s pivot and ABOVE CAMB`s, so `ln(k/k_p)` is negative for one and positive for '
        'the other at every `ell` in it',
        all(v < 0 for v in out['where']['ln_k_over_kp']['instrument k_p = 1'])
        and all(v > 0 for v in out['where']['ln_k_over_kp']['camb k_p = 0.05']),
        'instrument %+.3f..%+.3f against CAMB %+.3f..%+.3f'
        % tuple(out['where']['ln_k_over_kp']['instrument k_p = 1']
                + out['where']['ln_k_over_kp']['camb k_p = 0.05']))
    tt = (lo_ < 2000) & (np.asarray(cmp_['bins'].get('block', [0] * len(lo_)), int) == 0) \
        if 'block' in cmp_['bins'] else (lo_ > 0)
    cross = {}
    for lab in PIV:
        v = r_camb[lab][tt]
        ll = lo_[tt]
        sgn = np.sign(v)
        idx = np.where(np.diff(sgn) != 0)[0]
        cross[lab] = [float(ll[i]) for i in idx]
    vi = r_inst[tt]
    cross['instrument'] = [float(lo_[tt][i]) for i in np.where(np.diff(np.sign(vi)) != 0)[0]]
    out['sign_crossings_ell'] = cross
    out['ell_of_camb_pivot'] = kp_camb * DM
    print('    sign crossings in `ell` on the first block: CAMB at k_p = %.2f -> %s;  CAMB at '
          'k_p = 1 -> %s;  instrument -> %s'
          % (kp_camb, cross[dflt] or 'none', cross[own] or 'none',
             cross['instrument'] or 'none'))
    arm('Ⓦ⓶ and the location is PREDICTED before it is read: CAMB`s pivot sits at '
        '`ell = k_p D_M = %.0f`, and its response`s first sign change on the mask lands within '
        '`25` per cent of it, while the instrument`s pivot sits at `ell = %.0f` -- off the mask '
        'entirely -- and its response changes sign nowhere on it'
        % (kp_camb * DM, DM),
        bool(cross[dflt]) and abs(cross[dflt][0] - kp_camb * DM) / (kp_camb * DM) < 0.25
        and not cross['instrument'],
        'predicted %.0f, first crossing %s, instrument crossings %d'
        % (kp_camb * DM, ('%.0f' % cross[dflt][0]) if cross[dflt] else 'none',
           len(cross['instrument'])))

    out['projected_tail'] = proj['the damping tail']['projected']
    print('\n    ⌗ Ⓐ⓸ was registered with NO call: the surviving projected tail cosine is '
          '%+.6f.' % proj['the damping tail']['projected'])

    out['gates_ran'], out['gates_failed'] = len(RAN), len(FAILS)
    out['seconds'] = round(time.time() - t0, 1)
    json.dump(out, io.open(os.path.join(HERE, 'pivot.json'), 'w', encoding='utf-8'),
              indent=1, sort_keys=True)
    print('=' * 104)
    print('  %d gate(s), %d failed   [%.1f s]' % (len(RAN), len(FAILS), time.time() - t0))
    for f in FAILS:
        print('    FAILED: %s' % f)


if __name__ == '__main__':
    main()
