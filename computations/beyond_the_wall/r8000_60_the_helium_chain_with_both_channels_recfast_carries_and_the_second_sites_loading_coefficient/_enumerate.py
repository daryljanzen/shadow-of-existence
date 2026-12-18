# -*- coding: utf-8 -*-
"""r8000+60 Ⓔ — the reds, enumerated BY SEARCH and classified BY EXECUTION.

69's instruction of `r7999`: the population must include the receipts that reach the solver through
the HIERARCHY modules, not only the instrument's own readers -- the red `70`'s nightly caught at
`r7997` escaped `r7998`'s enumeration for exactly that reason.

THE POPULATION IS BUILT FROM THE IMPORT GRAPH, not by hand.  Seed: the two modules this change
touches (`RD_diffusion_direct`, and `ACOUSTIC_two_arm`, which imports it).  Closure: any module under
`storyboard_receipts/`, `receipts/` or `computations/beyond_the_wall/` that imports a member, or
reads a member's SOURCE by path.  Receipts in the closure are then RUN, and every red is re-run with
`HEEVOLVE=0 RBSOLV=0` on the same tree to separate value-caused from reachable.

    NODE=60 python3 _enumerate.py            # writes enumeration.json
"""
import io
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
OUT = os.path.join(HERE, 'enumeration.json')
SEED = ('RD_diffusion_direct', 'ACOUSTIC_two_arm')
DIRS = ('storyboard_receipts', 'receipts', os.path.join('computations', 'beyond_the_wall'))


def _py_files():
    for d in DIRS:
        for dp, _dn, fn in os.walk(os.path.join(ROOT, d)):
            for f in fn:
                if f.endswith('.py'):
                    yield os.path.join(dp, f)


def closure():
    """every module that reaches the seed, by import name or by reading its source path.

    Built ONCE as an index of the identifiers each file imports or names as a path, then closed over
    the graph -- so the population is the import graph's reachable set and not a hand-written list.
    """
    files = sorted(_py_files())
    imp = re.compile(r'(?:^|\n)\s*(?:import|from)\s+([A-Za-z_][A-Za-z0-9_]*)')
    pth = re.compile(r'([A-Za-z_][A-Za-z0-9_]*)\.py')
    idx, stem_of = {}, {}
    for f in files:
        try:
            s = io.open(f, encoding='utf-8', errors='replace').read()
        except OSError:
            continue
        idx[f] = (set(imp.findall(s)), set(pth.findall(s)))
        stem_of[f] = os.path.splitext(os.path.basename(f))[0]
    #: ⛭ a receipt is in the frontier too, not only a library module: the red `70`'s nightly caught
    #:   reaches the solver through a PRODUCER that names an OWNER receipt, so cutting receipt
    #:   edges would drop exactly the receipt `69`'s instruction of `r7999` names.
    #: ⛭ and only through a stem that is UNIQUE in the scanned tree.  A module name is how a Python
    #:   import reaches a file, so a stem carried by several files (`cost.py`, `control.py`, ... in
    #:   one revision directory each) cannot be followed without saying WHICH file was meant, and
    #:   following it by name alone pulls in every reader of every file that shares the spelling.
    #:   Those stems are recorded as ambiguous and NOT followed, which is a disclosed narrowing.
    stem_count = {}
    for f in idx:
        stem_count[stem_of[f]] = stem_count.get(stem_of[f], 0) + 1
    ambiguous = sorted(k for k, v in stem_count.items() if v > 1)
    names, reach, rounds = set(SEED), {}, 0
    while True:
        rounds += 1
        grew = False
        for f, (imports, paths) in idx.items():
            if f in reach:
                continue
            hit = sorted(imports & names)
            if hit:
                reach[f] = 'imports %s' % hit[0]
            else:
                hit = sorted(paths & names)
                if hit:
                    reach[f] = 'reads %s.py by path' % hit[0]
            if (f in reach and stem_of[f] not in names
                    and stem_count[stem_of[f]] == 1):
                names.add(stem_of[f])
                grew = True
        if not grew or rounds > 12:
            break
    return reach, sorted(names), rounds, ambiguous


