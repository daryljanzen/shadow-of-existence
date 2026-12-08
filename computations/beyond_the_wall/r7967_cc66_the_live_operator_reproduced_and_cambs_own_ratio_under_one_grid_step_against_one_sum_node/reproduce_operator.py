#!/usr/bin/env python3
"""r7967 (cc66) item 41(2) -- 60's LIVE OPERATOR REPRODUCED, WITH MY OWN KERNEL AND MY OWN READER.

Order `r7967` 41(2): at one node, apply this seat's validated kernel (lmax 4000) to the instrument's
banked unlensed spectra and its extended C_L^phiphi, and compare with 60's banked operator TO
ROUND-OFF.  Check the bank against 60's pinned digest.

** NOTHING HERE IMPORTS 60's live_operator.py. **  That is the whole point: a reproduction that
imports the thing being reproduced proves only that one copy agrees with itself.  60's two axis
RULES are taken as stated -- they are measured findings of its own and not mine to re-choose -- but
every line that applies them here is written from its prose, and the comparison is against its
banked `live_ratio_grid.npz`.

THE NODE is S000, the reference node, where 69's own summary says the operator is the kernel on that
node's own banked spectra and potential to exactly 0.0.

Registered bars (PREDICTION.md, committed alone at 6c0f06ebe before this file existed):
  A1  worst scale-relative deviation against 60's banked operator below 1e-10
  A2  the bank reproduces r7958's pinned digest b871809e..., by 60's own reduction
  A4  the bar is FAILABLE: perturbing my input by one part in 1e6 moves it above 1e-10
"""
import glob
import hashlib
import io
import json
import os
import subprocess
import sys
import time

import numpy as np
from scipy.interpolate import CubicSpline

import camb
from camb.correlations import lensed_cls

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
OUT = os.path.join(HERE, 'reproduce_operator.json')

LMAX = 4000
TAG = 'S000'
#: r7958's own pinned digest, written here as a literal so the receipt can pin it
PINNED_DIGEST = 'b871809ed80e558303929d1f9dcecb891d87a7bc96d11cc890f4427bd6f77daa'
#: the reference's six constants, as 60's live_operator.py:57 holds them
H0, OMBH2, OM, TAU, AS, NS = 67.40, 0.02237, 0.3150, 0.054, 2.1e-9, 0.965
#: 60's own neutrino divisor, as its live_operator.py:54 holds it
DIV = 93.14

_FAILS, _RAN = [], []


def g(label, ok, extra=''):
    _RAN.append(label)
    if not ok:
        _FAILS.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  -- ' + extra) if extra else ''),
          flush=True)


# ── Ⓐ⓶ the bank's digest, by 60's OWN reduction ───────────────────────────────────────────────
def bank_digest():
    """60's own reduction over its tracked bank files: sha256 of '<path> <sha256>\\n' sorted by path

    ⛭ This is `r7958`'s construction and `r7957` already reproduced it over 96 tracked files; it is
    re-run here because 41(2)'s own instruction is to CHECK the bank, not to trust a past check.
    """
    r58 = glob.glob(os.path.join(BW, 'r7958_60_*'))[0]
    rec = json.load(io.open(os.path.join(r58, 'bank.json'), encoding='utf-8'))
    man = rec['manifest']
    if not isinstance(man, dict):
        return None, 0, 'manifest is not a path->sha map'
    h = hashlib.sha256(''.join('%s %s\n' % (k, man[k]) for k in sorted(man)).encode())
    return h.hexdigest(), len(man), ''


def manifest_matches_disk():
    """every path in 60's manifest still hashes to what the manifest says, in THIS checkout"""
    r58 = glob.glob(os.path.join(BW, 'r7958_60_*'))[0]
    man = json.load(io.open(os.path.join(r58, 'bank.json'), encoding='utf-8'))['manifest']
    #: ⛔ THE MANIFEST'S PATHS ARE RELATIVE TO `_legs/`, NOT TO THE REPOSITORY ROOT, AND THE FIRST
    #: VERSION OF THIS FUNCTION RESOLVED THEM AGAINST THE ROOT.  Every path then came back NOT
    #: FOUND, `bad` stayed empty, and the arm PASSED on having measured nothing -- the exact shape
    #: of defect this seat has been catching in other people's gates all pass.  The arm now returns
    #: the checked count and fails unless it equals the manifest's size.
    legs = os.path.join(glob.glob(os.path.join(BW, 'r7884_60_*'))[0], '_legs')
    bad, missing, checked = [], [], 0
    for rel, want in sorted(man.items()):
        cand = os.path.join(legs, rel)
        if os.path.exists(cand):
            checked += 1
            if hashlib.sha256(io.open(cand, 'rb').read()).hexdigest() != want:
                bad.append(rel)
        else:
            missing.append(rel)
    return len(man), bad, missing, checked


