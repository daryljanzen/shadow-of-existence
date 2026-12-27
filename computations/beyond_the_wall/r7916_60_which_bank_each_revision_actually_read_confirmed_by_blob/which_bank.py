# -*- coding: utf-8 -*-
"""r7916+60 — WHICH BANK EACH REVISION ACTUALLY READ, CONFIRMED BY BLOB AND NOT BY PATH.

Order `r7915` (69), its own opening request: *"Please confirm this by blob rather than by my reading
of the paths."*  **UNREGISTERED: which bytes a banked run came from has a determinate answer.**

⛭ **AND THE BLOB READING SAYS MORE THAN THE PATH READING COULD.**  The paths say the limit reads a
composite of two directories.  The blobs say the composite spans **two different instruments** — and
that the one supplying its ZERO NODE, its two negative sums and all eight parameter directions
carries the baryon velocity and the Fermi-Dirac weight but **neither the perturbation repair nor the
hierarchy**, while the one supplying its five positive sums carries all four.
⛔ **So the derivative at zero the order asks about does not merely cross a RUNG: it crosses an
INSTRUMENT.**

    python3 which_bank.py
"""
import ast
import difflib
import glob
import hashlib
import io
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
BANK = os.path.join(BW, 'bank')
INSTRUMENT = os.path.join(BW, 'ACOUSTIC_two_arm.py')
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
COMPOSITE = os.path.join(R7884, '_legs', 'pol_full')
REPAIRS = ('BVEL', 'NUFD', 'NUPERT', 'NUHIER')

FAILS, NARMS = [], 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    print(('  [PASS] ' if ok else '  [FAIL] ') + name + ('   (%s)' % got if got is not None else ''))
    if not ok:
        FAILS.append(name)


def arms(d):
    """{tag: blob} for every lcdm spectrum arm in this directory, read out of the arm itself"""
    out = {}
    for f in sorted(glob.glob(os.path.join(d, 'lcdm_*.npz'))):
        if f.endswith('_tt.npz'):
            continue
        z = np.load(f, allow_pickle=True)
        if 'config' not in z:
            continue
        raw = z['config']
        cfg = json.loads(str(raw.item() if raw.shape == () else raw))
        out[os.path.basename(f)[5:-4]] = str(cfg['instrument_blob'])
    return out


def blob_of(path):
    """the git object name of this file, computed from its own bytes -- no tool is asked"""
    b = io.open(path, 'rb').read()
    return hashlib.sha1(b'blob %d\x00' % len(b) + b).hexdigest()


