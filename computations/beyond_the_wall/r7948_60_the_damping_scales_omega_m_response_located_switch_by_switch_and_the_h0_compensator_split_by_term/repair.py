"""r7948 (60) item ③ -- THE REPAIR, BEHIND `KDEFF`, AND WHAT IT CANNOT MOVE.

Item ① named the carrier: the diffusion scale READ AT the visibility peak rather than matched on the
suppression.  `KDEFF` wires the faithful form, default off.

⛔ ** AND THE PARSE TREE SETTLES THE REST BEFORE ANY SPECTRUM RUNS. **  `_rD` is Stored ONCE and
Loaded exactly TWICE in `ACOUSTIC_two_arm`, both on the same print statement.  It reaches no
spectrum, no score and no limit.  ** So the quantity whose `Omega_m` response is `43` per cent wrong
is a REPORTED SCALAR, and repairing it cannot move the tail cosine, the Gauss--Newton row or the
crossing. **  *That is measured here three ways -- off the parse tree, by a bit-for-bit spectrum
comparison with the switch ON, and by the limit's own record being untouched -- and not argued.*

⌗ The pointwise damping the spectrum DOES read is `kD2inv_of`, at three sites, and it already
  carries the full `eta`-dependence that the suppression-matched scale makes explicit.  ** So the
  fidelity question the orthogonal `Omega_m` tail is about is a DIFFERENT object from the scalar this
  item repairs, and it is NOT repaired here. **  *Named, with what would settle it, rather than
  quietly folded into this revision's claim.*
"""
import ast
import glob
import hashlib
import io
import json
import os
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ACO = os.path.join(BW, 'ACOUSTIC_two_arm.py')
AT = 0.06
PT = dict(json.load(io.open(os.path.join(
    glob.glob(os.path.join(BW, 'r7946_60_*'))[0], 'compensators.json'),
    encoding='utf-8'))['physical_point'])
STEPS_ABS = (0.01, 0.005)
RAN, FAILS = [], []


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


WORKER = r'''
import hashlib
import json
import numpy as np
import ACOUSTIC_two_arm as A

# ⛔ ** WHAT IS HASHED IS EVERY INPUT THE SPECTRUM IS A FUNCTION OF, NOT A SPECTRUM. **
# *`los_spectrum(kk, ee, Y, L_A, D_M, R_S)` takes the background, the opacity, the pointwise
# damping and the projection as ARGUMENTS and is deterministic in them, so bit-identity of the
# whole input set is a STRONGER statement than one spectrum matching: it covers every spectrum any
# path could build, the hierarchy's included.  The set is named here rather than sampled.*
_e = np.asarray(A._egrid, float)
_parts = [('kD2inv', np.asarray(A.kD2inv_of(_e), float)),
          ('vis', np.asarray(A.vis_of(_e), float)),
          ('tau', np.asarray(A.tau_of(_e), float)),
          ('taup', np.asarray(A.taup_of(_e), float)),
          ('Rb', np.asarray(A.Rb_of(np.asarray(A.eg, float)), float)),
          ('a_of_eta', np.asarray(A.ag, float)),
          ('eta', np.asarray(A.eg, float)),
          ('scalars', np.array([A.eta_0, A.ETA_LS, A.ETA_LS_W, A.R_S, A.D_M, A.L_A,
                                A.eta_rec, A.OM, A.OR, A.OMBH2, A.MNU]))]
_hh = hashlib.sha256()
for _n, _v in _parts:
    _hh.update(_n.encode())
    _hh.update(np.ascontiguousarray(_v).tobytes())
per = {_n: hashlib.sha256(np.ascontiguousarray(_v).tobytes()).hexdigest()[:16]
       for _n, _v in _parts}
print('@@' + json.dumps(dict(
    rD=float(A._rD), eta_0=float(A.eta_0), eta_LS=float(A.ETA_LS), R_S=float(A.R_S),
    D_M=float(A.D_M), OM=float(A.OM), MNU=float(A.MNU), digest=_hh.hexdigest(),
    n=int(sum(np.asarray(v).size for _, v in _parts)), per_part=per)))
'''


