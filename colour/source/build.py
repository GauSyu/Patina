"""Run with Python 3.10+ from any directory. Builds the two reading views and palette CSV."""
import csv, json, re, math
from pathlib import Path
src=Path(__file__).resolve().parent
root=src.parent
D=json.loads((root/'colours.json').read_text())
C,F,T=D['colours'],D['families'],D['modes']
def render_mark(name, roles):
    svg=(src/(name+'.svg.in')).read_text()
    assert set(re.findall(r'@@([a-zA-Z-]+)@@',svg))==set(roles)
    for role,swatch in roles.items():
        svg=svg.replace('@@'+role+'@@',C[swatch]['hex'])
    (root/(name+'.svg')).write_text(svg)

render_mark('paperweight', D['paperweight'])
render_mark('favicon', {mode+'-'+k:v for mode,m in T.items() for k,v in m['favicon'].items()})

def rgb(c):
    return [v/255. for v in bytes.fromhex(c[1:])]
def lin(x):
    return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
def prod(x,w):return sum(i*j for i,j in zip(x,w))
def coords(h):
    x=[lin(i) for i in rgb(h)]
    v=[prod(x,w)**(1/3) for w in ((.4122214708,.5363325363,.0514459929),(.2119034982,.6806995451,.1073969566),(.0883024619,.2817188376,.6299787005))]
    l=prod(v,(.2104542553,.793617785,-.0040720468))
    a=prod(v,(1.9779984951,-2.428592205,.4505937099))
    b=prod(v,(.0259040371,.7827717662,-.808675766))
    return dict(L=l,C=math.hypot(a,b),h=math.degrees(math.atan2(b,a))%360,Y=prod(x,(.2126,.7152,.0722)))
coord={k:coords(v['hex']) for k,v in C.items()}
def cr(k,j):
    x,y=sorted(coord[z]['Y'] for z in (k,j))
    return (y+.05)/(x+.05)
order=[k for f in F.values()for k in f['members']]
def check():
    assert len(C)==len(set(o['hex']for o in C.values()))==len(order) and set(order)==set(C)
    for prop in ('zh','en'):assert len(set(o[prop]for o in C.values()))==len(C)
    assert len(F)==6 and len(D['peers'])==6 and set(D['peers'])==set(F)
    assert D['peers'][:2]==['petrol','copper']
    for f in F.values():
        seq=f['members']
        assert f['representative'] in seq
        assert all(coord[i]['L']>coord[j]['L']for i,j in zip(seq,seq[1:]))
    seen=set()
    def visit(o):
        if isinstance(o,str):
            assert o in C,o
            seen.add(o)
        else:
            for v in o.values():visit(v)
    visit(T)
    visit(D['paperweight'])
    assert seen==set(C)
    cases=[]
    for mode,r in T.items():
        p=r['page']
        assert set(r['peerStrokes'])==set(D['peers'])
        for family,stroke in r['peerStrokes'].items():
            assert stroke in F[family]['members']
            assert cr(stroke,p['paper'])>=4.5
            assert cr(stroke,r['families'][family]['field'])>=3
        for key,family in [('structure','petrol'),('accent','copper'),
                           ('inlineReference','petrol'),('inlineTarget','copper')]:
            for surface in (p,r['fields']):
                assert surface[key] in F[family]['members']
        assert r['favicon']['body'] in F['petrol']['members']
        assert r['favicon']['scale'] in F['copper']['members']
        for k,v in p.items():
            if k not in ['paper','tint','rule']:assert cr(v,p['paper'])>=4.5,(mode,k)
        for role in ('inlineReference', 'inlineTarget'):
            assert cr(p[role],p['text'])>=3
        for field in [p['tint']]+[z['field'] for z in r['families'].values()]:
            for k,v in r['fields'].items():
                if k!='rule':assert cr(v,field)>=4.5,(field,k,cr(v,field))
        for f,a in r['families'].items():
            assert all(a[key] in F[f]['members'] for key in ('foreground','field','onField'))
            assert cr(a['foreground'],p['paper'])>=4.5 and a['onSolid']==p['paper']
            assert cr(a['field'],a['onField'])>=9
            assert cr(a['foreground'],a['field'])>=3
            for g,b in r['families'].items():
                if cr(a['foreground'],b['field'])<3:cases.append((mode,f,g))
    assert set(cases)=={(v['mode'],v['line'],v['field'])for v in D['crossings']}
    for e in D['crossings']:
        z=T[e['mode']]['families']
        assert min(cr(e['outline'],z[e[k]][v])for k,v in [('line','foreground'),('field','field')])>=3
    for f in F:
        assert T['day']['families'][f]['field']==T['night']['families'][f]['onField']
        assert T['day']['families'][f]['onField']==T['night']['families'][f]['field']
    for name,cols in [('paperweight',D['paperweight'].values()),('favicon',[x for m in T.values()for x in m['favicon'].values()])]:
        values=set(re.findall(r'#[0-9A-F]{6}',(root/(name+'.svg')).read_text().upper()))
        assert values=={C[k]['hex']for k in cols},(name,values)
    print(f'Checked all {len(C)} colours, roles, paired surfaces, 72 crossings, two remedies and both marks.')
check()
with (root/'colours.csv').open('w',encoding='utf-8-sig',newline='') as fp:
    out=csv.writer(fp)
    out.writerow(['family','name','zh','en','sRGB','OKLCH L','OKLCH C','OKLCH h'])
    for name,f in F.items():
        for k in f['members']:out.writerow([name,k,*[C[k][i] for i in ('zh','en','hex')],*[round(coord[k][i],5)for i in ('L','C','h')]])
