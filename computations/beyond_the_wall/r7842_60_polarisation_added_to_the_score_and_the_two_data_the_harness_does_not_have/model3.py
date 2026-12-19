"""r7842+60: THE 555-BIN MODEL -- TT, TE AND EE, WITH EVERY OPERATOR MOVING WITH THE SUM.

On order r7841 (69), items ① and ④.  This is r7838's `model.py` with the score widened from one
spectrum to three.  What is kept, unchanged and deliberately:

  * the sum direction is INTERPOLATED on GENERATED nodes, never extrapolated from one pair;
  * the binned vectors are what is interpolated across the sum, not the spectra, because the arms'
    multipole axis is a discrete physical ladder and the fit consumes only the binned values;
  * negative sums are the operator's LINEAR CONTINUATION through zero, which is what the published
    negative effective mass means, while the arms' own spectra at negative sums are GENERATED;
  * the BAO term is `distances.chi2_bao` on the arm's own ruler with `r_d` minimised over the
    WIDENED bracket r7838 established, inside which the minimum is interior everywhere in the box;
  * the BAO term is tabulated on an anisotropic grid and the substitution is CHECKED, because with
    `r_d` minimised that term is a function of `Omega_m` alone.

What is new:

  * three spectra per point, scored through `score_ttteee` with ONE amplitude across them;
  * one operator per spectrum, each formed at the trial sum: multiplicative for TT and EE,
    and for TE an ADDITIVE correction carried as a ratio to TT so the free amplitude cancels;
  * the four banked directions now carry all three spectra, which is why every point had to be
    regenerated with `POLSAVE` on.

rc=0 on import.  Not a receipt: this is the instrument the sampler runs on.
"""
import os
import sys

import numpy as np
import scipy.linalg
from scipy.interpolate import CubicSpline, RectBivariateSpline
from scipy.optimize import minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(BW, 'r7749_70_leafgeom_refit'))
import refit as R                                                          # noqa: E402
import distances as DI                                                     # noqa: E402
import score_ttteee as SC                                                  # noqa: E402

#: ⛔ ** THE BANK NO LONGER LIVES IN `/tmp`, AT `r7857`'s ORDER ③. **  *Three banks on this
#:   line were lost to a `/tmp` default -- the `555`-bin mask, the Phi bandpowers and this
#:   grid -- so what the scorers read is COMMITTED beside the instrument and this default
#:   points at it, computed from this file's own location rather than from an absolute path
#:   that would differ between containers.  The environment variable still overrides it.
_BANK = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                     'bank', 'pol_grid')
assert os.path.isdir(_BANK), _BANK      # two dirnames: this file sits one below `beyond_the_wall`
POL_DIR = os.environ.get('POL_DIR', _BANK)
RATIO_NPZ = os.path.join(HERE, 'ratio_grid3.npz')
KEYS4 = list(R.STEP)                               # H0, OM, WB, NS
BLOCKS = tuple(int(b) for b in os.environ.get('BLOCKS', '0,1,2').split(','))

ARMS = {
    'cr': dict(centre=dict(R.CENTRE), pref='cr', E=DI.E_leaf),
    'lcdm': dict(centre=dict(H0=67.40, OM=0.3150, WB=0.0224, NS=0.965), pref='lcdm', E=DI.E_stack),
}
_SUM_TAGS = {-0.12: 'Sm12', -0.06: 'Sm06', 0.00: 'S000', 0.06: 'S006',
             0.15: 'S015', 0.30: 'S030', 0.45: 'S045', 0.60: 'S060'}


# ** WHOSE SPECTRA HAVE TO EXIST BEFORE A SUM IS A NODE. **  By default BOTH arms', so that a
#   half-finished generation can never leave the two arms interpolated over different ranges, which
#   would make them two instruments rather than one comparison.  `SUM_ARMS` narrows it to one arm,
#   and it is narrowed for exactly one purpose: the CONTROL is scored first, as the order requires,
#   while the arm of record's own points are still generating.  ⌗ *Any run that COMPARES the two
#   must leave this at its default, and the receipt asserts that the comparison was made on the
#   same node set.*
SUM_ARMS = tuple(a for a in os.environ.get('SUM_ARMS', 'cr,lcdm').split(',') if a)


def available_sums(arms=None):
    """the sums whose spectra exist for every arm in `arms` (both, unless narrowed on purpose)"""
    need = tuple(arms) if arms else SUM_ARMS
    return sorted(s for s, t in _SUM_TAGS.items()
                  if all(os.path.exists(os.path.join(POL_DIR, f'{p}_{t}.npz')) for p in need))


