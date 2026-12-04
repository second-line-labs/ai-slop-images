# Examples: ten patterns, before and after

Each pair shows one pattern from the catalogue. The "before" is a real public page. The "after" is a rebuild of the same section with the pattern removed.

## How to read them

- **The "before" images** are pages hosted by AI site builders, found by web search and captured on 2026-12-04 in a 1280 × 800 browser window. On 01 and 10 the cookie banner was closed first. Pairs 05 to 08 are crops of one section further down the page. Apart from the blurring described below, nothing in a capture was edited.
- **The "after" images** are rebuilt in HTML from the wording on the real page, at the same size. The HTML is in `examples/rebuilds/`. The named pattern is removed, and so is any other catalogue sign that sat with it, so the rebuild does not move from one default look to the other.
- **Colour, typeface and layout come from the page's subject** where it offers something: a sign board for the film tool, a music staff for the music-lesson plans, measuring scales for the hiring test.
- **The wording is the page's own.** It was kept so each pair shows a design change only. See "What the rebuilds do not fix" at the end.

## The pages are not named

These pages are ordinary examples of a default look. They are not shown as anyone's bad work, so nothing here says whose they are.

- On every pair the page's own brand and product names, its logo, its web addresses, any person named on it and the site builder's badge are blurred. The same names are blurred in the rebuild.
- In the rebuild HTML the names are replaced by stand-in letters (`Nnnnn`) under a blur, so the files do not carry them either.
- Other companies that a page mentions in its copy are left readable.
- No page address is given, here or on the sheets.

The captures show other people's public pages. They stay the property of their owners, are shown here for comment, and are not covered by this repository's licence. If one of them is yours and you want it removed, open an issue and it will be taken out.

## 01 Two-colour gradient

![Two-colour gradient](examples/pairs/01-two-colour-gradient.png)

- **Catalogue:** C2
- **Before:** the top of a page for a customer-service assistant. A blue-to-green gradient fills the whole top area, with everything centred on it.
- **After:** one flat blue, the brand's own, and text hung from the left edge. The badge over the headline and the arrow on the button are gone. [HTML](examples/rebuilds/01-two-colour-gradient.html)

## 02 Gradient-filled text

![Gradient-filled text](examples/pairs/02-gradient-filled-text.png)

- **Catalogue:** G6
- **Before:** the top of a page for a sales-research tool. Half of the headline is filled with a blue-to-violet gradient.
- **After:** solid ink in one weight. The card of ticks became a plain list. [HTML](examples/rebuilds/02-gradient-filled-text.html)

## 03 Coloured glow on near-black

![Coloured glow on near-black](examples/pairs/03-coloured-glow-on-near-black.png)

- **Catalogue:** C4
- **Before:** the top of a page for an AI chat and image tool. Purple glow around the headline, the button and the floating cards, on a near-black ground.
- **After:** a dark page with its own colours and no glow. Depth comes from one layered panel and thin lines. The floating cards are gone. [HTML](examples/rebuilds/03-coloured-glow-on-near-black.html)

## 04 Neon glow

![Neon glow](examples/pairs/04-neon-glow.png)

- **Catalogue:** C5
- **Before:** the top of a page for a film-scene generator. A glowing yellow headline and a glowing button on black.
- **After:** the headline is set like a cinema sign board, black letters on a white panel. Nothing glows. [HTML](examples/rebuilds/04-neon-glow.html)

## 05 Three in a row

![Three in a row](examples/pairs/05-three-in-a-row.png)

- **Catalogue:** Y1
- **Before:** one section of a page for a landing-page builder. Three equal cards, each with an icon, a title and two lines.
- **After:** one feature leads and two follow. No cards and no icons. [HTML](examples/rebuilds/05-three-in-a-row.html)

## 06 Icon in a tinted tile on every card

![Icon in a tinted tile on every card](examples/pairs/06-icon-in-a-tinted-tile.png)

- **Catalogue:** S6
- **Before:** one section of a page for a web-app builder. Eight identical cards, each opening with a small icon in a tinted square.
- **After:** icons and cards removed. The same eight features as an open two-column list. [HTML](examples/rebuilds/06-icon-in-a-tinted-tile.html)

## 07 Big number with a small label

![Big number with a small label](examples/pairs/07-big-number-small-label.png)

- **Catalogue:** Y4
- **Before:** one section of a page for a sales-leads tool. A row of four large blue figures, each over a small caption.
- **After:** the same four figures as rows of a plain table, each beside what it measures. [HTML](examples/rebuilds/07-big-number-small-label.html)

## 08 Three plan cards, middle one highlighted

![Three plan cards, middle one highlighted](examples/pairs/08-three-plan-cards.png)

- **Catalogue:** Y7, with C4
- **Before:** the pricing section of a page for a music-practice app. Three plan cards side by side. The middle one glows and carries a badge.
- **After:** one table, ruled like a music staff: five lines, one bar per plan. The product teaches music. [HTML](examples/rebuilds/08-three-plan-cards.html)

## 09 Pill badge above a centred headline

![Pill badge above a centred headline](examples/pairs/09-pill-badge-above-headline.png)

- **Catalogue:** S7, with Y3
- **Before:** the top of a page for a mental-health service. A small rounded badge floats over a centred headline.
- **After:** badge removed, text hung from the left edge, the four features as a plain list. [HTML](examples/rebuilds/09-pill-badge-above-headline.html)

## 10 Cream ground with an italic serif headline

![Cream ground with an italic serif headline](examples/pairs/10-cream-italic-serif.png)

- **Catalogue:** C6, T2 and T3. This is the second default look
- **Before:** the top of a page for a hiring-test platform. Warm off-white ground, a serif headline with one line in grey italic, small spaced capitals above it.
- **After:** a pale blue ground and one plain engineering typeface. The sample report is drawn as real scales. [HTML](examples/rebuilds/10-cream-italic-serif.html)

## What the rebuilds do not fix

- **The wording.** Three rebuilds still score "Traces" in the skill for their words alone: 07 keeps figures that could not be checked, 09 keeps "AI-powered" and a generic button label, 10 names the AI model and keeps a generic button label. The other seven score "Clean". No design sign from the catalogue is left in any of the ten.
- One line was dropped: the badge on 09 carried a user count that could not be checked. The catalogue's fix for such a figure is to leave it out.
- Spaced dashes inside sentences were replaced with commas on 01, 02 and 09.
- 08 keeps a serif typeface, because sheet music is set in one. A strict reviewer could count that as one point.
- No rebuild shows the product itself. There were no real screenshots of these products to use, and drawing a fake one is itself a catalogue sign.

## Limits of this set

- All ten are web page layouts. None is a marketplace listing image, a social post or a generated photo.
- Blurred orbs, glass panels and emoji used as icons have no pair. None of the 26 pages captured showed them clearly.
- The rebuilds name typefaces that ship with Windows and Microsoft Office. On a machine without them the HTML falls back to other faces. The PNG sheets show the intended result.
- Pages on these hosts change or disappear. The captures show them as they were on 2026-12-04.
