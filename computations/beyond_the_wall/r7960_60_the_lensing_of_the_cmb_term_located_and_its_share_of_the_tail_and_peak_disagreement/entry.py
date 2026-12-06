#!/usr/bin/env python3
"""r7960 (60) item ① -- WHERE LENSING ENTERS THE INSTRUMENT'S CMB SCORE, READ OFF THE CODE.

Order `r7959` asks for one of three verdicts, with file and line:
  (a) not at all, with the unlensed model scored against lensed data;
  (b) through an operator or template fixed at one cosmology (say which, and where);
  (c) live, responding to the parameters.

** THE VERDICT IS READ, NOT ASSERTED. **  Every leg below is taken either off the PARSE TREE of the
module in question -- so that a renamed argument or a new read cannot slip past -- or off the LIVE
objects the instrument builds.  Where a leg is a claim about absence (nothing applies lensing on the
generator's saved path) it is taken by TOKENISING the file and looking at every identifier, because
a `grep` cannot tell a comment from a name and the absence is exactly what is being claimed.

⌗ Item ④'s reads live here too, since they are reads of the same kind: which pieces a live lensing
  would need, which of them the tree already has, and which it does not.  The PRICING of item ④ is
  a measurement and sits in `cost.py`; nothing here times anything.
"""
import ast
import glob
import io
import json
import os
import sys
import tokenize

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R42 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R46 = glob.glob(os.path.join(BW, 'r7946_60_*'))[0]
R52 = glob.glob(os.path.join(BW, 'r7852_60_*'))[0]
R23C = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
OUT = os.path.join(HERE, 'entry.json')

#: the four parameters the CMB term is a function of, in the instrument's own basis
PARS4 = ('H0', 'OM', 'WB', 'NS')
#: the fiducial the operator is formed at, as `lensing_operator3.py` writes it
FIDUCIAL = dict(H0=67.40, OMBH2=0.02237, OM=0.3150, TAU=0.054, AS=2.1e-9, NS=0.965)

sys.path.insert(0, R46)
import compensators as CP                                                      # noqa: E402

M3, SC = CP.M3, CP.SC
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def tree(path):
    with io.open(path, encoding='utf-8') as fh:
        return ast.parse(fh.read(), filename=path)


def fn_of(path, want):
    for n in ast.walk(tree(path)):
        if isinstance(n, ast.FunctionDef) and n.name == want:
            return n
    raise SystemExit('%s: no function %r' % (path, want))


def names_in(node):
    """every identifier READ inside `node`, dotted reads collapsed to `a.b`"""
    out = set()
    for n in ast.walk(node):
        if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name):
            out.add('%s.%s' % (n.value.id, n.attr))
        elif isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load):
            out.add(n.id)
    #: drop the base name of any dotted read, so `A.OM` does not read as `A`
    return out - {d.split('.')[0] for d in out if '.' in d}


def identifiers(path):
    """every NAME token in the file -- comments and strings are not names"""
    out = set()
    with io.open(path, 'rb') as fh:
        for tok in tokenize.tokenize(fh.readline):
            if tok.type == tokenize.NAME:
                out.add(tok.string)
    return out


def assigned_consts(path, want):
    """the literal value of each module-level constant in `want`, off the parse tree"""
    got = {}
    for n in tree(path).body:
        if not isinstance(n, ast.Assign):
            continue
        tgts = n.targets[0]
        if isinstance(tgts, ast.Name) and tgts.id in want:
            try:
                got[tgts.id] = ast.literal_eval(n.value)
            except ValueError:
                pass
        elif isinstance(tgts, ast.Tuple) and isinstance(n.value, ast.Tuple):
            for t, v in zip(tgts.elts, n.value.elts):
                if isinstance(t, ast.Name) and t.id in want:
                    try:
                        got[t.id] = ast.literal_eval(v)
                    except ValueError:
                        pass
    return got


def lineno_of(path, needle, start=1):
    with io.open(path, encoding='utf-8') as fh:
        for i, line in enumerate(fh, 1):
            if i >= start and needle in line:
                return i
    return None


