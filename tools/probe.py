"""Test the independent layers and report PDF faces for isolated font commands."""
import argparse
import csv
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
TEX = ROOT / 'tex'
LAYERS = ('color', 'typography', 'math', 'identity')
COMMANDS = ('mathnormal', 'boldsymbol', 'mathrm', 'operatorname', 'mathit', 'mathbf',
            'mathsf', 'mathtt', 'mathcal', 'mathbfcal', 'mathscr', 'mathbfscr',
            'mathbb', 'mathbfbb', 'mathfrak')
PRESETS = ('read', 'article', 'book', 'handout', 'paper', 'talk', 'figure', 'plot')


def compile_sample(engine, source, work, name):
    prefix = Path(work) / name
    prefix.with_suffix('.tex').write_text(source, encoding='utf8')
    proc = subprocess.run([engine, '-halt-on-error', '-interaction=nonstopmode',
                           '-output-directory='+work, prefix.with_suffix('.tex')],
                          cwd=TEX, capture_output=True)
    log = prefix.with_suffix('.log').read_text(errors='replace')
    warnings = [line for line in log.splitlines() if line.startswith('!') or
                'Missing character:' in line or 'LaTeX Font Warning:' in line]
    if proc.returncode or warnings:
        raise ValueError(name+'\n'+('\n'.join(warnings) or log[-900:]))
    return prefix.with_suffix('.pdf')


def fonts(pdf, page=None):
    pages = [] if page is None else ['-f', str(page), '-l', str(page)]
    table = subprocess.check_output(['pdffonts', *pages, pdf], text=True)
    faces = set()
    for line in table.splitlines()[2:]:
        values = line.split()
        if values[-5] != 'yes':
            raise ValueError('Unembedded font in '+str(pdf)+': '+line)
        faces.add(values[0].split('+')[-1])
    return sorted(faces)


def layers(job):
    engine, mask = job
    name = engine+'-'+mask
    selected = [p for flag, p in zip(mask, LAYERS) if flag == '1']
    source = r'\documentclass[12pt]{article}'+'\n'
    if selected:
        source += r'\usepackage['+','.join(selected)+r']{patina}'+'\n'
    source += r'''\begin{document}
Body text. $x_k+a_n+\mathrm A+\mathit B+\sum_j a_j=\sin(t)$.
\end{document}
'''
    if 'identity' in selected:
        source = source.replace(r'\end{document}', r'\par\PatinaPaperweight\end{document}')
    with TemporaryDirectory() as work:
        faces = fonts(compile_sample(engine, source, work, name))
        assert any(f.startswith('TeXGyreTermesX-Regular') for f in faces) == ('typography' in selected), name
        assert ('NewTXMI' in faces) == ('math' in selected), name
        return name, faces


def preset(scene):
    engine = 'pdflatex' if scene == 'paper' else 'xelatex'
    preamble = (ROOT / 'examples/tex' / (scene+'.tex')).read_text(encoding='utf8').split(r'\begin{document}')[0]
    preamble = preamble.split(r'\input{paper-body.tex}')[0]
    # Keep running heads and folios out of the one-glyph font measurements.
    preamble = preamble.replace('[reading,navigation,paperweight]', '[reading]')
    if scene in ('figure', 'plot'):
        preamble = r'\PassOptionsToClass{crop=false}{standalone}'+'\n'+preamble
    pieces = [preamble, r'\pagestyle{empty}\begin{document}']
    for command in COMMANDS:
        sample = '$\\'+command+'{APXZ}$'
        pieces.append((r'\begin{frame}[plain]'+sample+r'\end{frame}') if scene == 'talk'
                      else r'\thispagestyle{empty}'+sample+r'\clearpage')
    pieces.append(r'\end{document}')
    with TemporaryDirectory() as work:
        pdf = compile_sample(engine, '\n'.join(pieces), work, scene)
        rows = []
        for page, command in enumerate(COMMANDS, 1):
            actual = fonts(pdf, page)
            if len(actual) != 1:
                raise ValueError(f'{scene} {command} needs inspection: {actual}')
            rows.append((scene, engine, '\\'+command, 'APXZ', actual[0]))
        return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv', action='store_true', help='Print just the measured CSV to stdout.')
    args = parser.parse_args()
    jobs = [(engine, ''.join(bits)) for engine in ('pdflatex', 'xelatex')
            for bits in product('01', repeat=len(LAYERS))]
    with ThreadPoolExecutor(max_workers=3) as pool:
        results = dict(pool.map(layers, jobs))
        for name, faces in results.items():
            engine, mask = name.rsplit('-', 1)
            # Neither colours nor the closing mark may alter a font selection.
            assert faces == results[engine+'-0'+mask[1:3]+'0'], name
        rows = [row for group in pool.map(preset, PRESETS) for row in group]
    if not args.csv:
        print(f'Checked {len(results)} layer combinations and {len(rows)} isolated font samples.')
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(('Starter', 'Engine', 'Command', 'Sample', 'EmbeddedFont'))
    writer.writerows(rows)


if __name__ == '__main__':
    main()
