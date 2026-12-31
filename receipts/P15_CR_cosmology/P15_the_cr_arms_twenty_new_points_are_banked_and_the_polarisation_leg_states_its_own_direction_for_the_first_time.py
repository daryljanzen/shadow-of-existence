#!/usr/bin/env python3
r"""`r8022` ①② ** THE `cr` ARM'S EIGHT DIRECTIONS AT A SECOND SUM AND TWO FURTHER SUM NODES ARE
BANKED -- AND THE POLARISATION LEG STATES ITS OWN DIRECTION FOR THE FIRST TIME. **

Order `r8021` (69): `①` *bank `cr`'s eight directions at `Σ = 0.15`, polarisation and lensing, at the
matched setting, with the `run_pol` change in -- polarisation three-wide, lensing one-wide,
committing each point with its wall time*; `②` *two further `cr` sum nodes between `0.30` and `0.60`,
polarisation and lensing at each, at the sums that fill the existing ladder's widest gap, named in
the reply before solving*; and ***"Read no limit."***

⛭ ** WHAT A BANKING ITEM CAN GET WRONG IS THE BANK, SO THAT IS WHAT IS CHECKED -- AGAINST EACH
   POINT'S OWN RECORD AND NOT AGAINST THE GENERATOR THAT WROTE IT. **  `r8022`'s `PREDICTION.md`
   named four silent-failure modes and each has its own arm here: the three switches the `lcdm` arm
   does not carry `(Ⓑᵇ)`, the `DNEFF` knob no generator in the corpus ever typed on a `cr` line
   `(Ⓔ)`, the direction a polarisation point used to carry in its file name alone `(Ⓒ)`, and a node
   that is not at the sum it claims `(Ⓕ)`.

⚑ ** THE ONE THING THAT IS NEW RATHER THAN REPEATED. **  Until `r8018` a polarisation point recorded
   no `CRH0/CROM/WBH2/NS`, so its direction was readable only by INFERENCE from its recorded
   background, and `r8014`'s receipt printed that as the weaker of its two self-descriptions.  These
   eight state the four outright.  `Ⓒᵃ` reads them off the points, and `Ⓒᶜ` keeps the inference
   alongside, so the stronger reading is checked against the one it replaces rather than simply
   replacing it.

⚠ ** THE BLOB THE ORDER NAMES IS NOT THE BLOB THESE TWENTY CARRY, AND THAT IS NOT A DEVIATION. **
   The order pins `3b163851…` *and* requires the `run_pol` change.  Both cannot hold: `r8017` `②`
   ordered that change made "now", it was made at `r8018+60`, and it moved the instrument's blob.
   `Ⓗ` asserts the thing that makes the twenty comparable with the matched fourteen anyway -- that
   the change adds `config` keys and touches no line the solver executes to make a spectrum -- by
   reading the instrument's own parse tree, not by trusting this paragraph.

===================================================================================================
** COMPUTES: ** nothing.  This receipt forms NO parameter, pins NO new quote-pin key and writes no
   bank.  It re-derives from tracked sources alone: the four banks' own point files and `done.txt`
   wall records, the generator's own text, and the instrument's and the lensing recorder's own parse
   trees.  ⛔ It reads NO limit, NO crossing, NO χ² and NO response off these points -- the order
   says *"Read no limit"*, and `Ⓘᵃ` asserts that nothing in `r8022`'s own directory does.
===================================================================================================
"""
import ast
import glob
import io
import json
import os
import re

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R8022 = glob.glob(os.path.join(BW, 'r8022_60_*'))[0]
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
BANK = os.path.join(BW, 'bank')

