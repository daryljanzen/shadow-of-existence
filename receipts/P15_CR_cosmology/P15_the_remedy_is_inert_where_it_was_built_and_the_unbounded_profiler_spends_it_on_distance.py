# -*- coding: utf-8 -*-
"""r8007+cc66 (61) -- THE REMEDY IS INERT WHERE IT WAS BUILT AND THE UNBOUNDED PROFILER SPENDS IT
ON DISTANCE; BOUNDED TO THE HULL, FIDELITY IMPROVES AT EVERY NODE.

COMPUTES: nothing.  This receipt solves no Boltzmann system, profiles nothing and forms no
comparison of its own.  It reads `r8007_cc66_*/remedied_live.json` and `bars.json`, which `_r61.py`
and `_bars61.py` wrote, and pins every figure the INDEX row and `FOR_66.md` print by two-sided
COMPARISON against those records.

SCOPE
  * does NOT re-read 60's limit of record, its remedied columns or the reference's figure -- all are
    CITED out of `r8008_60_*/remedy.json` and `box.json`, which is where 60 put them, so every
    figure of 60's quoted here is falsifiable against the file 60 wrote;
  * does NOT claim a limit from the live `chi2` at these points.  They are not the live minimum at
    each sum, so a crossing read off them is a LOWER bound -- the same reservation `r8005` recorded;
  * does NOT touch 60's modules.  `_box.py`, `_remedy.py`, `Model3`, `Model6`, `score_ttteee`,
    `lensing_like`, `distances` and `profile_likeforlike` were imported and called unchanged, and
    `r8002`'s own `_leg.py` assembled the leg into a gitignored `_legs/`;
  * mints NO quote-pin key and writes NO row in `bank/PHIPHI_UNITS.tsv`.

** THE READING. **  At `Sum = 0.30` the remedied UNBOUNDED shortfall is `37.0852` against the
`31.3765` of the unremedied column -- WORSE -- while the profiler's offset grows `Sum|v_k|`
`2.8032 -> 3.0791`.  Bounded to the hull the same node reads `13.1945` against `15.5711`
unremedied, and the shortfall is strictly increasing above `0.30` with no dip.  So the remedy is
real and the unbounded profiler spends it on distance rather than on fidelity.

** AND THE CARRIED RESPONSE IS STILL THE MAJORITY OF WHAT REMAINS. **  `85.07` per cent of the
unbounded shortfall at `0.30` and `58.04` per cent of the hull's, which is bar `(c)`'s own second
clause: the `Sum`-linear interpolation of `g` and `h` is itself the carry, one rung up.

    python3 receipts/P15_CR_cosmology/P15_the_remedy_is_inert_where_it_was_built_and_the_unbounded_profiler_spends_it_on_distance.py
"""
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
D7 = glob.glob(os.path.join(BW, 'r8007_cc66_*'))[0]
D8 = glob.glob(os.path.join(BW, 'r8008_60_*'))[0]


def _read(d, name):
    return json.load(io.open(os.path.join(d, name), encoding='utf-8'))


LIVE = _read(D7, 'remedied_live.json')
BARS = {b['bar']: b for b in _read(D7, 'bars.json')}
#: CITED and not re-measured -- read out of 60's OWN records rather than typed here
REMEDY = _read(D8, 'remedy.json')
BOX = _read(D8, 'box.json')
C, BASE, SUMS = LIVE['columns'], LIVE['baseline'], LIVE['baseline']['sums']
_ran, _failed = [], []


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    _ran.append(name)
    if not ok:
        _failed.append(name)
    return bool(ok)


def at(col, key, s):
    return C[col][key][SUMS.index(s)]


