# -*- coding: utf-8 -*-
"""r8008 (60) item ② — THE MINIMAL REMEDY: THE EIGHT DIRECTIONS RE-SOLVED AT Σ = 0.30.

Order `r8007` (69) ②, as `r8009` extends it: *your eight directions re-solved at `Σ = 0.30` for
each arm (lcdm polarisation and lensing), with `g` and `h` linear in `Σ` between `0` and `0.30`,
and anything above `0.45` reported as extrapolated; then read the limit, `Σ_min` and both halves
with the remedied response, BOTH unbounded and bounded to the hull, and compare with `46.55`.*

⛭ ** WHAT IS LINEAR IN Σ IS THE CORRECTION, NOT THE COEFFICIENT. **  `model3` already gives each
`g_k` and `h_k` a `Σ`-dependence -- the `Σ = 0` direction spectra binned through the operator AT
each sum.  What `cc66`'s `r8005` found missing is the part that dependence cannot carry: the
direction's own spectrum re-solved at a nonzero sum.  So the remedy is

    g_k(s)  ->  g_k(s) + w(s) · [ g_k^(0.30) - g_k(0.30) ]        w(s) = clip(s / 0.30, 0, 1)

and the same for `h_k`.  *At `s = 0` the correction is identically zero, which is where the landed
construction is exact by its own gate; at `s = 0.30` it is exactly the re-solved coefficient; and
in between it is linear in `Σ`, which is what the order asks for.  Above `0.30` the correction is
HELD at its measured value rather than extrapolated in `Σ`, and above `0.45` every reading is
reported as extrapolated.*

⛭ ** THE LENSING HALF'S RESPONSE HAS NO Σ-DEPENDENCE AT ALL TO BEGIN WITH. **  `model6.pp_shape`
forms `pp_g` and `pp_h` ONCE, from the `Σ = 0` points (`model6.py:139-148`), and applies them at
every sum.  So on that half the same formula applies with `pp_g_k(s) = pp_g_k` constant, and the
remedy gives it a `Σ`-dependence it did not have.

⌗ The `NS` directions carry their own tilt, so their primordial factor differs from the base's --
  exactly as in the landed construction, since both are ratios to the base at the SAME sum.  That
  is stated rather than corrected, because correcting it would change the landed path too.

    NODE=60 python3 _remedy.py          writes `remedy.json`
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
BW = os.path.dirname(HERE)

import _box as B                                                             # noqa: E402

#: the two banks this revision solved, keyed by configuration
POL30 = os.path.join(BW, 'bank', 'pol_grid_bvel1_nuhier_dirs_S030_r8008')
PP30 = os.path.join(BW, 'bank',
                    'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_dirs_S030_r8008')
SREF = 0.30
EXTRAPOLATED_ABOVE = 0.45
KEYS4 = ('H0', 'OM', 'WB', 'NS')

FAILS, RAN = [], []


def g(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('\n        %s' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return ok


def weight(s):
    return float(min(max(float(s) / SREF, 0.0), 1.0))


def cmb_coeffs_at_030(M3, mod):
    """`g` and `h` at `Σ = 0.30` from the eight points solved THERE, by model3's own construction"""
    base30 = M3._load('lcdm', 'S030')
    ops = M3.operators_at(SREF)
    b = M3._bin_through(ops, *base30)[mod.cmb.ok]
    out_g, out_h = {}, {}
    for k in KEYS4:
        p = _load_pol(POL30, 'lcdm', '%sp_S030' % k)
        m = _load_pol(POL30, 'lcdm', '%sm_S030' % k)
        ops_p = M3.operators_at(SREF, {k: +1.0}) if M3.LIVELENS else ops
        ops_m = M3.operators_at(SREF, {k: -1.0}) if M3.LIVELENS else ops
        mp = M3._bin_through(ops_p, *p)[mod.cmb.ok]
        mm = M3._bin_through(ops_m, *m)[mod.cmb.ok]
        out_g[k] = (mp - mm) / 2.0
        out_h[k] = mp - 2 * b + mm
    return out_g, out_h, b


def _load_pol(d, arm, tag):
    z = np.load(os.path.join(d, '%s_%s.npz' % (arm, tag)), allow_pickle=True)
    return (np.asarray(z['ls'], float), np.asarray(z['Dl'], float),
            np.asarray(z['Dl_TE'], float), np.asarray(z['Dl_EE'], float))


def _load_pp(d, arm, tag):
    with io.open(os.path.join(d, '%s_%s.json' % (arm, tag)), encoding='utf-8') as fh:
        return np.asarray(json.load(fh)['bandpowers'], float)


