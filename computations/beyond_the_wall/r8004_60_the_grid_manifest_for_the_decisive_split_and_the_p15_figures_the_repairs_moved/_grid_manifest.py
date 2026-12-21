# -*- coding: utf-8 -*-
"""r8004 (60) item ⓪ — THE TWO lcdm GRIDS, FINDABLE FROM THE REPOSITORY ALONE.

Order `r8003`, in prose: *make sure cc66 can find, from the repository alone, the point list,
switches and binning of both lcdm grids (polarisation and lensing) that this revision's limit
reads.  If any of that lives only under a gitignored path, commit a manifest of it.*

⛭ ** WHAT THE LIMIT ACTUALLY READS, NAMED BY ITS OWN SOURCE AND NOT BY MEMORY. **
`r8002_60_*/_halves.py:60-63` declares the four banks; `limits_nuhier.main` reads them through an
ASSEMBLED leg farm under `_legs/`, which `.gitignore:109` excludes.  So the *farm* is the only
gitignored thing in the chain, and it is DERIVED: this script's gate Ⓒ proves every file in it is
byte-identical to a tracked bank file, which is what makes the manifest sufficient.

⛭ ** THE THREE THINGS THE ORDER ASKS FOR, AND WHERE EACH ALREADY LIVES. **
  • the point list  -> the bank directories themselves, tracked, one file per (arm, tag)
  • the switches    -> inside each point: `config` (pol `.npz`) / `switches` (lensing `.json`)
  • the binning     -> `r7842_60_*/score_ttteee.py` (plik_lite bins, TT + TE + EE) and
                       `r7846_60_*/lensing_like.py:75` (`bandpowers_from`, the nine windows)
  ⇒ *Nothing needed is missing; what was missing is ONE place that collects it.  This writes that
    place, `grid_manifest.json`, so cc66's `(59)` needs no archaeology and no message from here.*

    NODE=60 python3 _grid_manifest.py        writes `grid_manifest.json`
"""
import glob
import hashlib
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
BANK = os.path.join(BW, 'bank')
R8002 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
OUT = os.path.join(HERE, 'grid_manifest.json')

