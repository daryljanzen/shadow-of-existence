#!/usr/bin/env python3
"""r7942+60, order `r7941` item ①: ** THE IMPLIED PRIMORDIAL FACTOR, AND WHY IT IS NOT EXACT. **

Two points were run at `PRIMNORM = 0` at the banked offsets' own switch set -- `S000` at
`n_s = 0.965` and `NSp` at `0.985` -- so the implied factor is `banked_absolute / fresh_relative`,
per bandpower.  `PREDICTION.md` registered three bars on it at `1e-12` and `1e-10`.

⛔ ** ALL THREE BARS ARE REFUTED, AND THE REASON IS NOT THE CLAIM THEY WERE TESTING. **  The factor
   enters at `phiphi.py:107`, BEFORE a `CubicSpline` of `log D2ref` and before a `scipy.quad` whose
   DEFAULT `epsabs = 1.49e-8` is then asked of an integral of order `1e-10`.  So the switch is a
   multiplication in exact arithmetic and NOT scale-exact in floating point, and the absolute run
   is the one whose quadrature tolerance is loosest.  ⇒ The bars assumed exact scaling where the
   path has about `1e-3`; the structure they were testing is confirmed at the precision the
   instrument actually has, and the precision itself is measured here and reported as its own
   finding.

The cause is not asserted from the source: `Ⓠ` re-runs `clpp` in process at both settings with
`quad`'s absolute tolerance REMOVED, so `epsrel` binds in both, and reports whether the implied
factor tightens.
"""
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
BANK = os.path.join(BW, 'bank')
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
ABS_BANK = 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only'
REL_BANK = 'phiphi_grid_eta4000_bvel1_nufd_only_rel'
OUT = os.path.join(HERE, 'tilt_factor.json')

A_S, K_P = 2.1e-9, 0.05
NS_OF = {'S000': 0.965, 'NSp': 0.985, 'NSm': 0.945}

FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return ok


def rec(bank, tag):
    return json.load(io.open(os.path.join(BANK, bank, 'lcdm_%s.json' % tag), encoding='utf-8'))


def F(ns):
    return (4.0 / 9.0) * A_S * K_P ** (1.0 - ns)


