#!/usr/bin/env python3
"""
P03_the_hubble_eddington_radius_tracks_the_dynamical_mass_on_virgo.py

** PO-93, ANSWERED IN DIRECTION ON ONE CLUSTER: WHICH MASS THE HUBBLE-EDDINGTON RADIUS TRACKS. **

The radius r_HE = (M alpha^2)^(1/3) is the bound on a structure's turnaround radius.  A radius set by
the baryonic mass alone is smaller by f_b^(1/3).  On Virgo, whose turnaround radius is located
kinematically (from galaxy motions, not a fixed-overdensity definition) and whose baryonic mass is
measured independently of that radius, four determinations of the turnaround radius are read against
both bounds.

This receipt runs the computation of P3's Virgo note (resources/P3_virgo_note/virgo_turnaround.py),
whose inputs are all independent of the turnaround radius: the Planck XL ellipsoidal SZ+X-ray gas,
1.41-1.58e14 Msun inside 2.5-5 Mpc; the Kourkchi-Tully K_s light of the Virgo association to 7 Mpc
at M/L_K = 0.6-1.0; and the virial mass inside 1.7 Mpc, 6.3e14 Msun (Kashibadze et al. 2020a).  It
asserts the figures P3 prints:
  all four determinations exceed the baryon-only bound, by 21 to 35 per cent;
  all four lie inside the bound the dynamical mass allows; the bound-to-attained factor is 0.78 to 0.87;
  for the baryon-only bound to hold, the baryons inside the turnaround radius would have to be 1.77 to
  2.45 times those measured.
It also checks that P3 states them.
"""
import pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
NOTE = ROOT / 'resources' / 'P3_virgo_note' / 'virgo_turnaround.py'
TEX = (ROOT / 'corpus' / 'SdS-slicing-curve_v2.tex').read_text()
fails = []


def check(ok, msg):
    print(f"  {'OK  ' if ok else 'FAIL'} {msg}")
    if not ok:
        fails.append(msg)


r = subprocess.run([sys.executable, '-I', str(NOTE)], capture_output=True, text=True, cwd=NOTE.parent)
out = r.stdout
print(out)
check(r.returncode == 0 and 'all printed figures hold' in out, "the note's computation runs and its own assertions hold")

rows = re.findall(r'^\S.*?\s(\d\.\d)±\d\.\d\s+([0-9.]+)\s+([0-9.]+)\s*$', out, re.M)
check(len(rows) == 4, f'four determinations read ({len(rows)})')
bary = [float(b) for _, b, _ in rows]
dyn = [float(d) for _, _, d in rows]
check(all(b > 1 for b in bary), 'all four exceed the baryon-only bound')
check(rows and round((min(bary) - 1) * 100) == 21 and round((max(bary) - 1) * 100) == 35,
      f'by {min(bary):.2f} to {max(bary):.2f}: 21 to 35 per cent')
check(all(d < 1 for d in dyn), 'all four lie inside the dynamical-mass bound')
check(rows and abs(min(dyn) - 0.78) <= 0.005 and abs(max(dyn) - 0.87) <= 0.005, 'the bound-to-attained factor is 0.78 to 0.87')
m = re.search(r'= ([0-9.]+) - ([0-9.]+) times the measured gas plus stars', out)
check(bool(m) and abs(float(m.group(1)) - 1.77) <= 0.005 and abs(float(m.group(2)) - 2.45) <= 0.005,
      'the baryons needed inside R0: 1.77 to 2.45 times')

flat = re.sub(r'\s+', ' ', TEX)
for s in ('$21$ to $35$ per cent', '$0.78$ to $0.87$', '$1.77$ to $2.45$', 'tracks the dynamical mass'):
    check(s in flat, f'P3 states {s}')
check('until the mass question is settled' not in flat, 'P3 no longer carries the mass question as unsettled')

print(f"\n  {'all checks hold' if not fails else 'FAILED: ' + '; '.join(fails)}")
sys.exit(1 if fails else 0)
