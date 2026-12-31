# -*- coding: utf-8 -*-
r"""r8026 (60) ① -- WHERE THE TWO CODES' SUM RESPONSES PART, AND WHICH DIRECTION THE PART IMITATES.

`r8025` (69) ①: *"At the `lcdm` centre, form the instrument's and CAMB's sum responses (the spectrum
at each banked sum node minus the spectrum at Σ = 0, same arm), and their difference per bin,
whitened by the data errors, for TT, TE and EE separately and for the lensing bandpowers.  Say which
features carry the difference (peak heights, the damping tail, the peak smoothing by lensing, the
early ISW rise), and how much of the 56.5 meV each carries."*

** NO SOLVE IS NEEDED FOR THE RESPONSES THEMSELVES. **  cc66's `_d66_lcdm/*.json` already carry
`amp_inst`, `m_inst`, `amp_camb`, `m_camb`, `bp_inst` and `bp_camb` at every node of the base
ladder, so the two sum responses and their difference are a subtraction, not a re-solve.  Only the
lensing-smoothing template below costs CAMB anything, and it costs ONE call.

** THE IDENTITY THAT MAKES THE DIFFERENCE THE SAME OBJECT THE READER SEES. **  With
`A_i m_inst - A_c m_camb = δ` at each node and the stencil built wholly at Σ = 0
(`delta_lcdm.json`: every direction point carries `sum = 0.0000`),

    R_inst(Σ) - R_camb(Σ)  =  δ(Σ) - δ(0)  =  base_c(Σ) - base_c(0)  =:  Δ(Σ)

⇒ *so "the difference of the sum responses" and "δ's dependence on Σ" are ONE vector, and `_feat.py`
masks exactly this vector.  The two items are not two measurements of two things.*

** WHAT THE LADDER DOES NOT CONTAIN, AND WHOSE DOING IT IS. **  The 555 kept bins run
`ℓ = 104` to `ℓ = 1988`, so **the early ISW rise cannot carry any share of the difference: the
reader never looks there.**  The cut is NOT the likelihood's -- `score_ttteee` carries all 613 bins
from `ℓ = 30`, 42 of them with `ℓ_hi < 100`.  It is the EMULATOR BANK's own ladder, `100` to `1996`
in 238 points, which `model3.py:272` turns into the mask by dropping every bin whose rows are not
finite.  Which object a cut belongs to has to be established before it is described, so the check
below prints both counts rather than naming one of them.

    python3 _where.py
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R02 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
LEG = os.path.join(R02, '_legs', 'repaired')
os.environ.setdefault('POL_DIR', os.path.join(LEG, 'pol_full'))
os.environ.setdefault('PPGRID', os.path.join(LEG, 'pp_full'))
R23 = glob.glob(os.path.join(BW, 'r8023_cc66_*'))[0]
sys.path.insert(0, R23)

import _limit as LM                                                          # noqa: E402
import _live as LV                                                           # noqa: E402
import model3 as M3                                                          # noqa: E402
import score_ttteee as SC                                                    # noqa: E402

OK, F, SIG = LM._OK, LM._F, LM._SIG
LMID = 0.5 * (SC.BIN_LO[OK] + SC.BIN_HI[OK])
BLK = SC.BLOCK[OK]
NAME = {0: 'TT', 1: 'TE', 2: 'EE'}
D66 = os.path.join(R23, '_d66_lcdm')
TAGS = (('S000', 0.00), ('S006', 0.06), ('S015', 0.15),
        ('S030', 0.30), ('S045', 0.45), ('S060', 0.60))
#: the bands, cut on what the ladder actually holds
BANDS = (('peaks 104-800', (LMID >= 100.0) & (LMID < 800.0)),
         ('tail 800-1988', LMID >= 800.0))


def rec(tag):
    return json.load(io.open(os.path.join(D66, '%s.json' % tag), encoding='utf-8'))


def nF(v):
    return float(np.sqrt(abs(v @ F @ v)))


def cosF(a, b):
    return float((a @ F @ b) / max(nF(a) * nF(b), 1e-300))


def main():
    out = {}
    R = dict((t, rec(t)) for t, _ in TAGS)
    z = R['S000']
    Mi0 = z['amp_inst'] * np.asarray(z['m_inst'], float)
    Mc0 = z['amp_camb'] * np.asarray(z['m_camb'], float)
    bi0 = np.asarray(z['bp_inst'], float)
    bc0 = np.asarray(z['bp_camb'], float)

    print('kept bins %d of %d  (TT %d, TE %d, EE %d);  ell %d to %d'
          % (OK.sum(), SC.NBIN, (BLK == 0).sum(), (BLK == 1).sum(), (BLK == 2).sum(),
             SC.BIN_LO[OK].min(), SC.BIN_HI[OK].max()))
    print('  the likelihood itself carries %d bin(s) with ell_hi < 100, from ell = %d: the cut is '
          'the BANK`s' % (int((SC.BIN_HI < 100).sum()), SC.BIN_LO.min()))
    print('  the bank`s own ladder: %d point(s), ell %.0f to %.0f (model3.py:272 drops the rest)'
          % (LV._LADDER.size, LV._LADDER.min(), LV._LADDER.max()))

    print('\n== (a) the two sum responses and their difference, whitened by the data errors ==')
    print('  %-6s %-4s %9s %9s %9s %9s %9s' %
          ('Sigma', 'blk', 'rms Rin', 'rms Rcm', 'rms Dd', 'max|Dd|', 'chi2 diag'))
    rows = []
    for t, s in TAGS[1:]:
        r = R[t]
        Ri = r['amp_inst'] * np.asarray(r['m_inst'], float) - Mi0
        Rc = r['amp_camb'] * np.asarray(r['m_camb'], float) - Mc0
        Dd = Ri - Rc
        row = dict(sum=s, nRi=nF(Ri), nRc=nF(Rc), nDd=nF(Dd))
        for b in (0, 1, 2):
            m = BLK == b
            print('  %-6.2f %-4s %9.4f %9.4f %9.4f %9.4f %9.4f'
                  % (s, NAME[b], np.sqrt(np.mean((Ri[m] / SIG[m]) ** 2)),
                     np.sqrt(np.mean((Rc[m] / SIG[m]) ** 2)),
                     np.sqrt(np.mean((Dd[m] / SIG[m]) ** 2)),
                     np.max(np.abs(Dd[m] / SIG[m])), np.sum((Dd[m] / SIG[m]) ** 2)))
            row['rms_Dd_%s' % NAME[b]] = float(np.sqrt(np.mean((Dd[m] / SIG[m]) ** 2)))
            row['max_Dd_%s' % NAME[b]] = float(np.max(np.abs(Dd[m] / SIG[m])))
        dl = (np.asarray(r['bp_inst'], float) - bi0) - (np.asarray(r['bp_camb'], float) - bc0)
        row['lens_rel'] = float(np.sqrt(np.mean(dl ** 2))
                                / max(np.sqrt(np.mean((np.asarray(r['bp_camb'], float)
                                                       - bc0) ** 2)), 1e-300))
        print('  %-6.2f %-4s the nine lensing bandpowers: |Dd| is %6.2f per cent of CAMB`s own '
              'bandpower response' % (s, 'PP', 100.0 * row['lens_rel']))
        rows.append(row)
    out['responses'] = rows

    print('\n== (b) the SAME difference in the metric the limit reads it in ==')
    print('  (Delta is the construction`s own base spline, so this is exact at every Sigma)')
    con = LM.Construction('lcdm')
    base0 = np.asarray(con.base_c(0.0), float)
    print('  %-7s %9s %9s %9s | %9s %9s' %
          ('Sigma', '|Delta|F', '|Rcamb|F', 'ratio', 'peaks', 'tail'))
    bands = []
    for s in (0.03, 0.06, 0.10, 0.15, 0.20, 0.30, 0.45, 0.60):
        d = np.asarray(con.base_c(float(s)), float) - base0
        tot = float(d @ F @ d)
        sh = [100.0 * float((d * m) @ F @ d) / tot for _, m in BANDS]
        key = {0.06: 'S006', 0.15: 'S015', 0.30: 'S030', 0.45: 'S045', 0.60: 'S060'}.get(s)
        nRc = (nF(R[key]['amp_camb'] * np.asarray(R[key]['m_camb'], float) - Mc0)
               if key else float('nan'))
        bands.append(dict(sum=s, nDelta=nF(d), nRcamb=nRc, peaks=sh[0], tail=sh[1]))
        print('  %-7.3f %9.4f %9s %9s | %8.1f%% %8.1f%%'
              % (s, nF(d), ('%9.4f' % nRc) if key else '       --',
                 ('%9.4f' % (nF(d) / nRc)) if key else '       --', sh[0], sh[1]))
    out['bands'] = bands

    print('\n== (c) which profiled direction Delta imitates -- CAMB`s own legs, F metric ==')
    leg = {}
    for k in LM.KEYS4:
        p = rec('%sp' % k)
        m = rec('%sm' % k)
        leg[k] = 0.5 * (p['amp_camb'] * np.asarray(p['m_camb'], float)
                        - m['amp_camb'] * np.asarray(m['m_camb'], float))
    leg['amp'] = Mc0.copy()
    print('  %-7s %8s %8s %8s %8s %8s %10s' %
          ('Sigma', 'H0', 'OM', 'WB', 'NS', 'amp', 'cos(Rcamb)'))
    cosr = []
    for s in (0.03, 0.06, 0.10, 0.15, 0.30, 0.60):
        d = np.asarray(con.base_c(float(s)), float) - base0
        key = {0.06: 'S006', 0.15: 'S015', 0.30: 'S030', 0.60: 'S060'}.get(s)
        c = dict((k, cosF(d, leg[k])) for k in ('H0', 'OM', 'WB', 'NS', 'amp'))
        cr = (cosF(d, R[key]['amp_camb'] * np.asarray(R[key]['m_camb'], float) - Mc0)
              if key else float('nan'))
        c.update(sum=s, cos_Rcamb=cr)
        cosr.append(c)
        print('  %-7.3f ' % s + ' '.join('%8.4f' % c[k] for k in
                                         ('H0', 'OM', 'WB', 'NS', 'amp'))
              + ('%10.4f' % cr if key else '        --'))
    out['cosines'] = cosr

    print('\n== (d) the lensing-smoothing template, and Delta`s share along it (ONE CAMB call) ==')
    cen = dict(M3.ARMS['lcdm']['centre'])
    ls, tt, te, ee, raw, rd = LV.solve(cen['H0'], cen['OM'], cen['WB'], cen['NS'], LM.TAU0, 0.0)
    unl = LV.unlensed(cen['H0'], cen['OM'], cen['WB'], cen['NS'], LM.TAU0, 0.0) \
        if hasattr(LV, 'unlensed') else None
    if unl is None:
        import camb
        p = camb.CAMBparams()
        om_m = cen['OM'] * (cen['H0'] / 100.0) ** 2
        p.set_cosmology(H0=cen['H0'], ombh2=cen['WB'],
                        omch2=max(om_m - cen['WB'], 1e-4), mnu=0.0,
                        num_massive_neutrinos=3, neutrino_hierarchy='normal', tau=LM.TAU0)
        p.InitPower.set_params(As=2.1e-9, ns=cen['NS'])
        p.set_for_lmax(LV.LMAX, lens_potential_accuracy=LV.ACC)
        r = camb.get_results(p)
        cl_u = r.get_unlensed_total_cls(lmax=LV.LMAX, CMB_unit='muK')
        lad = LV._LADDER
        l0 = np.arange(cl_u.shape[0], dtype=float)
        u_tt = np.interp(lad, l0, cl_u[:, 0])
        u_ee = np.interp(lad, l0, cl_u[:, 1])
        u_te = np.interp(lad, l0, cl_u[:, 3])
    m_len = SC.bin_three(LV._LADDER, np.interp(LV._LADDER, ls, tt),
                         np.interp(LV._LADDER, ls, te), np.interp(LV._LADDER, ls, ee))[OK]
    m_unl = SC.bin_three(LV._LADDER, u_tt, u_te, u_ee)[OK]
    A = LM._amp(m_len, F, LM._DAT)
    T = A * (m_len - m_unl)                      # d(model)/dA_lens at A_lens = 1, the smoothing
    print('  |T|_F = %.4f   (the whole smoothing, as the reader would weigh it)' % nF(T))
    print('  %-7s %10s %12s %12s' % ('Sigma', 'cos(T)', '|proj on T|', 'share of |Delta|^2'))
    lens = []
    for s in (0.03, 0.06, 0.10, 0.15, 0.30, 0.60):
        d = np.asarray(con.base_c(float(s)), float) - base0
        c = cosF(d, T)
        lens.append(dict(sum=s, cos=c, share=100.0 * c * c))
        print('  %-7.3f %10.4f %12.4f %11.1f%%' % (s, c, abs(c) * nF(d), 100.0 * c * c))
    out['lensing_template'] = lens
    out['lensing_template_norm'] = nF(T)

    json.dump(out, io.open(os.path.join(HERE, 'where.json'), 'w', encoding='utf-8'),
              indent=1, sort_keys=True)
    print('\nwrote where.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
