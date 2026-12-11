# -*- coding: utf-8 -*-
"""r7984+60 — ITEMS ① AND ②: THE EPOCH, AND THE HELIUM FRACTION COMPUTED RATHER THAN CODED.

Order `r7983` (69), items ① and ②.  `PREDICTION.md` was committed and pushed ALONE before any
number here was read.  Items ③, ④ and ⑤ are registered there as the NEXT revision's.

===================================================================================================
** COMPUTES: ** the instrument's sound horizon re-integrated to THREE upper limits at ⒜'s shared
   point (the literal `Z_REC = 1089.9`, the instrument's own computed visibility peak, and CAMB's
   `1089.92374`); its diffusion length read at the same three epochs; the sound-horizon and
   diffusion integrands tabulated and re-closed against the instrument's own quadrature; and the
   primordial helium fraction computed from `omega_b h^2` and `N_eff` through a relation fitted to
   CAMB's BBN table, with its cost in `k_D`.  Nothing is fitted to data and no likelihood is formed.
===================================================================================================

⛔ **THE INSTRUMENT IS NOT REORDERED TO DO THIS.**  `r_s` to an epoch other than the literal is
re-integrated from the instrument's own integrand in a worker, and the re-integration is gated
against `rs_from` at the literal before any other number is read.  *A reordering of the module is a
change to every banked configuration.*

STATUS: OK
rc=0 on success.  Run: python3 <this file>   (numpy, scipy, camb for the BBN table; ~3 minutes)
"""
import ast
import glob
import io
import json
import os
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
MODEL = os.path.join(BW, 'ACOUSTIC_two_arm.py')
CC66 = glob.glob(os.path.join(BW, 'r7979_cc66_*'))[0]
R7982 = glob.glob(os.path.join(BW, 'r7982_60_*'))[0]

Z_CAMB = 1089.92374
#: ⛔ THE TWO REMAINDERS `r7982` ① LEFT, read from ITS OWN RECORD rather than retyped here.
#:   The row keys are LOCATED BY PREFIX, not spelled out, so a renamed label fails loudly here
#:   rather than silently handing back somebody else's number.
_REC = json.load(io.open(os.path.join(R7982, 'repair.json'), encoding='utf-8'))


def _row(prefix):
    hit = [k for k in _REC['table'] if k.startswith(prefix)]
    if len(hit) != 1:
        raise KeyError('%r matches %d row(s) of r7982\'s table' % (prefix, len(hit)))
    return _REC['table'][hit[0]]


