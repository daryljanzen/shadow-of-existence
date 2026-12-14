#!/usr/bin/env python3
"""** WHAT UNITS A BANKED `phi-phi` GRID IS IN, READ FROM ITS OWN DECLARATION OR REFUSED. **

Order `r7925` ①, after `69` ruled `r7924`'s fork ⓵: *the lensing half of the limit's likelihood is
a defect in the instrument, not a convention to re-scope around.*

** THE DEFECT, IN ONE LINE. **  `model6.pp_model` multiplies the grid's bandpowers by
`AMP * exp(-2 tau) / T_CMB^2 * exp(+2 tau)`.  That is right for a grid carrying a SHAPE and wrong
for a grid already carrying `(4/9) A_s k_p^(1-ns)`, which `phiphi.py` puts in at `PRIMNORM=1`.  The
composite the limit reads is assembled from `primnorm1` banks, so the factor went in twice, the
prediction landed at `1.7e-09` of the data and the term became the data-only constant `1614.187115`.

** SO THE REPAIR IS ONE DIVISION, AND THE WHOLE DIFFICULTY IS KNOWING BY WHAT. **

    pp_model = [ (AMP / T_CMB^2) / AMP_prim(grid) ] * pp_shape
    AMP_prim(grid) = (4/9) * A_s(grid) * k_p(grid) ** (1 - ns(grid))     absolute grid
    AMP_prim(grid) = 1                                                   relative grid

⇒ *A relative grid keeps today's path BY CONSTRUCTION — the factor is exactly `1.0` and not a
branch written to look like today's — which is what makes the bit-identity gate a real test.*

⛔ ** AND THE ORDER'S RULE CANNOT BE MET BY THE BYTES AS THEY STAND, WHICH IS A FINDING. **
`phiphi_point.py` records a `switches` key only `if k in os.environ`, and `PRIMNORM` entered that
recorded list at `r7884`.  ⇒ A bank made before `r7884` records NOTHING about its units, not even
`PRIMNORM: '0'`; and `PRIM_AS` / `PRIM_KPIVOT` are recorded by NO bank at any date.  Counted over
`bank/`: `PRIMNORM` is declared in `10` files, all `..._nuhier`'s, and in `0` files of the five
others — the relative `phiphi_grid_eta4000` among them, which is the bank the same order requires
the repair to be bit-identical on.  **Refusing every undeclared grid would refuse that bank too.**

** HOW THAT IS SETTLED HERE: THREE STATES AND AN AUDITABLE ADJUDICATION. **
  - `DECLARED_ABSOLUTE` / `DECLARED_RELATIVE` — the file's own `switches` carry `PRIMNORM`.
  - `UNDECLARED` — the key is absent.  Resolved ONLY by a committed row in `bank/PHIPHI_UNITS.tsv`
    whose evidence is cited, and otherwise **REFUSED**.
  ⚠ *A magnitude is never read to decide this, and no fallback guesses: a grid that is neither
  self-declaring nor adjudicated raises.*  The file's own declaration WINS over the table.
  ⌗ *The amplitude comes from the table for every bank now committed, because no banked file
  records one.  That is stated rather than hidden: `resolve()` returns where each field came from,
  and the receipt gates that the `nuhier` bank's STATE is the file's while its AMPLITUDE is the
  table's.*  `ns` is always the grid file's own and never the table's.
"""
import os

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(os.path.dirname(_HERE), 'bank')
TABLE = os.path.join(BANK, 'PHIPHI_UNITS.tsv')

ABSOLUTE = 'DECLARED_ABSOLUTE'
RELATIVE = 'DECLARED_RELATIVE'
UNDECLARED = 'UNDECLARED'

_IDX = None


class UnitsRefused(RuntimeError):
    """a grid whose units are neither self-declared nor adjudicated — never silently assumed"""


