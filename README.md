# ai-slop-images

A Claude skill that reviews a still image for the design defaults that make it read as AI-made or templated ("AI slop"), and removes them when asked.

![Before and after: coloured glow on near-black](examples/pairs/03-coloured-glow-on-near-black.png)

It covers two kinds of image:

- **Layouts built in code and rendered to a picture:** listing images, covers, thumbnails, social posts, pins, carousels, banners, ads, flyers, posters, infographics, page mockups.
- **Pictures from an image generator:** photo-style pictures, graphics with text in them, icons, logos and patterns.

Slide decks and video are out of scope. Illustrations and 3D renders were not researched.

## What a review gives you

- A verdict for the layout: **Clean**, **Traces**, **Default look** or **Rebuild**, from a score you can check.
- A separate verdict for a generated picture: **Shows it**, **Some marks** or **No visible marks**.
- Every sign found, where it sits in the image, how strong it is, and the fix.
- Who would notice it: designers only, or ordinary viewers too.
- What in the image is worth keeping.
- The order in which to fix things.

The skill reviews by default. It changes an image only when you ask.

## What it can fix

| You have | What the skill does |
|---|---|
| The source (HTML, CSS, SVG, a component file) | Plans the fix, edits a copy of the source, renders it and scores it again |
| Only a flat image of a layout | Small fixes on a copy (a crop, a colour-cast correction, real type over generated lettering). For anything larger it writes a rebuild brief, or rebuilds the layout in code when the content can be read off the image. The [examples](EXAMPLES.md) were made this way |
| A picture from an image generator | Fixes that do not need the generator: text set in a real font, colour correction, checks of objects and counts. It does not regenerate the picture |

Replacements are taken from the image's own subject: its materials, colours, vocabulary and real content. A fix is always made on a copy, and a full rebuild waits for your yes.

## How it judges

The method follows from what the sources behind the catalogue say.

1. **One sign proves little.** Rounded corners, Inter and three columns all appear in good human work. An image reads as generated when several defaults arrive together, so the verdict comes from a score and from named combinations.
2. **There are two default looks, and the second is the escape from the first.** The first is the purple gradient, one neutral sans, rounded shadow cards and three boxes in a row. The second is a cream ground, a serif headline, a terracotta accent, small monospace capitals and thin rules. People who banned the first look landed in the second. So a fix is never "the opposite of what is there".
3. **The published fix lists contradict each other.** Bento grids, Geist, Space Grotesk, Lucide icons, serif headlines and em-dashes are each a sign in one list and the cure in another. Those items are listed as contested and are never scored by name.
4. **Layout signs are designers' signs.** They were named by designers and developers. No source shows that an ordinary viewer recognises any single one. Every report says so.
5. **Nobody can tell by eye how a picture was made.** In the studies cited, people caught generated pictures 54% to 76% of the time. The skill reports what is visible and never states that an image is or is not generated.

### The score

Each sign that counts is worth 2 points if it is Strong, 1 if it is Combo (a sign only together with others) and 0 if it is Weak.

| Score | Verdict | Meaning |
|---|---|---|
| 0 to 1 | Clean | No pattern |
| 2 to 3 | Traces | One or two defaults show. A designer would notice |
| 4 to 6 | Default look | Reads as an unedited AI layout to anyone who knows the look |
| 7 or more | Rebuild | Defaults carry the whole image. Patching will not change how it reads |

- A decisive combination lifts the verdict to at least Default look.
- A sign that the content visibly requires is "earned" and scores nothing. Three columns are earned when the product has exactly three parts.
- The bands are a working rule adapted from two tools that count or weigh signs. They are not a measured threshold.

## Install

Built and tested in Claude Code. You need Python 3, and Pillow for the image script.

For all your projects, copy the skill folder into your personal skills folder:

```
# macOS, Linux
cp -r skills/ai-slop-images ~/.claude/skills/

# Windows PowerShell
Copy-Item -Recurse skills\ai-slop-images $HOME\.claude\skills\
```

For one project, copy it into that project's `.claude/skills/` folder.

Then install Pillow:

```
pip install pillow
```

Start a new session. The skill loads when you ask for a review, or when you call it by name with `/ai-slop-images`.

## Use

Ask in plain words and give the image, the source, or both:

- "Does this cover look AI-made?" with `cover.png`
- "Review `hero.html` with ai-slop-images, then fix what counts."
- "Make a pin for a sourdough course that does not read as AI-made." The skill plans from the subject, builds, and reviews its own result before handing it over.

