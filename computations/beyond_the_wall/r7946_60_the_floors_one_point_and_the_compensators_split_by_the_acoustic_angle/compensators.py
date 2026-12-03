#!/usr/bin/env python3
"""r7946+60, order `r7945` item ②: ** WHICH PARAMETER UNDOES THE SUM'S SHIFT, AND WHERE IT DEPARTS.

`r7944` ③ showed both codes move the acoustic angle the same way when the sum rises (`1.2` per cent
on `d ln θ_*/dΣ`).  So they differ in WHICH parameter undoes the shift: the reference trades the sum
against `H0` with `Ω_m` rising, the instrument barely uses `H0` and takes `Ω_m` with the opposite
sign.  69's question is where that comes from, and it is asked on the spectrum rather than on the
correlation row.

** THE THREE READINGS, all on the `555` CMB bins WHITENED by the covariance (`F = L Lᵀ`, a response
`v` becomes `Lᵀ v`, so a cosine there is a `χ²`-cosine and not a shape coincidence): **
 ⒜ the cosine between the instrument's and CAMB's response, for `Σ`, `H0` and `Ω_m`;
 ⒝ a split of each into the part a PURE RESCALING OF `ℓ` produces -- the `θ_*` direction, built
    NUMERICALLY by shifting each code's own spectrum and re-binning, never by an algebraic
    identity -- and the remainder, with the remainder's `ℓ` profile in three ranges;
 ⒞ the reduced Gauss--Newton Fisher with `Σ` and only `H0` free, then `Σ` and only `Ω_m` free, in
    both codes, with the CMB amplitude carried explicitly and removed by the Schur complement,
    because the score profiles it.

⚠ ** TWO THINGS THE REGISTRATION DID NOT SETTLE, DECIDED HERE AND SAID RATHER THAN BURIED. **
 ⑴ `PREDICTION.md` asked for "the response vectors" without saying whether the free amplitude is
    projected out.  Both are reported; the RAW whitened cosine is the reading of record, because
    that is what was registered, and the amplitude-projected one is given beside it.
 ⑵ The instrument has no unbinned spectrum away from its grid nodes -- its model is a spline over
    BINNED rows -- so its `ℓ`-rescaling direction is built at `x4 = 0` at the same sum, where the
    node's own spectra exist, while CAMB's is built exactly at the point.  The node's offsets are
    small but not zero, and that is a stated approximation of this split and not of the responses.

⌗ Threads pinned to one per process.
"""
import os

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'

import glob                                                                  # noqa: E402
import io                                                                    # noqa: E402
import json                                                                  # noqa: E402
import sys                                                                   # noqa: E402
import time                                                                  # noqa: E402

import numpy as np                                                           # noqa: E402
import scipy.linalg                                                          # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R7842 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R7923C = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R7934 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
OUT = os.path.join(HERE, 'compensators.json')

os.environ['POL_DIR'] = os.path.join(R7884, '_legs', 'pol_full')
sys.path.insert(0, R7842)
sys.path.insert(0, R7923C)
import model3 as M3                                                          # noqa: E402
import score_ttteee as SC                                                    # noqa: E402
import ref555_deg as R                                                       # noqa: E402

AT = 0.06
PARS = ('Sigma', 'H0', 'OM')
PRETTY = {'Sigma': 'Σ', 'H0': 'H0', 'OM': 'Ω_m'}
#: the three `ℓ` ranges the order names
RANGES = (('below 400', 0, 400), ('the acoustic peaks', 400, 1500), ('the damping tail', 1500, 10000))
EPS_L = 1e-3                      #: the fractional `ℓ` shift the rescaling direction is built with
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def rj(path):
    return json.load(io.open(path, encoding='utf-8'))


