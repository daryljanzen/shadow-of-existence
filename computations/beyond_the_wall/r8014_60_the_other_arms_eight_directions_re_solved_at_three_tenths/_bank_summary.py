#!/usr/bin/env python3
"""r8014 (60) item 1 — summarise the cr arm's banked S030 points from the points' OWN records.

Reads nothing but the two bank directories this revision created and writes
bank_summary.json beside this file, so a receipt can pin the bank's recorded
configuration from a tracked file instead of re-walking the bank.

⛔ This reads NO limit, NO crossing and NO response: order r8013 (2) is "nothing else".
"""
import json, os, re, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(HERE, '..', 'bank')
POL = os.path.join(BANK, 'pol_grid_bvel1_nuhier_crdirs_S030_r8014')
PP = os.path.join(BANK, 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_crdirs_S030_r8014')

TAGS = ['H0m', 'H0p', 'OMm', 'OMp', 'WBm', 'WBp', 'NSm', 'NSp']

# r7884's own cr centre and steps, as the generator carries them.
CENTRE = {'H0': 68.570730, 'OM': 0.291246, 'WB': 0.021643, 'NS': 1.015066}
STEP = {'H0': 2.0, 'OM': 0.0150, 'WB': 0.0008, 'NS': 0.020}


def read_done(path):
    out = {}
    with open(os.path.join(path, 'done.txt')) as fh:
        for line in fh:
            m = re.match(r'\s*cr\s+(\w+)_S030\s+rc=(\d+)\s+wall=(\d+)s', line)
            if m:
                out[m.group(1)] = {'rc': int(m.group(2)), 'wall_s': int(m.group(3))}
    return out


def pol_points():
    out = {}
    for t in TAGS:
        f = os.path.join(POL, 'cr_%s_S030.npz' % t)
        if not os.path.exists(f):
            continue
        d = np.load(f, allow_pickle=True)
        cfg = json.loads(str(d['config']))
        out[t] = {
            'arm': str(d['arm']),
            'mnu': float(cfg['MNU']),
            'ARM': cfg['ARM'],
            'LEAFGEOM': bool(cfg['LEAFGEOM']),
            'LEAFSCALES': bool(cfg['LEAFSCALES']),
            'ZSTART': float(cfg['ZSTART']),
            'NUHIER': bool(cfg['NUHIER']),
            'NUFD': bool(cfg['NUFD']),
            'BVEL': bool(cfg['BVEL']),
            'NQ': int(cfg['NQ']),
            'LMAXNU': int(cfg['LMAXNU']),
            'QMAXNU': float(cfg['QMAXNU']),
            'LMAXL': float(cfg['LMAXL']),
            'instrument_blob': cfg['instrument_blob'],
            'ns_recorded': float(d['ns']),
            'r_s': float(d['r_s']),
            'D_M': float(d['D_M']),
            'l_A': float(d['l_A']),
            'n_modes': int(d['n_modes']),
            'n_bins': int(np.asarray(d['ls']).size),
        }
    return out


def pp_points():
    out = {}
    for t in TAGS:
        f = os.path.join(PP, 'cr_%s_S030.json' % t)
        if not os.path.exists(f):
            continue
        j = json.load(open(f))
        sw = j['switches']
        out[t] = {
            'arm': j['arm'],
            'tag': j['tag'],
            'mnu': float(j['mnu']),
            'etaref': float(j['etaref']),
            'instrument_blob': j['instrument_blob'],
            'switches': {k: sw[k] for k in sorted(sw)},
            'n_bins': len(j['ls']),
            'n_bandpowers': len(j['bandpowers']),
        }
    return out


def direction_from_switches(sw):
    """Which direction the lensing point's OWN switches say it is, in grid steps."""
    got = {}
    for key, name in (('CRH0', 'H0'), ('CROM', 'OM'), ('WBH2', 'WB'), ('NS', 'NS')):
        v = sw.get(key)
        if v is None:
            got[name] = None
            continue
        got[name] = round((float(v) - CENTRE[name]) / STEP[name], 6)
    return got


def main():
    pol, pp = pol_points(), pp_points()
    dpol = read_done(POL) if os.path.exists(os.path.join(POL, 'done.txt')) else {}
    dpp = read_done(PP) if os.path.exists(os.path.join(PP, 'done.txt')) else {}

    dirs = {t: direction_from_switches(pp[t]['switches']) for t in pp}

    summary = {
        'centre': CENTRE,
        'step': STEP,
        'pol': {'dir': os.path.basename(POL), 'points': pol, 'wall': dpol},
        'pp': {'dir': os.path.basename(PP), 'points': pp, 'wall': dpp,
               'direction_in_grid_steps': dirs},
        'counts': {'pol': len(pol), 'pp': len(pp)},
        'reads_a_limit': False,
    }
    out = os.path.join(HERE, 'bank_summary.json')
    with open(out, 'w') as fh:
        json.dump(summary, fh, indent=1, sort_keys=True)
    print('wrote', out)
    print('pol points:', len(pol), 'pp points:', len(pp))
    for t in TAGS:
        print(' %-4s pol wall=%-6s pp wall=%-6s dir=%s' % (
            t, dpol.get(t, {}).get('wall_s', '-'), dpp.get(t, {}).get('wall_s', '-'),
            dirs.get(t)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