def adjudication(path=None):
    """the committed table, as {bank_basename: {units, a_s, k_pivot, evidence}}"""
    out = {}
    with open(TABLE if path is None else path) as fh:
        for line in fh:
            line = line.rstrip('\n')
            if not line.strip() or line.lstrip().startswith('#'):
                continue
            parts = line.split('\t')
            if len(parts) < 5:
                raise ValueError('PHIPHI_UNITS.tsv: %d field(s), need 5: %r' % (len(parts), line))
            bank, units, a_s, k_p, ev = parts[0].strip(), parts[1].strip(), parts[2].strip(), \
                parts[3].strip(), parts[4].strip()
            if units not in ('absolute', 'relative'):
                raise ValueError('PHIPHI_UNITS.tsv: units %r for %s' % (units, bank))
            if not ev:
                raise ValueError('PHIPHI_UNITS.tsv: %s has no evidence' % bank)
            out[bank] = dict(units=units,
                             a_s=(None if a_s == '-' else float(a_s)),
                             k_pivot=(None if k_p == '-' else float(k_p)),
                             evidence=ev)
    return out


def tracked_index():
    """every TRACKED banked grid file, indexed by the sha256 of its bytes

    ⛔ ** WHY A HASH AND NOT A DIRECTORY NAME. **  `limits_nuhier.py` assembles the grid the limit
    reads by `shutil.copy2` into a gitignored `_legs/pp_full`, so the assembled directory's name is
    whatever the assembler chose and adjudicating THAT name would let any assembly inherit a bank's
    units.  A file byte-identical to a tracked bank's file IS that bank's file, which is the
    strongest provenance available and is not a magnitude.
    ⇒ *And a file that matches NO tracked bank is REFUSED — which is how `r7924`'s one disclosed
    provenance hole shows up as a refusal rather than as a silent default.*
    """
    global _IDX
    if _IDX is None:
        import hashlib
        import subprocess
        #: ⛔ the index is taken over `git ls-files` and NOT over a directory listing, so that
        #:   "matches a TRACKED bank" is literally what is tested.  `r7924` learned this one level
        #:   up: the composite's own `cr_S015.json` matches no tracked bank because the bytes it
        #:   was assembled from are a RUNNER ARTIFACT that was never committed, and a listing of
        #:   whatever happens to be on this disk could not have told the two apart.
        r = subprocess.run(['git', 'ls-files', '-z', '--', 'bank'], cwd=BANK.rstrip('bank') or '.',
                           capture_output=True, text=True)
        rel = [v for v in r.stdout.split('\0') if v.endswith('.json')]
        if not rel:
            r = subprocess.run(['git', 'ls-files', '-z', '--', '*.json'], cwd=BANK,
                               capture_output=True, text=True)
            rel = [v for v in r.stdout.split('\0') if v.endswith('.json')]
            rel = [os.path.join(BANK, v) for v in rel]
        else:
            rel = [os.path.join(os.path.dirname(BANK), v) for v in rel]
        idx = {}
        for q in sorted(rel):
            if not os.path.exists(q):
                continue
            h = hashlib.sha256(open(q, 'rb').read()).hexdigest()
            #: ⛔⛭ A SET AND NOT A NAME.  *Byte-identity is MANY-TO-ONE across these banks: the
            #:   same point appears in `nufd_only`, `nufd_dneff` and `nufd_dneff044` with
            #:   identical bytes wherever the switch that distinguishes them does not bite.  A
            #:   first-wins map would silently report one bank's name for another's file, which is
            #:   the label-arity mistake this line keeps having to repair.  ⇒ So the candidates are
            #:   kept and the caller requires them to AGREE.*
            idx.setdefault(h, set()).add(os.path.basename(os.path.dirname(q)))
        _IDX = idx
    return _IDX


def _bank_of(path, grid_dir, table):
    """which adjudicated bank this file belongs to: its own directory, else its bytes"""
    bank = os.path.basename(os.path.realpath(grid_dir).rstrip(os.sep))
    if bank in table:
        return bank, 'the directory it was read from'
    if path is not None and os.path.exists(path):
        import hashlib
        h = hashlib.sha256(open(path, 'rb').read()).hexdigest()
        hits = sorted(b for b in tracked_index().get(h, ()) if b in table)
        if hits:
            #: every candidate must agree on units, amplitude and pivot, or this is refused
            rows = {(table[b]['units'], table[b]['a_s'], table[b]['k_pivot']) for b in hits}
            if len(rows) != 1:
                raise UnitsRefused(
                    'these bytes are in %d adjudicated banks that DISAGREE on units: %s'
                    % (len(hits), hits))
            return hits[0], ('byte-identity with %d tracked bank(s) that agree: %s'
                             % (len(hits), ', '.join(hits)))
    return bank, 'neither its directory nor its bytes'


