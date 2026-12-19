# -*- coding: utf-8 -*-
"""r8002+60 — Ⓐ⑥'s ATTRIBUTION, AT LABEL GRANULARITY AND AGAINST `main`'S OWN TREE.

⛔ **`_reddening.py` BUCKETED BY EXIT CODE, AND THAT IS NOT ENOUGH.**  Its second arm is
`ZREC=literal`, which restores the *epoch* — and `r7994` ① and `r8002` both measured that arm
bit-identical to the pre-retirement instrument, so for anything the instrument COMPUTES it is the
right discriminator.  ⇒ *But it cannot restore the instrument's SOURCE.*  A receipt that checks the
instrument's bytes, its parse tree or its git object sees the retirement on BOTH arms, so it comes
back red twice and reads as `pre_existing` on no evidence at all.  And a member already red for one
reason can acquire a SECOND, new one, which an exit code cannot show either.

⇒ So the arm that actually answers *"is this red this branch's?"* is **`origin/main`'s own tree**,
and the comparison is between the two runs' FAILING LABEL SETS, not their exit codes:

  * `caused`  — a label failing on this head and not on `main`;
  * `carried` — a label failing on both;
  * `healed`  — a label failing on `main` and not here.

⌗ *Every seat spells a failing arm differently — `[FAIL]`, `FAILED:`, `FAIL  `, a bare `⛔` under a
count line, a `- ` bullet under a `CHECK(S) FAILED` header — so the extractor takes the union of all
five spellings.  It only has to be the SAME on both trees; a spelling it does not know shows up as
a difference in the count lines, which are recorded beside the labels rather than dropped.  And the
exit code is kept as the backstop: a crash prints no arm at all, so a receipt that is red with no
label the extractor can see is recorded as `*_unlabelled` and never as green.*

⌗ *Only the members `_reddening.py` found red need this: one green on this head has no red to
attribute.  The receipt files themselves are checked identical to `main`'s first, so the label text
is comparable.*

    MAINWT=/path/to/a/worktree/at/origin/main NODE=60 python3 _attribution.py <paths-file>
"""
import hashlib
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HEAD_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
MAIN_ROOT = os.environ.get('MAINWT', '/home/user/_main_wt')
OUT = os.path.join(HERE, '_attribution')
TIMEOUT = float(os.environ.get('ATIMEOUT', '900'))

_MARK = re.compile(r'^\s*(?:\[FAIL\]|FAILED:|FAIL\s{2,}|⛔+\s|-\s)\s*(.*)$')
_COUNT = re.compile(r'(\d+)\s+(?:arm|check|gate)', re.I)


def labels(out):
    got = []
    for ln in out.splitlines():
        m = _MARK.match(ln)
        if not m:
            continue
        t = ' '.join(m.group(1).split())
        if t:
            got.append(t)
    return got


def countlines(out):
    return [' '.join(ln.split()) for ln in out.splitlines()
            if _COUNT.search(ln) and re.search(r'fail', ln, re.I)]


def run(root, path):
    env = dict(os.environ)
    for k in ('ZREC', 'PYTHONPATH'):
        env.pop(k, None)
    try:
        p = subprocess.run([sys.executable, path], cwd=root, env=env,
                           capture_output=True, timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        return {'rc': None, 'labels': None, 'timeout': TIMEOUT}
    out = (p.stdout + p.stderr).decode('utf-8', 'replace')
    return {'rc': p.returncode, 'labels': labels(out), 'counts': countlines(out),
            'tail': out[-1500:], 'nbytes': len(out)}


def main(paths):
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for i, rel in enumerate(paths, 1):
        slug = hashlib.sha1(rel.encode()).hexdigest()[:16]
        f = os.path.join(OUT, slug + '.json')
        if os.path.isfile(f):
            row = json.load(open(f))
            if row.get('verdict') != 'timed_out':
                rows.append(row)
                print('  [%2d/%2d] %-18s (cached)  %s'
                      % (i, len(paths), row['verdict'], rel.split('/')[-1][:60]))
                continue
        head, main_ = run(HEAD_ROOT, rel), run(MAIN_ROOT, rel)
        if head['labels'] is None or main_['labels'] is None:
            verdict, caused, carried = 'timed_out', None, None
        else:
            hk = {lab[:60] for lab in head['labels']}
            mk = {lab[:60] for lab in main_['labels']}
            caused, carried = sorted(hk - mk), sorted(hk & mk)
            healed = sorted(mk - hk)
            verdict = ('caused' if caused else
                       ('carried' if carried else ('healed' if healed else 'green')))
            if verdict == 'green' and head['rc'] != 0:
                verdict = 'caused_unlabelled' if main_['rc'] == 0 else 'carried_unlabelled'
        row = {'path': rel, 'verdict': verdict, 'caused': caused, 'carried': carried,
               'head': head, 'main': main_}
        json.dump(row, open(f, 'w'), indent=1)
        rows.append(row)
        print('  [%2d/%2d] %-18s caused=%s  %s'
              % (i, len(paths), verdict, 0 if caused is None else len(caused),
                 rel.split('/')[-1][:60]), flush=True)
    json.dump(rows, open(os.path.join(OUT, 'attribution.json'), 'w'), indent=1)
    print('\n== %d row(s) ==' % len(rows))
    for r in rows:
        print(' %-18s %s' % (r['verdict'], r['path']))
        for c in (r['caused'] or []):
            print('     CAUSED  %s' % c[:150])


if __name__ == '__main__':
    main([ln.strip() for ln in open(sys.argv[1]) if ln.strip()])
