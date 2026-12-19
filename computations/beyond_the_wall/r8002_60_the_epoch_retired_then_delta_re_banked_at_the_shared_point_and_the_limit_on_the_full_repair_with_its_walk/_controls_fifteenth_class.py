# -*- coding: utf-8 -*-
"""r8002+60 — THE EIGHT CONTROLS ON THE FIFTEENTH CLASS.

⛭ A class that passes the live tree is worth nothing on its own: what makes it a measurement is
that **nothing else passes**.  So each of eight perturbations of the live instrument is pushed
through the canonical reduction (`r7884_60_*/tighten_nuhier.reduces(..., 'exact')`, which is where
`60` declares the class and its one relocation) and must come back RED.

  ⒜ a landed constant changed OUTSIDE the relocated runs
  ⒝ a landed statement DELETED outside them
  ⒞ a constant changed INSIDE the recombination run
  ⒟ two landed statements EXCHANGED outside them — *and the exchange is checked to be visible:
     a statement the strip DROPS is no control at all, which is why the pair is named structurally*
  ⒠ the same run relocated to ANOTHER place
  ⒡ the epoch guard's branches SWAPPED, so unset would be the literal again
  ⒢ the epoch read's own DEFAULT moved
  ⒣ a statement ADDED inside the recombination run

    NODE=60 python3 _controls_fifteenth_class.py
"""
import ast
import glob
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
INSTRUMENT = os.path.join(BW, 'ACOUSTIC_two_arm.py')
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
sys.path.insert(0, R7884)
import tighten_nuhier as TN                                                    # noqa: E402

#: the leg the reduction lands on — the object name `tighten_nuhier`'s own gate run names
BLOB = 'e5319ce4968602ca6d8de89fdc871e8f9b0a645e'
SRC = open(INSTRUMENT, encoding='utf-8').read()
BLOB_SRC = subprocess.run(('git', 'cat-file', '-p', BLOB), cwd=ROOT,
                          capture_output=True, text=True, errors='replace').stdout


def reduces(src):
    """⌗ *through the canonical machinery, so a control cannot pass against a private copy of it*"""
    return TN.reduces(src, BLOB_SRC, 'exact')


def sub(old, new):
    assert SRC.count(old) == 1, 'control text %r occurs %d time(s)' % (old[:50], SRC.count(old))
    return SRC.replace(old, new)


def move_stmt(needle, delta):
    """lift the ONE top-level statement `needle` names and re-insert it `delta` statements later

    ⛔ *`needle` must single the statement out.  A control that lands on a statement the strip drops
    — a switch binding, a dropped function — changes the reduced tree not at all, and would read as
    a class that is too loose when it is the control that is empty.*
    """
    tree = ast.parse(SRC)
    idx = [i for i, s in enumerate(tree.body)
           if (needle(s) if callable(needle) else needle in ast.unparse(s))]
    assert len(idx) == 1, '%r matched %d top-level statements' % (needle, len(idx))
    tree.body.insert(idx[0] + delta, tree.body.pop(idx[0]))
    return ast.unparse(ast.fix_missing_locations(tree))


def _is_path_insert(s):
    return (isinstance(s, ast.Expr) and isinstance(s.value, ast.Call)
            and isinstance(s.value.func, ast.Attribute) and s.value.func.attr == 'insert'
            and "'storyboard_receipts'" in ast.unparse(s))


CONTROLS = [
    ('⒜ a landed constant changed OUTSIDE the runs',
     lambda: sub('TPGATE = 0.6', 'TPGATE = 0.61')),
    ('⒝ a landed statement DELETED outside the runs',
     lambda: sub('VISC = 16.0 / 45.0\n', '')),
    ('⒞ a constant changed INSIDE the recombination run',
     lambda: sub('z_hi=3000.0', 'z_hi=3001.0')),
    ('⒟ two landed statements EXCHANGED outside the runs',
     lambda: move_stmt('D_M = eta_0 - eta_rec', -1)),
    ('⒠ the recombination run relocated to ANOTHER place',
     lambda: move_stmt(_is_path_insert, 2)),
    ('⒡ the epoch guard`s branches SWAPPED, so unset is the literal again',
     lambda: sub("Z_REC = (Z_REC_LITERAL if _zrec_k in ('literal', 'coded')",
                 "Z_REC = (Z_REC_COMPUTED if _zrec_k in ('literal', 'coded')")),
    ('⒢ the epoch read`s own DEFAULT moved',
     lambda: sub("_zrec_env = os.environ.get('ZREC', '')",
                 "_zrec_env = os.environ.get('ZREC', 'literal')")),
    ('⒣ a statement ADDED inside the recombination run',
     lambda: sub('VISC = 16.0 / 45.0', '_ctl_added = 1.0\nVISC = 16.0 / 45.0')),
]


def main():
    print(__doc__)
    print('=' * 100)
    assert BLOB_SRC, 'the banked leg %s is not in this repository`s object store' % BLOB[:12]
    live = reduces(SRC)
    print('\n  the LIVE tree                                                      -> %s' % live)
    bad = 0 if live else 1
    for name, f in CONTROLS:
        try:
            v = reduces(f())
        except Exception as exc:                        # a control that will not even parse is one
            v = 'raised %s' % type(exc).__name__
        ok = (v is False)
        bad += 0 if ok else 1
        print('  %-6s %-60s -> %s' % ('RED' if ok else '⛔GREEN', name, v))
    print('\n' + '=' * 100)
    print('  %d of %d control(s) red, and the live tree %s'
          % (sum(1 for _ in CONTROLS) - (bad - (0 if live else 1)), len(CONTROLS),
             'PASSES' if live else '⛔ DOES NOT PASS'))
    print('=' * 100)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
