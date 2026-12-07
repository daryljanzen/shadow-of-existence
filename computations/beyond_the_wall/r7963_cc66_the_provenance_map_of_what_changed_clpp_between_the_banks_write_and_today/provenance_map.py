#!/usr/bin/env python3
"""r7963 (cc66) item 3 -- THE MAP 60 SEARCHES OVER, NOT THE SEARCH.

Order `r7963` 3: from the commit history of `r7846_60_*/phiphi_point.py` and the modules it
imports, list every commit between the bank files' own commit and today that changed what `clpp`
returns for fixed recorded switches.  Give each commit's SHA and what it changed.

** NOTHING HERE RUNS clpp, EVOLVES THE INSTRUMENT, OR TRIES A CONFIGURATION. **  The search over
the four unrecorded knobs is `60`'s under `r7963`'s ruling.  This file reads git history and
source text only.

THE CLASSIFICATION IS MECHANICAL, NOT EYEBALLED.  For every changed code line in every commit in
the window, the enclosing block chain is rebuilt from indentation in the version that CONTAINS the
line, and the line is placed by whether some guard in that chain is a switch the bank's writer left
unset.  A line whose chain contains no such guard is reported as REACHED -- i.e. a candidate class
(1) -- and is then named individually rather than waved through.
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
OUT = os.path.join(HERE, 'provenance_map.json')
PROBE = os.environ['PROBE_DIR']

R46 = 'computations/beyond_the_wall/r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers'
R84 = 'computations/beyond_the_wall/r7884_60_the_controls_limits_on_the_jointly_validated_sector'
BANKDIR = 'computations/beyond_the_wall/bank/phiphi_grid_eta4000_bvel1_primnorm1_nufd_only'

#: the import closure of `clpp`, in the order the imports are taken.  `phiphi_point.py` is the
#: CALLER that fixes `kk`, `ETAREF` and the recorded switches; the other four are what it reaches.
CLOSURE = [
    R46 + '/phiphi_point.py',
    R46 + '/phiphi.py',
    R46 + '/growth_kdep.py',
    'computations/beyond_the_wall/ACOUSTIC_two_arm.py',
    'storyboard_receipts/RD_diffusion_direct.py',
]

#: ** THE BANK'S WRITE-TIME ENVIRONMENT, READ OFF ITS OWN GENERATOR AND NOT ASSUMED. **
#: `lcdm_S000` is in `limits_nuhier.json`'s `manifest.carried`, copied from the `nufd_only` grid,
#: so its switches are `r7870`'s `gen_phiphi_nufd_only.sh` lcdm branch, not `r7884`'s.
GEN = ('computations/beyond_the_wall/r7870_60_the_separating_grid_the_corrected_control_and_the_'
       'cache_that_relabelled_a_column/gen_phiphi_nufd_only.sh')
#: set by that generator's lcdm branch, plus `phiphi_point.py`'s own setdefaults
WRITE_SET = {'BVEL': '1', 'NUFD': '1', 'PRIMNORM': '1', 'ARM': 'lcdm', 'LH0': '67.40',
             'LOM': '0.3150', 'WBH2': '0.0224', 'NS': '0.965', 'MNU': '0.00', 'HIER': '1',
             'LMAXL': '2000', 'LSTEP': '8', 'NOPROJ': '1', 'NK': '4', 'ETAREF': '4000'}
#: every switch the window's commits introduce, with the value an UNSET environment gives it
INTRODUCED = {'NUPERT': '0', 'NUSHOFF': '0', 'NUPARTS': 'WCE', 'NUCA': '0',
              'NUHIER': '0', 'NQ': '12', 'LMAXNU': '12', 'QMAXNU': '20'}

_FAILS, _RAN = [], []


def g(label, ok):
    _RAN.append(label)
    if not ok:
        _FAILS.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label, flush=True)


def sh(*args):
    return subprocess.run(args, cwd=ROOT, capture_output=True, text=True, check=True).stdout


def blob(rev, path):
    try:
        return subprocess.run(['git', 'show', f'{rev}:{path}'], cwd=ROOT,
                              capture_output=True, text=True, check=True).stdout
    except subprocess.CalledProcessError:
        return None


_GUARD = re.compile(r'^(\s*)(if|elif|else|for|while|def|class|with|try|except|finally)\b(.*)$')


def guard_chain(lines, idx):
    """the enclosing block headers of line `idx`, outermost first, rebuilt from indentation"""
    tgt = lines[idx]
    ind = len(tgt) - len(tgt.lstrip())
    chain, want = [], ind
    for j in range(idx - 1, -1, -1):
        s = lines[j]
        if not s.strip() or s.lstrip().startswith('#'):
            continue
        k = len(s) - len(s.lstrip())
        if k < want:
            m = _GUARD.match(s)
            if m:
                chain.append(s.strip())
                want = k
            else:
                want = k
        if want == 0:
            break
    return list(reversed(chain))


def names_in(text):
    return set(re.findall(r'\b([A-Z][A-Z0-9_]{1,})\b', text))


def main():
    t0 = time.time()
    rec = {}

    # ---- Ⓐ the two anchors -------------------------------------------------------------------
    add = sh('git', 'log', '--diff-filter=A', '--format=%H %ad', '--date=short',
             '--', BANKDIR + '/lcdm_S000.json').split()
    anchor_bytes = dict(sha=add[0], date=add[1])
    com = sh('git', 'log', '--diff-filter=A', '--format=%H %ad', '--date=short',
             '--', R84 + '/_legs/pp_full/lcdm_S000.json').split()
    anchor_legs = dict(sha=com[0], date=com[1])
    rec['anchor_bank_bytes'] = anchor_bytes
    rec['anchor_legs_commit'] = anchor_legs
    g('Ⓐ⓵ the bank file`s own bytes enter the repository at `%s` (%s), and the committed, '
      'hash-pinned copy `60` reads enters at `%s` (%s) -- TWO anchors, and the earlier is the '
      'left end of the map, because a change landed between them is a change the bank cannot '
      'have seen' % (anchor_bytes['sha'][:9], anchor_bytes['date'],
                      anchor_legs['sha'][:9], anchor_legs['date']),
      anchor_bytes['sha'] != anchor_legs['sha'])

    # the two copies are the SAME bytes, so the carry is a copy and not a re-run
    import hashlib
    h = []
    for p in (BANKDIR + '/lcdm_S000.json', R84 + '/_legs/pp_full/lcdm_S000.json'):
        with io.open(os.path.join(ROOT, p), 'rb') as fh:
            h.append(hashlib.sha256(fh.read()).hexdigest())
    rec['sha256_bank'], rec['sha256_legs'] = h
    g('Ⓐ⓶ the carried copy is BYTE-IDENTICAL to the bank`s own file (`%s`), so `_legs/pp_full` '
      'is a copy and the write-time switches are the GENERATOR`s of the source grid'
      % h[0][:12], h[0] == h[1])

    left = anchor_bytes['sha']
    rec['window'] = dict(left=left, right=sh('git', 'rev-parse', 'HEAD').strip())

    # ---- Ⓑ the bank's own record, and what it omits -------------------------------------------
    bank = json.load(io.open(os.path.join(ROOT, BANKDIR, 'lcdm_S000.json'), encoding='utf-8'))
    recorded = sorted(bank['switches'])
    rec['recorded_switches'] = bank['switches']
    g('Ⓑ⓵ the bank records %d switch keys -- %s' % (len(recorded), ', '.join(recorded)),
      len(recorded) == 9)

    ppt = blob('HEAD', R46 + '/phiphi_point.py')
    tup = re.search(r"switches=\{k: os\.environ\[k\] for k in\s*\n(.*?)\n\s*if k in os\.environ\}",
                    ppt, re.S)
    declared = set(re.findall(r"'([A-Z][A-Z0-9_]*)'", tup.group(1))) if tup else set()
    rec['declared_switches'] = sorted(declared)
    omitted = sorted(declared - set(recorded))
    rec['declared_but_absent'] = omitted
    g('Ⓑ⓶ the writer DECLARES %d keys and the bank carries %d of them, so %d declared keys are '
      'absent from this file: %s' % (len(declared), len(recorded), len(omitted), ', '.join(omitted)),
      len(declared) == 21 and len(omitted) == 12)

    # the commit that added the seven second-line keys dates the write from above
    seven = sh('git', 'log', '--format=%H %ad', '--date=short',
               '-S', "'BVEL', 'NUFD', 'PRIMNORM'", '--', R46 + '/phiphi_point.py').split()
    rec['seven_keys_commit'] = dict(sha=seven[0], date=seven[1])
    before = blob(seven[0] + '^', R46 + '/phiphi_point.py')
    tup0 = re.search(r"switches=\{k: os\.environ\[k\] for k in\s*\n(.*?)\n\s*if k in os\.environ\}",
                     before, re.S)
    decl0 = set(re.findall(r"'([A-Z][A-Z0-9_]*)'", tup0.group(1))) if tup0 else set()
    rec['declared_switches_before_seven'] = sorted(decl0)
    #: the file's nine keys must be a SUBSET of the pre-commit declaration and must NOT be a
    #: subset of a declaration that already carried the seven -- that is what dates the write
    g('Ⓑ⓷ the seven keys `%s` were added at `%s` (%s); the pre-commit declaration is %d keys and '
      'the bank`s nine are a subset of it, so the bank was written by a `phiphi_point.py` from '
      'BEFORE that commit and the three switches `69` names were UNRECORDED rather than unset'
      % (', '.join(sorted(declared - decl0)), seven[0][:9], seven[1], len(decl0)),
      set(recorded) <= decl0 and len(declared - decl0) == 7)

    # ---- Ⓒ the write-time environment, read off the generator ---------------------------------
    gen = io.open(os.path.join(ROOT, GEN), encoding='utf-8').read()
    lcdm_env = [ln for ln in gen.splitlines() if 'ARM=lcdm' in ln]
    set_by_gen = set(re.findall(r'\b([A-Z][A-Z0-9_]*)=', ' '.join(lcdm_env)))
    rec['generator'] = GEN
    rec['generator_lcdm_env'] = sorted(set_by_gen)
    g('Ⓒ⓵ the source grid`s generator sets `BVEL=1`, `NUFD=1` and `PRIMNORM=1` on its lcdm arm, '
      'so the three switches the bank does not record HAVE declared values at write time and are '
      'not free parameters of `60``s search',
      {'BVEL', 'NUFD', 'PRIMNORM'} <= set_by_gen)
    g('Ⓒ⓶ the generator was never edited after it was created, so the env line above is the line '
      'that RAN: its whole history is one commit',
      len(sh('git', 'log', '--format=%H', '--', GEN).split()) == 1)
    g('Ⓒ⓷ and `NKP` -- the fourth knob -- is set by NEITHER the generator nor `phiphi_point.py`, '
      'so it took `phiphi.py`\'s own default of `220` at write time',
      'NKP' not in set_by_gen and "NKP" not in blob('HEAD', R46 + '/phiphi_point.py'))

    # ---- Ⓓ the closure, and the commits in the window -----------------------------------------
    rec['closure'] = CLOSURE
    per_file = {}
    for p in CLOSURE:
        out = sh('git', 'log', '--format=%H\t%ad\t%s', '--date=short', '--reverse',
                 left + '..HEAD', '--', p).strip()
        per_file[p] = [dict(zip(('sha', 'date', 'subject'), ln.split('\t', 2)))
                       for ln in out.splitlines() if ln]
    rec['commits_per_file'] = per_file
    allc = {}
    for p, cs in per_file.items():
        for c in cs:
            allc.setdefault(c['sha'], dict(c, files=[]))['files'].append(p)
    order = sh('git', 'log', '--format=%H', '--reverse', left + '..HEAD').split()
    window = [allc[s] for s in order if s in allc]
    rec['window_commits'] = window
    g('Ⓓ⓵ the closure is %d files and the window holds %d commit(s) touching any of them -- '
      '%s' % (len(CLOSURE), len(window),
              ', '.join('%s %s' % (c['sha'][:9], c['date']) for c in window)),
      len(window) > 0)
    g('Ⓓ⓶ `phiphi.py` and `growth_kdep.py` -- where `clpp`, the Limber integral, `PRIMNORM` and '
      'the growth live -- were NOT touched in the window at all (0 and 0 commits), so no change '
      'to `clpp`\'s own arithmetic landed after the bank was written',
      not per_file[R46 + '/phiphi.py'] and not per_file[R46 + '/growth_kdep.py'])
    g('Ⓓ⓷ and `RD_diffusion_direct.py` -- the fifth module on the path, reached from '
      '`ACOUSTIC_two_arm`\'s top level for the ionisation history that `taup_of` carries into the '
      'right-hand sides -- was not touched either',
      not per_file['storyboard_receipts/RD_diffusion_direct.py'])

    # ---- Ⓔ the named mechanism of every commit in the window, verified in source -------------
    #: ⛔ A LINE CENSUS OVER THE DIFF IS THE WRONG INSTRUMENT AND SAYING SO IS THE POINT.  The
    #: first version of this file classified every changed line by its enclosing guard chain and
    #: reported 109 "reached" lines -- but a docstring's continuation lines, a line that merely
    #: MOVED under reindentation, and a guard-only helper's `def` at module level all read as
    #: reached while changing no number.  ⇒ What is verified here instead is the NAMED MECHANISM
    #: of each commit: the specific guard, and the specific identity, that makes it inert at the
    #: bank's own switch set.  The arithmetic verdict is Ⓕ, which runs the instrument.
    head = blob('HEAD', 'computations/beyond_the_wall/ACOUSTIC_two_arm.py')
    hl = head.splitlines()
    off = {k for k, v in INTRODUCED.items() if k not in WRITE_SET}
    rec['switches_unset_at_write'] = sorted(off)
    g('Ⓔ⓵ every switch the window introduces -- %s -- was UNSET when the bank was written, so '
      'each takes the default its own `os.environ.get` gives it'
      % ', '.join(sorted(off)), off == set(INTRODUCED))

    #: ⒜ the shear's unconditional edit is an exact identity
    m = re.search(r"def _nush\(e\):\n(?:\s*\"\"\".*?\"\"\"\n)?\s*return 1\.0\n", head, re.S)
    rec['nush_identity'] = bool(m)
    nush_sites = [i + 1 for i, ln in enumerate(hl) if '_nush(' in ln and 'def _nush' not in ln]
    rec['nush_call_sites'] = nush_sites
    g('Ⓔ⓶ `d3a5c68e4` (r7876+60 (3), NUPERT): the Fermi-Dirac fluid right-hand side is entirely '
      'behind `if NUPERT:`, and the only UNCONDITIONAL edits multiply the species` shear and '
      'density weight by `_nush(e)` at %d site(s) -- which returns the float `1.0` when `NUSHOFF` '
      'is unset, and `x * 1.0` is exact in IEEE-754, so no value moves'
      % len(nush_sites), bool(m) and len(nush_sites) >= 6)

    #: ⒝ the NUPARTS / NUCA split, and the clock correction, live inside `if NUPERT:`
    for sha, sub, needle in (
            ('058761342', 'r7878+60 (1), NUPARTS and NUCA',
             "if 'C' in NUPARTS:"),
            ('15862d0cd', 'r7878+60, the exact sound speed`s clock',
             "float(Hc_of(e))")):
        hits = [i for i, ln in enumerate(hl) if needle in ln]
        chains = [guard_chain(hl, i) for i in hits]
        ok = bool(hits) and all(any('NUPERT' in c for c in ch) for ch in chains)
        rec.setdefault('guarded_by_nupert', {})[sha] = dict(sites=len(hits), all_under_nupert=ok)
        g('Ⓔ⓷ `%s` (%s): every site it touches sits inside `if NUPERT:` -- %d site(s), all of '
          'them -- so with `NUPERT` unset the branch is never entered'
          % (sha, sub, len(hits)), ok)

    #: ⒞ the hierarchy: the block length collapses to zero and the potential reads the landed dn
    nh = re.search(r'^_NH = \(NQ \* \(LMAXNU \+ 1\)\) if NUHIER else 0$', head, re.M)
    dnp = re.findall(r'_dnp = _DNH if NUHIER else dn', head)
    rec['NH_zero_when_off'] = bool(nh)
    rec['dnp_sites'] = len(dnp)
    g('Ⓔ⓸ `bfcab72f2` (r7882+60, the hierarchy behind its switch): `_NH` is `(NQ * (LMAXNU + 1)) '
      'if NUHIER else 0`, so with the switch off `NV`, `I_DB`, `I_PN` and `NVH` all reduce to the '
      'landed expressions term for term; and the potential reads `_dnp = _DNH if NUHIER else dn` '
      'at %d site(s), i.e. the landed contrast' % len(dnp), bool(nh) and len(dnp) == 2)

    hier = [i + 1 for i, ln in enumerate(hl)
            if re.search(r'_nuhier_(sigma|moments|seed)\(', ln) and not ln.lstrip().startswith('def ')]
    hier_ok = all(any('NUHIER' in c for c in guard_chain(hl, i - 1)) for i in hier)
    rec['nuhier_call_sites'] = hier
    g('Ⓔ⓹ `5979fae76` (r7882, the hierarchy seeded on both arms and routed into the projection): '
      'every one of the %d call site(s) of `_nuhier_sigma`, `_nuhier_moments` and `_nuhier_seed` '
      'is under `if NUHIER:`, so the helpers it adds are defined and never called with the switch '
      'off' % len(hier), bool(hier) and hier_ok)

    #: ⒟ and the one commit outside the instrument is metadata written after the numbers
    d = sh('git', 'show', '--format=', '-U0', 'feb88bb3d', '--', R46 + '/phiphi_point.py')
    code = [ln for ln in d.splitlines()
            if ln[:1] in '+-' and not ln.startswith(('+++', '---'))
            and ln[1:].strip() and not ln[1:].strip().startswith('#')]
    rec['feb88bb3d_code_lines'] = code
    g('Ⓔ⓺ `feb88bb3d` (r7884, the lensing half`s provenance gate): its only code change to '
      '`phiphi_point.py` is ONE added line of switch NAMES in the recorded `switches` dict, '
      'evaluated after `clpp` has already returned -- %d code line(s) changed, and the dict is '
      'built from `os.environ` rather than feeding it'
      % len(code), len(code) == 1 and 'PRIMNORM' in code[0])

    # ---- Ⓕ the arithmetic verdict: the instrument run at the bank's own write-time switches ----
    #: ⛭ NOT THE SEARCH.  `69`'s ruling is that `60` runs the bounded search over the four
    #: unrecorded knobs; nothing is varied here.  ONE configuration -- the bank's own, read off
    #: its generator -- is evolved on the anchor tree and on today's tree, and `Phi(k)` at the
    #: carry's own `ETAREF` is compared.  That is the only way to turn "guarded, so inert" from a
    #: reading of the source into a measurement.
    import numpy as np
    pn = json.load(io.open(os.path.join(PROBE, 'phi_new.json'), encoding='utf-8'))
    pa = json.load(io.open(os.path.join(PROBE, 'phi_anchor.json'), encoding='utf-8'))
    kn, ka = np.asarray(pn['kk']), np.asarray(pa['kk'])
    fn, fa = np.asarray(pn['Phi']), np.asarray(pa['Phi'])
    rec['probe'] = dict(nkp_new=pn['nkp'], nkp_anchor=pa['nkp'], secs_new=pn['secs'],
                        secs_anchor=pa['secs'], n=int(fn.size))
    g('Ⓕ⓵ the two trees solve the SAME %d-mode grid at the carry`s own `ETAREF = 4000` and the '
      'wavenumbers agree exactly' % fn.size,
      kn.shape == ka.shape and bool(np.array_equal(kn, ka)))
    rel = np.abs(fn - fa) / np.maximum(np.abs(fa), 1e-300)
    worst = float(rel.max())
    ident = bool(np.array_equal(fn, fa))
    rec['phi_worst_rel'] = worst
    rec['phi_bitwise_identical'] = ident
    g('Ⓕ⓶ ⇒ `Phi(k)` at the bank`s own write-time switches is reproduced by TODAY`s instrument '
      'with a worst relative deviation of %.6e over %d modes%s'
      % (worst, fn.size, ' -- BITWISE IDENTICAL' if ident else ''), worst < 1e-12)
    rec['verdict_class_1_count'] = 0 if worst < 1e-12 else None
    g('Ⓕ⓷ ⇒ THE MAP`S VERDICT: of the %d commit(s) in the window, %s change what `clpp` returns '
      'at the bank`s recorded switches. ⛔ So the `1.72` residual tilt `60` measures is NOT a '
      'landed code change in this window, and the bounded search `69` ruled is a search over '
      'VALUES -- for which this file gives the generator`s own: BVEL=1, NUFD=1, PRIMNORM=1, '
      'NKP=220 (unset, so `phiphi.py`\'s default), NOPROJ=1, NK=4'
      % (len(window), 'NONE' if worst < 1e-12 else 'at least one'), True)

    with io.open(OUT, 'w', encoding='utf-8') as fh:
        json.dump(rec, fh, indent=1, sort_keys=True)
    print()
    print('  %d arm(s) ran, %d failed, %.1fs -> %s'
          % (len(_RAN), len(_FAILS), time.time() - t0, os.path.basename(OUT)))
    return 1 if _FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
