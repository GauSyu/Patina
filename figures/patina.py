"""Patina for Matplotlib. Importing the module never sets global styles."""
from contextlib import contextmanager
from contextvars import ContextVar
import json
from pathlib import Path

from cycler import cycler
import matplotlib as mpl

tokens = json.loads(Path(__file__).with_name('patina.json').read_text(encoding='utf8'))
colors = tokens['identity']
swatches = tokens['swatches']
peers = tuple(tokens['peers'])
markers = ('o', 's', 'D', '^', 'v', '+', 'x', 'h')
_surface = ContextVar('patina_surface', default='day')


def roles(mode=None):
    """Return the colours of the actual figure surface, independent of its page."""
    mode = _surface.get() if mode is None else mode
    if mode not in ('day', 'night'):
        raise ValueError('Choose day or night.')
    return tokens['identity' if mode == 'day' else 'night']


def _family(key):
    if isinstance(key, str) and 'family-' + key in colors:
        return key
    if isinstance(key, int) and 1 <= key <= len(markers):
        return peers[(key - 1) % len(peers)]
    raise ValueError('Choose a family name or a line position between 1 and 8.')


def color(key, step='foreground', *, mode=None):
    """Return a named surface colour. Slots 7 and 8 repeat colours 1 and 2.

    An integer selects a peer stroke. With a family name request step="peer"
    explicitly for that stroke. Otherwise a name selects its regular foreground.
    """
    if step == 'peer' or (isinstance(key, int) and step in ('foreground',500)):
        family = _family(key)
        palette = roles(mode)
        return palette.get('peer-' + family, palette['family-' + family])
    suffix = {'foreground':'', 'field':'-field', 'on-field':'-on-field',
              'on-solid':'-on-solid', 500:'', 100:'-field', 700:'-on-field'}
    if step not in suffix:
        raise ValueError('Choose foreground, peer, field, on-field or on-solid.')
    return roles(mode)['family-' + _family(key) + suffix[step]]


def _slot(key):
    family = _family(key)
    index = peers.index(family) if isinstance(key, str) else key - 1
    return index, family


def point(i, *, mode=None):
    """Keyword arguments for scatter. Set s separately if size encodes data.

    There are six families. Label repeated colours in slots seven and eight.
    """
    index, family = _slot(i)
    result = dict(marker=markers[index], linewidths=1.35)
    stroke = color(family, 'peer', mode=mode)
    if markers[index] in ('+', 'x'):
        return dict(result, color=stroke)
    return dict(result, facecolors=roles(mode)['paper'], edgecolors=stroke)


def region(i, *, mode=None, family_fill=False):
    """Use a common tint and the peer outline. Label each region directly.

    Set family_fill=True for a family field and use its on-field text colour.
    """
    family = _family(i)
    fill = color(family, 'field', mode=mode) if family_fill else roles(mode)['wash']
    return dict(facecolor=fill, edgecolor=color(family, 'peer', mode=mode))


def line(i, *, marks=True, focus=False, mode=None, linestyle=None):
    """Return a keyed line. Use marks=False to keep the path plain.

    In the full style a keyed stroke leaves the automatic colour cycle alone.
    Key every curve when reordering or mixing marked and plain paths.
    Use linestyle to encode a shared state.

    Slots 7 and 8 reuse colours 1 and 2 with new marks. Label these directly
    or split the panel. Focus preserves the series colour. For dense curves
    pass markevery to plot, e.g. ax.plot(x, y, markevery=.14, **p.line(1)).
    """
    index, family = _slot(i)
    result = dict(color=color(family, 'peer', mode=mode),
                  linestyle='-' if linestyle is None else linestyle,
                  marker=markers[index] if marks else 'None')
    if marks:
        result.update(markerfacecolor=roles(mode)['paper'],
                      markeredgewidth=1.65 if focus else 1.15)
    if focus:
        result.update(linewidth=2.7, zorder=3)
    return result


def cmap(name, *, reverse=False, bad=None):
    """Return a new scale. The current surface supplies the fallback bad colour.

    Supply bad= to override it. Use mark_missing for explicit patterns or
    domain masks, especially in grayscale.
    """
    if name not in tokens['scales']:
        raise ValueError('Choose sequential, diverging or cyclic.')
    table = tokens['scales'][name]
    if reverse:
        table = table[::-1]
    return mpl.colors.ListedColormap(table, name='patina-'+name).with_extremes(
        bad=roles()['missing'] if bad is None else bad)


def _hatch_mode(ax):
    """Choose a hatch pair for the surface visible behind an image."""
    if ax is None:
        return _surface.get()
    if ax.axison and ax.get_frame_on() and ax.patch.get_visible():
        face = ax.get_facecolor()
    else:
        # An image with the axes switched off sits on the figure itself.
        face = ax.figure.get_facecolor()
    if face[3] < 1:
        return _surface.get()
    for name in ('day', 'night'):
        if face == mpl.colors.to_rgba(roles(name)['paper']):
            return name

    def luminance(rgb):
        r, g, b = (c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
                   for c in rgb[:3])
        return .2126 * r + .7152 * g + .0722 * b

    ground = luminance(face) + .05

    def contrast(name):
        fill = luminance(mpl.colors.to_rgb(roles(name)['missing'])) + .05
        return max(fill, ground) / min(fill, ground)

    return max(('day', 'night'), key=contrast)


