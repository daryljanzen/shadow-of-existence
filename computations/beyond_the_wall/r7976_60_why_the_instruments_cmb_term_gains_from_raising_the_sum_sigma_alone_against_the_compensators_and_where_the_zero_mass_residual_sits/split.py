#!/usr/bin/env python3
"""r7976 (60) item ① — THE CMB FALL SPLIT INTO `Σ` ALONE AND THE COMPENSATORS.

Order `r7975` ①: hold the four instrument parameters at the `Σ = 0` optimum, step `Σ` alone to
`0.060` and read the CMB `Δχ²`; the rest of `r7974`'s `-1.16358426` is the compensators' share, split
by parameter one at a time with the remainder as the interaction.

⛔⛔ ** THE TOP-LEVEL SPLIT WAS SEEN BEFORE `PREDICTION.md` WAS PUSHED AND IS REPORTED AS SEEN. **  It
was printed by an unregistered probe that was establishing that this wiring imports in this container
and that the CMB term reproduces `r7974`'s recorded fall.  `PREDICTION.md` says so in its first
section.  The per-parameter split below (`Ⓞ⓵`–`Ⓞ⓷`) is blind and registered.

⛭ ** WHY `τ` AND `A` ARE NOT COMPENSATORS HERE, AND THIS IS A FACT ABOUT THE CODE AND NOT A CHOICE. **
The CMB term is `model3.chi2_cmb`, which profiles the amplitude analytically
(`A = (m F d)/(m F m)`, then `r = d - A m`) and never reads `τ`.  So of the six parameters the
profile carries, exactly four can move the CMB term, and `Ⓦ⓵` asserts the consequence rather than
assuming it: the `FOURPI` halving scales `mod.amp_cmb`, which this term does not call, so the term is
BIT-IDENTICAL with the halving and without it.  *That matters because every crossing in the record is
read on the halved model, and a reader is entitled to know whether this number is too.*

⛭ ** THE SPLIT IS A DECOMPOSITION AND `Ⓢ⓵` MAKES IT ONE. **  The four one-at-a-time changes need not
sum to the compensator share -- `χ²` is not linear in the parameters -- so the remainder is carried
explicitly as the INTERACTION and the stop asserts the closure to `1e-10` rather than leaving it to
be believed.

    python3 split.py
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
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7974 = glob.glob(os.path.join(BW, 'r7974_60_*'))[0]

os.environ['RUNG'] = 'nufd_only'
sys.path.insert(0, R7870)
sys.path.insert(0, R7940)
import envelope_closed as EC                                                   # noqa: E402,F401

os.environ['POL_DIR'] = os.path.join(R7884, '_legs', 'pol_full')
os.environ['PPGRID'] = os.path.join(R7884, '_legs', 'pp_full')
sys.path.insert(0, R7846)
import model3 as M3                                                            # noqa: E402
import distances as DI                                                         # noqa: E402,F401
import model6 as M6                                                            # noqa: E402

PARS4 = ('H0', 'OM', 'WB', 'NS')
PRETTY = {'H0': 'H0', 'OM': 'Omega_m', 'WB': 'omega_b', 'NS': 'n_s'}
LO, HI = 0.0, 0.06                     #: the two nodes the order names
R7974_FALL = -1.16358426               #: `r7974` ②'s recorded CMB term change, 0 -> 0.060
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


REFUTED = {}


def r(name, held, restated_by, got=None):
    """a REGISTERED call that the measurement contradicts

    ⛭⛭ ** WHY THIS IS NOT A WAY TO SILENCE A FAILURE, AND THE STRUCTURE ENFORCES IT. **  `r()` is for
    a call `PREDICTION.md` registered and the numbers refuted.  It prints `REFUTED`, keeps the
    measured value verbatim, and records WHICH gate now asserts the replacement.  `Ⓔ⓵` then checks
    that every named restatement actually RAN AND PASSED -- so a refutation cannot be logged without
    a live gate standing where the refuted sentence stood.  *A refutation with nothing asserted in
    its place is how a register quietly becomes decoration.*
    """
    if held:
        return g(name, True, got)
    print('  [REFUTED] %s   -> restated by %s%s'
          % (name, restated_by, ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    REFUTED[name] = restated_by
    return False


def enforce_restatements():
    """`Ⓔ⓵`: every refuted registered call must have a restatement that ran and passed"""
    #: the restatement is named by its GLYPH, so it is matched by prefix against the arms that ran
    ran_ok = [a for a in RAN if a not in FAILS]
    missing = [n for n, by in REFUTED.items()
               if not any(a.startswith(by) for a in ran_ok)]
    return g('Ⓔ⓵ every refuted registered call has a restatement that ran and passed',
             not missing, ('%d refuted: %s' % (len(REFUTED), '; '.join(
                 '%s -> %s' % (n, by) for n, by in sorted(REFUTED.items()))))
             if not missing else ('unasserted: %s' % ', '.join(missing)))


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    rec = json.load(io.open(os.path.join(R7974, 'locate.json'), encoding='utf-8'))
    xlo = np.array(rec['x_at_node'][str(LO)], float)
    xhi = np.array(rec['x_at_node'][str(HI)], float)
    out = dict(revision='r7976', item='(1) the CMB fall, Sigma alone against the compensators',
               node_lo=LO, node_hi=HI, livelens=bool(getattr(M3, 'LIVELENS', False)),
               pol_dir=os.path.basename(os.path.realpath(M3.POL_DIR)),
               x_lo=[float(v) for v in xlo], x_hi=[float(v) for v in xhi],
               blind=False,
               blind_note=('the two top-level halves were printed by an unregistered probe before '
                           'PREDICTION.md was pushed and are reported as SEEN; the per-parameter '
                           'split is blind'))

    mod = M6.Model6('lcdm')
    cmb = mod.cmb.chi2_cmb
    print('\n  LIVELENS %s;  POL_DIR %s;  %d bins'
          % (out['livelens'], out['pol_dir'], int(mod.cmb.ok.sum())))
    print('  x at Sigma 0     : %s' % np.array2string(xlo, precision=8))
    print('  x at Sigma 0.060 : %s' % np.array2string(xhi, precision=8))

    # ── Ⓦ⓵ the halving cannot reach this term ───────────────────────────────────────────────────
    print('\n  Ⓦ  THE AMPLITUDE IS PROFILED INSIDE THE TERM, SO THE FOURPI HALVING CANNOT REACH IT')
    print('  ' + '-' * 102)
    plain = (cmb(xlo[:4], LO), cmb(xhi[:4], HI))
    _raw = mod.amp_cmb
    mod.amp_cmb = lambda x4, s, _r=_raw: _r(x4, s) / 2.0
    halved = (mod.cmb.chi2_cmb(xlo[:4], LO), mod.cmb.chi2_cmb(xhi[:4], HI))
    mod.amp_cmb = _raw
    same = all(p.hex() == h.hex() for p, h in
               zip([float(v) for v in plain], [float(v) for v in halved]))
    out['halving_is_inert_on_the_cmb_term'] = bool(same)
    out['cmb_at_lo'], out['cmb_at_hi'] = float(plain[0]), float(plain[1])
    g('Ⓦ⓵ the CMB term is BIT-IDENTICAL with the FOURPI halving on and off',
      same, 'plain %.8f / %.8f  halved %.8f / %.8f' % (plain + halved))

    # ── the two halves (SEEN, not predicted) ────────────────────────────────────────────────────
    print('\n  Ⓗ  THE TWO HALVES  ⛔ MEASURED BEFORE THE REGISTER WAS PUSHED -- REPORTED AS SEEN')
    print('  ' + '-' * 102)
    base = float(cmb(xlo[:4], LO))
    whole = float(cmb(xhi[:4], HI))
    sig_only = float(cmb(xlo[:4], HI))
    total = whole - base
    d_sigma = sig_only - base
    d_comp = whole - sig_only
    for nm, v in (('the whole CMB fall, 0 -> 0.060', total),
                  ('Sigma ALONE, the four parameters held', d_sigma),
                  ('the COMPENSATORS, Sigma already at 0.060', d_comp)):
        print('    %-46s %+12.8f' % (nm, v))
    out.update(total=total, sigma_alone=d_sigma, compensators=d_comp,
               r7974_fall=R7974_FALL)

    # ── Ⓞ the compensator share, one parameter at a time ────────────────────────────────────────
    print('\n  Ⓞ  THE COMPENSATOR SHARE, ONE PARAMETER AT A TIME  (blind, registered)')
    print('  ' + '-' * 102)
    one = {}
    for i, k in enumerate(PARS4):
        x = xlo[:4].copy()
        x[i] = xhi[i]
        one[k] = float(cmb(x, HI)) - sig_only
    inter = d_comp - sum(one.values())
    order = sorted(PARS4, key=lambda k: -abs(one[k]))
    for k in PARS4:
        print('    %-10s step %+10.6f grid steps   share %+12.8f   %6.2f %% of the share'
              % (PRETTY[k], float(xhi[PARS4.index(k)] - xlo[PARS4.index(k)]), one[k],
                 100.0 * one[k] / d_comp))
    print('    %-10s %34s %+12.8f   %6.2f %% of the share'
          % ('interaction', '', inter, 100.0 * inter / d_comp))
    print('\n    by magnitude: %s' % ' > '.join('%s %.6f' % (PRETTY[k], abs(one[k])) for k in order))
    out['by_parameter'] = {k: one[k] for k in PARS4}
    out['steps_in_grid_units'] = {k: float(xhi[PARS4.index(k)] - xlo[PARS4.index(k)])
                                  for k in PARS4}
    out['interaction'] = float(inter)
    out['largest'] = order[0]
    out['ranking'] = list(order)

    big = order[0]
    r('Ⓞ⓵ n_s is the largest single contributor by magnitude',
      big == 'NS', 'Ⓞ⓵ᵃ', 'largest is %s at %+.8f' % (PRETTY[big], one[big]))
    pair = abs(one['NS']) + abs(one['WB'])
    tot_abs = sum(abs(one[k]) for k in PARS4)
    out['ns_plus_wb_share_of_magnitude'] = float(pair / tot_abs)
    r('Ⓞ⓶ n_s and omega_b together carry more than half the share by magnitude',
      pair > 0.5 * tot_abs, 'Ⓞ⓶ᵃ',
      '%.6f of %.6f = %.2f %%' % (pair, tot_abs, 100.0 * pair / tot_abs))
    g('Ⓞ⓷ the interaction remainder is smaller than the largest single share',
      abs(inter) < abs(one[big]), 'interaction %+.8f against %s %+.8f'
      % (inter, PRETTY[big], one[big]))

    # ── the refutations, ASSERTED rather than merely noted ───────────────────────────────────────
    #: ⛭ `Ⓞ⓵` and `Ⓞ⓶` are REFUTED, so the module must now assert the clause the finding reasons
    #:   FROM.  A revision that reports a refutation without gating the replacement leaves the live
    #:   sentence ungated, which is the failure `r7972` `Ⓕ⓿` was rebuilt to avoid.
    print('\n  Ⓞᵃ  THE REFUTATIONS, RESTATED AS GATES')
    print('  ' + '-' * 102)
    pair_geo = abs(one['WB']) + abs(one['OM'])
    out['wb_plus_om_share_of_magnitude'] = float(pair_geo / tot_abs)
    out['the_tilt_is_the_smallest'] = bool(min(PARS4, key=lambda k: abs(one[k])) == 'NS')
    out['h0_charges_the_cmb_term'] = bool(one['H0'] * d_comp < 0.0)
    g('Ⓞ⓵ᵃ omega_b is the largest single contributor and n_s is the SMALLEST of the four',
      big == 'WB' and min(PARS4, key=lambda k: abs(one[k])) == 'NS',
      'omega_b %+.8f, n_s %+.8f -- the largest MOVER in grid steps is the smallest PAYER'
      % (one['WB'], one['NS']))
    g('Ⓞ⓶ᵃ omega_b and Omega_m -- the geometric pair -- carry more than half by magnitude',
      pair_geo > 0.5 * tot_abs,
      '%.6f of %.6f = %.2f %%' % (pair_geo, tot_abs, 100.0 * pair_geo / tot_abs))
    g('Ⓞ⓸ᵃ H0 moves the CMB term AGAINST the compensator share, so it is not paying this term',
      one['H0'] * d_comp < 0.0,
      'H0 %+.8f against a share of %+.8f' % (one['H0'], d_comp))
    g('Ⓞ⓹ᵃ Sigma ALONE raises the CMB term, so the term does not gain from Sigma at all',
      d_sigma > 0.0 and d_comp < 0.0 and (d_sigma + d_comp) < 0.0,
      'Sigma alone %+.8f, compensators %+.8f, net %+.8f' % (d_sigma, d_comp, total))

    # ── Ⓢ⓵ the stop ─────────────────────────────────────────────────────────────────────────────
    print('\n  Ⓢ  THE STOP: THE SPLIT MUST CLOSE')
    print('  ' + '-' * 102)
    close_comp = abs((sum(one.values()) + inter) - d_comp)
    close_tot = abs((d_sigma + d_comp) - total)
    rel = abs(total - R7974_FALL) / abs(R7974_FALL)
    out['closure_compensators'] = float(close_comp)
    out['closure_total'] = float(close_tot)
    out['relative_against_r7974'] = float(rel)
    ok = close_comp <= 1e-10 and close_tot <= 1e-10 and rel <= 1e-6
    g('Ⓢ⓵ the parts close to 1e-10 and the total reproduces r7974 to 1e-6 relative',
      ok, 'share %.3e  total %.3e  against r7974 %.3e' % (close_comp, close_tot, rel))

    enforce_restatements()
    out['refuted'] = dict(REFUTED)

    secs = time.time() - t0
    out['seconds'] = float(secs)
    out['ran'], out['failed'] = RAN, FAILS
    with io.open(os.path.join(HERE, 'split.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  %d arm(s), %d failed, %.1f s' % (len(RAN), len(FAILS), secs))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
