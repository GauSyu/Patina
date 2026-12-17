"""Regenerate the measured 257-point sRGB ramps. Use --check to verify only.
Requires numpy, scipy, scikit-image and colorspacious. Keep the endpoints in the files.
"""
import argparse
import csv
import io
import json
from itertools import product
from pathlib import Path

import numpy as np
from colorspacious import cspace_convert
from scipy.interpolate import CubicSpline
from skimage.color import deltaE_ciede2000 as de, lab2rgb, rgb2lab

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT/'colour/source/scales.json'
REPORT = ROOT/'figures/scales.csv'


def rgb(values):
    return np.array([list(bytes.fromhex(s.lstrip('#'))) for s in values]) / 255.


def quantize(path, stops, *, mirror=None):
    """Minimize path error and step jitter together, on the actual 8-bit lattice."""
    target = lab2rgb(path)*255
    radius = 1 if mirror is None else 2
    grid = np.rint(target).astype(int)[:, None] + np.array(
        list(product(range(-radius, radius+1), repeat=3)))
    grid = grid.clip(0, 255)
    for i, anchor in stops.items():
        grid[i] = np.rint(rgb([anchor])*255)
    lab = rgb2lab(grid/255.)
    cost = de(lab, path[:, None])**2
    goal = de(path[:-1], path[1:])[:, None, None]
    steps = de(lab[:-1, :, None], lab[1:, None])
    error = 2.2*(steps-goal)**2
    direction = np.sign(np.diff(path[:, 0]))
    dl = lab[1:, None, :, 0]-lab[:-1, :, None, 0]
    error[dl*direction[:, None, None] <= 0] = np.inf
    error += .8*(dl-np.diff(path[:, 0])[:, None, None])**2
    if mirror is not None:
        # Refine short arcs against the other half of the sampled wheel.
        # A one-level reversal can be needed to keep L* strictly monotone.
        cost[np.abs(lab[..., 0] - mirror[:, None]) > .41] = np.inf
        step76 = np.linalg.norm(lab[1:, None] - lab[:-1, :, None], axis=-1)
        goal76 = np.linalg.norm(np.diff(path, axis=0), axis=-1)
        error += .4*(step76 - goal76[:, None, None])**2
        change = grid[1:, None] - grid[:-1, :, None]
        trend = np.sign(np.diff(target, axis=0))
        backwards = (change * trend[:, None, None] < -1).any(axis=-1)
        error[backwards | (step76 > 1.5) | (steps <= .1) | (steps > 1.15)] = np.inf
    prev = []
    for i, transfer in enumerate(error):
        total = cost[i, :, None]+transfer
        prev.append(total.argmin(axis=0))
        cost[i+1] += total.min(axis=0)
    assert np.isfinite(cost[-1].min())
    k = cost[-1].argmin()
    result = []
    for i in range(len(path)-1, -1, -1):
        result.append('#'+bytes(grid[i, k].astype('uint8')).hex().upper())
        if i:
            k = prev[i-1][k]
    return result[::-1]


def diverging():
    # Both arms leave the neutral point towards their own hue. Use matched L*
    # and gently accelerate chroma on the longer copper arm near the centre.
    anchors = {0:'244C64', 128:'F1F1F1', 256:'773416'}
    left, middle, right = rgb2lab(rgb(anchors.values()))
    t = np.linspace(-1, 1, 257)
    u = np.abs(t)
    L = middle[0] - (middle[0]-(left[0]+right[0])/2) * (u+.035*np.sin(np.pi*u))
    c = np.where(t < 0, u*(1.25-.25*u), u*(.78+.22*u))
    ab = np.where((t < 0)[:, None], left[1:], right[1:])*c[:, None]
    return quantize(np.column_stack((L, ab)), anchors | {127:"EFF0F1", 129:"F1F0EF"})


def cyclic():
    """Closed CIELAB (D65) curve for one turn, starting at the teal seam."""
    # Sixteen equally spaced phase knots. The two halves share a mirrored L*
    # profile. The a* and b* coordinates compensate for the smaller L* range,
    # keeping opposite directions distinct under simulated vision changes.
    knots = np.array([
        (45.96, -8.74, -7.71),
        (47.69, -5.16, -20.18),
        (49.53, 7.13, -30.02),
        (53.28, 22.26, -36.92),
        (60.84, 26.65, -32.58),
        (65.77, 30.95, -21.38),
        (68.18, 28.47, -5.90),
        (70.18, 16.60, 2.93),
        (72.64, 8.26, 9.27),
        (70.18, 1.58, 15.58),
        (68.18, -6.28, 24.55),
        (65.77, -18.78, 35.20),
        (60.84, -28.64, 27.83),
        (53.28, -32.45, 19.84),
        (49.53, -30.29, 6.16),
        (47.69, -17.89, -1.75),
    ])
    knots = np.vstack([knots, knots[0]])
    path = CubicSpline(np.arange(17), knots, bc_type='periodic')(np.linspace(0, 16, 257))
    seam, opposite = [bytes(row).hex() for row in
                      np.rint(255*lab2rgb(path[[0, 128]])).astype('uint8')]
    table = quantize(path, {0: seam, 128: opposite, 256: seam})
    # Pin both ends of each repair. One extra sample past the teal knot
    # lets red step down by at most one level without a larger colour jump.
    mirror = rgb2lab(rgb(table))[::-1, 0]
    for start, end in ((32, 48), (224, 241)):
        arc = slice(start, end+1)
        anchors = {0: table[start], end-start: table[end]}
        table[arc] = quantize(path[arc], anchors, mirror=mirror[arc])
    return table


