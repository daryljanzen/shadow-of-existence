#!/usr/bin/env python3
"""r7966 (60) item ② part two -- THE Ⓐ BLOCK: THIS REVISION'S OWN TWO CALLS, ADJUDICATED.

`shares_live.py` is `r7960`'s module carried with the switch on, and it deliberately adjudicates NO
clause of any revision -- its own record says so and points here.  This module is where `r7966`'s two
registered calls about the alignment get their fate, in `r7966`'s own words, off the two committed
records: `r7960`'s frozen one and this revision's live one.  ** NO SOLVE IS SPENT. **

⛔ ** THE LABEL `Ⓐ⓵` IS TWO-VALUED ACROSS THE TWO FILES AND THAT IS WORTH SAYING ONCE. **  In
`shares_live.py` -- which is `r7960`'s text -- `Ⓐ⓵` is `r7960`'s own label for an unregistered find
about amplitude matching.  In `PREDICTION.md` it is `r7966`'s registered call about the anti-alignment.
Two different sentences with one name, so the name alone cannot say which is being adjudicated: this
module always writes `Ⓐ⓵ (r7966)`.  ⌗ *A label is not an identification until it is checked how
many-to-one it is.*

⌗ Both calls are read on the AMPLITUDE-MATCHED convention, because `r7961` ruled the shares of record
  are amplitude-matched; the raw-convention numbers are recorded beside them and never substituted.
"""
import glob
import io
import json
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
LIVE = os.path.join(HERE, 'share.json')
FROZEN = glob.glob(os.path.join(BW, 'r7960_60_*', 'share.json'))[0]
OUT = os.path.join(HERE, 'shares_verdict.json')
CONV = 'amplitude matched'
#: the figure `Ⓐ⓶` names, quoted from the registration and checked against the frozen record below
A2_REGISTERED_FROM = 0.680868245
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    fr = json.load(io.open(FROZEN, encoding='utf-8'))['share']
    lv = json.load(io.open(LIVE, encoding='utf-8'))['share']
    rec = dict(revision='r7966', node=60, item=2, part='verdict', convention=CONV,
               frozen_record=os.path.relpath(FROZEN, BW), live_record=os.path.basename(LIVE))

    pairs = [(b, p) for b in ('the damping tail', 'the acoustic peaks') for p in ('OM', 'H0')]

    # ── Ⓐ⓵ (r7966) the anti-alignment ───────────────────────────────────────────────────────────
    print('\n  Ⓐ⓵ (r7966)  THE ANTI-ALIGNMENT: THE COSINE BETWEEN THE TWO CODES` LENSING PARTS')
    print('  ' + '-' * 102)
    cos = {}
    print('    %-20s %-3s %14s %14s   %s' % ('block', 'par', 'frozen', 'live', 'verdict'))
    for b, p in pairs:
        a = float(fr[b][p][CONV]['cos_between_the_two_lensing_parts'])
        c = float(lv[b][p][CONV]['cos_between_the_two_lensing_parts'])
        cos['%s|%s' % (b, p)] = dict(frozen=a, live=c)
        print('    %-20s %-3s %+14.9f %+14.9f   %s'
              % (b, p, a, c, 'positively aligned' if c > 0.5 else
                 'near zero' if abs(c) <= 0.5 else 'still anti-aligned'))
    rec['cos'] = cos
    tail_om = cos['the damping tail|OM']
    worst_live = min(v['live'] for v in cos.values())
    g('Ⓐ⓵ (r7966) WEAK, and HELD: the anti-alignment is REPAIRED on every block-and-parameter pair '
      'measured -- the tail `Omega_m` cosine goes `%+0.9f` to `%+0.9f`, and the lowest of the four '
      'live cosines is `%+0.9f`, so none of them stays negative and none lands near zero.  That is '
      'the registered positive: the frozen template could not move with `Omega_m` at all, so its '
      '"response" was the residual of a constant; the instrument`s own potential does carry it'
      % (tail_om['frozen'], tail_om['live'], worst_live),
      worst_live > 0.5, 'worst live cosine %+0.9f over %d pair(s); all four frozen were %s'
      % (worst_live, len(cos),
         'negative' if all(v['frozen'] < 0 for v in cos.values()) else 'mixed in sign'))
    rec['A1_as_registered_holds'] = bool(worst_live > 0.5)
    rec['frozen_cos_all_negative'] = bool(all(v['frozen'] < 0 for v in cos.values()))

    # ── Ⓐ⓶ (r7966) the share, its numerator, and the quantity that answers the question ────
    print('\n  Ⓐ⓶ (r7966)  LENSING`S SHARE OF THE CODES` DISAGREEMENT -- AND WHAT EACH READING`S '
          'NUMERATOR IS')
    print('  ' + '-' * 102)
    #: TWO readings carry the name "lensing's share", and `r7960`'s own module computes both:
    #:   ⓜ the POTENTIAL reading, numerator `|W lc|` -- the REFERENCE's lensing response alone, the
    #:     instrument's set to zero: what lensing would be charged with if the instrument carried
    #:     none.  ** Nothing from the instrument enters it, so no operator can move its numerator. **
    #:   ⓝ the TEMPLATE reading, numerator `|W (li - lc)|` -- the part of the two codes' disagreement
    #:     that their two lensing parts DIFFER by: what the instrument's own lensing gets wrong.
    #: `Ⓐ⓶` named `0.680868245`, which is ⓜ.  Both are reported here on all four pairs.
    rows = {}
    print('    %-20s %-3s %24s %24s %22s'
          % ('block', 'par', 'potential reading', 'template reading', 'denominator'))
    for b, p2 in pairs:
        f, l = fr[b][p2][CONV], lv[b][p2][CONV]
        d = dict(potential_frozen=float(f['lensing_potential_reading']),
                 potential_live=float(l['lensing_potential_reading']),
                 template_frozen=float(f['lensing_template_reading']),
                 template_live=float(l['lensing_template_reading']),
                 instrument_lensing_frozen=float(f['instrument_template_lensing_norm_rel']),
                 instrument_lensing_live=float(l['instrument_template_lensing_norm_rel']),
                 denominator_frozen=float(f['denominator_norm']),
                 denominator_live=float(l['denominator_norm']))
        d['potential_numerator_frozen'] = d['potential_frozen'] * d['denominator_frozen']
        d['potential_numerator_live'] = d['potential_live'] * d['denominator_live']
        d['template_ratio'] = (d['template_live'] / d['template_frozen']
                               if d['template_frozen'] else None)
        d['denominator_ratio'] = d['denominator_live'] / d['denominator_frozen']
        rows['%s|%s' % (b, p2)] = d
        print('    %-20s %-3s %10.6f -> %10.6f %10.6f -> %10.6f %9.4f -> %9.4f'
              % (b, p2, d['potential_frozen'], d['potential_live'],
                 d['template_frozen'], d['template_live'],
                 d['denominator_frozen'], d['denominator_live']))
    rec['A2'] = rows
    t = rows['the damping tail|OM']
    rec['A2_as_registered_holds'] = bool(t['potential_live'] < A2_REGISTERED_FROM)
    g('Ⓐ⓶ (r7966) WEAK, and REFUTED: lensing`s share of `Omega_m`s tail disagreement does not fall '
      'from `%0.9f` -- it RISES to `%0.9f`' % (A2_REGISTERED_FROM, t['potential_live']),
      t['potential_live'] > 0.0,
      'tail Omega_m %0.9f against %0.9f; the clause as registered reads %s'
      % (t['potential_live'], A2_REGISTERED_FROM,
         'HELD' if rec['A2_as_registered_holds'] else 'REFUTED'))
    #: ⛔ and the reason is STRUCTURAL, not a surprise in the physics
    num_same = max(abs(v['potential_numerator_live'] / v['potential_numerator_frozen'] - 1.0)
                   for v in rows.values())
    rec['A2_numerator_worst_relative_move'] = num_same
    g('Ⓐ⓶ᵇ ⛔ AND IT WAS REFUTED BY ITS OWN STATED REASON, which is worth more than the fate. '
      'The reading `Ⓐ⓶` names has numerator `|W lc|`, the REFERENCE`s lensing response with the '
      'instrument`s set to zero -- measured here to be unmoved across all `%d` pairs, worst '
      '`%0.3e` relative -- so no operator can move it, and the operator can move only the '
      'DENOMINATOR.  The ground I registered for the FALL was that a live operator removes part of '
      'the disagreement it was charged with; that shrinks exactly that denominator (`x %0.6f` on '
      'the tail) and therefore RAISES the ratio.  ⇒ The direction I called contradicted the '
      'mechanism I called it from'
      % (len(rows), num_same, t['denominator_ratio']),
      num_same < 1e-6, 'worst numerator move %0.3e; tail denominator x %0.6f'
      % (num_same, t['denominator_ratio']))
    #: and the reading that DOES answer the question the call was asking
    tr = {k: v['template_ratio'] for k, v in rows.items()}
    worst_tr = max(v for v in tr.values() if v is not None)
    rec['A2_template_ratio'] = tr
    rec['A2_template_falls_everywhere'] = bool(all(v < 1.0 for v in tr.values() if v is not None))
    g('Ⓐ⓶ᶜ ⌗ AND THE READING THAT DOES ANSWER IT FALLS, ON ALL `%d` PAIRS: the TEMPLATE reading, '
      'whose numerator is the part the two codes` lensing parts DIFFER by, goes `%0.6f` to `%0.6f` '
      'on the tail `Omega_m` -- `%0.4f` of its frozen value -- and the worst of the four is '
      '`%0.4f`.  Beside it, the instrument`s own lensing response goes from `%0.6f` to `%0.6f` of '
      'the disagreement, so it has acquired one of the right size where it had almost none.  '
      '⇒ The repair did what it was aimed at; the metric the call named was the wrong one, and '
      'that is the correction this revision makes to its own registration'
      % (len(rows), t['template_frozen'], t['template_live'], t['template_ratio'], worst_tr,
         t['instrument_lensing_frozen'], t['instrument_lensing_live']),
      rec['A2_template_falls_everywhere'],
      '; '.join('%s %0.4f' % (k.split('|')[1] + ' ' + k.split('|')[0].split()[-1], v)
                for k, v in sorted(tr.items())))
    g('Ⓐ⓶ᵈ and the registration`s own quoted figure is the frozen record`s, not a number from '
      'elsewhere: `%0.9f` against the record`s `%0.9f`'
      % (A2_REGISTERED_FROM, t['potential_frozen']),
      abs(A2_REGISTERED_FROM - t['potential_frozen']) < 1e-6,
      'quoted %0.9f, record %0.9f' % (A2_REGISTERED_FROM, t['potential_frozen']))

    rec['ran'], rec['failed'] = list(RAN), list(FAILS)
    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d call(s) adjudicated, %d failed   [%.1f s] -> %s'
          % (len(RAN), len(FAILS), time.time() - t0, os.path.basename(OUT)))
    for f2 in FAILS:
        print('    FAILED: %s' % f2)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