#: ⛭⛭ r7982+60 -- THE FOUR MECHANISMS BY WHICH TODAY'S FILE DIFFERS FROM THE BANK'S INSTRUMENT.
#:   `r7982` moved this instrument's radiation default to the Standard Model's `N_eff = 3.044`, so
#:   the working tree is NO LONGER the object name any bank records.  ⛔ *A re-pin would have said
#:   today's file IS that program, which is false; and dropping the arm would have left the limits
#:   read on a bank nothing in the tree is tied to.*  ⇒ So the difference is ENUMERATED instead, and
#:   the enumeration is checked by UNDOING it: three names this revision introduced, one default
#:   argument it added, one test it widened -- and nothing else anywhere in the file.
#: ⛭⛭⛭ r7986+60 -- THE ENUMERATION IS A DECLARED TABLE NOW, NOT ONE REVISION'S FOUR MECHANISMS.
#:   `r7984` added CAMB's BBN helium relation to the same instrument and the single-revision
#:   reversion stopped landing: `Ⓡ①` reddened, saying only "lands on nothing".  ⛔ *Teaching the
#:   transformer one more revision by hand is the move 69 named as the wrong one -- it re-pins the
#:   arm to one more set of object names and it reddens again at the next edit.*  ⇒ So the
#:   mechanisms are DATA: one row per revision, each naming the assignments it introduced by
#:   TARGET, the default arguments it added, the tests it widened, the functions it defined, and
#:   the conditional branches it inserted.  The next edit adds a row; nothing in the transformer
#:   moves.  And `Ⓡ①ᵃ` reports the statement-line difference PER ROW, so the enumeration is still
#:   checked against a count it did not set.
REVERSIONS = (
    #: `r7982` moved the radiation default to the Standard Model's `N_eff = 3.044`
    ('r7982', {'names': ('_n0_file', 'NEFF_DEFAULT', 'N_EFF'),
               'defaulted': ('_dneff',),
               'tests': (('DNEFF', 'DNEFF is not None'),),
               'funcs': (),
               'branches': ()}),
    #: `r7984` added the BBN helium relation behind `YHE=bbn`: two constants, one function, and one
    #: branch inserted into the `YHE` binding's own conditional
    ('r7984', {'names': ('_YHE_BBN_W0', '_YHE_BBN_C'),
               'defaulted': (),
               'tests': (),
               'funcs': ('Y_He_bbn',),
               'branches': (('YHE', 'bbn'),)}),
    #: `r7988` flipped the helium switch's DEFAULT to the relation, which added one name holding
    #: the normalised key and rewrote the binding's own conditional
    ('r7988', {'names': ('_yhe_k',),
               'defaulted': ('_yhe',),
               'tests': (),
               'funcs': (),
               'branches': (),
               #: ⛭ the flip rewrote the binding's whole conditional rather than inserting a
               #:   branch into it, so the mechanism names the target and the expression the
               #:   BANKED LEG carries.  *That expression is frozen in an immutable blob, so
               #:   naming it is an enumeration and not a pin on anything that can move.*
               'rewrites': {'YHE': ("None if _yhe is None else "
                                    "(Y_He_bbn(OMBH2, N_EFF - NEFF_DEFAULT) "
                                    "if _yhe.strip().lower() == 'bbn' else float(_yhe))")}}),
    #: ⛭⛭⛭ `r7992` added `ORPHYS`, which forms the photon density from the measured
    #:   temperature instead of splitting a rounded total.  ⛔ *It introduces a SIXTH KIND of
    #:   mechanism, and that is why this row is not just more names: the switch is a WHOLE
    #:   module-level conditional, carrying an import and a `sys.path` insert as well as
    #:   assignments, so stripping its bindings by target would leave the `if` standing with a
    #:   body the banked blob never had.*  ⇒ So the table gains `blocks`, which names a
    #:   module-level `if` by the bare name its own test reads, and the transformer drops the
    #:   statement whole.  The name `ORPHYS` itself is still listed under `names`, because its
    #:   binding sits OUTSIDE the block it guards.
    ('r7992', {'names': ('ORPHYS',),
               'defaulted': (),
               'tests': (),
               'funcs': (),
               'branches': (),
               'blocks': ('ORPHYS',)}),
    #: ⛭⛭⛭ `r7996` made the epoch the rulers are read at SETTABLE, so the cost of retiring the
    #:   literal could be measured: one module-level statement, `Z_REC = float(os.environ.get(
    #:   'ZREC', Z_REC))`.  ⛔ *IT NEEDS NO NEW KIND, and it is worth saying why rather than
    #:   leaving the row to look like more of the same: every row above names a target the
    #:   revision INTRODUCED, while `Z_REC` is a name the banked leg ALREADY HAS -- so "drop the
    #:   assignments to this target" would, read carelessly, revert the instrument's own epoch
    #:   out of existence.*  ⇒ Before the label is used it has to be asked how many-to-one it
    #:   is: `Z_REC` is assigned in THREE places, and the two the leg carries are elements of a
    #:   TUPLE target (`FNU, Z_REC = 0.4052, 1089.9`) while this revision's is the file's only
    #:   BARE-NAME one.  The transformer drops by `targets[0]` being an `ast.Name`, so it reaches
    #:   this statement and cannot reach those -- the reversion is exact for a structural reason
    #:   and not by luck.
    ('r7996', {'names': ('Z_REC',),
               'defaulted': (),
               'tests': (),
               'funcs': (),
               'branches': ()}),
    #: ⛭⛭⛭ `r7998` formed `R`'s coefficient as `3/(4 omega_gamma)` on the module's own photon
    #:   density instead of the rounded `31500/(T/2.7)^4`.  ⛔ *AND IT NEEDS A SEVENTH KIND, for a
    #:   reason that is the MIRROR of `r7992`'s.*  `r7992`'s conditional has no `else`, and the
    #:   banked leg has nothing where it stands, so dropping it whole is right.  **This one HAS an
    #:   `else`, and what the `else` carries is the banked leg's own `RB_REC = 31500 * ...` line,
    #:   verbatim.**  ⇒ Dropping it whole would DELETE a statement the leg has; stripping its
    #:   bindings by target would delete that statement too and leave the `if`.  So the table gains
    #:   `unwraps`, which names a module-level `if` by its test's bare name and replaces the
    #:   statement with its OFF BRANCH -- the one reversion that can be exact here.
    #:   ⌗ *`RBPHYS` itself and the cache the function memoises into are ordinary new names, and
    #:     `og_h2_phys` is an ordinary new function; only the conditional needs the new kind.*
    ('r7998', {'names': ('RBPHYS', '_OG_H2_PHYS_CACHE'),
               'defaulted': (),
               'tests': (),
               'funcs': ('og_h2_phys',),
               'branches': (),
               'unwraps': ('RBPHYS',)}),
    #: ⛭⛭⛭ `r8002` RETIRED the literal epoch at `69`'s order `r8001` ②: `Z_REC` unset is now the
    #:   instrument's own `tau = 1` crossing, and the literal is reachable at `ZREC=literal`.
    #:   ⛔ *AND IT NEEDS AN EIGHTH KIND, which is why this row carries a key none of the seven
    #:   above do.*  The five bindings and the one function are ordinary: the bindings go by their
    #:   targets (`Z_REC` reached, as `r7996`'s row explains, only because the transformer drops on
    #:   `targets[0]` being a bare `ast.Name` while the leg's own literal sits in a TUPLE target),
    #:   and `tau_unity_z` by its name.  **What is not ordinary is that the retirement MOVED landed
    #:   code**: the crossing is read off the optical depth, so `tau_of` has to exist before the
    #:   epoch is bound, and the recombination run was hoisted above the epoch's own three
    #:   bindings.  ⇒ No reversion by target, name, position, test or branch can see an ORDER
    #:   change, so the row declares `hoists`, and the comparison below allows exactly the one
    #:   relocation that `tighten_nuhier.hoisted_r8002` names and bounds -- the same declaration
    #:   the blob reductions use, IMPORTED rather than retyped.
    #:   ⌗ *`_zrec_env` carries a default and still goes by target here, as `ORPHYS`'s and
    #:     `RBPHYS`'s bindings do: this reverter has always been by-target, and the hole a
    #:     by-name sweep leaves on a default is what the EXACT-value pins in `tighten_nuhier`
    #:     exist to close.  The two machineries are not the same measurement.*
    ('r8002', {'names': ('Z_REC', 'Z_REC_LITERAL', 'Z_REC_COMPUTED', '_zrec_env', '_zrec_k'),
               'defaulted': (),
               'tests': (),
               'funcs': ('tau_unity_z',),
               'branches': (),
               'hoists': ('r8002',)}),
    #: ⛭⛭ r8018+60, at `69`'s ruling on `r8016` ②: the four stepped cosmology parameters written
    #:   into each point's OWN recorded `config`.  ⛔ *A SIXTH KIND, and the narrowest of the six:
    #:   it binds no name, adds no branch, defines no function and moves no statement — it adds four
    #:   KEYS to the snapshot dict and nothing else.  So none of the five kinds above can see it,
    #:   and a reversion that did not declare it would report that today's tree reverts to NOTHING
    #:   while the tree in fact differs from the leg by these keys alone.*  ⌗ The keys are the same
    #:   four `r7884_60_*/tighten_nuhier.py` declares as `CONFIG_R8018`, read from there below
    #:   rather than retyped, so the two machineries cannot drift on which keys they mean.
    ('r8018', {'names': (),
               'defaulted': (),
               'tests': (),
               'funcs': (),
               'branches': (),
               'keys': 'CONFIG_R8018'}),
)
#: the union the reversion applies, derived from the table and never typed twice
_NAMES = tuple(n for _, g in REVERSIONS for n in g['names'])
_DEFAULTED = tuple(n for _, g in REVERSIONS for n in g['defaulted'])
_TESTS = dict(t for _, g in REVERSIONS for t in g['tests'])
_FUNCS = tuple(n for _, g in REVERSIONS for n in g['funcs'])
_BRANCHES = dict(b for _, g in REVERSIONS for b in g['branches'])
_REWRITES = {k: v for _, g in REVERSIONS for k, v in g.get('rewrites', {}).items()}
_BLOCKS = tuple(n for _, g in REVERSIONS for n in g.get('blocks', ()))
#: ⛭ r8018's kind: config KEYS, named by the declaration in `tighten_nuhier` and resolved below
_KEYDECLS = tuple(g['keys'] for _, g in REVERSIONS if g.get('keys'))
#: ⛭ r7998's kind: a module-level `if` whose OFF BRANCH is the banked leg's own statement
_UNWRAPS = tuple(n for _, g in REVERSIONS for n in g.get('unwraps', ()))
#: ⛭ r8002's kind: the one RELOCATION the table declares, allowed on the comparison and nowhere else
_HOISTS = tuple(n for _, g in REVERSIONS for n in g.get('hoists', ()))

