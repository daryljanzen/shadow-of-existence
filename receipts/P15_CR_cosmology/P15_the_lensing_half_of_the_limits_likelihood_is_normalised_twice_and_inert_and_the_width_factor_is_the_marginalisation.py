# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE LENSING HALF OF THE LIKELIHOOD THE LIMIT READS IS NORMALISED TWICE AND THEREFORE INERT,
AND THE FACTOR OF THREE IN THE WIDTH IS THE MARGINALISATION — CARRIED JOINTLY BY THE TILT AND THE TWO
DENSITIES, WITH THE OPTICAL DEPTH EXACTLY DECOUPLED.

COMPUTES: nothing physical, and it pins no model parameter.  The spectra and the bandpowers were
solved elsewhere and are read as data; what is re-derived here is a NORMALISATION and a set of
identities.
⛭ ** IT READS ONLY TRACKED BYTES. ** The assembled grids the limit reads are derived data
`.gitignore` excludes, so the instrument is built on the TRACKED carried banks and the assembled
grids' provenance is established file by file against the tracked banks they were assembled from.
** IT PINS AS RESULTS: ** that the lensing bandpowers of the `primnorm1` banks already sit in the
DATA's units — a median ratio near `1.05` — while the bank the scorer was written against sits about
`1e+09` above them; that the scorer multiplies by about `1.6e-09` regardless, so its prediction lands
about `1.7e-09` of the data and the lensing term becomes the data-only constant; and that scored in
the grid's own units that same term spans about `57` across the four sums and FALLS with the sum.
⇒ ** SO THE LIMIT ON THE RECORD WAS COMPUTED WITH A HALF THAT CANNOT RESPOND, AND THE HALF THAT
CANNOT RESPOND IS ONE THAT WOULD PREFER MORE MASS. ** Nothing is repaired here: the scorer is shared
and the repair moves the arc's central number, so it is routed.
⛭⛭ ** AND THE WIDTH FACTOR IS LOCATED: ** the marginalisation cost at the profile's own node is
about `5.0`, the optical depth restores EXACTLY `1` — a consequence of the inert term, not of the
physics — and the two complementary holds multiply to far less than the cost, so the loosening does
not decompose into per-parameter shares.
⚠ ** AND WHAT IS NOT CLAIMED: ** no repair and no new limit; nothing about the reference's own block;
and nothing about how the cost behaves at any node but the one measured.

    python3 <this file>