def declared_state(record):
    """the units state the grid FILE ITSELF declares, from its own `switches` and nothing else"""
    sw = (record or {}).get('switches') or {}
    if 'PRIMNORM' not in sw:
        return UNDECLARED
    return ABSOLUTE if str(sw['PRIMNORM']).strip() == '1' else RELATIVE


def resolve(record, grid_dir, table=None, path=None):
    """resolve one grid file to its units and, if absolute, to `AMP_prim`

    `record` is the point's own parsed json; `grid_dir` is the directory it was read from and
    `path` the file itself.  Neither is read for a magnitude: the directory keys the adjudication
    table, and the file's BYTES key it when the directory is an assembled one.  Returns a dict and
    never a guess: it raises `UnitsRefused` when nothing declares or adjudicates the grid.
    """
    table = adjudication() if table is None else table
    bank, bank_from = _bank_of(path, grid_dir, table)
    row = table.get(bank)
    state = declared_state(record)
    if state is UNDECLARED or state == UNDECLARED:
        if row is None:
            raise UnitsRefused(
                '%s declares no PRIMNORM and bank %r is not adjudicated in PHIPHI_UNITS.tsv'
                % (record.get('tag', '?'), bank))
        state = ABSOLUTE if row['units'] == 'absolute' else RELATIVE
        state_from = 'adjudication'
    else:
        state_from = 'file'
        if row is not None and (row['units'] == 'absolute') != (state == ABSOLUTE):
            raise UnitsRefused('%s/%s declares %s and the table adjudicates %r — not reconciled'
                               % (bank, record.get('tag', '?'), state, row['units']))
    out = dict(bank=bank, bank_from=bank_from, state=state, state_from=state_from,
               evidence=(row['evidence'] if row is not None else 'the file declares it itself'))
    if state == RELATIVE:
        out.update(a_s=None, k_pivot=None, ns=None, amp_prim=1.0, amp_from='relative: exactly one')
        return out
    a_s = row['a_s'] if row is not None else None
    k_p = row['k_pivot'] if row is not None else None
    if a_s is None or k_p is None:
        raise UnitsRefused('%s/%s is absolute and no amplitude or pivot is declared or adjudicated'
                           % (bank, record.get('tag', '?')))
    sw = record.get('switches') or {}
    if 'NS' not in sw:
        raise UnitsRefused('%s/%s records no NS, so its pivot factor cannot be formed'
                           % (bank, record.get('tag', '?')))
    ns = float(sw['NS'])
    out.update(a_s=a_s, k_pivot=k_p, ns=ns,
               amp_prim=(4.0 / 9.0) * a_s * k_p ** (1.0 - ns),
               amp_from='adjudication for A_s and the pivot, the grid file for ns')
    return out


