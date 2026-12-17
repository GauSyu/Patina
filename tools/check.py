"""Check duplicated palette exports, text contrast and the template package, offline."""
import csv, json, re, subprocess, sys, zipfile
from itertools import combinations
import colours
from pathlib import Path
from xml.etree import ElementTree as ET
root=Path(__file__).resolve().parents[1]
subprocess.run([sys.executable, '-B', str(root/'tools/exports.py'), '--check'], check=True)
with zipfile.ZipFile(root/'office/Patina.thmx') as theme, zipfile.ZipFile(root/'office/Patina.potx') as source:
    assert theme.read('theme/theme/theme1.xml') == source.read('ppt/slideMasters/theme/theme3.xml')
    for name in theme.namelist():
        assert not name.startswith('ppt/')
        ET.fromstring(theme.read(name))
assert '@import' not in (root/'web/patina.css').read_text(encoding='utf8')
print('Standalone styles and slide theme verified.')
tokens=json.loads((root/'figures/patina.json').read_text(encoding='utf8'))
css=(root/'web/tokens.css').read_text(encoding='utf8')
sty=(root/'tex/patina.sty').read_text(encoding='utf8')
with (root/'colour/colours.csv').open(encoding='utf-8-sig') as f:
    table={r['name']:r['sRGB'] for r in csv.DictReader(f)}
assert len(table)==len(set(table.values()))==len(colours.HEX)
assert table==tokens['swatches']==colours.HEX
assert tokens['peers']==colours.D['peers']
pgf = re.findall(r'^patina-#2peer-[a-z-]+,([^,]+),mark=(.+?)\\\\$', sty, re.M)
assert [style for style, mark in pgf] == ['solid'] * 8
assert [mark for style, mark in pgf] == [
    'o', 'square', 'diamond', 'triangle', 'triangle,mark options={rotate=180,solid}',
    '+', 'x', 'patinahex']
assert tokens['peers'] == ['petrol','copper','violet','gold','teal','carmine']
assert tokens['identity']['peer-violet'] == table['iris'] == '#8058BC'
assert tokens['identity']['family-violet'] == table['violet'] == '#6F559A'
assert tokens['night']['peer-violet'] == table['wisteria']
assert tokens['night']['line'] == tokens['night']['muted']
assert tokens['night']['line'] != tokens['night']['guide']
plain = re.findall(r'^patina-#2peer-([a-z-]+),solid\\\\$',sty,flags=re.M)
assert plain == tokens['peers']
pgf_order = re.findall(r'^patina-#2peer-([a-z-]+),solid,mark=',sty,flags=re.M)
assert len(tokens['peers'])==6 and set(tokens['peers'])==set(colours.D['families'])
assert pgf_order==tokens['peers']+tokens['peers'][:2],pgf_order
for mode, export in [('day','identity'),('night','night')]:
    for family in tokens['peers']:
        choice=colours.D['modes'][mode]['peerStrokes'][family]
        assert choice in colours.D['families'][family]['members']
        assert tokens[export]['peer-'+family]==table[choice]
assert len({colours.office_colours()['accent'+str(i)] for i in range(1,7)})==6
assert set(re.findall(r'var\(--peer-([a-z]+)\)', (root/'web/mirror.svg').read_text()))=={'petrol','copper'}
assert tokens['crossings']==colours.D['crossings']
for name,value in table.items():
    key='patina-swatch-'+name
    assert '--'+key+': '+value+';' in css,key
    assert '{'+key+'}{HTML}{'+value[1:]+'}' in sty,key
for mode,prefix in [('identity',''),('night','night-')]:
    for name,value in tokens[mode].items():
        assert value in table.values()
        assert '--patina-'+name+': '+value+';' in css
        assert '{patina-'+prefix+name+'}{HTML}{'+value[1:]+'}' in sty
proof=(root/'colour/palette.html').read_text(encoding='utf8')
data=json.loads(re.search(r'const data=(\{[^\n]*\})',proof)[1])
for k in ('families','modes','peers'):
    assert data[k]==colours.D[k]
assert data['names']==colours.D['colours']
assert all(data['display'][k]['views'][0]==v for k,v in table.items())
with (root/'figures/deltaE00.csv').open(encoding='utf8') as f:
    rows=list(csv.DictReader(f))
assert len(rows)==len(data['pairs'])==len(table)*(len(table)-1)//2
assert {(r['first'],r['second']) for r in rows}==set(combinations(table,2))
for r in rows:
    pair=data['pairs'][r['first']+'/'+r['second']]
    assert len(pair)==5 and abs(pair[0]-float(r['DE00_sRGB']))<=.00501
    assert abs(pair[-1]-float(r['DE00_gray']))<=.00501
    assert 1<=int(r['severity'])<=100 and r['type'] in ('P','D','T')
for k in ('README.md','examples/README.md','colour/README.md'):
    assert set(re.findall(r'#[0-9a-fA-F]{6}\b',(root/k).read_text(encoding='utf8')))<=set(table.values())
