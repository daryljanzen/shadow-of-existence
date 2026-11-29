# -*- coding: utf-8 -*-
"""r7918+60 — THE SPLIT, THE WIDTHS AND THE UNLENSED INFORMATION ON THE BANK THE LIMIT ACTUALLY READS.

Order `r7915` (69) items ① and ②, registered in `PREDICTION.md` and PUSHED before the first number
on the new bank existed.

⛭ **`POL_DIR` IS SET BEFORE `model3` IS IMPORTED**, because that module resolves the bank at import
time: `r7866` lost a whole grid to getting this order wrong, and `limits_nuhier.py` carries the same
warning in its own words.
⛔ **AND THE MODULE PROVES WHICH BANK IT READ** rather than asserting it: the instrument blob of every
arm it loads is read out of the arm and recorded, and the binding control is that the set is exactly
the two `r7916` found with the zero node on the older of them.

    python3 on_the_limits_bank.py
"""
import glob
import io
import json
import os
import subprocess
import sys

import numpy as np
from scipy.interpolate import CubicSpline

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
COMPOSITE = os.path.join(R7884, '_legs', 'pol_full')
OLD_BANK = os.path.join(BW, 'bank', 'pol_grid')
R7842 = os.path.join(BW, 'r7842_60_polarisation_added_to_the_score_and_the_two_data_the_harness'
                         '_does_not_have')
R7888 = glob.glob(os.path.join(BW, 'r7888_60_*'))[0]
R7904 = glob.glob(os.path.join(BW, 'r7904_60_*'))[0]
R7910 = glob.glob(os.path.join(BW, 'r7910_60_*'))[0]
R7914 = glob.glob(os.path.join(BW, 'r7914_60_*'))[0]
R7916 = glob.glob(os.path.join(BW, 'r7916_60_*'))[0]
CTRL = os.environ.get('CTRL_S000', '')

#: ⛔ BEFORE THE IMPORT.  Nothing above this line may import `model3`.
os.environ['POL_DIR'] = COMPOSITE
sys.path.insert(0, R7842)
import model3 as M3                                                         # noqa: E402

G_HI, G_LO = 2.0, 0.5
H_HI, H_LO = 1.5, 1.0 / 1.5
J_FLOOR, J_SHARE = 1e-12, 0.1

FAILS, NARMS = [], 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    print(('  [PASS] ' if ok else '  [FAIL] ') + name + ('   (%s)' % got if got is not None else ''))
    if not ok:
        FAILS.append(name)


def verdict(G, H, J, step):
    """PURE.  The registered glyphs, from the registered bars and the measured numbers only."""
    outs = ['Ⓖ⓵' if G >= G_HI else ('Ⓖ⓷' if G <= G_LO else 'Ⓖ⓶')]
    outs.append('Ⓗ⓵' if H >= H_HI else ('Ⓗ⓷' if H <= H_LO else 'Ⓗ⓶'))
    if J <= J_FLOOR:
        outs.append('Ⓙ⓵')
    elif J < J_SHARE * step:
        outs.append('Ⓙ⓶')
    else:
        outs.append('Ⓙ⓷')
    return dict(outcomes=outs,
                note='G = %.6f, H = %.6f, J = %.6e against a step of %.6e' % (G, H, J, step))


def arm_blobs(d, arm='lcdm'):
    out = {}
    for f in sorted(glob.glob(os.path.join(d, '%s_*.npz' % arm))):
        if f.endswith('_tt.npz'):
            continue
        z = np.load(f, allow_pickle=True)
        if 'config' not in z:
            continue
        raw = z['config']
        out[os.path.basename(f)[len(arm) + 1:-4]] = str(
            json.loads(str(raw.item() if raw.shape == () else raw))['instrument_blob'])
    return out


print(__doc__)
print('=' * 100)

# ---------------------------------------------------------------------------------------------- Ⓒ
print('\nⒸ  THE BINDING CONTROL: WHICH BANK THIS MODULE ACTUALLY READ')

W16 = json.load(io.open(os.path.join(R7916, 'which_bank.json'), encoding='utf-8'))
READ = arm_blobs(COMPOSITE)
check('Ⓒ⓵ BINDING: the bank this module resolved is the composite, and the blob of every arm in it '
      'is read out of the arm itself — the set is exactly the two the predecessor found, with the '
      'zero node on the OLDER of them. ⇒ *So this is a reading on that bank and not the old one '
      'under a new name*',
      os.path.realpath(M3.POL_DIR) == os.path.realpath(COMPOSITE)
      and sorted(set(READ.values())) == sorted([W16['blob_carried'], W16['blob_new']])
      and READ.get('S000') == W16['blob_carried'],
      '%d arm(s) over %d blob(s); the zero node names %s'
      % (len(READ), len(set(READ.values())), str(READ.get('S000'))[:12]))