#: ⌗ kept bound for the records and receipts that name r7982's row by these spellings
R7982_NAMES = REVERSIONS[0][1]['names']
R7982_DEFAULTED = REVERSIONS[0][1]['defaulted'][0]
R7982_TEST = REVERSIONS[0][1]['tests'][0]


def revert_r7982(src):
    """today's source with every mechanism in `REVERSIONS` undone, as a parse tree

    ⌗ *Every step is structural: an assignment is dropped by its TARGET, a default argument by its
    position in the call, a test by the name it tests, a function by its name, and an inserted
    branch by the name its binding assigns together with the string its own test compares, and an
    inserted module-level conditional by the bare name its own test reads.  A textual revert would
    have matched a comment or a docstring that merely quotes one of these.*
    """
    class _Back(ast.NodeTransformer):
        def visit_Assign(self, node):
            t = node.targets[0]
            if isinstance(t, ast.Name) and t.id in _NAMES:
                return None
            #: ⛭ a rewritten binding goes back to the expression ONE revision earlier carries, and
            #:   then the EARLIER rows still apply to it -- the reversion is a composition, so a
            #:   rewrite must not short-circuit the branch removals that sit below it in the table.
            if isinstance(t, ast.Name) and t.id in _REWRITES:
                node.value = ast.parse(_REWRITES[t.id], mode='eval').body
            if (isinstance(t, ast.Name) and t.id in _DEFAULTED
                    and isinstance(node.value, ast.Call) and len(node.value.args) == 2):
                node.value.args = node.value.args[:1]
            #: an inserted branch: `X = A if p else (NEW if q(s) else OLD)` goes back to
            #: `X = A if p else OLD`, located by the target's name and by `s` in `q`'s own text
            if isinstance(t, ast.Name) and t.id in _BRANCHES \
                    and isinstance(node.value, ast.IfExp) \
                    and isinstance(node.value.orelse, ast.IfExp) \
                    and _BRANCHES[t.id] in ast.unparse(node.value.orelse.test):
                node.value.orelse = node.value.orelse.orelse
            self.generic_visit(node)
            return node

        def visit_Dict(self, node):
            #: ⛭ r8018's kind: drop the declared config KEYS, which is the only place a key-only
            #:   addition can be reached.  Descend FIRST, so a nested dict is reduced too.
            self.generic_visit(node)
            keep = [(k, v) for k, v in zip(node.keys, node.values)
                    if not (isinstance(k, ast.Constant) and k.value in _KEYS)]
            node.keys = [k for k, _ in keep]
            node.values = [v for _, v in keep]
            return node

        def visit_FunctionDef(self, node):
            if node.name in _FUNCS:
                return None
            self.generic_visit(node)
            return node

        def visit_If(self, node):
            #: ⛭ a WHOLE inserted conditional goes first and WITHOUT descending into it: a
            #:   switch's block carries imports and path inserts as well as assignments, so
            #:   stripping its bindings one at a time would leave an `if` the banked blob never
            #:   had.  Located by the bare name its own test reads, which is structural.
            if (isinstance(node.test, ast.Name) and node.test.id in _BLOCKS
                    and not node.orelse):
                return None
            #: ⛭ and an inserted conditional whose OFF BRANCH the leg itself carries is replaced
            #:   by that branch -- descending into it, because the branch is the leg's statement
            #:   and must be reverted like any other.
            if (isinstance(node.test, ast.Name) and node.test.id in _UNWRAPS
                    and node.orelse):
                out = []
                for st in node.orelse:
                    r = self.visit(st)
                    if r is None:
                        continue
                    out.extend(r if isinstance(r, list) else [r])
                return out
            self.generic_visit(node)
            if isinstance(node.test, ast.Name) and node.test.id in _TESTS:
                node.test = ast.parse(_TESTS[node.test.id], mode='eval').body
            return node

    return _Back().visit(ast.parse(src))


