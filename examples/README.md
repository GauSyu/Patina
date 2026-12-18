# 样品与用法 · Examples

[铜华 · Patina](../README.md)　[用色规范 · Colour guide](../colour/README.md)　[样品出处与许可 · Credits and licensing](../LICENSE.md)

| 用途 · Use | 入口 · Source | 对照 · Compare |
|---|---|---|
| 日常文稿 · Manuscript | [article](tex/daily.tex) · [amsart](tex/daily-amsart.tex) | [另选字体 · With type](tex/daily-fonts.tex) |
| 论文 · Paper | [只换字体 · Type](tex/paper.tex) | [同时设链接色 · Add link colours](tex/paper-links.tex) |
| 书籍与笔记 · Reading | [样书 · Book](tex/measure-book.tex) · [独立笔记 · Note](tex/shore-note.tex) | [fancy](tex/ford-chapter.tex) · [simple](tex/ford-simple.tex) |
| 横向阅读 · Landscape | [速查单 · Sheet](tex/sheet.tex) · [关系图 · Diagram](tex/map.tex) | [文内插页 · Insert](tex/orientation.tex) |
| 演讲 · Slides | [原有主题 · Host theme](tex/theme-switch.tex) | [Beamer](tex/talk.tex) · [PPTX](../office/Patina.pptx) |
| 简历 · CV | [Classic](tex/cv-classic.tex) · [Banking](tex/cv-banking.tex) | [CurVe](tex/cv-curve.tex) |
| 插图 · Figures | [TikZ](tex/figure.tex) · [PGFPlots](tex/plot.tex) | [Matplotlib](../figures/lines.py) · [色带 · Scales](../figures/scales.py) |
| 网页 · Web | [主页 · Home](../web/home.html) · [博客 · Post](../web/post.html) | [Markdown](../web/markdown/square.md) |

**学术节选 · Excerpts**　[书章 · Chapter](tex/apartments.tex)　[文章 · Article](tex/idempotents.tex)　[速查单 · Sheet](tex/hensel-sheet.tex)　[关系图 · Map](tex/hensel-map.tex)　[演讲 · Talk](tex/ford.tex)　[博客 · Blog](../web/examples/galois.html)

## 运行示例 · Running the examples

从项目根目录运行 `python3 start.py --help` 查看可独立复制的示例。以下命令各新建一个目录，附上许可与英文指引。加 `--no-agents` 可省去指引。

Run `python3 start.py --help` at the repository root to see which examples can be copied into a standalone project. Each command below creates a new directory with the applicable notices and an English agent guide. Use `--no-agents` to omit that guide.

```sh
python3 start.py paper ../paper
python3 start.py book ../book --format pdf
python3 start.py article ../article
python3 start.py talk ../talk --format pptx
python3 start.py web ../site
```

如需直接编译表中的 TeX 样品，将 [tex](tex/) 里的文件复制到空目录，再把 [样式目录](../tex/) 第一层的 `.sty` 与 `.pdf` 一并放入。按各主文件首行选用 `latexmk -pdf`、`latexmk -xelatex` 或 `latexmk -lualatex`。样书先编译 `cover.tex`，再编译 `measure-book.tex`，另需 Biber 与 MakeIndex。浏览网页样品时保留原有目录结构。

To compile a TeX example directly, copy the files in [this example folder](tex/) into an empty directory together with the `.sty` and `.pdf` files at the top level of the [style folder](../tex/). The first line of each main file identifies the engine. Use `latexmk -pdf`, `latexmk -xelatex` or `latexmk -lualatex`. For the book, compile `cover.tex` before `measure-book.tex`. Biber and MakeIndex are also required. Keep the supplied folder structure when opening web examples locally.

## 按需组合 · Combining options

每份文档只加载一次 [patina.sty](../tex/patina.sty)。不写选项时自动应用铜华配色，保留原来的字体、版式与编号。只取色值时用 `[color]`。网页引入一次 [patina.css](../web/patina.css)，在所选容器的 `data-patina` 中用空格分隔各项。

Load [patina.sty](../tex/patina.sty) once. With no options Patina applies the colour scheme and keeps the existing fonts, layout and numbering. For named colours alone use `[color]`. On the web, load [patina.css](../web/patina.css) once and list the roles on a container, separated by spaces.

| 选项 · Option | 作用 · Effect |
|---|---|
| `theme` | 应用配色和链接色。LaTeX 默认启用，网页在所选容器上启用 · Apply colours and links by default in LaTeX or on the selected HTML container |
| `links` | 已有链接的颜色 · Colour existing links |
| `color` | 只提供 LaTeX 命名色或 CSS 变量，保留原稿外观 · Expose colour names in LaTeX or CSS variables on the web, preserving the host styles |
| `typography` | 正文与标题 · Text and headings |
| `math` | 数学字体命令与原生 MathML，记号由作者选择 · Math alphabets and native MathML, with notation left to the author |
| `identity` | 手动放置镇纸 · Manual paperweight command |
| `navigation` | 在原生 Elegant 页脚左侧加入回链 · Add a return link in the left footer of an Elegant document |
| `paperweight` | 在原生 Elegant 的章末或篇末按余白自动放置镇纸 · Automatic mark on suitable Elegant end pages |
| `pgfplots` | 加载 PGFPlots，提供色板、绘图循环与色带 · Load PGFPlots with the palette, plot cycle and scales |

