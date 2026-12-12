# -*- coding: utf-8 -*-
"""r7988+60 — ① THE IONISATION HISTORY DIAGNOSED, ② HELIUM ADOPTED ALONE, RULING 4 MEASURED AND
REFUSED, AND RULING 2's LINE PUT IN THE FILE.

**COMPUTES: nothing physical.**  This driver measures the instrument and the ionisation module it
imports.  Every variant history is solved in `_history_worker.py` from the module's OWN Peebles
right-hand side with ONE mechanism changed at a time, and the module's own `tau = 1` crossing is
reproduced first so the variants are read against what the instrument runs.

**WHAT ① FOUND.**  The `1.0942` in `z` between this instrument's `tau = 1` and the reference's is
**not** the two-photon rate (`Lam2s` is RECFAST's own), **not** helium (it is already neutral at and
below the locus, and `tau` from today integrates only below it), **not** the solve's floor (worth
`0.002`), **not** the Saha start (worth `0.0004`, and the solve refuses to start where RECFAST
starts), and **not** RECFAST v1.5's further pieces (they move it the WRONG way by `+0.042`).  It is
the **effective recombination rate**: the live solve calls `_alpha_B_simple` while `alpha_B`, the
Pequignot fit RECFAST encodes, sits in the same file **called nowhere** — and as written that dead
function has the Pequignot parameters **transposed**, so wiring it moves `tau = 1` `+2.504` the
wrong way.  Wiring the fit **correctly** moves it `-0.205`, a fifth of the gap.  ⛔ `PREDICTION.md`'s
**S1 fires**: the epoch is NOT adopted, the literal stays with ruling 2's line, and the residual is
reported with what is missing.

    NODE=60 python3 <this file>
"""
import ast
import glob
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
CC66 = glob.glob(os.path.join(BW, 'r7979_cc66_*'))[0]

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


PT = json.load(io.open(os.path.join(CC66, 'thermo.json'), encoding='utf-8'))['point']


