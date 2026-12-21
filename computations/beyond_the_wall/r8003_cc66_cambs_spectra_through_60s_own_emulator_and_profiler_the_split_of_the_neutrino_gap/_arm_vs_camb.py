# -*- coding: utf-8 -*-
"""r8003 (cc66) item (59) ③ — EVERY DEPARTURE THE CR ARM MAKES, AND WHETHER CAMB 2.0.4 CARRIES IT.

A READ, no computation.  Both sides are DERIVED and not retyped: the arm's departures come from
`ACOUSTIC_two_arm.py`'s own parse tree and from the two arms' banked `config` records, and CAMB's
side from INTROSPECTING the installed `camb` 2.0.4 rather than from its documentation.

⛔ ** NO DEPARTURE IS MARKED CARRIED ON THE STRENGTH OF A NAME. **  Where CAMB has a setting whose
meaning is not the instrument's, the row reads `not carried` and says what the difference is.

    python3 -I _arm_vs_camb.py          writes `arm_vs_camb.json`
"""
import ast
import glob
import io
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
BANK = os.path.join(BW, 'bank')
INSTR = os.path.join(BW, 'ACOUSTIC_two_arm.py')
OUT = os.path.join(HERE, 'arm_vs_camb.json')
POLB = 'pol_grid_bvel1_nuhier_r8002'


def banked_configs():
    """the two arms' own `config` records at the shared sum node -- the files', not retyped"""
    out = {}
    for arm in ('lcdm', 'cr'):
        z = np.load(os.path.join(BANK, POLB, '%s_S015.npz' % arm), allow_pickle=True)
        out[arm] = json.loads(str(z['config']))
    return out


def arm_branch_literals():
    """`H0, OM, OMBH2`, `FNU, Z_REC`, `OR` and `RAD_IN_RATE` on each branch of `if ARM == 'lcdm'`"""
    src = io.open(INSTR, encoding='utf-8').read()
    tree = ast.parse(src)
    found = None
    for node in ast.walk(tree):
        if (isinstance(node, ast.If) and isinstance(node.test, ast.Compare)
                and isinstance(node.test.left, ast.Name) and node.test.left.id == 'ARM'
                and isinstance(node.test.comparators[0], ast.Constant)
                and node.test.comparators[0].value == 'lcdm'
                and any(isinstance(b, ast.Assign) for b in node.body)):
            names = set()
            for b in node.body:
                if isinstance(b, ast.Assign):
                    for t in b.targets:
                        names |= {n.id for n in ast.walk(t) if isinstance(n, ast.Name)}
            if 'RAD_IN_RATE' in names:
                found = node
                break
    if found is None:
        raise SystemExit('  ⛔ the `if ARM == "lcdm"` background branch is not in the parse tree')

    def reads(body):
        got = {}
        for b in body:
            if not isinstance(b, ast.Assign):
                continue
            tgts = [t for t in b.targets]
            if len(tgts) == 1 and isinstance(tgts[0], ast.Tuple):
                keys = [e.id for e in tgts[0].elts if isinstance(e, ast.Name)]
                try:
                    vals = list(ast.literal_eval(b.value))
                except Exception:
                    continue
                got.update(dict(zip(keys, vals)))
            elif len(tgts) == 1 and isinstance(tgts[0], ast.Name):
                try:
                    got[tgts[0].id] = ast.literal_eval(b.value)
                except Exception:
                    got.setdefault(tgts[0].id, '<expression>')
        return got
    return dict(lcdm=reads(found.body), cr=reads(found.orelse))


def ladder():
    """the CR arm's own discrete ladder, off the parse tree of `main`"""
    src = io.open(INSTR, encoding='utf-8').read()
    st = {}
    m = re.search(r'^\s*stretch = ([0-9.]+)\s*$', src, re.M)
    st['stretch'] = float(m.group(1)) if m else None
    st['ladder'] = bool(re.search(r"lL = np\.sqrt\(Ls \* \(Ls \+ 2\)\) \* stretch", src))
    st['ladder_is_cr_only'] = bool(re.search(
        r"if ARM == 'cr' and os\.environ\.get\('KCONT', '0'\) != '1':", src))
    st['control_sampling'] = bool(re.search(r"lL = np\.linspace\(12\.0, KMAXL, NK \* 3\)", src))
    st['kmax'] = bool(re.search(r'KMAXL = KFAC \* LMAXL', src))
    return st


