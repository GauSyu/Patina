"""Generate the matching Beamer layout from the four named PPTX layouts."""
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile
import argparse, re

ROOT=Path(__file__).resolve().parents[1]
N={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','p':'http://schemas.openxmlformats.org/presentationml/2006/main'}
ROLE={'lt1':'patina-paper','lt2':'patina-wash','dk1':'patina-ink','dk2':'patina-muted','accent1':'patina-primary','accent2':'patina-accent'}
HEADER=r"""% Generated from the Patina PPTX master by tools/talk.py.
\NeedsTeXFormat{LaTeX2e}
\ProvidesPackage{patina-talk}[2026/12/13 Patina projection layouts]
\RequirePackage{patina}
\RequirePackage{tikz}
\setbeamertemplate{navigation symbols}{}
\setbeamertemplate{footline}{}
\setbeamertemplate{headline}{}
\setbeamercolor{normal text}{fg=patina-ink,bg=patina-paper}
\setbeamercolor{structure}{fg=patina-primary}
\setbeamercolor{alerted text}{fg=patina-accent}
\setbeamerfont{frametitle}{family=\sffamily,size=\Large,series=\bfseries}
\setbeamercolor{frametitle}{fg=patina-primary,bg=patina-paper}
\setbeamersize{text margin left=11mm,text margin right=11mm}
\newcommand{\PatinaSlide}[2]{%
  {\setbeamercolor{background canvas}{bg=#1}%
   \frame[plain]{\begin{tikzpicture}[remember picture,overlay]#2\end{tikzpicture}}}}
\newcommand{\PatinaText}[9][west]{%
  \node[anchor=#1,inner sep=0pt,outer sep=0pt,text width=#4mm,align=#5,
    font={\hyphenpenalty=10000\relax\sffamily#6\fontsize{#7bp}{\dimexpr #7bp*5/4\relax}\selectfont},text=#8]
    at ([xshift=#2mm,yshift=-#3mm]current page.north west) {\strut #9\strut};}
\newcommand{\PatinaImage}[5]{%
  \node[anchor=center,inner sep=0pt,outer sep=0pt]
    at ([xshift=#1mm,yshift=-#2mm]current page.north west)
    {\begin{adjustbox}{max width=#3mm,max height=#4mm}#5\end{adjustbox}};}
\RequirePackage{adjustbox}
"""
def fmt(f):return ('%.4f'%f).rstrip('0').rstrip('.')
def group(*xs):return ''.join('{'+str(x)+'}' for x in xs)
def render(file):
    layouts={}
    with ZipFile(file) as z:
        size=ET.fromstring(z.read('ppt/presentation.xml')).find('p:sldSz',N)
        w,h=int(size.get('cx')),int(size.get('cy'))
        if w*9!=h*16:raise ValueError('Expected 16:9.')
        mm=160/w
        for path in sorted(z.namelist()):
            if not re.fullmatch(r'ppt/slideLayouts/slideLayout[0-9]+.xml',path):continue
            panel=ET.fromstring(z.read(path)).find('p:cSld',N)
            name=panel.get('name','').split(' · ')[-1]
            if name not in ('Opening','Figure','Argument','Question'):continue
            bg=ROLE[panel.find('p:bg//a:schemeClr',N).get('val')]
            parts={}
            for item in panel.findall('p:spTree/p:sp',N):
                ph=item.find('p:nvSpPr/p:nvPr/p:ph',N)
                if ph is None:continue
                i=int(ph.get('idx','0'))+1
                pos=item.find('p:spPr/a:xfrm/a:off',N)
                ext=item.find('p:spPr/a:xfrm/a:ext',N)
                x,y,width,height=(int(e.get(a))*mm for e,a in [(pos,'x'),(pos,'y'),(ext,'cx'),(ext,'cy')])
                content='#'+str(i)
                y+=height/2
                if ph.get('type')=='pic':
                    parts[i]=r'\PatinaImage'+group(fmt(x+width/2),fmt(y),fmt(width),fmt(height),content)
                else:
                    par=item.find('p:txBody/a:lstStyle/a:lvl1pPr',N)
                    run=par.find('a:defRPr',N)
                    size=fmt(float(run.get('sz'))/100*mm*36000)
                    color=ROLE[run.find('a:solidFill/a:schemeClr',N).get('val')]
                    weight=r'\bfseries' if run.get('b') in ['1','true'] else r'\mdseries'
                    align={'l':'left','ctr':'center','r':'right'}[par.get('algn','l')]
                    anchor=item.find('p:txBody/a:bodyPr',N).get('anchor','ctr')
                    # Titles may grow upwards while subtitles grow downwards.
                    side={'ctr':'', 'b':'[south west]', 't':'[north west]'}[anchor]
                    y += {'ctr':0, 'b':height/2, 't':-height/2}[anchor]
                    parts[i]=r'\PatinaText'+side+group(fmt(x),fmt(y),fmt(width),align,weight,size,color,content)
            assert sorted(parts)==list(range(1,len(parts)+1))
            lines=''.join('    '+parts[i]+'%\n' for i in sorted(parts))
            layouts[name]='\\newcommand{\\Patina'+name+'}['+str(len(parts))+']{%\n  \\PatinaSlide{'+bg+'}{%\n'+lines+'  }}\n'
    return HEADER+''.join(layouts[k] for k in ('Opening','Figure','Argument','Question'))+'\\endinput\n'
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--check',action='store_true')
    args=ap.parse_args()
    result=render(ROOT/'office/Patina.potx')
    out=ROOT/'tex/patina-talk.sty'
    if args.check:
        if out.read_text(encoding='utf8')!=result:raise SystemExit('Beamer layout differs from the PPTX master.')
        print('The four layouts match.')
    else:out.write_text(result,encoding='utf8')
