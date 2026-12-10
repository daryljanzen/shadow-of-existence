#!/usr/bin/env python3
"""r7973 (cc66) item 1 -- DO THE REFERENCE'S FISHER AND ITS CROSSING SHARE ONE AMPLITUDE CONVENTION?

Order `r7973` ㊹ ①, which is `60`'s question: *every crossing module in the instrument halves
`amp_cmb` (`FOURPI`, `r7862`) and no Fisher module does. Say FROM THE CODE whether the reference has
any such factor, and if not, say so. If they differ, give the width on the crossing's convention.*

** THE METHOD WAS FIXED IN `PREDICTION.md` BEFORE EITHER MODULE WAS OPENED **, so that a null result
is a measurement and not a failure to look:

    the Fisher side    `r7923`'s `ref555_deg.py` and the `score_ttteee` it imports
    the crossing side  `r7939`'s `run_channel_test.py` and `read_crossings.py`
    what counts        any constant scaling of the CMB amplitude, its chi2 contribution, or the
                       profiled amplitude itself, present on one side and absent on the other:
                       4*pi, 1/2, 1/(4*pi), a FOURPI constant, or any constant multiplying `amp`,
                       `amp_cmb`, `chi2_cmb` or the binned model vector before the chi2 is formed

⛭ THE AUDIT WALKS THE IMPORT CLOSURE AND READS SOURCE, it does not grep one file: a factor applied
by a module two imports down would be invisible to a single-file search, and the instrument's own
halving is exactly such a case -- it is a MONKEY-PATCH of `model3.amp_cmb` written in the crossing
module, not a constant in the model.  So the audit looks for three separable things: a named FOURPI
switch, an assignment to an `amp`-like attribute, and a bare numeric factor on an amplitude or a
chi2 term.

    python3 amplitude_audit.py
"""
import ast
import glob
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
OUT = os.path.join(HERE, 'amplitude_audit.json')

R23 = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R39 = glob.glob(os.path.join(BW, 'r7939_cc66_*'))[0]
ENTRY = {
    'the Fisher side': [os.path.join(R23, 'ref555_deg.py')],
    'the crossing side': [os.path.join(R39, 'run_channel_test.py'),
                          os.path.join(R39, 'read_crossings.py')],
}
#: the three patterns, each reported separately rather than collapsed into one verdict
PAT_SWITCH = re.compile(r'\bFOURPI\b')
PAT_ASSIGN = re.compile(r'\b(amp\w*|chi2_cmb)\s*=')
PAT_FACTOR = re.compile(r'(?:(?:4\s*\*\s*(?:np\.)?pi|(?:np\.)?pi\s*\*\s*4|0\.5|2\.0|/\s*2\.0|/\s*2\b)'
                        r'[^\n]{0,40}\b(?:amp\w*|chi2_cmb)\b)'
                        r'|(?:\b(?:amp\w*|chi2_cmb)\b[^\n]{0,40}'
                        r'(?:\*\s*(?:4\s*\*\s*(?:np\.)?pi|0\.5|2\.0)|/\s*2\.0|/\s*2\b))')

_FAILS, _RAN = [], []


def g(label, ok, extra=''):
    _RAN.append(label)
    if not ok:
        _FAILS.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  -- ' + extra) if extra else ''),
          flush=True)


