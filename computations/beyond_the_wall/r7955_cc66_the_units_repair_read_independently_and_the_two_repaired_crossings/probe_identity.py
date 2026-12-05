# -*- coding: utf-8 -*-
"""r7955+cc66 ① — THE BANK-LANDING IDENTITY, READ OFF THE BANK FILES BY A READER OF MY OWN.

`69`'s order asks for a **second** read of `60`'s units repair, so this is written from the
identity rather than from `60`'s gate.  ⚠ ** `corpus/check_model_units.py` IS NEITHER IMPORTED NOR
INVOKED ANYWHERE IN THIS REVISION. **  A second run of the same gate would not be an independent
read; what follows reconstructs the target from the banked `.npz` files directly.

** THE IDENTITY. **  `Model3.binned` expands the binned model as a quadratic series in the four
offsets `x4`:

      m(x4, s)  =  base(s)  +  sum_k [ g_k(s) x_k  +  (1/2) h_k(s) x_k^2 ]

and `60`'s repair sets `g_k = (mp - mm)/2` and `h_k = mp - 2 b + mm` with no divisor, where `mp`,
`mm` and `b` are the `+`, `-` and zero-offset points **binned through the same operators**.  For a
unit step in one direction the series then telescopes exactly:

      b + (mp - mm)/2 + (1/2)(mp - 2 b + mm)  =  mp                 at x_k = +1
      b - (mp - mm)/2 + (1/2)(mp - 2 b + mm)  =  mm                 at x_k = -1

⇒ *So `x4` is read in GRID STEPS, and at a unit step the model IS the bank's own neighbouring
point.*  Before the repair the coefficients carried `1/(2 STEP_k)` and `1/STEP_k^2`, which is the
same function of PHYSICAL offset and a different function of `x4` — one positive rescaling per
parameter, which is why no cosine test could see it.

** WHAT MAKES THIS EXACT RATHER THAN APPROXIMATE. **  `g_k` and `h_k` are splined over the operator
grid `_SG` and `base` over the bank's own sum nodes, so the identity is exact only where `0.0` is a
node of BOTH.  It is (`_SG[0] == 0.0`; `0.0` is a banked sum), and this probe asserts it rather
than assuming it, because at a non-node sum the identity would be an interpolation and "lands on"
would be the wrong word.

** AND THE MISS IS IDENTIFIED, NOT ONLY MEASURED. **  Reporting that the pre-repair module missed
would only repeat `60`'s own account of it.  This probe rebuilds BOTH candidate series from the
bank files by hand -- the undivided one above and the divided one `b + (mp-mm)/(2 STEP) +
(mp-2b+mm)/(2 STEP^2)` -- and reports the loaded module's distance to EACH.  *So the form in force
is read off the NUMBERS, two-sidedly: whichever series the module reproduces to round-off is the
one it is running, and the other must be far away.*  The source text is read too, but only as a
cross-check on a conclusion the arithmetic already reached.

    python3 probe_identity.py <model3_dir> <bank_dir>        # -> one JSON object on stdout

The `model3` under test is selected by DIRECTORY, so the pre-repair module is read from a git
worktree at its own commit and imports its own `refit`/`distances`/`score_ttteee` beside it.  rc=0
on a clean read; rc=3 if the module cannot be imported or built, which the caller reports as NOT
EVALUABLE rather than inferring the answer.
"""
import json
import os
import sys

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[_v] = '1'                       # pinned BEFORE numpy is imported, never after

import numpy as np                                                          # noqa: E402

SIGNS = (('p', +1.0), ('m', -1.0))


def _rel(u, w):
    """relative distance of `u` from `w`: in l2, in the worst bin, and in absolute value"""
    u, w = np.asarray(u, float), np.asarray(w, float)
    e = u - w
    sc = np.maximum(np.abs(w), np.abs(w).max() * 1e-30)
    return (float(np.linalg.norm(e) / np.linalg.norm(w)), float(np.abs(e / sc).max()),
            float(np.abs(e).max()))


def read(model3_dir, bank_dir):
    """every (arm, direction, sign): the model at a unit step against the bank's own point"""
    sys.path.insert(0, model3_dir)
    os.environ['POL_DIR'] = bank_dir
    import model3 as M3

    assert os.path.abspath(os.path.dirname(M3.__file__)) == os.path.abspath(model3_dir), \
        'imported some other model3: %s' % M3.__file__
    assert os.path.abspath(M3.POL_DIR) == os.path.abspath(bank_dir), M3.POL_DIR

    sg = [float(v) for v in M3._SG]
    sums = [float(v) for v in M3.available_sums()]
    out = dict(model3=os.path.abspath(M3.__file__), bank=os.path.abspath(M3.POL_DIR),
               step={k: float(v) for k, v in M3.R.STEP.items()}, keys4=list(M3.KEYS4),
               sg0_is_zero=bool(sg and sg[0] == 0.0), zero_is_banked_sum=bool(0.0 in sums),
               rows=[])
    # the coefficient form actually in force, read off the module's own source rather than assumed
    src = open(M3.__file__, encoding='utf-8').read()
    out['divided_g'] = bool('(mp - mm) / (2 * R.STEP[k])' in src)
    out['undivided_g'] = bool('(mp - mm) / 2.0' in src)

    ops0 = M3.operators_at(0.0)
    for arm in sorted(M3.ARMS):
        M = M3.Model3(arm)
        for i, k in enumerate(M3.KEYS4):
            for tag, v in SIGNS:
                mp = np.asarray(M3._bin_through(ops0, *M3._load(arm, '%sp' % k)), float)[M.ok]
                mm = np.asarray(M3._bin_through(ops0, *M3._load(arm, '%sm' % k)), float)[M.ok]
                b = np.asarray(M3._bin_through(ops0, *M3._load(arm, M3._SUM_TAGS[0.00])),
                               float)[M.ok]
                target = mp if tag == 'p' else mm
                #: the two candidate series at this unit step, built HERE from the bank by hand
                step = float(M3.R.STEP[k])
                first, second = (mp - mm) / 2.0, (mp - 2.0 * b + mm)
                und = b + v * first + 0.5 * second
                div = b + v * first / step + 0.5 * second / step ** 2
                x4 = [0.0, 0.0, 0.0, 0.0]
                x4[i] = v
                got = np.asarray(M.binned(x4, 0.0), float)
                l2, mx, ab = _rel(got, target)
                out['rows'].append(dict(
                    arm=arm, key=k, sign=tag, nb=int(M.nb), step=step,
                    rel_l2=l2, rel_max=mx, abs_max=ab,
                    #: the identity itself, as pure algebra on the bank: `und` IS the banked point
                    identity_rel_l2=_rel(und, target)[0],
                    #: and the loaded module against each candidate series, so the form in force
                    #: is decided by the arithmetic and not by reading the source
                    vs_undivided_rel_l2=_rel(got, und)[0],
                    vs_divided_rel_l2=_rel(got, div)[0],
                    target_l2=float(np.linalg.norm(target))))
    return out


def main(argv):
    if len(argv) != 3:
        sys.stderr.write('usage: probe_identity.py <model3_dir> <bank_dir>\n')
        return 2
    try:
        out = read(argv[1], argv[2])
    except BaseException as exc:                 # SystemExit included: Model3 raises it on refusal
        json.dump(dict(blocked='%s: %s' % (type(exc).__name__, exc)), sys.stdout)
        sys.stdout.write('\n')
        return 3
    json.dump(out, sys.stdout, sort_keys=True)
    sys.stdout.write('\n')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
