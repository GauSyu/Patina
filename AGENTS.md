# Using Patina

**铜华** is the Chinese name of **Patina**. Both names refer to the same design. Keep existing file names, commands and code identifiers unchanged when using the Chinese name.

Apply Patina to the requested parts of the work. Keep the author's language, notation, data and project conventions. Respect publisher and institutional requirements. Choose a layout for the reading surface and task, independent of the academic subject.

## Four independent modules

- Colour, Typography, Mathematics and Identity can each be used alone. Colour includes figure palettes. Typography covers prose and labels. Mathematics maps math alphabets. Identity supplies the paperweight and site icons. A request for colours alone leaves both font setups intact. Keep omitted modules off unless the author asks to change them.
- Assign a new group of discrete colours once. Include Petrol and Copper when it needs two or more colours. Exclude page and text colours, neutral guides, decoration and shading of one object. Preserve existing encodings. Subsets keep their original families and markers, even when neither core family appears.
- For values alone use LaTeX `[color]`, Web `data-patina="color"` or Matplotlib `p.color(i)`. For page colours and links use `theme` in LaTeX or HTML. Use `reading` or `projection` only when the corresponding type choices are also wanted. In Matplotlib `p.style(plate=False)` recolours the cycle while keeping the host background, markers and line styles.
- Choose the role on the actual surface. Use ink for reading, petrol for structure and copper for a focal detail. Use `patina-reference` for short links and `patina-target` for author-marked inline focus. Use `patina-field-reference` and `patina-field-target` on tinted surfaces. Keep any existing non-colour cues. Use only the named colours for new discrete marks. A swatch has a fixed value while a role follows its surface.
- Group related media by viewing distance. For personal reading on phones, tablets and computers, use Songti SC Regular for Chinese prose in HTML and PDF. Use Hiragino Sans GB W6 for headings and W3 for labels and navigation. For projected slides, keep those roles and set Chinese prose in W3 as well. Preserve the chosen family on resize and theme changes. Keep Kai optional for short quotations. If a face is unavailable, use the supplied fallback for its role.
- Keep document structure, geometry and pagination with the host. The supplied PDF examples use ElegantBook for chapters and ElegantNote for standalone pieces of any length. Keep the website scrollable.
- For a landscape review sheet, keep related values aligned across columns. For a standalone map, size the canvas to its content. Omit the paperweight on both and on landscape inserts. Keep the page number and navigation on inserts within a paginated work.
- Keep ElegantBook and ElegantNote in charge of page dimensions, headings, spacing, title pages, counters, page styles and breaks. Use `device=pad` for both screen examples. Use `reading` for colour and reading type. With the native left footer free, add `navigation` for return links. Use `paperweight` with `paperweight.pdf` for automatic endings. The switches are independent. Let latexmk finish all passes. Do not force a break for a mark or put one on a landscape sheet, an insert, a manuscript or a slide.
- For Patina mathematics in the Elegant classes, set `math=cm` before selecting Patina math fonts. Retain an existing `math=newtx` or `unicode-math` setup by omitting the Patina math preset.
- Centre the paperweight on the footer rule at 30% of its width in PDFs and on larger screens, one third on phones. Use the same paperweight artwork and colours in both themes. The favicon adapts to the system theme. Preserve existing site icons when applying the styling to a website.
- Math styling maps font commands to faces. Leave the choice of commands for individual symbols, constants and indices to the author's writing conventions. Preserve semantic macros and the existing math renderer. Examples illustrate appearance only.

## Figures

