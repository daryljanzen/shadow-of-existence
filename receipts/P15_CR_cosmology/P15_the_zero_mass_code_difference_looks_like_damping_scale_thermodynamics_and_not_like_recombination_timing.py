#!/usr/bin/env python3
"""r7977 (cc66) item 46 -- READ BACK OFF ITS OWN TWO RECORDS.

COMPUTES: on node 60's own zero-mass code-to-code difference Delta, rebuilt here bit-identically
from its banked norm and projection and then fitted, whitened and restricted to the window the order
named (multipoles below 800 in temperature and in the cross spectrum, 156 of the 555 bandpowers),
against fourteen CAMB derivative templates at the one shared cosmology -- the six parameters, and
the ingredients outside the parameter set: the acoustic angle at fixed physical densities, three of
RECFAST's own recombination knobs, the helium fraction, the effective number of relativistic
species, the lensing amplitude and the reionisation width at fixed optical depth.  Each template's
fraction of Delta's whitened norm alone and in the joint fit, the leftover, the same table on a
block-restricted secondary reading, and which single template is best for the temperature half and
for the cross half separately.

SCOPE -- what this receipt does NOT compute.  It forms no limit, no crossing and no width, and it
pins no parameter.  Nothing of 60's is recomputed: Delta is read from the record this revision built
by 60's own recipe, and 60's split, its ladder, its projector figures and its own conclusions are
cited and never re-run.  The alone-fractions are NOT a partition and no arm sums them as one: the
templates are not orthogonal and several are near-degenerate by construction.  The recombination
CODE switch is UNMEASURED rather than measured-and-null -- HyRec is not compiled into this
container's CAMB -- and every arm that touches recombination says so.  Two of the three
recombination directions are an UNREGISTERED ADDENDUM, chosen after the first came in near zero, and
the two registered reads about recombination are asserted against the object they were registered
against and not against the wider set.  It mints no quote-pin key.
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'computations', 'beyond_the_wall',
                   'r7977_cc66_the_physical_ingredient_behind_the_zero_mass_code_difference_'
                   'and_the_r7971_pointer')

_bad, _ran = [], []


def arm(label, ok):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label)
    if not ok:
        _bad.append(label)


def main():
    DR = json.load(io.open(os.path.join(DIR, 'delta_rebuild.json'), encoding='utf-8'))
    TP = json.load(io.open(os.path.join(DIR, 'templates.json'), encoding='utf-8'))
    AL = TP['alone']

    # ---- the STOP, and the configuration it caught -------------------------------------------
    arm('THE STOP WAS SPENT BEFORE ANY FIT AND IT PASSED EXACTLY: the rebuilt difference '
        'reproduces 60`s own banked norm `7.331482922268` and its banked projection '
        '`-0.704246715110` at a relative `0.000e+00` on BOTH, so what is fitted below is 60`s '
        'vector and not one of this seat`s making',
        float(DR['norm_relative']) == 0.0 and float(DR['projection_relative']) == 0.0
        and abs(float(DR['delta_norm_F']) - 7.331482922268149) == 0.0
        and abs(float(DR['delta_projection']) + 0.7042467151104972) == 0.0)
    arm('and it cost no solve to do it: the reference side is read from 60`s own cache and the '
        'instrument side rebuilt from the instrument`s own model, zero CAMB solves in that module',
        int(DR['camb_solves']) == 0)
    arm('THE STOP ALSO EARNED ITS KEEP, and the record says on what: the projection half is what '
        'caught a configuration this seat had wrong, because the module reads its polarisation '
        'bank from the environment and 60 ran on a different one -- the record names the bank it '
        'ran on rather than leaving it to a default',
        DR['pol_dir'] == 'pol_full' and DR['livelens'] is True)
    #: THE WINDOW THE INDEX ROW PRINTS
    arm('the window is the order`s and is stated as a count rather than as prose: `156` of the '
        '`555` bandpowers, `78` in temperature and `78` in the cross spectrum',
        int(DR['window_bins']) == 156 and int(DR['window_TT']) == 78
        and int(DR['window_TE']) == 78)

    # ---- the registered STOP's derived replacement --------------------------------------------
    arm('THE REGISTERED `1e-12` BAR WAS NOT MET AND THE REPLACEMENT IS DERIVED RATHER THAN '
        'CHOSEN: 60`s own reference module, run in this container at 60`s own point, misses 60`s '
        'cached spectrum by the SAME `8.580e-07`, so the drift is this container`s and not this '
        'caller`s -- and the bar that means one configuration, in-process agreement with that '
        'module, comes in at `0.000e+00`',
        abs(float(TP['base_reproduces_ref_full']) - 8.580e-07) < 5e-10
        and abs(float(TP['ref555_deg_vs_cache']) - float(TP['base_reproduces_ref_full']))
        <= 0.05 * float(TP['base_reproduces_ref_full'])
        and float(TP['base_vs_ref555_deg_in_process']) == 0.0)
    arm('and the drift is MEASURED on the only quantity it can reach rather than waved through: '
        'rebuilding the difference`s reference side from this container`s own solve moves the '
        'fitted vector by `1.081e-06` relative, five orders below the smallest fraction reported',
        abs(float(TP['cache_drift_on_the_fitted_vector']) - 1.081e-06) < 5e-10
        and float(TP['cache_drift_on_the_fitted_vector'])
        < 1e-4 * min(v['fraction'] for v in AL.values() if v['fraction'] > 0.01))

    # ---- the answer ---------------------------------------------------------------------------
    _N, _H, _O, _Y, _G = (AL['N_eff']['fraction'], AL['H0']['fraction'], AL['Om']['fraction'],
                          AL['Y_He']['fraction'], AL['recomb AGauss1']['fraction'])
    arm('THE ANSWER TO THE ORDER`S QUESTION, AND IT IS A SHAPE AND NOT ONE INGREDIENT: the '
        'difference looks like the DAMPING SCALE and the thermodynamics that set it -- the '
        'relativistic species take %.6f of its norm alone, the expansion rate %.6f, the matter '
        'density %.6f, the helium fraction %.6f and RECFAST`s own Gaussian correction %.6f, every '
        'one of them a quantity that moves where and how sharply the spectrum damps'
        % (_N, _H, _O, _Y, _G),
        abs(_N - 0.401254) < 5e-6 and abs(_H - 0.356156) < 5e-6 and abs(_O - 0.333152) < 5e-6
        and abs(_Y - 0.298091) < 5e-6 and abs(_G - 0.292546) < 5e-6
        and TP['primary_best'] == 'N_eff')
    #: THE JOINT FIGURES THE INDEX ROW PRINTS
    arm('and the fourteen together very nearly exhaust it: jointly they take %.6f of the norm and '
        'leave %.6f over, so the difference is not an unmodelled shape sitting outside everything '
        'this code can vary'
        % (float(TP['joint']), float(TP['joint_leftover'])),
        abs(float(TP['joint']) - 0.950685) < 5e-6
        and abs(float(TP['joint_leftover']) - 0.049315) < 5e-6)
    arm('AND THE TIMING OF RECOMBINATION IS NOT WHAT IT LOOKS LIKE, which is the sharpest thing '
        'in the table: the plain RECFAST fudge shifts the recombination redshift the MOST of the '
        'three knobs, `+0.110736`, and takes essentially nothing of the difference `0.000638`, '
        'while the Gaussian correction shifts it `+0.021490`, five times less, and takes `0.2925` '
        '-- so what the difference resembles is the SHAPE of that correction and not a shift in '
        'when recombination happened',
        abs(float(TP['recombination_set']['recomb fudge']['d_z_star']) - 0.110736) < 5e-6
        and abs(float(TP['recombination_set']['recomb AGauss1']['d_z_star']) - 0.021490) < 5e-6
        and float(TP['recombination_set']['recomb fudge']['fraction']) < 0.01
        and float(TP['recombination_set']['recomb AGauss1']['fraction']) > 0.25)
    arm('and the one recombination direction the order asked for that this build cannot produce is '
        'recorded as UNMEASURED rather than as null: the code switch is not compiled in',
        TP['recomb_model_available'] is False
        and 'recomb model' not in AL)

    # ---- the refutations ----------------------------------------------------------------------
    #: THE SIX-SPAN FIGURE THE INDEX ROW PRINTS
    arm('FIVE REGISTERED READS ARE REFUTED AND THE FIRST IS THE PREMISE: the six parameters '
        'jointly take %.6f of the norm, so the difference is largely PARAMETER-LIKE, and the read '
        'that put it outside the parameter set is wrong'
        % float(TP['six_parameter_span']),
        abs(float(TP['six_parameter_span']) - 0.631956) < 5e-6
        and float(TP['six_parameter_span']) > 0.5
        and len(TP['arms_failed']) == 5)
    arm('and the registered guess at the answer is refuted on its own registered object: the '
        'largest non-parameter fraction is the relativistic species and not the recombination '
        'pair, which reaches `0.000638` against `0.401254`',
        abs(float(TP['recombination_registered_fraction']) - 0.000638) < 5e-6
        and float(TP['recombination_registered_fraction']) < _N)
    arm('and two more go the other way from the registration: the acoustic angle does NOT beat '
        'the best of the six (`0.269564` against the expansion rate`s `0.356156`), and the lensing '
        'amplitude takes `0.109230` rather than the under-five-per-cent registered, so lensing '
        'reaches below multipole `800` further than this seat allowed for',
        abs(AL['theta*']['fraction'] - 0.269564) < 5e-6
        and AL['theta*']['fraction'] < _H
        and abs(AL['A_L']['fraction'] - 0.109230) < 5e-6
        and AL['A_L']['fraction'] > 0.05)

    # ---- the held read, which is the contribution to 60's open question ------------------------
    #: THE TWO HALF FIGURES THE INDEX ROW PRINTS
    _HT, _HE = TP['halves']['TT'], TP['halves']['TE']
    arm('THE ONE READ THAT HOLDS IS THE ONE 60 NEEDS: the window`s two halves are NOT explained '
        'by one template in common -- the temperature half`s best single template is the '
        'relativistic species at %.6f and the cross half`s is the matter density at %.6f -- which '
        'is the shape of 60`s open question, where the residual`s pull is largest in the cross '
        'spectrum while the difference is largest in temperature'
        % (float(_HT['fraction']), float(_HE['fraction'])),
        _HT['best'] == 'N_eff' and _HE['best'] == 'Om'
        and abs(float(_HT['fraction']) - 0.439712) < 5e-6
        and abs(float(_HE['fraction']) - 0.570445) < 5e-6
        and int(_HT['bins']) == 78 and int(_HE['bins']) == 78)
    arm('and the two readings of the window DISAGREE about the top template, which is reported '
        'rather than resolved by preferring one: whiten-then-restrict puts the relativistic '
        'species first, restrict-then-whiten puts RECFAST`s Gaussian correction first, and the '
        'order`s own construction is the primary',
        TP['primary_best'] == 'N_eff' and TP['secondary_best'] == 'recomb AGauss1')
    arm('the addendum is declared in the record itself and not only in prose, so a reader cannot '
        'mistake the wider recombination set for the registered one',
        'unregistered' in TP['addendum'] and 'recomb AGauss1' in TP['addendum'])

    print('\n  %d arm-check(s), %d failed' % (len(_ran), len(_bad)))
    if _bad:
        print('  FAILED: ' + '; '.join(_bad))
    #: an EXPLICIT assert, not a `return 1` over a list: corpus/acting_check.py's collection
    #: clause reads `fail\w*\.append`, so a collecting receipt that exits non-zero reads as
    #: carrying no check at all.
    assert len(_bad) == 0, 'arms failed: %s' % _bad
    print('  VERDICT: the zero-mass code difference looks like damping-scale thermodynamics, not '
          'like recombination timing, and its two halves do not share one template')
    return 0


if __name__ == '__main__':
    sys.exit(main())