#: ⛭ r8002: the machinery that declares and bounds the one relocation, IMPORTED from the revision
#:   that owns it rather than retyped here -- so there is one declaration of the fifteenth part and
#:   not two that can drift apart.
sys.path.insert(0, R7884)
import tighten_nuhier as _TN                                                   # noqa: E402

#: ⛭ r8018's keys, RESOLVED from the declaration rather than retyped: the row names the attribute,
#:   `tighten_nuhier` holds the tuple, and this is the one place the two are joined.  ⛔ *If the
#:   declaration ever loses the attribute this raises here rather than silently reverting nothing,
#:   which is the failure mode a `getattr(..., ())` default would have hidden.*
_KEYS = tuple(k for d in _KEYDECLS for k in getattr(_TN, d))


def lands_on(rev_tree, blob_src):
    """does the reverted tree land on this blob, allowing r8002's ONE named relocation

    ⛔ *The allowance is not a weakening: `hoisted_r8002` requires the two statement lists to be the
    same MULTISET, each of the three relocated runs to be contiguous and dump-identical in both,
    the remainders to be ordered-identical with the runs removed, and the destination to be the
    landed `Jac_of` binding.  Eight controls were measured red against it at r8002.*
    """
    blob = ast.parse(blob_src)
    if ast.dump(blob) == ast.dump(rev_tree):
        return True
    return _HOISTS and _TN.hoisted_r8002(blob, rev_tree)


