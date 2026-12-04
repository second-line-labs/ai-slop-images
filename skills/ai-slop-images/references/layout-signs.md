# Layout signs

Signs in images that are built from code (HTML, CSS or SVG rendered to a picture) or laid out by hand in the same styles. Catalogue date: **2026-12-03**. Numbers in square brackets refer to `sources.md`.

## Contents

- How to read the tables
- C: Colour
- G: Gradient and light
- S: Shape and containers
- Y: Layout
- T: Type
- I: Icons and decoration
- W: Words inside the image
- D: Decisive combinations
- X: Contested items (do not score, do not use as the automatic fix)
- U: Unscored items (no source names them)

## How to read the tables

**Wave.** 1 = the first default look (purple gradient, Inter, rounded shadow cards, three in a row). 2 = the second default look (cream ground, serif headline, terracotta accent, small monospace capitals, thin rules). "any" = seen in both or tied to neither.

**Strength.**
- **Strong** (2 points): reads as a default on its own.
- **Combo** (1 point): a sign only together with others. Fine alone.
- **Weak** (0 points): common in good human work. Use it only to break a tie between two verdict bands.

**Evidence.**
- **Confirmed**: named by two or more sources that were read and do not copy each other.
- **One source**: named by one read source, or seen in search summaries only.

**Who notices.** Every sign in this file was named by designers and developers. No source shows that an ordinary viewer or buyer recognises any single one of them. The only recorded public reactions are to whole looks (see `picture-signs.md`, P9).

**Earned when.** The condition under which the sign is a real choice and scores nothing. The content of the image must visibly require it.

## C: Colour

| ID | Sign | What gives it away | Wave | Strength | Evidence | Earned when | Fix |
|---|---|---|---|---|---|---|---|
| C1 | Indigo or violet as the brand colour | `indigo-500`, `violet-500`, `#667eea`, `#764ba2`, `#6366f1`. The same colour on buttons, links, borders and badges at once. Origin: indigo was Tailwind's default button colour [8][20] | 1 | Strong | Confirmed [2][3][4][6][8][9] | Violet is the subject's own colour and sits on one or two surfaces | Four to six named colours with roles, drawn from the subject [1][9] |
| C2 | Two-colour gradient | Purple to blue or pink, often at 135 degrees, on the main area and on buttons | 1 | Strong | Confirmed [2][3][4][5][6][7][8][9][12] | One gradient in one hue, used once for a reason | Flat colour, or a one-hue gradient |
| C3 | Rainbow colours | Gradient text across several hues. A row of pills, each in a different bright colour. Rainbow borders | 1 | Combo | Confirmed [3][6] | Real categories, such as a chart legend | One or two status colours; mark the rest with weight or a dot |
| C4 | Coloured glow on near-black | Ground between `#0a0a0a` and `#1a1a1a` with purple or cyan glow around cards and buttons | 1 | Strong | Confirmed [2][8][10] | A dark theme with its own palette and no glow | Remove the glow; build depth with layers and thin lines |
| C5 | Neon accents | Saturated green, pink or cyan on dark; glowing text | 1 | Combo | Confirmed [2][3][9][15] | One accent element | Keep glow for one element at most |
| C6 | Cream ground | Warm off-white near `#F4F1EA` behind everything | 2 | Combo | Confirmed [1][15] | The subject is paper, print or food, and the image shows it | A ground taken from the subject; a neutral tinted toward the palette |
| C7 | Terracotta or clay accent | Accent near `#D97757`. One source calls it the Claude accent, so on someone else's design it reads as a tell [1] | 2 | Combo | Terracotta by hex: one source [1]. "Muted accent on cream": Confirmed [1][15] | Clay, brick or earth is part of the subject | An accent from the subject's own world |
| C8 | Near-black with one acid-green or vermilion accent | The second-wave answer to "make it look technical" | 2 | Combo | Confirmed [1][10] | The brief asks for it | Take the palette from the subject |
| C9 | Dull pastel | Low-saturation tints with soft shadows; a pastel accent too weak to read on white | any | Weak | One source [3][4][19] | Pastel is the subject's own world | Accents that pass contrast for text (4.5 to 1) [3] |
| C10 | Pure white or pure black ground | Exactly `#ffffff` or `#000000` | any | Weak | Confirmed, lowest severity [2][5] | Product on white for a marketplace; documents | Tint the ground toward the palette's hue |
| C11 | Stock emerald for success | `#10B981` on every tick and success mark | 1 | Weak | One source [4] | | A green from the palette's own hue family |
| C12 | Tinted near-black standing in for black | `#0B0B0B`, `#111` | 2 | Weak | One source [1] | | |
| C13 | Grey text on a coloured ground | `#666` or `#999` text on colour or dark | any | Combo | One source [2] | | Tint the text toward the ground |

