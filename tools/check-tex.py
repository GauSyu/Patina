"""Compile small host documents in isolation with each available LaTeX engine."""
from pathlib import Path
import shutil
import subprocess
import tempfile

STYLE = Path(__file__).resolve().parents[1] / 'tex' / 'patina.sty'
ENGINES = ['pdflatex', 'xelatex', 'lualatex']
SAMPLE = r'\textcolor{patina-primary}{Text} \textcolor{patina-peer-petrol}{A} \textcolor{patina-peer-copper}{B}'
LINK = r'\href{https://example.org/}{Example}'
CASES = {
    'links-only': (r'''
\usepackage[links]{patina}
\makeatletter
\@for\pkg:=xcolor,color,fontspec,hyperref,newtxmath,amsmath,graphicx\do{%
  \@ifpackageloaded{\pkg}{\errmessage{Unexpected package \pkg}}{}}
\makeatother
\usepackage[colorlinks]{hyperref}''', LINK),
    'existing-links': (r'''\usepackage[hidelinks]{hyperref}
\usepackage[links]{patina}''', LINK),
    'default-palette': (r'\usepackage{patina}', SAMPLE),
    'manual-no-art': (r'\usepackage[identity]{patina}', r'''
\setbox0=\hbox{\PatinaPaperweight[3cm]\PatinaPaperweight}
\ifdim\wd0>0pt \errmessage{Missing mark occupied space}\fi
Text.'''),
    'manual-path': (r'\usepackage[identity]{patina}\graphicspath{{art/}}', r'''
\setbox0=\hbox{\PatinaPaperweight[3cm]}
\ifdim\wd0<2.9cm \errmessage{Local artwork was skipped}\fi
\box0'''),
    'basic-colour': (r'\usepackage{color}\usepackage[color]{patina}', SAMPLE),
    'table': (r'''\usepackage[table,dvipsnames]{xcolor}
\definecolor{patina-primary}{HTML}{773355}
\usepackage[color,links]{patina}
\usepackage[colorlinks]{hyperref}
\extractcolorspec{patina-primary}\spec
\definecolor{expected}{HTML}{773355}
\extractcolorspec{expected}\expect
\ifx\spec\expect\else\errmessage{Host colour changed}\fi
\colorlet{local}{patina-primary!60!white}''',
              r'\begin{tabular}{c}\rowcolor{local}\textcolor{NavyBlue}{Table}\end{tabular} '+LINK),
    'grayscale': (r'\PassOptionsToPackage{gray}{xcolor}\usepackage[color]{patina}', SAMPLE),
    'opt-out': (r'''\usepackage[reading,math=false,identity=false,typography=false]{patina}
\ifdefined\PatinaPaperweight\errmessage{Unexpected mark}\fi''',
                r'\PatinaHeading{Heading} $x^2$'),
}


def check(engine, name, preamble, body, cls='article', options=''):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder)
        shutil.copyfile(STYLE, path / STYLE.name)
        if name.endswith('-native'):
            shutil.copyfile(STYLE.with_name('paperweight.pdf'), path/'paperweight.pdf')
        if name == 'manual-path':
            (path/'art').mkdir()
            shutil.copyfile(STYLE.with_name('paperweight.pdf'), path/'art'/'paperweight.pdf')
        if name.endswith('-no-art'):
            # Exercise a partial installation even on a host with Patina installed.
            preamble = (r'\makeatletter\def\patina@installedart{patina-absent.pdf}\makeatother'
                        + '\n' + preamble)
        (path / 'test.tex').write_text(
            '\n'.join([r'\documentclass['+options+']{'+cls+'}', preamble, r'\begin{document}',
                       body, r'\end{document}']), encoding='utf8')

        def compile_pass():
            return subprocess.run(
                [engine, '-halt-on-error', '-interaction=nonstopmode', '-no-shell-escape', 'test.tex'],
                cwd=path, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=90)

        run = compile_pass()
        if name.endswith('-native') and not run.returncode:
            run = compile_pass()
            if not run.returncode:
                log = (path/'test.log').read_text(errors='replace')
                if 'paperweight.pdf' not in log or 'Rerun LaTeX to place' in log:
                    raise SystemExit(f'{engine} / {name} did not settle the page endings')
        if run.returncode or not (path / 'test.pdf').is_file():
            raise SystemExit(f'{engine} / {name}\n' + run.stdout.decode(errors='replace')[-1500:])
        log = (path/'test.log').read_text(errors='replace')
        if log.count('Package patina Warning: Missing ') != int(name.endswith('-no-art')):
            raise SystemExit(f'{engine} / {name}: unexpected paperweight warning count')



