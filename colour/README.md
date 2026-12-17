# 铜华 · Patina　用色规范 / Colour guide

新建一组对象时，需要两种或更多颜色，就让墨青与赤铜两族各占一席。只需一色时可以单用。同一组对象可以分布在多幅图里。局部图沿用原分配，即使其中只剩堇紫和青绿。纸色、正文墨色、辅助灰、装饰与同一对象的明暗变化不计。

When a new group needs two or more colours, include both Petrol and Copper. A single colour can stand alone. The group may span several panels. A detail keeps the original assignments even when only Violet and Teal remain. Exclude the ground, text, neutral guides, decoration and shading of one object.

[日夜取色 · Colour guide](guide.html)　[配色校样 · Compare colours](palette.html)　[JSON](colours.json)　[CSV](colours.csv)

先看文字或图形实际落在哪里。纸面、衬面和实底题签各有自己的前景色。深色网页里的一张白底图，仍按白底选色。

Start with the surface immediately behind the text or mark. A white figure on a dark page still takes light-surface colours.

再看读者要做什么。通读用正文色，回查用引用色，追踪多个对象才为它们分色。已有的类别、数量和正负含义优先。

Choose by the reading task. Use ink for reading, a reference colour for finding a passage again, and distinct families for objects readers must track. Preserve any existing meaning for categories, quantities or signs.

最后核对相邻颜色。小字看字与底，行内标记还要看邻字，穿过色块的图线要逐段看。

Check each neighbour. Compare type with its ground, inline marks with the adjacent text as well, and a line with every field it crosses.

铜华以屏幕阅读为先。只取色时，按原底色核对，保留原有字体、版式、线型和点形。要让铜华设置纸面和正文色，显式选用配色主题。

Patina is designed for screens. When taking colours alone, check them on the original ground and retain type, layout, line styles and markers. Select a theme to apply page and text colours.

新选的离散色直接取表内的固定值。需要弱化时，先找同族衬面或说明色。叠色有数据含义时保留原来的透明度，并检查实际合成后的颜色。

Use a named value for each new discrete colour. For a quieter treatment, try a family field or secondary text. Preserve opacity that encodes data and check the resulting composite.

## 纸面与行内 · Page and inline colour

色名指向一个固定色值，用途指向一对日夜选择。墨青系是一个色族，墨青和孔雀青是其中两枚不同的颜色。

A colour name has one fixed value. A role has a light and a dark choice. Petrol names both a family and its representative. Peacock is a distinct member of that family.

| 角色 · Role | 浅底 · Light | 深底 · Dark |
| --- | --- | --- |
| 纸面 · Page | 纸白 Paper White `#FAF9F5` | 墨黑 Ink `#131D20` |
| 正文与公式 · Text and mathematics | 墨黑 Ink `#131D20` | 瓷白 Porcelain `#F0F6F5` |
| 说明文字 · Secondary text | 松灰 Slate Green `#476460` | 灰青 Ash Green `#97B0AC` |
| 装饰线 · Decorative rule | 青瓷 Celadon `#B0CFCA` | 松灰 Slate Green `#476460` |
| 必要线 · Essential line | 松灰 Slate Green `#476460` | 灰青 Ash Green `#97B0AC` |
| 轻衬 · Gentle tint | 瓷白 Porcelain `#F0F6F5` | 铁青 Iron `#293A3F` |
| 结构 · Structure | 墨青 Petrol `#154956` | 冰青 Ice Blue `#7ECBE1` |
| 常规强调 · Accent | 赤铜 Copper `#964722` | 浅铜 Pale Copper `#EBAD93` |
| 行内引用 · Reference | 孔雀青 Peacock `#007A92` | 湖青 Lake `#2694AE` |
| 行内焦点 · Inline focus | 赭红 Red Ochre `#B14500` | 柿红 Persimmon `#D67042` |

完整采用铜华页面时使用纸白或墨黑。只给既有论文的链接着色时，保留原页面和正文。纯白底黑字的引用可用孔雀青，原稿已标出的短焦点可用赭红。