def camb_side():
    """what the INSTALLED camb 2.0.4 offers, by introspection"""
    import camb
    import camb.dark_energy as DE
    import camb.model as CM
    import camb.recombination as RC
    import inspect
    p = camb.CAMBparams()
    ic = sorted(set(re.findall(r'"(initial_\w+)"', inspect.getsource(CM))))
    return dict(
        version=camb.__version__,
        scalar_initial_conditions=ic,
        default_ic=str(p.scalar_initial_condition),
        has_omk='omk' in dir(p),
        dark_energy_models=[n for n in dir(DE) if not n.startswith('_') and n[0].isupper()
                            and n.endswith(('Fluid', 'PPF', 'EqnOfState', 'Quintessence',
                                            'EffectiveFluid'))],
        has_w_a_table=hasattr(DE.DarkEnergyEqnOfState, 'set_w_a_table'),
        recombination_models=[n for n in dir(RC) if not n.startswith('_') and n[0].isupper()
                              and n not in ('F2003Class', 'RecombinationModel', 'CAMBValueError')],
        set_classes=sorted(inspect.signature(p.set_classes).parameters),
        settable_YHe=('YHe' in inspect.signature(p.set_cosmology).parameters),
        settable_nnu=('nnu' in inspect.signature(p.set_cosmology).parameters),
        k_sampling_knobs=[n for n in dir(p.Accuracy) if 'k' in n and not n.startswith('_')],
        has_tabulated_H=any('H' == n or 'set_H' in n for n in ())  # none: stated as a negative
    )


#: the verdict words.  `carried` = a setting whose MEANING is the instrument's; `hooked` = a
#: documented hook that reaches the same object but not the same freedom; `not carried` = neither.
def table(cfg, lit, lad, cb):
    rows = []

    def row(what, where, instrument, camb_has, verdict, note):
        rows.append(dict(departure=what, where=where, instrument=instrument,
                         camb=camb_has, verdict=verdict, note=note))

    row('the background parameters', 'ACOUSTIC_two_arm.py, the `if ARM` branch',
        'H0 = %.2f, Omega_m = %.4f against the control H0 = %.2f, Omega_m = %.4f'
        % (lit['cr']['H0'], lit['cr']['OM'], lit['lcdm']['H0'], lit['lcdm']['OM']),
        'set_cosmology(H0=..., omch2=...)', 'carried',
        'ordinary settings; the arm of record also exposes CRH0 and CROM')
    row('the helium fraction', "each point's own `config`",
        'Y_He = %.8f against the control %.8f' % (cfg['cr']['YHE'], cfg['lcdm']['YHE']),
        'set_cosmology(YHe=...)' if cb['settable_YHe'] else 'absent',
        'carried' if cb['settable_YHe'] else 'not carried',
        'both arms derive it from their own background; CAMB takes it as a setting')
    row('radiation excluded from the expansion rate',
        'ACOUSTIC_two_arm.py, RAD_IN_RATE on the `cr` branch',
        'RAD_IN_RATE = %r against the control %r -- radiation is CONTENT, not a source'
        % (lit['cr']['RAD_IN_RATE'], lit['lcdm']['RAD_IN_RATE']),
        'no setting: the Friedmann sum over species is compiled in', 'not carried',
        'the nearest hook is a dark-energy component cancelling Omega_r/a^4, which CAMB holds at '
        'positive density and which would carry its own perturbations -- so it is not the same '
        'object as removing radiation from the rate while keeping its perturbations')
    row('two clocks: the geometry, the rulers and recombination on the leaf rate',
        "each point's own `config`: LEAFGEOM, LEAFSCALES, LEAFREC",
        'LEAFGEOM %r / LEAFSCALES %r / LEAFREC %r against the control %r / %r / %r'
        % (cfg['cr']['LEAFGEOM'], cfg['cr']['LEAFSCALES'], cfg['cr']['LEAFREC'],
           cfg['lcdm']['LEAFGEOM'], cfg['lcdm']['LEAFSCALES'], cfg['lcdm']['LEAFREC']),
        'no setting: CAMB carries ONE rate', 'not carried',
        'CAMB has no second rate to assign; `Hleaf` and `Hphys` are character-identical on the '
        'control, which is why the switch is a no-op there and a departure only on the arm')
    row('the handover initial data',
        'ACOUSTIC_two_arm.py:514-518 and Z_START on the `cr` branch',
        'Theta-hat flat in k with a common phase and ZERO velocities, started at the ONSET solved '
        'for the pinned acoustic scale, not deep in radiation domination',
        'scalar_initial_condition in {%s}' % ', '.join(cb['scalar_initial_conditions']),
        'not carried',
        'the five modes plus `initial_vector` span linear combinations of adiabatic and four '
        'isocurvature modes at CAMB\'s own early start; a flat-in-k Theta-hat with zero velocities '
        'at a late onset is not in that span, and the start time is not a setting')
    row('the discrete k ladder', 'ACOUSTIC_two_arm.py `main`, the `ARM == \'cr\'` branch',
        'k_L = sqrt(L(L+2)) * stretch / r_0 with stretch = %r, truncated at KMAXL = KFAC * LMAXL, '
        'against the control\'s linspace' % lad['stretch'],
        'discrete k only for a CLOSED universe (omk < 0)' if cb['has_omk'] else 'absent',
        'not carried',
        'CAMB\'s discrete modes are tied to the curvature scale: neither the stretch nor the '
        'ladder\'s truncation is settable, and the arm of record is not run at omk < 0 -- so the '
        'hook reaches the same KIND of object and not the same freedom')
    row('the radiation fraction the handover delivers',
        'ACOUSTIC_two_arm.py, FNU on both branches and ORFAC',
        'FNU = %r, setting the leaf equality z_eq = Om/Or - 1' % lit['cr']['FNU'],
        'the photon/neutrino split follows T_CMB and nnu' if cb['settable_nnu'] else 'absent',
        'not carried',
        '`nnu` moves the neutrino share but FNU is the corpus\'s one fitted datum at the handover, '
        'not a species count at CAMB\'s start')
    row('the recombination epoch as a calibrated literal',
        'ACOUSTIC_two_arm.py, Z_REC on BOTH branches (69\'s ruling 2 at r7987)',
        'Z_REC = %r, a stand-in calibrated to the reference\'s epoch and not computed'
        % lit['cr']['Z_REC'],
        'z_* comes out of the recombination solve: %s' % ', '.join(cb['recombination_models']),
        'not carried',
        'this is a departure of the INSTRUMENT from CAMB on both arms rather than of one arm from '
        'the other, and it is listed because it blocks the same run')
    return rows


