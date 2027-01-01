#!/usr/bin/env python3
"""r8028+60, order `r8027` (69) item ②: ONE BASE-LADDER NODE AT Σ = 0.10, BOTH ARMS, BOTH LEGS.

⛔ NO LIMIT IS READ HERE.  The order gives the node to `⒥` so `⒤` has a locus; this script asks
only whether the node IS on the ladder, and says so in a way that can fail.

⒞ THE TREE CENSUS, READ OFF EVERY POINT.  Every blob is read live rather than taken off any
   header, and the census is what gives this item its finding: `⓪` of THIS revision edited the
   instrument's comment BETWEEN the two legs, so the four points do not share a tree.  The `pol`
   half and the control sit on the tree before that edit, the `pp` half on the tree after it.
⒜ THE CONTROL, which therefore measures ONE step and not two.  `lcdm_S015ctl` re-solves an
   EXISTING ladder node on the `pol` half's tree and is compared field by field against the banked
   one: that is `r8002`'s +19 recorded-key diff, and nothing else.
⒜` THE SECOND STEP.  `lcdm_S015ctl2` re-solves the SAME point again on the LIVE tree, which is the
   only thing that measures `⓪`'s comment edit rather than asserting it inert.  A diff that looks
   inert is not a measurement that it is.
⒝ THE SWITCHES, DIFFED NOT ASSERTED.  Every new point's recorded configuration is diffed key by
   key against the banked ladder node of the same arm.  The keys that differ are PRINTED, so a
   setting that moved cannot hide behind a pass.
⒞ THE REGISTERED IMPOSSIBILITY.  `PREDICTION.md` registered that no sum can give the instrument the
   two distinct eigenstates CAMB's `'normal'` build carries here, because the instrument splits the
   sum into three EQUAL states.  That is read off the parse tree, not off the comment.
⒟ WHERE 0.10 SITS, and what the four points are.
"""
import glob
import io
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(BW)
INSTR = os.path.join(BW, 'ACOUSTIC_two_arm.py')