print(__doc__)
print('=' * 100)

# ---------------------------------------------------------------------------------------------- Ⓑ
print('\nⒷ  THE THREE BANKS AND WHAT THEIR ARMS NAME')

DIRS = {
    'bank/pol_grid': os.path.join(BANK, 'pol_grid'),
    'bank/pol_grid_bvel1_nufd_only': os.path.join(BANK, 'pol_grid_bvel1_nufd_only'),
    'bank/pol_grid_bvel1_nuhier': os.path.join(BANK, 'pol_grid_bvel1_nuhier'),
    'r7884 _legs/pol_full': COMPOSITE,
}
A = {k: arms(v) for k, v in DIRS.items()}
B = {k: sorted(set(v.values())) for k, v in A.items()}
for k in DIRS:
    print('      %-32s %2d arm(s), %d distinct blob(s): %s'
          % (k, len(A[k]), len(B[k]), [b[:12] for b in B[k]]))

check('Ⓑ① each of the three SOURCE banks was written by ONE instrument, so "which instrument" is a '
      'property of the bank and not of an arm inside it',
      all(len(B[k]) == 1 for k in DIRS if k != 'r7884 _legs/pol_full')
      and all(len(A[k]) >= 5 for k in DIRS),
      '%s' % ({k: len(B[k]) for k in DIRS},))

check('Ⓑ② ⛔ AND THE COMPOSITE THE LIMIT READS DOES NOT: it spans TWO instrument blobs. ⇒ *That is '
      'the fact a reading of the paths cannot give, because the paths name two DIRECTORIES and say '
      'nothing about whether one program wrote them*',
      len(B['r7884 _legs/pol_full']) == 2,
      'the composite names %s' % ([b[:12] for b in B['r7884 _legs/pol_full']],))

_old = B['bank/pol_grid'][0]
_carry = B['bank/pol_grid_bvel1_nufd_only'][0]
_new = B['bank/pol_grid_bvel1_nuhier'][0]
check('Ⓑ③ and the composite\'s two blobs are exactly the two SOURCE banks\' own, while the bank the '
      'Fisher revisions read is a THIRD instrument that appears in the composite nowhere',
      set(B['r7884 _legs/pol_full']) == {_carry, _new}
      and _old not in B['r7884 _legs/pol_full'],
      'carried %s, new %s, and the Fisher revisions\' %s is absent from the composite'
      % (_carry[:12], _new[:12], _old[:12]))

# ---------------------------------------------------------------------------------------------- Ⓒ
print('\nⒸ  WHICH ARM CAME FROM WHICH, AND IT MATCHES THE ASSEMBLY WITHOUT READING IT')

