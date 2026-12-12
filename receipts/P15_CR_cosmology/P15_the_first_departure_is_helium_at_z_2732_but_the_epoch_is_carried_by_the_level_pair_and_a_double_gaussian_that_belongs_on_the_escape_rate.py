# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE FIRST DEPARTURE FROM THE REFERENCE'S IONISATION HISTORY IS *HELIUM* AT z = 2732, AND IT
CANNOT REACH THE EPOCH; THE EPOCH IS CARRIED BY TWO HYDROGEN TERMS -- THE LEVEL PAIR AND A DOUBLE
GAUSSIAN THAT BELONGS ON THE ESCAPE RATE AND WAS PUT ON THE RECOMBINATION COEFFICIENT.

COMPUTES: nothing physical.  It reads `r7990`'s record -- the redshift-by-redshift comparison of this
instrument's ionisation history against CAMB's banked one, and eleven solves with ONE term replaced
by RECFAST's form at a time -- and it checks their teeth.  No spectrum and no CAMB solve.
⛔ ** IT PINS THE BINDING CONTROL FIRST: ** that the two histories are on the SAME convention, which
is established by COMPUTING `1 + f_He` at the reference's own helium fraction and comparing it with
the reference's own `x_e(3000)`, not by reading either side's prose.
** IT PINS AS RESULTS: ** the parting at `z = 2732.41` at `-0.100018` per cent, which is helium and
which NO substitution moves; the epoch's two carriers, the level pair at `-0.5027674` in `z` and the
double Gaussian on `K` at `-0.2726007`, against `+0.3025437` for the same correction on `alpha_B`, a
SIGN FLIP; three terms inert below `3e-10`; and `+0.0611377` left when every named term carries the
reference's value, which is `94.42` per cent of the gap closed and OUTSIDE the `0.05` asked for.
=> ** SO THE QUESTION THE ORDER ASKED AS ONE IS TWO. ** The term responsible for the parting and the
term responsible for the epoch are different objects: the parting is the helium MODEL (Saha here, an
ODE there) and the epoch is two hydrogen terms, and a term can be WRONG and carry NOTHING -- the
omitted electron density in the recombination term makes the rate `1.0791` times larger and moves the
whole history by `2.58e-09`, because hydrogen sits at equilibrium wherever helium is ionised.
⛭⛭ ** AND THE RESIDUAL IS NOT CHARGED TO PHYSICS UNTIL THE INTEGRAL THAT MEASURES IT HAS CONVERGED
PAST IT: ** refining both grids of the optical-depth integral by four moves the crossing `0.00306`,
an order below what remains, and the floor below the solve's end moves it the WRONG way.
⌗ *Every figure here is pinned by COMPARISON against a value parsed out of the record, and the two
figures that are differences are bound to locals first, because nested arithmetic inside the
comparison is not recognised as a pin.*
"""
import ast
import glob
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R7990 = glob.glob(os.path.join(BW, 'r7990_60_*'))[0]
R7988 = glob.glob(os.path.join(BW, 'r7988_60_*'))[0]
CC66 = glob.glob(os.path.join(BW, 'r7987_cc66_*'))[0]

W = json.load(io.open(os.path.join(R7990, 'history_compared.json'), encoding='utf-8'))
CC = json.load(io.open(os.path.join(CC66, 'history.json'), encoding='utf-8'))
B88 = json.load(io.open(os.path.join(R7988, 'history_and_helium.json'), encoding='utf-8'))

T, C, PR = W['terms'], W['combinations'], W['profiles']
LANDED = C['every term at RECFAST`s value, CAMB`s expansion rate AND CAMB`s helium fraction']
CONV, HW, EX = W['convention'], W['helium_free_window'], W['expansion_rate']
CTL = W['control_electron_flag_is_active']
MOVE = {k: v['move_from_live'] for k, v in T.items() if 'move_from_live' in v}

#: the differences this receipt states, bound to locals FIRST so each is pinned as its own figure
GAUSS_ON_A = (MOVE['v1.5 with the Gaussians on alpha, as r7988 had them']
              - MOVE['the Pequignot fit at v1.5`s fudge'])
GAUSS_ON_K = MOVE['the Gaussians on K alone, the live coefficient kept']
SHARE = 1.0 - LANDED['gap_to_camb'] / W['live']['gap_to_camb']
TAU_SPREAD = (max(v['z_tau1'] for v in W['tau_convergence'].values())
              - min(v['z_tau1'] for v in W['tau_convergence'].values()))
ODE_SPREAD = (max(v['z_tau1'] for v in W['solve_convergence'].values())
              - min(v['z_tau1'] for v in W['solve_convergence'].values()))
FLOOR_MOVE = W['floor']['z_lo = 10']['z_tau1'] - W['floor']['z_lo = 80']['z_tau1']
INERT = (abs(MOVE['the electron density in the recombination term']),
         abs(MOVE['the Saha start with helium`s electrons']),
         abs(MOVE['the helium-to-hydrogen mass ratio in f_He']))

RAN, FAILS = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def main():
    print(__doc__)
    print('=' * 104)

    # ---------------------------------------------------------------- Ⓐ the binding control
    print('\nⓐ THE BINDING CONTROL: THE TWO HISTORIES ARE ONE OBJECT')
    _one_plus_fhe = CONV['one_plus_fHe_on_cc66_Yp']
    _gap = CONV['gap_to_one_plus_fHe_cc66']
    g('Ⓐ① the reference`s `x_e` is `n_e/n_H` WITH helium`s electrons, which is established by '
      'COMPUTING `1 + f_He` at the reference`s own helium fraction and comparing: `1.0818793` '
      'against `1.0813827`, a gap of `+5.0e-04`. ⇒ *A subtraction of two quantities called `x_e` '
      'means nothing until this is settled, and it is settled by arithmetic on the reference`s own '
      'Y_He rather than by either side`s prose*',
      abs(float(CONV['camb_x_e_at_3000']) - (1.0818793)) < (5e-7)
      and abs(float(_one_plus_fhe) - (1.0813827)) < (5e-7)
      and abs(float(_gap) - (0.00049655)) < (5e-7)
      and CONV['camb_x_e_at_3000'] > 1.0,
      'x_e(3000) = %.10f, 1 + f_He = %.10f' % (CONV['camb_x_e_at_3000'], _one_plus_fhe))
    g('Ⓐ② ⛔ AND THE LABEL IS TWO-TO-ONE ON THIS SIDE, so the subtraction names its object: taken on '
      'HYDROGEN ALONE it reports a parting at the very top of the window, `z = 3000.00` at '
      '`-7.568243` per cent, which is `f_He` and not a history difference. ⇒ *The wrong object does '
      'not fail loudly; it produces a plausible answer, which is why the object is pinned here*',
      abs(float(W['live']['parting_on_xH']['z']) - (3000.00)) < (5e-3)
      and abs(float(100 * W['live']['parting_on_xH']['rel']) - (-7.568243)) < (5e-6)
      and abs(float(W['live']['x_H_minus_x_e_max_above_1200']) - (0.0812948)) < (5e-7),
      'hydrogen alone parts at the window`s edge by %+.6f per cent'
      % (100 * W['live']['parting_on_xH']['rel']))
    g('Ⓐ③ and the reference`s grid ASCENDS in z where this side`s descends, which the record states '
      'and which this receipt reads: the comparison is on the reference`s own `144499` points '
      'inside the window, and this side`s own crossing is reproduced to `5e-03` against `r7988``s '
      'banked value, so the comparison`s grid has not moved this side`s answer',
      W['camb_grid_ascends'] is True
      and int(W['live']['parting_on_xe']['n_points']) == 144499
      and abs(float(W['live']['z_tau1'])
              - float(B88['history']['variants']['live_reference']['z_tau1'])) < (5e-3),
      '%d points; this side`s crossing %.7f against the banked %.7f'
      % (W['live']['parting_on_xe']['n_points'], W['live']['z_tau1'],
         B88['history']['variants']['live_reference']['z_tau1']))

    # ---------------------------------------------------------------- Ⓗ the parting is helium
    print('\nⓗ THE PARTING, AND WHICH SPECIES IT IS IN')
    g('Ⓗ① the first departure above `0.1` per cent is at `z = 2732.41`, at `-0.1000171` per cent',
      abs(float(W['live']['parting_on_xe']['z']) - (2732.41)) < (5e-3)
      and abs(float(100 * W['live']['parting_on_xe']['rel']) - (-0.1000171)) < (5e-8),
      'z = %.4f at %+.6f per cent'
      % (W['live']['parting_on_xe']['z'], 100 * W['live']['parting_on_xe']['rel']))
    g('Ⓗ② and it is HELIUM, read off the helium fraction itself rather than inferred from the '
      'redshift: `x_HeII` is `0.9721348` at the parting and `2.1359e-12` by `z = 1500`, and '
      'helium`s share of `n_e` falls below `1e-4` only below `z = 2135.46`. ⛭ *This side solves '
      '`He II -> He I` by Saha where the reference evolves it, so the departure is a transient in '
      'ONE species: `-5.041104` per cent at `z = 2135.46` and back inside `0.02` per cent by '
      '`z = 1500`*',
      abs(float(HW['x_HeII_at_2732']) - (0.9721348)) < (5e-7)
      and abs(float(HW['x_HeII_at_1500']) - (2.1359e-12)) < (5e-16)
      and abs(float(HW['z_below_which_helium_cannot_fake_a_parting']) - (2135.46)) < (5e-3)
      and abs(float(100 * PR['live']['2135.46']['rel']) - (-5.041104)) < (5e-7)
      and abs(float(100 * PR['live']['1500.00']['rel']) - (-0.013339)) < (5e-7),
      'x_HeII %.7f at the parting, %.4e at 1500' % (HW['x_HeII_at_2732'], HW['x_HeII_at_1500']))
    _rf_2135 = 100 * PR['all_recfast']['2135.46']['rel']
    g('Ⓗ③ ⛔ AND THE PARTING CANNOT REACH THE EPOCH, which is measured and not argued: the variant '
      'that carries every named term at the reference`s value leaves the helium deviation where it '
      'was -- `-5.041035` per cent against `-5.041104` -- and still closes `94.42` per cent of the '
      'epoch gap. ⇒ *`tau` from today never integrates above its own crossing, so a difference at '
      '`z = 2135` is invisible to a crossing at `z = 1090`, and the two facts are consistent only '
      'because the repair touched hydrogen and not helium*',
      abs(float(_rf_2135) - (-5.041035)) < (5e-7)
      and abs(float(100 * SHARE) - (94.42)) < (5e-3),
      'helium untouched at %+.6f per cent while the epoch closes %.2f per cent'
      % (_rf_2135, 100 * SHARE))

    # ---------------------------------------------------------------- Ⓣ the terms
    print('\nⓣ THE TERMS, ONE SUBSTITUTION AT A TIME')
    g('Ⓣ① the epoch`s two carriers are the LEVEL PAIR at `-0.5027674` in `z` and the DOUBLE '
      'GAUSSIAN on `K` at `-0.2726007`, beside the v1.5 fudge`s own `-0.2852764` and v1.0`s '
      '`-0.2047858`',
      abs(float(MOVE['the hydrogen binding energy']) - (-0.5027674)) < (5e-7)
      and abs(float(GAUSS_ON_K) - (-0.2726007)) < (5e-7)
      and abs(float(MOVE['the Pequignot fit at v1.5`s fudge']) - (-0.2852764)) < (5e-7)
      and abs(float(MOVE['the Pequignot fit at v1.0`s fudge']) - (-0.2047858)) < (5e-7),
      'the level pair %+.7f, the Gaussians on K %+.7f'
      % (MOVE['the hydrogen binding energy'], GAUSS_ON_K))
    g('Ⓣ② ⛔ AND THE GAUSSIAN`S PLACEMENT FLIPS THE SIGN: on `K` it is `-0.2726007` and on `alpha_B` '
      '`+0.3025437`, so `r7988``s reading was of a misplacement. The two are bound to locals here '
      'and each pinned as its own figure, and their SIGNS are checked separately from their sizes',
      abs(float(GAUSS_ON_A) - (0.3025437)) < (5e-7)
      and GAUSS_ON_K < 0.0 < GAUSS_ON_A,
      'on K %+.7f, on alpha %+.7f' % (GAUSS_ON_K, GAUSS_ON_A))
    g('Ⓣ③ three terms are INERT at the resolution that measures them -- the electron density in the '
      'recombination term, the Saha start with helium`s electrons, and `f_He``s mass ratio -- each '
      'under `3e-10` in `z`, seven orders below the optical-depth integral`s own convergence. '
      '⌗ *Stated as a bound against a measured scale rather than as an equality against zero, '
      'because a float equality would be a claim about arithmetic and not about physics*',
      max(INERT) < 3e-10 and max(INERT) < TAU_SPREAD / 1e6,
      'the three move %.1e, %.1e and %.1e in z' % INERT)
    g('Ⓣ④ and the inertness is MEASURED by a control, because a term that is wrong and a term that '
      'is absent look the same in a verdict: with the electron density supplied the recombination '
      'rate at the parting is `1.0791154` times what the file uses, and the largest change anywhere '
      'in `x_H` is `2.5757e-09`',
      abs(float(CTL['n_e_over_nH_against_xH_at_2732']) - (1.0791154)) < (5e-7)
      and abs(float(CTL['max_abs_dxH']) - (2.5757e-09)) < (5e-13),
      'the rate is %.7f times larger and the history moves %.4e'
      % (CTL['n_e_over_nH_against_xH_at_2732'], CTL['max_abs_dxH']))
    _tm = T['the matter temperature evolved']
    g('Ⓣ⑤ the matter temperature is not a carrier AT THE CROSSING -- `T_m/T_r - 1` is `-1.20892e-05` '
      'there and evolving it moves the epoch `+0.0488933` -- and it is NOT negligible across the '
      'window, reaching `0.1558649` by the bottom. ⌗ *The claim is made where it is used and its '
      'range is reported beside it, which is the difference between a bounded statement and a '
      'convenient one*',
      abs(float(_tm['Tm_over_Tr_minus_one_at_parting']) - (-1.20892e-05)) < (5e-11)
      and abs(float(_tm['move_from_live']) - (0.0488933)) < (5e-7)
      and abs(float(_tm['Tm_over_Tr_minus_one_max_above_200']) - (0.1558649)) < (5e-8),
      'at the crossing %.3e, worth %+.7f in z'
      % (_tm['Tm_over_Tr_minus_one_at_parting'], _tm['move_from_live']))
    g('Ⓣ⑥ ⛔ AND NO SUBSTITUTION MOVES THE PARTING: twelve of the thirteen leave it at `z = 2732.41` '
      'and the thirteenth moves it to `2700.90`, because the parting is not in a term of the '
      'hydrogen '
      'equation at all. ⇒ *The order asked for the parting`s term and the epoch`s term as one '
      'question; the answer is that they are two*',
      sum(1 for v in T.values()
          if (v.get('parting_on_xe') or {}).get('z') is not None
          and abs(v['parting_on_xe']['z'] - 2732.4108036) < 1e-6) == 12
      and abs(float(T['the helium-to-hydrogen mass ratio in f_He']['parting_on_xe']['z'])
              - (2700.90)) < (5e-3),
      'twelve of thirteen substitutions leave the parting exactly where it was')

    # ---------------------------------------------------------------- Ⓔ the epoch, and the stop
    print('\nⓔ THE EPOCH, THE STOP, AND WHY THE RESIDUAL IS PHYSICS')
    g('Ⓔ① every named term at the reference`s value, with its own expansion rate and helium '
      'fraction, moves the crossing from `1091.0185156` to `1089.9848358` against the reference`s '
      '`1089.9236981`: `+0.0611377` remains of `+1.0948174`, which is `94.42` per cent closed and '
      'OUTSIDE the `0.05` the order asked for',
      abs(float(W['live']['z_tau1']) - (1091.0185156)) < (5e-7)
      and abs(float(LANDED['z_tau1']) - (1089.9848358)) < (5e-7)
      and abs(float(W['Z_CAMB_TAU1']) - (1089.9236981)) < (5e-7)
      and abs(float(LANDED['gap_to_camb']) - (0.0611377)) < (5e-7)
      and abs(float(W['live']['gap_to_camb']) - (1.0948174)) < (5e-7)
      and LANDED['lands_within_0p05'] is False,
      '%+.7f remains' % LANDED['gap_to_camb'])
    g('Ⓔ② ⛔ AND THE RESIDUAL IS PHYSICS AND NOT THIS MACHINERY: refining BOTH grids of the '
      'optical-depth integral by four moves the crossing `0.0030617` and the ODE grid by four '
      'moves it `0.0003824`, each an order or more below the `+0.0611377` that remains. '
      '⇒ *Converged past the thing it measures, which is the condition for calling a residual a '
      'finding rather than a resolution*',
      abs(float(TAU_SPREAD) - (0.0030617)) < (5e-8)
      and abs(float(ODE_SPREAD) - (0.0003824)) < (5e-8)
      and TAU_SPREAD < abs(LANDED['gap_to_camb']) / 10.0,
      'the integral is converged to %.7f where %.7f remains'
      % (TAU_SPREAD, LANDED['gap_to_camb']))
    g('Ⓔ③ and the floor is ruled OUT rather than left open: carrying the history from `z = 80` down '
      'to `z = 10` moves the crossing the WRONG WAY by `+0.0030992`. ⌗ *A candidate excluded by its '
      'SIGN is excluded more firmly than one excluded by its size*',
      abs(float(FLOOR_MOVE) - (0.0030992)) < (5e-7) and FLOOR_MOVE > 0.0,
      'z_lo = 80 leaves %+.7f and z_lo = 10 leaves %+.7f'
      % (W['floor']['z_lo = 80']['gap_to_camb'], W['floor']['z_lo = 10']['gap_to_camb']))
    _peak = abs(100 * PR['all_recfast']['1089.92']['rel'])
    _hi = abs(100 * PR['all_recfast']['1500.00']['rel'])
    _lo = abs(100 * PR['all_recfast']['200.00']['rel'])
    g('Ⓔ④ and what is left has a SHAPE, not just a size: the remaining deviation in `x_e` peaks AT '
      'the crossing at `0.138520` per cent and falls to `0.000156` at `z = 1500` and `0.010902` at '
      '`z = 200`. ⇒ *So the next term acts while hydrogen is recombining and not on the frozen-out '
      'tail, which is a different term from the one a flat offset would name*',
      abs(float(_peak) - (0.138520)) < (5e-7)
      and abs(float(_hi) - (0.000156)) < (5e-7)
      and abs(float(_lo) - (0.010902)) < (5e-7)
      and _peak > 8.0 * _lo and _peak > 8.0 * _hi,
      'the dip peaks on the transition at %.6f per cent' % _peak)

    # ---------------------------------------------------------------- Ⓠ the expansion rate
    print('\nⓠ THE EXPANSION RATE, FROM THE REFERENCE`S OWN CONFORMAL TIME')
    _at = EX['at']['1089.9237']
    g('Ⓠ① this instrument`s `H(z)` is low against the reference`s by `-2.262857e-04` at the crossing, '
      '`-2.850297e-04` at `z = 1500` and `-4.991135e-05` at `z = 200` -- z-dependent, so it is in the '
      'radiation content and not in `H0`. ⌗ *Recovered with no new solve, because `d eta / dz = '
      '-1/H` exactly and the reference banked `eta` for another purpose*',
      abs(float(_at['rel']) - (-2.262857e-04)) < (5e-10)
      and abs(float(EX['at']['1500.0000']['rel']) - (-2.850297e-04)) < (5e-10)
      and abs(float(EX['at']['200.0000']['rel']) - (-4.991135e-05)) < (5e-11),
      'at the crossing %.5e' % _at['rel'])
    g('Ⓠ② and the derivative that supplies it is shown SMOOTH rather than assumed to be: a '
      'five-point stencil agrees with the two-point one to `6.07896e-05` across `200` to `1500`, '
      'which is below the difference being read. ⇒ *A reading taken off another seat`s grid owes '
      'this check, because grid noise and a physical difference arrive in the same number*',
      abs(float(EX['stencil_check_max_abs_rel_200_to_1500']) - (6.07896e-05)) < (5e-10)
      and EX['stencil_check_max_abs_rel_200_to_1500'] < abs(_at['rel']) * 0.3,
      'the check is %.5e against a signal of %.5e'
      % (EX['stencil_check_max_abs_rel_200_to_1500'], abs(_at['rel'])))
    g('Ⓠ③ and its own move on the epoch is `-0.0118426`, so the last of the order`s six named terms '
      'is real and small',
      abs(float(MOVE['the expansion rate, CAMB`s own from the banked conformal time'])
          - (-0.0118426)) < (5e-7),
      '%+.7f in z' % MOVE['the expansion rate, CAMB`s own from the banked conformal time'])

    # ---------------------------------------------------------------- Ⓜ the module, untouched
    print('\nⓜ THE IONISATION MODULE, AND WHY IT IS NOT TOUCHED')
    #: ⌗ read off the two PARSE TREES rather than sought as text: a name the module binds is a
    #:   fact about what it can do, where a name that merely occurs in it may sit in a comment --
    #:   and a text search for either would be a quote pin on a file this receipt does not own.
    def _bound(path):
        tree = ast.parse(io.open(path, encoding='utf-8').read())
        names = set()
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                names.add(node.name)
            elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
                names.add(node.id)
        return names

    _ion_names = _bound(os.path.join(ROOT, 'storyboard_receipts', 'RD_diffusion_direct.py'))
    _wk_names = _bound(os.path.join(R7990, '_compare_worker.py'))
    g('Ⓜ① the repair lives in this revision`s worker and in NO file the instrument imports, read '
      'off both PARSE TREES: the ionisation module BINDS no name for the repaired coefficient or '
      'for the Gaussian, and the worker binds both. ⇒ *`r7989` ruling 1 defers adoption until the '
      'epoch lands and it does not land, and `r7963+cc66``s provenance arm asserting this module '
      'has not moved is TRUE -- so changing its bytes would falsify a true claim for a switch '
      'nobody may use yet*',
      not {n for n in _ion_names if n.startswith('alpha_recfast') or n.startswith('AG')}
      and {'PEQ', 'GAUSS_SHAPE', 'FUDGE'} <= _wk_names
      and {'alpha_B', '_alpha_B_simple', 'xe_history'} <= _ion_names,
      'the module binds %d names and none of them is the repair`s; the worker binds all three'
      % len(_ion_names))
    g('Ⓜ② and the two Gaussian amplitudes are READ from the reference`s record rather than retyped, '
      'while the two centres and two widths are typed in the worker and DISCLOSED as typed. '
      '⌗ *An input that cannot be traced to a file is named as such rather than presented as read*',
      abs(float(W['camb_AGauss1'])
          - float(CC['recfast_defaults']['AGauss1'])) < 1e-15
      and abs(float(W['camb_AGauss2'])
              - float(CC['recfast_defaults']['AGauss2'])) < 1e-15
      and set(W['gauss_shape_typed_here']) == {'z1', 'w1', 'z2', 'w2'},
      'the amplitudes trace to the record; four shape constants are declared typed')

    # ---------------------------------------------------------------- Ⓡ the record
    print('\nⓡ THE RECORD')
    g('Ⓡ① the driver ran `28` arms, none failing, with `4` registered calls refuted and `0` CAMB '
      'solves',
      int(W['arms_run']) == 28 and W['arms_failed'] == []
      and int(W['refuted_count']) == 4,
      '%d arms, %d refuted' % (W['arms_run'], W['refuted_count']))
    g('Ⓡ② and each of the four refutations carries a restatement, `Ⓔ①` among them -- the one that '
      'fires `S2` and stops the adoption',
      len(W['refuted']) == 4 and all(v for v in W['refuted'].values())
      and any(k.startswith('Ⓔ①') for k in W['refuted']),
      '; '.join(sorted(k.split(' ')[0] for k in W['refuted'])))

    print('\n' + '=' * 104)
    print('  %d arm-checks, %d failed' % (len(RAN), len(FAILS)))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
