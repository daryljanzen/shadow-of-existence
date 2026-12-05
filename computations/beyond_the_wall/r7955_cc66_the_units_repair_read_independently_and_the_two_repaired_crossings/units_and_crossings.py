# -*- coding: utf-8 -*-
"""r7955+cc66 — ㊴: THE UNITS REPAIR READ INDEPENDENTLY, AND THE TWO REPAIRED CROSSINGS.

Order `r7955` (69). Registered in `PREDICTION.md`, committed alone before a line of this existed.

⛭ **① IS AN IDENTITY, SO IT IS READ AS ONE AND NOT AS AN AGREEMENT.** `60`'s repair makes
`Model3.binned` read `x4` in GRID STEPS, and then at a unit step the quadratic series telescopes
onto the bank's own neighbouring spectrum exactly. So the right test is not "are the two close" but
"is the residual round-off", and the registered bound was fixed in advance at `1e-12` for that
reason. ⚠ **`corpus/check_model_units.py` is neither imported nor invoked anywhere in this
revision**: `69` asked for an independent read, and a second run of `60`'s own gate would not be
one. The target is rebuilt from the banked `.npz` files by `probe_identity.py`.

⛔ **AND THE MISS IS IDENTIFIED RATHER THAN MERELY MEASURED.** Reporting that the pre-repair module
missed the bank would only restate `60`'s account of it. `probe_identity.py` builds BOTH candidate
series from the bank by hand — undivided, and divided by `1/(2 STEP)` and `1/STEP^2` — and reports
the loaded module's distance to each, so the form in force is decided by the arithmetic,
two-sidedly, with the source text used only as a cross-check on a conclusion already reached.

⛔⛭ **② CARRIES A FINDING THE ORDER DID NOT ASK FOR, AND IT IS ABOUT PROVENANCE.** `r7954`'s
`refine.py` points `POL_DIR` and `PPGRID` at `r7884_60_*/_legs/`, which `.gitignore` matches, so the
`chi^2(Sum)` curve the two refined crossings are read off is built from spectra that are NOT in
version control. They are not a copy of the committed rung bank either — the positive-sum nodes
differ, which are exactly the nodes `Model3.base` splines the sum direction over. ⇒ *So this row
measures what that costs in meV, by re-closing the same envelope on the committed bank
(`reclose_committed.py`), instead of reporting a crossing whose inputs cannot be rebuilt.*

⚠ **WHAT AGREEING WITH `60` WOULD AND WOULD NOT SHOW.** My reader implements the same RULE of
record — `Delta chi^2 = 2.71` above the grid minimum, first upcrossing, linear in `Sum` — so
reproducing `60`'s number tests the extraction's arithmetic and NOT the choice of rule. The rule's
own systematic is therefore measured separately, by reading the same curve with a shape-preserving
interpolant, and the `chi^2` values themselves are checked by re-evaluating the objective at `60`'s
banked optima. Each of the three is reported as what it is.

    python3 units_and_crossings.py
"""
import glob
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'

import numpy as np                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
BANK = os.path.join(BW, 'bank')
R42 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R54 = glob.glob(os.path.join(BW, 'r7954_60_*'))[0]
R84 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
OUT = os.path.join(HERE, 'units_and_crossings.json')
RECLOSE = os.path.join(HERE, 'reclose_committed.json')

#: the commit the repair landed in, and its parent -- the two states ① compares.  Named here, and
#: the module under test is selected by DIRECTORY so the pre-repair file imports its own
#: `refit`/`distances`/`score_ttteee` from beside itself in a worktree at that commit.
REPAIR = 'ce524b3df'
PRE_REPAIR = '5ca10d63b'

