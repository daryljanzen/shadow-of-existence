#!/usr/bin/env python3
# COMPUTES: nothing
"""r8018 (60) ⓪ — which `cr` figures were solved at which `N_eff`, and why `①` needs no solves.

** THE CLAIM, IN ONE SENTENCE. **  No generator in the corpus ever passes `DNEFF` on an `ARM=cr`
invocation line, so every `cr` solve sat at the instrument's DEFAULT of its day -- `2.9996276551`
before `r7982+60.5` and `3.044` after -- and the fourteen matched points `r8017` orders already
exist in tracked banks, because the eight Σ = 0 directions among them CANNOT be solved on the
`nuhier` rung at all: the instrument refuses `NUHIER=1` with `MNU == 0`.

⛔ ** THIS RECEIPT PINS NO PARAMETER. **  `COMPUTES: nothing`.  It asserts facts about artefacts --
which switch a generator writes on which line, which key a bank records, which tags a bank holds,
and which combination the instrument refuses -- and reads no limit, crossing or response off any of
them.  `r8017`'s `②` ruling put the arm at `N_eff 3.044`; that ruling is 69's and is not re-argued
here.

⚠ ** THE ONE HEDGE THAT IS LOAD-BEARING IS IN THE STEM. **  Six of the cosmology keys -- `CRH0`,
`CROM`, `WBH2`, `NS`, `HIER`, `LSTEP` -- are ABSENT from every polarisation `config` written before
this revision, so an equality test on them between two polarisation banks compares `None` with
`None` and asserts nothing.  The four stepped parameters are exactly the absent ones.  `Ⓔ` therefore
witnesses the directions where they ARE recorded, on the lensing twin, rather than claiming a match
the polarisation record cannot carry.  `r8018` adds the four to `_SWITCH_SNAPSHOT` so that future
points do carry them; it cannot back-fill.
"""
import ast
import glob
import io
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
BANK = os.path.join(BW, 'bank')
INSTR = os.path.join(BW, 'ACOUSTIC_two_arm.py')

N0_FILE = 2.9996276551
MATCHED = 0.04437234493939579

NEW_TAGS = ('S006', 'S015', 'S030', 'S045', 'S060')
CARRY_TAGS = ('S000', 'Sm06', 'Sm12', 'H0p', 'H0m', 'OMp', 'OMm', 'WBp', 'WBm', 'NSp', 'NSm')
DIRS = ('H0p', 'H0m', 'OMp', 'OMm', 'WBp', 'WBm', 'NSp', 'NSm')

# ** The collector is named `fails` and not `_FAILED` on purpose. **  `corpus/acting_check.py`
# recognises collection-with-an-exit as  `fail\w*\.append\(`  AND a non-constant exit, and a
# leading underscore kills the word boundary, so a receipt that really does collect its failures
# and really does exit 1 reads to the assertion census as carrying NO check at all.  The exit
# below is the check; this name is what lets the census SEE it.
fails = []
_RAN = []


def arm(name, ok, detail=''):
    print('  %s %s%s' % ('PASS' if ok else 'FAIL', name, ('   [%s]' % detail) if detail else ''))
    _RAN.append(name)
    if not ok:
        fails.append(name)


def src(path):
    return io.open(path, encoding='utf-8', errors='replace').read()



def refusal_guard_in_tree():
    """** the guard, read off the instrument's tree. **  An `if NUHIER:` whose body holds an `if`
    testing  `not NUFD or MNU == 0`  and raising.  Structure, not wording: this is the clause
    r8018 reasons FROM when it says the eight directions cannot be solved on the nuhier rung."""
    tree = ast.parse(src(INSTR))
    for outer in ast.walk(tree):
        if not (isinstance(outer, ast.If) and isinstance(outer.test, ast.Name)
                and outer.test.id == 'NUHIER'):
            continue
        for inner in ast.walk(outer):
            if not isinstance(inner, ast.If) or not isinstance(inner.test, ast.BoolOp):
                continue
            if not isinstance(inner.test.op, ast.Or):
                continue
            names = {n.id for n in ast.walk(inner.test) if isinstance(n, ast.Name)}
            has_not = any(isinstance(u, ast.UnaryOp) and isinstance(u.op, ast.Not)
                          for u in ast.walk(inner.test))
            zero = any(isinstance(c, ast.Compare) and isinstance(c.ops[0], ast.Eq)
                       and isinstance(c.comparators[0], ast.Constant)
                       and c.comparators[0].value == 0.0 for c in ast.walk(inner.test))
            raises = any(isinstance(r, ast.Raise) for r in ast.walk(inner))
            if {'NUFD', 'MNU'} <= names and has_not and zero and raises:
                return True
    return False