`reading` 在默认配色上加入正文、数学字体和镇纸命令，设置屏读纸色和墨色。用 `standalone` 生成独立插图时保留透明背景。`projection` 在默认配色上加入投影用的正文和数学字体。两者都保留原有的章节、分页与页眉页脚。可以逐项关闭。

`reading` adds text and math fonts, the paperweight command, reading ground and ink to the default scheme. Figures built with `standalone` keep a transparent background. `projection` adds projection typography and math fonts to the default colours. Both leave sectioning, pagination, headers and footers to the host. Each role can be disabled.

```tex
\usepackage[reading,math=false,cjk=false]{patina}
```

```html
<link rel="stylesheet" href="web/patina.css">
<article data-patina="reading" data-patina-without="math identity">…</article>
```

若网页只给已有的图线取色，在容器写 `data-patina="color"`，在图线样式中用 `stroke: var(--patina-peer-petrol)`。`color links` 只额外设置已有链接的颜色。原来用 `color` 设置整页配色的页面，改用 `data-patina="theme"`。若要保留网站自己的链接色，再加 `data-patina-without="links"`。

For a stroke on an existing page, set `data-patina="color"` on the container and use `stroke: var(--patina-peer-petrol)`. Add `links` to colour existing links. If a page relied on `color` to paint the whole container, switch to `data-patina="theme"`. Add `data-patina-without="links"` to keep the host link colours.

网页色彩默认跟随系统，也可在同一容器设置 `data-mode="light"` 或 `data-mode="dark"`。单用 `links` 时沿用容器的 `color-scheme`。

Web colours follow the system unless the same container specifies `data-mode="light"` or `data-mode="dark"`. Links used alone follow the host's `color-scheme`.

## 论文与链接 · Manuscripts and links

已有论文若用 `hyperref` 的 `colorlinks`，将 `patina.sty` 放到主文件旁，再加下面一行即可。文档类、引文格式、字体和版面都由原稿决定。[查看示例源码](tex/paper-links.tex)

For a paper using `hyperref` with `colorlinks`, copy `patina.sty` beside the main file and add this line. Your class, citations, fonts and layout stay in place. [See the example source](tex/paper-links.tex)

```tex
\usepackage[links]{patina}
```

论文只换正文和数学字体，用 `\usepackage[typography,math]{patina}`。如需同时设置已有彩色链接，用 `\usepackage[links,typography,math]{patina}`。原稿若已统一管理颜色，只取色板即可。[日常文稿](tex/daily-body.tex)把链接和 `\nota` 对应到两个色名，命令与点击范围仍由原稿定义。

Use `\usepackage[typography,math]{patina}` for text and math fonts alone, or `\usepackage[links,typography,math]{patina}` to colour existing links as well. If your manuscript already manages colours, import the palette alone. The [article example](tex/daily-body.tex) assigns colours to its own links and `\nota` without changing the commands.

```tex
\usepackage[color]{patina}
\colorlet{LinkColor}{patina-reference}
\colorlet{NotaColor}{patina-target}
```

### LaTeX 与 xcolor · LaTeX and xcolor

`color` 复用已有的 `xcolor`，缺少时按默认选项加载。色名以 `patina-` 开头，用 `\providecolor` 保留文档中已有的同名定义。下例保留 `table` 和 `dvipsnames`。链接取行内引用色，图形填充取墨青系衬面。

`color` reuses the host's `xcolor` or loads it with its defaults. Names begin with `patina-` and use `\providecolor` so earlier definitions win. The example keeps `table` and `dvipsnames`, uses the reference role for links and assigns the Petrol field to a drawing.

```tex
\usepackage[table,dvipsnames]{xcolor}
\usepackage[color,links]{patina}
\colorlet{diagramfill}{patina-family-petrol-field}
```

`patina-swatch-peacock` 固定指孔雀青。`patina-reference` 用于浅底引用，深底对应 `patina-night-reference`。衬面上的引用用 `patina-field-reference` 或 `patina-night-field-reference`，保留原有的下划线等线索。网页中相同用途的变量以 `--patina-` 开头，随所选模式变化。

`patina-swatch-peacock` always means Peacock. Use `patina-reference` on a light page or `patina-night-reference` on a dark one. Over a field, use `patina-field-reference` or `patina-night-field-reference` and keep cues such as underlines. On the web, role variables begin with `--patina-` and adapt to the selected mode.

若文档类已经加载 `xcolor`，可在 `\documentclass` 之前用 `\PassOptionsToPackage{table,dvipsnames}{xcolor}`。只加载过 `color` 时，选择铜华的 `color` 仍会引入 `xcolor`。

If the class loads `xcolor`, put `\PassOptionsToPackage{table,dvipsnames}{xcolor}` before `\documentclass`. With only the basic `color` package present, Patina's `color` option still loads `xcolor`.

单用 `links` 时，铜华只向 `hyperref` 提供孔雀青的 RGB 值。两者先后均可。铜华不加载 `hyperref` 或 `xcolor`，也不打开 `colorlinks`。`hidelinks` 继续有效。需要单独调整网址颜色时，在两者加载后使用 `\hypersetup{urlcolor=...}`。

On its own, `links` supplies an RGB value to `hyperref` in either load order. It loads neither `hyperref` nor `xcolor` and leaves `colorlinks` and `hidelinks` to the document. To change just the URL colour, use `\hypersetup{urlcolor=...}` after both packages.

