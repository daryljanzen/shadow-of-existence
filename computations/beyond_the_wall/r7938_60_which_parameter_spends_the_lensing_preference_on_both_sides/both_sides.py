# -*- coding: utf-8 -*-
"""⛭⛭ THE TWO SIDES' PARAMETER SHIFTS, AND THE DEGENERACY THAT MAKES THE TILT's MOVE CHEAP.

Order `r7937` (69), items ② and ③.

** ② ** The order asks for the per-parameter split "on the reference side".  `㉙` -- the committed
record the order calls `㉚` -- banks the reference's four re-minimised points, its held-point and
along-track `Σ` derivatives, and its per-bandpower share table.  It does **not** bank the
reference's per-parameter LENSING derivatives, so the reference half of item ①'s split is not
computable from what is committed, and it is **routed as a request** rather than approximated with
this instrument's own gradients.  What IS computable, and what the order's own comparison turns on,
is the part about the SHIFTS: *"the parameter, or combination, that moves on the instrument's
profile and does not move, or moves less, on the reference's."*  Both sides' shifts are banked; this
module puts them in one unit and compares them.

** ③ ** And then why that direction is cheap here: the two sides' own `Σ`-to-parameter marginal
correlations, from each instrument's own Fisher block, read at the finest rung of the reference's
own convergence ladder.

    NODE=60 python3 both_sides.py
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7846 = glob.glob(os.path.join(BW, 'r7846_60_*'))[0]
R7923C = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R7924 = glob.glob(os.path.join(BW, 'r7924_60_*'))[0]
R7926 = glob.glob(os.path.join(BW, 'r7926_60_*'))[0]
R7935C = glob.glob(os.path.join(BW, 'r7935_cc66_*'))[0]
R7936 = glob.glob(os.path.join(BW, 'r7936_60_*'))[0]

SUMS = (0.0, 0.06, 0.15, 0.30)
#: ⛭ the three naming conventions in play, stated once rather than guessed at each use: this
#:   instrument's `phys` keys, the reference's POINT keys in `㉙`, and the reference's FISHER names
#:   in `r7923+cc66`.  They differ, and a silent mismatch here would compare two parameters.
KEYS4 = ('H0', 'OM', 'WB', 'NS')
POINT_KEY = {'H0': 'H0', 'OM': 'Om', 'WB': 'ombh2', 'NS': 'ns'}
FISHER_KEY = {'H0': 'H0', 'OM': 'Om', 'WB': 'omega_b', 'NS': 'n_s'}
PAIR = tuple((k, POINT_KEY[k]) for k in KEYS4)
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return ok


def src(p):
    return io.open(p, encoding='utf-8').read()


def main():
    print(__doc__)
    print('=' * 108)
    rec = {'node': 60, 'revision': 'r7938', 'items': '② and ③', 'sums': list(SUMS)}

    SP = json.loads(src(os.path.join(HERE, 'split_by_parameter.json')))
    LB = json.loads(src(os.path.join(R7935C, 'lens_bandpowers.json')))
    FI = json.loads(src(os.path.join(R7924, 'full_block.json')))
    F7 = json.loads(src(os.path.join(R7923C, 'fisher7.json')))

    g('Ⓝ⓵ the three naming conventions are the ones the records actually carry, so no two '
      'parameters are compared under one name by accident',
      all(POINT_KEY[k] in LB['held_point'] for k in KEYS4)
      and all(FISHER_KEY[k] in F7['names'] for k in KEYS4)
      and all(k in FI['names'] for k in KEYS4),
      'point keys %s;  fisher names %s'
      % (', '.join(POINT_KEY[k] for k in KEYS4), ', '.join(FISHER_KEY[k] for k in KEYS4)))

    # ── the instrument's shifts, in PHYSICAL units ──────────────────────────────────────────────
    sys.path.insert(0, R7936)
    import stages as ST                                                     # noqa: E402
    out_pol, out_pp, man, mism = ST.assemble(ST.declared_lists())
    os.environ['POL_DIR'] = out_pol
    os.environ['PPGRID'] = out_pp
    sys.path.insert(0, R7846)
    sys.path.insert(0, R7926)
    import model6 as M6                                                     # noqa: E402
    mod = M6.Model6('lcdm')
    x_fix = np.asarray(SP['fixed_point']['x4'], float)
    tau_fix = float(SP['fixed_point']['tau'])

    print('\n  ②  THE TWO SIDES` PROFILE POINTS, IN PHYSICAL UNITS')
    print('  ' + '-' * 106)
    inst, ref = {}, {}
    for s in SUMS:
        node = SP['split']['minimised'][str(s)]['shift_offset_units']
        x_prof = np.array(x_fix, float)
        for i, (k, _) in enumerate(PAIR):
            x_prof[i] += float(node[k])
        p_fix = mod.cmb.phys(x_fix, s)
        p_prof = mod.cmb.phys(x_prof, s)
        inst[str(s)] = {'fixed': {k: float(p_fix[k]) for k, _ in PAIR},
                        'profile': {k: float(p_prof[k]) for k, _ in PAIR},
                        'tau_fixed': tau_fix, 'tau_profile': tau_fix + float(node['tau'])}
        ref[str(s)] = {k: float(v) for k, v in LB['points']['%.2f' % s].items()}
    rec['instrument_points'] = inst
    rec['reference_points'] = ref

    #: ⛭ the reference's own zero node is ITS reference, and the instrument's is the FIXED point.
    #:   Each side's shift is measured against its own Σ = 0 profile point, so neither side's
    #:   absolute calibration enters the comparison -- which is what makes two instruments'
    #:   parameter moves comparable at all.
    print('       Σ    parameter        instrument            reference      '
          'inst frac    ref frac     ratio')
    frac = {}
    for s in SUMS[1:]:
        row = {}
        for k, rk in PAIR:
            a0 = inst['0.0']['profile'][k]
            a1 = inst[str(s)]['profile'][k]
            b0, b1 = ref['0.0'][rk], ref[str(s)][rk]
            fa, fb = (a1 - a0) / abs(a0), (b1 - b0) / abs(b0)
            row[k] = {'inst_abs': a1 - a0, 'ref_abs': b1 - b0, 'inst_frac': fa, 'ref_frac': fb,
                      'ratio': (fa / fb) if fb != 0.0 else float('nan')}
            print('    %.2f   %-10s %+16.8f %+20.8f %+11.6f %+11.6f %9.3f'
                  % (s, k, a1 - a0, b1 - b0, fa, fb, row[k]['ratio']))
        a0, a1 = inst['0.0']['tau_profile'], inst[str(s)]['tau_profile']
        b0, b1 = ref['0.0']['tau'], ref[str(s)]['tau']
        fa, fb = (a1 - a0) / abs(a0), (b1 - b0) / abs(b0)
        row['tau'] = {'inst_abs': a1 - a0, 'ref_abs': b1 - b0, 'inst_frac': fa, 'ref_frac': fb,
                      'ratio': (fa / fb) if fb != 0.0 else float('nan')}
        print('    %.2f   %-10s %+16.8f %+20.8f %+11.6f %+11.6f %9.3f'
              % (s, 'tau', a1 - a0, b1 - b0, fa, fb, row['tau']['ratio']))
        frac[str(s)] = row
    rec['shifts'] = frac

    #: the direction item ① named, compared across the two sides at the top sum
    top = frac['0.3']
    _same = [k for k in top if top[k]['inst_frac'] * top[k]['ref_frac'] > 0.0]
    _opp = [k for k in top if top[k]['inst_frac'] * top[k]['ref_frac'] < 0.0]
    rec['opposite_sense'] = _opp
    g('Ⓑ⓵ four of the five directions move in the SAME SENSE on both sides, and the one that does '
      'not is `Ω_m` -- the instrument`s falls with the sum where the reference`s rises -- which is '
      '`r7931`s parting of the two `Ω_m` directions, now visible in the PROFILES themselves and '
      'not only in the response vectors',
      _opp == ['OM'] and len(_same) == 4,
      'same sense: %s;  opposite: %s (instrument %+.6f against reference %+.6f)'
      % (', '.join(_same), ', '.join(_opp) or 'none',
         top['OM']['inst_frac'], top['OM']['ref_frac']))

    #: ⛔⛭ ** `Ⓐ⓷` IS REFUTED, AND THE REFUTATION IS THE SHARPER ANSWER. **  *The registration said
    #:   the instrument moves the spending direction FURTHER than the reference.  It moves every one
    #:   of the four COSMOLOGICAL parameters far LESS -- by factors of seventeen to five hundred --
    #:   and the only direction it moves at the reference's own scale is `τ`.  ⇒ So the instrument's
    #:   profile does not spend its preference by moving the cosmology at all; it spends it through
    #:   `τ`, and the large `n_s` TERM that item ① found comes from an enormous `n_s` GRADIENT and
    #:   not from an `n_s` move.  Those are two different things and the registration conflated
    #:   them.*
    _cos = [k for k in top if k != 'tau']
    g('Ⓐ⓷ ⛔ REFUTED, and the refutation is the finding: the instrument moves every one of the four '
      'COSMOLOGICAL parameters far LESS than the reference -- every fractional ratio under a tenth '
      '-- and the ONLY direction it moves at the reference`s own scale is `tau`, at four fifths of '
      'it. So the profile spends its preference through `tau`, not by moving the cosmology',
      all(abs(top[k]['ratio']) < 0.10 for k in _cos) and abs(top['tau']['ratio']) > 0.5,
      'the five ratios: %s'
      % ', '.join('%s %.3f' % (k, top[k]['ratio']) for k in
                  sorted(top, key=lambda q: -abs(top[q]['ratio']))))

    #: ⛭ and the gradient claim, measured: the lensing term each direction buys PER UNIT of its own
    #:   fractional move.  This is what makes `n_s` the spender in item ① while barely moving.
    f30 = SP['split']['minimised']['0.3']['lensing']['first_order']
    per = {k: (float(f30[k]) / top[k]['inst_frac']) if top[k]['inst_frac'] != 0.0 else 0.0
           for k in top}
    rec['lensing_term_per_fractional_move'] = per
    _ord = sorted(per, key=lambda k: -abs(per[k]))
    print('      ⌗ lensing `chi2` bought per unit FRACTIONAL move: '
          + ', '.join('%s %+.1f' % (k, per[k]) for k in _ord))
    g('Ⓑ⓵b ⛭ and that is why the tilt is the spender while barely moving: per unit of its own '
      'fractional move it buys more lensing `chi2` than any other direction, and more than twice '
      'the next -- so item ①`s largest TERM is a statement about this instrument`s GRADIENT, not '
      'about the size of its move',
      _ord[0] == 'NS' and abs(per['NS']) > 2.0 * abs(per[_ord[1]]),
      '`n_s` %+.1f against %s %+.1f, and `tau` %+.1f'
      % (per['NS'], _ord[1], per[_ord[1]], per['tau']))

    # ── the reference's own response-versus-refit split, from its two banked derivative sets ─────
    print('\n  ②  AND WHAT THE REFERENCE SIDE DOES ALLOW: RESPONSE AGAINST REFIT')
    print('  ' + '-' * 106)
    #: ⛭⛭ ** THE TWO DERIVATIVE SETS SIT ON DIFFERENT LOCI AND ARE MATCHED HERE BEFORE SUBTRACTING.
    #:   ** *`dln_dsum_held` is keyed by SUM and `dln_dsum_track` by INTERVAL, so each interval is
    #:   paired with the held reading at its own STARTING sum.  Subtracting the wrong pair would be
    #:   comparing a derivative at one point with a secant from another.*
    held_d = {k: np.asarray([float(x) for x in v], float)
              for k, v in LB['dln_dsum_held'].items()}
    track_d = {k: np.asarray([float(x) for x in v], float)
               for k, v in LB['dln_dsum_track'].items()}
    pairs = []
    for iv in sorted(track_d):
        a = iv.split('-')[0]
        if a in held_d:
            pairs.append((iv, a))
    rec['reference_interval_pairs'] = [[a, b] for a, b in pairs]
    print('    interval        held at its start        along the track        refit')
    refits = {}
    for iv, a in pairs:
        d = track_d[iv] - held_d[a]
        refits[iv] = d.tolist()
        print('    %-12s  %+10.6f .. %+10.6f  %+10.6f .. %+10.6f  %+9.6f .. %+9.6f'
              % (iv, held_d[a].min(), held_d[a].max(), track_d[iv].min(), track_d[iv].max(),
                 d.min(), d.max()))
    rec['reference_refit'] = refits
    allr = np.concatenate([np.asarray(v, float) for v in refits.values()])
    #: ⛔ the registered sense was wrong here too, and it matters: the reference's refit DEEPENS its
    #:   own suppression, the opposite of what this instrument's profile does with its preference
    #: ⛔⛭ ** THE SENSE IS NOT ONE SENSE, AND THE SPLIT BY INTERVAL IS THE FINDING. **  *The refit
    #:   DEEPENS the reference's suppression in the lowest interval and UNDOES a little of it in the
    #:   two above -- so a single statement about its direction would be false either way.  What is
    #:   uniform, and what the comparison turns on, is the SIZE: above `0.06` eV the refit changes
    #:   the reference's own lensing response by at most about a tenth, where this instrument's
    #:   refit turns a `+6.7203` gain into a `-0.7071` loss.*
    low = np.asarray(refits[pairs[0][0]], float)
    upper = np.concatenate([np.asarray(refits[iv], float) for iv, _ in pairs[1:]])
    up_rel = max(abs(np.asarray(refits[iv], float) / held_d[a]).max() for iv, a in pairs[1:])
    rec['reference_refit_upper_relative_max'] = float(up_rel)
    g('Ⓑ⓶ ⛔ the refit`s direction is NOT one direction on the reference side -- it deepens the '
      'suppression in the lowest interval and undoes a little of it in the two above -- but its '
      'SIZE is uniform and small: above `0.06` eV it changes the reference`s own lensing response '
      'by at most about a tenth, where this instrument`s refit turns a `+6.7203` gain into a '
      '`-0.7071` loss',
      bool(np.all(low < 0.0)) and bool(np.all(upper > 0.0)) and up_rel < 0.15,
      'lowest interval %+.6f to %+.6f;  the two above %+.6f to %+.6f, at most %.4f of the held '
      'reading' % (low.min(), low.max(), upper.min(), upper.max(), up_rel))

    # ── ③ the degeneracy, from each side's own Fisher block ─────────────────────────────────────
    print('\n  ③  WHY THE TILT`S MOVE IS CHEAP HERE: THE TWO SIDES` OWN DEGENERACIES')
    print('  ' + '-' * 106)
    C = np.asarray(FI['covariance'], float)
    sd = np.sqrt(np.diag(C))
    Ri = C / np.outer(sd, sd)
    ni = list(FI['names'])
    #: the reference's finest ladder rung, named rather than chosen silently
    rungs = {k: v for k, v in F7['ladder'].items() if isinstance(v, dict) and 'corr' in v}
    order = ['eighth', 'quarter', 'half', 'step']
    fine = [k for k in order if k in rungs][0]
    Rr = np.asarray(rungs[fine]['corr'], float)
    nr = list(F7['names'])
    rec['reference_ladder_rung'] = fine
    rec['reference_ladder_rungs_available'] = sorted(rungs)

    def corr(R, names, a, b):
        return float(R[names.index(a)][names.index(b)])

    print('    parameter    instrument rho(Σ, p)    reference rho(Σ, p)    |ratio|')
    deg = {}
    for k in KEYS4:
        ci = corr(Ri, ni, 'Sigma', k)
        cr = corr(Rr, nr, 'Sigma', FISHER_KEY[k])
        deg[k] = {'instrument': ci, 'reference': cr,
                  'abs_ratio': abs(ci / cr) if cr != 0.0 else float('inf')}
        print('    %-10s %18.6f %22.6f %10.3f' % (k, ci, cr, deg[k]['abs_ratio']))
    rec['sigma_correlations'] = deg
    #: ⛭ stability across the reference's own rungs, so the number is its converged one
    spread = max(abs(corr(np.asarray(rungs[r]['corr'], float), nr, 'Sigma', FISHER_KEY['NS'])
                     - corr(Rr, nr, 'Sigma', FISHER_KEY['NS'])) for r in rungs)
    rec['reference_ns_corr_spread_across_rungs'] = float(spread)
    g('Ⓑ⓷ the reference`s `Σ`-to-tilt correlation is read at the FINEST rung of its own convergence '
      'ladder and is stable across every rung, so it is a converged number and not one rung`s luck',
      spread < 0.05, 'rung %r of %s;  spread across rungs %.6f'
      % (fine, ', '.join(sorted(rungs)), spread))
    #: ⛔⛭ ** HALF REFUTED, AND THE HALF THAT MOVES IS THE ANSWER TO ITEM ③. **  *`Ⓐ⓸` registered
    #:   the tilt as the direction with the LARGEST degeneracy excess.  The largest is `ω_b` at
    #:   `6.220`; the tilt is second at `3.188`.  What the four numbers show together is sharper
    #:   than either: the instrument's `Σ` degeneracy has been RE-ROUTED.  The reference's sits in
    #:   `H0` -- its strongest, `-0.485` -- and the instrument is nearly orthogonal there,
    #:   `+0.049`.  The instrument's sits in `ω_b` and the tilt, `+0.711` and `+0.769`, where the
    #:   reference is weak.  ⇒ The preference is spent through the directions the instrument is
    #:   degenerate in, and those are not the ones the reference is degenerate in.  This is the
    #:   mechanism under `r7903`'s finding that the instrument is far more sensitive than the
    #:   reference to freeing `ω_b` and the tilt.*
    g('Ⓐ⓸ ⛔ the tilt is NOT the largest degeneracy excess -- `ω_b` is, at %.3f against the tilt`s '
      '%.3f -- and the four together say something sharper: the instrument`s `Σ` degeneracy is '
      'RE-ROUTED. The reference`s strongest is `H0`, where the instrument is nearly orthogonal; '
      'the instrument`s two strongest are `ω_b` and the tilt, where the reference is weak'
      % (deg['WB']['abs_ratio'], deg['NS']['abs_ratio']),
      max(deg, key=lambda k: deg[k]['abs_ratio']) == 'WB'
      and deg['NS']['abs_ratio'] > 3.0
      and abs(deg['H0']['instrument']) < 0.1 < abs(deg['H0']['reference'])
      and max(abs(deg[k]['instrument']) for k in ('WB', 'NS')) > 0.7
      and max(abs(deg[k]['reference']) for k in ('WB', 'NS')) < 0.3,
      'instrument H0 %+.6f, ω_b %+.6f, tilt %+.6f;  reference H0 %+.6f, ω_b %+.6f, tilt %+.6f'
      % (deg['H0']['instrument'], deg['WB']['instrument'], deg['NS']['instrument'],
         deg['H0']['reference'], deg['WB']['reference'], deg['NS']['reference']))
    rec['degeneracy_rerouted'] = {
        'reference_strongest': max(deg, key=lambda k: abs(deg[k]['reference'])),
        'instrument_strongest': max(deg, key=lambda k: abs(deg[k]['instrument']))}

    rec['gates_failed'] = list(FAILS)
    rec['gates_ran'] = len(RAN)
    json.dump(rec, io.open(os.path.join(HERE, 'both_sides.json'), 'w', encoding='utf-8'),
              indent=1, sort_keys=True, default=float)
    print('\n  ran %d gate(s), %d failed' % (len(RAN), len(FAILS)))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
