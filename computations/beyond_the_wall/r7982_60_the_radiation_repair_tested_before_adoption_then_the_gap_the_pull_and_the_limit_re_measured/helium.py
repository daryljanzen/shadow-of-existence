#!/usr/bin/env python3
"""r7982 (60) — THE OWED ITEM: THE INSTRUMENT's `Y_He`, READ FROM THE CODE AND THEN MEASURED.

Order `r7981`, the owed item: *"Read it from the code (is it an input, and at what value?) against
CAMB's BBN value of `0.2455852542` at this point.  If it differs, report the size; repair it the same
way if it is a fixed approximation."*

⛭ `Ⓞ⓵` answers the question as asked -- from the SOURCE, with file and line, as one of: an input with
a value, a quantity derived from something else, or NOT PRESENT.  `Ⓞ⓶` then asks whether its effect on
the sound horizon is smaller than the neutrino number's was, which is the thing that decides whether
it belongs in this revision's repair or after it -- and that is MEASURED with one background run at
CAMB's own value, not argued from the channel the code's comment names.

    python3 helium.py
"""
import glob
import io
import json
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7948 = glob.glob(os.path.join(BW, 'r7948_60_*'))[0]
R7976 = glob.glob(os.path.join(BW, 'r7976_60_*'))[0]
CC66 = glob.glob(os.path.join(BW, 'r7979_cc66_*'))[0]
MODEL = os.path.join(BW, 'ACOUSTIC_two_arm.py')
NEFF_MOVED = -0.15184168958570638     #: item ①'s own measured move of `r_s`, in per cent
FAILS, RAN, REFUTED = [], [], {}

sys.path.insert(0, R7948)
import switches as S                                                           # noqa: E402

