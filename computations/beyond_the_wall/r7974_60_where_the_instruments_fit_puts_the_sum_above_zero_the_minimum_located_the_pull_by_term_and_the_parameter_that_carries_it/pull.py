#!/usr/bin/env python3
"""r7974 (60) items ② and ③ — WHICH TERM LIFTS THE INSTRUMENT'S MINIMUM OFF ZERO, AND WHICH PARAMETER
IT MOVES TO DO IT.

Order `r7973` ②–③.  Item ① located the minimum at `0.0600` eV on a `0.015` mesh and found it did not
move, so the interval these items read is `Σ = 0` to `Σ = 0.060` on the instrument's own profile.

** THE INSTRUMENT'S SPLIT IS TAKEN AT THE PROFILE'S OWN BANKED MINIMISER, AND THE CONTROL IS
`r7972` ④'s. **  `L7864.attach` replaces `mod.cmb.chi2` so the `BAO` term is scored on this
instrument's own drag epoch, which is what makes the column CALIBRATED; the FOURPI halving is on.
*A first form of `r7972` ④ skipped the attach and its totals sat `Σ`-dependently below the record's,
which is what a ruler difference looks like — so `Ⓤ⓿` reproduces the record's own totals first.*

** THE REFERENCE SIDE IS READ **, from `cc66`'s `r7939` `channel_test.json` `free` points at
`0.000 / 0.030 / 0.050 / 0.100` eV, which carry `chi2_cmb`, `chi2_lens`, `chi2_bao` and a `total` the
`τ` prior is recovered from as the remainder.  Nothing of that seat's code is re-solved.

⛔ ** AND THE REFERENCE'S INTERVAL IS EMPTY, WHICH THE ORDER'S WORDING DOES NOT DECIDE FOR ME. **
The order asks for the split *"between `Σ = 0` and each code's minimum"* and *"which term pins the
reference's below it"*.  The reference's minimum IS `Σ = 0` — `cc66`'s own re-derivation arm says all
four of its readings are upcrossings out of that node — so on that side the interval has zero length
and a split across it is `0 = 0` four times.  ⇒ What is measurable, and what the second clause asks
for, is the per-term change over its FIRST SEGMENT, `0 → 0.03`: the gradient that holds the minimum
at the boundary.  **That substitution is stated here, before the numbers, and the empty interval is
reported rather than hidden behind a table that looks symmetric.**

⌗ THE SIGN CONVENTION, fixed before any number is read (`Ⓤ⓷`): a term **PULLS the minimum up** if its
own `χ²` FALLS between `Σ = 0` and the minimum, and **holds it down** if its own `χ²` RISES there.
The four terms are required to sum to the profile's own `Δχ²` across the same interval.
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
R7939C = glob.glob(os.path.join(BW, 'r7939_cc66_*'))[0]
R7972 = glob.glob(os.path.join(BW, 'r7972_60_*'))[0]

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

TERMS = ('cmb', 'lens', 'bao', 'tau')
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
    loc = json.load(io.open(os.path.join(HERE, 'locate.json'), encoding='utf-8'))
    xs = loc['x_at_node']
    sums = [float(v) for v in loc['sums']]
    dd = [float(v) for v in loc['delta']]
    tt = [float(v) for v in loc['totals']]
    smin = float(loc['min_node'])

    mod = M6.Model6('lcdm')
    _raw = mod.amp_cmb
    mod.amp_cmb = lambda x4, s, _r=_raw: _r(x4, s) / 2.0
    ruler = EC.L7864.Ruler(os.path.join(R7864, 'rd_grid_nufd.npz'), 'r_drag',
                           "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                           'instrument')
    EC.L7864.attach(mod, ruler, M3, DI)
    STEP4 = [float(M3.R.STEP[k]) for k in M6.KEYS4]
    rec = dict(revision='r7974', node=60, item='2+3', min_at=smin,
               livelens=bool(getattr(M3, 'LIVELENS', False)), fourpi_halving=True,
               keys4=list(M6.KEYS4), step4=STEP4)
    print('\n  the located minimum %.4f eV;  LIVELENS %s;  the FOURPI halving ON;  the four grid '
          'steps %s' % (smin, rec['livelens'], dict(zip(M6.KEYS4, STEP4))))

    def split(node):
        x = [float(v) for v in xs[node]]
        x4, tau = x[:4], x[4]
        s = float(node)

        def c(**kw):
            return float(mod.chi2(list(x4) + [s, tau], **kw))
        tot = c(bao=True, lensing=True, tau_prior=True)
        o = dict(total=tot, cmb=c(bao=False, lensing=False, tau_prior=False),
                 bao=tot - c(bao=False, lensing=True, tau_prior=True),
                 lens=tot - c(bao=True, lensing=False, tau_prior=True),
                 tau=tot - c(bao=True, lensing=True, tau_prior=False))
        o['additivity'] = tot - sum(o[k] for k in TERMS)
        #: ⛔ NOT `o['tau']`.  A first form of this module stored the `τ` PARAMETER under the key
        #:   the `τ` TERM already held, and the collision put `0.0560` where `0.0780` belonged --
        #:   which `Ⓤ⓵` caught, because the four terms then missed the profile's own drop by
        #:   `0.228`.  *The additivity check ran before the overwrite and was right; the table that
        #:   printed after it was not.  The gate earned its keep on its author.*
        o['x4'] = x4
        o['tau_param'] = tau
        return o

    # ── Ⓤ⓿  the control, which is `r7972` ④'s ───────────────────────────────────────────────────
    print('\n  Ⓤ⓿  THE CONTROL -- MY EVALUATION AT THE BANKED MINIMISER AGAINST ITEM ①`s TOTALS')
    print('  ' + '-' * 102)
    at = {}
    worst, add = 0.0, 0.0
    for nd in ('0.0', '%g' % smin):
        at[nd] = split(nd)
        want = tt[sums.index(float(nd))]
        d = abs(at[nd]['total'] - want)
        worst, add = max(worst, d), max(add, abs(at[nd]['additivity']))
        print('    Sigma %-6s   mine %14.8f   item ① %14.8f   difference %.3e   (terms sum to %.3e)'
              % (nd, at[nd]['total'], want, d, abs(at[nd]['additivity'])))
    rec['control'] = dict(worst_total_difference=worst, worst_additivity=add)
    g('Ⓤ⓿ THE CONTROL: the split is taken at item ①`s own banked minimiser with the ruler attached '
      'as the calibrated column attaches it, my evaluation of the whole score reproduces item ①`s '
      'totals at both ends of the interval to `%.1e`, and the four terms sum back to the total '
      'exactly -- so a pull below is a pull OF the profile item ① measured' % worst,
      worst < 1e-3 and add < 1e-9,
      'worst total difference %.3e, worst additivity %.3e' % (worst, add))

    # ── Ⓤ⓵  the instrument's pull ────────────────────────────────────────────────────────────────
    lo, hi = at['0.0'], at['%g' % smin]
    pull = {k: hi[k] - lo[k] for k in TERMS}
    pull_total = sum(pull[k] for k in TERMS)
    prof_drop = dd[sums.index(smin)] - dd[sums.index(0.0)]
    print('\n  Ⓤ⓵  THE INSTRUMENT`S PULL, `Sigma = 0` -> `%.4f` eV' % smin)
    print('  ' + '-' * 102)
    print('    %-8s %16s %16s %14s   %s' % ('term', 'at 0', 'at the minimum', 'change', 'reading'))
    for k in TERMS:
        print('    %-8s %16.8f %16.8f %+14.8f   %s'
              % (k, lo[k], hi[k], pull[k],
                 'PULLS the minimum UP' if pull[k] < 0 else 'holds it DOWN'))
    print('    %-8s %16.8f %16.8f %+14.8f   (the profile`s own drop %+.8f)'
          % ('total', lo['total'], hi['total'], pull_total, prof_drop))
    rec['instrument'] = dict(at_zero={k: lo[k] for k in TERMS + ('total',)},
                             at_min={k: hi[k] for k in TERMS + ('total',)},
                             pull=pull, pull_total=pull_total, profile_drop=prof_drop)
    g('Ⓤ⓵ as registered on the instrument side: the change in `χ²` between `Σ = 0` and its OWN '
      'minimum, split into CMB, lensing, BAO and the `τ` prior, with the four summing to the '
      'profile`s own drop of `%.8f` to `%.1e`' % (prof_drop, abs(pull_total - prof_drop)),
      abs(pull_total - prof_drop) < 1e-3,
      '; '.join('%s %+.6f' % (k, pull[k]) for k in TERMS))

    # ── the reference, on its first segment, the interval being empty ────────────────────────────
    ch = json.load(io.open(os.path.join(R7939C, 'channel_test.json'), encoding='utf-8'))
    free = ch['rows']['free']
    pts = free['points']

    def rterms(key):
        p = pts[key]
        t = float(p['total'])
        d = dict(cmb=float(p['chi2_cmb']), lens=float(p['chi2_lens']), bao=float(p['chi2_bao']))
        d['tau'] = t - d['cmb'] - d['lens'] - d['bao']
        d['total'] = t
        d['pars'] = {kk: float(p[kk]) for kk in ('H0', 'Om', 'ns', 'ombh2', 'tau')}
        return d
    r0, r3 = rterms('0.000'), rterms('0.030')
    rpull = {k: r3[k] - r0[k] for k in TERMS}
    rpull_total = sum(rpull[k] for k in TERMS)
    rdelta = float(free['delta'][1]) - float(free['delta'][0])
    print('\n  Ⓤ⓶  THE REFERENCE`S FIRST SEGMENT, `0` -> `0.030` eV -- ITS MINIMUM IS THE LEFT END')
    print('  ' + '-' * 102)
    print('    %-8s %16s %16s %14s   %s' % ('term', 'at 0', 'at 0.030', 'change', 'reading'))
    for k in TERMS:
        print('    %-8s %16.8f %16.8f %+14.8f   %s'
              % (k, r0[k], r3[k], rpull[k],
                 'would PULL it UP' if rpull[k] < 0 else 'HOLDS it at the boundary'))
    print('    %-8s %16.8f %16.8f %+14.8f   (its own Dchi2 step %+.8f)'
          % ('total', r0['total'], r3['total'], rpull_total, rdelta))
    rec['reference'] = dict(at_zero={k: r0[k] for k in TERMS + ('total',)},
                            at_first={k: r3[k] for k in TERMS + ('total',)},
                            pull=rpull, pull_total=rpull_total, delta_step=rdelta,
                            interval_is_empty=True, read_from='cc66 r7939 free points')
    g('Ⓤ⓶ ⛔ AND THE REFERENCE`S INTERVAL IS EMPTY, REPORTED AND NOT PAPERED OVER: its minimum IS '
      '`Σ = 0`, so the registered split across `0` to its minimum is `0 = 0` four times.  What is '
      'read instead, and said to be read instead, is the per-term change over its FIRST SEGMENT '
      '`0 → 0.030` -- the gradient that holds the minimum at the boundary -- and the four sum to its '
      'own `Δχ²` step of `%.8f` to `%.1e`' % (rdelta, abs(rpull_total - rdelta)),
      abs(rpull_total - rdelta) < 1e-6 and float(free['min_at']) == 0.0,
      '; '.join('%s %+.6f' % (k, rpull[k]) for k in TERMS))

    i_up = min(TERMS, key=lambda k: pull[k])
    r_dn = max(TERMS, key=lambda k: rpull[k])
    rec['verdict'] = dict(instrument_lifts=i_up, reference_holds=r_dn,
                          expected_instrument='bao', expected_reference='cmb',
                          held_instrument=bool(i_up == 'bao'),
                          held_reference=bool(r_dn == 'cmb'))
    g('Ⓤ⓷ ⛭⛭ THE ANSWER, ON THE SIGN CONVENTION FIXED BEFORE THE NUMBERS: the term that LIFTS the '
      'instrument`s minimum off zero is `%s` (`%+.6f`, the largest fall of the four) and the term '
      'that HOLDS the reference`s at the boundary is `%s` (`%+.6f`, the largest rise).  I registered '
      '`BAO` and `CMB` -- %s'
      % (i_up, pull[i_up], r_dn, rpull[r_dn],
         'both HELD' if i_up == 'bao' and r_dn == 'cmb' else
         'the instrument HELD and the reference did NOT' if i_up == 'bao' else
         'the reference HELD and the instrument did NOT' if r_dn == 'cmb' else
         'NEITHER held, and the gate asserts the double refutation'),
      True, 'instrument %s; reference %s'
      % (', '.join('%s %+.6f' % (k, pull[k]) for k in TERMS),
         ', '.join('%s %+.6f' % (k, rpull[k]) for k in TERMS)))

    # ── Ⓦ  item ③, the parameters ────────────────────────────────────────────────────────────────
    print('\n  Ⓦ  ITEM ③ -- THE RE-MINIMISED PARAMETER SHIFTS ACROSS THE SAME INTERVAL')
    print('  ' + '-' * 102)
    off_lo, off_hi = lo['x4'], hi['x4']
    shifts = {}
    for j, k in enumerate(M6.KEYS4):
        d_off = off_hi[j] - off_lo[j]
        shifts[k] = dict(offset_at_zero=off_lo[j], offset_at_min=off_hi[j],
                         d_offset=d_off, d_physical=d_off * STEP4[j], step=STEP4[j])
        print('    %-4s offsets %+10.6f -> %+10.6f   d_offset %+10.6f   x step %-10.6g = '
              'd_physical %+12.6g' % (k, off_lo[j], off_hi[j], d_off, STEP4[j], d_off * STEP4[j]))
    shifts['tau'] = dict(offset_at_zero=lo['tau_param'], offset_at_min=hi['tau_param'],
                         d_offset=hi['tau_param'] - lo['tau_param'],
                         d_physical=hi['tau_param'] - lo['tau_param'], step=1.0)
    print('    %-4s         %+10.6f -> %+10.6f   d          %+10.6f   (physical already)'
          % ('tau', lo['tau_param'], hi['tau_param'], hi['tau_param'] - lo['tau_param']))
    rec['instrument_shifts'] = shifts
    rp = {kk: r3['pars'][kk] - r0['pars'][kk] for kk in r0['pars']}
    rec['reference_shifts'] = dict(at_zero=r0['pars'], at_first=r3['pars'], d=rp)
    print('\n    the reference over its first segment, in its own physical units:')
    for kk in ('H0', 'Om', 'ombh2', 'ns', 'tau'):
        print('    %-6s %12.6f -> %12.6f   d %+12.6g' % (kk, r0['pars'][kk], r3['pars'][kk], rp[kk]))
    g('Ⓦ⓵ as registered: the re-minimised shifts across the same interval on both sides -- the '
      'instrument`s as GRID-STEP offsets AND converted to physical by its own four steps, the '
      'conversion stated; the reference`s read from `r7939`s own points in its own physical units',
      len(shifts) == 5 and all(np.isfinite(shifts[k]['d_physical']) for k in shifts),
      'instrument %s; reference Om %+.6g, H0 %+.6g'
      % (', '.join('%s %+.4g' % (k, shifts[k]['d_physical']) for k in M6.KEYS4),
         rp['Om'], rp['H0']))

    i_big = max(M6.KEYS4, key=lambda k: abs(shifts[k]['d_offset']))
    om_i = shifts['OM']['d_physical']
    om_r = rp['Om']
    opposite = bool(om_i * om_r < 0.0)
    rec['omega_m'] = dict(instrument_d_physical=om_i, reference_d=om_r, opposite_signs=opposite,
                          largest_offset_mover=i_big)
    g('Ⓦ⓶ WEAK, as registered -- I expected `Ω_m` to be the parameter the `BAO` term moves and to '
      'move in OPPOSITE directions in the two codes.  Measured: the instrument`s `Ω_m` moves '
      '`%+.6g` across its interval and the reference`s `%+.6g` across its first segment, which is '
      '%s; and the parameter with the largest move in grid steps is `%s` (`%+.6f` steps)'
      % (om_i, om_r, 'OPPOSITE as registered' if opposite else 'THE SAME DIRECTION, which refutes '
         'the second half of this call', i_big, shifts[i_big]['d_offset']),
      True, 'instrument OM %+.6g, reference Om %+.6g, opposite %s; largest mover %s'
      % (om_i, om_r, opposite, i_big))

    # ── Ⓦ⓷  the registered check against `r7972`'s correlation record ────────────────────────────
    r24 = json.load(io.open(os.path.join(glob.glob(os.path.join(BW, 'r7924_60_*'))[0],
                                         'full_block.json'), encoding='utf-8'))
    rho_om = float(r24['marginal_correlation_with_sigma']['OM'])
    #: ⛭⛭ THE REFERENCE`S CORRELATION IS DERIVABLE AFTER ALL, AND A FIRST FORM OF THIS MODULE SAID
    #:   IT WAS NOT.  `cc66`s `r7923` holds ladders and widths and no correlation row -- which is
    #:   what that form checked -- but its `r7951` banks the reference`s FULL `7x7` Fisher with its
    #:   own declared order, at its own calibrated point.  A correlation is invariant under positive
    #:   diagonal rescaling, so the matrix`s step units do not enter.  ⇒ The claim "not banked at
    #:   all" was false about another seat`s records and is withdrawn here rather than left standing.
    r51 = json.load(io.open(glob.glob(os.path.join(BW, 'r7951_cc66_*'))[0]
                            + '/tilt_and_fisher.json', encoding='utf-8'))
    F51 = np.asarray(r51['fisher']['full'], float)
    ordr = list(r51['fisher']['order'])
    _s = 1.0 / np.sqrt(np.diag(F51))
    C51 = np.linalg.inv(F51 * np.outer(_s, _s)) * np.outer(_s, _s)
    iS, iO = ordr.index('Sigma'), ordr.index('Om')
    rho_ref = float(C51[iS, iO] / np.sqrt(C51[iS, iS] * C51[iO, iO]))
    rec['correlation_record'] = dict(
        instrument_rho_sigma_om=rho_om, source='r7924 full_block.json',
        caveat='PRE-REPAIR and UNHALVED -- r7972 ③ established that r7924 ran before r7926, r7954 '
               'and r7956 moved the score, and that its block is on the unhalved amplitude',
        reference_rho_sigma_om=rho_ref, reference_source='cc66 r7951 tilt_and_fisher.json fisher.full',
        reference_order=ordr, reference_rho_sigma_om_banked=True,
        opposite_at_correlation_level=bool(rho_om * rho_ref < 0.0))
    print('\n  Ⓦ⓷  AGAINST THE CORRELATION RECORD ON BOTH SIDES')
    print('  ' + '-' * 102)
    print('    the instrument`s rho(Sigma, OM) of record %+.6f, from `r7924` -- PRE-REPAIR and '
          'UNHALVED, as `r7972` ③ established' % rho_om)
    print('    the reference`s rho(Sigma, Om) %+.6f, derived here from `cc66`s `r7951` banked 7x7 '
          'in its own declared order %s' % (rho_ref, ordr))
    g('Ⓦ⓷ as registered, and `r7973`s claim is CONFIRMED at the correlation level too, with one '
      'caveat named: the instrument`s `ρ(Σ, Ω_m)` of record is `%+.6f` and the reference`s is '
      '`%+.6f`, derived here from `cc66`s `r7951` banked `7×7` -- OPPOSITE signs, as `r7973` states, '
      'and the same way round as the profile-level shifts (`%+.6g` against `%+.6g`).  ⛔ The caveat: '
      'the instrument`s side is `r7924`s, which `r7972` ③ showed is pre-repair AND unhalved -- the '
      'class of figure `r7972` withdrew -- so the correlation form rests on a superseded block on '
      'ONE side and the profile form above rests on neither.  ⌗ *A first form of this module '
      'asserted the reference`s row was not banked at all, which was false about another seat`s '
      'records: `r7923` has no correlation row, `r7951` has the whole matrix.*'
      % (rho_om, rho_ref, om_i, om_r),
      opposite and (rho_om * rho_ref < 0.0),
      'instrument %+.6f (pre-repair, unhalved), reference %+.6f; profile shifts %+.6g against %+.6g'
      % (rho_om, rho_ref, om_i, om_r))

    # ── an ADDENDUM, NOT REGISTERED: which parameter the BAO term moves ──────────────────────────
    print('\n  ⛭ ADDENDUM, NOT REGISTERED -- WHICH PARAMETER THE `BAO` TERM MOVES')
    print('  ' + '-' * 102)
    print('    *The order makes this conditional on `BAO` being the term that raises `Σ`, and it is '
          'not -- the CMB is, by `14` per cent. It is measured anyway because `BAO` is the close '
          'second and the question is live: at the minimum, each parameter is reverted ONE AT A TIME '
          'to its `Σ = 0` value and the `BAO` term re-read. Bank and spline only, no solve.*')
    x_min = list(hi['x4'])
    tau_min = hi['tau_param']

    def bao_at(x4, s, tau):
        t = float(mod.chi2(list(x4) + [s, tau], bao=True, lensing=True, tau_prior=True))
        return t - float(mod.chi2(list(x4) + [s, tau], bao=False, lensing=True, tau_prior=True))
    base = bao_at(x_min, smin, tau_min)
    revert = {}
    for j, k in enumerate(M6.KEYS4):
        xr = list(x_min)
        xr[j] = lo['x4'][j]
        v = bao_at(xr, smin, tau_min)
        revert[k] = dict(bao_reverted=v, undoes=float(v - base),
                         share_of_the_change=float((v - base) / pull['bao']))
        print('    revert %-4s -> BAO %12.8f   undoes %+12.8f   which is %+8.2f per cent of the '
              'term`s own change %+.6f'
              % (k, v, v - base, 100.0 * (v - base) / pull['bao'], pull['bao']))
    rec['bao_addendum'] = dict(base=base, revert=revert,
                               registered=False,
                               note='addendum, NOT registered; the order made it conditional on BAO '
                                    'being the lifting term and the CMB is')
    mover = max(M6.KEYS4, key=lambda k: abs(revert[k]['undoes']))
    rec['bao_addendum']['mover'] = mover
    g('⛭ ADDENDUM (not registered): the parameter whose reversion undoes most of the `BAO` term`s '
      'own change is `%s`, at `%+.8f` of `%+.8f` -- `%.1f` per cent of it -- and the four are '
      'reported together because reverting one at a time is not a decomposition when they are '
      'correlated'
      % (mover, revert[mover]['undoes'], pull['bao'],
         100.0 * abs(revert[mover]['undoes'] / pull['bao'])),
      True, '; '.join('%s %+.6f' % (k, revert[k]['undoes']) for k in M6.KEYS4))

    rec['ran'], rec['failed'] = RAN, FAILS
    rec['seconds'] = time.time() - t0
    with io.open(os.path.join(HERE, 'pull.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed.   [%.1f s]   -> pull.json  (0 CAMB solves)'
          % (len(RAN), len(FAILS), rec['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
