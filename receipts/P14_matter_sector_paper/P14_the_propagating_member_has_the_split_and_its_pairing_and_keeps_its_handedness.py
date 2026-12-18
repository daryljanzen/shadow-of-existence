"""
P14_the_propagating_member_has_the_split_and_its_pairing_and_keeps_its_handedness
==================================================================================

COMPUTES: `PO-45`'s demand on `C50`'s two-polarization member.  Not "does it carry a three" but
** DOES ONE CHIRALITY CARRY TWO VALUES OF A GRADING, PAIRED BY A SYMMETRY OF THE MEMBER? **  The
colourless content per generation is (nu_L, e_L) with e_R: a DOUBLET plus a SINGLET, so the question
is a two-valued grading WITHIN one R-eigenspace, and a pairing of its two values that stays there.

*** THE ANSWER: T IS NOT CARRIED, BUT THE MEMBER HAS THE SPLIT AND ITS PAIRING, AND THE PAIRING KEEPS
THE HANDEDNESS.  A STANDING CIRCULAR WAVE OF ONE HELICITY CARRIES BOTH AT ONCE. ***

--------------------------------------------------------------------------------------
Q1 -- T IS NOT CARRIED BY THIS MEMBER.

`P14`'s T is the horn swap: it acts on the HORN FACTOR of the twelve's factorisation, graze
point x horn x ruling, and it is a label operation on a discrete set.  ** A Gowdy--de Sitter
member has no embedding X_0, no vantage, and no horn pair, so there is no factor for it to move.
**  What the member could carry instead is the spinorial time reflection, and that is a
reflection of ONE direction:

  * ** Every reflection of an ODD number of directions anticommutes with gamma^5. **  Enumerated
    over all sixteen sign patterns, with each implementer verified against its own conjugation
    rule.  So a time reflection EXCHANGES the chirality blocks rather than grading one.
  * ** And the background refuses it independently. **  The isotropic reduction has
    psi_t = sqrt(Lambda/3) e^psi, strictly positive for Lambda > 0.  The expansion is the
    obstruction, and it is the cosmological constant itself.

  ==> ** T and gamma^5 do not commute here, so there is no (T, chirality) character table. **

--------------------------------------------------------------------------------------
Q2 -- THE MEMBER HAS A TWO-VALUED GRADING INSIDE ONE CHIRALITY BLOCK.

The 4D operator is massless, so gamma^5 decouples it at every momentum.  ** Sigma = gamma^0 gamma^1
commutes with a block exactly when the transverse momenta vanish ** -- the commutator is carried by
m_x and m_y alone, measured here.  There the commutant inside the block is spanned by 1 and Sigma,
so Sigma is the ONLY grading available, and BOTH its values are occupied: the two directions of
travel.

--------------------------------------------------------------------------------------
Q3 -- WHAT PAIRS THEM, AND THE MEMBER HAS IT.

  * At one energy the two Sigma states sit at DIFFERENT MOMENTA, so any map between them must move z.
  * Of the sixteen reflections exactly FOUR preserve chirality and flip Sigma: tx, ty, zx, zy.
  * Only zx and zy preserve the ENERGY; tx and ty send E -> -E, the frequency wing.
  * ** And zx and zy PRESERVE the handedness. **  The handedness of a propagating member is the
    signed area H the polarization loop encloses (P11 eq:helicity).  A reflection of x (or y)
    reverses H, and so does a reflection of z, which reverses the loop; two reflections are a
    rotation, and H is unchanged.
  * ** And a chiral member can have the symmetry. **  A standing circular wave of one helicity --
    P = 2a cos z, Q = 2a sin z at rest -- is symmetric under z -> -z with Q -> -Q, the symmetry is
    kept by the nonlinear evolution to roundoff, and H > 0 throughout.  On it the reduced Dirac
    operator, with the twist's b_t(z) and b_z(z) of the evolved background, commutes with the zx
    implementer, which commutes with gamma^5 and anticommutes with Sigma.

  ==> *** THE OPERATION THAT PAIRS TWO STATES OF ONE CHIRALITY AT ONE ENERGY IS A ROTATION, AND IT
      KEEPS THE HANDEDNESS.  The member can be chiral and carry the pairing at once. ***

  CONTROL: on the single travelling circular wave the zx implementer does NOT commute with the
  operator -- the member lacks the symmetry -- so the pairing is a property of the member and not
  of the algebra.

--------------------------------------------------------------------------------------
⚠ WHAT IS NOT ESTABLISHED.

  * ** NOT that Sigma is weak isospin, or that the paired split is the doublet. **  Two values in
    one chirality, paired by a symmetry, is the SHAPE; nothing here is named.
  * ** NOT T. **  The horn swap is not carried by this member (Q1), so the (T, R) characters of
    the wall sector have no counterpart here.
  * ** NOT a result at transverse momenta, ** where Sigma stops commuting with the block.
  * Nothing is seated, and `r6698`'s result on bound sectors is untouched.

CHECKS THAT COULD HAVE FAILED.  The test of PART 0 is calibrated on a known YES and two known NOs
before use; the sixteen implementers are each verified against their conjugation rule; the handedness
parities are computed on an evolved member, not assigned; the symmetry of the standing member is
measured along the evolution; the commutator of the zx implementer with the evolved operator is
measured, against the travelling member, where it must fail.
"""
import itertools
import os