def worker(which, extra=None):
    env = dict(os.environ)
    env.update(ARM='lcdm', NOPROJ='1', NK='1', BVEL='1', NUFD='1', HIER='1',
               OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1',
               LH0=repr(float(PT['H0'])), LOM=repr(float(PT['Om'])),
               WBH2=repr(float(PT['ombh2'])), NS=repr(float(PT['ns'])),
               MNU=repr(float(PT['Sigma'])))
    for k in ('YHE', 'DNEFF'):
        env.pop(k, None)
    if extra:
        env.update({k: str(v) for k, v in extra.items()})
    p = subprocess.run([sys.executable, os.path.join(HERE, '_%s_worker.py' % which)],
                       cwd=BW, env=env, capture_output=True, text=True, timeout=5400)
    if p.returncode != 0:
        raise RuntimeError('%s worker: %s' % (which, p.stderr[-2000:]))
    return json.loads([ln for ln in p.stdout.splitlines() if ln.startswith('@@')][-1][2:])


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    src = io.open(MODEL, encoding='utf-8').read()
    tree = ast.parse(src)
    out = dict(revision='r7988', items='① and ② with rulings 1, 2 and 4', blind=True,
               camb_solves=0, point=PT)

    H = worker('history')
    V = worker('conversion', {'MNU': '0.06'})
    out['history'], out['conversion'] = H, V
    LIVE, VAR = H['live'], H['variants']
    Z0 = H['Z_CAMB_TAU1']

    # ============================================================ Ⓗ the history
    print('\n① THE IONISATION HISTORY — WHAT THE 1.09 IN z IS, MECHANISM BY MECHANISM')
    g('Ⓗ⓿ the reconstruction is faithful BEFORE any variant is read: it reproduces the module`s own '
      'tau = 1 crossing, solved on the module`s own `tau_of`, and its visibility peak exactly',
      H['live_reproduces_instrument'] and H['live_peak_reproduces_instrument'],
      'residual %+.3e in z; the instrument`s own crossing is %.10f'
      % (H['reconstruction_residual_in_z'], H['instrument_own_z_tau1']))

    g('Ⓗ① the live solve calls `_alpha_B_simple`, and `alpha_B` — the Pequignot fit RECFAST '
      'encodes — is DEFINED in the same file and called NOWHERE',
      H['live_coefficient_call'] and H['pequignot_defined']
      and H['pequignot_called_anywhere'] <= 0,
      'a named mechanism sits unwired beside the one in use')
    C3 = H['coefficients']['3000']
    g('Ⓗ② and the two differ by far more than a tenth at the temperature recombination happens: '
      'the file`s own `alpha_B` is %.4f times the live one at 3000 K'
      % (C3['file_alpha_B'] / C3['live_simple']),
      C3['file_alpha_B'] / C3['live_simple'] > 1.10,
      'live %.6e, file %.6e, RECFAST`s own %.6e'
      % (C3['live_simple'], C3['file_alpha_B'], C3['recfast_pequignot']))
    g('Ⓗ②ᵃ ⛔ BUT THE DEAD FUNCTION IS NOT A BETTER VERSION, IT IS A BROKEN ONE: it is %.4f times '
      'RECFAST`s own value where the LIVE one is %.4f times it, because its Pequignot parameters '
      'are TRANSPOSED — `-0.6166` is used as the denominator`s coefficient and the exponent is '
      'assembled as `-0.9052`, where the fit has `t^-0.6166 / (1 + 0.6703 t^0.53)`'
      % (C3['file_over_recfast'], C3['live_over_recfast']),
      C3['file_over_recfast'] > 1.5 and abs(C3['live_over_recfast'] - 1.0) < 0.05
      and '0.6166*t**0.5300' in ' '.join(H['file_alpha_B_source']),
      H['file_alpha_B_source'][0][:96])

    _mv = VAR['recfast_pequignot']['move_from_live']
    r('Ⓗ③ wiring the Pequignot fit moves tau = 1 by more than 0.3 in z',
      abs(_mv) > 0.3,
      'Ⓗ③ᵃ — it moves 0.205, a FIFTH of the gap, in the right direction; and wiring the file`s own '
      '`alpha_B` AS WRITTEN would have moved it +2.504, more than twice the gap, the WRONG way',
      'correct fit %+.7f, the file`s own %+.7f'
      % (_mv, VAR['file_alpha_B_as_written']['move_from_live']))
    g('Ⓗ③ᵃ the restatement, measured: the correct fit closes %.1f per cent of the gap and the '
      'file`s own version opens it to %.4f'
      % (100.0 * abs(_mv) / LIVE_GAP(VAR), VAR['file_alpha_B_as_written']['gap_to_camb']),
      0.15 < abs(_mv) / LIVE_GAP(VAR) < 0.25
      and VAR['file_alpha_B_as_written']['gap_to_camb'] > VAR['live_reference']['gap_to_camb'],
      'gap %+.7f -> %+.7f with the correct fit'
      % (VAR['live_reference']['gap_to_camb'], VAR['recfast_pequignot']['gap_to_camb']))

    _d9, _d11 = VAR['live_scaled_0p9']['move_from_live'], VAR['live_scaled_1p1']['move_from_live']
    g('Ⓗ④ the epoch is MONOTONE in the coefficient`s overall scale, and the sign is reported: '
      'scaling by 0.9 moves it %+.7f and by 1.1 moves it %+.7f, so a SMALLER rate recombines later '
      'and reaches tau = 1 LOWER' % (_d9, _d11),
      _d9 < 0.0 < _d11, 'opposite directions, as a monotone dependence requires')
    g('Ⓗ⑤ the gap is NOT the two-photon rate: `Lam2s` is %.7f per second here, RECFAST`s own value'
      % H['Lam2s'], abs(H['Lam2s'] - 8.2245809) < 1e-7, 'unchanged')
    g('Ⓗ⑥ the gap is NOT helium — and the reason is about WHICH STRETCH THE INTEGRAL RANGES OVER, '
      'not about helium: `tau` from today integrates only BELOW the locus it is read at, and helium '
      'is already neutral there (x_HeII is 0 at z = 1090 and 2.0e-09 at 1500, rising to 0.94 only '
      'by 2500). ⇒ *So helium`s electrons live ABOVE the locus and cannot move it, whatever their '
      'treatment — which is why four different helium treatments return the same epoch to the last '
      'bit, and that agreement is asserted from the fractions and not from the coincidence.*',
      float(H['x_HeII_at']['1090']) == 0.0 and float(H['x_HeII_at']['1500']) < 1e-8
      and float(H['x_HeII_at']['2500']) > 0.9
      and len({round(v['z_tau1'], 10) for v in H['helium_bounds'].values()}) == 1,
      'x_HeII: ' + json.dumps({k: ('%.3e' % v) for k, v in H['x_HeII_at'].items()}))
    g('Ⓗ⑦ the solve`s FLOOR is worth less than a hundredth of a redshift: moving it from 80 to 40 '
      'and to 20 moves tau = 1 by %+.7f and %+.7f'
      % (VAR['recfast_floor_z40']['z_tau1'] - VAR['recfast_pequignot']['z_tau1'],
         VAR['recfast_floor_z20']['z_tau1'] - VAR['recfast_pequignot']['z_tau1']),
      abs(VAR['recfast_floor_z20']['z_tau1'] - VAR['recfast_pequignot']['z_tau1']) < 0.01,
      'the optical depth accumulated there is a small fraction of unity')
    g('Ⓗ⑦ᵃ and the SAHA START is worth less still (%+.7f from 3000 to 4000) — while starting where '
      'RECFAST starts is NOT a change this file admits: at 6000 and at 10000 its own solve REFUSES, '
      'with its own message'
      % (VAR['recfast_start_z4000']['z_tau1'] - VAR['recfast_pequignot']['z_tau1']),
      abs(VAR['recfast_start_z4000']['z_tau1'] - VAR['recfast_pequignot']['z_tau1']) < 0.01
      and 'refused' in VAR['recfast_start_z6000'] and 'refused' in VAR['recfast_start_z10000'],
      VAR['recfast_start_z6000']['refused'][:80])
    g('Ⓗ⑦ᵇ and RECFAST v1.5`s OWN FURTHER PIECES — the fudge lowered to 1.125 and the double '
      'Gaussian in ln(1+z) — move it the WRONG WAY by %+.7f, so they do not close the residual '
      'either' % VAR['recfast_v1p5']['move_from_live'],
      VAR['recfast_v1p5']['move_from_live'] > 0.0,
      'gap %+.7f with v1.5 against %+.7f live'
      % (VAR['recfast_v1p5']['gap_to_camb'], VAR['live_reference']['gap_to_camb']))

    _after = VAR['recfast_pequignot']['gap_to_camb']
    r('Ⓗ⑧ the repair this seat can make from the physics in the file lands within 0.05 in z of the '
      'reference`s crossing', abs(_after) < 0.05,
      'Ⓗ⑧ᵃ — it lands at %+.7f, a fifth of the way, so PREDICTION.md`s stop S1 FIRES: the epoch is '
      'NOT adopted, the literal stays with ruling 2`s line, and what is missing is named' % _after,
      'gap after the repair %+.7f' % _after)
    g('Ⓗ⑧ᵃ the restatement: the ONE setting that WOULD land within 0.05 is the Pequignot shape with '
      'the 1.14 fudge REMOVED (%+.7f) — and that is NOT adopted, because RECFAST HAS the fudge and '
      'the reference runs RECFAST, so removing it is a knob tuned to the target and not physics. '
      '⇒ *The same refusal as ruling 2`s: a pin on the reference`s number, by another route.*'
      % VAR['recfast_no_fudge']['gap_to_camb'],
      abs(VAR['recfast_no_fudge']['gap_to_camb']) < 0.05,
      'and the scale that would land exactly is %.7f, a %.1f per cent reduction — the fudge`s own '
      'size with the opposite sign'
      % (H['scale_that_would_land_on_camb'],
         100.0 * (1.0 - H['scale_that_would_land_on_camb'])))
    out['stop'] = {'name': 'S1', 'fired': True,
                   'clause': 'the repaired crossing did not land within 0.05 in z',
                   'gap_after_repair': _after,
                   'epoch_adopted': False}
    g('Ⓗ⑨ and NOTHING of the history is wired into the instrument by this revision: the live '
      'coefficient is unchanged, so the pre-repair history is not merely reachable, it is what runs',
      H['live_coefficient_call'] and 'alpha_recfast' not in src,
      'the diagnosis is a measurement and not an adoption')

    # ============================================================ Ⓦ helium, ruling 1
    print('\n② HELIUM FROM NUCLEOSYNTHESIS, ADOPTED ALONE (ruling 1)')
    _yhe = [n for n in ast.walk(tree)
            if isinstance(n, ast.Assign) and n.targets
            and isinstance(n.targets[0], ast.Name) and n.targets[0].id == '_yhe']
    g('Ⓦ① the DEFAULT is the relation: the switch`s own read carries `bbn` as its default, off the '
      'parse tree', len(_yhe) == 1 and "'bbn'" in ast.unparse(_yhe[0].value),
      ast.unparse(_yhe[0]) if _yhe else 'not found')
    _keys = [n for n in ast.walk(tree)
             if isinstance(n, ast.Assign) and n.targets
             and isinstance(n.targets[0], ast.Name) and n.targets[0].id == '_yhe_k']
    g('Ⓦ② and the PRE-REPAIR row is reachable by a NAME and not only by a number: the normalised '
      'key admits `literal` and `coded` as well as the empty string, so a historical row is '
      'reproducible without retyping the value it used',
      len(_keys) == 1
      and all(w in src for w in ("'literal'", "'coded'")),
      'the clause the adoption reasons from is the old row`s reachability')
    # ⌗ MISLABELLED WHEN FIRST WRITTEN, and recorded rather than quietly renumbered: this arm
    #   carried the label `Ⓦ③`, which PREDICTION.md had already spent on the five-receipt bound.
    #   So the registered `Ⓦ③` went UNMEASURED while a different claim passed under its name --
    #   exactly the failure register-before-measure exists to prevent.  Ruling 2's deliverable was
    #   never a registered call, and it is declared unregistered here rather than given a number.
    g('Ⓦ (UNREGISTERED — ruling 2`s deliverable, not a registered call) ruling 2`s line is IN THE '
      'FILE, beside the literal it describes, and says the literal is a stand-in calibrated to the '
      'reference`s epoch rather than a computed quantity',
      'IS A STAND-IN CALIBRATED TO THE REFERENCE' in src
      and 'calibration and not a derivation' in src,
      'one comment block at `Z_REC`, as ruling 2 asked')

    # ---- the registered Ⓦ③, measured at last, and REFUTED ------------------------------------
    #   Tested on the one class the two enumerations cannot see: a receipt that reads a RECORD's
    #   line number into TODAY's file.  Both enumerations key on bytes and on names; this locus
    #   class keys on POSITION, so an edit anywhere ABOVE it moves every locus at once without one
    #   of them changing a character.  Measured from r7912's own record against today's file.
    _CONV = json.load(io.open(glob.glob(os.path.join(BW, 'r7912_60_*', 'convention.json'))[0],
                              encoding='utf-8'))
    _TREE = io.open(MODEL, encoding='utf-8').read().splitlines()
    _loci = _CONV['loci']
    _off = {k: (int(v['tree_line']), 1 + _TREE.index(v['text']))
            for k, v in _loci.items() if v['text'] in _TREE}
    _moved = sorted(k for k, (was, now) in _off.items() if was != now)
    _WID = os.path.join(ROOT, 'receipts', 'P15_CR_cosmology',
                        'P15_the_recorded_parameter_widths_carry_the_step_once_too_many_and_the_'
                        'bank_holds_the_total_matter_density.py')
    _wsrc = io.open(_WID, encoding='utf-8').read()
    r('Ⓦ③ the flip reddens at most the FIVE blob-keyed receipts already enumerated (the census, '
      'the composite, the recorded-parameter-widths, the `1p57` and the fitted-comb) and no sixth',
      not _moved,
      'Ⓦ③ᵃ — a SIXTH reddened, and it is this line`s own: the recorded-parameter-widths receipt`s '
      '`Ⓓ③` read today`s file AT r7912`s recorded LINE NUMBERS, which ruling 2`s ten-line note '
      'moved all of them at once. ⛔ The enumerations could NOT have caught it: they key on bytes '
      'and on names, and this class keys on POSITION. It is repaired here rather than routed, '
      'because the receipt is this line`s own',
      '%d of %d recorded loci no longer sit at their recorded line: %s'
      % (len(_moved), len(_loci),
         '; '.join('%s %d->%d' % (k, _off[k][0], _off[k][1]) for k in _moved)))
    g('Ⓦ③ᵃ and the repair is that the row no longer reads a line number at all: it keys on the '
      'located TEXT, requires each locus to stand EXACTLY ONCE so the address is one-to-one '
      'rather than assumed, and REPORTS the drift instead of asserting a place. ⌗ *Read off the '
      'receipt`s own source rather than its verdict, so a receipt passing for another reason '
      'would not satisfy this*',
      "TREE[int(v['tree_line']) - 1]" not in _wsrc
      and 'len(_where[k]) == 1' in _wsrc
      and all(_TREE.count(v['text']) == 1 for v in _loci.values()),
      'each of the %d loci stands exactly once in today`s file' % len(_loci))

    # ============================================================ Ⓥ ruling 4
    print('\nⓥ THE CONVERSION DERIVED, AND WHY IT IS NOT ADOPTED (ruling 4)')
    _3, _n = V['three_flavours'], V['N_eff_as_coded']
    g('Ⓥ⓿ the derivation uses NO literal from the reference: its inputs are the instrument`s own '
      'neutrino temperature, the degeneracy it carries and the Fermi-Dirac number integral, and '
      'that integral reproduces 3 zeta(3)/2 to %.1e'
      % abs(V['fd_number_integral_vs_3zeta3_over_2'] - 1.0),
      abs(V['fd_number_integral_vs_3zeta3_over_2'] - 1.0) < 1e-12
      and abs(V['N_EFF'] - 3.044) < 1e-12,
      'T_nu0 = %.14e eV, n per flavour = %.6e per cubic metre'
      % (V['T_nu0_eV'], V['n_one_flavour_per_m3']))
    g('Ⓥ① the derived value lands within half a per cent of the reference`s %.8f: instantaneous '
      'decoupling with three flavours gives %.6f (%+.6f per cent) and the instrument`s own N_eff '
      'carried on the NUMBER density gives %.6f (%+.6f per cent)'
      % (V['reference'], _3['eV_per_omnuh2'], _3['gap_to_reference_per_cent'],
         _n['eV_per_omnuh2'], _n['gap_to_reference_per_cent']),
      abs(_n['gap_to_reference_per_cent']) < 0.5,
      'the reference sits BETWEEN the two constructions the instrument admits')
    r('Ⓥ② it lands within 0.05 per cent, reproducing the reference`s construction',
      abs(_n['gap_to_reference_per_cent']) < 0.05,
      'Ⓥ②ᵃ — it does NOT, and the difference is a question about which convention is which: the '
      'reference carries non-instantaneous decoupling in the ENERGY density but NOT as a '
      'proportional enhancement of the NUMBER density, and neither construction this instrument '
      'admits is that',
      '%+.6f per cent' % _n['gap_to_reference_per_cent'])
    _coded_gap = 100.0 * (V['coded'] / V['reference'] - 1.0)
    g('Ⓥ②ᵃ ⛔ AND THE CONSEQUENCE IS THAT THE DERIVED VALUE IS NOT ADOPTED: the coded `93.14` sits '
      '%+.6f per cent from the reference while the derivation sits %+.6f per cent, so adopting the '
      'derivation would move the conversion AWAY by a factor of %.2f. ⇒ *Ruling 4`s premise — that '
      'the derivation is at least as good — fails, so it is reported and routed rather than obeyed '
      'or quietly skipped.*'
      % (_coded_gap, _n['gap_to_reference_per_cent'],
         abs(_n['gap_to_reference_per_cent'] / _coded_gap)),
      abs(_n['gap_to_reference_per_cent']) > abs(_coded_gap)
      and V['onu_expression'] == 'MNU / 93.14 / (H0 / 100) ** 2',
      'the instrument`s expression is unchanged: %s' % V['onu_expression'])
    out['conversion_adopted'] = False

    # ============================================================ Ⓡ the record
    print('\nⓡ THE RECORD')
    out['owed'] = {'cc66_item': '㉿⓵',
                   'what': "CAMB's x_e(z), tau(z) and g(z) with and without RECFAST's corrections",
                   'landed': bool(glob.glob(os.path.join(BW, 'r798*_cc66_*', '*xe*'))),
                   'this_sides_history_banked': os.path.exists(os.path.join(HERE,
                                                                            'histories.npz'))}
    g('Ⓡ① cc66`s history bank has NOT landed, so the redshift-by-redshift x_e comparison is OWED '
      'and is declared owed — and this side`s two histories are banked so that it is one '
      'subtraction when it arrives',
      (not out['owed']['landed']) and out['owed']['this_sides_history_banked'],
      json.dumps(out['owed'], ensure_ascii=False))
    out['refuted'] = REFUTED
    g('Ⓡ② the FOUR refuted calls are on the record with their restatements — three measured in '
      'the first pass, and Ⓦ③ added when the pre-sweep found the sixth receipt the bound denied',
      len(REFUTED) == 4, '; '.join(sorted(REFUTED)))

    out['arms_run'] = len(RAN)
    out['arms_failed'] = FAILS
    out['refuted_count'] = len(REFUTED)
    out['seconds'] = time.time() - t0
    io.open(os.path.join(HERE, 'history_and_helium.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=1, ensure_ascii=False, sort_keys=True))
    print('\n' + '=' * 104)
    print('  %d arms, %d failed, %d refuted, 0 CAMB solves, %.1f s'
          % (len(RAN), len(FAILS), len(REFUTED), out['seconds']))
    return 1 if FAILS else 0


def LIVE_GAP(VAR):
    return abs(VAR['live_reference']['gap_to_camb'])


if __name__ == '__main__':
    sys.exit(main())
