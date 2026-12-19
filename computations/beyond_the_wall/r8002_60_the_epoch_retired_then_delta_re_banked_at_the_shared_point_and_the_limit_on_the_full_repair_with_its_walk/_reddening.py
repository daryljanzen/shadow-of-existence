# -*- coding: utf-8 -*-
"""r8002 (60) Ⓐ⑥ — THE EPOCH RETIREMENT'S REDDENING CLASS, ENUMERATED BY EXECUTION.

Not "a sample of the receipts that look relevant": the class is built from the IMPORT GRAPH and
then every member is RUN.  `r7988`'s lesson, carried: a sweep that tests a sample reports the
sample's colour and calls it the tree's.

** THE DISCRIMINATOR IS THE RETIREMENT'S OWN KNOB, WHICH IS WHY NO CHECKOUT IS NEEDED. **
`ACOUSTIC_two_arm.Z_REC` is `Z_REC_LITERAL` under `ZREC=literal` and the computed `tau = 1`
crossing otherwise, and `r7994`'s full-precision panel is bit-identical on both arms at
`ZREC=literal`.  So each member is run TWICE on ONE tree:

    red at `ZREC=literal` too   ->  PRE-EXISTING.  Not this change's, not inherited, named as such.
    green at `ZREC=literal`, red at the default  ->  CAUSED BY THE RETIREMENT.  This revision's.
    green at both               ->  not in the class after all, and the reason is recorded.
    either arm TIMED OUT        ->  UNDECIDED.  ⛔ *A timeout is a fact about the machine's load,
                                    not about the tree, and scoring it as a red would put a
                                    receipt in `pre_existing` on no evidence at all.*

⛔ ** TWO OF MINE ARE ALREADY RED AND MUST NOT BE INHERITED. **  `P15_the_baryons_never_clustered...`
and `P15_the_recorded_parameter_widths...` were red before the instrument change.  The two-arm run
is what establishes that rather than asserting it, and a run that cannot separate them is reported
as unseparated instead of being read either way.

⛭ ** IDEMPOTENT, BECAUSE THIS CONTAINER RESTARTS. **  *Three restarts in forty-five minutes killed
   three runs of this sweep, each of which began again at member one and died at the same CAMB-heavy
   member before reaching member forty — so a sweep that starts over can never finish here, whatever
   its own logic says.*  One JSON per member under `reddening/`, written as soon as that member's two
   arms return; a member whose file exists is SKIPPED and its verdict read back. ⇒ Re-run until the
   count is 209.  `reddening.json` is written on EVERY run and carries `complete`, `resumed`
   and `parked`, so a partial reading is legible as partial rather than mistakeable for the class.

    python3 _reddening.py                 the whole class, both arms, resuming
    python3 _reddening.py --list          the class only, without running it
    N=<k> python3 _reddening.py           the first k members, for a timed probe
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
RECEIPTS = os.path.join(ROOT, 'receipts')
INSTRUMENT = 'ACOUSTIC_two_arm'
#: the names the instrument publishes that a receipt can read WITHOUT importing it
FIGURES = ('Z_REC', 'ETA_LS', 'eta_rec', 'R_S', 'L_A', 'D_M', 'kD2inv_of', 'rs_stack_of',
           'tau_of', 'vis_of', 'xe_history', 'RD_diffusion_direct')
#: generous, because the solves share these four cores: a member cut off by LOAD
#: must not be reported as a member cut off by the change
TIMEOUT = int(os.environ.get('RTIMEOUT', '2400'))
#: where the per-member files go.  They are INTERMEDIATE -- the evidence is
#: `reddening.json`, which this writes once the count is complete -- so `REDDIR` points
#: them at a scratch directory and they are not committed.
PER = os.environ.get('REDDIR') or os.path.join(HERE, 'reddening')
RETRY_PARKED = os.environ.get('RETRY_PARKED', '') == '1'


def _slug(rel):
    return re.sub(r'[^A-Za-z0-9]+', '_', rel)[:150]


def py_files(d):
    out = []
    for dp, _dn, fn in os.walk(d):
        if '__pycache__' in dp:
            continue
        out += [os.path.join(dp, f) for f in fn if f.endswith('.py')]
    return sorted(out)


def classify(path):
    """why this file is in the class, or None -- read from its SOURCE, not from a name pattern"""
    try:
        src = io.open(path, encoding='utf-8', errors='replace').read()
    except OSError:
        return None
    why = []
    if re.search(r'\b(import|from)\s+%s\b' % INSTRUMENT, src):
        why.append('imports the instrument')
    elif INSTRUMENT in src:
        why.append('names the instrument (path, blob or string)')
    hits = [f for f in FIGURES if re.search(r'\b%s\b' % re.escape(f), src)]
    if hits:
        why.append('reads %s' % ', '.join(hits[:6]))
    return ' / '.join(why) if why else None


def run_one(path, env_extra):
    env = dict(os.environ)
    env.update(OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1',
               NUMEXPR_NUM_THREADS='1')
    env.update(env_extra)
    t0 = time.time()
    try:
        p = subprocess.run([sys.executable, path], cwd=os.path.dirname(path), env=env,
                           capture_output=True, text=True, timeout=TIMEOUT)
        return {'rc': p.returncode, 'secs': round(time.time() - t0, 1),
                'tail': (p.stdout[-600:] + p.stderr[-600:])[-900:]}
    except subprocess.TimeoutExpired:
        return {'rc': None, 'secs': round(time.time() - t0, 1), 'tail': 'TIMEOUT'}


def main():
    members = []
    for p in py_files(RECEIPTS):
        why = classify(p)
        if why:
            members.append({'path': os.path.relpath(p, ROOT), 'why': why})
    print('  %d receipt(s) in the class, built from the import graph and the published names'
          % len(members))
    if '--list' in sys.argv:
        for m in members:
            print('    %-96s  %s' % (m['path'], m['why']))
        return 0
    n = int(os.environ.get('N', '0'))
    if n:
        members = members[:n]
        print('  ⌗ N=%d: a TIMED PROBE over the first %d, not the enumeration' % (n, n))

    rec = {'revision': 'r8002', 'item': 'Ⓐ⑥ the reddening class', 'members': len(members),
           'timeout_s': TIMEOUT, 'rows': []}
    buckets = {'pre_existing': [], 'caused': [], 'green': [], 'unseparated': [],
           'timed_out': []}
    os.makedirs(PER, exist_ok=True)
    #: ⛔⛭ ** SEED THE CACHE FROM THE COMMITTED RECORD. **  *`PER` was put in a scratch directory so
    #:   209 small files would not clutter the revision — and a container restart CLEARED it, taking
    #:   193 measured members with it and sending the sweep back to member one.  The finding itself
    #:   survived only because `reddening.json` is committed.*  ⇒ So the committed record is read back
    #:   as the cache whenever a per-member file is missing: the repository is the durable store and
    #:   the scratch directory is only a working copy of it.
    _seed = os.path.join(HERE, 'reddening.json')
    if os.path.isfile(_seed):
        _n = 0
        try:
            for _row in json.load(io.open(_seed, encoding='utf-8')).get('rows', []):
                _f = os.path.join(PER, _slug(_row['path']) + '.json')
                if _row.get('verdict') != 'timed_out' and not os.path.isfile(_f):
                    with io.open(_f, 'w', encoding='utf-8') as _fh:
                        _fh.write(json.dumps(_row, indent=1, sort_keys=True, ensure_ascii=False))
                    _n += 1
        except (OSError, ValueError, KeyError):
            _n = 0
        if _n:
            print('  ⌗ seeded %d member(s) back from the committed reddening.json' % _n)
    resumed = 0
    parked_n = [0]
    for i, m in enumerate(members, 1):
        full = os.path.join(ROOT, m['path'])
        one = os.path.join(PER, _slug(m['path']) + '.json')
        parked = os.path.join(PER, _slug(m['path']) + '.parked.json')
        if os.path.isfile(one):                     # ⛭ already measured: read it back, do not re-run
            row = json.load(io.open(one, encoding='utf-8'))
            rec['rows'].append(row)
            buckets[row['verdict']].append(m['path'])
            resumed += 1
            print('  [%3d/%3d] %-11s (resumed)  %s' % (i, len(members), row['verdict'].upper(),
                                                      m['path']))
            continue
        #: ⛭ PARKED, not measured.  *Without this a short pass re-paid the full timeout on the same
        #:   heavy member at EVERY resume -- on a container whose windows are six minutes, that one
        #:   member was most of the window and the sweep crawled.*  A park is skipped by a short pass
        #:   and retried by `RETRY_PARKED=1`, so it is a note about the machine and never a verdict.
        if os.path.isfile(parked):
            #: ⛔ ** THE LADDER ONLY CLIMBS. **  *A park records the cap it hit.  Retrying it under a
            #:   cap that is no larger cannot change the answer, and doing so anyway is what made the
            #:   deep pass useless: the FIRST park is the most expensive member, so a 150 s run spent
            #:   its whole 300 s there, re-parked it, and never reached the other fifteen.*
            #:   ⇒ So a park is retried only when the current cap EXCEEDS the one it hit, and skipped
            #:   otherwise with that cap named — which makes 25 → 150 → 600 → 2400 a ladder in fact
            #:   and not just in intention.
            _prev = 0.0
            try:
                _pj = json.load(io.open(parked, encoding='utf-8'))
                _prev = max(float(_pj.get('default', {}).get('secs') or 0),
                            float(_pj.get('literal', {}).get('secs') or 0))
            except (OSError, ValueError):
                _prev = 0.0
            if not RETRY_PARKED or TIMEOUT <= _prev + 1.0:
                parked_n[0] += 1
                print('  [%3d/%3d] %-11s (parked at %.0fs; needs RETRY_PARKED=1 and RTIMEOUT > %.0f)'
                      '  %s' % (i, len(members), 'TIMED_OUT', _prev, _prev, m['path']))
                continue
            print('  [%3d/%3d] retrying a park that hit %.0fs, now at %ds  %s'
                  % (i, len(members), _prev, TIMEOUT, m['path']))
        a = run_one(full, {})                       # the default: the epoch RETIRED
        b = run_one(full, {'ZREC': 'literal'})      # the proven-inert control
        #: ⛔ ** A TIMEOUT IS NOT A RED. **  *A first form of this file scored `rc is None` as a
        #:   failure, so a receipt the machine was merely too busy to finish inside `RTIMEOUT`
        #:   would have been reported as PRE-EXISTING red -- a claim about the tree made out of a
        #:   fact about the load.  A timed-out arm makes the member UNDECIDED, by its own name.*
        if a['rc'] is None or b['rc'] is None:
            k = 'timed_out'
        else:
            ok_a, ok_b = (a['rc'] == 0), (b['rc'] == 0)
            if ok_a and ok_b:
                k = 'green'
            elif not ok_a and not ok_b:
                k = 'pre_existing'
            elif ok_b and not ok_a:
                k = 'caused'
            else:
                k = 'unseparated'                   # red only with the retirement OFF
        row = dict(m, default=a, literal=b, verdict=k)
        #: ⛔ ** A TIMEOUT IS NOT PERSISTED, because it is not a measurement. **  *Persisting it would
        #:   make the skip-if-the-file-exists resume treat "the machine was busy" as a settled
        #:   verdict and never retry the member.  So a timed-out member is left unwritten and a later
        #:   pass -- one with a longer `RTIMEOUT`, or a quieter machine -- measures it.*
        with io.open(one if k != 'timed_out' else parked, 'w', encoding='utf-8') as fh:
            fh.write(json.dumps(row, indent=1, sort_keys=True, ensure_ascii=False))
        #: ⛭ a RETIRED park leaves no park behind, or the parked count overstates what is still
        #:   undecided -- which it did: 194 measured was reported beside 16 parked when one of the
        #:   sixteen had just been measured.
        if k != 'timed_out' and os.path.isfile(parked):
            try:
                os.remove(parked)
            except OSError:
                pass
        rec['rows'].append(row)
        buckets[k].append(m['path'])
        print('  [%3d/%3d] %-9s %5.1fs+%5.1fs  %s'
              % (i, len(members), k.upper(), a['secs'], b['secs'], m['path']))

    rec['buckets'] = {k: sorted(v) for k, v in buckets.items()}
    rec['resumed'] = resumed
    rec['parked'] = parked_n[0]
    rec['complete'] = (len(rec['rows']) == len(members))
    with io.open(os.path.join(HERE, 'reddening.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  %d of %d measured (%d resumed from an earlier run)%s'
          % (len(rec['rows']), len(members), resumed,
             '' if rec['complete'] else
             '  -- ⛔ INCOMPLETE: %d parked, re-run with RETRY_PARKED=1 and a long RTIMEOUT'
             % parked_n[0]))
    print('\n  THE CLASS, BY VERDICT')
    print('  ' + '-' * 100)
    for k in ('caused', 'pre_existing', 'unseparated', 'timed_out', 'green'):
        print('    %-13s %3d' % (k, len(buckets[k])))
        for p in sorted(buckets[k])[:40 if k != 'green' else 0]:
            print('        %s' % p)
    return 0


if __name__ == '__main__':
    sys.exit(main())