If you have your own design likes and dislikes, say so. They are reported under a separate heading and never change the score.

## Patterns it checks

The catalogue holds **59 layout signs**, **19 picture signs** and **5 decisive combinations**. 9 more items are listed but never scored.

The tables below are the short version. The reference files in `skills/ai-slop-images/references/` are the full version: each row there also has its evidence, its sources, and the condition under which the sign is a real choice and scores nothing.

### Layouts

<details>
<summary><b>Colour</b> (C1 to C13)</summary>

| ID | Pattern | What gives it away | Strength | Fix |
|---|---|---|---|---|
| C1 | Indigo or violet as the brand colour | `indigo-500`, `violet-500`, `#667eea`, `#764ba2`, `#6366f1`. The same colour on buttons, links, borders and badges at once. Origin: indigo was Tailwind's default button colour | Strong | Four to six named colours with roles, drawn from the subject |
| C2 | Two-colour gradient | Purple to blue or pink, often at 135 degrees, on the main area and on buttons | Strong | Flat colour, or a one-hue gradient |
| C3 | Rainbow colours | Gradient text across several hues. A row of pills, each in a different bright colour. Rainbow borders | Combo | One or two status colours; mark the rest with weight or a dot |
| C4 | Coloured glow on near-black | Ground between `#0a0a0a` and `#1a1a1a` with purple or cyan glow around cards and buttons | Strong | Remove the glow; build depth with layers and thin lines |
| C5 | Neon accents | Saturated green, pink or cyan on dark; glowing text | Combo | Keep glow for one element at most |
| C6 | Cream ground | Warm off-white near `#F4F1EA` behind everything | Combo | A ground taken from the subject; a neutral tinted toward the palette |
| C7 | Terracotta or clay accent | Accent near `#D97757`. One source calls it the Claude accent, so on someone else's design it reads as a tell | Combo | An accent from the subject's own world |
| C8 | Near-black with one acid-green or vermilion accent | The second-wave answer to "make it look technical" | Combo | Take the palette from the subject |
| C9 | Dull pastel | Low-saturation tints with soft shadows; a pastel accent too weak to read on white | Weak | Accents that pass contrast for text (4.5 to 1) |
| C10 | Pure white or pure black ground | Exactly `#ffffff` or `#000000` | Weak | Tint the ground toward the palette's hue |
| C11 | Stock emerald for success | `#10B981` on every tick and success mark | Weak | A green from the palette's own hue family |
| C12 | Tinted near-black standing in for black | `#0B0B0B`, `#111` | Weak |  |
| C13 | Grey text on a coloured ground | `#666` or `#999` text on colour or dark | Combo | Tint the text toward the ground |

</details>

<details>
<summary><b>Gradient and light</b> (G1 to G6)</summary>

| ID | Pattern | What gives it away | Strength | Fix |
|---|---|---|---|---|
| G1 | Blurred orbs | Blurred circles or soft colour spots drifting behind the headline | Strong | Remove; let the type or the subject carry the image |
| G2 | Mesh or aurora background | Flowing blobs of purple, pink and cyan that carry no information | Strong | A solid ground, or a picture that means something |
| G3 | Glass panels | Frosted, see-through panels in layers; glow borders. One or two are fine; three or more is a pattern | Combo | One glass element at most; solid panels |
| G4 | The same soft shadow under everything | `rgba(0,0,0,.1)` under every card; a card with shadow, border and background contrast at once | Combo | Pick one of shadow, border or background contrast |
| G5 | Glowing hairline borders | A 1 px gradient border; glow rings; a thin border with a wide blur | Combo | A plain thin border or none |
| G6 | Gradient-filled text | A headline or big number filled with a gradient | Strong | Solid ink; vary weight |

</details>

<details>
<summary><b>Shape and containers</b> (S1 to S8)</summary>

| ID | Pattern | What gives it away | Strength | Fix |
|---|---|---|---|---|
| S1 | Every block in a card | Each piece of content in its own rounded, shadowed box; more container than content | Combo | Rows, a table or open layout where no grouping exists |
| S2 | Card inside a card | A framed surface inside another framed surface | Strong | One layer of containment |
| S3 | One radius on everything | 12 to 16 px on cards, buttons and inputs alike | Combo | Small for inline items, medium for cards, none for utility surfaces |
| S4 | Lines and rectangles as filler | The same rule between all sections; dividers between every element; floating shapes around the headline. Second wave: thin rules everywhere | Combo | White space as the divider |
| S5 | One-edge accent on a card | A thick coloured border on the **left** or **top** edge only | Combo | A thin border all round, a tint, or nothing |
| S6 | Icon in a tinted tile above each heading | The same small circle or rounded square with an icon on every card | Combo | Vary placement, or drop the icon |
| S7 | Pill badge above the headline | A small rounded label floating over the main title | Combo | Remove, or fold the words into the headline |
| S8 | Re-drawn interface frames | A drawn terminal window, fake browser bar, phone outline or tilted device used as decoration | Combo | A real screenshot with little framing |

