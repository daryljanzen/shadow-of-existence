# -*- coding: utf-8 -*-
"""r7884+60 — r7882's ADDITION TAUGHT TO THE EIGHTH STRIP CLASS, MEASURED BEFORE ROUTING.

⛔ **THIS IS A DEBT `r7882` INCURRED AND IT IS NAMED AS ONE.** `r7882` added the massive species'
own hierarchy behind four environment switches, and three SHARED receipts went red from that diff:

  ⓵ `P15_the_1p57_has_no_parameter_address_…py` — its `⓿⓿` arm compares this run's resolved
     snapshot against the bank's stored `config` **and the instrument's source hash**, where the
     hash is of the REDUCED tree.
  ⓶ `P15_the_fitted_comb_moves_nine_times_less_…py` — the same blob comparison.
  ⓷ `P15_the_free_streaming_knob_…py` — the switch CENSUS, which rolls every switch by name and
     asserted NINETY-FIVE. It now measures `99 switches used, 99 bound`.

⌗ **ALL THREE ARE `cc66`'s OR `70`'s, so the patch is ROUTED and none of them is edited** — the same
rule and the same shape as `r7878`'s own tightening, which `r7879` then applied.

⌗ **NOT RETYPED: `r7878`'s `tighten.py` IS the machinery**, imported. `reduces` is rebuilt here on a
SUBCLASS of its `_Strip` so the landed behaviour is inherited rather than copied.

⛭ **THE FIRST DRAFT OF THIS FILE WAS WRONG IN A WAY WORTH RECORDING.** It assumed the patch was the
four bindings, because the four bindings are what the CENSUS counts. The blob comparison is not a
census: it is an equality, and `r7882` added a module-level block, four functions, nine guarded
statements, two offsets, two aliases and a narrowed handover slice *as well as* the four bindings.
The residual diff was read, not guessed, and the patch is the NINE mechanisms below. *A gate that
reads a hash tells you the trees differ and nothing about where — so the difference was printed.*

THE PATCH, each part named by what in the diff forces it:

    Ⓔ the four bindings, matched on their EXACT VALUES (never by name — see ③)
    Ⓚ the four keys dropped from the recorded `config`, which the banked blob has none of
    Ⓕ the four `_nuhier_*` functions dropped whole, as the landed class drops `_nush`
    Ⓘ a statement guarded by `if NUHIER:` dropped whole, BOTH BRANCHES — the module-level block's
      `else` binds the quadrature to `None`, which the landed file does not do either
    Ⓧ `… if NUHIER else X` reduced to `X`, as the landed class does for `BVEL`
    Ⓞ `± _NH` dropped from an offset, as the landed class drops `- ONU`
    Ⓝ `_NH`, `I_PN`, `_PSI` dropped by name: each is wholly this revision's
    Ⓐ the two ALIASES `I_PNH → NVH` and `_dnp → dn`, each a new name for a quantity the landed
      file already had, renamed back — Ⓞ and Ⓧ then leave `NVH = NVH` and `dn = dn`, and a
      self-assignment is dropped
    Ⓢ `yF[:, :yF.shape[1]]`, left by Ⓞ, is the whole of `yF`

WHAT IS MEASURED:
    ① THE FIXED POINT — with the patch, the working tree reduces to the banked blob again, so the
       hatch certifies the instrument that produced the bank.
    ①′ EACH HALF IS NECESSARY, FIRST HALF — Ⓔ and Ⓚ alone, in r7878's UNEXTENDED machinery, do
       NOT reduce. ⌗ *That is the patch this revision first wrote, kept as a callable: it is what
       shows parts Ⓕ–Ⓢ are load-bearing.*
    ② EACH HALF IS NECESSARY, SECOND HALF — parts Ⓕ–Ⓢ with Ⓔ OMITTED do not reduce either, which
       is what shows Ⓔ is load-bearing. ⛔ *These two are not the same measurement and neither
       implies the other, and they were the wrong way round in this file once: ①′ drops eight
       parts and keeps the bindings, ② keeps the eight and drops the bindings.*
    ③ THE HOLE, BOTH WAYS — for each of the four, moving its DEFAULT must PASS with the bindings
       taken BY NAME (that is the hole `r7878` closed for the fifth and seventh classes) and be RED
       with Ⓔ. A control red both ways has shown nothing.

    NODE=60 python3 tighten_nuhier.py
"""
import ast
import io
import json
import os
import subprocess
import sys

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_BTW = os.path.dirname(_HERE)
_ROOT = os.path.dirname(os.path.dirname(_BTW))
R7878 = os.path.join(_BTW, 'r7878_60_the_three_changes_decomposed_and_the_exact_adiabatic'
                           '_sound_speed')