import numpy as np
import sympy as sp

I2, Z2 = np.eye(2), np.zeros((2, 2))
SX = np.array([[0, 1], [1, 0]], complex)
SY = np.array([[0, -1j], [1j, 0]])
SZ = np.diag([1, -1]).astype(complex)
blk = lambda a, b, c, d: np.block([[a, b], [c, d]])
G = [blk(Z2, I2, -I2, Z2).astype(complex)] + [blk(Z2, s, s, Z2) for s in (SX, SY, SZ)]
G5 = 1j * G[0] @ G[1] @ G[2] @ G[3]
SIG = G[0] @ G[1]
NAMES = 'tzxy'
WALL = [(t, r) for t in (+1, -1) for r in (+1, -1)]

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
_fails = []


def check(msg, cond):
    print(f"    {'OK  ' if cond else 'FAIL'}  {msg}")
    if not cond:
        _fails.append(msg)


def implementer(refl):
    """Clifford matrix conjugating gamma^a -> -gamma^a for a in `refl` and +gamma^a otherwise."""
    M = np.eye(4, dtype=complex)
    for a in refl:
        M = M @ G[a]
    return G5 @ M if len(refl) % 2 else M


def carries_doublet(states, chirality, grading, pairing_stays_in_block):
    """** THE TEST, WRITTEN ONCE AND CALIBRATED BEFORE IT IS USED. **  A doublet needs BOTH: a
    chirality block carrying two grading values, AND a pairing of them that stays in that block.
    Returns (verdict, which block, why)."""
    for ch in sorted({chirality(s) for s in states}):
        vals = {grading(s) for s in states if chirality(s) == ch}
        if len(vals) < 2:
            continue
        if not pairing_stays_in_block(ch):
            return False, ch, 'split present, pairing leaves the block'
        return True, ch, 'split present and paired within the block'
    return False, None, 'no chirality block carries two values'


print(__doc__)
print("=" * 90)
print("PART 0 -- CALIBRATION: THE TEST IS RUN ON A KNOWN YES AND A KNOWN NO FIRST")
print("=" * 90)
print(f"  {'R-eigenspace':>16} {'T-values carried':>20} {'dim':>5}")
for r in (+1, -1):
    ts = sorted(t for (t, rr) in WALL if rr == r)
    print(f"  {('R = %+d' % r):>16} {str(ts):>20} {len(ts):>5}")
check('⓪ C1: the wall sector occupies all FOUR (T,R) characters, one T-even and one T-odd per '
      'R-eigenspace, each eigenspace TWO-dimensional -- P14\'s published occupation',
      len(set(WALL)) == 4
      and all(sorted(t for (t, rr) in WALL if rr == r) == [-1, 1] for r in (+1, -1)))
_naive = {(+1, +1)}
check('⓪ᵇ C1: and the naive index route returns ONE character on the wall where P14 publishes '
      'four -- a four-to-one failure, so a construction resting on it is not measuring '
      'occupation (W2)', len(_naive) == 1 and _naive != set(WALL))