def pp_coeffs_at_030(mod, pp_base30):
    """`pp_g` and `pp_h` at `Σ = 0.30`, by model6's own construction on the new points"""
    out_g, out_h = {}, {}
    for k in KEYS4:
        p = _load_pp(PP30, 'lcdm', '%sp_S030' % k)
        m = _load_pp(PP30, 'lcdm', '%sm_S030' % k)
        out_g[k] = (p - m) / 2.0 / pp_base30
        out_h[k] = (p - 2.0 * pp_base30 + m) / pp_base30
    return out_g, out_h


def remedy(mod, M3):
    """patch the model IN PLACE and return what was changed, so the change is inspectable"""
    g30, h30, _b = cmb_coeffs_at_030(M3, mod)
    g_old, h_old = dict(mod.cmb.g), dict(mod.cmb.h)
    dg = {k: np.asarray(g30[k], float) - np.asarray(g_old[k](SREF), float) for k in KEYS4}
    dh = {k: np.asarray(h30[k], float) - np.asarray(h_old[k](SREF), float) for k in KEYS4}

    def _mk(f, d):
        return lambda s, _f=f, _d=d: np.asarray(_f(max(float(s), 0.0)), float) \
            + weight(s) * _d
    mod.cmb.g = {k: _mk(g_old[k], dg[k]) for k in KEYS4}
    mod.cmb.h = {k: _mk(h_old[k], dh[k]) for k in KEYS4}

    pp_base30 = np.asarray(mod.pp_base(SREF), float)
    ppg30, pph30 = pp_coeffs_at_030(mod, pp_base30)
    ppg_old, pph_old = dict(mod.pp_g), dict(mod.pp_h)
    dppg = {k: ppg30[k] - ppg_old[k] for k in KEYS4}
    dpph = {k: pph30[k] - pph_old[k] for k in KEYS4}

    def pp_shape(x4, sum_ev, _m=mod, _g=ppg_old, _h=pph_old, _dg=dppg, _dh=dpph):
        s = float(np.clip(sum_ev, _m.s_lo, _m.s_hi))
        base = _m.pp_base(s)
        w = weight(s)
        fac = np.ones_like(base)
        for j, k in enumerate(KEYS4):
            gk = _g[k] + w * _dg[k]
            hk = _h[k] + w * _dh[k]
            fac = fac + gk * x4[j] + 0.5 * hk * x4[j] ** 2
        return base * fac
    mod.pp_shape = pp_shape
    return dict(cmb_dg={k: float(np.max(np.abs(dg[k]))) for k in KEYS4},
                cmb_dh={k: float(np.max(np.abs(dh[k]))) for k in KEYS4},
                pp_dg={k: float(np.max(np.abs(dppg[k]))) for k in KEYS4},
                pp_dh={k: float(np.max(np.abs(dpph[k]))) for k in KEYS4})