def mark_missing(image, *, undefined=None, outside=None, mode=None, labels=('Missing', 'Undefined')):
    """Hatch invalid pixels of a scalar imshow image and return handles for legend().

    A false entry in both masks puts an invalid sample in the missing group.
    Supply disjoint masks for cells already masked or nonfinite. A supplied
    exterior is transparent, even for an opaque bad colour. Only the given
    image receives the private copy of the colormap used for this operation.
    An explicit mode takes priority. Match Patina paper, pick the fill with
    greater contrast on other opaque grounds and use the active style on
    transparent ones. Pass mode if the final background will change.
    """
    import numpy as np
    from matplotlib.collections import PolyCollection
    from matplotlib.patches import Patch

    data = image.get_array()
    if data.ndim != 2 or len(labels) != 2:
        raise ValueError('Use a scalar image and two legend labels.')
    invalid = np.ma.getmaskarray(np.ma.masked_invalid(data))

    def group(value):
        a = np.zeros_like(invalid) if value is None else np.asarray(value, dtype=bool)
        if a.shape != data.shape or np.any(a & ~invalid):
            raise ValueError('Each mask must match the image and select only invalid cells.')
        return a

    undef, skip = group(undefined), group(outside)
    if np.any(undef & skip):
        raise ValueError('The outside and undefined regions must be disjoint.')
    if mode is None:
        mode = _hatch_mode(image.axes)
    palette = roles(mode)
    # Use the light hatch colour on both of the dark missing-data fills.
    hatch_ink = palette['ink'] if mode == 'night' else palette['paper']
    if skip.any():
        # All other invalid cells get an opaque overlay below. A transparent
        # exterior also works for figures placed on a nonuniform background.
        image.set_cmap(image.get_cmap().with_extremes(bad='none'))
    left, right, bottom, top = image.get_extent()
    if image.origin == 'upper':
        top, bottom = bottom, top
    x = np.linspace(left, right, data.shape[1]+1)
    y = np.linspace(bottom, top, data.shape[0]+1)
    handles = []
    for mask, hatch, label in zip((invalid & ~(undef | skip), undef), ('////', 'xx'), labels):
        if not mask.any():
            continue
        # Merge runs so a large contiguous mask needs only one strip per row.
        polygons = []
        for j in np.flatnonzero(mask.any(axis=1)):
            ends = np.flatnonzero(np.diff(np.r_[False, mask[j], False]))
            for a, b in ends.reshape(-1, 2):
                polygons.append([(x[a], y[j]), (x[b], y[j]), (x[b], y[j+1]), (x[a], y[j+1])])
        style = dict(facecolor=palette['missing'], edgecolor=hatch_ink, hatch=hatch)
        layer = PolyCollection(polygons, transform=image.get_transform(), linewidths=0,
                               zorder=image.get_zorder()+.1, **style)
        if image.get_clip_path() is not None:
            layer.set_clip_path(image.get_clip_path())
        image.axes.add_collection(layer, autolim=False)
        handles.append(Patch(label=label, **style))
    return handles


def _recolour_cycle(strokes):
    """Keep host state pairs, alpha and every non-colour cycle property."""
    props = mpl.rcParams['axes.prop_cycle'].by_key()
    old = props.get('color')
    if old is None:
        # A style-only cycle can be a series of states for one object.
        return cycler(**props, color=[strokes[0]] * len(next(iter(props.values()))))
    rgba = [mpl.colors.to_rgba(c) for c in old]
    if len(props) == 1 and len(set(rgba)) == len(old) and all(c[3] == 1 for c in rgba):
        return cycler(color=strokes)
    # If a colour occurs twice (e.g. a solid and dashed pair), keep that pair.
    mapped = {}
    for i, (r, g, b, a) in enumerate(rgba):
        if a == 0:
            continue
        c = mapped.setdefault((r, g, b), strokes[len(mapped) % len(strokes)])
        old[i] = c if a == 1 else mpl.colors.to_rgba(c, a)
    return cycler(**props)


@contextmanager
def style(*, palette=True, body=None, math=None, plate=True, mode='day'):
    """Set palette, type and layout independently, only within the context.

    With plate=False only the cycle colours change, unless body or math is
    explicitly requested. The host owns the background and all line styles.
    With the full style, plain plot calls cycle through six unmarked strokes.
    Explicit colours leave this cycle in place. Assign subsets and mixed
    paths by key. Use color(i) for a value alone.
    """
    current = roles(mode)
    cfg = {}
    if body is not None:
        cfg['font.family'] = body
    if math is not None:
        cfg['mathtext.fontset'] = math
    if palette:
        strokes = [color(k, 'peer', mode=mode) for k in peers]
        if not plate:
            cfg['axes.prop_cycle'] = _recolour_cycle(strokes)
    if palette and plate:
        cfg.update({
            'text.color':current['ink'], 'axes.labelcolor':current['ink'],
            'axes.edgecolor':current['line'], 'axes.titlecolor':current['primary'],
            'axes.prop_cycle':cycler(color=strokes), 'lines.linestyle':'-', 'lines.marker':'None',
            'lines.markerfacecolor':current['paper'], 'lines.markeredgewidth':1.15,
            'xtick.color':current['muted'], 'ytick.color':current['muted'],
            'axes.facecolor':current['paper'], 'figure.facecolor':current['paper'],
            'savefig.facecolor':current['paper'], 'savefig.transparent':False,
            'grid.color':current['guide']})
    if plate:
        cfg.update({'axes.spines.right':False, 'axes.spines.top':False,
                    'legend.frameon':False, 'lines.linewidth':1.7, 'lines.markersize':4.4,
                    'pdf.fonttype':42, 'svg.fonttype':'path'})
    token = _surface.set(mode)
    try:
        with mpl.rc_context(cfg):
            yield
    finally:
        _surface.reset(token)