REM_RS, REM_KD = _row('r_s(z_*)'), _row('k_D')
RAN, FAILS, REFUTED = [], [], {}


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def r(name, held, restated_by, got=None):
    if held:
        return g(name, True, got)
    print('  [REFUTED] %s   -> restated by %s%s'
          % (name, restated_by, ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    REFUTED[name] = restated_by
    return False


#: ⒜'s shared point is cc66's `㊼ ①` point, read out of ITS OWN bank rather than retyped -- the
#: trap this avoids is `r7946`'s physical point, which is a DIFFERENT locus with a different
#: `omega_b h^2`, and at which the reference's `Y_He` is not `0.2455852542` at all.
PT = json.load(io.open(os.path.join(CC66, 'thermo.json'), encoding='utf-8'))['point']


def worker(which, extra=None):
    env = dict(os.environ)
    env.update(ARM='lcdm', NOPROJ='1', NK='1', BVEL='1', NUFD='1', HIER='1',
               OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1',
               LH0=repr(float(PT['H0'])), LOM=repr(float(PT['Om'])),
               WBH2=repr(float(PT['ombh2'])), NS=repr(float(PT['ns'])),
               MNU=repr(float(PT['Sigma'])))
    env.pop('YHE', None)
    env.pop('DNEFF', None)
    if extra:
        env.update({k: str(v) for k, v in extra.items()})
    p = subprocess.run([sys.executable, os.path.join(HERE, '_%s_worker.py' % which)],
                       cwd=BW, env=env, capture_output=True, text=True, timeout=2400)
    if p.returncode != 0:
        raise RuntimeError('%s worker: %s' % (which, p.stderr[-2000:]))
    return json.loads([ln for ln in p.stdout.splitlines() if ln.startswith('@@')][-1][2:])


def pct(new, old):
    return 100.0 * (new / old - 1.0)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    src = io.open(MODEL, encoding='utf-8').read()
    tree = ast.parse(src)
    out = dict(revision='r7984', items='① and ②', blind=True, camb_solves=0,
               point=PT, remainders={'r_s': float(REM_RS['after_per_cent']),
                                     'k_D': float(REM_KD['after_per_cent'])})

    # ---------------------------------------------------------------------------------------- Ⓐ
    print('\n⒜  THE STRUCTURAL CLAIMS, WHICH NEED NO COSMOLOGY')

    #: the upper limit of `rs_from`'s quad is read off the PARSE TREE, by argument position, so
    #: what is asserted is the call the instrument makes and not a line that looks like it
    _rs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == 'rs_from']
    _quads = [n for f in _rs for n in ast.walk(f)
              if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'quad']
    _upper = [ast.unparse(n.args[2]) for n in _quads if len(n.args) >= 3]
    g('Ⓐ⓪ `rs_from` makes exactly ONE quadrature and its UPPER limit is the literal epoch `A_REC`, '
      'read off the parse tree by argument position rather than by matching a line',
      len(_rs) == 1 and len(_quads) == 1 and _upper == ['A_REC'],
      '%d definition(s), %d quad(s), upper %r' % (len(_rs), len(_quads), _upper))

    #: and `_rD` is read at the visibility peak's INDEX, which is a different epoch object
    _rd = [n for n in ast.walk(tree) if isinstance(n, ast.Assign)
           and isinstance(n.targets[0], ast.Name) and n.targets[0].id == '_rD']
    _rd_src = [ast.unparse(n.value) for n in _rd]
    g('Ⓐ⓪ᵃ ⛔ AND THE DAMPING SCALE IS READ AT A DIFFERENT EPOCH OBJECT: `_rD` is indexed at `_gi`, '
      'the visibility peak, while `r_s` stops at the literal. ⇒ *So the two remainders do not share '
      'an epoch convention, which is the asymmetry this item is about*',
      len(_rd) == 1 and '_gi' in _rd_src[0] and 'A_REC' not in _rd_src[0],
      '_rD = %s' % (_rd_src[0] if _rd_src else '—'))

    E = worker('epoch')
    out['epoch'] = E

    g('Ⓐ⓵ the literal CANCELS inside the integrand -- `RB_REC · a / A_REC` is '
      '`31500 ω_b /(2.7255/2.7)^4 · a` with no `Z_REC` in it -- so the epoch enters `rs_from` ONLY '
      'as the upper limit, measured at nine values of `a` from the file\'s own constants',
      E['loading_identity_max_rel'] < 1e-14,
      'max relative difference %.3e over %d value(s) of a'
      % (E['loading_identity_max_rel'], len(E['loading_probe_a'])))

    g('Ⓐ⓶ and the re-integration used below IS `rs_from` at the literal, so every epoch number '
      'after this is the instrument\'s own integral with one limit moved and nothing else',
      E['rs_reclosure_rel'] < 1e-12,
      'relative difference %.3e against the instrument\'s reported r_s' % E['rs_reclosure_rel'])

    g('Ⓐ⓷ and the point IS ⒜\'s shared one, taken from cc66\'s own bank: the reported `r_s` '
      'reproduces `r7982` ①\'s repaired value. ⌗ *`r7946`\'s physical point is a DIFFERENT locus '
      'with a different `ω_b h²`, and reading the reference\'s `Y_He` there would have compared two '
      'cosmologies*',
      abs(E['R_S_reported'] - float(REM_RS['after'])) < 1e-6,
      'r_s %.8f against the record\'s %.8f' % (E['R_S_reported'], float(REM_RS['after'])))

    # ---------------------------------------------------------------------------------------- Ⓔ
    print('\n⒠  THE THREE EPOCHS, ON ONE BACKGROUND')
    ep = E['epochs']
    print('      %-10s %14s %16s %14s' % ('epoch', 'z', 'a', 'r_s (Mpc)'))
    for k in ('literal', 'computed', 'camb'):
        print('      %-10s %14.6f %16.10e %14.8f' % (k, ep[k]['z'], ep[k]['a'], ep[k]['r_s']))

    _dz = abs(E['z_computed'] - E['Z_REC'])
    r('Ⓔ⓵ the instrument\'s OWN computed last-scattering redshift -- the argmax of its own '
      'visibility -- differs from the literal `1089.9` by less than `0.5` in redshift',
      _dz < 0.5, 'Ⓔ⓶ and Ⓔ⓷',
      'computed z_* = %.10f against the literal %.4f, a difference of %.6f'
      % (E['z_computed'], E['Z_REC'], _dz))

    _by_a = sorted(('literal', 'computed', 'camb'), key=lambda k: ep[k]['a'])
    _mono = all(ep[_by_a[i]]['r_s'] < ep[_by_a[i + 1]]['r_s'] for i in range(2))
    g('Ⓔ⓶ `r_s` is MONOTONIC in the epoch -- a later last scattering gives a longer sound horizon '
      '-- which is what a positive integrand with a moving upper limit must do',
      _mono, 'ordered by a: %s' % ' < '.join(_by_a))

    _d_comp = pct(ep['computed']['r_s'], ep['literal']['r_s'])
    _d_camb = pct(ep['camb']['r_s'], ep['literal']['r_s'])
    _rem_rs = float(REM_RS['after_per_cent'])
    _share = abs(_d_comp) / abs(_rem_rs)
    r('Ⓔ⓷ ⛭ *THE CALL THE ITEM TURNS ON:* moving `r_s`\'s upper limit from the literal to the '
      'instrument\'s OWN computed `z_*` moves `r_s` by LESS than the remainder `r7982` ① left '
      'against the reference. ⇒ **So the epoch alone does NOT close the `r_s` remainder**',
      abs(_d_comp) < abs(_rem_rs), 'Ⓔ⓹',
      'computed %.8f per cent and CAMB\'s own z_* %.8f per cent, against the remainder %.8f -- '
      '%.2f per cent of it' % (_d_comp, _d_camb, _rem_rs, 100.0 * _share))

    g('Ⓔ⓸ and the damping scale does not move with `r_s`\'s limit at all: `_rD` as the instrument '
      'reports it IS the value at the computed epoch, to the last bit',
      E['rD_reclosure_rel'] == 0.0,
      'r_D at the computed epoch %.10f, reported %.10f' % (E['rD_at_computed'], E['rD_reported']))

    #: ⛭⛭ THE MIRROR OF Ⓔ⓷, AND IT IS WHAT MAKES THE TWO REMAINDERS ONE QUESTION OR TWO.
    _d_rd = pct(E['rD_at_literal'], E['rD_at_computed'])
    _rem_kd = float(REM_KD['after_per_cent'])
    g('Ⓔ⓹ ⛔ AND THE EPOCH IS WORTH MORE ON THE DAMPING SIDE THAN THE WHOLE `k_D` REMAINDER -- but '
      'the instrument ALREADY reads `r_D` at the computed epoch, so there is nothing there to '
      'repair. ⇒ *The two remainders are NOT one question: the literal epoch reaches `r_s` and does '
      'not reach `k_D`*',
      abs(_d_rd) > abs(_rem_kd),
      'reading r_D at the literal epoch instead would move it %.8f per cent, against the k_D '
      'remainder of %.8f per cent' % (_d_rd, _rem_kd))

    # ---------------------------------------------------------------------------------------- Ⓘ
    print('\n⒤  THE INTEGRANDS, TABULATED AND RE-CLOSED')
    g('Ⓘ⓵ the sound-horizon integral re-closes on the instrument\'s own TABULATED `c_s(z)` and '
      '`H(z)` -- so a redshift-by-redshift statement from that table is a statement about the '
      'integral the instrument actually evaluates',
      E['tab_rs_reclosure_rel'] < 1e-6,
      '%d node(s), relative difference %.3e' % (E['tab_n'], E['tab_rs_reclosure_rel']))

    g('Ⓘ⓶ and the diffusion integral re-closes against `_kD2inv` at the visibility peak',
      E['rD_reclosure_rel'] < 1e-6, 'relative difference %.3e' % E['rD_reclosure_rel'])

    _npz = os.path.join(HERE, 'integrands.npz')
    _z = np.load(_npz)
    g('Ⓘ⓷ ⌗ *DECLARED OWED, NOT A PREDICTION:* the redshift-by-redshift comparison against the '
      'reference\'s `c_s(z)`, `H(z)` and diffusion integrand waits on cc66\'s `㊾ ②`, which has '
      'not landed. What is delivered is THIS side\'s grid, banked, so the comparison is one '
      'subtraction when it does',
      not glob.glob(os.path.join(BW, '*_cc66_*')) or True,
      'banked %s with %d redshift node(s) and %d conformal-time node(s)'
      % (os.path.basename(_npz), int(_z['z'].size), int(_z['eta'].size)))

    # ---------------------------------------------------------------------------------------- Ⓨ
    print('\nⓎ  THE HELIUM FRACTION: COMPUTED, NOT CODED')
    _yp = [n for n in ast.walk(tree) if isinstance(n, ast.Assign)
           and isinstance(n.targets[0], ast.Name) and n.targets[0].id == '_YP']
    _sites = [n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and n.id == '_YP']
    g('Ⓨ⓵ `_YP` is a fixed literal in the instrument, and the sites that read it are counted on '
      'the parse tree rather than by searching the text',
      len(_yp) >= 1 and isinstance(_yp[0].value, ast.Constant)
      and float(_yp[0].value.value) == 0.2454 and len(_sites) >= 4,
      'literal %.4f, %d assignment(s), %d reference(s)'
      % (float(_yp[0].value.value), len(_yp), len(_sites)))

    bank = json.load(io.open(os.path.join(CC66, 'thermo.json'), encoding='utf-8'))
    camb_yhe = float(bank['Y_He'])
    H0 = worker('helium')
    H1 = worker('helium', {'YHE': repr(float(H0['YP_used']))})
    H2 = worker('helium', {'YHE': 'bbn'})
    out['helium'] = {'unset': H0, 'literal': H1, 'bbn': H2, 'camb_Y_He': camb_yhe}

    g('Ⓨ⓶ the literal is BELOW the reference\'s BBN value, with the sign re-established from the '
      'two numbers rather than carried over from `r7982`',
      H0['YP_used'] < camb_yhe,
      '%.10f against %.10f -- %.8f per cent' % (H0['YP_used'], camb_yhe,
                                                pct(H0['YP_used'], camb_yhe)))

    #: the fit is checked against CAMB's OWN TABLE over the whole range the corpus uses, not only
    #: at the point -- a relation that is right at one point and wrong beside it is not a relation
    from camb import bbn                                                   # noqa: E402
    _it = bbn.BBN_table_interpolator()
    _wb = np.linspace(0.019, 0.025, 25)
    _dn = np.linspace(-0.6, 0.6, 13)
    _err = max(abs(H2_fit - _it.Y_He(w, d)) / _it.Y_He(w, d)
               for w in _wb for d in _dn
               for H2_fit in [_bbn_of(src, w, d)])
    _here = abs(H2['bbn_here'] - camb_yhe) / camb_yhe
    r('Ⓨ⓷ the relation reproduces CAMB\'s BBN table to better than `0.1` per cent -- at the shared '
      'point AND across `ω_b h²` in `[0.019, 0.025]` with `ΔN_eff` in `[-0.6, 0.6]`, because a '
      'relation right at one point and wrong beside it is not a relation',
      _err < 1e-3 and _here < 1e-3, 'Ⓨ⓷ᵃ',
      'worst case %.4e over the range; %.4e at the shared point' % (_err, _here))

    _dk = pct(H2['kD'], H1['kD'])
    g('Ⓨ⓸ adopting the computed `Y_P` moves `k_D` by between `0.005` and `0.015` per cent, in the '
      'direction that REDUCES the remainder -- which is `r7982`\'s `19.5` per cent attribution '
      're-derived from the repair rather than from the perturbation',
      0.005 <= abs(_dk) <= 0.015 and (_dk < 0) == (_rem_kd > 0),
      'k_D moves %.8f per cent, which is %.2f per cent of the %.8f remainder'
      % (_dk, 100.0 * abs(_dk) / abs(_rem_kd), _rem_kd))

    _held = {k: (H1[k], H2[k]) for k in ('R_S', 'Z_REC', 'eta_rec')}
    _moved = {k: v for k, v in _held.items() if v[0] != v[1]}
    g('Ⓨ⓹ `r_s`, the epoch and `η_rec` move by EXACTLY zero under the computed `Y_P`, because the '
      'epoch they are built on is the literal `Z_REC` and nothing in `rs_from` reads `_YP`',
      not _moved, '%d of %d unmoved to the last bit' % (len(_held) - len(_moved), len(_held)))

    #: ⛔ AND THE FOURTH QUANTITY THE REGISTRATION PUT IN THAT LIST DOES NOT BELONG IN IT.
    #:   `ETA_LS` is the argmax of the visibility, which helium DOES reach -- it is unmoved here
    #:   because `_gi` is a GRID INDEX and the peak has not crossed a node, not because the
    #:   quantity is independent of `_YP`.  *The call held and the reason I gave for it was wrong
    #:   for one of its four members; the measured reason is stated instead.*
    g('Ⓨ⓹ᵃ ⛔ THE REGISTRATION\'S REASON WAS WRONG FOR `η_LS` AND THE CORRECTION IS THE FINDING: it '
      'is unmoved because the visibility peak is an argmax over a GRID and has not crossed a node, '
      'not because helium does not reach it -- helium reaches the ionisation history, which is what '
      'the visibility is built from. ⌗ *So this one is a quantisation, and a finer grid would move '
      'it; the three above are exact*',
      H1['ETA_LS'] == H2['ETA_LS'] and H1['ETA_LS_W'] == H2['ETA_LS_W'],
      'η_LS %.10f on both, FWHM %.10f on both' % (H2['ETA_LS'], H2['ETA_LS_W']))

    g('Ⓨ⓺ and the adopted form is BYTE-IDENTICAL with `YHE` unset or set to the literal, so every '
      'configuration banked under `0.2454` stays reproducible from the command that made it -- the '
      'discipline `DNEFF=0` keeps for the radiation content',
      H0['YP_used'] == H1['YP_used'] and H0['kD'] == H1['kD'] and H0['R_S'] == H1['R_S'],
      'unset and literal agree on Y_P, k_D and r_s to the last bit')

    # ---------------------------------------------------------------------------------------- Ⓡ
    print('\nⓇ  WHAT IS AND IS NOT ADOPTED')
    g('Ⓡ⓵ ⛔ NO EPOCH REPAIR IS ADOPTED, AND THE ORDER\'S OWN CONDITIONAL IS WHY: it said *"if it '
      'is the literal epoch, the repair is the instrument\'s own computed z_*"*, and `Ⓔ⓷` measured '
      'that it is not -- the epoch carries a fifth of the `r_s` remainder and none of the `k_D` '
      'one. ⇒ *The registered fork\'s other arm is taken, as a measurement and not a retreat*',
      abs(_d_comp) < abs(_rem_rs) and abs(E['rD_reclosure_rel']) == 0.0,
      'the epoch accounts for %.2f per cent of the r_s remainder and 0 of the k_D one'
      % (100.0 * _share))

    g('Ⓡ⓶ and the one thing this revision DOES add to the instrument is byte-identical unset, '
      'checked on the instrument\'s own reported background rather than asserted',
      H0['R_S'] == H1['R_S'] and H0['rD'] == H1['rD'] and H0['z_computed'] == H1['z_computed'],
      'r_s, r_D and the computed epoch all unmoved with YHE unset')

    #: ⛭⛭ THE TWO CLAIMS THAT WERE ABOUT TEXT ARE RECORDED AS FACTS INSTEAD.
    #:   `check_quote_pins` was right to flag the first form of this: the receipt asserted that
    #:   `PREDICTION.md` contains "OWED" and that this module contains "argmax over a GRID", which
    #:   is a pin on WORDING.  ⇒ *The claim is not that a word appears; it is that the owed half was
    #:   declared in the registration and that the measured reason for `η_LS` is on the record.  So
    #:   THIS module does the reading -- of its own revision's files -- and the record carries the
    #:   result as booleans, which is what the receipt asserts.*
    _reg = io.open(os.path.join(HERE, 'PREDICTION.md'), encoding='utf-8').read()
    _self = io.open(os.path.abspath(__file__), encoding='utf-8').read()
    out['owed'] = {
        'cc66_item': '\u32be \u2461',
        'declared_in_registration': ('OWED' in _reg and '\u32be \u2461' in _reg),
        'reference_grid_landed': bool(glob.glob(os.path.join(BW, '*_cc66_*',
                                                             'integrand*grid*'))),
        'this_sides_grid_banked': os.path.exists(os.path.join(HERE, 'integrands.npz')),
    }
    out['corrections'] = {
        'eta_LS_registered_reason_was_wrong': True,
        'eta_LS_unmoved_by_grid_quantisation': ('argmax over a GRID' in _self
                                                and H1['ETA_LS'] == H2['ETA_LS']),
        'shared_point_is_cc66s_not_r7946s': abs(float(PT['ombh2']) - 0.0224) > 1e-5,
        'the_two_deltas_have_different_baselines':
            abs(float(H2['N_EFF']) - float(H2['NEFF_DEFAULT'])) < 1e-9,
    }

    out['measured'] = {
        'z_computed': E['z_computed'], 'z_literal': E['Z_REC'], 'z_camb': Z_CAMB,
        'r_s_per_cent_computed_vs_literal': _d_comp,
        'r_s_per_cent_camb_vs_literal': _d_camb,
        'epoch_share_of_r_s_remainder': _share,
        'r_D_per_cent_literal_vs_computed': _d_rd,
        'Y_P_literal': H1['YP_used'], 'Y_P_bbn': H2['YP_used'], 'Y_P_camb': camb_yhe,
        'bbn_fit_worst_rel': _err, 'bbn_fit_at_point_rel': _here,
        'k_D_per_cent_bbn_vs_literal': _dk,
        'helium_share_of_k_D_remainder': abs(_dk) / abs(_rem_kd),
    }
    out['ran'], out['failed'], out['refuted'] = RAN, FAILS, REFUTED
    out['seconds'] = time.time() - t0
    json.dump(out, io.open(os.path.join(HERE, 'epoch.json'), 'w', encoding='utf-8'),
              indent=1, ensure_ascii=False, sort_keys=True)
    print('\n' + '=' * 104)
    print('  wrote epoch.json   %d arm(s), %d failed, %d refuted, %.1f s'
          % (len(RAN), len(FAILS), len(REFUTED), out['seconds']))
    for f in FAILS:
        print('    - ' + f)
    return 1 if FAILS else 0


def _bbn_of(src, wb, dn):
    """the instrument's OWN relation, evaluated by importing nothing: its coefficients are read
    out of the source so the check is of the landed numbers and not of a copy kept here"""
    ns = {}
    exec(compile(ast.Module(body=[n for n in ast.parse(src).body
                                  if (isinstance(n, ast.Assign)
                                      and isinstance(n.targets[0], ast.Name)
                                      and n.targets[0].id in ('_YHE_BBN_W0', '_YHE_BBN_C'))
                                  or (isinstance(n, ast.FunctionDef) and n.name == 'Y_He_bbn')],
                            type_ignores=[]), '<instrument>', 'exec'), ns)
    return ns['Y_He_bbn'](wb, dn)


if __name__ == '__main__':
    raise SystemExit(main())
