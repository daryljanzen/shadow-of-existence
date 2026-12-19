#!/usr/bin/env python3
"""r7966 (60) item ① part one -- THE OTHER FIFTEEN `lcdm` POTENTIAL POINTS, EXTENDED TO L = 2500.

`r7964` extended `lcdm_S000` and `r7965` ordered the rest as part of this item: about two hours,
committed and pinned as each is read.  The call is the WRITER's own, with each point's switches read
from that point's OWN banked file plus the two the grid declares and the writer of that era did not
record -- `BVEL=1` and `PRIMNORM=1`, settled at `r7964` by byte-identity to two committed grids.

** ONE POINT PER PROCESS, AND THAT IS NOT A STYLE CHOICE. **  `phiphi.py` reads `NKP`, `KMIN`,
`KMAX` and `NS` at IMPORT time and the instrument reads its own switches at import too, so a loop
that sets the environment per tag INSIDE one process solves every point at whatever the first import
saw.  The first version of this file did exactly that and was caught by its own log line printing
`NK=1 NOPROJ=1` with none of the point's switches in it -- and `NS` differs between the `NSp` and
`NSm` points, so it would have solved two different cosmologies as one.  ⇒ with no argument this
module DISPATCHES a subprocess per outstanding tag; with a tag it sets that tag's environment,
imports, and solves one point.  A finished tag is skipped, so a container restart costs nothing.

The extended grid is that point's own `36` multipoles kept EXACTLY, plus `24` log-spaced out to
`2500`, so the carry onto the banked values is an identity and not an interpolation -- the same
construction `r7964` gated.

⌗ Both convention fields are written, raw and normalised, because the kernel wants the normalised
  one and a reader who guesses loses a factor of `4.094764e+09` at `L = 400`.

    python3 extend_all.py            dispatch one subprocess per outstanding tag, in order
    python3 extend_all.py S006       set that tag's environment, import, solve one point
"""
import glob
import hashlib
import io
import json
import os
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
#: ⛭⛭ `r8002`+60 — THE PATHS ARE SETTABLE, so a LEG can be put where the landed composite
#:   is.  *Every default below is the path this file already used, so an unset environment
#:   reaches the landed behaviour exactly; `r8002`'s `Ⓑ⓪` gates that by rebuilding the
#:   landed grid with the knobs unset and comparing it to the committed one.*
OUTDIR = os.environ.get('PPL2500') or os.path.join(HERE, 'pp_L2500')
LMAX = 2500
N_ADD = 24
CARRY_BAR = 1e-11
#: the two every grid in this family declares, plus the writer's own two process switches
DECLARED = dict(BVEL='1', PRIMNORM='1', NOPROJ='1', NK='4')


def declared_for(bf):
    """the extra switches THIS point's own source grid declares, found by byte-identity

    ⛔ *A single global `DECLARED` was wrong for two of the sixteen.*  `Sm06` and `Sm12` are
    byte-identical ONLY to `..._bvel1_primnorm1_nufd_only`, whose generator passes `NUFD=1`, while
    their nine-key record does not say so -- and they carry `mnu = -0.06` and `-0.12`, which is a
    state `r7964`'s inertness measurement (taken at `MNU = 0.00`) does not cover.  Rather than argue
    inertness at a state nobody measured, each point takes the declarations of the grid it IS.
    """
    d = sha(bf)
    base = os.path.basename(bf)
    hits = []
    for g in sorted(glob.glob(os.path.join(BW, 'bank', 'phiphi_grid_*'))):
        q = os.path.join(g, base)
        if os.path.exists(q) and sha(q) == d:
            hits.append(os.path.basename(g))
    extra = dict(DECLARED)
    if hits and all('nufd_only' in h or 'nufd_dneff' in h for h in hits):
        extra['NUFD'] = '1'
    return extra, hits
TAGS = ('S006', 'S015', 'S030', 'S045', 'S060', 'Sm06', 'Sm12',
        'H0p', 'H0m', 'OMp', 'OMm', 'NSp', 'NSm', 'WBp', 'WBm')
#: ⛭ `r8002`: `S000` is NOT in the tuple above because `r7964` extended it and this file was
#:   written for the other fifteen.  A leg needs its own `S000`, so the set is settable -- and the
#:   DEFAULT is the fifteen, unchanged, so nothing about the landed run moves.
TAGS = tuple(t.strip() for t in os.environ['PPTAGS'].split(',') if t.strip()) \
    if os.environ.get('PPTAGS') else TAGS


def sha(path):
    h = hashlib.sha256()
    with io.open(path, 'rb') as fh:
        for blk in iter(lambda: fh.read(1 << 16), b''):
            h.update(blk)
    return h.hexdigest()


def bank_of(tag):
    src = os.environ.get('PPSRC')
    if src:
        return os.path.join(src, 'lcdm_%s.json' % tag)
    return glob.glob(os.path.join(BW, 'r7884_60_*', '_legs', 'pp_full', 'lcdm_%s.json' % tag))[0]


