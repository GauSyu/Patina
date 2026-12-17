#!/usr/bin/env python3
"""Create a standalone local project in a fresh directory, without installing anything."""
from pathlib import Path
import argparse
import re
from shutil import copyfile

ROOT = Path(__file__).resolve().parent
# Each reading example has a web entry point and a paginated TeX source.
READING = {'book':'book.html', 'article':'article.html', 'read':'post.html', 'handout':'handout.html'}
ARTICLE_EXAMPLES = {'note': 'read', 'handout': 'handout'}
SCENES = ['book', 'article', 'paper', 'cv', 'talk', 'figure', 'plot', 'web', 'lines', 'scales']
OPTIONS = ['color', 'body', 'math', 'identity']

def tex_project(scene, target, skip):
    src = ROOT/'examples/tex'
    data = (src/(scene+'.tex')).read_text(encoding='utf8')
    # Keep document structure in the example and pass only visual choices to Patina.
    package = re.search(r'\\usepackage\[([^]]+)\]\{patina\}\n', data)
    options = package[1].split(',')
    if scene in READING:
        if 'color' in skip:
            options.extend(['color=false', 'links=false'])
            data = data.replace('lang=cn,', 'lang=cn,color=black,', 1)
        if 'body' in skip:
            data = data.replace('chinesefont=nofont', 'chinesefont=ctexfont', 1)
        if 'identity' in skip:
            options.append('identity=false')
        else:
            art = 'paperweight-mono.pdf' if 'color' in skip else 'paperweight.pdf'
            copyfile(ROOT/'tex'/art, target/'paperweight.pdf')
    elif 'color' in skip and scene != 'paper':
        # The sample drawings still refer to named colours.
        data = data.replace(r'\documentclass',r'\PassOptionsToPackage{gray}{xcolor}'+'\n'+r'\documentclass',1)
    for key, role in [('body','typography'), ('math','math')]:
        if key in skip:
            if scene in READING or scene == 'talk':
                options.append(role+'=false')
            elif role in options:
                options.remove(role)
    if 'body' in skip and scene in ('cv','talk'):
        data = data.replace(package[0], r'\PassOptionsToPackage{no-math}{fontspec}'+'\n'+
                            r'\usepackage{xeCJK}'+'\n'+package[0])
        data = re.sub(r'\\PatinaCJK(?:Head|Label|Quote)\b', '', data)
    if 'math' in skip:
        data = data.replace(',noamsfonts','')
    if 'typography' not in options and 'cjk=false' in options:
        options.remove('cjk=false')
    entry = r'\usepackage['+','.join(options)+']{patina}\n' if options else ''
    if scene in READING and 'color' in skip:
        # The sample drawings still use named strokes and fills.
        entry += (src/'monochrome.tex').read_text(encoding='utf8')
    data = data.replace(package[0], entry)
    names = set(re.findall(r'\\input\{([^}]+)\}',data))
    if options:
        names.add('patina.sty')
    if scene == 'talk':
        names.add('patina-talk.sty')  # Layout commands for this Beamer example.
    for name in sorted(names):
        base = ROOT/'tex' if name.endswith('.sty') else src
        copyfile(base/name, target/name)
    (target/'main.tex').write_text(data,encoding='utf8')
    return 'latexmk ' + ('-pdf' if scene=='paper' else '-xelatex') + ' main.tex'

def site(target,skip):
    omit={'paperweight-mono.svg','patina.css','markdown.css'}
    if 'identity' in skip:
        omit.update(['identity.css','paperweight.svg','favicon.svg','favicon.ico'])
    if 'color' in skip:
        omit.update(['colors.css','tokens.css','scales.css'])
    for part in ['body','math']:
        if part in skip:
            omit.add(part+'.css')
    for path in (ROOT/'web').iterdir():
        if not path.is_file() or path.name in omit or path.suffix not in ['.css','.js','.html','.svg','.ico']:
            continue
        if path.suffix!='.html':
            if path.name=='paperweight.svg' and 'color' in skip:
                copyfile(path.with_name('paperweight-mono.svg'), target/path.name)
            elif path.name=='mirror.svg' and 'color' in skip:
                copyfile(ROOT/'figures'/'mirror-mono.svg',target/path.name)
            else:
                copyfile(path,target/path.name)
            continue
        data=path.read_text(encoding='utf8')
        if 'identity' in skip:
            data=re.sub(r'<div class="paperweight"( id="end")? aria-hidden="true"></div>',
                        lambda m: '<span id="end"></span>' if m.group(1) else '', data)
            data=re.sub(r'<link rel="icon" [^>]*>\n?', '', data)
        for name in omit:
            data=data.replace(f'<link rel="stylesheet" href="{name}">\n','')
        for part,key in [('color','mode'),('body','prose')]:
            if part in skip:
                data=re.sub('<label>[^<]*<select data-setting="'+key+'">.*?</select></label>','',data)
        (target/path.name).write_text(data,encoding='utf8')
    return 'home.html'