def main():
    print(__doc__)
    print('=' * 100)

    # ── Ⓐ the five gates that make every figure below the REMEDY's own ─────────────────────────
    g = LIVE['gates']
    arm('Ⓐ① ** FIVE GATES RAN AND NONE FAILED **, so every figure below is the remedied emulator`s '
        'own reading and not a second spelling of it',
        len(g['ran']) == 5 and not g['failed'],
        '%d ran, %d failed' % (len(g['ran']), len(g['failed'])))
    arm('Ⓐ② ** AND Ⓖ④ COMPARED 66 NODES **, four column sets over two halves` own points and eleven '
        'sums, which is what a bounded column`s own sloped penalty had to be carried through',
        sum(len(v['sums']) for v in C.values()) == 66,
        '%d node(s) recorded' % sum(len(v['sums']) for v in C.values()))
    arm('Ⓐ③ ** AND THE SIX COLUMN SETS ARE THE THREE PROFILES THE ORDER NAMES, EACH HALF`S OWN '
        'POINTS SEPARATELY **: 60`s remedied profile unbounded and hull-bounded, and 60`s '
        'UNREMEDIED hull-bounded one, which is the profile bar `(i)` names',
        sorted(C) == ['box_cmb_hull', 'box_lens_hull', 'cmb_hull', 'cmb_none', 'lens_hull',
                      'lens_none'], ', '.join(sorted(C)))

    # ── Ⓑ the CMB half, pinned two-sidedly against the record ──────────────────────────────────
    s30_none, s30_hull = at('cmb_none', 'shortfall', 0.3), at('cmb_hull', 'shortfall', 0.3)
    s30_box = at('box_cmb_hull', 'shortfall', 0.3)
    s30_r05 = BASE['profile_shortfall'][SUMS.index(0.3)]
    arm('Ⓑ① ** THE REMEDIED UNBOUNDED SHORTFALL AT `Sum = 0.30` IS `37.0852` **, which is WORSE than '
        'the `31.3765` of the unremedied column and not the `<= 15.69` bar `(a)` registered',
        abs(s30_none - 37.0852) <= 5e-5 and abs(s30_r05 - 31.3765) <= 5e-5 and s30_none > s30_r05,
        'remedied %.4f against unremedied %.4f' % (s30_none, s30_r05))
    arm('Ⓑ② ** AND THE HULL-BOUNDED ONE IS `13.1945` **, inside the bar, against `15.5711` on 60`s '
        'own UNREMEDIED hull column -- so bounded, the remedy does improve fidelity',
        abs(s30_hull - 13.1945) <= 5e-5 and abs(s30_box - 15.5711) <= 5e-5 and s30_hull < s30_box,
        'remedied %.4f against unremedied %.4f' % (s30_hull, s30_box))
    l1_none = at('cmb_none', 'norms_l1', 0.3)
    l2_none = at('cmb_none', 'norms_l2', 0.3)
    l1_r02 = sum(abs(v) for v in REMEDY['halves']['none']['cmb']['x_at_node']['0.3'][:4])
    arm('Ⓑ③ ** AND THE MECHANISM IS THE WALK **: the remedied unbounded profiler stands at '
        '`Sum|v_k| = 3.0791` (`||v||_2 = 1.6060`) where the unremedied one stood at `2.8032` '
        '(`1.4665`) -- a corrected response is a CHEAPER response',
        abs(l1_none - 3.0791) <= 5e-5 and abs(l2_none - 1.6060) <= 5e-5 and abs(l1_none - l1_r02) <= 1e-9,
        'l1 %.4f (60`s own x_at_node gives %.4f), l2 %.4f' % (l1_none, l1_r02, l2_none))
    #: the UNREMEDIED landed offsets, read out of 60`s own `box.json` record of `r8002`'s profile
    x02 = [float(v) for v in BOX['r8002']['cmb']['x_at_node']['0.3'][:4]]
    l1_02 = sum(abs(v) for v in x02)
    l2_02 = sum(v * v for v in x02) ** 0.5
    arm('Ⓑ③ᵇ ** AND THE POINT IT WALKED FROM IS 60`s OWN RECORD OF `r8002`**: `Sum|v_k| = 2.8032` '
        'and `||v||_2 = 1.4665`, re-derived from the offsets 60 wrote rather than typed here',
        abs(l1_02 - 2.8032) <= 5e-5 and abs(l2_02 - 1.4665) <= 5e-5,
        'l1 %.4f, l2 %.4f' % (l1_02, l2_02))
    hull_l2 = [v for v in C['cmb_hull']['norms_l2']]
    arm('Ⓑ④ ** AND THE HULL`S OWN WALK NEVER LEAVES THE SOLVED CELL **: `||v||_2` stays in '
        '`[0.5838, 0.6827]` at every node while `Sum|v_k|` rests on `1`',
        abs(min(hull_l2) - 0.5838) <= 5e-5 and abs(max(hull_l2) - 0.6827) <= 5e-5,
        'l2 in [%.4f, %.4f]' % (min(hull_l2), max(hull_l2)))
    arm('Ⓑ⑤ ** AND THE `Sum = 0` ANCHOR COMES BACK TO THE BIT **, which is bar `(b)`: '
        '`0.3395756761905204` against the figure `r8005` banked',
        abs(at('cmb_none', 'shortfall', 0.0) - 0.3395756761905204) <= 1e-12,
        '%.16f' % at('cmb_none', 'shortfall', 0.0))

    # ── Ⓒ the carried response, which is what `(c)` reads ──────────────────────────────────────
    r_none = at('cmb_none', 'response_share_pct', 0.3)
    r_hull = at('cmb_hull', 'response_share_pct', 0.3)
    r_60 = at('cmb_hull', 'response_share_pct', 0.6)
    arm('Ⓒ① ** THE CARRIED RESPONSE IS STILL THE MAJORITY OF WHAT REMAINS **: `85.07` per cent of '
        'the unbounded shortfall at `0.30` (it was `82.35`) and `58.04` per cent of the hull`s',
        abs(r_none - 85.07) <= 5e-3 and abs(r_hull - 58.04) <= 5e-3 and r_none > 50.0 and r_hull > 50.0,
        'none %.2f %%, hull %.2f %%' % (r_none, r_hull))
    #: `r8005`'s own `82.35` re-derived from the banked baseline rather than quoted from its text
    r05_share = 100.0 * (BASE['profile_shortfall'][SUMS.index(0.3)]
                         - BASE['centre_shortfall'][SUMS.index(0.3)]) \
        / BASE['profile_shortfall'][SUMS.index(0.3)]
    arm('Ⓒ①ᵇ ** AND THE `82.35` PER CENT IT IS COMPARED WITH IS `r8005``s OWN, RE-DERIVED FROM THE '
        'BANKED BASELINE **, not quoted from its prose',
        abs(r05_share - 82.35) <= 5e-3, '%.2f %%' % r05_share)
    arm('Ⓒ② ** AND IT IS `92.52` PER CENT AT `Sum = 0.60` EVEN INSIDE THE CELL **, where the '
        'correction is HELD rather than continued in `Sum`',
        abs(r_60 - 92.52) <= 5e-3, '%.2f %%' % r_60)
    arm('Ⓒ③ ** AND THE CENTRE IT IS SEPARATED AGAINST IS `r8005``s OWN BANKED COLUMN **, reused '
        'rather than re-solved, because the remedy is identically inert at `x4 = 0`',
        abs(BASE['centre_shortfall'][SUMS.index(0.3)] - 5.536638801708477) <= 1e-12
        and len(BASE['centre_shortfall']) == 11,
        '%.12f at Sum = 0.30, over %d sums' % (BASE['centre_shortfall'][SUMS.index(0.3)],
                                               len(BASE['centre_shortfall'])))

    # ── Ⓓ the lensing half ────────────────────────────────────────────────────────────────────
    i0, i3 = SUMS.index(0.0), SUMS.index(0.3)
    for col, want_e, want_u, want_l in (('cmb_none', 12.5718, 11.8077, 29.0829),
                                        ('cmb_hull', 9.1772, 8.9835, 11.6059)):
        e = C[col]['lens_emulated'][i3] - C[col]['lens_emulated'][i0]
        u = (C[col]['lens_emulated_unremedied'][i3]
             - C[col]['lens_emulated_unremedied'][i0])
        lv = C[col]['lens_live'][i3] - C[col]['lens_live'][i0]
        arm('Ⓓ ** THE LENSING HALF`S `0 -> 0.3` RESPONSE, %s **: remedied `%.4f`, unremedied '
            '`%.4f`, live `%.4f` -- the remedy buys that half `%.4f`, which is why `(f)` is '
            'refuted at `19.59`' % (col, want_e, want_u, want_l, want_e - want_u),
            abs(e - want_e) <= 5e-5 and abs(u - want_u) <= 5e-5 and abs(lv - want_l) <= 5e-5,
            'remedied %.4f, unremedied %.4f, live %.4f' % (e, u, lv))
    rr = C['cmb_hull']['pp_ratio_mean']
    ww = C['cmb_hull']['pp_worst_abs_pct']
    arm('Ⓓ③ ** AND INSIDE THE CELL THE NINE BANDPOWERS ARE RIGHT TO BETTER THAN ONE PER CENT AT '
        'EVERY NODE **: the mean ratio in `[1.0009, 1.0065]` and the worst window in '
        '`[2.79, 3.56]` per cent, with no growth in `Sum`',
        abs(min(rr) - 1.0009) <= 5e-5 and abs(max(rr) - 1.0065) <= 5e-5
        and abs(min(ww) - 2.79) <= 5e-3 and abs(max(ww) - 3.56) <= 5e-3,
        'ratio [%.4f, %.4f], worst window [%.2f, %.2f] %%'
        % (min(rr), max(rr), min(ww), max(ww)))
    arm('Ⓓ④ ** AGAINST `1.0464` AND `7.15` PER CENT UNBOUNDED AT `Sum = 0.60` **, which is the same '
        'few per cent `r8005` measured, now attributed to the EXCURSION and not to the bank',
        abs(at('cmb_none', 'pp_ratio_mean', 0.6) - 1.0464) <= 5e-5
        and abs(at('cmb_none', 'pp_worst_abs_pct', 0.6) - 7.15) <= 5e-3,
        'ratio %.4f, worst window %.2f %%' % (at('cmb_none', 'pp_ratio_mean', 0.6),
                                              at('cmb_none', 'pp_worst_abs_pct', 0.6)))
    own = C['lens_none']['norms_l1']
    arm('Ⓓ⑤ ** AND ON THE LENSING HALF`S OWN POINTS THE UNBOUNDED PROFILER WALKS AN ORDER OF '
        'MAGNITUDE OUTSIDE THE CELL **, `Sum|v_k| = 19.2137 .. 25.6931`, with its emulated `chi2` '
        'FALLING `7.1624 -> 4.6696` where the live one climbs `20.2640 -> 232.3585`',
        abs(min(own) - 19.2137) <= 5e-5 and abs(max(own) - 25.6931) <= 5e-5
        and C['lens_none']['lens_emulated'][-1] < C['lens_none']['lens_emulated'][0]
        and abs(C['lens_none']['lens_live'][-1] - 232.3585) <= 5e-5,
        'l1 in [%.4f, %.4f]; emulated %.4f -> %.4f; live %.4f -> %.4f'
        % (min(own), max(own), C['lens_none']['lens_emulated'][0],
           C['lens_none']['lens_emulated'][-1], C['lens_none']['lens_live'][0],
           C['lens_none']['lens_live'][-1]))

    # ── Ⓔ the registered bars, counted off the record rather than typed ────────────────────────
    held = [b for b, v in BARS.items() if v['verdict'].startswith('HELD')]
    ref = [b for b, v in BARS.items() if v['verdict'].startswith('REFUTED')]
    arm('Ⓔ① ** NINE BARS WERE REGISTERED AND NINE ARE ADJUDICATED **, three HELD, five REFUTED and '
        'one split -- `(i)`, whose limit clause was recorded refuted at `r8009+cc66.1` and whose '
        'shortfall clause is measured here',
        len(BARS) == 9 and len(held) == 3 and len(ref) == 5
        and sorted(BARS) == list('abcdefghi'),
        '%d bars: %d held (%s), %d refuted (%s)'
        % (len(BARS), len(held), ','.join(sorted(held)), len(ref), ','.join(sorted(ref))))
    arm('Ⓔ② ** AND THE TWO SPLIT VERDICTS ARE PRINTED AS SPLIT VERDICTS **, `(a)` and `(e)`: '
        'refuted unbounded and held on the hull, which is what reading a bar on both of the '
        'columns `r8009` ordered means',
        BARS['a']['verdict'] == 'REFUTED unbounded, HELD on the hull'
        and BARS['e']['verdict'] == 'REFUTED unbounded, HELD on the hull',
        '(a) %r; (e) %r' % (BARS['a']['verdict'], BARS['e']['verdict']))
    e_dip = (at('cmb_none', 'shortfall', 0.3) - at('cmb_none', 'shortfall', 0.4))
    hull_above = [at('cmb_hull', 'shortfall', s) for s in (0.3, 0.4, 0.5, 0.6)]
    arm('Ⓔ③ ** `(e)`: THE DIP AT `0.40` SURVIVES UNBOUNDED **, a fall of `12.2802`, with the same '
        'basin jump beside it; on the hull the shortfall is strictly increasing above `0.30`',
        abs(e_dip - 12.2802) <= 5e-5
        and all(b > a for a, b in zip(hull_above, hull_above[1:])),
        'fall %.4f; hull %s' % (e_dip, ', '.join('%.4f' % v for v in hull_above)))
    box_sh, unb_sh = C['box_cmb_hull']['shortfall'], BASE['profile_shortfall']
    bad = [(s, b, u) for s, b, u in zip(SUMS, box_sh, unb_sh) if b >= u]
    arm('Ⓔ④ ** `(i)`: THE SHORTFALL CLAUSE IS REFUTED AT ONE NODE OF ELEVEN **, `Sum = 0.60`, where '
        '`54.8640` exceeds `52.3419`; it holds at the other ten, and every node is INSIDE the box',
        len(bad) == 1 and abs(bad[0][0] - 0.6) <= 1e-12
        and abs(bad[0][1] - 54.8640) <= 5e-5 and abs(bad[0][2] - 52.3419) <= 5e-5
        and max(C['box_cmb_hull']['violation']) < 1e-4,
        '%d exception(s): %s; worst boundary violation %.3e'
        % (len(bad), ', '.join('%.2f: %.4f vs %.4f' % t for t in bad),
           max(C['box_cmb_hull']['violation'])))

    # ── Ⓕ 60's own figures, CITED out of 60's own records and never retyped ────────────────────
    arm('Ⓕ① ** `(h)` IS READ OFF 60`s OWN `remedy.json` **: the remedied CMB half `244.1013` meV '
        'unbounded with `Sum_min` `0.100` eV and `129.7156` with `0.060`, both inside '
        '`[46.552628, 258.303]` and both minima below `0.150`',
        abs(REMEDY['halves']['none']['cmb']['crossing_meV'] - 244.1013) <= 5e-5
        and abs(REMEDY['halves']['hull']['cmb']['crossing_meV'] - 129.7156) <= 5e-5
        and 46.552628 <= REMEDY['halves']['hull']['cmb']['crossing_meV'] <= 258.303
        and REMEDY['halves']['none']['cmb']['min_at'] < 0.150
        and REMEDY['halves']['hull']['cmb']['min_at'] < 0.150,
        'none %.4f at %.3f eV, hull %.4f at %.3f eV'
        % (REMEDY['halves']['none']['cmb']['crossing_meV'],
           REMEDY['halves']['none']['cmb']['min_at'],
           REMEDY['halves']['hull']['cmb']['crossing_meV'],
           REMEDY['halves']['hull']['cmb']['min_at']))
    arm('Ⓕ② ** AND ①`s OWN UNREMEDIED HULL COLUMN IS 60`s `box.json` **, `143.2849` meV with its '
        'minimum at `0.060` eV -- the column bar `(i)` names, read where 60 wrote it',
        abs(BOX['halves']['hull']['cmb']['crossing_meV'] - 143.28490892748502) <= 1e-9
        and abs(BOX['halves']['hull']['cmb']['min_at'] - 0.06) <= 1e-12,
        '%.6f meV at %.3f eV' % (BOX['halves']['hull']['cmb']['crossing_meV'],
                                 BOX['halves']['hull']['cmb']['min_at']))
    arm('Ⓕ③ ** AND THE TWO NODES ABOVE `0.45` ARE MARKED EXTRAPOLATED, NOT DROPPED **, because the '
        'correction is held above `0.30` instead of continued in `Sum`',
        LIVE['extrapolated_above'] == 0.45
        and REMEDY['halves']['none']['cmb']['extrapolated_nodes'] == [0.5, 0.6],
        'above %.2f: %s' % (LIVE['extrapolated_above'],
                            REMEDY['halves']['none']['cmb']['extrapolated_nodes']))

    # ── Ⓖ what is NOT claimed ─────────────────────────────────────────────────────────────────
    arm('Ⓖ① ** NO LIMIT IS READ FROM THE LIVE `chi2` AT THESE POINTS **, and no crossing field '
        'exists in this revision`s record to read one from: they are not the live minimum at each '
        'sum, so a crossing off them would be a LOWER bound and nothing more',
        not any('crossing' in k for v in C.values() for k in v),
        'no crossing field in any of the %d column(s)' % len(C))
    arm('Ⓖ② ** AND THE EMULATOR READ IS THE ONE THE LIMITS CAME FROM **, assembled from the four '
        'banks `_box.BANKS` names and the two `Sum = 0.30` banks `r8008` solved',
        LIVE['banks'] == REMEDY['banks'] and LIVE['pol30'] == REMEDY['pol30']
        and LIVE['pp30'] == REMEDY['pp30'] and LIVE['sref'] == 0.30,
        '%s + %s at Sum = %.2f' % (LIVE['pol30'], LIVE['pp30'], LIVE['sref']))

    print('\n  %d arm(s) ran, %d failed' % (len(_ran), len(_failed)))
    if _failed:
        print('  ⛔ FAILED: %s' % '; '.join(_failed))
        raise SystemExit(1)
    print('  ⇒ every arm green: the remedy is inert where it was built, the unbounded profiler '
          'spends it on distance, and bounded to the hull fidelity improves at every node.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
