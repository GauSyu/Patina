# Patina · 铜华

LaTeX package 1.0.1 (2026-12-18) · GauSyu

Petrol and Copper are the starting point for Patina, a colour system for
scholarly writing, figures and slides. Use the palette, link colours, text
fonts, math fonts or PGFPlots styles independently. Keep your document class.

铜华以墨青与赤铜为主色，为学术写作、插图和演讲提供一套配色。
可以只用色板或链接色，也可以选用正文字体、数学字体和 PGFPlots 样式。
文档结构与版面仍由原文档类决定。

## Getting started · 开始使用

The two runtime files are `patina.sty` and `patina-paperweight.pdf`.
Place both beside the main TeX file or in `tex/latex/patina/` under a local
TEXMF tree. Put the manuals and sources in `doc/latex/patina/`. The style
file contains the complete editable LaTeX code. No extraction step is needed.
Use `kpsewhich patina.sty` to find the active copy and `texdoc patina` to
open the installed guide.

将 `patina.sty` 和 `patina-paperweight.pdf` 一同放在主文件所在目录，
或本地 TEXMF 树下的 `tex/latex/patina/`，将手册和源码放入 `doc/latex/patina/`。
样式文件包含完整的 LaTeX 代码，无需提取。用 `kpsewhich patina.sty` 确认实际加载的版本，
用 `texdoc patina-doc-zh` 查阅已安装的中文手册。

```tex
\documentclass{article}
\usepackage[color]{patina}
\begin{document}
\textcolor{patina-primary}{Outline}
\textcolor{patina-accent}{Detail}
\end{document}
```

Use `\usepackage{patina}` to apply the colour scheme to supported classes.
Use `\usepackage[links]{patina}` to recolour existing `hyperref` links with
`colorlinks` enabled. Load Patina only once.

省略选项时，铜华会为支持的文档类应用配色。论文已启用 `hyperref` 的
`colorlinks` 时，`\usepackage[links]{patina}` 只改链接颜色。每份文档只加载一次。

## Requirements · 运行环境

Use a current LaTeX with pdfLaTeX, XeLaTeX or LuaLaTeX. The palette uses
`xcolor`. The plotting option needs `pgfplots`. Text and math presets draw
on `newtx`, `xcharter` and `mathalpha` with the fonts listed in the manual.
For automatic Chinese font selection use XeLaTeX with `xeCJK`. The
`reading,portable` preset uses Fandol for Chinese. No system fonts are bundled.

可用近期的 pdfLaTeX、XeLaTeX 或 LuaLaTeX。色板依赖 `xcolor`，绘图选项需要
`pgfplots`。字体选项所需的 `newtx`、`xcharter`、`mathalpha` 及相应字体详见手册。
自动选择中文字体需用 XeLaTeX 与 `xeCJK`，`reading,portable` 采用 Fandol 中文字体。
本包不分发系统字体。

The colour paperweight is included as an editable SVG and a ready-to-use
PDF. Keep the PDF with the style file at runtime. A local `paperweight.pdf`
takes precedence for existing projects. To rebuild the graphic with CairoSVG,
run `cairosvg patina-paperweight.svg -o patina-paperweight.pdf`.

本包附带彩色铜鱼镇纸的可编辑 SVG 与可直接使用的 PDF。排版时只需要 PDF。
为兼容已有项目，主文件旁的 `paperweight.pdf` 优先。改动 SVG 后可用上面的
CairoSVG 命令重新生成 PDF。

## Documents · 手册与示例

- English manual · `patina-doc.pdf`
- 中文手册 · `patina-doc-zh.pdf`
- [Example for all three engines](patina-example.tex) · 可用三种引擎编译的示例

Keep the two manual sources together. Run each XeLaTeX command twice to
resolve links. No Python or shell escape is needed.

两份手册共用正文源码。两个 XeLaTeX 命令各运行两遍以生成交叉链接。
无需 Python 或 shell escape。

```text
xelatex patina-doc.tex
xelatex patina-doc-zh.tex
pdflatex patina-example.tex
```

## Licensing · 许可

Copyright © 2026 GauSyu. Package code, colour data, example code and the
LaTeX layout code in the manuals are under the MIT License (`LICENSE-MIT.txt`).
The written guides, original illustrations and colour paperweight (SVG and PDF)
are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
(`LICENSE-CC-BY-4.0.txt`). Credit GauSyu, *Patina*, link the licence and
indicate changes.

宏包代码、配色数据、示例代码和手册的排版代码采用 MIT 许可。
说明文字、原创图示及彩色铜鱼镇纸（SVG 与 PDF）采用 CC BY 4.0。
请署名 GauSyu《铜华 · Patina》，附许可链接并注明改动。

[Project · 项目](https://github.com/GauSyu/Patina) ·
[Issues · 问题反馈](https://github.com/GauSyu/Patina/issues)