</details>

<details>
<summary><b>Layout</b> (Y1 to Y9)</summary>

| ID | Pattern | What gives it away | Strength | Fix |
|---|---|---|---|---|
| Y1 | Three in a row | Three equal cards, each with an icon, a title and two lines. Origin: the layout that tutorials used to show a grid | Strong | One large and two small; unequal widths; drop a column |
| Y2 | Identical card grid | Three or four cards of one size with one inner layout | Combo | Vary proportions by importance |
| Y3 | Centred symmetrical composition | Everything centred and stacked: label, headline, subhead, button. Becomes decisive with C2, T1 and Y1 (see D1) | Combo | Hang the content from one edge; a 60/40 split |
| Y4 | Big number with a small label | A row of stats, each a large figure over a caption, often with a gradient accent | Strong | Use it only when it is the best way to show the content |
| Y5 | Stock order | Headline area, three features, testimonials, call to action, in that order | Combo | Lead with the most characteristic thing in the subject's world |
| Y6 | 01 / 02 / 03 markers | Numbered labels on content that is not a sequence | Combo | Number only real sequences |
| Y7 | Three plan cards | Three choice cards side by side | Combo |  |
| Y8 | Uniform spacing | The same padding on every card and section, often 24 px | Weak | Vary spacing to show what belongs together |
| Y9 | Broadsheet layout | Thin rules, zero radius and dense newspaper columns on content that is not editorial | Combo |  |

</details>

<details>
<summary><b>Type</b> (T1 to T8)</summary>

| ID | Pattern | What gives it away | Strength | Fix |
|---|---|---|---|---|
| T1 | One neutral sans for everything | Inter, Roboto, Arial, Open Sans or the system font for headline and body alike. Rated lowest in one catalogue and highest in another | Combo | One display face and one body face that are clearly different |
| T2 | Serif display or italic serif headline | A large high-contrast or italic serif, most often on cream. Instrument Serif is named as the new lazy default | Combo | A face chosen for this subject |
| T3 | One accented word in the headline | One word or phrase in italic, bold or another colour | Combo | Let the whole type treatment carry the headline |
| T4 | Small spaced capitals above every heading | A tracked-out label in capitals over each title | Combo | Remove labels that repeat the heading |
| T5 | Monospace for small labels | A code typeface on labels that are not code | Combo | The body face at a smaller size |
| T6 | Strings joined with middle dots | "A · B · C" | Weak |  |
| T7 | Micro type | Scattered labels too small to read at the size the image is shown | Weak | Raise to a readable floor |
| T8 | Title Case on every line | "Get Started Today For Free" | Weak | Sentence case |

</details>

<details>
<summary><b>Icons and decoration</b> (I1 to I7)</summary>

| ID | Pattern | What gives it away | Strength | Fix |
|---|---|---|---|---|
| I1 | Uniform thin-line icons | Every icon from one line set, at one size and weight, one above every card | Combo | Fewer icons; a set matched to the weight of the type |
| I2 | Emoji | Emoji as icons, as bullets or in headings | Combo | A proper icon or none |
| I3 | Sparkles | A sparkle icon or emoji beside anything called AI. Ranked first by one production team | Strong | An icon true to the function |
| I4 | Arrows | "→" after every link and button label; on flyers, arrows scattered about | Combo | Drop it; the label is enough |
| I5 | Tick lists | Rows of green ticks | Combo | A plain list, or prose |
| I6 | Mixed icon styles | Line, filled and emoji icons together | Combo | One set, one weight |
| I7 | Decorative mini charts | Tiny line or bar charts that carry no data | Combo | Remove, or show real figures |

</details>

<details>
<summary><b>Words inside the image</b> (W1 to W8)</summary>