# ── the two banks at this node ─────────────────────────────────────────────────────────────────
def banked_unlensed(tag):
    p = glob.glob(os.path.join(BW, 'r7884_60_*', '_legs', 'pol_full', 'lcdm_%s.npz' % tag))[0]
    z = np.load(p, allow_pickle=True)
    return (os.path.relpath(p, BW), np.asarray(z['ls'], float),
            {0: np.asarray(z['Dl'], float), 1: np.asarray(z['Dl_EE'], float),
             3: np.asarray(z['Dl_TE'], float)})


def banked_potential(tag):
    """the extended, NORMALISED potential: [L(L+1)]^2 C_L^phiphi / 2pi, which is what the kernel wants"""
    pf = os.path.join(BW, glob.glob(os.path.join(BW, 'r7966_60_*'))[0], 'pp_L2500',
                      'lcdm_%s.json' % tag)
    pf = os.path.join(glob.glob(os.path.join(BW, 'r7966_60_*'))[0], 'pp_L2500', 'lcdm_%s.json' % tag)
    if not os.path.exists(pf):
        pf = glob.glob(os.path.join(BW, 'r7964_60_*', 'extended_L2500.json'))[0]
    rec = json.load(io.open(pf, encoding='utf-8'))
    return (os.path.relpath(pf, BW), np.asarray(rec['ls'], float),
            np.asarray(rec['cl_normalised_LL1_squared_over_2pi'], float),
            rec.get('bank_sha256'))


def camb_dense():
    """CAMB's own dense unlensed spectra and its own potential at THIS point's cosmology

    ⛔⛭ ** THE ACCURACY AND THE UNITS ARE PART OF 60's RULE, NOT A FREE CHOICE OF MINE, AND THE
    FIRST VERSION OF THIS FUNCTION GOT BOTH WRONG. **  60's rule is "CAMB's own shape at this
    point's cosmology, rescaled to join", so what CAMB is asked for IS the rule.  I first called it
    with `lens_potential_accuracy=1` and `CMB_unit=None` against 60's `4` and `'muK'`, and the
    comparison came back `1.542522e-02` -- with its worst at `l = 4000`, the very top of the axis,
    and UNMOVED by perturbing the banked input.  *That signature is what identified it: a deviation
    that sits entirely in the EXTENSION region, above the bank's own `1996`, and that does not
    respond to the bank, is not a reproduction failure -- it is a different extension.*
    """
    h = H0 / 100.0
    onuh2 = 0.0 / DIV
    omch2 = OM * h ** 2 - OMBH2 - onuh2
    kw = dict(H0=H0, ombh2=OMBH2, omch2=omch2, omk=0, tau=TAU, As=AS, ns=NS,
              lmax=LMAX, lens_potential_accuracy=4)
    p = camb.set_params(mnu=0.0, num_massive_neutrinos=0, **kw)
    r = camb.get_results(p)
    cl = r.get_cmb_power_spectra(p, CMB_unit='muK', lmax=LMAX, raw_cl=False)
    return (np.array(cl['unlensed_scalar'], float),
            np.array(r.get_lens_potential_cls(lmax=LMAX), float)[:, 0])


# ── 60's two axis rules, WRITTEN FROM ITS PROSE ────────────────────────────────────────────────
def dense_spectra(ls_b, cols_b, camb_un):
    """cubic spline in log l across the bank's own axis; outside it CAMB's shape rescaled to join"""
    out = np.zeros((LMAX + 1, 4), float)
    ls = np.arange(LMAX + 1, dtype=float)
    lo, hi = float(ls_b[0]), float(ls_b[-1])
    inside = (ls >= lo) & (ls <= hi)
    for col, y in cols_b.items():
        out[inside, col] = CubicSpline(np.log(ls_b), y)(np.log(ls[inside]))
        for below, lim, edge in ((True, lo, y[0]), (False, hi, y[-1])):
            m = (ls < lo) if below else (ls > hi)
            ref = camb_un[int(lim), col]
            out[m, col] = camb_un[m, col] * ((edge / ref) if abs(ref) > 0 else 0.0)
    out[:2, :] = 0.0
    return out


