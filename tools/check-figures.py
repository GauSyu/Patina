"""Exercise the installed Matplotlib interface and the fixed data scales offline."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import TwoSlopeNorm, to_hex
from skimage.color import deltaE_ciede2000, rgb2lab

from ramps import measure, REPORT
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'figures'))
import patina as p
import lines, scales


def independent_palette(mode):
    """A colour request must not connect observations or erase host states."""
    host = {'lines.linestyle': 'None', 'lines.marker': 'o',
            'lines.markeredgewidth': 2.4, 'lines.markersize': 8.,
            'axes.facecolor': '#EDE8DA', 'figure.facecolor': '#FAFAFA',
            'savefig.transparent': True, 'axes.prop_cycle': mpl.cycler(color=['k', 'b'])}
    with mpl.rc_context(host):
        before = mpl.rcParams.copy()
        with p.style(plate=False, mode=mode):
            assert all(mpl.rcParams[k] == v for k, v in before.items()
                       if k != 'axes.prop_cycle'), 'Changed a host setting'
            fig, ax = plt.subplots()
            items = [ax.plot([0,1,3], [1,4,2])[0] for _ in p.peers]
            assert [a.get_color() for a in items] == [p.color(i) for i in range(1,7)]
            assert all(a.get_marker() == 'o' and a.get_linestyle() == 'None'
                       and a.get_markeredgewidth() == 2.4 for a in items)
            assert to_hex(ax.get_facecolor()).upper() == host['axes.facecolor']
            fig.canvas.draw()
            plt.close(fig)
        assert mpl.rcParams['axes.prop_cycle'] == before['axes.prop_cycle']

    # Preserve a repeated two-state encoding, independent of the number of peers.
    cycle = mpl.cycler(color=['k','k','r','r'],linestyle=['-','--']*2,
                       marker=['o','o','s','s'],linewidth=[2.,1.]*2)
    with mpl.rc_context({'axes.prop_cycle': cycle}):
        with p.style(plate=False, mode=mode):
            fig, ax = plt.subplots()
            group = [ax.plot([i, i+1])[0] for i in range(4)]
            assert [a.get_color() for a in group] == [p.color(1)]*2 + [p.color(2)]*2
            assert [a.get_linestyle() for a in group] == ['-','--']*2
            assert [a.get_marker() for a in group] == ['o','o','s','s']
            assert [a.get_linewidth() for a in group] == [2.,1.]*2
            plt.close(fig)
        assert mpl.rcParams['axes.prop_cycle'] == cycle
    for styles in (mpl.cycler(linestyle=[':', '--']),
                   mpl.cycler(color=['#12345680', '#12345640', 'none'])):
        with mpl.rc_context({'axes.prop_cycle': styles}), p.style(plate=False, mode=mode):
            new = mpl.rcParams['axes.prop_cycle'].by_key()
            if 'linestyle' in new:
                assert new['linestyle'] == [':', '--']
            else:
                rgba = mpl.colors.to_rgba_array(new['color'])
                assert np.allclose(rgba[:,3], [128/255, 64/255, 0])
                assert to_hex(rgba[0]) == to_hex(rgba[1]) == p.color(1).lower()


def peer_order(mode):
    """Keyed paths must be independent of automatic colours and marker size."""
    with p.style(mode=mode):
        assert set(mpl.rcParams['axes.prop_cycle'].keys) == {'color'}
        fig, ax = plt.subplots()
        for order in ((True, False, True, False, False, True),
                      (False, True, False, True, False, False)):
            ax.clear()
            for i, marked in enumerate(order, 1):
                artist, = ax.plot([0, 1], [i, i+1], **p.line(i, marks=marked))
                assert artist.get_color() == p.color(i)
                assert artist.get_marker() == (p.markers[i-1] if marked else 'None')
        for kw in ({}, {'markersize': 6}, {'ms': 8}):
            ax.clear()
            for i in range(1, 7):
                key = 7 - i
                keyed, = ax.plot([1, 0], **p.line(key), **kw)
                plain, = ax.plot([1, 1], **p.line(key, marks=False))
                auto, = ax.plot([0, 1], **kw)
                assert keyed.get_color() == plain.get_color() == p.color(key)
                assert keyed.get_markersize() == kw.get('ms', kw.get('markersize', 4.4))
                assert auto.get_color() == p.color(i)
                assert auto.get_marker() == plain.get_marker() == 'None'
        for key, i in [('teal', 5), ('violet', 3)]:
            for marks in (True, False):
                artist, = ax.plot([0,1], [1,i], **p.line(key, marks=marks, linestyle='--'))
                assert artist.get_color() == p.color(i) == p.color(key, 'peer')
                assert artist.get_marker() == (p.markers[i-1] if marks else 'None')
                assert artist.get_linestyle() == '--'
        # Other users of the axis cycle must still accept the property list.
        ax.fill([0, 1, 0], [1, 1, 2])
        ax.scatter([0, 1], [2, 3])
        fig.canvas.draw()
        plt.close(fig)


def marker_and_fill(mode):
    """Render all families, matching point and fill colours to the same key."""
    with p.style(mode=mode):
        fig, ax = plt.subplots()
        for i in range(1, 9):
            point = ax.scatter([i], [1], s=43, **p.point(i))
            bar = ax.barh(i, .8, **p.region(i))[0]
            assert point.get_sizes()[0] == 43
            peer = p.color(i)
            assert to_hex(bar.get_edgecolor()).upper() == peer
            assert to_hex(point.get_edgecolors()[0]).upper() == peer
            assert to_hex(bar.get_facecolor()).upper() == p.roles()['wash']
            alternate = p.region(i, family_fill=True)
            assert alternate == dict(facecolor=p.color(i, 'field'), edgecolor=peer)
            if i <= 6:
                assert p.point(i) == p.point(p.peers[i-1])
                assert p.region(i) == p.region(p.peers[i-1])
        fig.canvas.draw()
        plt.close(fig)


def sample_strokes(mode, dpi):
    """Equal lengths on paper. Integrated colour difference is a diagnostic."""
    with p.style(mode=mode):
        fig = plt.figure(figsize=(4, 1.5), dpi=dpi)
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set(xlim=(0, 1), ylim=(0, 6))
        ax.set_axis_off()
        for i in range(6):
            ax.plot([.035, .25, .5, .75, .965], [5.5-i]*5,
                    markevery=[1, 2, 3], **p.line(i+1))
        fig.canvas.draw()
        lab = rgb2lab(np.asarray(fig.canvas.buffer_rgba())[:, :, :3])
        delta = deltaE_ciede2000(lab, lab[:1, :1])
        weights = delta.reshape(6, -1).mean(axis=1)
        plt.close(fig)
        # Regression guard for these six strips, not a perception threshold.
        assert min(weights) > 0 and max(weights)/min(weights) < 1.5, weights
        return max(weights)/min(weights)


def exterior(mode):
    """Changing one image must leave the shared colormap and valid data alone."""
    with p.style(mode=mode):
        for bad in (None, 'none', p.swatches['teal']):
            fig = plt.figure(figsize=(4, 1), dpi=100)
            ax = fig.add_axes([0, 0, 1, 1])
            ax.set_axis_off()
            shared = p.cmap('sequential', bad=bad)
            original = shared.get_bad().copy()
            z = np.ma.array([[0., 0., 0., 0.]], mask=[[0, 1, 1, 1]])
            image = ax.imshow(z, interpolation='nearest', cmap=shared, vmin=0, vmax=1)
            labels = p.mark_missing(image, undefined=[[0, 0, 1, 0]], outside=[[0, 0, 0, 1]])
            assert np.array_equal(original, shared.get_bad())
            assert image.get_cmap().get_bad()[3] == 0
            assert image.get_cmap()(0.) == shared(0.)
            assert [h.get_hatch() for h in labels] == ['////', 'xx']
            fig.canvas.draw()
            pixels = np.asarray(fig.canvas.buffer_rgba())
            assert to_hex(pixels[50, 350, :3]/255).upper() == p.roles()['paper']
            assert to_hex(pixels[50, 50, :3]/255).upper() == p.tokens['scales']['sequential'][0]
            for pos in (100, 200):
                assert len(np.unique(pixels[:, pos+5:pos+95, 0])) > 1
            assert not np.array_equal(pixels[:, 105:195], pixels[:, 205:295])
            # A transparent canvas exposes any hidden opaque patch at the edge.
            fig.patch.set_alpha(0)
            fig.canvas.draw()
            assert np.asarray(fig.canvas.buffer_rgba())[50, 350, 3] == 0
            plt.close(fig)


def check(mode):
    with p.style(mode=mode):
        r = p.roles()
        fig, ax = plt.subplots()
        x = np.linspace(0, 1, 512)
        series = [ax.plot(x, np.sin(6*x) + i)[0] for i in range(8)]
        for i, artist in enumerate(series):
            family = p.peers[i % len(p.peers)]
            line = p.line(i+1)
            assert artist.get_color() == line['color'] == p.color(i+1) == r['peer-'+family]
            assert artist.get_marker() == 'None'
            assert line['marker'] == p.markers[i]
            assert artist.get_linestyle() == line['linestyle'] == '-'
            assert artist.get_markevery() is None
            assert p.line(i+1, linestyle='--') == dict(line, linestyle='--')
            assert artist.get_markerfacecolor() == line['markerfacecolor']
            assert artist.get_markeredgewidth() == line['markeredgewidth']
            if i < 6:
                assert line == p.line(family)
                assert p.line(family, focus=True)['color'] == line['color']
        assert len({a.get_color() for a in series[:6]}) == 6
        marked = [ax.plot([0,1], [i,i], **p.line(i))[0] for i in range(1,9)]
        assert len({a.get_marker() for a in marked}) == 8
        for i in (0,1):
            assert marked[i].get_color() == marked[i+6].get_color()
            assert marked[i].get_marker() != marked[i+6].get_marker()
        assert len({a.get_linewidth() for a in series}) == 1
        # Densely sampled paths can thin their markers explicitly. An ordinary
        # marker-only plot must retain every observation, even for close points.
        points, = ax.plot([0, .01, .02, 1], [0, .01, .02, 1], 'o')
        assert points.get_marker() == 'o' and points.get_linestyle() == 'None'
        assert points.get_markevery() is None and len(points.get_xdata()) == 4
        subset = [ax.plot([0, 1], [i, i], markevery=.14, **p.line(family))[0]
                  for i, family in enumerate(('teal', 'violet'))]
        for artist, index in zip(subset, (4, 2)):
            assert artist.get_color() == series[index].get_color()
            assert artist.get_marker() == marked[index].get_marker()
            assert artist.get_markevery() == .14
        for i in range(1, 4):
            group = [ax.plot([0,1,2], **p.line(i, linestyle=style), markevery=2)[0]
                     for style in ('-', '--')]
            assert [a.get_linestyle() for a in group] == ['-', '--']
            assert all(a.get_markevery() == 2 and a.get_color() == p.color(i)
                       and a.get_marker() == p.markers[i-1] for a in group)
        fig.canvas.draw()
        assert to_hex(ax.get_facecolor()).upper() == r['paper']
        plt.close(fig)
        for name, table in p.tokens['scales'].items():
            cm = p.cmap(name)
            assert cm.N == 257
            assert [to_hex(c).upper() for c in cm(np.arange(cm.N))] == table
            assert to_hex(cm(np.nan)).upper() == r['missing']
            assert to_hex(p.cmap(name, reverse=True)(0.)).upper() == table[-1]
            assert p.cmap(name, bad='none')(np.nan)[3] == 0
            assert to_hex(cm(np.nan)).upper() == r['missing']
            if name == 'diverging':
                norm = TwoSlopeNorm(vcenter=0, vmin=-3, vmax=7)
                assert to_hex(cm(norm(0))).upper() == table[128]
                pts = rgb2lab(cm(np.array([127,128,129]))[:, :3])
                assert deltaE_ciede2000(pts[0],pts[-1]) > 1
        for origin in ('upper','lower'):
            fig, ax = plt.subplots()
            a = np.array([[0., np.nan, np.nan],[np.inf, .5, np.nan]])
            im = ax.imshow(a, cmap=p.cmap('sequential', bad='none'), origin=origin,
                           extent=(6, 0, -1, 3), interpolation='nearest')
            unknown = np.zeros(a.shape, dtype=bool)
            unknown[1,0] = True
            outside = np.zeros_like(unknown)
            outside[1,2] = True
            handles = p.mark_missing(im, undefined=unknown, outside=outside)
            assert [h.get_label() for h in handles] == ['Missing','Undefined']
            assert handles[0].get_hatch() != handles[1].get_hatch()
            assert len(ax.collections)==2
            strips = ax.collections[0].get_paths()
            assert len(strips)==1
            assert set(strips[0].vertices[:,0]) == {0,4}
            assert set(strips[0].vertices[:,1]) == ({1,3} if origin=='upper' else {-1,1})
            assert not im.get_array().mask[0,0]
            for invalid in [dict(undefined=~unknown), dict(outside=unknown,undefined=unknown),
                            dict(undefined=[True])]:
                try:
                    p.mark_missing(im, **invalid)
                except ValueError:
                    continue
                raise AssertionError(invalid)
            fig.canvas.draw()
            plt.close(fig)


def deferred_hatching(mode):
    """Artwork must survive a context change, including both legend entries."""
    r = p.roles(mode)
    stripe = r['ink'] if mode == 'night' else r['paper']
    for explicit in (False, True):
        with p.style(mode=mode):
            fig, ax = plt.subplots()
            img = ax.imshow([[0., np.nan, np.nan]], cmap=p.cmap('cyclic'))
        if explicit:
            ax.set_facecolor('#AAAAAA')
        with p.style(mode='day' if mode == 'night' else 'night'):
            keys = p.mark_missing(img, undefined=[[0,0,1]], mode=mode if explicit else None)
            fig.canvas.draw()
            assert len(keys) == 2
            for layer in ax.collections:
                assert to_hex(layer.get_facecolors()[0]).upper() == r['missing']
                assert to_hex(layer.get_edgecolors()[0]).upper() == stripe
            for item in keys:
                assert to_hex(item.get_facecolor()).upper() == r['missing']
                assert to_hex(item.get_edgecolor()).upper() == stripe
        plt.close(fig)
    with p.style(mode=mode):
        fig, ax = plt.subplots()
        img = ax.imshow([[0., np.nan]], cmap=p.cmap('sequential'))
        original = img.get_cmap()
        try:
            p.mark_missing(img, mode='invalid', outside=[[0, 1]])
        except ValueError:
            assert img.get_cmap() is original and not ax.collections
        else:
            raise AssertionError('Invalid surface changed the image.')
        # The final ground under a translucent surface is unknown.
        other = 'day' if mode == 'night' else 'night'
        ax.set_facecolor(mpl.colors.to_rgba(p.roles(other)['paper'], .5))
        key, = p.mark_missing(img)
        assert to_hex(key.get_facecolor()).upper() == r['missing']
        ax.set_facecolor(r['paper'])
        # An explicit mode overrides even a recognised axes background.
        key, = p.mark_missing(img, mode=other)
        assert to_hex(key.get_facecolor()).upper() == p.roles(other)['missing']
        plt.close(fig)


def custom_hatching(mode):
    """Check actual layers and keys on custom grounds in either context."""
    with p.style(mode=mode):
        for face, expected in [('#111111', 'night'), ('#181818', 'night'),
                               ('#696969', 'day'), ('#FFFFFF', 'day'),
                               ('none', mode)]:
            fig, ax = plt.subplots()
            ax.set_facecolor(face)
            img = ax.imshow([[np.nan, np.nan, 0]], cmap=p.cmap('sequential'))
            keys = p.mark_missing(img, undefined=[[0, 1, 0]])
            fig.canvas.draw()
            r = p.roles(expected)
            stripe = r['paper' if expected == 'day' else 'ink']
            assert len(keys) == len(ax.collections) == 2
            for h, layer in zip(keys, ax.collections):
                assert to_hex(h.get_facecolor()) == to_hex(layer.get_facecolors()[0]) == r['missing'].lower()
                assert to_hex(h.get_edgecolor()) == to_hex(layer.get_edgecolors()[0]) == stripe.lower()
            plt.close(fig)
        fig, ax = plt.subplots(facecolor='#111111')
        ax.set_facecolor('white')
        ax.set_axis_off()
        img = ax.imshow([[np.nan, 0.]])
        key, = p.mark_missing(img)
        assert to_hex(key.get_facecolor()).upper() == p.roles('night')['missing']
        plt.close(fig)


if __name__ == '__main__':
    cycle = mpl.rcParams['axes.prop_cycle']
    for mode in ('day','night'):
        check(mode)
        independent_palette(mode)
        peer_order(mode)
        marker_and_fill(mode)
        exterior(mode)
        deferred_hatching(mode)
        custom_hatching(mode)
        for dpi in (96, 192):
            print(mode, dpi, 'dpi, six-stroke spread', round(sample_strokes(mode, dpi), 3))
        assert p.roles()==p.colors and mpl.rcParams['axes.prop_cycle']==cycle
    with p.style(mode='night', palette=False, plate=False):
        assert mpl.rcParams['axes.prop_cycle']==cycle
        with p.style():
            assert p.roles()==p.colors
        assert p.roles()==p.tokens['night']
    assert measure(p.tokens['scales']) == REPORT.read_text(encoding='utf8')
    with TemporaryDirectory() as out:
        for mode in ('day','night'):
            lines.make(Path(out), mode, stem=mode, formats=('png',))
        scales.make(Path(out))
    print('Both plot cycles, labels, 257 samples per scale, masked regions and exports verified.')