def one(tag):
    """extend one tag IN THIS PROCESS, with its own environment set before the import"""
    out = os.path.join(OUTDIR, 'lcdm_%s.json' % tag)
    if os.path.exists(out) and os.path.getsize(out) > 0:
        print('  [have] %s' % tag, flush=True)
        return None
    t0 = time.time()
    bf = bank_of(tag)
    bank = json.load(io.open(bf, encoding='utf-8'))
    sw = dict(bank['switches'])
    ls0 = [int(v) for v in bank['ls']]
    bc = np.asarray(bank['cl'], float)
    extra, hits = declared_for(bf)
    if not hits:
        print('  [FAIL] %s is byte-identical to NO committed grid: its declarations cannot be '
              'established, so it is not solved' % tag, flush=True)
        return None
    env = dict(sw)
    env.update(extra)
    env['ETAREF'] = str(float(bank['etaref']))
    for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
        os.environ[v] = '1'
    for k, v in sorted(env.items()):
        os.environ[k] = str(v)
    #: ⛔ the import comes AFTER the environment, never before: see the docstring's second block
    R46 = glob.glob(os.path.join(BW, 'r7846_60_*'))[0]
    sys.path.insert(0, R46)
    import growth_kdep as GK                                               # noqa: E402
    import phiphi as PPH                                                   # noqa: E402
    A = GK.A
    print('  %-5s NKP %d, NS %.3f, PRIMNORM %s; declared from %s; switches %s'
          % (tag, PPH.NKP, PPH.NS, PPH.PRIMNORM, ', '.join(hits),
             ' '.join('%s=%s' % kv for kv in sorted(env.items()))), flush=True)
    etaref, mnu = float(bank['etaref']), float(bank['mnu'])
    a_ref = float(A.a_of_eta(etaref))
    add = np.unique(np.round(np.logspace(np.log10(max(ls0) * 1.05), np.log10(LMAX),
                                         N_ADD)).astype(int))
    ls = sorted(set(ls0) | set(int(v) for v in add))
    kk = np.logspace(np.log10(PPH.KMIN), np.log10(PPH.KMAX), 48)
    gr = GK.GrowthKDep(mnu, kk=kk, a_start=a_ref)
    cl = np.asarray(PPH.clpp([float(v) for v in ls], mnu, etaref=etaref, growth=gr), float)
    dt = time.time() - t0
    lf = np.asarray(ls, float)
    clnorm = cl * (lf * (lf + 1.0)) ** 2 / (2.0 * np.pi)
    idx = {L: i for i, L in enumerate(ls)}
    carry = np.array([cl[idx[L]] for L in ls0]) / bc
    worst = float(np.max(np.abs(carry - 1.0)))
    rec = dict(revision='r7966', node=60, item=1, part='extension', arm='lcdm', tag=tag,
               bank=os.path.basename(bf), bank_sha256=sha(bf), switches=env,
               byte_identical_sources=hits, declared_extra=extra,
               etaref=etaref, mnu=mnu, a_ref=a_ref,
               lmax=int(max(ls)), n_multipoles=len(ls), n_from_the_bank=len(ls0),
               seconds=round(dt, 1), ls=[int(v) for v in ls],
               cl_raw=[float(v) for v in cl],
               cl_normalised_LL1_squared_over_2pi=[float(v) for v in clnorm],
               carry_worst_abs_rel=worst, carry_bar=CARRY_BAR,
               carry_holds=bool(worst < CARRY_BAR))
    os.makedirs(OUTDIR, exist_ok=True)
    json.dump(rec, io.open(out, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('  [done] %-5s %4d multipole(s) to L = %d; carry on the banked %d: %.6e  [%.0f s]'
          % (tag, len(ls), max(ls), len(ls0), worst, dt), flush=True)
    return rec


def main():
    want = [a.strip() for a in sys.argv[1:] if a.strip()] or list(TAGS)
    bad = [t for t in want if t not in TAGS]
    if bad:
        print('  not an outstanding tag: %s' % ', '.join(bad))
        return 2
    print(__doc__)
    print('=' * 104)
    t0 = time.time()
    done, held = 0, 0
    if len(want) == 1:
        rec = one(want[0])
        if rec is not None:
            done, held = 1, (1 if rec['carry_holds'] else 0)
    else:
        for tag in want:
            out = os.path.join(OUTDIR, 'lcdm_%s.json' % tag)
            if os.path.exists(out) and os.path.getsize(out) > 0:
                print('  [have] %s' % tag, flush=True)
                continue
            rc = subprocess.call([sys.executable, os.path.abspath(__file__), tag])
            if rc == 0 and os.path.exists(out):
                done += 1
                held += 1 if json.load(io.open(out, encoding='utf-8'))['carry_holds'] else 0
            else:
                print('  [FAIL] %s rc=%d' % (tag, rc), flush=True)
    have = sorted(os.path.basename(p)[5:-5]
                  for p in glob.glob(os.path.join(OUTDIR, 'lcdm_*.json')))
    print('\n' + '=' * 104)
    print('  %d solve(s) this run, %d carrying inside %.0e; %d of %d tag(s) extended  [%.0f s]'
          % (done, held, CARRY_BAR, len(have), len(TAGS), time.time() - t0))
    print('  extended: %s' % ' '.join(have))
    return 0 if done == held else 1


if __name__ == '__main__':
    raise SystemExit(main())
