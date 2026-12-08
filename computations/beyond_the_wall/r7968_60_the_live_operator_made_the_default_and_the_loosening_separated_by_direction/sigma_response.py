#!/usr/bin/env python3
"""r7968 (60) item ③ — Σ's OWN LENSED RESPONSE IN THE INSTRUMENT AGAINST THE REFERENCE'S.

Order `r7967` ③: whitened, on the tail and the peaks, the cosine and the norm ratio of
`d C_lensed / dΣ` in the instrument against CAMB's, with the live operator on.  `69`'s hypothesis to
test: *if the instrument's `Σ` response is weaker in norm where the reference's is strong, that is the
limit's looseness, located.*

** THE BLOCKS, THE WHITENINGS AND THE AMPLITUDE CONVENTION ARE `r7960`'s OWN **, built here by the
same code path so the comparison sits on the same objects the shares do: tail `ℓ 1500`+ and peaks
`ℓ 400`–`1500` on the TT block of the `555`-bin mask, each whitened by its own Cholesky factor, and
each point carried in the data's units by ITS OWN profiled amplitude -- which is the convention
`r7961` ruled and `r7966` `Ⓐ⓵` measured the alignment in.

⛭ THE BOUND: FOUR CAMB SOLVES, as registered.  The base at the node (which the blocks need anyway),
`Σ ∓ 0.01` for the central difference, and `Σ + 0.02` for a one-sided second estimate at twice the
step -- so the reading's stability in the step is measured rather than assumed.  ⌗ *The instrument
side costs nothing: both of its halves are banks and the operator is a spline over them.*

    python3 sigma_response.py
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
R46 = glob.glob(os.path.join(BW, 'r7946_60_*'))[0]
R56 = glob.glob(os.path.join(BW, 'r7956_60_*'))[0]
R58 = glob.glob(os.path.join(BW, 'r7958_60_*'))[0]
R23C = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
OUT = os.path.join(HERE, 'sigma_response.json')

sys.path.insert(0, R46)
sys.path.insert(0, R58)
import compensators as CP                                                      # noqa: E402

M3, SC, REF = CP.M3, CP.SC, CP.R
sys.path.insert(0, R23C)
import ref555_deg as REFD                                                      # noqa: E402

RANGES = (('the damping tail', 1500.0, 1e9), ('the acoustic peaks', 400.0, 1500.0))
H_SIGMA = 0.01
H_WIDE = 0.02
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def camb_lensed(mnu, h0, om, wb, ns, tau):
    """ONE CAMB solve, the lensed scalar spectrum -- `r7960`'s own `camb_both`, lensed half only"""
    import camb
    om_m = float(om) * (float(h0) / 100.0) ** 2
    p = REFD._params(mnu, h0, om_m, wb, ns, tau, 0.0)
    p = REFD._params(mnu, h0, om_m, wb, ns, tau, p.omnuh2)
    r = camb.get_results(p)
    cl = r.get_cmb_power_spectra(p, CMB_unit='muK', spectra=['lensed_scalar'])
    return cl['lensed_scalar']