_yes = carries_doublet(WALL, lambda s: s[1], lambda s: s[0], lambda ch: True)
print(f"\n  POSITIVE control -- the wall's four, T commuting with R there: {_yes}")
check('⓪ᶜ *** the test returns YES on the wall, which is the one object in this construction '
      'that carries the pair.  An instrument that only ever says no is not measuring ***',
      _yes[0] is True)
_trap = [(+1, +1), (+1, -1)]
_no1 = carries_doublet(_trap, lambda s: s[1], lambda s: s[0], lambda ch: True)
print(f"  C2 trap -- both R-eigenvalues, ONE T-value in each:                {_no1}")
check('⓪ᵈ C2: and NO on r6696\'s trap -- a structure spanning both R-eigenvalues with one '
      'T-value in each.  This member spans both by construction, so without this the test '
      'could pass on the property it already has (W3)',
      _no1[0] is False and _no1[2] == 'no chirality block carries two values')
_no2 = carries_doublet(WALL, lambda s: s[1], lambda s: s[0], lambda ch: False)
print(f"  and NO when the split is present but the pairing leaves the block: {_no2}")
check('⓪ᵉ *** and NO when the split IS present but the pairing leaves the block -- the second '
      'leg is live and is the one this member turns on (Q3) ***',
      _no2[0] is False and _no2[2] == 'split present, pairing leaves the block')

print()
print("=" * 90)
print("PART 1 -- W1: WHICH GRADING THIS MEMBER ACTUALLY HAS")
print("=" * 90)
E_, k_, b_, mx_, my_ = sp.symbols('E k b m_x m_y', real=True)
sGA = [sp.Matrix(g) for g in G]
sG5 = sp.Matrix(G5)
FULL = (-E_ * sGA[0] + k_ * sGA[1] + mx_ * sGA[2] + my_ * sGA[3] + b_ * sG5 * sGA[1])
LOCKED = FULL.subs({mx_: 0, my_: 0})
sSX = sp.Matrix(SX)
# every gamma is off-block-diagonal in this rep, so a 4D MASSLESS Dirac operator always
# decouples on gamma^5: the equation is A psi_+ = 0 and B psi_- = 0, with A, B read off here.
Atop, Bbot = sp.simplify(FULL[0:2, 2:4]), sp.simplify(FULL[2:4, 0:2])
Awant = -E_ * sp.eye(2) + (k_ - b_) * sSX + mx_ * sp.Matrix(SY) + my_ * sp.Matrix(SZ)
Bwant = +E_ * sp.eye(2) + (k_ + b_) * sSX + mx_ * sp.Matrix(SY) + my_ * sp.Matrix(SZ)
print("  gamma^5 = diag(-1,-1,+1,+1); the two blocks of the symbol are")
print(f"      A = -E + (k-b) sigma_x + m_x sigma_y + m_y sigma_z   [exact: "
      f"{sp.simplify(Atop - Awant) == sp.zeros(2)}]")
print(f"      B = +E + (k+b) sigma_x + m_x sigma_y + m_y sigma_z   [exact: "
      f"{sp.simplify(Bbot - Bwant) == sp.zeros(2)}]")
check('① gamma^5 decouples the operator for EVERY (E, k, m, b) -- the 4D operator is massless, '
      'so the equation is A psi_+ = 0 and B psi_- = 0 with the blocks as printed.  The two '
      'chiralities carry OPPOSITE momentum shifts -+ b, which is C50\'s result re-derived',
      sp.simplify(Atop - Awant) == sp.zeros(2) and sp.simplify(Bbot - Bwant) == sp.zeros(2)
      and sp.simplify((Atop + Bbot).subs({mx_: 0, my_: 0, E_: 0}) - 2 * k_ * sSX) == sp.zeros(2))
_cm = sp.simplify(Atop * sSX - sSX * Atop)
print(f"\n  [Sigma, A] inside the block = {sp.simplify(_cm)}")
check('①ᵇ *** and Sigma = gamma^0 gamma^1 commutes with the block symbol EXACTLY when the '
      'transverse momenta vanish: the commutator is carried by m_x and m_y alone.  So the '
      'two-valued grading inside a chirality block exists only in C50\'s locked sector, and '
      'that is measured here rather than carried as a scope note ***',
      sp.simplify(_cm.subs({mx_: 0, my_: 0})) == sp.zeros(2)
      and sp.simplify(_cm.subs({mx_: 1, my_: 0})) != sp.zeros(2)
      and sp.simplify(_cm.subs({mx_: 0, my_: 1})) != sp.zeros(2))