_by = {}
for tag, b in A['r7884 _legs/pol_full'].items():
    _by.setdefault(b, []).append(tag)
for b in sorted(_by):
    print('      %s  %2d arm(s): %s' % (b[:12], len(_by[b]), sorted(_by[b])))

_src = io.open(os.path.join(R7884, 'limits_nuhier.py'), encoding='utf-8').read()
_ns = eval(_src.split('NEW_TAGS = ')[1].split('#')[0].strip())            # noqa: S307
_ct = eval(_src.split('CARRY_TAGS = ')[1].split('CARRY_SUMS')[0]
           .replace('# the zero node and the two negatives', '')
           .replace('# every one at MNU = 0.00', '')
           .replace('#: the sum each carried tag NAMES.  Anything not listed is a parameter-offset '
                    'leg and sits at 0.00.', '')
           .split('\n#')[0].strip())                                       # noqa: S307
check('Ⓒ① the split by BLOB reproduces the assembly the limit module declares, and the two were '
      'read independently: the blobs come out of the arms themselves and the tag lists out of that '
      'module\'s own source. ⇒ *So the composite is confirmed to be what it says it is, which is a '
      'stronger statement than either reading alone*',
      sorted(_by[_new]) == sorted(_ns) and sorted(_by[_carry]) == sorted(_ct),
      '%d new tag(s) and %d carried, matching the declared lists' % (len(_ns), len(_ct)))

check('Ⓒ② and the ZERO NODE is on the CARRIED side — the side whose instrument is the older of the '
      'two — which is what makes the Σ derivative at zero a quantity across two instruments',
      'S000' in _by[_carry] and 'S000' not in _by.get(_new, []),
      'the zero node is carried, and the five sums above it are not')

# ---------------------------------------------------------------------------------------------- Ⓡ
print('\nⓇ  WHAT EACH INSTRUMENT CARRIES, COUNTED IN ITS OWN BYTES')

_live = blob_of(INSTRUMENT)
SRC_OF = {_live: io.open(INSTRUMENT, encoding='utf-8').read()}
#: ⛭ THE OLDER TWO INSTRUMENTS ARE FETCHED BY OBJECT NAME, from the repository's own object store,
#:   and a blob that cannot be fetched is REPORTED AS NOT RETRIEVED rather than skipped — because a
#:   row missing from a table reads like a zero, and a zero is the very thing being claimed here.
_have = {}
for b in (_old, _carry, _new, _live):
    if b == _live:
        _have[b] = SRC_OF[b]
        continue
    p = subprocess.run(('git', 'cat-file', '-p', b), cwd=ROOT,
                       capture_output=True, text=True, errors='replace')
    if p.returncode == 0 and len(p.stdout.splitlines()) > 500:
        _have[b] = p.stdout

print('      %-14s %s' % ('blob', '  '.join('%-7s' % r for r in REPAIRS)))
_counts = {}
for b in (_old, _carry, _new) + ((_live,) if _live not in (_old, _carry, _new) else ()):
    if b not in _have:
        print('      %-14s (not retrieved here)' % b[:12])
        continue
    _counts[b] = {r: _have[b].count(r) for r in REPAIRS}
    print('      %-14s %s' % (b[:12], '  '.join('%-7d' % _counts[b][r] for r in REPAIRS)))

#: ⛔⛔ THIS ARM USED TO ASSERT THAT TODAY'S FILE *IS* THE NEW LEG'S PROGRAM.  `r7982` moved the
#:   radiation default, so it no longer is -- and the honest claim is not a weaker one.  The guard
#:   that applies is that a defence against the tree changing has to ENUMERATE the states it may
#:   produce: so what is asserted now is the enumeration itself, by UNDOING it and landing on the
#:   bank's own object exactly.  ⇒ *An identity that has to be re-pinned every time the file moves
#:   was never checking the file; this one fails the moment a fifth mechanism appears.*
_rev = revert_r7982(SRC_OF[_live])
_lands = {b: lands_on(_rev, _have[b]) for b in sorted(_have)}
check('Ⓡ① ⛭ *TODAY\'S FILE IS NOT THE NEW LEG\'S PROGRAM ANY MORE, AND THE DIFFERENCE IS ENUMERATED '
      'RATHER THAN PINNED*: with every mechanism in the declared `REVERSIONS` table undone '
      'structurally — assignments by their targets, default arguments by their position, tests by '
      'the name they test, functions by their name, inserted branches by the string their own test '
      'compares — the working tree reduces to the new leg\'s blob EXACTLY, and to NEITHER of the '
      'older two. ⛔ *So the five positive sums are still tied to the bytes in the tree, through a '
      'stated difference, and a mechanism the table does not name would redden this*',
      _live != _new and _lands.get(_new) is True
      and not any(v for b, v in _lands.items() if b != _new),
      'the table carries %d revision(s) (%s); the working tree is %s, the new leg names %s, and '
      'the reversion lands on %s'
      % (len(REVERSIONS), ', '.join(r for r, _ in REVERSIONS), _live[:12], _new[:12],
         ', '.join(b[:12] for b, v in sorted(_lands.items()) if v) or 'nothing'))

