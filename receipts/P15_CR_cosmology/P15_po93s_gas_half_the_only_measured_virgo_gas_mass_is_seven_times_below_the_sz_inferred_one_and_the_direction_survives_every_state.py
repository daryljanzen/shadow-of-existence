#!/usr/bin/env python3
r"""r8020 (60) -- PO-93's GAS HALF, re-checked against the two papers published since r7495.

COMPUTES: nothing of the corpus's.  Every Virgo number is a quoted literature value with its
  source, or arithmetic on quoted values printed beside its inputs.
  INPUT  the instrument: r_HE out of P03 by `ast`, the same single copy r7484 and r7831 used
  INPUT  r7484's standing baryonic column: SZ-inferred gas 1.4-1.6e14 Msun, NO STATED APERTURE,
                         its total quoted "on a scale up to 2 times larger than the virial radius"
  INPUT  McCall+ 2024 (A&A 689 A113, arXiv:2401.17296) Sect. 4: a DIRECT X-ray deprojection,
                         M_gas(r<r200) = (1.98 +- 0.60)e13 Msun at r200 = 1.08 Mpc
  INPUT  Zhang+ 2026 (arXiv:2509.25317): 680 clusters stacked to 2 r200m ~ 4.5 Mpc, gas fraction
                         quoted only to r200m -- and the two objects affected by Virgo were REMOVED
  OUTPUT the bound re-run on the measured gas, the density slope the two gas figures would need to
         be one quantity, the direction in each admissible state of their difference, whether
         either paper opens the gate, whether the TERMINATES clause fires, and the three reaches

** THE ONLY MEASURED VIRGO GAS MASS IS 7.07 TO 8.08 TIMES BELOW THE SZ-INFERRED ONE THE BOUND WAS
   READ AGAINST, AND THE APERTURE CANNOT BE WHAT SEPARATES THEM -- it would need a density slope of
   alpha = 1.18 to 1.29 against a shallowest measured outskirt slope of 2.0.  So at least one of the
   two is not an enclosed gas mass. **

** AND THE DIRECTION r7484 FOUND SURVIVES EVERY ADMISSIBLE STATE OF THAT DIFFERENCE, 4 of 4 in all
   three, weakest margin 19 per cent -- so the row is not exposed by the tension this file finds.
   Substituting the MEASURED gas moves the violation from r7484's 19-33 per cent to 104-128. **

** THE GATE STAYS SHUT, 0 of 2, and both times on an APERTURE: Virgo's newest X-ray map quotes its
   mass at r200 = 1.08 Mpc, and the one measurement reaching past 2 r200m is a stack with Virgo
   removed.  The row's 1.2 Mpc is right, and it is right about the MASS: the same survey's SURFACE
   BRIGHTNESS reaches 11.8 deg against the 23.9-26.3 deg R0 subtends, but a detection is not a mass.
   Striking or narrowing the row is 69's; THE_REGISTER.md is untouched here. **
"""

import ast
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
_INSTR = os.path.join(ROOT, 'receipts', 'P03_SdS_slicing',
                      'P03_which_mass_sets_the_hubble_eddington_radius.py')
if not os.path.exists(_INSTR):
    sys.exit("FATAL: the PO-50/PO-93 instrument is not where this file expects it.\n"
             "  Do NOT rebuild r_HE here -- the row says the instrument half is BUILT.")


def _names(t):
    if isinstance(t, ast.Name):
        return [t.id]
    if isinstance(t, (ast.Tuple, ast.List)):
        return [x for e in t.elts for x in _names(e)]
    return []


def _load(path):
    """The instrument's constants and r_HE, by ast -- its module body prints and asserts."""
    tree = ast.parse(open(path, encoding='utf-8').read(), filename=path)
    want = ('G', 'c', 'Msun', 'Mpc', 'H0', 'OmL', 'Lam', 'alpha', 'f_b')
    keep = []
    for n in tree.body:
        if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef)):
            keep.append(n)
        elif isinstance(n, ast.Assign):
            nm = [x for t in n.targets for x in _names(t)]
            if nm and all(x in want for x in nm):
                keep.append(n)
    ns = {'__file__': path, '__name__': 'p03_instrument'}
    exec(compile(ast.Module(body=keep, type_ignores=[]), path, 'exec'), ns)   # noqa: S102
    return ns