"""
import ast
import glob
import hashlib
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R7888 = glob.glob(os.path.join(BW, 'r7888_60_*'))[0]
R7908 = glob.glob(os.path.join(BW, 'r7908_60_*'))[0]
R7924 = glob.glob(os.path.join(BW, 'r7924_60_*'))[0]
PPF = os.path.join(R7884, '_legs', 'pp_full')
OLDPP = os.path.join(BW, 'bank', 'phiphi_grid_eta4000')
P1 = os.path.join(BW, 'bank', 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only')
P1H = os.path.join(BW, 'bank', 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier')
CARRIED = os.path.join(BW, 'bank', 'pol_grid_bvel1_nufd_only')

#: ⛔ BEFORE THE IMPORT, and BOTH names: the CMB half resolves `POL_DIR` and the lensing half
#:   resolves `PPGRID`, each at import.  They are pointed at the TRACKED carried banks, so every
#:   number this receipt computes exists in a clone.
os.environ['POL_DIR'] = CARRIED
os.environ['PPGRID'] = P1
sys.path.insert(0, R7846)
import model6 as M6                                                         # noqa: E402

FAILED = []


def check(name, ok, got=None):
    print(('    OK    ' if ok else '    FAIL  ') + name + ('   [%s]' % got if got is not None else ''))
    if not ok:
        FAILED.append(name)


def sha(p):
    return hashlib.sha256(io.open(p, 'rb').read()).hexdigest()


print(__doc__)
print('=' * 100)

W24 = json.load(io.open(os.path.join(R7924, 'full_block.json'), encoding='utf-8'))
T24 = json.load(io.open(os.path.join(R7924, 'profile_terms.json'), encoding='utf-8'))
A24 = json.load(io.open(os.path.join(R7924, 'angle_directions.json'), encoding='utf-8'))
P08 = json.load(io.open(os.path.join(R7908, 'interior_block.json'), encoding='utf-8'))
LIM = json.load(io.open(os.path.join(R7888, 'limit_on_runner_grid.json'), encoding='utf-8'))

# --------------------------------------------------------------------------------------------- Ⓐ
print('\nⒶ  WHERE THE LIMIT\'s LENSING GRID CAME FROM, FILE BY FILE AGAINST THE TRACKED BANKS')

check('Ⓐ⓵ the record states its own plumbing, and it names the assembled grid rather than the '
      'scorer\'s default', str(LIM['plumbing']['pp_grid']) == os.path.basename(PPF)
      and str(LIM['plumbing']['pol_dir']) == 'pol_full',
      'pp_grid = %s, pol_dir = %s' % (LIM['plumbing']['pp_grid'], LIM['plumbing']['pol_dir']))

#: ⛔ THE MAPPING IS VERIFIED FROM ITS RECORD AND THE TRACKED SIDE, NOT BY OPENING THE ASSEMBLY.
#:   A first form of this arm hashed the assembled grid's own files, and this line's trackedness
#:   probe reported SIXTEEN untracked opens: green on the disk that has the data and skipped in a
#:   clone, which makes the arm's SUBJECT differ between the two even when it passes in both.  The
#:   measurement now lives in `r7924`'s `grid_provenance.py`, where reading derived data is what the
#:   directory is for, and what is checked here is the half a clone can check — that each bank the
#:   record names really does hold a file of the recorded hash.
G = json.load(io.open(os.path.join(R7924, 'grid_provenance.json'), encoding='utf-8'))
_checked, _bad = 0, []
for f, rec in sorted(G['files'].items()):
    for b in rec['tracked_banks']:
        q = os.path.join(BW, 'bank', b, f)
        if not os.path.exists(q):
            _bad.append('%s: %s is absent' % (f, b))
            continue
        _checked += 1
        if sha(q) != rec['sha256']:
            _bad.append('%s: %s holds other bytes' % (f, b))
check('Ⓐ⓶ every tracked bank the provenance record names really does hold a file of the recorded '
      'hash, so the mapping is verified on bytes a clone has rather than on the assembly',
      not _bad and _checked > 30,
      '%d (file, bank) pair(s) verified, %d wrong' % (_checked, len(_bad)))

_hier = {f[len('lcdm_'):-len('.json')] for f, r in G['files'].items()
         if f.startswith('lcdm_')
         and r['tracked_banks'] == ['phiphi_grid_eta4000_bvel1_primnorm1_nuhier']}
_carr = {f[len('lcdm_'):-len('.json')] for f, r in G['files'].items()
         if f.startswith('lcdm_')
         and 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only' in r['tracked_banks']}
check('Ⓐ⓷ and the split is the same one `r7916` found on the spectra: the five nonzero sums from the '
      'hierarchy bank and everything else from the carried one, as SETS and with no overlap',
      _hier == {'S006', 'S015', 'S030', 'S045', 'S060'}
      and _carr == {'S000', 'Sm06', 'Sm12', 'H0p', 'H0m', 'OMp', 'OMm', 'WBp', 'WBm', 'NSp', 'NSm'}
      and not (_hier & _carr),
      'from the hierarchy bank: %s' % ', '.join(sorted(_hier)))
check('Ⓐ⓸ ⛔ and ONE file of the other arm matches no tracked bank at all, so the assembled grid as '
      'a whole cannot be rebuilt from tracked bytes -- which is disclosed here rather than passed '
      'over', [str(v) for v in G['unmatched']] == ['cr_S015.json'],
      'the unmatched set is %s' % G['unmatched'])

# --------------------------------------------------------------------------------------------- Ⓑ
print('\nⒷ  THE DEFECT: THE BANDPOWERS ARE IN THE DATA\'s UNITS AND THE SCORER NORMALISES THEM AGAIN')

_d = np.asarray(M6.LL.DATA, float)
_new = np.asarray(json.load(io.open(os.path.join(P1, 'lcdm_S000.json'),
                                    encoding='utf-8'))['bandpowers'], float)
_old = np.asarray(json.load(io.open(os.path.join(OLDPP, 'lcdm_S000.json'),
                                    encoding='utf-8'))['bandpowers'], float)
print('      the tracked `primnorm1` bank\'s first bandpower : %.6e' % _new[0])
print('      the bank the scorer was written against        : %.6e' % _old[0])
print('      the datum they are compared with               : %.6e' % _d[0])
check('Ⓑ⓵ the `primnorm1` bank is ALREADY in the data\'s units — its median ratio to the data is '
      'within a tenth of one — so it needs no normalisation at all',
      0.9 < float(np.median(_new / _d)) < 1.1,
      'the median ratio is %.6f' % float(np.median(_new / _d)))
check('Ⓑ⓶ while the bank the scorer WAS written against sits about a billion above the data, which '
      'is the normalisation the scorer exists to undo',
      float(np.median(_old / _d)) > 1e8,
      'the median ratio is %.6e' % float(np.median(_old / _d)))

mod = M6.Model6('lcdm')
# r7927 (69): r7926 repaired model6's lensing normalisation (one division by each grid's declared primordial factor), so
#   the live `pp_model` no longer carries the defect this receipt records.  The defect is reproduced here as the scorer
#   formed it at r7924 -- `amp_cmb / T_CMB^2 * exp(2 tau) * pp_shape` -- so the receipt keeps measuring what it is about.
def _pp_model_r7924(x4_, s_, tau_):
    return mod.amp_cmb(x4_, s_) / M6.T_CMB_UK ** 2 * np.exp(2.0 * float(tau_)) * np.asarray(mod.pp_shape(x4_, s_), float)
_N = {float(k): [float(v) for v in vv] for k, vv in LIM['calibrated']['x_at_node'].items()}
x4, tau0 = _N[0.06][:4], _N[0.06][4]
_fac = float(mod.amp_cmb(x4, 0.06) / M6.T_CMB_UK ** 2 * np.exp(2.0 * tau0))
_pm = np.asarray(_pp_model_r7924(x4, 0.06, tau0), float)
print('      the factor the scorer applies regardless       : %.6e' % _fac)
check('Ⓑ⓷ ⇒ SO ON A `primnorm1` GRID THE PREDICTION LANDS NINE ORDERS BELOW THE DATA, and that is '
      'measured on the TRACKED bank, not on the assembled one',
      float(np.median(_pm / _d)) < 1e-6,
      'the median ratio of prediction to datum is %.3e' % float(np.median(_pm / _d)))

# --------------------------------------------------------------------------------------------- Ⓒ
print('\nⒸ  WHAT THAT DOES TO THE TERM, AND WHAT THE TERM WOULD DO OTHERWISE')

SUMS = (0.0, 0.06, 0.15, 0.30)
_as, _own = {}, {}
for s in SUMS:
    x = _N[s]
    _as[s] = float(M6.LL.chi2(np.asarray(_pp_model_r7924(x[:4], s, x[4]), float)))
    _own[s] = float(M6.LL.chi2(np.asarray(mod.pp_shape(x[:4], s), float) * np.exp(2.0 * x[4])))
    print('      Σ = %4.2f eV : as the scorer scores it %14.6f, in the grid\'s own units %12.6f'
          % (s, _as[s], _own[s]))
_flat = max(abs(_as[s] - _as[0.0]) for s in SUMS)
_span = max(_own.values()) - min(_own.values())
check('Ⓒ⓵ as scored the term is a CONSTANT to better than a millionth across the four sums, so it '
      'cannot put a minimum anywhere nor enter any derivative',
      _flat < 1e-5, 'it moves by %.3e' % _flat)
check('Ⓒ⓶ ⇒ while in the grid\'s own units the SAME term spans tens and FALLS with the sum, so the '
      'half that is inert is one that would prefer MORE mass — which is why the repair cannot be '
      'assumed small',
      _span > 10.0 and _own[0.30] < _own[0.0],
      'it spans %.6f and runs %s' % (_span, ' -> '.join('%.2f' % _own[s] for s in SUMS)))
check('Ⓒ⓷ and the recorded split agrees with this re-derivation in STRUCTURE: there too the lensing '
      'term is flat and the CMB term is what falls to the minimum',
      str(T24['faller_to_the_minimum']) == 'CMB'
      and abs(float(T24['lensing_double_normalised']['term_movement_across_the_sums'])) < 1e-5,
      'the recorded faller is %s' % T24['faller_to_the_minimum'])

# --------------------------------------------------------------------------------------------- Ⓓ
print('\nⒹ  THE WIDTH FACTOR, AND THAT IT DOES NOT DECOMPOSE')

F = np.asarray(W24['fisher'], float)
_s = 1.0 / np.sqrt(np.diag(F))
_Sm = np.outer(_s, _s)
C = np.linalg.inv(F * _Sm) * _Sm
_marg, _cond = float(np.sqrt(C[0, 0])), float(1.0 / np.sqrt(F[0, 0]))
check('Ⓓ⓵ the recorded block really does give the recorded widths: both re-derive from the matrix '
      'itself, inverted in the preconditioned basis',
      abs(_marg / float(W24['sigma_marginalised']) - 1.0) < 1e-9
      and abs(_cond / float(W24['sigma_conditional']) - 1.0) < 1e-9,
      'marginalised %.8f and conditional %.8f' % (_marg, _cond))
check('Ⓓ⓶ and it is symmetric and positive definite, so those are real widths',
      float(np.max(np.abs(F - F.T))) == 0.0 and bool(np.all(np.linalg.eigvalsh(F) > 0.0)),
      'smallest eigenvalue %.6e' % float(np.min(np.linalg.eigvalsh(F))))
_cost = _marg / _cond
check('Ⓓ⓷ᵃ the two widths are `0.0693` and `0.0138` eV within half a printed digit each',
      abs(_marg - 0.0693) < 0.00005 and abs(_cond - 0.0138) < 0.00005,
      'marginalised %.8f and conditional %.8f' % (_marg, _cond))
check('Ⓓ⓷ the marginalisation cost at the profile\'s own node is `5.0` within half a printed digit, '
      'so the factor the order named lives HERE and not in the response',
      abs(_cost - 5.0) < 0.05, '%.6f' % _cost)
_OWN = [float(e['sigma']) for e in P08['correction_to_r7904']['own_curvature']]
check('Ⓓ⓸ ⇒ and the chain CLOSES: the marginalised width lands INSIDE the band `r7908` measured for '
      'the profile\'s own curvature, so the block-to-profile step is about one',
      min(_OWN) <= _marg <= max(_OWN),
      '%.8f inside %.8f to %.8f' % (_marg, min(_OWN), max(_OWN)))
_R = {k: float(v) for k, v in W24['restores'].items()}
check('Ⓓ⓹ the optical depth restores EXACTLY one — not approximately — which is the inert lensing '
      'term showing up in the block: with that half constant, τ meets the sum nowhere',
      #: ⛭ the restore is exactly one; the correlation is barred where a reading could turn on it,
      #:   which is EIGHT orders below the smallest nonzero correlation in the block and not at the
      #:   last bit -- a first form of this arm asked for `1e-12` and went red on `-7.8e-10`.
      _R['tau'] == 1.0 and abs(float(W24['marginal_correlation_with_sigma']['tau'])) < 1e-8,
      'τ restores %.12f at a correlation of %.3e, against a smallest nonzero one of %.6f'
      % (_R['tau'], float(W24['marginal_correlation_with_sigma']['tau']),
         min(abs(float(v)) for k, v in W24['marginal_correlation_with_sigma'].items()
             if k != 'tau')))
check('Ⓓ⓺ the largest single restorer is the TILT at `1.57`, then the baryon density at `1.42` and '
      'the matter density at `1.24`, each within half a printed digit, and no single parameter '
      'reaches the root of three — so the factor is not any one of them',
      max(_R, key=lambda k: _R[k]) == 'NS' and max(_R.values()) < np.sqrt(3.0)
      and abs(_R['NS'] - 1.57) < 0.005 and abs(_R['WB'] - 1.42) < 0.005
      and abs(_R['OM'] - 1.24) < 0.005,
      ', '.join('%s %.6f' % (k, _R[k]) for k in sorted(_R, key=lambda k: -_R[k])))
check('Ⓓ⓻ ⇒ AND IT DOES NOT DECOMPOSE: the two complementary holds multiply to well under the cost, '
      'so the loosening is irreducibly joint across the five directions',
      float(W24['complementary_holds_product']) < 0.9 * _cost,
      '%.6f against a cost of %.6f' % (float(W24['complementary_holds_product']), _cost))

# --------------------------------------------------------------------------------------------- Ⓔ
print('\nⒺ  THE ANGLE, AND THAT THE RECOMBINATION REDSHIFT IS A LITERAL')

#: ⛔ RE-READ OFF THE INSTRUMENT'S OWN PARSE TREE, not taken from the record -- taking it from the
#:   record would be taking the premise from the conclusion, which is `r7920`'s discipline here.
_src = io.open(os.path.join(BW, 'ACOUSTIC_two_arm.py'), encoding='utf-8').read()
#: ⛔ THE ASSIGNMENT IS A TUPLE TARGET, `FNU, Z_REC = ...`, and a reader that only looks at bare
#:   names finds NOTHING and would pass a vacuous arm -- a first form of this one reported `0`
#:   assignments over `661` scanned and went red, which is the right way round for that mistake.
_zassign, _seen = [], 0
_ZTREE = ast.parse(_src)
for node in ast.walk(_ZTREE):
    if isinstance(node, ast.Assign):
        _seen += 1
        for tgt in node.targets:
            if isinstance(tgt, ast.Name) and tgt.id == 'Z_REC':
                _zassign.append(node.value)
            elif isinstance(tgt, ast.Tuple):
                for i, el in enumerate(tgt.elts):
                    if (isinstance(el, ast.Name) and el.id == 'Z_REC'
                            and isinstance(node.value, ast.Tuple)
                            and i < len(node.value.elts)):
                        _zassign.append(node.value.elts[i])
#: ⚭ `r7996` PUT A MEASUREMENT KNOB ON THIS ASSIGNMENT, `Z_REC = float(os.environ.get('ZREC',
#:   Z_REC))`, so that the cost of retiring the literal could be MEASURED.  The clause this arm
#:   reasons from -- and that Ⓔ⓶ uses -- is NOT that the assignment is spelled as a bare literal:
#:   it is that NOTHING ABOUT THE RECOMBINATION REDSHIFT CAN RESPOND TO THE BACKGROUND, so that the
#:   angle's response to `H0` and `Ω_m` runs through the ruler and the distance alone.  An
#:   environment read whose DEFAULT is the literal, or the name already bound to it, cannot respond
#:   to a background: it responds to one variable held fixed across every response, which is what
#:   Ⓔ⓷ goes on to MEASURE rather than assume.  So the reader unwraps that one form and the arm
#:   states the clause it actually needs.
def _zroot(v):
    #: unwrap `float(...)`
    if (isinstance(v, ast.Call) and isinstance(v.func, ast.Name)
            and v.func.id == 'float' and len(v.args) == 1):
        v = v.args[0]
    #: unwrap `<anything>.get(<literal key>, <default>)` to its DEFAULT
    if (isinstance(v, ast.Call) and isinstance(v.func, ast.Attribute)
            and v.func.attr == 'get' and len(v.args) == 2
            and isinstance(v.args[0], ast.Constant)):
        v = v.args[1]
    #: ⚭ `r8002` RETIRED the literal at 69's order `r8001` ②: the one bare-name binding became a
    #:   three-way read whose UNSET branch is the instrument's own `tau = 1` crossing, which DOES
    #:   respond to the background.  So the clause can no longer be asserted of the live default --
    #:   it is asserted of the STATE THESE DERIVATIVES WERE BANKED AT, which is the `literal`
    #:   branch, reachable at `ZREC=literal` and measured bit-identical to the pre-retirement
    #:   instrument by `r7994` ① and again by `r8002`.  The reader unwraps to THAT branch, and the
    #:   arm below names which state it is speaking about rather than passing the change over.
    if (isinstance(v, ast.IfExp) and isinstance(v.test, ast.Compare)
            and isinstance(v.test.left, ast.Name) and v.test.left.id == '_zrec_k'
            and len(v.test.ops) == 1 and isinstance(v.test.ops[0], ast.In)):
        v = v.body
    return v
_roots = [_zroot(v) for v in _zassign]
_lits = [v.value for v in _roots if isinstance(v, ast.Constant)]
#: a default that is the name itself carries the literal already bound at that point forward; after
#: `r8002` the carrying name is `Z_REC_LITERAL`, bound from `Z_REC` before the knob is read, and the
#: scan below CHECKS that binding rather than trusting the name
_carry = [v for v in _roots if isinstance(v, ast.Name) and v.id in ('Z_REC', 'Z_REC_LITERAL')]
_lit_alias = [n for n in ast.walk(_ZTREE)
              if isinstance(n, ast.Assign) and len(n.targets) == 1
              and isinstance(n.targets[0], ast.Name) and n.targets[0].id == 'Z_REC_LITERAL'
              and isinstance(n.value, ast.Name) and n.value.id == 'Z_REC']
_retired = any(isinstance(v, ast.Name) and v.id == 'Z_REC_LITERAL' for v in _roots)
check('Ⓔ⓵ every assignment to the recombination redshift in the instrument\'s source is the '
      'LITERAL, or an environment read that DEFAULTS to it, or -- after `r8002` retired the '
      'literal -- the branch of the retirement\'s own read that CARRIES it, so on the state these '
      'derivatives were banked at (`ZREC=literal`, which `r7994` and `r8002` both measured '
      'bit-identical to the pre-retirement instrument) none of them can respond to a background; '
      'and where the carrying name is the alias, the alias\'s own binding to the literal is '
      'checked here rather than taken on its spelling -- read off the parse tree over the whole file',
      bool(_zassign) and len(_lits) + len(_carry) == len(_zassign) and set(_lits) == {1089.9}
      and (not _retired or len(_lit_alias) == 1),
      '%d assignment(s) over %d scanned: %d literal, %d carrying the literal forward; the literal '
      'set is %s; the epoch is %s'
      % (len(_zassign), _seen, len(_lits), len(_carry), sorted(set(_lits)),
         'RETIRED as the live default, read here on its `literal` branch' if _retired
         else 'the live default'))
_D = A24['log_derivatives']
for w in ('H0', 'OM'):
    _res = _D[w]['theta_star'] - (_D[w]['r_s'] - _D[w]['D_M'])
    print('      against %-3s : dln r_s %+.6f, dln D_M %+.6f, dln θ_* %+.6f, residual %.3e'
          % (w, _D[w]['r_s'], _D[w]['D_M'], _D[w]['theta_star'], _res))
check('Ⓔ⓶ ⇒ so the angle responds to H0 and Ω_m through the RULER and the DISTANCE only: the '
      'identity closes to round-off on both, with no third term',
      all(abs(_D[w]['theta_star'] - (_D[w]['r_s'] - _D[w]['D_M'])) < 1e-9 for w in ('H0', 'OM')),
      'the worst residual is %.3e'
      % max(abs(_D[w]['theta_star'] - (_D[w]['r_s'] - _D[w]['D_M'])) for w in ('H0', 'OM')))
check('Ⓔ⓷ and the redshift was bit-identical on every background the responses were taken on, so '
      'the premise was measured and not assumed',
      [float(v) for v in A24['z_rec_set']] == [1089.9],
      'the set is %s' % A24['z_rec_set'])

# --------------------------------------------------------------------------------------------- Ⓕ
print('\nⒻ  THAT NONE OF THIS IS VACUOUS')

check('Ⓕ⓵ the lensing score is not a constant function of its argument: scaling the prediction by '
      'ten moves it, so a flat term across the sums is a statement about the PREDICTION and not '
      'about the scorer',
      abs(float(M6.LL.chi2(_pm * 10.0)) - float(M6.LL.chi2(_pm))) > 1e-6,
      '%.9f against %.9f' % (float(M6.LL.chi2(_pm * 10.0)), float(M6.LL.chi2(_pm))))
check('Ⓕ⓶ and the data-only floor is what the term sits at: the score of a vanishing prediction '
      'equals the constant the term takes across all four sums',
      #: ⛭ barred RELATIVELY: the two differ in the eighth figure of a number of order a thousand,
      #:   which is what "sits at the floor" means on a score of that size.
      abs(float(M6.LL.chi2(_pm * 0.0)) / _as[0.0] - 1.0) < 1e-7,
      'the floor is %.6f against the term\'s %.6f, a relative %.3e'
      % (float(M6.LL.chi2(_pm * 0.0)), _as[0.0],
         abs(float(M6.LL.chi2(_pm * 0.0)) / _as[0.0] - 1.0)))
_pert = F.copy()
_pert[0, 0] *= 1.21
check('Ⓕ⓷ the width really is read off this matrix: inflating its Σ–Σ entry by a fifth tightens the '
      'conditional width by a tenth, so the numbers above are not insensitive to it',
      abs((1.0 / np.sqrt(_pert[0, 0])) / _cond - 1.0 / 1.1) < 1e-6,
      'the conditional goes to %.8f' % float(1.0 / np.sqrt(_pert[0, 0])))

print()
if FAILED:
    print('  %d check(s) FAILED' % len(FAILED))
    for f in FAILED:
        print('   ⛔ ' + f)
    raise SystemExit(1)
print('  ⇒ THE LENSING HALF OF THE LIKELIHOOD THE LIMIT READS IS NORMALISED TWICE AND INERT, and')
print('    the factor of three in the width is the marginalisation — joint across the tilt and the')
print('    two densities, with the optical depth exactly decoupled BECAUSE of that inert half.')
print('    ⚠ Nothing is repaired here, and no limit is recomputed.')
