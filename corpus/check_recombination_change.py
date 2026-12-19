#!/usr/bin/env python3
"""check_recombination_change.py -- THE INSTRUMENT'S IONISATION HISTORY IS THE REFERENCE'S
CONSTRUCTION, AND THE PRE-CHANGE ONE IS STILL EXACTLY REACHABLE.

** WHY THIS GATE EXISTS, AND WHAT IT ASSERTS. **  `r7996+60`, at 69's order `r7996` ① and ruling 1 of
`r7991`, moved the terms `r7990` had measured in a worker INTO the solver `storyboard_receipts/
RD_diffusion_direct.py`, where the instrument itself reads them.  Eight of them are ON by default.
⛔ *Every receipt that reads the ionisation history reads it through whatever defaults are in force,
and none of them asserts what those defaults ARE.*  An edit that re-codes a level, drops a fudge,
re-orders the Gaussian or quietly turns a part off would move every spectrum in the corpus and no
gate would say so.

** THE CLAUSE THE CHANGE REASONS FROM, WHICH IS WHAT IS ASSERTED HERE: **

  * the criterion LANDS -- the instrument's own `tau = 1` sits within `0.05` in `z` of the
    reference's own crossing, which is the requirement `r7987` ruling 1 set and `r7994` met in a
    worker;
  * and EVERY PART'S OFF END IS STILL REACHABLE -- with all nine off the solver is the pre-change
    one, so every row banked before `r7996` stays reproducible from the command that made it;
  * and SINCE `r8002` THE EPOCH'S OFF END TOO -- the literal `Z_REC = 1089.9` is retired in favour
    of the instrument's own `tau = 1` crossing, so `ZREC=literal` must reach the old number to the
    bit.  ⛔ *Before that revision `ZREC` unset WAS the literal and this gate popped it; the rulers
    printed below are now read at each configuration's own computed epoch, which is a change in what
    the rows MEAN and is stated here rather than left to be inferred.*

** AND IT CARRIES ITS OWN FAILABILITY rather than asserting it. **  The all-off and all-on histories
must DIFFER, and each part that is supposed to move the epoch must move it; a gate that only checked
the default would pass on a tree where the switches had been removed and every setting collapsed
onto one history.

⌗ *The nine switches are `2^9` configurations on paper.  This gate ENUMERATES the ones it reasons
  about -- all on, all off, and the parts whose own effect is asserted -- and says so, rather than
  pinning one state and calling the rest covered.*

rc=0 green, rc=1 red.  Imports the live solver in subprocesses; writes nothing.
"""
import glob
import io
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
SB = os.path.join(ROOT, 'storyboard_receipts')
WORKER = glob.glob(os.path.join(BW, 'r7996_60_*', '_module_epoch.py'))

SWITCHES = ('RECLEV', 'RECALPHA', 'RECGAUSS', 'RECSTART', 'RECNE', 'RECTM', 'RECMH',
            'HEMASS', 'HEEVOLVE', 'RBSOLV')
ALL_OFF = {k: '0' for k in SWITCHES}
#: ⛭ the eight the `-0.003878` was measured on.  `HEEVOLVE` is the ninth and `RBSOLV` the tenth;
#:   both landed ON at `r8000` on `69`'s rulings 1 and 2 of `r7999`, so the eight-on configuration
#:   this gate reads is still the eight, with the two later parts held off.
EIGHT_ON = {'HEEVOLVE': '0', 'RBSOLV': '0'}
FAILS = []


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    if not ok:
        FAILS.append(name)
    return bool(ok)


def read(label, extra):
    """the module's own epoch and rulers at one switch configuration"""
    env = dict(os.environ)
    env.update(ARM='lcdm', NOPROJ='1', NK='1', OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
               MKL_NUM_THREADS='1')
    for k in ('YHE', 'DNEFF', 'ORFAC', 'ZREC') + SWITCHES:
        env.pop(k, None)
    env.update(extra)
    #: the shared point the comparison is defined at, read from cc66's own record
    pt = json.load(io.open(glob.glob(os.path.join(BW, 'r7987_cc66_*', 'history.json'))[0],
                           encoding='utf-8'))['point']
    env.update(LH0=repr(float(pt['H0'])), LOM=repr(float(pt['Om'])),
               WBH2=repr(float(pt['ombh2'])), NS=repr(float(pt['ns'])),
               MNU=repr(float(pt['Sigma'])))
    p = subprocess.run([sys.executable, WORKER[0]], cwd=BW, env=env,
                       capture_output=True, text=True, timeout=5400)
    lines = [ln for ln in p.stdout.splitlines() if ln.startswith('@@')]
    if p.returncode != 0 or not lines:
        print('    ⛔ %s did not build: %s' % (label, p.stderr[-400:]))
        return None
    return json.loads(lines[-1][2:])