sys.path.insert(0, R7878)
import tighten as T                                                            # noqa: E402

#: Ⓔ r7882's four, each the instrument's OWN line -- gate ⓪ reads them at source
EXACT_R7882 = {
    'NUHIER': "os.environ.get('NUHIER', '0') == '1'",
    'NQ': "int(os.environ.get('NQ', '12'))",
    'LMAXNU': "int(os.environ.get('LMAXNU', '12'))",
    'QMAXNU': "float(os.environ.get('QMAXNU', '20'))",
}
#: Ⓚ the same four as recorded-config keys
CONFIG_R7882 = tuple(sorted(EXACT_R7882))
#: Ⓕ dropped whole
FUNCS_R7882 = {'_nuhier_moments', '_nuhier_rhs', '_nuhier_sigma', '_nuhier_seed'}
#: Ⓝ wholly this revision's
NAMES_R7882 = {'_NH', 'I_PN', '_PSI'}
#: Ⓐ new name -> the landed name for the same quantity
ALIAS_R7882 = {'I_PNH': 'NVH', '_dnp': 'dn'}
#: ⛭⛭ r7982+60 -- THE TENTH PART.  `r7982` gave `DNEFF` a DEFAULT (the Standard Model's
#:   `N_eff = 3.044`, as a delta on the `N_eff` this file's own `FNU` codes) and widened the guard
#:   that reads it, adding three names on the way.  ⛔ *`_dneff` and `DNEFF` were already in
#:   `r7878`'s by-name set, and by-name stripping is BLIND to a moved default -- which is the very
#:   hole gate `⑦` measures.  So `_dneff` is taken OUT of the by-name set in exact mode and pinned
#:   to its whole expression instead, and the literal that sets it is pinned too: the reduction now
#:   holds only while today's file carries the radiation default it actually carries.*
EXACT_R7982 = {
    '_dneff': "os.environ.get('DNEFF', repr(NEFF_DEFAULT - _n0_file))",
    'NEFF_DEFAULT': '3.044',
}
#: Ⓝ wholly r7982's, and neither of them carries a default
NAMES_R7982 = {'_n0_file', 'N_EFF'}
#: ⛭⛭ r7986+60 -- THE ELEVENTH PART, on `69`'s model (`r7985`, which taught the same class to the
#:   two blob reductions it maintains).  `r7984` added CAMB's BBN helium as a quadratic behind
#:   `YHE=bbn`: two module-level constants and one function.  ⛔ *`_yhe` and `YHE` were ALREADY in
#:   `r7878`'s by-name set -- the switch pre-dates this -- so the only NEW objects are the two
#:   constants and the function.  The constants are matched on EXACT VALUE, because a moved
#:   coefficient is a different relation and must redden the reduction; the function is dropped
#:   whole, as the eighth class drops `_nush` and `Ⓕ` drops the four `_nuhier_*`.*
EXACT_R7984 = {
    '_YHE_BBN_W0': '0.0222',
    '_YHE_BBN_C': ('(0.2455833431, 0.0096678134563, 0.0133761207207, -0.0058149707632, '
                   '-0.000955079975244, 2.27067967233e-06)'),
}
#: Ⓕ the one function the relation introduces, dropped whole
FUNCS_R7984 = {'Y_He_bbn'}
#: ⛭ r7988+60: the flip to `bbn` as the DEFAULT added one name, `_yhe_k`, which holds the switch's
#:   normalised key.  `_yhe` and `YHE` were already in `r7878`'s by-name set; this one joins them,
#:   because it is wholly this revision's and carries no default of its own.
NAMES_R7988 = {'_yhe_k'}
#: ⛭⛭ r7992+60: `ORPHYS` forms the photon density from the measured temperature instead of
#:   splitting a rounded total.  ⛔ *It is a WHOLE module-level conditional and not a set of
#:   bindings: the block carries an import and a `sys.path` insert as well as assignments, so
#:   stripping its names one at a time would leave an `if` the banked blob never had.*  ⇒ So the
#:   BLOCK is dropped by the bare name its own test reads (part Ⓘ, below), and the binding that
#:   guards it is pinned by VALUE rather than swept by name -- because it carries a DEFAULT, and a
#:   default swept by name is exactly the hole this file exists to show.
BLOCKS_R7992 = {'ORPHYS'}
#: ⛭ the VALUE moved at r7994, when 69's ruling 1 of r7993 adopted the repair: the default is now
#:   ON, and `ORPHYS=0` is what reaches the pre-repair instrument.  Pinning the binding by VALUE is
#:   what makes that move visible here instead of silent.
EXACT_R7992 = {'ORPHYS': "os.environ.get('ORPHYS', '1') == '1'"}
#: ⛭⛭ r7996+60: the measurement knob on the epoch the rulers are read at.  ⛔ *THIS ONE IS A
#:   DIFFERENT CLASS FROM EVERY CLASS ABOVE, and the difference is the whole reason it needs a
#:   declaration: `Z_REC` is a name THE BANKED BLOB HAS.*  Sweeping it by name in the exact mode
#:   would delete the blob's own `FNU, Z_REC = 1.0 / (1.0 + 1089.9), 1089.9` as well and the
#:   reduction would fail for a reason that has nothing to do with this revision.  ⇒ So the knob
#:   is pinned by VALUE, and the literal survives because the sweep only sees a BARE NAME target
#:   while the literal's target is a TUPLE -- which is the same asymmetry `r7920`'s reader had to
#:   be taught, from the other side.
#:   ⛭ The default is the name itself, so the pinned value READS `Z_REC`: the knob carries the
#:   literal forward rather than replacing it, and that is what makes `ZREC` unset bit-identical.
EXACT_R7996 = {'Z_REC': "float(os.environ.get('ZREC', Z_REC))"}
#: ⛭⛭ r7998+60: `R`'s coefficient formed as `3/(4 omega_gamma)` on the module's own photon
#:   density.  ⛔ *AND THIS IS A THIRD CLASS, DIFFERENT FROM BOTH ABOVE.*  `r7992`'s block is
#:   dropped WHOLE because the blob has nothing like it; `r7996`'s knob is pinned by VALUE because
#:   the blob has the NAME.  ⇒ **Here the blob has THE OFF BRANCH ITSELF**: its own
#:   `RB_REC = 31500 * ...` line is what this revision's `else:` carries forward unchanged.  So the
#:   conditional is neither dropped nor pinned but UNWRAPPED TO ITS OFF BRANCH -- which is the only
#:   reduction that can be right, because dropping it would delete a line the blob has and keeping
#:   it would leave an `if` the blob never had.
#:   ⌗ *That is also why the off end is testable at all: the `else:` is the blob's line verbatim, so
#:     `RBPHYS=0` is byte-identity by construction and not by arithmetic.*
BLOCKS_R7998_ELSE = {'RBPHYS'}
#: Ⓕ the one function this revision introduces -- `omega_gamma / h^2`, formed once and reached by
#:   both photon-density switches -- dropped whole, as `r7984`'s relation was.
FUNCS_R7998 = {'og_h2_phys'}
#: ⛭ its cache, which carries no default of its own and is wholly this revision's, so it joins the
#:   by-name set rather than being pinned.
NAMES_R7998 = {'_OG_H2_PHYS_CACHE'}
#: ⛭ and the guard itself pinned by VALUE, for the reason `r7992`'s is: it carries a DEFAULT, and a
#:   default swept by name is exactly the hole this machinery exists to show.
EXACT_R7998 = {'RBPHYS': "os.environ.get('RBPHYS', '1') == '1'"}