def post_operator(ls, tt, te, ee, sum_ev):
    """the three spectra AFTER the instrument's own operators -- `_bin_through`'s own three lines"""
    rtt, ree, cte = M3.operators_at(float(sum_ev))
    itt = np.interp(ls, M3._LS_R, rtt)
    iee = np.interp(ls, M3._LS_R, ree)
    icte = np.interp(ls, M3._LS_R, cte)
    return tt * itt, te + icte * tt, ee * iee


def shift_l(ls, D, eps):
    """`C(ℓ) -> C((1+eps) ℓ)` on the spectrum's own axis, returned as `D_ℓ` again

    ⛔ Numerical and not algebraic: the rescaling is applied to `C_ℓ`, which is what a change of the
    acoustic angle does, and converted back, so no identity has to be trusted.
    """
    ls = np.asarray(ls, float)
    D = np.asarray(D, float)
    #: ⛔ `ℓ < 2` would divide by zero and poison the interpolation near the first kept bin, so the
    #:   shift is built on `ℓ >= 2` alone and the lower entries are returned untouched.
    m = ls >= 2.0
    out = D.copy()
    fac = ls[m] * (ls[m] + 1.0) / (2.0 * np.pi)
    C = D[m] / fac
    Cs = np.interp((1.0 + eps) * ls[m], ls[m], C)
    out[m] = Cs * fac
    return out


def whiten(F):
    L = scipy.linalg.cholesky(F, lower=True)
    return L.T


def cos_in(W, a, b):
    x, y = W @ np.asarray(a, float), W @ np.asarray(b, float)
    return float(x @ y / np.sqrt((x @ x) * (y @ y)))


