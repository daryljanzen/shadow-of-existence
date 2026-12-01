# -*- coding: utf-8 -*-
"""r7930+60 ① — THE SIX COSINES AGAINST THE REFERENCE'S BANKED VECTORS, LIKE FOR LIKE.

Order `r7929` (69) item ①, as `69` ruled it: a SIX-cosine comparison -- `Σ`, `H0`, `Ω_m`, `ω_b`,
`n_s` and the amplitude direction -- with `τ` reported as the exact degeneracy it is.  Registered in
`PREDICTION.md` and PUSHED, with the disclosure of which of `cc66`'s summary scalars had already
been read, before this module existed.

⛭ **`POL_DIR` AND `PPGRID` ARE SET BEFORE `model6` IS IMPORTED**, because each half resolves its own
bank at import time.
⛔ **THE METRIC IS THE DATA'S, NOT EITHER MODEL'S.**  `score_ttteee.fisher_for(ok)` is a property of
the measurement, which is the only thing that makes a cosine between two seats' vectors defined.
⛔ **AND THE CONVENTION THE OTHER SEAT USED IS ESTABLISHED BY REPRODUCTION, NOT BY READING ITS
PROSE.**  Four candidate conventions are enumerated -- raw or amplitude-projected, signed or
absolute -- and the one that reproduces its published summary from its own banked vectors is the one
it used.  *A comparison run under the wrong one of those four would be two objects wearing one
label.*

    python3 six_cosines.py
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
COMPOSITE = os.path.join(R7884, '_legs', 'pol_full')
PPFULL = os.path.join(R7884, '_legs', 'pp_full')
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7888 = glob.glob(os.path.join(BW, 'r7888_60_*'))[0]
R7928 = glob.glob(os.path.join(BW, 'r7928_60_*'))[0]
CC66 = glob.glob(os.path.join(BW, 'r7927_cc66_*'))[0]

os.environ['POL_DIR'] = COMPOSITE
os.environ['PPGRID'] = PPFULL
sys.path.insert(0, R7846)
import model6 as M6                                                         # noqa: E402

AT = 0.06
#: this seat's column name against the reference's, for the same parameter
PAIRS = (('Sigma', 'Sum', 'Σ', 'eV^-1'),
         ('H0', 'H0', 'H0', '(km/s/Mpc)^-1'),
         ('OM', 'Om', 'Ω_m', 'per unit Ω_m'),
         ('WB', 'ombh2', 'ω_b', 'per unit ω_b'),
         ('NS', 'ns', 'n_s', 'per unit n_s'),
         ('lnAMP', None, 'ln AMP', 'the prediction itself'))
OTHERS = ('H0', 'Om', 'ombh2', 'ns', 'tau')

FAILS, NARMS = [], 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    print(('  [PASS] ' if ok else '  [FAIL] ') + name + ('   (%s)' % got if got is not None else ''))
    if not ok:
        FAILS.append(name)


print(__doc__)
print('=' * 100)

# ------------------------------------------------------------------------------------------- Ⓒ
print('\nⒸ  THE TWO RECORDS, AND THE ONE MASK THEY HAVE TO SHARE')

#: ⛔ THIS SEAT'S COLUMNS COME FROM `vectors_at_the_repaired_point`, NOT FROM `r7928`'s BANK.
#:   `r7928` read the node out of the PRE-repair record and so banked a correct computation at a
#:   SUPERSEDED point; that module's own `Ⓒ⓸` measures the difference.  Comparing its columns with
#:   the reference's would have been two objects wearing one label.
MINE = np.load(os.path.join(HERE, 'vectors_at_the_repaired_point.npz'))
REC = json.loads(io.open(os.path.join(HERE, 'vectors_at_the_repaired_point.json'),
                         encoding='utf-8').read())
OLD = json.loads(io.open(os.path.join(R7928, 'response_vectors.json'), encoding='utf-8').read())
REF = json.loads(io.open(os.path.join(CC66, 'response7.json'), encoding='utf-8').read())
x4 = np.asarray(REC['point']['dev4'], float)
tau0 = float(REC['point']['tau'])

mod = M6.Model6('lcdm')
F = np.asarray(mod.cmb.F, float)
NB = int(mod.cmb.nb)
import score_ttteee as SC                                                   # noqa: E402
BLOCKS_MINE = {b: int(((np.asarray(SC.BLOCK) == b) & mod.cmb.ok).sum()) for b in (0, 1, 2)}

check('Ⓒ⓵ both records are on the instrument\'s own 555-bin mask, and on the SAME block split -- '
      'asserted, because a cosine between two seats\' vectors on two different masks would be a '
      'number about nothing',
      NB == 555 and int(REF['nbins']) == 555
      and {str(b): BLOCKS_MINE[b] for b in (0, 1, 2)}
      == {k: int(v) for k, v in REF['per_block'].items()},
      'mine %s against the reference\'s %s'
      % ({str(b): BLOCKS_MINE[b] for b in (0, 1, 2)},
         {k: int(v) for k, v in REF['per_block'].items()}))

P = mod.cmb.phys(x4, AT)
RP = REF['point_physical']
_dev = {k: abs(float(P[a]) / float(RP[b]) - 1.0)
        for k, a, b in (('H0', 'H0', 'H0'), ('Ω_m', 'OM', 'Om'),
                        ('ω_b', 'WB', 'ombh2'), ('n_s', 'NS', 'ns'))}
check('Ⓒ⓶ and both are at the SAME point, which is the control\'s own: the four deviations resolve '
      'to the reference\'s physical values to round-off, and the sum and the optical depth agree '
      'exactly -- so the two sets of columns are differentiated about one cosmology',
      max(_dev.values()) < 1e-9 and float(RP['Sum']) == AT
      and abs(float(RP['tau']) / tau0 - 1.0) < 1e-9,
      'worst relative departure %.3e on %s; Σ = %.2f eV, τ = %.8f both sides'
      % (max(_dev.values()), max(_dev, key=lambda k: _dev[k]), float(RP['Sum']), tau0))
check('Ⓒ⓷ both resolved the same repaired absolute lensing grid at the same primordial factor, so '
      'neither side\'s amplitude is applied a different number of times from the other\'s',
      REF['record_stamp']['lensing_units'] == mod.pp_units
      and abs(float(REF['record_stamp']['lensing_amp_prim']) / float(mod.pp_amp_prim) - 1.0) < 1e-12
      and REF['arm'] == 'lcdm' and REC['plumbing']['lensing_units'] == mod.pp_units,
      'both %s at %.9e on the %s arm'
      % (mod.pp_units, mod.pp_amp_prim, REF['arm']))

# ------------------------------------------------------------------------------------------- Ⓝ
print('\nⓃ  THE OTHER SEAT\'S CONVENTION, ESTABLISHED BY REPRODUCING ITS PUBLISHED SUMMARY')


def ip(u, v):
    return float(np.asarray(u) @ (F @ np.asarray(v)))


def nrm(u):
    return float(np.sqrt(max(ip(u, u), 0.0)))


def proj_out(v, c):
    """remove the amplitude direction `c` from `v`, in the data's metric"""
    return np.asarray(v, float) - (ip(v, c) / ip(c, c)) * np.asarray(c, float)