The complete reading surface uses Paper White or Ink. Keep the original paper and type when colouring only links. On white with black text, references can use Peacock and short, author-marked details can use Red Ochre.

同一份作品的交叉引用、文献引用、网址与邮箱共用引用色。保留原有的可点击范围与隐藏链接设置。已有的 LinkColor 与 NotaColor 分别取引用色和行内焦点色。是否使用 `\nota` 由作者决定。

Cross-references, citations, URLs and email links share the reference colour. Preserve link spans and hidden-link settings. Where LinkColor and NotaColor exist, they take the reference and inline focus colours respectively. The author decides when to use `\nota`.

夜间用瓷白读正文，冰青标结构，浅铜作强调，灰青写图注。灰青在墨黑纸面上比标题暗，在六族深色衬面上都可用于小字。烟青和陶褐留给实底题签等常规色块。

For night reading use Porcelain for prose, Ice Blue for structure, Pale Copper for emphasis and Ash Green for captions. Ash Green stays quieter than headings and remains legible across the dark fields. Smoke and Clay remain available for solid tabs.

## 题签、衬面与实底 · Labels, fields and solid tabs

先按含义选色族，再依照原有样式取一组颜色。每族四枚常用色，足以给同一项内容做三种题签。

Choose a family by meaning, then match the host style. Four core colours in each family support three treatments of the same label.

字直接落在纸面上，用该族的常规前景。若原来带线，线也可取常规前景。

For a plain label, use the family foreground directly on the page. An existing rule can use the same colour.

小块底色用该族衬面，题签用配对字色，长段仍用正文色。六族常规前景的小字对比度按纸面校验。轻衬（wash）上也用衬面字。浅页轻衬上的青绿小字用松柏 #1F3D39（10.76∶1）。常规青绿 #007F75 在这里只有 4.47∶1。

For a tinted label, pair the field with its companion lettering. Retain the text colour for running prose. The small-text contrast check for a family foreground applies to paper. Use field lettering on the common wash too. On light wash, Pine #1F3D39 gives 10.76∶1, compared with 4.47∶1 for regular Teal #007F75.

用该族常规前景铺底，字取表中的实底字色。浅页为纸白，深页为墨黑。这一反转只发生在实底内部。

A solid tab uses the family foreground as its fill. Set the label in Paper White on a light page or Ink on a dark page. This reversal is local to the tab.

| 色族 · Family | 页面 · Page | 常规字线与实底 · Foreground / solid | 衬面 · Field | 衬面字 · Field label | 实底字 · Solid label |
| --- | --- | --- | --- | --- | --- |
| 墨青系 petrol | 浅 Light | 墨青 `#154956` | 雾青 `#DBE8EC` | 铁青 `#293A3F` | 纸白 `#FAF9F5` |
| 墨青系 petrol | 深 Dark | 烟青 `#4E8FA1` | 铁青 `#293A3F` | 雾青 `#DBE8EC` | 墨黑 `#131D20` |
| 赤铜系 copper | 浅 Light | 赤铜 `#964722` | 杏白 `#FEE8DF` | 栗棕 `#633019` | 纸白 `#FAF9F5` |
| 赤铜系 copper | 深 Dark | 陶褐 `#B17F6A` | 栗棕 `#633019` | 杏白 `#FEE8DF` | 墨黑 `#131D20` |
| 暗金系 gold | 浅 Light | 暗金 `#7C6700` | 米黄 `#ECE6CF` | 乌金 `#3E3822` | 纸白 `#FAF9F5` |
| 暗金系 gold | 深 Dark | 麦黄 `#A5965B` | 乌金 `#3E3822` | 米黄 `#ECE6CF` | 墨黑 `#131D20` |
| 青绿系 teal | 浅 Light | 青绿 `#007F75` | 水绿 `#CDECE7` | 松柏 `#1F3D39` | 纸白 `#FAF9F5` |
| 青绿系 teal | 深 Dark | 松石 `#5DACA2` | 松柏 `#1F3D39` | 水绿 `#CDECE7` | 墨黑 `#131D20` |
| 堇紫系 violet | 浅 Light | 堇紫 `#6F559A` | 丁香 `#EAE2FB` | 黛紫 `#3B3449` | 纸白 `#FAF9F5` |
| 堇紫系 violet | 深 Dark | 藤紫 `#9785BA` | 黛紫 `#3B3449` | 丁香 `#EAE2FB` | 墨黑 `#131D20` |
| 胭脂系 carmine | 浅 Light | 胭脂 `#924151` | 樱粉 `#FBDFE2` | 紫檀 `#493235` | 纸白 `#FAF9F5` |
| 胭脂系 carmine | 深 Dark | 豆沙 `#B3747D` | 紫檀 `#493235` | 樱粉 `#FBDFE2` | 墨黑 `#131D20` |