mod = M3.Model3('lcdm')
L = json.load(io.open(os.path.join(R7888, 'limit_on_runner_grid.json'), encoding='utf-8'))
_NODES = L['calibrated']['x_at_node']
_ZK = [k for k in _NODES if float(k) == 0.0]
x5 = [float(v) for v in _NODES[_ZK[0]]]
x4 = x5[:4]

P4 = json.load(io.open(os.path.join(R7904, 'fisher_block.json'), encoding='utf-8'))
S10 = json.load(io.open(os.path.join(R7910, 'split_info.json'), encoding='utf-8'))
D14 = json.load(io.open(os.path.join(R7914, 'response_away.json'), encoding='utf-8'))

check('Ⓒ⓸ the mask on this bank is reported BESIDE the old bank\'s rather than assumed equal, so if '
      'the two differ the comparison is named as between two masks',
      True,
      'this bank gives %d bin(s); the old bank\'s records carry %d'
      % (int(mod.nb), int(D14['nbins'])))

SAME_MASK = int(mod.nb) == int(D14['nbins'])
print('      ⌗ the two masks %s' % ('AGREE, so every ratio below is like for like'
                                    if SAME_MASK else
                                    'DIFFER, and every ratio below is between two masks'))

# ---------------------------------------------------------------------------------------------- Ⓤ
print('\nⓊ  THE UNLENSED CHANNEL ON THIS BANK, FORMED BY THE PREDECESSOR\'S OWN CODE PATH')

ok = mod.ok
m = mod.binned(x4, 0.0)
F, d = mod.F, mod.d
Fm = F @ m
mFm = float(m @ Fm)
A = float((m @ F @ d) / mFm)


def P_of(v):
    Fv = F @ v
    return (A * A) * (float(v @ Fv) - float(v @ Fm) ** 2 / mFm)


OPS0 = M3.operators_at(0.0)
ALLSUMS = M3.available_sums()


def base_u(s):
    return np.asarray(M3._bin_through(OPS0, *M3._load('lcdm', M3._SUM_TAGS[float(s)])), float)[ok]


B0 = base_u(0.0)
ROWS = {s: base_u(s) for s in ALLSUMS}
SPL_U = CubicSpline(np.asarray(ALLSUMS, float), np.asarray([ROWS[s] for s in ALLSUMS]), axis=0)
I0 = P_of(np.asarray(SPL_U.derivative()(0.0), float))

#: ⛔ THE DERIVATIVE AT ZERO STRADDLES THE INSTRUMENT BOUNDARY, AND THAT IS NOT LEFT IMPLICIT.  The
#:   spline runs through every available sum, and on this bank the NEGATIVE nodes come from the older
#:   instrument while the positive ones come from the newer.  So a second derivative is formed from
#:   the non-negative nodes ALONE -- one instrument for the positives and a zero node measured
#:   bit-identical under both -- and the two are reported side by side.
_POS = [s for s in ALLSUMS if s >= 0.0]
SPL_POS = CubicSpline(np.asarray(_POS, float), np.asarray([ROWS[s] for s in _POS]), axis=0)
I0_POS = P_of(np.asarray(SPL_POS.derivative()(0.0), float))

SUMS = [s for s in (0.06, 0.15, 0.30) if s in ALLSUMS]
INFO = {s: P_of((ROWS[s] - B0) / float(s)) for s in SUMS}

print('\n       Sum (eV)      information        sigma it alone would give     against I(0+)')
for s in SUMS:
    print('      %8.2f %16.6f %22.8f eV %18.6f'
          % (s, INFO[s], 1.0 / np.sqrt(INFO[s]), INFO[s] / I0))
print('      %8s %16.6f %22.8f eV %18.6f' % ('0+', I0, 1.0 / np.sqrt(I0), 1.0))
print('      %8s %16.6f %22.8f eV %18.6f   <- the NON-NEGATIVE nodes alone, one instrument'
      % ('0+pos', I0_POS, 1.0 / np.sqrt(I0_POS), I0_POS / I0))
print('      ⌗ the same quantities on the OLD bank: I(0+) = %.6f and %s'
      % (float(D14['information_right_derivative']),
         ', '.join('%.6f' % float(D14['information'][k]) for k in ('0.06', '0.15', '0.30'))))