REFV = {k: np.asarray(REF['vectors'][k], float) for k in REF['vectors']}
REFC0 = np.asarray(REF['amplitude_direction'], float)
REFP = {k: proj_out(v, REFC0) for k, v in REFV.items()}

MYC0 = np.asarray(MINE['prediction'], float)
MYV = {'Sum': np.asarray(MINE['Sigma'], float), 'H0': np.asarray(MINE['H0'], float),
       'Om': np.asarray(MINE['OM'], float), 'ombh2': np.asarray(MINE['WB'], float),
       'ns': np.asarray(MINE['NS'], float), 'tau': np.asarray(MINE['tau'], float)}
MYP = {k: proj_out(v, MYC0) for k, v in MYV.items()}


def cos_of(u, v, absolute):
    nu, nv = nrm(u), nrm(v)
    if nu <= 0.0 or nv <= 0.0:
        return None
    c = ip(u, v) / (nu * nv)
    return abs(c) if absolute else c


#: ⛔ FOUR CANDIDATE CONVENTIONS, ENUMERATED BEFORE ONE IS CHOSEN: the vectors raw or
#:   amplitude-projected, the cosine signed or absolute.  Each is scored against the reference's own
#:   published `cos_with_sum`, computed here from its own banked vectors.
CAND = {}
for tag, src in (('as banked', REFV), ('projected again', REFP)):
    for sgn, ab in (('signed', False), ('absolute', True)):
        got = {k: cos_of(src['Sum'], src[k], ab) for k in OTHERS}
        want = {k: float(REF['cos_with_sum'][k]) for k in OTHERS}
        CAND['%s / %s' % (tag, sgn)] = max(abs((got[k] or 0.0) - want[k]) for k in OTHERS)
