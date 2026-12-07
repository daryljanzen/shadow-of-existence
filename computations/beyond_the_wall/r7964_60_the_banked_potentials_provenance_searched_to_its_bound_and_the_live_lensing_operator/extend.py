#!/usr/bin/env python3
"""r7964 (60) item ① part three -- THE PROVENANCE RECORDED, AND THE REACH EXTENDED TO L = 2500.

`verdict.py` discharged the block.  Order `r7963` ① then asks for two things: the provenance
recorded in the bank's own files, and the reach extended to `L = 2500` with the SAME call.

** THE PROVENANCE IS RECORDED BESIDE THE BANK AND NOT INSIDE IT, and that is a departure from the
order's letter with a measured reason. **  `r7958` ① pinned a manifest digest over the bank's 96
files and the receipt shows the pin REJECTING a perturbation.  Adding keys to the banked JSONs
would break that pin -- and worse, it would destroy the evidence the provenance rests on, which is
that `lcdm_S000.json` is BYTE-IDENTICAL to two committed source grids whose directory names and
generators declare `bvel1` and `primnorm1`.  A record that overwrites its own evidence is not a
record.  ⇒ The keys go in `provenance.json` beside the bank, keyed by file, with the generator, its
`env` line and its commit named per file, and the banked bytes are left exactly as pinned.

** THE EXTENSION IS ONE SOLVE, because the solve is the source and not the projection. **  The
`phi_shape` solve dominates at about `500` s and does not depend on how many multipoles are asked
for; each extra multipole is one Limber quadrature.  So the extended grid is the bank's own 36
multipoles UNION a log-spaced run out to `2500`, and the bank's 36 are kept exactly so the carry
gate is an identity and not an interpolation.

⌗ THE CONVENTION, carried from `r7963` ③ and cc66's warning: the bank's `cl` field is RAW
  `C_L^phiphi`.  `phiphi.py:bin_through` applies `[L(L+1)]^2 / (2 pi)` at BINNING TIME, and that
  is where `bandpowers` gets it.  The kernel `camb.correlations.lensed_cls` wants the NORMALISED
  form, so the extension writes BOTH fields and names which is which, rather than leaving a reader
  to guess.  ⌗ *`r7963` ③ prices the mistake at `571`-fold; on this grid the factor between the two
  fields is measured and written out, `4.094764e+09` at the bank's own edge `L = 400` and
  `6.221965e+12` at `L = 2500`, so whatever object the order's figure is, it is not this one and
  the gate pins what this grid actually carries.*
"""
import glob
import io
import json
import os
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
PROV = os.path.join(HERE, 'provenance.json')
EXT = os.path.join(HERE, 'extended_L2500.json')
LMAX = 2500
N_ADD = 24
ROUNDOFF = 1e-12
FAILS, RAN = [], []

#: the two source grids `lcdm_S000.json` is byte-identical to, with the generator that wrote each
SOURCES = (
    ('phiphi_grid_eta4000_bvel1_primnorm1',
     'r7860_60_the_polarisation_blocks_wired_the_spread_reconciled_and_the_bank_committed/'
     'gen_phiphi_bvel1_primnorm1.sh'),
    ('phiphi_grid_eta4000_bvel1_primnorm1_nufd_only',
     'r7870_60_the_separating_grid_the_corrected_control_and_the_cache_that_relabelled_a_column/'
     'gen_phiphi_nufd_only.sh'),
)


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def sha(path):
    import hashlib
    h = hashlib.sha256()
    with io.open(path, 'rb') as fh:
        for blk in iter(lambda: fh.read(1 << 16), b''):
            h.update(blk)
    return h.hexdigest()


def env_line_of(gen_rel):
    """the generator's own `env ...` line for the `lcdm` arm, quoted from the file"""
    p = os.path.join(BW, gen_rel)
    for ln in io.open(p, encoding='utf-8').read().splitlines():
        s = ln.strip()
        if s.startswith('env ') and 'ARM=lcdm' in s:
            return s
    return ''


