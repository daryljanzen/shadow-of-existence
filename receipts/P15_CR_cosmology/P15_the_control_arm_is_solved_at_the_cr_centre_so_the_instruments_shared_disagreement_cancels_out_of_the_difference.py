#!/usr/bin/env python3
# COMPUTES: nothing
r"""r8030 (60) — the `lcdm` arm solved at the `cr` arm's OWN centre, at Σ = 0 and Σ = 0.30, on both
legs, so that the instrument's shared disagreement with the reference CANCELS out of the difference
instead of having to be chased.

** THE CLAIM, IN ONE SENTENCE. **  The CR arm and the `lcdm` control run through ONE instrument, so
whatever that instrument does differently from CAMB at zero sum it does to BOTH arms to first
order; `δ_phys = δ_cr − δ_lcdm` taken AT IDENTICAL PARAMETERS therefore removes the shared part by
construction — and this revision supplies the half that never existed, the control arm at
`CRH0 = 68.570730`, `CROM = 0.291246`, `WBH2 = 0.021643`, `NS = 1.015066`, at `Σ = 0` and
`Σ = 0.30`, polarisation and lensing, at the matched `DNEFF`.

⛔ ** THIS RECEIPT PINS NO PARAMETER AND THIS REVISION READS NO LIMIT. **  `COMPUTES: nothing`.
`r8029` (69) item ② is EXPLICIT that the unexplained `0.471` share of `δ(0)`'s whitened tail stays
open and is not worked here; this revision produces four points and says what they are, and every
arm below asserts either a fact about a tracked SOURCE file or an internal consistency of a
COMMITTED artefact.

⚠ ** THE CENTRE IS IDENTIFIED, NOT ASSERTED, AND THE TWO LEGS ARE NOT SYMMETRIC ABOUT IT. **  The
lensing point's JSON records the whole `switches` block, `LH0`, `LOM`, `WBH2` and `NS` included, so
its centre is readable straight off the committed file.  ⛔ The polarisation point's `config` does
NOT record them — it records switches and derived quantities only, and the `__SWITCHES__` line that
does carry them is written to a `.log`, which `.gitignore:6` excludes.  *Reading that log would put
this receipt back in the class that reddened `r7916`'s at CI, where the data is present locally and
absent on the runner.*  ⇒ `Ⓑ④` instead RE-DERIVES the background independently, by executing the
instrument's module level in a subprocess at `r7884`'s four literals, and requires the banked
`r_s`, `D_M` and `l_A` to come back from it.  Those three are functions of `H0`, `Ω_m`, `ω_b` and
the sum, so reproducing all three is an identification rather than a restatement.

⚠ ** AND THE IDENTIFICATION IS CHECKED ON LOCI THAT DISTINGUISH. **  `Ⓑ⑤` requires the same three
numbers to DIFFER from the control ladder's own point at the same sum.  Without it, an arm that
reproduced `r_s` would pass equally well on a point taken from the ladder by mistake, which is the
one error this revision's whole purpose makes expensive: the subtraction is only a cancellation if
both halves sit at the SAME centre, and a control point at the CONTROL's centre would silently make
it a comparison of two cosmologies instead.

⚠ ** THE ZERO-SUM POINT CANNOT CARRY THE HIERARCHY, AND THAT IS EXACT RATHER THAN A SHORTCUT. **
`ACOUSTIC_two_arm.py` REFUSES `NUHIER=1` at `MNU == 0` outright, and resolves `NUFD` itself to
`False` whenever `MNU == 0`, so at zero sum there is no massive species for a hierarchy to
describe and a point asked for with the switch on and a point solved with it off are the same
program on the same bytes.  The banked ladder records exactly this split.  `PREDICTION.md`
ENUMERATED the states the switch may produce rather than pinning one, and `Ⓑ②` reports which came
back.

⚠ ** THE INSTRUMENT'S BYTES MOVED, AND THE CONTROL SPENT ON THEM IS CHEAP ON PURPOSE. **  The
ladder these four will be subtracted against was solved on blob `3b163851`; `r8028`'s
`lcdm_S015ctl` MEASURED that `d3ccd438` reproduces a node of it.  This tree is `2d45dc85`, and the
step `d3ccd438 → 2d45dc85` is a comment edit.  *A diff that looks inert is not a measurement that
it is* — so `Ⓓ②` compares the two blobs' PARSED SYNTAX TREES, which is a statement about the
program that runs where a line count is one about the file.  ⛔ `Ⓓ③` states plainly what that does
NOT cover: it does not re-measure `3b163851 → d3ccd438`, which `r8028` paid a seventy-minute solve
for and which this receipt CITES rather than repeats.
"""
import ast
import glob
import io
import json
import os
import re
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
INSTR = os.path.join(BW, 'ACOUSTIC_two_arm.py')
R30 = glob.glob(os.path.join(BW, 'r8030_60_*'))
R84 = glob.glob(os.path.join(BW, 'r7884_60_*'))
POL = os.path.join(BW, 'bank', 'pol_grid_bvel1_lcdmatcr_r8030')
PPG = os.path.join(BW, 'bank', 'phiphi_grid_eta4000_bvel1_primnorm1_lcdmatcr_r8030')
#: the ladder of record's own points at the SAME two sums, on the CONTROL's centre -- read only so
#: that Ⓑ⑤ can show these four are NOT them.
LAD0 = os.path.join(BW, 'bank', 'pol_grid_bvel1_nufd_only_r8002', 'lcdm_S000.npz')
LAD3 = os.path.join(BW, 'bank', 'pol_grid_bvel1_nuhier_r8002', 'lcdm_S030.npz')
CR0 = os.path.join(BW, 'bank', 'pol_grid_bvel1_nufd_only_r8002', 'cr_S000.npz')
CR3 = os.path.join(BW, 'bank', 'pol_grid_bvel1_nuhier_r8002', 'cr_S030.npz')