#: ⛭⛭⛭ r8002+60, at `69`'s order `r8001` ②: **THE LITERAL IS RETIRED.**  The knob `r7996` put on
#:   the epoch became the epoch itself: unset, `Z_REC` is now the instrument's OWN `tau = 1`
#:   crossing, and the literal is reachable at `ZREC=literal`.  ⛔ *So `r7996`'s pin no longer
#:   matches the file, and re-pinning the new form alone is not enough either -- the retirement is
#:   TWO changes and the second one is a RELOCATION, which no strip class can see.*
#:   ⇒ Ⓔ takes the five bindings the retirement adds or re-spells, each on its EXACT value
#:     expression, so a moved default stays red; Ⓕ drops the crossing's own reader whole; and the
#:   ⇒ comparison itself gains ONE named relocation, declared in `hoisted_r8002` below.
#:   ⌗ *`Z_REC` is still never swept BY NAME, for `r7996`'s reason: the blob has the name, as an
#:     element of a tuple target, and a by-name rule would delete the blob's own literal with it.*
EXACT_R8002 = {
    'Z_REC': ("Z_REC_LITERAL if _zrec_k in ('literal', 'coded') "
              "else Z_REC_COMPUTED if _zrec_k == '' else float(_zrec_env)"),
    'Z_REC_LITERAL': 'Z_REC',
    'Z_REC_COMPUTED': 'tau_unity_z()',
    '_zrec_env': "os.environ.get('ZREC', '')",
    '_zrec_k': '_zrec_env.strip().lower()',
}
#: Ⓕ the crossing's own reader, which no landed line calls -- dropped whole, as `r7984`'s relation
#:   and `r7998`'s photon density are
FUNCS_R8002 = {'tau_unity_z'}


