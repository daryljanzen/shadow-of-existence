"""P14_the_three_are_gapped_wall_indices_and_the_closed_bead_balances_them.py

WHAT IT ESTABLISHES.  The deformation invariance of P14's chirality count, computed on P14's own
radial operator and one vantage's closed bead in the leaf's proper measure dl = dr/sqrt|f|.

  (1) On the closed bead the Atiyah--Singer index is ZERO, and it is zero as 3 - 3, not as an
      absence: the leaf operator D = d/dl + lambda/r has one zero mode of each chirality.  The
      positive-chirality mode (ker D) sits at the wall where the signed radius passes from the
      conjugate branch (r < 0, 2M < 0) to the matter branch (r > 0, M > 0); the negative-chirality
      mode (ker D*) sits at the other zero of r, the reversed wall.  R, which reverses the signed
      radius, exchanges them.  This is the matter/antimatter pairing P14's cosmogenesis section
      states, read off the operator.
  (2) Each wall carries a LOCAL index, +1 or -1, equal to (sgn m on the side it enters - sgn m on
      the side it leaves)/2 with m = lambda/r: the Callias index of a domain wall, whose exact
      solution is Jackiw--Rebbi's and whose one-mode-per-kink statement is P14's own Lean lemma
      (mw_exactly_one, mw_flip).  It depends only on the signs of m on the two arcs the wall
      separates and on m staying away from zero there.
  (3) Deformation invariance, computed: forty random deformations of the core of both walls
      (large additive bumps of either sign, through the branch point where m runs as l^(-2/3)) and
      of the arcs (multiplicative, sign kept), most of which break R, leave exactly one near-zero
      pair per bead -- one mode at each wall -- separated from the rest of the spectrum by the
      arcs' gap.  Where R is broken the pair is no longer exactly at zero; it is split by an
      amount exponentially small in lambda times the arc's integral of |m|.  A deformation that
      flips the sign of m on a stretch of an arc adds a wall pair and adds a near-zero pair: the
      count follows the signs and nothing else.
  (4) The Nariai member.  The between-horizon arc converges to pi alpha/sqrt3 = 1.8138 alpha
      (P14_leaf_compactness, P14_the_between_horizon_leaf_converges_at_nariai); the INNER arc,
      from r = 0 to the black-hole horizon, diverges logarithmically as the horizons merge, at
      alpha/(2 sqrt3) per e-fold of the gap M_N - M.  So the closed bead is not compact at the
      Nariai member.  The local index does not use compactness: each wall's mode is bound by the
      signs of m on its two sides, and as the arcs lengthen it is bound more tightly.

WHAT THIS MEANS FOR P14.  The three chiral modes are three local indices, one per vantage's
matter wall, each fixed by the signs of the superpotential on the static regions it separates and
invariant under every deformation that keeps those signs and keeps the gap.  The closed-bead
index 0 is the balance of those three against their three R-partners on the reversed walls.  The
120-degree rotation carrying one vantage to the next is a symmetry of the throat circle, so one
vantage computed is all three.

SPIN STRUCTURE.  Both are carried.  With the periodic structure and R intact the pair is exactly at
zero; with the antiperiodic structure it is split by the same exponentially small amount as an
R-breaking deformation produces.  The count of wall-localised modes is the same in all four cases.

ITINERARY.  The bead is modelled as the matter arc (r from 0 through the black-hole horizon to the
cosmological turning point and back) followed by its R-image on the conjugate branch.  Nothing
below depends on that choice beyond the signs of m on the arcs and the integrable l^(-2/3) wall,
and the deformations in (3) vary everything else.

NOT CLAIMED.  Not that the closed-bead index protects the three (it is zero); not that the leaf
is compact at Nariai (it is not); not that the operator dispute between the frame and tortoise
pairings is settled (the leaf-measure frame form lambda/r is used, as in
P14_the_leaf_measure_closes_completeness_by_a_different_theorem; the tortoise form W = lambda
sqrt(f)/r has the same sign on each arc, which is all the local index reads).

STATUS: ALL PASS   RUN: python3 P14_the_three_are_gapped_wall_indices_and_the_closed_bead_balances_them.py
RUNTIME: ~20 s
COMPUTES: on P14's member M = 0.12, alpha = 1: the horizons, the half-arc length and the arc's
  integral of m per unit lambda; the closed-bead SVD of D at lambda = 1, 2, 3 on both spin
  structures, with the location of each chirality's mode; forty random deformations; the
  splitting against lambda for one fixed R-breaking deformation; the inner and between-horizon
  arc lengths as M -> M_N.
CONTROLS: the sign-flip deformation (adds a near-zero pair); the near-wall law r^3 = (9/2) M l^2
  and the superpotential READ from P14's source; the between-horizon length at Nariai against
  P14_leaf_compactness's 1.8138.
ORIGIN: built new.
"""
import pathlib