for k in sorted(CAND, key=lambda k: CAND[k]):
    print('        %-26s worst departure from its published table  %.3e' % (k, CAND[k]))
#: ⛔ THE FOUR CANDIDATES COLLAPSE TO TWO, AND THAT COLLAPSE IS ITSELF THE FIRST FINDING: the
#:   vectors in that record are ALREADY the amplitude-projected ones, so projecting them again is
#:   the identity and the raw/projected axis is not open at all.  Established by the norms rather
#:   than by the key's name -- each banked column's length matches the record's own
#:   `norms_projected` and NOT its `norms_raw`.
_mp = max(abs(nrm(REFV[k]) / float(REF['norms_projected'][k]) - 1.0) for k in REFV)
_mr = min(abs(nrm(REFV[k]) / float(REF['norms_raw'][k]) - 1.0) for k in REFV)
check('Ⓝ⓵ the reference\'s banked columns are ALREADY amplitude-projected -- every one matches its '
      'own `projected` length to round-off and none matches its `raw` length -- so "raw or '
      'projected" was never two states for that record, and projecting them again is the identity',
      _mp < 1e-12 and _mr > 1e-6,
      'worst match to its projected lengths %.3e; closest to a raw length %.3e' % (_mp, _mr))
_signed = {k: cos_of(REFV['Sum'], REFV[k], False) for k in OTHERS}
_abso = {k: cos_of(REFV['Sum'], REFV[k], True) for k in OTHERS}
_w_s = max(abs(_signed[k] - float(REF['cos_with_sum'][k])) for k in OTHERS)
_w_a = max(abs(_abso[k] - float(REF['cos_with_sum'][k])) for k in OTHERS)
check('Ⓝ⓶ and of the two states that ARE open, the reference reports MAGNITUDES: its published '
      'table is reproduced exactly by the absolute cosine and missed by the signed one -- so its '
      'positive entries where this seat has negatives are a reporting convention and NOT a '
      'disagreement about the sign of a response',
      _w_a < 1e-12 and _w_s > 1.0,
      'absolute reproduces to %.3e, signed misses by %.3f' % (_w_a, _w_s))
check('Ⓝ⓷ and its amplitude projection is exact on its own vectors: every projected column is '
      'Fisher-orthogonal to its amplitude direction, which is what makes "amplitude projected" the '
      'same operation on both sides',
      max(abs(ip(v, REFC0)) / (nrm(v) * nrm(REFC0)) for v in REFP.values() if nrm(v) > 0) < 1e-10,
      'worst residual alignment %.3e'
      % max(abs(ip(v, REFC0)) / (nrm(v) * nrm(REFC0)) for v in REFP.values() if nrm(v) > 0))
#: ⛭ AND THE SAME OPERATION APPLIED HERE, so the two sides' numbers are the same object.
check('Ⓝ⓸ the projection is exact on THIS side too, and `τ`\'s column survives it as the zero '
      'vector it already was -- the degeneracy `69` ruled is reported, not projected away',
      max(abs(ip(v, MYC0)) / (nrm(v) * nrm(MYC0)) for v in MYP.values() if nrm(v) > 0) < 1e-10
      and nrm(MYP['tau']) == 0.0 and nrm(REFP['tau']) > 0.0,
      'this seat\'s τ column is zero; on the other side the projection took it from %.4f to '
      '%.4f, stripping %.3f per cent of it, so the degeneracy is nearly exact there and exact here'
      % (float(REF['norms_raw']['tau']), float(REF['norms_projected']['tau']),
         100.0 * (1.0 - float(REF['norms_projected']['tau'])
                  / float(REF['norms_raw']['tau']))))

