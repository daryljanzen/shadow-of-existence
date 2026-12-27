#!/usr/bin/env python3
"""r8018 (60) item 0, second half -- what each cr-bank GENERATOR passed for DNEFF, per arm.

⛔ NO SOLVES. This parses the generator shell scripts that wrote the banks, because on the
lensing side the point records carry no DNEFF key at all, so the point cannot state its own
setting and the generator is the only artefact that does.

WHAT THIS FINDS, and it is the whole of cc66's mismatch at its source: in the `r7866` family
the `ARM=cr` invocation carries NO `DNEFF` while the `ARM=lcdm` invocation on the next line
carries one. The generator's own header says so -- `gen_pol_nufd_dneff044.sh` line 26 reads
"`DNEFF=0.044` added to the `lcdm` one". The mismatch was WRITTEN IN, on r7867's order for
"the control at DNEFF = +0.044": the order named the control, and the arm it did not name
never got the knob.
"""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.join(HERE, '..')
N0_FILE = 2.9996276551

ARM_LINE = re.compile(r'ARM=(cr|lcdm)\b')
DNEFF_ON_LINE = re.compile(r'DNEFF=([0-9.]+)')


def scan(path):
    """Return {arm: dneff-as-written-or-None} from the invocation lines of one generator."""
    out = {}
    for raw in open(path, encoding='utf-8', errors='replace'):
        line = raw.strip()
        if line.startswith('#'):
            continue
        m = ARM_LINE.search(line)
        if not m:
            continue
        d = DNEFF_ON_LINE.search(line)
        out.setdefault(m.group(1), d.group(1) if d else None)
    return out


def main():
    gens = sorted(glob.glob(os.path.join(BW, 'r*/gen_*.sh')))
    print('  r8018 item 0 -- DNEFF per arm, as each generator writes it\n')
    asym = []
    for g in gens:
        arms = scan(g)
        if 'cr' not in arms:
            continue
        rev = os.path.basename(os.path.dirname(g)).split('_')[0]
        bits = []
        for arm in ('cr', 'lcdm'):
            if arm not in arms:
                continue
            d = arms[arm]
            if d is None:
                bits.append('%s: no DNEFF on the line' % arm)
            else:
                bits.append('%s: DNEFF=%s -> N_eff %.10f' % (arm, d, N0_FILE + float(d)))
        print('  %-10s %-34s %s' % (rev, os.path.basename(g), ' | '.join(bits)))
        if 'lcdm' in arms and arms['cr'] != arms['lcdm']:
            asym.append((rev, os.path.basename(g), arms))
    print('\n  %d generator(s) give the two arms DIFFERENT DNEFF:' % len(asym))
    for rev, name, arms in asym:
        print('    ! %s %s   cr=%r  lcdm=%r' % (rev, name, arms['cr'], arms['lcdm']))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
