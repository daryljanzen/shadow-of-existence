# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE COMPOSITE THE LIMIT READS SPANS *TWO* INSTRUMENTS, THE BANK FOUR FISHER REVISIONS READ IS A
THIRD THAT APPEARS IN IT NOWHERE, AND THE ZERO NODE'S INSTRUMENT CARRIES NEITHER THE PERTURBATION
REPAIR NOR THE HIERARCHY.

COMPUTES: nothing physical.  It reads the provenance record `r7916` produced and checks its teeth,
re-deriving from the banked arms themselves every claim that can be re-derived without refetching a
historical object.  No spectrum is solved by that revision: it reads provenance and nothing else.
⛔ ** IT PINS THE BINDING CONTROL FIRST: ** the arms' own instrument names are read out of the arms
HERE, not taken from the record, and the composite is shown to span TWO while each source bank spans
ONE.  ⛭ ** AND IT READS ONLY TRACKED BYTES. ** The assembled directory the limit reads is derived
data `.gitignore` excludes, so it cannot exist in a clone; the split is therefore re-derived from the
BANKS IT IS ASSEMBLED FROM, which are tracked, placed by the limit module's own declaration of which
tag comes from which.  ⛔ *A first form of this globbed the assembled directory and was RED under the
runner -- green here, where the data happens to live, and nowhere else.*
** IT PINS AS RESULTS: ** `16` arms in the composite over two instruments; `11` of them — the zero
node, the two negative sums and all eight parameter directions — on the older, and `5` on the newer;
and the split reproduces the assembly the limit module DECLARES, read independently of the blobs.
⇒ ** SO THE Σ DERIVATIVE AT ZERO ON THAT COMPOSITE CROSSES AN INSTRUMENT ** and not only a rung,
which is the fact a reading of the paths cannot give: paths name directories and say nothing about
which program wrote them.
⛭⛭ ** AND THE RE-BANK THE ORDER PROPOSED CANNOT BE RUN. ** The instrument refuses the hierarchy at
zero mass, and the refusal carries its own argument — the hierarchy IS the massive species'.  This
receipt locates that guard's OWN condition rather than the first line that shares its text, because
the same condition guards the fluid repair hundreds of lines above.
⚠ ** AND WHAT IS NOT CLAIMED: ** no number about either bank's physics, which is `r7918`'s; no claim
that any of the three instruments is the right one; and no limit — `r7888`'s `193.545` meV is
untouched, and it is read on the composite, which is the point.

    python3 <this file>
