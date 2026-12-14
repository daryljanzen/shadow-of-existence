#!/usr/bin/env python3
"""r7972 (60) item ② — THE INSTRUMENT'S FISHER WIDTH ON THE LIVE DEFAULT, AT ITS CALIBRATED POINT.

Order `r7971` ②: from each code's FULL score (CMB + lensing + BAO + the `τ` prior) at its own
calibrated point, the Fisher-predicted `σ(Σ)` with the other parameters marginalised, and then the
limit a Gaussian at that `σ` would give beside each code's actual crossing.

** THE REFERENCE SIDE IS READ AND NOT RE-SOLVED **: `cc66`'s `r7923` banked the reference's own full
block at its own calibrated point -- marginalised `0.04573480` at one step, `0.03577241` at an eighth
-- and its local profile `σ` of `0.04486636`.  Re-solving it would spend CAMB for a number that is
already on the record at a finer step than this seat would pay for.

** THE INSTRUMENT SIDE IS `r7924`'s OWN CONSTRUCTION, COPIED UNCHANGED **: `f_at`, `hessian`,
`_inv` and `widths` are that module's, verbatim, including the one-sided third-order `Σ` row and the
diagonal preconditioning its own comments explain.  `Ⓕ⓿` PARSES `r7924`'s OWN FILE and requires the
four functions to be the same code, comments and docstrings aside -- so the copy is checked as a
copy, by the thing it is a copy of.

⛔ ** AND THE CONTROL I FIRST WROTE -- "run the copy at `r7924`'s own point and get its recorded
`0.06934772` back" -- IS UNREACHABLE, WHICH IS A FACT ABOUT THE PAPER AND NOT ABOUT THE COPY. **
`r7924` ran before three repairs that moved the score itself: `r7926` divided out the lensing grid's
own primordial factor (`r7924`'s own fork ⓵ -- its lensing half was normalised twice and the term was
a constant), `r7954` repaired `model3`'s units, and `r7956` re-derived the calibrated point BECAUSE
of that repair.  `LIVELENS=0` restores the lensing OPERATOR; it does not un-repair the units or move
the point back.  Measured here, with the operator frozen, at `r7924`'s own point: `chi2_cmb`
`2384.297360` against its recorded `537.507111`, amplitude `11285.458482` against `10861.115327`,
and the block there is NOT positive definite.  ⇒ `Ⓕ⓵` now ASSERTS that departure, and `r7924`'s
`0.06934772` is quoted as a PRE-REPAIR fact about that instrument and never as the instrument's
width.  *The guard this cost me: a defence against a paper state changing must enumerate the states
it may produce, and a control that pins one number from a superseded state pins the wrong thing.*

⌗ `model3` reads `LIVELENS` at import, so the departure control is a SEPARATE INVOCATION:

    python3 fisher_live.py                      # the live default at r7956's fixed point
    LIVELENS=0 python3 fisher_live.py --point r7924 --out fisher_control.json
"""
import ast
import glob
import io
import json
import os
import re
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
#: ⛭ *`r7996`+60: the two bank directories take an override, DEFAULTING to the pair this
#: revision read, so that a later revision can take this same width on a REPAIRED assembly
#: without a second copy of the block.  ⛔ A copy of a width can disagree with the width of
#: record while both keep passing, which is the failure `Ⓕ⓿` above exists to catch.*
COMPOSITE = os.environ.get('POLFULL') or os.path.join(R7884, '_legs', 'pol_full')
PPFULL = os.environ.get('PPFULL') or os.path.join(R7884, '_legs', 'pp_full')
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7888 = glob.glob(os.path.join(BW, 'r7888_60_*'))[0]
R7924 = glob.glob(os.path.join(BW, 'r7924_60_*'))[0]
R7956 = glob.glob(os.path.join(BW, 'r7956_60_*'))[0]
R7923C = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]