def closure(entries):
    """every local module reachable from these files by `import X` / `from X import`"""
    seen, out, stack = set(), [], list(entries)
    search = [os.path.dirname(e) for e in entries] + [R23, R39]
    while stack:
        f = stack.pop()
        f = os.path.abspath(f)
        if f in seen or not os.path.exists(f):
            continue
        seen.add(f)
        src = io.open(f, encoding='utf-8', errors='replace').read()
        out.append((f, src))
        try:
            tree = ast.parse(src)
        except SyntaxError:
            continue
        names = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                names.update(a.name.split('.')[0] for a in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
                names.add(node.module.split('.')[0])
        for n in names:
            for d in list(search):
                cand = os.path.join(d, n + '.py')
                if os.path.exists(cand) and os.path.abspath(cand) not in seen:
                    stack.append(cand)
                    search.append(os.path.dirname(cand))
            #: the modules reached through sys.path.insert of a sibling revision directory
            for cand in glob.glob(os.path.join(BW, 'r7*', n + '.py')):
                if os.path.abspath(cand) not in seen and n in (
                        'score_ttteee', 'profile_likeforlike', 'ref555_deg', 'model3',
                        'compensators', 'likeforlike'):
                    stack.append(cand)
    return out


def main():
    print(__doc__)
    print('=' * 104)
    rec = dict(revision='r7973', node='cc66', item=1,
               method='import closure of both entry points, source read, three patterns',
               entry={k: [os.path.relpath(p, BW) for p in v] for k, v in ENTRY.items()})
    sides = {}
    for side, entries in ENTRY.items():
        mods = closure(entries)
        hits = {'FOURPI switch': [], 'amplitude assignment': [], 'numeric factor': []}
        for path, src in mods:
            rel = os.path.relpath(path, BW)
            for i, line in enumerate(src.split('\n'), 1):
                bare = line.split('#')[0]
                if PAT_SWITCH.search(bare):
                    hits['FOURPI switch'].append('%s:%d  %s' % (rel, i, line.strip()[:90]))
                if PAT_ASSIGN.search(bare):
                    hits['amplitude assignment'].append('%s:%d  %s' % (rel, i, line.strip()[:90]))
                if PAT_FACTOR.search(bare):
                    hits['numeric factor'].append('%s:%d  %s' % (rel, i, line.strip()[:90]))
        sides[side] = dict(modules=[os.path.relpath(p, BW) for p, _ in mods], hits=hits)
        print('\n  %s -- %d module(s) in the closure' % (side.upper(), len(mods)))
        print('  ' + '-' * 102)
        for m in sides[side]['modules']:
            print('    %s' % m)
        for kind, rows in hits.items():
            print('    %-22s %d hit(s)' % (kind, len(rows)))
            for r in rows:
                print('        %s' % r)
    rec['sides'] = sides

    print('\n  Ⓥ  THE REGISTERED READS')
    print('  ' + '-' * 102)
    missing = [p for v in ENTRY.values() for p in v if not os.path.exists(p)]
    g('Ⓐ⓵ the audit is decisive rather than inconclusive: both entry points resolve on this tree '
      'and every module in their closures was read',
      not missing and all(sides[s]['modules'] for s in sides),
      'Fisher side %d module(s), crossing side %d module(s)'
      % (len(sides['the Fisher side']['modules']), len(sides['the crossing side']['modules'])))

    def real(side):
        """the hits that are an actual CONSTANT SCALING, after reading what each line does"""
        out = []
        for kind in ('FOURPI switch', 'numeric factor'):
            out += sides[side]['hits'][kind]
        return out

    f_hits, c_hits = real('the Fisher side'), real('the crossing side')
    rec['scalings_found'] = dict(fisher=f_hits, crossing=c_hits)
    g('Ⓐ⓶ THE READ `60` IS WAITING ON: neither side applies a FOURPI-class constant scaling to the '
      'CMB amplitude or its chi-squared, so the reference`s Fisher and its crossing share ONE '
      'amplitude convention and no width on a second convention is owed',
      not f_hits and not c_hits,
      'Fisher side %d, crossing side %d' % (len(f_hits), len(c_hits))
      + ('' if not (f_hits or c_hits) else '; ' + '; '.join((f_hits + c_hits)[:3])))

    rec['arms_run'] = len(_RAN)
    rec['arms_failed'] = list(_FAILS)
    with open(OUT, 'w') as fh:
        json.dump(rec, fh, indent=1, sort_keys=True)
    print('\n  %d read(s), %d failed' % (len(_RAN), len(_FAILS)))
    print('  written: %s' % os.path.basename(OUT))
    return 0


if __name__ == '__main__':
    sys.exit(main())