# Hosts are optional. Test native roles without copying a starter or a theme.
CHECK = r'''
\newcommand{\CheckPatinaColor}[2]{%
  \extractcolorspec{#1}\FirstColor
  \extractcolorspec{#2}\OtherColor
  \ifx\FirstColor\OtherColor\else\errmessage{Unexpected colour for #1}\fi}
'''
FRAME = r'''
\begin{frame}{Title}
  \usebeamercolor{structure}\CheckPatinaColor{structure.fg}{patina-primary}
  \usebeamercolor{alerted text}\CheckPatinaColor{alerted text.fg}{patina-accent}
  \usebeamercolor{frametitle}\CheckPatinaColor{frametitle.bg}{patina-primary}
  \begin{block}{Test}Text and \alert{emphasis}.\end{block}
\end{frame}
'''


def check_hosts(engine):
    def installed(name):
        return shutil.which('kpsewhich') and subprocess.run(
            ['kpsewhich', name], stdout=subprocess.DEVNULL).returncode == 0

    for cls in ('article', 'amsart'):
        if installed(cls+'.cls'):
            check(engine, cls+'-colour-only', r'''
\usepackage{xcolor}
\newcommand\nota[1]{#1}
\let\originalnota\nota
\let\originalseries\familydefault
\usepackage[color]{patina}
\makeatletter
\@for\pkg:=fontspec,hyperref,newtxmath,pgfplots,xeCJK\do{%
  \@ifpackageloaded{\pkg}{\errmessage{Unexpected package \pkg}}{}}
\ifx\nota\originalnota\else\errmessage{Changed notation}\fi
\ifx\familydefault\originalseries\else\errmessage{Changed type}\fi
\makeatother'''+CHECK,
                  r'''\CheckPatinaColor{patina-reference}{patina-swatch-peacock}
\CheckPatinaColor{patina-target}{patina-swatch-red-ochre}
\CheckPatinaColor{patina-night-reference}{patina-swatch-lake}
\CheckPatinaColor{patina-night-target}{patina-swatch-persimmon}
\nota{Sample}''',cls)
    if installed('tikz.sty'):
        check(engine, 'tikz-palette', r'''
\usepackage{tikz}
\usepackage[color]{patina}
\makeatletter
\@ifpackageloaded{pgfplots}{\errmessage{Unexpected PGFPlots dependency}}{}
\makeatother''', r'\tikz\draw[patina-family-gold] (0,0)--(1,1);')
    if installed('pgfplots.sty'):
        for opts in ('pgfplots', 'theme,pgfplots'):
            check(engine, opts, r'\usepackage['+opts+r']{patina}\pgfplotsset{compat=1.18}',
                  r'''\begin{tikzpicture}
\begin{axis}[patina,colormap name=patina-sequential]
\addplot+[domain=0:1,samples=200] {x};
\end{axis}
\end{tikzpicture}
\begin{tikzpicture}
\begin{axis}[patina,patina marks,colormap name=patina-sequential]
\pgfplotsinvokeforeach{1,...,8}{\addplot coordinates {(0,#1) (1,#1)};}
\end{axis}
\end{tikzpicture}
\begin{tikzpicture}
\begin{axis}[patina night,colormap name=patina-cyclic,axis background/.style={fill=patina-night-paper}]
\addplot+[domain=0:1,samples=200] {x};
\end{axis}
\end{tikzpicture}
\begin{tikzpicture}
\begin{axis}[patina night,patina marks,colormap name=patina-cyclic,axis background/.style={fill=patina-night-paper}]
\pgfplotsinvokeforeach{1,...,8}{\addplot coordinates {(0,#1) (1,#1)};}
\end{axis}
\end{tikzpicture}''')
    if installed('beamer.cls'):
        for theme in ('Madrid', 'moloch', 'metropolis'):
            if not installed('beamertheme'+theme+'.sty'):
                continue
            select = r'\usetheme{'+theme+'}'
            load = r'\usepackage{patina}'
            for pre in (load+select, select+load):
                check(engine, theme, pre+CHECK, FRAME, 'beamer')
        check(engine, 'palette-only',
              r'\usetheme{Madrid}\setbeamercolor{structure}{fg=red}\usepackage[color]{patina}'+CHECK,
              r'\begin{frame}\usebeamercolor{structure}\CheckPatinaColor{structure.fg}{red}OK\end{frame}',
              'beamer')
    if engine == 'xelatex' and installed('moderncv.cls'):
        for style in ('classic', 'banking'):
            if not installed('moderncvstyle' + style + '.sty'):
                continue
            host = r'\name{A}{B}\moderncvstyle[nosymbols]{' + style + '}\n'
            body = r'''\CheckPatinaColor{sectioncolor}{patina-primary}
\CheckPatinaColor{bodyrulecolor}{patina-accent}
\section{Teaching}\cventry{2023}{Course}{University}{}{}{}'''
            for order, preamble in [('after', host + r'\usepackage{patina}'),
                                    ('before', '\\usepackage{patina}\n' + host)]:
                check(engine, 'moderncv-' + style + '-' + order, preamble + CHECK, body, 'moderncv')
            check(engine, 'moderncv-' + style + '-palette', host + r'''
\colorlet{SavedSection}{sectioncolor}
\usepackage[color]{patina}''' + CHECK,
                  r'\CheckPatinaColor{sectioncolor}{SavedSection}Text.', 'moderncv')
    if engine == 'xelatex' and installed('elegantbook.cls'):
        for mode in ('fancy', 'simple'):
            check(engine, 'elegantbook-'+mode, r'\usepackage{patina}'+CHECK, r'''
\CheckPatinaColor{structurecolor}{patina-primary}
\CheckPatinaColor{second}{patina-primary}
\begin{definition}A definition.\end{definition}
\begin{theorem}\CheckPatinaColor{second}{patina-accent}A statement.\end{theorem}
\begin{lemma}\CheckPatinaColor{second}{patina-primary}A lemma.\end{lemma}
\begin{corollary}\CheckPatinaColor{second}{patina-primary}A corollary.\end{corollary}
\begin{proposition}A statement.\end{proposition}
\begin{tcolorbox}[colback=yellow]Independent styling.\end{tcolorbox}''',
                  'elegantbook', 'lang=en,mode='+mode)


    if engine == 'xelatex':
        for cls in ('elegantbook', 'elegantnote'):
            if not installed(cls+'.cls'):
                continue
            # Check the page and text area against this installation's own defaults.
            pre = r'''
\makeatletter
\edef\HostPage{\the\paperwidth,\the\paperheight,\the\textwidth,\the\textheight,
  \the\oddsidemargin,\the\evensidemargin,\the\footskip}
\let\HostSection\section
\let\HostStyle\ps@plain
\makeatother
\usepackage[reading,navigation,paperweight]{patina}
\makeatletter
\AtBeginDocument{\edef\TestPage{\the\paperwidth,\the\paperheight,\the\textwidth,\the\textheight,
  \the\oddsidemargin,\the\evensidemargin,\the\footskip}
  \ifx\HostPage\TestPage\else\errmessage{Changed page layout}\fi
  \ifx\HostStyle\ps@plain\else\errmessage{Changed page style}\fi
  \ifx\HostSection\section\else\errmessage{Changed section format}\fi}
\makeatother'''
            text = r'First page.\newpage Last page.'
            if cls == 'elegantbook':
                text = r'\chapter{One}'+text+r'\chapter{Two}Final.'
            options = 'lang=en,device=pad,math=cm'
            if cls == 'elegantbook':
                options += ',oneside,openany'
            check(engine, cls+'-native', pre, text, cls, options)
            check(engine, cls+'-no-art', pre + r'''
\makeatletter
\ifnum\patina@pages=1\else\errmessage{Lost navigation}\fi
\ifnum\patina@paperweight=0\else\errmessage{Missing mark still active}\fi
\makeatother''', text, cls, options)
            check(engine, cls+'-only-mark-no-art', r'''
\usepackage[paperweight]{patina}
\makeatletter
\ifnum\patina@pages=0\else\errmessage{Unexpected page hooks}\fi
\makeatother''', text, cls, options)


if __name__ == '__main__':
    engines = [cmd for cmd in ENGINES if shutil.which(cmd)]
    if not engines:
        raise SystemExit('Install a LaTeX engine to run these checks.')
    for engine in engines:
        for name, args in CASES.items():
            check(engine, name, *args)
        check_hosts(engine)
        print(f'{engine} passed the base checks and available host tests.')