sections=[]
for line in (src/'guide.txt').read_text().splitlines():
    if line.startswith('# '):
        key,z,e=line[2:].split(' | ')
        sections.append(dict(id=key,title=[z,e],items=[]))
    elif line.startswith('@ '):
        sections[-1]['items'].append(line[2:])
    elif line:
        k,z,e=line.split(' | ')
        sections[-1]['items'].append([k,z,e])
labels={
'paper':['纸面','Page'],'text':['正文与公式','Text and mathematics'],'secondary':['说明文字','Secondary text'],
'rule':['装饰线','Decorative rule'],'essentialLine':['必要线','Essential line'],'tint':['轻衬','Gentle tint'],
'structure':['结构','Structure'],'accent':['常规强调','Accent'],'inlineReference':['行内引用','Reference'],
'inlineTarget':['行内焦点','Inline focus']}
refs=[
 ('文字对比','Text contrast','https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html'),
 ('图形对比','Graphic contrast','https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html'),
 ('行内链接','Inline links','https://www.w3.org/WAI/WCAG22/Techniques/general/G183'),
 ('颜色与辨义','Use of colour','https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html')]
def family(key):
    return C[F[key]['representative']]['zh']+'系'
def chip(k):return C[k]['zh']+' '+C[k]['en']+' '+chr(96)+C[k]['hex']+chr(96)
def short(k):return C[k]['zh']+' '+chr(96)+C[k]['hex']+chr(96)
def table(h,rows):
    return '\n'.join(['| '+' | '.join(map(str,row))+' |'for row in [h,['---']*len(h),*rows]])
def tab(kind):
    if kind=='roles':
        return table(['角色 · Role','浅底 · Light','深底 · Dark'],[[' · '.join(title)]+[chip(t['page'][k]) for t in T.values()] for k,title in labels.items()])
    if kind=='pairings':
        rows=[]
        for f in F:
            for m,title in [('day','浅 Light'),('night','深 Dark')]:
                p=T[m]['families'][f]
                rows.append([family(f)+' '+f,title,*[short(p[n]) for n in ['foreground','field','onField','onSolid']]])
        return table(['色族 · Family','页面 · Page','常规字线与实底 · Foreground / solid','衬面 · Field','衬面字 · Field label','实底字 · Solid label'],rows)
    if kind=='peers':
        return table(['次序 · Order','色族 · Family','浅底 · Light','深底 · Dark'],[[n+1,family(f)+' '+f,*[chip(t['peerStrokes'][f]) for t in T.values()]]for n,f in enumerate(D['peers'])])
    if kind=='edge':
        rows=[]
        for e in D['crossings']:
            t=T[e['mode']]['families']
            a,b,o=t[e['line']]['foreground'],t[e['field']]['field'],e['outline']
            rows.append([short(a),short(b),'%.2f∶1'%cr(a,b),short(o),'%.2f∶1 / %.2f∶1'%(cr(a,o),cr(b,o))])
        return table(['线 · Line','衬面 · Field','直接 · Direct','轮廓 · Outline','对线及底 · Against line / field'],rows)
    if kind=='marks':
        r=D['paperweight']
        rows=[[title,chip(r[k])] for title,k in [('底座 · Base','base'),('鱼身 · Face','face'),('深刻纹 · Recesses','cut'),('纹线 · Fine lines','line'),('磨痕暗部 · Wear shadow','wearShadow'),('赤鳞与下沿 · Worn scale and lip','copper'),('反光 · Glint','glint')]]
        for mode,title in [('day','浅底图标 · Light icon'),('night','深底图标 · Dark icon')]:
            rows.append([title,' / '.join(short(k)for k in T[mode]['favicon'].values())])
        return table(['位置 · Part','用色 · Colours'],rows)
    if kind=='names':
        return table(['色族 · Family','色名 · Name','sRGB','L','C','h°'],[[family(f)+' '+f,C[k]['zh']+' · '+C[k]['en'],C[k]['hex'],*[format(coord[k][j],'.3f' if j!='h' else '.2f') for j in ('L','C','h')]]for f,r in F.items()for k in r['members']])
    raise ValueError(kind)
def md():
    parts=['# 铜华 · Patina　用色规范 / Colour guide']
    for idx,s in enumerate(sections):
        if idx:parts.append('## '+' · '.join(s['title']))
        for item in s['items']:
            if isinstance(item,str):parts.append(tab(item))
            else:
                key,z,e=item
                parts.extend([z,e])
                if idx==0 and key=='引':
                    parts.append('[日夜取色 · Colour guide](guide.html)　[配色校样 · Compare colours](palette.html)　[JSON](colours.json)　[CSV](colours.csv)')
        if s['id']=='edges':parts.append('W3C　'+' · '.join('[%s / %s](%s)'%row for row in refs))
    parts.append('© GauSyu · 铜华 / Patina　 [使用许可 · Terms](../LICENSE.md)')
    return '\n\n'.join(parts).replace(chr(92)+'nota',chr(96)+chr(92)+'nota'+chr(96))+'\n'
(root/'README.md').write_text(md())
if (src/'page.html.in').exists():
    import base64
    def data(name):return 'data:image/svg+xml;base64,'+base64.b64encode((root/(name+'.svg')).read_bytes()).decode()
    blob=json.dumps({**D,'readings':coord,'guide':sections,'labels':labels,'refs':refs},ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    page=(src/'page.html.in').read_text().replace('@@DATA@@',blob).replace('@@FISH@@',data('paperweight')).replace('@@ICON@@',data('favicon'))
    art=(root/'favicon.svg').read_text()
    art='<svg viewBox="0 0 16 16" aria-hidden="true">'+art[art.index('<path '):].strip()
    art=art.replace('class="p"','fill="F_BODY"').replace('class="c"','fill="F_SCALE"')
    page=page.replace('@@ART@@',''.join(art.splitlines()))
    (root/'guide.html').write_text(page)
