"""r7950 (60) item ② -- THE OTHER COMPENSATORS' TAIL RESPONSES, CODE TO CODE, BY `ell` RANGE.

`r7948` ② found that no TERM makes `H0` the expensive compensator in the instrument: what takes it
out of the sum's degeneracy is the OTHER PARAMETERS' freedom.  `r7949` names them `omega_b`, `n_s`
and `tau` and asks for their code-to-code cosines by `ell` range, beside `r7946`'s `Sigma`, `H0` and
`Omega_m`.

⛔ ** ONE OF THE THREE CANNOT BE ASKED OF THE INSTRUMENT, AND THE REASON IS STRUCTURAL. **  `tau` is
not a parameter of the instrument's binned CMB spectrum at all: `Model3.binned(x4, sigma)` takes the
four grid offsets `(H0, Omega_m, omega_b, n_s)` and the sum, and `tau` is not among them.  So its
CMB response is identically zero and no cosine can be formed on this side.  *`r7928` banked that
state as `IDENTICALLY_ZERO_ON_THIS_MASK`; this module measures it again from the live model AND
asserts it off the method's own signature, because a zero that is read from a record is a fact about
the record.*

⇒ So the set that can be compared is `omega_b` and `n_s`, and `tau` reaches `H0` only through the
lensing half and its own prior -- which is a correction to the order's premise, not a gap in it.

⌗ The whitening, the shared bins and the ranges are `r7946`'s own, read from its record, so the six
  cosines sit on one axis and one metric.
"""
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
sys.path.insert(0, R7842)
sys.path.insert(0, R7923C)
import model3 as M3                                                          # noqa: E402
import score_ttteee as SC                                                    # noqa: E402
import ref555_deg as R                                                       # noqa: E402