def _env(**extra):
    env = dict(os.environ)
    env.update(OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1', NODE='60')
    for k in ('HEEVOLVE', 'RBSOLV'):
        env.pop(k, None)
    env.update({k: v for k, v in extra.items() if v is not None})
    return env


def run_one(path, **extra):
    t = time.time()
    try:
        p = subprocess.run([sys.executable, os.path.basename(path)], cwd=os.path.dirname(path),
                           env=_env(**extra), capture_output=True, text=True, timeout=3600)
        rc, tail = p.returncode, (p.stdout + p.stderr)[-1500:]
    except subprocess.TimeoutExpired:
        rc, tail = 124, 'TIMEOUT'
    return dict(rc=rc, seconds=round(time.time() - t, 1), tail=tail)


def main():
    t0 = time.time()
    print(__doc__)
    reach, names, rounds, ambiguous = closure()
    #: ⛔ the revision's OWN receipt is in the closure and is NOT run here: it reads the record this
    #:   file writes, so running it inside the population would be circular -- it would be red for
    #:   the want of a file that does not exist until this run ends.  It is named as excluded and
    #:   run on its own afterwards, which is where its result belongs.
    own = [f for f in reach if 'ninth_part_is_recfasts_whole_helium_chain' in os.path.basename(f)]
    receipts = sorted(f for f in reach
                      if (os.sep + 'receipts' + os.sep) in f
                      and not os.path.basename(f).startswith('_')
                      and f not in own)
    print('  closure: %d module(s) over %d round(s); %d module name(s) in the graph'
          % (len(reach), rounds, len(names)), flush=True)
    print('  of those, %d are receipts and will be RUN' % len(receipts), flush=True)
    #: the hierarchy modules are in the graph by construction -- name them, do not assume them
    hier = sorted(os.path.relpath(f, ROOT) for f in reach
                  if os.path.basename(f).startswith(('HIER_', 'RD_', 'ROBUST_', 'RADSCAN')))
    rec = dict(revision='r8000', node='60', item='Ⓔ the reds, by search and by execution',
               closure_size=len(reach), rounds=rounds, module_names=names,
               ambiguous_stems_not_followed=ambiguous,
               hierarchy_modules_in_graph=hier,
               own_receipt_excluded=[os.path.relpath(f, ROOT) for f in own],
               reached={os.path.relpath(f, ROOT): why for f, why in sorted(reach.items())})
    res, reds = {}, []
    for i, f in enumerate(receipts, 1):
        rel = os.path.relpath(f, ROOT)
        r = run_one(f)
        res[rel] = r
        flag = 'PASS' if r['rc'] == 0 else 'RED '
        if r['rc'] != 0:
            reds.append(rel)
        print('  [%s] %3d/%3d  %5.1fs  %s' % (flag, i, len(receipts), r['seconds'], rel),
              flush=True)
    rec['ran'] = {k: dict(rc=v['rc'], seconds=v['seconds']) for k, v in res.items()}
    rec['reds'] = reds
    print('\n  %d receipt(s) run, %d red' % (len(receipts), len(reds)), flush=True)

    # ── classify every red BY EXECUTION on the same tree with the change switched off ─────────
    cls = {}
    for rel in reds:
        f = os.path.join(ROOT, rel)
        off = run_one(f, HEEVOLVE='0', RBSOLV='0')
        cls[rel] = dict(rc_as_landed=res[rel]['rc'], rc_with_change_off=off['rc'],
                        value_caused=bool(off['rc'] == 0),
                        tail_as_landed=res[rel]['tail'][-700:])
        print('  [%s] %s' % ('VALUE' if off['rc'] == 0 else 'REACH', rel), flush=True)
    rec['classified'] = cls
    rec['value_caused'] = sorted(k for k, v in cls.items() if v['value_caused'])
    rec['reachable'] = sorted(k for k, v in cls.items() if not v['value_caused'])
    rec['seconds'] = round(time.time() - t0, 1)
    io.open(OUT, 'w', encoding='utf-8').write(json.dumps(rec, indent=1, sort_keys=True,
                                                         ensure_ascii=False, default=float))
    print('\n  wrote %s  (%.1f s)' % (os.path.relpath(OUT, ROOT), rec['seconds']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