def measure(tables):
    buf = io.StringIO(newline='')
    out = csv.writer(buf, lineterminator='\n')
    out.writerow(('Scale','Vision','Min_DE00_16_intervals','Max_DE00_16_intervals',
                  'Luminance_reversals','Luminance_ties','Endpoint_DE00',
                  'Max_paired_Lstar_gap','Min_opposite_DE00','Min_step_DE00',
                  'Max_step_DE00','Mean_step_DE00','Min_missing_DE00',
                  'Min_night_missing_DE00','Lstar_span','Max_step_DE76',
                  'Min_abs_step_Lstar','Max_abs_step_Lstar'))
    palette = json.loads((ROOT/'colour/colours.json').read_text(encoding='utf8'))
    day = palette['colours'][palette['missing']]['hex']
    night = palette['colours'][palette['modes']['night']['missing']]['hex']
    for name, table in tables.items():
        base = rgb([*table, day, night])
        for view in ('normal','protan','deuter','tritan','gray'):
            if view == 'gray':
                lin = np.where(base <= .04045, base/12.92, ((base+.055)/1.055)**2.4)
                y = lin @ np.array([.2126, .7152, .0722])
                v = np.repeat(np.where(y <= .0031308, 12.92*y, 1.055*y**(1/2.4)-.055)[:, None], 3, axis=1)
            elif view == 'normal':
                v = base
            else:
                kind = dict(name='sRGB1+CVD', cvd_type={'protan':'protanomaly', 'deuter':'deuteranomaly', 'tritan':'tritanomaly'}[view],
                            severity=100)
                v = cspace_convert(base, kind, 'sRGB1').clip(0, 1)
            # Match the viewer's 8-bit display in each simulated view.
            lab = rgb2lab(np.rint(v*255)/255.)
            a, day_bad, night_bad = lab[:-2], lab[-2:-1], lab[-1:]
            d = de(a[1:], a[:-1])
            step76 = np.linalg.norm(np.diff(a, axis=0), axis=-1)
            coarse = de(a[16::16], a[:-1:16])
            dl = np.diff(a[:, 0])
            if name == 'sequential':
                dl = -dl
            else:
                dl[128:] *= -1
            gap = np.abs(a[:, 0]-a[::-1, 0]).max()
            if view == 'normal':
                assert de(a, day_bad).min() > 8 and de(a, night_bad).min() > 20
                assert d.min() > .1 and np.all(dl > 0)
                if name == 'diverging':
                    assert gap < .6 and d[127:129].max() < .9
                    assert a[127, 2] < 0 < a[129, 2]
                if name == 'cyclic':
                    assert table[0] == table[-1] and gap < .6 and d.max() < 1.2
                    assert np.ptp(a[:, 0]) < 27 and coarse.min() > 8 and coarse.max() < 10.2
                    assert step76.max() <= 1.5
                    assert np.all((dl[32:48] > .1) & (dl[32:48] < .35))
                    channels = np.rint(v[:len(table)]*255)
                    assert np.all(np.diff(channels[32:49, 2]) >= 0)
                    assert np.all(np.diff(channels[224:242, 0]) >= -1)
            # These limits track this palette, not a clinical threshold.
            if name == 'cyclic' and view != 'gray':
                assert de(a[:128], a[128:256]).min() > 16
                assert coarse.min() > 4 and coarse.max() < 16.2
            values = (coarse.min(), coarse.max(), (dl < 0).sum(), (dl == 0).sum(), de(a[0], a[-1]),
                      gap if name != 'sequential' else '',
                      de(a[:128], a[128:256]).min() if name == 'cyclic' else '',
                      d.min(), d.max(), d.mean(), de(a, day_bad).min(),
                      de(a, night_bad).min(), np.ptp(a[:, 0]), step76.max(),
                      np.abs(dl).min(), np.abs(dl).max())
            out.writerow([name, view, *(f'{v:.3f}' if isinstance(v, np.floating) else v for v in values)])
    return buf.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    opts = parser.parse_args()
    # The sequential ramp is a fixed, measured table, with no interpolation.
    tables = json.loads(DATA.read_text(encoding='utf8'))
    tables.update(diverging=diverging(), cyclic=cyclic())
    for path, value in [(DATA, json.dumps(tables, indent=2)+'\n'), (REPORT, measure(tables))]:
        if opts.check:
            if path.read_text(encoding='utf8') != value:
                raise SystemExit('Regenerate '+path.name+' with tools/ramps.py')
        else:
            path.write_bytes(value.encode())


if __name__ == '__main__':
    main()