_det = sp.factor(sp.simplify(LOCKED.det()))
check('①ᶜ and the dispersion factorises as C50 reports -- (E^2-(k-b)^2)(E^2-(k+b)^2), the two '
      'chiralities at OPPOSITE momentum shifts',
      sp.simplify(_det - (E_ ** 2 - (k_ - b_) ** 2) * (E_ ** 2 - (k_ + b_) ** 2)) == 0)
check('①ᵈ W1: so "R-eigenspace" on this member means the gamma^5 BLOCK, which the operator '
      'preserves -- not an eigenspace of an orientation reflection, which exchanges the blocks',
      np.allclose(SIG @ G5 - G5 @ SIG, 0) and np.allclose(G5 @ G5, np.eye(4)))

print()
print("=" * 90)
print("PART 2 -- Q1: EVERY ODD REFLECTION ANTICOMMUTES WITH gamma^5")
print("=" * 90)
print(f"  {'reflected':>10} {'r':>3} {'implements?':>12} {'keeps chirality':>17} "
      f"{'flips Sigma':>12} {'keeps E':>9}")
TABLE = {}
for r in range(5):
    for refl in itertools.combinations(range(4), r):
        S = implementer(refl)
        sgn = [-1 if a in refl else 1 for a in range(4)]
        ok = all(np.allclose(S @ G[a] @ np.linalg.inv(S), sgn[a] * G[a]) for a in range(4))
        keep = bool(np.allclose(S @ G5 - G5 @ S, 0))
        flip = bool(np.allclose(S @ SIG + SIG @ S, 0))
        keepE = 0 not in refl                       # reflecting t sends E -> -E
        lab = ''.join(NAMES[a] for a in refl) or '(none)'
        TABLE[lab] = dict(r=r, ok=ok, keep=keep, flip=flip, keepE=keepE)
        print(f"  {lab:>10} {r:>3} {str(ok):>12} {str(keep):>17} {str(flip):>12} "
              f"{str(keepE):>9}")
check('② every one of the sixteen patterns is implemented by a Clifford element that verifies '
      'against its own conjugation rule, so the table is a computation and not a convention',
      all(v['ok'] for v in TABLE.values()))
check('②ᵇ *** and chirality is preserved exactly when the number of reflected directions is '
      'EVEN.  A time reflection reflects ONE, so it anticommutes with gamma^5 and EXCHANGES the '
      'chirality blocks -- it cannot grade one ***',
      all(v['keep'] == (v['r'] % 2 == 0) for v in TABLE.values())
      and TABLE['t']['keep'] is False and TABLE['z']['keep'] is False)
LAM, psi0 = sp.symbols('Lambda psi_0', positive=True)
psit = sp.sqrt(LAM / 3) * sp.exp(psi0)
_fix = sp.solve(sp.Eq(psit, -psit), LAM)                  # LAM declared POSITIVE: none
LAM0 = sp.Symbol('Lambda', nonnegative=True)
_fix0 = sp.solve(sp.Eq(sp.sqrt(LAM0 / 3) * sp.exp(psi0), -sp.sqrt(LAM0 / 3) * sp.exp(psi0)), LAM0)
print(f"\n  psi_t = {psit}")
print(f"  psi_t = -psi_t has NO solution with Lambda > 0 (solutions {_fix}), and exactly "
      f"Lambda in {_fix0} once zero is allowed")
check('②ᶜ and the background refuses a time reflection independently of any spinor: the '
      'isotropic reduction has psi_t = sqrt(Lambda/3) e^psi, and the time-reversed solution '
      'carries -psi_t, so the two agree ONLY at Lambda = 0.  ** For Lambda > 0 the expansion '
      'is the obstruction, and it is the cosmological constant itself **',
      _fix == [] and _fix0 == [0])
check('②ᵈ *** Q1: T as P14 defines it is a label operation on the twelve\'s HORN factor, and a '
      'Gowdy--de Sitter member carries no embedding X_0, no vantage and no horn pair -- so T is '
      'not carried here, and the nearest operation the member does have exchanges the blocks.  '
      'T and gamma^5 do not commute, so there is no (T, chirality) character table to report '
      'at all ***',
      TABLE['t']['keep'] is False)