## 书籍与笔记 · Books and notes

![书中附录与独立笔记 · The same text in a book and a note](elegant-comparison.png)

**书按章读，文章按篇读。** 一组讲义如果分成若干讲，每一讲可写成一章。一篇文章围绕同一个问题展开，各节自然接排。长文也可沿用原文档类。教材、讲义和笔记都能采用这两种结构。

**A book closes each chapter. An article closes once.** Each lesson in a course can form a chapter. An article can follow a single question across several sections, keeping the same document class as it grows. Choose either structure for teaching materials or notes.

| 用途 · Use | PDF 文档类 · Class | 换页与收尾 · Closing marks |
|---|---|---|
| `book` | [ElegantBook](https://ctan.org/pkg/elegantbook) · `device=pad` | 每章从下个可用页开始。 / Start chapters on the next available page. |
| `article` | [ElegantNote](https://ctan.org/pkg/elegantnote) · `device=pad` | 各节接排。 / Keep sections in flow. |

**TeX**　样品使用 XeLaTeX、ElegantBook 4.7 和 ElegantNote 2.70。把 [patina.sty](../tex/patina.sty) 放在主文件旁即可。下面的中文示例把中文字体和数学字体交给铜华，因此选 `chinesefont=nofont,math=cm`。只用配色时保留原稿的字体设置。

**TeX**　The examples use XeLaTeX, ElegantBook 4.7 and ElegantNote 2.70. Place [patina.sty](../tex/patina.sty) beside the main file. The Chinese examples use `chinesefont=nofont,math=cm` to delegate those fonts to Patina. Keep the host font options when selecting only colours.

保留原生文档类。两份样品都选 `device=pad`。在这里使用的版本中，ElegantBook 的纸幅为 7.5 × 10 英寸，ElegantNote 为 6 × 8 英寸。纸幅、版心、标题、行距、目录、编号与分页均由文档类决定。

Keep the native class. With `device=pad` the editions used here give ElegantBook a 7.5 × 10 inch page and ElegantNote a 6 × 8 inch page. Each class controls the text area, headings, spacing, contents, numbering and page breaks.

```tex
\documentclass[12pt,lang=cn,device=pad,chinesefont=nofont,math=cm]{elegantnote}
\usepackage[reading,navigation,paperweight]{patina}
```

把首行的 `elegantnote` 换成 `elegantbook` 即可分章。样书另选 `oneside,openany`，让新章从下个可用页开始。已有书稿按原样保留单双面及章首奇偶页设置。

Change `elegantnote` to `elegantbook` for chapters. The example adds `oneside,openany` to start a new chapter on the next available page. Retain the sidedness and chapter-opening policy of an existing work.

| 用法 · Import | 效果 · Effect |
|---|---|
| `\usepackage{patina}` | 沿用原来字体和版式，给文档类已有的颜色角色换色。 / Recolour native roles with the existing type and layout. |
| `\usepackage[reading]{patina}` | 加入阅读字体、纸色和墨色。 / Add reading type, ground and ink. |
| `navigation` | 章首页链接到已有目录，后续页回章首或篇首。 / Link chapter openings to an existing contents page and later pages to the chapter or note opening. |
| `paperweight` | 在有余白的竖版末页自动放镇纸。 / Place the mark on a spacious final portrait page. |
| `identity` | 提供手动放置命令 `\PatinaPaperweight`。 / Provide the manual placement command. |

`navigation` 和 `paperweight` 都可单独使用，也可以加到 `reading`。原稿已在左页脚排有内容时，省去 `navigation`。完整安装使用 `patina-paperweight.pdf`。从仓库直接复制文件时，将 [paperweight.pdf](../tex/paperweight.pdf) 放在主文件旁。用 `latexmk -xelatex` 编译到引用稳定。每个编号章（包括编号附录）收尾一次，独立笔记只在篇末收尾。镇纸宽为正文区的 30%，底面贴在正文区下沿的细线上。末页排满、带脚注或页底浮图时省去镇纸。横页、空白页和局部编译（`\includeonly`）也省去镇纸。

Use `navigation` or `paperweight` alone or alongside `reading`. Omit `navigation` if your left footer is in use. A full installation includes `patina-paperweight.pdf`. If copying files from this repository, place [paperweight.pdf](../tex/paperweight.pdf) beside the main file. Let `latexmk -xelatex` finish all passes. Each numbered chapter, including an appendix, closes once. A standalone note closes only at its end. The mark spans 30% of the text width and rests on a rule at the bottom of the text area. Full pages, footnotes, bottom floats, landscape pages, blank pages and partial builds (`\includeonly`) suppress the mark.

**网页 · Web**　[网页文章](../web/article.html#pond)可连续滚动，也可直接链接到一节。镇纸居中压在页脚线上，PDF 与大屏网页宽度为线长的 **30%**，手机网页为 **三分之一**。投稿稿件省去镇纸。

The [web article](../web/article.html#pond) scrolls continuously and supports links to individual sections. The paperweight sits on the footer rule at **30%** of its width in PDFs and on larger screens, or **one third** on phones. Submission manuscripts omit the mark.

纸有明暗，铜有本色。日间与夜间共用同一枚[铜鱼镇纸](../web/paperweight.svg)。[标签图标](../web/favicon.svg)只取露铜的一鳞，随系统外观调整配色，另备 [ICO](../web/favicon.ico) 格式。

The page changes with the light. The [paperweight](../web/paperweight.svg) keeps its colours. The [favicon](../web/favicon.svg) shows a single worn scale and follows the system theme, with an [ICO](../web/favicon.ico) fallback.

## 演讲与其他文档类 · Slides and host classes

```tex
\documentclass[aspectratio=169]{beamer}
\usetheme[progressbar=frametitle]{moloch}
\usepackage{patina}
```

![同一页讲稿在六种 Beamer 主题下的呈现 · One frame in six themes](theme-switch-compare.png)

[单页源码 · Single frame](tex/theme-switch.tex)　[配套演讲版式 · Paired layouts](../tex/patina-talk.sty)

用 LuaLaTeX 编译这一页，只改 `\usetheme{moloch}` 中的主题名即可。其余五种为 `SimplePlus`、`Arguelles`、`focus`、`durham` 和 `metropolis`。换主题时请使用新的输出目录。

Compile the single frame with LuaLaTeX. Change only `moloch` in `\usetheme{moloch}` to `SimplePlus`, `Arguelles`, `focus`, `durham` or `metropolis`. Use a fresh output directory for each theme.

**Beamer**　原主题决定标题位置、导航、页脚和区块形状。铜华在导言区结束后设置标准颜色角色。墨青用于结构，赤铜用于 `\alert` 和进度线。原来无底色的区块保持透明。要单独调整一项，可用 `\AtBeginDocument{\setbeamercolor{alerted text}{fg=...}}`。主题自行绘制的图片或写死的颜色可能保留原样。

The Beamer theme keeps its headings, navigation, footers and block shapes. Patina sets standard colour roles at the end of the preamble. Petrol marks structure and copper highlights `\alert` and progress lines. Transparent blocks stay transparent. Apply local overrides with `\AtBeginDocument{\setbeamercolor{alerted text}{fg=...}}`. Artwork and colours hard-coded by a theme may retain their original appearance.

```tex
\documentclass[mode=fancy]{elegantbook}
\usepackage{patina}
```

**ElegantBook**　`fancy` 沿用原有 `tcolorbox`。Definition 的雾青题签配铁青字。Theorem 的赤铜题签和 Lemma、Corollary、Proposition 的墨青题签都用纸白字。`simple` 保留素字标题和相同的主次关系。独立定义的框保留各自的设置。ElegantNote 的结构色为墨青。

In ElegantBook's `fancy` mode the existing `tcolorbox` styles carry the colours. Definitions use Iron on Mist. Theorems use Paper White on Copper. Lemmas, corollaries and propositions use Paper White on Petrol. The `simple` mode keeps plain headings with the same emphasis. Custom boxes retain their settings. ElegantNote uses Petrol for structure.

只需色板或链接时分别使用 `[color]` 或 `[links]`。与其他功能组合时显式写出 `theme`。例如 `[theme,pgfplots]` 同时使用铜华配色和 PGFPlots 样式。`[theme,links=false]` 省去铜华对 `hyperref` 的直接设置。

Use `[color]` for the palette alone or `[links]` for link colours alone. Include `theme` explicitly when combining the scheme with other roles. For example, `[theme,pgfplots]` adds PGFPlots styles, while `[theme,links=false]` leaves the `hyperref` settings alone.

**简历 · CV**　[Classic](tex/cv-classic.tex) 与 [Banking](tex/cv-banking.tex) 在 `\moderncvstyle` 后加载 `\usepackage[theme,typography]{patina}`。保留原字体可只写 `\usepackage{patina}`。[CurVe](tex/cv-curve.tex) 通过自身的 `\rubricfont`、`\keyfont` 和 `\prefix` 使用命名色。

[Classic](tex/cv-classic.tex) and [Banking](tex/cv-banking.tex) load `\usepackage[theme,typography]{patina}` after `\moderncvstyle`. Use `\usepackage{patina}` to keep the original type. [CurVe](tex/cv-curve.tex) applies named colours through its own `\rubricfont`, `\keyfont` and `\prefix` commands.

**TikZ 与 PGFPlots**　普通 TikZ 插图加载 `tikz` 和 `\usepackage[color]{patina}` 即可。绘制坐标图时用 `\usepackage[pgfplots]{patina}`，在需要铜华样式的坐标图上写 `\begin{axis}[patina]`。参见[绘图示例](tex/plot.tex)。

For a TikZ drawing, load `tikz` and `\usepackage[color]{patina}`. For plots, use `\usepackage[pgfplots]{patina}` and select `\begin{axis}[patina]` on the axes you want to style. See the [plot example](tex/plot.tex).

## 网站与博客 · Web

### 一份 Markdown，三种读法 · One Markdown source, three views

在博客或笔记的 HTML 中先加载 [patina.css](../web/patina.css)，再加载 [markdown.css](../web/markdown.css)。将渲染后的内容放在下面的 `article` 中，按需把 `article` 视图改成 `sheet` 或 `mindmap`。只有带 `patina-md` 的内容采用这组排版。

Load [patina.css](../web/patina.css) followed by [markdown.css](../web/markdown.css) in the blog or note. Put the rendered HTML inside the article and choose `article`, `sheet` or `mindmap`. The Markdown rules apply only to the marked block.

```html
<main data-patina="reading">
  <article class="patina-md" data-view="article">…</article>
</main>
```

[横表](../web/markdown/sheet.html)与[导图](../web/markdown/mindmap.html)读取二级标题下的嵌套列表。横表每一列放一项，三条子目按行对齐。窄屏可横向翻看。修改 [square.md](../web/markdown/square.md) 后，从项目根目录运行 `python3 web/markdown/build.py`，用 Pandoc 生成三页。阅读现成页面无需安装 Pandoc。

The [sheet](../web/markdown/sheet.html) and [mind map](../web/markdown/mindmap.html) use a nested list under a level-two heading. Each item occupies one column, with three aligned rows. Scroll horizontally on narrow screens. After editing [square.md](../web/markdown/square.md), run `python3 web/markdown/build.py` from the project root. Only rebuilding requires Pandoc.

**网页衬面 · Tinted surfaces**

在 `reading` 或 `projection` 区域内，`aside` 自动采用轻衬。自定义卡片可用 `class="wash"` 同时取得底色和字色。已有底色属于六族衬面时，加 `class="field"` 只切换字色与线色。嵌套的 `class="plate"` 恢复纸面用色。单用 `color` 时，这些类只切换颜色变量。用 `theme` 时，`wash` 与 `plate` 也设置背景，普通 `aside` 的背景仍由网站决定。

In a `reading` or `projection` region, an `aside` takes the gentle tint. Use `class="wash"` for a tinted card with matching text. Use `class="field"` on an existing family field to change only the foreground roles. A nested `class="plate"` restores the paper colours. With `color` alone these classes only remap variables. With `theme`, `wash` and `plate` also set backgrounds and the host keeps control of ordinary asides.

链接随所在表面取色。完整的网页阅读和演示样式给行内链接加下划线，导航和按钮沿用各自的样式。单用 `links` 时，保留宿主的标记和 `color-scheme`。衬面内尤其要检查链接是否容易辨认。

Inline links follow the local surface. The reading and projection styles underline them, leaving navigation and buttons to their own styles. Using `links` alone preserves the host cues and `color-scheme`. Check link visibility on tinted fields in particular.

## 学术插图 · Figures

![六条曲线，以直标和点形区分 · Six labelled curves](../figures/lines.png)

[深底样张 · Dark canvas](../figures/lines-night.png)

为两到六个对象首次分色时，按 **墨青、赤铜、堇紫、暗金、青绿、胭脂** 的次序取前几族。选定后，局部图沿用原来的分配。例如只摘出第三、第五组时，线色仍取 `p.color("violet", "peer")` 和 `p.color("teal", "peer")`。日间第二、三组取栗棕、鸢尾紫，夜间取浅铜、藤紫。第七、第八组复用前两色，需直标或分图。

For a new group of two to six categories, start with **Petrol, Copper, Violet, Gold, Teal and Carmine** in that order. Stop at the number of categories. A panel showing only groups three and five keeps their colours with `p.color("violet", "peer")` and `p.color("teal", "peer")`. The second and third strokes use Chestnut and Iris by day, Pale Copper and Wisteria by night. Label slots seven and eight directly or split the figure as they repeat the first two colours.

**给已有图换色**　单条线只加 `color=p.color(1)`。要给新建的坐标区换一组循环色，在 `with p.style(plate=False):` 内创建坐标区。保留原有底色、字体、线型、点形和透明度。深底加 `mode="night"`。已有的坐标区可直接用 `artist.set_color(p.color(1))`。

**Recolouring an existing plot** Pass `color=p.color(1)` for a single stroke, or use `artist.set_color(p.color(1))` on an existing line. Create axes inside `with p.style(plate=False):` to recolour the cycle while keeping the host background, fonts, line styles, markers and opacity. Add `mode="night"` for a dark ground.

**连续曲线**　在 `with p.style():` 内创建画布并调用 `ax.plot(x, y)`。PGFPlots 用 `[patina]` 或 `[patina night]`。两者都按六色循环画等宽实线，默认不加标记。请在曲线旁直接标名。

**Continuous curves** Create the axes and call `ax.plot(x, y)` inside `with p.style():`. In PGFPlots use `[patina]` or `[patina night]`. Both cycle through six colours with equal-width solid lines and no automatic markers. Label each curve directly.

**带标记的线**　当曲线交叉、灰度下难以追踪时，用 `ax.plot(x, y, **p.line(2))`。密集曲线可加 `markevery=.14`。PGFPlots 用 `[patina,patina marks]` 或 `[patina night,patina marks]`，需要时用 `\addplot+[mark repeat=5]` 每五个采样点标记一次。标记若代表实际观测，请保留每一点。

**Marked lines** When curves cross or become hard to follow in grayscale, use `ax.plot(x, y, **p.line(2))`. Add `markevery=.14` for dense curves. In PGFPlots use `[patina,patina marks]` or `[patina night,patina marks]`. To mark every fifth sample use `\addplot+[mark repeat=5]`. Keep every marker when it represents an observation.

散点用 `ax.scatter(x, y, s=size, **p.point(2))`。区域用 `ax.barh(y, width, **p.region(2))`，各组共用轻衬，以并列色描边。区内文字用 `p.roles()["field-ink"]`。需要同族衬面时可选 `p.region(2, family_fill=True)`，配 `p.color(2, "on-field")`。

Use `ax.scatter(x, y, s=size, **p.point(2))` for points. For areas, `ax.barh(y, width, **p.region(2))` pairs a common tint with a peer outline. Use `p.roles()["field-ink"]` for labels inside. To use a family field, pair `p.region(2, family_fill=True)` with `p.color(2, "on-field")`.

**自动或指定组号**　在 `p.style()` 中，只有未指定颜色的 `ax.plot` 才会依次取色。`p.line(i)`、`color=p.color(i)` 和其他显式颜色都保留自动循环的当前位置。若先画 `p.line(1)` 再让下一条线自动取色，两条线都会取第一色。`markersize` 只控制点径。

**Automatic or keyed colours** In `p.style()` only a call to `ax.plot` without a colour takes the next automatic stroke. With `p.line(i)`, `color=p.color(i)` or any explicit colour the cycle stays in place. If you start with `p.line(1)` and let the next line take an automatic colour, both use the first stroke. Changing `markersize` affects only marker size.

**局部图和混合标记**　散点和曲线可以各自计数。只画部分组、改变顺序、混用点线或给部分曲线加标记时，每项都指定原组号。下例只画 C 和 E。PGFPlots 可直接取 `patina-peer-violet` 和 `patina-peer-teal`。

**Subsets and mixed marks** Lines and scatter points can have separate cycles. Key every item when filtering, reordering, mixing points and curves or marking only some paths. The example keeps C and E from a larger group. In PGFPlots use `patina-peer-violet` and `patina-peer-teal`.

```python
ax.plot(x, y_c, **p.line(3, marks=False))
ax.plot(x, y_e, markersize=6, markevery=.14, **p.line(5))
```

若三组各有两种状态，先按组取色与点形，再给每组套用相同的两种线型。下例中 `ys` 每项包含两条曲线的数据。跨图沿用组名和标记。

For three groups in two states, keep each group's colour and marker and apply the same two line styles to every group. Each pair in `ys` supplies two series. Carry group names and markers across figures.

```python
import patina as p

for group, pair in enumerate(ys, 1):
    for state, values in zip(("-", "--"), pair):
        ax.plot(x, values, markevery=.14, **p.line(group, linestyle=state))
```

在 LaTeX 中，`patina-peer-petrol` 和 `patina-peer-copper` 是前两条并列线的颜色。CSS 变量在同名之前加 `--`。Matplotlib 中用 `p.line(1)` 和 `p.line(2)` 取得带标记的实线。

For the first two peer strokes, use `patina-peer-petrol` and `patina-peer-copper` in LaTeX. Prefix the same names with `--` in CSS. In Matplotlib, `p.line(1)` and `p.line(2)` give solid lines with markers.

纸面上的第三组直标用 `patina-peer-violet`，普通堇紫标注用 `patina-family-violet`。Office 主题色用于页面和组件，图内分组按并列表选色。铺底时配用衬面与衬面字，实底题签用常规前景铺底，再用实底字。深底图里，烟青或豆沙色线穿过栗棕衬面时，加一圈瓷白细边。可在[用色规范](../colour/guide.html)里逐一试看。

Use `patina-peer-violet` for a direct label on the third series and `patina-family-violet` for ordinary Violet labels. In Office, use theme colours for slide elements and the peer table for chart series. Pair a field with its field text. For a solid tab, use the foreground as the fill with its solid label. On a dark surface, outline Smoke and Dusty Rose strokes in Porcelain where they cross Chestnut. Try the combinations in the [guide](../colour/guide.html).

Matplotlib 用 `p.line("violet", focus=True)` 加粗原有的堇紫线。用 `p.style(mode="night")` 选择深色画布，在这个范围内 `p.color("violet", "field")` 取深底衬面。白底图即使嵌在深色页面里也保留浅底配色。

In Matplotlib, `p.line("violet", focus=True)` adds weight without changing the series colour. In a `p.style(mode="night")` context, `p.color("violet", "field")` selects the field for a dark canvas. Keep the light palette for a white figure embedded on a dark page.

画布连同坐标轴外侧都为深底时，PGFPlots 选 `[patina night]`，Matplotlib 选 `p.style(mode="night")`。普通纸面用 `[patina]` 和 `p.style()`。两端共用同一组色族和点形。PGFPlots 保留文档的页面底色。

On a dark canvas that extends beyond the axes, use `[patina night]` in PGFPlots or `p.style(mode="night")` in Matplotlib. For light paper use `[patina]` or `p.style()`. Both implementations share families and markers. PGFPlots leaves the document background intact.

| 表达什么 · Reading task | 色带 · Scale | 辅助标记 · Additional cues |
|---|---|---|
| 数值高低 · Magnitude | `sequential` | 等值线与读数 · Labelled contours |
| 相对参考值的偏差 · Deviation | `diverging` | 标出参考值和正负号 · Label the centre and signs |
| 周期位置 · Phase | `cyclic` | 标出零点与刻度 · Mark the origin and intervals |

运行 `python3 start.py scales ../my-figures`，在新目录执行 `python3 scales.py`。在 Matplotlib 中用 `import patina as p` 和 `p.cmap("diverging")`，用 `TwoSlopeNorm` 将参考值放在色带中央。灰度下两端同色，保留正负标记。

Run `python3 start.py scales ../my-figures`, then `python3 scales.py` in the new folder. In Matplotlib, use `import patina as p` and `p.cmap("diverging")` with `TwoSlopeNorm` to centre the scale on a reference value. Keep the sign labels because the endpoints coincide in grayscale.

周期量用 `p.cmap("cyclic")`。把一整周映射到色带的两端，固定跨图范围，标清起点和方向。以角度为例，用 `vmin=0, vmax=360`，即使图中只出现了部分角度也保留这一范围。

Use `p.cmap("cyclic")` for periodic values. Map one full turn to the scale and keep the same limits across panels. For degrees use `vmin=0, vmax=360` even when the data span only part of a turn. Label the origin and direction.

缺测和未定义的格子先用掩码或 `NaN` 标出，零照常参与着色。浅底用 `with p.style():`，深底用 `with p.style(mode="night"):`，在相应的范围内创建画布和色带。`p.cmap` 默认在浅底用墨黑、深底用暗金表示无效值，可用 `bad=` 覆盖。下例中两个掩码与二维数组 `z` 同形，只能选取无效格，且互不重叠。

Use a mask or `NaN` for invalid cells and keep zero on the scale. Create the axes and colour scale inside `with p.style():` or `with p.style(mode="night"):`. The fallback in `p.cmap` is Ink by day and Old Gold by night. Override it with `bad=`. Here both masks match the shape of the two-dimensional array `z`, select only invalid cells and never overlap.

```python
image = ax.imshow(z, cmap=p.cmap("sequential"), interpolation="nearest")
keys = p.mark_missing(image, undefined=undefined_mask, outside=outside_mask)
if keys:
    ax.legend(handles=keys)
```

斜纹表示缺测，交叉纹表示未定义，范围外透明。若只有缺测，用 `p.mark_missing(image)`。可在退出 `p.style()` 后补纹。

Hatch missing observations diagonally, crosshatch undefined cells and leave the exterior clear. For missing observations alone, use `p.mark_missing(image)`. You can add patterns after leaving `p.style()`.

| 补纹时的底色 · Background when adding patterns | `mark_missing` 的选择 · Hatch pair |
|---|---|
| 指定 `mode="day"` 或 `mode="night"` · Explicit mode | 以指定值为准 · Always use the requested pair |
| 铜华纸面 · Patina paper | 浅页纸白纹配墨黑底，深页瓷白纹配暗金底 · Paper White on Ink by day, Porcelain on Old Gold by night |
| 自定义不透明底 · Custom opaque ground | 比较墨黑、暗金与底色的对比度，采用对比度更高的一组 · Use the pair whose fill has greater contrast against the ground |
| 透明或半透明底 · Transparent or translucent ground | 沿用调用时的模式，默认浅色 · Use the active style, day by default |

`ax.set_axis_off()` 隐藏坐标区底色时，按整张图的底色选择。若透明图最终要落在深底上，可显式调用 `p.mark_missing(image, mode="night")`。自动判断只用于补纹，`p.cmap()` 单独使用时仍按创建时的模式取缺测色。

When `ax.set_axis_off()` hides the axes background, Patina checks the figure background. For a transparent image destined for a dark page, call `p.mark_missing(image, mode="night")`. Only hatching inspects the ground. A standalone `p.cmap()` keeps the missing colour chosen at creation.

[交互预览 · Explore](../colour/scales.html) · [CSS](../web/patina.css) `var(--patina-sequential)` · [PGFPlots](../tex/patina.sty) `colormap name=patina-sequential` · [Matplotlib](../figures/scales.py)

## 字体与标识 · Type and identity

**按需选用 · Selecting modules**　阅读示例和网站的 `--without` 接受 `color`、`body`、`math`、`identity`，可以组合使用。省去 `identity` 时，网页保留页脚链接，PDF 保留分页和导航。仅省去 `color` 时，插图和镇纸使用灰度稿。文档类仍可给习题符号等元素着色，网页标签图标仍随系统外观变化。

Use any combination of `color`, `body`, `math` and `identity` with `--without` in reading and website starters. Omitting `identity` keeps the footer links and page navigation. Omitting only `color` gives diagrams and the paperweight a grayscale treatment while the site icon still follows the system appearance. The host class may retain colours such as those of exercise symbols.

**字体 · Type**　`reading` 搭配 XCharter 与 NewTX Charter。普通 `typography,math` 搭配 Termes X 与 NewTX。在 Elegant 示例中使用 `math=cm` 让铜华选择数学字体。已有 `unicode-math`、`newtxmath`、`mathalpha` 或 `eulervm` 时，铜华保留原有数学字体配置。其他数学字体方案可用 `math=false`。XeLaTeX 下 `typography` 默认包含中文，`cjk=false` 保留原有中文字体，单用 `cjk` 只设置中文。

`reading` pairs XCharter with NewTX Charter. The plain `typography,math` combination pairs Termes X with NewTX. The Elegant examples use `math=cm` to let Patina choose math fonts. Existing `unicode-math`, `newtxmath`, `mathalpha` or `eulervm` setups take priority. For other math setups use `math=false`. With XeLaTeX, `typography` includes Chinese by default. Use `cjk=false` to retain the current Chinese faces or `cjk` alone to set only those faces.

**镇纸 · Paperweight**　启用 `identity` 后，在所需位置写 `\PatinaPaperweight`。主文件旁的 [paperweight.pdf](../tex/paperweight.pdf) 优先于发行包的图稿。两者都找不到时只警告一次，省去图稿。网页将 [paperweight.svg](../web/paperweight.svg) 与样式表放在一起，在[篇末](../web/post.html#end)放置 `<div class="paperweight" aria-hidden="true"></div>`。位置由文档决定。

With `identity`, use `\PatinaPaperweight` where needed. A local [paperweight.pdf](../tex/paperweight.pdf) takes precedence over the installed artwork. If neither file is present, Patina warns once and skips the mark. On the web, keep [paperweight.svg](../web/paperweight.svg) beside the stylesheet and insert `<div class="paperweight" aria-hidden="true"></div>` at the [end of the article](../web/post.html#end). The document controls placement.

### 中文字体与阅读距离 · Chinese type by viewing distance

一份讲义在手机、平板和电脑上共用一组字。切换网页与 PDF、调整窗口或开关夜间模式，中文字体的分工保持不变。投影时沿用标题与图注的字族，只把中文正文换为冬青黑。

The same text uses one set of Chinese faces on phones, tablets and computers, in both HTML and PDF. Resizing and theme changes preserve the chosen families. For projection, the Chinese body switches to the same sans used for labels.

| 阅读载体 · Medium | 正文 · Body | 标题 · Headings | 图注与导航 · Labels |
|---|---|---|---|
| 个人屏读 · Web and reading PDFs | 宋体-简 · Songti SC Regular | 冬青黑 · Hiragino Sans GB W6 | 冬青黑 W3 |
| 投影 · Beamer and PPTX | 冬青黑 · Hiragino Sans GB W3 | 冬青黑 W6 | 冬青黑 W3 |

短引文可单独用楷体。正文内强调优先用原字族的粗体。出版稿沿用出版社指定的字族。网页缺少上述字体时，宋体优先回退到思源宋体，黑体优先回退到苹方。XeLaTeX 缺字族时使用 Fandol，也可加 `portable` 选项在不同电脑上统一使用 Fandol。

Reserve Kai for occasional standalone quotations and use the current family's bold weight for inline emphasis. Follow publisher specifications for publication. The web stacks fall back first to Source Han Serif SC and PingFang SC respectively. XeLaTeX uses Fandol for missing families. Add `portable` to select Fandol consistently across TeX installations.

[字体命令对照 · Math alphabets](../type/math-fonts.csv)

## 检查与重建 · Verification and regeneration

在根目录运行 `python3 tools/check.py` 核对样式、主题和示例。`python3 tools/check-tex.py` 会调用已安装的 LaTeX 引擎和文档类。`python3 tools/probe.py --csv` 使用 `pdffonts` 报告实际嵌入的字体。

At the repository root, run `python3 tools/check.py` to verify styles, themes and examples. `python3 tools/check-tex.py` exercises installed LaTeX engines and classes. `python3 tools/probe.py --csv` measures embedded fonts with `pdffonts`.

| 修改内容 · Change | 运行 · Run | 依赖 · Requires |
|---|---|---|
| 色板或样式 · Palette or styles | `python3 tools/exports.py` | Python 3 |
| 标识 · Artwork | `python3 tools/marks.py` | CairoSVG, Pillow |
| LaTeX 发行包 · LaTeX distribution | `python3 tools/ctan.py` | Python 3, TeX Live, texdoc |
| 色差与模拟 · Colour differences | `python3 tools/proof.py` | NumPy, colorspacious, scikit-image |
| 演示母版 · Slide master | `python3 tools/talk.py` | Python 3 |
| Markdown 原文 · Markdown source | `python3 web/markdown/build.py` | Pandoc |

调整色带时先运行 `python3 tools/ramps.py`。更新配色后，生成样式并复核标识与色觉模拟。演示文稿与母版共用版式，修改其中一份时应同步另一份。

After editing the ramps run `python3 tools/ramps.py` first. Regenerate the styles before checking the artwork and simulations. Keep the editable slides and master in sync when changing their layouts.

在仓库根目录运行 `python3 tools/ctan.py`，会将宏包、镇纸、[手册源码与示例](../ctan/)及许可打包为 `build/ctan/patina.zip`。用 `python3 tools/ctan.py --check` 在临时 TEXMF 树中复核现有压缩包。两条命令都只在本地运行。

Run `python3 tools/ctan.py` at the repository root to build `build/ctan/patina.zip` with the package, paperweight, [manuals and example](../ctan/) and licences. Use `python3 tools/ctan.py --check` to test an existing archive in a temporary TEXMF tree. Both commands run locally.

用 `python3 tools/ramps.py --check` 复核色带表与测量值，用 `python3 tools/check-figures.py` 实测 Matplotlib 的线组、色带和掩码。两者需要 NumPy、SciPy、scikit-image 和 colorspacious，后者还需要 Matplotlib 3.7 或更新版本。

Run `python3 tools/ramps.py --check` to verify ramp samples and measurements. Run `python3 tools/check-figures.py` to test Matplotlib cycles, ramps and masks. Both use NumPy, SciPy, scikit-image and colorspacious. The figure checks also require Matplotlib 3.7 or later.

安装 Playwright 和 Chromium 后，`node tools/check-web.cjs` 检查日夜两种外观、不同屏宽、文字放大、衬面嵌套以及鼠标与键盘交互。可用 `CHROMIUM_PATH` 指定已有的浏览器。

With Playwright and Chromium available, run `node tools/check-web.cjs` for both modes, narrow and wide screens, enlarged text, nested fields and pointer and keyboard interaction. Set `CHROMIUM_PATH` to use an existing browser.