def hoisted_r8002(old, new):
    """⛭ THE FIFTEENTH PART'S SECOND HALF -- the one RELOCATION, named and bounded.

    The retired epoch is read off the instrument's own optical depth, so `tau_of` has to EXIST
    before the epoch is bound: `r8002` hoisted the recombination/visibility run, and the `eta_0` it
    needs, above the epoch's own three bindings -- equivalently those three moved down past the
    eleven statements that build the two rates.  ⛔ *NOTHING was added, removed or changed by it:
    the two statement lists are the same multiset, which is CHECKED here and never assumed.*

    ⇒ So the part is stated as exactly that relocation rather than as a weakening of the identity:

      * the three runs are located in each list BY THEIR OWN ENDPOINTS, never by position --
        `eta_0 = eg[-1]`; the run from the `storyboard_receipts` path insertion through the binding
        of `ETA_LS_W`; and the run from the sole `A_REC` binding through the two `RB_REC` bindings
        that follow it;
      * each run must be CONTIGUOUS in both lists and dump-identical in order;
      * with all three removed, the remainders must be ORDERED-identical;
      * and the DESTINATION is pinned: in the new list the three runs sit consecutively, in that
        order, immediately after the landed `Jac_of` binding.

    ⛔ *Measured 8 of 8 at `r8002`: a landed constant changed outside the runs, a landed statement
    deleted outside them, a constant changed inside the recombination run, two landed statements
    exchanged outside them, the same run relocated to any OTHER place, the epoch guard's branches
    swapped, the epoch read's own default moved, and a statement added inside the run are each
    RED -- and the live tree is the only thing that passes.*
    """
    def _assign_to(st, name):
        return (isinstance(st, ast.Assign) and len(st.targets) == 1
                and isinstance(st.targets[0], ast.Name) and st.targets[0].id == name)

    def _runs(body):
        eta = [i for i, st in enumerate(body)
               if _assign_to(st, 'eta_0')
               and ast.dump(st.value) == ast.dump(ast.parse('eg[-1]', mode='eval').body)]
        head = [i for i, st in enumerate(body)
                if isinstance(st, ast.Expr) and isinstance(st.value, ast.Call)
                and isinstance(st.value.func, ast.Attribute) and st.value.func.attr == 'insert'
                and 'storyboard_receipts' in ast.dump(st.value)]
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
    if sorted(ast.dump(st) for st in old.body) != sorted(ast.dump(st) for st in new.body):
        return False
    flat = rn[0] + rn[1] + rn[2]
    if flat != list(range(flat[0], flat[0] + len(flat))):
        return False
    if not (flat[0] >= 1 and _assign_to(new.body[flat[0] - 1], 'Jac_of')):
        return False
    for a, b in zip(ro, rn):
        if [ast.dump(old.body[i]) for i in a] != [ast.dump(new.body[i]) for i in b]:
            return False
    def _rest(body, r):
        drop = set(r[0]) | set(r[1]) | set(r[2])
        return [ast.dump(st) for i, st in enumerate(body) if i not in drop]
    return _rest(old.body, ro) == _rest(new.body, rn)