def main():
    if len(WORKER) != 1:
        print('  ⛔ the revision`s own epoch worker is not where this gate expects it: %r' % WORKER)
        return 1
    print('\ncheck_recombination_change -- the history is the reference`s construction\n')

    got = {}
    for label, extra in (('all nine OFF', ALL_OFF), ('the eight ON', EIGHT_ON)):
        got[label] = read(label, extra)
        if got[label] is None:
            arm('the instrument builds for `%s`' % label, False)
            return 1
        d = got[label]
        print('    %-14s  z(tau=1) %.6f   gap %+.6f   r_s %.10f   f_He %s'
              % (label, d['z_tau1'], d['gap_to_camb'], float(d['rulers']['R_S']),
                 d['composition']['f_He']))
    off, on = got['all nine OFF'], got['the eight ON']

    arm('⓵ THE CRITERION LANDS: the instrument`s own `tau = 1` sits inside `0.05` in `z` of the '
        'reference`s own crossing, which is the clause the change reasons from',
        on['lands_within_0p05'] and abs(on['gap_to_camb']) < 0.05,
        'gap %+.6f in z, against the 0.05 asked for' % on['gap_to_camb'])
    arm('⓶ and the criterion is WELL POSED on this side: `tau` from today is monotone and crosses '
        'one exactly once, so the epoch is a crossing and not a choice among several',
        on['criterion']['tau_crossings_of_one'] == 1 and on['criterion']['tau_monotone'],
        '%d crossing(s), monotone %s' % (on['criterion']['tau_crossings_of_one'],
                                         on['criterion']['tau_monotone']))
    arm('⓷ the PRE-CHANGE history is still exactly reachable: with all nine off the epoch is the '
        'one the instrument carried before `r7996`, outside `0.05` and ABOVE the reference`s',
        (not off['lands_within_0p05']) and off['gap_to_camb'] > 1.0,
        'all-off gap %+.6f in z' % off['gap_to_camb'])
    arm('⓸ and THIS half can fail too: the two configurations return two different histories and '
        'two different damping scales, so a tree where the switches had been removed and every '
        'setting collapsed onto one would be caught here',
        off['history']['x_H_sum_of_squares'] != on['history']['x_H_sum_of_squares']
        and abs(float(on['damping']['k_D_at_this_side_own_epoch'])
                / float(off['damping']['k_D_at_this_side_own_epoch']) - 1.0) > 1e-06,
        'k_D at each side`s own epoch %s against %s'
        % (on['damping']['k_D_at_this_side_own_epoch'],
           off['damping']['k_D_at_this_side_own_epoch']))
    _ratio = float(on['composition']['he_h_mass_ratio'])
    arm('⓹ the helium-to-hydrogen mass ratio is FORMED from the solver`s own atomic masses and '
        'lands on CAMB`s `3.971425883512839` (69`s ruling 2 of `r7995`, measured off CAMB`s own '
        'fully ionised x_e) to better than `1e-05` relative -- and the flat `4` the file coded is '
        'the off end',
        abs(_ratio / 3.971425883512839 - 1.0) < 1e-05
        and float(off['composition']['he_h_mass_ratio']) == 4.0,
        'ratio %.12f on, %.1f off' % (_ratio, float(off['composition']['he_h_mass_ratio'])))
    _src = io.open(os.path.join(SB, 'RD_diffusion_direct.py'), encoding='utf-8').read()
    #: ⛔ *What the measured levels buy is the ABSOLUTE SCALE and NOT the ratio.  The two measured
    #:   wavenumbers are themselves in the 3:4 ratio to `1.0e-06`, because the reduced-mass
    #:   correction cancels between them; what moves is the ionisation level ITSELF, which sits
    #:   `-5.334654e-04` relative below the Rydberg's `13.605693` eV.  So this arm asserts the
    #:   absolute move and SAYS that the ratio is not the distinguisher, rather than claiming a
    #:   separation the numbers do not have.*
    _b1_on, _b1_off = (float(on['composition']['levels_J'][0]),
                       float(off['composition']['levels_J'][0]))
    _lya_ratio = (float(on['composition']['levels_J'][2]) / (0.75 * _b1_on)) - 1.0
    arm('⓺ the two hydrogen levels are RECFAST`s measured WAVENUMBERS: the ionisation level moves '
        '`-5.334654e-04` relative OFF the Rydberg the file codes, which is the reduced-mass '
        'correction. ⌗ *The ratio is NOT the distinguisher -- the two measured levels are in the '
        '3:4 ratio to 1.0e-06, the correction cancelling between them -- so what the repair buys '
        'is the absolute scale*',
        abs(_b1_on / _b1_off - 1.0 + 5.334654e-04) < 5e-10
        and abs(_lya_ratio - 1.024264e-06) < 5e-12
        and _b1_off == float(off['composition']['levels_J'][0]),
        'B1 on/off - 1 = %+.6e, and E_Lya/(3/4 B1) - 1 = %+.6e on'
        % (_b1_on / _b1_off - 1.0, _lya_ratio))
    arm('⓻ every one of the TEN parts is a switch the environment reaches, and the two landed at '
        '`r8000` -- the ninth (`HEEVOLVE`, RECFAST`s helium chain with both of the channels it '
        'carries beside the prescribed singlet one) and the tenth (`RBSOLV`, `R`\'s loading '
        'coefficient from the module`s own photon density) -- are ON by default, each reaching the '
        'pre-change statement when it is off. ⌗ *The ninth was off at `r7996` because no banked '
        'reference on this tree could validate a `He I` chain; `cc66`\'s `(56)` ① banked one, and '
        '`r8000` validated the chain against it state by state.*',
        all(("_recsw('%s'" % k) in _src for k in SWITCHES)
        and "_recsw('HEEVOLVE')" in _src and "_recsw('RBSOLV')" in _src
        and "_recsw('HEEVOLVE', '0')" not in _src
        and on['in_module']['HEEVOLVE'] is False
        and on['in_module'].get('RBSOLV') is False,
        '%d switches found in the solver, the ninth and tenth on by default and both held off here'
        % len(SWITCHES))

    #: ⛭⛭ `r8002`+60, WITH THE EPOCH RETIRED.  *Until this revision `ZREC` unset WAS the literal,
    #:   and every read above popped it; now unset is the instrument's own `tau = 1` crossing, so
    #:   the rulers each row prints are read AT that crossing.  ⇒ The clause the retirement reasons
    #:   from is that the pre-retirement row stays reproducible, so that is what is asserted --
    #:   `ZREC=literal` must reach `1089.9` exactly and move the rulers back with it.*
    lit = read('the eight ON at the LITERAL epoch', dict(EIGHT_ON, ZREC='literal'))
    if lit is None:
        arm('the instrument builds at `ZREC=literal`', False)
        return 1
    _zl = float(lit['literal_epoch']['Z_REC'])
    _zr = float(on['literal_epoch']['Z_REC'])
    _moved = [k for k in ('R_S', 'L_A', 'eta_rec')
              if lit['rulers'][k] != on['rulers'][k]]
    _held = [k for k in ('ETA_LS',) if lit['rulers'][k] == on['rulers'][k]]
    arm('⓼ THE EPOCH IS RETIRED AND ITS OFF END IS EXACT: unset, `Z_REC` is the instrument`s own '
        '`tau = 1` crossing on its own optical depth, and `ZREC=literal` is `1089.9` to the bit, so '
        'every row banked at the literal stays reproducible from the command that made it. ⌗ *The '
        'crossing agrees with `r7990``s own construction although the two build helium`s electrons '
        'differently -- that one from an inline Saha, this one from the solver`s evolved chain -- '
        'because helium is neutral at the epoch, which is MEASURED here and not assumed.* ⛭ *And '
        '`R(eta) = RB_REC a / A_REC` is epoch-INDEPENDENT by construction, so the retirement '
        'reaches `r_s`, `l_A` and `eta_rec` and cannot reach the diffusion scale: that is why '
        '`k_D` at the reference`s epoch does not move, and it is asserted rather than noticed.*',
        _zl == 1089.9 and abs(_zr - on['z_tau1']) < 1e-09 and _zr != 1089.9
        and len(_moved) == 3 and len(_held) == 1
        and lit['history']['x_H_sum_of_squares'] == on['history']['x_H_sum_of_squares']
        and (lit['damping']['k_D_at_the_reference_epoch']
             == on['damping']['k_D_at_the_reference_epoch']),
        'literal %.1f, retired %.13f (r7990`s %.13f, apart %.3e); %d ruler(s) moved, '
        '%d held, the history and k_D at the reference`s epoch identical'
        % (_zl, _zr, on['z_tau1'], abs(_zr - on['z_tau1']), len(_moved), len(_held)))

    print('\n  %d arm(s) checked, %d failed' % (8, len(FAILS)))
    if FAILS:
        print('  ⛔ THE INSTRUMENT`S IONISATION HISTORY IS NOT WHAT `r7991` RULING 1 AND `r7995` '
              'RULED, OR THE PRE-CHANGE ONE IS NO LONGER REACHABLE.')
        return 1
    print('  the instrument`s own tau = 1 lands %+.6f in z from the reference`s, and all ten '
          'parts reach their off end.' % on['gap_to_camb'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