#: the blobs: the ladder's, the one r8028's control measured, and this tree's
BLOB_LADDER = '3b163851ea82381b7eebbfcb54ac8a66ed2dbc8e'
BLOB_R8028 = 'd3ccd43897f6d4b8bdd2b713f0f582c4057cb87a'

DNEFF_MATCHED = 0.04437234493939579
SUMS = (('S000', 0.00, False), ('S030', 0.30, True))

fails = []
_RAN = []


def arm(name, ok, detail=''):
    print('  %s %s%s' % ('PASS' if ok else 'FAIL', name, ('   [%s]' % detail) if detail else ''))
    _RAN.append(name)
    if not ok:
        fails.append(name)


def src(path):
    return io.open(path, encoding='utf-8', errors='replace').read()


def jload(path):
    return json.load(io.open(path, encoding='utf-8'))


def cfg(npz):
    c = npz['config']
    c = c.item() if c.shape == () else c
    return json.loads(c) if isinstance(c, str) else c


def centre_from_r7884(path):
    """r7884's OWN four cr-centre literals, read off its generator rather than retyped here."""
    m = re.search(r'^CR_H0=([\d.]+);\s*CR_OM=([\d.]+);\s*CR_WB=([\d.]+);\s*CR_NS=([\d.]+)\s*$',
                  src(path), re.M)
    return None if m is None else tuple(m.group(i) for i in (1, 2, 3, 4))


def background_at(h0, om, wb, ns, mnu, nuhier):
    """Execute the instrument's MODULE LEVEL in a subprocess and read back its background.

    ⛔ Not imported into this process: the instrument reads its whole configuration out of the
       environment at import time, so importing it here would bind this receipt's process to one
       cosmology and make the SECOND call a lie.  A subprocess per point is the only form in which
       two cosmologies can be re-derived in one run, and it costs about three seconds each.
    """
    code = (
        "import importlib.util,sys,json,os\n"
        "spec=importlib.util.spec_from_file_location('ai',%r)\n"
        "m=importlib.util.module_from_spec(spec); sys.modules['ai']=m\n"
        "sys.stdout=open(os.devnull,'w')\n"
        "spec.loader.exec_module(m)\n"
        "sys.stdout=sys.__stdout__\n"
        "print(json.dumps({'R_S':float(m.R_S),'D_M':float(m.D_M),'L_A':float(m.L_A)}))\n"
        % INSTR)
    env = dict(os.environ)
    env.update(BVEL='1', NUFD='1', NUHIER=('1' if nuhier else '0'), NQ='12', LMAXNU='12',
               QMAXNU='20', ARM='lcdm', LH0=h0, LOM=om, WBH2=wb, NS=ns, MNU='%.2f' % mnu,
               DNEFF=repr(DNEFF_MATCHED), HIER='1', LMAXL='2000', LSTEP='8')
    for k in ('SAVE', 'POLSAVE', 'PPOUT', 'PPARM', 'PPTAG'):
        env.pop(k, None)
    r = subprocess.run([sys.executable, '-c', code], cwd=BW, env=env,
                       capture_output=True, text=True)
    if r.returncode != 0:
        return None
    return json.loads(r.stdout.strip().split('\n')[-1])