POL_D = os.path.join(BANK, 'pol_grid_bvel1_nuhier_crdirs_S015_r8022')
PP_D = os.path.join(BANK, 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_crdirs_S015_r8022')
POL_N = os.path.join(BANK, 'pol_grid_bvel1_nuhier_crnodes_r8022')
PP_N = os.path.join(BANK, 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_crnodes_r8022')

TAGS = ['H0m', 'H0p', 'OMm', 'OMp', 'WBm', 'WBp', 'NSm', 'NSp']
NODES = [('S0375', 0.375), ('S0525', 0.525)]
CENTRE = {'H0': 68.570730, 'OM': 0.291246, 'WB': 0.021643, 'NS': 1.015066}
STEP = {'H0': 2.0, 'OM': 0.0150, 'WB': 0.0008, 'NS': 0.020}
DNEFF = 0.04437234493939579
SUM = 0.15

FAILS, RAN = [], []


def check(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s' % ('PASS' if ok else 'FAIL', name))
    if got:
        print('        %s' % got)
    if not ok:
        FAILS.append(name)
    return ok


def read_done(path, pat):
    out = {}
    with io.open(os.path.join(path, 'done.txt'), encoding='utf-8') as fh:
        for line in fh:
            m = re.match(r'\s*cr\s+(%s)\s+rc=(\d+)\s+wall=(\d+)s' % pat, line)
            if m:
                out[m.group(1)] = {'rc': int(m.group(2)), 'wall_s': int(m.group(3))}
    return out


def truthy(v):
    return str(v) in ('1', 'True', 'true')


def main():
    print('r8022 (60) items 1 and 2 -- twenty cr points banked, nothing read\n')

    # ══ Ⓐ THE FOUR BANKS ARE COMPLETE ═══════════════════════════════════════════════════════
    print('Ⓐ  THE BANKS')
    pol_d = sorted(f for f in glob.glob(os.path.join(POL_D, 'cr_*_S015.npz'))
                   if not f.endswith('_tt.npz'))
    pp_d = sorted(glob.glob(os.path.join(PP_D, 'cr_*_S015.json')))
    pol_n = sorted(f for f in glob.glob(os.path.join(POL_N, 'cr_S0*.npz'))
                   if not f.endswith('_tt.npz'))
    pp_n = sorted(glob.glob(os.path.join(PP_N, 'cr_S0*.json')))
    check('Ⓐᵃ ** ① THE POLARISATION LEG BANKED EIGHT POINTS, ONE PER DIRECTION **',
          sorted(os.path.basename(f)[3:-4] for f in pol_d)
          == sorted(t + '_S015' for t in TAGS), '%d point file(s)' % len(pol_d))
    check('Ⓐᵇ ** ① THE LENSING LEG BANKED EIGHT POINTS, ONE PER DIRECTION **',
          sorted(os.path.basename(f)[3:-5] for f in pp_d)
          == sorted(t + '_S015' for t in TAGS), '%d point file(s)' % len(pp_d))
    check('Ⓐᶜ ** ② BOTH LEGS BANKED BOTH FURTHER SUM NODES **',
          sorted(os.path.basename(f)[3:-4] for f in pol_n) == sorted(n for n, _ in NODES)
          and sorted(os.path.basename(f)[3:-5] for f in pp_n) == sorted(n for n, _ in NODES),
          '%d polarisation and %d lensing node point(s)' % (len(pol_n), len(pp_n)))
    n_total = len(pol_d) + len(pp_d) + len(pol_n) + len(pp_n)
    check('Ⓐᵈ ** TWENTY POINTS IN ALL, WHICH IS WHAT THE ORDER ASKED FOR **', n_total == 20,
          '%d point(s) across the four banks' % n_total)

    pol, pp, poln, ppn = {}, {}, {}, {}
    for t in TAGS:
        d = np.load(os.path.join(POL_D, 'cr_%s_S015.npz' % t), allow_pickle=True)
        pol[t] = {'cfg': json.loads(str(d['config'])), 'arm': str(d['arm']),
                  'ns': float(d['ns']), 'r_s': float(d['r_s']), 'D_M': float(d['D_M']),
                  'l_A': float(d['l_A'])}
        pp[t] = json.load(io.open(os.path.join(PP_D, 'cr_%s_S015.json' % t), encoding='utf-8'))
    for tag, _ in NODES:
        d = np.load(os.path.join(POL_N, 'cr_%s.npz' % tag), allow_pickle=True)
        poln[tag] = {'cfg': json.loads(str(d['config'])), 'arm': str(d['arm']),
                     'ns': float(d['ns']), 'r_s': float(d['r_s']), 'D_M': float(d['D_M'])}
        ppn[tag] = json.load(io.open(os.path.join(PP_N, 'cr_%s.json' % tag), encoding='utf-8'))

    ALLPOL = dict(pol); ALLPOL.update(poln)
    ALLPP = dict(pp); ALLPP.update(ppn)

    # ══ Ⓑ EVERY POINT NAMES THE ARM AND THE THREE SWITCHES ══════════════════════════════════
    print('\nⒷ  WHAT EVERY ONE OF THE TWENTY SAYS IT IS')
    check('Ⓑᵃ ** ALL TWENTY RECORD THE ARM AS `cr`, ON BOTH LEGS **',
          all(v['cfg']['ARM'] == 'cr' and v['arm'] == 'cr' for v in ALLPOL.values())
          and all(v['arm'] == 'cr' and v['switches']['ARM'] == 'cr' for v in ALLPP.values()))
    check('Ⓑᵇ ** AND ALL TWENTY CARRY THE THREE SWITCHES THE `lcdm` ARM DOES NOT **, which is the '
          'first silent-failure mode the registration named',
          all(v['cfg']['LEAFGEOM'] is True and v['cfg']['LEAFSCALES'] is True
              and abs(float(v['cfg']['ZSTART']) - 3e7) < 1.0 for v in ALLPOL.values())
          and all(truthy(v['switches']['LEAFGEOM']) and truthy(v['switches']['LEAFSCALES'])
                  and abs(float(v['switches']['ZSTART']) - 3e7) < 1.0 for v in ALLPP.values()),
          'LEAFGEOM and LEAFSCALES on, ZSTART = 3e7, on both legs and at every point')
    check('Ⓑᶜ ** THE SIXTEEN OF `①` ARE ALL AT THE SAME SUM **, which is the whole difference from '
          'the directions already banked',
          all(abs(float(v['cfg']['MNU']) - SUM) < 1e-12 for v in pol.values())
          and all(abs(float(v['mnu']) - SUM) < 1e-12 for v in pp.values()))
    blobs = (set(v['cfg']['instrument_blob'] for v in ALLPOL.values())
             | set(v['instrument_blob'] for v in ALLPP.values()))
    check('Ⓑᵈ ** AND ALL TWENTY WERE SOLVED ON ONE INSTRUMENT **, so no leg and no item is a '
          'mixture', len(blobs) == 1, 'one instrument blob across four banks and both legs')

    # ══ Ⓒ THE DIRECTION, READ OFF THE POINT ON BOTH LEGS ════════════════════════════════════
    print('\nⒸ  THE DIRECTION -- AND ON THIS GRID THE POLARISATION LEG STATES IT TOO')
    KEYS = (('CRH0', 'H0'), ('CROM', 'OM'), ('WBH2', 'WB'), ('NS', 'NS'))

    def steps_from(getter):
        out = {}
        for t in TAGS:
            out[t] = {nm: round((float(getter(t, key)) - CENTRE[nm]) / STEP[nm], 6)
                      for key, nm in KEYS}
        return out

    def one_step_each(st):
        ok = True
        for t in TAGS:
            moved, want = t[:2], (1.0 if t.endswith('p') else -1.0)
            for nm, v in st[t].items():
                ok = ok and abs(v - (want if nm == moved else 0.0)) < 1e-6
        return ok

    st_pp = steps_from(lambda t, k: pp[t]['switches'][k])
    check('Ⓒᵃ ** EACH LENSING POINT\'S OWN SWITCHES PLACE IT AT EXACTLY `±1` GRID STEP ON ITS OWN '
          'PARAMETER AND `0` ON THE OTHER THREE **', one_step_each(st_pp),
          'eight directions, each one step from r7884\'s own cr centre')
    st_pol = steps_from(lambda t, k: pol[t]['cfg'][k])
    check('Ⓒᵇ ⚑ ** AND SO DOES EACH POLARISATION POINT, WHICH NO POLARISATION BANK COULD DO BEFORE '
          '`r8018` **, so the direction is READ off the point rather than inferred from its name',
          one_step_each(st_pol),
          'the four stepped values are in every one of the eight points\' own config')
    check('Ⓒᶜ ** THE OLD, WEAKER READING IS KEPT ALONGSIDE AND AGREES: the tilt pair records `n_s` '
          'at the centre `∓` one step with an identical background **',
          abs(pol['NSm']['ns'] - (CENTRE['NS'] - STEP['NS'])) < 1e-9
          and abs(pol['NSp']['ns'] - (CENTRE['NS'] + STEP['NS'])) < 1e-9
          and abs(pol['NSm']['r_s'] - pol['NSp']['r_s']) < 1e-9
          and abs(pol['NSm']['D_M'] - pol['NSp']['D_M']) < 1e-9,
          'n_s = %.6f and %.6f about %.6f; r_s and D_M identical to 1e-9'
          % (pol['NSm']['ns'], pol['NSp']['ns'], CENTRE['NS']))
    dm0 = pol['NSm']['D_M']
    check('Ⓒᵈ ** AND THE OTHER THREE PAIRS BRACKET EXACTLY THAT BACKGROUND **',
          all(min(pol[k + 'm']['D_M'], pol[k + 'p']['D_M']) < dm0
              < max(pol[k + 'm']['D_M'], pol[k + 'p']['D_M']) for k in ('H0', 'OM', 'WB')),
          'D_M about %.4f Mpc, spans H0 %.1f > OM %.1f > WB %.3f'
          % (dm0, abs(pol['H0p']['D_M'] - pol['H0m']['D_M']),
             abs(pol['OMp']['D_M'] - pol['OMm']['D_M']),
             abs(pol['WBp']['D_M'] - pol['WBm']['D_M'])))
    check('Ⓒᵉ ** THE TWO NODE POINTS ARE AT THE ARM\'S OWN CENTRE, NOT STEPPED **, which is what '
          'makes them sum nodes rather than directions',
          all(all(abs(float(poln[tag]['cfg'][key]) - CENTRE[nm]) < 1e-9 for key, nm in KEYS)
              for tag, _ in NODES))

    # ══ Ⓓ THE WALL TIMES, AGAINST THE REGISTERED BAND ═══════════════════════════════════════
    print('\nⒹ  THE COST, AGAINST THE BAND THE REGISTRATION FIXED')
    w_pol = read_done(POL_D, r'\w+_S015')
    w_pp = read_done(PP_D, r'\w+_S015')
    w_poln = read_done(POL_N, r'S0\d+')
    w_ppn = read_done(PP_N, r'S0\d+')
    alls = {}
    for src, lab in ((w_pol, 'pol/dirs'), (w_pp, 'pp/dirs'),
                     (w_poln, 'pol/nodes'), (w_ppn, 'pp/nodes')):
        for k, v in src.items():
            alls['%s %s' % (lab, k)] = v
    check('Ⓓᵃ ** EVERY ONE OF THE TWENTY RECORDS `rc = 0` **, so none of them is a partial write',
          len(alls) == 20 and all(v['rc'] == 0 for v in alls.values()),
          '%d wall record(s), %d non-zero rc' % (len(alls), sum(1 for v in alls.values()
                                                                if v['rc'])))
    pol_w = [v['wall_s'] for v in list(w_pol.values()) + list(w_poln.values())]
    pp_w = [v['wall_s'] for v in list(w_pp.values()) + list(w_ppn.values())]
    check('Ⓓᵇ ** THE POLARISATION LEG CAME IN INSIDE THE REGISTERED BAND **, `r8014`\'s own '
          '`1619`-`2234` s at the higher sum within a factor of `1.5`',
          pol_w and min(pol_w) >= 1619 / 1.5 and max(pol_w) <= 2234 * 1.5,
          '%d-%d s over %d point(s), three-wide and two-wide' % (min(pol_w), max(pol_w),
                                                                 len(pol_w)))
    check('Ⓓᶜ ** AND SO DID THE LENSING LEG **, `r8014`\'s own `2233`-`2462` s one-wide within the '
          'same factor',
          pp_w and min(pp_w) >= 2233 / 1.5 and max(pp_w) <= 2462 * 1.5,
          '%d-%d s over %d point(s), one-wide' % (min(pp_w), max(pp_w), len(pp_w)))

    # ── the same sixteen directions at the higher sum, read out of r8014's own records ──────
    old_pol = read_done(os.path.join(BANK, 'pol_grid_bvel1_nuhier_crdirs_S030_r8014'),
                        r'\w+_S030')
    old_pp = read_done(os.path.join(
        BANK, 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_crdirs_S030_r8014'), r'\w+_S030')
    rises = []
    for newd, oldd in ((w_pol, old_pol), (w_pp, old_pp)):
        for t in TAGS:
            a = newd['%s_S015' % t]['wall_s']
            b = oldd['%s_S030' % t]['wall_s']
            rises.append((a - b) / float(b))
    check('Ⓓᵈ ⚑ ** ALL SIXTEEN DIRECTIONS COST MORE AT THE LOWER SUM THAN THE SAME DIRECTION COST '
          'AT `0.30` **, which is the OPPOSITE of the direction `PREDICTION.md` `①` named in '
          'advance -- inside the factor-of-`1.5` band, so the item does not fail, but the stated '
          'reasoning does',
          len(rises) == 16 and min(rises) > 0.0,
          '16 of 16 slower, by %.2f to %.2f per cent' % (100 * min(rises), 100 * max(rises)))
    check('Ⓓᶠ ** AND THE TWO EXTREMES OF THAT RISE ARE WHERE THIS REVISION PRINTS THEM **, so the '
          'figures the INDEX row and the RESULT carry would fail here if either moved',
          abs(100 * min(rises) - 0.49) < 0.005 and abs(100 * max(rises) - 13.97) < 0.005,
          'cheapest rise %.2f per cent, dearest %.2f per cent'
          % (100 * min(rises), 100 * max(rises)))
    pp_dir_w = [v['wall_s'] for v in w_pp.values()]
    ppn_w = [v['wall_s'] for v in w_ppn.values()]
    check('Ⓓᵉ ** AND BOTH LENSING NODES COST MORE THAN THE CHEAPEST DIRECTION ON THEIR OWN LEG **, '
          'the upper of them the most expensive point of all twenty -- which is the one place in '
          'the twenty where cost tracks the sum rather than the solve',
          min(ppn_w) > min(pp_dir_w) and max(ppn_w) == max(pol_w + pp_w),
          'nodes at %s s against directions %d-%d s on the lensing leg'
          % ('/'.join(str(w_ppn[t]['wall_s']) for t in sorted(w_ppn)),
             min(pp_dir_w), max(pp_dir_w)))

    # ══ Ⓔ THE KNOB NO GENERATOR EVER TYPED ══════════════════════════════════════════════════
    print('\nⒺ  THE MATCHED SETTING, TYPED RATHER THAN DEFAULTED')
    check('Ⓔᵃ ** EVERY POLARISATION POINT RECORDS THE MATCHED `DNEFF` **',
          all(abs(float(v['cfg']['DNEFF']) - DNEFF) < 1e-15 for v in ALLPOL.values()),
          'the literal the order pins, on all ten')
    check('Ⓔᵇ ⚑ ** AND SO DOES EVERY LENSING POINT, WHICH NO LENSING BANK IN THE CORPUS COULD DO '
          'BEFORE THIS REVISION **', all('DNEFF' in v['switches']
                                         and abs(float(v['switches']['DNEFF']) - DNEFF) < 1e-15
                                         for v in ALLPP.values()),
          '`r8018` ⓪ found twelve lensing banks that state no N_eff at all')
    gsrc = io.open(os.path.join(R8022, 'gen_cr_s015_and_nodes.sh'), encoding='utf-8').read()
    check('Ⓔᶜ ** AND THE GENERATOR TYPES IT ON THE `ARM=cr` LINE OF BOTH LEGS **, which is the thing '
          '`r8018` found no generator in the corpus had ever done',
          gsrc.count('DNEFF="$DNEFF"') == 2 and 'ARM=cr' in gsrc)
    rsrc = io.open(os.path.join(R7846, 'phiphi_point.py'), encoding='utf-8').read()
    names = set()
    for n in ast.walk(ast.parse(rsrc)):
        if isinstance(n, ast.DictComp) and isinstance(n.key, ast.Name):
            for t in ast.walk(n):
                if isinstance(t, ast.Constant) and isinstance(t.value, str):
                    names.add(t.value)
    check('Ⓔᵈ ** THE LENSING RECORDER\'S OWN PARSE TREE NOW LISTS `DNEFF` **, read off the tree and '
          'not off its prose', 'DNEFF' in names, '%d name(s) in its recorded list' % len(names))

    # ══ Ⓕ THE TWO NODES ARE WHERE THE REPLY SAID ════════════════════════════════════════════
    print('\nⒻ  THE TWO FURTHER SUM NODES')
    for tag, want in NODES:
        check('Ⓕ ** the node `%s` is at the sum its tag claims, on both legs **' % tag,
              abs(float(poln[tag]['cfg']['MNU']) - want) < 1e-12
              and abs(float(ppn[tag]['mnu']) - want) < 1e-12,
              'MNU = %.6f on both legs' % float(poln[tag]['cfg']['MNU']))
    # ── the ladder is READ off the matched rung's own banks, never typed from memory ───────
    #: ⚠ REPAIRED AT `r8028`, AND THE DEFECT WAS THIS ARM'S FORM AND NOT ITS NUMBER.  `Ⓕᵃᵃ` says
    #:   what the rung carried BEFORE THIS REVISION -- a fact about a time -- but it was counting
    #:   whatever the bank holds WHEN IT RUNS, with only this revision's own two nodes taken out.
    #:   `r8028` then banked a node at `0.10` on the same rung and the count read six, so an arm
    #:   about `r8022` went red for something `r8022` neither did nor could have known about.
    #:   ⛔ Adding `0.10` to the exclusion list would be the same pin one revision later, and the
    #:     next node on this rung would redden it again.  The repair is to read the REVISION each
    #:     bank directory is stamped with and count only what existed at or before this one: the
    #:     arm then ranges over the state it is actually about, and every later node this line
    #:     adds leaves it alone.  *A defence against the bank changing has to enumerate the states
    #:     the bank may produce, and a stamp beats a list.*
    #:   ⌗ The unstamped `pol_grid_bvel1_nuhier` predates the stamping convention and is therefore
    #:     older than every stamped directory, so it counts in.
    THIS_REV = 8022
    rung = set()
    for d in sorted(glob.glob(os.path.join(BANK, 'pol_grid_bvel1_nuhier_*'))):
        _m = re.search(r'_r(\d{4})$', os.path.basename(d))
        if _m and int(_m.group(1)) > THIS_REV:
            continue
        #: ⌗ one stamped directory, `..._dirs_S030_r8008`, holds `lcdm` points ONLY, so its
        #:   `cr_*` glob is empty BY CONSTRUCTION and the runner-read sweep triages it.
        #:   That is judged here rather than left for the next reader: an empty glob there
        #:   contributes nothing to the rung and is not a missing read.
        for f in glob.glob(os.path.join(d, 'cr_*.npz')):
            if f.endswith('_tt.npz'):
                continue
            try:
                c = json.loads(str(np.load(f, allow_pickle=True)['config']))
            except Exception:
                continue
            if truthy(c.get('NUHIER')) and c.get('DNEFF') is not None:
                rung.add(round(float(c['MNU']), 9))
    before = sorted(w for w in rung if w not in [round(x, 9) for _, x in NODES])
    check('Ⓕᵃᵃ ** THE MATCHED RUNG THIS REVISION EXTENDED CARRIED EXACTLY FIVE SUM NODES BEFORE IT '
          '**, read off the banks and not off a memory of the ladder',
          len(before) == 5 and abs(before[0] - 0.06) < 1e-9 and abs(before[1] - 0.15) < 1e-9
          and abs(before[2] - 0.30) < 1e-9 and abs(before[3] - 0.45) < 1e-9
          and abs(before[4] - 0.60) < 1e-9,
          'the rung read %s, off the directories stamped r%d or earlier'
          % (', '.join('%.3f' % w for w in before), THIS_REV))
    inside = [w for w in before if 0.30 - 1e-9 <= w <= 0.60 + 1e-9]
    pre_gaps = [round(b - a, 9) for a, b in zip(inside, inside[1:])]
    check('Ⓕᵇᵇ ⚑ ** AND INSIDE `0.30`-`0.60` IT CARRIED TWO GAPS OF THE SAME WIDTH, SO THE ORDER\'s '
          '"THE widest gap" HAD NO REFERENT **, which is the tie this seat decided rather than '
          'routed',
          len(pre_gaps) == 2 and len(set(pre_gaps)) == 1 and abs(pre_gaps[0] - 0.15) < 1e-9,
          'two gaps of %.3f each, a tie and not a maximum' % pre_gaps[0])
    ladder = sorted(rung | set(round(w, 9) for _, w in NODES))
    ladder = [w for w in ladder if 0.30 - 1e-9 <= w <= 0.60 + 1e-9]
    gaps = [round(b - a, 9) for a, b in zip(ladder, ladder[1:])]
    check('Ⓕᶜ ** AND THE RANGE THE ORDER NAMED IS NOW UNIFORM **, which filling either gap twice '
          'could not have done', len(set(gaps)) == 1 and abs(gaps[0] - 0.075) < 1e-9,
          'the ladder 0.30 .. 0.60 now steps by %.3f at every rung' % gaps[0])
    check('Ⓕᵈ ** AND THE TWO SUMS ARE THE TWO MIDPOINTS TO THE LAST DIGIT THEIR TAGS PRINT **, on '
          'both legs, so the nodes named in the reply before solving are the nodes that were solved',
          abs(float(poln['S0375']['cfg']['MNU']) - 0.375) < 1e-9
          and abs(float(ppn['S0375']['mnu']) - 0.375) < 1e-9
          and abs(float(poln['S0525']['cfg']['MNU']) - 0.525) < 1e-9
          and abs(float(ppn['S0525']['mnu']) - 0.525) < 1e-9,
          'the lower node at %.3f and the upper at %.3f, polarisation and lensing alike'
          % (float(poln['S0375']['cfg']['MNU']), float(poln['S0525']['cfg']['MNU'])))

    # ══ Ⓗ THE INSTRUMENT CHANGE THAT MOVED THE BLOB IS A RECORD CHANGE ══════════════════════
    print('\nⒽ  WHY THE TWENTY ARE COMPARABLE WITH THE MATCHED FOURTEEN AT A DIFFERENT BLOB')
    isrc = io.open(os.path.join(BW, 'ACOUSTIC_two_arm.py'), encoding='utf-8').read()
    itree = ast.parse(isrc)
    snap_keys, snap_vals = [], []
    for n in ast.walk(itree):
        if isinstance(n, ast.Assign) and len(n.targets) == 1 \
                and isinstance(n.targets[0], ast.Name) \
                and n.targets[0].id == '_SWITCH_SNAPSHOT' and isinstance(n.value, ast.Dict):
            for k, v in zip(n.value.keys, n.value.values):
                if isinstance(k, ast.Constant):
                    snap_keys.append(k.value)
                    snap_vals.append(v)
    four = ('CRH0', 'CROM', 'WBH2', 'NS')
    check('Ⓗᵃ ** THE FOUR STEPPED PARAMETERS ENTER THE INSTRUMENT ONLY AS ENTRIES OF ITS SWITCH '
          'SNAPSHOT **, read off the instrument\'s own parse tree',
          all(k in snap_keys for k in four),
          '%d key(s) in the snapshot, the four among them' % len(snap_keys))
    vals_ok = True
    for k, v in zip(snap_keys, snap_vals):
        if k in four:
            vals_ok = vals_ok and isinstance(v, ast.Call) and isinstance(v.func, ast.Name) \
                and v.func.id == 'float' and len(v.args) == 1 and isinstance(v.args[0], ast.Name)
    check('Ⓗᵇ ** AND EACH OF THE FOUR IS A BARE READ OF A NAME THE SOLVER HAD ALREADY RESOLVED **, '
          'so the change records a value and computes none', vals_ok,
          'float(<name>) at all four sites, no arithmetic')

    # ══ Ⓘ NOTHING HERE READS A LIMIT ════════════════════════════════════════════════════════
    print('\nⒾ  WHAT THIS REVISION DOES NOT DO')
    body = ''
    for f in sorted(glob.glob(os.path.join(R8022, '*'))):
        if os.path.isfile(f) and f.endswith(('.py', '.sh')):
            body += io.open(f, encoding='utf-8').read()
    banned = [w for w in ('chi2', 'chisq', 'sigma_eV', 'profile_min', 'limit_of_record')
              if w in body]
    check('Ⓘᵃ ** NOTHING IN `r8022`\'s OWN DIRECTORY FORMS A χ², A PROFILE OR A LIMIT **, which is '
          'the order\'s "Read no limit" asserted rather than promised',
          not banned, 'scanned %d byte(s) of this revision\'s own code' % len(body))

    # ══ Ⓥ THE CONTROLS ══════════════════════════════════════════════════════════════════════
    print('\nⓋ  THE CONTROLS -- SO NONE OF THE ABOVE CAN PASS VACUOUSLY')
    old = os.path.join(BANK, 'pol_grid_bvel1_nuhier_crdirs_S030_r8014')
    o = np.load(os.path.join(old, 'cr_H0p_S030.npz'), allow_pickle=True)
    ocfg = json.loads(str(o['config']))
    check('Ⓥ① ** THE SAME DIRECTION AT THE OLDER SUM RECORDS NONE OF THE FOUR **, so `Ⓒᵇ` is '
          'measuring a change and not a property every bank has',
          not any(k in ocfg for k in four),
          'the r8014 point carries %d config key(s) and none of the four' % len(ocfg))
    check('Ⓥ② ** AND IT IS A DIFFERENT SUM, SO THE TWO GRIDS ARE NOT THE SAME POINTS **',
          abs(float(ocfg['MNU']) - float(pol['H0p']['cfg']['MNU'])) > 0.1,
          'the older grid at MNU = %.2f against this one at %.2f'
          % (float(ocfg['MNU']), float(pol['H0p']['cfg']['MNU'])))
    check('Ⓥ③ ** THE SPECTRA ARE NOT COPIES: the same direction at the two sums differs **',
          float(np.max(np.abs(np.asarray(o['Dl'], float)
                              - np.asarray(np.load(os.path.join(POL_D, 'cr_H0p_S015.npz'),
                                                   allow_pickle=True)['Dl'], float)))) > 0.0,
          'a non-zero maximum difference in D_l between the two sums')
    check('Ⓥ④ ** AND A LENSING BANK WRITTEN BEFORE THIS REVISION STATES NO `DNEFF` **, so `Ⓔᵇ` is '
          'measuring the recorder change',
          'DNEFF' not in json.load(io.open(os.path.join(
              BANK, 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_crdirs_S030_r8014',
              'cr_H0p_S030.json'), encoding='utf-8'))['switches'])

    print('\n%s' % ('=' * 99))
    print('  %d arm(s) ran, %d failed' % (len(RAN), len(FAILS)))
    if FAILS:
        print('  ⛔ FAILED:')
        for f in FAILS:
            print('     - %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