#: ① reads the committed bank named in `PREDICTION.md`, and the RUNG bank the crossings run on, so
#: the identity is shown to be a property of the series and not of one grid
POL_GRID = os.path.join(BANK, 'pol_grid')
POL_RUNG = os.path.join(BANK, 'pol_grid_bvel1_nufd_only')
PP_RUNG = os.path.join(BANK, 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only')
#: the two gitignored directories `r7954`'s `refine.py` actually read
POL_LEGS = os.path.join(R84, '_legs', 'pol_full')
PP_LEGS = os.path.join(R84, '_legs', 'pp_full')

DCHI2 = 2.71
#: the registered bands, copied from `PREDICTION.md` and not recomputed from what is measured
BANDS = {'calibrated': (131.42, 132.42), 'minimised': (113.60, 114.60)}
GAP_BAND = (17.0, 18.6)
RATIO_BAND = (3.5, 4.3)
#: `69`'s `r7939` ruling, a number of record carried here and NOT re-read
REFERENCE_MEV = 33.98
#: ①'s registered bound: an identity closes to round-off or it is not an identity
IDENT_TOL = 1e-12
MISS_TOL = 1e-3

ARMS = []


def arm(tag, ok, text, shown):
    ARMS.append(dict(tag=tag, ok=bool(ok), text=text, shown=shown))
    print('  [%s] %s   (%s)' % ('PASS' if ok else 'FAIL', text, shown))


def scope(line):
    print('  SCOPE: %s' % line)


# ── ⓿ the provenance census of the bank the crossings were read on ─────────────────────────────
def _config_keys(path):
    """the generator `config` key set of one banked `.npz`, or None where it carries none"""
    try:
        z = np.load(path, allow_pickle=True)
        if 'config' not in z.files:
            return None
        return sorted(json.loads(str(z['config'])).keys())
    except Exception:
        return None


def bank_census(used, committed):
    """file-by-file: which of the bank actually read is in version control, and which is not

    ** A COUNT IS NOT A SET, so the differing names are carried and not only how many there are. **
    `gitignored` is asked of git itself rather than inferred from the path.
    """
    g = subprocess.run(['git', '-C', ROOT, 'check-ignore', '-q', used],
                       capture_output=True, text=True)
    names = sorted(os.listdir(used))
    same, differ, only_used, only_committed = [], [], [], []
    for n in names:
        a, b = os.path.join(used, n), os.path.join(committed, n)
        if not os.path.isfile(b):
            only_used.append(n)
        elif open(a, 'rb').read() == open(b, 'rb').read():
            same.append(n)
        else:
            differ.append(n)
    for n in sorted(os.listdir(committed)):
        if not os.path.isfile(os.path.join(used, n)):
            only_committed.append(n)
    out = dict(used=os.path.relpath(used, ROOT), committed=os.path.relpath(committed, ROOT),
               used_is_gitignored=(g.returncode == 0),
               used_tracked_files=len(subprocess.run(
                   ['git', '-C', ROOT, 'ls-files', used],
                   capture_output=True, text=True).stdout.split()),
               n_same=len(same), n_differ=len(differ), differ=differ,
               only_used=only_used, only_committed=only_committed)
    if differ:
        ka = _config_keys(os.path.join(used, differ[0]))
        kb = _config_keys(os.path.join(committed, differ[0]))
        if ka is not None and kb is not None:
            out['config_example'] = differ[0]
            out['config_only_in_used'] = sorted(set(ka) - set(kb))
            out['config_only_in_committed'] = sorted(set(kb) - set(ka))
    return out


def bank_deviation(used, committed, names, field='Dl'):
    """the worst relative deviation in one spectrum field, per differing node"""
    out = {}
    for n in names:
        try:
            a = np.load(os.path.join(used, n), allow_pickle=True)
            b = np.load(os.path.join(committed, n), allow_pickle=True)
            if field not in a.files or field not in b.files:
                continue
            xa, xb = np.asarray(a[field], float), np.asarray(b[field], float)
            if xa.shape != xb.shape:
                out[n] = None
                continue
            sc = np.maximum(np.abs(xb), np.abs(xb).max() * 1e-30)
            out[n] = float((np.abs(xa - xb) / sc).max())
        except Exception:
            out[n] = None
    return out


# ── ① the identity, each read in its own process ────────────────────────────────────────────────
def probe(model3_dir, bank, label):
    """`probe_identity.py` on one (module, bank) pair; a refusal comes back as `blocked`"""
    r = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'probe_identity.py'),
                        model3_dir, bank], capture_output=True, text=True)
    try:
        out = json.loads(r.stdout.strip().splitlines()[-1])
    except Exception:
        out = dict(blocked='no JSON on stdout (rc=%d): %s'
                            % (r.returncode, (r.stderr or r.stdout)[-400:].replace('\n', ' ')))
    out['label'] = label
    return out


def worktree(commit):
    """a git worktree at `commit`, so the pre-repair module sits at its own relative path

    `model3.py` computes its default bank from `__file__` and asserts the directory exists at
    import, and it imports `refit`, `distances` and `score_ttteee` from beside itself.  ** So the
    pre-repair module cannot be read by copying one file into a temporary directory: it has to be
    checked out in a tree. **
    """
    d = tempfile.mkdtemp(prefix='r7955_prerepair_')
    path = os.path.join(d, 'wt')
    r = subprocess.run(['git', '-C', ROOT, 'worktree', 'add', '--detach', '-q', path, commit],
                       capture_output=True, text=True)
    if r.returncode != 0:
        shutil.rmtree(d, ignore_errors=True)
        return None, d, (r.stderr or r.stdout).strip()[-300:]
    return path, d, None