短引用和结构字默认取墨青系配对字色，焦点取赤铜系配对字色。浅页依次是铁青与栗棕，深页是雾青与杏白。原稿中表示可点击或特殊含义的标识应当保留。

For short references and structural text on fields, use the Petrol companion. For a focal word use the Copper companion. These are Iron and Chestnut by day, Mist and Apricot White by night. Retain existing cues for links and special meaning.

孔雀青在浅衬面上不宜排小字。在深衬面与正文字色之间，也找不到一种颜色能同时满足对底 4.5∶1、对正文 3∶1。完整网页样式给行内链接加下划线。单用颜色模块时沿用原有标记，若原稿缺少线索，应提醒作者。

Peacock has too little contrast for small type on light fields. On dark fields an intermediate luminance cannot provide both 4.5∶1 against the field and 3∶1 against the text. The full web styles underline inline links. When applying colour alone, preserve existing cues and flag any that are missing.

同一组题签统一用素字、衬面或实底。需要区分类别才换色族。两条 Lemma 可同色，Lemma 与 Corollary 也可共用一层。原有 theorem style 决定形制，具体分组取决于作品。

Keep one treatment within a label group. Vary the family only when the categories need separating. Two lemmas can share a colour, and a lemma and a corollary may share a level. Respect the existing theorem style and the grouping in the work.

先保留原底色。按其明暗试用同类纸面的配色，再按真实背景核对。小字反差不足时，试同族配对字色。仍不够时，改用可读的正文字色，保留原有类别标记。若这些都无法保证辨义，明确指出限制。

Keep a supplied background. Start with the roles for a similar light or dark surface and check them against the actual colour. If small text lacks contrast, try the companion in its family. If needed, use a legible body colour and retain the original category marker. Flag any meaning that remains unclear.

## 五种配色关系 · Five colour relationships

每条关系回答一个不同的问题。先保住内容与连接的含义，再固定对象的身份和阅读顺序。临时的强调最后加，移去以后，读者仍应看得懂原图。

Each relationship answers a different question. Preserve meaning and connections, then assign stable identities and a reading order. Add temporary emphasis last. The figure should still make sense when it is removed.

先读什么？正文与说明按明暗分层。装饰线只辅助对齐。读图必需的轴线、边界和引线，浅底用松灰，深底用灰青。

What comes first? Use lightness to separate prose and captions. Keep decorative guides faint. For essential axes, boundaries and leaders use Slate Green on light paper and Ash Green on dark paper.

哪些对象处于同一层？无需逐个追踪时可以同色。新配一对时，墨青和赤铜两族各取一色。若从原图挑出一对，沿用它们在原图中的分配。给它们相同的线宽和标注规格，保留有数据含义的大小差异。

Which objects are peers? They may share a colour when there is no need to track them separately. Start a new pair with Petrol and Copper. A pair taken from a larger group keeps its original families. Match line widths and labels. Preserve size differences that encode data.

换一页还能认出来吗？相同表面上重复同一色。换到另一表面时沿用色族与名称。线条改作区域后仍保留原标记，尤其不要只凭淡底辨组。