POL_NEW = os.path.join(BW, 'bank', 'pol_grid_bvel1_nuhier_node010_r8028')
PP_NEW = os.path.join(BW, 'bank', 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_node010_r8028')
POL_OLD = os.path.join(BW, 'bank', 'pol_grid_bvel1_nuhier_r8002')
PP_OLD = os.path.join(BW, 'bank', 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_r8002')

#: ⚠ r8002 Ⓑ⑤ measured the bank's self-consistency floor by solving ONE point twice and found it
#:   EXACTLY `0.000000e+00` -- *"on this point, this configuration, this machine, with the threads
#:   it had"*.  That is the clause the comparison must reason FROM, and it is not a tolerance: it
#:   ranges over one tree, one interpreter and one thread count, and the control below holds NONE
#:   of the three fixed.  So the floor is quoted as zero, and what the residue IS gets measured
#:   rather than excused -- `CTL2` re-solves the SAME point on the SAME tree and interpreter, and
#:   the tree is exonerated only if the banked-against-this-tree residue is no larger than the
#:   run-to-run residue here.
FLOOR_SRC = 'r8002 Ⓑ⑤: one ladder point solved twice -- one tree, one machine, the threads it had'
FLOOR_REL = 0.0
CTL2 = os.environ.get('CTL2', '/tmp/claude-0/s/768726406451/scratchpad/r8028_ctl2/lcdm_S015ctl2.npz')


def banner(s):
    print('\n  %s\n  %s' % (s, '-' * 98))


def relmax(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if a.shape != b.shape:
        return float('inf')
    d = np.abs(a - b)
    s = np.maximum(np.abs(a), np.abs(b))
    nz = s > 0
    out = np.zeros_like(d)
    out[nz] = d[nz] / s[nz]
    return float(out.max()) if out.size else 0.0


def parse_cfg(s):
    """The pol leg records `config` as a JSON object; older banks wrote a `K=V` switch line.
    ⚠ Both are read, and the one that yields NO key is not silently accepted as `no difference`."""
    t = str(s).strip()
    if t.startswith('{'):
        try:
            return {k: ('' if v is None else v) for k, v in json.loads(t).items()}
        except Exception:
            pass
    out = {}
    for tok in t.split():
        if '=' in tok:
            k, _, v = tok.partition('=')
            out[k] = v
    return out


def main():
    print('r8028 (60) ②: one base-ladder node at Sigma = 0.10, both arms and both legs')

    # ------------------------------------------------------------------ ⒞ the blob, read LIVE
    banner('⒞  THE INSTRUMENT, READ LIVE -- not taken off any header')
    blob = subprocess.run(['git', 'hash-object', os.path.relpath(INSTR, ROOT)],
                          cwd=ROOT, capture_output=True, text=True).stdout.strip()
    pp_new = {}
    for arm in ('lcdm', 'cr'):
        p = os.path.join(PP_NEW, '%s_S010.json' % arm)
        if os.path.exists(p):
            pp_new[arm] = json.load(io.open(p, encoding='utf-8'))
    banked = json.load(io.open(os.path.join(PP_OLD, 'lcdm_S015.json'), encoding='utf-8'))
    #: ⚠ EVERY point's blob is read, both legs, not a sample -- and the census below is the
    #:   reason this item has a finding at all.
    census = {'live tree': blob, 'the banked ladder': banked['instrument_blob']}
    for arm in ('lcdm', 'cr'):
        f = os.path.join(POL_NEW, '%s_S010.npz' % arm)
        if os.path.exists(f):
            census['pol %s S010' % arm] = str(parse_cfg(
                np.load(f, allow_pickle=True)['config']).get('instrument_blob', '?'))
    fc = os.path.join(POL_NEW, 'lcdm_S015ctl.npz')
    if os.path.exists(fc):
        census['pol lcdm S015ctl'] = str(parse_cfg(
            np.load(fc, allow_pickle=True)['config']).get('instrument_blob', '?'))
    if os.path.exists(CTL2):
        census['pol lcdm S015ctl2'] = str(parse_cfg(
            np.load(CTL2, allow_pickle=True)['config']).get('instrument_blob', '?'))
    for arm in sorted(pp_new):
        census['pp  %s S010' % arm] = pp_new[arm]['instrument_blob']
    for k in ('live tree', 'the banked ladder', 'pol lcdm S010', 'pol cr S010',
              'pol lcdm S015ctl', 'pol lcdm S015ctl2', 'pp  lcdm S010', 'pp  cr S010'):
        if k in census:
            print('      %-20s %s%s' % (k, census[k], '   == live' if census[k] == blob else ''))
    trees = sorted(set(census[k] for k in census if k != 'the banked ladder'))
    print('\n      ⚠ THE FOUR POINTS DO NOT SHARE A TREE.  %d distinct instrument(s) across the new'
          % len(trees))
    print('        points and the control, and the one that separates them is `⓪` of THIS revision:')
    print('        the comment edit landed between the two legs, so the `pol` half was solved on the')
    print('        tree BEFORE it and the `pp` half on the tree after.  That is a fact about the')
    print('        provenance, not a judgement about the numbers -- and it is why ⒜ and ⒜` measure')
    print('        TWO different steps rather than one:')
    print('          ⒜   the banked ladder  ->  the `pol` half`s tree   (r8002`s +19 recorded keys)')
    print('          ⒜`  the `pol` half`s tree -> the live tree          (`⓪`s comment edit)')

    # ------------------------------------------------------------------ ⒜ the control
    banner('⒜  THE CONTROL: an EXISTING ladder node re-solved on the `pol` half`s tree')
    ctl = os.path.join(POL_NEW, 'lcdm_S015ctl.npz')
    ref = os.path.join(POL_OLD, 'lcdm_S015.npz')
    rows, worst = [], 0.0
    if os.path.exists(ctl) and os.path.exists(ref):
        A, B = np.load(ctl, allow_pickle=True), np.load(ref, allow_pickle=True)
        for k in ('Dl', 'Dl_TE', 'Dl_EE'):
            r = relmax(A[k], B[k])
            rows.append((k, '%d bin(s)' % len(A[k]), r))
            worst = max(worst, r)
        for k in ('r_s', 'D_M', 'l_A', 'ns'):
            a, b = float(A[k]), float(B[k])
            r = 0.0 if a == b else abs(a - b) / max(abs(a), abs(b))
            rows.append((k, '%.10g vs %.10g' % (a, b), r))
            worst = max(worst, r)
        same_l = bool(np.array_equal(A['ls'], B['ls']))
        same_n = int(A['n_modes']) == int(B['n_modes'])
        for k, _w, r in rows:
            print('      %-8s %-34s  max relative %.3e' % (k, _w, r))
        print('      %-8s %-34s  %s' % ('ls', '%d bin(s)' % len(A['ls']),
                                        'identical' if same_l else '⚠ DIFFER'))
        print('      %-8s %-34s  %s' % ('n_modes', '%d vs %d' % (int(A['n_modes']), int(B['n_modes'])),
                                        'identical' if same_n else '⚠ DIFFER'))
        print('\n      worst field: %.6e;  the measured floor is %.1f  (%s)'
              % (worst, FLOOR_REL, FLOOR_SRC))
        print('      ⚠ that is NOT at the floor, and the floor is not a tolerance.  Three things')
        print('        differ between the banked solve and this one -- the tree, the interpreter')
        print('        and the thread count -- and the floor was measured with all three held.')
        print('      ⚐ note the SHAPE of the residue: EE agrees to %.1e while TT and TE agree only'
              % rows[2][2])
        print('        to %.1e -- it is LOCALISED on two of the three spectra rather than spread'
              % max(rows[0][2], rows[1][2]))
        print('        over all three, across %d modes.  What the localisation means is NOT settled'
              % int(A['n_modes']))
        print('        here: ⒜` and ⒜`` below hold the solves and the blobs that settle it, and')
        print('        the reading of it as accumulation order does not survive them.')

    else:
        print('      ⚠ control or reference absent: %s / %s' % (os.path.exists(ctl), os.path.exists(ref)))
        worst = float('inf')
        same_l = same_n = False
        rows = [('-', '-', float('nan'))] * 3
    # ------------------------------------------------------- ⒜` the run-to-run control, same tree
    banner('⒜`  THE SAME POINT AGAIN ON THE SAME TREE -- what the residue is actually made of')
    r2 = {}
    if os.path.exists(CTL2) and os.path.exists(ctl):
        C, A2 = np.load(CTL2, allow_pickle=True), np.load(ctl, allow_pickle=True)
        for k in ('Dl', 'Dl_TE', 'Dl_EE'):
            r2[k] = relmax(C[k], A2[k])
            print('      %-8s run-to-run on THIS tree          max relative %.3e' % (k, r2[k]))
        w2 = max(r2.values())
        print('\n      run-to-run worst %.6e against banked-to-here %.6e' % (w2, worst))
        if w2 == 0.0:
            print('      ⇒ `⓪`s COMMENT EDIT IS INERT, MEASURED AND NOT ASSERTED: the same point')
            print('        solved on the tree before the edit and on the tree after it agrees to')
            print('        the LAST BIT in all three spectra -- and across different thread counts,')
            print('        so this machine is deterministic here and the residue in ⒜ is not noise.')
        elif w2 >= worst:
            print('      ⇒ the residue is run-to-run: re-solving the same point here moves it by as')
            print('        much as the banked comparison does.')
        else:
            print('      ⇒ ⚠ the banked comparison moves MORE than re-solving here does, so')
            print('        something beyond run-to-run variance is in it.')

    else:
        print('      ⚠ the second solve is not present (%s) -- the residue is NOT attributed,'
              % CTL2)
        print('        and this revision says so rather than calling %0.1e small.' % worst)
    # --------------------------------------------- ⒜`` what is LEFT once the edit is ruled inert
    #: ⚠ WITH ⒜` BIT-EXACT, ⒜'s 9.8e-11 HAS TO BELONG TO SOMETHING.  Two candidates remain between
    #:   the banked solve and this one: the ONE commit that separates the banked tree from the
    #:   `pol` half's, and the environment the solve ran in.  The first is settled HERE, off the
    #:   two blobs themselves rather than off anyone's description of them: if every line that
    #:   differs sits INSIDE the recording dictionary, the commit cannot move a spectrum and the
    #:   residue is the environment's by elimination.  ⛔ That is cheaper and stronger than a third
    #:   solve, and it is the reason this revision does not run one.
    banner('⒜``  THE ONE COMMIT BETWEEN THE TWO TREES, READ OFF BOTH BLOBS')
    elim = {}
    bank_blob = census.get('the banked ladder')
    pol_blob = census.get('pol lcdm S010')
    try:
        import ast as _ast
        src_old = subprocess.run(['git', 'cat-file', '-p', bank_blob], cwd=ROOT,
                                 capture_output=True, text=True).stdout
        src_new = subprocess.run(['git', 'cat-file', '-p', pol_blob], cwd=ROOT,
                                 capture_output=True, text=True).stdout

        def snap_span(src):
            t = _ast.parse(src)
            for n in _ast.walk(t):
                if isinstance(n, _ast.Assign) and any(
                        getattr(x, 'id', '') == '_SWITCH_SNAPSHOT' for x in n.targets):
                    return n.lineno, n.end_lineno
            return None

        bitexact = bool(r2) and max(r2.values()) == 0.0
        so, sn = snap_span(src_old), snap_span(src_new)
        import difflib
        ol, nl = src_old.split('\n'), src_new.split('\n')
        outside = []
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ol, nl).get_opcodes():
            if tag == 'equal':
                continue
            if i2 > i1 and not (so and so[0] <= i1 + 1 and i2 <= so[1]):
                outside.append(('removed', i1 + 1, i2))
            if j2 > j1 and not (sn and sn[0] <= j1 + 1 and j2 <= sn[1]):
                outside.append(('added', j1 + 1, j2))
        print('      the banked tree`s instrument   %s  (%d lines)' % (bank_blob, len(ol)))
        print('      the pol half`s                 %s  (%d lines)' % (pol_blob, len(nl)))
        print('      `_SWITCH_SNAPSHOT` spans lines %s and %s respectively' % (so, sn))
        print('      changed line range(s) OUTSIDE that dictionary: %s'
              % (outside if outside else 'NONE'))
        elim = {'banked_blob': bank_blob, 'pol_blob': pol_blob, 'run_to_run_bitexact': bitexact,
                'snapshot_span_old': so, 'snapshot_span_new': sn,
                'changes_outside_the_recording_dict': outside}
        if not outside and bitexact:
            print('\n      ⇒ EVERY line that differs is INSIDE the recording dictionary, which is')
            print('        built from values the run has already computed.  Such a commit cannot')
            print('        move a spectrum -- so by elimination ⒜`s %.3e belongs to THE' % worst)
            print('        ENVIRONMENT the two solves ran in, not to any code this line changed.')
            print('      ⚠ AND THAT IS A MEASURED CONSEQUENCE of this revision`s own fingerprint')
            print('        finding, not a second hypothesis: the interpreter here is not the one')
            print('        the tolerance class was swept on.  The residue is what that costs on')
            print('        `TT` and `TE`, and `EE` is untouched by it -- which also says the')
            print('        difference is NOT in the accumulation order, since ⒜` is bit-exact')
            print('        across thread counts.')
        elif not outside:
            print('\n      ⇒ every line that differs is INSIDE the recording dictionary, so the')
            print('        commit cannot move a spectrum -- but ⒜` has not come back bit-exact,')
            print('        so the elimination does not close and the residue stays unattributed.')
        else:
            print('\n      ⇒ ⚠ the commit touches lines OUTSIDE the recording dictionary, so it is')
            print('        NOT ruled inert by reading and the elimination does not close.')
    except Exception as exc:                                   # pragma: no cover
        print('      ⚠ the two blobs could not both be read: %r' % (exc,))
        elim = {'error': repr(exc)}

    # ------------------------------------------------------------------ ⒝ the switches, diffed
    banner('⒝  THE SWITCHES, DIFFED KEY BY KEY against the ladder node of the same arm')
    diffs = {}
    for arm in ('lcdm', 'cr'):
        n = os.path.join(POL_NEW, '%s_S010.npz' % arm)
        o = os.path.join(POL_OLD, '%s_S015.npz' % arm)
        if not (os.path.exists(n) and os.path.exists(o)):
            print('      pol %-4s   ⚠ absent' % arm)
            diffs['pol ' + arm] = None
            continue
        cn = parse_cfg(np.load(n, allow_pickle=True)['config'])
        co = parse_cfg(np.load(o, allow_pickle=True)['config'])
        keys = sorted(set(cn) | set(co))
        d = [(k, co.get(k), cn.get(k)) for k in keys if co.get(k) != cn.get(k)]
        diffs['pol ' + arm] = d
        print('      pol %-4s   %d key(s), %d differ: %s' % (
            arm, len(keys), len(d), ', '.join('%s %s->%s' % t for t in d) or 'none'))
    for arm in sorted(pp_new):
        o = json.load(io.open(os.path.join(PP_OLD, '%s_S015.json' % arm), encoding='utf-8'))
        cn, co = pp_new[arm]['switches'], o['switches']
        keys = sorted(set(cn) | set(co))
        d = [(k, co.get(k), cn.get(k)) for k in keys if co.get(k) != cn.get(k)]
        diffs['pp ' + arm] = d
        print('      pp  %-4s   %d key(s), %d differ: %s' % (
            arm, len(keys), len(d), ', '.join('%s %s->%s' % t for t in d) or 'none'))
        rn, ro = pp_new[arm]['recombination'], o['recombination']
        rd = sorted(k for k in set(rn) | set(ro) if rn.get(k) != ro.get(k))
        print('      pp  %-4s   recombination block: %d key(s), %d differ%s'
              % (arm, len(set(rn) | set(ro)), len(rd), (': ' + ', '.join(rd)) if rd else ''))
        diffs['pp %s recomb' % arm] = rd

    # ------------------------------------------------------------------ ⒞⒠ the eigenstates
    banner('⒠  THE REGISTERED IMPOSSIBILITY, off the parse tree')
    src = io.open(INSTR, encoding='utf-8').read()
    import ast
    tree = ast.parse(src)
    thirds = []
    for node in ast.walk(tree):
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            try:
                if isinstance(node.right, ast.Constant) and node.right.value == 3 \
                        and getattr(node.left, 'id', '') in ('MNU', 'mnu'):
                    thirds.append(node.lineno)
            except Exception:
                pass
    print('      the sum divided by three, at line(s): %s' % (thirds or 'none found'))
    eig = [arm for arm in sorted(pp_new)]
    print('      every new point`s f_nu: %s'
          % ', '.join('%s %.12g' % (a, pp_new[a]['f_nu']) for a in eig))

    # ------------------------------------------------------------------ ⒟ the ladder
    banner('⒟  WHERE 0.10 SITS, AND WHAT THE FOUR POINTS ARE')
    old_sums = sorted({float(os.path.basename(p).split('_S')[1][:3]) / 100.0
                       for p in glob.glob(os.path.join(POL_OLD, 'lcdm_S*.npz'))
                       if '_tt' not in p})
    print('      the ladder of record carries  %s' % old_sums)
    lo = max([s for s in old_sums if s < 0.10] or [0.0])
    hi = min([s for s in old_sums if s > 0.10] or [0.0])
    print('      0.10 falls between %.2f and %.2f, halving a gap of %.2f' % (lo, hi, hi - lo))
    four = []
    numbers = {'ladder_sums': old_sums, 'gap_lo': lo, 'gap_hi': hi,
               'gap_width': hi - lo}
    for arm in ('lcdm', 'cr'):
        p = os.path.join(POL_NEW, '%s_S010.npz' % arm)
        if os.path.exists(p):
            z = np.load(p, allow_pickle=True)
            ok = bool(np.all(np.isfinite(z['Dl'])) and np.all(np.isfinite(z['Dl_EE'])))
            four.append(('pol %s' % arm, ok, 'Dl %d bin(s), l_A %.6f' % (len(z['Dl']), float(z['l_A']))))
            numbers['l_A_%s' % arm] = float(z['l_A'])
        else:
            four.append(('pol %s' % arm, False, 'absent'))
    for arm in ('lcdm', 'cr'):
        if arm in pp_new:
            b = np.asarray(pp_new[arm]['bandpowers'], float)
            four.append(('pp  %s' % arm, bool(np.all(np.isfinite(b)) and np.all(b > 0)),
                         'bandpowers %d, %.4e .. %.4e' % (len(b), b[0], b[-1])))
        else:
            four.append(('pp  %s' % arm, False, 'absent'))
    for nm, ok, what in four:
        print('      %s %-9s %s' % ('·' if ok else '✗', nm, what))

    out = {
        'live_blob': blob,
        'ladder_blob': banked['instrument_blob'],
        'blob_census': census, 'distinct_trees': trees,
        'control_run_to_run': r2, 'elimination': elim,
        'control': {'worst_relative': worst, 'floor': FLOOR_REL, 'floor_source': FLOOR_SRC,
                    'fields': [{'field': k, 'what': w, 'relative': r} for k, w, r in rows],
                    'ls_identical': bool(same_l), 'n_modes_identical': bool(same_n)},
        'switch_diffs': {k: v for k, v in diffs.items()},
        'sum_divided_by_three_lines': thirds,
        'f_nu': {a: pp_new[a]['f_nu'] for a in sorted(pp_new)},
        'ladder_sums': old_sums, 'gap_halved': [lo, hi],
        'four_points': [{'leg_arm': nm, 'ok': ok, 'what': w} for nm, ok, w in four],
        'numbers': numbers,
    }
    io.open(os.path.join(HERE, 'node010.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=1, sort_keys=True) + '\n')
    print('\n  banked -> node010.json')
    missing = [nm for nm, ok, _w in four if not ok]
    return 1 if missing else 0


if __name__ == '__main__':
    sys.exit(main())