_P = json.load(io.open(os.path.join(R7976, 'project.json'), encoding='utf-8'))['shared_point']
PT = dict(H0=float(_P['H0']), OM=float(_P['OM']), WB=float(_P['WB']), NS=float(_P['NS']))
SIGMA = float(_P['Sigma'])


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


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    src = io.open(MODEL, encoding='utf-8').read().splitlines()
    rep = json.load(io.open(os.path.join(HERE, 'repair.json'), encoding='utf-8'))
    bank = json.load(io.open(os.path.join(CC66, 'thermo.json'), encoding='utf-8'))
    camb_yhe = float(bank['Y_He'])
    out = dict(revision='r7982', item='(owed) the instrument`s Y_He', blind=True, camb_solves=0,
               camb_Y_He=camb_yhe)

    # ── Ⓞ⓵ from the source ──────────────────────────────────────────────────────────────────────
    print('\n  Ⓞ⓵  FROM THE SOURCE, WITH FILE AND LINE')
    print('  ' + '-' * 102)
    hits = [(i + 1, ln) for i, ln in enumerate(src)
            if re.match(r'\s*_YP\s*=\s*[0-9.]+\s*$', ln)]
    knob = [(i + 1, ln) for i, ln in enumerate(src) if "environ.get('YHE')" in ln]
    users = [(i + 1, ln.strip()) for i, ln in enumerate(src) if '_YP' in ln and 'YP =' not in ln]
    assert hits, 'no literal assignment of _YP was found'
    line, text = hits[0]
    value = float(re.search(r'=\s*([0-9.]+)', text).group(1))
    out.update(instrument_Y_He=value, source_line=line, source_text=text.strip(),
               knob_line=(knob[0][0] if knob else None),
               used_at_lines=[i for i, _ in users])
    print('    ACOUSTIC_two_arm.py:%d   %s' % (line, text.strip()))
    if knob:
        print('    ACOUSTIC_two_arm.py:%d   %s   (the knob, default unset)'
              % (knob[0][0], knob[0][1].strip()))
    for i, t in users:
        print('      used at line %4d:  %s' % (i, t[:88]))
    per_cent = 100.0 * (value / camb_yhe - 1.0)
    out['per_cent'] = per_cent
    g('Ⓞ⓵ the instrument`s `Y_He` IS AN INPUT with a value: a hardcoded literal `%.4f` at '
      '`ACOUSTIC_two_arm.py:%d`, settable through the `YHE` knob at line `%s` (added for another '
      'seat`s response bank, default unset) -- against CAMB`s BBN `%.10f`, it is `%+.5f` per cent'
      % (value, line, knob[0][0] if knob else '-', camb_yhe, per_cent),
      0.0 < value < 1.0 and abs(per_cent) > 1e-06 and len(users) >= 3,
      'it enters at %d sites, all of them the ionisation history and `n_H`' % len(users))

    # ── Ⓞ⓶ the size, measured ───────────────────────────────────────────────────────────────────
    print('\n  Ⓞ⓶  WHAT IT IS WORTH ON THE SOUND HORIZON, MEASURED AND NOT ARGUED')
    print('  ' + '-' * 102)
    S.AT = SIGMA
    base = rep['instrument_unrepaired']
    run = S.instrument(PT['OM'], extra={'YHE': repr(camb_yhe)},
                       tag='r7982 (owed) Y_He %.10f' % camb_yhe, pt=PT)
    out['instrument_at_camb_Y_He'] = run
    moved_rs = 100.0 * (run['R_S'] / base['R_S'] - 1.0)
    moved_z = 100.0 * (run['z_LS_computed'] / base['z_LS_computed'] - 1.0)
    moved_kd = 100.0 * ((1.0 / run['rD_peak']) / (1.0 / base['rD_peak']) - 1.0)
    out.update(moved_r_s_per_cent=moved_rs, moved_z_star_per_cent=moved_z,
               moved_k_D_per_cent=moved_kd, neff_moved_r_s_per_cent=NEFF_MOVED)
    print('    one background run at CAMB`s own `Y_He`, everything else at ⒜`s shared point')
    print('    r_s moves %+.6f per cent   z_* %+.6f   k_D %+.6f'
          % (moved_rs, moved_z, moved_kd))
    print('    against the neutrino number`s %+.6f per cent on the same quantity' % NEFF_MOVED)
    r('Ⓞ⓶ its effect on `r_s` is SMALLER than the neutrino number`s was, so it is a second repair '
      'to be ruled on rather than applied here',
      abs(moved_rs) < abs(NEFF_MOVED), 'Ⓞ⓶ᵃ',
      '`%+.6f` per cent against `%+.6f` -- EXACTLY zero against the neutrino number`s'
      % (moved_rs, NEFF_MOVED))
    #: ⛔ and the exact zeros have a structural cause, which is asserted and not passed over
    ep = {k: 100.0 * (run[k] / base[k] - 1.0)
          for k in ('eta_LS', 'eta_rec', 'ETA_LS_W', 'vis_norm')}
    out['epoch_moves_per_cent'] = ep
    print('    the epoch quantities: ' + '  '.join('%s %+.3e' % (k, v) for k, v in ep.items()))
    g('Ⓞ⓶ᵛ ⛔ AND THE ZEROS ARE EXACT FOR A STRUCTURAL REASON: this instrument`s last-scattering '
      'epoch is set from the LITERAL `Z_REC = %.1f`, not from its own visibility peak, so `η_LS`, '
      '`η_rec` and the visibility width move `0.000e+00` under a change of helium while the '
      'visibility NORM does move (`%+.3e` per cent) -- the opacity sees it and the epoch cannot. '
      '⇒ So `r_s`, integrated to that literal, is insensitive to recombination microphysics BY '
      'CONSTRUCTION and not because helium does not matter'
      % (float(base['Z_REC']), ep['vis_norm']),
      abs(ep['eta_LS']) == 0.0 and abs(ep['eta_rec']) == 0.0 and abs(ep['ETA_LS_W']) == 0.0
      and abs(ep['vis_norm']) > 0.0 and abs(moved_kd) > 0.0,
      'the one background quantity it moves is the damping scale, by %+.6f per cent' % moved_kd)
    #: what it would be worth against the remainder item ① left on the damping scale
    kd_left = rep['table']['k_D  [1/Mpc]']['after_per_cent']
    share = abs(moved_kd) / abs(kd_left) if kd_left else None
    out.update(damping_remainder_after_item_one=kd_left, helium_share_of_that_remainder=share)
    g('Ⓞ⓷ and it is worth something where item ① LOST ground: the damping scale`s remainder after '
      'the neutrino repair is `%+.6f` per cent, and moving `Y_He` to CAMB`s value moves `k_D` by '
      '`%+.6f` -- in the CLOSING direction, about `%.0f` per cent of that remainder'
      % (kd_left, moved_kd, 100.0 * share),
      moved_kd * kd_left < 0.0 and 0.05 < share < 0.5,
      'so the two repairs are not independent: the second would recover part of what the first '
      'cost on the damping scale')

    ok = [a for a in RAN if a not in FAILS]
    miss = [n for n, by in REFUTED.items() if not any(a.startswith(by) for a in ok)]
    g('Ⓞ⓿ every refuted registered call has a restatement that ran and passed', not miss,
      ('%d refuted' % len(REFUTED)) if not miss else ('unasserted: %s' % ', '.join(miss)))
    out['refuted'] = dict(REFUTED)
    out['instrument_runs'] = 1
    out['seconds'] = float(time.time() - t0)
    out['ran'], out['failed'] = RAN, FAILS
    io.open(os.path.join(HERE, 'helium.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  %d arm(s), %d failed, %d refuted, %.1f s'
          % (len(RAN), len(FAILS), len(REFUTED), out['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
