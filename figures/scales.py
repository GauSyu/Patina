"""Three continuous encodings on a light or dark canvas. Run next to patina.py."""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
import numpy as np

import patina as p


def make(directory, mode='day', *, stem='scales'):
    y, x = np.mgrid[-1:1:481j, -1:1:481j]
    u = np.exp(-3.7*((x+.35)**2 + (y-.21)**2))
    v = np.exp(-5.3*((x-.42)**2 + (y+.36)**2))
    r = np.hypot(x, y)
    phase = np.mod(np.arctan2(y, x)/(2*np.pi) + .21*r, 1)
    # A missing observation, an undefined region and an actual zero are distinct.
    gap = (x-.62)**2 + (y-.65)**2 < .14**2
    data = [
        ('sequential', np.ma.masked_where(gap, (u+.7*v)/(u+.7*v).max()), [0, .5, 1]),
        ('diverging', u-v, [-1, 0, 1]),
        ('cyclic', np.ma.masked_where((r>1) | (r<.08), phase), [0, .25, .5, .75, 1]),
    ]
    with p.style(mode=mode, body="STIXGeneral", math="stix"):
        fig, axes = plt.subplots(1, 3, figsize=(9.6,4.50), layout="constrained")
        fig.get_layout_engine().set(wspace=.13)
        legend = []
        for ax, (name, z, ticks) in zip(axes, data):
            norm = TwoSlopeNorm(vmin=-1, vcenter=0, vmax=1) if name=='diverging' else plt.Normalize(0, 1)
            img = ax.imshow(z, extent=(-1, 1, -1, 1), origin='lower', interpolation='nearest',
                            cmap=p.cmap(name), norm=norm)
            if name != 'diverging':
                regions = dict(undefined=r<.08, outside=r>1) if name == 'cyclic' else {}
                keys = p.mark_missing(img, **regions)
                legend.extend(keys)
            ax.set_title(name.capitalize(), fontsize=16, pad=11)
            ax.set_axis_off()
            if name=='cyclic':
                # Draw the levels parametrically so no contour crosses the wrap.
                s = np.linspace(.08, 1, 200)
                for turn in ticks[:-1]:
                    theta = 2*np.pi*(turn-.21*s)
                    ax.plot(s*np.cos(theta), s*np.sin(theta), lw=.85, marker='',
                            color=p.colors['ink'], ls='-' if turn==0 else '--')
                    edge = 2*np.pi*(turn-.21)
                    ax.text(1.12*np.cos(edge), 1.12*np.sin(edge), f'{turn*360:.0f}°',
                            ha='center', va='center', fontsize=10)
                ax.set(xlim=(-1.23,1.23), ylim=(-1.23,1.23))
            else:
                levels = [.25, .5, .75] if name=='sequential' else [-.5, 0, .5]
                paths = ax.contour(x, y, z, levels, colors=p.colors['ink'], linewidths=.8)
                for label in ax.clabel(paths, fontsize=10, fmt='%g', colors=p.roles()['ink']):
                    label.set_bbox(dict(facecolor=p.roles()['paper'], edgecolor='none', pad=.65))
            bar = fig.colorbar(img, ax=ax, orientation='horizontal', ticks=ticks,
                               fraction=.07, pad=.045, aspect=22)
            if name == 'cyclic':
                bar.set_ticks(ticks, labels=[f'{turn*360:.0f}°' for turn in ticks])
            bar.outline.set_visible(False)
            bar.ax.tick_params(labelsize=11, length=3)
        fig.legend(handles=legend, loc='outside lower center', ncols=2, fontsize=11)
        for ext in ['pdf','png','svg']:
            fig.savefig(directory/(stem+'.'+ext), dpi=180)
        plt.close(fig)


if __name__=='__main__':
    make(Path(__file__).resolve().parent)
