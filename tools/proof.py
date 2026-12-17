"""Build the local palette proof. Requires numpy, colorspacious and scikit-image."""
from itertools import combinations
import csv
import json
import argparse
import io

import numpy as np
from colorspacious import cspace_convert
from skimage.color import rgb2lab, deltaE_ciede2000

from colours import D, HEX, ROOT, SOURCE


def measure():
    names = [name for f in D['families'].values() for name in f['members']]
    rgb = np.array([list(bytes.fromhex(HEX[k][1:])) for k in names]) / 255.
    linear = np.where(rgb <= .04045, rgb / 12.92, ((rgb + .055) / 1.055)**2.4)
    y = linear @ np.array([.2126, .7152, .0722])
    gray = np.where(y <= .0031308, 12.92*y, 1.055*y**(1/2.4) - .055)
    views = [rgb]
    for kind in ('protanomaly', 'deuteranomaly', 'tritanomaly'):
        for severity in range(1, 101):
            params = {'name':'sRGB1+CVD', 'cvd_type':kind, 'severity':severity}
            views.append(np.clip(cspace_convert(rgb, params, 'sRGB1'), 0, 1))
    views.append(np.stack([gray]*3, axis=-1))
    lab = rgb2lab(np.stack(views), illuminant='D65', observer='2')
    delta = deltaE_ciede2000(lab[:,:,None], lab[:,None,:])
    std = [0, 100, 200, 300, 301]
    display = {}
    for i, name in enumerate(names):
        display[name] = dict(y=y[i], views=[
            '#' + bytes(np.rint(views[j][i]*255).astype('uint8')).hex().upper() for j in std])
    summary = io.StringIO(newline='')
    rows = csv.writer(summary)
    rows.writerow(['first','second','CR_sRGB','DE00_sRGB','DE00_gray','DE00_min_CVD','type','severity'])
    pairs = {}
    for i, j in combinations(range(len(names)), 2):
        a, b = names[i], names[j]
        d = delta[:,i,j]
        h = int(np.argmin(d[1:-1]))
        low, high = sorted([y[i],y[j]])
        ratio = (high+.05)/(low+.05)
        rows.writerow([a,b,round(ratio,6),round(d[0],5),round(d[-1],5),
                       round(d[h+1],5),'PDT'[h//100],h%100+1])
        pairs[a+'/'+b] = [round(d[t], 2) for t in std]
    data = dict(names=D['colours'], families=D['families'], modes=D['modes'],
                peers=D['peers'], display=display, pairs=pairs)
    page = (SOURCE/'proof.html.in').read_text(encoding='utf8').replace(
        '@@DATA@@', json.dumps(data, ensure_ascii=False, separators=(',',':')))
    return {'colour/palette.html':page.encode(), 'figures/deltaE00.csv':summary.getvalue().encode()}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    check = parser.parse_args().check
    for path, data in measure().items():
        if check:
            if (ROOT/path).read_bytes() != data:
                raise SystemExit(f'Regenerate {path} with python3 tools/proof.py')
        else:
            (ROOT/path).write_bytes(data)
    print(f'Verified {len(HEX)*(len(HEX)-1)//2} pairs across 302 views.')