## G: Gradient and light

| ID | Sign | What gives it away | Wave | Strength | Evidence | Earned when | Fix |
|---|---|---|---|---|---|---|---|
| G1 | Blurred orbs | Blurred circles or soft colour spots drifting behind the headline | 1 | Strong | Confirmed [4][5][12][13] | Never as default decoration | Remove; let the type or the subject carry the image [5] |
| G2 | Mesh or aurora background | Flowing blobs of purple, pink and cyan that carry no information | 1 | Strong | Confirmed [3][5][16] | | A solid ground, or a picture that means something |
| G3 | Glass panels | Frosted, see-through panels in layers; glow borders. One or two are fine; three or more is a pattern [2] | 1 | Combo | Confirmed [2][3][5][6][9] | Blur that shows real layering | One glass element at most; solid panels |
| G4 | The same soft shadow under everything | `rgba(0,0,0,.1)` under every card; a card with shadow, border and background contrast at once | 1 | Combo | Confirmed [1][2][3][4][6][8][9] | One floating object whose lift means something | Pick one of shadow, border or background contrast [4] |
| G5 | Glowing hairline borders | A 1 px gradient border; glow rings; a thin border with a wide blur | 1 | Combo | Confirmed [2][4][10][15] | | A plain thin border or none |
| G6 | Gradient-filled text | A headline or big number filled with a gradient | 1 | Strong | Confirmed [2][3][5][9] | One element in the image at most [3] | Solid ink; vary weight |

## S: Shape and containers

| ID | Sign | What gives it away | Wave | Strength | Evidence | Earned when | Fix |
|---|---|---|---|---|---|---|---|
| S1 | Every block in a card | Each piece of content in its own rounded, shadowed box; more container than content | 1 | Combo | Confirmed [1][2][3][6][9] | Cards that mark a real group | Rows, a table or open layout where no grouping exists |
| S2 | Card inside a card | A framed surface inside another framed surface | 1 | Strong | Confirmed [2][5][6][9] | | One layer of containment |
| S3 | One radius on everything | 12 to 16 px on cards, buttons and inputs alike | 1 | Combo | Confirmed [1][2][3][4][6][7][9][10] | Radius varied by the size of the element | Small for inline items, medium for cards, none for utility surfaces [4] |
| S4 | Lines and rectangles as filler | The same rule between all sections; dividers between every element; floating shapes around the headline. Second wave: thin rules everywhere | any | Combo | Confirmed [1][3]; on generated flyers [24][25] | A line that marks a real structural break | White space as the divider |
| S5 | One-edge accent on a card | A thick coloured border on the **left** or **top** edge only | 1 | Combo | Confirmed [2][5][7]. The bottom edge is not named by any source (see U4) | | A thin border all round, a tint, or nothing |
| S6 | Icon in a tinted tile above each heading | The same small circle or rounded square with an icon on every card | 1 | Combo | Confirmed [2][4][5][19] | | Vary placement, or drop the icon |
| S7 | Pill badge above the headline | A small rounded label floating over the main title | 1 | Combo | One source [9] | The pill carries a real status | Remove, or fold the words into the headline |
| S8 | Re-drawn interface frames | A drawn terminal window, fake browser bar, phone outline or tilted device used as decoration | any | Combo | One source [5] | A real device shown with the real product | A real screenshot with little framing |

## Y: Layout