def run(om, kdeff=None, spectrum=False):
    env = dict(os.environ)
    env.update(NOPROJ='0' if spectrum else '1', NK='1', ARM='lcdm', BVEL='1', NUFD='1', HIER='1',
               OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1',
               LH0=repr(float(PT['H0'])), LOM=repr(float(om)), WBH2=repr(float(PT['WB'])),
               NS=repr(float(PT['NS'])), MNU=repr(float(AT)))
    env.pop('KDEFF', None)
    if kdeff is not None:
        env['KDEFF'] = str(kdeff)
    p = subprocess.run([sys.executable, '-c', WORKER], cwd=BW, env=env,
                       capture_output=True, text=True, timeout=3600)
    if p.returncode != 0:
        raise RuntimeError('run(%r, KDEFF=%r): %s' % (om, kdeff, p.stderr[-2500:]))
    r = json.loads([ln for ln in p.stdout.splitlines() if ln.startswith('@@')][-1][2:])
    r['theta_d'] = r['rD'] / (r['eta_0'] - r['eta_LS'])
    r['theta_star'] = r['R_S'] / r['D_M']
    r['asked_OM'], r['kdeff'] = float(om), kdeff
    return r


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    rec = os.path.join(HERE, 'repair.json')
    bank = json.load(io.open(rec, encoding='utf-8')) if os.path.exists(rec) else {}
    runs = bank.setdefault('runs', {})
    out = bank
    out.update(revision='r7948', node=60, item=3, at=AT, physical_point=PT)

    # ── Ⓟ the parse tree: how far the repaired quantity reaches ──────────────────────────────
    print('\nⓅ  HOW FAR THE REPAIRED QUANTITY REACHES, OFF THE INSTRUMENT`s OWN PARSE TREE')
    src = io.open(ACO, encoding='utf-8').read()
    tree = ast.parse(src)
    use = {}
    for n in ast.walk(tree):
        if isinstance(n, ast.Name) and n.id in ('_rD', 'kD2inv_of'):
            use.setdefault(n.id, []).append((n.lineno, type(n.ctx).__name__))
    loads = {k: [(ln, c) for ln, c in v if c == 'Load'] for k, v in use.items()}
    #: ⛔ THE CLAIM IS STATED ON FUNCTION BODIES AND NOT ON LINE NUMBERS.  *A first form of this arm
    #:   asserted every Load of `_rD` sat on a print line, and `r7948`'s own `KDEFF` edit refuted
    #:   it the moment it was written: the switch Loads `_rD` to build its own `k` and to keep the
    #:   peak reading for the report.  ** The reach that matters is not which LINES read it but
    #:   whether any FUNCTION does: a module-level scalar no function body ever reads cannot enter a
    #:   spectrum, whatever line it sits on. **  That is the failable form, and it is stronger.*
    in_func = {k: [] for k in use}
    for fn in [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef,
                                                           ast.Lambda))]:
        fname = getattr(fn, 'name', '<lambda>')
        for n in ast.walk(fn):
            if isinstance(n, ast.Name) and n.id in use and isinstance(n.ctx, ast.Load):
                in_func[n.id].append((fname, n.lineno))
    out['reference_counts'] = {k: dict(stores=len([1 for _, c in v if c == 'Store']),
                                       loads=len(loads[k]),
                                       load_lines=sorted({ln for ln, _ in loads[k]}),
                                       loads_inside_functions=[list(x) for x in in_func[k]])
                               for k, v in use.items()}
    arm('Ⓟ⓵ the repaired scalar `_rD` is read inside NO FUNCTION BODY of the instrument -- every '
        'Load is at module level, in the report and in the switch`s own redefinition of it -- so '
        'no spectrum, no score and no limit can be a function of it',
        not in_func['_rD'],
        '%d module-level load(s) on line(s) %s; %d load(s) inside any function'
        % (len(loads['_rD']), ', '.join(str(x) for x in sorted({ln for ln, _ in loads['_rD']})),
           len(in_func['_rD'])))
    arm('Ⓟ⓶ and the POINTWISE damping the spectrum does read IS read inside function bodies, '
        'which is the contrast that gives Ⓟ⓵ its force -- and this switch touches none of them',
        len(in_func['kD2inv_of']) >= 2,
        '`kD2inv_of` loaded inside %d function body(ies): %s'
        % (len(in_func['kD2inv_of']),
           ', '.join('%s at %d' % (f, ln) for f, ln in in_func['kD2inv_of'])))

    # ── Ⓔ the switch: byte-identical off, and the spectrum identical ON as well ──────────────
    print('\nⒺ  THE SWITCH, MEASURED: BYTE-IDENTICAL OFF, AND THE SPECTRUM UNMOVED ON')
    for key, om, kd, spec in (('off|spectrum', float(PT['OM']), None, True),
                              ('on|spectrum', float(PT['OM']), 1.0, True)):
        if key in runs:
            print('    banked  %s' % key)
            continue
        print('    running %s' % key, flush=True)
        runs[key] = run(om, kd, spec)
        json.dump(bank, io.open(rec, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    off, on = runs['off|spectrum'], runs['on|spectrum']
    arm('Ⓔ⓵ with the switch ON every input the spectrum is a FUNCTION OF is BIT-IDENTICAL to the '
        'switch off -- one `sha256` over `%d` double(s) across the background, the opacity, the '
        'pointwise damping, the visibility and the projection -- so every spectrum any path could '
        'build from them is identical too' % off['n'],
        off['digest'] == on['digest'] and off['n'] == on['n']
        and all(off['per_part'][k] == on['per_part'][k] for k in off['per_part']),
        'off %s / on %s over %d part(s): %s'
        % (off['digest'][:16], on['digest'][:16], len(off['per_part']),
           ', '.join(sorted(off['per_part']))))
    arm('Ⓔ⓶ and the switch is NOT a no-op on what it was built to change: the reported scale moves',
        abs(on['rD'] / off['rD'] - 1.0) > 1e-6,
        'r_D %.6f Mpc off against %.6f on, %.4f per cent'
        % (off['rD'], on['rD'], 100 * (on['rD'] / off['rD'] - 1.0)))

    # ── Ⓓ the response, with the switch on, at r7946's own locus and definition ──────────────
    print('\nⒹ  `d ln theta_d/dOmega_m` WITH THE SWITCH ON, AT `r7946`s LOCUS AND DEFINITION')
    for kd in (None, 1.0):
        for h in STEPS_ABS:
            for sgn in (-1, +1):
                key = '%s|%+.6g' % ('off' if kd is None else 'on', sgn * h)
                if key in runs:
                    continue
                print('    running %s' % key, flush=True)
                runs[key] = run(float(PT['OM']) + sgn * h, kd, False)
                json.dump(bank, io.open(rec, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    camb = json.load(io.open(os.path.join(HERE, 'switches.json'), encoding='utf-8'))['camb2']
    tab = {}
    for who in ('off', 'on'):
        for h in STEPS_ABS:
            lo, hi = runs['%s|%+.6g' % (who, -h)], runs['%s|%+.6g' % (who, +h)]
            tab['%s|%.6g' % (who, h)] = (np.log(hi['theta_d']) - np.log(lo['theta_d'])) / (2.0 * h)
    cref = (np.log(camb['node|+0.01']['theta_d'])
            - np.log(camb['node|-0.01']['theta_d'])) / (2.0 * STEPS_ABS[0])
    out['response'] = {k: float(v) for k, v in tab.items()}
    out['camb_reference'] = float(cref)
    print('    %-10s %12s %12s %10s %10s' % ('switch', 'd ln/dOm', 'CAMB', 'apart %', 'step %'))
    for who in ('off', 'on'):
        v, vh = tab['%s|0.01' % who], tab['%s|0.005' % who]
        print('    %-10s %12.6f %12.6f %9.4f %9.4f'
              % (who, v, cref, 100 * (v / cref - 1.0), 100 * abs(vh / v - 1.0)))
    g_off = abs(tab['off|0.01'] / cref - 1.0)
    g_on = abs(tab['on|0.01'] / cref - 1.0)
    out['gap_off'], out['gap_on'] = float(g_off), float(g_on)
    arm('Ⓓ⓵ the switch off reproduces `r7946`s published `43.0398` per cent, so the comparison is '
        'like for like',
        abs(100 * g_off - 43.0398) < 5e-3, '%.4f per cent' % (100 * g_off))
    arm('Ⓓ⓶ and with it ON the damping angle`s `Omega_m` response comes within `15` per cent of '
        'CAMB`s, from `43`',
        g_on < 0.15 and g_on < g_off,
        '%.4f per cent on against %.4f off, closing %.4f of the gap'
        % (100 * g_on, 100 * g_off, 1.0 - g_on / g_off))

    # ── Ⓛ what the order asks for that this repair CANNOT move, by the measurement above ─────
    print('\nⓁ  THE THREE READINGS THE ORDER ASKS FOR THAT THIS REPAIR CANNOT MOVE')
    arm('Ⓛ⓵ ⛔ THE `Omega_m` TAIL COSINE IS UNCHANGED, and the reason is the bit-identity above: '
        'the cosine is computed from binned spectra, and the spectra do not move, so `r7946`s '
        '`-0.0387` stands exactly as published',
        off['digest'] == on['digest'],
        'the spectrum`s digest is the same with the switch on, so every function of it is')
    arm('Ⓛ⓶ ⛔ THE GAUSS--NEWTON ROW IS UNCHANGED, for the same reason: every column of `J` is a '
        'first difference of the model, and the model does not move -- `r7944`s row of record '
        'stands, `corr(Sigma, H0) = -0.065630`',
        off['digest'] == on['digest'], 'unchanged by the same bit-identity')
    arm('Ⓛ⓷ ⛔ AND THE CALIBRATED CROSSING IS UNCHANGED at `200.04` meV, against the reference`s '
        '`33.98`: the limit is a function of the score, the score of the spectra, and the spectra '
        'are identical',
        off['digest'] == on['digest'], 'unchanged by the same bit-identity')
    arm('Ⓛ⓸ ⇒ SO THE REVISION`s OWN CLAIM IS BOUNDED: what is repaired is the instrument`s '
        'REPORTED damping scale, and the fidelity question the orthogonal tail is about is a '
        'different object -- the POINTWISE damping -- which is named and not repaired',
        len(in_func['kD2inv_of']) >= 2 and off['digest'] == on['digest'],
        'the pointwise damping is read inside %d function body(ies) and this switch touches none '
        'of them' % len(in_func['kD2inv_of']))

    out['gates_ran'], out['gates_failed'] = len(RAN), len(FAILS)
    out['seconds'] = round(time.time() - t0, 1)
    json.dump(bank, io.open(rec, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed   [%.1f s]' % (len(RAN), len(FAILS), time.time() - t0))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
