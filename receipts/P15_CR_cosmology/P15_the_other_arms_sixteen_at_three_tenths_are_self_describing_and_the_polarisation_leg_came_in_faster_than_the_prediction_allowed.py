#!/usr/bin/env python3
r"""`r8014` ① ** THE OTHER ARM'S SIXTEEN DIRECTIONS AT `Σ = 0.30`, BANKED AND SELF-DESCRIBING -- AND
THE POLARISATION LEG CAME IN FASTER THAN THE REGISTERED COST BAND ALLOWED. **

Order `r8013` (69) ①: *bank `cr`'s eight directions at `Σ = 0.30` on both grids -- the arm of
record's switches, the same tags with `_S030`, polarisation three-wide and lensing one-wide --
committing each point with its wall time as it lands.*  Order `r8013` ②: ***nothing else.***

⛭ ** WHAT A BANKING ITEM CAN GET WRONG IS THE BANK, SO THAT IS WHAT IS CHECKED -- AND IT IS CHECKED
   AGAINST EACH POINT'S OWN RECORD, NOT AGAINST THE GENERATOR THAT WROTE IT. **  `r8014`'s
   `PREDICTION.md` named one silent-failure mode: `LEAFGEOM=1 LEAFSCALES=1 ZSTART=3e7`, which the
   `lcdm` arm does not carry.  Drop any one and the points would be a different instrument's and the
   bank would be quietly wrong rather than visibly missing.  All sixteen carry all three.

⌗ ** THE TWO LEGS ARE SELF-DESCRIBING IN DIFFERENT WAYS, AND ONE OF THEM IS WEAKER. **  A lensing
   point records its own `CRH0/CROM/WBH2/NS`, so its direction is readable off the point at exactly
   `±1` grid step with the other three at `0`.  A polarisation point records no such block: its
   direction is carried by its file name.  It is not unchecked for that -- the `NS` pair records
   `n_s` at the centre `∓` one step with r_s and D_M IDENTICAL to each other, and the other three
   pairs bracket exactly that background -- but the check is an inference from the recorded
   background rather than a reading of a recorded parameter, and it is reported as the weaker one.

⚠ ** `Ⓐ①` IS FALSIFIED ON THE FAST SIDE, WHICH IS THE SIDE IT SAID WOULD BE A SURPRISE. **  The
   registration put the polarisation cost within a factor of two of `lcdm`'s `4500` s three-wide and
   said a LONGER wall would not surprise, a shorter one would.  Measured: `1619`-`2234` s.  The `NS`
   pair at `1619`/`1625` s is `2.77`x faster, outside the band.  The lensing leg is inside it:
   `2233`-`2462` s one-wide against `lcdm`'s `2443`-`2687` s.

===================================================================================================
** COMPUTES: ** nothing.  This receipt forms NO parameter, pins NO new quote-pin key and writes no
   bank.  It re-derives from tracked sources alone: the two banks' own point files and `done.txt`
   wall records, and the generator's own text for the switch lines.  ⛔ It reads NO limit, NO
   crossing and NO response off these points -- order `r8013` ② is "nothing else", and `cc66`'s
   `(63)` decides which construction reads them.  The one arm that could read one, `Ⓗᵃ`, asserts
   that nothing in this revision's directory does.
===================================================================================================
"""
import glob
import json
import os
import re

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R8014 = glob.glob(os.path.join(BW, 'r8014_60_*'))[0]
BANK = os.path.join(BW, 'bank')
POL = os.path.join(BANK, 'pol_grid_bvel1_nuhier_crdirs_S030_r8014')
PP = os.path.join(BANK, 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_crdirs_S030_r8014')

TAGS = ['H0m', 'H0p', 'OMm', 'OMp', 'WBm', 'WBp', 'NSm', 'NSp']
CENTRE = {'H0': 68.570730, 'OM': 0.291246, 'WB': 0.021643, 'NS': 1.015066}
STEP = {'H0': 2.0, 'OM': 0.0150, 'WB': 0.0008, 'NS': 0.020}

FAILS, RAN = [], []


def check(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s' % ('PASS' if ok else 'FAIL', name))
    if got:
        print('        %s' % got)
    if not ok:
        FAILS.append(name)
    return ok


def read_done(path):
    out = {}
    with open(os.path.join(path, 'done.txt')) as fh:
        for line in fh:
            m = re.match(r'\s*cr\s+(\w+)_S030\s+rc=(\d+)\s+wall=(\d+)s', line)
            if m:
                out[m.group(1)] = {'rc': int(m.group(2)), 'wall_s': int(m.group(3))}
    return out


def shell_function_body(text, name):
    """The text of `name() { ... }` from the generator, up to its own closing brace."""
    start = text.index('%s() {' % name)
    depth, i = 0, start
    while i < len(text):
        if text[i] == '{':
            depth += 1
        elif text[i] == '}':
            depth -= 1
            if depth == 0:
                return text[start:i + 1]
        i += 1
    raise AssertionError('unterminated %s' % name)


def main():
    print(__doc__.split('====')[0].strip()[:0] or '', end='')
    print('r8014 (60) item 1 -- the cr arm\'s sixteen directions at the second sum\n')

    # ---------------------------------------------------------------- Ⓐ the bank is complete
    pol_f = sorted(glob.glob(os.path.join(POL, 'cr_*_S030.npz')))
    pol_main = [f for f in pol_f if not f.endswith('_tt.npz')]
    pp_f = sorted(glob.glob(os.path.join(PP, 'cr_*_S030.json')))
    check('Ⓐᵃ ** THE POLARISATION LEG BANKED EIGHT POINTS, ONE PER DIRECTION **',
          sorted(os.path.basename(f)[3:-4] for f in pol_main) == sorted(t + '_S030' for t in TAGS),
          '%d point files in %s' % (len(pol_main), os.path.basename(POL)))
    check('Ⓐᵇ ** THE LENSING LEG BANKED EIGHT POINTS, ONE PER DIRECTION **',
          sorted(os.path.basename(f)[3:-5] for f in pp_f) == sorted(t + '_S030' for t in TAGS),
          '%d point files in %s' % (len(pp_f), os.path.basename(PP)))

    pol, pp = {}, {}
    for t in TAGS:
        d = np.load(os.path.join(POL, 'cr_%s_S030.npz' % t), allow_pickle=True)
        pol[t] = {'cfg': json.loads(str(d['config'])), 'arm': str(d['arm']),
                  'ns': float(d['ns']), 'r_s': float(d['r_s']), 'D_M': float(d['D_M']),
                  'l_A': float(d['l_A']), 'n_bins': int(np.asarray(d['ls']).size)}
        pp[t] = json.load(open(os.path.join(PP, 'cr_%s_S030.json' % t)))

    # ------------------------------------------- Ⓑ every point names the arm and the three switches
    arm_ok = all(pol[t]['cfg']['ARM'] == 'cr' and pol[t]['arm'] == 'cr' for t in TAGS) \
        and all(pp[t]['arm'] == 'cr' and pp[t]['switches']['ARM'] == 'cr' for t in TAGS)
    check('Ⓑᵃ ** ALL SIXTEEN POINTS RECORD THE ARM AS `cr` **', arm_ok)

    extra_ok = all(pol[t]['cfg']['LEAFGEOM'] is True and pol[t]['cfg']['LEAFSCALES'] is True
                   and abs(float(pol[t]['cfg']['ZSTART']) - 3e7) < 1.0 for t in TAGS)
    sw = lambda t, k: str(pp[t]['switches'][k])
    extra_pp = all(sw(t, 'LEAFGEOM') in ('1', 'True', 'true')
                   and sw(t, 'LEAFSCALES') in ('1', 'True', 'true')
                   and abs(float(sw(t, 'ZSTART')) - 3e7) < 1.0 for t in TAGS)
    check('Ⓑᵇ ** AND ALL SIXTEEN CARRY THE THREE SWITCHES THE `lcdm` ARM DOES NOT **, which is the '
          'one silent-failure mode the registration named', extra_ok and extra_pp,
          'LEAFGEOM and LEAFSCALES on, ZSTART = 3e7, on both legs')

    mnu_ok = all(abs(float(pol[t]['cfg']['MNU']) - 0.30) < 1e-12 for t in TAGS) \
        and all(abs(float(pp[t]['mnu']) - 0.30) < 1e-12 for t in TAGS)
    check('Ⓑᶜ ** AND EVERY ONE OF THE SIXTEEN IS AT `MNU = 0.30` **, which is the whole difference '
          'from the carried directions', mnu_ok)

    blobs = set(pol[t]['cfg']['instrument_blob'] for t in TAGS) \
        | set(pp[t]['instrument_blob'] for t in TAGS)
    check('Ⓑᵈ ** AND ALL SIXTEEN WERE SOLVED ON ONE INSTRUMENT **, so neither leg is a mixture',
          len(blobs) == 1, 'one instrument blob across both legs')

    # ------------------------------------- Ⓒ the lensing leg's direction is readable off the point
    dirs = {}
    for t in TAGS:
        s = pp[t]['switches']
        dirs[t] = {name: round((float(s[key]) - CENTRE[name]) / STEP[name], 6)
                   for key, name in (('CRH0', 'H0'), ('CROM', 'OM'),
                                     ('WBH2', 'WB'), ('NS', 'NS'))}
    ok = True
    for t in TAGS:
        moved = t[:2]
        want = 1.0 if t.endswith('p') else -1.0
        for name, v in dirs[t].items():
            ok = ok and abs(v - (want if name == moved else 0.0)) < 1e-6
    check('Ⓒᵃ ** EACH LENSING POINT\'S OWN SWITCHES PLACE IT AT EXACTLY `±1` GRID STEP ON ITS OWN '
          'PARAMETER AND `0` ON THE OTHER THREE **, read off the point, not off the file name', ok,
          'eight directions, each one step from r7884\'s own cr centre')

    # ----------------------------- Ⓓ the polarisation leg separates by its own recorded background
    ns_ok = (abs(pol['NSm']['ns'] - (CENTRE['NS'] - STEP['NS'])) < 1e-9
             and abs(pol['NSp']['ns'] - (CENTRE['NS'] + STEP['NS'])) < 1e-9)
    bg_same = (abs(pol['NSm']['r_s'] - pol['NSp']['r_s']) < 1e-9
               and abs(pol['NSm']['D_M'] - pol['NSp']['D_M']) < 1e-9)
    check('Ⓓᵃ ** THE TILT PAIR RECORDS `n_s` AT THE CENTRE `∓` ONE STEP WITH AN IDENTICAL '
          'BACKGROUND **, so the tilt direction is readable off the point and does not move the '
          'background', ns_ok and bg_same,
          'n_s = %.6f and %.6f about %.6f; r_s and D_M identical to 1e-9'
          % (pol['NSm']['ns'], pol['NSp']['ns'], CENTRE['NS']))

    dm0 = pol['NSm']['D_M']
    spans = {k: abs(pol[k + 'p']['D_M'] - pol[k + 'm']['D_M']) for k in ('H0', 'OM', 'WB')}
    brackets = all(min(pol[k + 'm']['D_M'], pol[k + 'p']['D_M']) < dm0
                   < max(pol[k + 'm']['D_M'], pol[k + 'p']['D_M']) for k in ('H0', 'OM', 'WB'))
    check('Ⓓᵇ ** AND THE OTHER THREE PAIRS BRACKET EXACTLY THAT BACKGROUND, WIDEST FIRST **, which '
          'is the inference the polarisation leg leaves in place of a recorded parameter -- the '
          'WEAKER of the two legs\' self-descriptions, reported as such',
          brackets and spans['H0'] > spans['OM'] > spans['WB'],
          'D_M spans %.1f (H0) > %.1f (OM) > %.3f (WB), all about %.4f'
          % (spans['H0'], spans['OM'], spans['WB'], dm0))

    check('Ⓓᶜ ** AND EVERY FIGURE THE INDEX ROW PRINTS FOR THAT BRACKETING IS HELD HERE INLINE **, '
          'each within half its last printed digit, so a citing sentence that printed one of them '
          'wrongly would fail this receipt',
          abs(spans['H0'] - 815.1) < 5e-2
          and abs(spans['OM'] - 577.5) < 5e-2
          and abs(spans['WB'] - 0.440) < 5e-4
          and abs(dm0 - 14075.3891) < 5e-5,
          'the three D_M spans and the background they bracket')

    bins_ok = all(pol[t]['n_bins'] == pol['H0m']['n_bins'] for t in TAGS) \
        and all(len(pp[t]['ls']) == len(pp['H0m']['ls']) for t in TAGS)
    check('Ⓓᵈ ** AND EVERY POINT ON A LEG CARRIES THE SAME BINNING **, so the eight are differenced '
          'on one grid', bins_ok,
          '%d polarisation bins, %d lensing bins' % (pol['H0m']['n_bins'], len(pp['H0m']['ls'])))

    # --------------------------------------- Ⓔ the generator carries the three switches on BOTH legs
    gen = open(os.path.join(R8014, 'gen_cr_dirs_at_030.sh')).read()
    bodies = {n: shell_function_body(gen, n) for n in ('run_pol', 'run_pp')}
    gen_ok = all(all(s in bodies[n] for s in ('LEAFGEOM=1', 'LEAFSCALES=1', 'ZSTART=3e7',
                                             'ARM=cr'))
                 for n in bodies)
    check('Ⓔᵃ ** AND THE GENERATOR CARRIES THE THREE ON BOTH LEGS\' OWN RUN LINES **, not only on '
          'the one that was checked first', gen_ok)
    check('Ⓔᵇ ** AND THE LENSING LEG ALONE CARRIES THE LENSING SWITCHES **',
          all(s in bodies['run_pp'] for s in ('PRIMNORM=1', 'NOPROJ=1', 'PPARM=cr'))
          and 'NOPROJ=1' not in bodies['run_pol'], 'PRIMNORM, NOPROJ and the lensing arm pin')

    # ----------------------------------------------------- Ⓕ every point returned a clean exit code
    dpol, dpp = read_done(POL), read_done(PP)
    check('Ⓕᵃ ** EVERY ONE OF THE SIXTEEN RECORDED `rc=0` **',
          len(dpol) == 8 and len(dpp) == 8
          and all(v['rc'] == 0 for v in dpol.values())
          and all(v['rc'] == 0 for v in dpp.values()),
          'sixteen wall records, none non-zero')

    # ---------------------------------------------- Ⓖ the registered cost band, adjudicated honestly
    wpol = [dpol[t]['wall_s'] for t in TAGS]
    wpp = [dpp[t]['wall_s'] for t in TAGS]
    ns_fast = (dpol['NSm']['wall_s'], dpol['NSp']['wall_s'])
    check('Ⓖᵃ ** THE LENSING LEG LANDED INSIDE THE REGISTERED BAND **, one-wide',
          2233 == min(wpp) and 2462 == max(wpp)
          and abs(min(wpp) - 2233) < 1 and abs(max(wpp) - 2462) < 1,
          '%d-%d s against lcdm\'s 2443-2687 s' % (min(wpp), max(wpp)))
    check('Ⓖᵇ ** THE POLARISATION LEG DID NOT: IT CAME IN FASTER THAN `lcdm`, AND THE TILT PAIR IS '
          'OUTSIDE THE FACTOR OF TWO ON THE FAST SIDE **, which is the side `Ⓐ①` said would be the '
          'surprise -- recorded as a falsification of the registered band, not smoothed over',
          max(wpol) < 4500 and ns_fast == (1619, 1625) and 4500.0 / 1619.0 > 2.0
          and abs(4500.0 / 1619.0 - 2.78) < 5e-3,
          '%d-%d s three-wide; the tilt pair at 1619/1625 s is 2.78x faster than 4500 s'
          % (min(wpol), max(wpol)))
    check('Ⓖᶜ ** AND THE TILT PAIR IS THE FAST ONE ON THE POLARISATION LEG ALONE **, so the gain is '
          'the direction\'s, not the leg\'s',
          max(ns_fast) < min(dpol[t]['wall_s'] for t in TAGS if not t.startswith('NS'))
          and min(dpp['NSm']['wall_s'], dpp['NSp']['wall_s'])
          > min(dpp[t]['wall_s'] for t in TAGS if not t.startswith('NS')),
          'the tilt pair is fastest on polarisation and not fastest on lensing')

    # ---------------------------------------------------------- Ⓗ nothing here reads a limit
    reading = ('limits_nuhier', 'limit_of_record', 'profile(', 'chi2(', 'Whole', 'EC.L7864')
    offenders = []
    for f in sorted(glob.glob(os.path.join(R8014, '*.py'))
                    + glob.glob(os.path.join(R8014, '*.sh'))):
        body = open(f).read()
        for needle in reading:
            if needle in body:
                offenders.append('%s: %s' % (os.path.basename(f), needle))
    check('Ⓗᵃ ** AND NOTHING IN THIS REVISION\'S DIRECTORY READS A LIMIT, A CROSSING OR A '
          'RESPONSE **, which order `r8013` ② reserves for another seat\'s construction',
          not offenders, offenders or 'no reading entry point is named in this revision')

    print('\n  %d check(s) ran, %d failed%s'
          % (len(RAN), len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
