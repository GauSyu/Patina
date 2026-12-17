# 铜华 · Patina

墨青描出变换后的轮廓，赤铜追踪同一条边。边缩成一点时，箭头也随之变成一点。虚线标出原来的正方形。

Petrol traces each transformed outline. Copper follows one edge, turning from an arrow into a dot when the edge collapses. Dashes mark the original square.

## 面积与定向 · Area and orientation

| 入口 / Source | 用途 | Use |
| --- | --- | --- |
| sheet.tex | 4∶3 横向速查单。横向比较同一项，纵向读完一例。 | A 4∶3 reference sheet. Read across for a comparison or down for a single example. |
| map.tex | 独立关系图。画幅随内容展开，背景透明。 | A self-contained map with a transparent background. Its bounds follow the diagram. |
| orientation.tex | 竖版短文中的横向插页。页码连续，最后的竖页保留镇纸。 | A landscape insert in a portrait article. Pagination runs throughout, and the paperweight closes the final portrait page. |

依照[示例说明](../README.md)备好样式和源文件后，用 XeLaTeX 编译所需的入口文件两遍。三个入口可独立编译。速查单与短文使用 ElegantNote。关系图使用 standalone。短文使用 pdflscape 横置插页。示例采用 TeX Live 2026。

Follow the [example instructions](../README.md), then run XeLaTeX twice on the chosen source. Each example builds independently. The sheet and article use ElegantNote. The map uses standalone. The article turns the insert with pdflscape. The examples were tested with TeX Live 2026.

修改 shapes.inc.tex 可更新三份样张中的图形。修改 map.inc.tex 可同时更新独立关系图和文中插页。插页沿用竖页的左右边距。

Edit shapes.inc.tex to change the drawings in all three examples. Edit map.inc.tex to update both the independent map and the article insert. The inset retains the side margins of the portrait pages.
