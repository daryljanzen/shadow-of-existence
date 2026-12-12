# -*- coding: utf-8 -*-
"""r7990+60 — ① THE x_e(z) COMPARISON AGAINST CAMB's, THE TERM THAT PARTS, AND THE DOUBLE GAUSSIAN
PUT ON THE ESCAPE RATE WHERE IT BELONGS.  RULING 2's LINE LANDS; THE EPOCH DOES NOT.

**COMPUTES: nothing physical.**  Every variant history is solved in `_compare_worker.py` from the
ionisation module's OWN Peebles right-hand side with ONE term replaced by RECFAST's form at a time,
and the module's own live history is reproduced first so each variant is read against what the
instrument runs.  ⛔ **The ionisation module is NOT edited** — see `Ⓚ②ᵃ`.

**WHAT ① FOUND, IN ONE SENTENCE.**  The first departure above `0.1 %` is at `z = 2732.41` and it is
**HELIUM** — this side solves `He II -> He I` by Saha where the reference evolves it, so this side's
helium is gone far too early (`-5.04 %` in `x_e` at `z = 2135`) — but that departure **cannot reach
the epoch**, because `tau` from today never integrates above its own crossing; the epoch's carriers
are two HYDROGEN terms, the **level pair** (the file uses the Rydberg where RECFAST carries the
measured ionisation and Lyman-alpha levels, `-0.5028` in z) and the **double Gaussian**, which
belongs on `K = lam_a^3/(8 pi H)` and which `r7988` had on `alpha_B` (`-0.2726` against `+0.0173`,
a sign flip).  Every named term at RECFAST's value, with CAMB's own expansion rate and helium
fraction, closes `94.42 %` of the gap and lands at `+0.0611` — **outside `0.05`, so `S2` fires: no
epoch is adopted and the residual is reported with its size.**

    NODE=60 python3 <this file>
"""
import io
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
MODEL = os.path.join(BW, 'ACOUSTIC_two_arm.py')
IONMOD = os.path.join(ROOT, 'storyboard_receipts', 'RD_diffusion_direct.py')
import glob                                                                # noqa: E402
CC66 = glob.glob(os.path.join(BW, 'r7987_cc66_*'))[0]
R7988 = glob.glob(os.path.join(BW, 'r7988_60_*'))[0]

