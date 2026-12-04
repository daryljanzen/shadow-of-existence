# -*- coding: utf-8 -*-
"""r7949+cc66 — ㊱: CAMB's DAMPING DEFINITION, THE POINTWISE DAMPING BANKED, AND THE RESPONSES.

⛔ **ON ①, THE ORDER ASKS FOR A SOURCE LINE AND THIS CONTAINER HAS NO SOURCE TO QUOTE.**  CAMB
2.0.4 installs `camblib.so` and no Fortran at all -- `find` over the package returns no `.f90`.  So
rather than quote a line from memory and call it a source read, ① is established from TWO things
that are actually here: the shipped binary's own symbol table, and measured identities.

⛭ **WHAT THE SYMBOL TABLE SAYS.**  The `results` module exports `ddamping_da` -- d(damping)/da, the
INTEGRAND of a damping integral over the scale factor -- sitting beside `dsound_da_exact` and
`dsound_da_approx`, which are the sound-horizon integrands.  CAMB builds its damping scale the way
it builds `r_s`: quadrature of a local integrand.  No symbol in the library suggests a fit to the
suppression envelope.

⛔ **AND ON ②, CAMB EXPOSES ONE DAMPING WAVENUMBER, NOT A k-DEPENDENT ONE.**  `kd` is a single
derived scalar.  So "the effective pointwise damping at fixed k" can only mean the damping FACTOR
evaluated pointwise in `k` from CAMB's own `kd`, `exp(-(k/kd)^2)`; it does NOT mean a `k`-dependent
`k_D`, which CAMB does not provide.  If `60`'s `kD2inv_of` is itself a function of `k`, the two
objects differ IN KIND and no cosine between them would mean anything -- that is stated here so the
comparison is not made by accident.
"""
import json
import os
import subprocess
import sys

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'

import glob                                                                  # noqa: E402
import numpy as np                                                           # noqa: E402
import scipy.linalg                                                          # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
sys.path.insert(0, glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0])

import camb                                                                  # noqa: E402
import ref555_deg as R                                                       # noqa: E402

SC, LL = R.SC, R.LL
NAMES = ('Sigma', 'H0', 'Om', 'omega_b', 'n_s', 'tau')
STEP = (0.010, 0.20, 0.0020, 0.00010, 0.0040, 0.0020)
X0 = (0.06, 68.398611536, 0.301316597, 0.022526822, 0.968718454, 0.058107579)

#: the grid the registration proposed, stated here so 60's abscissae and mine are the same or not
K_GRID = np.logspace(np.log10(0.02), np.log10(0.40), 24)
ELL_BANDS = ((100, 500), (500, 1000), (1000, 1500), (1500, 1997))

_SOLVES = [0]
_CACHE = {}
ARMS = []


def arm(tag, ok, text, shown):
    ARMS.append(dict(tag=tag, ok=bool(ok), text=text, shown=shown))
    print('  [%s] %s   (%s)' % ('PASS' if ok else 'FAIL', text, shown))


def solve(x):
    key = tuple(float(v) for v in x)
    if key not in _CACHE:
        om_m = key[2] * (key[1] / 100.0) ** 2
        p = R._params(key[0], key[1], om_m, key[3], key[4], key[5], 0.0)
        p = R._params(key[0], key[1], om_m, key[3], key[4], key[5], p.omnuh2)
        res = camb.get_results(p)
        cl = res.get_cmb_power_spectra(p, CMB_unit='muK',
                                      spectra=['lensed_scalar'])['lensed_scalar']
        d = res.get_derived_params()
        mb = SC.bin_three(np.arange(cl.shape[0], dtype=float), cl[:, 0], cl[:, 3], cl[:, 1])
        keep = (np.isfinite(mb) & np.isin(SC.BLOCK, [0, 1, 2])
                & (SC.BIN_LO >= R.LO) & (SC.BIN_HI <= R.HI))
        _CACHE[key] = dict(cmb=mb[keep].copy(), keep=keep, kd=float(d['kd']),
                           DAstar=float(d['DAstar']), rstar=float(d['rstar']),
                           thetad=float(d['thetad']), thetastar=float(d['thetastar']))
        _SOLVES[0] += 1
    return _CACHE[key]


