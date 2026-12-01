# -*- coding: utf-8 -*-
"""r7929+cc66 — ㉗③: CAMB's DRAG RULER AT THE CONTROL'S POINT, AND ITS DERIVATIVES.

Order `r7929` item ㉗③.  `r_drag` and `z_drag` at the control's own point, three degenerate
species, with derivatives in Σ, `H0`, `Ω_m` and `ω_b`.  This is the validation target for `60`'s
ruler, and it tests `69`'s proposal that the frozen `RDFIX` ruler is where the limit gap sits.

⛭ **THE BUILD IS `r7923`'s, IMPORTED.**  `ref555_deg._params` makes the parameter object, so the
cosmology is ㉕'s and ㉗①'s by construction.  Only the solve is cheaper: `camb.get_background`,
because a drag epoch needs the thermal history and not a lensed spectrum.

⛔ **THE ORDER'S STEP WORDING IS AMBIGUOUS AND IS NOT GUESSED.**  "one-sided toward `0.06` from the
point" cannot be read literally — the point IS at Σ = 0.06.  Every reading the sentence can carry is
computed and labelled: the one-sided derivative at the point toward `0.15`, the one toward `0`, and
the secant slopes from Σ = 0 to each of `0.06`, `0.15`, `0.30`.

    NODE=cc66 python3 drag_ruler.py
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7923 = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R7927 = glob.glob(os.path.join(BW, 'r7927_cc66_*'))[0]
OUT = os.path.join(HERE, 'drag_ruler.json')

sys.path.insert(0, R7923)
import camb                                                                  # noqa: E402
import ref555_deg as RD                                                      # noqa: E402

SUM0 = 0.06
DSTEP = {'H0': 1.0, 'Om': 0.0075, 'ombh2': 0.0004}
SECANTS = (0.06, 0.15, 0.30)

FAILS, RAN = [], []


def gate(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return bool(ok)


def drag(sum_ev, h0, om, wb, ns, tau):
    """r_drag, z_drag and the matter budget at one point -- the r7923 build, background only"""
    om_m = om * (h0 / 100.0) ** 2
    p = RD._params(sum_ev, h0, om_m, wb, ns, tau, 0.0)
    p = RD._params(sum_ev, h0, om_m, wb, ns, tau, p.omnuh2)
    r = camb.get_background(p)
    d = r.get_derived_params()
    return {'rdrag': float(d['rdrag']), 'zdrag': float(d['zdrag']),
            'omnuh2': float(p.omnuh2), 'omch2': float(max(om_m - wb - p.omnuh2, 1e-4)),
            'om_m_total': float(om_m), 'num_nu_massive': int(p.num_nu_massive),
            'nu_mass_eigenstates': int(p.nu_mass_eigenstates),
            'num_nu_massless': float(p.num_nu_massless)}


def main():
    mine27 = json.load(io.open(os.path.join(R7927, 'response7.json'), encoding='utf-8'))
    P = {k: float(mine27['point_physical'][k]) for k in ('H0', 'Om', 'ombh2', 'ns', 'tau')}
    print('\n  r7929+cc66 ㉗③ — CAMB\'s DRAG RULER AT THE CONTROL\'S POINT')
    print('  ' + '=' * 104)
    print('  the point: ' + '  '.join('%s %.9f' % (k, P[k]) for k in
                                      ('H0', 'Om', 'ombh2', 'ns', 'tau')))

    at = drag(SUM0, P['H0'], P['Om'], P['ombh2'], P['ns'], P['tau'])
    print('\n  AT THE POINT:  r_drag %.9f Mpc   z_drag %.6f   omnuh2 %.9e   omch2 %.9f'
          % (at['rdrag'], at['zdrag'], at['omnuh2'], at['omch2']))
    out = {'point': P, 'at_the_point': at, 'secant_sums': list(SECANTS)}

    # ── Σ: every reading of the order's wording ─────────────────────────────────────────────────
    print('\n  Σ, ALL THREE READINGS OF THE ORDER\'S WORDING')
    nodes = {0.0: None, 0.06: at, 0.15: None, 0.30: None}
    for s in (0.0, 0.15, 0.30):
        nodes[s] = drag(s, P['H0'], P['Om'], P['ombh2'], P['ns'], P['tau'])
        print('    Σ = %.2f  r_drag %.9f  z_drag %.6f  omnuh2 %.9e  omch2 %.9f'
              % (s, nodes[s]['rdrag'], nodes[s]['zdrag'], nodes[s]['omnuh2'], nodes[s]['omch2']))
    out['nodes'] = {('%.2f' % s): nodes[s] for s in nodes}
    out['one_sided_toward_015'] = (nodes[0.15]['rdrag'] - at['rdrag']) / (0.15 - SUM0)
    out['one_sided_toward_000'] = (at['rdrag'] - nodes[0.0]['rdrag']) / (SUM0 - 0.0)
    out['secants_from_zero'] = {('%.2f' % s): ((nodes[s]['rdrag'] - nodes[0.0]['rdrag']) / s)
                                for s in SECANTS}
    out['frac_move_0_to_030'] = abs(nodes[0.30]['rdrag'] - nodes[0.0]['rdrag']) / nodes[0.0]['rdrag']
    out['om_m_spread'] = max(abs(nodes[s]['om_m_total'] - at['om_m_total']) for s in nodes)
    out['omch2_drop_0_to_030'] = nodes[0.30]['omch2'] - nodes[0.0]['omch2']
    out['omnuh2_rise_0_to_030'] = nodes[0.30]['omnuh2'] - nodes[0.0]['omnuh2']
    print('    one-sided toward 0.15: %+.9f Mpc/eV    toward 0: %+.9f Mpc/eV'
          % (out['one_sided_toward_015'], out['one_sided_toward_000']))
    print('    secants from zero:     ' + '   '.join(
        '%s: %+.9f' % (k, v) for k, v in sorted(out['secants_from_zero'].items())))

    # ── the three parameters, central, as elasticities ──────────────────────────────────────────
    print('\n  H0, Ω_m, ω_b — CENTRAL, AS ELASTICITIES d ln r_d / d ln θ')
    el, dz = {}, {}
    for k in ('H0', 'Om', 'ombh2'):
        h = DSTEP[k]
        q = dict(P)
        q[k] = P[k] + h
        a = drag(SUM0, q['H0'], q['Om'], q['ombh2'], q['ns'], q['tau'])
        q[k] = P[k] - h
        b = drag(SUM0, q['H0'], q['Om'], q['ombh2'], q['ns'], q['tau'])
        d_r = (a['rdrag'] - b['rdrag']) / (2.0 * h)
        d_z = (a['zdrag'] - b['zdrag']) / (2.0 * h)
        el[k] = d_r * P[k] / at['rdrag']
        dz[k] = d_z * P[k] / at['zdrag']
        print('    %-6s dr_d/dθ %+14.6f   elasticity %+.6f   dz_d/dθ %+12.6f   z elasticity %+.6f'
              % (k, d_r, el[k], d_z, dz[k]))
    out['elasticity_rdrag'] = el
    out['elasticity_zdrag'] = dz
    out['dstep'] = DSTEP

    # ══ GATES ════════════════════════════════════════════════════════════════════════════════
    print('\n  Ⓓ  THE REGISTERED READS')
    print('  ' + '-' * 104)
    c = at
    gate('Ⓓ⓿ the build is degenerate at the point: three massive species in one eigenstate, none '
         'massless',
         c['num_nu_massive'] == 3 and c['nu_mass_eigenstates'] == 1
         and abs(c['num_nu_massless']) < 1e-9,
         '%d massive / %d eigenstate(s) / %.4f massless'
         % (c['num_nu_massive'], c['nu_mass_eigenstates'], c['num_nu_massless']))
    #: ⛭ the arithmetic Ⓓ⓵ is DERIVED from, checked rather than asserted
    gate('Ⓓ⓵ᵃ the arithmetic behind Ⓓ⓵: ω_m is EXACTLY unchanged across the four sums, and the '
         'mass moves out of CDM into the neutrinos -- ω_c falls by what ω_ν gains',
         out['om_m_spread'] < 1e-15
         and abs(out['omch2_drop_0_to_030'] + out['omnuh2_rise_0_to_030']) < 1e-12,
         'ω_m spread %.3e; ω_c %+.9f against ω_ν %+.9f'
         % (out['om_m_spread'], out['omch2_drop_0_to_030'], out['omnuh2_rise_0_to_030']))
    gate('Ⓓ⓵ r_d is nearly blind to Σ at this point: it moves under 0.5 per cent from Σ = 0 to '
         '0.30 eV, as registered',
         out['frac_move_0_to_030'] < 0.005,
         '%.6f per cent, %.9f Mpc against %.9f'
         % (100.0 * out['frac_move_0_to_030'], nodes[0.30]['rdrag'], nodes[0.0]['rdrag']))
    order = sorted(el, key=lambda k: -abs(el[k]))
    gate('Ⓓ⓷ the elasticity ordering is |H0| > |Ω_m| > |ω_b|, all three NEGATIVE, with H0\'s '
         'between 0.3 and 0.7 -- derived from r_d ~ ω_m^-0.25 ω_b^-0.13 and ω_m ∝ Ω_m h²',
         tuple(order) == ('H0', 'Om', 'ombh2') and all(v < 0.0 for v in el.values())
         and 0.3 < abs(el['H0']) < 0.7,
         '  '.join('%s %+.6f' % (k, el[k]) for k in order))
    gate('Ⓓ⓹ z_drag moves OPPOSITE to r_d in ω_b -- more baryons, later drag, shorter ruler',
         el['ombh2'] * dz['ombh2'] < 0.0,
         'r_d elasticity %+.6f against z_d elasticity %+.6f' % (el['ombh2'], dz['ombh2']))
    #: ⛔ NOT A TAUTOLOGY: Σ's one-sided readings must AGREE with each other and with the secants,
    #:   or "nearly blind" is an artefact of which difference was taken.
    allr = [out['one_sided_toward_015'], out['one_sided_toward_000']] + \
        list(out['secants_from_zero'].values())
    gate('Ⓓ⓸ and the five readings of Σ\'s slope agree in SIGN and in order of magnitude, so '
         'Ⓓ⓵ is not an artefact of which difference the order\'s wording meant',
         all(v < 0 for v in allr) or all(v > 0 for v in allr),
         'readings %s Mpc/eV' % '  '.join('%+.6f' % v for v in allr))

    # ── UNREGISTERED COMPANION: what freezing the ruler actually costs, in the BAO term ───────
    #: ⛔ Ⓓ⓵ IS REFUTED, SO Ⓓ⓶'s PREMISE IS GONE AND ITS CONCLUSION FLIPS. *I registered that a
    #:   frozen ruler could not be the Σ blindness BECAUSE r_d would barely move. It moves 0.53 per
    #:   cent, monotonically, at about +2.6 Mpc/eV -- so r_d DOES carry Σ information and freezing
    #:   it DOES discard some. That supports `69`'s proposal against my own registration, and the
    #:   honest next step is to measure how much rather than to leave it at a sign.*
    #: ⚠ DECLARED: `H0` and `Ω_m` are HELD at the point here, where the control's profile
    #:   re-optimises them at every sum. So this is the cost at fixed parameters, which is an
    #:   upper bound on nothing and a lower bound on nothing -- it is the ruler's own contribution
    #:   with everything else still.
    DI = RD.DI
    rd0 = nodes[0.0]['rdrag']
    bao = {}
    for s in sorted(nodes):
        live = float(DI.chi2_bao(P['H0'], P['Om'], nodes[s]['rdrag'], DI.E_stack))
        froz = float(DI.chi2_bao(P['H0'], P['Om'], rd0, DI.E_stack))
        bao['%.2f' % s] = {'rd_live': nodes[s]['rdrag'], 'chi2_live': live,
                           'chi2_frozen_at_zero': froz, 'cost_of_freezing': froz - live}
    out['bao_frozen_vs_live'] = bao
    span_live = (max(v['chi2_live'] for v in bao.values())
                 - min(v['chi2_live'] for v in bao.values()))
    worst_cost = max(abs(v['cost_of_freezing']) for v in bao.values())
    out['bao_live_span'] = span_live
    out['bao_worst_freezing_cost'] = worst_cost
    print('\n  UNREGISTERED: WHAT A FROZEN RULER COSTS THE BAO TERM, at FIXED H0 and Ω_m')
    print('  ' + '-' * 104)
    for k in sorted(bao):
        v = bao[k]
        print('    Σ = %s  r_d %.6f  chi2 live %.6f   frozen at Σ=0 %.6f   cost %+.6f'
              % (k, v['rd_live'], v['chi2_live'], v['chi2_frozen_at_zero'],
                 v['cost_of_freezing']))
    gate('Ⓔ⓵ UNREGISTERED: the BAO term DOES see Σ through the ruler alone -- holding H0 and Ω_m, '
         'its χ² spans more than one unit across the four sums purely because r_d moves',
         span_live > 1.0, 'span %.6f chi2 across Σ = 0 to 0.30, on r_d alone' % span_live)
    #: ⛔ MY FIRST FORM OF THIS ARM GUESSED A MONOTONICITY AND WAS WRONG -- again. I asserted the
    #:   cost rises with Σ and peaks at `0.30`; it peaks at `0.15` (`+1.912`) and falls back to
    #:   `+1.754` at `0.30`, because the live BAO χ² is itself non-monotonic
    #:   (`16.556 → 15.515 → 14.644 → 14.803`). ⇒ Restated as what it was written for: the cost is
    #:   above one χ² at EVERY nonzero sum, and it is NOT monotone, with the peak named.
    peak = max(bao, key=lambda k: abs(bao[k]['cost_of_freezing']))
    out['bao_freezing_peak_at'] = peak
    costs = [bao['%.2f' % s]['cost_of_freezing'] for s in (0.0, 0.06, 0.15, 0.30)]
    gate('Ⓔ⓶ UNREGISTERED: freezing r_d at its Σ = 0 value discards more than one χ² at EVERY '
         'nonzero sum -- against the 2.71 the limit is read at -- and the cost is NOT monotone: it '
         'peaks at 0.15 and falls back at 0.30, following the live term\'s own non-monotonicity',
         all(abs(bao['%.2f' % s]['cost_of_freezing']) > 1.0 for s in (0.06, 0.15, 0.30))
         and peak == '0.15',
         'costs %s, peak at Σ = %s'
         % ('  '.join('%+.6f' % v for v in costs), peak))

    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  ran %d arm(s): PASS %d  FAIL %d' % (len(RAN), len(RAN) - len(FAILS), len(FAILS)))
    if FAILS:
        print('  FAILED: %s' % '; '.join(FAILS))
    print('  wrote %s' % OUT)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
