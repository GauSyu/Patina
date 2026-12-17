"""Render a short Markdown outline in three offline views. Requires Pandoc."""
from pathlib import Path
from html import escape
import subprocess

root = Path(__file__).resolve().parent
md = root / "square.md"
title = escape(next(x[6:].strip() for x in md.read_text(encoding="utf-8").splitlines() if x.startswith("title:")))
body = subprocess.check_output(["pandoc","--mathml","--wrap=none","-f","markdown","-t","html5",str(md)],encoding="utf-8")
views = {"article": "正文", "sheet": "横表", "mindmap": "导图"}
for view, name in views.items():
    links = []
    for key, label in views.items():
        active = ' aria-current="page"' if key==view else ""
        links.append(f'<a href="{key}.html"{active}>{label}</a>')
    mark = '<div class="paperweight" aria-hidden="true"></div>' if view=="article" else ""
    without = '' if mark else ' data-patina-without="identity"'
    page = f'''<!doctype html>
<html lang="zh-CN"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · {name}</title>
<link rel="icon" type="image/svg+xml" href="../favicon.svg">
<link rel="stylesheet" href="../patina.css"><link rel="stylesheet" href="../markdown.css"><link rel="stylesheet" href="example.css">
</head>
<body data-patina="reading"{without}>
<main>
<nav aria-label="读法"><div>{"".join(links)}</div>
<select aria-label="外观"><option value="auto">跟随系统</option><option value="light">日间</option><option value="dark">夜间</option></select></nav>
<h1>{title}</h1>
<article class="patina-md" data-view="{view}">
{body}
</article>
{mark}
<footer><span>铜华　Patina</span><a href="square.md">Markdown</a></footer>
</main>
<script>
const select = document.querySelector("select");
const update = () => {{
  document.body.dataset.mode = select.value;
  for (const link of document.querySelectorAll("nav a")) link.search = select.value==="auto" ? "" : "?mode="+select.value;
}};
const mode = new URLSearchParams(location.search).get("mode");
if (mode === "dark" || mode === "light") select.value = mode;
select.addEventListener("change", update);
update();
</script></body></html>'''
    (root/(view+'.html')).write_text(page,encoding='utf-8')
