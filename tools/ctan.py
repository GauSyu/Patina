"""Build and exercise the Patina archive offline. Never submits or installs globally."""
import argparse
from datetime import datetime, timezone
import hashlib
import io
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import zipfile

import exports

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'ctan'
OUT = ROOT / 'build/ctan'
STYLE = 'patina.sty'
ART = 'patina-paperweight.pdf'
MANUALS = ('patina-doc', 'patina-doc-zh')
EXAMPLE = 'patina-example'
SOURCES = {
    'README.md': DOC / 'README.md',
    STYLE: ROOT / 'tex' / STYLE,
    ART: ROOT / 'tex/paperweight.pdf',
    'patina-paperweight.svg': ROOT / 'web/paperweight.svg',
    'LICENSE-MIT.txt': ROOT / 'LICENSES/MIT.txt',
    'LICENSE-CC-BY-4.0.txt': ROOT / 'LICENSES/CC-BY-4.0.txt',
    **{name+'.tex': DOC / (name+'.tex') for name in (*MANUALS, EXAMPLE)},
}
PDFS = [name+'.pdf' for name in MANUALS]


def require(ok, reason):
    if not ok:
        raise SystemExit(reason)


def release():
    style = SOURCES[STYLE].read_bytes()
    require(style == exports.tex(), 'Rebuild the standalone style with tools/exports.py.')
    match = re.search(rb'\\ProvidesPackage\{patina\}\[([\d/]+) v([\d.]+) ', style)
    require(match, 'Expected date and version in the package declaration.')
    date = datetime.strptime(match[1].decode(), '%Y/%m/%d').replace(tzinfo=timezone.utc)
    version = match[2].decode()
    readme = SOURCES['README.md'].read_text(encoding='utf8')
    require(f'{version} ({date.date()})' in readme, 'README version mismatch.')
    manual = SOURCES['patina-doc.tex'].read_text(encoding='utf8')
    require(r'\newcommand{\release}{'+version+'}' in manual, 'Manual version mismatch.')
    names = re.findall(r'\\swatch\{([^}]+)\}', manual)
    require(sorted(names) == sorted(exports.colours.HEX), 'Manual swatches differ from the palette.')
    return date, version


def archive(files, date):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, 'w') as z:
        for name, data in sorted(files.items()):
            item = zipfile.ZipInfo('patina/'+name, date.timetuple()[:6])
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            z.writestr(item, data, compress_type=zipfile.ZIP_DEFLATED)
    return stream.getvalue()


def unpack(data):
    expected = {'patina/'+k for k in (*SOURCES, *PDFS)}
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        require(len(z.namelist()) == len(expected) and set(z.namelist()) == expected,
                'Unexpected archive contents.')
        require(z.testzip() is None, 'Archive CRC failure.')
        files = {}
        for item in z.infolist():
            name = Path(item.filename).name
            require(item.external_attr >> 16 == 0o100644, 'Incorrect file mode for '+name)
            content = z.read(item)
            if name in SOURCES:
                require(content == SOURCES[name].read_bytes(), 'Stale file in archive: '+name)
            if name.endswith('.pdf'):
                require(content.startswith(b'%PDF-'), 'Invalid PDF: '+name)
            else:
                content.decode('utf8')
                require(b'\r' not in content, 'Expected LF line endings in '+name)
            require(not any(b in content for b in
                            (b'/Users/', b'/home/', b'/private/tmp/', b'file:///',
                             b'-private/', b'github_pat_')),
                    'Private data in '+name)
            files[name] = content
    return files


def run(args, cwd, env):
    result = subprocess.run(args, cwd=cwd, env=env, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True, errors='replace', timeout=150)
    require(result.returncode == 0, ' '.join(args)+'\n'+result.stdout[-2000:])
    return result.stdout


def compile_tex(name, engine, folder, env, passes=2):
    for _ in range(passes):
        run([engine, '-no-shell-escape', '-recorder', '-halt-on-error',
             '-interaction=nonstopmode', name+'.tex'], folder, env)
    log = (folder / (name+'.log')).read_text(errors='replace')
    for issue in ('Overfull', 'Missing character:', 'LaTeX Font Warning:',
                  'Package patina Warning:', 'Rerun to get', 'Rerun LaTeX',
                  'There were undefined references', 'has changed.'):
        require(issue not in log, f'{engine} {name}: {issue} in final pass')
    pdf = (folder / (name+'.pdf')).read_bytes()
    require(pdf.startswith(b'%PDF-'), f'No PDF for {engine} {name}')
    print(f'  {engine} {name} ({passes} passes)')
    return pdf