def directions_ready(arm):
    return all(os.path.exists(os.path.join(POL_DIR, f"{ARMS[arm]['pref']}_{k}{s}.npz"))
               for k in KEYS4 for s in ('p', 'm'))


_Z = np.load(RATIO_NPZ)
_LS_R, _SG = _Z['ls'], _Z['grid']
_RTT, _REE, _DTE = _Z['ratio_tt'], _Z['ratio_ee'], _Z['dte_over_tt']
# each operator's response against Sum = 0, splined per multipole across the generated sums; the
# zero-sum operator itself is the reference the response multiplies
_R0TT, _R0EE = _RTT[0], _REE[0]
_FTT = np.zeros_like(_RTT)
_FEE = np.zeros_like(_REE)
_mtt, _mee = _R0TT > 0, _R0EE > 0
_FTT[:, _mtt] = _RTT[:, _mtt] / _R0TT[_mtt] - 1.0
_FEE[:, _mee] = _REE[:, _mee] / _R0EE[_mee] - 1.0
_SPL_TT = CubicSpline(_SG, _FTT, axis=0)
_SPL_EE = CubicSpline(_SG, _FEE, axis=0)
_SPL_TE = CubicSpline(_SG, _DTE, axis=0)
_SL_TT, _SL_EE = _SPL_TT(0.0, 1), _SPL_EE(0.0, 1)
_DTE0 = _DTE[0]


#: ⛭⛭ ** `LIVELENS` -- r7966+60, ON ORDER r7965 ①: THE LENSING OPERATOR MADE LIVE IN THE FOUR
#:   PARAMETERS, FROM THE INSTRUMENT'S OWN TWO BANKS.  DEFAULT OFF. **
#:   *The frozen operator below is a CAMB LambdaCDM lensed/unlensed ratio at six fixed constants
#:   (`lensing_operator3.py:41/44`) and takes the SUM alone, so the instrument's `Omega_m` response
#:   in the scored tail is missing the part lensing contributes -- and worse, `r7962` measured the
#:   frozen template's lensing response as ANTI-ALIGNED with the reference's there, `cos
#:   = -0.589961789` at `Sum = 0.06`, holding at `8` of `8` nodes.  So freezing costs more than
#:   omitting.*
#:   ⇒ With `LIVELENS=1` the three objects are read from `r7966`'s own grid, formed point by point
#:   from the instrument's banked unlensed spectra and its own extended `C_L^phiphi` through
#:   `camb.correlations.lensed_cls`, and the four offsets enter to FIRST ORDER in GRID STEPS from
#:   the eight direction points -- the same units `binned` expands the spectra in, which is the
#:   convention `r7954`'s units repair fixed and `check_model_units` asserts.
#: ⚠ ** THE ONE-ARGUMENT CALL IS UNCHANGED, with the switch off OR on. **  `off=None` means the
#:   four offsets are zero, which at the switch's own reference point is what a one-argument caller
#:   reads.  ⛔ *But the IDENTITY a gate can build on it is the OFF path's: at offset zero the
#:   one-argument identity and the switch's own coincide, which is why `r7966`'s call-site defect
#:   passed the shipped gate while every direction's response was missing.  `check_model_units`
#:   therefore asserts the identity AT EACH DIRECTION'S OWN OFFSET from `r7968` forward, which
#:   reduces to the one-argument identity exactly when the switch is off.*
#: ⛭⛭ ** DEFAULT ON since `r7968`+60, on order `r7967`: `69` RULED THE LIVE OPERATOR THE INSTRUMENT
#:   OF RECORD. **  The frozen template held the operator's parameter response at IDENTICALLY ZERO
#:   where `r7966`'s `Ⓛ⓶` measured it to be the larger part of the operator's behaviour -- one `H0`
#:   grid step moves the operator `16.07` times as far as a whole sum node does.  So the off path is
#:   kept, reachable with `LIVELENS=0`, as the HISTORICAL surface that earlier revisions measured on,
#:   and every receipt that re-derives one of their figures asks for it by name.
#:   ⌗ *The flip is a relabelling of which path is default and nothing else: `r7968`'s `Ⓣ⓵` asserts
#:   each path returns bit for bit what it returned under the opposite default.*
LIVELENS = os.environ.get('LIVELENS', '1') == '1'
#: ⛭⛭ ** `LIVEFREEZE` -- r7968+60, ON ORDER r7967 ②: THE OPERATOR'S PARAMETER DEPENDENCE SWITCHED
#:   OFF ONE DIRECTION AT A TIME, ITS SUM DEPENDENCE KEPT. **  A comma-separated list of the four
#:   direction keys, or `all`.  A frozen direction's offset contributes NOTHING to the operator, so
#:   that direction sees the operator the frozen template gave it -- a function of the sum alone --
#:   while the others keep their live response.  ⛔ *It changes nothing when `LIVELENS` is off, where
#:   the operator has no parameter dependence to freeze.*
LIVEFREEZE = frozenset(
    k for k in (x.strip().upper() for x in os.environ.get('LIVEFREEZE', '').split(','))
    if k and k != 'ALL') or (frozenset(('H0', 'OM', 'WB', 'NS'))
                             if os.environ.get('LIVEFREEZE', '').strip().lower() == 'all'
                             else frozenset())