Will readers recognise it later? Repeat the same colour on the same surface. Keep the family and name across surfaces. Carry the original marker from line to field. Pale fills alone are weak identifiers.

这一次看哪里？色相可用时用赤铜系，细小标记可用更鲜的行内色。色相已有类别含义时保留原色，用外围的圈、引线或旁注点明位置。

Where should the reader look now? Use Copper when hue is free, with the more chromatic inline choice for small marks. For an already colour-coded item, keep its hue and put the accent on a ring, leader or nearby note.

必须认出哪条边？实色之间可留纸色缝，衬面之间的必要边界用正文色。相交而不相连的线可在下层留缝，真正连接处保留共同节点。

Which edge matters? Separate solid marks with the page colour. Use the text colour for necessary boundaries between fields. A gap in the lower path can show a crossing. Keep a shared node where paths join.

新分组按墨青、赤铜、堇紫、暗金、青绿、胭脂的次序取前几族。次序只管分色，各组地位相同。第三、四组先用堇紫和暗金。青绿接近墨青，胭脂接近赤铜，留到第五、六组再用。日间的堇紫族用鸢尾紫画并列图线，常规前景仍用堇紫。

For a new comparison take as many families as needed, in order. Start with Petrol and Copper. Add Violet and Gold next. Teal sits close to Petrol and Carmine to Copper, so reserve them for the fifth and sixth groups. All groups have equal standing. On light paper, use Iris for the Violet peer and Violet for the regular foreground.

连续曲线默认用等宽实线，直接标名。前两色在灰度下很接近。曲线交叉难辨时，按组加标记，沿用散点的点形。并列区域共用轻衬，以各族并列色描边，区内小字用衬面正文色。

Label continuous curves directly and use solid lines of equal width. The first pair looks similar in grey. Where paths are hard to follow, add markers that match the scatter symbols. For regions, share one tint, trace each boundary in its peer colour and use field text for labels inside.

| 次序 · Order | 色族 · Family | 浅底 · Light | 深底 · Dark |
| --- | --- | --- | --- |
| 1 | 墨青系 petrol | 墨青 Petrol `#154956` | 冰青 Ice Blue `#7ECBE1` |
| 2 | 赤铜系 copper | 栗棕 Chestnut `#633019` | 浅铜 Pale Copper `#EBAD93` |
| 3 | 堇紫系 violet | 鸢尾紫 Iris `#8058BC` | 藤紫 Wisteria `#9785BA` |
| 4 | 暗金系 gold | 暗金 Old Gold `#7C6700` | 麦黄 Wheat `#A5965B` |
| 5 | 青绿系 teal | 青绿 Teal `#007F75` | 松石 Turquoise `#5DACA2` |
| 6 | 胭脂系 carmine | 胭脂 Carmine `#924151` | 豆沙 Dusty Rose `#B3747D` |

六个对象分别用六族。局部图若只画 C 和 E，保留第三和第五族及各自的点形。若是三组各有两种状态，只取三族，每组沿用同一对实线与虚线。第七、八组复用前两族，须直标或分图。

Assign one family to each of six objects. A detail showing C and E keeps families three and five and their markers. For three groups in two states use three families, each with the same solid and dashed pair. Slots seven and eight repeat the first two families. Label them directly or split the figure.

高低看顺序色带，偏离基准的方向和大小看发散色带。周期色带首尾相接，亮处不表示数值更大。标明起点、分度和方向。灰度下正负两端可能一样深，不同相位也可能重色。

Use sequential colour for magnitude and diverging colour for departures from a reference. A cyclic scale returns to its starting colour. Brightness carries no ranking. Mark the origin, ticks and direction. Opposite signs and distinct phases can look alike in grayscale.

零是色带上的一个读数。缺测加斜纹，未定义加交叉纹，范围外露出纸面。浅底用墨黑底、纸白纹，深底用暗金底、瓷白纹。图例只列图中出现的状态。格子太小看不清纹理时，加符号或直标。

