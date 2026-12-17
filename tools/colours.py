"""Compile named colours and surface roles. Only the figure scales are continuous."""
from pathlib import Path
from zipfile import ZipFile
import csv
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / 'colour'
SOURCE = GUIDE / 'source'
D = json.loads((GUIDE / 'colours.json').read_text(encoding='utf8'))
HEX = {name: c['hex'] for name, c in D['colours'].items()}
ROLES = {'text':'ink', 'secondary':'muted', 'structure':'primary', 'rule':'guide',
         'tint':'wash', 'inlineReference':'reference', 'inlineTarget':'target',
         'essentialLine':'line'}
PAIR = {'foreground':'', 'field':'-field', 'onField':'-on-field', 'onSolid':'-on-solid'}


def resolve(mode):
    """Resolve all roles to swatch names first. A swatch never changes with mode."""
    m = D['modes'][mode]
    out = {'missing': m.get('missing', D['missing'])}
    for surface, prefix in [('page', ''), ('fields', 'field-')]:
        for key, value in m[surface].items():
            out[prefix + ROLES.get(key, key)] = value
    for name, f in m['families'].items():
        for key, suffix in PAIR.items():
            out['family-' + name + suffix] = f[key]
    for family, swatch in m['peerStrokes'].items():
        out['peer-' + family] = swatch
    return out


DAY, NIGHT = resolve('day'), resolve('night')
FIXED = {'swatch-' + k: k for k in HEX}


def values(roles):
    return {k: HEX[v] for k, v in roles.items()}


def palette():
    lines = [r'\RequirePackage{xcolor}']
    # Provide each independently so a local override affects only its own role.
    for prefix, roles in [('', FIXED), ('', DAY), ('night-', NIGHT)]:
        for name, h in values(roles).items():
            lines.append(r'\providecolor{patina-%s%s}{HTML}{%s}' % (prefix, name, h[1:]))
    # The former local paper starter uses this name for its link role.
    lines.append(r'\providecolor{patina-c1-400}{named}{patina-reference}')
    return '\n'.join(lines)


def tokens():
    def block(selector, roles):
        rows = [f'  --patina-{k}: {v};' for k, v in values(roles).items()]
        return selector + ' {\n' + '\n'.join(rows) + '\n}\n'
    return ('/* Fixed swatches and surface roles. Generated from colour/colours.json. */\n'
            + block(':root', {**FIXED, **DAY})
            + '@media screen and (prefers-color-scheme: dark) {\n'
            + block(':root:not([data-mode="light"])', NIGHT) + '}\n'
            + '@media screen {\n' + block(':root[data-mode="dark"]', NIGHT) + '}\n')


def figure_data():
    data = dict(identity=values(DAY), night=values(NIGHT), swatches=HEX,
                peers=D['peers'], crossings=D['crossings'],
                scales=json.loads((SOURCE/'scales.json').read_text(encoding='utf8')))
    return json.dumps(data, ensure_ascii=False, indent=2) + '\n'


def diagram():
    """Embed surface colours in the standalone, transparent SVG."""
    text = (ROOT/'web/mirror.svg').read_text(encoding='utf8')
    keys = sorted(set(re.findall(r'var\(--([a-z-]+)\)', text)))
    def declarations(roles):
        return ':root{' + ''.join('--'+k+':'+HEX[roles[k]]+';' for k in keys) + '}'
    style = ('<style>' + declarations(DAY) + '@media (prefers-color-scheme:dark){'
             + declarations(NIGHT) + '}</style>')
    return re.sub('<style>.*?</style>', style, text, count=1, flags=re.S)


def office_colours():
    roles = {'dk1':'ink', 'lt1':'paper', 'dk2':'muted', 'lt2':'wash',
             'accent1':'primary', 'accent2':'accent', 'hlink':'reference', 'folHlink':'reference'}
    # Slots 1 and 2 already carry the two core families.
    extras = [k for k in D['families'] if k not in ('petrol', 'copper')]
    roles.update({f'accent{i}':'family-' + k for i,k in enumerate(extras, 3)})
    return {k: HEX[DAY[v]][1:] for k,v in roles.items()}


def deck(path):
    """Change just the DrawingML colour schemes, preserving the native objects."""
    result = io.BytesIO()
    changed = False
    with ZipFile(path) as source, ZipFile(result, 'w') as target:
        for item in source.infolist():
            data = source.read(item)
            if '/theme/' in item.filename and b'<a:clrScheme ' in data:
                xml = data.decode()
                for key, rgb in office_colours().items():
                    pattern = rf'(<a:{key}><a:srgbClr val=")[A-Fa-f0-9]{{6}}"'
                    xml, n = re.subn(pattern, lambda match: match[1] + rgb + '"', xml)
                    if n != 1:
                        raise ValueError(f'Expected one {key} in {item.filename}')
                changed |= xml.encode() != data
                data = xml.encode()
            target.writestr(item, data)
    return result.getvalue() if changed else path.read_bytes()


def write(path, data, check):
    if isinstance(data, str):
        data = data.encode()
    if path.is_file() and path.read_bytes() == data:
        return
    if check:
        raise SystemExit(f'Rebuild {path.relative_to(ROOT)} with python3 tools/exports.py')
    path.write_bytes(data)