def project_guide(shared, scene, fmt, skip, entry):
    lines = [shared.rstrip(), '', '## This project', '']
    if fmt == 'pptx':
        lines.append('Edit `Patina.pptx` using the layouts in `Patina.potx`.')
    elif scene in ('lines', 'scales'):
        lines.append(f'Run `{entry}` with NumPy and Matplotlib 3.7 or newer. Use `patina.py` and keep `patina.json` alongside it.')
        if scene == 'lines':
            lines.append('Choose in order from Petrol, Copper, Violet, Gold, Teal and Carmine. Label plain curves directly. Explicit colours leave the automatic line cycle in place in `p.style()`. In a mixed group use `p.line(i)` or `p.line(i, marks=False)` for every path, keeping the original keys in subsets. Use `markevery` only to space marks on dense curves. Keep all observations.')
        else:
            lines.append('Leave zero on the scale. Use `p.mark_missing(image)` for missing observations and `undefined=` for undefined regions. Hatches adapt to opaque grounds. Pass `mode` for a known final background when exporting transparency. Keep the legend clear of the data.')
    elif scene == 'web' or fmt == 'html':
        lines.append(f'Open `{entry}`. Keep links and assets relative to this folder.')
        if 'color' not in skip:
            lines.append('Use the `--patina-*` properties from `tokens.css` and the theme rules in `colors.css`.')
    else:
        lines.append(f'Edit `main.tex` and build with `{entry}`.')
        if scene == 'plot' and 'color' not in skip:
            lines.append('Use `patina` for plain curves. The sample adds `patina marks` and spaces the marks with `mark repeat`. Label the curves directly.')
        if scene != 'paper' and 'color' not in skip:
            lines.append('Use `patina-primary`, `patina-accent` and `patina-ink` from `patina.sty`. Use `patina-reference` for page links and `patina-target` for short focal details.')
    if scene in READING:
        if scene=='book':
            lines.append('Close each chapter once. Let sections flow within it.')
        else:
            lines.append('Let sections flow. Close the piece once at the end.')
        if fmt=='html':
            lines.append('Give headings stable IDs for links and return visits.')
        elif scene=='book':
            lines.append('Keep the chapter structure and device settings in ElegantBook.')
        else:
            lines.append('Keep the section structure and device settings in ElegantNote.')
        if fmt=='html' and 'identity' not in skip:
            lines.append('Keep the paperweight on the footer rule.')
        if fmt=='pdf':
            lines.append('Keep native Elegant page sizes, headings, counters and page styles. The navigation option adds return links in the left footer.')
            if 'identity' not in skip:
                lines.append('Let latexmk finish all passes. The paperweight option marks spacious portrait endings automatically.')
    if scene == 'talk':
        lines.append('Use the shared 16:9 Opening, Figure, Argument and Question layouts.')
    if scene == 'paper':
        lines.append('Set the class and visual options in main.tex. Edit the manuscript in paper-body.tex. Keep the manuscript monochrome unless colour is requested.')
    if skip:
        omitted = ' '.join(key for key in OPTIONS if key in skip)
        lines.append(f'This project was created with `--without {omitted}`.')
    return '\n'.join(lines) + '\n'

def main():
    ap=argparse.ArgumentParser(description=__doc__, epilog='For reading, choose book for chapters or article for a standalone piece.')
    ap.add_argument('scene',choices=SCENES)
    ap.add_argument('destination',type=Path)
    ap.add_argument('--example', choices=ARTICLE_EXAMPLES, help='Optional starting content for article.')
    ap.add_argument('--format',choices=['html','pdf','beamer','pptx'],help='Book and article default to HTML. PDF creates a TeX source project.')
    ap.add_argument('--without',choices=OPTIONS,nargs='+',default=[],help='Omit layers. Reading examples support color, body, math and identity independently.')
    ap.add_argument('--no-agents',action='store_true',help='Skip the project-specific AGENTS.md guide.')
    args=ap.parse_args()
    scene,target,skip=args.scene,args.destination.expanduser(),set(args.without)
    if args.example and scene!='article':
        ap.error('--example applies only to article.')
    formats={name:['html','pdf'] for name in ('book','article')}
    formats['talk']=['beamer','pptx']
    allowed=formats.get(scene,[None])
    if args.format and args.format not in allowed:
        ap.error('Use html or pdf with book or article. Use beamer or pptx with talk.')
    fmt=args.format or allowed[0]
    sample=ARTICLE_EXAMPLES.get(args.example,scene)
    if skip and (fmt=='pptx' or scene in ('lines','scales')):
        ap.error('For PPTX use the theme editor. For Matplotlib adjust style() in the plotting script.')
    if target.exists() or target.is_symlink():
        ap.error('Choose a new directory. Existing projects are never overwritten.')
    if not args.no_agents:
        # Only the text before the divider travels with a standalone project.
        guide = ROOT/'AGENTS.md'
        if not guide.is_file():
            ap.error('Restore AGENTS.md or use --no-agents.')
        shared, divider, _ = guide.read_text(encoding='utf8').partition('\n---\n')
        if not divider or not shared.strip():
            ap.error('AGENTS.md needs a guide followed by a divider before the library instructions.')
    notices = ('LICENSE.md', 'LICENSES/MIT.txt', 'LICENSES/CC-BY-4.0.txt')
    for file in notices:
        if not (ROOT/file).is_file():
            ap.error(f'Restore {file} from the Patina distribution.')
    target.mkdir(parents=True)
    if scene=='web' or fmt=='html':
        entry=site(target,skip)
        if fmt=='html':
            entry=READING[sample]
    elif fmt=='pptx':
        entry='Patina.pptx'
        for name in (entry,'Patina.potx'):
            copyfile(ROOT/'office'/name,target/name)
    elif scene in ('lines','scales'):
        for name in (scene+'.py','patina.py','patina.json'):
            copyfile(ROOT/'figures'/name,target/name)
        entry='python3 '+scene+'.py'
    else:
        entry=tex_project(sample,target,skip)
    if not args.no_agents:
        (target/'AGENTS.md').write_text(project_guide(shared,scene,fmt,skip,entry),encoding='utf8')
    # Scope these notices to the supplied assets. The author owns the new project.
    (target/'LICENSES').mkdir()
    for file in notices:
        dest = 'LICENSE-Patina.md' if file == 'LICENSE.md' else file
        copyfile(ROOT/file, target/dest)
    print(target.resolve())
    print(entry)
if __name__=='__main__':
    main()
