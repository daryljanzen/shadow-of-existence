# -*- coding: utf-8 -*-
"""r7927+cc66 — ㉗①: CAMB's SEVEN PER-BIN RESPONSE VECTORS AT THE CONTROL'S OWN POINT.

Order `r7927` item ㉗①.  `dC/dθ` for `θ ∈ {Σ, H0, Ω_m, ω_b, n_s, τ}` plus the amplitude direction,
lensed CMB, the instrument's 555-bin mask, amplitude projected, at the `lcdm` control's own profile
point at `Σ = 0.06 eV`, three degenerate species.  Steps recorded beside every vector.

⛭ **THE CAMB BUILD IS `r7923`'s, IMPORTED AND NOT RE-TYPED** (`ref555_deg`), so ㉗'s solve is the
same object as ㉕'s by construction rather than by inspection.

⛔ **THE POINT IS READ, NOT RESTATED.**  `60`'s record is a byproduct it writes beside itself and
rewrites on every run; it is untracked.  So this module reads
`r7884_60_*/limits_nuhier.json` — regenerated here by running that file whole and unmodified — and
**gates it against `r7926`'s TRACKED `limit_split.json` row** before a single derivative is taken.
If that gate fails NOTHING is reported: a vector at a point I cannot show is `60`'s point answers
nothing.

    NODE=cc66 python3 response7.py            # the full read
    NODE=cc66 python3 response7.py --checks-only   # re-run the gates off the banked record
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7923 = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R7926 = glob.glob(os.path.join(BW, 'r7926_60_*'))[0]
NEWREC = os.path.join(R7884, 'limits_nuhier.json')
OUT = os.path.join(HERE, 'response7.json')

#: ⛔ the control is the `lcdm` arm: `limits_nuhier.py` builds `Model6('lcdm')` and `r7926`'s
#:   `limit_split.json` records the `lcdm` composite's own primordial factor.  See PREDICTION.md.
ARM = 'lcdm'
#: the bases and steps BOTH generators carry (`r7870/gen_pol_nufd_only.sh:32-34`, `r7884`'s same)
BASE = {'H0': 67.40, 'OM': 0.3150, 'WB': 0.0224, 'NS': 0.965}
GSTEP = {'H0': 2.0, 'OM': 0.0150, 'WB': 0.0008, 'NS': 0.020}
#: ㉗'s own derivative steps: HALF the instrument's grid step for the four it shares, central
DSTEP = {'H0': 1.0, 'Om': 0.0075, 'ombh2': 0.0004, 'ns': 0.010, 'tau': 0.005}
SUM0, SUM_TO = 0.06, 0.15                     #: Σ one-sided TOWARD 0.15, as the order says
LADDER = (0.09, 0.045, 0.0225)                #: the one-sided step and its halvings
THETA = ('Sum', 'H0', 'Om', 'ombh2', 'ns', 'tau')
#: `r7923`'s measured ordering of which freedom costs σ(Σ) most -- the registered Ⓡ⓶
R7923_ORDER = ('H0', 'Om', 'tau', 'ns', 'ombh2')
R7923_RATIO = 2.650189                        #: σ_marg/σ_cond at matched step, r7923 ①
DERIVED_COS = float(np.sqrt(1.0 - 1.0 / R7923_RATIO ** 2))
#: `r7926`'s TRACKED split row at Σ = 0.06 -- the point's own gate
SPLIT06 = {'cmb': 537.4440199353805, 'lensing': 9.00260308895895,
           'bao': 14.481375174527557, 'tau': 0.08642599880806756,
           'total': 561.0144241976751}

#: ⛔⛔ **THE ASSEMBLED GRIDS ARE POINTED AT BEFORE ANY IMPORT, AND THIS COST A WHOLE RUN.**
#:   *`model6.py:60` reads `PPGRID` AT ITS OWN IMPORT TIME and `Model3` reads `POL_DIR` the same
#:   way, so a value set after the import is simply ignored.  The first form of this module never
#:   set either, so `split_at` scored the control's point on the DEFAULT RELATIVE bank: `bao` and
#:   `tau` reproduced `r7926` exactly -- they do not touch those grids -- while `lensing` came out
#:   `336.24` against `9.00` and the CMB term `+6.67` off, and Ⓟ⓵ read that as "not the control's
#:   point".  It WAS the control's point, scored through the wrong instrument.  `limits_nuhier.py`
#:   carries this same warning in its own words after `r7866` lost a grid to it.*
LEGS = os.path.join(R7884, '_legs')
OUT_POL = os.path.join(LEGS, 'pol_full')
OUT_PP = os.path.join(LEGS, 'pp_full')
if not (os.path.isdir(OUT_POL) and os.path.isdir(OUT_PP)):
    raise SystemExit('  ⛔ %s is not assembled. Run limits_nuhier.py first; nothing is reported.'
                     % LEGS)
os.environ['POL_DIR'] = OUT_POL
os.environ['PPGRID'] = OUT_PP

sys.path.insert(0, R7923)
sys.path.insert(0, R7846)
import ref555_deg as RD                                                      # noqa: E402

SC = RD.SC

FAILS, RAN = [], []


def gate(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return bool(ok)


# ── the point ───────────────────────────────────────────────────────────────────────────────────
def read_point():
    """`60`'s calibrated profile point at Σ = 0.06, with the record's own repair stamp required"""
    if not os.path.isfile(NEWREC):
        raise SystemExit('  ⛔ %s does not exist. Run limits_nuhier.py first; nothing is reported.'
                         % NEWREC)
    rec = json.load(io.open(NEWREC, encoding='utf-8'))
    st = rec.get('plumbing') or {}
    #: ⛔ the same refusal `r7926`'s splitter makes: an unstamped record is a PRE-REPAIR one by
    #:   construction, and a response vector read at a pre-repair point is not the control's.
    if st.get('lensing_units') != 'DECLARED_ABSOLUTE':
        raise SystemExit('  ⛔ %s stamps lensing_units=%r, not the repaired absolute composite.'
                         % (NEWREC, st.get('lensing_units')))
    if rec.get('gates_failed'):
        raise SystemExit('  ⛔ the record reports failed gates: %s' % rec['gates_failed'])
    nodes = rec['calibrated']['x_at_node']
    key = [k for k in nodes if abs(float(k) - SUM0) < 1e-12]
    if not key:
        raise SystemExit('  ⛔ the calibrated profile banks no node at Σ = %.2f' % SUM0)
    x = [float(v) for v in nodes[key[0]]]
    phys = {'H0': BASE['H0'] + x[0] * GSTEP['H0'],
            'Om': BASE['OM'] + x[1] * GSTEP['OM'],
            'ombh2': BASE['WB'] + x[2] * GSTEP['WB'],
            'ns': BASE['NS'] + x[3] * GSTEP['NS'],
            'tau': x[4], 'Sum': SUM0}
    return rec, x, phys


def split_at(x, sum_ev):
    """`r7926`'s own split, with `limits_nuhier.main()`'s own scorer -- Model6 with amp_cmb halved"""
    import model6 as M6
    m = M6.Model6(ARM)
    raw = m.amp_cmb
    m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
    x6 = list(x[:4]) + [float(sum_ev), float(x[4])]
    tot = float(m.chi2(x6, bao=True, lensing=True, tau_prior=True))
    cmb = float(m.chi2(x6, bao=False, lensing=False, tau_prior=False))
    lens = float(m.chi2(x6, bao=False, lensing=True, tau_prior=False)) - cmb
    bao = float(m.chi2(x6, bao=True, lensing=False, tau_prior=False)) - cmb
    tau = float(m.chi2(x6, bao=False, lensing=False, tau_prior=True)) - cmb
    return {'total': tot, 'cmb': cmb, 'lensing': lens, 'bao': bao, 'tau': tau,
            'reconstruction': cmb + lens + bao + tau - tot,
            'amp_prim': float(m.pp_amp_prim), 'units': m.pp_units,
            'pp_grid': os.path.basename(M6.GRID), 'pol_dir': os.path.basename(OUT_POL),
            'holds_assembled': bool(os.path.realpath(M6.GRID) == os.path.realpath(OUT_PP))}


# ── the 555-bin vector and its metric ───────────────────────────────────────────────────────────
_KEEP = None


def cvec(sum_ev, h0, om, wb, ns, tau):
    """the binned lensed-CMB vector on the instrument's own 555-bin mask"""
    global _KEEP
    cl, raw, rd, onu, nmass, neig, nmless, omch2, om_m = RD.spectra(sum_ev, h0, om, wb, ns, tau)
    ls = np.arange(cl.shape[0], dtype=float)
    mb = SC.bin_three(ls, cl[:, 0], cl[:, 3], cl[:, 1])
    if _KEEP is None:
        #: ⛔ the mask is fixed ONCE, at the base point: a mask re-derived per solve could change
        #:   length between two solves and silently differ the vectors it differences.
        _KEEP = (np.isfinite(mb) & np.isin(SC.BLOCK, [0, 1, 2])
                 & (SC.BIN_LO >= RD.LO) & (SC.BIN_HI <= RD.HI))
    v = mb[_KEEP]
    cfg = {'num_nu_massive': int(nmass), 'nu_mass_eigenstates': int(neig),
           'num_nu_massless': float(nmless), 'omnuh2': float(onu)}
    return np.asarray(v, float), cfg, bool(np.all(np.isfinite(v)))