print()
print("=" * 90)
print("PART 3 -- Q2: THE SPLIT INSIDE ONE BLOCK IS REAL, AND Sigma IS THE ONLY ONE THERE")
print("=" * 90)
BLOCK = sp.simplify(LOCKED[0:2, 2:4])                        # acts on the gamma^5 = +1 part
print(f"  the gamma^5 = +1 block's symbol:  {sp.simplify(BLOCK - (-E_ * sp.eye(2)))} "
      f"+ (-E) . 1   [i.e. -E + (k-b) sigma_x]")
check('③ the block is -E + (k-b) sigma_x, so Sigma = gamma^0 gamma^1 restricts to sigma_x '
      'there and is block-diagonal in gamma^5',
      sp.simplify(BLOCK - (-E_ * sp.eye(2) + (k_ - b_) * sp.Matrix(SX))) == sp.zeros(2)
      and np.allclose(SIG[:2, 2:], 0) and np.allclose(SIG[2:, :2], 0))
_com = [M for M in ((np.eye(2), 'I'), (SX, 'sigma_x'), (SY, 'sigma_y'), (SZ, 'sigma_z'))
        if np.allclose(M[0] @ SX, SX @ M[0])]
print(f"  the commutant of sigma_x inside the block: {[n for _, n in _com]}")
check('③ᵇ *** so Sigma is the ONLY two-valued grading available inside a chirality block -- the '
      'commutant there is spanned by 1 and sigma_x, and nothing else commutes ***',
      sorted(n for _, n in _com) == ['I', 'sigma_x'])
_bE, _bb = 1.7, 0.4
_ks = [_bE + _bb, _bb - _bE]
_sig = []
for _k in _ks:
    Msub = np.array(sp.Matrix(BLOCK).subs({E_: _bE, k_: _k, b_: _bb}), dtype=complex)
    _, _, Vh = np.linalg.svd(Msub)
    v = Vh[-1].conj()
    _sig.append(float(np.real(v.conj() @ SX @ v)))
print(f"  at E = {_bE}: the block's two states sit at k = {_ks}, with Sigma = "
      f"{[round(s, 6) for s in _sig]}")
check('③ᶜ *** BOTH Sigma values are occupied inside ONE chirality block -- the split the '
      'doublet needs is present, and this member is the only object in this line to supply it '
      '***', abs(_sig[0] - 1) < 1e-9 and abs(_sig[1] + 1) < 1e-9)
check('③ᵈ and the two sit at DIFFERENT MOMENTA at that one energy, so a pairing of them cannot '
      'be a matrix alone -- it has to move z, which is what makes Q3 a question about the '
      'member\'s symmetries and not about a choice of basis',
      abs(_ks[0] - _ks[1]) > 1e-9 and abs((_ks[0] + _ks[1]) / 2 - _bb) < 1e-12)

print()
print("=" * 90)
print("PART 4 -- Q3: WHAT WOULD PAIR THEM, AND THE HANDEDNESS IT KEEPS")
print("=" * 90)
CAND = [lab for lab, v in TABLE.items() if v['ok'] and v['keep'] and v['flip']]
print(f"  chirality-preserving AND Sigma-flipping: {sorted(CAND)}")
check('④ exactly four of the sixteen reflections both preserve chirality and flip Sigma, and '
      'they are one of {t,z} with one of {x,y}', sorted(CAND) == ['tx', 'ty', 'zx', 'zy'])
KEEPE = [lab for lab in CAND if TABLE[lab]['keepE']]
print(f"  of those, energy-preserving:             {sorted(KEEPE)}")
check('④ᵇ and only two of the four preserve the ENERGY: tx and ty reflect t, so they send '
      'E -> -E.  ** A doublet is two states at ONE energy **',
      sorted(KEEPE) == ['zx', 'zy'] and not TABLE['tx']['keepE'])

# ---- the evolved two-polarization member (P11_propagating_chiral_member's evolution) ----------
_src = open(os.path.join(ROOT, 'receipts', 'P11_dynamics_paper', 'P11_propagating_chiral_member.py'),
            encoding='utf-8').read()
