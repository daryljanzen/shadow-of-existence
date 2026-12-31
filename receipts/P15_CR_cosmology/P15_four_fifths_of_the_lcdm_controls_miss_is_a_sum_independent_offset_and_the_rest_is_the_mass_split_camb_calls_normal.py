#!/usr/bin/env python3
# COMPUTES: nothing
r"""r8026 (60) — the `lcdm` control's `+56.501` meV miss is four fifths Σ-INDEPENDENT, and what
dependence on Σ there is comes from a mass split the two codes do not share.

** THE CLAIM, IN ONE SENTENCE. **  `r8025` (69) reasons FROM *"a residual that small can only double
a limit through its dependence on Σ"*; read through cc66's own `_limit.py` with δ's Σ-dependence
removed and everything else left as built, the limit still lands at `92.108` meV against the δ = 0
control's `46.289`, so **`81.1` per cent of the displacement is carried by a δ that does not depend
on Σ at all** -- and the Σ-dependence that remains is, at the one ladder node inside the crossing
region, `79.5` per cent closed by giving CAMB the DEGENERATE split the instrument's own
`HY_of = (MNU / 3) · a / T_nu0` codes instead of the `normal` one `_live.solve` hands it.

⛔ ** THIS RECEIPT PINS NO PARAMETER. **  `COMPUTES: nothing`.  Every arm below asserts either a fact
about a SOURCE TREE (which argument a call passes, how a switch is defined, which bins a mask can
reach) or an internal consistency of the JSON this revision wrote beside it.  It reads no limit off
the instrument and re-solves nothing.

⚠ ** WHAT THIS RECEIPT DELIBERATELY DOES NOT IMPORT. **  `_limit`, `model3`, `model6` and `_live`
all require `POL_DIR` / `PPGRID` to point at `r8002_60_*/_legs/repaired`, which is a DERIVED
assembly farm excluded by `.gitignore` -- the exact class that reddened `r7916`'s receipt at CI
where the data is present locally.  So the arms below read the tracked SOURCE banks and this
revision's own committed JSON, and never the farm.

⚠ ** THE HEDGE THAT IS LOAD-BEARING IS IN THE STEM.  **  `Ⓓ` establishes WHOSE cut removes the early
ISW rise before any arm describes it.  The likelihood is not the cutter: it carries all 613 bins from
`ℓ = 30`, 42 of them entirely below `ℓ = 100`.  The cutter is the emulator bank's own `ls` ladder and
`model3.py:272`'s finiteness mask.  A receipt that said "there is no bin below 100" would be asserting
of the DATA what is true of the BANK.
"""
import ast
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
BANK = os.path.join(BW, 'bank')
INSTR = os.path.join(BW, 'ACOUSTIC_two_arm.py')
R26 = glob.glob(os.path.join(BW, 'r8026_60_*'))
R23 = glob.glob(os.path.join(BW, 'r8023_cc66_*'))
R05 = glob.glob(os.path.join(BW, 'r8005_cc66_*'))
R42 = glob.glob(os.path.join(BW, 'r7842_60_*'))

# ** The collector is named `fails`, not `_FAILED`: `corpus/acting_check.py` recognises
#   `fail\w*\.append\(` with a non-constant exit, and a leading underscore kills the word boundary.
fails = []
_RAN = []


def arm(name, ok, detail=''):
    print('  %s %s%s' % ('PASS' if ok else 'FAIL', name, ('   [%s]' % detail) if detail else ''))
    _RAN.append(name)
    if not ok:
        fails.append(name)


def src(path):
    return io.open(path, encoding='utf-8', errors='replace').read()


def jload(path):
    return json.load(io.open(path, encoding='utf-8'))