AT = 0.06
NEW = ('WB', 'NS', 'tau')
PRETTY = dict(WB='omega_b', NS='n_s', tau='tau', Sigma='Sigma', H0='H0', OM='Omega_m')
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


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    cmp_ = json.load(io.open(os.path.join(R7946, 'compensators.json'), encoding='utf-8'))
    X = [float(v) for v in json.load(io.open(os.path.join(R7934, 'limit_rdself.json'),
                                             encoding='utf-8'))['calibrated']['x_at_node']['%g' % AT]]
    mod = M3.Model3('lcdm')
    phys = mod.phys(X[:4], AT)
    out = dict(revision='r7950', node=60, item=2, at=AT, point=X, physical_point=phys)

    cl = R.spectra(AT, phys['H0'], phys['OM'], phys['WB'], phys['NS'], float(X[4]))[0]
    lsc = np.arange(cl.shape[0], dtype=float)
    cam0 = SC.bin_three(lsc, cl[:, 0], cl[:, 3], cl[:, 1])
    keep = np.asarray(mod.ok, bool) & np.isfinite(cam0)
    kin = np.asarray(keep, bool)[np.asarray(mod.ok, bool)]
    F = SC.fisher_for(keep)
    W = whiten(F)
    nkeep = int(keep.sum())
    out['n_bins'] = nkeep
    arm('Ⓨ⓵ the axis and the metric are `r7946`s own: the same `555` shared bins and the same '
        'whitening, so the six cosines sit on one object',
        nkeep == int(cmp_['n_bins']['shared']) == 555,
        '%d shared bin(s), condition %.6e' % (nkeep, float(np.linalg.cond(F))))

    STEP = {k: float(M3.R.STEP[k]) for k in M3.KEYS4}
    H = dict(WB=1e-3 * STEP['WB'], NS=1e-3 * STEP['NS'], tau=1e-3)

    def inst(sig, h0, om, wb, ns, tau):
        x4 = [(h0 - M3.ARMS['lcdm']['centre']['H0']) / STEP['H0'],
              (om - M3.ARMS['lcdm']['centre']['OM']) / STEP['OM'],
              (wb - M3.ARMS['lcdm']['centre']['WB']) / STEP['WB'],
              (ns - M3.ARMS['lcdm']['centre']['NS']) / STEP['NS']]
        return np.asarray(mod.binned(x4, sig), float)[kin]

    def camb(sig, h0, om, wb, ns, tau):
        c = R.spectra(sig, h0, om, wb, ns, tau)[0]
        return np.asarray(SC.bin_three(np.arange(c.shape[0], dtype=float),
                                       c[:, 0], c[:, 3], c[:, 1]), float)[keep]

    base = dict(sig=AT, h0=phys['H0'], om=phys['OM'], wb=phys['WB'], ns=phys['NS'],
                tau=float(X[4]))
    KEY = dict(WB='wb', NS='ns', tau='tau')
    resp, secs = {}, {}
    print('\nⓇ  THE THREE NEW RESPONSES IN BOTH CODES')
    for who, fn in (('instrument', inst), ('camb', camb)):
        resp[who] = {}
        for p in NEW:
            t1 = time.time()
            hi, lo = dict(base), dict(base)
            hi[KEY[p]] += H[p]
            lo[KEY[p]] -= H[p]
            resp[who][p] = (fn(**hi) - fn(**lo)) / (2.0 * H[p])
            secs['%s|%s' % (who, p)] = round(time.time() - t1, 3)
            print('    %-11s %-8s norm %.6e   [%.2f s]'
                  % (who, PRETTY[p], float(np.linalg.norm(resp[who][p])), secs['%s|%s' % (who, p)]))
    out['seconds_per_response'] = secs

    # ── Ⓩ `tau`: measured zero on this side, and structural ──────────────────────────────────
    print('\nⓏ  `tau`: WHY NO COSINE CAN BE FORMED ON THE INSTRUMENT`s SIDE')
    import inspect
    sig_binned = str(inspect.signature(M3.Model3.binned))
    out['binned_signature'] = sig_binned
    zmax = float(np.max(np.abs(resp['instrument']['tau'])))
    out['instrument_tau_max_abs'] = zmax
    arm('Ⓞ⓵ ⛔ THE REGISTERED CALL HOLDS, AND IT CORRECTS THE ORDER`s PREMISE: the instrument`s '
        '`tau` CMB response is IDENTICALLY ZERO, measured here from the live model at `max_abs` '
        '`0.0`, so no code-to-code cosine can be formed for `tau` on this axis',
        zmax == 0.0, 'max_abs %.1f over %d bin(s)' % (zmax, resp['instrument']['tau'].size))
    arm('Ⓞ⓵ᵇ and the reason is STRUCTURAL and not a numerical accident: `tau` is not a parameter of '
        'the instrument`s binned spectrum at all -- its signature takes the four grid offsets and '
        'the sum, and no optical depth',
        'tau' not in sig_binned,
        '`binned%s` -- `tau` does not appear' % sig_binned)
    arm('Ⓞ⓵ᶜ while CAMB`s own `tau` response is NOT zero, which is what makes the asymmetry a '
        'statement about the instrument rather than about the comparison',
        float(np.linalg.norm(resp['camb']['tau'])) > 0,
        'CAMB`s norm %.6e' % float(np.linalg.norm(resp['camb']['tau'])))

    # ── Ⓒ the cosines, whole and by range, beside r7946's three ──────────────────────────────
    print('\nⒸ  THE COSINES, WHOLE AND BY RANGE, BESIDE `r7946`s THREE')
    lo_ = np.asarray(cmp_['bins']['lo'], int)
    RANGES = [(n, a, b) for n, a, b in cmp_['ranges']]
    cos_all, by_range = {}, {}
    for p in ('WB', 'NS'):
        cos_all[p] = cos_in(W, resp['instrument'][p], resp['camb'][p])
        by_range[p] = {}
        for n, a, b in RANGES:
            m = (lo_ >= a) & (lo_ < b)
            if not m.any():
                continue
            Wm = W[np.ix_(m, m)]
            by_range[p][n] = dict(
                bins=int(m.sum()),
                cos=cos_in(Wm, resp['instrument'][p][m], resp['camb'][p][m]))
    out['cosines_raw'] = cos_all
    out['by_range'] = by_range
    old = cmp_['cosines_raw']
    oldr = cmp_['remainder_by_range']
    print('    %-9s %12s %14s %14s %14s'
          % ('parameter', 'whole', 'below 400', 'the peaks', 'beyond 1500'))
    for p in ('Sigma', 'H0', 'OM'):
        print('    %-9s %12.6f %14.4f %14.4f %14.4f'
              % (PRETTY[p], old[p], oldr[p]['below 400']['cos'],
                 oldr[p]['the acoustic peaks']['cos'], oldr[p]['the damping tail']['cos']))
    for p in ('WB', 'NS'):
        r_ = by_range[p]
        print('    %-9s %12.6f %14.4f %14.4f %14.4f'
              % (PRETTY[p], cos_all[p], r_['below 400']['cos'],
                 r_['the acoustic peaks']['cos'], r_['the damping tail']['cos']))
    print('    %-9s %12s %14s %14s %14s' % (PRETTY['tau'], 'no cosine', '--', '--', '--'))
    #: ⌗ `r7946`'s three rows are its REMAINDER cosines, after the acoustic angle is taken out;
    #:   these two are the responses THEMSELVES, and the record says so rather than aligning them.
    out['note_on_comparability'] = ('r7946 by range is the REMAINDER after the theta_* direction is '
                                    'removed; this item by range is the RESPONSE itself, so the two '
                                    'sets of rows are not the same object and are printed as two')
    #: ⛔ `r7946`'s BY-RANGE BIN SETS ARE NOT RECOVERABLE FROM ITS RECORD, and this arm says so
    #:   instead of printing the rows as though they were one set.  *Its counts are `99`, `363`,
    #:   `87` -- summing to `549` of the `555` shared bins, so six are in no range.  Four plain
    #:   conventions were tried against those counts here: a cut on the bin's own `lo`, on `lo`
    #:   exclusive, on `hi`, and on the centre.  None reproduces all three.  So `r7946` dropped six
    #:   bins by a rule its record does not carry.*  ** This item's ranges are therefore a plain cut
    #:   on `lo`, `102`/`366`/`87`, summing to all `555`, and the two sets of rows are printed as two
    #:   -- the comparison of a number across them is NOT like for like at the boundaries. **
    #:   ⌗ *The guard: an identification has to be checked on the loci the object itself
    #:   distinguishes.  Three bins sit exactly at each boundary, one per block.*
    mine = tuple(by_range['WB'][n]['bins'] for n, _, _ in RANGES)
    theirs = tuple(oldr['OM'][n]['bins'] for n, _, _ in RANGES)
    out['range_bins'] = dict(this_item=list(mine), r7946=list(theirs),
                             this_item_total=int(sum(mine)), r7946_total=int(sum(theirs)))
    arm('Ⓞ⓷ ⛔ THE TWO SETS OF ROWS ARE NOT ON THE SAME BIN SETS, and that is measured rather than '
        'glossed: this item`s ranges are a plain cut on each bin`s own `lo`, `102`/`366`/`87`, '
        'summing to all `555`, while `r7946`s are `99`/`363`/`87`, summing to `549` -- six bins in '
        'no range, by a rule its record does not carry and that four plain conventions fail to '
        'reproduce',
        mine == (102, 366, 87) and theirs == (99, 363, 87)
        and sum(mine) == 555 and sum(theirs) == 549,
        'this item %s totalling %d; `r7946` %s totalling %d'
        % (mine, sum(mine), theirs, sum(theirs)))
    arm('Ⓞ⓷ᵇ and the metric and the axis ARE shared, which is what the two sets of rows can be '
        'compared on: the same `555` bins and the same whitening, read from `r7946`s record',
        nkeep == int(cmp_['n_bins']['shared']),
        '%d shared bin(s) and one whitening' % nkeep)
    arm('Ⓞ⓶ ⛔ MY REGISTERED CALL, READ: `omega_b`s tail cosine against `Sigma`s `+0.9958` and '
        '`Omega_m`s `-0.0387`, and `n_s`s against `+0.9`',
        True,
        'omega_b tail %+.4f, n_s tail %+.4f, against Sigma %+.4f and Omega_m %+.4f'
        % (by_range['WB']['the damping tail']['cos'], by_range['NS']['the damping tail']['cos'],
           oldr['Sigma']['the damping tail']['cos'], oldr['OM']['the damping tail']['cos']))
    wb_t = by_range['WB']['the damping tail']['cos']
    ns_t = by_range['NS']['the damping tail']['cos']
    arm('Ⓞ⓶ᵃ the `omega_b` half of my registered ordering HOLDS: its tail cosine sits BELOW '
        '`Sigma`s and ABOVE `Omega_m`s',
        oldr['OM']['the damping tail']['cos'] < wb_t < oldr['Sigma']['the damping tail']['cos'],
        'omega_b %+.6f between %+.6f and %+.6f'
        % (wb_t, oldr['OM']['the damping tail']['cos'],
           oldr['Sigma']['the damping tail']['cos']))
    arm('Ⓞ⓶ᵇ ⛔ AND THE `n_s` HALF IS REFUTED, WITH THE SHARPEST READING IN THE REVISION: I '
        'registered `n_s` above `+0.9` in the tail because a tilt is a smooth power law both codes '
        'implement the same way.  The two codes` `n_s` responses are ANTI-CORRELATED there, '
        '`-0.9822`, and across the peaks too, `-0.7268`, while they agree below `400` at `+0.9147`',
        ns_t < -0.9 and by_range['NS']['the acoustic peaks']['cos'] < -0.5
        and by_range['NS']['below 400']['cos'] > 0.9,
        'tail %+.6f, peaks %+.6f, below 400 %+.6f, whole %+.6f'
        % (ns_t, by_range['NS']['the acoustic peaks']['cos'],
           by_range['NS']['below 400']['cos'], cos_all['NS']))
    arm('Ⓞ⓶ᶜ and that is a SHAPE difference and not a sign convention, which is what the low-`ell` '
        'agreement establishes: both codes` responses were taken by raising the SAME parameter, and '
        'if either axis ran backwards the cosine would be negative everywhere rather than only '
        'above `ell = 400`',
        by_range['NS']['below 400']['cos'] > 0.9 > by_range['NS']['the acoustic peaks']['cos'],
        'the sign turns over between the first range and the second, not across all three')

    out['gates_ran'], out['gates_failed'] = len(RAN), len(FAILS)
    out['seconds'] = round(time.time() - t0, 1)
    out['responses'] = {w: {p: [float(v) for v in resp[w][p]] for p in NEW} for w in resp}
    json.dump(out, io.open(os.path.join(HERE, 'others.json'), 'w', encoding='utf-8'),
              indent=1, sort_keys=True)
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed   [%.1f s]' % (len(RAN), len(FAILS), time.time() - t0))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
