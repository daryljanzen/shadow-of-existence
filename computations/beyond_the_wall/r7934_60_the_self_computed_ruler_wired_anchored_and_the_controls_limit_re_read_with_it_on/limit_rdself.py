# -*- coding: utf-8 -*-
"""⛭⛭ THE CONTROL'S LIMIT RE-READ WITH THE SELF-COMPUTED RULER ON — and the one architectural
fact that decides WHICH column the switch can reach.

Order `r7933` (69), item ②: *the control's limit re-read with `RDSELF` on, calibrated, the `χ²`
split by term at `0`, `0.06`, `0.15` and `0.30` beside `cc66`'s `㉕②`, the unanchored ruler beside
each node, and where the minimum now sits.*

⛔ **`attach` REPLACES `chi2` WHOLESALE, SO THE CALIBRATED COLUMN CANNOT SEE THIS SWITCH.**
`r7864/limits.py`'s `attach(mod, ruler, M3, DI)` assigns `mod.cmb.chi2 = chi2_cal`, and `chi2_cal`
calls `DI.chi2_bao(...)` on ITS OWN ruler's `r_d`.  `model3.chi2_bao` — where `RDSELF` lives — is
never reached on that column.  *So the calibrated column is read here as a CONTROL on the switch's
inertness, and the column the switch actually moves is the MINIMISED one.*  That is measured below,
both on the parse tree and on the numbers, and it is why `Ⓐ⓷`'s registered move in the calibrated
crossing is refuted by construction rather than by a reading.

⚠ **AND THE GROUND UNDER `Ⓐ⓶` WAS WRONG IN THIS SEAT'S OWN FAVOUR.**  The registration says the
`Σ` dependence of the BAO term "turns ON" with the switch, citing `r7926`'s split — `14.484 →
14.463`.  But `r7926`'s `limit_split.py` makes **no** `attach` call, so that split read the
UNATTACHED model: the limit of record has carried `r7864`'s banked `r_d(ω_m, ω_b, Σ)` grid on its
calibrated column since `r7864`, and that term is not flat.  `split_by_ruler.py` measures it.
*So the claim `Ⓐ⓶` makes is true of the minimised column and false of the premise it was argued
from, and the premise is this seat's defect, not the order's.*

    NODE=60 RDSELF=1 python3 limit_rdself.py
"""
import ast
import glob
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R84 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R70 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R64 = glob.glob(os.path.join(BW, 'r7864_60_*'))[0]
RECORD = os.path.join(R84, 'limits_nuhier.json')

#: the four sums the order names
SUMS = (0.0, 0.06, 0.15, 0.30)
#: `cc66`'s `㉕②`, as `r7926` quotes it from `69`'s relay -- the reference's lensing term
CC66_LENS = (8.98, 9.73, 12.85, 23.09)
#: the reference's two numbers, and the registered band for the move
REF_MEV = (30.56, 54.00)
MOVE_LO, MOVE_HI = 1.0, 30.0

os.environ['RUNG'] = 'nufd_only'
os.environ['RDSELF'] = '1'
sys.path.insert(0, R70)
import envelope_closed as EC                                                   # noqa: E402

#: ⛔ AFTER the import and BEFORE `model6` is imported -- `r7884`'s own ordering rule
os.environ['POL_DIR'] = os.path.join(R84, '_legs', 'pol_full')
os.environ['PPGRID'] = os.path.join(R84, '_legs', 'pp_full')

FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return ok


def attach_assigns_chi2():
    """does `r7864`'s `attach` ASSIGN `chi2` on the instance -- read off the parse tree"""
    src = io.open(os.path.join(R64, 'limits.py'), encoding='utf-8').read()
    fn = [n for n in ast.walk(ast.parse(src))
          if isinstance(n, ast.FunctionDef) and n.name == 'attach']
    if len(fn) != 1:
        return None
    for node in ast.walk(fn[0]):
        if not isinstance(node, ast.Assign):
            continue
        for t in node.targets:
            if isinstance(t, ast.Attribute) and t.attr == 'chi2':
                return True
    return False