print(f'All fixed swatches, surface roles and {len(rows)} pairs match the guide.')
# Link colours can be copied without the full palette or any font packages.
link_tex=(root/'tex/source/patina-links.sty').read_text(encoding='utf8')
link_css=(root/'web/standalone/links.css').read_text(encoding='utf8')
reference=tokens['identity']['reference']
link_rgb=re.search(r'allcolors=\{\[rgb\]\{([0-9.,]+)\}',link_tex)
assert link_rgb and [round(255*float(v)) for v in link_rgb[1].split(',')] == list(bytes.fromhex(reference[1:]))
assert r'\RequirePackage' not in link_tex
assert reference in link_css and tokens['night']['reference'] in link_css
assert '@import' not in link_css

def lum(hexcode):
    c=[int(hexcode[i:i+2],16)/255 for i in (1,3,5)]
    return sum(w*(x/12.92 if x<=0.04045 else ((x+.055)/1.055)**2.4)
               for w,x in zip([.2126,.7152,.0722],c))
def cr(a,b):
    x,y=sorted([lum(a),lum(b)])
    return (y+.05)/(x+.05)
# Compare the actual peer strokes, including the night substitutions. The
# regression floors below refer to this design, not to a clinical threshold.
by_pair={frozenset((r['first'],r['second'])):r for r in rows}
for mode, export, baseline in [('day','identity',(24,16,16,14,9)),('night','night',(26,11,9,9,9))]:
    t=tokens[export]
    m=colours.D['modes'][mode]
    names=[m['peerStrokes'][key] for key in tokens['peers']]
    expected = {'day': ['petrol','chestnut','iris','old-gold','teal','carmine'],
                'night': ['ice-blue','pale-copper','wisteria','wheat','turquoise','dusty-rose']}
    assert names == expected[mode]
    assert len(set(names))==6
    floors=[min(float(by_pair[frozenset(pair)]['DE00_min_CVD'])
                for pair in combinations(names[:n],2)) for n in range(2,7)]
    assert all(x>=y for x,y in zip(floors,baseline)), (mode,floors)
    assert cr(t['ink'],t['paper']) > cr(t['primary'],t['paper']) > cr(t['muted'],t['paper'])
    assert cr(t['accent'],t['paper']) > cr(t['muted'],t['paper'])
    for role in ('ink','muted','primary','accent','reference','target','line'):
        assert cr(t['field-'+role],t['wash'])>=4.5
    for family in tokens['peers']:
        a=t['peer-'+family]
        assert cr(a,t['paper'])>=4.5 and cr(a,t['wash'])>=3, (mode,family)
        for field in tokens['peers']:
            b=t['family-'+field+'-field']
            if cr(a,b)<3:
                remedy=next(e for e in tokens['crossings'] if e['mode']==mode
                            and e['line']==family and e['field']==field)
                outline=table[remedy['outline']]
                assert min(cr(outline,x) for x in (a,b))>=3
    print(mode, 'minimum simulated peer DE00 for 2 to 6 series', *(round(x,2) for x in floors))
for mode in ('identity','night'):
    t=tokens[mode]
    for k in ('ink','primary','accent','muted','reference','target','line'):
        assert cr(t['paper'], t[k]) >= 4.5, (mode,k)
    for k in ('reference','target'):
        assert cr(t[k],t['ink']) >= 3
    for family in colours.D['families']:
        key='family-'+family
        assert cr(t[key],t[key+'-on-solid']) >= 4.5
        assert cr(t[key+'-field'],t[key+'-on-field']) >= 9
        for k in ('ink','primary','accent','muted','reference','target','line'):
            assert cr(t[key+'-field'],t['field-'+k]) >= 4.5, (mode,key,k)
    print(mode,'reference / paper',round(cr(t['reference'],t['paper']),2),
          'target / paper',round(cr(t['target'],t['paper']),2))
for r in rows:
    assert abs(cr(table[r['first']],table[r['second']])-float(r['CR_sRGB']))<.000001
assert cr('#FFFFFF',reference)>=4.5 and cr('#000000',reference)>=3
assert cr('#FFFFFF',tokens['identity']['target'])>=4.5
viewer=(root/'colour/scales.html').read_text(encoding='utf8')
maps=json.loads(re.search(r'<script id="maps" type="application/json">(.*?)</script>',viewer).group(1))
assert maps==tokens['scales']
gradients=(root/'web/scales.css').read_text(encoding='utf8')
pgf=(root/'tex/source/patina-scales.sty').read_text(encoding='utf8')
for name,table_rgb in maps.items():
    assert len(table_rgb)==257 and all(a!=b for a,b in zip(table_rgb,table_rgb[1:]))
    for mode in ('identity', 'night'):
        r = tokens[mode]
        assert r['missing'] not in table_rgb
        assert cr(r['paper'], r['missing']) >= 3
    gradient=gradients.split('--patina-'+name+':')[1].split(';')[0]
    assert re.findall('#[0-9A-F]{6}',gradient)==table_rgb
    segment=pgf.split('colormap={patina-'+name+'}')[1].split('}}')[0]
    assert ['#'+bytes(map(int,c.split(','))).hex().upper() for c in
            re.findall(r'rgb255=\(([0-9,]+)\)',segment)]==table_rgb
    levels=[lum(c) for c in table_rgb]
    if name=='cyclic':
        assert table_rgb[0]==table_rgb[-1]
        assert all(x<y for x,y in zip(levels[:128],levels[1:129]))
        assert all(x>y for x,y in zip(levels[128:],levels[129:]))
    elif name=='sequential':
        assert all(x>y for x,y in zip(levels,levels[1:]))
    else:
        assert name=='diverging'
        assert all(x<y for x,y in zip(levels[:128],levels[1:129]))
        assert all(x>y for x,y in zip(levels[128:],levels[129:]))