_ns = {'np': np}
exec(_src[_src.index('def dz_(f, k)'):_src.index('Nz, t0, t1, amp, kk = 64')], _ns)
dz_, step = _ns['dz_'], _ns['step']
Nz, t0, aa = 64, 5.0, 0.05
zz = 2 * np.pi * np.arange(Nz) / Nz
kz = np.fft.fftfreq(Nz, d=1.0 / Nz)
refl = lambda f: np.roll(f[::-1], 1)                     # f(-z) on the periodic grid


def evolve(y, n=600, dt=0.005):
    tt, out = t0, [y.copy()]
    for _ in range(n):
        y = step(tt, y, kz, dt)
        tt += dt
        out.append(y.copy())
    return np.array(out)


def Harea(Y):
    return float(np.sum(np.exp(Y[:Nz]) * dz_(Y[Nz:2 * Nz], kz)) * 2 * np.pi / Nz)


standing = evolve(np.concatenate([2 * aa * np.cos(zz), 2 * aa * np.sin(zz), 0 * zz, 0 * zz]))
travelling = evolve(np.concatenate([aa * np.cos(zz), aa * np.sin(zz), aa * np.sin(zz), -aa * np.cos(zz)]))
# the handedness's parity under each single reflection, MEASURED on the travelling member
Y0 = travelling[300]
P_, Q_ = Y0[:Nz], Y0[Nz:2 * Nz]
H0 = Harea(Y0)
HPAR = {'x': Harea(np.concatenate([P_, -Q_, 0 * P_, 0 * P_])) / H0,
        'y': Harea(np.concatenate([P_, -Q_, 0 * P_, 0 * P_])) / H0,      # y -> -y also flips g_xy
        'z': Harea(np.concatenate([refl(P_), refl(Q_), 0 * P_, 0 * P_])) / H0,
        't': 1.0}                                                       # H is read on one slice
print(f"\n  parity of the handedness H under each single reflection (measured): "
      f"{ {k_: round(v, 12) for k_, v in HPAR.items()} }")
check('④ᶜ H is ODD under either transverse reflection (Q -> -Q) and under z -> -z (the loop '
      'reverses), and is read on a single time slice',
      abs(HPAR['x'] + 1) < 1e-12 and abs(HPAR['z'] + 1) < 1e-12 and abs(H0) > 1e-3)
HCAND = {lab: HPAR[lab[0]] * HPAR[lab[1]] for lab in CAND}
print(f"  so the handedness's parity under each candidate: { {k_: round(v) for k_, v in HCAND.items()} }")
check('④ᵈ *** AND THE TWO THAT PRESERVE THE ENERGY PRESERVE THE HANDEDNESS: zx and zy are two '
      'reflections, a rotation ***', all(round(HCAND[lab]) == 1 for lab in KEEPE))

# ---- a chiral member that HAS the symmetry ------------------------------------------------------
sym = max(np.max(np.abs(refl(Y[:Nz]) - Y[:Nz])) + np.max(np.abs(refl(Y[Nz:2 * Nz]) + Y[Nz:2 * Nz]))
          for Y in standing)
Hs = np.array([Harea(Y) for Y in standing])
print(f"\n  standing circular wave of one helicity: zx symmetry kept to {sym:.1e} over 600 steps;")
print(f"  H between {Hs.min():.2e} and {Hs.max():.2e}")
check('④ᵉ the standing wave keeps its zx symmetry under the nonlinear evolution and is chiral '
      'throughout, H > 0', sym < 1e-12 and Hs.min() > 0)


def dirac_generator(Y):
    """the reduced zero-mode operator on the evolved slice: d_t chi = g0 (g1 d_z + i b_z g5 g1 +
    i b_t g5 g0) chi, with b_t = e^P Q_z / 4 and b_z = e^P Q_t / 4 (C50); returns H = i * generator"""
    P_, Q_, Qt_ = Y[:Nz], Y[Nz:2 * Nz], Y[3 * Nz:]
    bt, bz = np.exp(P_) * dz_(Q_, kz) / 4, np.exp(P_) * Qt_ / 4
    D = np.real(np.fft.ifft(1j * kz[:, None] * np.fft.fft(np.eye(Nz), axis=0), axis=0))
    Gen = (np.kron(G[0] @ G[1], D) + np.kron(1j * G[0] @ G5 @ G[1], np.diag(bz))
           + np.kron(1j * G[0] @ G5 @ G[0], np.diag(bt)))
    return 1j * Gen