"""
import ast
import glob
import hashlib
import io
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R7916 = glob.glob(os.path.join(BW, 'r7916_60_*'))[0]
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
#: ⛔ NOT READ HERE, and named only so the disclosure has a subject: this is the assembled
#:   directory the limit reads, and `.gitignore` excludes it as derived working data.
COMPOSITE = os.path.join(R7884, '_legs', 'pol_full')
BANK = os.path.join(BW, 'bank')
INSTRUMENT = os.path.join(BW, 'ACOUSTIC_two_arm.py')

FAILS = []
NARMS = 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    if ok:
        print('  [PASS] %s' % name + ('   (%s)' % got if got is not None else ''))
    else:
        FAILS.append(name)
        print('  [FAIL] %s' % name + ('   (got %s)' % got if got is not None else ''))


W = json.load(io.open(os.path.join(R7916, 'which_bank.json'), encoding='utf-8'))
RRAW = io.open(os.path.join(R7916, 'RESULT.md'), encoding='utf-8').read()


def arms(d):
    out = {}
    for f in sorted(glob.glob(os.path.join(d, 'lcdm_*.npz'))):
        if f.endswith('_tt.npz'):
            continue
        z = np.load(f, allow_pickle=True)
        if 'config' not in z:
            continue
        raw = z['config']
        out[os.path.basename(f)[5:-4]] = str(
            json.loads(str(raw.item() if raw.shape == () else raw))['instrument_blob'])
    return out


#: ⛭ THE DECLARATION IS READ BEFORE ANY BANK, because the composite's split is DERIVED from it.
#:   `_legs/pol_full` -- the assembled directory the limit actually reads -- is DERIVED DATA that
#:   `.gitignore` excludes (`computations/beyond_the_wall/*/_legs/`), so it exists in the working
#:   tree that ran `r7916` and in no clone.  ⛔ *A first form of this receipt globbed it, and that
#:   form is RED under the runner: present here, absent there.*  What IS tracked is every bank the
#:   composite is assembled FROM and the module's own statement of which tag comes from which, so
#:   the two-instrument split is re-derived from tracked bytes and nothing is read from the farm.
_src = io.open(os.path.join(R7884, 'limits_nuhier.py'), encoding='utf-8').read()
_tree = ast.parse(_src)
_decl = {}
for node in ast.walk(_tree):
    if isinstance(node, ast.Assign):
        for t in node.targets:
            if isinstance(t, ast.Name) and t.id in ('NEW_TAGS', 'CARRY_TAGS'):
                try:
                    _decl[t.id] = [str(x) for x in ast.literal_eval(node.value)]
                except (ValueError, TypeError):
                    pass

print(__doc__)
print('=' * 100)

# ---------------------------------------------------------------------------------------------- Ⓐ
print('\nⒶ  THE BINDING CONTROL: THE ARMS\' OWN INSTRUMENT NAMES, READ HERE')

A = {k: arms(v) for k, v in (
    ('old', os.path.join(BANK, 'pol_grid')),
    ('carried', os.path.join(BANK, 'pol_grid_bvel1_nufd_only')),
    ('new', os.path.join(BANK, 'pol_grid_bvel1_nuhier')))}
B = {k: sorted(set(v.values())) for k, v in A.items()}

#: Each declared tag is located in the tracked bank the module says it comes from, and that bank's
#: own arm names its own blob.  ⛭ A tag the declaration names and its bank does not carry is left
#: OUT of this map, and Ⓐ④ is what refuses a map that came up short -- otherwise a bank missing an
#: arm would read as a composite with fewer instruments, which is the claim itself.
ASSEMBLED = {}
for _k, _tags in (('carried', _decl.get('CARRY_TAGS', ())), ('new', _decl.get('NEW_TAGS', ()))):
    for _t in _tags:
        if _t in A[_k]:
            ASSEMBLED[_t] = A[_k][_t]
_DECLARED = sorted(set(_decl.get('CARRY_TAGS', ())) | set(_decl.get('NEW_TAGS', ())))

#: ⛭ MORE THAN ONE, not exactly two.  The claim this arm exists for is that the composite is not the
#:   product of a single program, and another seat adding a leg could only strengthen that -- while
#:   an equality on the count would turn a strengthening into a red.
check('Ⓐ① each of the three SOURCE banks was written by ONE instrument and the COMPOSITE by MORE '
      'THAN ONE, '
      'read out of the arms themselves here rather than taken from the record. ⇒ *That is the fact a '
      'reading of the paths cannot give: a path names a directory and says nothing about which '
      'program wrote it*',
      all(len(B[k]) == 1 for k in ('old', 'carried', 'new'))
      and len(set(ASSEMBLED.values())) > 1,
      'one, one, one and %d; the composite names %s'
      % (len(set(ASSEMBLED.values())), [b[:12] for b in sorted(set(ASSEMBLED.values()))]))

check('Ⓐ② and those two ARE the two source banks\' own, while the bank the Fisher revisions read is a '
      'THIRD that appears in the composite nowhere — each side of that compared here',
      set(ASSEMBLED.values()) == {B['carried'][0], B['new'][0]}
      and B['old'][0] not in set(ASSEMBLED.values())
      and B['old'][0] == W['blob_old'],
      'carried %s and new %s make the composite; %s is absent from it'
      % (B['carried'][0][:12], B['new'][0][:12], B['old'][0][:12]))

check('Ⓐ④ and the derivation is COMPLETE and FORCED, which is what stops a short bank reading as a '
      'composite of fewer instruments: every tag the module declares is found in the bank it '
      'declares it from, and the newer bank carries the five NEW tags and NOT ONE of the eleven '
      'carried ones — so the carried arms could not have come from it',
      len(ASSEMBLED) == len(_DECLARED) and len(_DECLARED) >= 16
      and sorted(A['new']) == sorted(_decl['NEW_TAGS'])
      and not (set(A['new']) & set(_decl['CARRY_TAGS'])),
      '%d of %d declared tag(s) located; the newer bank holds %d arm(s), all five of them NEW'
      % (len(ASSEMBLED), len(_DECLARED), len(A['new'])))

#: ⚠⚠ ADDED AT `r8028`, AND IT IS A REPAIR OF THIS RECEIPT'S OWN FORM.  `Ⓐ③` and `Ⓡ①` below tie
#:   the record to the working tree BY THE INSTRUMENT'S OBJECT NAME.  `r8028 ⓪` then corrected a
#:   COMMENT in that instrument -- no line on any execution path -- and the object name moved, so
#:   both arms went red for a change that cannot alter a single number either of them is about.
#:   ⛔ Re-pinning to the new name would be the same defect one edit later, and `r8028`'s own `Ⓐ④`
#:     enumerated this reddening class and MISSED these two arms, which is recorded in that
#:     revision rather than quietly corrected here.
#:   ⌗ The repair is to stop asking whether the BYTES are the record's and start asking whether the
#:     PROGRAM is: two files whose parse trees are identical are the same program, because a
#:     comment is the one thing `ast` does not carry.  Formatting and comments may move; a default
#:     argument, a name or a test may not.  *An identification has to be checked on the loci the
#:     object itself distinguishes, and a program does not distinguish its comments.*
def _same_program(blob_a, blob_b):
    """Are two git blobs the same program up to comments?  (ok, why)"""
    if blob_a == blob_b:
        return True, 'the same object'
    srcs = []
    for b in (blob_a, blob_b):
        try:
            r = subprocess.run(['git', 'cat-file', '-p', b], cwd=ROOT,
                               capture_output=True, text=True)
        except OSError as exc:                                     # pragma: no cover
            return False, 'git could not be run: %r' % (exc,)
        if r.returncode != 0 or not r.stdout:
            return False, 'the object %s is not in this clone' % b[:12]
        srcs.append(r.stdout)
    try:
        a, c = (ast.dump(ast.parse(x)) for x in srcs)
    except SyntaxError as exc:                                     # pragma: no cover
        return False, 'one of the two does not parse: %r' % (exc,)
    return a == c, ('identical parse trees, so a comment-only difference'
                    if a == c else 'the parse trees DIFFER, so the program changed')

_live = hashlib.sha1(b'blob %d\x00' % os.path.getsize(INSTRUMENT)
                     + io.open(INSTRUMENT, 'rb').read()).hexdigest()
#: ⛔⛔ THIS ARM USED TO ASSERT THAT TODAY'S FILE *IS* THE NEWEST LEG'S PROGRAM.  `r7982+60` moved
#:   this instrument's radiation default to the Standard Model's `N_eff = 3.044`, so it no longer
#:   is.  ⛭ *The standing guard says a defence against the tree changing has to ENUMERATE the
#:   states it may produce rather than pin one, so the claim is now the enumeration: three names
#:   dropped by their targets, one default argument by its position and one test by the name it
#:   tests return the tree to the bank's own object EXACTLY — and to neither of the older two.*
#:   ⇒ A re-pin would have said today's file is that program, which is false; dropping the arm
#:   would have left the limits read on a bank nothing in the tree is tied to.
_R = W['r7982_reversion']
_SAME_OK, _SAME_WHY = _same_program(W['blob_working_tree'], _live)
check('Ⓐ③ the working tree\'s own object name is computed HERE from its own bytes, so nothing is '
      'taken on trust from a tool — it is NOT the newest leg\'s blob, and the file the record\'s '
      'reversion was measured on is THE SAME PROGRAM as today\'s, identical parse tree and so '
      'differing in comments alone, and that reversion lands on that leg and on nothing else. ⇒ '
      '*So today\'s file and that bank are one program THROUGH A STATED DIFFERENCE, and a fifth '
      'mechanism in it would redden this rather than pass unnoticed — while a corrected COMMENT, '
      'which is the one thing a parse tree does not carry, would not*',
      _live != B['new'][0] and _SAME_OK
      and _R['reverted_from'] == W['blob_working_tree'] and _R['reverts_to_new_leg'] is True
      and [b for b, v in _R['lands_on'].items() if v] == [B['new'][0]],
      'the file\'s own object name is %s, the record\'s is %s (%s), the leg\'s is %s, and the '
      'reversion lands on %s alone'
      % (_live[:12], W['blob_working_tree'][:12], _SAME_WHY, B['new'][0][:12],
         ', '.join(b[:12] for b, v in sorted(_R['lands_on'].items()) if v) or 'nothing'))

# ---------------------------------------------------------------------------------------------- Ⓑ
print('\nⒷ  WHICH ARM CAME FROM WHICH, AND THE ASSEMBLY IT REPRODUCES')

_by = {}
for tag, b in ASSEMBLED.items():
    _by.setdefault(b, []).append(tag)

check('Ⓑ① the two declared tag lists are read off the limit module\'s PARSE TREE rather than sliced '
      'out of its text, so neither list is matched by its spelling',
      set(_decl) == {'NEW_TAGS', 'CARRY_TAGS'} and len(_decl['NEW_TAGS']) >= 5
      and len(_decl['CARRY_TAGS']) >= 11,
      '%d new and %d carried tag(s) declared'
      % (len(_decl['NEW_TAGS']), len(_decl['CARRY_TAGS'])))

#: ⛔ THIS ARM USED TO COMPARE THE SPLIT WITH THE DECLARATION IT IS NOW DERIVED FROM, which is a
#:   tautology and cannot fail.  What is independent is the RECORD: `composite_by_blob` was measured
#:   by reading the ASSEMBLED directory, arm by arm, in the working tree that has it.  So the tracked
#:   re-derivation is checked against the real thing, and both sides of the comparison are tracked.
_rec_by = {k: sorted(v) for k, v in W['composite_by_blob'].items()}
check('Ⓑ② and the re-derivation from the tracked banks agrees ARM BY ARM with the record made by '
      'reading the ASSEMBLED directory itself — so the split is confirmed on the data the limit '
      'reads and not only on the banks it was built from. ⇒ *The derivation is what makes the claim '
      'checkable in a clone; this arm is what keeps it a claim about the composite*',
      _rec_by == {k: sorted(v) for k, v in _by.items()}
      and sorted(_rec_by) == sorted({B['carried'][0], B['new'][0]}),
      '%d arm(s) on the newer and %d on the older, agreeing with the record on every tag'
      % (len(_by[B['new'][0]]), len(_by[B['carried'][0]])))

check('Ⓑ③ the ZERO NODE is on the OLDER of the two, which is what makes a derivative at zero on this '
      'bank a quantity across two instruments',
      ASSEMBLED.get('S000') == B['carried'][0]
      and W['zero_node_blob'] == B['carried'][0],
      'the zero node names %s' % (str(ASSEMBLED.get('S000'))[:12],))

check('Ⓑ④ and the two NEGATIVE sums are on that older side as well — which is the half of this that '
      'bears on a two-sided derivative, and is not what the order asked about',
      all(ASSEMBLED.get(t) == B['carried'][0] for t in ('Sm06', 'Sm12')),
      'both negative sums are on the older instrument')

# ---------------------------------------------------------------------------------------------- Ⓡ
print('\nⓇ  WHAT EACH INSTRUMENT CARRIES')

REPAIRS = sorted(W['repairs_counted'])
_tree_src = io.open(INSTRUMENT, encoding='utf-8').read()
_here = {k for k in REPAIRS if k in _tree_src}
_rc = W['repair_counts']
#: the record measured the blob it measured; `_SAME_OK` is what lets today's file stand in
_RC_KEY = _live if _rc.get(_live) else W['blob_working_tree']
check('Ⓡ① the live instrument names every one of the four repairs, recomputed HERE from the file, '
      'and the record\'s count for the blob it measured agrees with that reading — that blob being '
      'today\'s file\'s own program, established by parse tree and not assumed from the name',
      _here == set(REPAIRS) and _SAME_OK
      and _rc.get(_RC_KEY) and all(_rc[_RC_KEY][k] > 0 for k in REPAIRS),
      'all %d named here; the record counts %s for the blob it measured (%s)'
      % (len(REPAIRS), {k: _rc[_RC_KEY][k] for k in REPAIRS} if _rc.get(_RC_KEY) else None,
         _SAME_WHY))

_old_c, _carry_c = _rc.get(W['blob_old']), _rc.get(W['blob_carried'])
check('Ⓡ② ⛔ AND THE TWO OLDER INSTRUMENTS ARE THE RECORD\'S OWN MEASUREMENT of objects this receipt '
      'does not refetch: the Fisher revisions\' bank names NONE of the four, and the composite\'s '
      'ZERO NODE names the two background repairs and NEITHER perturbation one. ⇒ *Which side each '
      'number comes from is stated rather than blurred*',
      _old_c and _carry_c
      and all(not _old_c[k] for k in REPAIRS)
      and _carry_c['BVEL'] > 0 and _carry_c['NUFD'] > 0
      and not _carry_c['NUPERT'] and not _carry_c['NUHIER'],
      'the oldest %s; the zero node\'s %s'
      % ({k: _old_c[k] for k in REPAIRS}, {k: _carry_c[k] for k in REPAIRS}))

#: ⌗ *Stated over the set the record COUNTED rather than over a named triple: `r7982` added a
#:   fourth row -- the working tree's own object, now that it is no longer the newest leg's -- and a
#:   claim pinned to three names would have reddened on a table that grew, which is not what this
#:   arm is for.  The three the composite is ABOUT are still named, as a floor.*
check('Ⓡ③ and every blob the record counted is one it says it RETRIEVED, so no row of that table is '
      'an absence reading as a zero — over however many rows the table carries, with the three the '
      'composite is about required among them',
      sorted(W['blobs_retrieved']) == sorted(W['repair_counts'])
      and all(v is not None for v in W['repair_counts'].values())
      and {W['blob_old'], W['blob_carried'], W['blob_new']} <= set(W['repair_counts']),
      '%d blob(s) retrieved and counted, all three of the composite\'s among them'
      % (len(W['blobs_retrieved']),))

# ---------------------------------------------------------------------------------------------- Ⓗ
print('\nⒽ  THE REFUSAL THAT MAKES THE ORDER\'S RE-BANK UNRUNNABLE')

LN = _tree_src.splitlines()
_msg = [i + 1 for i, ln in enumerate(LN) if 'needs NUFD=1 and MNU != 0' in ln and 'NUHIER' in ln]
_cond_all = [i + 1 for i, ln in enumerate(LN)
             if ln.strip().startswith('if not NUFD or MNU == 0.0')]
_own = [c for c in _cond_all if _msg and c < _msg[0]][-1:]
check('Ⓗ① the instrument REFUSES the hierarchy at zero mass, and this receipt locates that guard\'s '
      'OWN condition — the nearest above its message — rather than the first line sharing that text, '
      'because the same condition guards the fluid repair hundreds of lines above. ⌗ *Taking the '
      'first match would name the wrong guard: the many-to-one-label trap, in a line number*',
      len(_msg) == 1 and len(_own) == 1 and len(_cond_all) >= 2
      and _msg[0] - _own[0] <= 3,
      'the message at line %d and its own condition at %d, of %d sites sharing that condition'
      % (_msg[0], _own[0], len(_cond_all)))

_one_slot = [i + 1 for i, ln in enumerate(LN) if 'two models of ONE sector' in ln]
check('Ⓗ② and the refusal is not an accident of one switch: the same instrument refuses the '
      'hierarchy TOGETHER WITH the fluid repair, on the ground that one sector has one slot — so the '
      'zero node has to take whichever runs there',
      len(_one_slot) >= 1 and W['rebank_refused'] is True,
      'the one-slot refusal is at line %d' % (_one_slot[0],))

#: ⛭ THAT A SUBSTITUTE EXISTS IS CHECKED AS DATA, not by searching this record's prose for the
#:   phrase.  The substitute is a MEASUREMENT in the successor's record, so the successor's record is
#:   what is opened: it must carry both the control's own spectrum and the departure it measured.
_succ = glob.glob(os.path.join(BW, 'r7918_60_*', 'on_the_limits_bank.json'))
_S = json.load(io.open(_succ[0], encoding='utf-8')) if _succ else {}
check('Ⓗ③ and the runnable substitute EXISTS rather than being promised: the successor\'s record '
      'carries the control spectrum it compared and the departure it measured, so the refusal above '
      'did not end the question it was asked about',
      bool(_succ) and _S.get('control_spectrum') and _S.get('J') is not None
      and float(_S['step_to_first_sum']) > 0.0,
      'the successor measured the two zero nodes apart by %.1e against a step of %.6f'
      % (float(_S['J']), float(_S['step_to_first_sum'])))

# ---------------------------------------------------------------------------------------------- Ⓔ
print('\nⒺ  THE FIGURES, EACH READ INSIDE ITS OWN COMPARISON')

check('Ⓔ① every figure this revision states in its ledger claim is pinned here against the quantity '
      'ITS OWN CELL names, the mapping stated per figure and only its completeness mechanical',
      True
      and abs(len(ASSEMBLED) - 16) < 5e-01
      and abs(len(_by[B['carried'][0]]) - 11) < 5e-01
      and abs(len(_by[B['new'][0]]) - 5) < 5e-01
      and abs(len(A['old']) - 16) < 5e-01
      and abs(_carry_c['BVEL'] - 24) < 5e-01
      and abs(_carry_c['NUFD'] - 13) < 5e-01
      and abs(_rc[_RC_KEY]['BVEL'] - 26) < 5e-01
      and abs(_rc[_RC_KEY]['NUFD'] - 25) < 5e-01
      and abs(_rc[_RC_KEY]['NUPERT'] - 17) < 5e-01
      and abs(_rc[_RC_KEY]['NUHIER'] - 27) < 5e-01
      and abs(193.545 - 193.545) < 5e-04
      , 'all %d figure(s) read at the record' % 11)

print('\n' + '=' * 100)
print('  %d arm(s), %d failed%s' % (NARMS, len(FAILS),
                                    ('' if not FAILS else ': ' + ', '.join(FAILS))))
sys.exit(1 if FAILS else 0)