_LIVE = None


def _live():
    """r7966's grid, loaded on first use so the default path never touches it"""
    global _LIVE
    if _LIVE is None:
        import glob as _glob
        #: ⛭⛭ `r8002`+60: WHICH grid, because a leg has its own.  *Unset is `r7966`'s, which is
        #:   what every landed read means; `LIVEGRID` names another FILE, so a revision that
        #:   re-solves the banks can put its own operators in front of the model without
        #:   overwriting a landed artefact that other receipts read.*
        _lg = os.environ.get('LIVEGRID')
        c = ([_lg] if _lg
             else _glob.glob(os.path.join(os.path.dirname(HERE), 'r7966_60_*',
                                          'live_ratio_grid.npz')))
        if not c or not os.path.exists(c[0]):
            raise SystemExit('LIVELENS=1 but the live ratio grid is not present: %r' % (c,))
        z = np.load(c[0], allow_pickle=True)
        tags = [str(t) for t in z['tags']]
        idx = {t: i for i, t in enumerate(tags)}
        lsL = np.asarray(z['ls'], float)
        rtt, ree, cte = z['ratio_tt'], z['ratio_ee'], z['dte_over_tt']
        #: the operators are built on r7966's own dense axis; carry them onto THIS module's axis
        #: so everything downstream -- `_bin_through`'s interpolation included -- is unchanged
        def on_axis(a):
            return np.interp(_LS_R, lsL, a)
        need_s = [t for t in ('Sm12', 'Sm06', 'S000', 'S006', 'S015', 'S030', 'S045', 'S060')
                  if t in idx]
        sg = np.asarray([{'Sm12': -0.12, 'Sm06': -0.06, 'S000': 0.0, 'S006': 0.06, 'S015': 0.15,
                          'S030': 0.30, 'S045': 0.45, 'S060': 0.60}[t] for t in need_s], float)
        stt = np.asarray([on_axis(rtt[idx[t]]) for t in need_s])
        see = np.asarray([on_axis(ree[idx[t]]) for t in need_s])
        ste = np.asarray([on_axis(cte[idx[t]]) for t in need_s])
        #: the four directions, as a response PER GRID STEP against the zero-sum point
        z0 = idx.get('S000')
        d = {}
        for k, (pt, mt) in dict(H0=('H0p', 'H0m'), OM=('OMp', 'OMm'),
                                WB=('WBp', 'WBm'), NS=('NSp', 'NSm')).items():
            if pt in idx and mt in idx and z0 is not None:
                r0t, r0e = on_axis(rtt[z0]), on_axis(ree[z0])
                mt_ok = r0t > 0
                me_ok = r0e > 0
                ftt = np.zeros_like(r0t)
                fee = np.zeros_like(r0e)
                ftt[mt_ok] = (on_axis(rtt[idx[pt]])[mt_ok]
                              - on_axis(rtt[idx[mt]])[mt_ok]) / (2.0 * r0t[mt_ok])
                fee[me_ok] = (on_axis(ree[idx[pt]])[me_ok]
                              - on_axis(ree[idx[mt]])[me_ok]) / (2.0 * r0e[me_ok])
                dte = (on_axis(cte[idx[pt]]) - on_axis(cte[idx[mt]])) / 2.0
                d[k] = (ftt, fee, dte)
        _LIVE = dict(tags=tags, sums=sg, s_tt=stt, s_ee=see, s_te=ste, dirs=d,
                     spl_tt=CubicSpline(sg, stt, axis=0) if sg.size > 3 else None,
                     spl_ee=CubicSpline(sg, see, axis=0) if sg.size > 3 else None,
                     spl_te=CubicSpline(sg, ste, axis=0) if sg.size > 3 else None)
    return _LIVE


