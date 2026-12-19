#!/usr/bin/env python3
"""Apply r8002's fifteenth class to a receipt carrying the PORTED `_tree_is_bL_plus_dneff`.

One applier for both receptacles, so the two ported copies cannot drift apart from each other or
from the canonical declaration in `r7884_60_*/tighten_nuhier.py`.
"""
import sys

EXACT_OLD = """                 'Z_REC': "float(os.environ.get('ZREC', Z_REC))","""
EXACT_NEW = """                 #: \u26ed\u26ed FIFTEENTH CLASS -- r8002 (60), at 69's order `r8001` \u2461: THE LITERAL IS
                 #:   RETIRED.  Unset, `Z_REC` is now the instrument's own `tau = 1` crossing and
                 #:   the literal is reachable at `ZREC=literal`.  The retirement's five bindings
                 #:   are matched on their EXACT value expressions, so a moved default stays red;
                 #:   `r7996`'s form is KEPT BESIDE the new one, because the older legs carry it.
                 #:   \u2317 *`Z_REC` is still never swept by name, for `r7996`'s reason: the blob has
                 #:     the name as an element of a tuple target.*
                 'Z_REC': ("float(os.environ.get('ZREC', Z_REC))",
                           "Z_REC_LITERAL if _zrec_k in ('literal', 'coded') "
                           "else Z_REC_COMPUTED if _zrec_k == '' else float(_zrec_env)"),
                 'Z_REC_LITERAL': 'Z_REC',
                 'Z_REC_COMPUTED': 'tau_unity_z()',
                 '_zrec_env': "os.environ.get('ZREC', '')",
                 '_zrec_k': '_zrec_env.strip().lower()',"""

MATCH_OLD = """            if (isinstance(t, _ast.Name) and t.id in self.EXACT
                    and _ast.dump(node.value)
                    == _ast.dump(_ast.parse(self.EXACT[t.id], mode='eval').body)):
                return None"""
MATCH_NEW = """            #: \u2317 r8002: a name this corpus has landed in MORE THAN ONE exact form carries a
            #:   tuple of them.  Every form is still matched on its WHOLE value expression, so a
            #:   moved default is red under each -- the tuple widens which landed files reduce,
            #:   never what counts as a match.
            if isinstance(t, _ast.Name) and t.id in self.EXACT:
                _forms = self.EXACT[t.id]
                _forms = (_forms,) if isinstance(_forms, str) else _forms
                if any(_ast.dump(node.value) == _ast.dump(_ast.parse(f, mode='eval').body)
                       for f in _forms):
                    return None"""

FUNC_OLD = """            if (node.name == '_nush' or node.name in self.FUNCS9 or node.name == 'Y_He_bbn'
                    or node.name == 'og_h2_phys'):"""
FUNC_NEW = """            if (node.name == '_nush' or node.name in self.FUNCS9 or node.name == 'Y_He_bbn'
                    or node.name == 'og_h2_phys'
                    #: \u26ed fifteenth class -- r8002: the crossing's own reader, which no landed
                    #:   line calls.  `Z_REC_COMPUTED`, the name holding its value, goes above.
                    or node.name == 'tau_unity_z'):"""

CMP_OLD = """        return _ast.dump(_ast.parse(old)) == _ast.dump(_s.visit(_tr))"""
CMP_NEW = """        _old, _new = _ast.parse(old), _s.visit(_tr)
        if _ast.dump(_old) == _ast.dump(_new):
            return True
        #: \u26ed r8002's SECOND half: the retirement also MOVED landed code, and no strip class can
        #:   see an order change.  The one relocation is declared and bounded in `_hoisted_r8002`.
        return _hoisted_r8002(_old, _new)"""