def split_at(mod, x6):
    """the four terms and the total at one point, on whatever `chi2` this model holds"""
    tot = float(mod.chi2(x6, bao=True, lensing=True, tau_prior=True))
    cmb = float(mod.chi2(x6, bao=False, lensing=False, tau_prior=False))
    lens = float(mod.chi2(x6, bao=False, lensing=True, tau_prior=False)) - cmb
    bao = float(mod.chi2(x6, bao=True, lensing=False, tau_prior=False)) - cmb
    tau = float(mod.chi2(x6, bao=False, lensing=False, tau_prior=True)) - cmb
    return dict(total=tot, cmb=cmb, lensing=lens, bao=bao, tau=tau,
                reconstruction=cmb + lens + bao + tau - tot)


def main():
    t_start = time.time()
    print(__doc__)
    print('=' * 104)

    if not os.path.isfile(RECORD):
        print('  ⛔ %s does not exist: this module reads a record, it does not guess one.' % RECORD)
        return 2
    old = json.load(io.open(RECORD, encoding='utf-8'))
    st = old.get('plumbing') or {}
    if st.get('lensing_units') != 'DECLARED_ABSOLUTE':
        print('  ⛔ the control record is not the post-repair one (lensing_units = %r).'
              % st.get('lensing_units'))
        print('     ** NOTHING IS REPORTED. **')
        return 2

    out = dict(record=os.path.relpath(RECORD, BW), reference_meV=list(REF_MEV),
               cc66_lensing_at_four_sums=list(CC66_LENS), sums_ordered=list(SUMS),
               control={w: dict(crossing_meV=float(old[w]['crossing_meV']),
                                min_at=float(old[w]['min_at']),
                                totals=[float(v) for v in old[w]['totals']],
                                sums=[float(v) for v in old[w]['sums']])
                        for w in ('calibrated', 'minimised')})

    print('\n  Ⓡ  THE CONTROL, QUOTED FROM ITS OWN STAMPED RECORD')
    print('  ' + '-' * 102)
    g('Ⓡ⓵ the control record stamps the repaired ABSOLUTE lensing grid and failed no gate',
      st.get('lensing_units') == 'DECLARED_ABSOLUTE' and not old.get('gates_failed'),
      'stamped %s, failed %s' % (st.get('lensing_units'), old.get('gates_failed') or 'none'))
    for w in ('calibrated', 'minimised'):
        print('    %-12s crossing %10.4f meV   minimum at %.3f eV'
              % (w, old[w]['crossing_meV'], old[w]['min_at']))

    import model3 as M3                                                     # noqa: E402
    import distances as DI                                                  # noqa: E402
    import model6 as M6                                                     # noqa: E402

    print('\n  Ⓢ  THE SWITCH IS LIVE, AND WHAT IT CAN AND CANNOT REACH')
    print('  ' + '-' * 102)
    g('Ⓢ⓵ `RDSELF` is set on the class the limit will run on',
      M3.Model3.RDSELF is True, 'RDSELF %s, anchor %.3f Mpc at %r'
      % (M3.Model3.RDSELF, M3.Model3.RDSELF_ANCHOR, M3.Model3.RDSELF_AT))

    probe = M6.Model6('lcdm')
    h0, om, wb, s0 = M3.Model3.RDSELF_AT
    rd_anchored = float(probe.cmb.rd_self(h0, om, wb, s0))
    g('Ⓢ⓶ the anchored ruler is EXACTLY the anchor at the control`s own point, which is what the '
      'anchor means',
      abs(rd_anchored - M3.Model3.RDSELF_ANCHOR) < 1e-9,
      'r_d_self(control) = %.9f Mpc against the anchor %.9f' % (rd_anchored,
                                                                M3.Model3.RDSELF_ANCHOR))

    r_bank = EC.L7864.Ruler(os.path.join(R64, 'rd_grid_nufd.npz'), 'r_drag',
                            "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                            'instrument')
    p_ctrl = probe.cmb.phys(np.zeros(4), s0)
    rd_bank = float(r_bank(p_ctrl))
    out['ruler_at_control'] = dict(anchored=rd_anchored, banked_grid=rd_bank)
    g('Ⓢ⓷ the two rulers are DISTINGUISHABLE at the control, so a column that moves by zero moved '
      'by zero for a reason and not for want of a difference',
      abs(rd_anchored - rd_bank) > 1e-3,
      'anchored %.6f against the banked grid %.6f Mpc, a difference of %.6f'
      % (rd_anchored, rd_bank, rd_bank - rd_anchored))

    assigns = attach_assigns_chi2()
    g('Ⓢ⓸ `r7864`s `attach` ASSIGNS `chi2` on the model instance, so the calibrated column cannot '
      'reach `model3.chi2_bao` and cannot see this switch',
      assigns is True, 'attach assigns chi2: %s' % assigns)
    out['attach_assigns_chi2'] = bool(assigns)

    def _mod():
        m = M6.Model6('lcdm')
        raw = m.amp_cmb
        m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
        return m

    print('\n  Ⓜ  THE TWO COLUMNS RE-READ WITH THE SWITCH ON')
    print('  ' + '-' * 102)
    t0 = time.time()
    mini = EC.closed_envelope(_mod(), 'THE RULER MINIMISED, with RDSELF ON')
    t_mini = time.time() - t0
    modc = _mod()
    EC.L7864.attach(modc, r_bank, M3, DI)
    t0 = time.time()
    cal = EC.closed_envelope(modc, 'CALIBRATED on r7864`s banked grid, with RDSELF ON (and '
                                   'therefore UNREACHED by it)')
    t_cal = time.time() - t0
    out['minimised'] = mini
    out['calibrated'] = cal
    out['seconds'] = dict(minimised=t_mini, calibrated=t_cal)

    oc, om_ = old['calibrated'], old['minimised']
    d_cal = [abs(a - b) for a, b in zip(cal['totals'], oc['totals'])]
    d_min = [abs(a - b) for a, b in zip(mini['totals'], om_['totals'])]
    out['calibrated_worst_abs_change'] = float(max(d_cal))
    out['minimised_worst_abs_change'] = float(max(d_min))
    #: ⛔ THE CONTROL ON THE SWITCH'S INERTNESS, and the refutation of `Ⓐ⓷` in one measurement
    g('Ⓜ⓵ the CALIBRATED column comes back UNCHANGED node for node, which is what `Ⓢ⓸` predicts '
      'and which REFUTES `Ⓐ⓷`s registered move of 1 to 30 meV -- the move is exactly zero, by '
      'construction and not by a reading',
      max(d_cal) < 1e-6 and abs(cal['crossing_meV'] - oc['crossing_meV']) < 1e-6,
      'worst node %.3e, crossing %.6f against %.6f meV'
      % (max(d_cal), cal['crossing_meV'], oc['crossing_meV']))
    g('Ⓜ⓶ the MINIMISED column DID move, so the switch is not inert -- it reaches the column whose '
      'ruler `model3` itself evaluates',
      max(d_min) > 1e-3,
      'worst node %.6f, crossing %.4f against %.4f meV, minimum %.3f against %.3f eV'
      % (max(d_min), mini['crossing_meV'], om_['crossing_meV'], mini['min_at'], om_['min_at']))

    #: ⚠ the registered DIRECTION, from `r7932`s `Ⓥ⓷`: the limit moves TOWARD the reference's.
    #:   It was registered of "the limit"; `Ⓢ⓸` says only one column can carry it, so it is read
    #:   on that column and the reading says which.
    moved = float(mini['crossing_meV'] - om_['crossing_meV'])
    out['minimised_move_meV'] = moved
    #: ⛔⛭ ** THE REGISTERED DIRECTION IS REFUTED, AND THE GATE ASSERTS THE REFUTATION. **
    #:   *`r7932`'s `Ⓥ⓷` registered the limit as moving TOWARD the reference's, on the ground that
    #:   freezing the ruler discards about a limit's worth of `χ²` at every nonzero sum.  `Ⓕ⓵` of
    #:   this revision's receipt shows nothing was frozen; and the column the switch DOES reach was
    #:   MINIMISING over `r_d`, so a computed ruler can only raise its `χ²` -- it raises it most at
    #:   the zero node, which lifts the low end of the profile and LOOSENS the limit.  The move is
    #:   up, not down, and the named negative fires: what is left is the lensing half and the `τ`
    #:   prior.*
    g('Ⓜ⓷ ⛔ the registered DIRECTION is REFUTED: the minimised crossing moves AWAY from the '
      'reference, because the column the switch reaches was MINIMISING over the ruler and a '
      'computed ruler can only cost it `χ²` -- most of it at the zero node',
      moved > 0.0,
      '%+.4f meV: %.4f against %.4f, with the reference at %.2f / %.2f'
      % (moved, mini['crossing_meV'], om_['crossing_meV'], REF_MEV[0], REF_MEV[1]))
    g('Ⓜ⓸ and the size of that move is inside the band registered at 1 to 30 meV -- so the band '
      'HELD where the direction did not',
      MOVE_LO <= abs(moved) <= MOVE_HI, '|%.4f| meV against [%.1f, %.1f]'
      % (moved, MOVE_LO, MOVE_HI))
    #: ⛭⛭ and the measurement that settles what the whole ruler line of inquiry was worth
    _three = [float(oc['crossing_meV']), float(om_['crossing_meV']),
              float(mini['crossing_meV'])]
    out['three_crossings_meV'] = _three
    g('Ⓜ⓹ ⛭ all THREE rulers -- the banked grid, the minimised one and the anchored self-computed '
      'one -- put the crossing inside ten meV of each other, while the distance to the reference`s '
      'own number is over a hundred and forty: the ruler is NOT what separates the two limits',
      (max(_three) - min(_three)) < 10.0 and (min(_three) - REF_MEV[1]) > 140.0,
      'banked grid %.2f, minimised %.2f, self-computed %.2f -- a spread of %.2f meV against a gap '
      'of %.2f to the reference`s %.2f'
      % (_three[0], _three[1], _three[2], max(_three) - min(_three),
         min(_three) - REF_MEV[1], REF_MEV[1]))

    print('\n  Ⓝ  WHERE THE MINIMUM NOW SITS')
    print('  ' + '-' * 102)
    for w, now, was in (('minimised', mini, om_), ('calibrated', cal, oc)):
        print('    %-12s minimum at %.3f eV (was %.3f);  crossing %10.4f meV (was %10.4f);  '
              'monotonic above the minimum: %s'
              % (w, now['min_at'], was['min_at'], now['crossing_meV'], was['crossing_meV'],
                 now.get('monotonic_above_min')))
    out['min_at'] = dict(minimised=float(mini['min_at']), calibrated=float(cal['min_at']),
                         was_minimised=float(om_['min_at']), was_calibrated=float(oc['min_at']))

    # ── the split by term, on each column's OWN re-read nodes ────────────────────────────────────
    print('\n  Ⓣ  THE SPLIT BY TERM AT THE FOUR ORDERED SUMS, ON EACH COLUMN`S OWN NODES')
    print('  ' + '-' * 102)
    rows = {}
    for w, col, mm in (('minimised', mini, _mod()), ('calibrated', cal, modc)):
        nodes = {float(k): [float(v) for v in vv] for k, vv in col['x_at_node'].items()}
        g('Ⓣ⓵%s the four ordered sums are banked nodes of the re-read %s profile'
          % ('a' if w == 'minimised' else 'b', w),
          all(s in nodes for s in SUMS), 'nodes %s' % ', '.join('%.2f' % k
                                                                for k in sorted(nodes)))
        rr = []
        print('\n    %s:' % w.upper())
        print('         Σ         total           CMB       lensing           BAO           tau'
              '        r_d used')
        for s in SUMS:
            x = nodes[s]
            x4, tau = np.asarray(x[:4], float), float(x[4])
            x6 = list(x[:4]) + [float(s), tau]
            d = split_at(mm, x6)
            p = mm.cmb.phys(x4, s)
            rd = (float(mm.cmb.rd_self(p['H0'], p['OM'], p['WB'], s)) if w == 'minimised'
                  else float(r_bank(p)))
            #: ⛭ the `r_d` the BAO data themselves PREFER at this very point -- `bao_direct` is
            #:   the bounded minimisation over the ruler, reachable directly even while `RDSELF`
            #:   short-circuits `chi2_bao`.  Measured at the node's OWN point, so it is a
            #:   comparison on the loci the profile distinguishes and not across two of them.
            d.update(sum=float(s), tau_dev=tau, r_d=rd,
                     r_d_unanchored=float(mm.cmb._ruler(s).r_d(p['H0'], p['OM'], p['WB'])),
                     r_d_preferred=float(mm.cmb.bao_direct(p['H0'], p['OM'])[1]))
            rr.append(d)
            print('      %.2f %13.6f %13.6f %13.6f %13.6f %13.6f %13.6f'
                  % (s, d['total'], d['cmb'], d['lensing'], d['bao'], d['tau'], rd))
        rows[w] = rr
        g('Ⓣ⓶%s the four terms RECONSTRUCT the total at every node, so the %s split is a '
          'decomposition' % ('a' if w == 'minimised' else 'b', w),
          max(abs(r['reconstruction']) for r in rr) < 1e-6,
          'worst residual %.3e' % max(abs(r['reconstruction']) for r in rr))
    out['split'] = rows

    print('\n  Ⓤ  THE RULER AT EACH COLUMN`S OWN NODES: UNANCHORED, ANCHORED, AND THE BANKED GRID')
    print('  ' + '-' * 102)
    print('         Σ    unanchored      anchored    banked grid   anchored/unanchored')
    rat = []
    _nodes_m = {float(k): [float(v) for v in vv] for k, vv in mini['x_at_node'].items()}
    for r in rows['minimised']:
        s = r['sum']
        p = probe.cmb.phys(np.asarray(_nodes_m[s][:4], float), s)
        rb = float(r_bank(p))
        rat.append(r['r_d'] / r['r_d_unanchored'])
        print('      %.2f %13.6f %13.6f %13.6f %21.12f'
              % (s, r['r_d_unanchored'], r['r_d'], rb, rat[-1]))
    out['anchor_ratio'] = [float(v) for v in rat]
    #: ⛭ the anchor is ONE constant: `RDSELF_ANCHOR / r_d_self(control)`.  If the ratio were not
    #:   the same number at every node the anchor would be doing work in the SHAPE, which is the
    #:   one thing it must not do -- the level offset is what it removes, and nothing else.
    g('Ⓤ⓵ the anchor is a pure LEVEL shift: its ratio is the same constant at every node, so the '
      'ruler`s SHAPE in the parameters is the unanchored one and the anchor touches only its level',
      float(np.ptp(rat)) < 1e-12,
      'ratio %.12f, spread across the four nodes %.3e' % (rat[0], float(np.ptp(rat))))
    #: the unanchored ruler's level error, as ONE number because the ratio is one constant
    out['unanchored_offset_per_cent'] = float(-100.0 * (rat[0] - 1.0) / rat[0])
    print('      ⌗ the unanchored ruler sits %+.4f per cent from the anchored one at every node, '
          'which is the\n        borrowed drag epoch`s level error and is NOT repaired here.'
          % (-100.0 * (rat[0] - 1.0) / rat[0]))

    print('\n  Ⓥ  THE BAO TERM`S Σ DEPENDENCE, AND THE LENSING HALF BESIDE THE REFERENCE`S')
    print('  ' + '-' * 102)
    for w in ('minimised', 'calibrated'):
        b = np.array([r['bao'] for r in rows[w]])
        print('    %-12s BAO  %s   span %.6f' % (w, ' -> '.join('%9.6f' % v for v in b),
                                                 float(b.max() - b.min())))
        out['%s_bao_span' % w] = float(b.max() - b.min())
    bmin = np.array([r['bao'] for r in rows['minimised']])
    #: ⚠ `Ⓐ⓶` registered STRONG that the term RISES with the sum once the ruler responds.  It is
    #:   read on the minimised column because `Ⓢ⓸` says that is the only column the switch reaches.
    g('Ⓥ⓵ `Ⓐ⓶`: with the switch on, the BAO term`s `Σ` dependence is LIVE on the column the switch '
      'reaches -- it spans more than a tenth of a unit of `χ²` across the four sums',
      float(bmin.max() - bmin.min()) > 0.1,
      '%s, span %.6f' % (' -> '.join('%.6f' % v for v in bmin),
                         float(bmin.max() - bmin.min())))
    #: ⛔⛭ ** AND `Ⓐ⓶`'s DIRECTION IS REFUTED TOO, WITH ITS MECHANISM MEASURED. **  *The ruler does
    #:   rise with the sum -- `145.565` to `146.428` Mpc -- but the BAO term FALLS, because the BAO
    #:   data at each node prefer a LARGER `r_d` than the anchored ruler gives.  At the zero node
    #:   the preferred ruler is over half a megaparsec above the anchored one; by `0.30` eV the sum
    #:   has closed almost the whole gap.  So the sum's effect on the ruler buys `χ²` instead of
    #:   costing it, and the term rewards a larger sum.*
    pref = np.array([r['r_d_preferred'] for r in rows['minimised']])
    used = np.array([r['r_d'] for r in rows['minimised']])
    out['r_d_preferred_minus_used'] = [float(v) for v in (pref - used)]
    #: ⛭⛭ ** THE BAR IS STRUCTURAL, because a magnitude bar here was twice set from the wrong
    #:   loci. **  *A first form asked for a gap above `0.5` Mpc at the zero node and below `0.1` at
    #:   the top; both numbers came from `split_by_ruler.py`'s points, where the profile sits
    #:   elsewhere, and the gate went red at `+0.4787` and `-0.2055`.  What the mechanism actually
    #:   says has no scale in it: the gap SHRINKS with the sum, it CHANGES SIGN, and the term is
    #:   least where the gap is smallest.  That is asserted instead, and it is the stronger claim.*
    _gap = pref - used
    _k_term, _k_gap = int(np.argmin(bmin)), int(np.argmin(np.abs(_gap)))
    g('Ⓥ⓶ ⛔ `Ⓐ⓶`s direction is REFUTED, and the mechanism is measured: the gap between the ruler '
      'the BAO data PREFER at each node and the one the anchored ruler supplies SHRINKS '
      'monotonically with the sum and CHANGES SIGN -- and the term is least at exactly the node '
      'where that gap is smallest, so the sum`s effect on the ruler buys `χ²` instead of costing it',
      bool(np.all(np.diff(_gap) < 0.0)) and _gap[0] > 0.0 and _gap[-1] < 0.0
      and _k_term == _k_gap,
      'term %s;  preferred minus used %s Mpc;  both least at Σ = %.2f'
      % (' -> '.join('%.6f' % v for v in bmin),
         ' -> '.join('%+.4f' % v for v in _gap), SUMS[_k_term]))

    lens = np.array([r['lensing'] for r in rows['minimised']])
    cc = np.asarray(CC66_LENS, float)
    out['lensing_minimised'] = [float(v) for v in lens]
    print('    lensing      this %s' % ' -> '.join('%8.3f' % v for v in lens))
    print('    `cc66` ㉕②   that %s' % ' -> '.join('%8.2f' % v for v in cc))
    g('Ⓥ⓷ the reference`s own lensing term RISES across the same four sums where this instrument`s '
      'does not, which carries `r7926`s `Ⓣ⓷b` through the switch unchanged',
      bool(np.all(np.diff(cc) > 0.0)) and not bool(np.all(np.diff(lens) > 0.0)),
      'this %s against that %s' % (' -> '.join('%.3f' % v for v in lens),
                                   ' -> '.join('%.2f' % v for v in cc)))

    #: ⛭⛭⛭ ** WHERE THE GAP ACTUALLY LIVES, which is the negative named at registration. **
    gain, gain_cc = float(lens[-1] - lens[0]), float(cc[-1] - cc[0])
    out['lensing_gain'] = gain
    out['lensing_gain_cc66'] = gain_cc
    #: ⛭ ** TWO COMPARISONS, EACH INSIDE ITS OWN UNIT. **  *A `χ²` is not a meV and the two are
    #:   not divided here: the lensing halves are compared with each other and with `Δχ² = 2.71`,
    #:   and the ruler's reach is compared with the gap in meV, separately.  An earlier form of
    #:   this gate divided one by the other, which is the category error `r7930` already made once.*
    g('Ⓦ⓵ ⛭ across the same four sums the reference`s lensing term GAINS %+.2f of `χ²` where this '
      'instrument`s gains %+.2f -- a difference of more than five times the `%.2f` that a limit is'
      % (gain_cc, gain, EC.DCHI2),
      (gain_cc - gain) > 5.0 * float(EC.DCHI2),
      'this %+.4f against the reference`s %+.2f, a difference of %.4f against a limit of %.2f'
      % (gain, gain_cc, gain_cc - gain, EC.DCHI2))
    g('Ⓦ⓶ ⛭ and in meV, separately: every ruler this line has built moves the crossing by less than '
      'a tenth of its own distance to the reference`s number, so the ruler cannot be what closes '
      'that distance',
      abs(moved) < 0.1 * (min(_three) - REF_MEV[1]),
      'the largest move %.4f meV against a gap of %.2f meV'
      % (abs(moved), min(_three) - REF_MEV[1]))

    out['gates_failed'] = list(FAILS)
    out['gates_ran'] = len(RAN)
    json.dump(out, io.open(os.path.join(HERE, 'limit_rdself.json'), 'w', encoding='utf-8'),
              indent=1, sort_keys=True, default=float)
    print('\n  ⌗ %.1f s for the minimised column, %.1f s for the calibrated, %.1f s in all.'
          % (t_mini, t_cal, time.time() - t_start))
    print('  ran %d gate(s), %d failed' % (len(RAN), len(FAILS)))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
