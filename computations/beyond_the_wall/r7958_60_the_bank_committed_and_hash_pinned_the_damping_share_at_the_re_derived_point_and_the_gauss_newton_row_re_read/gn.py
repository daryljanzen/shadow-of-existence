"""r7958 (60) item ③ -- THE GAUSS-NEWTON ROW RE-READ AT THE RE-DERIVED POINT, AND THE SIGN.

With the ordering of the held columns now agreed between the codes (`r7956` ②), what remains is a
factor of about `3.5` in the limit and a sign difference on `Omega_m` in the Gauss-Newton row.
`r7957` ③ asks whether that sign survives the re-derived point, and if it does, for `r7948` ②'s
term-by-term reduced blocks again -- because the old ones were read on the mislabelled vector.

⌗ THE ROW IS BUILT EXACTLY AS `r7954`'s `Ⓖ` BUILT IT, so this is a re-read of one object at a new
  point and not a second construction: the four `x4` directions and `Sigma` by central difference
  through `Model3.binned`, `A = J F Jᵀ` on the model's own Fisher matrix, and the row taken from
  `inv(A)` normalised by its diagonal.
⌗ THE REDUCED BLOCKS ARE `r7948`'s OWN `blocks` and `reduced`, IMPORTED, not rewritten -- that
  module builds the Jacobian in PHYSICAL parameters and converts to `x4` by dividing by `STEP`, so
  before the repair it was handing `binned` step units where `binned` read physical ones.  That is
  exactly why `r7957` asks for them again.
"""
import glob
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R48 = glob.glob(os.path.join(BW, 'r7948_60_*'))[0]
R56 = glob.glob(os.path.join(BW, 'r7956_60_*'))[0]
OUT = os.path.join(HERE, 'gn.json')

#: the reference's row, quoted from the order and not re-derived
REF_ROW = {'H0': -0.66, 'OM': 0.56, 'WB': 0.21, 'NS': 0.29}
#: `r7954`'s row at the OLD point, quoted from its record
R7954_ROW = {'H0': -0.1220300386497652, 'OM': -0.4037884393495592,
             'WB': 0.5809875809744539, 'NS': 0.7635601338305108}
R7954_COND = 415.4873706055469
#: `r7948`'s `Omega_m` conditional at `CMB`, on the mislabelled vector
R7948_OM_CONDITIONAL_CMB = 0.013931373673297881

sys.path.insert(0, R48)
import terms as T                                                              # noqa: E402

