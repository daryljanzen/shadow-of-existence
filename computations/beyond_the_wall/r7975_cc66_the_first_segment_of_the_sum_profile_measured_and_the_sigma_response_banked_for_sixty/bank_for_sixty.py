#!/usr/bin/env python3
"""r7975 (cc66) item 2 -- THE Sigma = 0 BANK NODE 60 ASKED FOR, BY SPECTRUM AND BY ELL BLOCK.

Order `r7975` ㊺ ②: *bank for `60`: your `Sigma = 0` best-fit CMB spectra on the instrument's
555-bin mask, your whitened residual against the data there, and your compensator-projected `Sigma`
response, all by spectrum (TT, TE, EE) and ell block.  `60` projects the two codes' spectrum
difference onto that direction in `r7976` ③.*

** THE POINT IS THIS SEAT'S OWN `Sigma = 0` FREE-NODE BEST FIT, read from `r7939`'s record ** and
not re-minimised here: re-fitting it would hand `60` a different point from the one every other
figure of mine sits on.

THE OBJECTS, each named so `60` can tell which is which:
  `model`      the binned lensed spectra at that point, at the profiled amplitude `A`
  `residual`   `data - A*model` on the mask, and its WHITENED form `W @ residual`
  `sigma_raw`  `d(A*model)/dSigma`, the amplitude-matched central difference at `h = 0.01`
  `sigma_perp` that response with the span of the four compensators' responses projected OUT --
               the direction that carries the CMB's information on `Sigma`, which is what `60` wants
               to project the two codes' spectrum difference onto

⛭ THE WHITENING IS THE SCORER'S OWN Cholesky factor, and the record PROVES it is by reproducing
`chi2_cmb` from the whitened residual alone.  A bank whose whitening were a per-bin error would look
the same in shape and be a different object.

    python3 bank_for_sixty.py
"""
import glob
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
OUT = os.path.join(HERE, 'bank_for_sixty.json')
NPZ = os.path.join(HERE, 'bank_for_sixty.npz')
R39 = glob.glob(os.path.join(BW, 'r7939_cc66_*'))[0]

sys.path.insert(0, glob.glob(os.path.join(BW, 'r7946_60_*'))[0])
import compensators as CP                                                      # noqa: E402
SC, REFD = CP.SC, CP.R

H_SIGMA = 0.01
STEP = dict(H0=2.0, OM=0.015, WB=0.0008, NS=0.02)
COMP = ('H0', 'OM', 'WB', 'NS')
BLOCKS = (('the low multipoles', 0.0, 400.0), ('the acoustic peaks', 400.0, 1500.0),
          ('the damping tail', 1500.0, 1e9))
_FAILS, _RAN, _SOLVES = [], [], [0]


def g(label, ok, extra=''):
    _RAN.append(label)
    if not ok:
        _FAILS.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  -- ' + extra) if extra else ''),
          flush=True)