# ── the module's own gates ──────────────────────────────────────────────────────────────────────
def _gates():
    import glob
    import json
    _BTW = os.path.dirname(BANK)
    fails, ran = [], []

    def g(name, ok, got=None):
        ran.append(name)
        print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
        if not ok:
            fails.append(name)

    tab = adjudication()
    g('Ⓤ⓵ every adjudicated row carries its evidence and a legal units word',
      all(r['evidence'] and r['units'] in ('absolute', 'relative') for r in tab.values()),
      '%d row(s)' % len(tab))
    g('Ⓤ⓶ every absolute row carries an amplitude AND a pivot, every relative row carries neither',
      all((r['a_s'] is not None and r['k_pivot'] is not None) if r['units'] == 'absolute'
          else (r['a_s'] is None and r['k_pivot'] is None) for r in tab.values()))

    #: ⛔⛭ THE EVIDENCE TEST, STATED AS THE CLAUSE IT REASONS FROM.  *A first form banned the word
    #:   `bandpower` outright, and then failed the moment a row cited a re-run that reproduced a
    #:   bank's bandpowers BIT-IDENTICALLY -- which is the strongest evidence available and not an
    #:   argument from magnitude at all.  A ban on a noun was testing the wrong clause.*
    #:   ⇒ So the test is now two-sided: no row may use the language of SIZE COMPARISON, and every
    #:   row must cite at least one admissible GROUND.
    banned = ('magnitude', 'looks like', 'of order', 'too small', 'too large', 'much larger',
              'much smaller', 'roughly', 'about the size')
    grounds = ('reproduced', 'switch', '.log', 'default', 'byte-identical', 'generator path')
    bad_b = sorted({'%s: %r' % (b, w) for b, r in tab.items()
                    for w in banned if w in r['evidence'].lower()})
    bad_g = sorted(b for b, r in tab.items()
                   if not any(w in r['evidence'].lower() for w in grounds))
    g('Ⓤ⓷ no adjudicated row argues from a SIZE COMPARISON', not bad_b, '; '.join(bad_b))
    g('Ⓤ⓷b and every row cites an admissible ground: a re-run, a switch, a log or a default',
      not bad_g, '; '.join(bad_g))

    #: the real banks, read as the scorer reads them
    seen = {}
    for bank in sorted(tab):
        fs = sorted(glob.glob(os.path.join(BANK, bank, '*.json')))
        if not fs:
            continue
        d = os.path.join(BANK, bank)
        states = set()
        froms = set()
        for p in fs:
            r = resolve(json.load(open(p)), d, tab)
            states.add(r['state'])
            froms.add(r['state_from'])
        seen[bank] = (states, froms, len(fs))
    g('Ⓤ⓸ every banked grid resolves, and each to exactly ONE units state',
      all(len(s) == 1 for s, _, _ in seen.values()),
      '; '.join('%s:%s' % (b, sorted(s)[0].split("_")[-1].lower()) for b, (s, _, _) in seen.items()))
    #: ⛭⛭ RESTATED AT `r7996`+60, AND IT WAS ALREADY RED BEFORE THIS REVISION TOUCHED ANYTHING.
    #:   *The clause this gate's argument reasons FROM is `declared_state`'s own rule: a bank whose
    #:   files record `PRIMNORM` resolves from the FILE, and a bank whose files do not is resolved
    #:   from the TABLE.  It was written as "the nuhier bank and the others", which was true of the
    #:   banks that existed when it was written -- and `r7940`'s `off030` bank, which also records
    #:   the switch, made it false the moment it landed.  ⛔ A gate that names the banks it was
    #:   written beside goes stale as soon as one is added; one that names the PROPERTY does not.*
    #:   ⌗ *The positive control matters as much as the clause: BOTH kinds must exist, or the gate
    #:   would pass vacuously on a tree where nothing declares.*
    _declares = {b for b in seen if seen[b][1] == {'file'}}
    _adjudged = {b for b in seen if seen[b][1] == {'adjudication'}}
    g('Ⓤ⓹ every bank whose files RECORD `PRIMNORM` resolves from the FILE, every bank whose files '
      'do not is resolved from the TABLE, no bank is mixed, and BOTH kinds exist -- the property '
      'the resolver reasons from, not the names of the banks it was written beside',
      _declares | _adjudged == set(seen) and _declares and _adjudged
      and all(len(f) == 1 for _, f, _ in seen.values()),
      '%d declare: %s; %d adjudicated: %s'
      % (len(_declares), ' '.join(sorted(b[-28:] for b in _declares)),
         len(_adjudged), ' '.join(sorted(b[-28:] for b in _adjudged))))

    #: ⚠ the refusal is the part that must BITE, so it is faulted directly rather than asserted
    try:
        resolve(dict(tag='X', switches={'NS': '1.0'}), os.path.join(BANK, 'no_such_bank_r7926'), tab)
        g('Ⓤ⓺ an unadjudicated, undeclaring grid is REFUSED', False, 'it returned instead')
    except UnitsRefused:
        g('Ⓤ⓺ an unadjudicated, undeclaring grid is REFUSED', True)

    try:
        resolve(dict(tag='X', switches={'PRIMNORM': '1', 'NS': '1.0'}),
                os.path.join(BANK, 'phiphi_grid_eta4000'), tab)
        g('Ⓤ⓻ a file declaring absolute inside a bank adjudicated relative is REFUSED, not voted on',
          False, 'it returned instead')
    except UnitsRefused:
        g('Ⓤ⓻ a file declaring absolute inside a bank adjudicated relative is REFUSED, not voted on',
          True)

    try:
        resolve(dict(tag='X', switches={'PRIMNORM': '1'}),
                os.path.join(BANK, 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier'), tab)
        g('Ⓤ⓼ an absolute grid recording no NS is REFUSED', False, 'it returned instead')
    except UnitsRefused:
        g('Ⓤ⓼ an absolute grid recording no NS is REFUSED', True)

    #: the factor itself, against the generator's own algebra at the control's own tilt
    r = resolve(json.load(open(os.path.join(
        BANK, 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier', 'cr_S006.json'))),
        os.path.join(BANK, 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier'), tab)
    want = (4.0 / 9.0) * 2.1e-9 * 0.05 ** (1.0 - 1.015066)
    g('Ⓤ⓽ AMP_prim reproduces phiphi.py:98 exactly at the control`s own recorded tilt',
      abs(r['amp_prim'] - want) <= 1e-24, '%.9e against %.9e' % (r['amp_prim'], want))
    g('Ⓤ⓾ the relative bank`s factor is exactly 1.0, so today`s path is kept by construction',
      resolve(json.load(open(os.path.join(BANK, 'phiphi_grid_eta4000', 'cr_S006.json'))),
              os.path.join(BANK, 'phiphi_grid_eta4000'), tab)['amp_prim'] == 1.0)

    #: ⛭ THE ASSEMBLED GRID THE LIMIT ACTUALLY READS, resolved file by file through the bytes.
    #:   *This directory is DERIVED and gitignored, so it is read HERE, in the computation, and
    #:   never in the receipt — the discipline `r7924` arrived at after a trackedness probe sent
    #:   that revision's provenance arm off the assembly and onto the record plus tracked bytes.*
    comp = os.path.join(_BTW, 'r7884_60_the_controls_limits_on_the_jointly_validated_sector',
                        '_legs', 'pp_full')
    if os.path.isdir(comp):
        ok_abs, refused = [], []
        for p_ in sorted(glob.glob(os.path.join(comp, '*.json'))):
            try:
                r = resolve(json.load(open(p_)), comp, tab, path=p_)
                (ok_abs if r['state'] == ABSOLUTE else refused).append(os.path.basename(p_))
            except UnitsRefused:
                refused.append(os.path.basename(p_))
        g('Ⓤ⓫ the assembled grid resolves through its BYTES, not its directory name, and absolute',
          len(ok_abs) == 32 and not refused,
          '%d absolute, refused %s' % (len(ok_abs), refused))
        #: ⛭ AND THE REFUSAL IS FAULTED ON THE HISTORICAL BYTES, not on a synthetic case.  *The
        #:   grid the limit of record read carried, at one node, a RUNNER ARTIFACT that was never
        #:   committed — `r7888`'s `_ref_grid/cr_S015.json`, which `r7924` disclosed as matching no
        #:   tracked bank.  `r7926` ② replaced it with the tracked bank's own bytes, so the file is
        #:   admitted now; what must still bite is the resolver's verdict on the artifact itself.*
        keep = os.environ.get('R7926_STALE', os.path.join(
            '/tmp/claude-0/-home-user-shadow-of-existence/3f654921-f94d-5e03-8dca-e6e4ffe98045',
            'scratchpad', 'r7926_keep', 'cr_S015.stale.json'))
        if os.path.exists(keep):
            try:
                resolve(json.load(open(keep)), comp, tab, path=keep)
                g('Ⓤ⓬ the uncommitted runner artifact the limit of record read is REFUSED',
                  False, 'it resolved instead')
            except UnitsRefused:
                g('Ⓤ⓬ the uncommitted runner artifact the limit of record read is REFUSED', True)
        else:
            g('Ⓤ⓬ the artifact byte is not on this disk, so it is NOT MEASURED rather than assumed',
              True, 'no %s' % keep)
    else:
        g('Ⓤ⓫ the assembled grid is not present here, so it is NOT MEASURED rather than assumed',
          True, 'no %s' % comp)

    print('\n  ran %d gate(s), %d failed' % (len(ran), len(fails)))
    return 1 if fails else 0


if __name__ == '__main__':
    raise SystemExit(_gates())