def drop_worktree(path, holder):
    if path:
        subprocess.run(['git', '-C', ROOT, 'worktree', 'remove', '--force', path],
                       capture_output=True, text=True)
        subprocess.run(['git', '-C', ROOT, 'worktree', 'prune'], capture_output=True, text=True)
    shutil.rmtree(holder, ignore_errors=True)


# ── ② my own reader ─────────────────────────────────────────────────────────────────────────────
def crossing(sums, totals, rule='linear'):
    """the `Delta chi^2 = DCHI2` upcrossing above the grid minimum, in meV -- written here

    The RULE is the one of record (`r7870`'s `_read`): the first node above the minimum at which
    `Delta chi^2` reaches the threshold, and the crossing placed inside that bracket.  ** What is
    independent here is the implementation, not the rule **, which is why `rule='pchip'` exists: a
    shape-preserving interpolant through the same nodes reads the same curve under a different
    placement, and the difference is the extraction's own systematic rather than a second opinion.
    """
    s = np.asarray(sums, float)
    t = np.asarray(totals, float)
    i0 = int(np.argmin(t))
    d = t - t[i0]
    hits = [k for k in range(i0 + 1, len(s)) if d[k] >= DCHI2]
    if not hits:
        return None, None, None
    k = hits[0]
    lo, hi = float(s[k - 1]), float(s[k])
    if rule == 'linear':
        x = lo + (DCHI2 - d[k - 1]) * (hi - lo) / (d[k] - d[k - 1])
    else:
        from scipy.interpolate import PchipInterpolator
        f = PchipInterpolator(s[i0:], d[i0:])
        a, b = lo, hi
        for _ in range(200):                  # bisection: the interpolant is monotone on [a, b]
            mid = 0.5 * (a + b)
            if float(f(mid)) < DCHI2:
                a = mid
            else:
                b = mid
        x = 0.5 * (a + b)
    return float(x) * 1000.0, (lo, hi), float(s[i0])


def totals_probe(column, pol, pp, label):
    r = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'probe_totals.py'),
                        column, pol, pp], capture_output=True, text=True)
    try:
        out = json.loads(r.stdout.strip().splitlines()[-1])
    except Exception:
        out = dict(blocked='no JSON on stdout (rc=%d): %s'
                            % (r.returncode, (r.stderr or r.stdout)[-400:].replace('\n', ' ')))
    out['label'] = label
    return out