| ID | Pattern | Example | Strength | Fix |
|---|---|---|---|---|
| W1 | Invented stats and testimonials | "10,000+ users", "10× faster", "Sarah J., CEO" | Strong | Real figures and real names, or none |
| W2 | Three-word slogans | "Build faster. Ship smarter." "Empower. Leverage. Unlock." | Combo | One plain sentence about what the thing is |
| W3 | A headline that could belong to anyone | "Scale without limits." | Combo | Name the thing and what it does |
| W4 | Generic button labels | "Get Started", "Learn More" on every block | Combo | Say what happens next |
| W5 | Subhead that repeats the headline |  | Combo | Cut the subhead or make it add a fact |
| W6 | Dash label | "WORD — fragment" with a spaced em-dash; a line that opens with a dash | Combo | A full phrase, or a colon |
| W7 | Filler verbs | Empower, leverage, unlock, elevate | Combo | The plain verb |
| W8 | "AI-powered" label | Naming the feature AI, or naming the model | Combo | Name the function by what it does |

</details>

### Decisive combinations

When one of these is present and the content does not require it, the verdict is at least Default look, whatever the score.

<details>
<summary><b>Decisive combinations</b> (D1 to D5)</summary>

| ID | Combination |
|---|---|
| D1 | C2 two-colour gradient + T1 one neutral sans + Y3 centred + Y1 three in a row |
| D2 | C4 near-black ground with coloured glow, in purple or cyan |
| D3 | C6 cream ground + T2 serif display + C7 terracotta accent |
| D4 | Template chrome: four or more of T4, T5, T6, W6, I4 and C12 |
| D5 | The card kit: S1 or Y2 identical rounded cards + S3 one radius + G4 the same soft shadow |

</details>

### Listed, never scored

Contested items are a sign in one published list and the recommended fix in another. Unscored items are named by no source that was read. Both are mentioned in a report when present and left out of the score.

<details>
<summary><b>Contested</b> (X1 to X4)</summary>

| ID | Item |
|---|---|
| X1 | Bento grid (tiles of mixed sizes in one block) |
| X2 | Geist |
| X3 | Space Grotesk |
| X4 | Lucide icons, by name |

</details>

<details>
<summary><b>Unscored</b> (U1 to U5)</summary>

| ID | Item | Why it is not scored |
|---|---|---|
| U1 | Dotted grid background | Described as "the Vercel aesthetic", never as an AI sign |
| U2 | Grey placeholder bars (skeleton screens) | One list recommends them as good practice |
| U3 | Starburst shapes | No source. The sparkle is a different, confirmed sign (I3) |
| U4 | Coloured line on the bottom edge of a card, button or headline | Sources name the left and top edge only (S5). Nearest match: a "gradient accent line" under a big number |
| U5 | Grain over gradients | One list recommends low-opacity grain as a fix |

</details>

### Generated pictures

<details>
<summary><b>Photo-style pictures</b> (P1 to P8)</summary>

| ID | Pattern | What gives it away | Strength | Do viewers notice? | Fix |
|---|---|---|---|---|---|
| P1 | Waxy skin | No pores, no flaws, an airbrushed finish; hair that is too smooth | Strong | Yes: named in the Northwestern study | Use a real photo, or bring back real texture and flaws |
| P2 | Wrong anatomy | Body proportions off; hands. Now rare | Strong where present | Yes: the easiest sign in the study | Regenerate, or leave people out |
| P3 | Things that could not work | An object held the wrong way; a tool with no function; game pieces with marks that do not exist | Strong, and hard to see | Rarely: the hardest sign in the study | Check every object against how it is really used |
| P4 | Light and shadow that disagree | Shadow direction against the light; reflections that do not match | Combo |  | Match the light to one reference scene |
| P5 | Details that repeat or change | Jewellery that does not match; a background that repeats; things that should be countable and are not | Combo |  | Count and compare repeated objects |
| P6 | Colour cast | A warm yellow or sepia tint over the whole picture that the scene does not explain (one model family, since March 2025). Another family leans orange and teal | Strong | Yes: it became a public joke | Correct the white balance after generation. Asking the generator to avoid it often fails |
| P7 | Too clean | Plastic sheen, blown highlights, texture averaged away, a product that floats with no contact shadow, staged symmetry, a glossy cinematic finish | Combo |  | Start from a real photo of the real thing |
| P8 | Garbled text in the scene | Signs and labels that almost read. Now rare | Strong where present |  | Set the text yourself over the picture |

</details>

<details>
<summary><b>Graphics with text</b> (P9 to P15)</summary>

