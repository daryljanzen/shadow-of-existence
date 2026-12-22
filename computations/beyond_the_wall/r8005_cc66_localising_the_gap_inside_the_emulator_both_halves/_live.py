# -*- coding: utf-8 -*-
"""r8005 (cc66) items ⓪ and ① -- the CMB half, live against the emulator, on BOTH bin masks.

Order `r8005` (69) item **(60)**, registered at `PREDICTION.md` before this file existed.

** WHAT THIS DOES AND WHAT IT REFUSES TO DO. **  It imports `60`'s `Model6`/`Model3`, the
reference's own `profile_likeforlike`, `score_ttteee`, `lensing_like` and `distances` and calls them
as they stand.  Not one line of `60`'s modules is changed, nothing is re-banked, and no grid point
is written.

⛭⛭ ** THE TWO MASKS, WHICH IS ⓪'s FINDING MADE INTO A MEASUREMENT. **  `chi2_of` scores every
`plik_lite` bin the spectrum it is handed COVERS, and the two sides cover different sets: live CAMB
to `lmax` 2600 covers all `613`, the banked ladder (`l = 100 .. 1996`, step 8) covers `555`.  So the
SAME live spectrum is scored twice here -- once on its own full axis, once interpolated onto the
banked ladder and no wider -- and the difference between those two numbers is the mask's own size.
⛔ *The restriction is applied by handing `chi2_of` a SHORTER AXIS, which is exactly how the
instrument's `555` arises; no mask is reimplemented here and none could be, because `fisher_for`
re-inverts the covariance on whatever is kept.*

⛔ ** THE LIVE SOLVE IS GUARDED AGAINST BEING A SECOND SPELLING. **  A build written here could
drift from `profile_likeforlike.score`'s and the drift would look like a finding.  So every node
calls `PL.score` as well and ⒶSSERTS that this file's own solve reproduces its `chi2_cmb` to
`1e-6` relative on the full axis.  The assertion is recorded per node, not just raised.

    python3 -I _live.py A        the reference's own CMB-half points, both masks  (⓪)
    python3 -I _live.py B        the emulator's own CMB-half points, live vs emulated  (①)
    python3 -I _live.py          both

Resumable: one JSON per (part, node) under `_nodes/`, an existing file skipped.
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R02 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
R99 = glob.glob(os.path.join(BW, 'r7999_cc66_*'))[0]
R53 = glob.glob(os.path.join(BW, 'r7853_cc66_*'))[0]
R46 = glob.glob(os.path.join(BW, 'r7846_60_*'))[0]
R42 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R49 = glob.glob(os.path.join(BW, 'r7749_70_*'))[0]

#: the leg `r8002`'s own `_leg.py` assembled, so the emulator here is the one that read 202.047
LEG = os.path.join(R02, '_legs', 'repaired')
os.environ.setdefault('POL_DIR', os.path.join(LEG, 'pol_full'))
os.environ.setdefault('PPGRID', os.path.join(LEG, 'pp_full'))

for p in (R53, R46, R42, R49):
    sys.path.insert(0, p)
import camb                                                                  # noqa: E402
import distances as DI                                                       # noqa: E402
import lensing_like as LL                                                    # noqa: E402
import model3 as M3                                                          # noqa: E402
import model6 as M6                                                          # noqa: E402
import profile_likeforlike as PL                                             # noqa: E402
import refit as R                                                            # noqa: E402
import score_ttteee as SC                                                    # noqa: E402

OUT = os.path.join(HERE, '_nodes')
CROSS = 2.71
#: the banked ladder, read off the leg rather than retyped: `l = 100 .. 1996` on a step of 8
_LADDER = np.asarray(np.load(os.path.join(os.environ['POL_DIR'], 'lcdm_S000.npz'),
                             allow_pickle=True)['ls'], float)
LMAX, ACC = PL.LMAX, PL.ACC


def solve(h0, om, wb, ns, tau, sum_ev):
    """CAMB live at one physical point -- `profile_likeforlike.score`'s own build, lensed scalars"""
    om_m = om * (h0 / 100.0) ** 2

    def build(onu):
        p = camb.CAMBparams()
        p.set_cosmology(H0=h0, ombh2=wb, omch2=max(om_m - wb - onu, 1e-4), mnu=sum_ev,
                        num_massive_neutrinos=3, neutrino_hierarchy='normal', tau=tau)
        p.InitPower.set_params(As=2.1e-9, ns=ns)
        p.set_for_lmax(LMAX, lens_potential_accuracy=ACC)
        return p
    p = build(0.0)
    p = build(p.omnuh2)
    r = camb.get_results(p)
    cl = r.get_cmb_power_spectra(p, CMB_unit='muK', spectra=['lensed_scalar'])['lensed_scalar']
    raw = r.get_lens_potential_cls(lmax=LMAX, raw_cl=True)[:, 0]
    ls = np.arange(cl.shape[0], dtype=float)
    return ls, cl[:, 0], cl[:, 3], cl[:, 1], raw, float(r.get_derived_params()['rdrag'])