_I = _load(_INSTR)
r_HE, Mpc, Msun, G, c, Lam, H0, OmL, f_b = (
    _I['r_HE'], _I['Mpc'], _I['Msun'], _I['G'], _I['c'], _I['Lam'],
    _I['H0'], _I['OmL'], _I['f_b'])

# ---------------------------------------------------------------- Virgo, every value quoted
# the four kinematic turnaround radii, unchanged from r7484
R0 = [('KKK18 (23 deg)', 7.8, 0.3), ('Shaya+ 2017 (NAM)', 7.3, 0.3),
      ('Karachentsev+ 2014', 7.2, 0.7), ('Kashibadze+ 2018', 7.0, 0.3)]

# r7484's baryonic column: SZ-INFERRED gas, NO STATED APERTURE, total quoted on a scale
# "up to 2 times larger than the virial radius"
M_GAS_SZ = (1.4e14, 1.6e14)
R_SZ_MPC = 3.4                  # the scale that total is quoted on, ~2 x r_vir
M_STAR = 1.5e13                 # photometric stars, "an order of magnitude below the gas"

# NEW AT r8020 -- McCall+ 2024 (A&A 689 A113), a DIRECT X-ray deprojection
M_GAS_X = 1.98e13               # M_gas(r < r200), Sect. 4
M_GAS_X_ERR_SECT4 = 0.60e13     # Sect. 4's uncertainty
M_GAS_X_ERR_ABSTR = 0.70e13     # the abstract's and the Conclusion's -- the paper differs from
                                # itself, and both are printed rather than one being chosen
R200_MCCALL = 1.08              # Mpc, "taken to be 1.08 Mpc (Urban et al., 2011)"
M_GAS_X_500 = 1.05e13           # M_gas(r < r500), Sect. 4
FGAS_MCCALL = (0.14, 0.19)      # "approximately 14-19% of the predicted total mass"

# the dynamical column, unchanged from r7484
M_DYN = (7.40e14, 8.00e14)

# the paper's own angular scale and the three radii it reports, for Ⓕ
KPC_PER_ARCMIN = 4.65           # Sect. 1
D_VIRGO_MPC = 15.8              # the distance r7831's angular restatement uses
R_SB_ARCMIN = 700               # Sect. 3.2, outermost surface-brightness radius, "~3 r200"
R_DEPROJ_ARCMIN = 300           # Sect. 3.2/4, the beta-model fit and the deprojection
SZ_DEEPEST_DEG = 8.0            # r7831: "the deepest existing SZ detection's ~8 deg"

# measured cluster-outskirt gas DENSITY slopes, for Ⓑ's comparison
#   (the shallowest end of what the outskirt literature reports; steeper only hurts the SZ side)
ALPHA_OUTSKIRT_SHALLOWEST = 2.0

SRC = {
    'R0': 'Kashibadze, Karachentsev & Karachentseva 2020, carrying KKK18, Shaya+ 2017, '
          'Karachentsev+ 2014, Kashibadze+ 2018',
    'SZ': 'Planck Int. XL (Virgo), as quoted by r7484 sample.py: "Planck SZ warm/hot gas, '
          'quoted as a range", no stated aperture',
    'X': 'McCall et al. 2024, A&A 689 A113 (arXiv:2401.17296), Sect. 4',
    'STACK': 'Zhang et al. 2026, arXiv:2509.25317, Abstract and Sects. 2.1, 5.4, 6',
}

RULE = '=' * 104


def bound(M_Msun):
    """The instrument's bound in Mpc for an enclosed mass in solar masses."""
    return r_HE(M_Msun) / Mpc


