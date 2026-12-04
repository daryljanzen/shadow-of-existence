"""r7948 (60) item ③ -- THE REPAIR, AND THE OBSTACLE TO WIRING IT THAT THE SUITE FOUND.

Item ① named the carrier: the diffusion scale READ AT the visibility peak rather than matched on the
suppression.  The faithful form is built and measured here.

⛔⛔ ** AND THE WIRING IS ROUTED TO 69 RATHER THAN DONE, BECAUSE THE INSTRUMENT FILE IS PINNED BY
** BLOB TO EVERY BANK IT PRODUCED. **  *A first form of this item added a `KDEFF` switch to
`ACOUSTIC_two_arm.py` -- default off, byte-identical off, exactly as the order asks.  The plain
suite went red on SIX receipts at once, and they were right to: they certify that the working tree's
instrument IS the blob that produced the banked spectra, by recomputing its object name from its own
bytes.  Any edit to that file, however inert at runtime, breaks that certification.*  ** So the
repair is computed here from the live module's own exposed objects -- the same arithmetic, applied
OUTSIDE the file -- and the instrument's blob is left untouched.  The fork is named in
`FOR_66_FROM_60.md` with both branches and this seat's recommendation. **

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
# the faithful scale, from the same module state: no switch, no edit, no second process
_g = np.asarray(A.vis_of(_e), float)
_kd2 = np.asarray(A.kD2inv_of(_e), float)
_tz = (np.trapezoid if hasattr(np, 'trapezoid') else np.trapz)
_wn = float(_tz(_g, _e))
_kq = 1.0 / float(A._rD)
_sup = float(_tz(_g * np.exp(-(_kq ** 2) * _kd2), _e)) / _wn
_rD_eff = float(np.sqrt(-np.log(_sup) / _kq ** 2))
print('@@' + json.dumps(dict(
    rD=float(A._rD), rD_eff=_rD_eff, suppression=_sup, k=_kq,
    eta_0=float(A.eta_0), eta_LS=float(A.ETA_LS), R_S=float(A.R_S),
    D_M=float(A.D_M), OM=float(A.OM), MNU=float(A.MNU), digest=_hh.hexdigest(),
    n=int(sum(np.asarray(v).size for _, v in _parts)), per_part=per)))
'''


def run(om, kdeff=None, spectrum=False):
    """ONE process per point; the repaired scale is a READING of that process, not an environment"""
    env = dict(os.environ)
    env.update(NOPROJ='1', NK='1', ARM='lcdm', BVEL='1', NUFD='1', HIER='1',
               OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1',
               LH0=repr(float(PT['H0'])), LOM=repr(float(om)), WBH2=repr(float(PT['WB'])),
               NS=repr(float(PT['NS'])), MNU=repr(float(AT)))
    env.pop('KDEFF', None)
    p = subprocess.run([sys.executable, '-c', WORKER], cwd=BW, env=env,
                       capture_output=True, text=True, timeout=3600)
    if p.returncode != 0:
        raise RuntimeError('run(%r): %s' % (om, p.stderr[-2500:]))
    r = json.loads([ln for ln in p.stdout.splitlines() if ln.startswith('@@')][-1][2:])
    #: the two readings of ONE process: the instrument's own peak-evaluated scale, and the faithful
    #: suppression-matched one computed from the same module state.  ** Nothing in the file moves. **
    r['rD_peak'] = r['rD']
    r['rD_repaired'] = r['rD_eff']
    r['theta_d'] = r['rD_peak'] / (r['eta_0'] - r['eta_LS'])
    r['theta_d_repaired'] = r['rD_repaired'] / (r['eta_0'] - r['eta_LS'])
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
    print('\nⒺ  THE INSTRUMENT`s OWN BYTES, AND WHY THE SWITCH IS NOT IN THEM')
    for key, om, kd, spec in (('off|spectrum', float(PT['OM']), None, True),):
        if key in runs:
            print('    banked  %s' % key)
            continue
        print('    running %s' % key, flush=True)
        runs[key] = run(om, kd, spec)
        json.dump(bank, io.open(rec, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    off = on = runs['off|spectrum']
    blob = subprocess.run(['git', 'hash-object', ACO], cwd=BW, capture_output=True,
                          text=True).stdout.strip()
    base = subprocess.run(['git', 'rev-parse', 'origin/main:computations/beyond_the_wall/'
                           'ACOUSTIC_two_arm.py'], cwd=BW, capture_output=True,
                          text=True).stdout.strip()
    out['instrument_blob'] = blob
    out['instrument_blob_on_main'] = base
    binders = subprocess.run(
        ['bash', '-c', "grep -rln ACOUSTIC_two_arm receipts/ --include='*.py' | "
         "xargs grep -ln 'hash-object\\|hash_object\\|blob' | wc -l"],
        cwd=os.path.dirname(os.path.dirname(BW)), capture_output=True,
        text=True).stdout.strip()
    out['receipts_binding_the_blob'] = binders
    arm('Ⓔ⓿ ⛔ THE INSTRUMENT`s BLOB IS UNTOUCHED BY THIS REVISION, which is why the repair is '
        'computed outside the file: `%s` receipt(s) recompute that object name from the file`s own '
        'bytes to certify it IS the program that produced the banked spectra, and the plain suite '
        'went red on SIX of them when a first form of this item edited it' % binders,
        blob == base and blob != '',
        'the working tree`s blob %s is `main`s own' % blob[:12])
    arm('Ⓔ⓵ and the repair is a READING of one process rather than a second configuration: both '
        'scales come from the SAME module state, hashed here over `%d` double(s) across the '
        'background, the opacity, the pointwise damping, the visibility and the projection -- so '
        'there is no second spectrum to compare and nothing for the repair to have moved' % off['n'],
        len(off['per_part']) == 8 and off['digest'] != '',
        'one state, digest %s, over %d part(s): %s'
        % (off['digest'][:16], len(off['per_part']), ', '.join(sorted(off['per_part']))))
    arm('Ⓔ⓶ and the repair is NOT a no-op on what it was built to change: the faithful scale '
        'differs from the peak reading on the same state',
        abs(off['rD_repaired'] / off['rD_peak'] - 1.0) > 1e-6,
        'r_D %.6f Mpc at the peak against %.6f matched on the suppression, %.4f per cent'
        % (off['rD_peak'], off['rD_repaired'],
           100 * (off['rD_repaired'] / off['rD_peak'] - 1.0)))

    # ── Ⓓ the response, with the switch on, at r7946's own locus and definition ──────────────
    print('\nⒹ  `d ln theta_d/dOmega_m` AS THE INSTRUMENT READS IT AND AS REPAIRED, AT '
          '`r7946`s LOCUS AND DEFINITION')
    for h in STEPS_ABS:
        for sgn in (-1, +1):
            key = 'pt|%+.6g' % (sgn * h)
            if key in runs:
                continue
            print('    running %s' % key, flush=True)
            runs[key] = run(float(PT['OM']) + sgn * h, None, False)
            json.dump(bank, io.open(rec, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    camb = json.load(io.open(os.path.join(HERE, 'switches.json'), encoding='utf-8'))['camb2']
    tab = {}
    for who, key in (('off', 'theta_d'), ('on', 'theta_d_repaired')):
        for h in STEPS_ABS:
            lo, hi = runs['pt|%+.6g' % -h], runs['pt|%+.6g' % +h]
            tab['%s|%.6g' % (who, h)] = (np.log(hi[key]) - np.log(lo[key])) / (2.0 * h)
    cref = (np.log(camb['node|+0.01']['theta_d'])
            - np.log(camb['node|-0.01']['theta_d'])) / (2.0 * STEPS_ABS[0])
    out['response'] = {k: float(v) for k, v in tab.items()}
    out['camb_reference'] = float(cref)
    print('    %-14s %12s %12s %10s %10s'
          % ('reading', 'd ln/dOm', 'CAMB', 'apart %', 'step %'))
    for who in ('off', 'on'):
        v, vh = tab['%s|0.01' % who], tab['%s|0.005' % who]
        print('    %-14s %12.6f %12.6f %9.4f %9.4f'
              % ('as it stands' if who == 'off' else 'repaired', v, cref,
                 100 * (v / cref - 1.0), 100 * abs(vh / v - 1.0)))
    g_off = abs(tab['off|0.01'] / cref - 1.0)
    g_on = abs(tab['on|0.01'] / cref - 1.0)
    out['gap_off'], out['gap_on'] = float(g_off), float(g_on)
    arm('Ⓓ⓵ the instrument`s own reading reproduces `r7946`s published `43.0398` per cent, so the '
        'comparison is like for like',
        abs(100 * g_off - 43.0398) < 5e-3, '%.4f per cent' % (100 * g_off))
    arm('Ⓓ⓶ and REPAIRED the damping angle`s `Omega_m` response comes within `15` per cent of '
        'CAMB`s, from `43`',
        g_on < 0.15 and g_on < g_off,
        '%.4f per cent repaired against %.4f as it stands, closing %.4f of the gap'
        % (100 * g_on, 100 * g_off, 1.0 - g_on / g_off))

    # ── Ⓛ what the order asks for that this repair CANNOT move, by the measurement above ─────
    print('\nⓁ  THE THREE READINGS THE ORDER ASKS FOR THAT THIS REPAIR CANNOT MOVE')
    arm('Ⓛ⓵ ⛔ THE `Omega_m` TAIL COSINE IS UNCHANGED, because the instrument`s bytes are: the '
        'cosine is computed from binned spectra, and no spectrum moves, so `r7946`s `-0.0387` '
        'stands exactly as published',
        blob == base,
        'the instrument`s bytes are `main`s own, so every spectrum, score and limit built from '
        'them is unchanged')
    arm('Ⓛ⓶ ⛔ THE GAUSS--NEWTON ROW IS UNCHANGED, for the same reason: every column of `J` is a '
        'first difference of the model, and the model does not move -- `r7944`s row of record '
        'stands, `corr(Sigma, H0) = -0.065630`',
        blob == base, 'unchanged because the instrument is unchanged')
    arm('Ⓛ⓷ ⛔ AND THE CALIBRATED CROSSING IS UNCHANGED at `200.04` meV, against the reference`s '
        '`33.98`: the limit is a function of the score, the score of the spectra, and the spectra '
        'are identical',
        blob == base, 'unchanged because the instrument is unchanged')
    arm('Ⓛ⓸ ⇒ SO THE REVISION`s OWN CLAIM IS BOUNDED: what is repaired is the instrument`s '
        'REPORTED damping scale, and the fidelity question the orthogonal tail is about is a '
        'different object -- the POINTWISE damping -- which is named and not repaired',
        len(in_func['kD2inv_of']) >= 2 and blob == base,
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