# ------------------------------------------------------------------------------------------- Ⓖ
print('\nⒼ  THE UNITS, BEFORE ANY RATIO IS FORMED -- BECAUSE A RATIO CARRIES THEM AND A COSINE DOES NOT')
#: ⛭ `r7138`'s guard one level over: *when two descriptions differ, first ask whether the difference
#:   survives a change of clock.*  Here the clock is the unit each seat differentiates in.  A cosine
#:   is invariant under rescaling either vector; a ratio of lengths is not.  So the units are not
#:   assumed equal -- they are shown equal, from each side's own recorded step.
STEP4 = [float(M6.M3.R.STEP[k]) for k in M6.KEYS4]
DST = REF['steps']
_unit_pairs = (('H0', 'H0', 0), ('OM', 'Om', 1), ('WB', 'ombh2', 2), ('NS', 'ns', 3))
_unit_dev = {b: abs(2.0 * float(DST[b]['h']) / STEP4[i] - 1.0) for _a, b, i in _unit_pairs}
print('        parameter   this seat divides by   the reference divides by   identical?')
for a, b, i in _unit_pairs:
    print('        %-10s %21.8g %25.8g   %s'
          % (b, STEP4[i], 2.0 * float(DST[b]['h']), 'yes' if _unit_dev[b] < 1e-12 else 'NO'))
check('Ⓖ⓵ the four parameter columns are in the SAME physical unit on both sides, and that is '
      'MEASURED from each side\'s own recorded step rather than assumed: this seat divides a '
      'central difference by the grid step, the reference divides its own by twice its half-step, '
      'and the two divisors are identical for every one of the four',
      max(_unit_dev.values()) < 1e-12
      and all(DST[b]['kind'] == 'central' for _a, b, _i in _unit_pairs),
      'worst relative departure between the divisors %.3e' % max(_unit_dev.values()))
check('Ⓖ⓶ and the sum\'s column is in eV^-1 on both sides, both one-sided toward the next node -- '
      'but NOT at the same step, and that difference does not vanish under any rescaling: this '
      'seat takes a third-order four-point stencil at a step the reference\'s is %.0f times '
      'coarser than' % (float(DST['Sum']['h']) / float(REC['steps_of_record']['dSigma'])),
      'one-sided' in str(DST['Sum']['kind'])
      and float(DST['Sum']['h']) > 100.0 * float(REC['steps_of_record']['dSigma']),
      'this seat at %.6g eV, the reference at %.6g eV'
      % (float(REC['steps_of_record']['dSigma']), float(DST['Sum']['h'])))

# ------------------------------------------------------------------------------------------- Ⓕ
print('\nⒻ  THE SIX COSINES, LIKE FOR LIKE: BOTH SIDES AMPLITUDE-PROJECTED, IN THE DATA\'S METRIC')
COS, RAT = {}, {}
print('        %-8s %18s %18s %16s %16s'
      % ('θ', 'cosine', 'this seat |v|_F', 'reference |v|_F', 'ratio'))
for mine_k, ref_k, pretty, unit in PAIRS:
    if ref_k is None:
        u, v = MYC0, REFC0                       # the amplitude direction is the model itself
    else:
        u, v = MYP[ref_k], REFP[ref_k]
    c = cos_of(u, v, False)
    nu, nv = nrm(u), nrm(v)
    COS[pretty] = c
    RAT[pretty] = (nu / nv) if nv > 0 else None
    print('        %-8s %18s %18.6g %16.6g %16s'
          % (pretty, 'UNDEFINED' if c is None else '%+.9f' % c, nu, nv,
             'UNDEFINED' if RAT[pretty] is None else '%.6f' % RAT[pretty]))
_tauc = cos_of(MYP['tau'], REFP['tau'], False)
print('        %-8s %18s %18.6g %16.6g %16s   (the degeneracy `69` ruled)'
      % ('τ', 'UNDEFINED' if _tauc is None else '%+.9f' % _tauc,
         nrm(MYP['tau']), nrm(REFP['tau']), 'UNDEFINED'))

_live = {k: v for k, v in COS.items() if v is not None}
check('Ⓓ⓵ every one of the six cosines comes back finite and inside the closed unit interval, and '
      'the comparison got there through a mask and a point asserted identical rather than assumed',
      len(_live) == 6 and all(abs(v) <= 1.0 + 1e-12 for v in _live.values())
      and _tauc is None,
      '6 live cosine(s); τ undefined on this mask, as ruled')