def main():
    import limits_nuhier as LN                                               # noqa: E402
    print(__doc__)
    print('=' * 104)
    for d, what in ((POL30, 'polarisation'), (PP30, 'lensing')):
        n = len(glob.glob(os.path.join(d, 'lcdm_*p_S030.*'))) \
            + len(glob.glob(os.path.join(d, 'lcdm_*m_S030.*')))
        print('  the %s eight: %d point file(s) present' % (what, n))

    os.makedirs(B.WORK, exist_ok=True)
    LN.CARRY_POL = os.path.join(LN.BANK, B.BANKS['carry_pol'])
    LN.CARRY_PP = os.path.join(LN.BANK, B.BANKS['carry_pp'])
    LN.NEW_POL = os.path.join(LN.BANK, B.BANKS['new_pol'])
    LN.NEW_PP = os.path.join(LN.BANK, B.BANKS['new_pp'])
    LN.WORK = B.WORK
    LN.OUT_POL = os.path.join(B.WORK, 'pol_full')
    LN.OUT_PP = os.path.join(B.WORK, 'pp_full')
    os.environ['POL_DIR'] = LN.OUT_POL
    os.environ['PPGRID'] = LN.OUT_PP
    man = LN.assemble()
    print('  the grid assembled: %d carried, %d new' % (len(man['carried']), len(man['new'])))

    sys.path.insert(0, B.R7846)
    import model6 as M6                                                      # noqa: E402
    import model3 as M3                                                      # noqa: E402
    sys.path.insert(0, B.R7870)
    import envelope_closed as EC                                             # noqa: E402
    B.M6 = M6

    def _mod():
        m = M6.Model6('lcdm')
        raw = m.amp_cmb
        m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
        return m

    plain, fixed = _mod(), _mod()
    moved = remedy(fixed, M3)

    rec = {'revision': 'r8008', 'item': '② the minimal remedy, 16 solves',
           'banks': B.BANKS, 'pol30': os.path.basename(POL30), 'pp30': os.path.basename(PP30),
           'sref': SREF, 'extrapolated_above': EXTRAPOLATED_ABOVE, 'moved': moved,
           'halves': {}, 'whole': {}}

    # ── Ⓡᵃ at Σ = 0 the remedy is identically inert, which is where the landed path is exact ────
    x0 = [0.3566, -0.5766, 0.0402, -0.0421]
    a = float(plain.cmb.chi2_cmb(x0, 0.0))
    b = float(fixed.cmb.chi2_cmb(x0, 0.0))
    g('⛭ Ⓡᵃ ** AT `Σ = 0` THE REMEDY IS IDENTICALLY INERT **, because the correction is weighted '
      'by `Σ/0.30` and the landed construction is exact there by its own gate',
      a == b, 'plain %.10f against remedied %.10f' % (a, b))

    # ── Ⓡᵇ at Σ = 0.30 the series reproduces the bank's own re-solved point at v = +1 ───────────
    worst = 0.0
    for j, k in enumerate(KEYS4):
        v = [0.0, 0.0, 0.0, 0.0]
        v[j] = 1.0
        m_series = np.asarray(fixed.cmb.binned(v, SREF), float)
        p = _load_pol(POL30, 'lcdm', '%sp_S030' % k)
        ops_p = M3.operators_at(SREF, {k: +1.0}) if M3.LIVELENS else M3.operators_at(SREF)
        m_bank = np.asarray(M3._bin_through(ops_p, *p), float)[fixed.cmb.ok]
        den = np.maximum(np.abs(m_bank), 1e-300)
        worst = max(worst, float(np.max(np.abs(m_series - m_bank) / den)))
    g('⛭ Ⓡᵇ ** AND AT `Σ = 0.30` THE SERIES RETURNS EACH RE-SOLVED POINT AT `v = +1` **, to `1e-12` '
      'relative -- the same identity `check_model_units` asserts at `Σ = 0`, now at the sum the '
      'directions were re-solved at',
      worst < 1e-12, 'worst relative miss over the four directions: %.3e' % worst)

    # ── the reads ───────────────────────────────────────────────────────────────────────────────
    import lensing_like as LL                                                # noqa: E402
    for bound in ('none', 'hull'):
        rec['halves'][bound] = {}
        for which in ('cmb', 'lens'):
            h = B.Half(fixed, which, LL, bound=bound)
            rec['halves'][bound][which] = EC.closed_envelope(
                h, 'THE %s HALF, REMEDIED, BOUND = %s' % (which.upper(), bound.upper()))
        w = B.Whole(fixed, bound=bound)
        rec['whole'][bound] = EC.closed_envelope(
            w, 'THE FULL SCORE, REMEDIED, BOUND = %s' % bound.upper())

    print('\n  THE REMEDIED READS, AGAINST THE REFERENCE`S 46.55 meV ON THIS LADDER')
    print('  ' + '-' * 104)
    for bound in ('none', 'hull'):
        for which in ('cmb', 'lens'):
            q = rec['halves'][bound][which]
            print('    %-5s %-5s  crossing %14s meV   Sigma_min %.3f eV'
                  % (bound, which, ('%.4f' % q['crossing_meV']) if q['crossing_meV'] is not None
                     else 'none in range', q['min_at']))
        q = rec['whole'][bound]
        print('    %-5s WHOLE  crossing %14s meV   Sigma_min %.3f eV'
              % (bound, ('%.4f' % q['crossing_meV']) if q['crossing_meV'] is not None
                 else 'none in range', q['min_at']))

    #: ⛔ every node above 0.45 is EXTRAPOLATED in the correction and is marked so, not dropped
    for bound in ('none', 'hull'):
        for d in (rec['halves'][bound]['cmb'], rec['halves'][bound]['lens'], rec['whole'][bound]):
            d['extrapolated_nodes'] = [float(s) for s in d['sums'] if s > EXTRAPOLATED_ABOVE]

    with io.open(os.path.join(HERE, 'remedy.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  %d check(s) ran, %d failed%s'
          % (len(RAN), len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.path.insert(0, B.R7884)
    sys.exit(main())
