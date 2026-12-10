#!/usr/bin/env python3
"""r7973 (cc66) item 1, the DYNAMIC half -- the two sides RUN against each other at one node.

`amplitude_audit.py` reads the source.  This runs it: at `r7939`'s free `Sigma = 0` node, both the
crossing side's scorer and the Fisher side's scorer are called on the SAME parameters, and their CMB
terms, bin counts and profiled amplitudes are compared with the banked value the crossing recorded.

⛭ THE REGISTERED READ `Ⓐ⓷` SAYS THE TWO ARE THE SAME LIKELIHOOD ON THE SAME MASK.  It is measured
here rather than taken from either file's docstring, because a docstring is a claim about code and
this item is `60` asking what the code DOES.

⛔ ** THIS FILE WAS CALLED `convention_check` AND IS RENAMED, AND THE REASON IS A FINDING RATHER
THAN A TIDY-UP. ** `r7912`'s `P15_the_recorded_parameter_widths...` carries an arm `Ⓔ①` that sweeps
`*_cc66_*` for a record whose BASENAME contains `convention` and asserts there is none, using that
to justify naming a comparison `WAITING on cc66 item 21-1`.  The old name tripped it -- while the
arm's substantive claim stayed TRUE, because the convention this file reports is the reference
scorers' AMPLITUDE convention and not the CAMB sum convention item `21-1` awaits.  So two things are
true at once and both are recorded: the old name was imprecise (this file compares a PAIR OF
SCORERS, it does not state a convention), and the arm is keyed on a filename where it means content
-- the same shape of error that receipt's own neighbouring arm warns against two checks earlier.
⇒ The rename fixes MY imprecision.  The arm's own repair is `69`'s ruling and the patch is proposed
on the pull request; it is not bought by this rename.

    python3 scorer_pair_check.py
"""
import glob
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
OUT = os.path.join(HERE, 'scorer_pair_check.json')
R23 = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R39 = glob.glob(os.path.join(BW, 'r7939_cc66_*'))[0]
R53 = glob.glob(os.path.join(BW, 'r7853_cc66_*'))[0]

sys.path.insert(0, R53)
sys.path.insert(0, R23)
import ref555_deg as REF                                                       # noqa: E402
import profile_likeforlike as PL                                               # noqa: E402

_FAILS, _RAN = [], []


def g(label, ok, extra=''):
    _RAN.append(label)
    if not ok:
        _FAILS.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  -- ' + extra) if extra else ''),
          flush=True)


def main():
    print(__doc__)
    print('=' * 104)
    CT = json.load(io.open(os.path.join(R39, 'channel_test.json'), encoding='utf-8'))
    p0 = CT['rows']['free']['points']['0.000']
    args = (0.0, p0['H0'], p0['Om'], p0['ombh2'], p0['ns'], p0['tau'])
    print('\n  the node: Sigma %.2f, H0 %.9f, Om %.9f, wb %.9f, ns %.9f, tau %.9f' % args)
    print('  banked by the crossing: chi2_cmb %.6f, amplitude %.9f'
          % (p0['chi2_cmb'], p0['amplitude']))

    print('\n  Ⓢ  BOTH SCORERS, SAME PARAMETERS, ONE SOLVE EACH')
    print('  ' + '-' * 102)
    #: `mode` is r7939's own MODE, the calibrated ruler the crossing was read on
    _, cross = PL.score(*args, 'rd_camb')            #: the crossing side, r7939's own machinery
    _, fisher = REF.score555(*args)                  #: the Fisher side, r7923's 555-bin rescore
    rec = dict(revision='r7973', node='cc66', item=1, part='the dynamic half',
               point=dict(zip(('sum', 'H0', 'OM', 'WB', 'NS', 'TAU'), args)),
               banked=dict(chi2_cmb=float(p0['chi2_cmb']), amplitude=float(p0['amplitude'])),
               crossing={k: cross[k] for k in ('chi2_cmb', 'amplitude', 'nb') if k in cross},
               fisher={k: fisher[k] for k in ('chi2_cmb', 'amplitude', 'nb') if k in fisher})
    for nm, d in (('the crossing side (profile_likeforlike)', cross),
                  ('the Fisher side (ref555_deg)', fisher)):
        print('    %-40s chi2_cmb %14.6f   amplitude %.9f   bins %s'
              % (nm, d['chi2_cmb'], d['amplitude'], d.get('nb', '?')))

    rep = abs(float(cross['chi2_cmb']) / float(p0['chi2_cmb']) - 1.0)
    rec['crossing_reproduces_its_own_bank_rel'] = rep
    g('Ⓐ⓷ᵃ the crossing side reproduces its OWN banked CMB term at this node to better than one '
      'part in a million, so the comparison below is between two live scorers and not against a '
      'stale number', rep < 1e-6,
      'rebuilt %.6f against banked %.6f -- %.3e relative'
      % (cross['chi2_cmb'], p0['chi2_cmb'], rep))

    same_bins = int(cross.get('nb', -1)) == int(fisher.get('nb', -2))
    rel = abs(float(fisher['chi2_cmb']) / float(cross['chi2_cmb']) - 1.0)
    rec['same_bin_count'] = bool(same_bins)
    rec['cmb_term_relative_difference'] = rel
    rec['amplitude_ratio'] = float(fisher['amplitude']) / float(cross['amplitude'])
    g('Ⓐ⓷ the two sides are the SAME likelihood on the same mask: equal bin counts and a CMB term '
      'agreeing to better than one part in a million',
      same_bins and rel < 1e-6,
      'bins %s against %s; CMB terms %.6f against %.6f -- %.4f relative'
      % (cross.get('nb'), fisher.get('nb'), cross['chi2_cmb'], fisher['chi2_cmb'], rel))

    g('Ⓐ⓷ᵇ ⌗ AND WHATEVER ELSE DIFFERS, THE AMPLITUDE CONVENTION DOES NOT: both sides profile `A` '
      'analytically from the data at this node and the two profiled values agree to better than '
      'one part in a thousand, so neither carries a constant factor the other lacks',
      abs(rec['amplitude_ratio'] - 1.0) < 1e-3,
      'crossing %.9f, Fisher %.9f -- ratio %.9f'
      % (cross['amplitude'], fisher['amplitude'], rec['amplitude_ratio']))

    rec['arms_run'] = len(_RAN)
    rec['arms_failed'] = list(_FAILS)
    with open(OUT, 'w') as fh:
        json.dump(rec, fh, indent=1, sort_keys=True)
    print('\n  %d read(s), %d failed' % (len(_RAN), len(_FAILS)))
    print('  written: %s' % os.path.basename(OUT))
    return 0


if __name__ == '__main__':
    sys.exit(main())