def pol_cfg(bank, tag, arm_name='cr'):
    f = os.path.join(BANK, bank, '%s_%s.npz' % (arm_name, tag))
    if not os.path.exists(f):
        return None
    return json.loads(str(np.load(f, allow_pickle=True)['config']))


def pp_switches(bank, tag):
    f = os.path.join(BANK, bank, 'cr_%s.json' % tag)
    if not os.path.exists(f):
        return None
    return json.load(open(f)).get('switches')


def generators():
    """every generator that solves a cr point, with the DNEFF written on each arm's own line"""
    out = {}
    for g in sorted(glob.glob(os.path.join(BW, 'r*', 'gen_*.sh'))):
        arms = {}
        for raw in io.open(g, encoding='utf-8', errors='replace'):
            line = raw.strip()
            if line.startswith('#'):
                continue
            m = re.search(r'ARM=(cr|lcdm)\b', line)
            if not m:
                continue
            d = re.search(r'DNEFF=([0-9.]+)', line)
            arms.setdefault(m.group(1), d.group(1) if d else None)
        if 'cr' in arms:
            out[os.path.relpath(g, BW)] = arms
    return out


def main():
    I = src(INSTR)

    print('\n  ── Ⓐ the criterion, off the instrument\'s own source ' + '─' * 36)
    arm('Ⓐᵃ the file states the N_eff its own FNU codes, and it is 2.9996276551',
        'the N_eff this file\'s own FNU codes: 2.9996276551' in I)
    arm('Ⓐᵇ NEFF_DEFAULT is 3.044 and an unset DNEFF resolves to NEFF_DEFAULT - _n0_file',
        'NEFF_DEFAULT = 3.044' in I
        and "os.environ.get('DNEFF', repr(NEFF_DEFAULT - _n0_file))" in I)
    arm('Ⓐᶜ DNEFF lands in the recorded config, so a point can state it',
        "'DNEFF': DNEFF," in I and '_c = dict(_SWITCH_SNAPSHOT)' in I)

    print('\n  ── Ⓑ no generator ever gave the cr arm the knob ' + '─' * 40)
    gens = generators()
    cr_with = {k: v['cr'] for k, v in gens.items() if v['cr'] is not None}
    arm('Ⓑᵃ at least fifteen generators solve a cr point, so the sweep is not a sample',
        len(gens) >= 15, '%d generators' % len(gens))
    arm('Ⓑᵇ NOT ONE passes DNEFF on the ARM=cr line',
        not cr_with, 'cr lines carrying DNEFF: %s' % (sorted(cr_with) or 'none'))
    split = {k: v for k, v in gens.items() if v.get('lcdm') is not None and v['cr'] is None}
    arm('Ⓑᶜ and exactly four pass it on the ARM=lcdm line of the same loop',
        len(split) == 4, '%s' % sorted(os.path.basename(k) for k in split))
    arm('Ⓑᵈ those four are r7866\'s, and their own header says the control was the one named',
        all('r7866' in k for k in split)
        and '`DNEFF=0.044` added to the `lcdm` one' in src(
            os.path.join(BW, 'r7866_60_the_low_end_lean_located_and_the_bank_re_solved_on_the'
                             '_repaired_background', 'gen_pol_nufd_dneff044.sh')))
    arm('Ⓑᵉ neither figure they pass is 3.044: 0.0293 and 0.044 give 3.0289276551 and 3.0436276551',
        sorted({v['lcdm'] for v in split.values()}) == ['0.0293', '0.044']
        and abs((N0_FILE + 0.0293) - 3.0289276551) < 5e-10
        and abs((N0_FILE + 0.044) - 3.0436276551) < 5e-10)

    print('\n  ── Ⓒ what the banks themselves record ' + '─' * 49)
    pre = ('pol_grid', 'pol_grid_bvel1', 'pol_grid_bvel1_nufd_dneff',
           'pol_grid_bvel1_nufd_dneff044', 'pol_grid_bvel1_nufd_only', 'pol_grid_bvel1_nuhier')
    post = ('pol_grid_bvel1_nufd_only_r7996', 'pol_grid_bvel1_nufd_only_r8002',
            'pol_grid_bvel1_nuhier_r7996', 'pol_grid_bvel1_nuhier_r8002')
    arm('Ⓒᵃ every pre-r7982 polarisation bank records DNEFF: None, i.e. 2.9996276551',
        all((pol_cfg(b, 'S030') or {}).get('DNEFF', 'absent') is None for b in pre),
        '%d banks' % len(pre))
    arm('Ⓒᵇ every post-r7982 polarisation bank records the matched value, i.e. 3.044 exactly',
        all(abs(float((pol_cfg(b, 'S030') or {})['DNEFF']) - MATCHED) < 5e-17 for b in post)
        and abs((N0_FILE + MATCHED) - 3.044) < 5e-11, '%d banks' % len(post))
    arm('Ⓒᶜ two bank NAMES contradict their contents -- _nufd_dneff and _nufd_dneff044 record None',
        (pol_cfg('pol_grid_bvel1_nufd_dneff', 'S030') or {}).get('DNEFF') is None
        and (pol_cfg('pol_grid_bvel1_nufd_dneff044', 'S030') or {}).get('DNEFF') is None)
    arm('Ⓒᵈ the lensing side states no N_eff at all: no DNEFF key in any phiphi cr point',
        all('DNEFF' not in (pp_switches(os.path.basename(d.rstrip('/')), t) or {})
            for d in glob.glob(os.path.join(BANK, 'phiphi*/'))
            for t in ('S030',)
            if pp_switches(os.path.basename(d.rstrip('/')), t) is not None))

    print('\n  ── Ⓓ the leg paired a repaired arm with a carried one, and no longer does '
          + '─' * 8)
    #: ⬭ ⓐ WAS ROUTED HERE AND IS LANDED AT `r8019` (69) `(65)` `①` by cc66, so these two arms
    #:   are re-baselined onto the repointed table.  The FINDING is unchanged and is what `ⓐ` was
    #:   for: until `r8019` the `cr` rows named the unsuffixed pre-repair banks while the `lcdm`
    #:   rows named their `_r8002` twins.  The old sentences are still read, now for their ABSENCE,
    #:   so the arm stays failable in both directions; the new state is read off the table's own
    #:   parse tree rather than off a second spelling of it.
    leg_path = glob.glob(os.path.join(BW, 'r8002_60_*', '_leg.py'))[0]
    leg = src(leg_path)
    tabs = {}
    for node in ast.walk(ast.parse(leg)):
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
                and node.targets[0].id in ('SRC', 'PPSRC')):
            tabs[node.targets[0].id] = ast.literal_eval(node.value)
    man = json.load(io.open(glob.glob(os.path.join(BW, 'r8002_60_*', 'manifest.json'))[0],
                            encoding='utf-8'))
    arm('Ⓓᵃ the leg sent the cr arm to the UNSUFFIXED banks until r8019 landed ⓐ, and now sends '
        'BOTH arms to the _r8002 twins -- read off its own parse tree, not a second spelling',
        "('cr', 'carry'): 'pol_grid_bvel1_nufd_only'," not in leg
        and "('cr', 'new'): 'pol_grid_bvel1_nuhier'," not in leg
        and set(tabs) == {'SRC', 'PPSRC'} and len(tabs['SRC']) == len(tabs['PPSRC']) == 4
        and all(v.endswith('_r8002')
                for v in list(tabs['SRC'].values()) + list(tabs['PPSRC'].values())),
        '%d polarisation row(s) and %d lensing row(s), every one an _r8002 twin'
        % (len(tabs['SRC']), len(tabs['PPSRC'])))
    arm('Ⓓᵇ and the lcdm arm to their _r8002 twins',
        "('lcdm', 'carry'): 'pol_grid_bvel1_nufd_only_r8002'," in leg
        and "('lcdm', 'new'): 'pol_grid_bvel1_nuhier_r8002'," in leg)
    arm('Ⓓᶜ the leg\'s own row field named the cr arm as carried, not re-solved, and that '
        'sentence is GONE: the manifest it writes now records carried false of every row',
        "carried=(arm == 'cr')" not in leg
        and len(man['files']) > 0 and all(r.get('carried') is False for r in man['files']),
        '%d manifest row(s), %d carried'
        % (len(man['files']), sum(1 for r in man['files'] if r.get('carried'))))

    print('\n  ── Ⓔ a matched cr point exists for every tag the leg needs ' + '─' * 28)
    need = list(CARRY_TAGS) + list(NEW_TAGS)
    have_pol, have_pp = [], []
    for kind, tags, base in (('carry', CARRY_TAGS, 'pol_grid_bvel1_nufd_only'),
                             ('new', NEW_TAGS, 'pol_grid_bvel1_nuhier')):
        for t in tags:
            c = pol_cfg(base + '_r8002', t)
            if c is not None and abs(float(c['DNEFF']) - MATCHED) < 5e-17:
                have_pol.append(t)
    for kind, tags, base in (('carry', CARRY_TAGS,
                              'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only'),
                             ('new', NEW_TAGS, 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier')):
        for t in tags:
            if pp_switches(base + '_r8002', t) is not None:
                have_pp.append(t)
    arm('Ⓔᵃ all sixteen polarisation tags present at DNEFF = 0.04437234493939579',
        sorted(have_pol) == sorted(need), '%d of %d' % (len(have_pol), len(need)))
    arm('Ⓔᵇ all sixteen lensing tags present in the matched twins',
        sorted(have_pp) == sorted(need), '%d of %d' % (len(have_pp), len(need)))
    blobs = {pol_cfg('pol_grid_bvel1_nufd_only_r8002', t)['instrument_blob'] for t in CARRY_TAGS}
    blobs |= {pol_cfg('pol_grid_bvel1_nuhier_r8002', t)['instrument_blob'] for t in NEW_TAGS}
    blobs |= {pol_cfg('pol_grid_bvel1_nufd_only_r8002', t, 'lcdm')['instrument_blob']
              for t in CARRY_TAGS}
    arm('Ⓔᶜ and the matched cr points sit on the SAME instrument blob as the lcdm arm',
        len(blobs) == 1, '%s' % sorted(b[:8] for b in blobs))

    #: the four stepped values, witnessed where they ARE recorded -- the lensing twin
    centre = dict(CRH0=68.570730, CROM=0.291246, WBH2=0.021643, NS=1.015066)
    step = dict(CRH0=2.0, CROM=0.0150, WBH2=0.0008, NS=0.020)
    axis = dict(H0p=('CRH0', +1), H0m=('CRH0', -1), OMp=('CROM', +1), OMm=('CROM', -1),
                WBp=('WBH2', +1), WBm=('WBH2', -1), NSp=('NS', +1), NSm=('NS', -1))
    off = []
    for tag, (key, sign) in sorted(axis.items()):
        sw = pp_switches('phiphi_grid_eta4000_bvel1_primnorm1_nufd_only_r8002', tag)
        want = dict(centre)
        want[key] = centre[key] + sign * step[key]
        for k in centre:
            if abs(float(sw[k]) - want[k]) > 1e-9:
                off.append((tag, k))
    arm('Ⓔᵈ each of the eight matched directions sits at EXACTLY one grid step, read off its own '
        'lensing switches', not off, 'off-step: %s' % (off or 'none'))
    absent = [k for k in ('CRH0', 'CROM', 'WBH2', 'NS', 'HIER', 'LSTEP')
              if k not in pol_cfg('pol_grid_bvel1_nufd_only_r8002', 'H0p')]
    arm('Ⓔᵉ and Ⓔᵈ is read on the lensing twin BECAUSE the polarisation record carries none of the '
        'four -- the hedge, in the stem',
        sorted(absent) == sorted(('CRH0', 'CROM', 'WBH2', 'NS', 'HIER', 'LSTEP')),
        'absent from the polarisation config: %s' % sorted(absent))

    print('\n  ── Ⓕ why the eight cannot be re-solved on the other rung ' + '─' * 31)
    # ⛭ the refusal is asserted on the instrument's PARSE TREE, not on the words of its message:
    #   the claim this revision reasons from is that the guard EXISTS and that its test is
    #   `not NUFD or MNU == 0` inside `if NUHIER`, and a reworded message would leave that
    #   intact while a dropped guard would leave the message's wording findable in a comment.
    arm('Ⓕᵃ the instrument REFUSES NUHIER=1 with MNU == 0 -- the guard is in the tree, under '
        'NUHIER, testing `not NUFD or MNU == 0`, and it raises',
        refusal_guard_in_tree(), 'message also present: %s'
        % ('NUHIER=1 needs NUFD=1 and MNU != 0' in I))
    arm('Ⓕᵇ so the eight Σ = 0 directions live on the nufd_only rung and nowhere else: the nuhier '
        'banks hold the five sum nodes and not one direction',
        all(pol_cfg('pol_grid_bvel1_nuhier_r8002', d) is None for d in DIRS)
        and all(pol_cfg('pol_grid_bvel1_nuhier_r8002', t) is not None for t in NEW_TAGS))
    arm('Ⓕᶜ ⇒ the leg\'s carry/new rung split is forced by the switch\'s meaning, not chosen',
        "('cr', 'carry')" in leg and "('cr', 'new')" in leg)

    print('\n  ── Ⓖ r8016 ② landed: the polarisation leg now describes itself ' + '─' * 24)
    arm('Ⓖᵃ the four stepped parameters are in the switch snapshot, as RESOLVED values',
        all(("'%s': float(%s)," % (k, v)) in I for k, v in
            (('CRH0', 'H0'), ('CROM', 'OM'), ('WBH2', 'OMBH2'), ('NS', 'NS'))))
    # ⛭ the back-fill limit is asserted as the BANKS' state, not as this revision's own prose:
    #   a point solved before the change has no such key, and a pin on the comment I wrote
    #   this revision would assert my own wording and nothing about any bank.
    _pre = [pol_cfg('pol_grid_bvel1_nufd_only_r8002', t) for t in CARRY_TAGS]
    _pre = [c for c in _pre if c is not None]
    arm('Ⓖᵇ and it cannot back-fill: every cr point banked before this revision carries NO '
        'CRH0, so its direction is still only in its file name',
        len(_pre) > 0 and all('CRH0' not in c for c in _pre),
        '%d pre-change cr point(s), none carrying CRH0' % len(_pre))

    print('\n  ── Ⓗ nothing here reads a limit ' + '─' * 55)
    # ⛭ the test is on the IMPORTS and the paths this file opens, not on the words in its text:
    #   a name-in-source test would match this very line and so assert nothing about what runs.
    me = src(os.path.abspath(__file__))
    tree = ast.parse(me)
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(a.name.split('.')[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module.split('.')[0])
    limit_modules = {'profile_likeforlike', 'limits_nuhier', '_live', 'model3', 'model6', 'camb'}
    opened = {n.value for n in ast.walk(tree)
              if isinstance(n, ast.Constant) and isinstance(n.value, str)
              and n.value.endswith('.py') and n.value != '*.py'}
    arm('Ⓗᵃ this receipt declares COMPUTES: nothing, imports no limit module and opens no limit '
        'source',
        'COMPUTES: nothing' in me
        and not (imported & limit_modules)
        and not any('limits' in o or 'profile' in o for o in opened),
        'imports %s; opens %s' % (sorted(imported), sorted(opened) or 'no .py literal'))

    print('\n  %d arms, %d failed' % (len(_RAN), len(fails)))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