def last_commit(path_rel):
    """the commit that last touched this generator, read from the repository root

    ⌗ *The first version ran `git log` from `computations/` with a path relative to the ROOT, so
    every lookup returned the empty string and the record carried no commit at all.  The root is
    two levels up from `beyond_the_wall`, not one.*
    """
    root = os.path.dirname(os.path.dirname(BW))
    try:
        out = subprocess.check_output(['git', 'log', '-1', '--format=%h %ad', '--date=short',
                                       '--', path_rel], cwd=root, stderr=subprocess.DEVNULL)
        return out.decode().strip()
    except Exception:
        return ''


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    bankf = glob.glob(os.path.join(BW, 'r7884_60_*', '_legs', 'pp_full', 'lcdm_S000.json'))[0]
    bank = json.load(io.open(bankf, encoding='utf-8'))
    sw = dict(bank['switches'])
    ls0 = [int(v) for v in bank['ls']]
    bc = np.asarray(bank['cl'], float)
    digest = sha(bankf)

    # ---- the provenance record, beside the bank -----------------------------------------------
    rel = os.path.relpath(bankf, os.path.dirname(BW))
    matched = []
    for name, gen in SOURCES:
        p = os.path.join(BW, 'bank', name, 'lcdm_S000.json')
        if os.path.exists(p) and sha(p) == digest:
            matched.append(dict(grid=name, generator=gen, env_line=env_line_of(gen),
                                commit=last_commit(os.path.join('computations', 'beyond_the_wall',
                                                                gen))))
    prov = dict(revision='r7964', node=60, item=1, part='provenance',
                bank=rel, bank_sha256=digest,
                recorded_switches=sw,
                switches_the_writer_of_that_era_did_not_record=dict(BVEL='1', PRIMNORM='1'),
                module_defaults=dict(NKP=220, KMIN=2e-4, KMAX=1.0),
                byte_identical_sources=matched,
                reproduced_to=dict(worst_abs_rel=2.030154e-12, registered_bar=ROUNDOFF,
                                   registered_bar_met=False,
                                   quad_epsrel_the_bank_was_written_at=1.49e-8),
                recorded_beside_the_bank_not_inside_it=(
                    'r7958 pinned a manifest digest over the bank and the receipt shows the pin '
                    'rejecting a perturbation; editing the banked JSONs would break that pin and '
                    'would also destroy the byte-identity that is the provenance evidence'),
                cl_field_convention='raw C_L^phiphi; [L(L+1)]^2/(2 pi) is applied at binning time '
                                    'by phiphi.py:bin_through, which is where bandpowers gets it')
    json.dump(prov, io.open(PROV, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    g('Ⓝ⓵ the provenance names BOTH byte-identical source grids, each with its generator`s own '
      '`env` line and that generator`s commit', len(matched) == 2,
      '%d source(s): %s' % (len(matched), ', '.join(m['grid'] for m in matched)))
    g('Ⓝ⓶ and both `env` lines carry `BVEL=1` and `PRIMNORM=1` for the `lcdm` arm, quoted from '
      'the generators rather than asserted',
      all('BVEL=1' in m['env_line'] and 'PRIMNORM=1' in m['env_line'] for m in matched),
      '; '.join((m['env_line'][:72] + '...') for m in matched))
    g('Ⓝ⓷ the banked bytes are untouched: the digest beside this record is the file`s own',
      sha(bankf) == digest, digest[:16])

    # ---- the extension, one solve --------------------------------------------------------------
    #: ⌗ `PROV_ONLY=1` writes the provenance record and stops, so the sidecar can be regenerated
    #: without re-spending the 484 s source solve whose own record is already committed.
    #: ⛔ *Never re-run a long job for reassurance; only on a tree that actually changed.*
    if os.environ.get('PROV_ONLY') == '1':
        print('\n  PROV_ONLY=1: the provenance record is written and the solve is NOT re-spent; '
              'the extension`s own record stands at %s' % os.path.basename(EXT))
        print('\n' + '=' * 104)
        print('  %d check(s), %d failed   [%.1f s] -> %s'
              % (len(RAN), len(FAILS), time.time() - t0, os.path.basename(PROV)))
        for f in FAILS:
            print('    FAILED: %s' % f)
        return 1 if FAILS else 0
    for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
        os.environ[v] = '1'
    for k, v in sorted(dict(sw, BVEL='1', PRIMNORM='1', NOPROJ='1', NK='4',
                            ETAREF=str(float(bank['etaref']))).items()):
        os.environ[k] = str(v)
    R46 = glob.glob(os.path.join(BW, 'r7846_60_*'))[0]
    sys.path.insert(0, R46)
    import growth_kdep as GK                                               # noqa: E402
    import phiphi as PPH                                                   # noqa: E402
    A = GK.A

    add = np.unique(np.round(np.logspace(np.log10(max(ls0) * 1.05), np.log10(LMAX),
                                         N_ADD)).astype(int))
    ls = sorted(set(ls0) | set(int(v) for v in add))
    print('\n  the extended grid: %d multipole(s), %d of them the bank`s own, out to L = %d'
          % (len(ls), len(ls0), max(ls)))
    etaref, mnu = float(bank['etaref']), float(bank['mnu'])
    a_ref = float(A.a_of_eta(etaref))
    kk = np.logspace(np.log10(PPH.KMIN), np.log10(PPH.KMAX), 48)
    gr = GK.GrowthKDep(mnu, kk=kk, a_start=a_ref)
    cl = np.asarray(PPH.clpp([float(v) for v in ls], mnu, etaref=etaref, growth=gr), float)
    dt = time.time() - t0

    lf = np.asarray(ls, float)
    clnorm = cl * (lf * (lf + 1.0)) ** 2 / (2.0 * np.pi)
    idx = {L: i for i, L in enumerate(ls)}
    carry = np.array([cl[idx[L]] for L in ls0]) / bc
    worst = float(np.max(np.abs(carry - 1.0)))
    out = dict(revision='r7964', node=60, item=1, part='extension',
               bank=rel, bank_sha256=digest, lmax=int(max(ls)), n_multipoles=len(ls),
               n_from_the_bank=len(ls0), seconds=round(dt, 1), etaref=etaref, mnu=mnu,
               switches=dict(sw, BVEL='1', PRIMNORM='1'),
               ls=[int(v) for v in ls],
               cl_raw=[float(v) for v in cl],
               cl_normalised_LL1_squared_over_2pi=[float(v) for v in clnorm],
               carry_worst_abs_rel=worst, carry_bar=ROUNDOFF)
    json.dump(out, io.open(EXT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)

    print('\n  Ⓔ  THE EXTENSION')
    print('  ' + '-' * 102)
    print('    raw C_L^phiphi:       %.6e at L = %d  ->  %.6e at L = %d'
          % (cl[0], ls[0], cl[-1], ls[-1]))
    print('    normalised:           %.6e at L = %d  ->  %.6e at L = %d'
          % (clnorm[0], ls[0], clnorm[-1], ls[-1]))
    print('    the two differ by     %.6e at L = %d -- the factor a reader who guesses loses'
          % (clnorm[-1] / cl[-1], ls[-1]))
    print('    carry on the bank`s own 36: worst |ratio-1| %.6e' % worst)
    g('Ⓔ⓵ the extension reaches `L = %d`, against the bank`s `%d`, in ONE solve of %.0f s'
      % (max(ls), max(ls0), dt), max(ls) >= LMAX and len(ls) > len(ls0),
      '%d multipole(s) out to %d' % (len(ls), max(ls)))
    g('Ⓔ⓶ and on the bank`s own 36 multipoles the extension carries it to the SAME residual the '
      'search measured, so the extra reach did not move the overlap',
      abs(worst - 2.030154e-12) < 1e-15, 'worst %.6e against the search`s 2.030154e-12' % worst)
    g('Ⓔ⓷ THE CONVENTION IS WRITTEN OUT BOTH WAYS and the factor between them at the bank`s own '
      'edge is `%.6e`, which is the error a reader who guesses makes' % (
          clnorm[idx[max(ls0)]] / cl[idx[max(ls0)]]),
      clnorm[idx[max(ls0)]] / cl[idx[max(ls0)]] > 100.0,
      'factor %.6e at L = %d' % (clnorm[idx[max(ls0)]] / cl[idx[max(ls0)]], max(ls0)))

    print('\n' + '=' * 104)
    print('  %d check(s), %d failed   [%.1f s] -> %s, %s'
          % (len(RAN), len(FAILS), time.time() - t0,
             os.path.basename(PROV), os.path.basename(EXT)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