def main():
    print('r8026 (60): the miss is four fifths sum-independent, and the rest is the mass split')
    if not (R26 and R23 and R05 and R42):
        arm('Ⓩ the revisions this receipt reads are present', False,
            'r8026 %d r8023 %d r8005 %d r7842 %d' % (len(R26), len(R23), len(R05), len(R42)))
        return 1
    r26, r23, r05, r42 = R26[0], R23[0], R05[0], R42[0]

    # ---------------------------------------------------------------- Ⓐ the stencil is at Σ = 0
    dj = jload(os.path.join(r23, 'delta_lcdm.json'))
    pts = dj['points']
    dirs = [k for k, v in pts.items() if v['off']]
    at_zero = [k for k in dirs if float(pts[k]['sum']) == 0.0]
    arm('Ⓐ① every direction point of the construction sits at Σ = 0, so g and h carry no Σ',
        len(dirs) == 8 and len(at_zero) == 8,
        '%d direction point(s), %d of them at Σ = 0' % (len(dirs), len(at_zero)))
    #: ⇒ this is what makes R_inst(Σ) - R_camb(Σ) == base_c(Σ) - base_c(0) an IDENTITY and not an
    #:   approximation, so ① measures one vector and not two.
    base_tags = sorted(k for k, v in pts.items() if not v['off'])
    arm('Ⓐ② the lcdm base ladder is the six SUM6 nodes and carries neither of 60`s new sums',
        base_tags == ['S000', 'S006', 'S015', 'S030', 'S045', 'S060'],
        ', '.join(base_tags))

    # ------------------------------------------------- Ⓑ the instrument's own split, off its tree
    tree = ast.parse(src(INSTR))
    #: ⚠ `HY_of` is assigned TWICE: once under `if NUHIER:` and once in the `else` branch's
    #:   `HQ = _HW = HG = HF = HY_of = None`.  The arm therefore counts the LIVE assignment -- the
    #:   one whose value is not `None` -- rather than asserting there is only one.
    hy = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == 'HY_of' for t in node.targets):
            hy.append(ast.unparse(node.value))
    live_hy = [h for h in hy if h.strip() != 'None']
    thirds = [h for h in live_hy if 'MNU / 3' in h.replace('MNU/3', 'MNU / 3')]
    arm('Ⓑ① the instrument gives every species MNU / 3: a DEGENERATE split, at every Σ',
        len(live_hy) == 1 and len(thirds) == 1,
        (thirds[0][:72] if thirds
         else ('%d HY_of assignment(s), %d of them live' % (len(hy), len(live_hy)))))
    #: ⇒ and `NUHIER` is the MOMENT hierarchy, not the MASS hierarchy: the label is two-to-one and
    #:   the register has been reading the split off it.
    #: the switch's own header is written in CAPITALS, so the window is matched case-insensitively
    doc = src(INSTR)
    i = doc.find('NUHIER')
    win = doc[i:i + 400].lower() if i > 0 else ''
    arm('Ⓑ② NUHIER names the species` own BOLTZMANN hierarchy, momentum-binned -- not the masses',
        i > 0 and 'boltzmann hierarchy' in win and 'momentum-binned' in win,
        'the switch`s own header at offset %d' % i)
    #: ⚠ the REFUSAL is asserted STRUCTURALLY, not by quoting the message another seat wrote: an
    #:   `if NUHIER:` whose body holds an `if` testing `NUFD`/`MNU` and raising `SystemExit`.  A
    #:   reworded message must not redden this, and a DELETED guard must.
    def refusal_guard_in_tree():
        for node in ast.walk(tree):
            if not (isinstance(node, ast.If) and isinstance(node.test, ast.Name)
                    and node.test.id == 'NUHIER'):
                continue
            for inner in ast.walk(node):
                if not isinstance(inner, ast.If):
                    continue
                names = {n.id for n in ast.walk(inner.test) if isinstance(n, ast.Name)}
                if not ({'NUFD', 'MNU'} <= names):
                    continue
                for leaf in ast.walk(inner):
                    if (isinstance(leaf, ast.Raise) and leaf.exc is not None
                            and 'SystemExit' in ast.unparse(leaf.exc)):
                        return True
        return False

    arm('Ⓑ③ and the instrument REFUSES NUHIER=1 at MNU == 0, so the zero node is forced massless',
        refusal_guard_in_tree(),
        'the guard read off the parse tree, not off its message')

    # ---------------------------------------------- Ⓒ what CAMB is handed, off cc66's own tree
    live = src(os.path.join(r05, '_live.py'))
    ltree = ast.parse(live)
    hier = set()
    for node in ast.walk(ltree):
        if isinstance(node, ast.Call) and getattr(node.func, 'attr', '') == 'set_cosmology':
            for kw in node.keywords:
                if kw.arg == 'neutrino_hierarchy':
                    hier.add(ast.unparse(kw.value).strip("'\""))
        if isinstance(node, ast.Call) and getattr(node.func, 'attr', '') == 'set_cosmology':
            if not any(kw.arg == 'nnu' for kw in node.keywords):
                hier.add('__no_nnu__')
    arm('Ⓒ① _live.solve hands CAMB neutrino_hierarchy = `normal` and passes no nnu',
        'normal' in hier and '__no_nnu__' in hier and
        not (hier - {'normal', '__no_nnu__'}), ', '.join(sorted(hier)))
    #: ⇒ `normal` against the instrument's degenerate split is the candidate ② tests; `no nnu`
    #:   is what puts CAMB at its own default N_eff, which ⓪ measured to be the instrument's 3.044.
    dn = [ast.unparse(n.value) for n in ast.walk(tree)
          if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == '_dneff'
                                               for t in n.targets)]
    arm('Ⓒ② DNEFF defaults to NEFF_DEFAULT - _n0_file, so the instrument`s own total IS 3.044',
        len(dn) == 1 and 'NEFF_DEFAULT - _n0_file' in dn[0], (dn[0] if dn else 'not found'))

    # ------------------------------------------- Ⓓ whose cut removes the early ISW rise
    #: ⚠ Ⓓ① asks whether the LIKELIHOOD is the cutter, and that is a question about its bin EDGES,
    #:   not about how its loader is spelt.  So it is read off the likelihood itself.  `score_ttteee`
    #:   needs no `POL_DIR`: it reads only the tracked `planck_tt_likelihood/data`.
    sys.path.insert(0, r42)
    for _p in (glob.glob(os.path.join(BW, 'r7853_cc66_*'))
               + glob.glob(os.path.join(BW, 'r7749_70_*'))):
        sys.path.insert(0, _p)
    import score_ttteee as SC                                                # noqa: E402
    low = int((SC.BIN_HI < 100).sum())
    arm('Ⓓ① the likelihood itself reaches well below ell = 100, so it is NOT what cuts the rise',
        int(SC.BIN_LO.min()) == 30 and low >= 40 and int(SC.NBIN) == 613,
        '%d bin(s) from ell %d, %d of them entirely under ell = 100'
        % (int(SC.NBIN), int(SC.BIN_LO.min()), low))
    m3 = src(os.path.join(r42, 'model3.py'))
    arm('Ⓓ② the 613 -> 555 mask is model3`s FINITENESS test, i.e. the BANK`s reach',
        'np.isfinite(rows).all(axis=0)' in m3)
    lad = None
    for d in ('pol_grid_bvel1_nuhier_r8002', 'pol_grid_bvel1_nufd_only_r8002'):
        p = os.path.join(BANK, d, 'lcdm_S000.npz')
        if os.path.exists(p):
            lad = np.asarray(np.load(p)['ls'], float)
            break
    arm('Ⓓ③ and the TRACKED bank`s own ell ladder starts at 100, so no bin below it survives',
        lad is not None and float(lad.min()) >= 100.0 - 1e-9,
        ('ell %.0f to %.0f, %d point(s)' % (lad.min(), lad.max(), lad.size))
        if lad is not None else 'no tracked lcdm_S000.npz found')

    # ------------------------------------------------- Ⓔ this revision's own numbers, consistent
    w = jload(os.path.join(r26, 'where.json'))
    cz = jload(os.path.join(r26, 'controls.json'))
    cs = jload(os.path.join(r26, 'cause.json'))
    camb = float(cz['camb_cmb_free']['crossing_meV'])
    lcdm = float(cz['lcdm_cmb_free']['crossing_meV'])
    arm('Ⓔ① the truncated grid reproduces cc66`s own two crossings on all thirteen nodes',
        abs(camb - float(cz['camb_cmb_free']['crossing_all13'])) < 5e-3 and
        abs(lcdm - float(cz['lcdm_cmb_free']['crossing_all13'])) < 5e-3,
        '%.3f and %.3f meV' % (camb, lcdm))
    feat = {}
    for n in ('frozen', 'band_peaks', 'band_tail'):
        p = os.path.join(r26, '_feat', '%s.json' % n)
        if os.path.exists(p):
            feat[n] = jload(p)
    fz = feat.get('frozen', {}).get('crossing_meV')
    arm('Ⓔ② frozen -- delta with NO dependence on Sigma -- still lands far above the control',
        fz is not None and camb < fz < lcdm and (fz - camb) / (lcdm - camb) > 0.5,
        ('%.3f meV, %.1f per cent of the displacement'
         % (fz, 100.0 * (fz - camb) / (lcdm - camb))) if fz is not None else 'frozen not read')
    #: ⇒ the clause `r8025` reasons FROM is the thing this arm tests, and it does not hold.
    arm('Ⓔ③ every band read shares the Sigma = 0 node exactly, because Delta(0) is zero',
        all(abs(feat[n]['nodes'][0]['total'] - feat['frozen']['nodes'][0]['total']) < 1e-9
            for n in feat) if 'frozen' in feat else False,
        '%d variant(s) read' % len(feat))
    rel = dict((float(r['sum']), (r['normal_rel'], r['degenerate_rel'])) for r in cs['matched'])
    ok06 = 0.06 in rel and rel[0.06][1] < 0.35 * rel[0.06][0]
    hi = [s for s in rel if s >= 0.15]
    okhi = all(abs(rel[s][1] - rel[s][0]) < 0.25 * rel[s][0] for s in hi)
    arm('Ⓔ④ the matched split closes most of the gap at Sigma = 0.06 and almost none above it',
        bool(ok06 and okhi and hi),
        '0.06: %.2f%% -> %.2f%%; %d node(s) at or above 0.15 move by under a quarter'
        % (100.0 * rel[0.06][0], 100.0 * rel[0.06][1], len(hi)) if 0.06 in rel else 'no 0.06 row')
    arm('Ⓔ⑤ and solve_h passed its own gate, so that comparison is the hierarchy argument alone',
        bool(cs['gate']['passed']) and float(cs['gate']['max_rel']) < 1e-12,
        'max relative difference per bin %.3e' % float(cs['gate']['max_rel']))
    lensh = max(abs(float(r['cos'])) for r in w['lensing_template'])
    arm('Ⓔ⑥ the peak smoothing by lensing carries at most a twentieth of Delta anywhere',
        lensh ** 2 < 0.05, 'worst share of |Delta|^2 = %.1f per cent' % (100.0 * lensh ** 2))

    # ------------------------------------------- Ⓟ every figure the INDEX row prints, pinned
    #: ⛭ ** EACH FIGURE BELOW IS DERIVED FROM A COMMITTED RECORD, NEVER RETYPED, ** so perturbing
    #:   the record turns its pin red.  `half` is half the last printed digit of the figure as the
    #:   row prints it, which is the tolerance `check_figures_pinned` asks for.
    nodes = dict((v, dict((round(n['sum'], 4), n)
                          for n in jload(os.path.join(r23, '_lim', '%s.json' % v))['nodes']))
                 for v in ('camb_cmb_free', 'lcdm_cmb_free'))
    zj = jload(os.path.join(r26, 'zero.json'))
    r83 = glob.glob(os.path.join(BW, 'r7983_cc66_*'))
    nsj = jload(os.path.join(r83[0], 'neutrino_settings.json')) if r83 else {}
    pk = dict((float(r['sum']), r) for r in cs['matched'])
    nsc0 = nodes['camb_cmb_free'][0.0]['NS']
    nsc2 = nodes['camb_cmb_free'][0.2]['NS']
    nsl0 = nodes['lcdm_cmb_free'][0.0]['NS']
    nsl2 = nodes['lcdm_cmb_free'][0.2]['NS']
    bp = feat.get('band_peaks', {}).get('crossing_meV')
    bt = feat.get('band_tail', {}).get('crossing_meV')
    grid = feat.get('frozen', {}).get('grid', [])

    #: ⛭ ONE COMPARISON PER FIGURE, each against the literal the row prints and a tolerance of half
    #:   its last printed digit, so `check_figures_pinned` can read the pin off this parse tree and a
    #:   perturbed record turns it red.  The left side of every one is DERIVED, never retyped.
    g0, g1, g2, g4, g5 = (grid + [None] * 6)[:6][0], (grid + [None] * 6)[1], \
        (grid + [None] * 6)[2], (grid + [None] * 6)[4], (grid + [None] * 6)[5]
    del g0
    nrel, drel = 100.0 * pk[0.06]['normal_rel'], 100.0 * pk[0.06]['degenerate_rel']
    closes, nsig, dsig = (100.0 * pk[0.06]['closes'], pk[0.06]['normal_maxsig'],
                          pk[0.06]['degenerate_maxsig'])
    shr = 100.0 * (fz - camb) / (lcdm - camb)
    pshr = 100.0 * (bp - fz) / (lcdm - fz)
    off = fz - bt
    pcg = 100.0 * (zj['ev_inst'] / zj['ev_cc66'] - 1.0)
    impl = 0.300 / float(nsj['ladder']['0.300']['omnuh2'])
    PINS = [
        ('46.289      the control`s crossing', camb, abs(camb - 46.289) <= 0.0005),
        ('102.790     the lcdm read`s crossing', lcdm, abs(lcdm - 102.790) <= 0.0005),
        ('92.108      frozen', fz, abs(fz - 92.108) <= 0.0005),
        ('102.317     band_peaks', bp, abs(bp - 102.317) <= 0.0005),
        ('89.503      band_tail', bt, abs(bt - 89.503) <= 0.0005),
        ('2.605       what band_tail takes off frozen', off, abs(off - 2.605) <= 0.0005),
        ('81.1        frozen`s share of the displacement, per cent', shr,
         abs(shr - 81.1) <= 0.05),
        ('95.6        band_peaks` share of the Sigma-dependence, per cent', pshr,
         abs(pshr - 95.6) <= 0.05),
        ('21.40       |Delta|/|R| at Sigma = 0.06, normal, per cent', nrel,
         abs(nrel - 21.40) <= 0.005),
        ('5.65        the same, degenerate, per cent', drel, abs(drel - 5.65) <= 0.005),
        ('79.5        how much the matched split closes, per cent', closes,
         abs(closes - 79.5) <= 0.05),
        ('0.0841      worst bin at Sigma = 0.06, normal, sigma', nsig,
         abs(nsig - 0.0841) <= 0.00005),
        ('0.0366      the same, degenerate, sigma', dsig, abs(dsig - 0.0366) <= 0.00005),
        ('93.14       the instrument`s own eV per omega_nu h^2', zj['ev_inst'],
         abs(zj['ev_inst'] - 93.14) <= 0.005),
        ('92.98510750 `r7983``s ladder mean, NOT the reference`s conversion (`r8028`)',
         zj['ev_cc66'], abs(zj['ev_cc66'] - 92.98510750) <= 0.000000005),
        ('0.166578    the per cent gap that figure implies, superseded by `r8028`',
         pcg, abs(pcg - 0.166578) <= 0.0000005),
        ('93.0408     what r7983`s OWN omnuh2 at Sigma = 0.300 implies', impl,
         abs(impl - 93.0408) <= 0.00005),
        # r8027 (69): the three n_s pins re-read off cc66's ladders after its backward-pass reseeding (0.96862, 0.96942, 0.97833 -> 0.96870, 0.96945, 0.97831); the compensation directions are unchanged.
        ('0.96870     camb_cmb_free`s n_s at Sigma = 0', nsc0, abs(nsc0 - 0.96870) <= 0.000005),
        ('0.97489     camb_cmb_free`s n_s at Sigma = 0.20', nsc2,
         abs(nsc2 - 0.97489) <= 0.000005),
        ('0.96945     lcdm_cmb_free`s n_s at Sigma = 0', nsl0, abs(nsl0 - 0.96945) <= 0.000005),
        ('0.97831     lcdm_cmb_free`s n_s at Sigma = 0.20', nsl2,
         abs(nsl2 - 0.97831) <= 0.000005),
        ('0.03        the grid`s second node', g1, abs(g1 - 0.03) <= 0.005),
        ('0.06        the grid`s third node', g2, abs(g2 - 0.06) <= 0.005),
        ('0.15        the grid`s fifth node', g4, abs(g4 - 0.15) <= 0.005),
        ('0.20        the grid`s last node', g5, abs(g5 - 0.20) <= 0.005),
    ]
    bad = [label.split()[0] for label, _got, ok in PINS if not ok]
    for label, got, ok in PINS:
        print('      %s %-62s read %s' % ('\u00b7' if ok else '\u2717', label, got))
    arm('\u24c5 every figure the INDEX row prints is derived from a committed record and matches',
        not bad, '%d pin(s), %d off' % (len(PINS), len(bad))
        + (('; ' + ', '.join(bad)) if bad else ''))
    print('\n  %d arm(s) ran, %d failed' % (len(_RAN), len(fails)))
    if fails:
        print('  FAILED: %s' % ', '.join(fails))
        return 1
    print('  [PASS] r8026 — the displacement is four fifths sum-independent, and the dependence '
          'that remains is a mass split the two codes do not share')
    return 0


if __name__ == '__main__':
    sys.exit(main())