def dense_potential(ls_p, cl_norm, camb_pp):
    """spline in log-log across the bank's own reach; outside it CAMB's shape rescaled to join"""
    out = np.zeros(LMAX + 1, float)
    ls = np.arange(LMAX + 1, dtype=float)
    lo, hi = float(ls_p[0]), float(ls_p[-1])
    inside = (ls >= lo) & (ls <= hi)
    y = np.asarray(cl_norm, float)
    sp = CubicSpline(np.log(ls_p), np.log(np.maximum(y, 1e-300)))
    out[inside] = np.exp(sp(np.log(ls[inside])))
    for below, lim, edge in ((True, lo, y[0]), (False, hi, y[-1])):
        m = (ls < lo) if below else (ls > hi)
        ref = camb_pp[int(lim)]
        out[m] = camb_pp[m] * ((edge / ref) if abs(ref) > 0 else 0.0)
    out[:2] = 0.0
    return out


def operator(un_dense, clpp_dense):
    """the three objects: RATIO_TT, RATIO_EE and the additive dimensionless TE"""
    le = np.array(lensed_cls(un_dense, clpp_dense), float)
    n = min(len(le), len(un_dense))
    tt_u, ee_u, te_u = un_dense[:n, 0], un_dense[:n, 1], un_dense[:n, 3]
    with np.errstate(divide='ignore', invalid='ignore'):
        rtt = np.where(tt_u > 0, le[:n, 0] / tt_u, 1.0)
        ree = np.where(ee_u > 0, le[:n, 1] / ee_u, 1.0)
        cte = np.where(tt_u > 0, (le[:n, 3] - te_u) / tt_u, 0.0)
    return (np.nan_to_num(rtt, nan=1.0, posinf=1.0, neginf=1.0),
            np.nan_to_num(ree, nan=1.0, posinf=1.0, neginf=1.0),
            np.nan_to_num(cte, nan=0.0, posinf=0.0, neginf=0.0))


def scale_relative(mine, theirs):
    """worst |mine - theirs| divided by the RMS of theirs -- the scale-relative bar r7961 registered"""
    d = np.abs(np.asarray(mine, float) - np.asarray(theirs, float))
    rms = float(np.sqrt(np.mean(np.asarray(theirs, float) ** 2)))
    return (float(d.max() / rms) if rms > 0 else float('inf')), rms, int(np.argmax(d))