def operators_at(sum_ev, off=None):
    """(RATIO_TT, RATIO_EE, c_TE) at this sum; below zero each is its own linear continuation

    With `LIVELENS=1` the four parameter offsets enter too, to first order in GRID STEPS; `off`
    defaults to zero in all four, so the one-argument call is what it always was.
    """
    s = float(sum_ev)
    if not LIVELENS:
        if s >= 0.0:
            return (_R0TT * (1.0 + _SPL_TT(s)), _R0EE * (1.0 + _SPL_EE(s)), _SPL_TE(s))
        return (_R0TT * (1.0 + _SL_TT * s), _R0EE * (1.0 + _SL_EE * s),
                _DTE0 + (_SPL_TE(0.0, 1)) * s)
    L = _live()
    if L['spl_tt'] is None:
        raise SystemExit('LIVELENS=1 but the live grid has fewer than four sum nodes')
    lo, hi = float(L['sums'][0]), float(L['sums'][-1])
    sc = min(max(s, lo), hi)
    rtt, ree, cte = L['spl_tt'](sc), L['spl_ee'](sc), L['spl_te'](sc)
    if s < lo or s > hi:                       # outside the banked range, the end slope continues
        edge = lo if s < lo else hi
        rtt = rtt + L['spl_tt'](edge, 1) * (s - edge)
        ree = ree + L['spl_ee'](edge, 1) * (s - edge)
        cte = cte + L['spl_te'](edge, 1) * (s - edge)
    if off:
        for k, v in off.items():
            #: ⛭ r7968: a direction named in `LIVEFREEZE` contributes nothing, so it sees the
            #: operator as a function of the sum alone while the others stay live
            if k in LIVEFREEZE:
                continue
            if k in L['dirs'] and v:
                ftt, fee, dte = L['dirs'][k]
                rtt = rtt * (1.0 + float(v) * ftt)
                ree = ree * (1.0 + float(v) * fee)
                cte = cte + float(v) * dte
    return (rtt, ree, cte)


def _load(arm, tag):
    z = np.load(os.path.join(POL_DIR, f"{ARMS[arm]['pref']}_{tag}.npz"), allow_pickle=True)
    return (np.asarray(z['ls'], float), np.asarray(z['Dl'], float),
            np.asarray(z['Dl_TE'], float), np.asarray(z['Dl_EE'], float))


def _bin_through(ops, ls, tt, te, ee):
    """apply the three operators on the spectrum's own axis and bin the result

    ** TE's correction is a RATIO TO TT and is applied as such **, so the instrument's own TT
    carries it and the free amplitude cancels.
    """
    rtt, ree, cte = ops
    itt = np.interp(ls, _LS_R, rtt)
    iee = np.interp(ls, _LS_R, ree)
    icte = np.interp(ls, _LS_R, cte)
    return SC.bin_three(ls, tt * itt, te + icte * tt, ee * iee)