SG, M3 = T.SG, T.SG.M3
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    fp = json.load(io.open(os.path.join(R56, 'fixedpoint.json'), encoding='utf-8'))
    X = [float(v) for v in fp['x_fixed_of_record']]
    AT = float(fp['fixed_node'])
    out = dict(revision='r7958', node=60, item=3, at=AT, x=X,
               reference_row=dict(REF_ROW), r7954_row=dict(R7954_ROW))

    print('\n  Ⓤ  THE REPAIR IS IN FORCE, READ OFF THE LIVE MODULE')
    print('  ' + '-' * 102)
    mod0 = M3.Model3('lcdm')
    ops = M3.operators_at(0.0)
    worst = 0.0
    for j, k in enumerate(M3.KEYS4):
        for sg, v in (('p', +1.0), ('m', -1.0)):
            bank = M3._bin_through(ops, *M3._load('lcdm', '%s%s' % (k, sg)))[mod0.ok]
            x4 = [0.0] * 4
            x4[j] = v
            m = np.asarray(mod0.binned(x4, 0.0), float)
            worst = max(worst, float(np.max(np.abs(m / bank - 1.0))))
    out['bank_reproduction_worst'] = worst
    g('Ⓤ⓵ `binned` lands ON the bank at `v = +-1` for all eight banked pairs, so the row below is '
      'read on the REPAIRED units', worst < 1e-10, 'worst %.3e' % worst)

    # ── the row, built as r7954 built it ────────────────────────────────────────────────────────
    print('\n  Ⓖ  THE ROW AT THE RE-DERIVED POINT, BESIDE THE REFERENCE`S AND `r7954`s')
    print('  ' + '-' * 102)
    mc = M3.Model3('lcdm')
    base = np.asarray(mc.binned(X[:4], AT), float)
    J = []
    for j in range(4):
        h = 1e-3
        hi, lo = list(X[:4]), list(X[:4])
        hi[j] += h
        lo[j] -= h
        J.append((np.asarray(mc.binned(hi, AT), float)
                  - np.asarray(mc.binned(lo, AT), float)) / (2 * h))
    hs = 1e-4
    J.append((np.asarray(mc.binned(X[:4], AT + hs), float)
              - np.asarray(mc.binned(X[:4], AT - hs), float)) / (2 * hs))
    Jm = np.vstack(J)
    A = Jm @ mc.F @ Jm.T
    Cv = np.linalg.inv(A)
    row = Cv[4] / np.sqrt(Cv[4, 4] * np.diag(Cv))
    names = list(M3.KEYS4) + ['Sigma']
    out['gn_row'] = {n: float(v) for n, v in zip(names, row)}
    out['gn_condition'] = float(np.linalg.cond(A))
    out['base_bins'] = int(base.size)
    print('    %-8s %14s %14s %14s' % ('', 'reference', 'r7954 (old pt)', 'this point'))
    for k in ('H0', 'OM', 'WB', 'NS'):
        print('    %-8s %14.4f %14.6f %14.6f'
              % (k, REF_ROW[k], R7954_ROW[k], out['gn_row'][k]))
    print('    condition %.6e against `r7954`s %.6e' % (out['gn_condition'], R7954_COND))

    g('Ⓖ⓵ THE SIGN SURVIVES: the instrument`s `Omega_m` entry is NEGATIVE at the re-derived point '
      'where the reference`s is `+0.56`, so the disagreement is not an artefact of the stale '
      'vector and does not dissolve with the repair',
      out['gn_row']['OM'] < 0.0 and REF_ROW['OM'] > 0.0,
      'instrument %+.6f against reference %+.2f' % (out['gn_row']['OM'], REF_ROW['OM']))
    g('Ⓖ⓶ and the row is readable rather than a ratio of noise: its condition number is below '
      '`1e4`, in the band `r7954` measured and not the old stack`s `~1e13`',
      out['gn_condition'] < 1e4,
      'condition %.6e against `r7954`s %.6e' % (out['gn_condition'], R7954_COND))
    agree = {k: (out['gn_row'][k] > 0) == (REF_ROW[k] > 0) for k in ('H0', 'OM', 'WB', 'NS')}
    out['sign_agreement'] = agree
    g('Ⓖ⓷ all four entries are reported beside the reference`s, and `n_s` agrees in sign while '
      '`Omega_m` does not',
      agree['NS'] is True and agree['OM'] is False,
      '; '.join('%s %s' % (k, 'agrees' if agree[k] else 'DIFFERS')
                for k in ('H0', 'OM', 'WB', 'NS')))

    # ── the reduced blocks, r7948's own machinery at the new point ──────────────────────────────
    print('\n  Ⓡ  THE TERM-BY-TERM REDUCED BLOCKS, RE-READ AT THE RE-DERIVED POINT')
    print('  ' + '-' * 102)
    mod = SG.make('calibrated')
    SG.attach_exact(mod)
    T.AT = AT
    bb = T.blocks(mod, X, [1.0, 1.0, 1.0, 1.0])
    out['physical_point'] = bb['phys']
    iS, iH, iO, iA = 0, 1, 2, len(bb['pnames']) - 1
    res = {}
    print('    %-22s %16s %16s %14s' % ('term set', 'only H0 free', 'only Om free',
                                        'conditional'))
    for label, keys in T.SETS:
        Ff = sum(bb['blocks'][k] for k in keys)
        rH = T.reduced(Ff, iS, iH, iA)
        rO = T.reduced(Ff, iS, iO, iA)
        res[label] = dict(H0=rH, OM=rO)
        print('    %-22s %16.9f %16.9f %14.9f'
              % (label, rH['sigma_Sigma'], rO['sigma_Sigma'], rO['conditional']))
    out['reduced'] = res
    cmb_cond = res['CMB']['OM']['conditional']
    out['OM_conditional_CMB'] = float(cmb_cond)
    out['OM_conditional_CMB_r7948'] = R7948_OM_CONDITIONAL_CMB
    out['OM_conditional_tightens'] = bool(cmb_cond < R7948_OM_CONDITIONAL_CMB)
    g('Ⓖ⓸ the reduced blocks are re-read at the new point for all three term sets, and the '
      '`Omega_m` conditional at `CMB` TIGHTENS against `r7948`s `0.013931373673297881`, which was '
      'read on the mislabelled vector',
      out['OM_conditional_tightens'],
      '%.9f against %.9f -- %s by a factor %.4f'
      % (cmb_cond, R7948_OM_CONDITIONAL_CMB,
         'tighter' if out['OM_conditional_tightens'] else 'LOOSER',
         R7948_OM_CONDITIONAL_CMB / cmb_cond if cmb_cond else float('nan')))

    out['gates_ran'], out['gates_failed'] = len(RAN), len(FAILS)
    out['seconds'] = round(time.time() - t0, 1)
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed   [%.1f s]' % (len(RAN), len(FAILS), time.time() - t0))
    for f in FAILS:
        print('    FAILED: %s' % f)
    print('  wrote gn.json')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