def main():
    print('r8030 (60): the control arm at the cr centre, so the shared disagreement cancels out '
          'of the difference')
    if not (R30 and R84):
        arm('Ⓩ the revisions this receipt reads are present', False,
            'r8030 %d r7884 %d' % (len(R30), len(R84)))
        return 1
    r30, r84 = R30[0], R84[0]
    GEN = os.path.join(r30, 'gen_lcdm_at_cr_centre.sh')
    R84GEN = os.path.join(r84, 'gen_pol_nuhier.sh')
    for p in (GEN, R84GEN, os.path.join(r30, 'PREDICTION.md'), INSTR):
        if not os.path.exists(p):
            arm('Ⓩ every file this receipt reads is present', False, 'missing %s' % p)
            return 1

    POLF = {t: os.path.join(POL, 'lcdmatcr_%s.npz' % t) for t, _, _ in SUMS}
    PPF = {t: os.path.join(PPG, 'lcdmatcr_%s.json' % t) for t, _, _ in SUMS}
    missing = [p for p in list(POLF.values()) + list(PPF.values()) if not os.path.exists(p)]
    # ⛭ ONE arm with a COMPUTED verdict rather than two branches each asserting a literal:
    # `arm(..., True)` in the else-branch is an assertion that cannot fail where the gate reads it,
    # and the fact that the other branch would have failed is not visible to a static read.
    arm('Ⓩ all four points of the order are banked', not missing,
        ('%d missing: %s' % (len(missing), ', '.join(os.path.basename(q) for q in missing)))
        if missing else 'two polarisation, two lensing, at Σ = 0.00 and Σ = 0.30')
    if missing:
        return 1

    G = src(GEN)
    CENTRE = centre_from_r7884(R84GEN)

    # --------------------------------------------------- Ⓐ what was asked for, off the sources
    print('\n  Ⓐ  THE ORDER`S OWN TERMS, READ OFF THE TRACKED SOURCES')
    print('  ' + '-' * 98)
    arm('Ⓐ① `r7884``s four cr-centre literals are found on its OWN generator line and are not '
        'retyped in this receipt',
        CENTRE is not None and CENTRE == ('68.570730', '0.291246', '0.021643', '1.015066'),
        'r7884 gen_pol_nuhier.sh gives %s' % (', '.join(CENTRE) if CENTRE else 'NO MATCH'))
    arm('Ⓐ② this revision`s generator carries those same four literals verbatim, so the centre '
        'travelled by copy and not by hand',
        CENTRE is not None
        and all(('CR_H0=%s' % CENTRE[0]) in G and ('CR_OM=%s' % CENTRE[1]) in G
                and ('CR_WB=%s' % CENTRE[2]) in G and ('CR_NS=%s' % CENTRE[3]) in G
                for _ in (0,)),
        'the generator`s CR_* line matches r7884`s')
    arm('Ⓐ③ the generator solves the CONTROL arm at that centre -- `ARM=lcdm` on every point, and '
        'no `ARM=cr` anywhere in it',
        'ARM=lcdm' in G and 'ARM=cr' not in G,
        'the centre is the cr arm`s, the arm is the control`s')
    arm('Ⓐ④ the output prefix is `lcdmatcr` and never a bare `lcdm`, so no later reader can take '
        'one of these four for a point of the control`s own ladder',
        'lcdmatcr' in G and not re.search(r'JOBLIST\+=\("lcdm\s', G),
        'both job lines name `lcdmatcr`')
    arm('Ⓐ⑤ the matched setting is TYPED in the generator rather than left to a default, as '
        '`r8018``s ⓪ requires of any new point',
        repr(DNEFF_MATCHED).strip("'") in G or ('%.17g' % DNEFF_MATCHED) in G,
        'DNEFF=%r appears in the generator source' % DNEFF_MATCHED)

    # --------------------------------------------------- Ⓑ the polarisation points themselves
    print('\n  Ⓑ  THE POLARISATION POINTS, FROM COMMITTED ARTEFACTS AND NEVER FROM A LOG')
    print('  ' + '-' * 98)
    PC = {t: cfg(np.load(POLF[t], allow_pickle=True)) for t, _, _ in SUMS}
    PZ = {t: np.load(POLF[t], allow_pickle=True) for t, _, _ in SUMS}
    arm('Ⓑ① every polarisation point records the CONTROL arm and the matched setting',
        all(PC[t].get('ARM') == 'lcdm'
            and abs(float(PC[t].get('DNEFF', -1)) - DNEFF_MATCHED) < 1e-15 for t, _, _ in SUMS),
        ' | '.join('%s ARM=%s DNEFF=%.17g' % (t, PC[t].get('ARM'), PC[t].get('DNEFF'))
                   for t, _, _ in SUMS))
    _state = {t: (bool(PC[t].get('NUFD')), bool(PC[t].get('NUHIER'))) for t, _, _ in SUMS}
    arm('Ⓑ② the hierarchy switch came back in the state `PREDICTION.md` ENUMERATED -- off at the '
        'zero sum, where the species is exactly massless, and on at Σ = 0.30',
        _state['S000'] == (False, False) and _state['S030'] == (True, True),
        ' | '.join('%s NUFD=%s NUHIER=%s' % (t, _state[t][0], _state[t][1]) for t, _, _ in SUMS))
    arm('Ⓑ③ every polarisation point records the sum it was asked for',
        all(abs(float(PC[t].get('MNU', -1)) - s) < 1e-12 for t, s, _ in SUMS),
        ' | '.join('%s MNU=%g' % (t, PC[t].get('MNU')) for t, _, _ in SUMS))
    arm('Ⓑ④ the recorded tilt is `r7884``s `CR_NS`, taken off r7884`s own file',
        CENTRE is not None
        and all(abs(float(PZ[t]['ns']) - float(CENTRE[3])) < 1e-12 for t, _, _ in SUMS),
        ' | '.join('%s ns=%.6f' % (t, float(PZ[t]['ns'])) for t, _, _ in SUMS))

    #: ⛭⛭ the identification itself: the three background numbers RE-DERIVED, not restated.
    BG = {}
    for t, s, nh in SUMS:
        BG[t] = None if CENTRE is None else background_at(
            CENTRE[0], CENTRE[1], CENTRE[2], CENTRE[3], s, nh)
    _ok, _det = True, []
    for t, _, _ in SUMS:
        b = BG[t]
        if b is None:
            _ok = False
            _det.append('%s: the re-derivation did not run' % t)
            continue
        got = (float(PZ[t]['r_s']), float(PZ[t]['D_M']), float(PZ[t]['l_A']))
        want = (b['R_S'], b['D_M'], b['L_A'])
        close = all(abs(g - w) <= 1e-9 * max(1.0, abs(w)) for g, w in zip(got, want))
        _ok = _ok and close
        _det.append('%s r_s %.6f/%.6f D_M %.3f/%.3f l_A %.4f/%.4f'
                    % ((t,) + tuple(x for pair in zip(got, want) for x in pair)))
    arm('Ⓑ⑤ the centre is IDENTIFIED and not asserted: the instrument`s background, re-derived '
        'from scratch at r7884`s four literals, returns each point`s own banked `r_s`, `D_M` and '
        '`l_A` -- three numbers that between them answer to `H0`, `Ω_m`, `ω_b` and the sum',
        _ok, ' | '.join(_det))

    #: ⚠ and checked on loci that DISTINGUISH, which is the whole risk this revision carries.
    LADZ = {}
    for t, p in (('S000', LAD0), ('S030', LAD3)):
        LADZ[t] = np.load(p, allow_pickle=True) if os.path.exists(p) else None
    _dist, _dd = True, []
    for t, _, _ in SUMS:
        z = LADZ[t]
        if z is None:
            _dist = False
            _dd.append('%s: the ladder`s own point is absent' % t)
            continue
        same = all(abs(float(PZ[t][k]) - float(z[k])) <= 1e-9 * max(1.0, abs(float(z[k])))
                   for k in ('r_s', 'D_M', 'l_A'))
        _dist = _dist and not same
        _dd.append('%s r_s %.4f vs the ladder`s %.4f, l_A %.4f vs %.4f'
                   % (t, float(PZ[t]['r_s']), float(z['r_s']),
                      float(PZ[t]['l_A']), float(z['l_A'])))
    arm('Ⓑ⑥ and the identification is checked where the object itself DISTINGUISHES: all three '
        'numbers differ from the control ladder`s own point at the same sum, so these four are '
        'not ladder points under another name -- the one mistake that would turn the '
        'cancellation back into a comparison of two cosmologies',
        _dist, ' | '.join(_dd))

    # --------------------------------------------------- Ⓒ the lensing leg
    print('\n  Ⓒ  THE LENSING POINTS, WHOSE JSON RECORDS THE CENTRE DIRECTLY')
    print('  ' + '-' * 98)
    PP = {t: jload(PPF[t]) for t, _, _ in SUMS}
    _sw = {t: PP[t].get('switches', {}) for t, _, _ in SUMS}
    arm('Ⓒ① every lensing point`s own `switches` block records the CONTROL arm at the cr centre, '
        'so on this leg the centre needs no re-derivation at all',
        CENTRE is not None
        and all(_sw[t].get('ARM') == 'lcdm' and _sw[t].get('LH0') == CENTRE[0]
                and _sw[t].get('LOM') == CENTRE[1] and _sw[t].get('WBH2') == CENTRE[2]
                and _sw[t].get('NS') == CENTRE[3] for t, _, _ in SUMS),
        ' | '.join('%s LH0=%s LOM=%s WBH2=%s NS=%s' % (t, _sw[t].get('LH0'), _sw[t].get('LOM'),
                                                       _sw[t].get('WBH2'), _sw[t].get('NS'))
                   for t, _, _ in SUMS))
    arm('Ⓒ② the two legs agree point for point on the sum and on the hierarchy switch, so one '
        'cosmology stands behind each pair and not two',
        all(abs(float(PP[t].get('mnu', -1)) - float(PC[t].get('MNU', -2))) < 1e-12
            and (_sw[t].get('NUHIER') == '1') == bool(PC[t].get('NUHIER')) for t, _, _ in SUMS),
        ' | '.join('%s mnu %g/%g NUHIER %s/%s' % (t, PP[t].get('mnu'), PC[t].get('MNU'),
                                                  _sw[t].get('NUHIER'), PC[t].get('NUHIER'))
                   for t, _, _ in SUMS))
    arm('Ⓒ③ every lensing point carries the matched setting and the ordered carry',
        all(_sw[t].get('DNEFF') is not None
            and abs(float(_sw[t]['DNEFF']) - DNEFF_MATCHED) < 1e-15
            and abs(float(PP[t].get('etaref', -1)) - 4000.0) < 1e-9 for t, _, _ in SUMS),
        ' | '.join('%s DNEFF=%s etaref=%g' % (t, _sw[t].get('DNEFF'), PP[t].get('etaref'))
                   for t, _, _ in SUMS))
    _bp = {t: PP[t].get('bandpowers', []) for t, _, _ in SUMS}
    arm('Ⓒ④ the nine bandpowers are present, finite and positive on both points',
        all(len(_bp[t]) == 9 and all(np.isfinite(x) and x > 0 for x in _bp[t])
            for t, _, _ in SUMS),
        ' | '.join('%s %d bandpower(s), %.4e .. %.4e'
                   % (t, len(_bp[t]), _bp[t][0], _bp[t][-1]) for t, _, _ in SUMS))

    # --------------------------------------------------- Ⓓ the instrument's bytes
    print('\n  Ⓓ  THE INSTRUMENT`S BYTES, AND EXACTLY WHAT THE CHEAP CONTROL COVERS')
    print('  ' + '-' * 98)
    live = subprocess.run(['git', 'hash-object', INSTR], cwd=ROOT,
                          capture_output=True, text=True).stdout.strip()
    _blobs = set()
    for t, _, _ in SUMS:
        _blobs.add(str(PC[t].get('instrument_blob')))
        _blobs.add(str(PP[t].get('instrument_blob')))
    arm('Ⓓ① all four points were solved on ONE instrument object and it is this tree`s',
        len(_blobs) == 1 and live and live in _blobs,
        '%d distinct blob(s) across the four points; live tree %s' % (len(_blobs), live[:9]))

    def tree_of(blob):
        r = subprocess.run(['git', 'cat-file', 'blob', blob], cwd=ROOT, capture_output=True)
        if r.returncode != 0:
            return None
        try:
            return ast.dump(ast.parse(r.stdout.decode('utf-8', 'replace')))
        except SyntaxError:
            return None
    _t28, _tlive = tree_of(BLOB_R8028), tree_of(live) if live else None
    arm('Ⓓ② the step this revision added to the chain is measured and not eyeballed: the PARSED '
        'SYNTAX TREES of `%s` and this tree`s `%s` are identical, so the two files are the same '
        'PROGRAM and differ only in what a reader sees' % (BLOB_R8028[:9], (live or '?')[:9]),
        _t28 is not None and _tlive is not None and _t28 == _tlive,
        'tree lengths %s / %s' % (len(_t28) if _t28 else None, len(_tlive) if _tlive else None))
    #: ⛔ and the limit of that control, stated rather than left to be inferred.
    _noncomment = subprocess.run(
        ['git', 'diff', '-U0', BLOB_R8028, live or BLOB_R8028], cwd=ROOT,
        capture_output=True, text=True).stdout
    _code = [l for l in _noncomment.split('\n')
             if l[:1] in '+-' and not l.startswith(('+++', '---'))
             and l[1:].strip() and not l[1:].lstrip().startswith('#')]
    arm('Ⓓ③ ⛔ and that control covers ONE link only -- it says nothing about `%s`, the blob the '
        'ladder itself was solved on, which `r8028``s `lcdm_S015ctl` MEASURED against `%s` at the '
        'cost of a seventy-minute solve; this receipt CITES that measurement and does not repeat '
        'it, and the diff it does close carries zero non-comment lines'
        % (BLOB_LADDER[:9], BLOB_R8028[:9]),
        len(_code) == 0, '%d non-comment changed line(s) in the step this revision added'
                         % len(_code))

    # --------------------------------------------------- Ⓔ the cost, as the order asked for it
    print('\n  Ⓔ  THE COST, COMMITTED WITH EACH POINT AS THE ORDER ASKED')
    print('  ' + '-' * 98)
    _walls, _rcs = {}, {}
    for d in (POL, PPG):
        p = os.path.join(d, 'done.txt')
        if not os.path.exists(p):
            continue
        for line in src(p).split('\n'):
            m = re.search(r'(\S+)\s+(S\d{3})\s+nuhier=(\d)\s+rc=(\d+)\s+wall=(\d+)s', line)
            if m:
                _walls[(os.path.basename(d)[:3], m.group(2))] = int(m.group(5))
                _rcs[(os.path.basename(d)[:3], m.group(2))] = int(m.group(4))
    arm('Ⓔ① `done.txt` records a wall time and an exit code for each of the four points, on both '
        'legs, and every one of them succeeded',
        len(_walls) == 4 and set(_rcs.values()) == {0},
        ' | '.join('%s/%s %ds rc=%d' % (k[0], k[1], _walls[k], _rcs[k])
                   for k in sorted(_walls)))
    arm('Ⓔ② and the zero-sum points came in CHEAPER than the Σ = 0.30 ones on both legs, which is '
        'the cost signature of the hierarchy block being absent rather than merely switched off',
        len(_walls) == 4
        and _walls[('pol', 'S000')] < _walls[('pol', 'S030')]
        and _walls[('phi', 'S000')] < _walls[('phi', 'S030')],
        'pol %ds vs %ds, lensing %ds vs %ds'
        % (_walls.get(('pol', 'S000'), -1), _walls.get(('pol', 'S030'), -1),
           _walls.get(('phi', 'S000'), -1), _walls.get(('phi', 'S030'), -1))
        if len(_walls) == 4 else 'not all four wall times are recorded')

    # --------------------------------------------------- Ⓕ what the subtraction now has
    print('\n  Ⓕ  WHAT THE SUBTRACTION NOW HAS, AND WHAT THIS REVISION DELIBERATELY LEAVES OPEN')
    print('  ' + '-' * 98)
    _crp = {'S000': CR0, 'S030': CR3}
    _crok, _crd = True, []
    for t, s, _ in SUMS:
        p = _crp[t]
        if not os.path.exists(p):
            _crok = False
            _crd.append('%s: the cr counterpart is absent' % t)
            continue
        c = cfg(np.load(p, allow_pickle=True))
        ok = c.get('ARM') == 'cr' and abs(float(c.get('MNU', -1)) - s) < 1e-12
        _crok = _crok and ok
        _crd.append('%s cr ARM=%s MNU=%g' % (t, c.get('ARM'), c.get('MNU')))
    arm('Ⓕ① the other half of the difference already exists: the `cr` arm is banked at this same '
        'centre at both of these sums, so `δ_cr − δ_lcdm` now has both of its terms at identical '
        'parameters',
        _crok, ' | '.join(_crd))
    arm('Ⓕ② ⛔ and no limit is read here and item ② is not worked: this receipt declares '
        '`COMPUTES: nothing`, mints no quote-pin key, and the revision directory holds no limit '
        'read -- the unexplained `0.471` share of the tail stays open with its number on it',
        src(os.path.abspath(__file__)).split('\n')[1].strip() == '# COMPUTES: nothing'
        and not glob.glob(os.path.join(r30, '*limit*'))
        and '0.471' in src(os.path.join(r30, 'PREDICTION.md')),
        'the scope header is `COMPUTES: nothing` and PREDICTION.md carries the open number')

    # --------------------------------------------------- Ⓖ the figures the INDEX row prints
    # ⛭ `check_figures_pinned`'s rule: a figure a citing sentence prints must FAIL its receipt if it
    # were wrong.  Ⓐ and Ⓑ above compare one READ value against another READ value -- banked against
    # re-derived -- which is the stronger check of the two, but it is invariant under both sides
    # moving together, so it does NOT pin the DIGITS the row prints.  ** This block does, and it is
    # the one place in this receipt where the centre's digits are written out. **  That does not undo
    # `Ⓐ①`: the centre still TRAVELS by copy, generator to generator, and what is typed here is a
    # pin on the row, not a source the generator reads.
    # ⌗ Each pin is written as `abs(read − printed) < tol`, one figure at a time, because that is a
    #   form the gate can SEE -- a tuple compared against a local list is a pin a reader can follow
    #   and a static check cannot, and a gate that cannot see a pin is a gate the pin does not answer.
    print('\n  Ⓖ  THE FIGURES THE INDEX ROW PRINTS, PINNED TO THEIR OWN DIGITS')
    print('  ' + '-' * 98)
    _h0, _om, _wb, _ns = (float(CENTRE[0]), float(CENTRE[1]), float(CENTRE[2]), float(CENTRE[3]))
    arm('Ⓖ① the four centre digits the row prints are the four `r7884` carries -- `H0 = 68.570730`, '
        '`Ω_m = 0.291246`, `ω_b = 0.021643`, `n_s = 1.015066` -- so a row that printed a different '
        'centre would fail here',
        abs(_h0 - 68.570730) < 5e-07 and abs(_om - 0.291246) < 5e-07
        and abs(_wb - 0.021643) < 5e-07 and abs(_ns - 1.015066) < 5e-07,
        'r7884 gives %s' % ' '.join(CENTRE))
    _dm0 = float(PZ['S000']['D_M'])
    _dm3 = float(PZ['S030']['D_M'])
    arm('Ⓖ② and the two projection distances the row prints, `14061.541722989296` at `Σ = 0` and '
        '`14075.389094609935` at `Σ = 0.30`, are the banked ones to every digit it shows -- which is '
        'what makes the row`s claim of a BIT-IDENTICAL `D_M` between the arms a statement a reader '
        'can check rather than one they must take',
        abs(_dm0 - 14061.541722989296) < 1e-09 and abs(_dm3 - 14075.389094609935) < 1e-09,
        'banked %.12f and %.12f' % (_dm0, _dm3))
    arm('Ⓖ③ the larger sum the row names is the sum both legs were solved at, printed as the row '
        'prints it',
        all(abs(float(PC[t]['MNU']) - sm) < 1e-12 for t, sm, _ in SUMS)
        and abs(float(PC['S030']['MNU']) - 0.30) < 1e-12,
        'S000 %g | S030 %g, the row printing 0.30' % (float(PC['S000']['MNU']),
                                                      float(PC['S030']['MNU'])))

    print('\n  %d arm(s), %d failed' % (len(_RAN), len(fails)))
    if fails:
        print('  FAILED: %s' % '; '.join(fails))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