def main():
    bad = []

    # ----------------------------------------------------------------- Ⓥ① the instrument
    print(RULE)
    print('  Ⓥ① THE INSTRUMENT IS THE IMPORTED ONE, AND ITS OWN CONTROL IS RE-RUN')
    print(RULE)
    print(f'      r_HE and constants  <-  {os.path.relpath(_INSTR, ROOT)}  (by ast)')
    print(f'      H0 = {H0 * Mpc / 1e3:.0f} km/s/Mpc,  OmL = {OmL},  Lambda = {Lam:.4g} m^-2,  '
          f'f_b = {f_b}')
    M = 1e15
    sep = (1.0 / f_b) ** (1 / 3)
    assert abs(r_HE(M) / r_HE(M * f_b) - sep) < 1e-9
    print(f'      its control: f_b^(-1/3) = {sep:.3f} in radius, 1/f_b = {1 / f_b:.2f} in mass'
          f'  -> ok')
    print('  ⇒ PASS')

    # ----------------------------------------------------------------- Ⓐ the bound re-run
    print()
    print(RULE)
    print('  Ⓐ THE BARYON-ONLY BOUND WITH THE *MEASURED* GAS MASS IN PLACE OF THE INFERRED ONE')
    print(RULE)
    m_bary_sz = (M_GAS_SZ[0] + M_STAR, M_GAS_SZ[1] + M_STAR)
    m_bary_x = M_GAS_X + M_STAR
    b_sz = (bound(m_bary_sz[0]), bound(m_bary_sz[1]))
    b_x = bound(m_bary_x)
    b_dyn = (bound(M_DYN[0]), bound(M_DYN[1]))
    print(f'      {"baryonic column":46s} {"M [Msun]":>18s} {"bound r_HE(M) [Mpc]":>22s}')
    print(f'      {"SZ-inferred gas + stars  (r7484)":46s} '
          f'{m_bary_sz[0]:9.3e}-{m_bary_sz[1]:.3e} {b_sz[0]:10.2f}-{b_sz[1]:.2f}')
    print(f'      {"MEASURED X-ray gas (<r200) + stars":46s} '
          f'{m_bary_x:19.3e} {b_x:22.2f}')
    print(f'      {"dynamical  (two independent routes)":46s} '
          f'{M_DYN[0]:9.3e}-{M_DYN[1]:.3e} {b_dyn[0]:10.2f}-{b_dyn[1]:.2f}')
    print()
    print(f'      {"R0 source":22s} {"R0 [Mpc]":>11s} {"vs SZ bound":>13s} {"vs X-ray bound":>16s}'
          f' {"vs dyn bound":>14s}')
    ratios_x = []
    for lab, R, dR in R0:
        v_sz = R / b_sz[1]          # the GENEROUS SZ bound: largest baryonic mass
        v_x = R / b_x
        v_dyn = R / b_dyn[1]
        ratios_x.append(v_x)
        print(f'      {lab:22s} {R:6.1f} ± {dR:<3.1f} {v_sz:12.3f} {v_x:15.3f} {v_dyn:13.3f}')
    lo, hi = min(ratios_x), max(ratios_x)
    print()
    print(f'  ⇒ Ⓐ the observed radius exceeds the MEASURED-gas baryon-only bound in '
          f'{sum(1 for v in ratios_x if v > 1)} of {len(ratios_x)}, by '
          f'{(lo - 1) * 100:.0f} to {(hi - 1) * 100:.0f} per cent  '
          f'(violation factor {lo:.2f} to {hi:.2f})')
    print(f'     ⌗ r7484, on the SZ column, had 19 to 33 per cent.  A smaller baryonic mass gives a '
          f'SMALLER bound,')
    print(f'       so replacing an inferred gas mass with a measured one makes the violation '
          f'LARGER, not smaller.')
    if not all(v > 1 for v in ratios_x):
        bad.append('Ⓐ: the measured-gas bound is not violated in all four')

    # ----------------------------------------------------------------- Ⓑ the aperture check
    print()
    print(RULE)
    print('  Ⓑ CAN THE APERTURE ALONE RECONCILE THEM?  — the slope the two figures would need')
    print(RULE)
    ratio_lo = M_GAS_SZ[0] / M_GAS_X
    ratio_hi = M_GAS_SZ[1] / M_GAS_X
    r_ratio = R_SZ_MPC / R200_MCCALL
    # enclosed M_gas ~ r^(3-alpha)  =>  alpha = 3 - ln(massratio)/ln(radiusratio)
    a_lo = 3.0 - math.log(ratio_hi) / math.log(r_ratio)
    a_hi = 3.0 - math.log(ratio_lo) / math.log(r_ratio)
    print(f'      SZ-inferred gas / measured X-ray gas      {ratio_lo:.2f} to {ratio_hi:.2f}')
    print(f'      aperture ratio  {R_SZ_MPC} Mpc / {R200_MCCALL} Mpc{"":18s} {r_ratio:.2f}')
    print(f'      enclosed gas mass goes as r^(3-alpha), so the required DENSITY slope is')
    print(f'        alpha = {a_lo:.2f} to {a_hi:.2f}')
    print(f'      against the SHALLOWEST slope the cluster-outskirt literature reports, '
          f'alpha = {ALPHA_OUTSKIRT_SHALLOWEST:.1f}')
    ok_b = a_hi < 1.5
    print(f'  ⇒ Ⓑ the aperture CANNOT do all the work: it would need gas flatter than '
          f'r^-{a_hi:.2f},')
    print(f'     which is shallower than r^-1.5 and far shallower than any measured outskirt '
          f'profile.')
    print(f'     ⌗ So the two figures are not one quantity seen through two apertures; at least one '
          f'of them')
    print(f'       is not an enclosed gas mass.  That is the finding, and Ⓒ is what it costs the '
          f'row.')
    if not ok_b:
        bad.append('Ⓑ: the required slope is not shallower than r^-1.5')

    # ----------------------------------------------------------------- Ⓒ the enumeration
    print()
    print(RULE)
    print('  Ⓒ THE THREE ADMISSIBLE STATES, AND THE DIRECTION IN EACH  — a defence against a')
    print('    changing state has to ENUMERATE the states it may produce, not pin one')
    print(RULE)
    states = [
        ('① the X-ray undercounts the diffuse phase',
         'X-ray emission goes as n^2 and is blind to low-density gas; the SZ signal is linear '
         'in n and is not.  Then the baryons inside R0 are AT LEAST the SZ column.',
         m_bary_sz[1]),
        ('② the SZ total is inflated by its assumed baryon fraction',
         "Planck's total comes from its gas mass divided by the baryon fraction THAT PAPER "
         'assumes (0.1834), not by the corpus constant; the gas itself is the measured X-ray one.',
         m_bary_x),
        ('③ both are enclosed gas masses and the aperture does the work',
         f'excluded by Ⓑ: it needs alpha = {a_lo:.2f}-{a_hi:.2f}, shallower than any measured '
         f'outskirt slope.  Kept in the enumeration so the exclusion is stated, not assumed.',
         m_bary_sz[1]),
    ]
    worst = []
    for name, why, m in states:
        b = bound(m)
        v = [R / b for _, R, _ in R0]
        worst.append(min(v))
        verdict = 'VIOLATED in 4 of 4' if all(x > 1 for x in v) else '⛔ NOT violated'
        print(f'  ⌈ {name}')
        print(f'      {why}')
        print(f'      baryonic M = {m:.3e} Msun  ->  bound {b:.2f} Mpc  ->  '
              f'R0/bound = {min(v):.3f} to {max(v):.3f}   {verdict}')
    print()
    print(f'  ⇒ Ⓒ the baryon-only bound is violated in EVERY state, the weakest margin being '
          f'{(min(worst) - 1) * 100:.0f} per cent.')
    print(f'     ⇒ THE DIRECTION r7484 FOUND DOES NOT TURN ON WHICH GAS FIGURE IS RIGHT.')
    if not all(w > 1 for w in worst):
        bad.append('Ⓒ: some admissible state does not violate the baryon-only bound')

    # ----------------------------------------------------------------- Ⓓ the gate
    print()
    print(RULE)
    print("  Ⓓ DOES EITHER PAPER OPEN THE GATE?  — the row wants a BARYONIC mass measured OUT TO")
    print(f'    the kinematic radius, R0 = {R0[-1][1]} to {R0[0][1]} Mpc')
    print(RULE)
    checks = [
        ('McCall+ 2024, Virgo, direct X-ray',
         f'gas mass quoted at r200 = {R200_MCCALL} Mpc; deprojection stops at 300 arcmin; the '
         f'abstract\'s "1 kpc and 3 Mpc" is what the survey RESOLVES, not the aperture',
         R200_MCCALL, 'NO -- aperture'),
        ('Zhang+ 2026, 680-cluster stack',
         'reaches 2 r200m ~ 4.5 Mpc, but the gas fraction is quoted only to r200m, no baryon '
         'fraction is given beyond it, no turnaround radius is measured -- AND the two objects '
         'affected by Virgo emission were REMOVED from the sample',
         4.5, 'NO -- not Virgo, and no f_b beyond r200m'),
    ]
    for name, why, reach, verdict in checks:
        print(f'  ⌈ {name}')
        print(f'      {why}')
        print(f'      reach {reach} Mpc against R0 {R0[-1][1]}-{R0[0][1]} Mpc   ->  {verdict}')
    opens = [c for c in checks if c[3].startswith('YES')]
    print()
    print(f'  ⇒ Ⓓ {len(opens)} of {len(checks)} open the gate.  THE GATE STAYS SHUT, and in both '
          f'cases the binding')
    print(f'     reason is an APERTURE rather than a missing instrument.')
    if opens:
        bad.append('Ⓓ: a paper opens the gate')

    # ----------------------------------------------------------------- Ⓔ the terminal clause
    print()
    print(RULE)
    print('  Ⓔ DOES THE *TERMINATES* CLAUSE FIRE?  — "if the dark fraction at that scale is')
    print('    settled elsewhere, the ratio then discriminating nothing"')
    print(RULE)
    print('      McCall+ 2024 gives a gas fraction at r200 '
          f'({FGAS_MCCALL[0]:.0%}-{FGAS_MCCALL[1]:.0%} of the total) and nothing beyond it.')
    print('      Zhang+ 2026 gives a gas fraction to r200m for a stack that excludes Virgo, and')
    print('      states no baryon fraction beyond r200m and no dark-matter fraction anywhere.')
    print(f'      Neither reaches {R0[-1][1]}-{R0[0][1]} Mpc, so the dark fraction AT THE '
          f'TURNAROUND SCALE is still not a number.')
    print('  ⇒ Ⓔ the TERMINATES clause does NOT fire; the ratio still discriminates.')

    # ----------------------------------------------------------------- Ⓕ the three reaches
    print()
    print(RULE)
    print('  Ⓕ ONE PAPER, THREE REACHES — and the row\'s gate turns on which one')
    print(RULE)
    print('    ⌗ r7831 restated the gap as an ANGULAR reach, against "the deepest existing SZ')
    print(f'      detection\'s ~{SZ_DEEPEST_DEG:.0f} deg".  McCall+ 2024 reaches further than that '
          f'in SURFACE BRIGHTNESS and')
    print('      not in mass, so the three radii are separated here rather than quoted as one.')
    print()
    deg = lambda am: am * KPC_PER_ARCMIN / 1e3 / D_VIRGO_MPC * 180 / math.pi
    mpc = lambda am: am * KPC_PER_ARCMIN / 1e3
    reaches = [
        ('the GAS MASS is quoted at', R200_MCCALL * 1e3 / KPC_PER_ARCMIN,
         'r200 = 1.08 Mpc, Sect. 4 -- this is the radius the row\'s gate speaks of'),
        ('the DEPROJECTION stops at', R_DEPROJ_ARCMIN,
         'the beta-model fit and Figs. 11-12, Sect. 3.2 and 4'),
        ('the SURFACE BRIGHTNESS reaches', R_SB_ARCMIN,
         'Sect. 3.2, "an outermost radius of 700 arcminutes or ~3 r200" -- a detection, '
         'not a mass'),
    ]
    print(f'      {"what reaches how far":34s} {"arcmin":>8s} {"Mpc":>7s} {"deg":>7s}')
    for lab, am, why in reaches:
        print(f'      {lab:34s} {am:8.0f} {mpc(am):7.2f} {deg(am):7.2f}   {why}')
    r0_deg = [math.atan(R / D_VIRGO_MPC) * 180 / math.pi for _, R, _ in R0]
    print()
    print(f'      R0 = {R0[-1][1]}-{R0[0][1]} Mpc at D = {D_VIRGO_MPC} Mpc subtends '
          f'{min(r0_deg):.1f} to {max(r0_deg):.1f} deg')
    sb_short = max(r0_deg) / deg(R_SB_ARCMIN)
    sz_short = max(r0_deg) / SZ_DEEPEST_DEG
    print(f'      short of the deepest SURFACE-BRIGHTNESS reach by {sb_short:.2f}x, '
          f'of the deepest SZ reach by {sz_short:.2f}x')
    print()
    print(f'  ⇒ Ⓕ r7831\'s "{sz_short:.2f}x further" is right for the SZ detection and is NOT the '
          f'live number for a')
    print(f'     DETECTION any more: eROSITA reaches {deg(R_SB_ARCMIN):.1f} deg, short by only '
          f'{sb_short:.2f}x.  But the row asks for a MASS,')
    print(f'     and the mass is quoted at {deg(R200_MCCALL * 1e3 / KPC_PER_ARCMIN):.1f} deg.  '
          f'⇒ THE ROW\'S FIGURE IS RIGHT AND IS ABOUT THE MASS.')

    # ----------------------------------------------------------------- Ⓥ② the paper's own gap
    print()
    print(RULE)
    print("  Ⓥ② THE PAPER DIFFERS FROM ITSELF, AND BOTH FIGURES ARE PRINTED")
    print(RULE)
    print(f'      Sect. 4:                  M_gas(<r200) = ({M_GAS_X:.2e} +- '
          f'{M_GAS_X_ERR_SECT4:.2e}) Msun')
    print(f'      Abstract and Conclusion:  M_gas(<r200) = ({M_GAS_X:.2e} +- '
          f'{M_GAS_X_ERR_ABSTR:.2e}) Msun')
    print('      The central value agrees; the uncertainty does not.  Ⓐ and Ⓒ use the central')
    print('      value alone, so neither arm moves on the difference -- recorded because a quoted')
    print('      error bar that the source states twice differently is not a number to quote once.')
    print(f'      (its r500 figure, unused here: {M_GAS_X_500:.2e} Msun)')
    print('  ⇒ PASS')

    # ----------------------------------------------------------------- Ⓥ③ no mass through R0
    print()
    print(RULE)
    print('  Ⓥ③ NO BARYONIC MASS USED HERE IS DERIVED THROUGH THE RADIUS UNDER TEST')
    print(RULE)
    print('      SZ gas, X-ray gas and photometric stars are each measured from the gas or the')
    print('      starlight, with no step through R0.  The dynamical column is the one r7484')
    print('      already flagged as partly derived FROM R0 and it is printed for contrast only --')
    print('      no arm here scores against it.')
    print('  ⇒ PASS')

    # ----------------------------------------------------------------- Ⓟ the pins
    print()
    print(RULE)
    print('  Ⓟ THE PINS — every figure the INDEX row prints is ASSERTED here, so the row fails if')
    print('    any of them is wrong.  check_figures_pinned\'s rule: within half a printed digit.')
    print(RULE)
    # Each pin is written as its own comparison against the printed literal, because
    # check_figures_pinned reads the SOURCE: a tolerance carried in a loop variable is
    # invisible to it, and a figure it cannot see held is a figure the receipt does not pin.
    PINS = []
    PINS.append(('the SZ-to-measured gas ratio, low end', ratio_lo,
                 abs(ratio_lo - 7.07) < 0.005))
    PINS.append(('the SZ-to-measured gas ratio, high end', ratio_hi,
                 abs(ratio_hi - 8.08) < 0.005))
    PINS.append(('the aperture ratio, SZ reach to measured reach', r_ratio,
                 abs(r_ratio - 3.15) < 0.005))
    PINS.append(('the required density slope, low end', a_lo,
                 abs(a_lo - 1.18) < 0.005))
    PINS.append(('the required density slope, high end', a_hi,
                 abs(a_hi - 1.29) < 0.005))
    PINS.append(('the measured gas mass [1e13 Msun]', M_GAS_X / 1e13,
                 abs(M_GAS_X / 1e13 - 1.98) < 0.005))
    PINS.append(("Sect. 4's stated error [1e13 Msun]", M_GAS_X_ERR_SECT4 / 1e13,
                 abs(M_GAS_X_ERR_SECT4 / 1e13 - 0.60) < 0.005))
    PINS.append(('the surface-brightness reach [deg]', deg(R_SB_ARCMIN),
                 abs(deg(R_SB_ARCMIN) - 11.8) < 0.05))
    PINS.append(('R0 subtends, low end [deg]', min(r0_deg),
                 abs(min(r0_deg) - 23.9) < 0.05))
    PINS.append(('R0 subtends, high end [deg]', max(r0_deg),
                 abs(max(r0_deg) - 26.3) < 0.05))
    PINS.append(('the violation on measured gas, low end', lo,
                 abs(lo - 2.04) < 0.005))
    PINS.append(('the violation on measured gas, high end', hi,
                 abs(hi - 2.28) < 0.005))
    for lab, got, ok in PINS:
        print(f'      {lab:46s} {got:12.4f}   {"ok" if ok else "⛔ OFF THE PINNED DIGIT"}')
        if not ok:
            bad.append(f'Ⓟ: {lab} is {got:.4f} and no longer matches the printed digit')
    print(f'  ⇒ Ⓟ {len(PINS)} figures pinned, {sum(1 for _, _, k in PINS if not k)} off.')
    print()
    print(RULE)
    if bad:
        for b in bad:
            print(f'  ⛔ {b}')
        print(RULE)
        sys.exit(1)
    print('  ⇒ every arm and control of r8020 holds on this tree.')
    print(RULE)


if __name__ == '__main__':
    main()