Zero is a value on the scale. Hatch missing observations, crosshatch undefined cells and leave the exterior clear. Draw Paper White on Ink by day and Porcelain on Old Gold by night. Show only patterns in use in the key. Add symbols or labels if the cells are too small to show the patterns.

## 先看相邻的颜色 · Check adjacent colours

同一枚颜色在整页上能看清，到了另一块底色上仍要重查。判断线条时，沿着它经过的每一种底色检查。

Legibility on the page does not guarantee legibility inside a field. Follow a line across every background it traverses.

| 线 · Line | 衬面 · Field | 直接 · Direct | 轮廓 · Outline | 对线及底 · Against line / field |
| --- | --- | --- | --- | --- |
| 烟青 `#4E8FA1` | 栗棕 `#633019` | 2.93∶1 | 瓷白 `#F0F6F5` | 3.33∶1 / 9.76∶1 |
| 豆沙 `#B3747D` | 栗棕 `#633019` | 2.90∶1 | 瓷白 `#F0F6F5` | 3.36∶1 / 9.76∶1 |

六种常规前景线穿过六种衬面，日夜共 72 种组合。深底的烟青与豆沙经过栗棕时，在交叠段加瓷白细轮廓，或让衬面止于线外。按并列线表另查 72 种组合，冰青可直接通过，豆沙仍需处理。

The six family foregrounds cross six fields in each mode. On a dark canvas, separate Smoke and Dusty Rose from Chestnut with a local Porcelain outline or a gap in the field. In the separate set of 72 peer crossings, Ice Blue clears Chestnut directly and Dusty Rose still needs the outline.

普通小字与实际底色以 4.5∶1 为参考。必要图形与相邻色以 3∶1 为参考。纯装饰和可省略的辅助线单独看待。以未舍入数值核对，并在成品尺寸复看细线。

Use 4.5∶1 for normal text against its actual background and 3∶1 for essential graphic detail against adjacent colours as screen checks. Treat decoration separately. Compare unrounded values and inspect fine strokes at final size.

只有行内链接靠颜色与明暗从邻字中分开时，才另查 3∶1 的邻字反差。这个读数不代替对底检查，也不作为普通记号或所有色对的通用要求。

For inline links distinguished from their neighbours solely by colour and lightness, also check 3∶1 against surrounding text. Still check the ground. This extra reference does not apply to every symbol or colour pair.