#: ⛭⛭ r8018+60, AT `69`'s RULING ON `r8016` ②: **THE SIXTEENTH PART, AND IT IS A FOURTH CLASS.**
#:   The ruling put the four stepped cosmology parameters into each point's OWN recorded config, so
#:   `_SWITCH_SNAPSHOT` now carries `CRH0`, `CROM`, `WBH2` and `NS` beside `DNEFF`.  ⛔ *It is not a
#:   switch, not a default and not a block: it adds no branch and reads no environment — it only
#:   WRITES four numbers the instrument already holds into the record it already writes.  So the
#:   reduction cannot reach it by any name or value it strips elsewhere; it is reached as CONFIG
#:   KEYS, the same lever `r7882`'s Ⓚ uses, and that is the whole of the class.*  ⌗ Declared here
#:   rather than pinned in the receipts that read it, because the receipts ask this module what the
#:   named differences ARE: four of them reddened at `r8018` for want of this line alone.
CONFIG_R8018 = ('CRH0', 'CROM', 'NS', 'WBH2')

#: ⛭ each control moves a DEFAULT, which is exactly what by-name stripping cannot see
CONTROLS = [
    ("NUHIER's default", ("NUHIER = os.environ.get('NUHIER', '0') == '1'",
                          "NUHIER = os.environ.get('NUHIER', '1') == '1'")),
    ("NQ's default", ("NQ = int(os.environ.get('NQ', '12'))",
                      "NQ = int(os.environ.get('NQ', '24'))")),
    ("LMAXNU's default", ("LMAXNU = int(os.environ.get('LMAXNU', '12'))",
                          "LMAXNU = int(os.environ.get('LMAXNU', '18'))")),
    ("QMAXNU's default", ("QMAXNU = float(os.environ.get('QMAXNU', '20'))",
                          "QMAXNU = float(os.environ.get('QMAXNU', '15'))")),
    #: r7982's two: the radiation default itself, and the literal that sets it
    ("DNEFF's default", ("os.environ.get('DNEFF', repr(NEFF_DEFAULT - _n0_file))",
                         "os.environ.get('DNEFF', '0.1')")),
    ("the radiation default's literal", ('NEFF_DEFAULT = 3.044', 'NEFF_DEFAULT = 3.100')),
    #: r7986's two: the helium relation's pivot and its leading coefficient.  Neither is a default
    #: in the environment sense, but each is a VALUE the reduction now carries, and moving it must
    #: keep the row red on exact value while by-name stripping stays blind to it.
    ("the helium relation's pivot", ('_YHE_BBN_W0 = 0.0222', '_YHE_BBN_W0 = 0.0230')),
    ("the helium relation's leading coefficient",
     ('_YHE_BBN_C = (0.2455833431,', '_YHE_BBN_C = (0.2455900000,')),
    #: r7992's one: the photon repair's own default.  Moving it leaves the BLOCK still dropped by
    #: its test's name, so the only difference is the binding -- which by-name stripping cannot
    #: see and the exact value refuses.  That is the hole, both ways, on a switch added after the
    #: machinery was written.
    ("ORPHYS's default", ("os.environ.get('ORPHYS', '1') == '1'",
                          "os.environ.get('ORPHYS', '0') == '1'")),
    #: r7996's one, RE-POINTED at r8002 when the literal was retired: the epoch knob's default.
    #: ⛭ *Moving it is the sharpest control in this list, because the moved default is a DIFFERENT
    #: EPOCH -- every ruler in the file would be read somewhere else -- and by-name stripping still
    #: cannot see it, since the name it strips is there either way.  That is the hole at its
    #: widest.*  ⌗ After the retirement the default is the KEY the read falls back to, so the
    #: control moves THAT: unset would resolve to the literal again instead of to the crossing,
    #: which is a different epoch by the same argument and is what the exact value refuses.
    ("ZREC's default", ("_zrec_env = os.environ.get('ZREC', '')",
                        "_zrec_env = os.environ.get('ZREC', 'literal')")),
    #: r7998's one: the loading coefficient's own default.  ⛭ *Moving it leaves the conditional
    #: still unwrapped to the SAME off branch, so the only difference is the binding -- blind to
    #: by-name stripping, refused on exact value.  The hole, on the third class.*
    ("RBPHYS's default", ("os.environ.get('RBPHYS', '1') == '1'",
                          "os.environ.get('RBPHYS', '0') == '1'")),
]
FAILS = []