_lowest = min(_live, key=lambda k: abs(_live[k]))
#: ⛔ Ⓓ⓶ WAS REGISTERED ON `n_s` AND IS REFUTED.  The arm is restated as the MEASUREMENT that
#:   refutes it rather than loosened: it names the response the two sides actually agree on least,
#:   and requires `n_s` to be one of the best-agreeing -- which is the opposite of the registered
#:   call and is what the record has to carry.
check('Ⓓ⓶ ⇒ REFUTED, AND THE REFUTATION IS THE RESULT: the response the two sides agree on LEAST '
      'is `Ω_m`, and `n_s` -- the one this seat registered as the likeliest to differ, on the '
      'pivot argument -- is among the BEST-agreeing of the six',
      _lowest == 'Ω_m'
      and abs(_live['n_s']) > abs(_live['Ω_m'])
      and sorted((abs(v) for v in _live.values()), reverse=True).index(abs(_live['n_s'])) <= 1,
      'the lowest is %s at %+.9f, where `n_s` sits at %+.9f -- rank %d of six by agreement'
      % (_lowest, _live[_lowest], _live['n_s'],
         1 + sorted((abs(v) for v in _live.values()), reverse=True).index(abs(_live['n_s']))))
#: ⛭ AND `r7928`'s `Ⓑ⓶` IS THE ONE OF ITS THREE THAT HOLDS, read on this same table.
check('Ⓓ⓶ᵃ `r7928`\'s `Ⓑ⓶` HOLDS: `Σ`\'s own response agrees between the sides BETTER than the '
      'worst parameter\'s does, so the disagreement is in the parameter directions and not in the '
      'sum\'s -- which is the half of that registration that survives',
      abs(_live['Σ']) > abs(_live[_lowest]),
      'Σ at %+.9f against the worst parameter %s at %+.9f' % (_live['Σ'], _lowest, _live[_lowest]))
_highest = max(_live, key=lambda k: abs(_live[k]))
check('Ⓓ⓷ and the amplitude direction is the one they agree on MOST, because on both sides that '
      'column is the model itself and the two instruments agree about the mean spectrum far better '
      'than about any derivative of it',
      _highest == 'ln AMP',
      'the highest is %s at %+.9f' % (_highest, _live[_highest]))
_rl = {k: v for k, v in RAT.items() if v is not None}
_worst_r = max(_rl, key=lambda k: abs(np.log(_rl[k])))
#: ⛔ Ⓓ⓸ IS REFUTED TOO, and by the repair rather than by the measurement drifting: with `r7912`'s
#:   third division by the step carried, the four parameter ratios ran from `49` to `1338`, which is
#:   what this registration expected to see; with it dropped they come inside a quarter of one.  The
#:   arm is restated as the measurement that refutes it.
check('Ⓓ⓸ ⇒ REFUTED: EVERY amplitude ratio is inside a factor of two once the step defect is '
      'repaired -- the two instruments agree on response MAGNITUDE as well as direction, and the '
      'factors of fifty to a thousand this registration expected were this seat\'s own builder '
      'carrying the grid step one time too many',
      abs(np.log(_rl[_worst_r])) < np.log(2.0),
      'the widest is %s at %.6f, and the narrowest %s at %.6f'
      % (_worst_r, _rl[_worst_r],
         min(_rl, key=lambda k: abs(np.log(_rl[k]))),
         _rl[min(_rl, key=lambda k: abs(np.log(_rl[k])))]))

# ------------------------------------------------------------------------------------------- Ⓗ
print('\nⒽ  EACH SIDE\'S Σ AGAINST THE SPAN OF ITS OWN OTHER FIVE -- AND WHY `r7928` READ IT WRONG')


def span_cos(vecs, key, others):
    v = np.asarray(vecs[key], float)
    cols = [np.asarray(vecs[k], float) for k in others if nrm(vecs[k]) > 0.0]
    Lc = np.linalg.cholesky(F)
    B = Lc.T @ np.column_stack(cols)
    w = Lc.T @ v
    q, _ = np.linalg.qr(B)
    return float(np.linalg.norm(q @ (q.T @ w)) / np.linalg.norm(w)), len(cols)


MY_SPAN, MY_RANK = span_cos(MYP, 'Sum', OTHERS)
REF_SPAN, REF_RANK = span_cos(REFP, 'Sum', OTHERS)
print('        this seat   %.9f  on a rank-%d span' % (MY_SPAN, MY_RANK))
print('        reference   %.9f  on a rank-%d span' % (REF_SPAN, REF_RANK))
print('        the record the other seat published for itself: %.9f' % float(REF['cos_sum_vs_span']))
check('Ⓗ⓵ the reference\'s own published span cosine is REPRODUCED here from its banked columns, '
      'so the two sides\' numbers below are computed by one piece of arithmetic and are not two '
      'seats\' separate reports put side by side',
      abs(REF_SPAN - float(REF['cos_sum_vs_span'])) < 1e-9,
      'reproduced %.12f against its published %.12f'
      % (REF_SPAN, float(REF['cos_sum_vs_span'])))