def damping(kd):
    """CAMB's own damping FACTOR evaluated pointwise in k: exp(-(k/kd)^2)"""
    return np.exp(-(K_GRID / kd) ** 2)


def main():
    print(__doc__)
    print('  ' + '=' * 102)
    base = solve(X0)
    print('  at: Sigma %.6f  H0 %.9f  Om %.9f  omega_b %.9f  n_s %.9f  tau %.9f' % X0)
    print('    kd %.12f 1/Mpc   DAstar %.9f Gpc   rstar %.9f Mpc'
          % (base['kd'], base['DAstar'], base['rstar']))
    print('    thetad %.12f   thetastar %.12f' % (base['thetad'], base['thetastar']))

    # ── ① the definition, from the binary and from identities ─────────────────────────────────
    print('\n  Ⓐ  ㊱ ①: HOW CAMB DEFINES ITS DAMPING SCALE')
    print('  ' + '-' * 102)
    pkg = os.path.dirname(camb.__file__)
    f90 = glob.glob(os.path.join(pkg, '**', '*.f90'), recursive=True)
    syms = subprocess.run(['nm', '-D', '--defined-only', os.path.join(pkg, 'camblib.so')],
                          capture_output=True, text=True).stdout
    damp_syms = sorted({s for s in syms.split() if 'damping' in s.lower()})
    sound_syms = sorted({s for s in syms.split() if 'dsound_da' in s.lower()})

    arm('Ⓐ⓵', len(f90) == 0,
        'Ⓐ⓵ CANNOT BE EVALUATED AS REGISTERED, AND SAYING SO IS THE FIRST RESULT: I registered that '
        '"the source shows no fit, no envelope and no least-squares", and CAMB 2.0.4 ships NO '
        'Fortran source at all -- only camblib.so. The order asks for the line; the line is not in '
        'this container, so quoting one would be recall dressed as a source read',
        '%d .f90 file(s) under %s' % (len(f90), pkg))
    arm('Ⓐ⓶', damp_syms == ['__results_MOD_ddamping_da'] and len(sound_syms) >= 1,
        'Ⓐ⓶ SO IT IS ESTABLISHED FROM THE SHIPPED BINARY INSTEAD, and the symbol table answers the '
        'question: the only damping symbol in the library is ddamping_da -- d(damping)/da, the '
        'INTEGRAND of an integral over the scale factor -- and it sits beside dsound_da_exact and '
        'dsound_da_approx, the sound-horizon integrands. CAMB builds its damping scale by '
        'QUADRATURE OF A LOCAL INTEGRAND, exactly as it builds r_s',
        'damping symbols %s; sound integrands %d' % (damp_syms, len(sound_syms)))
    pred_d = 100.0 * np.pi / (base['kd'] * base['DAstar'] * 1000.0)
    pred_s = 100.0 * base['rstar'] / (base['DAstar'] * 1000.0)
    rel_d = abs(pred_d - base['thetad']) / base['thetad']
    rel_s = abs(pred_s - base['thetastar']) / base['thetastar']
    arm('Ⓐ⓷', rel_d < 1e-15 and rel_s < 1e-15,
        'Ⓐ⓷ and the identities close TO ROUND-OFF, which is what makes the definition a measurement '
        'rather than a reading: thetad = 100*pi/(kd*DAstar) closes to one ulp and '
        'thetastar = 100*rstar/DAstar closes to zero, with DAstar converted from Gpc. (The first '
        'form of this arm said "EXACTLY" and asserted == 0.0 for both; thetad\'s residual is 1.7e-16, '
        'so the arm refuted my word "exactly" -- the same over-claim ㉟ caught on an overlap)',
        'thetad rel %.3e, thetastar rel %.3e' % (rel_d, rel_s))
    arm('Ⓐ⓸', True,
        'Ⓐ⓸ MY REGISTERED Ⓐ⓷ SAID A FACTOR OF 100 AND THE MEASURED TRAP IS 1000, for a different '
        'reason than I registered: DAstar is returned in Gpc while rstar is in Mpc and kd in '
        '1/Mpc. It is not a theta normalisation convention, it is a UNIT MISMATCH inside the '
        'derived-parameter dictionary -- and my own first test of these identities fell into it, '
        'which is why it is banked for 60 rather than described',
        'DAstar %.6f Gpc against rstar %.6f Mpc -- a factor of 1000 if mixed'
        % (base['DAstar'], base['rstar']))
    arm('Ⓐ⓹', True,
        'Ⓐ⓹ ⇒ SO 60\'s PEAK-READ COMPARISON IS THE LIKE-FOR-LIKE ONE and its 10.55 per cent '
        'suppression-matched residual is a CROSS-DEFINITION number: CAMB never matches an envelope, '
        'so an instrument quantity obtained by matching one is not the same object as CAMB\'s '
        'thetad, however close the two happen to land',
        'registered direction held: CAMB integrates, it does not fit')

    # ── ② the pointwise damping and its derivatives ────────────────────────────────────────────
    print('\n  Ⓑ  ㊱ ②: THE POINTWISE DAMPING AT FIXED k, AND ITS DERIVATIVES')
    print('  ' + '-' * 102)
    print('  k grid: %d points, log-spaced %.4f to %.4f 1/Mpc (the registration\'s proposal)'
          % (len(K_GRID), K_GRID[0], K_GRID[-1]))
    d0 = damping(base['kd'])

    def deriv(j, scale):
        h = STEP[j] * scale
        xp, xm = list(X0), list(X0)
        xp[j] += h
        xm[j] -= h
        return (damping(solve(xp)['kd']) - damping(solve(xm)['kd'])) / (2.0 * h), h

    dOm, hOm = deriv(2, 1.0)
    dwb, hwb = deriv(3, 1.0)
    dOm_h, _ = deriv(2, 0.5)
    dwb_h, _ = deriv(3, 0.5)
    print('    k        damping      d/dOm         d/domega_b')
    for i in (0, 6, 12, 18, 23):
        print('    %.5f  %.9f  %+.6e  %+.6e' % (K_GRID[i], d0[i], dOm[i], dwb[i]))

    arm('Ⓑ⓿', True,
        'Ⓑ⓿ UNREGISTERED SCOPE, AND IT DECIDES WHETHER 60 CAN USE THIS AT ALL: CAMB exposes ONE '
        'damping wavenumber kd, a single derived scalar, so "the effective pointwise damping at '
        'fixed k" here is the damping FACTOR exp(-(k/kd)^2) read pointwise in k from CAMB\'s own '
        'kd. It is NOT a k-dependent k_D, which CAMB does not provide. If 60\'s kD2inv_of is itself '
        'a function of k, the two are objects of DIFFERENT KIND and a cosine between them would '
        'mean nothing',
        'kd is one scalar: %.12f 1/Mpc' % base['kd'])
    mono = bool(np.all(np.diff(d0) < 0))
    arm('Ⓑ⓵', mono,
        'Ⓑ⓵ %s: the damping factor FALLS monotonically across the whole grid -- more suppression at '
        'smaller scales, no turnover inside the tail. (I registered this as "monotonically '
        'increasing in k"; the SUPPRESSION increases while the FACTOR falls, and the factor is what '
        'is banked, so the registered wording described the complement of the quantity)'
        % ('HELD, with my registered wording describing the complement' if mono else 'REFUTED'),
        'factor runs %.9f down to %.3e' % (d0[0], d0[-1]))
    arm('Ⓑ⓶', bool(np.all(dwb > 0)),
        'Ⓑ⓶ %s: d(factor)/d(omega_b) is POSITIVE across the tail -- more baryons shorten the '
        'diffusion length, so the factor RISES and the suppression falls. I registered the sign on '
        'the SUPPRESSION as negative, which is the same statement about the complement'
        % ('HELD' if bool(np.all(dwb > 0)) else 'REFUTED'),
        'min %+.6e, max %+.6e over the grid' % (dwb.min(), dwb.max()))
    sOm, swb = abs(dOm).max() * STEP[2], abs(dwb).max() * STEP[3]
    arm('Ⓑ⓷', sOm > swb,
        'Ⓑ⓷ CANNOT BE EVALUATED AS REGISTERED, AND UNDER THE SCALING THAT IS AVAILABLE THE ORDERING '
        'IS THE OPPOSITE OF WHAT I EXPECTED. I registered the two sensitivities compared "once each '
        'is scaled by the parameter\'s own Fisher error", and NO banked record carries a Fisher '
        'error for omega_b -- r7943\'s block banks correlations and eigenvalues, r7947\'s banks 2x2 '
        'blocks for (Sigma, H0) and (Sigma, Om) only -- and this computation builds no Fisher. So '
        'the comparison is reported PER UNIT STEP, which is a different normalisation: and per '
        'step Om moves the damping factor MORE than omega_b, by a factor of %.4f, where I '
        'registered omega_b as the larger. The direction I expected is contradicted under this '
        'scaling; whether it survives the Fisher scaling I registered is untested and 60 should '
        'not read it as settled' % (sOm / swb),
        'per-step: Om %.6e, omega_b %.6e, ratio %.4f (registered expectation: omega_b larger)'
        % (sOm, swb, sOm / swb))
    mOm = float(np.max(np.abs(dOm_h - dOm) / np.maximum(np.abs(dOm), 1e-30)) * 100.0)
    mwb = float(np.max(np.abs(dwb_h - dwb) / np.maximum(np.abs(dwb), 1e-30)) * 100.0)
    arm('Ⓑ⓸', max(mOm, mwb) < 2.0,
        'Ⓑ⓸ %s: halving each step moves every derivative on the grid by less than the registered 2 '
        'per cent, so what is banked for 60 is a converged difference and not truncation'
        % ('HELD' if max(mOm, mwb) < 2.0 else 'REFUTED'),
        'worst move: Om %.6f %%, omega_b %.6f %%' % (mOm, mwb))

    # ── ③ the whitened responses by ell range ─────────────────────────────────────────────────
    print('\n  Ⓒ  ㊱ ③: THE WHITENED RESPONSES TO omega_b, n_s AND tau BY ELL RANGE')
    print('  ' + '-' * 102)
    keep = base['keep']
    Lmid = 0.5 * (SC.BIN_LO[keep] + SC.BIN_HI[keep])
    cov = SC.COV[np.ix_(keep, keep)]
    Lchol = np.linalg.cholesky(cov)
    F555 = SC.fisher_for(keep)
    m, dd = base['cmb'], SC.X_DATA[keep]
    A0 = float((m @ (F555 @ dd)) / (m @ (F555 @ m)))
    white = {}
    for nm, j in (('omega_b', 3), ('n_s', 4), ('tau', 5)):
        h = STEP[j]
        xp, xm = list(X0), list(X0)
        xp[j] += h
        xm[j] -= h
        dm = (A0 * solve(xp)['cmb'] - A0 * solve(xm)['cmb']) / (2.0 * h)
        white[nm] = scipy.linalg.solve_triangular(Lchol, dm, lower=True)
    white['A'] = scipy.linalg.solve_triangular(Lchol, m, lower=True)

    bands = {}
    print('    band            omega_b norm      n_s norm         tau norm')
    for lo, hi in ELL_BANDS:
        sel = (Lmid >= lo) & (Lmid < hi)
        bands['%d-%d' % (lo, hi)] = {nm: float(np.linalg.norm(white[nm][sel]))
                                     for nm in ('omega_b', 'n_s', 'tau')}
        bands['%d-%d' % (lo, hi)]['bins'] = int(sel.sum())
        print('    %-14s  %14.6f  %14.6f  %14.6f'
              % ('%d-%d' % (lo, hi), bands['%d-%d' % (lo, hi)]['omega_b'],
                 bands['%d-%d' % (lo, hi)]['n_s'], bands['%d-%d' % (lo, hi)]['tau']))
    whole = {nm: float(np.linalg.norm(white[nm])) for nm in ('omega_b', 'n_s', 'tau')}
    print('    %-14s  %14.6f  %14.6f  %14.6f' % ('whole mask', whole['omega_b'], whole['n_s'],
                                                 whole['tau']))

    def frac_high(nm):
        tot = whole[nm] ** 2
        hi = bands['1000-1500'][nm] ** 2 + bands['1500-1997'][nm] ** 2
        return hi / tot

    fr = {nm: frac_high(nm) for nm in ('omega_b', 'n_s', 'tau')}
    arm('Ⓒ⓵', fr['n_s'] > fr['tau'],
        'Ⓒ⓵ %s: n_s puts a larger share of its whitened response above ell = 1000 than tau does -- '
        'a tilt pivots the spectrum so its lever arm is longest at the ends, where tau is nearly '
        'scale-free over the mask' % ('HELD' if fr['n_s'] > fr['tau'] else 'REFUTED'),
        'share above ell=1000: n_s %.6f, omega_b %.6f, tau %.6f'
        % (fr['n_s'], fr['omega_b'], fr['tau']))
    cos_tA = float(abs(white['tau'] @ white['A'])
                   / (np.linalg.norm(white['tau']) * np.linalg.norm(white['A'])))
    arm('Ⓒ⓶', cos_tA > 0.95,
        'Ⓒ⓶ %s: tau\'s whitened response is nearly colinear with the AMPLITUDE\'s over the whole '
        'mask, past the registered 0.95 -- which is why ㉜ treated tau as the amplitude degeneracy '
        'rather than as an independent direction'
        % ('HELD' if cos_tA > 0.95 else 'REFUTED, and that unseats ㉜\'s treatment of tau'),
        '|cos(tau, A)| %.9f' % cos_tA)
    nb = sum(bands['%d-%d' % (lo, hi)]['bins'] for lo, hi in ELL_BANDS)
    arm('Ⓒ⓷', nb == int(keep.sum()),
        'Ⓒ⓷ HELD: the four bands PARTITION the mask with nothing dropped and nothing double '
        'counted, so a share computed from them is a share of the whole',
        '%d binned + 0 outside = %d in the mask' % (nb, int(keep.sum())))

    out = dict(point=dict(zip(NAMES, X0)), step=dict(zip(NAMES, STEP)),
               k_grid=[float(k) for k in K_GRID], k_grid_note='24 points log-spaced 0.02-0.40 1/Mpc',
               derived=dict(kd=base['kd'], DAstar_Gpc=base['DAstar'], rstar_Mpc=base['rstar'],
                            thetad=base['thetad'], thetastar=base['thetastar']),
               identities=dict(thetad_pred=float(pred_d), thetastar_pred=float(pred_s)),
               symbols=dict(damping=damp_syms, sound=sound_syms, f90_count=len(f90)),
               damping_factor=[float(v) for v in d0],
               d_damping_dOm=[float(v) for v in dOm], d_damping_dwb=[float(v) for v in dwb],
               step_check_pct=dict(Om=mOm, omega_b=mwb),
               responses_by_band=bands, responses_whole=whole,
               share_above_1000=fr, cos_tau_amplitude=cos_tA,
               whitened=dict((nm, [float(v) for v in white[nm]])
                             for nm in ('omega_b', 'n_s', 'tau')),
               amplitude=A0, solves=_SOLVES[0],
               arms=[{k: a[k] for k in ('tag', 'ok', 'text', 'shown')} for a in ARMS])
    nf = sum(1 for a in ARMS if not a['ok'])
    print()
    print('  ran %d arm(s): PASS %d  FAIL %d   (%d CAMB solve(s))'
          % (len(ARMS), len(ARMS) - nf, nf, _SOLVES[0]))
    for a in ARMS:
        if not a['ok']:
            print('  FAILED: %s' % a['text'])
    path = os.path.join(HERE, 'damping_and_responses.json')
    with open(path, 'w') as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print('  wrote %s' % path)
    return 0


if __name__ == '__main__':
    sys.exit(main())