def make_strip_r7882(how):
    """r7878's `_Strip` plus the nine parts.  `how` places Ⓔ: 'exact', 'byname' or 'off'

    'off' keeps Ⓚ and parts Ⓕ…Ⓢ and leaves the four bindings standing, which is gate ②'s floor.
    """
    _cfg0 = T.CONFIG_R7878
    try:
        T.CONFIG_R7878 = (tuple(_cfg0) + CONFIG_R7882
                          + CONFIG_R8018)     #: Ⓚ, in every mode, the sixteenth part included
        base, extra = T.make_strip(True, True)
    finally:
        T.CONFIG_R7878 = _cfg0

    class _Strip82(base):
        NAMES = ((set(base.NAMES) | NAMES_R7882 | NAMES_R7982 | NAMES_R7988 | NAMES_R7998
                  | (set(EXACT_R7882) | set(EXACT_R7982) | set(EXACT_R7984)
                     | set(EXACT_R7992) | set(EXACT_R7996) | set(EXACT_R7998)
                     | (set(EXACT_R8002) - {'Z_REC'})
                     if how == 'byname' else set()))
                 - ({'_dneff'} if how == 'exact' else set()))
        EXACT82 = dict(EXACT_R7882) if how == 'exact' else {}
        if how == 'exact':
            EXACT82.update(EXACT_R7982)
            EXACT82.update(EXACT_R7984)
            EXACT82.update(EXACT_R7992)
            EXACT82.update(EXACT_R7996)
            EXACT82.update(EXACT_R7998)
            #: last, so the epoch's LIVE form is the pinned one: `r7996`'s is no longer in the file
            EXACT82.update(EXACT_R8002)

        def visit_Name(self, node):                                           #: Ⓐ
            if node.id in ALIAS_R7882:
                return ast.copy_location(ast.Name(id=ALIAS_R7882[node.id], ctx=node.ctx), node)
            return node

        def visit_FunctionDef(self, node):                                    #: Ⓕ
            if (node.name in FUNCS_R7882 or node.name in FUNCS_R7984
                    or node.name in FUNCS_R7998 or node.name in FUNCS_R8002):
                return None
            return super().visit_FunctionDef(node)

        def visit_If(self, node):                                             #: Ⓘ, then Ⓑ
            if isinstance(node.test, ast.Name) and node.test.id == 'NUHIER':
                return None
            #: Ⓑ r7992's block, dropped WHOLE and without descending: a switch's body carries
            #:   imports and path inserts, which no by-name sweep can reach.
            if (isinstance(node.test, ast.Name) and node.test.id in BLOCKS_R7992
                    and not node.orelse):
                return None
            #: Ⓤ r7998's block, UNWRAPPED to its off branch, because the blob has that branch's
            #:   own line and has no `if` at all.  *Dropping it would delete a line the blob has.*
            if (isinstance(node.test, ast.Name) and node.test.id in BLOCKS_R7998_ELSE
                    and node.orelse):
                out = []
                for st in node.orelse:
                    r = self.visit(st)
                    if r is None:
                        continue
                    out.extend(r if isinstance(r, list) else [r])
                return out
            return super().visit_If(node)

        def visit_IfExp(self, node):                                          #: Ⓧ
            if isinstance(node.test, ast.Name) and node.test.id == 'NUHIER':
                return self.visit(node.orelse)
            return super().visit_IfExp(node)

        def visit_BinOp(self, node):                                          #: Ⓞ
            if (isinstance(node.op, (ast.Add, ast.Sub)) and isinstance(node.right, ast.Name)
                    and node.right.id == '_NH'):
                return self.visit(node.left)
            return super().visit_BinOp(node)

        def visit_Subscript(self, node):                                      #: Ⓢ
            self.generic_visit(node)
            s = node.slice
            if (isinstance(node.value, ast.Name) and isinstance(s, ast.Tuple) and len(s.elts) == 2
                    and all(isinstance(e, ast.Slice) for e in s.elts)
                    and s.elts[0].lower is s.elts[0].upper is s.elts[0].step is None
                    and s.elts[1].lower is None and isinstance(s.elts[1].upper, ast.Subscript)
                    and isinstance(s.elts[1].upper.value, ast.Attribute)
                    and s.elts[1].upper.value.attr == 'shape'
                    and isinstance(s.elts[1].upper.value.value, ast.Name)
                    and s.elts[1].upper.value.value.id == node.value.id
                    and isinstance(s.elts[1].upper.slice, ast.Constant)
                    and s.elts[1].upper.slice.value == 1):
                return ast.copy_location(ast.Name(id=node.value.id, ctx=node.ctx), node)
            return node

        def visit_Assign(self, node):                                         #: Ⓔ, then Ⓐ's tail
            t = node.targets[0]
            if (isinstance(t, ast.Name) and t.id in self.EXACT82
                    and ast.dump(node.value)
                    == ast.dump(ast.parse(self.EXACT82[t.id], mode='eval').body)):
                return None
            out = super().visit_Assign(node)
            if out is None:
                return None
            tt = out.targets[0]
            if (len(out.targets) == 1 and isinstance(tt, ast.Name)
                    and isinstance(out.value, ast.Name) and tt.id == out.value.id):
                return None
            return out

    return _Strip82, extra


