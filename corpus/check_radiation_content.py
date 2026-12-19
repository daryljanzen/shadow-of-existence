#!/usr/bin/env python3
"""check_radiation_content.py -- THE INSTRUMENT's `N_eff` IS `3.044` AT ZERO MASS, BY DEFAULT.

** WHY THIS GATE EXISTS. **  `r7980` ② compared this instrument's thermodynamics against the
reference's at one shared point and found exactly ONE quantity differing: the SOUND HORIZON, by
`+0.19579` per cent, with `theta_*` inheriting it while the damping length, the projection and the
timing agreed to `0.003` per cent or better.  `r7981` located the cause in `ACOUSTIC_two_arm.py`:
`FNU = 0.4052` codes `N_eff = 2.9996276551`, the INSTANTANEOUS-DECOUPLING approximation, where the
reference uses `3.044`, the value non-instantaneous decoupling forces.  `r7982` ① measured the
repair before it was adopted -- `r_s` moves `-0.151842` per cent and the gap falls to `+0.043654`,
under the order's `0.05` threshold -- and `r7981` ruled it adopted as the DEFAULT on both arms.

*** SO THE THING THIS GATE PROTECTS IS A DEFAULT, AND A DEFAULT IS EXACTLY WHAT NOTHING ELSE
CHECKS. ***  Every receipt that reads the background reads it through whatever default is in force;
none of them asserts what that default IS.  A later edit that re-codes `FNU`, reorders the block, or
drops the delta's default would move every spectrum in the corpus and no gate would say so.

** AND THE REPAIR IS A DEFAULT FOR THE DELTA, NOT A NEW LITERAL `FNU` -- WHICH IS THE SECOND THING
THIS GATE ASSERTS. **  `DNEFF` means "add this much to the `N_eff` this file's own `FNU` codes".
Re-coding `FNU` would have reached the same default while silently changing what every existing
`DNEFF=...` MEANS, and `DNEFF=0.044` is the setting that made `bank/pol_grid_bvel1_nufd_dneff044`
and node `70`'s `PO-24` response banks.  ⇒ *So the gate checks three configurations and not one:*

  * UNSET          -> `N_eff = 3.044`           the repaired default
  * `DNEFF=0`      -> `N_eff = 2.9996276551`    the exact pre-repair instrument, still reachable
  * `DNEFF=0.044`  -> `N_eff = 3.0436276551`    the delta's meaning unchanged, so the banks taken
                                                 at that setting stay reproducible from it

** AND IT CARRIES ITS OWN FAILABILITY rather than asserting it. **  The three readings must DIFFER
from one another; a gate that only checked the default would pass on a tree where the knob had been
removed and every setting collapsed onto one number.

⌗ The background is built with the cheap switches (`NOPROJ`, `NK=1`) so this costs seconds, and at
`MNU=0`, which is where the order states the requirement.

⛭⛭ ** SINCE `r8002` ② THE HELIUM READS PIN `ZREC` TO THE LITERAL, AND THE REASON IS A FINDING. **
That revision retired the literal epoch for the instrument's own `tau = 1` crossing.  Helium moves
the ionisation history, the history moves the crossing, and `r_s` is integrated UP TO the crossing,
so four helium settings now give four sound horizons.  *`r7984`'s claim -- that helium reaches the
damping scale and not the sound horizon -- is a claim about the sound SPEED and is read at a fixed
epoch; it is read at one here.  What the retirement opened is measured beside it, in `⓼ᵇ`, rather
than being absorbed into a looser `⓼`.*

rc=0 green, rc=1 red.  Imports the live module in three subprocesses; writes nothing.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
TARGET = 3.044
CODED = 2.9996276550606042           #: FNU = 0.4052 through the file's own 0.22710731766
BANKED_DELTA = 0.044                 #: the setting that made pol_grid_bvel1_nufd_dneff044
HE_CODED = 0.2454                    #: the helium literal the BBN relation replaces, r7988
#: ⌗ `N_eff` is computed from `FNU` through the file's OWN conversion rather than read off a name
#:   the file may or may not export, so this gate works on a tree from either side of the repair.
WORKER = (
    'import json, ACOUSTIC_two_arm as A\n'
    'n = float(A.FNU) / (1.0 - float(A.FNU)) / 0.22710731766\n'
    'print("@@" + json.dumps(dict(n_eff=n, fnu=float(A.FNU), orad=float(A.OR),'
    ' exported=getattr(A, "N_EFF", None),'
    ' dneff=(None if A.DNEFF is None else float(A.DNEFF)), mnu=float(A.MNU),'
' yp=float(A._YP), yhe=(None if A.YHE is None else float(A.YHE)),'
' rs=float(A.R_S), kd=1.0/float(A._rD))))\n')
FAILS = []


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    if not ok:
        FAILS.append(name)
    return bool(ok)


def read(label, extra):
    env = dict(os.environ)
    for k in ('DNEFF', 'NEFF', 'YHE', 'ORFAC', 'LH0', 'LOM', 'WBH2', 'NS'):
        env.pop(k, None)
    env.update(ARM='lcdm', MNU='0.0', NOPROJ='1', NK='1', BVEL='1', NUFD='1', HIER='1',
               OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1')
    env.update({k: str(v) for k, v in extra.items()})
    p = subprocess.run([sys.executable, '-c', WORKER], cwd=BW, env=env,
                       capture_output=True, text=True, timeout=900)
    if p.returncode != 0:
        print('  ⛔ the background would not build for %s:\n%s' % (label, p.stderr[-1500:]))
        return None
    import json
    lines = [ln for ln in p.stdout.splitlines() if ln.startswith('@@')]
    return json.loads(lines[-1][2:]) if lines else None


def main():
    print(__doc__)
    print('=' * 100)
    got = {}
    for label, extra in (('unset', {}), ('DNEFF=0', {'DNEFF': '0'}),
                         ('DNEFF=%g' % BANKED_DELTA, {'DNEFF': repr(BANKED_DELTA)})):
        got[label] = read(label, extra)
        if got[label] is None:
            arm('the background builds for `%s`' % label, False)
            return 1
        print('    %-14s  N_eff %.10f   FNU %.10f   Omega_r %.12e   MNU %.4f'
              % (label, got[label]['n_eff'], got[label]['fnu'], got[label]['orad'],
                 got[label]['mnu']))

    u, z, b = got['unset'], got['DNEFF=0'], got['DNEFF=%g' % BANKED_DELTA]
    arm('⓵ the DEFAULT is the reference`s value: with nothing set the background carries '
        '`N_eff = %.10f` against the required `%.3f`' % (u['n_eff'], TARGET),
        u['n_eff'] is not None and abs(u['n_eff'] - TARGET) < 1e-09,
        'at MNU %.4f, with the delta defaulting to %.10f'
        % (u['mnu'], u['dneff'] if u['dneff'] is not None else float('nan')))
    arm('⓶ the PRE-REPAIR instrument is still exactly reachable: `DNEFF=0` returns the file`s own '
        'coded `%.10f`, so nothing banked before the repair becomes unreproducible' % CODED,
        abs(z['n_eff'] - CODED) < 1e-09,
        'it came back %.10f' % z['n_eff'])
    arm('⓷ the DELTA`S MEANING is unchanged: `DNEFF=%g` returns `%.10f`, which is the coded value '
        'PLUS the delta, so `bank/pol_grid_bvel1_nufd_dneff044` and node `70`s `PO-24` banks stay '
        'reproducible from the command that made them'
        % (BANKED_DELTA, b['n_eff']),
        abs(b['n_eff'] - (CODED + BANKED_DELTA)) < 1e-09,
        'coded + %g = %.10f, read %.10f' % (BANKED_DELTA, CODED + BANKED_DELTA, b['n_eff']))
    arm('⓸ and the gate CAN FAIL: the three settings return three different backgrounds, so a tree '
        'where the knob had been removed and they collapsed onto one number would be caught here '
        'and not pass as green',
        len({round(v['n_eff'], 12) for v in (u, z, b)}) == 3
        and len({round(v['orad'], 18) for v in (u, z, b)}) == 3,
        'N_eff %.10f / %.10f / %.10f' % (u['n_eff'], z['n_eff'], b['n_eff']))
    arm('⓹ the repaired default is NOT the banked delta`s setting either, and the difference is '
        'the `3.7e-04` the file`s coded value sits away from `3.000`: `%.10f` against `%.10f`'
        % (u['n_eff'], b['n_eff']),
        abs(u['n_eff'] - b['n_eff']) > 1e-06
        and abs(abs(u['n_eff'] - b['n_eff']) - abs(TARGET - CODED - BANKED_DELTA)) < 1e-12,
        'they differ by %.3e' % abs(u['n_eff'] - b['n_eff']))

    # ---------------------------------------------------------------- the helium content, r7988
    #: ⛭⛭ r7988+60 at 69's RULING 1 (`r7987`): the HELIUM default is now the BBN relation, adopted
    #:   ALONE after `r7986` refuted the epoch half of `r7985`'s one-change ruling.  ⛔ *A default is
    #:   again exactly what nothing else checks, and the clause the adoption reasons from is that
    #:   the PRE-REPAIR row stays reproducible -- so that is what these arms assert, not the new
    #:   default's presence.*  ⌗ The gate's NAME is unchanged because renaming a registered gate
    #:   means editing `.github/workflows/gates.yml`, which this seat does not do; what it covers is
    #:   both of the defaults the reference forced, and it says so here.
    #: ⛭⛭⛭ `r8002`+60 — ** THESE FOUR READS ARE PINNED TO THE LITERAL EPOCH, AND THAT IS THE
    #:    REPAIR THE RETIREMENT FORCED, NOT A WEAKENING. **  *`r8002` ② retired the literal
    #:    `Z_REC = 1089.9` in favour of the instrument's own `tau = 1` crossing.  Helium moves the
    #:    ionisation history, the history moves the crossing, and `r_s` is integrated UP TO the
    #:    crossing -- so with the epoch computed, four helium settings give four sound horizons and
    #:    `⓼` below went red on a claim that was never about the sound SPEED.*
    #:   ⇒ ** The clause the `Y_He` adoption reasons from is that helium enters the ionisation
    #:     history and the opacity and NOT the sound speed, and that clause is read at a FIXED
    #:     epoch.**  So it is read at a fixed epoch here, explicitly, and `⓼ᵇ` measures separately
    #:     what the retirement opened: helium's reach into `r_s` THROUGH the epoch.
    hgot = {}
    for label, extra in (('YHE unset', {'ZREC': 'literal'}),
                         ('YHE=literal', {'YHE': 'literal', 'ZREC': 'literal'}),
                         ('YHE=bbn', {'YHE': 'bbn', 'ZREC': 'literal'}),
                         ('YHE=0.2454', {'YHE': '0.2454', 'ZREC': 'literal'})):
        hgot[label] = read(label, extra)
        if hgot[label] is None:
            arm('the background builds for `%s`' % label, False)
            return 1
        print('    %-14s  Y_P %.10f   r_s %.10f   k_D %.10f'
              % (label, hgot[label]['yp'], hgot[label]['rs'], hgot[label]['kd']))
    hu, hl, hb, hx = (hgot['YHE unset'], hgot['YHE=literal'], hgot['YHE=bbn'], hgot['YHE=0.2454'])
    arm('⓺ the HELIUM default is the BBN relation: unset and `YHE=bbn` agree to the last bit, so '
        'the relation is what the instrument runs when nothing is set',
        hu['yp'] == hb['yp'] and hu['kd'] == hb['kd'],
        'Y_P %.10f both ways' % hu['yp'])
    arm('⓻ and the PRE-REPAIR row stays EXACTLY reachable: `YHE=literal` returns the coded '
        '`%.4f`, and `YHE=0.2454` returns the same thing, so a historical row is reproducible '
        'from either spelling' % HE_CODED,
        abs(hl['yp'] - HE_CODED) < 1e-12 and hl['yp'] == hx['yp'] and hl['kd'] == hx['kd'],
        'Y_P %.10f / %.10f' % (hl['yp'], hx['yp']))
    arm('⓼ the repair reaches the DAMPING scale and NOT the sound horizon -- `r_s` is identical to '
        'the last bit across all four settings, which is the claim that made it adoptable alone',
        len({v['rs'] for v in (hu, hl, hb, hx)}) == 1
        and len({round(v['kd'], 14) for v in (hu, hl)}) == 2,
        'r_s %.10f everywhere; k_D %.10f against %.10f' % (hu['rs'], hu['kd'], hl['kd']))
    #: ⛭⛭ `r8002`+60 — WHAT THE RETIREMENT OPENED, MEASURED RATHER THAN LEFT AS A SENTENCE.
    egot = {}
    for label, extra in (('YHE=literal, epoch computed', {'YHE': 'literal'}),
                         ('YHE=bbn, epoch computed', {'YHE': 'bbn'})):
        egot[label] = read(label, extra)
        if egot[label] is None:
            arm('the background builds for `%s`' % label, False)
            return 1
        print('    %-28s  Y_P %.10f   r_s %.10f   k_D %.10f'
              % (label, egot[label]['yp'], egot[label]['rs'], egot[label]['kd']))
    el, eb = egot['YHE=literal, epoch computed'], egot['YHE=bbn, epoch computed']
    arm('⓼ᵇ and with the literal epoch RETIRED (`r8002` ②) helium DOES reach the sound horizon -- '
        'through the epoch and only through it, because the crossing `r_s` is integrated to is read '
        'off a history helium moves. ⌗ *So `⓼`\'s separation is a statement about the sound SPEED, '
        'true at any fixed epoch, and NOT about `r_s` as the instrument now reports it; the two are '
        'different claims and this gate makes both of them.*',
        el['rs'] != eb['rs'] and hl['rs'] == hb['rs'],
        'computed epoch: %.10f against %.10f, %+.8f per cent; pinned: identical to the last bit'
        % (eb['rs'], el['rs'], 100.0 * (eb['rs'] / el['rs'] - 1.0)))
    arm('⓽ and THIS half of the gate can fail too: the two helium settings return two different '
        'damping scales, so a tree where the switch had been removed and they collapsed onto one '
        'would be caught here',
        abs(hu['kd'] / hl['kd'] - 1.0) > 1e-06,
        'they differ by %+.8f per cent' % (100.0 * (hu['kd'] / hl['kd'] - 1.0)))

    # ---------------------------------------------------------------- the photon normalisation
    #: ⛭⛭ r7992+60 at 69's RULING 2 (`r7991`): the deficit `r7990` ② found in `H(z)` is ONE
    #:   rounded literal, `OR = 4.15e-5/h^2`, which codes a photon density `0.18420456` per cent
    #:   below `omega_gamma` at the measured `T_CMB`.  `ORPHYS=1` forms it from the temperature
    #:   instead.  ⛭⛭ ADOPTED at `r7994+60`, at 69's order `r7994` ① and its ruling 1 of `r7993`:
    #:   it is now the DEFAULT, on the clause that nothing about the photon density depends on the
    #:   recombination history, which is the same clause that let helium land alone at `r7987`.
    #:   ⛔ *So what these arms assert is the pair the adoption REASONS FROM, not the presence of
    #:   the new default on its own: the default is the repaired instrument, and `ORPHYS=0` still
    #:   reaches the pre-repair one EXACTLY, so every row banked before `r7994` stays reproducible
    #:   from the command that made it.*
    pgot = {}
    for label, extra in (('ORPHYS unset', {}), ('ORPHYS=0', {'ORPHYS': '0'}),
                         ('ORPHYS=1', {'ORPHYS': '1'})):
        pgot[label] = read(label, extra)
        if pgot[label] is None:
            arm('the background builds for `%s`' % label, False)
            return 1
        print('    %-14s  Omega_r %.12e   N_eff %.10f   r_s %.10f'
              % (label, pgot[label]['orad'], pgot[label]['n_eff'], pgot[label]['rs']))
    pu, p0, p1 = pgot['ORPHYS unset'], pgot['ORPHYS=0'], pgot['ORPHYS=1']
    arm('⑩ the photon repair is ON by default and the pre-repair instrument stays exactly '
        'reachable: unset and `ORPHYS=1` agree on the radiation density, `N_eff`, `r_s` and `k_D` '
        'to the last bit, and `ORPHYS=0` differs from both on the radiation density',
        pu['orad'] == p1['orad'] and pu['n_eff'] == p1['n_eff']
        and pu['rs'] == p1['rs'] and pu['kd'] == p1['kd'] and pu['orad'] != p0['orad'],
        'Omega_r %.12e unset and on, %.12e off' % (pu['orad'], p0['orad']))
    arm('⑪ and the adopted default carries the repair at its measured size, raising the radiation '
        'density by `0.1845444965` per cent over `ORPHYS=0` while leaving `N_eff` at the '
        'reference`s value -- which is what makes it a photon normalisation and not another '
        '`N_eff` knob',
        abs(100.0 * (p1['orad'] / p0['orad'] - 1.0) - 0.1845444965) < 1e-09
        and abs(p1['n_eff'] - TARGET) < 1e-09,
        'Omega_r up %+.10f per cent, N_eff %.10f'
        % (100.0 * (p1['orad'] / p0['orad'] - 1.0), p1['n_eff']))
    arm('⑫ and THIS half can fail as well: the two settings return two different sound '
        'horizons, so a tree where the switch had been removed and they collapsed onto one '
        'would be caught here',
        p1['rs'] != p0['rs'] and abs(p1['rs'] / p0['rs'] - 1.0) > 1e-06,
        'r_s %.10f against %.10f, %+.8f per cent apart'
        % (p1['rs'], p0['rs'], 100.0 * (p1['rs'] / p0['rs'] - 1.0)))

    print('\n  %d arm(s) checked, %d failed' % (13, len(FAILS)))
    if FAILS:
        print('  ⛔ THE INSTRUMENT`S RADIATION, PHOTON OR HELIUM CONTENT IS NOT WHAT `r7981`, '
              '`r7987`, `r7991` AND `r7993` RULED.')
        return 1
    print('  the instrument carries N_eff = %.10f and Y_P = %.10f by default, at zero mass.'
          % (u['n_eff'], hu['yp']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