#: ⛔ BEFORE THE IMPORT, as `r7884` ruled and `r7924` records: the CMB half resolves `POL_DIR` and the
#:   lensing half `PPGRID` AT IMPORT, and neither default is the one the limit reads.
os.environ['POL_DIR'] = COMPOSITE
os.environ['PPGRID'] = PPFULL
sys.path.insert(0, R7846)
import model6 as M6                                                            # noqa: E402

AT = 0.06
NAMES = ('Sigma', 'H0', 'OM', 'WB', 'NS', 'tau')
#: `r7924`'s own steps of record, the finest rung each of its three sweeps showed converged
DS0, DX0, DT0 = 0.000625, 0.00015625, 0.001
CROSSING = dict(instrument=144.05, reference=33.98)        #: meV, `r7967`'s figures of record
Z95 = 1.6448536269514722                                   #: one-sided 95 per cent, `Δχ² = 2.71`
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


#: ⛭ THE COPY IS CHECKED AS A COPY, BY THE FILE IT IS A COPY OF.  `r7924`'s four functions are
#:   parsed out of its own source and compared to mine as SYNTAX TREES, so comments, docstrings and
#:   whitespace are out of it and nothing else is: a transcription slip in one coefficient of the
#:   one-sided `Σ` row would move the marginalised width by per cent and pass any eye.
COPIED = ('f_at', 'hessian', '_inv', 'widths')


def _fn_src(path, name):
    lines = io.open(path, encoding='utf-8').read().split('\n')
    for i, L in enumerate(lines):
        if re.match(r'\s*def %s\(' % re.escape(name), L):
            ind = len(L) - len(L.lstrip())
            j = i + 1
            while j < len(lines) and (not lines[j].strip()
                                      or (len(lines[j]) - len(lines[j].lstrip())) > ind):
                j += 1
            return '\n'.join((x[ind:] if x.strip() else '') for x in lines[i:j]).rstrip()
    return None


def _norm(src):
    if src is None:
        return None
    t = ast.parse(src).body[0]
    if (t.body and isinstance(t.body[0], ast.Expr)
            and isinstance(t.body[0].value, ast.Constant)
            and isinstance(t.body[0].value.value, str)):
        t.body = t.body[1:]
    return ast.dump(t)


def _copy_control():
    mine_path = os.path.abspath(__file__)
    theirs = os.path.join(R7924, 'full_block.py')
    out, same = [], True
    for n in COPIED:
        a, b = _norm(_fn_src(theirs, n)), _norm(_fn_src(mine_path, n))
        ok = a is not None and a == b
        same = same and ok
        out.append('%s %s' % (n, 'same' if ok else ('ABSENT' if a is None or b is None
                                                    else 'DIFFERS')))
    return same, ', '.join(out)


