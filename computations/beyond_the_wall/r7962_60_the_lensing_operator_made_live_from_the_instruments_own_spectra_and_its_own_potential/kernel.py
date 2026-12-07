#!/usr/bin/env python3
"""r7962 (60) item ① part one -- THE KERNEL'S CONVENTIONS ESTABLISHED, AND THE POTENTIAL'S REACH PRICED.

Order `r7961` rules that the live operator is built from the instrument's own unlensed spectra and
its own banked `C_L^phiphi` through `camb.correlations.lensed_cls`.  Two things have to be settled
before a single operator is formed, and both are measurements rather than readings:

  Ⓞ⓵  ** THE KERNEL DOES WHAT ITS DOCSTRING SAYS. **  Given CAMB's own `unlensed_scalar` and its own
       lensing potential at one cosmology, the kernel must land on CAMB's own `lensed_scalar`.  If it
       does not, the conventions are not as documented and nothing built on it could be trusted.

  Ⓞ⓶  ** THE INSTRUMENT'S POTENTIAL IS BANKED ONLY TO `L = 400`. **  (36 log-spaced multipoles per
       node; `r7884_60_*/_legs/pp_full/lcdm_*.json`.)  The kernel's docstring wants a band-limited
       input to `lmax >= 2500`, and the scored mask runs to `ell = 1996`.  So: does truncating the
       potential at `400` change the lensed spectrum where the score reads it?  Measured on CAMB's
       own spectra, where the full potential is available to compare against -- the instrument's
       bank cannot answer this question about itself.

⌗ And because the answer decides the SHAPE of item ①, this module also prices both ways out:
  ⒤ how high the potential must reach for the truncation error to fall under one per cent, which is
     what regenerating the lensing half to reach would have to deliver; and
  ⒤⒤ what the kernel's own `use_lensing_template=True` extrapolation recovers from a `400`-truncated
     input, which is the stated-approximation route.

Nothing in the instrument is touched by this module.  It writes `kernel.json` and nothing else.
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
R23C = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R84 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
PP = os.path.join(R84, '_legs', 'pp_full')
OUT = os.path.join(HERE, 'kernel.json')

sys.path.insert(0, R46)
import compensators as CP                                                      # noqa: E402

M3, SC = CP.M3, CP.SC
sys.path.insert(0, R23C)
import ref555_deg as REFD                                                      # noqa: E402

#: the truncations to scan, in multipole
CUTS = (400, 600, 800, 1000, 1250, 1500, 2000, 2500)
ELL_TAIL = 1500.0
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    import camb
    from camb import correlations

    fp = json.load(io.open(os.path.join(R56, 'fixedpoint.json'), encoding='utf-8'))
    AT = float(fp['fixed_node'])
    ph = fp['physical']['new']
    PT = dict(H0=float(ph['H0']), OM=float(ph['OM']), WB=float(ph['WB']), NS=float(ph['NS']),
              TAU=float(fp['physical']['tau_new']))
    out = dict(revision='r7962', node=60, item=1, part='kernel', point=dict(PT), at=AT,
               camb_version=camb.__version__, cuts=list(CUTS))
    print('\n  the point of record: H0 %.6f, Omega_m %.6f, Sum %.2f' % (PT['H0'], PT['OM'], AT))

    # ── the banked potential's reach, read off the bank itself ─────────────────────────────────
    print('\n  Ⓟ  WHAT THE INSTRUMENT`S OWN POTENTIAL BANK ACTUALLY COVERS')
    print('  ' + '-' * 102)
    files = sorted(glob.glob(os.path.join(PP, 'lcdm_*.json')))
    reach = {}
    for p in files:
        d = json.load(io.open(p, encoding='utf-8'))
        ls = np.asarray(d['ls'], float)
        reach[os.path.basename(p)] = dict(n=int(ls.size), lmin=float(ls.min()), lmax=float(ls.max()))
    lmaxes = sorted({v['lmax'] for v in reach.values()})
    ns = sorted({v['n'] for v in reach.values()})
    out['pp_bank'] = dict(dir=os.path.relpath(PP, BW), files=len(files), lmax_values=lmaxes,
                          point_counts=ns)
    print('    %d `lcdm` file(s); multipole counts %r, top multipole(s) %r'
          % (len(files), ns, lmaxes))
    g('Ⓞ⓶ᵃ the instrument`s own potential is banked to `L = %.0f` on `%d` log-spaced multipoles per '
      'node, `%d` nodes and directions for this arm -- an order of magnitude short of the `2500` the '
      'kernel`s docstring asks for and short of the `1996` the score reads to'
      % (max(lmaxes), max(ns), len(files)),
      max(lmaxes) <= 500.0 and max(ns) <= 64 and len(files) == 16,
      '%d file(s), %d point(s), L up to %.0f' % (len(files), max(ns), max(lmaxes)))

    # ── one CAMB solve: unlensed, lensed, and the potential ───────────────────────────────────
    om_m = PT['OM'] * (PT['H0'] / 100.0) ** 2
    p = REFD._params(AT, PT['H0'], om_m, PT['WB'], PT['NS'], PT['TAU'], 0.0)
    p = REFD._params(AT, PT['H0'], om_m, PT['WB'], PT['NS'], PT['TAU'], p.omnuh2)
    r = camb.get_results(p)
    cls = r.get_cmb_power_spectra(p, CMB_unit='muK',
                                  spectra=['unlensed_scalar', 'lensed_scalar'])
    un = np.asarray(cls['unlensed_scalar'], float)
    le = np.asarray(cls['lensed_scalar'], float)
    #: `raw_cl=False` is the `[L(L+1)]^2 C/2pi` convention the kernel's docstring names
    pot = np.asarray(r.get_lens_potential_cls(lmax=un.shape[0] - 1)[:, 0], float)
    out['shapes'] = dict(unlensed=list(un.shape), lensed=list(le.shape), potential=int(pot.size))
    print('\n  Ⓚ  THE KERNEL AGAINST CAMB`S OWN LENSING')
    print('  ' + '-' * 102)
    print('    unlensed %r, lensed %r, potential %d' % (un.shape, le.shape, pot.size))

    lo = np.asarray(SC.BIN_LO, float)
    hi = np.asarray(SC.BIN_HI, float)
    blk = np.concatenate([np.zeros(SC.NTT), np.ones(SC.NTE), 2 * np.ones(SC.NEE)])
    mod = M3.Model3('lcdm')
    scored = np.asarray(mod.ok, bool) & (blk == 0)
    tail = scored & (lo >= ELL_TAIL)

    def binned_tt(arr):
        ls = np.arange(arr.shape[0], dtype=float)
        return np.asarray(SC.bin_three(ls, arr[:, 0], arr[:, 3], arr[:, 1]), float)

    def rel_on(a, b, mask):
        x, y = binned_tt(a)[mask], binned_tt(b)[mask]
        return float(np.max(np.abs(x / y - 1.0)))

    ker_full = correlations.lensed_cls(un, pot)
    n = min(ker_full.shape[0], le.shape[0])
    err_scored = rel_on(ker_full[:n], le[:n], scored)
    err_tail = rel_on(ker_full[:n], le[:n], tail)
    out['kernel_vs_camb'] = dict(worst_scored=err_scored, worst_tail=err_tail,
                                 n_scored=int(scored.sum()), n_tail=int(tail.sum()))
    print('    the kernel on CAMB`s own unlensed and own potential, against CAMB`s own lensed:')
    print('      worst over the %d scored TT bin(s): %.6e;  over the %d tail bin(s): %.6e'
          % (scored.sum(), err_scored, tail.sum(), err_tail))
    g('Ⓞ⓵ the kernel does what its docstring says: on CAMB`s own unlensed spectrum and CAMB`s own '
      'potential it lands on CAMB`s own lensed spectrum to `%.4f` per cent at worst over the scored '
      'TT bins, so the two conventions -- `l(l+1)/2pi` on the spectra and `[L(L+1)]^2/2pi` on the '
      'potential -- are the ones it documents' % (100.0 * err_scored),
      err_scored < 0.01, 'worst %.6e scored, %.6e tail' % (err_scored, err_tail))

    # ── the truncation scan: how high the potential must reach ────────────────────────────────
    print('\n  Ⓣ  THE TRUNCATION SCAN: WHAT THE POTENTIAL`S REACH COSTS')
    print('  ' + '-' * 102)
    rows = []
    print('    %8s %18s %18s' % ('cut L', 'worst scored', 'worst tail'))
    for c in CUTS:
        cut = pot.copy()
        cut[c + 1:] = 0.0
        k = correlations.lensed_cls(un, cut)
        m = min(k.shape[0], ker_full.shape[0])
        rows.append(dict(cut=int(c), worst_scored=rel_on(k[:m], ker_full[:m], scored),
                         worst_tail=rel_on(k[:m], ker_full[:m], tail)))
        print('    %8d %18.6e %18.6e' % (c, rows[-1]['worst_scored'], rows[-1]['worst_tail']))
    out['truncation'] = rows
    at400 = [q for q in rows if q['cut'] == 400][0]
    enough = [q['cut'] for q in rows if q['worst_scored'] < 0.01]
    out['lowest_cut_under_one_per_cent'] = min(enough) if enough else None
    g('Ⓞ⓶ truncating the potential at the instrument`s banked `L = 400` changes the lensed spectrum '
      'by `%.4f` per cent at worst over the scored TT bins and `%.4f` per cent over the tail, so '
      'the banked reach %s feed the kernel as it stands'
      % (100.0 * at400['worst_scored'], 100.0 * at400['worst_tail'],
         'CANNOT' if at400['worst_scored'] >= 0.01 else 'CAN'),
      at400['worst_scored'] >= 0.01,
      'at L = 400: %.6e scored, %.6e tail; the lowest scanned cut under one per cent is %r'
      % (at400['worst_scored'], at400['worst_tail'], out['lowest_cut_under_one_per_cent']))

    # ── the kernel's own extrapolation, from a 400-truncated input ────────────────────────────
    print('\n  Ⓔ  THE KERNEL`S OWN EXTRAPOLATION, FROM THE BANKED REACH')
    print('  ' + '-' * 102)
    cut400 = pot.copy()
    cut400[401:] = 0.0
    tpl = correlations.lensed_cls(un[:401], cut400[:401], lmax=2500,
                                 use_lensing_template=True)
    m = min(tpl.shape[0], ker_full.shape[0])
    tpl_scored = rel_on(tpl[:m], ker_full[:m], scored & (lo <= m - 1) & (hi <= m - 1))
    out['template_route'] = dict(worst_scored=tpl_scored, lmax_returned=int(tpl.shape[0] - 1))
    print('    `use_lensing_template=True` on a `400`-truncated input: worst %.6e over the scored '
          'bins it covers, returning to L = %d' % (tpl_scored, tpl.shape[0] - 1))
    g('Ⓞ⓶ᵇ and the kernel`s own extrapolation does not rescue the banked reach either: from a '
      '`400`-truncated input it is out by `%.4f` per cent at worst, because it extrapolates the '
      'spectra as well as the potential and there is nothing above `400` to extrapolate FROM'
      % (100.0 * tpl_scored),
      tpl_scored > at400['worst_scored'] * 0.1,
      'template route %.6e against the bare truncation`s %.6e'
      % (tpl_scored, at400['worst_scored']))

    out['ran'], out['failed'] = list(RAN), list(FAILS)
    out['seconds'] = round(time.time() - t0, 1)
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d check(s), %d failed   [%.1f s] -> %s'
          % (len(RAN), len(FAILS), time.time() - t0, os.path.basename(OUT)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
