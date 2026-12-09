#!/usr/bin/env python3
"""r7969 (cc66) item 42(2) -- READ BACK OFF ITS OWN RECORDS.

COMPUTES: the reference side's geometry of Sigma against its four compensators at this seat's own
point -- the whitened, amplitude-projected norm of d C_lensed / d Sigma, its residual after least
squares onto the span of the H0, Omega_m, omega_b and n_s responses, and the pairwise cosines, on
the damping tail, the acoustic peaks and the whole 555-bin mask; the step stability of that reading
over two Sigma steps and two H0 steps; and, from an unregistered addendum written after the result,
the same residual on each spectrum separately beside what an isotropic vector of the same dimension
would leave.

SCOPE -- what this receipt does NOT compute.  It computes no instrument-side quantity: node 60's
live operator, its limit columns, its shares, its cross-code cosines and its norm ratios are node
60's own and are neither re-derived nor re-scored here.  It forms no limit and no crossing.  It
does not name which compensator the instrument overlaps Sigma with more than the reference does --
that comparison is node 60's r7970 (2), and this is the reference half it needs beside it.  The two
halves sit at TWO DIFFERENT POINTS, which is the independence the order asked for and a stated limit
on comparing the numbers rather than a defect.  It mints no quote-pin key.
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'computations', 'beyond_the_wall',
                   'r7969_cc66_the_reference_sides_sigma_response_projected_onto_the_'
                   'compensators_span_on_three_blocks')

_bad, _ran = [], []


def arm(label, ok):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label)
    if not ok:
        _bad.append(label)


def main():
    SP = json.load(io.open(os.path.join(DIR, 'sigma_projection.json'), encoding='utf-8'))
    BD = json.load(io.open(os.path.join(DIR, 'block_decomposition.json'), encoding='utf-8'))
    TAIL, PEAK, WHOLE = 'the damping tail', 'the acoustic peaks', 'the whole mask'
    rows, blocks = SP['rows'], SP['blocks']

    # ---- the construction, before any figure is read ------------------------------------------
    arm('the point is this seat`s own and not node 60`s: the sum node is at six hundredths of an '
        'electronvolt and the four parameters are r7923`s profile minimum, which differs from '
        'node 60`s fixed point in every one of them',
        abs(SP['point']['SUM'] - 0.06) < 1e-12
        and abs(SP['point']['H0'] - 68.398611536) < 1e-9
        and abs(SP['point']['OM'] - 0.301316597) < 1e-9
        and abs(SP['point']['WB'] - 0.022526822) < 1e-9
        and abs(SP['point']['NS'] - 0.968718454) < 1e-9)
    arm('the steps are node 60`s own, so the two halves read the same grid: the sum step is one '
        'hundredth of an electronvolt, r7968`s, and the four parameter steps are r7966`s live '
        'operator`s',
        abs(SP['steps']['SUM'] - 0.01) < 1e-12 and abs(SP['steps']['H0'] - 2.0) < 1e-12
        and abs(SP['steps']['OM'] - 0.015) < 1e-12 and abs(SP['steps']['WB'] - 0.0008) < 1e-12
        and abs(SP['steps']['NS'] - 0.02) < 1e-12)
    arm('the three blocks are r7960`s own and each is a different dimension: twenty-nine bins on '
        'the damping tail and one hundred and twenty-two on the acoustic peaks, both of them TT '
        'only, and five hundred and fifty-five on the whole mask at one hundred and eighty-five '
        'per spectrum',
        blocks[TAIL]['bins'] == 29 and blocks[TAIL]['per_block'] == [29, 0, 0]
        and blocks[PEAK]['bins'] == 122 and blocks[PEAK]['per_block'] == [122, 0, 0]
        and blocks[WHOLE]['bins'] == 555 and blocks[WHOLE]['per_block'] == [185, 185, 185])
    arm('the solve budget registered in advance was spent exactly: fourteen CAMB solves, no more '
        'and no fewer', SP['camb_solves'] == 14)

    # ---- the four registered reads that hold --------------------------------------------------
    arm('every one of the three blocks was whitened by its own Cholesky factor rather than '
        'reported unmeasurable, and the amplitude projection strictly reduces Sigma`s whitened '
        'norm on each of them -- so the projection bites and does not silently do nothing',
        len(rows) == 3
        and all(0.0 < rows[k]['projection_ratio'] < 1.0 for k in rows))
    #: THE FIGURE THE INDEX ROW PRINTS FOR THE PROJECTION, pinned by a comparison and not a regex
    _PT = float(rows[TAIL]['projection_ratio'])
    arm('and how hard it bites is a property of the block, not of the projection: on the damping '
        'tail it keeps %.6f of the raw whitened norm, while on the whole mask it keeps more than '
        '0.9999 of it -- a narrow TT block is nearly degenerate with the free amplitude and the '
        'full mask is not' % _PT,
        abs(_PT - 0.759185) < 5e-6 and float(rows[WHOLE]['projection_ratio']) > 0.9999)
    #: THE THREE FIGURES THE INDEX ROW PRINTS FOR THE RESIDUAL
    _RT = float(rows[TAIL]['residual_fraction'])
    _RP = float(rows[PEAK]['residual_fraction'])
    _RW = float(rows[WHOLE]['residual_fraction'])
    arm('Sigma`s residual after projection onto the span of the four compensators is a small '
        'fraction of its own amplitude-projected norm on every block: %.6f on the damping tail, '
        '%.6f on the acoustic peaks and %.6f on the whole mask, all three below the registered bar '
        'of 0.5' % (_RT, _RP, _RW),
        abs(_RT - 0.019155) < 5e-6 and abs(_RP - 0.030901) < 5e-6 and abs(_RW - 0.065650) < 5e-6
        and max(_RT, _RP, _RW) < 0.5)
    _CH = float(rows[WHOLE]['cosines']['H0'])
    arm('the expansion rate is Sigma`s largest single cosine on the whole mask in absolute value, '
        'at %+.6f against the matter density`s %+.6f, the baryon density`s %+.6f and the tilt`s '
        '%+.6f -- r7949`s cheapest compensator in its geometric form'
        % (_CH, rows[WHOLE]['cosines']['OM'], rows[WHOLE]['cosines']['WB'],
           rows[WHOLE]['cosines']['NS']),
        abs(_CH - 0.913409) < 5e-6
        and all(abs(_CH) >= abs(float(rows[WHOLE]['cosines'][p])) for p in ('OM', 'WB', 'NS')))
    arm('and the reading survives both step changes it was registered against: the tail`s residual '
        'fraction moves by 0.0089 relative between the central difference and the one-sided '
        'estimate at twice the sum step, inside the registered 0.25, and the expansion rate`s '
        'cosine on the whole mask by 0.0008 absolute between the whole H0 step and half of it, '
        'inside the registered 0.05',
        float(SP['step_stability']['relative_move']) < 0.25
        and abs(float(SP['step_stability']['cos_absolute_move'])) < 0.05)

    # ---- the registered read that is REFUTED, asserted as a refutation -------------------------
    arm('AND ONE REGISTERED READ IS REFUTED, in the direction nobody asked about: the tail is '
        'where Sigma is MOST absorbed, not least. Its residual fraction is BELOW the peaks` '
        'rather than above it, so the registered clause reads REFUTED and is recorded as such',
        _RT < _RP and len(SP['arms_failed']) == 1
        and 'the tail is where Sigma is least absorbed' in SP['arms_failed'][0])
    arm('the refutation is not a symptom of a degenerate fit: the four compensator directions span '
        'rank four on all three blocks, with a Gram condition number below one hundred thousand on '
        'each, so the residual is well determined even where the compensators are strongly '
        'collinear',
        all(rows[k]['span_rank'] == 4 and float(rows[k]['gram_condition']) < 1e5 for k in rows))

    # ---- the unregistered addendum, and it governs how the refuted arm may be read -------------
    _BR = BD['rows']
    arm('an UNREGISTERED addendum written after that result refutes its own first hypothesis too: '
        'polarisation is not where the surviving information sits, because of the three spectra at '
        'equal dimension the LARGEST residual fraction is the temperature block`s at %.6f, against '
        '%.6f and %.6f' % (_BR['TT only']['residual_fraction'], _BR['TE only']['residual_fraction'],
                           _BR['EE only']['residual_fraction']),
        BD['part'] == 'addendum, NOT registered'
        and BD['polarisation_hypothesis_holds'] is False
        and BD['largest_residual_fraction_block'] == 'the whole mask')
    arm('AND THIS IS THE ARM THAT GOVERNS HOW THE REFUTED READ MAY BE QUOTED: ordered by residual '
        'fraction the six blocks come out NON-DECREASING in bin count, so a residual fraction is '
        'in part a fit of n whitened bins by four free directions -- which is why a fraction '
        'measured on twenty-nine bins and one measured on five hundred and fifty-five are not '
        'comparable at face value, and the refuted read compared exactly those',
        BD['monotone_in_dimension'] is True
        and BD['order_by_residual_fraction'][0] == TAIL
        and BD['order_by_residual_fraction'][-1] == WHOLE)
    arm('but dimension does not fix the figure either, measured and not supposed: the three '
        'spectra are TIED at one hundred and eighty-five bins and still spread from the transverse '
        'block`s fraction to the temperature block`s, a factor above 1.4',
        _BR['TT only']['bins'] == _BR['TE only']['bins'] == _BR['EE only']['bins'] == 185
        and (_BR['TT only']['residual_fraction'] / _BR['TE only']['residual_fraction']) > 1.4)
    arm('and against the one null that makes blocks of different dimension commensurable -- what '
        'an isotropic vector of the same dimension would leave -- Sigma sits deep inside the span '
        'on every block, smaller by a factor between fifteen and fifty everywhere, and the spread '
        'of those factors is itself only about three',
        all(float(v['over_null']) < 1.0 / 15.0 and float(v['over_null']) > 1.0 / 50.0
            for v in _BR.values())
        and (max(float(v['over_null']) for v in _BR.values())
             / min(float(v['over_null']) for v in _BR.values())) < 4.0)

    # ---- what is banked for node 60 ------------------------------------------------------------
    arm('what node 60 needs beside its own half is banked and complete: for each of the three '
        'blocks the amplitude-projected norm, the residual norm and fraction, the four cosines '
        'with Sigma and the compensators` own six pairwise cosines, which say where the span is '
        'nearly flat -- the expansion rate and the matter density above 0.99 on every block',
        all(set(rows[k]['cosines']) == {'H0', 'OM', 'WB', 'NS'} for k in rows)
        and all(len(SP['compensator_pairwise_cosines'][k]) == 6 for k in rows)
        and all(float(SP['compensator_pairwise_cosines'][k]['H0|OM']) > 0.99 for k in rows))
    arm('and the registered item ran its five reads and nothing else, with one of the five failing '
        'and recorded as failing in its own record rather than repaired',
        SP['arms_run'] == 5 and len(SP['arms_failed']) == 1)

    print('\n  %d arm-check(s), %d failed' % (len(_ran), len(_bad)))
    if _bad:
        print('  FAILED: ' + '; '.join(_bad))
    #: the failure path is an EXPLICIT assert and not a `return 1` on a list named `_bad`:
    #: `corpus/acting_check.py`'s collection clause reads `fail\w*\.append`, so a receipt that
    #: collects into any other name and exits through its return value reads as carrying NO CHECK
    #: AT ALL -- which is what the fast job's assertion census caught on this file at `e1e5b06dd`.
    assert len(_bad) == 0, 'arms failed: %s' % _bad
    print('  VERDICT: the reference side of the Sigma geometry is banked, one registered read is '
          'refuted and recorded as refuted, and the cross-block comparison it rested on is shown '
          'not to be available')
    return 0


if __name__ == '__main__':
    sys.exit(main())