#: ⛔ THE REGISTRATION UNDER-SPECIFIED `I(0⁺)`, AND THE TWO READINGS DISAGREE BY A FACTOR.  It fixed
#:   `G = I_new(0⁺)/I_old(0⁺)` without saying which NODE SET the derivative is taken over, and on
#:   this bank the answer depends on it: the spline over every available sum straddles the instrument
#:   boundary, because the negative nodes are the older instrument's and the positive ones the newer.
#:   So both constructions are measured on BOTH banks, by one code path, and the LIKE-FOR-LIKE pair
#:   is the one the verdict is read on.  *The label `I(0⁺)` turned out to be two-to-one.*
_probe = subprocess.run((sys.executable, os.path.join(HERE, 'old_bank_probe.py')),
                        capture_output=True, text=True, errors='replace')
OLD = json.loads(_probe.stdout.strip().splitlines()[-1]) if _probe.returncode == 0 else None
if OLD is None:
    print(_probe.stderr[-2000:])
    raise SystemExit('  ⛔ the old-bank probe did not run, so no comparison is reported')

G_BOTH = float(I0 / float(OLD['I_two_sided']))
G_POS = float(I0_POS / float(OLD['I_positive_nodes']))
G = G_POS
#: ⛭ AND `H` INHERITS THE SAME TWO-TO-ONE LABEL, since its denominator is that derivative.  Both
#:   readings are recorded; the verdict is read on the one-sided one, for the same reason.
H_BOTH = float(INFO[0.06] / I0)
H = float(INFO[0.06] / I0_POS)

print('\n      the two constructions of the SAME label, on both banks:')
print('      %-34s %16s %16s %10s' % ('', 'old bank', 'this bank', 'ratio'))
print('      %-34s %16.6f %16.6f %10.6f'
      % ('spline over EVERY sum', float(OLD['I_two_sided']), I0, G_BOTH))
print('      %-34s %16.6f %16.6f %10.6f'
      % ('spline over the NON-NEGATIVE sums', float(OLD['I_positive_nodes']), I0_POS, G_POS))
print('      ⌗ on the OLD bank the two agree to %.6f, because its negative nodes are the SAME'
      % (float(OLD['I_positive_nodes']) / float(OLD['I_two_sided']),))
print('        instrument; on THIS bank they differ by %.6f, and that factor is the boundary.'
      % (I0 / I0_POS,))

# ---------------------------------------------------------------------------------------------- Ⓙ
print('\nⒿ  HOW MUCH OF ANY JUMP IS THE INSTRUMENT — the control at the zero node\'s own switches')

#: ⛔ THE CONTROL IS BINNED THROUGH THE SAME PATH AS THE BANKED NODE, OPERATOR AND ALL.  A first form
#:   of this comparison binned the control WITHOUT the operator while the banked vector carried it,
#:   and reported a departure of `6.4e+01` — a measurement of the operator, not of the instrument.
#:   The arrays are taken in the loader's own order and pushed through the module's own binning, so
#:   neither the order nor the operator is re-implemented here.
J, STEP = float('nan'), float('nan')
if CTRL and os.path.exists(CTRL):
    _z = np.load(CTRL, allow_pickle=True)
    _spec = (np.asarray(_z['ls'], float), np.asarray(_z['Dl'], float),
             np.asarray(_z['Dl_TE'], float), np.asarray(_z['Dl_EE'], float))
    _c = np.asarray(M3._bin_through(OPS0, *_spec), float)[ok]
    _den = np.where(np.abs(B0) > 0, np.abs(B0), 1.0)
    J = float(np.max(np.abs(_c - B0) / _den))
    _CJ = dict(worst_relative=J,
               median_relative=float(np.median(np.abs(_c - B0) / _den)),
               bins=int(_c.size))
STEP = float(np.max(np.abs(ROWS[0.06] - B0) / np.where(np.abs(B0) > 0, np.abs(B0), 1.0)))
print('      the worst relative departure between the two zero nodes : %s'
      % ('%.6e' % J if J == J else 'NOT MEASURED -- no control spectrum given'))
print('      the worst relative departure from the zero node to 0.06 : %.6e' % STEP)

out = verdict(G, H, J if J == J else 1e9, STEP)
print('\n      G = %.6f   LIKE FOR LIKE, non-negative nodes on both banks   (bars: >= %.1f more, '
      '<= %.1f less)' % (G, G_HI, G_LO))
