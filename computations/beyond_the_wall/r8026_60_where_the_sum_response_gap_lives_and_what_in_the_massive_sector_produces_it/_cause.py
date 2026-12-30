# -*- coding: utf-8 -*-
r"""r8026 (60) ② -- WHAT IN THE MASSIVE SECTOR PRODUCES IT: THE MASS SPLIT, TESTED BY THE MATCHED
CAMB SETTING.

`r8025` (69) ②: *"Name which part of the massive-neutrino sector produces it -- the background
ρ_ν(a), the perturbations, the lensing potential's suppression, the hierarchy's mass split -- and
test the leading candidate with its own off-switch or a matched CAMB setting."*

** THE CANDIDATE, READ OFF THE INSTRUMENT'S OWN SOURCE AND NOT INFERRED FROM A SWITCH NAME. **
`ACOUSTIC_two_arm.py:1095`:

    HY_of = CubicSpline(eg, (MNU / 3.0) * ag / _T_NU0_EV)      # y(a) = m_nu/T_nu(a) per species

⇒ *The instrument carries **three EQUAL eigenstates of `Σ/3`** -- a DEGENERATE split.  cc66's
`_live.solve` hands CAMB `neutrino_hierarchy='normal'`.  These are not the same physics, and how
different they are depends on Σ: at `Σ = 0.06` CAMB's normal hierarchy collapses to ONE massive
eigenstate of `0.06` eV with TWO STILL MASSLESS, while the instrument carries three of `0.02` eV.*

** THE LABEL THAT MISLEADS, NAMED SO IT STOPS MISLEADING. **  The banked configs carry
`NUHIER: True`, and `NUHIER` is `ACOUSTIC_two_arm.py:1057`'s *"the massive species' own Boltzmann
hierarchy, momentum-binned"* -- the **ℓ-hierarchy of the moments `Psi_l(q_j)`**, NOT the neutrino
MASS hierarchy.  Before two things are identified by a label, how many-to-one the label is has to be
checked: this one is two-to-one, and the register has been reading the mass split off it.

** THE GATE THIS FILE'S ARGUMENT REASONS FROM.  **  The comparison is run through a local
`solve_h`, which is `_live.solve` with `neutrino_hierarchy` opened as an argument and NOTHING else
changed.  `Ⓖ①` below asserts that `solve_h(..., 'normal')` reproduces `_live.solve` to machine
precision at a node of the ladder, so that any difference reported under `'degenerate'` is the
hierarchy argument and not a second solver.

    python3 _cause.py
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
LEG = os.path.join(R02, '_legs', 'repaired')
os.environ.setdefault('POL_DIR', os.path.join(LEG, 'pol_full'))
os.environ.setdefault('PPGRID', os.path.join(LEG, 'pp_full'))
R23 = glob.glob(os.path.join(BW, 'r8023_cc66_*'))[0]
sys.path.insert(0, R23)

import camb                                                                  # noqa: E402
import _limit as LM                                                          # noqa: E402
import _live as LV                                                           # noqa: E402
import model3 as M3                                                          # noqa: E402
import score_ttteee as SC                                                    # noqa: E402

OK, F, DAT, SIG = LM._OK, LM._F, LM._DAT, LM._SIG
LMID = 0.5 * (SC.BIN_LO[OK] + SC.BIN_HI[OK])
D66 = os.path.join(R23, '_d66_lcdm')
TAGS = (('S000', 0.00), ('S006', 0.06), ('S015', 0.15),
        ('S030', 0.30), ('S045', 0.45), ('S060', 0.60))
HIER = ('normal', 'degenerate')


def solve_h(h0, om, wb, ns, tau, sum_ev, hierarchy):
    """`_live.solve` with `neutrino_hierarchy` opened as an argument and nothing else changed"""
    om_m = om * (h0 / 100.0) ** 2

    def build(onu):
        p = camb.CAMBparams()
        p.set_cosmology(H0=h0, ombh2=wb, omch2=max(om_m - wb - onu, 1e-4), mnu=sum_ev,
                        num_massive_neutrinos=3, neutrino_hierarchy=hierarchy, tau=tau)
        p.InitPower.set_params(As=2.1e-9, ns=ns)
        p.set_for_lmax(LV.LMAX, lens_potential_accuracy=LV.ACC)
        return p
    p = build(0.0)
    p = build(p.omnuh2)
    r = camb.get_results(p)
    cl = r.get_cmb_power_spectra(p, lmax=LV.LMAX, CMB_unit='muK', spectra=['total'])['total']
    ls = np.arange(cl.shape[0], dtype=float)
    return ls, cl[:, 0], cl[:, 3], cl[:, 1], float(r.get_derived_params()['rdrag'])


def binned(ls, tt, te, ee):
    lad = LV._LADDER
    return SC.bin_three(lad, np.interp(lad, ls, tt), np.interp(lad, ls, te),
                        np.interp(lad, ls, ee))[OK]


def nF(v):
    return float(np.sqrt(abs(v @ F @ v)))


def cosF(a, b):
    return float((a @ F @ b) / max(nF(a) * nF(b), 1e-300))


def rec(tag):
    return json.load(io.open(os.path.join(D66, '%s.json' % tag), encoding='utf-8'))


def main():
    cen = dict(M3.ARMS['lcdm']['centre'])
    h0, om, wb, ns, tau = cen['H0'], cen['OM'], cen['WB'], cen['NS'], LM.TAU0
    out = {'centre': cen, 'tau': tau}

    print('== the instrument`s own split, off its source ==')
    print('  ACOUSTIC_two_arm.py:1095  HY_of = CubicSpline(eg, (MNU / 3.0) * ag / _T_NU0_EV)')
    print('  => three EQUAL eigenstates of Sigma/3: a DEGENERATE split, at every Sigma.')

    print('\n== CAMB`s split at the invocation the comparison runs, measured ==')
    print('  %-7s %-11s %-9s %-26s %s' % ('Sigma', 'hierarchy', 'states', 'm_i (eV)', 'spread'))
    split = []
    for _, s in TAGS[1:]:
        for hh in HIER:
            p = camb.CAMBparams()
            p.set_cosmology(H0=h0, ombh2=wb, omch2=max(om * (h0 / 100.) ** 2 - wb, 1e-4),
                            mnu=s, num_massive_neutrinos=3, neutrino_hierarchy=hh, tau=tau)
            n = int(p.nu_mass_eigenstates)
            fr = np.asarray(p.nu_mass_fractions)[:n]
            nn = np.asarray(p.nu_mass_numbers)[:n]
            mi = s * fr / np.maximum(nn, 1)
            spread = (float(mi.max() / mi.min() - 1.0) if (n > 1 and mi.min() > 0)
                      else (float('inf') if int(nn.sum()) < 3 else 0.0))
            split.append(dict(sum=s, hierarchy=hh, states=n, numbers=[int(x) for x in nn],
                              masses=[float(x) for x in mi], spread=spread))
            print('  %-7.2f %-11s %d (n=%s) %-26s %s'
                  % (s, hh, n, ','.join(str(int(x)) for x in nn),
                     np.array2string(mi, precision=5),
                     ('2 massless left' if int(nn.sum()) < 3 else '%7.1f %%' % (100.0 * spread))))
    out['split'] = split

    print('\n== Ⓖ① the gate: solve_h(..., `normal`) against cc66`s own _live.solve ==')
    ls0, tt0, te0, ee0, raw0, rd0 = LV.solve(h0, om, wb, ns, tau, 0.30)
    m_ref = binned(ls0, tt0, te0, ee0)
    ls1, tt1, te1, ee1, rd1 = solve_h(h0, om, wb, ns, tau, 0.30, 'normal')
    m_new = binned(ls1, tt1, te1, ee1)
    dmax = float(np.max(np.abs(m_new - m_ref) / np.maximum(np.abs(m_ref), 1e-300)))
    print('  at Sigma = 0.30: max relative difference per bin = %.3e, r_drag %.9f vs %.9f'
          % (dmax, rd1, rd0))
    gate = dmax < 1e-12 and abs(rd1 - rd0) < 1e-9
    print('  [%s] Ⓖ① -- solve_h is _live.solve with the hierarchy argument opened and nothing else'
          % ('PASS' if gate else 'FAIL'))
    out['gate'] = dict(max_rel=dmax, rdrag_new=rd1, rdrag_ref=rd0, passed=bool(gate))
    if not gate:
        print('  => the comparison below is NOT reported: the gate its argument reasons from failed')
        json.dump(out, io.open(os.path.join(HERE, 'cause.json'), 'w', encoding='utf-8'),
                  indent=1, sort_keys=True)
        return 1

    print('\n== ②ᵇ the matched setting: the sum-response gap under each CAMB hierarchy ==')
    print('  (the instrument`s side is cc66`s OWN banked m_inst -- it is not re-solved)')
    z = rec('S000')
    Mi0 = z['amp_inst'] * np.asarray(z['m_inst'], float)
    base = {}
    for hh in HIER:
        lsz, ttz, tez, eez, _ = solve_h(h0, om, wb, ns, tau, 0.0, hh)
        mz = binned(lsz, ttz, tez, eez)
        base[hh] = LM._amp(mz, F, DAT) * mz
    print('  %-7s | %-24s | %-24s | %s'
          % ('Sigma', 'normal (what is run)', 'degenerate (matched)', 'the gap closes by'))
    print('  %-7s | %9s %13s | %9s %13s |' % ('', '|Delta|F', '|Delta|/|R|', '|Delta|F',
                                              '|Delta|/|R|'))
    rows = []
    for t, s in TAGS[1:]:
        r = rec(t)
        Ri = r['amp_inst'] * np.asarray(r['m_inst'], float) - Mi0
        row = dict(sum=s)
        for hh in HIER:
            ls, tt, te, ee, _ = solve_h(h0, om, wb, ns, tau, s, hh)
            m = binned(ls, tt, te, ee)
            Rc = LM._amp(m, F, DAT) * m - base[hh]
            d = Ri - Rc
            row['%s_nDelta' % hh] = nF(d)
            row['%s_nR' % hh] = nF(Rc)
            row['%s_rel' % hh] = nF(d) / max(nF(Rc), 1e-300)
            row['%s_cos' % hh] = cosF(d, Rc)
            row['%s_maxsig' % hh] = float(np.max(np.abs(d / SIG)))
        row['closes'] = 1.0 - row['degenerate_nDelta'] / max(row['normal_nDelta'], 1e-300)
        rows.append(row)
        print('  %-7.2f | %9.4f %12.2f%% | %9.4f %12.2f%% | %+7.1f %%'
              % (s, row['normal_nDelta'], 100.0 * row['normal_rel'],
                 row['degenerate_nDelta'], 100.0 * row['degenerate_rel'], 100.0 * row['closes']))
    out['matched'] = rows

    print('\n== ②ᶜ the worst per-bin residual, the figure the order`s premise quoted ==')
    print('  %-7s %14s %14s' % ('Sigma', 'normal max|d|/s', 'degen max|d|/s'))
    for row in rows:
        print('  %-7.2f %14.4f %14.4f'
              % (row['sum'], row['normal_maxsig'], row['degenerate_maxsig']))

    json.dump(out, io.open(os.path.join(HERE, 'cause.json'), 'w', encoding='utf-8'),
              indent=1, sort_keys=True)
    print('\nwrote cause.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
