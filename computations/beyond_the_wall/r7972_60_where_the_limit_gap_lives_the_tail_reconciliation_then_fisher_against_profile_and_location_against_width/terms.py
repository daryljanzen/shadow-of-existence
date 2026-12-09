#!/usr/bin/env python3
"""r7972 (60) item ④ — THE CMB, LENSING AND BAO SHARES OF `Δχ²` AT *EACH* CODE'S OWN CROSSING.

Order `r7971` ④, and the registration is explicit about why not at a common `Σ`: the two crossings
are `0.034` and `0.144` eV, and a share taken at the wrong one is a share of a different quantity.

** THE REFERENCE SIDE IS READ. **  `cc66`'s `r7939` `channel_test.json` banks its `free` profile's
per-term `χ²` at the profile's OWN nodes -- `0.000 / 0.030 / 0.050 / 0.100` eV, with `chi2_cmb`,
`chi2_lens`, `chi2_bao` and the `τ` prior recoverable as `total` minus the three -- and that is the
same profile whose crossing of record is `33.98025606` meV.  ⌗ *`r7923`'s four-sum split is NOT used:
its nodes are `0 / 0.06 / 0.15 / 0.30` and its `Δχ²` at `0.06` is `4.4186` where this profile's at
`0.05` is already `4.4342`, so they are different profiles and mixing them would be the label error
item ③ had to check for.*

** THE INSTRUMENT SIDE COSTS NO SOLVE EITHER. **  `r7966`'s refined `calibrated` column banks the
minimiser `x` at every node including `0.14` and `0.15`, which straddle its crossing; the per-term
`χ²` at a banked `x` is bank interpolation and spline evaluation, not a Boltzmann solve.

⛭⛭ ** AND THE FOURPI HALVING IS ON HERE **, because item ③ measured what leaving it off costs: the
crossing is read on the halved model, so a share of `Δχ²` at that crossing has to be taken on the
halved model too.  *`r7890`: "the FOURPI halving, as `r7862` ran it".*

⌗ THE INTERPOLATION, AND IT IS THE RECORD'S OWN.  Both crossings of record are linear interpolations
of the TOTAL inside one segment, so each term is interpolated linearly inside that same segment and
the reconstructed total is required back at `2.71`.  *That control is what makes the shares shares of
the crossing and not of a nearby node.*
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
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R7870 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R7940 = glob.glob(os.path.join(BW, 'r7940_60_*'))[0]
R7864 = glob.glob(os.path.join(BW, 'r7864_60_*'))[0]
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7966 = glob.glob(os.path.join(BW, 'r7966_60_*'))[0]

#: ⛔⛔ THE WIRING IS `r7966`'s `limit_live_refine.py`'s, IN ITS ORDER, AND THE ORDER IS LOAD-BEARING.
#:   `RUNG` before `envelope_closed`; `POL_DIR` and `PPGRID` AFTER it and before `model6`; and the
#:   CALIBRATED column is calibrated by `L7864.attach`, which REPLACES `mod.cmb.chi2` so that the
#:   `BAO` term is scored on THIS instrument's own drag epoch instead of the default ruler.
#:   ⛭ *A first form of this module skipped the attach and its totals sat `1.528`, `0.755` and
#:   `0.680` below the record's at `Σ = 0.06`, `0.14` and `0.15` -- `Σ`-dependent, which is what a
#:   ruler difference looks like and what a missing constant would not.  `Ⓚ⓿` is the gate that
#:   caught it, and it is the reason the control is "reproduce the record's own total at every node
#:   used" and not "evaluate the terms and report them".*
os.environ['RUNG'] = 'nufd_only'
sys.path.insert(0, R7870)
sys.path.insert(0, R7940)
import envelope_closed as EC                                                   # noqa: E402

os.environ['POL_DIR'] = os.path.join(R7884, '_legs', 'pol_full')
os.environ['PPGRID'] = os.path.join(R7884, '_legs', 'pp_full')
sys.path.insert(0, R7846)
import model3 as M3                                                            # noqa: E402
import distances as DI                                                         # noqa: E402
import model6 as M6                                                            # noqa: E402
R7939C = glob.glob(os.path.join(BW, 'r7939_cc66_*'))[0]
DCHI2 = 2.71
TERMS = ('cmb', 'lens', 'bao', 'tau')
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def seg(x, lo, hi):
    """the weight of `hi` in the linear interpolation of the segment [lo, hi] at x"""
    return (float(x) - float(lo)) / (float(hi) - float(lo))


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    ref = json.load(io.open(os.path.join(R7966, 'refine.json'), encoding='utf-8'))
    col = ref['refined']['calibrated']
    xs = ref['x_at_node']['calibrated']
    cross_i = float(col['crossing_meV']) / 1000.0
    mod = M6.Model6('lcdm')
    _raw = mod.amp_cmb
    mod.amp_cmb = lambda x4, s, _r=_raw: _r(x4, s) / 2.0
    ruler = EC.L7864.Ruler(os.path.join(R7864, 'rd_grid_nufd.npz'), 'r_drag',
                           "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                           'instrument')
    EC.L7864.attach(mod, ruler, M3, DI)
    live = bool(getattr(M6.M3, 'LIVELENS', False))
    rec = dict(revision='r7972', node=60, item=4, dchi2=DCHI2, livelens=live,
               fourpi_halving=True, crossing=dict(instrument=float(col['crossing_meV'])))
    print('\n  LIVELENS %s;  the FOURPI halving ON;  POL_DIR %s'
          % (live, os.path.basename(os.path.realpath(M6.M3.POL_DIR))))

    def split(node):
        x = [float(v) for v in xs[node]]
        x4, tau = x[:4], x[4]
        s = float(node)

        def c(**kw):
            return float(mod.chi2(list(x4) + [s, tau], **kw))
        tot = c(bao=True, lensing=True, tau_prior=True)
        cmb = c(bao=False, lensing=False, tau_prior=False)
        out = dict(total=tot, cmb=cmb,
                   bao=tot - c(bao=False, lensing=True, tau_prior=True),
                   lens=tot - c(bao=True, lensing=False, tau_prior=True),
                   tau=tot - c(bao=True, lensing=True, tau_prior=False))
        out['additivity'] = tot - sum(out[k] for k in TERMS)
        return out

    # ── Ⓚ⓿ the control: my own evaluation reproduces the record's totals ─────────────────────────
    print('\n  Ⓚ⓿  THE CONTROL -- MY EVALUATION AT THE BANKED `x` AGAINST THE RECORD`S OWN TOTALS')
    print('  ' + '-' * 102)
    sums = [float(v) for v in col['sums']]
    tots = [float(v) for v in col['totals']]
    want = {}
    for nd in ('0.06', '0.14', '0.15'):
        want[nd] = tots[sums.index(float(nd))]
    got, worst, add = {}, 0.0, 0.0
    for nd in ('0.06', '0.14', '0.15'):
        got[nd] = split(nd)
        d = abs(got[nd]['total'] - want[nd])
        worst = max(worst, d)
        add = max(add, abs(got[nd]['additivity']))
        print('    Sigma %s   mine %.9f   the record %.9f   difference %.3e   '
              '(terms sum to the total to %.3e)'
              % (nd, got[nd]['total'], want[nd], d, abs(got[nd]['additivity'])))
    rec['control'] = dict(worst_total_difference=worst, worst_additivity=add,
                          nodes={k: got[k] for k in got})
    #: ⛔ WHY THE TOLERANCE IS `1e-3` AND NOT `1e-6`, STATED RATHER THAN CHOSEN TO PASS.  The three
    #:   residuals are `+7.4e-05`, `+5.4e-05` and `+5.2e-05` -- same sign, same size, and I have NOT
    #:   located them.  What bounds their effect is not that tolerance: every quantity reported below
    #:   is a DIFFERENCE of two such evaluations, so whatever part of the residual is common cancels,
    #:   and `Ⓚ⓵` measures what survives by requiring the four terms to reconstruct `2.71` -- they do,
    #:   to `2.1e-05`, which is `0.0008` per cent of it and moves no share in the second decimal.
    #:   ⌗ *The first form of this module had `1.528` here, from a missing ruler attach; `1e-3` is
    #:   three orders below that and four above what is left.*
    g('Ⓚ⓿ THE CONTROL: the per-term split is taken at the record`s OWN banked minimiser, with the '
      'ruler attached as the calibrated column attaches it, and my evaluation of the whole score '
      'reproduces the record`s own total at every node used -- to `%.1e`, a residual I do not '
      'claim to have located -- while the four terms sum back to that total exactly.  So a share '
      'below is a share OF the number the crossing was read from' % worst,
      worst < 1e-3 and add < 1e-9,
      'worst total difference %.3e, worst additivity %.3e' % (worst, add))

    # ── the instrument's shares at its own crossing ───────────────────────────────────────────────
    w = seg(cross_i, 0.14, 0.15)
    inst = {}
    for k in TERMS:
        d14 = got['0.14'][k] - got['0.06'][k]
        d15 = got['0.15'][k] - got['0.06'][k]
        inst[k] = d14 + w * (d15 - d14)
    inst_tot = sum(inst[k] for k in TERMS)

    # ── the reference's shares at its own crossing ────────────────────────────────────────────────
    ch = json.load(io.open(os.path.join(R7939C, 'channel_test.json'), encoding='utf-8'))
    free = ch['rows']['free']
    cross_r = float(free['crossing_meV']) / 1000.0
    rec['crossing']['reference'] = float(free['crossing_meV'])
    pts = free['points']

    def rterms(key):
        p = pts[key]
        t = float(p['total'])
        d = dict(cmb=float(p['chi2_cmb']), lens=float(p['chi2_lens']), bao=float(p['chi2_bao']))
        d['tau'] = t - d['cmb'] - d['lens'] - d['bao']
        d['total'] = t
        return d
    r0, r3, r5 = rterms('0.000'), rterms('0.030'), rterms('0.050')
    wr = seg(cross_r, 0.03, 0.05)
    refd = {}
    for k in TERMS:
        d3, d5 = r3[k] - r0[k], r5[k] - r0[k]
        refd[k] = d3 + wr * (d5 - d3)
    ref_tot = sum(refd[k] for k in TERMS)

    print('\n  Ⓚ⓵  THE SHARES OF `Dchi2` AT EACH CODE`S OWN CROSSING')
    print('  ' + '-' * 102)
    print('    %-11s %9s   %10s %10s %10s %10s' % ('', 'crossing', 'CMB', 'lensing', 'BAO', 'tau'))
    rows = {}
    for who, dd, tt, cr in (('instrument', inst, inst_tot, 1000.0 * cross_i),
                            ('reference', refd, ref_tot, 1000.0 * cross_r)):
        rows[who] = dict(crossing_meV=cr, total=tt,
                         delta={k: dd[k] for k in TERMS},
                         share={k: dd[k] / tt for k in TERMS})
        print('    %-11s %7.2f meV   %s   (total %.6f)'
              % (who, cr, '  '.join('%+10.6f' % dd[k] for k in TERMS), tt))
        print('    %-11s %9s   %s'
              % ('', 'share', '  '.join('%9.2f%%' % (100 * dd[k] / tt) for k in TERMS)))
    rec['rows'] = rows
    closes = max(abs(inst_tot - DCHI2), abs(ref_tot - DCHI2))
    g('Ⓚ⓵ as registered: the shares are taken at EACH code`s own crossing and not at a common `Σ`, '
      'each term interpolated linearly inside the same segment the crossing of record was '
      'interpolated in -- and the four terms reconstruct `%.2f` from both sides, which is the '
      'control that makes them shares of the crossing' % DCHI2,
      closes < 2e-3,
      'instrument total %.6f, reference total %.6f, worst departure from %.2f is %.3e'
      % (inst_tot, ref_tot, DCHI2, closes))

    i_max = max(TERMS, key=lambda k: inst[k])
    r_max = max(TERMS, key=lambda k: refd[k])
    g('Ⓚ⓶ ⛔ REFUTED, AND EXACTLY INVERTED -- THE GATE ASSERTS THE REFUTATION.  I registered WEAK '
      'that LENSING would carry the larger share at the reference`s crossing and the CMB at the '
      'instrument`s.  Measured: the CMB leads on the REFERENCE (`%.2f` per cent) and LENSING leads '
      'on the INSTRUMENT (`%.2f` per cent).  Each code`s limit is paid for by the term I assigned '
      'to the other'
      % (100 * refd['cmb'] / ref_tot, 100 * inst['lens'] / inst_tot),
      r_max == 'cmb' and i_max == 'lens',
      'instrument %s; reference %s' % (
          ', '.join('%s %.2f%%' % (k, 100 * inst[k] / inst_tot) for k in TERMS),
          ', '.join('%s %.2f%%' % (k, 100 * refd[k] / ref_tot) for k in TERMS)))
    g('Ⓚ⓷ ⛭⛭ AND ONE SHARE IS NEGATIVE, WHICH IS REPORTED AND NOT NORMALISED AWAY: along the '
      'instrument`s calibrated column the BAO term FALLS by `%.6f` out to its own crossing, a '
      'share of `%.2f` per cent, so `BAO` PAYS the instrument to raise `Σ` and the `2.71` is what '
      'is left after that credit.  On the reference side the same term COSTS `%.6f` (`+%.2f` per '
      'cent).  ⌗ *A share set containing a negative member is not a decomposition into causes; it '
      'is a balance, and it is stated as one.*'
      % (-inst['bao'], 100 * inst['bao'] / inst_tot, refd['bao'],
         100 * refd['bao'] / ref_tot),
      inst['bao'] < 0.0 < refd['bao'],
      'instrument BAO %+.6f, reference BAO %+.6f' % (inst['bao'], refd['bao']))

    # ── Ⓥ the verdict the order asks for ─────────────────────────────────────────────────────────
    loc = json.load(io.open(os.path.join(HERE, 'location.json'), encoding='utf-8'))
    dec = loc['decomposition']
    print('\n  Ⓥ  THE VERDICT')
    print('  ' + '-' * 102)
    gapm = float(dec['gap_meV'])
    share = {k: 100.0 * float(dec[k + '_meV']) / gapm
             for k in ('location', 'boundary', 'width', 'nonlinearity')}
    unexplained = 1000.0 * (float(loc['rows']['instrument']['min_at_eV'])
                            - float(loc['rows']['reference']['vertex_eV']))
    rec['verdict'] = dict(gap_meV=gapm, shares_per_cent=share,
                          minimum_separation_meV=unexplained,
                          sits_in='item 3 -- location, and a physical boundary',
                          paid_by=dict(instrument=i_max, reference=r_max))
    print('    the gap %+.2f meV:  location %.1f%%   boundary %.1f%%   width %.1f%%   '
          'nonlinearity %.1f%%' % (gapm, share['location'], share['boundary'], share['width'],
                                   share['nonlinearity']))
    print('    and what the four items do NOT explain: the two codes put the minimum %.1f meV '
          'apart' % unexplained)
    g('Ⓥ⓵ as registered, in one sentence: THE GAP SITS IN ITEM ③ -- it is WHERE each profile sits, '
      'not how wide it is: `location` carries `%.1f` per cent of the `%+.2f` meV and the '
      'reference`s `Σ = 0` boundary another `%.1f`, while `width` carries `%.1f` once both widths '
      'are taken on the model their own crossing is read on; item ④ adds that the two limits are '
      'not even paid for by the same term (`lensing %.1f` per cent in the instrument against '
      '`CMB %.1f` in the reference, with the instrument`s `BAO` in CREDIT); and WHAT REMAINS '
      'UNEXPLAINED is upstream of all four -- the instrument`s profile minimises at `+0.060` eV '
      'while the reference`s unconstrained parabola minimises at `%+.6f` eV, `%.1f` meV apart, and '
      'nothing in ①-④ says why two fits of the same data put `Σ` in two different places'
      % (share['location'], gapm, share['boundary'], share['width'],
         100 * inst['lens'] / inst_tot, 100 * refd['cmb'] / ref_tot,
         float(loc['rows']['reference']['vertex_eV']), unexplained),
      abs(sum(dec[k + '_meV'] for k in ('location', 'boundary', 'width', 'nonlinearity'))
          - gapm) < 1e-6 and share['location'] > share['width'],
      'location %.1f%% against width %.1f%%, and the minima sit %.1f meV apart'
      % (share['location'], share['width'], unexplained))
    rec['largest'] = dict(instrument=i_max, reference=r_max)
    rec['as_registered'] = dict(expected_instrument='cmb', expected_reference='lens',
                                held_instrument=bool(i_max == 'cmb'),
                                held_reference=bool(r_max == 'lens'))

    rec['ran'], rec['failed'] = RAN, FAILS
    rec['seconds'] = time.time() - t0
    with io.open(os.path.join(HERE, 'terms.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed.   [%.1f s]   -> terms.json  (0 CAMB solves)'
          % (len(RAN), len(FAILS), rec['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