def main():
    t0 = time.time()
    rec = dict(item=2, node='cc66', revision='r7967', tag=TAG, lmax=LMAX)

    print()
    print('  Ⓐ  THE BANK, AGAINST 60`s PINNED DIGEST')
    print('  ' + '-' * 100)
    dig, n_man, why = bank_digest()
    rec.update(bank_digest=dig, bank_manifest_files=n_man, pinned_digest=PINNED_DIGEST)
    g('Ⓐ⓶ the digest over `60``s tracked bank files, by `60``s own reduction over %d file(s), is '
      '`%s`, which is `r7958``s pinned `bank_digest`' % (n_man, (dig or '')[:16]),
      dig == PINNED_DIGEST, why or ('pinned %s' % PINNED_DIGEST[:16]))
    if dig != PINNED_DIGEST:
        print('\n  ⛔ NOT EVALUABLE: the bank is not the pinned one, so no number is produced '
              'against it.  This is the registered refusal, not a failure to compute.')
        json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
        return 1
    n_man2, bad, missing, checked = manifest_matches_disk()
    rec.update(manifest_bad=bad, manifest_missing=len(missing), manifest_checked=checked)
    g('Ⓐ⓶b and all %d of those %d path(s) were FOUND and still hash to what the manifest says in '
      'THIS checkout -- %d differing, %d not found. ⛔ The arm requires the found count to equal '
      'the manifest size, so it cannot pass by measuring nothing'
      % (checked, n_man2, len(bad), len(missing)),
      checked == n_man2 and not bad,
      ('differing: %s' % bad[:3]) if bad else ('missing: %s' % missing[:3] if missing else ''))

    print()
    print('  Ⓑ  THE TWO BANKS AT THIS NODE, AND 60`s TWO AXIS RULES APPLIED FROM ITS PROSE')
    print('  ' + '-' * 100)
    sp_path, ls_b, cols = banked_unlensed(TAG)
    pp_path, ls_p, cl_norm, pp_sha = banked_potential(TAG)
    rec.update(spectra=sp_path, potential=pp_path, potential_bank_sha256=pp_sha,
               bank_axis=[float(ls_b[0]), float(ls_b[-1])], n_bank=int(ls_b.size),
               potential_reach=[float(ls_p[0]), float(ls_p[-1])], n_potential=int(ls_p.size))
    g('Ⓑ⓵ the instrument`s banked unlensed TT/EE/TE at this node spans l = %g..%g on %d multipole(s), '
      'and its extended potential spans L = %g..%g on %d'
      % (ls_b[0], ls_b[-1], ls_b.size, ls_p[0], ls_p[-1], ls_p.size),
      ls_b.size > 0 and ls_p.size > 0
      and (float(ls_b[0]), float(ls_b[-1])) == (100.0, 1996.0)
      and (float(ls_p[0]), float(ls_p[-1])) == (8.0, 2500.0))

    camb_un, camb_pp = camb_dense()
    un = dense_spectra(ls_b, cols, camb_un)
    pp = dense_potential(ls_p, cl_norm, camb_pp)
    rec['solves'] = 1
    g('Ⓑ⓶ the dense axis is built to `%d` -- headroom IN THE INPUTS, which is what `㊶ ①` '
      'established as the setting, the scored range still ending at `%g`' % (LMAX, ls_b[-1]),
      un.shape == (LMAX + 1, 4) and pp.shape == (LMAX + 1,))

    rtt, ree, cte = operator(un, pp)

    print()
    print('  Ⓒ  AGAINST 60`s BANKED OPERATOR, SCALE-RELATIVE')
    print('  ' + '-' * 100)
    zp = os.path.join(glob.glob(os.path.join(BW, 'r7966_60_*'))[0], 'live_ratio_grid.npz')
    z = np.load(zp, allow_pickle=True)
    i = int(np.where(np.asarray(z['tags']) == TAG)[0][0])
    rec['against'] = os.path.relpath(zp, BW)
    worst = {}
    for name, mine, theirs in (('ratio_tt', rtt, z['ratio_tt'][i]),
                               ('ratio_ee', ree, z['ratio_ee'][i]),
                               ('dte_over_tt', cte, z['dte_over_tt'][i])):
        n = min(len(mine), len(theirs))
        w, rms, where = scale_relative(mine[:n], theirs[:n])
        worst[name] = dict(worst_over_rms=w, rms=rms, at_l=where, n=n)
        print('    %-12s worst/RMS = %.6e   (RMS %.6e, at l = %d, over %d multipole(s))'
              % (name, w, rms, where, n))
    rec['worst'] = worst
    overall = max(v['worst_over_rms'] for v in worst.values())
    rec['worst_overall'] = overall
    g('Ⓐ⓵ ⇒ the worst scale-relative deviation across all three objects is `%.6e`, against the '
      'bar of `1e-10` registered at `r7961` before this operator existed' % overall,
      overall < 1e-10, 'exactly zero on every object' if overall == 0.0 else '')

    print()
    print('  Ⓓ  AND THE BAR IS FAILABLE, MEASURED AND NOT ASSERTED')
    print('  ' + '-' * 100)
    pert = dict(cols)
    pert[0] = cols[0] * (1.0 + 1e-6)
    un_p = dense_spectra(ls_b, pert, camb_un)
    rtt_p, ree_p, cte_p = operator(un_p, pp)
    wp = max(scale_relative(a[:len(b)], b)[0] for a, b in
             ((rtt_p, z['ratio_tt'][i]), (ree_p, z['ratio_ee'][i]), (cte_p, z['dte_over_tt'][i])))
    rec['perturbed_worst_overall'] = wp
    rec['perturbation'] = 'banked TT scaled by 1 + 1e-6'
    g('Ⓐ⓸ perturbing the banked TT by one part in `1e6` moves the worst to `%.6e`, which is above '
      'the bar -- so the comparison measures the input and is not insensitive' % wp,
      wp > 1e-10, 'ratio to the unperturbed worst: %s'
      % ('infinite (unperturbed is exactly 0)' if overall == 0 else '%.3e' % (wp / overall)))

    rec['seconds'] = time.time() - t0
    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print()
    print('  %d arm(s) ran, %d failed, %.1fs -> %s'
          % (len(_RAN), len(_FAILS), time.time() - t0, os.path.basename(OUT)))
    return 1 if _FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