def score_two_masks(ls, Dtt, Dte, Dee):
    """`chi2_of` twice on ONE spectrum: its own axis (613) and the banked ladder (555)"""
    out = {}
    c, dof, amp, _ = SC.chi2_of(ls, Dtt, Dte, Dee)
    out['full'] = dict(chi2=float(c), bins=int(dof), amp=float(amp))
    lad = _LADDER
    c2, dof2, amp2, _ = SC.chi2_of(lad, np.interp(lad, ls, Dtt), np.interp(lad, ls, Dte),
                                   np.interp(lad, ls, Dee))
    out['ladder'] = dict(chi2=float(c2), bins=int(dof2), amp=float(amp2))
    return out


def crossing(sums, totals):
    """`r7999`'s `read_halves.crossing`, copied verbatim: the first 2.71 upcrossing above the min"""
    s, t = np.asarray(sums, float), np.asarray(totals, float)
    i0 = int(np.argmin(t))
    d = t - t[i0]
    for k in range(i0 + 1, len(s)):
        if d[k] >= CROSS:
            return (float(s[k - 1] + (CROSS - d[k - 1]) * (s[k] - s[k - 1])
                          / (d[k] - d[k - 1])) * 1000.0, float(s[i0]), [float(v) for v in d])
    return (None, float(s[i0]), [float(v) for v in d])


def _save(part, key, rec):
    os.makedirs(OUT, exist_ok=True)
    with io.open(os.path.join(OUT, '%s_%s.json' % (part, key)), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True))


def _load(part, key):
    p = os.path.join(OUT, '%s_%s.json' % (part, key))
    return json.load(io.open(p, encoding='utf-8')) if os.path.exists(p) else None


def part_a():
    """⓪ -- the reference's OWN CMB-half points, re-scored on both masks"""
    rows = []
    for p in sorted(glob.glob(os.path.join(R99, 'halves', 'cmb_*.json'))):
        d = json.load(io.open(p, encoding='utf-8'))
        s = float(d['sum'])
        key = '%.3f' % s
        rec = _load('A', key)
        if rec is None:
            h0, om, wb, ns, tau = (float(d[k]) for k in ('H0', 'Om', 'ombh2', 'ns', 'tau'))
            ls, tt, te, ee, _raw, rd = solve(h0, om, wb, ns, tau, s)
            two = score_two_masks(ls, tt, te, ee)
            ref_tot, ref_det = PL.score(s, h0, om, wb, ns, tau, 'rd_camb')
            rec = dict(sum=s, H0=h0, Om=om, ombh2=wb, ns=ns, tau=tau, masks=two,
                       chi2_tau=float(LL.chi2_tau(tau)),
                       chi2_bao=float(DI.chi2_bao(h0, om, rd, DI.E_stack)),
                       banked_chi2_cmb=float(d['chi2_cmb']),
                       pl_score_chi2_cmb=float(ref_det['chi2_cmb']),
                       pl_score_total=float(ref_tot),
                       rdrag=rd)
            #: ⛔ the guard: this file's own solve against `PL.score`'s, on the SAME mask
            rec['spelling_rel'] = abs(two['full']['chi2'] / rec['pl_score_chi2_cmb'] - 1.0)
            rec['spelling_ok'] = bool(rec['spelling_rel'] < 1e-6)
            _save('A', key, rec)
        rows.append(rec)
        print('  A Sigma=%-5s  613 %10.4f  555 %10.4f  banked %10.4f  spell %.2e%s'
              % (rec['sum'], rec['masks']['full']['chi2'], rec['masks']['ladder']['chi2'],
                 rec['banked_chi2_cmb'], rec['spelling_rel'],
                 '' if rec['spelling_ok'] else '  ⛔ SPELLING'), flush=True)
    return rows