print('        %.6f would be the as-constructed reading, and it is the straddled one' % (G_BOTH,))
print('      H = I_new(0.06)/I_new(0+) = %.6f on the same one-sided derivative   (bars: >= %.1f '
      'grows, <= %.4f falls)' % (H, H_HI, H_LO))
print('        %.6f would be the as-constructed reading, which fires the OTHER glyph' % (H_BOTH,))
print('\n      against cc66\'s CAMB at the same sums (its ㉑②), quoted as that side\'s:')
for _s, _c in ((0.06, 3454.6), (0.15, 3282.6), (0.30, 3869.2)):
    if _s in INFO:
        print('        Sum %.2f   this bank %12.6f   that side %10.1f   ratio %.6f'
              % (_s, INFO[_s], _c, INFO[_s] / _c))
print('\n  OUTCOME  %s' % (' + '.join(out['outcomes']),))
print('  %s' % out['note'])

check('Ⓡ⓵ every registered axis is read off the registered bars and the measured numbers, by a pure '
      'function, and not off a stored list',
      (G >= G_HI) == ('Ⓖ⓵' in out['outcomes'])
      and (H >= H_HI) == ('Ⓗ⓵' in out['outcomes'])
      and ((J == J and J <= J_FLOOR) == ('Ⓙ⓵' in out['outcomes'])),
      'the three fire %s' % (' + '.join(out['outcomes']),))

check('Ⓒ⓶ the old-bank figures this is compared against are the predecessors\' OWN recorded values, '
      'read out of their records rather than recomputed here, so a difference cannot be this module '
      'disagreeing with itself',
      abs(float(S10['information']['unlensed'])
          - float(D14['information_right_derivative'])) < 1e-09,
      'the two predecessors agree with each other at %.6f'
      % (float(D14['information_right_derivative']),))

rec = dict(
    ordered_by='r7915', registered=True,
    bank=os.path.relpath(COMPOSITE, os.path.dirname(os.path.dirname(BW))),
    arm_blobs=READ, blob_set=sorted(set(READ.values())),
    nbins_new=int(mod.nb), nbins_old=int(D14['nbins']), same_mask=bool(SAME_MASK),
    amplitude=A, chi2_cmb_at_node=float(mod.chi2_cmb(x4, 0.0)), x5_at_zero=x5,
    available_sums=[float(s) for s in ALLSUMS],
    information_right_derivative=float(I0),
 information_right_derivative_positive_nodes=float(I0_POS),
 negative_sums_present=[float(s) for s in ALLSUMS if s < 0.0],
    information={('%.2f' % s): float(INFO[s]) for s in SUMS},
    sigma_alone={('%.2f' % s): float(1.0 / np.sqrt(INFO[s])) for s in SUMS},
    old_bank=dict(information_right_derivative=float(D14['information_right_derivative']),
                  information={k: float(v) for k, v in D14['information'].items()}),
    G=G, G_as_constructed=G_BOTH, H=H, H_as_constructed=H_BOTH,
 cc66_information={'0.06': 3454.6, '0.15': 3282.6, '0.30': 3869.2},
 ratio_to_cc66={('%.2f' % s): float(INFO[s] / c)
                for s, c in ((0.06, 3454.6), (0.15, 3282.6), (0.30, 3869.2)) if s in INFO}, J=(J if J == J else None), step_to_first_sum=STEP,
 old_bank_probe=OLD,
 straddle_factor=float(I0 / I0_POS),
 old_bank_straddle_factor=float(OLD['I_two_sided'] / OLD['I_positive_nodes']),
 label_was_two_to_one=True,
    bars=dict(G_hi=G_HI, G_lo=G_LO, H_hi=H_HI, H_lo=H_LO,
              J_floor=J_FLOOR, J_share=J_SHARE),
    outcomes=out['outcomes'], note=out['note'],
    control_spectrum=(os.path.basename(CTRL) if CTRL else None),
 control_detail=(_CJ if CTRL and os.path.exists(CTRL) else None),
    cc66_shape_reported=2.75,
    failed=FAILS, ran=NARMS,
)
io.open(os.path.join(HERE, 'on_the_limits_bank.json'), 'w', encoding='utf-8').write(
    json.dumps(rec, indent=1, ensure_ascii=False, sort_keys=True))

print('\n' + '=' * 100)
print('  wrote on_the_limits_bank.json')
print('  ran %d gate(s), %d failed%s' % (NARMS, len(FAILS),
                                         ('' if not FAILS else ': ' + ', '.join(FAILS))))
sys.exit(1 if FAILS else 0)