def binned(c):
    ls = np.arange(c.shape[0], dtype=float)
    return np.asarray(SC.bin_three(ls, c[:, 0], c[:, 3], c[:, 1]), float)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    fp = json.load(io.open(os.path.join(R56, 'fixedpoint.json'), encoding='utf-8'))
    X = [float(v) for v in fp['x_fixed_of_record']]
    AT = float(fp['fixed_node'])
    ph = fp['physical']['new']
    PT = dict(H0=float(ph['H0']), OM=float(ph['OM']), WB=float(ph['WB']), NS=float(ph['NS']),
              TAU=float(fp['physical']['tau_new']))
    rec = dict(revision='r7968', node=60, item=3, at=AT, point=dict(PT), x=X,
               h_sigma=H_SIGMA, h_wide=H_WIDE, livelens=bool(M3.LIVELENS),
               freeze=sorted(M3.LIVEFREEZE))
    print('\n  the point: %s   at Sigma = %.2f eV; LIVELENS %s, LIVEFREEZE %s'
          % (', '.join('%s %.6f' % (k, PT[k]) for k in ('H0', 'OM', 'WB', 'NS')), AT,
             M3.LIVELENS, sorted(M3.LIVEFREEZE) or 'nothing'))

    mod = M3.Model3('lcdm')

    # ── the blocks and whitenings, built as `r7960` built them ──────────────────────────────────
    print('\n  Ⓦ  THE TWO BLOCKS, EACH WHITENED BY ITS OWN CHOLESKY FACTOR')
    print('  ' + '-' * 102)
    cam0 = binned(camb_lensed(AT, PT['H0'], PT['OM'], PT['WB'], PT['NS'], PT['TAU']))
    keep = np.asarray(mod.ok, bool) & np.isfinite(cam0)
    lo = np.asarray(SC.BIN_LO, float)
    blk = np.concatenate([np.zeros(SC.NTT), np.ones(SC.NTE), 2 * np.ones(SC.NEE)])
    masks, Wm = {}, {}
    for nm, l0, l1 in RANGES:
        m = keep & (blk == 0) & (lo >= l0) & (lo < l1)
        masks[nm] = m
        Wm[nm] = np.asarray(CP.whiten(SC.fisher_for(m)), float)
        idx = np.where(m)[0]
        rec.setdefault('blocks', {})[nm] = dict(bins=int(m.sum()), ell_lo=float(lo[idx].min()),
                                                ell_hi=float(lo[idx].max()))
        print('    %-20s %4d bin(s), ell %6.0f to %6.0f'
              % (nm, m.sum(), lo[idx].min(), lo[idx].max()))
    F555 = SC.fisher_for(keep)
    DAT = np.asarray(SC.X_DATA, float)[keep]

    def amp_of(full):
        v = np.asarray(full, float)[keep]
        return float((v @ (F555 @ DAT)) / (v @ (F555 @ v)))

    #: ⌗ `Model3.binned` returns the MASKED vector and `binned()` above the full one, so the
    #: instrument's side is padded back to full length exactly as `r7960`'s `inst_full` does -- the
    #: blocks and the amplitude both index on the full axis.
    def inst_full(s_ev):
        full = np.full(len(lo), np.nan)
        full[np.asarray(mod.ok, bool)] = np.asarray(mod.binned(X[:4], s_ev), float)
        return full

    # ── the two response vectors, each in the data's units by its own profiled amplitude ────────
    print('\n  Ⓢ  `d C_lensed / dSigma` IN BOTH CODES, EACH AT ITS OWN PROFILED AMPLITUDE')
    print('  ' + '-' * 102)
    sums = {'-': AT - H_SIGMA, '0': AT, '+': AT + H_SIGMA, '++': AT + H_WIDE}
    camb_b, inst_b, amps_c, amps_i = {}, {}, {}, {}
    for tag, s in sums.items():
        camb_b[tag] = cam0 if tag == '0' else binned(
            camb_lensed(s, PT['H0'], PT['OM'], PT['WB'], PT['NS'], PT['TAU']))
        inst_b[tag] = inst_full(s)
        amps_c[tag] = amp_of(camb_b[tag])
        amps_i[tag] = amp_of(inst_b[tag])
    rec['camb_solves'] = len([t for t in sums if t != '0']) + 1
    rec['amplitudes'] = dict(camb={k: amps_c[k] for k in amps_c},
                             instrument={k: amps_i[k] for k in amps_i})
    print('    four CAMB solves: %s' % ', '.join('Sigma %.2f' % v for v in sorted(sums.values())))
    print('    the profiled amplitudes at the node: instrument %.6e, reference %.6e'
          % (amps_i['0'], amps_c['0']))

    def dvec(b, a, tag_hi, tag_lo, h):
        return (a[tag_hi] * b[tag_hi] - a[tag_lo] * b[tag_lo]) / (2.0 * h)

    def one_sided(b, a, tag_hi, tag_lo, h):
        return (a[tag_hi] * b[tag_hi] - a[tag_lo] * b[tag_lo]) / h

    est = {
        'central h=%.2f' % H_SIGMA: (dvec(inst_b, amps_i, '+', '-', H_SIGMA),
                                     dvec(camb_b, amps_c, '+', '-', H_SIGMA)),
        'one-sided h=%.2f' % H_WIDE: (one_sided(inst_b, amps_i, '++', '0', H_WIDE),
                                      one_sided(camb_b, amps_c, '++', '0', H_WIDE)),
    }
    rows = {}
    print('\n    %-22s %-20s %14s %14s %14s'
          % ('estimate', 'block', 'cosine', 'norm inst', 'norm ratio'))
    for lab, (di, dc) in est.items():
        for nm, _, _ in RANGES:
            m, W = masks[nm], Wm[nm]
            wi, wc = W @ np.asarray(di, float)[m], W @ np.asarray(dc, float)[m]
            ni, nc = float(np.linalg.norm(wi)), float(np.linalg.norm(wc))
            cos = float((wi @ wc) / (ni * nc)) if ni > 0 and nc > 0 else 0.0
            rows['%s|%s' % (lab, nm)] = dict(cos=cos, norm_instrument=ni, norm_reference=nc,
                                             norm_ratio=(ni / nc) if nc else None)
            print('    %-22s %-20s %+14.9f %14.6e %14.6f' % (lab, nm, cos, ni, ni / nc))
    rec['rows'] = rows

    cen = 'central h=%.2f' % H_SIGMA
    wid = 'one-sided h=%.2f' % H_WIDE
    tail, peak = RANGES[0][0], RANGES[1][0]

    # ── Ⓣ⓵ finite and nonzero ───────────────────────────────────────────────────────────────────
    g('Ⓣ⓵ both codes` `d C_lensed / dSigma` are finite and nonzero on both blocks, on `r7960`s own '
      'whitenings -- tail `%d` bins `ell %.0f`-`%.0f`, peaks `%d` bins `ell %.0f`-`%.0f`'
      % (rec['blocks'][tail]['bins'], rec['blocks'][tail]['ell_lo'], rec['blocks'][tail]['ell_hi'],
         rec['blocks'][peak]['bins'], rec['blocks'][peak]['ell_lo'],
         rec['blocks'][peak]['ell_hi']),
      all(np.isfinite(v['norm_instrument']) and np.isfinite(v['norm_reference'])
          and v['norm_instrument'] > 0 and v['norm_reference'] > 0 for v in rows.values()),
      'norms %s' % '; '.join('%s %.3e/%.3e' % (k.split('|')[1], v['norm_instrument'],
                                               v['norm_reference'])
                             for k, v in rows.items() if k.startswith(cen)))

    # ── Ⓣ⓶ the cosine ───────────────────────────────────────────────────────────────────────────
    cos_t, cos_p = rows['%s|%s' % (cen, tail)]['cos'], rows['%s|%s' % (cen, peak)]['cos']
    rec['T2_as_registered_holds'] = bool(cos_t > 0 and cos_p > 0)
    g('Ⓣ⓶ WEAK, and %s: the cosine between the two codes` `Sigma` lensed responses is `%+0.9f` on '
      'the tail and `%+0.9f` on the peaks.  ⌗ *I registered POSITIVE on both, on the ground that the '
      'operator is now built from the instrument`s own potential through the same kernel and `r7966` '
      '`Ⓐ⓵` measured the two codes` lensing parts at `+0.99`*'
      % ('HELD' if rec['T2_as_registered_holds'] else 'REFUTED', cos_t, cos_p),
      np.isfinite(cos_t) and np.isfinite(cos_p),
      'tail %+0.9f, peaks %+0.9f; the clause as registered reads %s'
      % (cos_t, cos_p, 'HELD' if rec['T2_as_registered_holds'] else 'REFUTED'))

    # ── Ⓣ⓷ the norm, which is 69's own hypothesis ───────────────────────────────────────────────
    rt = rows['%s|%s' % (cen, tail)]['norm_ratio']
    rp = rows['%s|%s' % (cen, peak)]['norm_ratio']
    rec['T3_as_registered_holds'] = bool(rt is not None and rt < 1.0)
    g('Ⓣ⓷ WEAK, and %s: the instrument`s whitened `Sigma` lensed response is `%.6f` of the '
      'reference`s on the tail and `%.6f` on the peaks.  ⇒ `r7967`s hypothesis -- that a weaker '
      '`Sigma` response where the reference`s is strong IS the looseness -- %s on the tail'
      % ('HELD' if rec['T3_as_registered_holds'] else 'REFUTED',
         rt if rt is not None else float('nan'), rp if rp is not None else float('nan'),
         'is SUPPORTED' if rec['T3_as_registered_holds'] else 'is NOT supported, because the '
         'instrument`s response is at least as large'),
      rt is not None and rp is not None,
      'tail %.6f, peaks %.6f; the clause as registered reads %s'
      % (rt, rp, 'HELD' if rec['T3_as_registered_holds'] else 'REFUTED'))

    # ── Ⓣ⓸ the step, so the reading is not an artefact of one difference ────────────────────────
    rtw = rows['%s|%s' % (wid, tail)]['norm_ratio']
    cosw = rows['%s|%s' % (wid, tail)]['cos']
    rec['step_stability'] = dict(tail_ratio_central=rt, tail_ratio_wide=rtw,
                                 tail_cos_central=cos_t, tail_cos_wide=cosw,
                                 ratio_rel_move=abs(rtw / rt - 1.0) if rt else None)
    g('Ⓣ⓸ ⌗ AND THE READING IS NOT AN ARTEFACT OF ONE DIFFERENCE: at twice the step, one-sided, '
      'the tail ratio is `%.6f` against `%.6f` -- `%.4f` relative -- and the cosine `%+0.9f` '
      'against `%+0.9f`.  A reading that moved by order one between the two would not be a '
      'measurement of anything' % (rtw, rt, abs(rtw / rt - 1.0) if rt else float('nan'), cosw,
                                   cos_t),
      rt is not None and rtw is not None and abs(rtw / rt - 1.0) < 0.25,
      'ratio %.6f -> %.6f (%.4f relative); cosine %+0.9f -> %+0.9f'
      % (rt, rtw, abs(rtw / rt - 1.0) if rt else float('nan'), cos_t, cosw))

    rec['ran'], rec['failed'] = list(RAN), list(FAILS)
    rec['seconds'] = round(time.time() - t0, 1)
    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d check(s), %d failed   [%.1f s] -> %s'
          % (len(RAN), len(FAILS), time.time() - t0, os.path.basename(OUT)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