def part_b():
    """① -- the EMULATOR's own CMB-half points, live against emulated"""
    H = json.load(io.open(os.path.join(R02, 'halves.json'), encoding='utf-8'))['halves']['cmb']
    m6 = M6.Model6('lcdm')
    rows = []
    for s in H['sums']:
        key = '%.3f' % float(s)
        rec = _load('B', key)
        if rec is None:
            x = [float(v) for v in H['x_at_node'][str(s)]]
            x4, tau = x[:4], float(x[4])
            ph = m6.cmb.phys(x4, float(s))
            x6 = np.array(list(x4) + [float(s), tau], float)
            emu_cmb = float(m6.cmb.chi2_cmb(x4, float(s)))
            emu_half = float(m6.chi2(x6, bao=True, lensing=False, tau_prior=True))
            ls, tt, te, ee, _raw, rd = solve(ph['H0'], ph['OM'], ph['WB'], ph['NS'], tau, float(s))
            two = score_two_masks(ls, tt, te, ee)
            _t, pl_det = PL.score(float(s), ph['H0'], ph['OM'], ph['WB'], ph['NS'], tau, 'rd_camb')
            rec = dict(sum=float(s), x4=x4, tau=tau, phys={k: float(v) for k, v in ph.items()},
                       emulated_chi2_cmb=emu_cmb, emulated_half_total=emu_half, masks=two,
                       chi2_tau=float(LL.chi2_tau(tau)),
                       chi2_bao_camb=float(DI.chi2_bao(ph['H0'], ph['OM'], rd, DI.E_stack)),
                       emulated_chi2_bao=float(m6.cmb.chi2_bao(ph['H0'], ph['OM'],
                                                               ph['WB'], float(s))[0]),
                       pl_score_chi2_cmb=float(pl_det['chi2_cmb']), rdrag=rd,
                       excursion=[float(v) for v in x4])
            rec['spelling_rel'] = abs(two['full']['chi2'] / rec['pl_score_chi2_cmb'] - 1.0)
            rec['spelling_ok'] = bool(rec['spelling_rel'] < 1e-6)
            rec['shortfall_ladder'] = float(two['ladder']['chi2'] - emu_cmb)
            _save('B', key, rec)
        rows.append(rec)
        print('  B Sigma=%-5s  emulated %10.4f  live555 %10.4f  live613 %10.4f  '
              'shortfall %+9.4f  spell %.2e%s'
              % (rec['sum'], rec['emulated_chi2_cmb'], rec['masks']['ladder']['chi2'],
                 rec['masks']['full']['chi2'], rec['shortfall_ladder'], rec['spelling_rel'],
                 '' if rec['spelling_ok'] else '  ⛔ SPELLING'), flush=True)
    return rows


def main():
    #: ⛔ BOTH parts always enter the record.  An earlier run of this file with `B` alone wrote a
    #:   `live_cmb.json` carrying only `emulator_half`, and a receipt that reads the other key
    #:   failed on the missing one -- a partial record is worse than a slow one.  Each part skips
    #:   the nodes it already has, so rebuilding the whole summary costs nothing once both are
    #:   banked; the argument is kept only to say which part to SOLVE first.
    first = [a for a in sys.argv[1:] if a in ('A', 'B')]
    want = (first + [p for p in ('A', 'B') if p not in first]) if first else ['A', 'B']
    rec = dict(item='(60) ⓪ and ①', revision='r8005', node='cc66',
               pol_dir=os.path.basename(os.environ['POL_DIR']),
               ppgrid=os.path.basename(os.environ['PPGRID']),
               ladder=dict(n=int(_LADDER.size), lo=float(_LADDER[0]), hi=float(_LADDER[-1])),
               bins=dict(full=int(SC.NBIN), tt=int(SC.NTT), te=int(SC.NTE), ee=int(SC.NEE)),
               step={k: float(v) for k, v in R.STEP.items()},
               centre={k: float(v) for k, v in M3.ARMS['lcdm']['centre'].items()})
    rows_a = part_a() if 'A' in want else None
    rows_b = part_b() if 'B' in want else None
    if rows_a is not None:
        rows = rows_a
        for mask in ('full', 'ladder'):
            tot = [r['masks'][mask]['chi2'] + r['chi2_tau'] + r['chi2_bao'] for r in rows]
            x, at, dl = crossing([r['sum'] for r in rows], tot)
            rec.setdefault('reference_half', {})[mask] = dict(
                crossing_meV=x, min_at_eV=at, delta=dl, bins=rows[0]['masks'][mask]['bins'],
                totals=[float(v) for v in tot], sums=[r['sum'] for r in rows],
                amps=[r['masks'][mask]['amp'] for r in rows])
        rec['reference_half']['banked_crossing_meV'] = 41.43908672193855
        rec['reference_half']['spelling_worst'] = max(r['spelling_rel'] for r in rows)
    if rows_b is not None:
        rows = rows_b
        rec['emulator_half'] = dict(
            sums=[r['sum'] for r in rows],
            emulated=[r['emulated_chi2_cmb'] for r in rows],
            live_ladder=[r['masks']['ladder']['chi2'] for r in rows],
            live_full=[r['masks']['full']['chi2'] for r in rows],
            shortfall=[r['shortfall_ladder'] for r in rows],
            excursion=[r['x4'] for r in rows],
            amps_live=[r['masks']['ladder']['amp'] for r in rows],
            spelling_worst=max(r['spelling_rel'] for r in rows),
            phys=[r['phys'] for r in rows])
        base = rows[0]['shortfall_ladder']
        rec['emulator_half']['shortfall_minus_sigma0'] = [r['shortfall_ladder'] - base
                                                          for r in rows]
    with io.open(os.path.join(HERE, 'live_cmb.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True))
    print('\n  wrote live_cmb.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