W3C　[文字对比 / Text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) · [图形对比 / Graphic contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) · [行内链接 / Inline links](https://www.w3.org/WAI/WCAG22/Techniques/general/G183) · [颜色与辨义 / Use of colour](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)

## 换到另一种载体 · Moving between media

载体决定观看距离、背景与可以改变的部件。它们沿用同一套色名和用色关系。

Viewing distance, background and editable elements vary by medium. The names and relationships stay the same.

article 或 amsart 仅引入色表时，只提供色名。只选链接时，仅给既有可见链接着色。两种情况都保留字体、间距、文档类、符号命令和页面。

For article or amsart, a palette-only request supplies names. A links-only request colours existing visible links. Preserve fonts, spacing, class, symbol commands and page in both cases.

教材、讲义和文章共用阅读配色。按页内层次和原有题签样式选色。博客的深色模式沿用同一套角色映射。简历可单用结构色，需要另标重点时从赤铜系取色。

Textbooks, handouts and articles share the reading palette. Follow the existing hierarchy and tab treatment. A blog uses the same role changes at night. A CV can use Petrol alone for structure. Choose a Copper family member for a second colour.

Beamer 与 PPT 共用投影配色。先给标题、主图和必要标签取色，检查远处能否辨认。小字专色不能补偿过细的笔画。

Beamer and PowerPoint slides use the same presentation colours. Prioritise the heading, main graphic and essential labels. Check them at viewing distance. More chroma cannot rescue a very thin stroke.

先确定数据含义，再处理类别、标注和局部强调。透明底插图随页面变色时重新核对。无法变色的图保留已验证的画布。

Establish the data encoding before styling categories, labels and local emphasis. Recheck a transparent graphic against each page. Retain its verified canvas if its colours cannot adapt.

例如，深色网页嵌入一张白底速查单。网页的说明文字用灰青，速查单的说明文字用松灰。若两处都提到同一个青绿系对象，网页用松石，单内用青绿，名称与标记不变。

Consider a white reference sheet on a dark site. Use Ash Green for supporting text on the site and Slate Green on the sheet. The same Teal object takes Turquoise on the site and Teal on the sheet. Retain its name and marker in both places.

## 铜鱼与网页图标 · Paperweight and favicon

镇纸是案头的一件器物。换了读书的光线，鱼身和磨痕仍保留原来的材质色。图标只有很小的轮廓，按浏览器界面的明暗选择一对颜色。

The paperweight is one object. Its surface and worn scale retain the same material colours in both modes. The tiny favicon uses a pair chosen for the browser interface.

| 位置 · Part | 用色 · Colours |
| --- | --- |
| 底座 · Base | 焦茶 Dark Tea `#332722` |
| 鱼身 · Face | 铁青 Iron `#293A3F` |
| 深刻纹 · Recesses | 墨黑 Ink `#131D20` |
| 纹线 · Fine lines | 烟青 Smoke `#4E8FA1` |
| 磨痕暗部 · Wear shadow | 栗棕 Chestnut `#633019` |
| 赤鳞与下沿 · Worn scale and lip | 旧铜 Worn Copper `#88695C` |
| 反光 · Glint | 陶褐 Clay `#B17F6A` |
| 浅底图标 · Light icon | 铁青 `#293A3F` / 陶褐 `#B17F6A` |
| 深底图标 · Dark icon | 烟青 `#4E8FA1` / 杏白 `#FEE8DF` |

已选用标识时，镇纸居中压在正文区底部的页脚线上，宽度为线长的 30%，手机为三分之一。有章的作品在章末用，独立文章在篇末用。横向页面与投稿省去，不单为镇纸另起一页。

When identity is in use, centre the weight on the rule at the foot of the text area. Use 30% of the rule width or one third on phones. Place it at chapter endings or once at the end of a standalone article. Omit it on landscape pages and in submissions. Avoid a page for the weight alone.

## 六族三十九色 · Six families, thirty-nine colours

每族按 OKLCH 明度 L 从高到低排列。色度 C 可独立变化。按名称取色，按数值核对。各名称在铜华中对应固定的 8 位 sRGB 色值。

Each family runs from high to low OKLCH lightness L. Chroma C varies independently. Choose by name and consult the coordinates for comparison. The fixed values are 8-bit sRGB. Names belong to the Patina palette.

墨青系的烟青与湖青明度相近，湖青更鲜。赤铜系的陶褐与柿红也有相同关系。色度变化可以让小字更醒目，不能单独承担上下级。

Smoke and Lake have nearly the same lightness. Lake has more chroma. Clay and Persimmon show the same relationship. Extra chroma can bring out a small mark. Use a separate cue for rank.

| 色族 · Family | 色名 · Name | sRGB | L | C | h° |
| --- | --- | --- | --- | --- | --- |
| 墨青系 petrol | 雾青 · Mist | #DBE8EC | 0.922 | 0.015 | 218.05 |
| 墨青系 petrol | 冰青 · Ice Blue | #7ECBE1 | 0.800 | 0.082 | 218.02 |
| 墨青系 petrol | 湖青 · Lake | #2694AE | 0.619 | 0.101 | 217.89 |
| 墨青系 petrol | 烟青 · Smoke | #4E8FA1 | 0.614 | 0.072 | 217.88 |
| 墨青系 petrol | 孔雀青 · Peacock | #007A92 | 0.535 | 0.096 | 217.92 |
| 墨青系 petrol | 墨青 · Petrol | #154956 | 0.378 | 0.058 | 217.86 |
| 墨青系 petrol | 铁青 · Iron | #293A3F | 0.336 | 0.024 | 217.84 |
| 墨青系 petrol | 墨黑 · Ink | #131D20 | 0.222 | 0.016 | 218.22 |
| 赤铜系 copper | 杏白 · Apricot White | #FEE8DF | 0.946 | 0.027 | 43.65 |
| 赤铜系 copper | 浅铜 · Pale Copper | #EBAD93 | 0.799 | 0.082 | 43.73 |
| 赤铜系 copper | 柿红 · Persimmon | #D67042 | 0.654 | 0.142 | 43.78 |
| 赤铜系 copper | 陶褐 · Clay | #B17F6A | 0.641 | 0.070 | 43.73 |
| 赤铜系 copper | 旧铜 · Worn Copper | #88695C | 0.548 | 0.045 | 43.86 |
| 赤铜系 copper | 赭红 · Red Ochre | #B14500 | 0.530 | 0.155 | 43.77 |
| 赤铜系 copper | 赤铜 · Copper | #964722 | 0.492 | 0.117 | 43.77 |
| 赤铜系 copper | 栗棕 · Chestnut | #633019 | 0.372 | 0.082 | 43.72 |
| 赤铜系 copper | 焦茶 · Dark Tea | #332722 | 0.285 | 0.020 | 43.78 |
| 暗金系 gold | 纸白 · Paper White | #FAF9F5 | 0.982 | 0.005 | 95.10 |
| 暗金系 gold | 米黄 · Buff | #ECE6CF | 0.924 | 0.031 | 94.91 |
| 暗金系 gold | 麦黄 · Wheat | #A5965B | 0.673 | 0.081 | 95.55 |
| 暗金系 gold | 暗金 · Old Gold | #7C6700 | 0.519 | 0.107 | 94.93 |
| 暗金系 gold | 乌金 · Black Gold | #3E3822 | 0.341 | 0.036 | 94.67 |
| 青绿系 teal | 瓷白 · Porcelain | #F0F6F5 | 0.968 | 0.006 | 185.27 |
| 青绿系 teal | 水绿 · Seafoam | #CDECE7 | 0.919 | 0.033 | 184.86 |
| 青绿系 teal | 青瓷 · Celadon | #B0CFCA | 0.830 | 0.034 | 184.73 |
| 青绿系 teal | 灰青 · Ash Green | #97B0AC | 0.737 | 0.028 | 184.89 |
| 青绿系 teal | 松石 · Turquoise | #5DACA2 | 0.691 | 0.080 | 184.97 |
| 青绿系 teal | 青绿 · Teal | #007F75 | 0.536 | 0.094 | 185.24 |
| 青绿系 teal | 松灰 · Slate Green | #476460 | 0.479 | 0.035 | 185.51 |
| 青绿系 teal | 松柏 · Pine | #1F3D39 | 0.335 | 0.037 | 184.64 |
| 堇紫系 violet | 丁香 · Lilac | #EAE2FB | 0.927 | 0.035 | 300.30 |
| 堇紫系 violet | 藤紫 · Wisteria | #9785BA | 0.652 | 0.080 | 299.77 |
| 堇紫系 violet | 鸢尾紫 · Iris | #8058BC | 0.549 | 0.153 | 299.86 |
| 堇紫系 violet | 堇紫 · Violet | #6F559A | 0.507 | 0.109 | 299.89 |
| 堇紫系 violet | 黛紫 · Deep Violet | #3B3449 | 0.341 | 0.037 | 299.70 |
| 胭脂系 carmine | 樱粉 · Cherry Blossom | #FBDFE2 | 0.927 | 0.031 | 10.35 |
| 胭脂系 carmine | 豆沙 · Dusty Rose | #B3747D | 0.628 | 0.080 | 10.29 |
| 胭脂系 carmine | 胭脂 · Carmine | #924151 | 0.486 | 0.110 | 9.78 |
| 胭脂系 carmine | 紫檀 · Rosewood | #493235 | 0.345 | 0.034 | 10.33 |

© GauSyu · 铜华 / Patina　 [使用许可 · Terms](../LICENSE.md)