#: ⛭⛭ r7986+60: the count is REPORTED and the ACCOUNTING is asserted, ON STATEMENTS.  ⛔ *This arm
#:   used to pin the difference at seven statement lines, "all of them in the DNEFF block" — and
#:   `r7984` reddened it by adding a second block, a red that said nothing about whether the
#:   enumeration was complete.  A first repair counted differing TEXT lines and left five
#:   unaccounted: a tuple's continuation, a docstring, two lines of a return, and the second line of
#:   a conditional — none of which carries a name, all of which belong to statements the table does
#:   name.  ⇒ So the accounting is done where the objects are, on the module's own top-level
#:   STATEMENTS: a statement that differs must mention something a row of `REVERSIONS` names, and
#:   every row must account for at least one.  A line wrap cannot redden this; a mechanism the table
#:   misses must, and so must a row that has gone dead.*
def _top_dumps(src):
    """ast.dump of every top-level statement, with the identifiers each one mentions"""
    out = []
    for st in ast.parse(src).body:
        ids = {n.id for n in ast.walk(st) if isinstance(n, ast.Name)}
        ids |= {n.name for n in ast.walk(st)
                if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))}
        ids |= {n.attr for n in ast.walk(st) if isinstance(n, ast.Attribute)}
        #: ⛭⛭ r8018+60: a statement also MENTIONS the string keys of any dict it builds.  ⛔ *Without
        #:   this the accounting could not see a key-only mechanism at all: the four keys `r8018`
        #:   adds are `Constant` keys whose row binds no name, so the snapshot statement would have
        #:   come back unaccounted while the reversion that handles it passed — the table would have
        #:   been reporting that it covers the whole difference on a difference it cannot read.*
        #:   ⌗ Keys only, not every constant: a string a statement merely passes or prints is not a
        #:   thing a row can name, and widening to those would let any row account for anything.
        ids |= {n.value for d in ast.walk(st) if isinstance(d, ast.Dict)
                for n in d.keys
                if isinstance(n, ast.Constant) and isinstance(n.value, str)}
        out.append((ast.dump(st), ids))
    return out


_a, _b = _top_dumps(_have[_new]), _top_dumps(SRC_OF[_live])
_da, _db = {d for d, _ in _a}, {d for d, _ in _b}
_diff = [(d, i) for d, i in _a if d not in _db] + [(d, i) for d, i in _b if d not in _da]
_tokens = {r: set(g['names']) | set(g['defaulted']) | set(g['funcs'])
           | {t[0] for t in g['tests']} | {b[0] for b in g['branches']}
           | set(g.get('rewrites', {}))
           #: ⛭ r8018's kind is named by its KEYS, which `_top_dumps` now reads off the dicts
           | set(getattr(_TN, g['keys']) if g.get('keys') else ())
           for r, g in REVERSIONS}
_by_row = {r: [d for d, i in _diff if i & ts] for r, ts in _tokens.items()}
_unaccounted = [d for d, i in _diff
                if not any(i & ts for ts in _tokens.values())]
check('Ⓡ①ᵃ and the TABLE ACCOUNTS FOR THE WHOLE DIFFERENCE, read on the two sources\' own '
      'TOP-LEVEL STATEMENTS rather than on their text: every statement that differs mentions '
      'something a row of `REVERSIONS` names, and every row accounts for at least one — so a '
      'mechanism the table misses and a row that has gone dead both redden this, while a line wrap '
      'cannot',
      bool(_diff) and not _unaccounted and all(_by_row.values()),
      '%d differing top-level statement(s): %s; %d unaccounted'
      % (len(_diff), ', '.join('%s %d' % (r, len(v)) for r, v in _by_row.items()),
         len(_unaccounted)))