def main():
    print(__doc__)
    print('=' * 104)
    m3 = os.path.join(R42, 'model3.py')
    lop = os.path.join(R42, 'lensing_operator3.py')
    sct = os.path.join(R42, 'score_ttteee.py')
    ref = os.path.join(R23C, 'ref555_deg.py')
    gen = os.path.join(BW, 'ACOUSTIC_two_arm.py')
    out = dict(revision='r7960', node=60, item=1, fiducial=dict(FIDUCIAL),
               files=dict(model3=os.path.relpath(m3, BW), operator=os.path.relpath(lop, BW),
                          score=os.path.relpath(sct, BW), reference=os.path.relpath(ref, BW),
                          generator=os.path.relpath(gen, BW)))

    # ── Ⓛ⓵ the operator's arguments, and what its body can see ─────────────────────────────────
    print('\n  Ⓛ  THE OPERATOR AND ITS ONE ARGUMENT')
    print('  ' + '-' * 102)
    op = fn_of(m3, 'operators_at')
    args = [a.arg for a in op.args.args]
    body = names_in(op)
    leak = sorted(n for n in body if n in PARS4 or n in ('H0', 'OM', 'WB', 'NS', 'theta', 'x4'))
    out['operators_at'] = dict(line=op.lineno, args=list(args), reads=sorted(body), leaked=leak)
    print('    `operators_at` at %s:%d takes %r' % (out['files']['model3'], op.lineno, args))
    print('    it reads: %s' % ', '.join(sorted(body)))
    g('Ⓛ⓵ᵃ `operators_at` takes the SUM ALONE and its body reads no parameter of the four: so no '
      'leg of the CMB term`s lensing can respond to `H0`, `Omega_m`, `omega_b` or `n_s`',
      args == ['sum_ev'] and not leak,
      '%s:%d, args %r, leaked %r' % (out['files']['model3'], op.lineno, args, leak))

    bt = fn_of(m3, '_bin_through')
    bt_args = [a.arg for a in bt.args.args]
    out['_bin_through'] = dict(line=bt.lineno, args=list(bt_args))
    print('    `_bin_through` at %s:%d takes %r -- the operators arrive already formed'
          % (out['files']['model3'], bt.lineno, bt_args))
    g('Ⓛ⓵ᵇ the application site takes the operators as an ARGUMENT, so the only way a parameter '
      'could reach the lensing is through `operators_at`, which Ⓛ⓵ᵃ has just closed',
      bt_args[0] == 'ops' and 'ops' in names_in(bt),
      'args %r' % (bt_args,))

    #: every call to `operators_at` in the instrument, with the expression it is called on
    calls = []
    for n in ast.walk(tree(m3)):
        if (isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
                and n.func.id == 'operators_at'):
            calls.append(dict(line=n.lineno, arg=ast.unparse(n.args[0]) if n.args else None))
    out['operators_at_call_sites'] = calls
    for c in calls:
        print('      called at line %d on `%s`' % (c['line'], c['arg']))
    g('Ⓛ⓵ᶜ EVERY call site in the instrument passes a SUM and nothing else, so the verdict is a '
      'property of the module and not of one path through it',
      len(calls) >= 2 and all(c['arg'] in ('s', 'float(s)', '0.0', 'sum_ev') for c in calls),
      '%d call site(s): %s' % (len(calls), ', '.join('%d:%s' % (c['line'], c['arg'])
                                                     for c in calls)))

    # ── the fiducial the template is formed at ─────────────────────────────────────────────────
    print('\n  Ⓕ  THE ONE COSMOLOGY THE TEMPLATE IS FORMED AT')
    print('  ' + '-' * 102)
    consts = assigned_consts(lop, set(FIDUCIAL) | {'LMAX', 'DIV'})
    out['operator_constants'] = {k: consts.get(k) for k in sorted(set(FIDUCIAL) | {'LMAX', 'DIV'})}
    ln_h0 = lineno_of(lop, 'H0, OMBH2, OM =')
    ln_tau = lineno_of(lop, 'TAU, AS, NS =')
    out['operator_constant_lines'] = dict(H0_OMBH2_OM=ln_h0, TAU_AS_NS=ln_tau)
    for k in ('H0', 'OMBH2', 'OM', 'TAU', 'AS', 'NS'):
        print('      %-6s = %-12r (declared, %s:%s)'
              % (k, consts.get(k), out['files']['operator'],
                 ln_h0 if k in ('H0', 'OMBH2', 'OM') else ln_tau))
    same = all(abs(float(consts[k]) - float(FIDUCIAL[k])) <= 0.0 for k in FIDUCIAL)
    g('Ⓛ⓵ᵈ the template`s cosmology is six CONSTANTS at `%s:%s` and `:%s`, and they are the ones '
      'registered: `H0 67.40`, `omega_b h^2 0.02237`, `Omega_m 0.3150`, `tau 0.054`, `A_s 2.1e-09`,'
      ' `n_s 0.965`' % (out['files']['operator'], ln_h0, ln_tau),
      same, 'read %r' % ({k: consts.get(k) for k in ('H0', 'OMBH2', 'OM', 'TAU', 'AS', 'NS')},))

    sp = fn_of(lop, 'spectra_at')
    sp_args = [a.arg for a in sp.args.args]
    sp_reads = names_in(sp)
    out['spectra_at'] = dict(line=sp.lineno, args=list(sp_args), reads=sorted(sp_reads))
    g('Ⓛ⓵ᵉ the builder `spectra_at` also takes the SUM ALONE and reads those constants from module '
      'scope, which is what "fixed at one cosmology" means in the code rather than in prose',
      sp_args == ['sum_ev'] and {'H0', 'OMBH2'} <= sp_reads,
      '%s:%d, args %r' % (out['files']['operator'], sp.lineno, sp_args))

    # ── Ⓛ⓶ the operator is a real function of the sum ──────────────────────────────────────────
    print('\n  Ⓢ  THE OPERATOR IS NOT THE IDENTITY, AND IT DOES MOVE WITH THE SUM')
    print('  ' + '-' * 102)
    ls_r = np.asarray(M3._LS_R, float)
    scored = (ls_r >= 100.0) & (ls_r <= 1996.0)
    r0 = [np.asarray(v, float) for v in M3.operators_at(0.0)]
    r3 = [np.asarray(v, float) for v in M3.operators_at(0.30)]
    dev0 = dict(TT=float(np.max(np.abs(r0[0][scored] - 1.0))),
                EE=float(np.max(np.abs(r0[1][scored] - 1.0))),
                TE=float(np.max(np.abs(r0[2][scored]))))
    mov = dict(TT=float(np.max(np.abs(r3[0][scored] / r0[0][scored] - 1.0))),
               EE=float(np.max(np.abs(r3[1][scored] / r0[1][scored] - 1.0))),
               TE=float(np.max(np.abs(r3[2][scored] - r0[2][scored]))))
    out['operator_departure_from_identity_at_zero'] = dev0
    out['operator_move_zero_to_030'] = mov
    print('    %-4s %22s %22s' % ('', 'departure at Sum = 0', 'move 0 -> 0.30'))
    for k in ('TT', 'EE', 'TE'):
        print('    %-4s %22.6e %22.6e' % (k, dev0[k], mov[k]))
    g('Ⓛ⓵ᶠ the verdict is NOT (a): at `Sum = 0` the TT operator already departs from the identity '
      'by `%.4f` at its largest, so a lensing template IS applied to the instrument`s spectra'
      % dev0['TT'], dev0['TT'] > 1e-3 and dev0['EE'] > 1e-3,
      'TT %.6e, EE %.6e' % (dev0['TT'], dev0['EE']))
    g('Ⓛ⓶ the template`s ONE live argument is the sum and it is a real function of it: the TT ratio '
      'moves `%.4e` between `Sum = 0` and `Sum = 0.30`' % mov['TT'],
      mov['TT'] > 1e-4, 'TT %.6e, EE %.6e, TE %.6e' % (mov['TT'], mov['EE'], mov['TE']))

    # ── Ⓛ⓷ the two sides are different objects ────────────────────────────────────────────────
    print('\n  Ⓡ  WHAT EACH SIDE SCORES')
    print('  ' + '-' * 102)
    lensed_call, unlensed_call = [], []
    for n in ast.walk(tree(ref)):
        if isinstance(n, ast.Constant) and isinstance(n.value, str):
            if n.value == 'lensed_scalar':
                lensed_call.append(n.lineno)
            if n.value == 'unlensed_scalar':
                unlensed_call.append(n.lineno)
    out['reference_lensed_scalar_lines'] = sorted(set(lensed_call))
    out['reference_unlensed_scalar_lines'] = sorted(set(unlensed_call))
    print('    the reference asks CAMB for `lensed_scalar` at %s:%s and for `unlensed_scalar` '
          'nowhere (%r)' % (out['files']['reference'], out['reference_lensed_scalar_lines'],
                            out['reference_unlensed_scalar_lines']))
    xd = lineno_of(sct, 'X_DATA = ')
    out['data_vector_line'] = xd
    xd_src = None
    for n in tree(sct).body:
        if (isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)
                and n.targets[0].id == 'X_DATA'):
            xd_src = ast.unparse(n.value)
    out['data_vector_expr'] = xd_src
    print('    the data vector is `%s` at %s:%s -- the binned likelihood`s own, a LENSED sky'
          % (xd_src, out['files']['score'], xd))
    g('Ⓛ⓷ the two sides are NOT the same object: the reference scores CAMB`s `lensed_scalar` '
      'against the likelihood`s own binned data, while the instrument scores its spectra through a '
      'template fixed at one cosmology',
      bool(lensed_call) and not unlensed_call and xd_src is not None,
      'lensed_scalar at %r, unlensed_scalar at %r, data `%s`'
      % (out['reference_lensed_scalar_lines'], out['reference_unlensed_scalar_lines'], xd_src))

    # ── Ⓛ⓸ the bank is unlensed, taken as an ABSENCE over every identifier ─────────────────────
    print('\n  Ⓖ  THE GENERATOR`S SAVED SPECTRA CARRY NO LENSING')
    print('  ' + '-' * 102)
    ids = identifiers(gen)
    hits = sorted(n for n in ids if 'lens' in n.lower())
    out['generator_lensing_identifiers'] = hits
    out['generator_identifier_count'] = len(ids)
    print('    %d distinct identifiers in %s; those containing "lens": %r'
          % (len(ids), out['files']['generator'], hits))
    g('Ⓛ⓸ the bank is UNLENSED, and this is an absence taken over every NAME TOKEN in the '
      'generator rather than a `grep`: of its `%d` identifiers, NONE contains "lens", so no path '
      'through it -- saved or otherwise -- applies a lensing of any kind' % len(ids),
      not hits, '%d identifier(s) matched' % len(hits))

    pols = lineno_of(gen, 'POLSAVE: TT, EE and TE on')
    save = lineno_of(gen, 'Dl_EE=_pt[:, 0]')
    out['generator_polsave_lines'] = dict(write=save, report=pols)
    print('    the saved row is written at %s:%s and reported at :%s'
          % (out['files']['generator'], save, pols))

    # ── THE VERDICT ───────────────────────────────────────────────────────────────────────────
    verdict = 'b' if (not leak and args == ['sum_ev'] and dev0['TT'] > 1e-3 and not hits) else '?'
    out['verdict'] = verdict
    print('\n  ⛭  THE VERDICT: (%s) -- A TEMPLATE FIXED AT ONE COSMOLOGY, LIVE IN THE SUM ALONE'
          % verdict)
    g('Ⓛ⓵ THE VERDICT IS (b): lensing enters the instrument`s CMB term as a template formed at the '
      'six constants above, multiplicative for TT and EE and additive as a ratio to TT for TE, '
      'applied at `%s:%d` and formed at `%s:%d`; it is live in the SUM and in nothing else'
      % (out['files']['model3'], bt.lineno, out['files']['operator'], sp.lineno),
      verdict == 'b', 'verdict (%s)' % verdict)

    # ── item ④'s reads: which pieces exist, and which one does not ─────────────────────────────
    print('\n  Ⓒ  WHAT A LIVE LENSING WOULD NEED, AND WHICH PIECE THE TREE LACKS')
    print('  ' + '-' * 102)
    terms = os.path.join(R52, 'terms.py')
    t_ids = identifiers(terms)
    has_source = 'D2_inst' in t_ids
    has_project = 'project' in t_ids
    out['lensing_half'] = dict(file=os.path.relpath(terms, BW),
                               has_source_D2_inst=bool(has_source),
                               has_limber_projection=bool(has_project),
                               project_line=fn_of(terms, 'project').lineno if has_project else None)
    print('    the per-cosmology potential: `%s` -- source `D2_inst` %s, Limber `project` at :%s'
          % (out['lensing_half']['file'], 'present' if has_source else 'ABSENT',
             out['lensing_half']['project_line']))

    #: the piece that would be NEW: a lensing convolution of the unlensed spectra by `C_L^phiphi`.
    #: Claimed as an ABSENCE, so it is taken over every module on this line's own paths.
    roots = [R42, R46, R52, R23C, BW]
    seen, conv = set(), []
    for root in roots:
        for path in sorted(glob.glob(os.path.join(root, '*.py'))):
            if path in seen:
                continue
            seen.add(path)
            try:
                nm = identifiers(path)
            except (tokenize.TokenError, SyntaxError, UnicodeDecodeError):
                continue
            for cand in ('lensed_cls_from_cls', 'lens_cls', 'lensing_convolution',
                         'get_lensed_cls_with_spectrum', 'lensed_from_phi'):
                if cand in nm:
                    conv.append(dict(file=os.path.relpath(path, BW), name=cand))
    out['convolution_sites'] = conv
    out['modules_probed_for_a_convolution'] = len(seen)
    print('    a lensing CONVOLUTION of the unlensed spectra by `C_L^phiphi`: %d site(s) across '
          '%d module(s) probed' % (len(conv), len(seen)))
    g('Ⓒ⓵ the three pieces are named against existing code, and exactly ONE is missing: the '
      'per-cosmology `C_L^phiphi` exists (`%s`), the unlensed spectra exist (the bank the template '
      'is applied to), and a lensing CONVOLUTION exists NOWHERE on this line`s paths -- `%d` '
      'module(s) probed by identifier, `%d` site(s) found'
      % (out['lensing_half']['file'], len(seen), len(conv)),
      has_source and has_project and not conv,
      'source %s, projection %s, convolution sites %r' % (has_source, has_project, conv))

    out['failed'] = list(FAILS)
    out['ran'] = list(RAN)
    with io.open(OUT, 'w', encoding='utf-8') as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write('\n')
    print('\n' + '=' * 104)
    print('  %d check(s), %d failed -> %s' % (len(RAN), len(FAILS), os.path.basename(OUT)))
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
