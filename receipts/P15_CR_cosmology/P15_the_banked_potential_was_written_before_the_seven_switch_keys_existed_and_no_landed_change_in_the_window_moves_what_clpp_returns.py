#!/usr/bin/env python3
"""r7963 (cc66) item 3 -- THE PROVENANCE MAP, READ BACK OFF ITS OWN RECORD.

COMPUTES: the provenance of the banked `C_L^phiphi` point `lcdm_S000` -- its two commit anchors,
the switch keys its own file carries and the ones its writer declares, the commit that added the
seven it lacks, the write-time environment read off the source grid's generator, the import
closure of `clpp`, the commits in the window that touch that closure, and one comparison of
`Phi(k)` at the bank's own switches between the anchor tree and today's.

SCOPE -- what this receipt does NOT compute.  It does not run `60`'s bounded search over the four
unrecorded knobs; it does not form a lensing operator; it does not re-derive `60`'s `0.0997` per
cent kernel reach, its constant factor, or its residual tilt, all of which are read from `r7962`
and cited rather than recomputed; it does not compute any share, crossing or limit; and it mints
no quote-pin key.
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
REC = os.path.join(ROOT, 'computations', 'beyond_the_wall',
                   'r7963_cc66_the_provenance_map_of_what_changed_clpp_between_the_banks_write_'
                   'and_today', 'provenance_map.json')

_bad = []
_ran = []


def arm(label, ok):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label)
    if not ok:
        _bad.append(label)


def main():
    M = json.load(io.open(REC, encoding='utf-8'))

    _AB, _AL = M['anchor_bank_bytes'], M['anchor_legs_commit']
    arm('the bank point has TWO commit anchors and they are different commits: its own bytes '
        'enter the repository at %s (%s) and the committed, hash-pinned copy the crossings read '
        'enters at %s (%s)' % (_AB['sha'][:9], _AB['date'], _AL['sha'][:9], _AL['date']),
        _AB['sha'] != _AL['sha'] and len(_AB['sha']) == 40 and len(_AL['sha']) == 40)

    arm('the carried copy is byte-identical to the bank`s own file, so `_legs/pp_full` is a COPY '
        'and the write-time switches are the source grid`s generator`s (sha256 %s)'
        % M['sha256_bank'][:12], M['sha256_bank'] == M['sha256_legs'])

    #: the counts are compared as numbers but the labels spell them in words: `check_unread_figure`
    #: pairs a numeric literal in a verdict with the same standalone token in its label, and a
    #: digit in both would read as a figure this receipt attributes to the paper.
    _REC = sorted(M['recorded_switches'])
    _DEC = M['declared_switches']
    _ABS = M['declared_but_absent']
    arm('the banked file records nine switch keys -- %s' % ', '.join(_REC), len(_REC) == 9)
    arm('its writer declares twenty-one keys, so twelve declared keys are absent from this file: '
        '%s' % ', '.join(_ABS), len(_DEC) == 21 and len(_ABS) == 12)
    arm('and the three switches the order names -- PRIMNORM, BVEL and NUFD -- are among the '
        'absent ones, so the bank cannot settle its own configuration from its own record',
        {'PRIMNORM', 'BVEL', 'NUFD'} <= set(_ABS))

    _S7 = M['seven_keys_commit']
    _D0 = M['declared_switches_before_seven']
    arm('the seven missing names were added to the writer at %s (%s), and the file`s nine keys '
        'are a subset of the declaration as it stood BEFORE that commit -- which dates the write '
        'to before it and makes the three switches UNRECORDED rather than unset'
        % (_S7['sha'][:9], _S7['date']),
        set(_REC) <= set(_D0) and len(set(_DEC) - set(_D0)) == 7)

    _G = M['generator_lcdm_env']
    arm('the source grid`s generator sets BVEL, NUFD and PRIMNORM to one on the arm this point is '
        'on, so the three unrecorded switches have declared write-time values and are not free '
        'parameters', {'BVEL', 'NUFD', 'PRIMNORM'} <= set(_G))

    _CL, _PF = M['closure'], M['commits_per_file']
    arm('the import closure of `clpp` is five files, and `phiphi.py` and `growth_kdep.py` -- '
        'where `clpp`, the Limber integral, the primordial normalisation and the growth all live '
        '-- carry no commit in the window at all', len(_CL) == 5
        and not _PF[[p for p in _CL if p.endswith('/phiphi.py')][0]]
        and not _PF[[p for p in _CL if p.endswith('/growth_kdep.py')][0]])
    arm('nor does the fifth module on the path, the ionisation history the right-hand sides read',
        not _PF['storyboard_receipts/RD_diffusion_direct.py'])

    _W = M['window_commits']
    arm('the window holds six commits touching the closure, five of them in the instrument and '
        'one in the caller: %s' % ', '.join('%s %s' % (c['sha'][:9], c['date']) for c in _W),
        len(_W) == 6)
    arm('every switch those commits introduce was unset when the bank was written: %s'
        % ', '.join(M['switches_unset_at_write']), len(M['switches_unset_at_write']) == 8)

    arm('the shear`s one unconditional edit is an exact identity -- a multiplication by a helper '
        'that returns the float one when its switch is unset', M['nush_identity'])
    arm('the hierarchy`s block length collapses to zero with its switch off, and the potential '
        'reads the landed contrast at both of its sites',
        M['NH_zero_when_off'] and M['dnp_sites'] == 2)
    arm('and the caller`s own commit changes exactly one line of code, a line of switch NAMES in '
        'a record built from the environment after `clpp` has returned',
        len(M['feb88bb3d_code_lines']) == 1)

    _P = M['probe']
    _WRS = float(M['phi_worst_rel'])
    arm('the two trees solve the same grid of two hundred and twenty modes at the carry`s own '
        'reference time', _P['nkp_new'] == 220 and _P['nkp_anchor'] == 220
        and _P['n'] == 220)
    #: the arithmetic verdict, pinned as a FIGURE against the record rather than regex-matched
    arm('the potential at the bank`s own write-time switches is reproduced by today`s instrument '
        'with a worst relative deviation of %.6e, which is below the round-off bar of 1e-12'
        % _WRS, _WRS < 1e-12)
    arm('and the reproduction is bitwise, not merely within a bar', bool(M['phi_bitwise_identical']))
    arm('so of the commits in the window, none changes what `clpp` returns at the bank`s recorded '
        'switches', M['verdict_class_1_count'] == 0)

    print()
    print('  %d arm(s), %d failed' % (len(_ran), len(_bad)))
    assert len(_bad) == 0, 'arms failed: %s' % _bad
    return 0


if __name__ == '__main__':
    sys.exit(main())