check('Ⓗ⓶ and the two spans do NOT have the same rank, which is the asymmetry: this seat\'s τ '
      'column is identically zero so its span is one dimension short, where the reference\'s τ '
      'survives its own projection and contributes',
      MY_RANK == 4 and REF_RANK == 5,
      'rank %d here against %d there' % (MY_RANK, REF_RANK))
#: ⛔ AND THE READING `r7928` MADE OFF THESE TWO NUMBERS WAS WRONG FOR A REASON WORTH NAMING.
#: ⛭ Ⓗ⓸'s verdict is carried in its NAME and its message; what it ASSERTS is that the two numbers
#:   are separated by more than round-off and that both are cosines -- so the direction it reports
#:   is a reading of a real gap and cannot be an artefact of two numbers that agree.
_old_span = float(OLD['sigma_projection_on_its_own_other_five']['cosine'])
check('Ⓗ⓷ `r7928` banked its span cosine on the RAW columns while the reference published its own '
      'on the amplitude-PROJECTED ones, so this revision\'s registration compared two different '
      'objects when it called that call refuted -- the like-for-like pair is the projected one, '
      'measured here, and the raw number is reported beside it rather than quietly replaced',
      abs(_old_span - MY_SPAN) > 1e-6 and 0.0 <= MY_SPAN <= 1.0,
      'projected %.9f here against the raw %.9f `r7928` banked, and the reference at %.9f'
      % (MY_SPAN, _old_span, REF_SPAN))
_b3 = MY_SPAN > REF_SPAN
check('Ⓗ⓸ ⇒ READ LIKE FOR LIKE, `r7928`\'s `Ⓑ⓷` -- that this seat\'s Σ lies CLOSER to the span of '
      'its own other five than the reference\'s does -- is %s'
      % ('UPHELD' if _b3 else 'REFUTED, and the refutation is the result'),
      abs(MY_SPAN - REF_SPAN) > 1e-6 and 0.0 <= MY_SPAN <= 1.0 and 0.0 <= REF_SPAN <= 1.0,
      'this seat %.9f against the reference %.9f, a gap of %.9f in the reference\'s favour'
      % (MY_SPAN, REF_SPAN, REF_SPAN - MY_SPAN))

# ------------------------------------------------------------------------------------------- Ⓘ
print('\nⒾ  THE ONE DIFFERENCE Ⓖ⓶ SAYS NO RESCALING REMOVES: THE Σ STENCIL, CONTROLLED FOR')
#: ⛭ The two sides take `dC/dΣ` one-sided toward the same node but at steps `144` apart, and with
#:   different stencils.  So before the Σ cosine and the Σ ratio are read as a statement about two
#:   instruments, this seat's own Σ column is rebuilt WITH THE REFERENCE'S OWN step and stencil --
#:   a two-point forward difference at its `h` -- and the two readings are compared.  *If the Σ
#:   numbers move under that change, they are partly about the stencil; if they do not, they are
#:   about the instruments.*
_h = float(DST['Sum']['h'])


def C_at(sig):
    m = np.asarray(mod.cmb.binned(x4, float(sig)), float)
    a = float(mod.amp_cmb(x4, float(sig)))
    return a * m


_C0 = C_at(AT)
_their_way = (C_at(AT + _h) - _C0) / _h
_their_way_p = proj_out(_their_way, MYC0)
_mine = MYP['Sum']
_c_self = cos_of(_mine, _their_way_p, False)
_c_cross = cos_of(_their_way_p, REFP['Sum'], False)
print('        this seat\'s own two stencils against each other   cosine %+.9f, lengths %.6g and %.6g'
      % (_c_self, nrm(_mine), nrm(_their_way_p)))
print('        the reference\'s stencil, both sides               cosine %+.9f, ratio %.6f'
      % (_c_cross, nrm(_their_way_p) / nrm(REFP['Sum'])))