- Use neutral guides, petrol for the main path and copper for a focal point when colour is free to convey emphasis.
- For a new set of independent peers, choose in order from Petrol, Copper, Violet, Gold, Teal and Carmine. Stop at the number of categories. Use the peer role for each. Chestnut and Iris are the second and third on light paper. Keep the family and marker for each object across panels, subsets and changes of surface. Preserve the author's existing encodings.
- Label continuous curves directly. Use `ax.plot(x, y)` within `p.style()` or PGFPlots `patina` on light paper and `patina night` on dark paper. Both cycle through six unmarked solid strokes. An explicit colour leaves the automatic line cycle in place in `p.style()`. For subsets, mixed marks or repeated states, key every object explicitly. In Matplotlib use `p.line(i)` for a marked path and `p.line(i, marks=False)` for a plain one. In PGFPlots add `patina marks` for the marked cycle or name the individual peer strokes. Space dense markers with `markevery` or `mark repeat`. Preserve all observations. Repeat the same state styles across groups. Label slots seven and eight directly or split the figure.
- Use `p.point(i)` for scatter and `p.region(i)` for areas. Give regions a common tint with peer outlines and field text. On dark paper, outline Smoke or Dusty Rose in Porcelain where they cross Chestnut.
- Use `sequential` for magnitude, `diverging` for deviations from a meaningful reference and `cyclic` for periodic values. Preserve the data scale and units. Label signs and the reference or mark the cycle origin and direction. Keep a light plot canvas on dark pages unless the figure has been checked on the dark background.
- Keep zero on the scale. Use `p.mark_missing(image, undefined=..., outside=...)` to hatch missing observations, crosshatch undefined cells and leave the exterior clear. Omit unused masks. Include a key. Hatching follows the visible Patina paper. On another opaque ground it selects the fill with greater contrast. Transparent surfaces use the active context. Pass `mode="day"` or `mode="night"` to override this, especially if the final background will change. Use Paper White on Ink by day and Porcelain on Old Gold by night.
- On web pages use `.wash` for a gentle tint, `.field` over an existing family field and `.plate` when returning to paper. Keep visible link cues. Preserve the host colour scheme for links-only use. Full reading and projection styles underline inline links. Colour-only use leaves decoration to the host.

## Reusing materials

Keep the Patina notices with redistributed code and templates. Credit retained illustrations and excerpts according to the supplied terms. Leave the author's own licensing decision to them.

## Check the result

Replace sample content and check links, captions and references. Inspect the result at its intended size. Check narrow screens, enlarged text and both themes for web pages. Keep long equations locally scrollable. For PDF, inspect embedded fonts, small scripts and missing glyphs. For slides, check long titles, labels and equation rendering. Report any relevant substitutions or untested formats.

---

## Using this repository

- Start with [the design principles](README.md) and [the colour guide](colour/README.md). For an existing project, select the requested parts from the [examples](examples/README.md). Keep its class, layout, theme and semantic commands unless the author asks for a change.
- Use [patina.sty](tex/patina.sty) once. With no options it applies the default colour scheme. Use `[color]` for swatches alone, `[links]` for existing coloured links and `[typography,math]` for type alone. Include `theme` explicitly to combine the default colour scheme with other options. Keep existing xcolor options and link visibility. Do not set notation or define an author's `\nota`.
- Apply the same interface to Beamer, ElegantBook, ElegantNote and moderncv Classic or Banking. Leave CurVe's styling commands with the class. Use the optional talk layout only for matching the supplied presentation master. Read the [font table](type/math-fonts.csv) when a particular math alphabet matters.
- Use [patina.css](web/patina.css) and select roles on the relevant HTML container. Add [markdown.css](web/markdown.css) for the scoped Markdown views. In Matplotlib, keep [patina.py](figures/patina.py) beside [patina.json](figures/patina.json). Limit changes to the requested figures.
- For a fresh example, run `python3 start.py --help`. The destination must be new. Include the appropriate notices when copying files.

## Maintaining the sources

Edit [the canonical palette](colour/colours.json), [the source modules](tex/source/) or the corresponding web styles before regenerating exports with `python3 tools/exports.py`. Use `python3 tools/marks.py` for artwork variants and `python3 tools/proof.py` for swatch simulations. Regenerate the talk layout with `python3 tools/talk.py` after a master change. Keep both editable Office files in sync. Follow the [verification instructions](examples/README.md) before distributing changes.

For changes to the ramp curves, run `python3 tools/ramps.py` before `python3 tools/exports.py`. After palette changes regenerate the proof with `python3 tools/proof.py`. Run `python3 tools/check.py`, `python3 tools/ramps.py --check`, `python3 tools/check-figures.py`, `node tools/check-web.cjs` and `python3 tools/check-tex.py` for the relevant hosts.