class Model3:
    """the 555-bin model and its chi^2, as a function of the four offsets and the sum"""

    def __init__(self, arm, blocks=BLOCKS):
        self.arm, self.blocks = arm, tuple(blocks)
        sums = available_sums()
        if len(sums) < 4:
            raise SystemExit(f'only {len(sums)} sum node(s) present for both arms -- not enough')
        if not directions_ready(arm):
            raise SystemExit(f'{arm}: the four directions are not all generated yet')
        rows = []
        for s in sums:
            rows.append(_bin_through(operators_at(s), *_load(arm, _SUM_TAGS[s])))
        rows = np.asarray(rows)
        self.ok = (np.isfinite(rows).all(axis=0) & np.isin(SC.BLOCK, list(self.blocks)))
        self.nb = int(self.ok.sum())
        self.s_lo, self.s_hi = float(sums[0]), float(sums[-1])
        self.base = CubicSpline(np.asarray(sums, float), rows[:, self.ok], axis=0)
        # the four banked directions, binned through the operators at each OPERATOR-grid sum; the
        # directions themselves are at zero sum, which is where they were generated, and that is
        # stated rather than hidden
        raw = {k: {sg: _load(arm, f'{k}{sg}') for sg in ('p', 'm')} for k in KEYS4}
        b0 = {k: None for k in KEYS4}
        g, h = {k: [] for k in KEYS4}, {k: [] for k in KEYS4}
        base0 = _load(arm, _SUM_TAGS[0.00])
        for s in _SG:
            ops = operators_at(float(s))
            b = _bin_through(ops, *base0)[self.ok]
            for k in KEYS4:
                #: ⛭⛭ r7966+60: WITH `LIVELENS=1` EACH DIRECTION IS BINNED THROUGH THE OPERATOR AT
                #:   ITS OWN OFFSET, and that is the whole point of the switch rather than a detail.
                #:   ⛔ *The first run of `r7966` wired the offsets into `operators_at` and left THIS
                #:   call site at one argument, so every direction was binned through the operator at
                #:   offset ZERO -- the baseline moved, the switch-on digest changed, and the
                #:   parameter response the repair exists to create never entered the series at all.
                #:   The shares came back within one per cent of the frozen ones, which is what
                #:   caught it.*  With the switch off both lines are the one-argument call they were,
                #:   so the off path is untouched.
                ops_p = operators_at(float(s), {k: +1.0}) if LIVELENS else ops
                ops_m = operators_at(float(s), {k: -1.0}) if LIVELENS else ops
                mp = _bin_through(ops_p, *raw[k]['p'])[self.ok]
                mm = _bin_through(ops_m, *raw[k]['m'])[self.ok]
                # ⛔⛭⛭ r7954 (60), ON ORDER r7953's RULING ⓵ OF THE r7952 FORK -- THE UNITS REPAIR.
                #   ** `binned` expands this series in `x4`, and `phys`, `chi2_barrier` and the BAO
                #   term `chi2` adds all read that SAME `x4` as an offset in GRID STEPS.  The two
                #   divisors below made the series a Taylor expansion in PHYSICAL units instead, so
                #   the CMB term and the BAO term of one `chi^2` sat at two cosmologies -- `3.8778`
                #   per cent apart in `Omega_m` at the calibrated node -- and `chi2_barrier`'s
                #   `|x4| <= 6` bounded nothing. **
                #   ⇒ *For `v` in steps the coefficients ARE these differences, undivided: then
                #   `b + g + h/2` at `v = +1` is exactly `mp`, which is the bank's own point.  That
                #   identity is now a gate (`corpus/check_model_units.py`), because `r7952` showed
                #   no cosine test can catch this class: a cosine is invariant under a positive
                #   rescaling of either vector, and `1/STEP` is one positive number per parameter.*
                #   ⌗ The CMB model as a function of PHYSICAL `Omega_m` is the SAME function before
                #   and after -- `(mp - mm)/(2 STEP)` IS `dm/dOmega` -- so every cosine, share and
                #   condition number this line published stands.  What moves is the POINT.
                g[k].append((mp - mm) / 2.0)
                h[k].append(mp - 2 * b + mm)
            b0[k] = b
        self.g = {k: CubicSpline(_SG, np.asarray(g[k]), axis=0) for k in KEYS4}
        self.h = {k: CubicSpline(_SG, np.asarray(h[k]), axis=0) for k in KEYS4}
        self.F = SC.fisher_for(self.ok)
        self.d = SC.X_DATA[self.ok]
        self.pos = SC.POSITIVE[self.ok]
        self._bao, self._bao_spl = {}, None
        #: ⛭ `r7934`: one cheap ruler per node, built on demand; empty and unused with RDSELF off
        self._rdself, self._rd_ctrl = {}, None

    # ── the ruler, exactly as r7838 left it ─────────────────────────────────────────────────────
    RD_BOUNDS = (100.0, 220.0)
    RD_BORROWED = (120.0, 170.0)

    # ⛭⛭ ** RDFIX: THE RULER CALIBRATED INSTEAD OF MINIMISED, r7854 (60) ON ORDER r7851 ④. **
    # *The published analysis calibrates `r_d` from the sound horizon at the drag epoch; this
    # harness MINIMISES it, and `cc66` measured the two treatments as materially different
    # constraints -- `chi2_bao` of `31.63` at a calibrated `147.06` Mpc against `14.56` at a
    # minimised `148.66`.  The order asks that BOTH be carried in the control re-run so the ruler's
    # effect and the potential's are read apart.*
    #   ⚠ ** THIS INSTRUMENT CARRIES NO DRAG-EPOCH SOUND HORIZON OF ITS OWN **, only `r_s` at
    #   recombination, so a calibrated value has to come from somewhere.  `RDFIX` takes it as a
    #   NUMBER FROM THE CALLER, who states where it came from, rather than this file deriving one
    #   it cannot derive.  *For the control that number is the reference pipeline's own `rdrag` at
    #   the control's cosmology, which is legitimate because the control IS the reference's model.
    #   For the arm of record it would not be, and the receipt says so rather than carrying it.*
    # ⚠ DEFAULT UNSET: the ruler is minimised exactly as before, and the cached key carries the
    #   mode so the two treatments cannot share an entry.
    RDFIX = (float(os.environ['RDFIX']) if os.environ.get('RDFIX') else None)

    # ⛭⛭ ** RDSELF: THE RULER FROM THIS INSTRUMENT'S OWN BACKGROUND, r7934 (60) ON ORDER r7933 ①. **
    # *`RDFIX` above takes `r_d` as a NUMBER FROM THE CALLER, so in that mode -- and in the
    # minimised mode too -- the BAO term cannot see `Sum`, `omega_b` or `omega_m` THROUGH THE RULER
    # at all.  `69` found that at `r7929` and `cc66` priced it: freezing the ruler discards `+1.04`,
    # `+1.91` and `+1.75` in chi^2 at `Sum` = 0.06, 0.15 and 0.30, about a limit's worth, at every
    # nonzero sum.*
    #   ⇒ ** With this set the ruler is the sound-horizon integral on THIS instrument's own rate to
    #   the drag epoch, evaluated at each point's own `(H0, Omega_m, omega_b, Sum)`. **  The
    #   integrand is the instrument's `rs_from`, unchanged; only the upper limit moves, and that
    #   endpoint is BORROWED from Eisenstein & Hu (1998) eq. (4) because this instrument solves no
    #   drag epoch of its own -- which is the limitation the note above already states about `r_s`.
    # ⛔ ** ANCHORED, as `69` RULED at `r7933`. **  *`r_d = ANCHOR * r_d_self(theta) /
    #   r_d_self(control)`, so the calibrated column's LEVEL stays what `RDFIX` was defined to carry
    #   -- the reference's `rdrag` at the control's cosmology -- and what the switch adds is the
    #   DEPENDENCE alone.  `r7932` measured the unanchored level `2.65` per cent high as a pure
    #   offset carried by the borrowed endpoint, and the anchor removes it BY CONSTRUCTION rather
    #   than repairing it.*
    # ⚠ DEFAULT UNSET = BYTE-IDENTICAL: with this off nothing below runs and no module is imported.
    RDSELF = (os.environ.get('RDSELF', '0') == '1')
    #: the reference's drag ruler at the control's own point, `cc66`'s `㉗ ③` as `r7931` states it
    RDSELF_ANCHOR = float(os.environ.get('RDSELF_ANCHOR', '145.808'))
    #: the control's own point, which the anchor's denominator is taken at -- one constant, not one
    #: per node, because `69`'s ruling names `r_d_self(control)` and the control is one point
    RDSELF_AT = (68.5455795, 0.31482102786748034, 0.02239991655301307, 0.06)

    def _ruler(self, sum_ev):
        """the cheap exact evaluator for this node, built on one instrument import

        ⛭ `r7934`'s `rd_fast`: the instrument's own integrand with the rate rebuilt from its own
        closed forms and the one mass-dependent Fermi-Dirac shape tabulated per node from the
        instrument itself.  Its three controls are `r7934`'s `wire_check.py` and the error of
        record is measured there, not asserted here.
        """
        key = round(float(sum_ev), 6)
        if key not in self._rdself:
            import glob as _g
            _d = _g.glob(os.path.join(os.path.dirname(HERE), 'r7934_60_*'))
            if not _d:
                raise RuntimeError('RDSELF is set but r7934\'s evaluator is not in the tree')
            if _d[0] not in sys.path:
                sys.path.insert(0, _d[0])
            import rd_fast as _RF
            _pt = dict(LH0=repr(self.RDSELF_AT[0]), LOM=repr(self.RDSELF_AT[1]),
                       WBH2=repr(self.RDSELF_AT[2]))
            self._rdself[key] = _RF.Ruler(_RF.tabulate(key, _pt))
        return self._rdself[key]

    def _rd_control(self):
        """`r_d_self` at the control's own point -- the anchor's denominator, computed once"""
        if self._rd_ctrl is None:
            h0, om, wb, s0 = self.RDSELF_AT
            self._rd_ctrl = float(self._ruler(s0).r_d(h0, om, wb))
        return self._rd_ctrl

    def rd_self(self, H0, OM, WB, sum_ev):
        """the ANCHORED ruler at this point, in Mpc"""
        raw = float(self._ruler(sum_ev).r_d(float(H0), float(OM), float(WB)))
        return self.RDSELF_ANCHOR * raw / self._rd_control()

    def bao_rdself(self, H0, OM, WB, sum_ev):
        """the BAO term with the ruler this instrument computes -- `(chi2, r_d)`, cached"""
        key = (round(H0, 6), round(OM, 7), round(float(WB), 8), round(float(sum_ev), 6), 'rdself')
        if key not in self._bao:
            rd = self.rd_self(H0, OM, WB, sum_ev)
            self._bao[key] = (float(DI.chi2_bao(H0, OM, rd, ARMS[self.arm]['E'])), float(rd))
        return self._bao[key]

    def bao_direct(self, H0, OM, bounds=None):
        b = self.RD_BOUNDS if bounds is None else tuple(bounds)
        key = (round(H0, 6), round(OM, 7), b, self.RDFIX)
        if key not in self._bao:
            if self.RDFIX is not None:
                self._bao[key] = (float(DI.chi2_bao(H0, OM, self.RDFIX,
                                                    ARMS[self.arm]['E'])), float(self.RDFIX))
            else:
                r = minimize_scalar(lambda rd: DI.chi2_bao(H0, OM, rd, ARMS[self.arm]['E']),
                                    bounds=b, method='bounded')
                self._bao[key] = (float(r.fun), float(r.x))
        return self._bao[key]

    def _build_bao_spline(self, half_steps=6, n_h0=17, n_om=401):
        c = ARMS[self.arm]['centre']
        h0 = np.linspace(c['H0'] - half_steps * R.STEP['H0'],
                         c['H0'] + half_steps * R.STEP['H0'], n_h0)
        om = np.linspace(c['OM'] - half_steps * R.STEP['OM'],
                         c['OM'] + half_steps * R.STEP['OM'], n_om)
        Z = np.empty((n_h0, n_om))
        for i, a in enumerate(h0):
            for j, b in enumerate(om):
                Z[i, j] = self.bao_direct(float(a), float(b))[0]
        self._bao_lo = (float(h0[0]), float(om[0]))
        self._bao_hi = (float(h0[-1]), float(om[-1]))
        self._bao_spl = RectBivariateSpline(h0, om, Z, kx=3, ky=3, s=0)

    def bao_error(self, rng, m=200):
        # ** under RDFIX the term is evaluated exactly, so the tabulation error IS zero -- reported
        #    as zero because nothing is tabulated, not because a check was skipped. **
        if self.RDFIX is not None:
            return 0.0
        if self._bao_spl is None:
            self._build_bao_spline()
        lo, hi = self._bao_lo, self._bao_hi
        worst = 0.0
        for _ in range(m):
            a = lo[0] + (hi[0] - lo[0]) * rng.random()
            b = lo[1] + (hi[1] - lo[1]) * rng.random()
            worst = max(worst, abs(float(self._bao_spl(a, b)[0, 0]) - self.bao_direct(a, b)[0]))
        return float(worst)

    def bao_truncation(self, half_steps=6, n=21):
        """over the tabulated box: how often the BORROWED bracket binds, and the worst chi^2 it adds

        r7838 established that r7836's `(120, 170)` bracket BINDS over about a sixth of the box, so
        the ruler was pinned to an endpoint rather than marginalised.  The measurement is repeated
        here on this arm's own ruler rather than carried across as a remembered number.
        """
        c = ARMS[self.arm]['centre']
        lo, hi = self.RD_BORROWED
        bound, worst, tot = 0, 0.0, 0
        for a in np.linspace(c['H0'] - half_steps * R.STEP['H0'],
                             c['H0'] + half_steps * R.STEP['H0'], n):
            for b in np.linspace(c['OM'] - half_steps * R.STEP['OM'],
                                 c['OM'] + half_steps * R.STEP['OM'], n):
                free = self.bao_direct(float(a), float(b))
                pin = self.bao_direct(float(a), float(b), bounds=self.RD_BORROWED)
                tot += 1
                if pin[1] <= lo + 1e-4 or pin[1] >= hi - 1e-4:
                    bound += 1
                    worst = max(worst, pin[0] - free[0])
        return dict(points=tot, bound=bound, fraction=bound / float(tot), worst_chi2_added=worst)

    def chi2_bao(self, H0, OM, WB=None, sum_ev=None):
        # ⛭⛭ ** RDSELF FIRST, AND IT REFUSES RATHER THAN FALLING BACK, r7934. **  *A caller that
        # cannot supply `omega_b` and the sum cannot be given a ruler that sees them, and silently
        # handing it the frozen one would be the defect this switch exists to remove, wearing the
        # switch's name.*
        if self.RDSELF:
            if WB is None or sum_ev is None:
                raise RuntimeError('RDSELF is set but this caller supplied no omega_b or sum: '
                                   'the ruler cannot be evaluated and will not be faked')
            return self.bao_rdself(H0, OM, WB, sum_ev)
        # ⛭ ** WITH THE RULER FIXED THERE IS NOTHING TO TABULATE AWAY, r7854. **  *The spline exists
        # to avoid the inner minimisation over `r_d` at every likelihood call.  Under `RDFIX` there
        # is no inner minimisation -- one evaluation of the term -- so the EXACT value is as cheap
        # as the interpolated one and the spline is simply not used.*
        #   ⚠ And it must not be: the sampler's own guard measured the tabulation at `2.369e-01`
        #   against a required `1e-3` in this mode, because a term that is sharp in `(H0, Om)` once
        #   the ruler no longer absorbs their variation is not captured by the grid built for the
        #   smooth one.  ** The guard was right and is left exactly as it is. **
        if self.RDFIX is not None:
            return self.bao_direct(H0, OM)
        if self._bao_spl is None:
            self._build_bao_spline()
        lo, hi = self._bao_lo, self._bao_hi
        if not (lo[0] <= H0 <= hi[0] and lo[1] <= OM <= hi[1]):
            return self.bao_direct(H0, OM)
        return (float(self._bao_spl(H0, OM)[0, 0]), float('nan'))

    # ── the score ───────────────────────────────────────────────────────────────────────────────
    def binned(self, x4, sum_ev):
        s = float(np.clip(sum_ev, self.s_lo, self.s_hi))
        m = np.asarray(self.base(s), float).copy()
        for k, v in zip(KEYS4, x4):
            m = m + np.asarray(self.g[k](max(s, 0.0)), float) * v \
                  + 0.5 * np.asarray(self.h[k](max(s, 0.0)), float) * v * v
        return m

    def chi2_cmb(self, x4, sum_ev):
        m = self.binned(x4, sum_ev)
        if not np.all(np.isfinite(m)) or np.any(m[self.pos] <= 0):
            return 1e12
        A = float((m @ self.F @ self.d) / (m @ self.F @ m))
        r = self.d - A * m
        return float(r @ self.F @ r)

    def phys(self, x4, sum_ev):
        c = ARMS[self.arm]['centre']
        return dict(H0=c['H0'] + R.STEP['H0'] * x4[0], OM=c['OM'] + R.STEP['OM'] * x4[1],
                    WB=c['WB'] + R.STEP['WB'] * x4[2], NS=c['NS'] + R.STEP['NS'] * x4[3],
                    MNU=float(sum_ev))

    def chi2(self, x5, bao=True):
        x4, s = x5[:4], float(x5[4])
        if not (self.s_lo <= s <= self.s_hi):
            return 1e12
        c = self.chi2_cmb(x4, s)
        if bao:
            p = self.phys(x4, s)
            #: ⛭ `r7934`: the sum and `omega_b` are passed ALWAYS and ignored unless RDSELF is set,
            #:   so the landed path takes the same numbers it always did.
            c += self.chi2_bao(p['H0'], p['OM'], p['WB'], s)[0]
        return c

    def chi2_barrier(self, x5, lo=None):
        """the same chi^2 with the infeasible region SLOPED, for a minimiser -- r7838's own fix,
        after Powell reported a flat penalty plateau as a minimum."""
        x4, s = np.asarray(x5[:4], float), float(x5[4])
        slo = self.s_lo if lo is None else lo
        v = max(0.0, slo - s) + max(0.0, s - self.s_hi) \
            + float(np.sum(np.maximum(0.0, np.abs(x4) - 6.0)))
        if v > 0:
            return 1e6 + 1e6 * v * v
        m = self.binned(x4, s)
        if not np.all(np.isfinite(m)):
            return 1e6
        neg = float(np.sum(np.maximum(0.0, -m[self.pos]) ** 2)) \
            / max(float(np.mean(np.abs(m))) ** 2, 1e-300)
        if neg > 0:
            return 1e6 + 1e6 * neg
        A = float((m @ self.F @ self.d) / (m @ self.F @ m))
        r = self.d - A * m
        p = self.phys(x4, s)
        return float(r @ self.F @ r) + self.chi2_bao(p['H0'], p['OM'], p['WB'], s)[0]