import numpy as np
from scipy.linalg import svd
from scipy.optimize import brentq

FAILED = []


def check(label, ok, shown=''):
    print(f"    {'OK  ' if ok else 'FAIL'}  {label}" + (f"   ->  {shown}" if shown else ''))
    if not ok:
        FAILED.append(label)


SRC = (pathlib.Path(__file__).resolve().parents[2] / 'corpus' / 'matter_sector_paper.tex').read_text(encoding='utf-8')
check("P14 prints the superpotential W = lambda sqrt(f)/r (read, not recalled)",
      r'W(r)=\frac{\lambda\sqrt{f}}{r}' in SRC)
check("P14 prints the near-wall law r^3 = (9/2) M l^2 (read, not recalled)",
      r'r^{3}=\tfrac92 M\ell^{2}' in SRC)


def half_arc(M, AL=1.0, n=40001):
    """The matter half-arc r: 0 -> r_b -> r_c in the leaf measure: arrays l(r), r, F(r) = int m dl / lambda."""
    f = lambda r: 1 - 2*M/r - r**2/AL**2
    rb = brentq(f, 2*M*(1 + 1e-7), AL/np.sqrt(3))
    rc = brentq(f, AL/np.sqrt(3), AL)
    ls, rs, Fs = [0.0], [0.0], [0.0]
    for a, b in ((0.0, rb), (rb, rc)):
        th = np.linspace(0, np.pi, n)
        r = a + (b - a)*(1 - np.cos(th))/2
        dr = (b - a)/2*np.sin(th)
        g = np.abs(f(np.where(r > 0, r, 1e-300)))
        ok = (g > 0) & (r > 0)
        wl = np.where(ok, dr/np.sqrt(np.where(ok, g, 1)), 0.0)
        wF = np.where(ok, dr/(np.where(ok, r, 1)*np.sqrt(np.where(ok, g, 1))), 0.0)
        if a == 0.0:
            wF[0] = wF[1]          # dl/r is finite as r -> 0: dr/(r sqrt(2M/r)) -> const d(theta)
        l = ls[-1] + np.concatenate([[0], np.cumsum(0.5*(wl[1:] + wl[:-1])*np.diff(th))])
        F = Fs[-1] + np.concatenate([[0], np.cumsum(0.5*(wF[1:] + wF[:-1])*np.diff(th))])
        ls += list(l[1:]); rs += list(r[1:]); Fs += list(F[1:])
    return np.array(ls), np.array(rs), np.array(Fs), rb, rc


M = 0.12
print('\n  (0)  THE BEAD IN THE LEAF MEASURE, M = 0.12, alpha = 1')
l, r, F, rb, rc = half_arc(M)
Lh, Fh = l[-1], F[-1]
check('the horizons', abs(rb - 0.25697) < 1e-4 and abs(rc - 0.84644) < 1e-4, f'r_b = {rb:.5f}, r_c = {rc:.5f}')
check('the half-arc (r = 0 to the cosmological turning point) has finite length', abs(Lh - 2.2069) < 1e-3, f'{Lh:.4f}')
check('the arc integral of m = lambda/r per unit lambda is finite: the wall coefficient is integrable',
      abs(Fh - 6.9258) < 1e-3, f'{Fh:.4f}')
i = np.searchsorted(l, 1e-4)
check('near the wall r^3 -> (9/2) M l^2', abs(r[i]**3/(4.5*M*l[i]**2) - 1) < 0.02, f'ratio {r[i]**3/(4.5*M*l[i]**2):.4f} at l = 1e-4')

# the closed bead: matter arc out and back (m > 0), then its R-image (m < 0)
L1 = np.concatenate([l, 2*Lh - l[::-1][1:]])
F1 = np.concatenate([F, 2*Fh - F[::-1][1:]])
LL = np.concatenate([L1, 2*Lh + L1[1:]])
FF = np.concatenate([F1, F1[-1] - F1[1:]])
Lt = 4*Lh
WALL_B, WALL_A = 0.0, Lt/2      # B: conjugate -> matter in increasing l;  A: matter -> conjugate


def build(mu, h, anti):
    N = len(mu)
    D = np.zeros((N, N))
    for k in range(N):
        D[k, (k + 1) % N] = (-1.0 if (anti and k == N - 1) else 1.0)/h
        D[k, k] = -np.exp(-mu[k])/h        # exact cell transfer: ker D is e^{-int m} cell by cell
    return D


def base_mu(N, lam):
    lg = np.linspace(0, Lt, N + 1)
    return lg[:-1] + 0.5*(lg[1] - lg[0]), lam*np.diff(np.interp(lg, LL, FF)), lg[1] - lg[0]