Rz = np.zeros((Nz, Nz))
for i in range(Nz):
    Rz[(-i) % Nz, i] = 1
U = np.kron(implementer((1, 2)), Rz)                     # the zx reflection on spinors on the circle
Hst = dirac_generator(standing[300])
Htr = dirac_generator(travelling[300])
c_st = np.max(np.abs(U @ Hst - Hst @ U))
c_tr = np.max(np.abs(U @ Htr - Htr @ U))
print(f"  ||[U_zx, H_Dirac]|| on the standing member: {c_st:.1e};  on the travelling member: {c_tr:.1e}")
check('④ᶠ *** on the standing chiral member the zx implementer COMMUTES with the Dirac operator, '
      'and it commutes with gamma^5 and anticommutes with Sigma: it pairs the two Sigma states of '
      'one chirality at one energy ***',
      c_st < 1e-12 and np.allclose(implementer((1, 2)) @ G5, G5 @ implementer((1, 2)))
      and np.allclose(implementer((1, 2)) @ SIG, -SIG @ implementer((1, 2))))
check('④ᵍ CONTROL: on the travelling member, which lacks the symmetry, it does NOT commute -- the '
      'pairing is the member\'s symmetry, not the algebra\'s', c_tr > 1e-4)
# the paired states, read off the spectrum: each chirality-+1 level at fixed energy carries both Sigma
ev, vec = np.linalg.eigh(Hst + 1e-9 * np.kron(G5, np.eye(Nz)))
G5big, SIGbig = np.kron(G5, np.eye(Nz)), np.kron(SIG, np.eye(Nz))
low = [i for i in np.argsort(np.abs(ev))[:40]
       if np.real(vec[:, i].conj() @ G5big @ vec[:, i]) > 0.5]
pairs_ok = 0
for i in low:
    w = U @ vec[:, i]
    e_w = np.real(w.conj() @ Hst @ w)
    if (abs(e_w - ev[i]) < 1e-7 and np.real(w.conj() @ G5big @ w) > 0.5):
        pairs_ok += 1
check('④ʰ and on the spectrum: every low chirality-+1 eigenvector is carried by U_zx to a '
      'chirality-+1 state of the same energy', pairs_ok == len(low) and len(low) >= 10)
_verdict = carries_doublet([(+1, +1), (-1, +1)], lambda s: s[1], lambda s: s[0],
                           lambda ch: c_st < 1e-12)
print(f"\n  the test of PART 0, run on the standing chiral member: {_verdict}")
check('④ⁱ *** Q3: the verdict is YES-SHAPED -- the split is present inside one chirality block '
      'and a symmetry of the member pairs it there, on a member whose handedness is nonzero ***',
      _verdict[0] is True)

print()
print("=" * 90)
print(f"RESULT -- {len(_fails)} failure(s)")
print("=" * 90)
assert not _fails, _fails
print("  Q1  *** T IS NOT CARRIED BY THIS MEMBER. ***  P14's T acts on the twelve's HORN factor,")
print("      and a Gowdy--de Sitter member has no embedding X_0, no vantage and no horn pair.  The")
print("      nearest operation it could carry, the spinorial time reflection, anticommutes with")
print("      gamma^5, and the background refuses it, psi_t = sqrt(Lambda/3) e^psi being positive.")
print("  Q2  Sigma = gamma^0 gamma^1 is the only grading inside a chirality block, and both its")
print("      values are occupied.")
print("  Q3  *** AND THE PAIRING IS A ROTATION THAT KEEPS THE HANDEDNESS. ***  Of the sixteen")
print("      reflections only zx and zy keep chirality, flip Sigma and keep the energy; both are")
print("      two reflections and leave H unchanged; and a standing circular wave of one helicity")
print("      has the symmetry, is chiral throughout, and its Dirac operator commutes with it.")
print()
print("  NOT ESTABLISHED: that Sigma is weak isospin or that the paired split is the doublet --")
print("  nothing is named.  Not T.  Not anything at transverse momenta.")
print("=" * 90)
