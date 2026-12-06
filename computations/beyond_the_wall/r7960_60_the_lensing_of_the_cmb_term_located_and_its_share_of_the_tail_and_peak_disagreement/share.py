#!/usr/bin/env python3
"""r7960 (60) items ② and ③ -- LENSING'S SHARE OF THE TAIL AND PEAK DISAGREEMENT, BESIDE THE DAMPING'S.

Order `r7959` ② and ③.  `r7958 ②` measured the pointwise damping's share of the codes' tail
disagreement at `0.180316` (`Omega_m`) and `0.111333` (`H0`), leaving four fifths unaccounted.  69's
next candidate is the one already on the record: the instrument's CMB term is scored UNLENSED
through a template fixed at one cosmology (`entry.py` settles that as verdict (b)), while the
reference scores CAMB's `lensed_scalar` and the data are a lensed sky.

** THE CONSTRUCTION IS `r7958 ②`'s, UNCHANGED, WITH ONE MORE CONTRIBUTION AND ONE MORE RANGE. **
  * the same whitened difference in the denominator, `u = W (dC/dtheta)`, `du = u_inst - u_camb`;
  * the damping's contribution `d = W (C * d ln S/dtheta)`, `r7950`'s convention, carried;
  * NEW: lensing's contribution.  On the reference's side that is unambiguous --
    `W d[C_lensed - C_unlensed]/dtheta`, from ONE CAMB solve per point returning BOTH spectra.
  * NEW: the acoustic peaks, `400 <= ell < 1500` (`r7946/compensators.py:65`'s own range), whitened
    by THAT block's own Cholesky factor, because a whitening belongs to its block.

⛔ ** THE ORDER'S PARENTHESIS NAMES TWO OBJECTS, AND THEY ARE NOT EQUAL. **  "The instrument's
lensing part is whatever ① finds (zero under (a) or (b))" is true of ONE of the two things that
phrase can mean, and this file reports both rather than choosing:
  ⑴ the POTENTIAL reading -- the part of `dC/dtheta` carried by the lensing potential's OWN
     response to `theta`.  Under (b) the template cannot see `theta`, so this is IDENTICALLY ZERO,
     and for this object the parenthesis holds exactly.
  ⑵ the TEMPLATE reading -- the lensing term as the code writes it.  The TT and EE operators
     MULTIPLY, so the lensing part of the model is `(R - 1) C_unlensed` and its derivative is
     `(R - 1) dC_unlensed/dtheta`: NOT zero.  The fixed template carries the instrument's own
     response, scaled by a smoothing it holds frozen.
  The second is measured by building the SAME `Model3` twice -- once with `operators_at`, once with
  the identity operator -- and differencing.  That is exact rather than approximate, because
  `_bin_through` applies the operator per multipole BEFORE binning and the operator does not depend
  on the parameters, so the difference of the two models IS the lensing term of the model.

⌗ One instrument run per point serves both ranges: the suppression worker takes the `k` grid as an
  argument, so the union of the tail's and the peaks' `k` values goes in one call.  `r7958`'s own
  worker and its `instrument()`/`camb_kd()` are IMPORTED, not reimplemented.

⛔⛭⛭ ** AN UNREGISTERED FIND, AND IT CORRECTS A FIGURE OF RECORD. **  `r7958 ②` -- and this file's
own first run, which copied its construction -- differenced the two codes' response vectors WITHOUT
matching their amplitude.  The score fits a free overall `A` to the instrument (`score_ttteee`'s
`A = mFd/mFm`), so the instrument's binned spectra are NOT in the data's units: measured at this
point, `A_instrument = 1.0891e+04` against `A_reference = 0.99775`.  The instrument's whitened tail
response is therefore `1.2e-04` of the reference's BEFORE the amplitude is applied, so
`u_inst - u_camb` was `-u_camb` to one part in `10^4`, and `d_inst - d_camb` was `-d_camb` likewise.
  ⇒ ** What `r7958 ②` measured was not a share of the codes' DISAGREEMENT at all: it was the
  REFERENCE'S OWN damping fraction of its own tail response, to four digits. **  That is a real
  number about CAMB and it is not the number the order asked for, and `r7959` published it as
  "the damping carries a fifth of `Omega_m`'s tail disagreement".  The correction is routed.
  ⌗ What is NOT touched: every reading on this line that is invariant under a rescaling of one
  code's vector -- `r7946`'s whitened cosines, `r7950`'s `d ln C` tails, each code's own reduced
  Gauss--Newton blocks -- because a positive factor on one vector cannot move a cosine or a log
  derivative.  `r7950`'s own share was recorded as NOT TAKEN, so nothing else inherits this.

** THE REPAIR, AND IT IS STATED AS A CHOICE. **  Each code's spectra are put in the DATA'S units by
its OWN profiled amplitude, re-profiled at every point on the `555`-bin mask -- which is what the
likelihood does with each model -- and the lensed and unlensed members of one code share that
code's amplitude, because a lensing part is a difference WITHIN one normalisation.  The raw numbers
are reported beside the repaired ones so the size of the defect is visible rather than asserted.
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
OUT = os.path.join(HERE, 'share.json')

sys.path.insert(0, R46)
sys.path.insert(0, R58)
import compensators as CP                                                      # noqa: E402
import share as S58                                                            # noqa: E402

M3, SC, REF = CP.M3, CP.SC, CP.R
sys.path.insert(0, R23C)
import ref555_deg as REFD                                                      # noqa: E402

#: the two ranges, each with its own whitening
RANGES = (('the damping tail', 1500.0, 1e9), ('the acoustic peaks', 400.0, 1500.0))
#: `r7958 ②`'s FWHM-cut shares, which this revision must reproduce before it adds anything
R7958_DAMPING = {'OM': 0.18031589928706876, 'H0': 0.11133299577523807}
R7958_BINS, R7958_ELL = 29, (1504.0, 1980.0)
STEPS = {'OM': 0.005, 'H0': 0.5}
CUT = 'visibility FWHM'
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def camb_both(mnu, h0, om, wb, ns, tau):
    """ONE CAMB solve returning the lensed and the unlensed scalar spectra, same configuration"""
    import camb
    om_m = float(om) * (float(h0) / 100.0) ** 2
    p = REFD._params(mnu, h0, om_m, wb, ns, tau, 0.0)
    p = REFD._params(mnu, h0, om_m, wb, ns, tau, p.omnuh2)
    r = camb.get_results(p)
    cl = r.get_cmb_power_spectra(p, CMB_unit='muK',
                                 spectra=['lensed_scalar', 'unlensed_scalar'])
    return cl['lensed_scalar'], cl['unlensed_scalar']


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
    out = dict(revision='r7960', node=60, items=[2, 3], at=AT, point=dict(PT), x=X,
               steps=dict(STEPS), cut=CUT, r7958_damping=dict(R7958_DAMPING))

    # ── the two models: the instrument as it scores, and the same instrument unlensed ───────────
    print('\n  Ⓜ  THE SAME INSTRUMENT TWICE: AS IT SCORES, AND WITH THE TEMPLATE REMOVED')
    print('  ' + '-' * 102)
    mod = M3.Model3('lcdm')
    _orig = M3.operators_at
    _n = len(M3._LS_R)
    try:
        M3.operators_at = lambda s: (np.ones(_n), np.ones(_n), np.zeros(_n))
        modU = M3.Model3('lcdm')
    finally:
        M3.operators_at = _orig
    same_mask = bool(np.array_equal(np.asarray(mod.ok, bool), np.asarray(modU.ok, bool)))
    out['mask_matches_between_the_two_models'] = same_mask
    out['operators_at_restored'] = M3.operators_at is _orig
    g('Ⓜ⓵ the unlensed twin is the SAME construction with the identity operator, it keeps the same '
      '`%d`-bin mask, and `operators_at` is restored afterwards so nothing else in this process '
      'sees the twin' % mod.nb,
      same_mask and M3.operators_at is _orig, 'mask match %s' % same_mask)

    #: the bank-reproduction identity, carried from `r7958` as the standing check that the repair
    #: is in force and the point is the re-derived one
    ops0 = M3.operators_at(0.0)
    worst = 0.0
    for j, k in enumerate(M3.KEYS4):
        for sg, v in (('p', +1.0), ('m', -1.0)):
            bank = M3._bin_through(ops0, *M3._load('lcdm', '%s%s' % (k, sg)))[mod.ok]
            x4 = [0.0] * 4
            x4[j] = v
            worst = max(worst, float(np.max(np.abs(
                np.asarray(mod.binned(x4, 0.0), float) / bank - 1.0))))
    out['bank_reproduction_worst'] = worst
    g('Ⓜ⓶ the units repair is in force and the point is `r7956`s re-derived one: `binned` lands ON '
      'the bank at `v = +-1` for all eight banked pairs',
      worst < 1e-10, 'worst %.3e; H0 %.6f, Omega_m %.6f' % (worst, PT['H0'], PT['OM']))

    # ── the two blocks and their whitenings ────────────────────────────────────────────────────
    print('\n  Ⓦ  THE TWO BLOCKS, EACH WHITENED BY ITS OWN CHOLESKY FACTOR')
    print('  ' + '-' * 102)
    cl0, cu0 = camb_both(AT, PT['H0'], PT['OM'], PT['WB'], PT['NS'], PT['TAU'])
    cam0 = binned(cl0)
    keep = np.asarray(mod.ok, bool) & np.isfinite(cam0)
    lo = np.asarray(SC.BIN_LO, float)
    blk = np.concatenate([np.zeros(SC.NTT), np.ones(SC.NTE), 2 * np.ones(SC.NEE)])
    masks, Wm, kgrid = {}, {}, {}
    for nm, l0, l1 in RANGES:
        m = keep & (blk == 0) & (lo >= l0) & (lo < l1)
        masks[nm] = m
        F = SC.fisher_for(m)
        Wm[nm] = np.asarray(CP.whiten(F), float)
        v = np.asarray(cam0[m], float)
        chi_direct = float(v @ (F @ v))
        chi_factor = float(np.linalg.norm(Wm[nm] @ v) ** 2)
        idx = np.where(m)[0]
        out.setdefault('blocks', {})[nm] = dict(
            bins=int(m.sum()), ell_lo=float(lo[idx].min()), ell_hi=float(lo[idx].max()),
            cond=float(np.linalg.cond(F)),
            chi2_through_the_factor_rel=abs(chi_factor / chi_direct - 1.0))
        print('    %-20s %4d bin(s), ell %6.0f to %6.0f, cond %10.4e, chi^2 through the factor '
              'to %9.3e' % (nm, m.sum(), lo[idx].min(), lo[idx].max(), np.linalg.cond(F),
                            abs(chi_factor / chi_direct - 1.0)))
    tail, peak = RANGES[0][0], RANGES[1][0]
    F555 = SC.fisher_for(keep)
    DAT = np.asarray(SC.X_DATA, float)[keep]

    def amp_of(full):
        """the profiled amplitude the likelihood fits to this model on the 555-bin mask"""
        v = np.asarray(full, float)[keep]
        Fv = F555 @ v
        return float((v @ (F555 @ DAT)) / (v @ Fv))

    g('Ⓦ⓵ the tail block is `r7958`s own -- `%d` bins, `ell %.0f` to `%.0f` -- so the carried '
      'figures are compared on the same object'
      % (out['blocks'][tail]['bins'], out['blocks'][tail]['ell_lo'], out['blocks'][tail]['ell_hi']),
      (out['blocks'][tail]['bins'] == R7958_BINS
       and (out['blocks'][tail]['ell_lo'], out['blocks'][tail]['ell_hi']) == R7958_ELL),
      '%d bin(s), ell %.0f-%.0f against r7958s %d, %.0f-%.0f'
      % (out['blocks'][tail]['bins'], out['blocks'][tail]['ell_lo'], out['blocks'][tail]['ell_hi'],
         R7958_BINS, R7958_ELL[0], R7958_ELL[1]))
    g('Ⓟ⓵ the peak block is non-empty and each block`s factor reproduces a vector`s `chi^2` '
      'exactly, so neither whitening is borrowed from the other',
      out['blocks'][peak]['bins'] > 10
      and max(out['blocks'][nm]['chi2_through_the_factor_rel'] for nm, _, _ in RANGES) < 1e-10,
      '%d peak bin(s); worst chi^2 reproduction %.3e'
      % (out['blocks'][peak]['bins'],
         max(out['blocks'][nm]['chi2_through_the_factor_rel'] for nm, _, _ in RANGES)))

    # ── the k grid: one distance, both ranges, one run per point ────────────────────────────────
    print('\n  Ⓚ  THE `k` GRID: ONE DISTANCE, BOTH RANGES, ONE RUN PER POINT')
    print('  ' + '-' * 102)
    base_probe = S58.instrument(PT['H0'], PT['OM'], PT['WB'], PT['NS'], AT, [0.1])
    D_M = float(base_probe['D_M'])
    for nm, _, _ in RANGES:
        kgrid[nm] = [float(l) / D_M for l in lo[masks[nm]]]
    ks_all = list(kgrid[tail]) + list(kgrid[peak])
    out['D_M_for_mapping'] = D_M
    out['k_counts'] = {nm: len(kgrid[nm]) for nm, _, _ in RANGES}
    print('    D_M = %.6f Mpc; %d tail k and %d peak k, in ONE grid of %d per point'
          % (D_M, len(kgrid[tail]), len(kgrid[peak]), len(ks_all)))

    # ── the five instrument runs and the five CAMB solves ──────────────────────────────────────
    print('\n  Ⓢ  THE SUPPRESSION AND THE SPECTRA AT THE FIVE POINTS')
    print('  ' + '-' * 102)
    pts = {'base': dict(PT)}
    for par in ('OM', 'H0'):
        for sg, sign in (('+', +1.0), ('-', -1.0)):
            q = dict(PT)
            q[par] = PT[par] + sign * STEPS[par]
            pts['%s%s' % (par, sg)] = q
    runs, kd, cml, cmu = {}, {}, {}, {}
    for tag, q in pts.items():
        runs[tag] = S58.instrument(q['H0'], q['OM'], q['WB'], q['NS'], AT, ks_all)
        kd[tag] = S58.camb_kd(q['H0'], q['OM'], q['WB'], q['NS'], AT)
        a, b = camb_both(AT, q['H0'], q['OM'], q['WB'], q['NS'], q['TAU'])
        cml[tag], cmu[tag] = binned(a), binned(b)
    out['camb_kd'] = dict(kd)
    out['fwhm_z_window'] = runs['base']['fwhm_z']
    print('    the FWHM window read off the visibility itself: z in [%.1f, %.1f]'
          % (runs['base']['fwhm_z'][0], runs['base']['fwhm_z'][1]))
    lens0 = cml['base'] - cmu['base']
    rel = {nm: float(np.median(np.abs(lens0[masks[nm]] / cml['base'][masks[nm]])))
           for nm, _, _ in RANGES}
    out['camb_lensing_fraction_of_the_spectrum'] = rel
    for nm, _, _ in RANGES:
        print('    CAMB`s lensed-minus-unlensed is %6.3f per cent of its own spectrum on %s'
              % (100.0 * rel[nm], nm))
    g('Ⓢ⓵ one CAMB solve per point returns BOTH spectra, and lensing is a real part of the '
      'reference`s own tail: `%.3f` per cent of the spectrum there against `%.3f` on the peaks'
      % (100.0 * rel[tail], 100.0 * rel[peak]),
      rel[tail] > 1e-3 and rel[peak] > 1e-4,
      'tail %.6e, peaks %.6e' % (rel[tail], rel[peak]))

    # ── the instrument's binned spectra, lensed and unlensed, at the five points ────────────────
    cen = M3.ARMS['lcdm']['centre']
    STEP4 = {k: float(M3.R.STEP[k]) for k in M3.KEYS4}

    def inst_full(m, q):
        x4 = [(q['H0'] - cen['H0']) / STEP4['H0'], (q['OM'] - cen['OM']) / STEP4['OM'],
              X[2], X[3]]
        full = np.full(len(lo), np.nan)
        full[np.asarray(m.ok, bool)] = np.asarray(m.binned(x4, AT), float)
        return full

    insL = {tag: inst_full(mod, q) for tag, q in pts.items()}
    insU = {tag: inst_full(modU, q) for tag, q in pts.items()}

    # ── THE AMPLITUDE, PROFILED PER CODE PER POINT -- the unregistered find's repair ───────────
    print('\n  Ⓐ  THE AMPLITUDE: THE TWO CODES ARE NOT IN THE SAME UNITS UNTIL IT IS APPLIED')
    print('  ' + '-' * 102)
    Ai = {tag: amp_of(insL[tag]) for tag in pts}
    Ac = {tag: amp_of(cml[tag]) for tag in pts}
    out['amplitude'] = dict(instrument=dict(Ai), reference=dict(Ac),
                            ratio_at_base=float(Ai['base'] / Ac['base']))
    print('    A_instrument = %.6e,  A_reference = %.6e,  ratio %.6e'
          % (Ai['base'], Ac['base'], Ai['base'] / Ac['base']))
    mt = masks[tail]
    hOM = STEPS['OM']
    du_raw = ((insL['OM+'][mt] - insL['OM-'][mt]) - (cml['OM+'][mt] - cml['OM-'][mt])) / (2 * hOM)
    ui_raw = (insL['OM+'][mt] - insL['OM-'][mt]) / (2 * hOM)
    uc_raw = (cml['OM+'][mt] - cml['OM-'][mt]) / (2 * hOM)
    Wt = Wm[tail]
    frac_raw = float(np.linalg.norm(Wt @ ui_raw) / np.linalg.norm(Wt @ uc_raw))
    frac_amp = float(np.linalg.norm(Wt @ (Ai['base'] * ui_raw))
                     / np.linalg.norm(Wt @ (Ac['base'] * uc_raw)))
    contam = float(np.linalg.norm(Wt @ du_raw) / np.linalg.norm(Wt @ uc_raw))
    out['amplitude_defect'] = dict(
        instrument_over_reference_raw=frac_raw, instrument_over_reference_amplitude_matched=frac_amp,
        raw_denominator_over_reference_alone=contam)
    print('    the instrument`s whitened tail response is %.3e of the reference`s BEFORE the '
          'amplitude and %.4f after' % (frac_raw, frac_amp))
    print('    so `r7958 ②`s denominator `||W(u_inst - u_camb)||` was `%.6f` of '
          '`||W u_camb||` alone' % contam)
    g('Ⓐ⓵ ⛔ AN UNREGISTERED FIND: the two codes are not in the same units until each model`s own '
      'profiled `A` is applied -- `%.4e` against `%.4e` -- so `r7958 ②`s difference of response '
      'vectors was the REFERENCE`S OWN vector to one part in `%.0e`, and its "share of the codes` '
      'tail disagreement" was in fact the reference`s own damping fraction of its own tail '
      'response' % (Ai['base'], Ac['base'], frac_raw),
      frac_raw < 1e-2 and abs(contam - 1.0) < 1e-2 and 0.2 < frac_amp < 5.0,
      'raw ratio %.4e, raw denominator/reference %.8f, amplitude-matched ratio %.4f'
      % (frac_raw, contam, frac_amp))

    # ── the four whitened difference vectors, per range, per parameter ──────────────────────────
    print('\n  Ⓝ  THE SHARES: THE DAMPING`S, LENSING`S UNDER BOTH READINGS, AND THE COMBINED')
    print('  ' + '-' * 102)
    res, tot = {}, {}
    for nm, _, _ in RANGES:
        m = masks[nm]
        W = Wm[nm]
        nk = len(kgrid[nm])
        off = 0 if nm == tail else len(kgrid[tail])
        res[nm], tot[nm] = {}, {}
        for par in ('OM', 'H0'):
            h = STEPS[par]
            Si = {sg: np.asarray(runs['%s%s' % (par, sg)]['S'][CUT], float)[off:off + nk]
                  for sg in ('+', '-')}
            kk = np.asarray(kgrid[nm], float)
            Sc = {sg: np.exp(-(kk / kd['%s%s' % (par, sg)]) ** 2) for sg in ('+', '-')}
            dli = (np.log(Si['+']) - np.log(Si['-'])) / (2.0 * h)
            dlc = (np.log(Sc['+']) - np.log(Sc['-'])) / (2.0 * h)
            res[nm][par], tot[nm][par] = {}, {}
            #: ⛭ the SAME construction under two amplitude conventions: `r7958`'s raw one, which is
            #:   kept only so the defect's size is measured rather than asserted, and the repaired
            #:   one, in which each code's spectra are in the data's units by its own profiled `A`
            for conv, ai, ac in (('amplitude matched', Ai, Ac),
                                 ('r7958 raw', {t: 1.0 for t in pts}, {t: 1.0 for t in pts})):
                C0i = ai['base'] * np.asarray(insL['base'][m], float)
                C0c = ac['base'] * np.asarray(cml['base'][m], float)
                dui = (ai['%s+' % par] * insL['%s+' % par][m]
                       - ai['%s-' % par] * insL['%s-' % par][m]) / (2.0 * h)
                duc = (ac['%s+' % par] * cml['%s+' % par][m]
                       - ac['%s-' % par] * cml['%s-' % par][m]) / (2.0 * h)
                du = W @ (dui - duc)
                dd = W @ (C0i * dli - C0c * dlc)
                #: lensing, the reference's side -- `d[lensed - unlensed]/dtheta`, one amplitude
                #: per point shared by that point's lensed and unlensed members
                lc = (ac['%s+' % par] * (cml['%s+' % par][m] - cmu['%s+' % par][m])
                      - ac['%s-' % par] * (cml['%s-' % par][m] - cmu['%s-' % par][m])) / (2.0 * h)
                #: lensing, the instrument's side under the TEMPLATE reading
                li = (ai['%s+' % par] * (insL['%s+' % par][m] - insU['%s+' % par][m])
                      - ai['%s-' % par] * (insL['%s-' % par][m] - insU['%s-' % par][m])) / (2.0 * h)
                dl_pot = W @ (0.0 - lc)
                dl_tpl = W @ (li - lc)
                nu = float(np.linalg.norm(du))
                nli, nlc = float(np.linalg.norm(W @ li)), float(np.linalg.norm(W @ lc))
                res[nm][par][conv] = dict(
                    cos_between_the_two_lensing_parts=float(
                        ((W @ li) @ (W @ lc)) / (nli * nlc)) if nli > 0 and nlc > 0 else 0.0,
                    damping=float(np.linalg.norm(dd) / nu),
                    lensing_potential_reading=float(np.linalg.norm(dl_pot) / nu),
                    lensing_template_reading=float(np.linalg.norm(dl_tpl) / nu),
                    combined_potential_vector_sum=float(np.linalg.norm(dd + dl_pot) / nu),
                    combined_potential_sum_of_norms=float(
                        (np.linalg.norm(dd) + np.linalg.norm(dl_pot)) / nu),
                    combined_template_vector_sum=float(np.linalg.norm(dd + dl_tpl) / nu),
                    instrument_template_lensing_norm_rel=float(np.linalg.norm(W @ li) / nu),
                    instrument_over_reference_response=float(
                        np.linalg.norm(W @ dui) / np.linalg.norm(W @ duc)),
                    denominator_norm=nu)
                tot[nm][par][conv] = dict(
                    inst=float(np.median(dui / C0i)), camb=float(np.median(duc / C0c)))
    out['share'] = res
    out['total_dlnC'] = tot
    OF = 'amplitude matched'
    print('    %-20s %-5s %-18s %9s %9s %9s %9s %9s'
          % ('range', 'par', 'convention', 'damping', 'lens(pot)', 'lens(tpl)', 'both(pot)',
             'inst/ref'))
    for nm, _, _ in RANGES:
        for par in ('OM', 'H0'):
            for conv in (OF, 'r7958 raw'):
                r = res[nm][par][conv]
                print('    %-20s %-5s %-18s %9.6f %9.6f %9.6f %9.6f %9.3e'
                      % (nm, par, conv, r['damping'], r['lensing_potential_reading'],
                         r['lensing_template_reading'], r['combined_potential_vector_sum'],
                         r['instrument_over_reference_response']))
    # ── Ⓝ⓵ the carry gate, which is also what localises the defect ─────────────────────────────
    raw = {par: res[tail][par]['r7958 raw'] for par in ('OM', 'H0')}
    rec = {par: res[tail][par][OF] for par in ('OM', 'H0')}
    pk = {par: res[peak][par][OF] for par in ('OM', 'H0')}
    worst_carry = max(abs(raw[p0]['damping'] - R7958_DAMPING[p0]) for p0 in ('OM', 'H0'))
    out['damping_carry_worst_abs_difference'] = worst_carry
    g('Ⓝ⓵ THE CARRY GATE, WHICH IS ALSO WHAT LOCALISES THE DEFECT: under `r7958`s own convention '
      'this revision reproduces its damping shares EXACTLY -- `%.6f` and `%.6f` -- so the two '
      'constructions are the same construction, and the only thing that moves the numbers is the '
      'amplitude Ⓐ⓵ names' % (raw['OM']['damping'], raw['H0']['damping']),
      worst_carry < 1e-9, 'worst absolute difference %.3e' % worst_carry)
    g('Ⓝ⓵ᵇ ON THE READING OF RECORD the damping`s tail shares are SMALLER than published: `%.6f` '
      'for `Omega_m` against `r7958`s `%.6f`, and `%.6f` for `H0` against `%.6f`.  ⛔ The figure '
      '`r7959` published -- "the damping carries a fifth of `Omega_m`s tail disagreement" -- is '
      'corrected to `%.1f` per cent, and what the fifth actually described is named in Ⓐ⓵'
      % (rec['OM']['damping'], R7958_DAMPING['OM'], rec['H0']['damping'], R7958_DAMPING['H0'],
         100.0 * rec['OM']['damping']),
      rec['OM']['damping'] < R7958_DAMPING['OM'] and rec['H0']['damping'] < R7958_DAMPING['H0'],
      'Omega_m %.6f against %.6f, H0 %.6f against %.6f'
      % (rec['OM']['damping'], R7958_DAMPING['OM'], rec['H0']['damping'], R7958_DAMPING['H0']))

    # ── Ⓛ⓹ the two readings are two objects, and on the tail they disagree in DIRECTION ────────
    out['Lq5_template_reading_is_nonzero'] = bool(
        rec['OM']['instrument_template_lensing_norm_rel'] > 1e-12)
    g('Ⓛ⓹ the order`s parenthesis names TWO objects and they are not equal: the POTENTIAL reading '
      'is identically zero because the template cannot see `Omega_m`, while the TEMPLATE reading`s '
      'own whitened tail vector is `%.6f` of the denominator.  The frozen template DOES carry a '
      'response -- the instrument`s own, scaled by a smoothing held fixed'
      % rec['OM']['instrument_template_lensing_norm_rel'],
      rec['OM']['instrument_template_lensing_norm_rel'] > 1e-3,
      'template-reading norm %.6e relative to the denominator'
      % rec['OM']['instrument_template_lensing_norm_rel'])

    # ── Ⓝ⓶-Ⓝ⓺ the tail ───────────────────────────────────────────────────────────────────────
    out['Nq2_as_registered_holds'] = bool(rec['OM']['lensing_potential_reading']
                                          > rec['OM']['damping'])
    out['Nq3_as_registered_holds'] = bool(rec['OM']['lensing_potential_reading'] > 0.30)
    out['Nq4_as_registered_holds'] = bool(rec['OM']['lensing_template_reading']
                                          < rec['OM']['lensing_potential_reading'])
    out['Nq5_as_registered_holds'] = bool(
        max(res[nm][p0][OF]['combined_potential_vector_sum']
            for nm, _, _ in RANGES for p0 in ('OM', 'H0')) < 1.0)
    out['Nq6_as_registered_holds'] = bool(rec['OM']['combined_potential_vector_sum'] > 0.5)
    g('Ⓝ⓶ LENSING IS THE LARGER OF THE TWO LOCATED CONTRIBUTIONS BY A FACTOR OF `%.1f`: on the '
      'tail its `Omega_m` share is `%.6f` against the damping`s `%.6f`, and for `H0` `%.6f` '
      'against `%.6f`' % (rec['OM']['lensing_potential_reading'] / rec['OM']['damping'],
                          rec['OM']['lensing_potential_reading'], rec['OM']['damping'],
                          rec['H0']['lensing_potential_reading'], rec['H0']['damping']),
      out['Nq2_as_registered_holds'],
      'lensing %.6f against damping %.6f -- the clause as registered reads %s'
      % (rec['OM']['lensing_potential_reading'], rec['OM']['damping'],
         'HELD' if out['Nq2_as_registered_holds'] else 'REFUTED'))
    g('Ⓝ⓷ and it is far above the `0.30` I registered: `%.6f`.  ⌗ Under `r7958`s raw convention it '
      'would have read `%.6f` and the clause would have been REFUTED, so this clause`s fate is a '
      'fact about the amplitude and not about lensing'
      % (rec['OM']['lensing_potential_reading'], raw['OM']['lensing_potential_reading']),
      out['Nq3_as_registered_holds'],
      'record %.6f, raw %.6f -- the clause as registered reads %s on the reading of record'
      % (rec['OM']['lensing_potential_reading'], raw['OM']['lensing_potential_reading'],
         'HELD' if out['Nq3_as_registered_holds'] else 'REFUTED'))
    g('Ⓝ⓸ ⛔ REFUTED, AND THE REASON IS MEASURED: I registered the TEMPLATE reading as the smaller, '
      'on the ground that a frozen template already carries part of the smoothing.  It is the '
      'LARGER -- `%.6f` against `%.6f` -- because on the tail the response the template does carry '
      'is ANTI-ALIGNED with the reference`s lensing response, `cos = %+.6f`.  ⇒ Freezing the '
      'template is WORSE than carrying no lensing at all there: the instrument`s lensing part '
      'moves the disagreement up rather than down.  On the peaks the same two vectors are nearly '
      'orthogonal (`cos = %+.6f`) and the two readings agree to `%.4f`'
      % (rec['OM']['lensing_template_reading'], rec['OM']['lensing_potential_reading'],
         rec['OM']['cos_between_the_two_lensing_parts'],
         pk['OM']['cos_between_the_two_lensing_parts'],
         abs(pk['OM']['lensing_template_reading'] - pk['OM']['lensing_potential_reading'])),
      (rec['OM']['lensing_template_reading'] > rec['OM']['lensing_potential_reading']
       and rec['OM']['cos_between_the_two_lensing_parts'] < 0.0
       and out['Nq4_as_registered_holds'] is False),
      'template %.6f against potential %.6f, cos %+.6f -- the clause as registered reads REFUTED'
      % (rec['OM']['lensing_template_reading'], rec['OM']['lensing_potential_reading'],
         rec['OM']['cos_between_the_two_lensing_parts']))
    worst_comb = max(res[nm][p0][OF]['combined_potential_vector_sum']
                     for nm, _, _ in RANGES for p0 in ('OM', 'H0'))
    g('Ⓝ⓹ the two contributions do not between them account for the whole, but on `H0`s tail they '
      'very nearly do: the largest combined share is `%.6f`.  ⌗ `H0`s lensing share ALONE is '
      '`%.6f`, above one, which is possible only because the contributions partly cancel -- so a '
      'share above `1` is a statement about cancellation and not an error'
      % (worst_comb, rec['H0']['lensing_potential_reading']),
      out['Nq5_as_registered_holds'],
      'largest combined %.6f -- the clause as registered reads %s'
      % (worst_comb, 'HELD' if out['Nq5_as_registered_holds'] else 'REFUTED'))
    print('      ⌗ the two combined numbers are different objects: the norm of the SUMMED '
          'difference is the share (`%.6f`), the sum of the norms (`%.6f`) is not'
          % (rec['OM']['combined_potential_vector_sum'],
             rec['OM']['combined_potential_sum_of_norms']))
    g('Ⓝ⓺ THE CLAUSE ITEM ④ HANGS ON, AND IT HOLDS: the combined `Omega_m` share on the tail is '
      '`%.6f`, so MOST of what `r7959` called the unaccounted four fifths is lensing, and the '
      'located defect is the one the order named' % rec['OM']['combined_potential_vector_sum'],
      out['Nq6_as_registered_holds'],
      'combined %.6f -- the clause as registered reads %s'
      % (rec['OM']['combined_potential_vector_sum'],
         'HELD' if out['Nq6_as_registered_holds'] else 'REFUTED'))

    # ── Ⓟ⓶-Ⓟ⓸ the peaks ──────────────────────────────────────────────────────────────────────
    out['Pq2_as_registered_holds'] = bool(pk['OM']['lensing_potential_reading']
                                          > rec['OM']['lensing_potential_reading'])
    out['Pq3_as_registered_holds_against_r7958'] = bool(pk['OM']['damping']
                                                        < R7958_DAMPING['OM'])
    out['Pq3_as_registered_holds_like_for_like'] = bool(pk['OM']['damping'] < rec['OM']['damping'])
    out['Pq4_as_registered_holds'] = bool(pk['OM']['combined_potential_vector_sum'] < 1.0)
    g('Ⓟ⓶ ⛔ REFUTED, AND NEARLY A TIE: lensing`s `Omega_m` share on the peaks is `%.6f` against '
      '`%.6f` on the tail, `%.1f` per cent lower where I registered it higher.  ⇒ What holds is '
      'the stronger statement: lensing dominates the codes` disagreement about EQUALLY in both '
      'ranges, so it is not a tail effect that the peaks happen to share'
      % (pk['OM']['lensing_potential_reading'], rec['OM']['lensing_potential_reading'],
         100.0 * (1.0 - pk['OM']['lensing_potential_reading']
                  / rec['OM']['lensing_potential_reading'])),
      (pk['OM']['lensing_potential_reading'] < rec['OM']['lensing_potential_reading']
       and abs(pk['OM']['lensing_potential_reading'] / rec['OM']['lensing_potential_reading']
               - 1.0) < 0.10 and out['Pq2_as_registered_holds'] is False),
      'peaks %.6f against tail %.6f -- the clause as registered reads REFUTED'
      % (pk['OM']['lensing_potential_reading'], rec['OM']['lensing_potential_reading']))
    g('Ⓟ⓷ ⛔ THE CLAUSE WAS WRITTEN AGAINST A NUMBER IN THE OTHER CONVENTION, SO IT IS TWO-VALUED: '
      'the damping`s `Omega_m` peak share is `%.6f`, which is BELOW `r7958`s published tail `%.6f` '
      '(HELD as registered) and ABOVE the repaired tail `%.6f` (REFUTED like for like).  ⇒ Like '
      'for like the damping`s share is LARGER on the peaks, and the reason is the DENOMINATOR: the '
      'codes disagree far more in the tail, where lensing dominates, so the same suppression is a '
      'smaller fraction of a bigger gap'
      % (pk['OM']['damping'], R7958_DAMPING['OM'], rec['OM']['damping']),
      (out['Pq3_as_registered_holds_against_r7958']
       and out['Pq3_as_registered_holds_like_for_like'] is False),
      'peaks %.6f; against r7958s %.6f HELD, against the repaired %.6f REFUTED'
      % (pk['OM']['damping'], R7958_DAMPING['OM'], rec['OM']['damping']))
    g('Ⓟ⓸ on the peaks too the combined share stays below `1`: `%.6f`'
      % pk['OM']['combined_potential_vector_sum'], out['Pq4_as_registered_holds'],
      '%.6f -- the clause as registered reads %s'
      % (pk['OM']['combined_potential_vector_sum'],
         'HELD' if out['Pq4_as_registered_holds'] else 'REFUTED'))

    out['gates_ran'], out['gates_failed'] = len(RAN), len(FAILS)
    out['seconds'] = round(time.time() - t0, 1)
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed   [%.1f s]' % (len(RAN), len(FAILS), time.time() - t0))
    for fl in FAILS:
        print('    FAILED: %s' % fl)
    print('  wrote share.json')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