def modes(D, x):
    U, s, Vt = svd(D)
    s, U, Vt = s[::-1], U[:, ::-1], Vt[::-1]
    near = lambda c: (np.abs(x - c) < Lt/4) | (np.abs(x - c - Lt) < Lt/4) | (np.abs(x - c + Lt) < Lt/4)
    dist = lambda p, c: min(abs(p - c), abs(p - c - Lt), abs(p - c + Lt))
    peak = max(dist(x[np.argmax(Vt[0]**2)], WALL_B), dist(x[np.argmax(U[:, 0]**2)], WALL_A))
    return s, float(np.sum(Vt[0][near(WALL_B)]**2)), float(np.sum(U[near(WALL_A), 0]**2)), peak


N = 900
print('\n  (1)  THE CLOSED BEAD: index 0 = 3 - 3 per vantage, read as one mode of each chirality')
check('the loop integral of m vanishes: R carries the matter arc onto the conjugate arc with m reversed',
      abs(FF[-1]) < 1e-9, f'{FF[-1]:.2e}')
split_anti = {}
for lam in (1, 2, 3):
    x, mu, h = base_mu(N, lam)
    for anti in (False, True):
        s, wB, wA, _ = modes(build(mu, h, anti), x)
        tag = 'antiperiodic' if anti else 'periodic'
        if anti:
            split_anti[lam] = s[0]
        check(f'lambda = {lam}, {tag}: one near-zero pair, gapped; ker D at the matter-entry wall, ker D* at the reversed wall',
              s[0] < 1e-3*s[1] and wB > 0.999 and wA > 0.999,
              f'smallest {s[0]:.2e}, next {s[1]:.3f}; weights {wB:.4f}, {wA:.4f}')
        if not anti:
            check(f'lambda = {lam}, periodic and R intact: the pair is EXACTLY at zero', s[0] < 1e-12, f'{s[0]:.1e}')
rate = np.log(split_anti[2]/split_anti[3])
check('antiperiodic: the splitting falls exponentially in lambda, at the rate the arc sets -- the arc integral of '
      '|m| per unit lambda, 2 x 6.9258 = 13.85, which is the tunnelling exponent between the two walls',
      abs(rate - 2*Fh) < 0.3, f'{split_anti[1]:.2e}, {split_anti[2]:.2e}, {split_anti[3]:.2e}; rate {rate:.2f} per unit lambda')
check('the printed figures: the rate 13.71 per unit lambda against the arc\'s 2 x 6.9258 = 13.85',
      abs(rate - 13.71) < 0.005 and abs(2*Fh - 13.85) < 0.005, f'{rate:.4f} and {2*Fh:.4f}')

print('\n  (2)  THE LOCAL INDEX, from the signs of m on the arcs each wall separates')
xs, mu1, h1 = base_mu(N, 1)
m_at = lambda c: float(np.interp(c % Lt, xs, mu1/h1))
iB = 0.5*(np.sign(m_at(WALL_B + Lt/4)) - np.sign(m_at(WALL_B - Lt/4)))
iA = 0.5*(np.sign(m_at(WALL_A + Lt/4)) - np.sign(m_at(WALL_A - Lt/4)))
check('the matter-entry wall has local index +1 and the reversed wall -1; they sum to the closed-bead 0',
      iB == 1 and iA == -1, f'{iB:+.0f}, {iA:+.0f}')
check('the gap on the arcs is |m| >= lambda/r_c (the cosmological turning point), bounded away from zero',
      abs(np.min(np.abs(mu1/h1)) - 1/rc) < 0.01, f'min |m| = {np.min(np.abs(mu1/h1)):.4f}, 1/r_c = {1/rc:.4f}')
check('the printed gap: min abs(m) = 1.1814 per unit lambda', abs(np.min(np.abs(mu1/h1)) - 1.1814) < 5e-5,
      f'{np.min(np.abs(mu1/h1)):.5f}')

print('\n  (3)  DEFORMATION INVARIANCE: forty random deformations of the cores and the arcs')
rng = np.random.default_rng(14)
bump = lambda x, cs, ws, As: sum(A*np.exp(-((x - c)/w)**2) for c, w, A in zip(cs, ws, As))


def deform(lam, anti, flip=False, strength=None, seed=None):
    g_rng = rng if seed is None else np.random.default_rng(seed)
    x, mu, h = base_mu(N, lam)
    g = bump(x, g_rng.uniform(0, Lt, 6), g_rng.uniform(0.3, 1.5, 6), g_rng.normal(0, 1.5, 6))
    mu = mu*(1 + 0.8*np.tanh(g))                                      # arcs: sign kept, size changed
    amp = 4*lam if strength is None else strength
    for wc in (WALL_B, WALL_A, Lt):                                   # cores: any sign, large, through r = 0
        mu = mu + h*bump(x, wc + g_rng.uniform(-0.25, 0.25, 3), g_rng.uniform(0.05, 0.2, 3), g_rng.normal(0, amp, 3))
    if flip:
        mu = np.where(np.abs(x - Lt/4) < 0.8, -mu, mu)
    return x, mu, h