def reduces(src, blob_src, how):
    """`r7878.reduces`, rebuilt on the subclass -- same assembly of `UNIT`, `FOURPI` and `extra`"""
    tr = ast.parse(src)
    S, extra = make_strip_r7882(how)
    s = S()
    s.UNIT = T._inert_unit_factors(tr)
    s.NAMES = S.NAMES | {'FOURPI'} | s.UNIT | extra
    old, new = ast.parse(blob_src), s.visit(tr)
    if ast.dump(old) == ast.dump(new):
        return True
    #: ⛭ r8002's fifteenth part: ONE named relocation, declared and bounded in `hoisted_r8002`
    return hoisted_r8002(old, new)


def reduces_bindings_only(src, blob_src):
    """`r7878`'s UNEXTENDED machinery with `Ⓔ` and `Ⓚ` alone -- the patch this revision FIRST wrote

    ⛭ *Kept as a callable rather than described, because the receipt asserts it: the four bindings
    on their own do NOT reduce, and that is the error, measured.*
    """
    e0, c0 = T.EXACT_R7878, T.CONFIG_R7878
    try:
        T.EXACT_R7878 = dict(e0)
        T.EXACT_R7878.update(EXACT_R7882)
        T.CONFIG_R7878 = tuple(c0) + CONFIG_R7882
        return T.reduces(src, blob_src, True, True)
    finally:
        T.EXACT_R7878, T.CONFIG_R7878 = e0, c0