| ID | Pattern | What gives it away | Strength | Do viewers notice? | Fix |
|---|---|---|---|---|---|
| P9 | The generated-flyer look | Big bright text on a dark ground over a generated picture; a small box of generic icons in a bulleted list; lines coming off the text; bold or underlined words; arrows and ticks scattered about | Strong | **Yes.** This is the one look with a recorded public reaction. A widely shared parody reads "if this is your flyer, I'm not going, I'm not donating, I'm not sharing" | Set type and layout by hand or in code. Use the generator for the picture only |
| P10 | Type that is almost right | Uneven spacing and baselines; the same letter drawn differently in two places; stroke weight that changes | Strong |  | Real fonts, set outside the generator |
| P11 | Misspelled or invented labels | "diaphagm" on a school poster | Strong | Yes: examples spread as public mockery | Never let the generator write the words |
| P12 | Clutter | Too many photos, icons, badges, checklists and calls to action, all competing | Combo |  | Cut to one message |
| P13 | The same props on unrelated designs | Brushstroke banners, circular icons and horizontal dividers on a charity poster and a shop flyer alike | Combo |  | A layout specific to the purpose |
| P14 | Polished but says nothing | Glossy and vivid with no clear message | Combo |  | Decide the one thing the image must say |
| P15 | Wrong content | A diagram that looks right and is not | Strong |  | Check the content before the look |

</details>

<details>
<summary><b>Icons, logos and patterns</b> (P16 to P19)</summary>

| ID | Pattern | What gives it away | Strength | Fix |
|---|---|---|---|---|
| P16 | Icon set that does not match itself | Stroke width and level of detail change from icon to icon; too many tiny details; shapes off the pixel grid. Cause: each generation starts from nothing | Strong within a set | Fix stroke, corners and grid in a vector editor, or use a drawn set |
| P17 | Logo lettering | Letters that turn unreadable; mismatched stroke weights; one letter that seems to come from another font | Strong | Set the wordmark in a real font |
| P18 | Logo symbol | Too symmetrical, generic motif, "looks good and means nothing" | Weak |  |
| P19 | Pattern that does not tile | Tiles that do not join; motifs that change shape from repeat to repeat | Combo | Repeat the tile three by three and look at the joins |

</details>

## Examples

Ten real pages built with AI site builders, each rebuilt with one pattern removed. The pages are not named: their names and logos are blurred. All ten are in [EXAMPLES.md](EXAMPLES.md).

![Before and after: three plan cards](examples/pairs/08-three-plan-cards.png)

## Helper scripts

Two scripts measure. They do not judge.

```
python scripts/scan_source.py <source files or folder>
python scripts/image_palette.py <image> --thumb <display width> --out <a scratch folder>
```

- `scan_source.py` reads HTML, CSS, SVG, JSX and Tailwind classes and lists candidate signs with line numbers, keyed to the catalogue IDs. It ends with the signs it cannot see. Standard library only.
- `image_palette.py` reports the ground colour, the main colours, the bright hue families and a warm-cast reading for photos, and writes a small copy so the image can be judged at the size a viewer sees it. Needs Pillow.

To check both scripts against the sample files:

```
python skills/ai-slop-images/tests/run_tests.py
```

## Limits

- The catalogue is dated **2026-12-03**. Its own sources say such lists age within months, and a third default look should be expected. The skill flags itself as stale after six months.
- The layout sources are lists and tools written by practitioners. None measures how often a model produces a sign.
- The scripts find candidates in source text and pixels. A sign counts only when it is visible in the rendered image.
- A flat layout image is not repainted. See "What it can fix".
- The notes on platform rules are dated, and some come from trade press, not from the platform's own page.
- The skill never tells you whether an image was generated. Nobody can do that reliably by eye.

## Keeping the catalogue current

Add a sign when two independent sources name it. Move a sign to the contested section when a fix list starts recommending it. Keep one person's taste out of it. After any change to the catalogue or the scripts, run the tests.

## Sources

The 38 numbered sources behind the catalogue are in [sources.md](skills/ai-slop-images/references/sources.md), split into those read in full and those seen in search summaries only.

## Licence

MIT. See [LICENSE](LICENSE). It covers the skill, the catalogue, the scripts and the rebuilt examples in `examples/rebuilds/`.

The "before" half of each sheet in `examples/pairs/` is a screenshot of someone else's public page, with names and logos blurred. Those screenshots stay the property of their owners, are shown here for comment, and are not covered by the licence. If one is yours and you want it removed, open an issue.
