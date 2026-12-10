#!/usr/bin/env python3
"""r7973 (cc66) items 44(1) and 44(2) -- READ BACK OFF THEIR OWN RECORDS.

COMPUTES: for the reference side, whether its Fisher path (r7923's ref555_deg) and its crossing path
(r7939's profile_likeforlike) carry any FOURPI-class constant scaling of the CMB amplitude or its
chi-squared -- audited over both entry points' import closures and then measured by running both
scorers on one set of parameters -- together with their bin counts, their profiled amplitudes and the
relative size of their CMB terms at that point; and, from this seat's own banked Sigma profile, the
change in each of CMB, lensing and BAO chi-squared across the four free nodes, each term's share and
fractional response, whether the pull steepens, the re-minimised parameter shifts, and therefore
which term holds the minimum at the boundary.

SCOPE -- what this receipt does NOT compute.  It forms no limit, no crossing and no width: the
33.980256 meV crossing and the 613-bin profile are read from r7939's banked record and are not
re-derived, and no width on a second amplitude convention is given because the audit finds no second
amplitude convention to give one on.  It computes nothing of the instrument's: node 60's FOURPI
switch, its amp_cmb halving and its own crossing modules are cited from 60's own statement and are
neither run nor re-measured here.  The profile's node values and the fact that all three terms rise
were ALREADY OBSERVED in this seat's landed r7939 and r7971 records before r7973's registration was
written, which that registration states in terms; only the derived quantities were registered.  It
mints no quote-pin key.
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'computations', 'beyond_the_wall',
                   'r7973_cc66_the_reference_amplitude_convention_audited_and_the_per_term_pull_'
                   'at_the_boundary_minimum')

_bad, _ran = [], []


def arm(label, ok):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label)
    if not ok:
        _bad.append(label)


def main():
    AU = json.load(io.open(os.path.join(DIR, 'amplitude_audit.json'), encoding='utf-8'))
    CV = json.load(io.open(os.path.join(DIR, 'scorer_pair_check.json'), encoding='utf-8'))
    TP = json.load(io.open(os.path.join(DIR, 'term_pull.json'), encoding='utf-8'))

    # ---- item 44(1): the audit, and what makes it an audit rather than a grep ------------------
    arm('the audit walked both entry points` IMPORT CLOSURES rather than grepping one file, which '
        'is what the question needs: the instrument`s own halving that prompted it is a '
        'monkey-patch written in a crossing module, invisible to a single-file search. Three '
        'modules on the Fisher side, four on the crossing side, every one read',
        len(AU['sides']['the Fisher side']['modules']) == 3
        and len(AU['sides']['the crossing side']['modules']) == 4
        and AU['method'].startswith('import closure'))
    arm('and the answer to node 60`s question is NO on both sides: neither path carries a FOURPI '
        'switch nor any constant scaling of the CMB amplitude or its chi-squared, so the reference '
        'has no such factor to reconcile and no width on a second amplitude convention is owed',
        not AU['scalings_found']['fisher'] and not AU['scalings_found']['crossing']
        and not AU['sides']['the Fisher side']['hits']['FOURPI switch']
        and not AU['sides']['the crossing side']['hits']['FOURPI switch'])
    #: THE FIGURE THE INDEX ROW PRINTS FOR THE AMPLITUDES, pinned by a comparison
    _AR = float(CV['amplitude_ratio'])
    arm('measured and not only read: both scorers run on the same parameters profile the amplitude '
        'analytically to the same value, %.9f against %.9f -- a ratio of %.9f -- so neither carries '
        'a constant the other lacks'
        % (CV['crossing']['amplitude'], CV['fisher']['amplitude'], _AR),
        abs(_AR - 0.999951826) < 5e-9 and abs(_AR - 1.0) < 1e-3)
    arm('and the comparison is between two LIVE scorers, not against a stale number: the crossing '
        'path rebuilds its own banked CMB term at that node to exactly zero relative',
        float(CV['crossing_reproduces_its_own_bank_rel']) == 0.0
        and abs(float(CV['crossing']['chi2_cmb']) - 584.419728) < 5e-6)
    #: THE TWO CHI2 FIGURES THE INDEX ROW PRINTS
    _CC, _CF = float(CV['crossing']['chi2_cmb']), float(CV['fisher']['chi2_cmb'])
    arm('BUT ONE REGISTERED READ IS REFUTED, and it is the useful part of the answer: the two '
        'sides are NOT the same likelihood. The crossing scores the CMB on its own bins at '
        '%.6f and the Fisher path on five hundred and fifty-five bins at %.6f, %.4f apart '
        'relative, so an amplitude convention is shared while a dof convention is not'
        % (_CC, _CF, float(CV['cmb_term_relative_difference'])),
        CV['same_bin_count'] is False
        and abs(_CF - 543.074375) < 5e-6
        and abs(float(CV['cmb_term_relative_difference']) - 0.0707) < 5e-4
        and int(CV['fisher']['nb']) == 555)

    # ---- item 44(2): the pull ------------------------------------------------------------------
    arm('the pull item spent no solve, as registered, and reads this seat`s own banked free '
        'configuration', int(TP['camb_solves']) == 0 and TP['configuration'] == 'free'
        and TP['source'].startswith('r7939_cc66'))
    arm('NO SINGLE TERM HOLDS THE REFERENCE`S MINIMUM AT THE BOUNDARY, which is the answer to the '
        'question as asked: each of CMB, lensing and BAO rises at every one of the three steps, so '
        'the boundary minimum is three agreeing pulls and not one term outvoting the others',
        TP['all_terms_monotone_up'] is True)
    #: THE THREE SHARES THE INDEX ROW PRINTS
    _S = TP['share_of_first_step']
    arm('and the shares of the first step are CMB %.6f, BAO %.6f, lensing %.6f -- so the '
        'chi-squared that dominates the fit also supplies most of the pull'
        % (_S['CMB'], _S['BAO'], _S['lensing']),
        abs(float(_S['CMB']) - 0.617112) < 5e-6 and abs(float(_S['BAO']) - 0.240522) < 5e-6
        and abs(float(_S['lensing']) - 0.142366) < 5e-6
        and TP['largest_absolute_first_step'] == 'CMB')
    _F = TP['fractional_first_step']
    arm('but measured against each term`s own size the order REVERSES: CMB rises by %.6f of itself '
        'where lensing rises by %.6f and BAO by %.6f, so the dominant term is the least responsive '
        'one and a share of chi-squared is not a measure of sensitivity'
        % (_F['CMB'], _F['lensing'], _F['BAO']),
        TP['smallest_fractional_first_step'] == 'CMB'
        and abs(float(_F['CMB']) - 0.002280492) < 5e-9
        and float(_F['BAO']) > float(_F['lensing']) > float(_F['CMB']))
    arm('the pull steepens rather than flattening: every term`s rise per unit sum is larger over '
        'the second leg than the first, which is the same shape the boundary term in node 60`s '
        'decomposition rests on', all(TP['steepens'].values()))
    #: THE PARAMETER SHIFT THE INDEX ROW PRINTS
    _H = float(TP['parameter_shift_from_zero']['0.100']['H0'])
    arm('and the compensators move monotonically with no turning point, so the shift the order '
        'asks for at each node is a shift and not an average across a reversal: `H0` falls by '
        '%.9f over the whole range while the matter density, the baryon density and the tilt all '
        'rise' % abs(_H),
        TP['parameter_monotonicity'] == dict(H0='down', Om='up', wb='up', ns='up')
        and abs(_H + 0.447731070) < 5e-9)
    arm('both items ran the reads they registered: two static plus three dynamic on the audit, of '
        'which one is the recorded refutation, and five on the pull with nothing failing',
        int(AU['arms_run']) == 2 and not AU['arms_failed']
        and int(CV['arms_run']) == 3 and len(CV['arms_failed']) == 1
        and int(TP['arms_run']) == 5 and not TP['arms_failed'])

    print('\n  %d arm-check(s), %d failed' % (len(_ran), len(_bad)))
    if _bad:
        print('  FAILED: ' + '; '.join(_bad))
    #: the failure path is an EXPLICIT assert and not a `return 1` on a list named `_bad`:
    #: corpus/acting_check.py's collection clause reads `fail\w*\.append`, so a receipt collecting
    #: into any other name and acting on its return value reads as carrying NO CHECK AT ALL.
    assert len(_bad) == 0, 'arms failed: %s' % _bad
    print('  VERDICT: one amplitude convention and two different likelihoods; and no single term '
          'holds the reference`s minimum at the boundary')
    return 0


if __name__ == '__main__':
    sys.exit(main())