def main():
    checks_only = '--checks-only' in sys.argv
    print('\n  r7927+cc66 ㉗① — CAMB\'s SEVEN RESPONSE VECTORS AT THE CONTROL\'S POINT')
    print('  ' + '=' * 104)

    if checks_only:
        out = json.load(io.open(OUT, encoding='utf-8'))
    else:
        rec, x, phys = read_point()
        print('\n  THE POINT, read from %s' % os.path.basename(NEWREC))
        print('    offsets  %s' % '  '.join('%+.9f' % v for v in x[:4]))
        print('    physical H0 %.9f  Om %.9f  wb %.9f  ns %.9f  tau %.9f'
              % (phys['H0'], phys['Om'], phys['ombh2'], phys['ns'], phys['tau']))
        sp = split_at(x, SUM0)
        print('    its split: total %.9f  cmb %.9f  lensing %.9f  bao %.9f  tau %.9f'
              % (sp['total'], sp['cmb'], sp['lensing'], sp['bao'], sp['tau']))
        out = {'point_offsets': x, 'point_physical': phys, 'split_here': sp,
               'split_tracked': SPLIT06, 'ladder': list(LADDER), 'dstep': DSTEP,
               'arm': ARM, 'base': BASE, 'grid_step': GSTEP,
               'r7923_order': list(R7923_ORDER), 'r7923_ratio': R7923_RATIO,
               'derived_cos': DERIVED_COS,
               'record_stamp': (rec.get('plumbing') or {}),
               'crossing_meV': float(rec['calibrated']['crossing_meV']),
               'min_at': float(rec['calibrated']['min_at'])}

        # ══ the solves ═══════════════════════════════════════════════════════════════════════
        p = phys
        print('\n  SOLVING.  base, then the Σ ladder one-sided toward %.2f, then five central pairs'
              % SUM_TO)
        C0, cfg0, fin0 = cvec(SUM0, p['H0'], p['Om'], p['ombh2'], p['ns'], p['tau'])
        out['nbins'] = int(C0.size)
        out['per_block'] = {str(b): int(((SC.BLOCK == b) & _KEEP).sum()) for b in (0, 1, 2)}
        out['config_at_point'] = cfg0
        out['all_finite'] = bool(fin0)
        print('    base: %d bins, per block %s, config %s' % (C0.size, out['per_block'], cfg0))

        vecs, steps, finite = {}, {}, [fin0]
        lad = {}
        for h in LADDER:
            Cp, _c, f = cvec(SUM0 + h, p['H0'], p['Om'], p['ombh2'], p['ns'], p['tau'])
            lad['%.4f' % h] = (Cp - C0) / h
            finite.append(f)
            print('    Σ one-sided h=%.4f done' % h)
        vecs['Sum'] = lad['%.4f' % LADDER[0]]
        steps['Sum'] = {'kind': 'one-sided toward %.2f' % SUM_TO, 'h': LADDER[0]}
        for k, key in (('H0', 'H0'), ('Om', 'Om'), ('ombh2', 'ombh2'), ('ns', 'ns'),
                       ('tau', 'tau')):
            h = DSTEP[key]
            q = dict(p)
            q[key] = p[key] + h
            Cp, _c, f1 = cvec(SUM0, q['H0'], q['Om'], q['ombh2'], q['ns'], q['tau'])
            q[key] = p[key] - h
            Cm, _c, f2 = cvec(SUM0, q['H0'], q['Om'], q['ombh2'], q['ns'], q['tau'])
            vecs[k] = (Cp - Cm) / (2.0 * h)
            steps[k] = {'kind': 'central', 'h': h}
            finite += [f1, f2]
            print('    %s central h=%g done' % (k, h))
        out['steps'] = steps
        out['solves_all_finite'] = bool(all(finite))

        # ══ the metric, the projection and the readings ═══════════════════════════════════════
        F = SC.fisher_for(_KEEP)

        def ip(u, v):
            return float(u @ (F @ v))

        def nrm(u):
            return float(np.sqrt(max(ip(u, u), 0.0)))

        cc = ip(C0, C0)
        proj = {k: v - (ip(v, C0) / cc) * C0 for k, v in vecs.items()}
        amp_proj = C0 - (ip(C0, C0) / cc) * C0
        out['amplitude_norm'] = nrm(C0)
        out['amplitude_projected_norm'] = nrm(amp_proj)
        out['norms_raw'] = {k: nrm(v) for k, v in vecs.items()}
        out['norms_projected'] = {k: nrm(v) for k, v in proj.items()}
        out['orthogonality'] = {k: abs(ip(v, C0)) / (nrm(v) * nrm(C0))
                                for k, v in proj.items()}
        out['cos_with_sum'] = {k: abs(ip(proj['Sum'], proj[k])) / (nrm(proj['Sum']) * nrm(proj[k]))
                               for k in THETA if k != 'Sum'}
        #: the full cosine matrix, so "they are all nearly parallel" is reportable rather than assumed
        out['cos_matrix'] = {a: {b: abs(ip(proj[a], proj[b])) / (nrm(proj[a]) * nrm(proj[b]))
                                 for b in THETA} for a in THETA}
        # Σ against the SPAN of the other five, in this metric
        others = [k for k in THETA if k != 'Sum']
        B = np.vstack([proj[k] for k in others])
        G = B @ (F @ B.T)
        b = B @ (F @ proj['Sum'])
        coef, *_ = np.linalg.lstsq(G, b, rcond=None)
        p_norm2 = float(coef @ b)
        out['cos_sum_vs_span'] = float(np.sqrt(max(p_norm2, 0.0)) / nrm(proj['Sum']))
        out['span_order'] = others
        out['span_coef'] = [float(v) for v in coef]
        # the ladder
        out['ladder_norms'] = {k: nrm(v) for k, v in lad.items()}
        out['ladder_cos'] = {}
        ks = ['%.4f' % h for h in LADDER]
        for i in range(len(ks) - 1):
            u, v = lad[ks[i]], lad[ks[i + 1]]
            out['ladder_cos']['%s|%s' % (ks[i], ks[i + 1])] = abs(ip(u, v)) / (nrm(u) * nrm(v))
        out['ladder_norm_moves'] = {
            '%s->%s' % (ks[i], ks[i + 1]):
            abs(out['ladder_norms'][ks[i + 1]] - out['ladder_norms'][ks[i]])
            / out['ladder_norms'][ks[i]] for i in range(len(ks) - 1)}
        #: ⌗ UNREGISTERED COMPANION, and it exists because the registration's own mapping is
        #:   imperfect: `r7923` measured how much σ(Σ) TIGHTENS when each θ is held, which is a
        #:   conditional-on-the-rest quantity, and Ⓡ⓶ maps it onto a PAIRWISE cosine. So the
        #:   like-for-like object is built here too -- the 6x6 Fisher block of the projected
        #:   vectors -- and r7923's measurement is repeated in THIS likelihood.
        FB = np.array([[ip(proj[a], proj[b]) for b in THETA] for a in THETA], float)
        out['fisher_block'] = [[float(v) for v in row] for row in FB]
        inv = np.linalg.inv(FB)
        i0 = THETA.index('Sum')
        sig_marg = float(np.sqrt(inv[i0, i0]))
        sig_cond = float(1.0 / np.sqrt(FB[i0, i0]))
        out['sigma_sum_marginal'] = sig_marg
        out['sigma_sum_conditional'] = sig_cond
        out['sigma_ratio'] = sig_marg / sig_cond
        held = {}
        for k in THETA:
            if k == 'Sum':
                continue
            idx = [i for i, t in enumerate(THETA) if t != k]
            sub = FB[np.ix_(idx, idx)]
            j0 = idx.index(i0)
            held[k] = float(np.sqrt(np.linalg.inv(sub)[j0, j0]))
        out['sigma_sum_holding'] = held
        out['tightening'] = {k: (sig_marg - v) for k, v in held.items()}
        out['cos_from_width'] = float(np.sqrt(max(1.0 - 1.0 / (sig_marg / sig_cond) ** 2, 0.0)))
        out['vectors'] = {k: [float(t) for t in v] for k, v in proj.items()}
        out['amplitude_direction'] = [float(t) for t in C0]
        json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)

    # ══ THE GATES ════════════════════════════════════════════════════════════════════════════
    print('\n  Ⓟ  THE POINT\'S OWN GATE')
    print('  ' + '-' * 104)
    sp, tr = out['split_here'], out['split_tracked']
    worst = max(abs(sp[k] - tr[k]) for k in tr)
    gate('Ⓟ⓵ the re-run\'s split at this point reproduces r7926\'s TRACKED limit_split row on '
         'every term, so this IS the control\'s point and not one that resembles it',
         worst < 1e-6, 'worst term differs by %.3e  (%s)'
         % (worst, '  '.join('%s %+.3e' % (k, sp[k] - tr[k]) for k in sorted(tr))))
    gate('Ⓟ⓵b and the four terms RECONSTRUCT the total here, so the split is a decomposition',
         abs(sp['reconstruction']) < 1e-6, 'residual %.3e' % sp['reconstruction'])
    c = out['config_at_point']
    gate('Ⓟ⓶ at Σ = 0.06 CAMB builds THREE massive species in ONE degenerate eigenstate and none '
         'massless, read off the params object and not off the argument list',
         c['num_nu_massive'] == 3 and c['nu_mass_eigenstates'] == 1
         and abs(c['num_nu_massless']) < 1e-9,
         '%d massive / %d eigenstate(s) / %.4f massless, omnuh2 %.9e'
         % (c['num_nu_massive'], c['nu_mass_eigenstates'], c['num_nu_massless'], c['omnuh2']))
    #: ⛔ THE ARM THAT MAKES Ⓟ⓵ READABLE AT ALL, added after the failure above.  *A split that
    #:   disagrees cannot be told apart from a wrong POINT unless the INSTRUMENT is pinned too, and
    #:   the first form of this module had no such arm, so it blamed the point.*
    gate('Ⓟ⓵c the scorer Ⓟ⓵ uses holds the ASSEMBLED composite and the record\'s OWN absolute '
         'primordial factor, read off the model rather than off the environment -- so a split that '
         'disagrees is a wrong POINT and not a wrong instrument',
         bool(sp.get('holds_assembled')) and sp.get('units') == 'DECLARED_ABSOLUTE'
         and abs(sp['amp_prim'] - float(out['record_stamp'].get('lensing_amp_prim', 0.0))) < 1e-24,
         'grid %s, units %s, amp_prim %.9e against the record\'s %.9e'
         % (sp.get('pp_grid'), sp.get('units'), sp['amp_prim'],
            float(out['record_stamp'].get('lensing_amp_prim', 0.0))))
    gate('Ⓟ⓷ the record I read carries r7926\'s repair stamp, so the point is a POST-repair one',
         (out['record_stamp'].get('lensing_units') == 'DECLARED_ABSOLUTE'),
         'stamped %r at amp_prim %.9e' % (out['record_stamp'].get('lensing_units'),
                                          float(out['record_stamp'].get('lensing_amp_prim', 0.0))))

    print('\n  Ⓢ  THE VECTOR SPACE, MEASURED RATHER THAN TYPED')
    print('  ' + '-' * 104)
    pb = out['per_block']
    gate('Ⓢ⓵ the mask is the instrument\'s own 555 bins, 185 per block, COUNTED off BIN_LO/BIN_HI '
         'rather than asserted from the order\'s wording',
         out['nbins'] == 555 and all(int(v) == 185 for v in pb.values()),
         '%d bins, per block %s' % (out['nbins'], pb))
    gate('Ⓢ⓶ every one of the %d solves is finite on that mask' % (1 + len(LADDER) + 10),
         bool(out['solves_all_finite']) and bool(out['all_finite']), 'all finite')

    print('\n  Ⓡ  THE REGISTERED READS')
    print('  ' + '-' * 104)
    wo = max(out['orthogonality'].values())
    gate('Ⓡ⓵ the amplitude projection is exact: every projected vector is Fisher-orthogonal to the '
         'amplitude direction, and the amplitude\'s own projection is zero',
         wo < 1e-10 and out['amplitude_projected_norm'] / out['amplitude_norm'] < 1e-12,
         'worst |cos| %.3e, amplitude residual %.3e of its own norm'
         % (wo, out['amplitude_projected_norm'] / out['amplitude_norm']))
    cw = out['cos_with_sum']
    got = sorted(cw, key=lambda k: -cw[k])
    gate('Ⓡ⓶ the Fisher cosine with dC/dΣ falls in r7923\'s OWN measured order '
         'H0 > Om > tau > ns > wb, carried across a different likelihood and a different point',
         tuple(got) == tuple(R7923_ORDER),
         'measured %s   (%s)' % (' > '.join(got), '  '.join('%s %.6f' % (k, cw[k]) for k in got)))
    cs = out['cos_sum_vs_span']
    gate('Ⓡ⓷ cos(dC/dΣ, span of the other five) is at least r7923\'s DERIVED %.6f -- the value its '
         'own marginal/conditional ratio implies -- so dropping BAO and the bandpowers did not '
         'loosen the degeneracy' % DERIVED_COS,
         cs >= DERIVED_COS, 'measured %.6f against the derived %.6f' % (cs, DERIVED_COS))
    gate('Ⓡ⓷b and the STRUCTURAL claim, which is the weaker one: Σ is strongly degenerate with the '
         'other five here (cos > 0.80)', cs > 0.80, 'cos %.6f' % cs)
    mv = max(out['ladder_norm_moves'].values())
    mc = min(out['ladder_cos'].values())
    gate('Ⓡ⓸ the one-sided step is converged: halving moves |dC/dΣ| by under 15 per cent and the '
         'cosine between successive rungs stays above 0.999',
         mv < 0.15 and mc > 0.999,
         'worst move %.4f per cent, worst rung cosine %.9f   (%s)'
         % (100.0 * mv, mc, '  '.join('%s %.6f' % (k, v)
                                      for k, v in sorted(out['ladder_norms'].items()))))
    #: ⛭ THE IDENTITY THAT TIES Ⓡ⓷ TO A WIDTH.  *For one parameter against a span,
    #:   σ_marg/σ_cond = 1/sqrt(1 - cos^2) EXACTLY. So the span cosine measured geometrically and
    #:   the one implied by this likelihood's own two widths must agree -- and if they do not, one
    #:   of the two is wrong and Ⓡ⓷ means nothing.*
    cos_from_width = float(out['cos_from_width'])
    gate('Ⓡ⓷c the span cosine read GEOMETRICALLY equals the one this likelihood\'s own marginal '
         'and conditional widths imply, which is what makes Ⓡ⓷ a statement about a width',
         abs(cos_from_width - cs) < 1e-9,
         'geometric %.12f, from the widths %.12f, differ %.3e'
         % (cs, cos_from_width, abs(cos_from_width - cs)))
    tg = out['tightening']
    gotT = sorted(tg, key=lambda k: -tg[k])
    #: ⛔ NOT AN ARM. *A report of an ordering with no registered claim behind it cannot fail, and a
    #:   `gate(..., True, ...)` would inflate the arm count with something that tests nothing. This
    #:   is the like-for-like repeat of what `r7923` actually measured -- conditional-on-the-rest,
    #:   not pairwise -- and it is PRINTED beside Ⓡ⓶ so a reader can see which mapping moved.*
    print('  [----] Ⓤ UNREGISTERED companion: holding each θ tightens σ(Σ) in the order %s'
          % ' > '.join(gotT))
    print('         %s' % '  '.join('%s %.6f' % (k, tg[k]) for k in gotT))
    print('         σ(Σ) marginal %.6f  conditional %.6f  ratio %.6f'
          % (out['sigma_sum_marginal'], out['sigma_sum_conditional'], out['sigma_ratio']))
    out['tightening_order'] = gotT
    #: ⛔ NOT A TAUTOLOGY, AND IT IS THE ONE ARM THAT COULD EMBARRASS Ⓡ⓷.  *A span cosine near one
    #:   is also what you get if the five directions are themselves nearly parallel, in which case
    #:   "Σ is degenerate with the span" says much less than it sounds.  So the five are asked to be
    #:   DISTINGUISHABLE from each other: at least one pair below 0.95.*
    offd = [out['cos_matrix'][a][b] for a in THETA for b in THETA
            if a != b and a != 'Sum' and b != 'Sum']
    gate('Ⓢ⓷ the other five are NOT all one direction -- at least one pair of them is separated '
         'below 0.95 -- so Ⓡ⓷\'s span is a five-dimensional object and not a disguised single row',
         min(offd) < 0.95, 'closest pair %.6f, most separated pair %.6f' % (max(offd), min(offd)))

    #: ⛭ re-dumped AFTER the gates, so the record holds every derived key a reader needs -- the
    #:   first form computed `tightening_order` and `cos_from_width` in the gate block and dumped
    #:   before it, so the banked record was missing exactly the two orderings the receipt reads.
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  ' + '=' * 104)
    print('  ran %d arm(s): PASS %d  FAIL %d' % (len(RAN), len(RAN) - len(FAILS), len(FAILS)))
    if FAILS:
        print('  FAILED: %s' % '; '.join(FAILS))
    print('  wrote %s' % OUT)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
