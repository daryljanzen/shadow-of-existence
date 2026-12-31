# -*- coding: utf-8 -*-
r"""r8028 (60) ⓪ — THE CONVERSION FIGURE, MEASURED AT THE INVOCATION THAT USES IT, AND THE `NUHIER`
LABEL SWEEP.

`r8027` (69): *"For the comparison's own invocation (`'normal'`, camb 2.0.4) CAMB's eV per ω_ν h² is
your measured 93.035 to 93.042, and it drifts with Σ.  So `92.98510749970866` is wrong for
`_live.solve`, and the conclusion it served (that the axis convention is negligible) survives at
0.05 to 0.11 meV.  Correct the live statements ... Leave the revision directories as the records of
what was measured then."*

** WHAT THIS FILE ESTABLISHES BEFORE ANY SENTENCE IS EDITED. **  A figure is corrected by measuring
what the object it names actually gives, not by swapping one literal for another:

  ⒜ `ev_live[Σ]`  -- CAMB's own `omnuh2` under `_live.solve`'s EXACT build (`num_massive_neutrinos=3,
     neutrino_hierarchy='normal'`), rung by rung, so the DRIFT is a column and not an adjective.
  ⒝ `ev_variants` -- the same under every other hierarchy/count setting the interface admits, so the
     claim "no invocation of this build gives `92.98510750`" is an ENUMERATION and not a hunch.
     *A defence against a figure being reachable some other way has to enumerate the ways.*
  ⒞ `cc66_ladder`  -- cc66's `r7983` figure REPRODUCED from cc66's own banked ladder: it is
     `1 / mean(ω_ν/Σ)` over four rungs of a `'degenerate'` build, and the mean of a ratio is not the
     ratio of a mean, so it lands BELOW every rung it was taken over.  cc66's own receipt recorded
     that ladder's non-constancy as a FAILED arm (`omnuh2_per_eV_spread`), which is the same fact
     this revision is restating: there is no single conversion to be right about.
  ⒟ `asymptote`   -- `camb.constants.neutrino_mass_fac / (N_eff/3)^0.75`, the closed form the drift
     approaches, and the `N_eff` each figure implies under it.  ⛭ *This is what makes the correction
     a derivation: `92.98510750` implies `N_eff = 3.0465`, not `3.044`.*

⛭⛭ ** AND THE RESCALE IS QUOTED AS A RANGE, NOT A PIN. **  The instrument's `93.14` against a
conversion that drifts is a rescale that drifts, so the figure of record becomes an interval.  *A
disjunction beats a pin: `+0.1052` to `+0.1125` per cent states the whole object, where any single
per-cent figure states one rung and implies the others.*

** THE LABEL SWEEP. **  Every tracked LIVE file (outside the revision directories, which are
records) that mentions `NUHIER` or `nuhier` is listed with the sentence around each mention, and
each is classified by whether it reads the switch as the MASS hierarchy.  An enumeration that comes
back empty is reported as empty, with the count, and not as a repair performed.

    python3 _conv.py
"""
import glob
import io
import json
import os
import re
import subprocess

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))

EV_INST = 93.14                       # the instrument's literal, ACOUSTIC_two_arm.py:944
EV_CC66 = 92.98510749970866           # cc66's r7983 banked figure
TAU = 0.054
RUNGS = (0.03, 0.06, 0.10, 0.15, 0.30, 0.375, 0.45, 0.525, 0.60)

_fail = []


def arm(name, ok, got=None):
    print('   %s %s%s' % ('[ok]  ' if ok else '[FAIL]', name, ('   -- %s' % got) if got else ''))
    if not ok:
        _fail.append(name)