def verify_install(files, tmp, env):
    """Exercise the shipped bytes with the repository outside the search path."""
    home = tmp / 'texmf'
    tex = home / 'tex/latex/patina'
    doc = home / 'doc/latex/patina'
    for directory in (doc, tex):
        directory.mkdir(parents=True)
    for name, data in files.items():
        ((tex if name in (STYLE, ART) else doc) / name).write_bytes(data)
    for name in (STYLE, ART):
        path = run(['kpsewhich', name], tmp, env).strip()
        require(Path(path).resolve() == tex/name, 'Unexpected TeX path for '+name)
    listing = run(['texdoc', '--list', '--machine', 'patina'], tmp, env)
    for name in PDFS:
        require(str(doc/name) in listing, 'texdoc could not locate '+name)
    print('  kpsewhich found both runtime files. texdoc found both manuals.')
    work = tmp / 'installed'
    work.mkdir()
    for name in (*MANUALS, EXAMPLE):
        shutil.copyfile(doc/(name+'.tex'), work/(name+'.tex'))
    for name in MANUALS:
        compile_tex(name, 'xelatex', work, env)
        log = (work / (name+'.log')).read_text(errors='replace')
        require(ART in log.replace('\n', ''), name+' did not use the installed artwork.')
    for engine in ('pdflatex', 'xelatex', 'lualatex'):
        sample = tmp / engine
        sample.mkdir()
        shutil.copyfile(doc/(EXAMPLE+'.tex'), sample/(EXAMPLE+'.tex'))
        pdf = compile_tex(EXAMPLE, engine, sample, env)
        files_read = (sample/(EXAMPLE+'.fls')).read_text(errors='replace')
        for name in (STYLE, ART):
            require(str(tex/name) in files_read, f'{engine} did not use installed {name}')
        if engine == 'pdflatex':
            example = pdf
    # An actual full document checks the automatic option, not just the command.
    for cls in ('elegantbook', 'elegantnote'):
        if subprocess.run(['kpsewhich', cls+'.cls'], cwd=tmp, env=env,
                          stdout=subprocess.DEVNULL).returncode != 0:
            print('  Optional host unavailable: '+cls)
            continue
        body = r'\chapter{One}' if cls == 'elegantbook' else ''
        (work/(cls+'.tex')).write_text(
            r'\documentclass[lang=en,device=pad,math=cm]{'+cls+'}\n'
            r'\usepackage[reading,portable,navigation,paperweight]{patina}'+'\n'
            r'\begin{document}'+body+r'First.\newpage Last.\end{document}'+'\n')
        compile_tex(cls, 'xelatex', work, env, passes=3)
        log = (work/(cls+'.log')).read_text(errors='replace').replace('\n', '')
        require('<use '+ART+'>' in log, cls+' did not place the installed paperweight.')
    return example


def submission(version):
    """Local form draft only. Keep the contact address out of release files."""
    return f"""CTAN form draft for patina.zip

Contribution ID     patina
Version             {version}
Maintainer          GauSyu
Private email       Supply only at submission time
CTAN directory      /macros/latex/contrib/patina
Licences            mit, cc-by-4
Home page           https://github.com/GauSyu/Patina
Repository          https://github.com/GauSyu/Patina
Bug tracker         https://github.com/GauSyu/Patina/issues

Summary
Colour and typography for scholarly documents, figures and slides

Description
Patina provides 39 named colours in six families, with roles for text,
links, labels and figures on light and dark backgrounds. Authors can use
the palette, link colours, text fonts, math fonts and PGFPlots styles
independently. The package works with existing classes and includes colour
settings for Beamer, ElegantBook, ElegantNote and moderncv.

Announcement
Patina brings a palette inspired by aged copper to LaTeX. Keep an existing
document class and choose how much to apply, from a single link colour to
a complete reading or projection preset. The distribution includes English
and Chinese manuals, a PGFPlots example and a vector paperweight.

Notes for the CTAN and distribution maintainers
Please install patina.sty AND patina-paperweight.pdf in tex/latex/patina/.
The latter is runtime artwork read by graphicx. Its editable source is
patina-paperweight.svg. All other files belong with the documentation.
The style is complete editable TeX source. No extraction or Python step
is needed. The two manual editions share patina-doc.tex. Use XeLaTeX twice
on each entry point. Code and palette data are MIT licensed. Text and
illustrations, including both forms of the paperweight, are CC BY 4.0.
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true',
                        help='Verify the local ZIP and its installation without replacing it.')
    args = parser.parse_args()
    date, version = release()
    path = OUT / 'patina.zip'
    print('Patina', version, date.date())
    with tempfile.TemporaryDirectory(prefix='patina-') as directory:
        tmp = Path(directory).resolve()
        (tmp/'cache').mkdir()
        env = dict(os.environ, TEXMFHOME=str(tmp/'texmf'), TEXMFVAR=str(tmp/'cache'),
                   TEXMFCACHE=str(tmp/'cache'), TZ='UTC', FORCE_SOURCE_DATE='1',
                   SOURCE_DATE_EPOCH=str(int(date.timestamp())))
        for key in list(env):
            if key.startswith('TEXINPUTS'):
                del env[key]
        if args.check:
            data = path.read_bytes()
        else:
            files = {name: source.read_bytes() for name, source in SOURCES.items()}
            build = tmp / 'source'
            build.mkdir()
            for name, content in files.items():
                (build/name).write_bytes(content)
            for name in MANUALS:
                files[name+'.pdf'] = compile_tex(name, 'xelatex', build, env)
            data = archive(files, date)
        files = unpack(data)
        print(f'  Verified {len(files)} files in patina/. Testing a fresh TEXMF tree.')
        example = verify_install(files, tmp, env)
        checksum = hashlib.sha256(data).hexdigest() + '  patina.zip\n'
        if args.check:
            require((OUT/'SHA256SUMS').read_text() == checksum, 'Archive checksum mismatch.')
            for name in PDFS:
                require((OUT/'output/pdf'/name).read_bytes() == files[name], 'Stale preview: '+name)
        else:
            previews = OUT / 'output/pdf'
            previews.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            (OUT/'SHA256SUMS').write_text(checksum, encoding='ascii')
            (OUT/'submission.txt').write_text(submission(version), encoding='utf8')
            for name in PDFS:
                (previews/name).write_bytes(files[name])
            (previews/(EXAMPLE+'.pdf')).write_bytes(example)
    print(checksum.strip())
    print(path)


if __name__ == '__main__':
    main()
