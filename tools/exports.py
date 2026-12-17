"""Build the standalone styles and the theme from the shared design sources."""
import argparse
import io
import colours
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
TEX = ROOT / 'tex'
WEB = ROOT / 'web'
MIT = (ROOT / 'LICENSES/MIT.txt').read_text(encoding='utf8').strip()


def tex():
    result = Path(__file__).with_name('patina.in').read_text(encoding='utf8')
    # Keep the implementation shared with existing documents using individual styles.
    sections = {
        'links': r'\AddToHook{package/hyperref/after}',
        'cjk': r'\newif\ifpatina@hira',
        'body': r'\ifPDFTeX',
        'math': '% The Charter math preset',
        'identity': r'\RequirePackage{graphicx}',
        'plot': r'\RequirePackage{pgfplots}',
        'scales': r'\pgfplotsset{colormap='
    }
    result = result.replace('% <palette>', colours.palette())
    for part, first in sections.items():
        source = (TEX / 'source' / f'patina-{part}.sty').read_text(encoding='utf8')
        start = source.index(first)
        block = source[start:source.index(r'\endinput', start)].strip()
        result = result.replace('% <' + part + '>', block)
    return (result + '\n' + '\n'.join(('% ' + s).rstrip() for s in MIT.splitlines()) + '\n').encode()


def css():
    def read(name):
        return (WEB / name).read_text(encoding='utf8').strip()

    def scope(role, *presets, exclude=None):
        options = ','.join(f'[data-patina~="{opt}"]' for opt in (role, *presets))
        return f':is({options}):where(:not([data-patina-without~="{exclude or role}"]))'

    tokens = scope('color', 'theme', 'reading', 'projection')
    paint = scope('theme', 'reading', 'projection', exclude='color')
    fonts = scope('typography', 'reading', 'projection')
    links = scope('links', 'theme', 'reading', 'projection')
    math = scope('math', 'reading', 'projection')
    mark = scope('identity', 'reading')
    palette = read('tokens.css').replace(':root', tokens)
    scales = read('scales.css').replace(':root', tokens)
    colours = read('colors.css')
    modes = colours[colours.index('@media screen'):colours.index('/* Keep the page roles')]
    # Apply theme overrides to the opted-in element, never the whole site.
    modes = modes.replace(':root', paint)
    prose = read('body.css').replace('.patina', fonts)
    prose = prose.replace('[data-prose="projection"]', ':is([data-patina~="projection"],[data-prose="projection"])')
    prose = prose.replace('[data-prose] :is(h1', ' :is(h1')
    # The color option exposes variables, including local surface mappings.
    # Only the theme and full presets paint the host or set color-scheme.
    surfaces, page = colours[colours.index('/* Keep the page roles'):
                             colours.index('/* Link rules */')].split('/* Page colours */')
    def scoped(block, selector):
        return block.strip().replace('.patina', selector).replace(
            ':is(aside,', ':is(:where([data-patina~="reading"],[data-patina~="projection"]) aside,')
    # Full prose presets also protect inline links against host resets. A
    # standalone links or colour request leaves the host decoration alone.
    reading = (':is([data-patina~="reading"],[data-patina~="projection"])'
               ':not([data-patina-without~="links"])')
    underline = next(s for s in read('layout.css').splitlines()
                     if s.startswith('.patina a[href]'))
    link = read('standalone/links.css').split('/*\nMIT License')[0].strip()
    rules = [
        '/* Patina. Set data-patina on a container. No global layout or font resets. */',
        palette, scales, modes.strip(),
        scoped(surfaces, tokens), scoped(page, paint),
        link.replace('.patina-links', links),
        underline.replace('.patina ', reading+' '),
        prose,
        read('math.css').replace('.patina', math),
        read('identity.css').replace('.patina', mark),
        '/*\n' + MIT + '\n*/'
    ]
    return ('\n\n'.join(rules) + '\n').encode()


def theme():
    """Package the original DrawingML style without slides or layout relationships."""
    with ZipFile(ROOT / 'office/Patina.potx') as deck:
        master = deck.read('ppt/slideMasters/theme/theme3.xml')
    rel = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/'
    ns = 'http://schemas.openxmlformats.org/package/2006/relationships'
    def relationship(kind, target):
        return (f'<Relationships xmlns="{ns}"><Relationship Id="rId1" '
                f'Type="{rel}{kind}" Target="{target}"/></Relationships>').encode()
    content = b'''<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/theme/theme/themeManager.xml" ContentType="application/vnd.openxmlformats-officedocument.themeManager+xml"/>
<Override PartName="/theme/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>
</Types>'''
    parts = {
        '[Content_Types].xml': content,
        '_rels/.rels': relationship('officeDocument', 'theme/theme/themeManager.xml'),
        'theme/theme/themeManager.xml': b'<a:themeManager xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"/>',
        'theme/theme/_rels/themeManager.xml.rels': relationship('theme', 'theme1.xml'),
        'theme/theme/theme1.xml': master
    }
    block = io.BytesIO()
    with ZipFile(block, 'w') as z:
        for name, data in parts.items():
            entry = ZipInfo(name)
            entry.create_system = 3
            z.writestr(entry, data)
    return block.getvalue()


def build(check=False):
    colours.build(check)
    for path, data in ((TEX / 'patina.sty', tex()), (WEB / 'patina.css', css()),
                       (ROOT / 'office/Patina.thmx', theme())):
        if check:
            if not path.is_file() or path.read_bytes() != data:
                raise SystemExit(f'Rebuild {path.name} with python3 tools/exports.py')
        else:
            path.write_bytes(data)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    build(parser.parse_args().check)