#: COPIED from `r8002_60_*/_halves.py:60-63` -- the four banks the limit of record reads
BANKS = {'carry_pol': 'pol_grid_bvel1_nufd_only_r8002',
         'carry_pp': 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only_r8002',
         'new_pol': 'pol_grid_bvel1_nuhier_r8002',
         'new_pp': 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_r8002'}
#: the five switches that make a point a point, in the spelling the banks themselves use
PARAMS = ('MNU', 'CRH0', 'CROM', 'NS', 'WBH2')

FAILS, RAN = [], []


def g(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def tracked(paths):
    """the subset of `paths` git has under version control, asked of git and not inferred"""
    if not paths:
        return set()
    out = subprocess.run(['git', 'ls-files', '-z', '--'] + paths, cwd=ROOT,
                         capture_output=True).stdout.decode()
    return set(p for p in out.split('\0') if p)


def switches_of(path):
    """the point`s OWN recorded switches: `config` for a pol `.npz`, `switches` for a lensing json

    ⚠ *The two banks do not record the same thing, and that asymmetry IS the hole the order asks
    about.*  A lensing json carries the whole cosmology (`LH0`/`LOM` on the `lcdm` arm, `CRH0`/
    `CROM` on `cr`, with `NS`, `WBH2`, `MNU` on both).  A pol `.npz`'s `config` carries the SOLVER
    switches and `MNU` only -- no `H0`, no `Omega_m`, no `omega_b` -- with `ns` as a top-level key
    beside the spectra.  So the pol grid's point cosmology is not readable from the pol point.
    """
    if path.endswith('.npz'):
        z = np.load(path, allow_pickle=True)
        if 'config' not in z.files:
            return None, None, None
        c = json.loads(str(z['config']))
        ns = float(z['ns']) if 'ns' in z.files else None
        return c, {'MNU': c.get('MNU'), 'NS': ns}, 'pol point: solver switches, MNU and ns only'
    d = json.load(open(path))
    s = d.get('switches')
    if s is None:
        return None, None, None
    five = {'MNU': s.get('MNU'),
            'H0': s.get('CRH0', s.get('LH0')),
            'OM': s.get('CROM', s.get('LOM')),
            'NS': s.get('NS'), 'WBH2': s.get('WBH2')}
    return s, five, 'lensing point: the whole cosmology, on its own arm`s names'


def num(v):
    """a switch value as a float, whichever bank spelled it (json strings, npz floats)"""
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def main():
    print(__doc__.split('\n')[0])

    man = {'revision': 'r8004', 'item': '0', 'grids': {}, 'binning': {}, 'derived_farm': {}}

    # ── Ⓐ  THE POINT LIST AND ITS SWITCHES, READ OFF THE TRACKED BANKS ──────────────────────
    print('\n  Ⓐ  THE POINT LIST, PER BANK, WITH WHAT EACH POINT ITSELF RECORDS')
    for role, grid in BANKS.items():
        d = os.path.join(BANK, grid)
        files = sorted(f for f in os.listdir(d) if f.endswith(('.npz', '.json')))
        rel = [os.path.relpath(os.path.join(d, f), ROOT) for f in files]
        tr = tracked(rel)
        pts = []
        for f, r in zip(files, rel):
            p = os.path.join(d, f)
            raw, got, what = switches_of(p)
            stem = f.rsplit('.', 1)[0]
            arm = stem.split('_')[0]
            tag = stem.split('_')[1]
            pts.append({'file': f, 'arm': arm, 'tag': tag,
                        'sidecar': stem.endswith('_tt'), 'tracked': r in tr,
                        'sha256': sha(p), 'recorded': got, 'records': what,
                        'switches': raw if raw is not None else 'not recorded in this file'})
        man['grids'][role] = {'grid': grid, 'dir': os.path.relpath(d, ROOT),
                              'n_files': len(pts), 'points': pts}
        g('Ⓐ %s: every banked file is tracked' % role,
          all(p['tracked'] for p in pts),
          '%d/%d tracked' % (sum(p['tracked'] for p in pts), len(pts)))

    # Ⓐ② the asymmetry stated as a measurement, not as a complaint
    polkeys = set()
    for role in ('carry_pol', 'new_pol'):
        for p in man['grids'][role]['points']:
            if isinstance(p['switches'], dict):
                polkeys |= set(p['switches'])
    g('Ⓐ② the pol points record no H0, no Omega_m and no omega_b',
      not (polkeys & {'CRH0', 'LH0', 'CROM', 'LOM', 'WBH2'}),
      'pol config keys: %d, none of them a cosmology name' % len(polkeys))

    # Ⓐ③ the pairing that fills the hole: same (arm, tag), one to one, checked on what both record
    print('\n  Ⓐ③  THE PAIRING THAT FILLS IT: EACH POL POINT`S SIBLING LENSING POINT')
    filled = {}
    for pol_role, pp_role in (('carry_pol', 'carry_pp'), ('new_pol', 'new_pp')):
        pol = {(p['arm'], p['tag']): p for p in man['grids'][pol_role]['points']
               if not p['sidecar']}
        pp = {(p['arm'], p['tag']): p for p in man['grids'][pp_role]['points']}
        g('Ⓐ③ %s: the tag sets are the same and one to one' % pol_role,
          set(pol) == set(pp) and len(pol) == len(pp),
          '%d pol point(s), %d lensing point(s), %d shared'
          % (len(pol), len(pp), len(set(pol) & set(pp))))
        bad = []
        for k in sorted(set(pol) & set(pp)):
            a, b = pol[k]['recorded'], pp[k]['recorded']
            dns = abs(num(a['NS']) - num(b['NS'])) if None not in (num(a['NS']), num(b['NS'])) else 1.0
            dmn = abs(num(a['MNU']) - num(b['MNU'])) if None not in (num(a['MNU']), num(b['MNU'])) else 1.0
            if dns > 1e-9 or dmn > 1e-9:
                bad.append((k, dns, dmn))
            filled['%s/%s_%s' % (pol[k]['file'].split('.')[0], k[0], k[1])] = None
            #: ⛭ EVERY pol point at this (arm, tag), not one of them.  Each tag carries TWO pol
            #:   files -- the full one and its `_tt` variant -- and ONE lensing point, so a
            #:   per-tag attribution written to a single file would leave HALF the pol bank with
            #:   no cosmology nameable from the repository, which is exactly the hole Ⓐ② found.
            for q in man['grids'][pol_role]['points']:
                if (q['arm'], q['tag']) == k:
                    q['cosmology_from_sibling'] = {
                        'sibling': '%s/%s' % (man['grids'][pp_role]['grid'], pp[k]['file']),
                        'H0': pp[k]['recorded']['H0'], 'OM': pp[k]['recorded']['OM'],
                        'WBH2': pp[k]['recorded']['WBH2'], 'NS': pp[k]['recorded']['NS'],
                        'MNU': pp[k]['recorded']['MNU'],
                        'checked_on': 'ns and MNU, which BOTH files record'}
        g('Ⓐ③ %s: ns and MNU agree on every shared point' % pol_role, not bad,
          'worst mismatch: %s' % (bad[0] if bad else 'none'))
        _unnamed = [q['file'] for q in man['grids'][pol_role]['points']
                    if 'cosmology_from_sibling' not in q]
        g('Ⓐ③ %s: EVERY pol point names its cosmology, the `_tt` variants included' % pol_role,
          not _unnamed, '%d point(s), %d without a named cosmology'
                        % (len(man['grids'][pol_role]['points']), len(_unnamed)))

    # ── Ⓑ  THE BINNING, FROM THE TWO MODULES THAT DEFINE IT ────────────────────────────────
    print('\n  Ⓑ  THE BINNING OF BOTH HALVES, FROM THE MODULES THAT DEFINE IT')
    sys.path.insert(0, glob.glob(os.path.join(BW, 'r7846_60_*'))[0])
    sys.path.insert(0, glob.glob(os.path.join(BW, 'r7842_60_*'))[0])
    import lensing_like as LL                                                  # noqa: E402
    import score_ttteee as SC                                                  # noqa: E402
    man['binning']['lensing'] = {
        'module': 'computations/beyond_the_wall/r7846_60_the_scale_dependent_growth_and_the_banked'
                  '_lensing_bandpowers/lensing_like.py',
        'binner': 'bandpowers_from(ls, cl), line 75',
        'convention': '[L(L+1)]^2 C_L^phiphi / (2 pi), cubic spline onto each window`s own L',
        'L_min': [int(v) for v in LL.L_MIN], 'L_max': [int(v) for v in LL.L_MAX],
        'L_av': [float(v) for v in LL.L_AV], 'n_bandpowers': int(LL.NBP),
        'windows': 'computations/beyond_the_wall/r7471_70_PO24_tilt_off_the_tail/lensing/win/'
                   'window{1..9}.dat',
        'describe': LL.describe()}
    man['binning']['cmb'] = {
        'module': 'computations/beyond_the_wall/r7842_60_polarisation_added_to_the_score_and_the'
                  '_two_data_the_harness_does_not_have/score_ttteee.py',
        'binner': 'bin_three(ls, Dtt, Dte, Dee) -> chi2_of(...), line 109',
        'n_bins_total': int(len(SC.BLOCK)),
        'n_TT': int((SC.BLOCK == 0).sum()), 'n_TE': int((SC.BLOCK == 1).sum()),
        'n_EE': int((SC.BLOCK == 2).sum()),
        'bin_lo': [int(v) for v in SC.BIN_LO], 'bin_hi': [int(v) for v in SC.BIN_HI],
        'amplitude': 'ONE amplitude across the kept blocks, solved inside chi2_of',
        'coverage': 'bins the spectrum`s own ell reach does not cover come back NaN and are dropped'}
    g('Ⓑ the lensing half bins into nine bandpowers', int(LL.NBP) == 9, 'NBP=%d' % LL.NBP)
    g('Ⓑ the CMB half`s three blocks are the plik_lite bin set',
      man['binning']['cmb']['n_bins_total'] == (man['binning']['cmb']['n_TT']
                                                + man['binning']['cmb']['n_TE']
                                                + man['binning']['cmb']['n_EE']),
      '%d = %d + %d + %d' % (man['binning']['cmb']['n_bins_total'], man['binning']['cmb']['n_TT'],
                             man['binning']['cmb']['n_TE'], man['binning']['cmb']['n_EE']))
    g('Ⓑ both binning modules are tracked',
      len(tracked([man['binning']['lensing']['module'], man['binning']['cmb']['module']])) == 2)

    # ── Ⓒ  THE GITIGNORED FARM IS DERIVED: EVERY FILE IN IT IS A TRACKED BANK FILE ──────────
    print('\n  Ⓒ  THE ASSEMBLED FARM THE LIMIT READS IS DERIVED, NOT DATA')
    byhash = {}
    for role, grid in BANKS.items():
        d = os.path.join(BANK, grid)
        for f in os.listdir(d):
            if f.endswith(('.npz', '.json')):
                byhash.setdefault(sha(os.path.join(d, f)), []).append('%s/%s' % (grid, f))
    farm = os.path.join(R8002, '_legs', 'limit')
    rows, missing = [], []
    for leg in ('pol_full', 'pp_full'):
        p = os.path.join(farm, leg)
        if not os.path.isdir(p):
            missing.append(leg + ' (absent here: the farm is rebuilt on demand)')
            continue
        for f in sorted(os.listdir(p)):
            h = sha(os.path.join(p, f))
            src = byhash.get(h)
            rows.append({'leg': leg, 'file': f, 'sha256': h, 'source': src})
            if not src:
                missing.append('%s/%s' % (leg, f))
    man['derived_farm'] = {
        'path': 'computations/beyond_the_wall/%s/_legs/limit' % os.path.basename(R8002),
        'gitignored_by': '.gitignore:109  computations/beyond_the_wall/*/_legs/',
        'assembled_by': 'r8002_60_*/_halves.py, from the four banks above',
        'n_files': len(rows), 'files': rows, 'unaccounted': missing}
    g('Ⓒ every file in the assembled farm is byte-identical to a tracked bank file',
      bool(rows) and not missing, '%d file(s), %d unaccounted' % (len(rows), len(missing)))

    # ── Ⓓ  THE MANIFEST ITSELF IS ENOUGH: NO POINT IS NAMED THAT THE REPOSITORY LACKS ──────
    print('\n  Ⓓ  THE MANIFEST STANDS ON TRACKED FILES ALONE')
    allpts = [p for v in man['grids'].values() for p in v['points']]
    g('Ⓓ the manifest names only tracked points', all(p['tracked'] for p in allpts),
      '%d point file(s)' % len(allpts))
    sums = sorted({v for v in (num(p['recorded']['MNU']) for p in allpts
                               if p.get('recorded')) if v is not None})
    man['sum_nodes_recorded'] = sums
    g('Ⓓ the sum nodes are recorded on the points themselves', len(sums) >= 2,
      '%d distinct MNU value(s)' % len(sums))

    json.dump(man, open(OUT, 'w'), indent=1, sort_keys=True)
    print('\n  wrote %s' % os.path.relpath(OUT, ROOT))
    print('\n  %d check(s) ran, %d failed' % (len(RAN), len(FAILS)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