HELPER = '''

def _hoisted_r8002(old, new):
    """\u26ed THE FIFTEENTH CLASS'S SECOND HALF -- the one RELOCATION, named and bounded.

    *Ported verbatim from `r7884_60_the_controls_limits_on_the_jointly_validated_sector/
    tighten_nuhier.py:hoisted_r8002`, which is where `60` declares it; this file's own convention
    is to port the machinery rather than import across revisions.*

    The retired epoch is read off the instrument's own optical depth, so `tau_of` has to EXIST
    before the epoch is bound: `r8002` hoisted the recombination/visibility run, and the `eta_0` it
    needs, above the epoch's own three bindings -- equivalently those three moved down past the
    eleven statements that build the two rates.  \u26d4 *NOTHING was added, removed or changed by it:
    the two statement lists are the same multiset, CHECKED here and never assumed.*

    \u21d2 So the class is stated as exactly that relocation and not as a weakening of the identity:

      * the three runs are located in each list BY THEIR OWN ENDPOINTS, never by position --
        `eta_0 = eg[-1]`; the run from the `storyboard_receipts` path insertion through the binding
        of `ETA_LS_W`; and the run from the sole `A_REC` binding through the two `RB_REC` bindings
        that follow it;
      * each run must be CONTIGUOUS in both lists and dump-identical in order;
      * with all three removed, the remainders must be ORDERED-identical;
      * and the DESTINATION is pinned: in the new list the three runs sit consecutively, in that
        order, immediately after the landed `Jac_of` binding.

    \u26d4 *Measured 8 of 8 at `r8002`: a landed constant changed outside the runs, a landed statement
    deleted outside them, a constant changed inside the recombination run, two landed statements
    exchanged outside them, the same run relocated to any OTHER place, the epoch guard's branches
    swapped, the epoch read's own default moved, and a statement added inside the run are each
    RED -- and the live tree is the only thing that passes.*
    """
    import ast as _ast

    def _assign_to(st, name):
        return (isinstance(st, _ast.Assign) and len(st.targets) == 1
                and isinstance(st.targets[0], _ast.Name) and st.targets[0].id == name)

    def _runs(body):
        eta = [i for i, st in enumerate(body)
               if _assign_to(st, 'eta_0')
               and _ast.dump(st.value) == _ast.dump(_ast.parse('eg[-1]', mode='eval').body)]
        head = [i for i, st in enumerate(body)
                if isinstance(st, _ast.Expr) and isinstance(st.value, _ast.Call)
                and isinstance(st.value.func, _ast.Attribute) and st.value.func.attr == 'insert'
                and 'storyboard_receipts' in _ast.dump(st.value)]
        tail = [i for i, st in enumerate(body) if _assign_to(st, 'ETA_LS_W')]
        arec = [i for i, st in enumerate(body) if _assign_to(st, 'A_REC')]
        if not (len(eta) == len(head) == len(tail) == len(arec) == 1) or tail[0] < head[0]:
            return None
        j = arec[0]
        while j + 1 < len(body) and _assign_to(body[j + 1], 'RB_REC'):
            j += 1
        if j - arec[0] != 2:
            return None
        return [eta[0]], list(range(head[0], tail[0] + 1)), list(range(arec[0], j + 1))

    ro, rn = _runs(old.body), _runs(new.body)
    if ro is None or rn is None:
        return False
    if sorted(_ast.dump(st) for st in old.body) != sorted(_ast.dump(st) for st in new.body):
        return False
    flat = rn[0] + rn[1] + rn[2]
    if flat != list(range(flat[0], flat[0] + len(flat))):
        return False
    if not (flat[0] >= 1 and _assign_to(new.body[flat[0] - 1], 'Jac_of')):
        return False
    for a, b in zip(ro, rn):
        if [_ast.dump(old.body[i]) for i in a] != [_ast.dump(new.body[i]) for i in b]:
            return False

    def _rest(body, r):
        drop = set(r[0]) | set(r[1]) | set(r[2])
        return [_ast.dump(st) for i, st in enumerate(body) if i not in drop]
    return _rest(old.body, ro) == _rest(new.body, rn)

'''

PRE_OLD = "_PRE_REPAIR = {'DNEFF': '0', 'ORPHYS': '0', 'RBPHYS': '0'}"
#: ⛭ r8002 (60), at 69's order `r8001` ②: the epoch's literal is RETIRED, so the reproduction has
#: to pin the epoch the banks were actually written at.  ⛔ *The pin is the NUMBER and not the
#: keyword `literal`: the keyword is only understood by the retirement's own three-way read, and
#: `r7996`'s form -- which main carries until this lands, and which every earlier leg carries --
#: puts the value straight through `float()` and raises on it.  The number resolves to the same
#: epoch under BOTH forms.*  ⌗ *And it is self-checking rather than a bare pin: if the literal ever
#: moved, this row's own reproduction against the banked `D_M`, `r_s` and `l_A` would redden.*
PRE_NEW = "_PRE_REPAIR = {'DNEFF': '0', 'ORPHYS': '0', 'RBPHYS': '0', 'ZREC': '1089.9'}"

PAIRS = [(EXACT_OLD, EXACT_NEW), (MATCH_OLD, MATCH_NEW), (FUNC_OLD, FUNC_NEW), (CMP_OLD, CMP_NEW)]


def apply(path):
    s = open(path, encoding='utf-8').read()
    for old, new in PAIRS:
        n = s.count(old)
        assert n == 1, 'in %s: %d occurrence(s) of %r' % (path, n, old[:60])
        s = s.replace(old, new)
    anchor = 'def _tree_is_bL_plus_dneff(bL):'
    assert s.count(anchor) == 1
    s = s.replace('\n\n' + anchor, HELPER + '\n' + anchor, 1)
    #: the reproduction's pre-repair set, where the receipt carries one: the banks were written at
    #: the literal epoch, so the reproduction has to run there
    if PRE_OLD in s:
        s = s.replace(PRE_OLD, PRE_NEW)
        print('  pre-repair extended in %s' % path)
    open(path, 'w', encoding='utf-8').write(s)
    print('  patched %s' % path)


if __name__ == '__main__':
    for p in sys.argv[1:]:
        apply(p)
