<h1 align="center">铜华 · Patina</h1>

<p align="center">
  我读一行风十叶，铜鱼压卷两俱停。<br>
  偶然细看常拈处，一鳞犹赤百鳞青。
</p>

<p align="center">
  <img src="figures/paperweight.png" alt="一枚长条铜镇纸压在书页上，鱼纹中段的一片鳞在下缘露出铜色。" width="600">
</p>

<details align="center">
<summary>The poem in English</summary>

I read one line—the wind, ten leaves.  
Down goes the copper fish. We stop.  
My eye finds what my fingers know—  
one scale still red, a hundred green.

</details>

## 墨青与赤铜 · Petrol and Copper

拿起铜鱼时，最醒目的那一鳞恰好藏在指下。

**铜华**是一套以配色为核心的学术视觉规范，优先考虑屏幕阅读。两种主色取意于铜器经年的青与常拈处露出的赤。在一册讲义里，**墨青**可以贯穿各级标题和插图的轮廓。想让读者停下来细看，便点一笔**赤铜**。

Pick up the copper fish and your fingers cover the very scale that caught your eye.

**Patina** is a visual system for scholarly work, designed for reading on screen. Its two main colours echo the green patina on the fish and the warm copper showing through it. In lecture notes, **Petrol** ties chapter and section headings to the outlines in a drawing. A touch of **Copper** invites a closer look.

![墨青与赤铜 · Petrol #154956 and Copper #964722](figures/petrol-copper.svg)

## 设计原则 · Design principles

**先看读者要找什么。** 浅底上画两条曲线，若要突出交点，就用墨青画线，用赤铜标出交点。若要比较两条曲线，一条用墨青，另一条用赤铜系中更深的栗棕。两条实线等宽，在线旁直接标名。若交叉处难以分辨，再加上不同的标记。

**What should catch the reader’s eye?** Consider two curves on a light background. To highlight where they meet, draw both in Petrol and mark the intersection in Copper. To compare them, draw one in Petrol and the other in Chestnut, a deeper shade in the Copper family. Use solid lines of equal weight and label them directly. Add distinct markers if the curves are hard to follow.

**换图时保留色族和标记。** 一组并列对象需要两种或更多颜色时，先从墨青、赤铜两族各取一色，再按需依次加入堇紫、暗金、青绿、胭脂四族。即使下一幅图只画第三条和第五条曲线，也沿用堇紫系和青绿系。

**Keep each object’s colour family and marker.** When a comparison calls for two or more colours, start with one from each of the Petrol and Copper families. Add Violet, Gold, Teal and Carmine in that order as needed. If a later figure shows only curves three and five, they keep their original families, Violet and Teal.

**以局部底色为准。** 深色网页里嵌了一张白底图，图内仍按白底配色。正文里的链接还要容易从字里行间找出来。浅色页面用孔雀青，深色页面用湖青，两者都属墨青系。

**Match each element to its background.** A figure on white keeps its light palette even on a dark page. Links also need to stand out from the surrounding text. Use Peacock on light pages and Lake on dark pages. Both belong to the Petrol family.

[用色规范 · Colour guide](colour/README.md)　[六族 39 色 · 39 swatches in six families](colour/colours.csv)　[数学字体映射 · Math font mappings](type/math-fonts.csv)

## 按需取用 · Using Patina

配色、正文字体、数学字体和视觉标识可以分别使用。文档类或网站负责版面，数学记号由作者选择。

You can use the palette, text fonts, math fonts and visual identity independently. Your document class or website controls the layout. You choose the notation.

### 只改链接颜色 · Link colours only

如果论文已启用 `hyperref` 的 `colorlinks` 选项，把 [patina.sty](tex/patina.sty) 与主文件放在同一目录，然后在导言区加上这一行。交叉引用、文献引用、网址和邮箱链接会统一换成孔雀青，字体和版式照旧。

If your paper uses `hyperref` with `colorlinks` enabled, put [patina.sty](tex/patina.sty) beside the main `.tex` file and add this line to the preamble. Cross-references, citations, URLs and email links will appear in Peacock. Your fonts and layout stay the same.

```tex
\usepackage[links]{patina}
```

### 其他用法 · Other uses

| 文件 · Files | 用法 · Usage |
|---|---|
| **LaTeX**<br>[patina.sty](tex/patina.sty) | 默认应用配色 · Apply the colour scheme by default<br>`[color]` 只提供命名色 · Named colours only<br>`[typography,math]` 只换正文与数学字体 · Text and math fonts only |
| **Web**<br>[patina.css](web/patina.css) · [Markdown](web/markdown.css) | `data-patina="color"` 只提供颜色变量 · CSS variables only<br>`data-patina="theme"` 应用配色 · Apply the colour scheme<br>`data-patina="reading"` 加入屏读字体 · Include fonts for on-screen reading |
| **Matplotlib**<br>[patina.py](figures/patina.py) · [patina.json](figures/patina.json)<br>`import patina as p` | 两个文件放在同一目录 · Keep both files together<br>`p.color(1)` 取第一种并列色 · First colour in the series<br>`with p.style(plate=False):` 只换循环色 · Change only the colour cycle<br>`with p.style():` 应用整套绘图样式 · Apply the full plot style |
| **Beamer**<br>[主题示例 · Example](examples/tex/theme-switch.tex) | 在 `\usetheme` 后加载 `\usepackage{patina}`，沿用原主题的布局。<br>Load `\usepackage{patina}` after `\usetheme` to keep your theme’s layout. |
| **Office** | [主题 · Theme](office/Patina.thmx)　[模板 · Template](office/Patina.potx)　[演示样品 · Sample slides](office/Patina.pptx) |

[样品与用法 · Examples and instructions](examples/README.md)　[下载 PDF 样品集 · Download PDF samples](https://github.com/GauSyu/Patina/releases/latest/download/Patina-samples.zip)　[与 AI 协作 · Agent guide](AGENTS.md)

下载并解压[项目源码](https://github.com/GauSyu/Patina/archive/refs/heads/main.zip)后，可在浏览器中离线[按用途取色](colour/guide.html)、[比较色差并模拟不同色觉](colour/palette.html)，或[查看连续色带](colour/scales.html)。

[Download and unzip the source files](https://github.com/GauSyu/Patina/archive/refs/heads/main.zip), then open the HTML files in your browser to [choose colours by use](colour/guide.html), [compare swatches and simulate colour vision deficiencies](colour/palette.html) or [explore continuous colour scales](colour/scales.html). All three tools work offline.

## 署名与许可 · Credits and licensing

**GauSyu · 铜华 Patina**　[许可范围与样品出处 · Terms and sources](LICENSE.md)

代码、模板和配色数据采用 [MIT 许可](LICENSES/MIT.txt)。设计说明、原创图示、学术样品和[彩色铜鱼镇纸](web/paperweight.svg)采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)。镇纸与图标也可按随附许可用于铜华模板、改编模板及用它们制作的作品。作者保留卷首图、题诗及其英译的全部权利。

The [MIT License](LICENSES/MIT.txt) covers code, templates and colour data. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) covers the design guide, original illustrations, academic examples and the [colour vector paperweight](web/paperweight.svg). The separate permission for the paperweight and icons in Patina templates, their adaptations and finished works made with them also remains available. The author reserves all rights to the opening image, the poem and its English translation.