def binned_at(sum_ev, h0, om, wb, ns, tau):
    cl = REFD.spectra(sum_ev, h0, om, wb, ns, tau)[0]
    _SOLVES[0] += 1
    ls = np.arange(cl.shape[0], dtype=float)
    return np.asarray(SC.bin_three(ls, cl[:, 0], cl[:, 3], cl[:, 1]), float)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    p0 = json.load(io.open(os.path.join(R39, 'channel_test.json'),
                           encoding='utf-8'))['rows']['free']['points']['0.000']
    P = dict(H0=float(p0['H0']), OM=float(p0['Om']), WB=float(p0['ombh2']),
             NS=float(p0['ns']), TAU=float(p0['tau']))
    print('\n  the point (this seat`s Sigma = 0 free-node best fit, read from r7939):')
    print('    ' + ',  '.join('%s %.9f' % (k, P[k]) for k in ('H0', 'OM', 'WB', 'NS', 'TAU')))

    base = binned_at(0.0, P['H0'], P['OM'], P['WB'], P['NS'], P['TAU'])
    keep = (np.isfinite(base) & np.isin(SC.BLOCK, [0, 1, 2])
            & (SC.BIN_LO >= REFD.LO) & (SC.BIN_HI <= REFD.HI))
    F = SC.fisher_for(keep)
    W = np.asarray(CP.whiten(F), float)
    data = np.asarray(SC.X_DATA, float)[keep]
    m = base[keep]
    Fm = F @ m
    A = float((m @ (F @ data)) / (m @ Fm))
    resid = data - A * m
    wres = W @ resid
    chi2_from_bank = float(wres @ wres)
    chi2_scorer = float(resid @ (F @ resid))
    lo = np.asarray(SC.BIN_LO, float)[keep]
    blk = np.concatenate([np.zeros(SC.NTT, int), np.ones(SC.NTE, int),
                          2 * np.ones(SC.NEE, int)])[keep]
    print('\n  Ⓦ  THE MASK AND THE WHITENING')
    print('  ' + '-' * 102)
    print('    %d bin(s) kept; TT/TE/EE %s; profiled amplitude %.9f'
          % (keep.sum(), '/'.join(str(int((blk == b).sum())) for b in (0, 1, 2)), A))
    print('    chi2 from the whitened residual %.9f against the quadratic form %.9f'
          % (chi2_from_bank, chi2_scorer))

    print('\n  Ⓢ  THE Sigma RESPONSE AND THE FOUR COMPENSATORS (amplitude-matched)')
    print('  ' + '-' * 102)

    def amp_of(v):
        vv = v[keep]
        return float((vv @ (F @ data)) / (vv @ (F @ vv)))

    def response(par, h):
        q = dict(P)
        if par == 'SUM':
            hi = binned_at(0.0 + h, P['H0'], P['OM'], P['WB'], P['NS'], P['TAU'])
            lo_ = binned_at(max(0.0 - h, 0.0), P['H0'], P['OM'], P['WB'], P['NS'], P['TAU'])
            #: ⛔ Sigma cannot go below zero, so the Sigma arm is ONE-SIDED and says so
            return (amp_of(hi) * hi - A * base) / h, 'one-sided'
        q[par] = P[par] + h
        hi = binned_at(0.0, q['H0'], q['OM'], q['WB'], q['NS'], q['TAU'])
        q[par] = P[par] - h
        lo_ = binned_at(0.0, q['H0'], q['OM'], q['WB'], q['NS'], q['TAU'])
        return (amp_of(hi) * hi - amp_of(lo_) * lo_) / (2.0 * h), 'central'

    sig, sig_form = response('SUM', H_SIGMA)
    comps = {}
    for c in COMP:
        comps[c], _ = response(c, STEP[c])
    print('    the Sigma arm is %s at h = %.3f, because Sigma cannot go below zero' % (sig_form,
                                                                                       H_SIGMA))
    print('    CAMB solves: %d' % _SOLVES[0])

    u_sig = W @ sig[keep]
    B = np.column_stack([W @ comps[c][keep] for c in COMP])
    coef, *_ = np.linalg.lstsq(B, u_sig, rcond=None)
    u_perp = u_sig - B @ coef

    rec = dict(revision='r7975', node='cc66', item=2, point=P, h_sigma=H_SIGMA,
               sigma_arm=sig_form, steps=dict(STEP), bins=int(keep.sum()),
               per_spectrum_bins={n: int((blk == b).sum())
                                  for b, n in enumerate(('TT', 'TE', 'EE'))},
               amplitude=A, chi2_from_whitened_residual=chi2_from_bank,
               chi2_quadratic_form=chi2_scorer,
               coefficients={c: float(coef[i]) for i, c in enumerate(COMP)},
               norms=dict(sigma_raw=float(np.linalg.norm(u_sig)),
                          sigma_perp=float(np.linalg.norm(u_perp))))

    print('\n  Ⓑ  WHAT IS BANKED, BY SPECTRUM AND BY ELL BLOCK')
    print('  ' + '-' * 102)
    print('    %-20s %-6s %6s %14s %14s %14s'
          % ('block', 'spec', 'bins', 'whitened res', 'sigma_raw', 'sigma_perp'))
    rows = {}
    for nm, l0, l1 in BLOCKS:
        for b, sp in enumerate(('TT', 'TE', 'EE')):
            sel = (blk == b) & (lo >= l0) & (lo < l1)
            if not sel.any():
                continue
            key = '%s|%s' % (nm, sp)
            rows[key] = dict(bins=int(sel.sum()),
                             whitened_residual=float(np.linalg.norm(wres[sel])),
                             sigma_raw=float(np.linalg.norm(u_sig[sel])),
                             sigma_perp=float(np.linalg.norm(u_perp[sel])),
                             ell_lo=float(lo[sel].min()), ell_hi=float(lo[sel].max()))
            print('    %-20s %-6s %6d %14.6e %14.6e %14.6e'
                  % (nm, sp, sel.sum(), rows[key]['whitened_residual'], rows[key]['sigma_raw'],
                     rows[key]['sigma_perp']))
    rec['rows'] = rows

    print('\n  Ⓥ  THE REGISTERED READS')
    print('  ' + '-' * 102)
    rel = abs(chi2_from_bank / chi2_scorer - 1.0)
    g('Ⓑ⓵ the bank is on the instrument`s own mask and reproduces its own chi-squared: five hundred '
      'and fifty-five bins, one hundred and eighty-five per spectrum, and the whitened residual`s '
      'own norm-squared reproduces the quadratic form to better than one part in a million',
      int(keep.sum()) == 555
      and all(int((blk == b).sum()) == 185 for b in (0, 1, 2)) and rel < 1e-6,
      '%d bins, %s per spectrum; chi2 %.9f against %.9f -- %.3e relative'
      % (keep.sum(), '/'.join(str(int((blk == b).sum())) for b in (0, 1, 2)),
         chi2_from_bank, chi2_scorer, rel))

    smaller = {sp: all(rows[k]['sigma_perp'] < rows[k]['sigma_raw']
                       for k in rows if k.endswith('|' + sp)) for sp in ('TT', 'TE', 'EE')}
    positive = all(rows[k]['sigma_perp'] > 0 for k in rows)
    g('Ⓑ⓶ the compensator-projected response is the RESIDUAL direction and not the raw one: its '
      'norm is strictly below the unprojected response`s on every spectrum block, and strictly '
      'above zero on each', all(smaller.values()) and positive,
      'per spectrum ' + ', '.join('%s %s' % (sp, 'yes' if smaller[sp] else 'NO')
                                  for sp in ('TT', 'TE', 'EE')))

    # ---- THE CORRECTION TO Ⓑ⓶, MEASURED AND NOT REGISTERED --------------------------------------
    #: ⛔ Ⓑ⓶ AS REGISTERED WAS MATHEMATICALLY NAIVE AND IS REFUTED BY ITS OWN SUBJECT.  A projection
    #: shrinks the WHOLE vector; it does not shrink every sub-block, because removing the span's
    #: component can leave MORE on a block where the compensator combination had been cancelling
    #: part of the response.  What is actually guaranteed is the global norm and the orthogonality,
    #: and both are measured here rather than assumed -- so the refutation is mine and the
    #: instrument is sound.
    gl_raw, gl_perp = float(np.linalg.norm(u_sig)), float(np.linalg.norm(u_perp))
    per_spec = {}
    for b, sp in enumerate(('TT', 'TE', 'EE')):
        sel = blk == b
        rr, pp = float(np.linalg.norm(u_sig[sel])), float(np.linalg.norm(u_perp[sel]))
        per_spec[sp] = dict(raw=rr, perp=pp, ratio=pp / rr)
    orth = {c: float(u_perp @ B[:, i] / (np.linalg.norm(u_perp) * np.linalg.norm(B[:, i])))
            for i, c in enumerate(COMP)}
    rec['correction_not_registered'] = dict(
        global_raw=gl_raw, global_perp=gl_perp, global_ratio=gl_perp / gl_raw,
        per_spectrum=per_spec, orthogonality_cosines=orth,
        why=('a projection shrinks the whole vector, not each block; TE rises because the '
             'compensators were cancelling part of Sigma there'))
    print('\n  Ⓧ  THE CORRECTION TO `Ⓑ⓶` -- NOT REGISTERED, measured after the refutation')
    print('  ' + '-' * 102)
    print('    GLOBAL   raw %.6f -> projected %.6f   ratio %.6f   (a projection must shrink THIS)'
          % (gl_raw, gl_perp, gl_perp / gl_raw))
    for sp in ('TT', 'TE', 'EE'):
        print('    %-8s raw %.6f -> projected %.6f   ratio %.6f%s'
              % (sp, per_spec[sp]['raw'], per_spec[sp]['perp'], per_spec[sp]['ratio'],
                 '   <- RISES' if per_spec[sp]['ratio'] > 1.0 else ''))
    print('    the projected response is orthogonal to every compensator to %.1e or better, so the '
          'projection is right and the registered READ was wrong'
          % max(abs(v) for v in orth.values()))
    print('    ⇒ FOR `60`: the compensators absorb most of `Sigma` in EE (%.3f of its norm left) '
          'and least in TE, where the projection leaves MORE than it found (%.3f) -- so `Sigma``s '
          'surviving information is relatively concentrated in TE, and TE is where the compensator '
          'fit was pushing WITH `Sigma` rather than against it'
          % (per_spec['EE']['ratio'], per_spec['TE']['ratio']))

    np.savez_compressed(NPZ, bin_lo=lo, bin_hi=np.asarray(SC.BIN_HI, float)[keep], block=blk,
                        data=data, model=A * m, residual=resid, whitened_residual=wres,
                        sigma_raw=u_sig, sigma_perp=u_perp,
                        comp_H0=B[:, 0], comp_OM=B[:, 1], comp_WB=B[:, 2], comp_NS=B[:, 3])
    rec['npz'] = os.path.basename(NPZ)
    rec['arms_run'] = len(_RAN)
    rec['arms_failed'] = list(_FAILS)
    rec['camb_solves'] = _SOLVES[0]
    rec['seconds'] = round(time.time() - t0, 1)
    with open(OUT, 'w') as fh:
        json.dump(rec, fh, indent=1, sort_keys=True)
    print('\n  %d read(s), %d failed; %d solve(s) in %.1f s' % (len(_RAN), len(_FAILS),
                                                                _SOLVES[0], rec['seconds']))
    print('  written: %s and %s' % (os.path.basename(OUT), os.path.basename(NPZ)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