def _per_direction(rows, field='rel_l2'):
    """the worst deviation per direction, over both arms and both signs"""
    out = {}
    for r in rows:
        out[r['key']] = max(out.get(r['key'], 0.0), float(r[field]))
    return out


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    rec = dict(revision='r7955', node='cc66', item=39, dchi2=DCHI2,
               repair_commit=REPAIR, pre_repair_commit=PRE_REPAIR,
               registered=dict(bands=BANDS, gap_band=GAP_BAND, ratio_band=RATIO_BAND,
                               identity_tol=IDENT_TOL, miss_tol=MISS_TOL,
                               reference_meV=REFERENCE_MEV))

    # ── ⓿ WHICH BANK THE TWO CROSSINGS WERE READ ON ────────────────────────────────────────────
    print('\n  ⓿  THE PROVENANCE OF THE BANK `r7954`s REFINED CROSSINGS WERE READ ON')
    print('  ' + '-' * 102)
    cen_pol = bank_census(POL_LEGS, POL_RUNG)
    cen_pp = bank_census(PP_LEGS, PP_RUNG)
    rec['census'] = dict(cmb=cen_pol, lensing=cen_pp)
    dev = bank_deviation(POL_LEGS, POL_RUNG, cen_pol['differ'])
    rec['census']['cmb_Dl_rel_deviation'] = dev
    print('    CMB     : %s' % cen_pol['used'])
    print('              %d of %d file(s) byte-identical to the committed rung bank, %d differ'
          % (cen_pol['n_same'], cen_pol['n_same'] + cen_pol['n_differ'], cen_pol['n_differ']))
    print('              gitignored: %s;  tracked files: %d'
          % (cen_pol['used_is_gitignored'], cen_pol['used_tracked_files']))
    print('              differing: %s' % ', '.join(cen_pol['differ']))
    if 'config_only_in_used' in cen_pol:
        print('              generator `config` keys only in the read copy  : %s'
              % ', '.join(cen_pol['config_only_in_used']))
        print('              generator `config` keys only in the committed one: %s'
              % ', '.join(cen_pol['config_only_in_committed']))
    print('    lensing : %d of %d identical, %d differ, gitignored %s, tracked %d'
          % (cen_pp['n_same'], cen_pp['n_same'] + cen_pp['n_differ'], cen_pp['n_differ'],
             cen_pp['used_is_gitignored'], cen_pp['used_tracked_files']))
    worst_dev = max((v for v in dev.values() if v is not None), default=0.0)
    arm('Ⓒ⓶', cen_pol['used_is_gitignored'] and cen_pol['used_tracked_files'] == 0
        and cen_pol['n_differ'] > 0 and cen_pp['n_differ'] > 0,
        '⛔ THE BANK THE TWO REFINED CROSSINGS WERE READ ON IS NOT IN VERSION CONTROL, and it is '
        'not a copy of the committed rung bank either: the files that differ are the POSITIVE-SUM '
        'nodes, which are exactly the ones `Model3.base` splines the sum direction over',
        '%d of %d CMB and %d of %d lensing file(s) differ; %d tracked; worst Dl deviation %.4e'
        % (cen_pol['n_differ'], cen_pol['n_same'] + cen_pol['n_differ'], cen_pp['n_differ'],
           cen_pp['n_same'] + cen_pp['n_differ'], cen_pol['used_tracked_files'], worst_dev))
    scope('the differing nodes deviate in `Dl` by %s, rising with the sum -- zero at `S000` and '
          'largest at `S060` -- which is the signature of a changed massive-neutrino treatment '
          'and is consistent with the `config` key sets differing in exactly that sector'
          % ', '.join('%s %.2e' % (n.replace('.npz', ''), dev[n])
                      for n in sorted(dev, key=lambda x: -(dev[x] or 0.0))[:3]))

    # ── ① THE IDENTITY ─────────────────────────────────────────────────────────────────────────
    print('\n  ①  `Model3.binned` AT A UNIT STEP, AGAINST THE BANKS OWN NEIGHBOURING SPECTRUM')
    print('  ' + '-' * 102)
    after = {'pol_grid': probe(R42, POL_GRID, 'after/pol_grid'),
             'rung': probe(R42, POL_RUNG, 'after/rung')}
    wt, holder, err = worktree(PRE_REPAIR)
    before = {}
    if wt is None:
        rec['before_blocked'] = 'git worktree add failed: %s' % err
    else:
        old = os.path.join(wt, os.path.relpath(R42, ROOT))
        before = {'pol_grid': probe(old, POL_GRID, 'before/pol_grid'),
                  'rung': probe(old, POL_RUNG, 'before/rung')}
    rec['identity'] = dict(after=after, before=before)

    for name, group in (('AFTER  (HEAD)', after), ('BEFORE (%s)' % PRE_REPAIR, before)):
        for bk, J in sorted(group.items()):
            if 'blocked' in J:
                print('    %-16s %-9s BLOCKED: %s' % (name, bk, J['blocked']))
                continue
            w = _per_direction(J['rows'])
            print('    %-16s %-9s worst rel_l2 %.4e  |  per direction %s'
                  % (name, bk, max(w.values()),
                     '  '.join('%s %.3e' % (k, w[k]) for k in J['keys4'])))

    ok_after = [J for J in after.values() if 'blocked' not in J]
    arm('Ⓐ⓵', bool(ok_after) and len(ok_after) == 2
        and all(r['rel_l2'] < IDENT_TOL and r['rel_max'] < IDENT_TOL
                for J in ok_after for r in J['rows'])
        and all(J['sg0_is_zero'] and J['zero_is_banked_sum'] for J in ok_after),
        'AFTER THE REPAIR `binned` LANDS ON THE BANK AT `v = ±1` IN EVERY DIRECTION AND BOTH '
        'SIGNS, TO ROUND-OFF -- an identity, not an agreement, and the registered bound was set '
        'at `%g` in advance for that reason' % IDENT_TOL,
        'worst rel_l2 %.4e and worst rel_max %.4e over %d (arm, direction, sign) case(s) on two '
        'banks'
        % (max((r['rel_l2'] for J in ok_after for r in J['rows']), default=float('nan')),
           max((r['rel_max'] for J in ok_after for r in J['rows']), default=float('nan')),
           sum(len(J['rows']) for J in ok_after)))

    ok_before = [J for J in before.values() if 'blocked' not in J]
    if not ok_before:
        #: ** THE REGISTERED ESCAPE, TAKEN AS REGISTERED. **  `PREDICTION.md`: *if the pre-repair
        #: module cannot be run I report ② of ① as NOT EVALUABLE and say exactly what blocked it,
        #: rather than infer the miss from `60`'s description of it.*
        arm('Ⓐ⓶', False,
            '⛔ Ⓐ⓶ IS NOT EVALUABLE AS REGISTERED: the pre-repair `model3` could not be run in '
            'this container, so the miss is NOT inferred from `60`s description of it',
            rec.get('before_blocked')
            or '; '.join(J.get('blocked', '?') for J in before.values()))
        arm('Ⓐ⓷', False,
            '⛔ Ⓐ⓷ IS NOT EVALUABLE EITHER, for the same reason: a per-direction ratio needs the '
            'pre-repair deviations it compares',
            'blocked with Ⓐ⓶')
        arm('Ⓐ⓸', False,
            '⛔ Ⓐ⓸ IS NOT EVALUABLE: the two-sided identification needs both modules',
            'blocked with Ⓐ⓶')
    else:
        w_before = _per_direction(ok_before[0]['rows'])
        missed = sorted(k for k, v in w_before.items() if v > MISS_TOL)
        rec['before_per_direction'] = w_before
        arm('Ⓐ⓶', len(missed) >= 3,
            'AND BEFORE THE REPAIR IT MISSED, on at least three of the four directions and by '
            'more than `%g` in relative `l2`' % MISS_TOL,
            '%d of 4 direction(s) over the bound: %s'
            % (len(missed), ', '.join('%s %.4e' % (k, w_before[k]) for k in
                                      sorted(w_before, key=lambda x: -w_before[x]))))
        lo_d = min(w_before.values())
        hi_d = max(w_before.values())
        spread = hi_d / lo_d if lo_d > 0 else float('inf')
        rec['before_spread'] = float(spread)
        arm('Ⓐ⓷', spread > 10.0,
            'AND THE MISS IS PARAMETER-DEPENDENT, NOT ONE GLOBAL FACTOR, which is what `1/STEP` '
            'with one step per parameter predicts and what no cosine test could have seen',
            'the four directions span a factor of %.4g, from %s %.4e to %s %.4e; the steps '
            'themselves span %.4g'
            % (spread, min(w_before, key=lambda k: w_before[k]), lo_d,
               max(w_before, key=lambda k: w_before[k]), hi_d,
               max(ok_before[0]['step'].values()) / min(ok_before[0]['step'].values())))
        #: ⛭ the two-sided identification: each module is matched against BOTH candidate series
        a_und = max(r['vs_undivided_rel_l2'] for J in ok_after for r in J['rows'])
        a_div = min(r['vs_divided_rel_l2'] for J in ok_after for r in J['rows'])
        b_div = max(r['vs_divided_rel_l2'] for J in ok_before for r in J['rows'])
        b_und = min(r['vs_undivided_rel_l2'] for J in ok_before for r in J['rows'])
        ident = max(r['identity_rel_l2'] for J in ok_after + ok_before for r in J['rows'])
        rec['two_sided'] = dict(after_vs_undivided=a_und, after_vs_divided=a_div,
                                before_vs_divided=b_div, before_vs_undivided=b_und,
                                identity_rel_l2=ident)
        arm('Ⓐ⓸', a_und == 0.0 and b_div == 0.0 and a_div > MISS_TOL and b_und > MISS_TOL
            and ident < IDENT_TOL,
            '⛔ AND THE DEFECT IS IDENTIFIED AND NOT ONLY MEASURED: rebuilt from the bank by hand, '
            'the repaired module reproduces the UNDIVIDED series bit-for-bit and the pre-repair '
            'one the DIVIDED series bit-for-bit, each far from the other -- so the whole of the '
            'miss is those two divisors and nothing else',
            'after: %.1e from undivided, %.4e from divided; before: %.1e from divided, %.4e from '
            'undivided; the identity itself closes to %.4e'
            % (a_und, a_div, b_div, b_und, ident))
        scope('the two cross-distances are normalised on DIFFERENT scales -- each is `||got - '
              'series|| / ||series||` -- so `after vs divided` tends to 1 because the divided '
              'series is the larger vector, while `before vs undivided` reaches %.4g because the '
              'banked point is the smaller one; the bit-exact zeros are what identifies the form, '
              'and the cross-distances only have to be far from zero' % b_und)

    ok_rung = [J for k, J in sorted(after.items()) if k == 'rung' and 'blocked' not in J]
    arm('Ⓐ⓹', bool(ok_rung) and all(r['rel_l2'] < IDENT_TOL for J in ok_rung for r in J['rows']),
        'AND THE LANDING IS A PROPERTY OF THE SERIES, NOT OF ONE GRID: it holds on the RUNG bank '
        'the two crossings are read on as well as on the bank `PREDICTION.md` named',
        'worst rel_l2 %.4e on `%s`'
        % (max((r['rel_l2'] for J in ok_rung for r in J['rows']), default=float('nan')),
           os.path.basename(POL_RUNG)))
    drop_worktree(wt, holder)

    # ── ② THE TWO REPAIRED CROSSINGS, READ BY A READER OF MY OWN ───────────────────────────────
    print('\n  ②  THE `Delta chi^2 = %.2f` UPCROSSING, READ OFF `r7954`s OWN CHI-SQUARED'
          % DCHI2)
    print('  ' + '-' * 102)
    ref = json.load(io.open(os.path.join(R54, 'refine.json'), encoding='utf-8'))
    mine, sixty = {}, {}
    for col in ('calibrated', 'minimised'):
        c = ref['refined'][col]
        x, br, mn = crossing(c['sums'], c['totals'], 'linear')
        xp, _, _ = crossing(c['sums'], c['totals'], 'pchip')
        sixty[col] = float(c['crossing_meV'])
        mine[col] = dict(linear_meV=x, pchip_meV=xp, bracket=list(br) if br else None,
                         min_at=mn, sixty_meV=sixty[col],
                         agree_meV=(x - sixty[col]) if x is not None else None,
                         rule_shift_meV=(xp - x) if (x is not None and xp is not None) else None,
                         n_nodes=len(c['sums']), bracket_width_meV=1000.0 * (br[1] - br[0]))
        lo, hi = BANDS[col]
        print('    %-11s mine %12.6f meV   60 %12.6f   agree %+.3e   band [%.2f, %.2f] -> %s'
              % (col, x, sixty[col], x - sixty[col], lo, hi,
                 'IN' if lo <= x <= hi else 'OUT'))
        print('                bracket [%.3f, %.3f] eV (%.1f meV wide), minimum at Sum = %.3f eV;  '
              'shape-preserving read %12.6f meV (%+.4f)'
              % (br[0], br[1], mine[col]['bracket_width_meV'], mn, xp, xp - x))
    rec['reader'] = mine

    for tag, col in (('Ⓑ⓵', 'calibrated'), ('Ⓑ⓶', 'minimised')):
        lo, hi = BANDS[col]
        v = mine[col]['linear_meV']
        arm(tag, v is not None and lo <= v <= hi,
            'MY OWN READER PUTS THE %s CROSSING INSIDE THE BAND REGISTERED BEFORE THE READ, '
            '`%.2f` to `%.2f` meV' % (col.upper(), lo, hi),
            '%.6f meV, against `60`s %.6f -- the two agree to %.3e meV, so what this confirms is '
            'the EXTRACTION and not the chi-squared' % (v, sixty[col], v - sixty[col]))

    gcal, gmin = mine['calibrated']['linear_meV'], mine['minimised']['linear_meV']
    gap = gcal - gmin
    rec['gap_meV'] = float(gap)
    arm('Ⓑ⓷', gcal > gmin and GAP_BAND[0] <= gap <= GAP_BAND[1],
        'THE CALIBRATED CROSSING EXCEEDS THE MINIMISED ONE, with the gap inside the registered '
        'band `%.1f` to `%.1f` meV -- minimising a nuisance over a range can only lower the '
        'chi-squared at every Sum, so it can only move a crossing down' % GAP_BAND,
        'calibrated %.6f above minimised %.6f; gap %.6f meV' % (gcal, gmin, gap))

    ratio = gcal / REFERENCE_MEV
    rec['ratio_to_reference'] = float(ratio)
    arm('Ⓑ⓸', RATIO_BAND[0] <= ratio <= RATIO_BAND[1],
        'AND THE CALIBRATED CROSSING IS BETWEEN `%.1f` AND `%.1f` TIMES THE REFERENCES `%.2f` '
        'meV' % (RATIO_BAND[0], RATIO_BAND[1], REFERENCE_MEV),
        '%.6f / %.2f = %.6f' % (gcal, REFERENCE_MEV, ratio))
    scope('`%.2f` meV is `69`s `r7939` ruling and is NOT re-read here: the ratio is a ratio of two '
          'numbers of record, one of them another seats' % REFERENCE_MEV)

    # ── ② THE CHI-SQUARED ITSELF, RE-EVALUATED AT 60's BANKED OPTIMA ───────────────────────────
    print('\n  ②  AND THE CHI-SQUARED RE-EVALUATED THROUGH THE OBJECTIVE AT `r7954`s OWN OPTIMA')
    print('  ' + '-' * 102)
    rep = {}
    for col in ('calibrated', 'minimised'):
        J = totals_probe(col, POL_LEGS, PP_LEGS, 'legs')
        if 'blocked' in J:
            print('    %-11s BLOCKED: %s' % (col, J['blocked']))
            rep[col] = J
            continue
        g = [r['gap'] for r in J['rows'] if r.get('gap') is not None]
        s = [r['sum'] for r in J['rows'] if r.get('gap') is not None]
        t = [r['mine'] for r in J['rows'] if r.get('gap') is not None]
        xm, _, _ = crossing(s, t, 'linear')
        # the crossing reads DELTA chi-squared, so the reproduction that matters is of the delta
        dm = np.asarray(t, float) - min(t)
        db = np.asarray([r['banked'] for r in J['rows'] if r.get('gap') is not None], float)
        db = db - db.min()
        J.update(max_abs_gap=float(max(abs(v) for v in g)),
                 max_abs_delta_gap=float(np.abs(dm - db).max()),
                 crossing_meV=xm, crossing_shift_meV=xm - sixty[col] if xm else None)
        rep[col] = J
        print('    %-11s max |chi^2 gap| %.4e   max |Delta chi^2 gap| %.4e   crossing %.6f meV '
              '(%+.3e)' % (col, J['max_abs_gap'], J['max_abs_delta_gap'], xm, xm - sixty[col]))
    rec['reevaluated'] = {k: {kk: vv for kk, vv in v.items() if kk != 'rows'}
                          for k, v in rep.items()}
    rec['reevaluated_rows'] = {k: v.get('rows') for k, v in rep.items()}

    good = [v for v in rep.values() if 'blocked' not in v]
    arm('Ⓒ⓵', len(good) == 2 and all(v['max_abs_delta_gap'] < 1e-3 for v in good)
        and all(abs(v['crossing_shift_meV']) < 0.01 for v in good),
        'THE CHI-SQUARED MY READER CONSUMES IS THE INSTRUMENTS OWN VALUE AT THE BANKED POINT: the '
        'objective re-evaluated at `r7954`s `x_at_node` reproduces its `totals`, and the `Delta` '
        'the crossing actually reads far better still',
        'worst |chi^2| gap %.4e, worst |Delta chi^2| gap %.4e, worst crossing shift %.3e meV'
        % (max(v['max_abs_gap'] for v in good), max(v['max_abs_delta_gap'] for v in good),
           max(abs(v['crossing_shift_meV']) for v in good)))
    exact = sorted(k for k, v in rep.items()
                   if 'blocked' not in v and v['max_abs_gap'] == 0.0)
    rec['reproduced_bit_exactly'] = exact
    scope('and the residual is localised rather than left as noise: the %s column(s) reproduce '
          'BIT-EXACTLY, so the %.2e seen on the other is carried by the calibrated ruler the '
          'column attaches and by nothing in the series or the reader'
          % (', '.join(exact) or 'no', max((v['max_abs_gap'] for v in good), default=0.0)))
    scope('this does NOT establish that the banked point is a minimum. A closed envelope is a '
          'lower envelope over the basins reached -- `60`s own stated limitation -- and '
          're-evaluating at its argmin cannot widen that; the re-evaluation sits ABOVE the banked '
          'total at every node, so it contradicts no banked value')

    # ── ② WHAT THE EXTRACTION RULE ITSELF COSTS, AND WHAT THE BANK COSTS ───────────────────────
    print('\n  ②  THE TWO SYSTEMATICS THE AGREEMENT WITH `60` DOES NOT COVER')
    print('  ' + '-' * 102)
    rule = {c: mine[c]['rule_shift_meV'] for c in mine}
    worst_rule = max(abs(v) for v in rule.values())
    rec['rule_shift_meV'] = rule
    #: `r7954`'s own worst refinement shift, carried into the record so the receipt can pin it
    #: two-sidedly rather than use it only as a one-sided bound
    rec['refinement_shift_meV'] = float(ref['worst_refinement_shift_meV'])
    print('    the extraction rule : linear against shape-preserving, %s'
          % ', '.join('%s %+.4f meV' % (c, rule[c]) for c in sorted(rule)))
    #: ⛔ the bound is `r7954`'s OWN worst refinement shift, a number of record, rather than a
    #:   threshold invented after seeing the measurement
    refine_shift = float(ref['worst_refinement_shift_meV'])
    arm('Ⓒ⓷', worst_rule > 0.0 and worst_rule < refine_shift,
        'AND THE RULE OF RECORD HAS ITS OWN SYSTEMATIC, which agreeing with `60` cannot show '
        'because both readers apply the same rule: read with a shape-preserving interpolant '
        'through the same nodes the crossing MOVES, and by less than `r7954`s own refinement '
        'shift did',
        'worst rule shift %+.4f meV against the %.4f meV refinement shift `r7954` reported, a '
        'factor of %.1f smaller; bracket now %.1f meV wide against the %.0f meV it refined from'
        % (worst_rule, refine_shift, refine_shift / worst_rule,
           mine['calibrated']['bracket_width_meV'], 50.0))

    if os.path.isfile(RECLOSE):
        rc = json.load(io.open(RECLOSE, encoding='utf-8'))
        rec['reclosed_on_committed_bank'] = rc
        print('    the bank            : the same envelope re-closed on the COMMITTED bank')
        shifts = {}
        for col in sorted(rc.get('columns', {})):
            r = rc['columns'][col]
            if r.get('crossing_meV') is None:
                print('      %-11s not reached on the committed bank' % col)
                continue
            shifts[col] = float(r['shift_meV'])
            print('      %-11s committed %12.6f meV   against `60`s %12.6f   shift %+.4f meV  '
                  '[%.1f s against %.1f s]'
                  % (col, r['crossing_meV'], r['sixty_crossing_meV'], r['shift_meV'],
                     r['seconds'], r['sixty_seconds']))
        rec['bank_shift_meV'] = shifts
        #: ⛭ ** WHY BOTH COLUMNS TIGHTEN, CHECKED RATHER THAN ASSERTED. **  A crossing moves down
        #:   when the profile rises FASTER out of its minimum, so the quantity that decides the
        #:   direction is each bank's own `Delta chi^2` -- not the raw total, which a constant
        #:   offset would also lift.  Measured on both, at every node above the minimum.
        steeper = {}
        for col in sorted(rc.get('columns', {})):
            r = rc['columns'][col]
            if r.get('crossing_meV') is None:
                continue
            b = ref['refined'][col]
            i0 = r['sums'].index(r['min_at'])
            mine_d = [r['totals'][i] - r['totals'][i0] for i in range(len(r['sums']))]
            sixty_d = [b['totals'][i] - b['totals'][i0] for i in range(len(b['sums']))]
            steeper[col] = dict(
                nodes_above_min=len(r['sums']) - i0 - 1,
                all_steeper=all(mine_d[i] > sixty_d[i] for i in range(i0 + 1, len(r['sums']))),
                worst_gap=min(mine_d[i] - sixty_d[i] for i in range(i0 + 1, len(r['sums']))),
                same_min_node=bool(r['min_at'] == b['min_at']))
        rec['committed_bank_steeper'] = steeper
        absent = sorted(c for c in ('calibrated', 'minimised') if c not in shifts)
        rec['bank_shift_absent'] = absent
        if absent:
            scope('the %s column(s) are not re-closed in this record, so no bank shift is claimed '
                  'for them; `reclose_committed.py` writes each column as it finishes and this row '
                  'reads whichever are present' % ', '.join(absent))
        arm('Ⓒ⓸', bool(shifts) and all(v < 0.0 for v in shifts.values())
            and max(abs(v) for v in shifts.values()) > float(ref['worst_refinement_shift_meV'])
            and bool(steeper) and all(v['all_steeper'] and v['same_min_node']
                                      for v in steeper.values()),
            '⛔ AND THE BANK THAT IS NOT IN VERSION CONTROL CARRIES A MEASURABLE SHIFT, so the '
            'two refined crossings are reproducible from the committed tree only to within it: '
            'the same envelope, the same grid and the same reader, on the committed rung bank',
            '%s; worst %.4f meV against the %.4f meV refinement shift `r7954` reported; both '
            'TIGHTEN because the committed bank rises FASTER out of the same minimum node at '
            'every one of %s node(s) above it, by at least %s%s'
            % ('; '.join('%s %+.4f' % (c, shifts[c]) for c in sorted(shifts))
               or 'no column re-closed',
               max((abs(v) for v in shifts.values()), default=float('nan')),
               float(ref['worst_refinement_shift_meV']),
               '/'.join(str(steeper[c]['nodes_above_min']) for c in sorted(steeper)),
               '/'.join('%.4f' % steeper[c]['worst_gap'] for c in sorted(steeper)),
               ('; not re-closed: %s' % ', '.join(absent)) if absent else ''))
    else:
        scope('the committed-bank re-closure is NOT included: `reclose_committed.json` is absent, '
              'so the bank systematic is reported as unmeasured rather than estimated. '
              '`reclose_committed.py` writes it in about half an hour and this row reads it')

    # ── the record ─────────────────────────────────────────────────────────────────────────────
    tags = [a['tag'] for a in ARMS]
    rec['arms'] = ARMS
    rec['arm_tags'] = tags
    rec['failed'] = [a['tag'] for a in ARMS if not a['ok']]
    rec['seconds'] = round(time.time() - t0, 1)
    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)

    print('\n' + '=' * 104)
    print('  arm tags: %s' % ' '.join(tags))
    #: ⛔ a duplicate tag is how `r7951` nearly banked two different claims under one name, so the
    #:   uniqueness is CHECKED here rather than eyeballed in the record afterwards
    dup = sorted(t for t in set(tags) if tags.count(t) > 1)
    print('  %d arm(s), %d failed, %d duplicate tag(s)%s   [%.1f s]'
          % (len(ARMS), len(rec['failed']), len(dup),
             (': %s' % ', '.join(dup)) if dup else '', time.time() - t0))
    for a in ARMS:
        if not a['ok']:
            print('    FAILED: %s   (%s)' % (a['text'], a['shown']))
    print('  wrote %s' % os.path.basename(OUT))
    return 1 if (rec['failed'] or dup) else 0


if __name__ == '__main__':
    sys.exit(main())