print('Three scales verified across JSON, browser, CSS and PGFPlots.')
notices = ('LICENSE.md', 'LICENSES/MIT.txt', 'LICENSES/CC-BY-4.0.txt')
with zipfile.ZipFile(root/'office/Patina.potx') as z:
    props = ET.fromstring(z.read('docProps/core.xml'))
    assert props.findtext('{*}creator') == 'GauSyu'
    assert props.findtext('{*}lastModifiedBy') == 'GauSyu'
    assert 'Patina' in props.findtext('{*}title', '')
    assert b'presentationml.template.main+xml' in z.read('[Content_Types].xml')
    for file in z.namelist():
        if file.endswith('.xml') or file.endswith('.rels'):ET.fromstring(z.read(file))
    layouts=[k for k in z.namelist() if re.fullmatch('ppt/slideLayouts/slideLayout[0-9]+.xml',k)]
    assert len(layouts)==4
    assert all(b'Patina' in z.read(k) for k in layouts)
    for name in (n for n in z.namelist() if '/theme/' in n and n.endswith('.xml')):
        scheme=ET.fromstring(z.read(name)).find('.//{*}clrScheme')
        assert {el.tag.split('}')[-1]:el[0].get('val') for el in scheme}==colours.office_colours()
with zipfile.ZipFile(root/'office/Patina.pptx') as deck, zipfile.ZipFile(root/'office/Patina.potx') as tpl:
    assert set(deck.namelist())==set(tpl.namelist())
    for item in tpl.namelist():
        chunk=tpl.read(item)
        if item=='[Content_Types].xml':
            chunk=chunk.replace(b'presentationml.template.main+xml',b'presentationml.presentation.main+xml')
        assert chunk==deck.read(item),item
    slide = ET.fromstring(deck.read('ppt/slides/slide3.xml'))
    shapes = slide.findall('.//{*}sp')
    assert [sp.find('{*}nvSpPr/{*}cNvPr').get('name') for sp in shapes] == [
        'Title', 'Argument', 'Formula', 'Observation']
    assert len(shapes[2].findall('.//{*}oMath')) == 1
    assert not slide.findall('.//{*}pic')
    assert b'rIdTeXArea' not in deck.read('ppt/slides/_rels/slide3.xml.rels')
    assert 'ppt/media/area.png' not in deck.namelist()
    assert all(b'+mn-lt' in deck.read(k) for k in layouts)
subprocess.run([sys.executable, '-B', str(root/'tools/talk.py'), '--check'], check=True)
print('Palette, native layouts and matching template verified.')

for name in ('sheet', 'map'):
    source=(root/'examples/tex'/f'{name}.tex').read_text(encoding='utf8')
    assert 'identity=false' in source and 'ReaderEnd' not in source
for entry in ('book', 'article', 'read', 'handout', 'sheet', 'orientation'):
    source = (root/'examples/tex'/f'{entry}.tex').read_text(encoding='utf8')
    assert 'navigation.tex' not in source and r'\Reader' not in source
    assert r'\geometry{' not in source and r'\titleformat' not in source
    if entry != 'sheet':
        assert r'\usepackage[reading,navigation,paperweight]{patina}' in source
print('Editable reading examples match the library.')


# The same command must work at the terminal and in the project guide.
def check_starters():
    from subprocess import check_output
    from tempfile import TemporaryDirectory
    import sys
    with TemporaryDirectory() as temp:
        for scene in ('book', 'article', 'talk', 'paper', 'figure', 'plot', 'cv'):
            target = Path(temp)/scene
            args = [sys.executable, str(root/'start.py'), scene, str(target)]
            if scene in ('book', 'article'):
                args.extend(['--format', 'pdf'])
            command = check_output(args, text=True).splitlines()[-1]
            expected = 'latexmk -pdf main.tex' if scene == 'paper' else 'latexmk -xelatex main.tex'
            assert command == expected and command in (target/'AGENTS.md').read_text(encoding='utf8'), scene
            if scene == 'paper':
                assert (target/'paper-body.tex').read_bytes() == (root/'examples/tex/paper-body.tex').read_bytes()
            for path in notices:
                name = 'LICENSE-Patina.md' if path == 'LICENSE.md' else path
                assert (target/name).read_bytes() == (root/path).read_bytes(), name

check_starters()
print('Starter build commands and notices verified.')