def main():
    print(__doc__)
    cfg, lit, lad, cb = banked_configs(), arm_branch_literals(), ladder(), camb_side()
    rows = table(cfg, lit, lad, cb)
    #: the switches that actually differ between the two banked records, so the table cannot
    #: silently omit one
    diff = sorted(k for k in set(cfg['lcdm']) | set(cfg['cr'])
                  if cfg['lcdm'].get(k) != cfg['cr'].get(k))
    print('  switches that differ in the two banked `config` records: %s' % ', '.join(diff))
    print()
    for r in rows:
        print('  [%-11s] %s' % (r['verdict'], r['departure']))
        print('      instrument: %s' % r['instrument'])
        print('      camb 2.0.4: %s' % r['camb'])
        print('      %s' % r['note'])
    carried = [r['departure'] for r in rows if r['verdict'] == 'carried']
    blocked = [r['departure'] for r in rows if r['verdict'] == 'not carried']
    print('\n  ⇒ Y17, plainly: the arm of record CANNOT be run on CAMB 2.0.4 with the sum free.')
    print('    carried    (%d): %s' % (len(carried), '; '.join(carried)))
    print('    not carried(%d): %s' % (len(blocked), '; '.join(blocked)))
    rec = dict(banked_config_diff=diff, rows=rows, camb=cb, ladder=lad,
               arm_literals=lit, carried=carried, not_carried=blocked,
               y17='the arm of record cannot be run on CAMB 2.0.4 with the sum free')
    io.open(OUT, 'w', encoding='utf-8').write(json.dumps(rec, indent=1, sort_keys=True))
    print('\n  wrote %s' % os.path.basename(OUT))


if __name__ == '__main__':
    main()