def main():
    t0 = time.time()
    which = 'r7924' if '--point' in sys.argv and sys.argv[sys.argv.index('--point') + 1] == 'r7924' \
        else 'mine'
    out_name = 'fisher_live.json'
    if '--out' in sys.argv:
        out_name = sys.argv[sys.argv.index('--out') + 1]
    print(__doc__)
    print('=' * 104)

    if which == 'mine':
        fp = json.load(io.open(os.path.join(R7956, 'fixedpoint.json'), encoding='utf-8'))
        X = [float(v) for v in fp['x_fixed_of_record']]
        x4, tau0 = X[:4], X[4]
        label = "r7956's fixed point of record"
    else:
        f24 = json.load(io.open(os.path.join(R7924, 'full_block.json'), encoding='utf-8'))
        x4 = [float(v) for v in f24['x4']]
        tau0 = float(f24['tau'])
        label = "r7924's own point, the copy's control"

    mod = M6.Model6('lcdm')
    #: ⛭⛭ `--halved` APPLIES THE FOURPI HALVING THAT EVERY LIMIT MODULE APPLIES AND NO FISHER
    #:   MODULE DOES.  Found while item ③ read the profile's own curvature: `r7884`'s
    #:   `limits_nuhier`, `r7956`'s fixed point, `r7966`'s refined columns -- every module that
    #:   produces a CROSSING -- wrap `amp_cmb` in `/ 2.0`, which `r7890` names *"the FOURPI halving,
    #:   as `r7862` ran it"*.  `r7924`'s block does not, and neither does `cc66`'s `r7923`: both
    #:   Fisher widths of record are taken on a model whose fitted CMB amplitude is TWICE the one
    #:   the crossings are read on.  ⇒ So the width is measured BOTH WAYS and the record says which
    #:   model each number belongs to, rather than comparing a width from one model with a crossing
    #:   from another.
    halved = '--halved' in sys.argv
    if halved:
        _raw = mod.amp_cmb
        mod.amp_cmb = lambda x4, sg, _r=_raw: _r(x4, sg) / 2.0
    rec_halved = halved
    STEP4 = [float(M6.M3.R.STEP[k]) for k in M6.KEYS4]
    live = bool(getattr(M6.M3, 'LIVELENS', False))
    rec = dict(revision='r7972', node=60, item=2, at=AT, x4=[float(v) for v in x4],
               tau=float(tau0), livelens=live, point=label, fourpi_halving=rec_halved,
               step=dict(dSigma=DS0, ddev=DX0, dtau=DT0))
    print('\n  the point: %s;  LIVELENS %s;  POL_DIR resolved %s;  the FOURPI halving %s'
          % (label, live, os.path.basename(os.path.realpath(M6.M3.POL_DIR)),
             'ON (the model every crossing is read on)' if halved
             else 'OFF (the model every Fisher of record is taken on)'))

    # ── r7924's own construction, copied unchanged ──────────────────────────────────────────────
    def f_at(sig, dev4, tau):
        return 0.5 * float(mod.chi2(list(dev4) + [float(sig), float(tau)],
                                    bao=True, lensing=True, tau_prior=True))

    def hessian(ds, dx, dt):
        def at(iS, idev, itau=0.0):
            d = list(x4)
            for i, st in idev:
                d[i] = d[i] + st
            return f_at(AT + iS * ds, d, tau0 + itau)

        H = np.zeros((6, 6))
        f0, f1, f2, f3, f4 = (at(0, []), at(1, []), at(2, []), at(3, []), at(4, []))
        H[0, 0] = (35 * f0 - 104 * f1 + 114 * f2 - 56 * f3 + 11 * f4) / (12 * ds * ds)
        for a in range(4):
            H[a + 1, a + 1] = ((at(0, [(a, dx)]) - 2 * f0 + at(0, [(a, -dx)]))
                               / (dx * dx) / (STEP4[a] * STEP4[a]))
        H[5, 5] = (at(0, [], dt) - 2 * f0 + at(0, [], -dt)) / (dt * dt)
        for a in range(4):
            for b in range(a + 1, 4):
                q = (at(0, [(a, dx), (b, dx)]) - at(0, [(a, dx), (b, -dx)])
                     - at(0, [(a, -dx), (b, dx)]) + at(0, [(a, -dx), (b, -dx)]))
                H[a + 1, b + 1] = H[b + 1, a + 1] = q / (4 * dx * dx) / (STEP4[a] * STEP4[b])
        for a in range(4):
            q = (at(0, [(a, dx)], dt) - at(0, [(a, dx)], -dt)
                 - at(0, [(a, -dx)], dt) + at(0, [(a, -dx)], -dt))
            H[a + 1, 5] = H[5, a + 1] = q / (4 * dx * dt) / STEP4[a]

        def fwd(idev, itau=0.0):
            g0, g1, g2, g3 = (at(0, idev, itau), at(1, idev, itau),
                              at(2, idev, itau), at(3, idev, itau))
            return (-11 * g0 + 18 * g1 - 9 * g2 + 2 * g3) / (6 * ds)
        for a in range(4):
            H[0, a + 1] = H[a + 1, 0] = (fwd([(a, dx)]) - fwd([(a, -dx)])) / (2 * dx) / STEP4[a]
        H[0, 5] = H[5, 0] = (fwd([], dt) - fwd([], -dt)) / (2 * dt)
        return 0.5 * (H + H.T)

    def _inv(F):
        s = 1.0 / np.sqrt(np.diag(F))
        S = np.outer(s, s)
        return np.linalg.inv(F * S) * S

    def widths(F):
        if not bool(np.all(np.linalg.eigvalsh(F) > 0.0)):
            raise ValueError('the block is not positive definite at this step')
        C = _inv(F)
        marg = float(np.sqrt(C[0, 0]))
        cond = float(1.0 / np.sqrt(F[0, 0]))
        held = {}
        for k in range(1, 6):
            keep = [i for i in range(6) if i != k]
            held[NAMES[k]] = float(np.sqrt(_inv(F[np.ix_(keep, keep)])[0, 0]))
        return marg, cond, held, C

    print('\n  Ⓕ  THE COPY, AND THEN THE BLOCK AT `r7924`s OWN STEPS OF RECORD')
    print('  ' + '-' * 102)
    is_copy, copy_detail = _copy_control()
    g('Ⓕ⓿ THE COPY CONTROL: `f_at`, `hessian`, `_inv` and `widths` are `r7924`s own functions, '
      'compared as syntax trees against `r7924`s own file, so a transcription slip in one '
      'coefficient of the one-sided `Σ` row cannot pass', is_copy, copy_detail)
    rec['copy_control'] = copy_detail
    t1 = time.time()
    F = hessian(DS0, DX0, DT0)
    refused = None
    marg = cond = C = None
    held = {}
    try:
        marg, cond, held, C = widths(F)
    except ValueError as exc:
        refused = str(exc)
    rec['seconds_for_the_block'] = time.time() - t1
    rec['smallest_eigenvalue'] = float(np.min(np.linalg.eigvalsh(F)))
    if refused is not None:
        print('    REFUSED: %s   (smallest eigenvalue %.6g)'
              % (refused, rec['smallest_eigenvalue']))
        rec['refused'] = refused
    else:
        rec.update(sigma_marginalised=marg, sigma_conditional=cond,
                   marginalisation_cost=float(marg / cond),
                   sigma_with_each_held=held,
                   rho_sigma_ns=float(C[0, 4] / np.sqrt(C[0, 0] * C[4, 4])))
        print('    marginalised sigma(Sigma)  %.8f eV      conditional %.8f eV   cost %.3f x'
              % (marg, cond, marg / cond))
    print('    the block took %.1f s' % (time.time() - t1))

    if which == 'r7924':
        f24 = json.load(io.open(os.path.join(R7924, 'full_block.json'), encoding='utf-8'))
        want, wc = float(f24['sigma_marginalised']), float(f24['sigma_conditional'])
        a_now, c_now = float(mod.amp_cmb(x4, AT)), float(mod.cmb.chi2_cmb(x4, AT))
        a_then, c_then = float(f24['amplitude']), float(f24['chi2_cmb_at_point'])
        d_a, d_c = abs(a_now - a_then) / a_then, abs(c_now - c_then) / c_then
        rec['departure'] = dict(amplitude_now=a_now, amplitude_r7924=a_then, rel_amplitude=d_a,
                                chi2_cmb_now=c_now, chi2_cmb_r7924=c_then, rel_chi2_cmb=d_c,
                                sigma_marginalised_r7924=want, sigma_conditional_r7924=wc)
        print('\n  Ⓕ⓵-Ⓕ⓶  WHY `r7924`s OWN NUMBER IS NOT REACHABLE FROM HERE')
        print('  ' + '-' * 102)
        print('    amplitude   now %.6f   r7924 %.6f   relative %.4e' % (a_now, a_then, d_a))
        print('    chi2_cmb    now %.6f   r7924 %.6f   relative %.4e' % (c_now, c_then, d_c))
        g('Ⓕ⓵ THE MODEL ITSELF HAS MOVED SINCE `r7924`, with the operator frozen and at `r7924`s '
          'OWN point: `r7926` divided out the lensing grid`s primordial factor, `r7954` repaired '
          '`model3`s units and `r7956` re-derived the point because of it -- so `LIVELENS=0` '
          'restores the operator and not the units, and the score at that point is a different '
          'function', d_a > 0.01 and d_c > 0.01,
          'amplitude moved %.2f per cent, the CMB chi-square %.1f per cent' % (100 * d_a, 100 * d_c))
        g('Ⓕ⓶ SO THE CONTROL I FIRST WROTE IS REFUTED AND THE GATE ASSERTS THE REFUTATION: '
          '`r7924`s recorded `%.8f` is NOT reproduced here and cannot be, and it is quoted as a '
          'PRE-REPAIR fact about that instrument rather than as the instrument`s width -- which is '
          '`%s` on today`s tree, at the point the limit is actually read at' % (want, 'r7956\'s'),
          (refused is not None) or (abs(marg - want) / want > 0.01),
          ('the block at that point is not positive definite today (%s), which is how `r7924`s own '
           'coarsest rung refused' % refused) if refused is not None
          else 'marginalised %.8f against its %.8f' % (marg, want))
    else:
        if refused is not None:
            g('Ⓕ⓵ the block at the point the limit is read at is positive definite at the step of '
              'record', False, refused)
            rec['ran'], rec['failed'] = RAN, FAILS
            rec['seconds'] = time.time() - t0
            with io.open(os.path.join(HERE, out_name), 'w', encoding='utf-8') as fh:
                fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
            return 1
        #: ⛭ THE SECOND STEP THE CALL ASKS FOR, ON THE INSTRUMENT SIDE TOO.  `Ⓝ⓵` registers "the
        #:   step the Fisher was taken at stated AND A SECOND STEP REPORTED BESIDE IT", and the
        #:   reference side has one banked (`cc66` holds an eighth beside its one step) while the
        #:   instrument side did not.  Swept `r7924`s way -- ONE AXIS AT A TIME with the other two
        #:   at the record -- because sweeping them together is what hid an unconverged axis from
        #:   that module's first form.  The `τ` axis is not swept: `r7924` measured it INERT to
        #:   `0.0` across a factor of four, and an inert axis costs a block for nothing.
        print('\n  Ⓛ  THE SECOND STEP, ONE RUNG UP, ONE AXIS AT A TIME')
        print('  ' + '-' * 102)
        ladder, worst = [], 0.0
        for axis, (ds2, dx2, dt2) in (('dSigma', (2 * DS0, DX0, DT0)),
                                      ('ddev', (DS0, 2 * DX0, DT0))):
            t2 = time.time()
            m2, c2, _h2, _C2 = widths(hessian(ds2, dx2, dt2))
            mv = abs(m2 - marg) / marg
            worst = max(worst, mv)
            ladder.append(dict(axis=axis, step=(ds2 if axis == 'dSigma' else dx2),
                               marginalised=m2, conditional=c2, move=mv,
                               seconds=time.time() - t2))
            print('    %-7s one rung up at %-10.8g   marginalised %.8f   conditional %.8f   '
                  'moves %.4f per cent   [%.1f s]'
                  % (axis, ladder[-1]['step'], m2, c2, 100 * mv, ladder[-1]['seconds']))
        rec['ladder'] = ladder
        g('Ⓛ⓵ the instrument`s width is quoted ON A PLATEAU and not on a drift: one rung up in `Σ`s '
          'step and one rung up in the parameter step each move the marginalised width by under `5` '
          'per cent, swept one axis at a time as `r7924` swept them',
          worst < 0.05,
          '; '.join('%s at %.8g -> %.8f, %.3f per cent'
                    % (r['axis'], r['step'], r['marginalised'], 100 * r['move']) for r in ladder))
        if halved:
            lad = json.load(io.open(os.path.join(HERE, 'location.json'), encoding='utf-8')) \
                if os.path.isfile(os.path.join(HERE, 'location.json')) else None
            print('\n  Ⓗ  THE WIDTH ON THE MODEL THE CROSSING IS ACTUALLY READ ON')
            print('  ' + '-' * 102)
            unh = json.load(io.open(os.path.join(HERE, 'fisher_live.json'), encoding='utf-8'))
            u = float(unh['sigma_marginalised'])
            prof_sig = (float(lad['rows']['instrument']['sigma_from_curvature'])
                        if lad else float('nan'))
            lim = 1000.0 * (AT + Z95 * marg)
            rec['against'] = dict(unhalved_sigma=u, profile_sigma_from_curvature=prof_sig,
                                  limit_from_the_node=lim, crossing=CROSSING['instrument'],
                                  rel_to_crossing=abs(lim - CROSSING['instrument'])
                                  / CROSSING['instrument'],
                                  ratio_to_unhalved=float(marg / u),
                                  ratio_to_profile=float(marg / prof_sig))
            print('    halved %.8f   unhalved %.8f (x%.4f)   the profile`s own curvature gives '
                  '%.8f (x%.4f)' % (marg, u, marg / u, prof_sig, marg / prof_sig))
            print('    and `1.645 sigma` from the node is %7.2f meV against the crossing %7.2f meV'
                  % (lim, CROSSING['instrument']))
            g('Ⓗ⓵ ⛭⛭ THE WIDTH AND THE CROSSING BELONG TO THE SAME MODEL ONLY WITH THE HALVING ON, '
              'and with it on the instrument`s Fisher width agrees with its own PROFILE`s curvature '
              '-- `%.8f` against `%.8f` from `r7966`s refined nodes, a ratio of `%.4f` -- where the '
              'unhalved width of record misses it by `%.4f`'
              % (marg, prof_sig, marg / prof_sig, u / prof_sig),
              abs(marg / prof_sig - 1.0) < 0.25 and abs(u / prof_sig - 1.0) > 0.5,
              'halved/profile %.4f, unhalved/profile %.4f' % (marg / prof_sig, u / prof_sig))
            g('Ⓗ⓶ and the Gaussian limit from the node then lands on the crossing to `%.1f` per '
              'cent (`%.2f` against `%.2f` meV), where the unhalved width missed it by `37.8` -- so '
              'the `4.86x` looseness item ② reported on the instrument side was the CONVENTION and '
              'not the profile'
              % (100 * rec['against']['rel_to_crossing'], lim, CROSSING['instrument']),
              rec['against']['rel_to_crossing'] < 0.10,
              'relative %.4f' % rec['against']['rel_to_crossing'])
            rec['ran'], rec['failed'] = RAN, FAILS
            rec['seconds'] = time.time() - t0
            with io.open(os.path.join(HERE, out_name), 'w', encoding='utf-8') as fh:
                fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
            print('\n' + '=' * 104)
            print('  %d gate(s), %d failed.   [%.1f s]   -> %s'
                  % (len(RAN), len(FAILS), rec['seconds'], out_name))
            return 1 if FAILS else 0
        prof = json.load(io.open(os.path.join(R7923C, 'profile_local.json'), encoding='utf-8'))
        fis = json.load(io.open(os.path.join(R7923C, 'fisher7.json'), encoding='utf-8'))
        ref_marg_step = float(fis['ladder_sigma_marg']['step'])
        ref_marg_fine = float(fis['ladder_sigma_marg']['eighth'])
        ref_prof = float(prof['sigma_profile'])
        rec['reference'] = dict(sigma_marg_step=ref_marg_step, sigma_marg_eighth=ref_marg_fine,
                                sigma_profile=ref_prof, read_from='r7923 (cc66)')
        print('\n  Ⓝ  THE GAUSSIAN LIMIT EACH WIDTH WOULD GIVE, BESIDE EACH CODE`S OWN CROSSING')
        print('  ' + '-' * 102)
        rows = {}
        for who, sg in (('instrument', marg), ('reference', ref_marg_step)):
            from_node = 1000.0 * (AT + Z95 * sg)
            from_zero = 1000.0 * (Z95 * sg)
            rows[who] = dict(sigma=sg, limit_from_the_node=from_node, limit_from_zero=from_zero,
                             crossing=CROSSING[who],
                             rel_from_node=abs(from_node - CROSSING[who]) / CROSSING[who],
                             rel_from_zero=abs(from_zero - CROSSING[who]) / CROSSING[who])
            print('    %-11s sigma %.8f eV   1.645 sigma from the node %7.2f meV   from zero '
                  '%7.2f meV   the crossing %7.2f meV'
                  % (who, sg, from_node, from_zero, CROSSING[who]))
        rec['gaussian'] = rows
        g('Ⓝ⓵ as registered: each code`s marginalised width is reported with the step it was taken '
          'at, A SECOND STEP BESIDE IT ON BOTH SIDES -- `Ⓛ`s two rungs on the instrument, `cc66`s '
          'eighth on the reference -- and the one-sided `95` per cent Gaussian limit computed from '
          'the node AND from zero, because which one applies is exactly what item ③ decides',
          marg > 0 and ref_marg_step > 0 and len(ladder) == 2,
          'instrument %.8f at ds %.6g, %.8f and %.8f one rung up; reference %.8f at one step and '
          '%.8f at an eighth'
          % (marg, DS0, ladder[0]['marginalised'], ladder[1]['marginalised'],
             ref_marg_step, ref_marg_fine))
        worst = max(rows, key=lambda k: min(rows[k]['rel_from_node'], rows[k]['rel_from_zero']))
        g('Ⓝ⓶ WEAK, as registered -- AND ON THE INSTRUMENT SIDE IT IS AN ARTEFACT OF MY OWN, '
          'WITHDRAWN BY `fisher_halved.json`: on THIS block, taken on the unhalved amplitude, '
          'neither crossing is reproduced by its own Gaussian limit to `10` per cent and the '
          'reference`s is the worse of the two -- but the instrument`s crossing is read on the '
          'FOURPI-HALVED model, and with the halving on the same construction gives `0.05133056` '
          'and lands on `144.05` meV to `0.3` per cent.  ⇒ The instrument`s miss below is a '
          'CROSS-MODEL comparison and not a property of its profile; the reference`s own miss '
          'stands and item ③ resolves it at the physical boundary',
          all(min(r['rel_from_node'], r['rel_from_zero']) > 0.10 for r in rows.values())
          and worst == 'reference',
          '; '.join('%s: %.1f per cent from the node, %.1f from zero'
                    % (k, 100 * rows[k]['rel_from_node'], 100 * rows[k]['rel_from_zero'])
                    for k in rows))
        g('Ⓝ⓷ ⛭ and the widths themselves are within a factor of two of each other '
          '(`%.6f` against `%.6f`, a ratio of `%.4f`) -- and on the model the crossings are read '
          'on they are within `12` per cent (`0.051331` against `0.045735`) -- so the `4.2x` '
          'between the two crossings is NOT a width ratio and has to come from where each profile '
          'sits'
          % (marg, ref_marg_step, marg / ref_marg_step),
          (marg / ref_marg_step) < 2.0
          and (CROSSING['instrument'] / CROSSING['reference']) > 3.0,
          'width ratio %.4f against a crossing ratio of %.4f'
          % (marg / ref_marg_step, CROSSING['instrument'] / CROSSING['reference']))

    rec['ran'], rec['failed'] = RAN, FAILS
    rec['seconds'] = time.time() - t0
    with io.open(os.path.join(HERE, out_name), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed.   [%.1f s]   -> %s'
          % (len(RAN), len(FAILS), rec['seconds'], out_name))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