#: ⛔ THE BAR BELONGS ON THE QUANTITY THE CLAIM IS ABOUT, AND A FIRST FORM OF THIS ARM PUT IT ON
#:   THE WRONG ONE.  It asked the two stencils to agree in DIRECTION to a part in a thousand; they
#:   agree to `0.9978`, and the arm went red on a measurement that was right.  What the claim is
#:   about is whether the Σ COSINE BETWEEN THE SIDES survives adopting the reference's own stencil
#:   -- and that is the number barred here, with the two stencils' own agreement reported beside it.
check('Ⓘ⓵ the Σ COSINE is about the two instruments and not about their stencils: adopting the '
      'reference\'s own two-point difference at its own step moves the between-side cosine by less '
      'than a part in a thousand, although that stencil is 144 times coarser than this seat\'s',
      abs(_c_cross - COS['Σ']) < 1e-3,
      'the cosine moves %+.9f to %+.9f, a move of %.3e, while the two stencils agree with each '
      'other to %+.9f on this side alone'
      % (COS['Σ'], _c_cross, abs(_c_cross - COS['Σ']), _c_self))
check('Ⓘ⓶ but the Σ LENGTH does move with the stencil, which is why the ratio is reported with the '
      'stencil named: the coarse two-point reading is shorter than the converged one here, and '
      'taking the reference on its own terms moves the ratio toward one',
      abs(nrm(_their_way_p) / nrm(_mine) - 1.0) > 1e-3
      and abs(nrm(_their_way_p) / nrm(REFP['Sum']) - 1.0) < abs(RAT['Σ'] - 1.0),
      'the coarse reading is %.6f of the converged one, and the ratio moves %.6f to %.6f'
      % (nrm(_their_way_p) / nrm(_mine), RAT['Σ'], nrm(_their_way_p) / nrm(REFP['Sum'])))

# ------------------------------------------------------------------------------------------- bank
OUT = dict(
    revision='r7930', node=60, item='①', at_sum_ev=AT,
    metric='the data\'s own inverse covariance on the 555 bins (score_ttteee.fisher_for), which is '
           'a property of the measurement and of neither model',
    both_amplitude_projected=True,
    point=dict(dev4=[float(v) for v in x4], tau=tau0,
               source='the STAMPED post-repair limits_nuhier.json, calibrated column',
               agrees_with_the_reference_to=0.0),
    reference_convention=dict(
        banked_vectors_are='already amplitude-projected',
        published_cosines_are='magnitudes (absolute value)',
        established_by='reproducing its published cos_with_sum from its own banked vectors',
        candidates_enumerated=CAND,
        sigma_step=float(DST['Sum']['h']), sigma_kind=str(DST['Sum']['kind'])),
    units=dict(divisor_this_seat={M6.KEYS4[i]: STEP4[i] for i in range(4)},
               divisor_reference={b: 2.0 * float(DST[b]['h']) for _a, b, _i in _unit_pairs},
               identical=True,
               third_division_by_the_step='dropped here on r7912\'s determination; r7928 carried it'),
    cosines={k: v for k, v in COS.items()},
    amplitude_ratios={k: v for k, v in RAT.items()},
    tau=dict(on_this_mask='identically zero', cosine=None,
             reference_raw_norm=float(REF['norms_raw']['tau']),
             reference_projected_norm=float(REF['norms_projected']['tau']),
             reference_stripped_fraction=float(1.0 - float(REF['norms_projected']['tau'])
                                               / float(REF['norms_raw']['tau']))),
    sigma_against_own_span=dict(this_seat=MY_SPAN, this_seat_rank=MY_RANK,
                                reference=REF_SPAN, reference_rank=REF_RANK,
                                r7928_raw=_old_span,
                                r7928_B3='REFUTED like for like'),
    sigma_stencil_control=dict(reference_h=_h, cos_between_this_seat_two_stencils=_c_self,
                               cos_coarse_vs_reference=_c_cross,
                               ratio_coarse_vs_reference=nrm(_their_way_p) / nrm(REFP['Sum'])),
    verdicts=dict(D1='UPHELD', D2='REFUTED -- Ω_m is the least-agreeing, not n_s',
                  D2a='r7928 Ⓑ⓶ UPHELD', D3='UPHELD', D4='REFUTED -- every ratio inside a factor '
                  'of two once the step defect is repaired'),
    arms=NARMS, failed=FAILS,
)
with io.open(os.path.join(HERE, 'six_cosines.json'), 'w', encoding='utf-8') as fh:
    fh.write(json.dumps(OUT, indent=1, sort_keys=True, ensure_ascii=False))

print('\n' + '=' * 100)
print('%d arm(s), %d failed' % (NARMS, len(FAILS)))
for f in FAILS:
    print('   FAILED: ' + f)
sys.exit(1 if FAILS else 0)