| ID | Sign | What gives it away | Wave | Strength | Evidence | Earned when | Fix |
|---|---|---|---|---|---|---|---|
| Y1 | Three in a row | Three equal cards, each with an icon, a title and two lines. Origin: the layout that tutorials used to show a grid [8] | 1 | Strong | Confirmed [2][3][4][5][6][8][9][12][14] | The content really is three equal things | One large and two small; unequal widths; drop a column |
| Y2 | Identical card grid | Three or four cards of one size with one inner layout | 1 | Combo | Confirmed [1][2][3][5] | Catalogue grids, feeds | Vary proportions by importance |
| Y3 | Centred symmetrical composition | Everything centred and stacked: label, headline, subhead, button. Becomes decisive with C2, T1 and Y1 (see D1) | 1 | Combo | Confirmed [2][3][4][5][6][9][12] | A single short focal line | Hang the content from one edge; a 60/40 split |
| Y4 | Big number with a small label | A row of stats, each a large figure over a caption, often with a gradient accent | any | Strong | Confirmed [1][2] | The numbers are the subject | Use it only when it is the best way to show the content [1] |
| Y5 | Stock order | Headline area, three features, testimonials, call to action, in that order | 1 | Combo | Confirmed [4][9] | | Lead with the most characteristic thing in the subject's world [1] |
| Y6 | 01 / 02 / 03 markers | Numbered labels on content that is not a sequence | 2 | Combo | Confirmed [1][5] | A real process, timeline or page count | Number only real sequences |
| Y7 | Three plan cards | Three choice cards side by side | 1 | Combo | One source [6][9] | Three real options | |
| Y8 | Uniform spacing | The same padding on every card and section, often 24 px | any | Weak | Confirmed [2][3][6][7] | | Vary spacing to show what belongs together |
| Y9 | Broadsheet layout | Thin rules, zero radius and dense newspaper columns on content that is not editorial | 2 | Combo | One source [1] | Editorial content | |

## T: Type

| ID | Sign | What gives it away | Wave | Strength | Evidence | Earned when | Fix |
|---|---|---|---|---|---|---|---|
| T1 | One neutral sans for everything | Inter, Roboto, Arial, Open Sans or the system font for headline and body alike. Rated lowest in one catalogue [2] and highest in another [6] | 1 | Combo | Confirmed [2][3][4][5][6][7][8][9][10][11] | Chosen for a technical subject, or paired with a face that has character [8][11] | One display face and one body face that are clearly different [1] |
| T2 | Serif display or italic serif headline | A large high-contrast or italic serif, most often on cream. Instrument Serif is named as the new lazy default [23] | 2 | Combo | Confirmed [1][5][15][23]. Also recommended as the fix for T1 by [3][6][11], which is how the second wave arose | The subject is editorial or literary | A face chosen for this subject |
| T3 | One accented word in the headline | One word or phrase in italic, bold or another colour | 2 | Combo | Confirmed [1][5] | | Let the whole type treatment carry the headline |
| T4 | Small spaced capitals above every heading | A tracked-out label in capitals over each title | 2 | Combo | Confirmed [1][5]. Recommended as a fix by [3] | The label adds information the heading does not | Remove labels that repeat the heading |
| T5 | Monospace for small labels | A code typeface on labels that are not code | 2 | Combo | Confirmed [1][2] | Real code or data | The body face at a smaller size |
| T6 | Strings joined with middle dots | "A · B · C" | 2 | Weak | One source [1] | | |
| T7 | Micro type | Scattered labels too small to read at the size the image is shown | any | Weak | One source [6] | | Raise to a readable floor |
| T8 | Title Case on every line | "Get Started Today For Free" | any | Weak | One source [3] | Names and titles | Sentence case |

## I: Icons and decoration

| ID | Sign | What gives it away | Wave | Strength | Evidence | Earned when | Fix |
|---|---|---|---|---|---|---|---|
| I1 | Uniform thin-line icons | Every icon from one line set, at one size and weight, one above every card | 1 | Combo | Confirmed [2][4][8]. The set's name does not matter (see X4) | Few icons, each carrying meaning | Fewer icons; a set matched to the weight of the type |
| I2 | Emoji | Emoji as icons, as bullets or in headings | 1 | Combo | Confirmed [3][5][6][10] | Casual social copy | A proper icon or none |
| I3 | Sparkles | A sparkle icon or emoji beside anything called AI. Ranked first by one production team [6] | 1 | Strong | Confirmed [3][6][21] | | An icon true to the function |
| I4 | Arrows | "→" after every link and button label; on flyers, arrows scattered about | any | Combo | Confirmed [1][4][24] | An arrow that shows a real direction or flow | Drop it; the label is enough |
| I5 | Tick lists | Rows of green ticks | any | Combo | In layouts: one source. On generated flyers: Confirmed [24][25] | A real checklist | A plain list, or prose |
| I6 | Mixed icon styles | Line, filled and emoji icons together | any | Combo | Confirmed [3][5] | | One set, one weight |
| I7 | Decorative mini charts | Tiny line or bar charts that carry no data | any | Combo | One source [2] | Real data | Remove, or show real figures |