rows = []
for t in range(40):
    lam, anti = 1 + t % 3, bool(t % 2)
    x, mu, h = deform(lam, anti)
    s, wB, wA, pk = modes(build(mu, h, anti), x)
    rows.append((s[0]/s[1], s[1], wB, wA, abs(mu.sum()), pk, lam))
rows = np.array(rows)
check('in every trial exactly one near-zero pair, below 1% of the next level',
      rows[:, 0].max() < 1e-2, f'max ratio {rows[:, 0].max():.2e}')
check('and its two chiralities peak in the two cores, ker D at the matter-entry wall, ker D* at the reversed one',
      rows[:, 5].max() < 0.5, f'largest distance of a peak from its wall {rows[:, 5].max():.2f} (cores are +-0.45 wide; the loop is {Lt:.2f})')
hi = rows[:, 6] > 1
check('with most of their weight in that wall\'s half of the bead: above 0.85 at lambda = 1, where a deformation '
      'can cut the arc gap fivefold, and above 0.95 from lambda = 2',
      min(rows[~hi, 2].min(), rows[~hi, 3].min()) > 0.85 and min(rows[hi, 2].min(), rows[hi, 3].min()) > 0.95,
      f'{min(rows[~hi, 2].min(), rows[~hi, 3].min()):.3f} and {min(rows[hi, 2].min(), rows[hi, 3].min()):.4f}')
check('the deformations break R: the loop integral of m ranges far from zero',
      rows[:, 4].max() > 10 and (rows[:, 4] > 0.05).sum() >= 38, f'|oint m| from {rows[:, 4].min():.2f} to {rows[:, 4].max():.1f}')
check('the printed figure: the loop integral of m reaches 39.4 in size', abs(rows[:, 4].max() - 39.4) < 0.05,
      f'{rows[:, 4].max():.3f}')
spl = []
for lam in (1, 2, 3, 4):
    x, mu, h = deform(lam, False, strength=3.0, seed=7)
    spl.append(modes(build(mu, h, False), x)[0][0])
slope = np.polyfit([1, 2, 3, 4], np.log(spl), 1)[0]
check('for one fixed R-breaking deformation the splitting falls exponentially in lambda',
      slope < -3 and all(np.diff(np.log(spl)) < 0), f'{np.array2string(np.array(spl), precision=2)}, slope {slope:.2f} per unit lambda')
x, mu, h = deform(3, False, flip=True, seed=3)
s = modes(build(mu, h, False), x)[0]
check('CONTROL: flipping the sign of m on a stretch of an arc adds a wall pair and adds a near-zero pair',
      s[1] < 0.05*s[2], f'smallest {np.array2string(s[:4], precision=3)}')

print('\n  (4)  THE NARIAI MEMBER: the between-horizon arc converges, the inner arc does not')
MN = 1/(3*np.sqrt(3))
gaps = (1e-2, 1e-3, 1e-4, 1e-5, 1e-6)
Lin, Lst = [], []
for e in gaps:
    l_, r_, F_, rb_, rc_ = half_arc(MN*(1 - e), n=200001)
    Lin.append(float(np.interp(rb_, r_, l_)))     # r runs monotonically 0 -> r_b -> r_c along the half-arc
    Lst.append(l_[-1] - Lin[-1])
Lin, Lst = np.array(Lin), np.array(Lst)
check('CONTROL: the between-horizon arc converges to pi alpha/sqrt3 = 1.8138 alpha (P14_leaf_compactness)',
      abs(Lst[-1] - np.pi/np.sqrt(3)) < 1e-3, f'{np.array2string(Lst, precision=4)}')
inc = np.diff(Lin)
check('the inner arc diverges: it grows by ln10 alpha/(2 sqrt3) = 0.665 alpha per decade of the gap',
      np.all(np.abs(inc[-2:] - np.log(10)/(2*np.sqrt(3))) < 0.01), f'{np.array2string(Lin, precision=3)}, increments {np.array2string(inc, precision=3)}')
check('the printed figures: the between-horizon arc 1.8138 alpha and the inner arc\'s 0.665 alpha per decade',
      abs(Lst[-1] - 1.8138) < 5e-5 and abs(inc[-1] - 0.665) < 5e-4, f'{Lst[-1]:.5f} and {inc[-1]:.5f}')

print()
if FAILED:
    raise SystemExit(f'{len(FAILED)} FAILED: ' + '; '.join(FAILED))
print('ALL PASS')