def scale_exports(check):
    """One set of samples for the browser viewer, gradients and PGFPlots."""
    tables = json.loads((SOURCE/'scales.json').read_text(encoding='utf8'))
    stats = {}
    with (ROOT/'figures/scales.csv').open(encoding='utf8') as source:
        for row in csv.DictReader(source):
            stats.setdefault(row['Vision'], {})[row['Scale']] = round(float(row['Min_DE00_16_intervals']), 2)
    summary = {k:[v[name] for name in tables] for k,v in stats.items()}
    viewer = GUIDE/'scales.html'
    html = re.sub(r'(<script id="maps" type="application/json">).*?(</script>)',
                  lambda m: m[1]+json.dumps(tables,separators=(',',':'))+m[2],
                  viewer.read_text(encoding='utf8'))
    html = re.sub(r'^const stats=.*$', 'const stats='+json.dumps(summary)+';', html, flags=re.M)
    surfaces = {mode: {key: roles[key] for key in ('paper', 'ink', 'missing')}
                for mode, roles in [('day', DAY), ('night', NIGHT)]}
    html = re.sub(r'^const surfaces=.*$', 'const surfaces='+json.dumps(surfaces)+';', html, flags=re.M)
    write(viewer, html, check)
    pgf = ROOT/'tex/source/patina-scales.sty'
    text = pgf.read_text(encoding='utf8')
    header = text[:text.index(r'\pgfplotsset')]
    css = ['/* Left to right, including both endpoints. */', ':root {']
    rows = []
    for name, table in tables.items():
        css.append('  --patina-'+name+': linear-gradient(to right,\n    '+
                   ',\n    '.join(', '.join(table[i:i+8]) for i in range(0,len(table),8))+');')
        rows.append(r'\pgfplotsset{colormap={patina-'+name+'}{%')
        rows.extend('  rgb255=(%d,%d,%d);%%' % tuple(bytes.fromhex(h[1:])) for h in table)
        rows.append('}}')
    write(ROOT/'web/scales.css', '\n'.join(css+['}', '']), check)
    write(pgf, header+'\n'.join(rows+[r'\endinput', '']), check)


def peer_exports(check):
    """Keep both PGFPlots cycles in peer order. Only the marked cycle repeats colours."""
    path = ROOT/'tex/source/patina-plot.sty'
    text = path.read_text(encoding='utf8')
    peers = D['peers']
    if len(peers) != 6 or set(peers) != set(D['families']):
        raise ValueError('Expected six distinct peer families.')
    for suffix, entries in [(r'\\\\$', peers), (r',mark=', peers + peers[:2])]:
        pattern = r'^patina-#2peer-[a-z-]+,solid(?=' + suffix + ')'
        if len(re.findall(pattern, text, re.M)) != len(entries):
            raise ValueError('Incomplete PGFPlots cycle.')
        names = iter(entries)
        text = re.sub(pattern, lambda _: f'patina-#2peer-{next(names)},solid',
                      text, flags=re.M)
    write(path, text, check)


def build(check):
    peer_exports(check)
    scale_exports(check)
    # Rebuild in isolation even in check mode. Checks must never repair stale files.
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        shutil.copytree(SOURCE, work / 'source')
        shutil.copyfile(GUIDE / 'colours.json', work / 'colours.json')
        subprocess.run([sys.executable, '-B', work/'source/build.py'], cwd=work, check=True)
        for filename in ('README.md','colours.csv','guide.html'):
            write(GUIDE/filename, (work/filename).read_bytes(), check)
        for name in ('paperweight.svg', 'favicon.svg'):
            write(ROOT/'web'/name, (work/name).read_bytes(), check)

    write(ROOT/'figures/patina.json', figure_data(), check)
    write(ROOT/'web/tokens.css', tokens(), check)
    write(ROOT/'web/mirror.svg', diagram(), check)
    for ext in ('potx','pptx'):
        path = ROOT/'office'/('Patina.'+ext)
        write(path, deck(path), check)
    light, dark = HEX[DAY['reference']], HEX[NIGHT['reference']]
    triple = ','.join(f'{x/255:.6f}' for x in bytes.fromhex(light[1:]))
    tex = ROOT/'tex/source/patina-links.sty'
    text = re.sub(r'\[rgb\]\{[0-9.,]+\}', '[rgb]{'+triple+'}', tex.read_text(encoding='utf8'))
    write(tex, text, check)
    css = ROOT/'web/standalone/links.css'
    # Derive link states from the same rules as the full module. Provide
    # fallback colours for hosts that opt into links without the token sheet.
    rules = (ROOT/'web/colors.css').read_text(encoding='utf8').split('/* Link rules */')[1]
    rules = rules.strip().replace('.patina ', '.patina-links ')
    def fallback(scheme):
        text = rules
        for key in ('reference','target'):
            day, night = HEX[DAY[key]], HEX[NIGHT[key]]
            value = f'light-dark({day}, {night})' if scheme else day
            text = text.replace(f'var(--patina-{key})', f'var(--patina-{key}, {value})')
        return text
    links = ('/* Existing links only. The host sets color-scheme. */\n'+fallback(False)+
             '\n@supports (color: light-dark(black, white)) {\n  '+
             fallback(True).replace('\n','\n  ')+'\n}\n')
    write(css, links + '\n/*\n' + (ROOT/'LICENSES/MIT.txt').read_text().strip() + '\n*/\n', check)
    art = ROOT/'figures/petrol-copper.svg'
    src = art.read_text()
    pair = iter([HEX[D['families'][name]['representative']] for name in ('petrol', 'copper')] * 2)
    write(art, re.sub(r'#[\da-fA-F]{6}', lambda _: next(pair), src), check)
