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

若这一鳞也是青的，便看不出手指常落在何处。若鳞鳞皆赤，也一样。

**铜华**是一套以配色为核心的学术视觉规范。铜鱼身上的青与赤，恰好说明了用色的分寸。翻开一页书，**墨青**从章题延续到小节标题，再到插图的轮廓。**赤铜**点出其中值得停下来细看的一处。

If that one scale had turned green, we could no longer tell where the reader's fingers rest. The same would be true if every scale were red.

**Patina** is a visual system for scholarly writing, figures and talks. The copper fish suggests both the colours and how to use them. **Petrol** leads the eye from a chapter heading through the sections to the main line of a drawing. **Copper** invites a closer look at one detail.

![墨青与赤铜 · Petrol #154956 and Copper #964722](figures/petrol-copper.svg)

## 设计原则 · Design principles

**先看彼此的关系。** 一条曲线上的关键点，可以用赤铜标出。若两条曲线本来就要并排比较，便用不同颜色的等宽实线，在旁边标名。交叉处难以分辨时，再加上不同的点形。这时赤铜所指的是其中一条曲线，二者地位相同。

**Start with the relationship.** Copper can pick out a point on a curve. When two curves are peers, use solid lines of equal width in distinct colours. Label them directly and add markers if the paths are hard to follow. Copper now identifies one curve. Both deserve equal attention.

**让读者认得出同一个对象。** 新建分组，用到两色或更多时，墨青和赤铜两族各取一色。并列对象再按需加入堇紫、暗金、青绿、胭脂。同一组对象换页、换底色或只截取其中一部分，都保留原来的色族和标记。譬如只画第三和第五组，就仍用堇紫和青绿。

**Keep each object recognisable.** Start a new group of two or more colours with Petrol and Copper. Add Violet, Gold, Teal and Carmine as needed for peers. Keep the family and marker for each object across panels, backgrounds and subsets. A detail showing only the third and fifth groups keeps Violet and Teal.

**按落笔处选色。** 章题的墨青，用在一行小字里未必容易找到。浅底正文中的短链接另用同族的孔雀青。切到夜间，链接换成湖青。若网页中的插图仍是白底，图内就仍按白底选色。

**Choose for the immediate surface.** Petrol works well in a large heading. A short link in running text needs to be easier to spot, so it uses Peacock from the same family on light pages and Lake on dark pages. A white figure on a dark page still takes light-surface colours.

[用色规范 · Colour guide](colour/README.md)　[六个色族与 39 枚命名色 · Swatches](colour/colours.csv)　[字体映射 · Math alphabets](type/math-fonts.csv)

## 按需取用 · Using Patina

配色、正文字体、数学字体和视觉标识可以分别采用。文章的结构与版面由文档类或网站决定，公式用什么记号由作者决定。

Select colour, text fonts, math fonts and identity independently. The document class or site controls the layout. The author chooses the notation.

例如，论文已有彩色链接，只想让引用、网址和邮箱用同一种颜色。将 [patina.sty](tex/patina.sty) 放在主文件旁，在导言区加一行即可。

If a manuscript already uses coloured links, place [patina.sty](tex/patina.sty) beside the main file and add one line to give references, URLs and email links a common colour.

```tex
\usepackage[links]{patina}
```

| 用途 · Use | 文件 · Files | 用法 · How |
|---|---|---|
| LaTeX | [patina.sty](tex/patina.sty) | `[color]` 只取色板，`[typography,math]` 只换字体。 / Use `[color]` for the palette or `[typography,math]` for type alone. |
| 网页与 Markdown · Web and Markdown | [patina.css](web/patina.css) · [markdown.css](web/markdown.css) | `data-patina="color"` 只提供变量，`theme` 应用配色，`reading` 加入阅读样式。 / Choose `color` for variables, `theme` for page colours or `reading` for the full reading style. |
| 插图 · Figures | [patina.py](figures/patina.py) · [patina.json](figures/patina.json) | 两份文件放在一起。`patina.color(1)` 只取色，`patina.style(plate=False)` 只换循环色，`patina.style()` 应用完整绘图样式。 / Keep both files together. Choose a value, a recoloured cycle or the full plot style. |
| 演讲 · Slides | [Beamer](examples/tex/theme-switch.tex) · [THMX](office/Patina.thmx) · [POTX](office/Patina.potx) · [PPTX](office/Patina.pptx) | 沿用现有主题布局，或采用配套母版。 / Keep the host layout or use the supplied master. |

[样品与用法 · Examples and instructions](examples/README.md)　[与 AI 协作 · Agent guide](AGENTS.md)

下载后，可在浏览器中离线打开三件工具，分别用于[按用途取色](colour/guide.html)、[比较色差与色觉模拟](colour/palette.html)和[查看连续色带](colour/scales.html)。

After downloading, open the HTML files locally to [choose a colour by use](colour/guide.html), [compare swatches under different viewing conditions](colour/palette.html) or [explore continuous scales](colour/scales.html).

## 署名与许可 · Credits and licensing

**GauSyu · 铜华 Patina**　[许可范围与样品出处 · Terms and sources](LICENSE.md)

代码、模板和配色数据采用 [MIT](LICENSES/MIT.txt)。设计说明、原创图示和学术样品采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)。镇纸与图标可随模板和成品使用。卷首图、题诗及英译保留权利。

The [MIT License](LICENSES/MIT.txt) covers code, templates and colour data. The design text, original illustrations and academic examples use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may use the paperweight and icons with templates and finished works. Rights in the opening image, poem and English translation are reserved.