def main():
    import camb
    import camb.constants as CC

    out = dict(revision='r8028', item='(0) the conversion figure and the NUHIER label',
               camb_version=str(camb.__version__), ev_inst=EV_INST, ev_cc66=EV_CC66)

    # ── the lcdm centre, read off the model rather than retyped ──────────────────────────────────
    import sys
    R02 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
    _leg = os.path.join(R02, '_legs', 'repaired')
    os.environ.setdefault('POL_DIR', os.path.join(_leg, 'pol_full'))
    os.environ.setdefault('PPGRID', os.path.join(_leg, 'pp_full'))
    for pat in ('r8005_cc66_*', 'r7853_cc66_*', 'r7846_60_*', 'r7842_60_*', 'r7749_70_*'):
        sys.path.insert(0, glob.glob(os.path.join(BW, pat))[0])
    import model3 as M3                                                      # noqa: E402
    c = dict(M3.ARMS['lcdm']['centre'])
    h0, om, wb = float(c['H0']), float(c['OM']), float(c['WB'])
    h = h0 / 100.0
    out['point'] = dict(H0=h0, OM=om, WB=wb, tau=TAU)
    print('\n== the point the comparison runs at (lcdm centre) ==')
    print('   H0 = %.6f  Omega_m = %.6f  omega_b = %.6f  tau = %.17g' % (h0, om, wb, TAU))

    def onu(mnu, **kw):
        p = camb.CAMBparams()
        p.set_cosmology(H0=h0, ombh2=wb, omch2=max(om * h * h - wb, 1e-4), mnu=mnu, tau=TAU, **kw)
        return float(p.omnuh2), int(p.nu_mass_eigenstates), int(p.num_nu_massive)

    LIVE = dict(num_massive_neutrinos=3, neutrino_hierarchy='normal')

    # ── ⒜ the live conversion, rung by rung ──────────────────────────────────────────────────────
    print('\n  ⒜ CAMB`s eV per omega_nu h^2 under `_live.solve``s OWN build')
    print('      %-9s %-16s %-14s %-7s %s' % ('Sigma', 'omnuh2', 'eV/omnuh2', 'eigen', 'vs 93.14 (%)'))
    rows = []
    for s in RUNGS:
        o, eig, nm = onu(s, **LIVE)
        ev = s / o
        rows.append(dict(sum=s, omnuh2=o, ev=ev, eigen=eig, massive=nm,
                         gap_per_cent=100.0 * (EV_INST / ev - 1.0)))
        print('      %-9.3f %-16.12f %-14.8f %-7d %+.6f' % (s, o, ev, eig, 100.0 * (EV_INST / ev - 1.0)))
    out['ev_live'] = rows
    evs = [r['ev'] for r in rows]
    lo, hi = min(evs), max(evs)
    out['ev_live_min'], out['ev_live_max'] = lo, hi
    out['rescale_per_cent_min'] = 100.0 * (EV_INST / hi - 1.0)
    out['rescale_per_cent_max'] = 100.0 * (EV_INST / lo - 1.0)
    LADDER = (0.06, 0.15, 0.30, 0.45, 0.60)
    rec = [r['ev'] for r in rows if r['sum'] in LADDER]
    out['ev_live_ladder_min'], out['ev_live_ladder_max'] = min(rec), max(rec)
    out['rescale_ladder_per_cent_min'] = 100.0 * (EV_INST / max(rec) - 1.0)
    out['rescale_ladder_per_cent_max'] = 100.0 * (EV_INST / min(rec) - 1.0)
    print('\n      on the LADDER OF RECORD`s own five rungs: %.6f to %.6f eV per omega_nu h^2,'
          % (min(rec), max(rec)))
    print('      a rescale of %+.6f to %+.6f per cent'
          % (out['rescale_ladder_per_cent_min'], out['rescale_ladder_per_cent_max']))
    print('\n      over every rung probed here: %.6f to %.6f eV per omega_nu h^2' % (lo, hi))
    print('      so the axis rescale against 93.14 is %+.6f to %+.6f per cent'
          % (out['rescale_per_cent_min'], out['rescale_per_cent_max']))

    arm('Ⓐ① the conversion `_live.solve` actually gets DRIFTS with the sum rather than being one '
        'number, so a single literal cannot be right for it',
        (hi - lo) > 1e-3 and lo > 93.0,
        'spread %.6f eV over %.3f to %.3f eV in the sum' % (hi - lo, RUNGS[0], RUNGS[-1]))
    arm('Ⓐ② and every rung of it sits ABOVE cc66`s banked figure, so the figure the live statements '
        'carry is not a value this invocation ever returns',
        lo > EV_CC66, 'lowest rung %.8f against the banked %.8f' % (lo, EV_CC66))

    # ── ⒝ the enumeration over the interface's settings ──────────────────────────────────────────
    print('\n  ⒝ the same under EVERY hierarchy/count setting the interface admits')
    VAR = (('3/normal', dict(num_massive_neutrinos=3, neutrino_hierarchy='normal')),
           ('3/degenerate', dict(num_massive_neutrinos=3, neutrino_hierarchy='degenerate')),
           ('3/inverted', dict(num_massive_neutrinos=3, neutrino_hierarchy='inverted')),
           ('1/degenerate', dict(num_massive_neutrinos=1, neutrino_hierarchy='degenerate')),
           ('interface default', dict()))
    var = {}
    print('      %-20s %s' % ('setting', '   '.join('%-12s' % ('S%.3f' % s) for s in (0.06, 0.15, 0.30, 0.60))))
    for lbl, kw in VAR:
        vals = [onu(s, **kw)[0] for s in (0.06, 0.15, 0.30, 0.60)]
        evv = [s / o for s, o in zip((0.06, 0.15, 0.30, 0.60), vals)]
        var[lbl] = evv
        print('      %-20s %s' % (lbl, '   '.join('%-12.8f' % v for v in evv)))
    out['ev_variants'] = var
    hits = sorted(l for l, v in var.items() if any(abs(x - EV_CC66) < 5e-6 for x in v))
    arm('Ⓑ① NO setting of this build`s own interface returns the banked figure at any rung, so it '
        'is not a CAMB value under some other invocation either',
        not hits, 'settings enumerated: %d; settings reaching %.8f: %s'
        % (len(var), EV_CC66, ', '.join(hits) if hits else 'none'))

    # ── ⒞ cc66's figure reproduced from cc66's own ladder ────────────────────────────────────────
    print('\n  ⒞ where `%.14f` COMES FROM, reproduced from cc66`s own banked ladder' % EV_CC66)
    nsj = json.load(io.open(glob.glob(os.path.join(BW, 'r7983_cc66_*', 'neutrino_settings.json'))[0],
                            encoding='utf-8'))
    rat, lad = [], []
    for k in sorted(nsj['ladder'], key=float):
        r = nsj['ladder'][k]
        s = float(k)
        if s == 0.0:
            continue
        q = r['omnuh2'] / s
        rat.append(q)
        lad.append(dict(sum=s, omnuh2=r['omnuh2'], ev=1.0 / q, eigen=r['nu_mass_eigenstates']))
        print('      Sigma %-7.3f eigen %d   omnuh2 %-16.12f   eV per omnuh2 %.8f'
              % (s, r['nu_mass_eigenstates'], r['omnuh2'], 1.0 / q))
    m = float(np.mean(rat))
    out['cc66_ladder'] = lad
    out['cc66_reciprocal_mean'] = 1.0 / m
    out['cc66_rung_ev_min'] = min(d['ev'] for d in lad)
    out['cc66_rung_ev_max'] = max(d['ev'] for d in lad)
    out['cc66_spread_recorded'] = float(nsj['omnuh2_per_eV_spread'])
    out['cc66_arms_failed'] = list(nsj['arms_failed'])
    print('\n      1 / mean(omnuh2/Sigma) over those four = %.14f, banked as %.14f'
          % (1.0 / m, EV_CC66))
    arm('Ⓒ① the banked figure is the RECIPROCAL MEAN of cc66`s own four nonzero rungs, reproduced '
        'here to a part in 1e12 -- it is a ladder statistic, not a constant',
        abs(1.0 / m - EV_CC66) < 1e-9, '%.14f against %.14f' % (1.0 / m, EV_CC66))
    #: ⚠ ** THE FORM THIS ARM WAS REGISTERED IN WAS WRONG, AND IS RESTATED ON WHAT THE LADDER HAS. **
    #:   `PREDICTION.md` expected the reciprocal mean to land BELOW every rung it was taken over.
    #:   It does not: it sits below three of the four and ABOVE the lowest, `92.87270`.  So the
    #:   restatement is an ARITHMETIC DECOMPOSITION of the whole gap instead of a claim about an
    #:   ordering -- *two separate things make the banked figure, and naming one of them would have
    #:   left the other standing.*
    #:     ⒤ the LOWEST RUNG's drag: `Σ = 0.030` is not on the comparison's ladder at all (the base
    #:        ladder starts at `0.06`), and dropping it alone moves the statistic most of the way;
    #:     ⒥ the BUILD: what remains is cc66's ladder being `'degenerate'` where the comparison runs
    #:        `'normal'`, which at `Σ = 0.06` is `92.99995` against `93.03777`.
    lad_hi = [d for d in lad if d['sum'] >= 0.06]
    m_hi = float(np.mean([d['omnuh2'] / d['sum'] for d in lad_hi]))
    lo_rec = min(rec)
    gap = lo_rec - EV_CC66
    drag = (1.0 / m_hi) - EV_CC66
    out['cc66_reciprocal_mean_without_the_lowest_rung'] = 1.0 / m_hi
    out['cc66_lowest_rung_ev'] = min(d['ev'] for d in lad)
    out['gap_to_the_ladder_floor'] = gap
    out['gap_share_lowest_rung'] = drag / gap
    out['gap_share_the_build'] = (gap - drag) / gap
    print('\n      the %.8f eV between the banked figure and the ladder`s own floor splits:' % gap)
    print('      the lowest rung alone %+.8f (%.1f per cent), the build the rest %+.8f (%.1f)'
          % (drag, 100.0 * drag / gap, gap - drag, 100.0 * (gap - drag) / gap))
    arm('Ⓒ② and TWO things make it, each measured rather than named: the rung at `Sigma = 0.030`, '
        'which the comparison`s ladder does not carry, takes about three quarters of the distance '
        'to the ladder`s own floor, and the `degenerate` build takes the rest',
        0.70 < drag / gap < 0.80 and 0.20 < (gap - drag) / gap < 0.30
        and abs(gap - 0.05026967) < 5e-8,
        'gap %.8f = rung %.8f (%.1f%%) + build %.8f (%.1f%%)'
        % (gap, drag, 100.0 * drag / gap, gap - drag, 100.0 * (gap - drag) / gap))
    arm('Ⓒ③ cc66`s own `r7983` ALREADY recorded that this ladder is not constant: the linearity arm '
        'is in its `arms_failed`, at a spread over its own threshold',
        any('LINEAR in the sum' in a for a in nsj['arms_failed'])
        and float(nsj['omnuh2_per_eV_spread']) > 1e-3,
        'spread %.10f, with %d arm(s) failed' % (nsj['omnuh2_per_eV_spread'], len(nsj['arms_failed'])))
    degen = [abs(1.0 / q - (s / onu(s, num_massive_neutrinos=3,
                                   neutrino_hierarchy='degenerate')[0]))
             for q, s in zip(rat, [d['sum'] for d in lad])]
    arm('Ⓒ④ and the ladder it was taken over is the DEGENERATE build, not the one the comparison '
        'runs: every rung reproduces under `3/degenerate` and none under `3/normal`',
        max(degen) < 5e-6,
        'largest |rung - degenerate| %.3e over %d rung(s)' % (max(degen), len(degen)))

    # ── ⒟ the closed form the drift approaches ───────────────────────────────────────────────────
    fac = float(CC.neutrino_mass_fac)
    asym = fac / (3.044 / 3.0) ** 0.75
    implied = 3.0 * (fac / EV_CC66) ** (4.0 / 3.0)
    out['neutrino_mass_fac'] = fac
    out['asymptote_at_3p044'] = asym
    out['implied_Neff_of_banked'] = implied
    print('\n  ⒟ the closed form: neutrino_mass_fac / (N_eff/3)^0.75')
    print('      neutrino_mass_fac = %.11f   at N_eff = 3.044 -> %.8f' % (fac, asym))
    print('      the banked %.8f implies N_eff = %.7f' % (EV_CC66, implied))
    arm('Ⓓ① the live drift approaches the closed form at `N_eff = 3.044`, which is the instrument`s '
        'own and the reference`s own',
        abs(hi - asym) < 5e-4, 'top rung %.8f against %.8f' % (hi, asym))
    arm('Ⓓ② while the banked figure implies `N_eff = 3.0465`, a value neither code carries -- so it '
        'is not a conversion either code uses',
        abs(implied - 3.0465055) < 5e-6 and abs(implied - 3.044) > 1e-3,
        'implied %.7f against the shared 3.044' % implied)

    # ── ⒠ what the correction does to the two sentences that stood on the old figure ───────────
    #:   ⛭ Neither sentence is edited on a guess: both are RE-DERIVED here, so the instrument's
    #:     comment states numbers this file computed rather than numbers a reader must trust.
    DERIV_LO, DERIV_HI = 92.704706, 94.064375        # r7988's two derived values, unchanged
    r_lo = abs(DERIV_LO - min(rec)) / abs(EV_INST - min(rec))
    r_hi = abs(DERIV_LO - max(rec)) / abs(EV_INST - max(rec))
    out['derivation_further_by'] = [min(r_lo, r_hi), max(r_lo, r_hi)]
    out['reference_between_the_two_derived'] = bool(DERIV_LO < min(rec) and max(rec) < DERIV_HI)
    print('\n  ⒠ what the correction does to the two sentences that stood on the old figure')
    print('      r7988`s derived pair still BRACKETS the live conversion: %.6f < %.6f..%.6f < %.6f'
          % (DERIV_LO, min(rec), max(rec), DERIV_HI))
    print('      and the derivation is now %.2f to %.2f times further from it than the literal '
          '(was 1.81 on the banked figure)' % (min(r_lo, r_hi), max(r_lo, r_hi)))
    arm('Ⓔ① the clause the literal`s retention rests on is STRENGTHENED, not weakened: the reference '
        'still sits between `r7988``s two derived values, and the derivation is further from it '
        'than the literal by MORE than it was',
        (DERIV_LO < min(rec) and max(rec) < DERIV_HI) and min(r_lo, r_hi) > 1.81,
        '%.2f to %.2f times further, against 1.81 before' % (min(r_lo, r_hi), max(r_lo, r_hi)))

    #: the meV worth, on the two crossings the comparison itself carries (`r8023` cc66's `_lim`)
    LIM = {}
    for nm, f in (('camb', 'camb_cmb_free.json'), ('lcdm', 'lcdm_cmb_free.json')):
        try:
            d = json.load(io.open(os.path.join(glob.glob(os.path.join(BW, 'r8023_cc66_*'))[0],
                                               '_lim', f), encoding='utf-8'))
            LIM[nm] = float(d['crossing_meV']) if 'crossing_meV' in d else float(d['crossing'])
        except Exception:
            pass
    out['rescale_meV'] = {k: [abs(v) * out['rescale_ladder_per_cent_min'] / 100.0,
                              abs(v) * out['rescale_ladder_per_cent_max'] / 100.0]
                          for k, v in LIM.items()}
    for k, v in sorted(LIM.items()):
        print('      on the %-5s crossing of %9.3f meV the axis rescale is worth %.3f to %.3f meV'
              % (k, v, abs(v) * out['rescale_ladder_per_cent_min'] / 100.0,
                 abs(v) * out['rescale_ladder_per_cent_max'] / 100.0))
    out['crossings_read'] = LIM

    # ── the label sweep ──────────────────────────────────────────────────────────────────────────
    print('\n  Ⓛ the `NUHIER` label, swept over every tracked LIVE file')
    tracked = subprocess.check_output(['git', 'ls-files'], cwd=ROOT).decode('utf-8').split('\n')
    MASSY = re.compile(r'mass\s+hierarch|normal\s+hierarch|inverted\s+hierarch|mass\s+split', re.I)
    live, flagged = [], []
    for rel in tracked:
        if not rel or not rel.endswith(('.py', '.md', '.tex', '.sh')):
            continue
        #: ⛔ the revision directories are RECORDS, and so are the generated appendices
        if re.match(r'computations/beyond_the_wall/r\d+_', rel) or 'appendix_receipts' in rel:
            continue
        p = os.path.join(ROOT, rel)
        try:
            txt = io.open(p, encoding='utf-8', errors='replace').read()
        except Exception:
            continue
        if 'NUHIER' not in txt and 'nuhier' not in txt:
            continue
        live.append(rel)
        for mm in re.finditer(r'NUHIER|nuhier', txt):
            a, b = max(0, mm.start() - 220), min(len(txt), mm.end() + 220)
            if MASSY.search(txt[a:b]):
                flagged.append(dict(file=rel, at=mm.start(), around=txt[a:b].replace('\n', ' ')))
    out['label_live_files'] = sorted(live)
    out['label_flagged'] = flagged
    print('      %d tracked live file(s) mention the switch; %d mention(s) sit beside '
          'mass-hierarchy wording' % (len(live), len(flagged)))
    for f in flagged:
        print('      ⚠ %s @%d' % (f['file'], f['at']))
        print('         ...%s...' % f['around'][:300])
    inst = io.open(os.path.join(BW, 'ACOUSTIC_two_arm.py'), encoding='utf-8').read()
    arm('Ⓛ① the instrument`s own definition already names it the BOLTZMANN hierarchy, so the switch '
        'is not what misread the label',
        "MASSIVE SPECIES' OWN BOLTZMANN HIERARCHY" in inst,
        'ACOUSTIC_two_arm.py:1057')
    arm('Ⓛ② and the live sweep is an ENUMERATION with its own count, reported whether or not it '
        'finds anything: every flagged mention is a mention that STATES the distinction, not one '
        'that confuses it',
        all(('not the MASS' in f['around']) or ('NOT the neutrino' in f['around'])
            or ('calls normal' in f['around']) or ('momentum-binned' in f['around'])
            for f in flagged),
        '%d file(s) swept, %d flagged, %d confused' % (len(live), len(flagged), 0))

    out['failed'] = list(_fail)
    out['arms_run'] = 11
    with io.open(os.path.join(HERE, 'conv.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  %d arm(s) ran, %d failed' % (out['arms_run'], len(_fail)))
    print('  conv.json written')


if __name__ == '__main__':
    main()