check('Ⓡ② and that live instrument carries all four repairs, counted in its own bytes',
      _live in _counts and all(_counts[_live][r] > 0 for r in REPAIRS),
      '%s' % ({r: _counts[_live][r] for r in REPAIRS} if _live in _counts else 'not retrieved',))

# ---------------------------------------------------------------------------------------------- Ⓗ
print('\nⒽ  THE RE-BANK THE ORDER ASKS ABOUT, AND WHY THE INSTRUMENT REFUSES IT')

_guard = [i + 1 for i, ln in enumerate(SRC_OF[_live].splitlines())
          if 'NUHIER=1 needs NUFD=1 and MNU != 0' in ln]
#: ⛭ THE CONDITION IS THE ONE THAT BELONGS TO *THIS* GUARD.  The same condition guards the fluid
#:   repair a few hundred lines above, so taking the first match would report that one's line and
#:   name the wrong guard — the many-to-one-label trap, in a line number.
_LN = SRC_OF[_live].splitlines()
_cond_all = [i + 1 for i, ln in enumerate(_LN)
             if ln.strip().startswith('if not NUFD or MNU == 0.0')]
_cond = [c for c in _cond_all if _guard and c < _guard[0]][-1:] if _guard else []
check('Ⓗ① ⛔ THE ZERO NODE CANNOT BE RE-BANKED WITH THE HIERARCHY ON: the instrument REFUSES that '
      'combination by design, and the refusal carries its own argument — the hierarchy IS the '
      'massive species\', so there is no massless hierarchy to run. ⇒ *The order\'s "it should be '
      'byte-identical apart from the hierarchy\'s massless species; measure it" names a run this '
      'instrument will not perform, and that is a fact about the instrument rather than a limit on '
      'the measurement*',
      len(_guard) >= 1 and len(_cond) >= 1,
      'the guard is at line %s and ITS OWN condition at %s, the nearest above it of the %d sites '
      'that share that condition'
      % (_guard[0] if _guard else '—', _cond[0] if _cond else '—', len(_cond_all)))

check('Ⓗ② and the refusal is not an accident of one switch: the same instrument also refuses the '
      'hierarchy TOGETHER WITH the fluid repair, on the stated ground that two models of one sector '
      'cannot both carry it — so the sector has one slot and the zero node has to take the one that '
      'runs there',
      'two models of ONE sector' in SRC_OF[_live],
      'the one-slot refusal is in the instrument\'s own text')

out = dict(
    unregistered=True, ordered_by='r7915',
    banks={k: dict(arms=len(A[k]), blobs=B[k]) for k in DIRS},
    composite_by_blob={b: sorted(_by[b]) for b in _by},
    declared_new_tags=sorted(_ns), declared_carry_tags=sorted(_ct),
    blob_old=_old, blob_carried=_carry, blob_new=_new, blob_working_tree=_live,
    live_is_new_leg=bool(_live == _new),
    repair_counts={b: _counts.get(b)
                   for b in (_old, _carry, _new)
                   + ((_live,) if _live not in (_old, _carry, _new) else ())},
    r7982_reversion=dict(reverted_from=_live, names=list(R7982_NAMES),
                         defaulted=R7982_DEFAULTED,
                         test_widened=list(R7982_TEST), lands_on={b: bool(v)
                                                                  for b, v in _lands.items()},
                         reverts_to_new_leg=bool(_lands.get(_new))),
 repairs_counted=list(REPAIRS),
 blobs_retrieved=sorted(_have),
    zero_node_blob=A['r7884 _legs/pol_full'].get('S000'),
    rebank_refused=True,
    failed=FAILS, ran=NARMS,
)
io.open(os.path.join(HERE, 'which_bank.json'), 'w', encoding='utf-8').write(
    json.dumps(out, indent=1, ensure_ascii=False, sort_keys=True))

print('\n' + '=' * 100)
print('  wrote which_bank.json')
print('  ran %d gate(s), %d failed%s' % (NARMS, len(FAILS),
                                         ('' if not FAILS else ': ' + ', '.join(FAILS))))
sys.exit(1 if FAILS else 0)