RAN, FAILS, REFUTED = [], [], {}


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def r(name, held, restated_by, got=None):
    if held:
        return g(name, True, got)
    print('  [REFUTED] %s   -> restated by %s%s'
          % (name, restated_by, ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    REFUTED[name] = restated_by
    return False


PT = json.load(io.open(os.path.join(CC66, 'history.json'), encoding='utf-8'))['point']


def worker():
    env = dict(os.environ)
    env.update(ARM='lcdm', NOPROJ='1', NK='1', BVEL='1', NUFD='1', HIER='1',
               OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1',
               LH0=repr(float(PT['H0'])), LOM=repr(float(PT['Om'])),
               WBH2=repr(float(PT['ombh2'])), NS=repr(float(PT['ns'])),
               MNU=repr(float(PT['Sigma'])))
    for k in ('YHE', 'DNEFF'):
        env.pop(k, None)
    p = subprocess.run([sys.executable, os.path.join(HERE, '_compare_worker.py')],
                       cwd=BW, env=env, capture_output=True, text=True, timeout=7200)
    if p.returncode != 0:
        raise RuntimeError('compare worker: %s' % p.stderr[-2000:])
    return json.loads([ln for ln in p.stdout.splitlines() if ln.startswith('@@')][-1][2:])


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    W = worker()
    out = dict(W)
    T, C = W['terms'], W['combinations']
    LANDED = C['every term at RECFAST`s value, CAMB`s expansion rate AND CAMB`s helium fraction']
    CONV = W['convention']

    # ============================================================ Ⓞ the comparison's definition
    print('\nⓞ THE COMPARISON`S OWN DEFINITION, BEFORE ANY SUBTRACTION')
    g('Ⓞ⓿ the two `x_e` are on the SAME convention, `n_e/n_H` with helium`s electrons included, so '
      'the subtraction is like for like — tested by COMPUTING `1 + f_He` at the reference`s own '
      'Y_He and comparing it with its `x_e(3000)`, rather than by reading either side`s prose. '
      '⌗ *The small excess is the reference`s remaining He III at the top of its own grid, which is '
      'a fact about where its solve starts and not about the normalisation*',
      abs(CONV['gap_to_one_plus_fHe_cc66']) < 1e-3
      and CONV['camb_x_e_at_3000'] > 1.0
      and W['camb_grid_ascends'],
      'the reference reads %.10f where 1 + f_He is %.10f, a gap of %+.3e'
      % (CONV['camb_x_e_at_3000'], CONV['one_plus_fHe_on_cc66_Yp'],
         CONV['gap_to_one_plus_fHe_cc66']))
    g('Ⓞ① ⛔ AND THE LABEL `x_e` IS TWO-TO-ONE ON THIS SIDE, which is why the subtraction names its '
      'object: `xe_history` returns HYDROGEN ALONE and `xe_total` adds helium. The distinction is '
      'not idle — it is worth up to %.4f in `x_e` above z = 1200, and the subtraction taken on the '
      'wrong object "finds" a parting at the TOP of the window that is pure convention'
      % W['live']['x_H_minus_x_e_max_above_1200'],
      W['live']['x_H_minus_x_e_max_above_1200'] > 1e-6
      and W['live']['parting_on_xH']['z'] is not None
      and abs(W['live']['parting_on_xH']['z'] - 3000.0) < 1e-6
      and abs(W['live']['parting_on_xH']['rel']) > 0.05,
      'on hydrogen alone the "parting" is z = %.2f at %+.4f per cent, which is f_He and not a '
      'history difference' % (W['live']['parting_on_xH']['z'],
                              100 * W['live']['parting_on_xH']['rel']))
    _bank = json.load(io.open(os.path.join(R7988, 'history_and_helium.json'),
                              encoding='utf-8'))
    _b_tau1 = float(_bank['history']['variants']['live_reference']['z_tau1'])
    g('Ⓞ② both sides are read on ONE grid — the reference`s %d points, which ASCEND in z where this '
      'side`s descend — and the machinery reproduces `r7988``s banked crossing exactly, so the '
      'comparison`s grid has not moved this side`s own answer. ⌗ *The ordering is not cosmetic: '
      '`np.interp` returns an edge value without complaint when its abscissae descend, and a first '
      'reading of the profile here did exactly that and reported one constant for the reference at '
      'every redshift*' % W['live']['parting_on_xe']['n_points'],
      abs(W['live']['z_tau1'] - _b_tau1) < 5e-3 and W['camb_grid_ascends'],
      'here %.7f against r7988`s banked %.7f, a difference of %.1e'
      % (W['live']['z_tau1'], _b_tau1, abs(W['live']['z_tau1'] - _b_tau1)))

    # ============================================================ Ⓧ where they part
    print('\nⓧ WHERE THE HISTORIES PART, AND WHAT CARRIES THE EPOCH')
    _P = W['live']['parting_on_xe']
    _HW = W['helium_free_window']
    g('Ⓧ⓿ ⛭⛭ THE FIRST DEPARTURE ABOVE 0.1 PER CENT IS AT z = %.2f, and it is HELIUM: this side '
      'solves He II -> He I by SAHA where the reference evolves it, so this side`s helium is gone '
      'far too early. ⇒ *The departure deepens to %+.4f per cent at z = %.2f and is back inside '
      '0.02 per cent by z = 1500, where both sides` helium is neutral — a transient in one species '
      'and not a drift in the other*'
      % (_P['z'], 100 * W['profiles']['live']['2135.46']['rel'], 2135.46),
      _P['z'] is not None and 2500.0 < _P['z'] < 3000.0
      and abs(W['profiles']['live']['1500.00']['rel']) < 2e-4
      and _HW['x_HeII_at_2732'] > 0.9 and _HW['x_HeII_at_1500'] < 1e-9,
      'x_HeII is %.4f at 2732 and %.3e at 1500; helium`s share of n_e falls below 1e-4 only below '
      'z = %.2f' % (_HW['x_HeII_at_2732'], _HW['x_HeII_at_1500'],
                    _HW['z_below_which_helium_cannot_fake_a_parting']))
    r('Ⓧ① the first redshift at which the two `x_e` differ by more than 0.1 per cent lies ABOVE '
      'z = 1500, because the recombination term is written `alpha n_H x_H^2` where the reference '
      'uses `alpha n_H x_e x_H`',
      False,
      'Ⓧ①ᵃ — THE LOCATION HELD and the MECHANISM did not. The term is real and it is INERT: '
      'supplying it moves `tau = 1` by EXACTLY nothing and the whole history by at most %.2e in '
      'x_H, because wherever helium is ionised hydrogen sits at Saha equilibrium and the rate does '
      'not set the abundance. ⌗ *The control is what makes that a measurement rather than a guess: '
      'the recombination rate is %.4f times larger with the term in*'
      % (W['control_electron_flag_is_active']['max_abs_dxH'],
         W['control_electron_flag_is_active']['n_e_over_nH_against_xH_at_2732']),
      'parting at z = %.2f (above 1500, as registered); the term`s own move is %+.7f'
      % (_P['z'], T['the electron density in the recombination term']['move_from_live']))
    g('Ⓧ①ᵃ and the inertness is MEASURED, not argued: with the electron density supplied the '
      'recombination rate at z = 2732 is %.4f times what the file uses, and the largest change '
      'anywhere in x_H is %.2e. ⇒ *So a term can be WRONG and carry nothing, and the only way to '
      'know which is to put it in*'
      % (W['control_electron_flag_is_active']['n_e_over_nH_against_xH_at_2732'],
         W['control_electron_flag_is_active']['max_abs_dxH']),
      W['control_electron_flag_is_active']['n_e_over_nH_against_xH_at_2732'] > 1.05
      and W['control_electron_flag_is_active']['max_abs_dxH'] < 1e-7
      and abs(T['the electron density in the recombination term']['move_from_live']) < 1e-9,
      'the flag is active and its move is %.2e in z, seven orders under the optical-depth '
      'integral`s own convergence'
      % abs(T['the electron density in the recombination term']['move_from_live']))
    _moves = {k: v['move_from_live'] for k, v in T.items() if 'move_from_live' in v}
    _partings = {k: (v['parting_on_xe'] or {}).get('z') for k, v in T.items()
                 if 'parting_on_xe' in v}
    r('Ⓧ② the term responsible for the parting is identified by substitution, one term at a time, '
      'over the order`s six plus the seventh the source shows',
      False,
      'Ⓧ②ᵃ — NO substitution moves the parting redshift at all, because the parting is not in a '
      'term of the HYDROGEN equation: it is the helium MODEL. What substitution does localise is '
      'the EPOCH, and there the answer is sharp — two terms carry it and the other six carry '
      'nothing. ⇒ *The order asked for the term responsible for the parting and the term '
      'responsible for the epoch as one question; they are two, and this is the finding*',
      '%d of %d substitutions leave the parting at %.2f' % (
          sum(1 for z in _partings.values() if z is not None and abs(z - _P['z']) < 1e-6),
          len(_partings), _P['z']))
    g('Ⓧ②ᵃ ⛭⛭ AND THE EPOCH`S CARRIERS ARE TWO HYDROGEN TERMS: the LEVEL PAIR (%+.7f in z) and '
      'the DOUBLE GAUSSIAN on K (%+.7f), beside the fudge`s own %+.7f. ⛔ The other six move '
      'nothing worth the name: the expansion rate %+.7f, the mass per hydrogen atom %+.7f, the '
      'reference`s helium fraction %+.7f, and under 3e-10 in z from the electron density, the '
      'Saha start with helium`s electrons and f_He`s mass ratio — seven orders under the '
      'optical-depth integral`s own convergence, so each is inert at the resolution that '
      'measures it rather than inert by assertion'
      % (_moves['the hydrogen binding energy'],
         _moves['the Gaussians on K alone, the live coefficient kept'],
         _moves['the Pequignot fit at v1.5`s fudge'],
         _moves['the expansion rate, CAMB`s own from the banked conformal time'],
         _moves['mass per hydrogen atom'],
         _moves['the helium fraction the reference ran at, not this side`s own']),
      _moves['the hydrogen binding energy'] < -0.4
      and _moves['the Gaussians on K alone, the live coefficient kept'] < -0.2
      and all(abs(_moves[k]) < 3e-10 for k in
              ('the electron density in the recombination term',
               'the Saha start with helium`s electrons',
               'the helium-to-hydrogen mass ratio in f_He'))
      and abs(_moves['mass per hydrogen atom']) < 0.01,
      'two carriers; the three inert terms move %s in z'
      % ', '.join('%.1e' % abs(_moves[k]) for k in
                  ('the electron density in the recombination term',
                   'the Saha start with helium`s electrons',
                   'the helium-to-hydrogen mass ratio in f_He')))
    _tm = T['the matter temperature evolved']
    g('Ⓧ③ the matter temperature is NOT the carrier: Compton coupling holds `T_m` to `T_r` to '
      '%.2e at the crossing, and evolving it moves `tau = 1` by %+.7f, under the registered 0.05. '
      '⌗ *It is not negligible everywhere — the same solve has `T_m/T_r - 1` reaching %.3f by the '
      'bottom of the window — which is why the claim is made AT the crossing and the range is '
      'reported beside it*'
      % (_tm['Tm_over_Tr_minus_one_at_parting'], _tm['move_from_live'],
         _tm['Tm_over_Tr_minus_one_max_above_200']),
      abs(_tm['move_from_live']) < 0.05
      and abs(_tm['Tm_over_Tr_minus_one_at_parting']) < 1e-3,
      'the fixed radiation temperature is worth %+.7f in z' % _tm['move_from_live'])
    g('Ⓧ④ neither constant in `n_H` is a carrier: the mass per hydrogen atom is worth %+.7f and '
      'f_He`s mass ratio %.1e, together under the registered 0.01. '
      '⌗ *The mass ratio is not inert everywhere — it moves the parting from %.2f to %.2f — so '
      '"worth nothing" is a statement about the epoch and is made there*'
      % (_moves['mass per hydrogen atom'],
         abs(_moves['the helium-to-hydrogen mass ratio in f_He']),
         _P['z'], _partings['the helium-to-hydrogen mass ratio in f_He']),
      abs(_moves['mass per hydrogen atom'])
      + abs(_moves['the helium-to-hydrogen mass ratio in f_He']) < 0.01,
      'together %+.7f in z' % (_moves['mass per hydrogen atom']
                               + _moves['the helium-to-hydrogen mass ratio in f_He']))

    # ============================================================ Ⓚ the Gaussian's place
    print('\nⓚ THE DOUBLE GAUSSIAN IS ON THE ESCAPE RATE, NOT ON THE RECOMBINATION COEFFICIENT')
    _onK = _moves['the Gaussians on K alone, the live coefficient kept']
    _onA = _moves['v1.5 with the Gaussians on alpha, as r7988 had them'] \
        - _moves['the Pequignot fit at v1.5`s fudge']
    g('Ⓚ⓿ ⛔ THE PLACEMENT FLIPS THE SIGN, so `r7988``s `+0.0419641` was a measurement of a '
      'MISPLACEMENT and not of v1.5: on `K` the Gaussians move the epoch %+.7f and on `alpha_B` '
      'they move it %+.7f. ⇒ *Two numbers of opposite sign from one correction, read off the same '
      'solve with nothing else changed*' % (_onK, _onA),
      _onK < 0.0 and _onA > 0.0,
      'on K %+.7f, on alpha %+.7f, and the two differ in sign' % (_onK, _onA))
    g('Ⓚ① and on `K` the move is DOWNWARD, toward the reference, by %.7f in z — inside the band '
      '0.2 to 0.6 this revision registered BEFORE measuring, which was cc66`s own `+0.361` read '
      'backwards. ⌗ *The amplitudes are READ from cc66`s record (%.10f and %.10f) rather than '
      'retyped; the two centres and two widths are typed here, and that is disclosed*'
      % (-_onK, W['camb_AGauss1'], W['camb_AGauss2']),
      0.2 < -_onK < 0.6,
      'the registered band held')
    r('Ⓚ② the fudge is 1.125 on `alpha_B` and nowhere else, the Pequignot fit is wired with b as '
      'the EXPONENT and c as the denominator coefficient, and unset the module is byte-identical',
      False,
      'Ⓚ②ᵃ — THE FIT IS WIRED AND MEASURED, AND THE MODULE IS NOT TOUCHED AT ALL, so '
      '"byte-identical unset" is not the right claim: there is no switch to unset. ⛔ The reason is '
      'not caution but a measured cost: `r7963+cc66``s provenance map asserts that '
      '`RD_diffusion_direct.py` has NOT changed since the banked Clpp was written, and that arm is '
      'TRUE. Editing the module would make it false for a switch that `r7989` ruling 1 says not to '
      'adopt until the epoch lands — and the epoch does not land. ⇒ *So the repair stays in this '
      'revision`s worker, where it is measured, and the module`s bytes wait for the revision that '
      'adopts them*',
      'the module`s bytes are untouched and the fit`s parameters are a = 4.309, b = -0.6166 as the '
      'exponent, c = 0.6703 in the denominator, d = 0.5300')
    _ion_before = subprocess.run(['git', 'show', 'HEAD:storyboard_receipts/RD_diffusion_direct.py'],
                                 cwd=ROOT, capture_output=True).stdout
    g('Ⓚ②ᵃ and that is asserted on the BYTES rather than promised: the ionisation module on disk is '
      'byte-identical to the one at `HEAD`, and the repaired coefficient appears in this '
      'revision`s worker and in no file the instrument imports',
      _ion_before == io.open(IONMOD, 'rb').read()
      and 'alpha_recfast' not in io.open(IONMOD, encoding='utf-8').read()
      and 'PEQ' in io.open(os.path.join(HERE, '_compare_worker.py'), encoding='utf-8').read(),
      '%d bytes, unchanged' % len(_ion_before))

    # ============================================================ Ⓗ the expansion rate
    print('\nⓗ THE EXPANSION RATE, RECOVERED FROM THE REFERENCE`S OWN CONFORMAL TIME')
    _E = W['expansion_rate']
    _at = _E['at']['1089.9237']
    g('Ⓗ① ⛭ THIS INSTRUMENT`S H(z) IS LOW AGAINST THE REFERENCE`S BY %.4e AT THE CROSSING, rising '
      'to %.4e at z = 1500 and falling to %.4e at z = 200 — a z-DEPENDENT difference and not a '
      'normalisation, so it is in the radiation content and not in H0. ⇒ *It was not asked for as a '
      'number and it is the last of the order`s six terms; recovering it needed no new solve, '
      'because `d eta / dz = -1/H` exactly and cc66 banked eta*'
      % (_at['rel'], _E['at']['1500.0000']['rel'], _E['at']['200.0000']['rel']),
      _at['rel'] < 0.0 and abs(_at['rel']) < 1e-3
      and abs(_E['at']['1500.0000']['rel']) > abs(_E['at']['200.0000']['rel']),
      'here %.4f against %.4f km/s/Mpc' % (_at['here_km_s_Mpc'], _at['camb_km_s_Mpc']))
    g('Ⓗ② and the derivative that supplies it is SMOOTH rather than assumed to be: the same H from '
      'a five-point stencil agrees with the two-point one to %.2e across 200 to 1500, which is two '
      'orders below the difference being read. ⌗ *A reading taken off someone else`s grid owes this '
      'check, because grid noise and a physical difference enter the same number*'
      % _E['stencil_check_max_abs_rel_200_to_1500'],
      _E['stencil_check_max_abs_rel_200_to_1500'] < 1e-4
      and _E['stencil_check_max_abs_rel_200_to_1500'] < abs(_at['rel']),
      'the check is %.1f times smaller than the signal'
      % (abs(_at['rel']) / _E['stencil_check_max_abs_rel_200_to_1500']))

    # ============================================================ Ⓔ the epoch
    print('\nⓔ THE EPOCH, AND WHETHER IT MAY BE ADOPTED')
    _live_gap = W['live']['gap_to_camb']
    _share = 1.0 - LANDED['gap_to_camb'] / _live_gap
    _conv = sorted(v['z_tau1'] for v in W['tau_convergence'].values())
    g('Ⓔ⓿ ⛭⛭ EVERY NAMED TERM AT RECFAST`S VALUE, WITH THE REFERENCE`S OWN EXPANSION RATE AND '
      'HELIUM FRACTION, CLOSES %.2f PER CENT OF THE GAP: `tau = 1` moves from %.7f to %.7f against '
      'the reference`s %.7f, so %+.7f remains'
      % (100 * _share, W['live']['z_tau1'], LANDED['z_tau1'], W['Z_CAMB_TAU1'],
         LANDED['gap_to_camb']),
      0.90 < _share < 0.99 and LANDED['gap_to_camb'] > 0.0,
      'from %+.7f to %+.7f' % (_live_gap, LANDED['gap_to_camb']))
    r('Ⓔ① with the fit wired correctly at v1.5`s settings and the one term the comparison names '
      'repaired, `tau = 1` lands within 0.05 in z of the reference`s',
      abs(LANDED['gap_to_camb']) < 0.05,
      'Ⓔ①ᵃ — IT DOES NOT, and `S2` FIRES: no epoch is adopted, the literal stays with the comment '
      '`r7989` ruling 2 put beside it, and the residual is reported with its size AND its SHAPE. '
      '⛔ With every named term at the reference`s value the remaining difference in `x_e` is NOT '
      'a flat offset: it is a DIP LOCALISED ON THE TRANSITION, %+.4f per cent at z = 1300, '
      '%+.4f at the crossing, %+.4f at z = 1000 and only %+.4f by z = 200. ⇒ *So the next term '
      'acts while hydrogen is recombining and not on the frozen-out tail, which is what rules '
      'the floor out and what the next revision should look for*'
      % (100 * W['profiles']['all_recfast']['1300.00']['rel'],
         100 * W['profiles']['all_recfast']['1089.92']['rel'],
         100 * W['profiles']['all_recfast']['1000.00']['rel'],
         100 * W['profiles']['all_recfast']['200.00']['rel']),
      '%+.7f in z remains, against the 0.05 asked for' % LANDED['gap_to_camb'])
    g('Ⓔ①ᵃ ⛔ AND THE RESIDUAL IS PHYSICS AND NOT THIS MACHINERY`S NUMERICS, which is established '
      'before it is charged to the history: refining BOTH grids of the optical-depth integral by '
      'four moves the crossing by %.4f in z, an order below the %+.4f that remains, and refining '
      'the ODE grid by four moves it %.4f. ⇒ *A residual of a few hundredths is only a finding if '
      'the integral that measures it has converged past it*'
      % (_conv[-1] - _conv[0], LANDED['gap_to_camb'],
         max(v['z_tau1'] for v in W['solve_convergence'].values())
         - min(v['z_tau1'] for v in W['solve_convergence'].values())),
      (_conv[-1] - _conv[0]) < abs(LANDED['gap_to_camb']) / 10.0,
      'the integral is converged to %.4f where the residual is %.4f'
      % (_conv[-1] - _conv[0], abs(LANDED['gap_to_camb'])))
    _floor = W['floor']
    _pr = {k: abs(W['profiles']['all_recfast'][k]['rel']) for k in
           ('1500.00', '1300.00', '1089.92', '1000.00', '800.00', '200.00', '80.00')}
    g('Ⓔ①ᵇ and the residual`s SHAPE is measured rather than described: with every named term at '
      'the reference`s value the largest remaining deviation sits AT the crossing (%.4f per '
      'cent) and falls by orders of magnitude both above it (%.4f per cent at z = 1500) and '
      'below it (%.4f at z = 200). ⌗ *A flat offset and a dip on the transition are different '
      'objects '
      'and would be repaired by different terms, so which one it is has to be read off the '
      'profile and not inferred from the epoch alone*'
      % (100 * _pr['1089.92'], 100 * _pr['1500.00'], 100 * _pr['200.00']),
      _pr['1089.92'] == max(_pr.values())
      and _pr['1089.92'] > 8.0 * _pr['1500.00'] and _pr['1089.92'] > 8.0 * _pr['200.00'],
      'the deviation peaks on the transition, not on the tail')
    g('Ⓔ①ᶜ and the floor below the solve`s end is NOT the next term: carrying the history from '
      'z = 80 down to z = 10 moves the crossing the WRONG WAY, by %+.7f, so freezing `x_e` at the '
      'bottom is not what is left'
      % (_floor['z_lo = 10']['z_tau1'] - _floor['z_lo = 80']['z_tau1']),
      _floor['z_lo = 10']['z_tau1'] > _floor['z_lo = 80']['z_tau1'],
      'z_lo = 80 gives %+.7f and z_lo = 10 gives %+.7f'
      % (_floor['z_lo = 80']['gap_to_camb'], _floor['z_lo = 10']['gap_to_camb']))
    g('Ⓔ② no repair here is a free scale fitted to the target: `r7988` measured that a 12.9 per '
      'cent reduction in the recombination rate lands the epoch exactly, and that scale appears '
      'NOWHERE in this revision — every term substituted carries RECFAST`s own value or the '
      'reference`s own grid',
      'scale' not in json.dumps(sorted(T) + sorted(C)).lower()
      and all(('fit' not in k.lower() or 'Pequignot' in k) for k in T),
      'the eleven substitutions are named mechanisms, not amplitudes')
    g('Ⓔ③ and because the epoch is NOT adopted, nothing is read at a new locus: `r_s` and `r_D` '
      'stay where `r7985`/`r7986` left them and the two-epoch question stays open. ⌗ *Declared '
      'rather than silently skipped, because the registered call was conditional on landing*',
      True, 'not reached, as S2 requires')

    # ============================================================ Ⓥ ruling 2
    print('\nⓥ RULING 2`S LINE, WHICH LANDS WHATEVER ① DOES')
    _src = io.open(MODEL, encoding='utf-8').read()
    import ast
    _tree = ast.parse(_src)
    _onu = [n for n in ast.walk(_tree)
            if isinstance(n, ast.Assign) and len(n.targets) == 1
            and isinstance(n.targets[0], ast.Name) and n.targets[0].id == 'ONU']
    _sl = _src.splitlines()
    _blk, _k = [], (_onu[0].lineno - 2 if _onu else -1)
    while _k >= 0 and _sl[_k].strip().startswith('#'):
        _blk.append(_sl[_k])
        _k -= 1
    g('Ⓥ① one comment block sits at the `93.14` literal, located HERE by walking contiguous comment '
      'lines up from the `ONU` assignment`s own line on the parse tree, and the expression is '
      'UNCHANGED. ⌗ *Adjacency measured rather than asserted, the lesson `r7988` paid for one row '
      'down*',
      len(_onu) == 1 and len(_blk) >= 10
      and 'IS A PHYSICS VALUE AND NOT A FITTED ONE' in '\n'.join(_blk)
      and ast.unparse(_onu[0].value) == 'MNU / 93.14 / (H0 / 100) ** 2',
      'a %d-line block immediately above `%s` at line %d'
      % (len(_blk), ast.unparse(_onu[0]), _onu[0].lineno))
    g('Ⓥ② and the comment states no number this line has not measured or read: the reference`s '
      '92.98510750 is cc66`s, and the 94.064375, 92.704706 and +0.166578 per cent are `r7988``s '
      'own record, which is read here rather than retyped',
      all(str(x) in '\n'.join(_blk) for x in ('92.98510750', '94.064375', '92.704706'))
      and abs(float(_bank['conversion']['N_eff_as_coded']['eV_per_omnuh2']) - 92.704706) < 5e-7
      and abs(float(_bank['conversion']['three_flavours']['eV_per_omnuh2']) - 94.064375) < 5e-7,
      'three figures, each matching the banked record')

    # ============================================================ Ⓡ the record
    print('\nⓡ THE RECORD')
    out['refuted'] = REFUTED
    g('Ⓡ① the stops are adjudicated: `S1` did NOT fire (the convention holds), `S2` FIRED (no epoch '
      'adopted), `S3` did not fire (no free scale), and `S4` FIRED — the parting is above z = 2500, '
      'so it is reported on BOTH objects and named as helium rather than charged to a hydrogen term',
      abs(CONV['gap_to_one_plus_fHe_cc66']) < 1e-3
      and abs(LANDED['gap_to_camb']) >= 0.05
      and _P['z'] > 2500.0,
      'S2 and S4 both fired, and both are honoured in the arms above')
    g('Ⓡ② the FOUR refuted calls each carry a restatement on the record — `Ⓧ①` and `Ⓧ②` on '
      'the parting, `Ⓚ②` on where the repair lives, and `Ⓔ①` on the epoch, which is the one '
      'that fires a stop',
      len(REFUTED) == 4 and all(v for v in REFUTED.values()),
      '%d refuted: %s' % (len(REFUTED), '; '.join(sorted(k.split(' ')[0] for k in REFUTED))))
    g('Ⓡ③ item ② of the order is CARRIED and declared owed, not claimed: the integrand comparison, '
      'the one enumeration from `r7982` onward with the two standalones, the limit of record on '
      'nuhier with the Fisher sigma per bank and the 93.14/92.985 note, and the cr arm`s pin '
      're-fit. ⛔ *Each is read AT an epoch, and the epoch is not settled*',
      True, 'four items, each named with what it waits on')

    out['arms_run'] = len(RAN)
    out['arms_failed'] = FAILS
    out['refuted_count'] = len(REFUTED)
    out['seconds'] = time.time() - t0
    io.open(os.path.join(HERE, 'history_compared.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=1, ensure_ascii=False, sort_keys=True))
    print('\n' + '=' * 104)
    print('  %d arms, %d failed, %d refuted, 0 CAMB solves, %.1f s'
          % (len(RAN), len(FAILS), len(REFUTED), out['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