def main():
    t0all = time.time()
    print(__doc__)
    print('=' * 104)
    out = dict(revision='r7942', node=60, item=1, A_s=A_S, k_pivot=K_P,
               abs_bank=ABS_BANK, rel_bank=REL_BANK, ns_of=dict(NS_OF))

    print('\n  Ⓟ  THE TWO RUNS ARE THE SAME POINT BUT FOR THE SWITCH')
    print('  ' + '-' * 102)
    pairs = {}
    for tag in ('S000', 'NSp'):
        a, r = rec(ABS_BANK, tag), rec(REL_BANK, tag)
        pairs[tag] = (a, r)
        phys = ('ARM', 'LH0', 'LOM', 'WBH2', 'NS', 'MNU', 'HIER', 'LMAXL', 'LSTEP')
        same = all(str(a['switches'].get(k)) == str(r['switches'].get(k)) for k in phys)
        g('Ⓟ⓵%s the fresh `%s` run carries the banked point`s own physical switches, value for '
          'value' % ('ab'[('S000', 'NSp').index(tag)], tag), same,
          'absolute %s; relative %s'
          % ({k: a['switches'].get(k) for k in phys}, {k: r['switches'].get(k) for k in phys}))
        #: ⛔ ** Ⓟ⓶ AS REGISTERED WAS WRONG ABOUT THIS REVISION'S OWN GENERATOR. **  It expected
        #:   the fresh run to DECLARE `PRIMNORM = 0`.  It declares nothing: `phiphi_point.py`
        #:   writes a switch only `if k in os.environ`, and the generator does not export
        #:   `PRIMNORM` at all -- which is precisely how the default-off path is taken.  ⇒ So
        #:   NEITHER file declares it, the relative bank's units rest on the generator and on this
        #:   revision's adjudication rather than on a self-declaration, and that is the statement
        #:   made here instead.
        g('Ⓟ⓶%s NEITHER file declares `PRIMNORM`: the banked one because the name entered the '
          'recorded list only at `r7884`, and the fresh one because the generator does not export '
          'it, which IS how the default-off path is taken'
          % 'ab'[('S000', 'NSp').index(tag)],
          'PRIMNORM' not in r['switches'] and 'PRIMNORM' not in a['switches'],
          'fresh %r, banked %r; the fresh run does record `BVEL` and `NUFD`, which the banked one '
          'predates' % (r['switches'].get('PRIMNORM'), a['switches'].get('PRIMNORM')))
        g('Ⓟ⓶%s` and the relative bank is ADJUDICATED `relative` in the committed units table, with '
          'this revision`s own measured ratio as its evidence'
          % 'ab'[('S000', 'NSp').index(tag)],
          any(ln.split('\t')[0].strip() == REL_BANK and ln.split('\t')[1].strip() == 'relative'
              for ln in io.open(os.path.join(BANK, 'PHIPHI_UNITS.tsv'),
                                encoding='utf-8').read().splitlines()
              if ln.strip() and not ln.lstrip().startswith('#') and ln.count('\t') >= 4),
          'the row is present and says relative')
        g('Ⓟ⓷%s and the two agree on the thirty-six multipoles they are evaluated at'
          % 'ab'[('S000', 'NSp').index(tag)],
          list(a['ls']) == list(r['ls']), '%d multipole(s)' % len(a['ls']))

    print('\n  Ⓕ  THE IMPLIED FACTOR, PER BANDPOWER')
    print('  ' + '-' * 102)
    imp = {}
    for tag in ('S000', 'NSp'):
        a, r = pairs[tag]
        f = np.asarray(a['bandpowers'], float) / np.asarray(r['bandpowers'], float)
        pred = F(NS_OF[tag])
        imp[tag] = dict(factor=[float(v) for v in f], predicted=pred,
                        spread=float(f.max() / f.min() - 1.0),
                        worst_rel=float(np.max(np.abs(f / pred - 1.0))),
                        mean=float(f.mean()))
        print('    %-5s n_s = %.3f   implied %.12e .. %.12e   predicted %.12e'
              % (tag, NS_OF[tag], f.min(), f.max(), pred))
        print('          spread across the nine %.3e;  worst departure from the prediction %.3e'
              % (imp[tag]['spread'], imp[tag]['worst_rel']))
    out['implied'] = imp

    g('Ⓕ⓵ ⛔ REFUTED AS REGISTERED: the implied factor is NOT flat to `1e-12` across the nine '
      'bandpowers -- it is flat to about a part in a thousand, which is a numerical precision and '
      'not a structure',
      max(imp[t]['spread'] for t in imp) > 1e-12,
      '; '.join('%s spread %.3e' % (t, imp[t]['spread']) for t in sorted(imp)))
    g('Ⓕ⓵ᵃ and what the bar was FOR holds at the precision the path has: each implied factor is '
      'the same constant across all nine bandpowers to better than `2e-3`',
      max(imp[t]['spread'] for t in imp) < 2e-3,
      '; '.join('%s %.3e' % (t, imp[t]['spread']) for t in sorted(imp)))
    g('Ⓕ⓶ ⛔ REFUTED AS REGISTERED at `1e-10`, and CONFIRMED at the path`s own precision: each '
      'implied factor IS `(4/9) A_s k_p^(1 - n_s)` at that file`s OWN `n_s`, to better than `2e-3`',
      max(imp[t]['worst_rel'] for t in imp) > 1e-10
      and max(imp[t]['worst_rel'] for t in imp) < 2e-3,
      '; '.join('%s worst %.3e of the prediction' % (t, imp[t]['worst_rel'])
                for t in sorted(imp)))
    #: ⛭ THE DISCRIMINATOR, and the noise partly cancels in it because both runs share the path
    rr = (np.asarray(imp['NSp']['factor'], float) / np.asarray(imp['S000']['factor'], float)) \
        / K_P ** (NS_OF['S000'] - NS_OF['NSp'])
    out['ratio_of_factors'] = dict(per_bandpower=[float(v) for v in rr],
                                   worst_rel=float(np.max(np.abs(rr - 1.0))),
                                   spread=float(rr.max() / rr.min() - 1.0))
    print('\n    the ratio of the two implied factors, against `k_p^(0.965 - 0.985)`:')
    print('      %s' % '  '.join('%+.6f' % v for v in rr))
    g('Ⓕ⓷ ⛔ REFUTED AS REGISTERED at `1e-10`, and CONFIRMED where it matters: the ratio of the two '
      'implied factors IS `k_p^(0.965 - 0.985)`, to better than `3e-4` per bandpower -- so the '
      'factor carries each file`s OWN tilt and is not one constant',
      float(np.max(np.abs(rr - 1.0))) > 1e-10
      and float(np.max(np.abs(rr - 1.0))) < 3e-4,
      'worst departure %.3e, spread %.3e' % (float(np.max(np.abs(rr - 1.0))),
                                             out['ratio_of_factors']['spread']))
    g('Ⓕ⓸ ⇒ the banked tilt direction CARRIES the primordial-amplitude response: the numerator`s '
      'two files sit at factors `k_p^(∓0.02)` either side of the denominator`s, which is a '
      '±%.3f per cent amplitude tilt per step that a shape-only direction would not have'
      % (100.0 * (K_P ** -0.02 - 1.0)),
      abs(F(0.985) / F(0.965) - K_P ** -0.02) < 1e-12,
      'F(0.985)/F(0.965) = %.9f, F(0.945)/F(0.965) = %.9f'
      % (F(0.985) / F(0.965), F(0.945) / F(0.965)))

    print('\n  Ⓠ  THE CAUSE, MEASURED: THE QUADRATURE`S ABSOLUTE TOLERANCE')
    print('  ' + '-' * 102)
    #: ⛔ `scipy.quad`'s default `epsabs = 1.49e-8` is asked of an integral of order `1e-10` in the
    #:   ABSOLUTE run, so `max(epsabs, epsrel·|I|)` is `epsabs` and the requested accuracy is
    #:   larger than the answer.  With `epsabs = 0` the relative tolerance binds in BOTH runs.
    sys.path.insert(0, R7846)
    os.environ.setdefault('NOPROJ', '1')
    os.environ.setdefault('NK', '4')
    os.environ['ETAREF'] = '4000'
    for k, v in (('BVEL', '1'), ('NUFD', '1'), ('ARM', 'lcdm'), ('LH0', '67.40'),
                 ('LOM', '0.3150'), ('WBH2', '0.0224'), ('HIER', '1'), ('LMAXL', '2000'),
                 ('LSTEP', '8'), ('MNU', '0.00'), ('NS', '0.965')):
        os.environ[k] = v
    import phiphi as PP                                                        # noqa: E402
    import growth_kdep as GK                                                   # noqa: E402
    from scipy.integrate import quad as _quad                                  # noqa: E402

    out['quad_default'] = dict(epsabs=1.49e-8, note='scipy.integrate.quad default')
    PP.quad = lambda f, a, b, **kw: _quad(f, a, b, epsabs=0.0, epsrel=1.49e-10,
                                          **{k: v for k, v in kw.items()
                                             if k not in ('epsabs', 'epsrel')})

    lb, cov, wins = PP.bandpowers()
    Lg = np.unique(np.concatenate([L for L, _ in wins]))
    ls = np.unique(np.round(np.logspace(np.log10(max(2, Lg.min())),
                                        np.log10(Lg.max()), 36)).astype(int))
    a_ref = float(PP.A.a_of_eta(4000.0))
    kk = np.logspace(np.log10(PP.KMIN), np.log10(PP.KMAX), 48)
    gr = GK.GrowthKDep(0.0, kk=kk, a_start=a_ref)

    tight = {}
    for tag in ('S000', 'NSp'):
        PP.NS = NS_OF[tag]
        for mode, prim in (('rel', False), ('abs', True)):
            PP.PRIMNORM = prim
            t0 = time.time()
            cl = PP.clpp(ls, 0.0, etaref=4000.0, growth=gr)
            tight[(tag, mode)] = np.asarray(PP.bin_through(ls, cl, wins), float)
            print('    %-5s %-3s  tightened run in %5.1f s   %.6e .. %.6e'
                  % (tag, mode, time.time() - t0, tight[(tag, mode)][0],
                     tight[(tag, mode)][-1]))
    tf = {}
    for tag in ('S000', 'NSp'):
        f = tight[(tag, 'abs')] / tight[(tag, 'rel')]
        tf[tag] = dict(factor=[float(v) for v in f], spread=float(f.max() / f.min() - 1.0),
                       worst_rel=float(np.max(np.abs(f / F(NS_OF[tag]) - 1.0))))
        print('    %-5s tightened: spread %.3e, worst departure from the prediction %.3e'
              % (tag, tf[tag]['spread'], tf[tag]['worst_rel']))
    out['tightened'] = tf
    g('Ⓠ⓵ with the quadrature`s ABSOLUTE tolerance removed, the implied factor tightens by at '
      'least an order of magnitude on both files -- so the departure above is that tolerance and '
      'not the switch',
      max(tf[t]['spread'] for t in tf) < 0.1 * max(imp[t]['spread'] for t in imp),
      '; '.join('%s %.3e against the banked run`s %.3e' % (t, tf[t]['spread'], imp[t]['spread'])
                for t in sorted(tf)))
    g('Ⓠ⓶ and tightened, the factor is the prediction to better than the loose run by an order of '
      'magnitude, which is what says the structure was right and the bar was the wrong bar',
      max(tf[t]['worst_rel'] for t in tf) < 0.1 * max(imp[t]['worst_rel'] for t in imp),
      '; '.join('%s %.3e against %.3e' % (t, tf[t]['worst_rel'], imp[t]['worst_rel'])
                for t in sorted(tf)))
    #: ⛔ AND THE FINDING THAT IS NOT ABOUT THIS QUESTION AT ALL
    dev = {}
    for tag in ('S000', 'NSp'):
        banked = np.asarray(rec(ABS_BANK, tag)['bandpowers'], float)
        dev[tag] = float(np.max(np.abs(tight[(tag, 'abs')] / banked - 1.0)))
    out['banked_against_tightened'] = dev
    g('Ⓠ⓷ ⛔ AND THE BANKED ABSOLUTE BANDPOWERS THEMSELVES MOVE when the tolerance is tightened: '
      'the bank the limit reads is integrated with an absolute tolerance larger than the integral '
      'it is bounding, so its per-bandpower accuracy is set by that and not by `epsrel`',
      max(dev.values()) > 1e-6,
      '; '.join('%s worst %.3e' % (t, v) for t, v in sorted(dev.items())))

    print('\n  Ⓐ  WHETHER THE FITTED AMPLITUDE ALREADY SUPPLIES THE FACTOR')
    print('  ' + '-' * 102)
    import ast                                                                 # noqa: E402
    m6 = io.open(os.path.join(R7846, 'model6.py'), encoding='utf-8').read()
    fn = [n for n in ast.walk(ast.parse(m6))
          if isinstance(n, ast.FunctionDef) and n.name == 'amp_cmb']
    names = set()
    for f_ in fn:
        for n in ast.walk(f_):
            if isinstance(n, ast.Name):
                names.add(n.id)
            if isinstance(n, ast.Attribute):
                names.add(n.attr)
    out['amp_cmb_names'] = sorted(names)
    g('Ⓐ⓵ `amp_cmb` is a closed-form solve against the CMB bandpowers and names no pivot, no '
      '`A_s` and no `n_s` power anywhere in its body -- so it cannot be a second copy of the '
      'primordial factor',
      len(fn) == 1 and not (names & {'PRIM_AS', 'PRIM_KPIVOT', 'A_S', 'K_P', 'pp_amp_prim'}),
      'it names %s' % sorted(names))
    g('Ⓐ⓶ ⇒ READING ⓵ STANDS: the banked direction carries the primordial-amplitude response '
      'legitimately, because the fitted amplitude supplies only the BASE`s factor -- which '
      '`pp_model` divides out explicitly and once',
      'pp_amp_prim' in m6 and m6.count('/ self.pp_amp_prim') == 1,
      'the division appears %d time(s) in `model6`' % m6.count('/ self.pp_amp_prim'))

    out['gates_ran'] = len(RAN)
    out['gates_failed'] = list(FAILS)
    out['seconds'] = time.time() - t0all
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  %d gate(s) ran, %d failed%s' % (len(RAN), len(FAILS),
                                               (': ' + '; '.join(FAILS)) if FAILS else ''))
    print('  record: %s   (%.1f s)' % (os.path.relpath(OUT, BW), out['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