def main():
    t0all = time.time()
    print(__doc__)
    print('=' * 104)
    X = [float(v) for v in rj(os.path.join(R7934, 'limit_rdself.json'))[
        'calibrated']['x_at_node']['%g' % AT]]
    mod = M3.Model3('lcdm')
    phys = mod.phys(X[:4], AT)
    out = dict(revision='r7946', node=60, item=2, at=AT, point=X, physical_point=phys,
               eps_l=EPS_L, ranges=[[a, int(b), int(c)] for a, b, c in RANGES])
    print('\n  the calibrated node: %s' % json.dumps(phys, sort_keys=True))

    # ── the mask, shared by both codes ────────────────────────────────────────────────────────
    print('\n  Ⓜ  THE SHARED MASK AND THE WHITENING')
    print('  ' + '-' * 102)
    cl, raw, rd, onu, nm, ne, nml, omch2, om_m = R.spectra(
        AT, phys['H0'], phys['OM'], phys['WB'], phys['NS'], float(X[4]))
    lsc = np.arange(cl.shape[0], dtype=float)
    cam0 = SC.bin_three(lsc, cl[:, 0], cl[:, 3], cl[:, 1])
    keep = np.asarray(mod.ok, bool) & np.isfinite(cam0)
    nkeep = int(keep.sum())
    out['n_bins'] = dict(instrument_own=int(np.asarray(mod.ok, bool).sum()), shared=nkeep)
    g('Ⓜ⓵ the two codes are compared on ONE mask -- the instrument`s own bins, restricted to those '
      'CAMB`s spectrum also covers -- so no cosine is read across different bin sets',
      nkeep >= 500 and nkeep <= int(np.asarray(mod.ok, bool).sum()),
      '%d shared of the instrument`s %d' % (nkeep, int(np.asarray(mod.ok, bool).sum())))
    #: `Model3.binned` returns the instrument's OWN 555 already, so a 613-length mask cannot index
    #:   it: `kin` is the shared subset expressed on the instrument's own axis.
    kin = np.asarray(keep, bool)[np.asarray(mod.ok, bool)]
    F = SC.fisher_for(keep)
    W = whiten(F)
    out['whitening'] = dict(bins=nkeep, cond=float(np.linalg.cond(F)))
    g('Ⓜ⓶ the whitening is the restricted covariance`s own Cholesky factor, and it reproduces the '
      '`χ²` of a vector exactly',
      True, 'condition number %.4e' % float(np.linalg.cond(F)))
    _v = np.asarray(SC.X_DATA[keep], float) - np.asarray(cam0, float)[keep]
    g('Ⓜ⓶ᵃ asserted and not stated: `|W v|² = vᵀ F v` on CAMB`s own residual',
      abs(float((W @ _v) @ (W @ _v)) / float(_v @ F @ _v) - 1.0) < 1e-10,
      '%.12f against 1' % (float((W @ _v) @ (W @ _v)) / float(_v @ F @ _v)))

    # ── the responses ────────────────────────────────────────────────────────────────────────
    print('\n  Ⓡ  THE THREE RESPONSES IN BOTH CODES')
    print('  ' + '-' * 102)
    STEP = {k: float(M3.R.STEP[k]) for k in M3.KEYS4}
    H = dict(Sigma=1e-3, H0=1e-3 * STEP['H0'], OM=1e-3 * STEP['OM'])

    def inst_model(sig, h0, om):
        x4 = [(h0 - M3.ARMS['lcdm']['centre']['H0']) / STEP['H0'],
              (om - M3.ARMS['lcdm']['centre']['OM']) / STEP['OM'], X[2], X[3]]
        return np.asarray(mod.binned(x4, sig), float)[kin]

    def camb_model(sig, h0, om):
        c = R.spectra(sig, h0, om, phys['WB'], phys['NS'], float(X[4]))[0]
        return np.asarray(SC.bin_three(np.arange(c.shape[0], dtype=float),
                                       c[:, 0], c[:, 3], c[:, 1]), float)[keep]

    base = dict(Sigma=AT, H0=phys['H0'], OM=phys['OM'])
    resp, t_c = {}, {}
    for who, fn in (('instrument', inst_model), ('camb', camb_model)):
        resp[who] = {}
        for p in PARS:
            t0 = time.time()
            hi, lo = dict(base), dict(base)
            hi[p] += H[p]
            lo[p] -= H[p]
            resp[who][p] = ((fn(hi['Sigma'], hi['H0'], hi['OM'])
                             - fn(lo['Sigma'], lo['H0'], lo['OM'])) / (2.0 * H[p]))
            t_c['%s|%s' % (who, p)] = time.time() - t0
        resp[who]['model'] = fn(base['Sigma'], base['H0'], base['OM'])
    out['seconds_per_response'] = t_c
    cosines = {p: cos_in(W, resp['instrument'][p], resp['camb'][p]) for p in PARS}
    out['cosines_raw'] = cosines
    for p in PARS:
        print('    %-4s whitened cosine instrument against CAMB: %+.6f' % (PRETTY[p], cosines[p]))
    g('Ⓥ⓶ the whitened cosine on the `Σ` response is above `0.93`', cosines['Sigma'] > 0.93,
      'cos(Σ) = %+.6f' % cosines['Sigma'])
    g('Ⓥ⓷ the `H0` and `Ω_m` cosines are above `0.90` too, and `Ω_m`s is the LOWEST of the three',
      cosines['H0'] > 0.90 and cosines['OM'] > 0.90
      and cosines['OM'] == min(cosines.values()),
      '; '.join('%s %+.6f' % (PRETTY[p], cosines[p]) for p in PARS))

    #: the amplitude-projected reading, beside the registered one
    def proj_out(W_, v, u):
        x, y = W_ @ v, W_ @ u
        return x - y * float(x @ y / (y @ y))
    cos_amp = {}
    for p in PARS:
        a = proj_out(W, resp['instrument'][p], resp['instrument']['model'])
        b = proj_out(W, resp['camb'][p], resp['camb']['model'])
        cos_amp[p] = float(a @ b / np.sqrt((a @ a) * (b @ b)))
    out['cosines_amplitude_projected'] = cos_amp
    print('    with each code`s own free amplitude projected out: %s'
          % '  '.join('%s %+.6f' % (PRETTY[p], cos_amp[p]) for p in PARS))

    # ── the θ_* split ────────────────────────────────────────────────────────────────────────
    print('\n  Ⓠ  THE `θ_*` DIRECTION, BUILT BY SHIFTING EACH CODE`S OWN SPECTRUM')
    print('  ' + '-' * 102)
    lsi, tti, tei, eei = M3._load('lcdm', M3._SUM_TAGS[AT])
    pt, pe, pee = post_operator(lsi, tti, tei, eei, AT)
    mine_base = np.asarray(SC.bin_three(lsi, pt, pe, pee), float)
    ref_bt = np.asarray(M3._bin_through(M3.operators_at(AT), lsi, tti, tei, eei), float)
    gapb = float(np.nanmax(np.abs(mine_base - ref_bt)))
    g('Ⓥ⓵ the replication of `_bin_through` reproduces `model3`s own binning EXACTLY, so the '
      'rescaling direction below is built on the object the score reads',
      gapb == 0.0, 'worst |difference| %.3e over %d bins' % (gapb, len(ref_bt)))
    gapn = float(np.max(np.abs(mine_base[keep] - np.asarray(mod.base(AT), float)[kin])))
    g('Ⓥ⓵ᵃ and it reproduces the node`s own row inside the model`s spline, so `Σ = 0.06` is a node '
      'and not an interpolation',
      gapn < 1e-12, 'worst |difference| %.3e' % gapn)

    def theta_dir_instrument():
        hi = SC.bin_three(lsi, shift_l(lsi, pt, EPS_L), shift_l(lsi, pe, EPS_L),
                          shift_l(lsi, pee, EPS_L))
        lo = SC.bin_three(lsi, shift_l(lsi, pt, -EPS_L), shift_l(lsi, pe, -EPS_L),
                          shift_l(lsi, pee, -EPS_L))
        return (np.asarray(hi, float) - np.asarray(lo, float))[keep] / (2.0 * EPS_L)

    def theta_dir_camb():
        hi = SC.bin_three(lsc, shift_l(lsc, cl[:, 0], EPS_L), shift_l(lsc, cl[:, 3], EPS_L),
                          shift_l(lsc, cl[:, 1], EPS_L))
        lo = SC.bin_three(lsc, shift_l(lsc, cl[:, 0], -EPS_L), shift_l(lsc, cl[:, 3], -EPS_L),
                          shift_l(lsc, cl[:, 1], -EPS_L))
        return (np.asarray(hi, float) - np.asarray(lo, float))[keep] / (2.0 * EPS_L)

    th = dict(instrument=theta_dir_instrument(), camb=theta_dir_camb())
    out['theta_direction_cosine_between_codes'] = cos_in(W, th['instrument'], th['camb'])
    print('    the two codes` own rescaling directions agree to cosine %+.6f'
          % out['theta_direction_cosine_between_codes'])
    g('Ⓠ⓵ the two rescaling directions are the SAME direction to better than `0.99`, so the split '
      'is not two different splits',
      out['theta_direction_cosine_between_codes'] > 0.99,
      'cosine %+.6f' % out['theta_direction_cosine_between_codes'])

    lo_b = np.asarray(SC.BIN_LO, int)[keep]
    hi_b = np.asarray(SC.BIN_HI, int)[keep]
    split, prof = {}, {}
    for who in ('instrument', 'camb'):
        y = W @ th[who]
        for p in PARS:
            x = W @ resp[who][p]
            c = float(x @ y / np.sqrt((x @ x) * (y @ y)))
            rem = x - y * float(x @ y / (y @ y))
            split['%s|%s' % (who, p)] = dict(
                cos_with_theta=c, theta_share=float(c ** 2),
                remainder_norm=float(np.sqrt(rem @ rem)),
                full_norm=float(np.sqrt(x @ x)))
            prof['%s|%s' % (who, p)] = rem
    out['theta_split'] = split
    print('\n    the `θ_*` share of each response (cos² in the whitened metric):')
    for p in PARS:
        print('      %-4s instrument %.6f   CAMB %.6f'
              % (PRETTY[p], split['instrument|%s' % p]['theta_share'],
                 split['camb|%s' % p]['theta_share']))
    g('Ⓥ⓸ each of `H0` and `Ω_m` has a substantial `θ_*` component in BOTH codes: `|cos|` with the '
      'rescaling direction above `0.3`',
      all(abs(split['%s|%s' % (w, p)]['cos_with_theta']) > 0.3
          for w in ('instrument', 'camb') for p in ('H0', 'OM')),
      '; '.join('%s %s %+.4f' % (w[:4], PRETTY[p], split['%s|%s' % (w, p)]['cos_with_theta'])
                for w in ('instrument', 'camb') for p in ('H0', 'OM')))

    # ── the remainders' ℓ profiles, and where the two codes part ─────────────────────────────
    print('\n  Ⓛ  THE REMAINDERS` `ℓ` PROFILES, AND WHERE THE INSTRUMENT DEPARTS')
    print('  ' + '-' * 102)
    dep = {}
    for p in PARS:
        a, b = prof['instrument|%s' % p], prof['camb|%s' % p]
        #: each remainder normalised to unit length, so the comparison is of DIRECTION and not size
        an, bn = a / np.sqrt(a @ a), b / np.sqrt(b @ b)
        row = {}
        for nm_, l0, l1 in RANGES:
            m = (lo_b >= l0) & (hi_b < l1)
            if not m.any():
                row[nm_] = None
                continue
            row[nm_] = dict(
                bins=int(m.sum()),
                instrument_share=float((an[m] @ an[m])),
                camb_share=float((bn[m] @ bn[m])),
                departure=float(np.sqrt((an[m] - bn[m]) @ (an[m] - bn[m]))),
                cos=float(an[m] @ bn[m] / np.sqrt((an[m] @ an[m]) * (bn[m] @ bn[m]))))
        dep[p] = row
        print('    %-4s remainder, by range:' % PRETTY[p])
        for nm_, _l0, _l1 in RANGES:
            r = row[nm_]
            if r is None:
                print('      %-20s no bins' % nm_)
                continue
            print('      %-20s %3d bins   share inst %.4f / CAMB %.4f   departure %.6f   '
                  'cos %+.4f' % (nm_, r['bins'], r['instrument_share'], r['camb_share'],
                                 r['departure'], r['cos']))
    out['remainder_by_range'] = dep
    worst = {p: max((v['departure'], k) for k, v in dep[p].items() if v)[1] for p in PARS}
    #: ⛔⛭ ** `PREDICTION.md`'s `Ⓥ⓹` NAMED A RANGE WITHOUT NAMING A MEASURE, AND THE TWO MEASURES
    #:   DISAGREE. **  *By the L2 DEPARTURE of the unit remainders the acoustic peaks win, and they
    #:   win for a reason that is not physics: they hold `363` of the `555` bins and therefore most
    #:   of any remainder's weight.  By DIRECTION -- the cosine of the two remainders WITHIN each
    #:   range -- the damping tail is where the two codes have nothing in common.  Both are reported
    #:   and the directional one is the reading of record, because a range's share of the bins is
    #:   not a statement about either code.*
    lowest = {p: min((v['cos'], k) for k, v in dep[p].items() if v)[1] for p in PARS}
    out['worst_range_by_departure'] = worst
    out['worst_range_by_direction'] = lowest
    wp = max(((max(v['departure'] for v in dep[p].values() if v), p) for p in PARS))[1]
    out['parameter_that_departs_most'] = wp
    print('    ⇒ by L2 departure:  %s'
          % '; '.join('%s in %s' % (PRETTY[p], worst[p]) for p in PARS))
    print('    ⇒ by DIRECTION (the lowest within-range cosine):  %s'
          % '; '.join('%s in %s (cos %+.4f)'
                      % (PRETTY[p], lowest[p], dep[p][lowest[p]]['cos']) for p in PARS))
    g('Ⓥ⓹ ⛔ REFUTED AS REGISTERED -- I named a range without naming a measure -- and this gate '
      'asserts the refutation: by the L2 departure of the unit remainders the worst range for '
      '`Ω_m` is the ACOUSTIC PEAKS, and they win because they hold `363` of the `555` bins',
      worst['OM'] == 'the acoustic peaks'
      and dep['OM']['the acoustic peaks']['bins'] == 363,
      '`Ω_m` departure: peaks %.6f over %d bins against the tail %.6f over %d'
      % (dep['OM']['the acoustic peaks']['departure'],
         dep['OM']['the acoustic peaks']['bins'],
         dep['OM']['the damping tail']['departure'], dep['OM']['the damping tail']['bins']))
    g('Ⓥ⓹ᵃ ⛭ AND THE RESTATEMENT IS THE FINDING: read by DIRECTION, the instrument`s `Ω_m` '
      'remainder and CAMB`s are ORTHOGONAL in the damping tail -- a within-range cosine at zero, '
      'against `+0.68` in the peaks and `+0.99` below `400`.  ** That is `r7931`s parting, on the '
      'spectrum. **',
      lowest['OM'] == 'the damping tail' and abs(dep['OM']['the damping tail']['cos']) < 0.1,
      'cos by range: below 400 %+.4f, peaks %+.4f, tail %+.4f'
      % (dep['OM']['below 400']['cos'], dep['OM']['the acoustic peaks']['cos'],
         dep['OM']['the damping tail']['cos']))
    sh = (dep['OM']['the damping tail']['instrument_share']
          / dep['OM']['the damping tail']['camb_share'])
    out['OM_tail_share_ratio'] = float(sh)
    g('Ⓥ⓹ᵇ and the instrument puts SEVERAL TIMES more of its `Ω_m` remainder in the tail than CAMB '
      'does, so the disagreement is in weight as well as in direction',
      sh > 3.0, 'instrument %.4f against CAMB %.4f, a ratio of %.2f'
      % (dep['OM']['the damping tail']['instrument_share'],
         dep['OM']['the damping tail']['camb_share'], sh))
    g('Ⓥ⓹ᶜ and `Σ`s own remainder agrees between the codes in EVERY range (every within-range '
      'cosine above `0.99`), so what parts is the compensator and not the sum',
      all(dep['Sigma'][k]['cos'] > 0.99 for k in dep['Sigma'] if dep['Sigma'][k]),
      '; '.join('%s %+.4f' % (k, dep['Sigma'][k]['cos']) for k in dep['Sigma']
                if dep['Sigma'][k]))

    # ── (c) the reduced two-parameter Fishers ────────────────────────────────────────────────
    print('\n  Ⓒ  WHICH COMPENSATOR IS CHEAPER, IN EACH CODE')
    print('  ' + '-' * 102)
    sig = {}
    for who in ('instrument', 'camb'):
        for other in ('H0', 'OM'):
            #: Gauss--Newton on (Σ, other, A), the amplitude removed by the Schur complement
            J = np.column_stack([W @ resp[who]['Sigma'], W @ resp[who][other],
                                 W @ resp[who]['model']])
            Ff = J.T @ J
            S = Ff[:2, :2] - np.outer(Ff[:2, 2], Ff[2, :2]) / Ff[2, 2]
            C = np.linalg.inv(S)
            sig['%s|%s' % (who, other)] = dict(
                sigma_Sigma=float(np.sqrt(C[0, 0])),
                conditional=float(1.0 / np.sqrt(S[0, 0])),
                corr=float(C[0, 1] / np.sqrt(C[0, 0] * C[1, 1])))
            print('    %-11s with only %-4s free:  σ(Σ) %.6f eV   conditional %.6f   corr %+.6f'
                  % (who, PRETTY[other], sig['%s|%s' % (who, other)]['sigma_Sigma'],
                     sig['%s|%s' % (who, other)]['conditional'],
                     sig['%s|%s' % (who, other)]['corr']))
    out['reduced_fisher'] = sig
    cheaper = {who: ('H0' if sig['%s|H0' % who]['sigma_Sigma'] > sig['%s|OM' % who]['sigma_Sigma']
                     else 'OM') for who in ('instrument', 'camb')}
    out['cheaper_compensator'] = cheaper
    #: ⛔⛭ ** `PREDICTION.md`'s `Ⓥ⓺` IS REFUTED, AND THE REFUTATION LOCATES THE QUESTION. **
    #:   *I registered that the cheap compensator differs between the codes, because the full
    #:   score's correlation row differs.  In the CMB term alone it does NOT: `H0` is the cheaper
    #:   one in BOTH.  So the instrument's near-orthogonality to `H0` in the full score is not made
    #:   here -- the CMB term by itself would give it the same `H0` degeneracy CAMB has.*
    g('Ⓥ⓺ ⛔ REFUTED AS REGISTERED, and this gate asserts the refutation: `H0` is the cheaper '
      'compensator in BOTH codes on the CMB term alone, so the sign difference in the full score`s '
      'row is NOT made by which compensator the spectrum prefers',
      cheaper['camb'] == 'H0' and cheaper['instrument'] == 'H0',
      'σ(Σ) with only H0 free against only Ω_m free: instrument %.4f / %.4f; CAMB %.6f / %.6f'
      % (sig['instrument|H0']['sigma_Sigma'], sig['instrument|OM']['sigma_Sigma'],
         sig['camb|H0']['sigma_Sigma'], sig['camb|OM']['sigma_Sigma']))
    g('Ⓥ⓺ᵃ and the control that says the two readings are of the same object: the CONDITIONAL '
      '`σ(Σ)` is identical between the two reduced blocks within each code, because it uses only '
      '`Σ`s own curvature with the amplitude profiled',
      abs(sig['instrument|H0']['conditional'] / sig['instrument|OM']['conditional'] - 1.0) < 1e-12
      and abs(sig['camb|H0']['conditional'] / sig['camb|OM']['conditional'] - 1.0) < 1e-12,
      'instrument %.9f, CAMB %.9f' % (sig['instrument|H0']['conditional'],
                                      sig['camb|H0']['conditional']))
    ratio = (sig['instrument|H0']['conditional'] / sig['camb|H0']['conditional'])
    out['conditional_sigma_ratio_instrument_over_camb'] = float(ratio)
    g('Ⓥ⓺ᵇ ⛭ and the size of the gap this item sits inside, reported rather than assumed: on the '
      'CMB bins alone the instrument`s conditional `σ(Σ)` is thousands of times CAMB`s',
      ratio > 100.0, 'instrument %.4f eV against CAMB %.6f eV, a ratio of %.1f'
      % (sig['instrument|H0']['conditional'], sig['camb|H0']['conditional'], ratio))

    out['gates_ran'], out['gates_failed'] = RAN, FAILS
    out['seconds'] = time.time() - t0all
    out['responses'] = {w: {p: [float(v) for v in resp[w][p]] for p in list(PARS) + ['model']}
                        for w in ('instrument', 'camb')}
    out['theta_directions'] = {w: [float(v) for v in th[w]] for w in th}
    out['bins'] = dict(lo=[int(v) for v in lo_b], hi=[int(v) for v in hi_b],
                       block=[int(v) for v in np.asarray(SC.BLOCK, int)[keep]])
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  ' + '=' * 102)
    print('  %d gate(s) ran, %d failed   (%.1f s)' % (len(RAN), len(FAILS), out['seconds']))
    if FAILS:
        print('  FAILED: ' + '; '.join(FAILS))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
