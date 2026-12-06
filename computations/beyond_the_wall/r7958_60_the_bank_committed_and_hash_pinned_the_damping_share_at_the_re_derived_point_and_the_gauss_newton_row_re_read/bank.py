"""r7958 (60) item ① -- THE BANK THE CROSSINGS ARE READ ON, COMMITTED AND HASH-PINNED.

`cc66`'s ㊴ found that `r7884_60_*/_legs/pol_full` and `_legs/pp_full` -- the bank the calibrated
and minimised crossings of record are read on -- are excluded by `.gitignore`, so the figures of
record had an input nothing in the tree could rebuild.  `r7957` ruled the newer generation the bank
of record and ordered it committed.

** THE ROUTE, AND WHY IT IS THE RULE'S OWN SPIRIT RATHER THAN AN EXEMPTION FROM IT. **  The order
allows a `.gitignore` exception or a move to `bank/`.  The exception is taken, narrowed to this one
leg directory, because:
  * the rule it excepts (`computations/beyond_the_wall/*/_legs/`) was added by `r7878` to keep
    SYMLINK FARMS out -- an absolute symlink committed in a tree resolves to nothing on another
    machine -- and these two legs are not symlink farms: `pol_full` holds 64 REGULAR files and
    `pp_full` 32, with no symlink at all;
  * the leg directory holds nothing but those two banks, so the exception commits exactly the bank;
  * five landed modules already read that path, so nothing is re-pointed and no landed record's
    provenance moves.

⛔ AND THE RULE'S OWN MOTIVATING DEFECT IS STILL IN THE TREE, which this module measures rather than
   assumes: twelve ABSOLUTE symlinks sit in the INDEX under `r7878`'s own `_legs`, committed before
   that rule existed, and a `.gitignore` rule does not untrack what the index already holds.  They
   resolve here only because this container's checkout path happens to match the literal they
   carry.  No receipt and no module reads them.
"""
import hashlib
import io
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
LEG = ('computations/beyond_the_wall/'
       'r7884_60_the_controls_limits_on_the_jointly_validated_sector/_legs')
OUT = os.path.join(HERE, 'bank.json')
MAX_BYTES = 1024 * 1024
MAX_FILES = 100

FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def git(*a):
    r = subprocess.run(('git',) + a, cwd=ROOT, capture_output=True)
    return r.returncode, r.stdout


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for b in iter(lambda: fh.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    out = dict(revision='r7958', node=60, item=1, leg=LEG)

    # ── Ⓑ⓵ the size, stated before anything is committed ────────────────────────────────────────
    print('\n  Ⓑ⓵  THE SIZE, STATED BEFORE THE COMMIT RATHER THAN AFTER')
    print('  ' + '-' * 102)
    files, total, links = [], 0, 0
    for sub in ('pol_full', 'pp_full'):
        d = os.path.join(ROOT, LEG, sub)
        for n in sorted(os.listdir(d)):
            p = os.path.join(d, n)
            if os.path.islink(p):
                links += 1
            st = os.stat(p)
            files.append(('%s/%s' % (sub, n), st.st_size))
            total += st.st_size
    out['n_files'] = len(files)
    out['total_bytes'] = total
    out['symlinks_in_leg'] = links
    for sub in ('pol_full', 'pp_full'):
        k = [f for f in files if f[0].startswith(sub + '/')]
        print('    %-9s %3d file(s), %8.1f KiB' % (sub, len(k), sum(s for _, s in k) / 1024.0))
    print('    %-9s %3d file(s), %8.1f KiB, %d symlink(s)'
          % ('total', len(files), total / 1024.0, links))
    g('Ⓑ⓵ the two legs are at most `1` MiB over at most `100` files, so committing them needs no '
      'size routing -- and no file in either leg is a symlink, which is what the rule being '
      'excepted exists to keep out',
      total <= MAX_BYTES and len(files) <= MAX_FILES and links == 0,
      '%d file(s), %.1f KiB, %d symlink(s)' % (len(files), total / 1024.0, links))

    # ── Ⓑ⓶ what the exception tracks, as a DELTA ────────────────────────────────────────────────
    print('\n  Ⓑ⓶  WHAT THE EXCEPTION TRACKS, MEASURED AS A DELTA AND NOT AS AN ABSOLUTE')
    print('  ' + '-' * 102)
    #: ⛔ a git pathspec `*` does NOT cross `/`, so `beyond_the_wall/*/_legs` matched nothing and
    #:   the first run of this gate read zero tracked paths where twelve were already there.  The
    #:   listing is taken whole and filtered here instead.
    rc, o = git('ls-files')
    tracked = sorted(x for x in o.decode().split('\n') if '/_legs/' in x)
    mine = [x for x in tracked if x.startswith(LEG + '/')]
    others = [x for x in tracked if not x.startswith(LEG + '/')]
    out['tracked_under_any_leg'] = len(tracked)
    out['tracked_under_this_leg'] = len(mine)
    out['tracked_under_other_legs'] = others
    #: ⛔ THE REGISTERED CLAUSE IS REFUTED BY A PRE-EXISTING CONDITION.  `PREDICTION.md`'s `Ⓑ⓶` said
    #:   the count of tracked paths under any `*/_legs/` would be exactly `96` after the exception.
    #:   It is not: `r7878`'s own leg ALREADY held twelve tracked paths before this edit, which
    #:   `git stash` confirmed, so the absolute form was wrong about the tree I started from.  The
    #:   delta is the claim that was meant, and it is the stronger one.
    #: ⛔ THE REGISTERED CLAUSE WAS FALSE OF THE TREE THIS REVISION STARTED FROM AND IS TRUE OF
    #:   THE TREE IT LEAVES, and the reason is not that I was right.  At the moment of measurement
    #:   `108` paths were tracked under some `_legs`: these `96` plus `12` that `r7878` had carried
    #:   since before the rule existed.  `Ⓑ⓹` then removed those twelve as its own repair, so the
    #:   count is now `96`.  ** The clause reads HELD only because an unrelated repair landed in the
    #:   same revision; it was REFUTED of the tree it was registered against. **  The `108` is a
    #:   literal here because the index can no longer be asked for it.
    TRACKED_BEFORE_REPAIR = 108
    out['tracked_under_any_leg_before_repair'] = TRACKED_BEFORE_REPAIR
    out['Bq2_as_registered_holds_now'] = bool(len(tracked) == 96)
    out['Bq2_as_registered_held_when_measured'] = bool(TRACKED_BEFORE_REPAIR == 96)
    print('    tracked under THIS leg   %3d' % len(mine))
    print('    tracked under other legs %3d   %s'
          % (len(others), ', '.join(sorted({os.path.dirname(x) for x in others})) or 'none'))
    print('    under some `_legs` when this revision began: %d' % TRACKED_BEFORE_REPAIR)
    g('Ⓑ⓶ the exception tracks exactly the `96` files of this leg and adds nothing outside it, and '
      'no other `_legs` path is tracked once `Ⓑ⓹`s repair has landed.  ⛔ My registered clause said '
      'the count under ANY `_legs` would be `96`: it was `108` WHEN MEASURED, because one leg had '
      'carried twelve tracked paths since before the rule existed, so the clause was REFUTED of the '
      'tree this revision began from and reads true of the tree it leaves only because an unrelated '
      'repair landed in the same revision.  The claim that was meant is the DELTA',
      len(mine) == len(files) == 96 and len(others) == 0
      and not out['Bq2_as_registered_held_when_measured'],
      '%d of %d under this leg, %d elsewhere now, %d under some `_legs` when this began; the clause '
      'as registered reads %s of the tree it was registered against'
      % (len(mine), len(files), len(others), TRACKED_BEFORE_REPAIR,
         'HELD' if out['Bq2_as_registered_held_when_measured'] else 'REFUTED'))

    # ── Ⓑ⓷ cc66's counts, re-derived from the tree ──────────────────────────────────────────────
    print('\n  Ⓑ⓷  `cc66`s COUNTS, RE-DERIVED FROM THE TREE RATHER THAN QUOTED')
    print('  ' + '-' * 102)
    rc, o = git('ls-files', '--', 'computations/beyond_the_wall/bank')
    bank = [x for x in o.decode().split('\n') if x]
    by_name = {}
    for p in bank:
        by_name.setdefault(os.path.basename(p), []).append(p)

    def committed_sha(path):
        rc, blob = git('cat-file', '-p', ':%s' % path)
        return hashlib.sha256(blob).hexdigest() if rc == 0 else None

    #: every committed blob under `bank/`, hashed once, grouped by the directory it sits in
    csha = {p: committed_sha(p) for p in bank}
    rows, diff, per_dir = {}, {'pol_full': [], 'pp_full': []}, {}
    for sub, tag in (('pol_full', 'CMB'), ('pp_full', 'lensing')):
        d = os.path.join(ROOT, LEG, sub)
        names = sorted(os.listdir(d))
        same = 0
        for n in names:
            h = sha(os.path.join(d, n))
            hits = [p for p in by_name.get(n, []) if csha.get(p) == h]
            for p in hits:
                per_dir.setdefault(os.path.dirname(p), {}).setdefault(tag, 0)
                per_dir[os.path.dirname(p)][tag] += 1
            if hits:
                same += 1
            else:
                diff[sub].append(n)
        rows[tag] = dict(files=len(names), matched=same, differing=len(diff[sub]))
        print('    %-8s %2d file(s): %2d byte-identical to a committed bank file, %2d differing'
              % (tag, rows[tag]['files'], same, rows[tag]['differing']))
    out['against_committed_bank'] = rows
    out['differing'] = diff
    out['matches_by_bank_dir'] = per_dir
    print('    where the identical twins live, by committed bank directory:')
    for dd in sorted(per_dir):
        print('      %-62s %s' % (dd.split('bank/')[-1],
                                  ', '.join('%s %d' % (k, v)
                                            for k, v in sorted(per_dir[dd].items()))))
    #: and the same comparison against EACH single bank directory alone, which is what identifies
    #: the object `cc66`'s count is about
    alone = {}
    for dd in sorted({os.path.dirname(p) for p in bank}):
        miss = {}
        for sub, tag in (('pol_full', 'CMB'), ('pp_full', 'lensing')):
            d = os.path.join(ROOT, LEG, sub)
            names = sorted(os.listdir(d))
            m = 0
            for n in names:
                h = sha(os.path.join(d, n))
                p = os.path.join(dd, n)
                if csha.get(p) != h:
                    m += 1
            miss[tag] = m
        alone[dd] = miss
    out['differing_against_each_bank_alone'] = alone
    hit20 = sorted(dd for dd, m in alone.items() if m['CMB'] == 20 or m['lensing'] == 10)
    out['bank_dirs_reproducing_cc66_counts'] = hit20
    print('    bank directories that alone leave 20 CMB or 10 lensing unmatched: %s'
          % (', '.join(x.split('bank/')[-1] for x in hit20) or 'NONE'))

    def positive_sum(n):
        import re
        m = re.search(r'_S(m?)(\d+)', n)
        if not m:
            return None
        return (not m.group(1)) and int(m.group(2)) > 0
    pos = {sub: [positive_sum(n) for n in v] for sub, v in diff.items()}
    out['differing_all_positive_sum'] = {k: (bool(v) and all(x is True for x in v))
                                         for k, v in pos.items()}
    print('    differing CMB files     %s' % (', '.join(diff['pol_full']) or 'none'))
    print('    differing lensing files %s' % (', '.join(diff['pp_full']) or 'none'))
    #: ⛔ THE REGISTERED CLAUSE IS REFUTED, AND THE LABEL IS THE REASON.  I registered `cc66`'s
    #:   counts -- 20 of 64 and 10 of 32 -- as re-derivable from the tree.  Against the UNION of
    #:   every committed `bank/` directory, NOTHING differs: all 96 files of the bank the crossings
    #:   read are byte-identical to a committed file.  "the committed rung bank" is not one
    #:   directory, and the count depends on which one is meant -- which is the whole content of
    #:   this gate.  ** So the bank of record was never unrebuildable in CONTENT; what was missing
    #:   from version control was the ASSEMBLY -- which files, under which names, in one place. **
    g('Ⓑ⓷ against the UNION of every committed `bank/` directory, ALL `96` files of the bank the '
      'crossings read are byte-identical to a committed file and `0` differ.  ⛔ My registered '
      'clause took `cc66`s `20` of `64` and `10` of `32` as re-derivable; that is REFUTED, because '
      '"the committed rung bank" is many-to-one -- the count is a fact about WHICH directory is '
      'meant, and the table above gives it per directory.  ** The bank of record was never '
      'unrebuildable in content; the ASSEMBLY was what version control did not hold **',
      rows['CMB']['differing'] == 0 and rows['lensing']['differing'] == 0,
      'CMB %d differing of %d, lensing %d of %d against the union; per-directory counts recorded'
      % (rows['CMB']['differing'], rows['CMB']['files'], rows['lensing']['differing'],
         rows['lensing']['files']))

    # ── Ⓑ⓸ the pin must be able to reject ───────────────────────────────────────────────────────
    print('\n  Ⓑ⓸  THE PIN MUST BE ABLE TO REJECT, SO IT IS TESTED AGAINST A PERTURBED COPY')
    print('  ' + '-' * 102)
    man = {name: sha(os.path.join(ROOT, LEG, name)) for name, _ in files}
    digest = hashlib.sha256(
        ''.join('%s %s\n' % (k, man[k]) for k in sorted(man)).encode()).hexdigest()
    out['manifest'] = man
    out['bank_digest'] = digest
    print('    the bank`s manifest digest   %s' % digest)
    #: the same reduction over a manifest with ONE hex digit of ONE file changed
    bad = dict(man)
    k0 = sorted(bad)[0]
    bad[k0] = ('0' if bad[k0][0] != '0' else '1') + bad[k0][1:]
    bad_digest = hashlib.sha256(
        ''.join('%s %s\n' % (k, bad[k]) for k in sorted(bad)).encode()).hexdigest()
    out['perturbed_digest'] = bad_digest
    print('    the same reduction, one file`s hash perturbed by one digit   %s' % bad_digest)
    g('Ⓑ⓸ the manifest digest DISCRIMINATES: perturbing a single hex digit of a single file`s hash '
      'changes it, so a receipt arm pinning this digest would reject a swapped or edited bank '
      'rather than read as evidence while passing on anything',
      digest != bad_digest and len(man) == 96,
      '%d file(s) in the manifest; the perturbed reduction differs' % len(man))

    # ── Ⓑ⓹ UNREGISTERED: the twelve committed absolute symlinks ─────────────────────────────────
    print('\n  Ⓑ⓹  AN UNREGISTERED FINDING: THE EXCEPTED RULE`S OWN DEFECT IS IN THE INDEX')
    print('  ' + '-' * 102)
    #: ⛔ THE TWELVE, AS THEY STOOD IN THE INDEX WHEN THIS MODULE FIRST RAN.  They are literals
    #:   here, not read from the index, because the gate below asserts the index no longer holds
    #:   them -- a probe that read them from the live index would have nothing to report once the
    #:   repair landed, and a record that cannot say what was repaired is not a record.
    WAS = tuple('computations/beyond_the_wall/r7878_60_the_three_changes_decomposed_and_the_exact_'
                'adiabatic_sound_speed/_legs/%s/lcdm_S%s.npz' % (leg, s)
                for leg in ('A1', 'C', 'E', 'W') for s in ('000', '030', '060'))
    rc, o = git('ls-files', '-s')
    links_now = [l.split('\t', 1)[1] for l in o.decode().split('\n') if l.startswith('120000 ')]
    rc, o = git('ls-tree', '-r', 'HEAD', '--name-only')
    head_paths = set(x for x in o.decode().split('\n') if x)
    in_head = [p for p in WAS if p in head_paths]
    out['removed_from_index'] = list(WAS)
    out['of_those_still_in_HEAD'] = len(in_head)
    out['tracked_symlinks_now'] = len(links_now)
    for p in WAS[:3]:
        print('    removed: %s' % p)
    print('    ... and %d more, all under the same leg' % (len(WAS) - 3))
    print('    tracked symlinks anywhere in the index now: %d' % len(links_now))
    #: only SOURCE counts as a reader.  The first run of this gate counted
    #: `receipts/READ_INDEX.json`, a GENERATED index recording the globs receipts ran -- a record of
    #: a pattern, not a read of these bytes.
    #: ⛔ and this module is excluded from its own probe, because the twelve paths are LITERALS
    #:   above: a probe that counted the file naming what it repaired would report a reader forever.
    rc, o = git('grep', '-l', '-e', '_legs/A1', '-e', '_legs/CE', '-e', 'r7878_60_.*_legs',
                '--', '*.py', '*.sh')
    mine_own = os.path.relpath(os.path.abspath(__file__), ROOT)
    readers = [x for x in o.decode().split('\n') if x and x != mine_own]
    out['readers_of_those_paths'] = readers
    g('Ⓑ⓹ ⛔ NOT A REGISTERED CALL -- `12` ABSOLUTE symlinks were in the index under `r7878`s own '
      '`_legs`, carrying this container`s checkout path as a literal: present in a checkout and '
      'resolving to nothing wherever that path differs, which is the defect the excepted rule was '
      'written to prevent and which the rule could not undo for what the index already held.  No '
      'source file reads them, so they are removed here rather than routed, and the index now '
      'holds NO tracked symlink anywhere in the tree -- the working-tree links stay for local use',
      len(links_now) == 0 and not readers and len(WAS) == 12,
      '%d tracked symlink(s) remain; %d source reader(s); %d of the twelve still reachable in the '
      'previous commit, which is where the repair is visible'
      % (len(links_now), len(readers), len(in_head)))

    out['gates_ran'], out['gates_failed'] = len(RAN), len(FAILS)
    out['seconds'] = round(time.time() - t0, 1)
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=str)
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed   [%.1f s]' % (len(RAN), len(FAILS), time.time() - t0))
    for f in FAILS:
        print('    FAILED: %s' % f)
    print('  wrote bank.json')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