## W: Words inside the image

One source puts it this way: "Copy can make a design feel as templated as the design itself" [1].

| ID | Sign | Example | Wave | Strength | Evidence | Fix |
|---|---|---|---|---|---|---|
| W1 | Invented stats and testimonials | "10,000+ users", "10× faster", "Sarah J., CEO" | any | Strong | Confirmed [3][5][9] | Real figures and real names, or none |
| W2 | Three-word slogans | "Build faster. Ship smarter." "Empower. Leverage. Unlock." | any | Combo | Confirmed [3][7][8] | One plain sentence about what the thing is |
| W3 | A headline that could belong to anyone | "Scale without limits." | any | Combo | Confirmed [6][7][8] | Name the thing and what it does |
| W4 | Generic button labels | "Get Started", "Learn More" on every block | any | Combo | Confirmed [2][6][9] | Say what happens next |
| W5 | Subhead that repeats the headline | | any | Combo | Confirmed [2][12] | Cut the subhead or make it add a fact |
| W6 | Dash label | "WORD — fragment" with a spaced em-dash; a line that opens with a dash | 2 | Combo | Confirmed [1][10]. One list recommends em-dashes as good typography [5] | A full phrase, or a colon |
| W7 | Filler verbs | Empower, leverage, unlock, elevate | any | Combo | Confirmed [3][9] | The plain verb |
| W8 | "AI-powered" label | Naming the feature AI, or naming the model | any | Combo | One source [6] | Name the function by what it does |

## D: Decisive combinations

When one of these is present and unearned, the verdict is at least "Default look", whatever the score.

| ID | Combination | Source |
|---|---|---|
| D1 | C2 two-colour gradient + T1 one neutral sans + Y3 centred + Y1 three in a row | [3][11] |
| D2 | C4 near-black ground with coloured glow, in purple or cyan | [2] |
| D3 | C6 cream ground + T2 serif display + C7 terracotta accent | [1] |
| D4 | Template chrome: four or more of T4, T5, T6, W6, I4 and C12 | [1] |
| D5 | The card kit: S1 or Y2 identical rounded cards + S3 one radius + G4 the same soft shadow | [1] |

## X: Contested items

Each of these is named as a sign by one source and recommended as the fix by another. Do not score them by name, and do not reach for them as the automatic replacement. Swapping one default for the most-recommended alternative is how the second wave was made.

| ID | Item | Named as a sign by | Recommended as the fix by |
|---|---|---|---|
| X1 | Bento grid (tiles of mixed sizes in one block) | [22] | [3][4] |
| X2 | Geist | [4][10] | [6][11][18] |
| X3 | Space Grotesk | [11] | [3] |
| X4 | Lucide icons, by name | [4] | [3][5] |

Three scored signs are also recommended as fixes somewhere: T2 serif display [3][6][11], T4 capitals label [3] and the em-dash in W6 [5]. Score them as the tables say, and do not prescribe them as fixes.

If a bento grid is present, check one thing: do the tile sizes follow the importance of the content? If every tile has the same weight, the hierarchy is lost [22], and that counts as Y2.

## U: Unscored items

No source that was read names these as AI signs. Mention them when present, under their own heading, and leave them out of the score.

| ID | Item | Status |
|---|---|---|
| U1 | Dotted grid background | Described as "the Vercel aesthetic" [18], never as an AI sign |
| U2 | Grey placeholder bars (skeleton screens) | One list recommends them as good practice [3] |
| U3 | Starburst shapes | No source. The sparkle is a different, confirmed sign (I3) |
| U4 | Coloured line on the bottom edge of a card, button or headline | Sources name the left and top edge only (S5). Nearest match: a "gradient accent line" under a big number [2] |
| U5 | Grain over gradients | One list recommends low-opacity grain as a fix [5] |