def gate(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    if not ok:
        FAILS.append(name)
    return ok


def main():
    print(__doc__)
    print('=' * 104)
    cfg = json.loads(str(np.atleast_1d(np.load(T.ARMNPZ, allow_pickle=True)['config'])[0]))
    bL = cfg['instrument_blob']
    blob = subprocess.run(['git', 'cat-file', '-p', bL], cwd=_ROOT,
                          capture_output=True).stdout.decode()
    if not blob:
        raise SystemExit('  ⛔ the banked blob %s is not in this object store' % bL[:12])
    cur = io.open(T.INST, encoding='utf-8').read()
    print('  banked blob %s (%d lines);  working tree %d lines'
          % (bL[:12], blob.count('\n'), cur.count('\n')))
    rec = {'blob': bL, 'bindings': EXACT_R7882, 'config_keys': list(CONFIG_R7882),
           'funcs': sorted(FUNCS_R7882), 'by_name': sorted(NAMES_R7882), 'aliases': ALIAS_R7882,
           'bindings_r7982': EXACT_R7982, 'by_name_r7982': sorted(NAMES_R7982),
           'bindings_r7984': EXACT_R7984, 'funcs_r7984': sorted(FUNCS_R7984),
           'by_name_r7988': sorted(NAMES_R7988),
           'bindings_r7992': EXACT_R7992, 'bindings_r7996': EXACT_R7996,
           'blocks_r7998_else': sorted(BLOCKS_R7998_ELSE),
           'funcs_r7998': sorted(FUNCS_R7998), 'names_r7998': sorted(NAMES_R7998),
           'bindings_r7998': EXACT_R7998}

    #: ⌗ *Over the bindings the machinery actually PINS, not over a literal four: `r7982` added two
    #:   and a count would have had to be edited every time the set grew.*
    _exact_all = dict(EXACT_R7882)
    _exact_all.update(EXACT_R7982)
    _exact_all.update(EXACT_R7984)
    _exact_all.update(EXACT_R7992)
    _exact_all.update(EXACT_R7996)
    #: ⛭ r8002 LAST, so the epoch's pin is the form the file now carries: `r7996`'s read was
    #:   REPLACED by the retirement, not kept beside it, and leaving its entry in the set would
    #:   redden this gate on a binding that no longer exists.
    _exact_all.update(EXACT_R8002)
    #: ⛭⛭ r7986+60: read on the PARSE TREE, not on the text.  ⛔ *The text form reddened the moment
    #:   `r7984`'s `_YHE_BBN_C` arrived, because that tuple is written across two lines in the
    #:   instrument and the pin is one string -- a red about LINE WRAPPING and not about the value.
    #:   The claim the gate reasons from is that the pinned EXPRESSION is the instrument's own, so
    #:   that is what it now compares: the assignment's value as an AST against the pin as an AST.
    #:   This is the form that survives a re-wrap, a comment moved in, or a reflow.*
    _tree_cur = ast.parse(cur)
    _assigned = {}
    for _n in ast.walk(_tree_cur):
        if isinstance(_n, ast.Assign) and len(_n.targets) == 1 \
                and isinstance(_n.targets[0], ast.Name):
            _assigned.setdefault(_n.targets[0].id, ast.dump(_n.value))
    _same = {k: (k in _assigned
                 and _assigned[k] == ast.dump(ast.parse(v, mode='eval').body))
             for k, v in _exact_all.items()}
    rec['pins_are_the_instruments_own_expression'] = _same
    gate('⓪ every pinned binding is the instrument\'s OWN expression, read off its PARSE TREE '
         'at source and not remembered -- so a re-wrap cannot redden it and a moved value must',
         all(_same.values()),
         '%d of %d match as expressions%s'
         % (sum(1 for v in _same.values() if v), len(_same),
            '' if all(_same.values())
            else '; not matched: ' + ', '.join(sorted(k for k, v in _same.items() if not v))))

    rec['fixed_point'] = bool(reduces(cur, blob, 'exact'))
    gate('① THE FIXED POINT -- with the patch the tree reduces to the banked blob again, so '
         'the hatch certifies the instrument that produced the bank', rec['fixed_point'])

    rec['bindings_only_in_r7878_machinery'] = bool(reduces_bindings_only(cur, blob))
    gate('\u2460\u2032 EACH HALF IS NECESSARY, FIRST HALF -- the four bindings in r7878\'s '
         'unextended machinery do NOT reduce, so parts \u24bb-\u24c8 are load-bearing (a census '
         'is a count where the blob comparison is an equality)',
         not rec['bindings_only_in_r7878_machinery'],
         'reduces anyway' if rec['bindings_only_in_r7878_machinery']
         else 'does not reduce -- this is the error this revision made and corrected')

    rec['floor_bindings_only'] = bool(reduces(cur, blob, 'off'))
    gate('② EACH HALF IS NECESSARY, SECOND HALF -- parts Ⓕ-Ⓢ with Ⓔ OMITTED do not reduce '
         'either, so Ⓔ is load-bearing', not rec['floor_bindings_only'],
         'reduces anyway' if rec['floor_bindings_only'] else 'does not reduce, as required')

    print('\n  ③ THE HOLE, BOTH WAYS -- a moved DEFAULT must PASS by-name and be RED on exact '
          'value')
    rec['controls'] = {}
    for name, (a, b) in CONTROLS:
        if cur.count(a) != 1:
            raise SystemExit('  ⛔ control %r does not occur exactly once' % name)
        mut = cur.replace(a, b, 1)
        before = bool(reduces(mut, blob, 'byname'))
        after = bool(reduces(mut, blob, 'exact'))
        rec['controls'][name] = {'byname_passes': before, 'exact_red': not after}
        gate('   %-20s by-name PASSES (the hole) and exact value is RED (closed)' % name,
             before and not after, 'by-name %s, exact %s'
             % ('passes' if before else 'RED', 'RED' if not after else 'passes'))

    json.dump(rec, io.open(os.path.join(_HERE, 'tighten_nuhier.json'), 'w', encoding='utf-8'),
              indent=1, sort_keys=True)
    print('\n' + '=' * 104)
    print('  %d gate(s) failed' % len(FAILS))
    for f in FAILS:
        print('    FAILED: %s' % f)
    print('=' * 104)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
