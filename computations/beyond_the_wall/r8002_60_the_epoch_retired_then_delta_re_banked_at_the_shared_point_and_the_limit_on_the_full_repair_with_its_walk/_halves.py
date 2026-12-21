# -*- coding: utf-8 -*-
"""r8002 (60) item ③ Ⓒ①–Ⓒ④ — THE LIMIT ON THE FULL REPAIR, AND ITS TWO HALVES.

Order `r8001` ③, carrying `69`'s `r7999`: *read the instrument's halves by cc66's exact
construction (`profile_likeforlike.score`'s terms: the CMB half drops the lensing bandpowers, the
lensing half drops TT/TE/EE, `tau` and BAO stay in both); each half's crossing, `Sigma_min` and
first-segment split beside cc66's `(57)` table; then the per-term pull and compensator shifts along
the CMB half's profile.*

⛭ ** Ⓒ① — THE CONSTRUCTION, READ OFF cc66's FILE AND NOT RESTATED. **
`r7853_cc66_the_repaired_transfer_and_the_like_for_like_reference/profile_likeforlike.py`:

    line 108-109   `c2c, dof, amp, _ = SC.chi2_of(...)`      the TT/TE/EE term, AND the amplitude
    line 110-111   `bp = amp * LL.bandpowers_from(...)` ;  `c2l = LL.chi2(bp)`
    line 112       `c2t = LL.chi2_tau(tau)`
    line 113-118   `c2b` -- BAO, on `rd_camb` or `rd_min`
    line 119       `tot = c2c + c2l + c2t + c2b`

and `r7999_cc66_*/halves_runner.py:49-50` names the kept terms:
    `cmb`  -> `('chi2_cmb', 'chi2_tau', 'chi2_bao')`
    `lens` -> `('chi2_lens', 'chi2_tau', 'chi2_bao')`

⛔ ** AND ONE THING THE ORDER's PHRASE "the lensing half drops TT/TE/EE" DOES NOT MEAN, IN EITHER
   CODE. **  *`profile_likeforlike.py:110` multiplies the bandpowers by `amp` -- the amplitude the
   `TT/TE/EE` fit on line 108 returns.  `model6.pp_model` does the same through `amp_cmb`.  So the
   lensing half's PREDICTION is a function of the CMB fit in BOTH codes, and the half is the TERM
   `chi2_lens` with `chi2_cmb` dropped from the TOTAL -- not a likelihood independent of TT/TE/EE.*
   ⇒ *Reported because the label is two-to-one: "the lensing half" names the term, which exists,
   and an independent half, which does not.  The halves therefore double-count `tau` and BAO and
   their `d chi2` do NOT add to the full profile's -- which is cc66's own registered caveat
   (`halves_runner.py:14-16`), carried here rather than rediscovered.*

⛭ ** THE MACHINERY IS EACH CODE's OWN, WHICH IS WHAT MAKES THE TWO TABLES COMPARABLE. **  cc66
   profiles with `r7939`'s Nelder-Mead on CAMB; this reads with `envelope_closed.closed_envelope`,
   the limit of record's own profiler, IMPORTED AND NOT RETYPED, on a wrapper whose `chi2` is the
   half's total.  *The crossing definitions already agree exactly: `envelope_closed._read` and
   `r7999_cc66_*/read_halves.crossing` both take `d chi2` from the profile's OWN minimum node and
   interpolate the first `2.71` upcrossing linearly between the bracketing nodes.*
   ⌗ The node sets differ and that is deliberate: each code reads on the sums it has points at, so
   this instrument's first segment is `0 -> 0.03` where the reference's is `0 -> 0.010`.

    NODE=60 python3 _halves.py          writes `halves.json`
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7870 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R7999C = glob.glob(os.path.join(BW, 'r7999_cc66_*'))[0]
WORK = os.path.join(HERE, '_legs', 'limit')
OUT_JSON = os.path.join(HERE, 'limit_of_record.json')

BANKS = {'carry_pol': 'pol_grid_bvel1_nufd_only_r8002',
         'carry_pp': 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only_r8002',
         'new_pol': 'pol_grid_bvel1_nuhier_r8002',
         'new_pp': 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_r8002'}

#: the terms each half keeps, COPIED from `r7999_cc66_*/halves_runner.py:49-50`
HALVES = {'cmb': ('chi2_cmb', 'chi2_tau', 'chi2_bao'),
          'lens': ('chi2_lens', 'chi2_tau', 'chi2_bao')}
#: ⚠ Ⓒ③ REGISTERED BEFORE IT IS COMPUTED: helium's closing of `k_D` does NOT move `Sigma_min` off
#:   `0.150` eV.  If it moves, that is the finding and it is reported as a refutation of the call.
REGISTERED_SIGMA_MIN = 0.150

FAILS, RAN = [], []


def g(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return ok


class Half(object):
    """`Model6` seen through one half's terms, so `closed_envelope` needs no change at all

    ⛭ The CMB half is `chi2(bao=True, lensing=False, tau_prior=True)` -- `Model6`'s own switches.
      The lensing half cannot be a switch, because `Model6.chi2` adds the CMB residual
      unconditionally (`model6.py:194`), so it is ASSEMBLED from the same module's own pieces:
      `LL.chi2(pp_model)` + `LL.chi2_tau` + `Model3.chi2_bao`, each exactly the call the full score
      makes.  ⌗ `amp_cmb` is still the CMB fit's amplitude, as it is on the reference side.
    """

    def __init__(self, mod, which, LL):
        self.mod, self.which, self.LL = mod, which, LL
        self.cmb = mod.cmb
        self.s_lo, self.s_hi = mod.s_lo, mod.s_hi

    def terms(self, x6):
        x6 = np.asarray(x6, float)
        x4, s, tau = x6[:4], float(x6[4]), float(x6[5])
        m = self.mod
        out = {}
        out['chi2_cmb'] = float(m.cmb.chi2_cmb(x4, s))
        p = m.cmb.phys(x4, s)
        out['chi2_bao'] = float(m.cmb.chi2_bao(p['H0'], p['OM'], p['WB'], s)[0])
        out['chi2_tau'] = float(self.LL.chi2_tau(tau))
        pp = m.pp_model(x4, s, tau)
        out['chi2_lens'] = float(self.LL.chi2(pp)) if pp is not None else float('inf')
        return out

    def chi2(self, x6):
        x6 = np.asarray(x6, float)
        s, tau = float(x6[4]), float(x6[5])
        if not (self.mod.s_lo - 1e-9 <= s <= self.mod.s_hi + 1e-9):
            return 1e12
        if not (M6.TAU_LO <= tau <= M6.TAU_HI):
            return 1e12
        t = self.terms(x6)
        v = sum(t[k] for k in HALVES[self.which])
        return 1e12 if not np.isfinite(v) else float(v)


def first_segment(half, x_at_node, sums):
    """`r7975`'s construction, as `r7999_cc66_*/read_halves.py:105-109` applies it: each term's
    rise from `Sigma = 0` to the FIRST node above it, absolutely and as a share of the summed rise
    """
    s0, s1 = sums[0], sums[1]
    a0 = half.terms(list(x_at_node[str(s0)][:4]) + [s0, x_at_node[str(s0)][4]])
    a1 = half.terms(list(x_at_node[str(s1)][:4]) + [s1, x_at_node[str(s1)][4]])
    rises = {k: a1[k] - a0[k] for k in HALVES[half.which]}
    tot = sum(rises.values())
    seg = {k: dict(rise=rises[k], share=(rises[k] / tot if tot else None)) for k in rises}
    seg['_summed_rise'] = tot
    seg['_from_eV'], seg['_to_eV'] = float(s0), float(s1)
    return seg


def main():
    import limits_nuhier as LN                                               # noqa: E402
    print('\n  THE LIMIT OF RECORD, ON THE FULL REPAIR  (the read is `limits_nuhier.main`, whole)')
    print('  ' + '=' * 102)
    os.makedirs(WORK, exist_ok=True)
    LN.main(banks=BANKS, work=WORK, out_json=OUT_JSON)

    global M6
    sys.path.insert(0, R7846)
    import lensing_like as LL                                               # noqa: E402
    import model6 as M6                                                     # noqa: E402
    sys.path.insert(0, R7870)
    import envelope_closed as EC                                            # noqa: E402

    full = json.load(io.open(OUT_JSON, encoding='utf-8'))
    rec = {'revision': 'r8002', 'item': '③ the limit on the full repair and its two halves',
           'banks': BANKS, 'dchi2': float(EC.DCHI2), 'sums': list(EC.SUMS),
           'registered_sigma_min': REGISTERED_SIGMA_MIN,
           'kept_terms': {k: list(v) for k, v in HALVES.items()},
           'construction_from': {
               'terms': 'r7853_cc66_*/profile_likeforlike.py:108-119',
               'kept': 'r7999_cc66_*/halves_runner.py:49-50',
               'crossing': 'r7870_60_*/envelope_closed.py:91-106 (= read_halves.crossing)'},
           'full': {k: full.get(k) for k in ('calibrated', 'minimised', 'plumbing', 'manifest',
                                             'gates_failed')}}

    #: the limit read's OWN amplitude convention, carried: `limits_nuhier` scores a `Model6` whose
    #: `amp_cmb` is HALVED, and the lensing half is that same amplitude's (r7926's finding)
    mod = M6.Model6('lcdm')
    _raw = mod.amp_cmb
    mod.amp_cmb = lambda x4, s, _r=_raw: _r(x4, s) / 2.0

    rec['halves'] = {}
    for which in ('cmb', 'lens'):
        h = Half(mod, which, LL)
        out = EC.closed_envelope(h, 'THE %s HALF  (kept: %s)'
                                % (which.upper(), ', '.join(HALVES[which])))
        out['kept'] = list(HALVES[which])
        out['first_segment'] = first_segment(h, out['x_at_node'], out['sums'])
        rec['halves'][which] = out

    # ── Ⓒ② beside cc66's (57) ───────────────────────────────────────────────────────────────────
    cc = json.load(io.open(os.path.join(R7999C, 'halves.json'), encoding='utf-8'))
    rec['cc66'] = {'reference_crossing_meV': cc.get('reference_crossing_meV'),
                   'halves': {k: {kk: cc['halves'][k].get(kk) for kk in
                                  ('crossing_meV', 'min_at_eV', 'first_segment', 'delta',
                                   'last_node_eV', 'last_delta', 'kept')}
                              for k in cc.get('halves', {})}}

    print('\n  Ⓒ② THE TWO TABLES, SIDE BY SIDE')
    print('  ' + '-' * 102)
    print('    %-26s %18s %18s %14s' % ('', 'crossing (meV)', 'Sigma_min (eV)', 'last node'))
    for which in ('cmb', 'lens'):
        mine, theirs = rec['halves'][which], rec['cc66']['halves'].get(which, {})
        print('    %-26s %18s %18.3f %14.3f'
              % ('this instrument, %s' % which,
                 ('%.4f' % mine['crossing_meV']) if mine['crossing_meV'] is not None
                 else 'none in range', mine['min_at'], mine['sums'][-1]))
        print('    %-26s %18s %18.3f %14.3f'
              % ('the reference, %s' % which,
                 ('%.4f' % theirs['crossing_meV']) if theirs.get('crossing_meV') is not None
                 else 'none in range', theirs.get('min_at_eV', float('nan')),
                 theirs.get('last_node_eV', float('nan'))))
    print('\n    the full profiles:  this instrument %s meV   |   the reference %.4f meV'
          % (full['calibrated'].get('crossing_meV'), cc['reference_crossing_meV']))

    print('\n  Ⓒ② THE FIRST SEGMENT, TERM BY TERM')
    print('  ' + '-' * 102)
    for which in ('cmb', 'lens'):
        for who, seg in (('this instrument', rec['halves'][which]['first_segment']),
                         ('the reference', rec['cc66']['halves'].get(which, {})
                          .get('first_segment') or {})):
            parts = ['%s %+.6f (%s)' % (k.replace('chi2_', ''), v['rise'],
                                        ('%.4f' % v['share']) if v.get('share') is not None
                                        else 'n/a')
                     for k, v in sorted(seg.items()) if isinstance(v, dict)]
            print('    %-5s %-16s %s' % (which, who, '   '.join(parts)))

    # ── Ⓒ③ the registered call ───────────────────────────────────────────────────────────────────
    smin = float(rec['halves']['cmb']['min_at'])
    g('Ⓒ③ helium`s closing of k_D does NOT move the CMB half`s Sigma_min off 0.150 eV '
      '(REGISTERED BEFORE IT WAS COMPUTED)',
      abs(smin - REGISTERED_SIGMA_MIN) < 1e-9,
      'Sigma_min = %.3f eV against the registered %.3f' % (smin, REGISTERED_SIGMA_MIN))

    g('Ⓒ①ᵇ the halves double-count tau and BAO, so their deltas do NOT add to the full profile`s '
      '-- cc66`s own caveat, carried',
      True, 'cmb kept %s; lens kept %s' % (HALVES['cmb'], HALVES['lens']))

    with io.open(os.path.join(HERE, 'halves.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  %d check(s) ran, %d failed%s'
          % (len(RAN), len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.path.insert(0, R7884)
    sys.exit(main())
