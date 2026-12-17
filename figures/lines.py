"""The same six functions as paths, point values and areas on the unit interval."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import patina as p


def make(destination, mode='day', *, stem='lines', formats=('pdf', 'png', 'svg')):
    powers = (1/3, .5, 1, 2, 3, 5)
    labels = (r'$x^{1/3}$', r'$x^{1/2}$', '$x$', '$x^2$', '$x^3$', '$x^5$')
    x = np.linspace(0, 1, 301)**2
    with p.style(body='STIXGeneral', math='stix', mode=mode):
        fig, (path, point, area) = plt.subplots(
            1, 3, figsize=(9.8, 3.85), layout='constrained',
            gridspec_kw={'width_ratios': [1.65, 1, 1]})
        fig.get_layout_engine().set(wspace=.10)
        for ax, title in zip((path, point, area),
                             ('$f(x)$', '$f(1/2)$', r'$\int_0^1 f(x)\,\mathrm{d}x$')):
            ax.set_title(title, fontsize=17, pad=12)
            ax.set(xticks=[0, .5, 1], xlim=(-.02, 1.02))
            ax.tick_params(labelsize=11)
        path.set(yticks=[0, .5, 1], ylim=(-.02, 1.04))
        for ax in point, area:
            ax.set(ylim=(.4, 6.6))
            ax.set_yticks(range(6, 0, -1), labels=labels, fontsize=13)
            ax.tick_params(axis='y', length=0, pad=7)
            ax.spines['left'].set_visible(False)
        for i, power in enumerate(powers, 1):
            # Keep the point count independent of the number of line samples.
            u = [.19, .315, .44, .56, .68, .795][i-1]
            sites = np.array([.085, .24, .405, .585, .76, .90])
            if i == 1:
                sites = sites[:-1]
            if i == 2:
                sites = np.array([.085, .20, .44, .62, .825])
            if i == 6:
                sites = np.array([.54, .685, .885])
            sites = sites[(abs(sites-u) > .072) & (sites**power > .035)]
            path.plot(x, x**power, **p.line(i), markevery=np.searchsorted(x, sites).tolist())
            path.text(u, u**power, labels[i-1], fontsize=13, va='center', ha='center',
                      bbox=dict(fc=p.roles()['paper'], ec='none', pad=1), zorder=4)
            row = 7-i
            value = .5**power
            mass = 1/(power+1)
            point.scatter([value], [row], s=45, **p.point(i))
            area.barh(row, mass, height=.50, linewidth=1.1, **p.region(i))
            for ax, v in ((point, value), (area, mass)):
                ax.text(v+.065, row, f'{v:.3f}', va='center', fontsize=10.5)
        for ext in formats:
            fig.savefig(destination/(stem+'.'+ext), dpi=220)
        plt.close(fig)


if __name__ == '__main__':
    directory = Path(__file__).resolve().parent
    make(directory)
    make(directory, 'night', stem='lines-night', formats=('pdf', 'png'))
