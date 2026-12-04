# Picture signs

Signs in pictures made by an image generator: photo-style pictures, graphics with text in them, and icons, logos and patterns. Catalogue date: **2026-12-03**. Numbers in square brackets refer to `sources.md`.

Illustrations and 3D renders were not researched. Say so if the image is one of those, and apply only the signs that clearly carry over.

## What looking can and cannot tell

| Study | Who | Result |
|---|---|---|
| Kamali et al., Northwestern, CHI 2025 [26] | More than 50,000 people, about 750,000 answers | Generated images spotted 76% of the time, real photos 74%. One second of viewing: 72%. Ten seconds: 80%. Individuals ranged from 32% to 100% |
| Roca et al., Microsoft, 2025 [27] | More than 12,500 people, about 287,000 answers | 62% overall. Best on portraits, worst on landscapes |
| Pavão, 2025 [29] | 165 people, deliberately hard images | 54% |

A July 2026 security article says "You can't reliably spot AI images by eye anymore" and calls the finger and garbled-text checks outdated [28].

So report what is visible and how it reads. Never state as fact that a picture is or is not generated. "No visible marks" is a statement about this review, and proves nothing about how the picture was made.

Simple portraits are harder to catch than group shots [26]. Landscapes are hardest of all [27].

## Photo-style pictures

| ID | Sign | What gives it away | Strength | Evidence | Viewers notice? | Fix |
|---|---|---|---|---|---|---|
| P1 | Waxy skin | No pores, no flaws, an airbrushed finish; hair that is too smooth | Strong | Confirmed [26][28] | Yes: named in the Northwestern study | Use a real photo, or bring back real texture and flaws |
| P2 | Wrong anatomy | Body proportions off; hands. Now rare | Strong where present | Confirmed [26][28] | Yes: the easiest sign in the study [26] | Regenerate, or leave people out |
| P3 | Things that could not work | An object held the wrong way; a tool with no function; game pieces with marks that do not exist | Strong, and hard to see | Confirmed [26] | Rarely: the hardest sign in the study [26] | Check every object against how it is really used |
| P4 | Light and shadow that disagree | Shadow direction against the light; reflections that do not match | Combo | Confirmed [26][28] | | Match the light to one reference scene |
| P5 | Details that repeat or change | Jewellery that does not match; a background that repeats; things that should be countable and are not | Combo | Confirmed [28] | | Count and compare repeated objects |
| P6 | Colour cast | A warm yellow or sepia tint over the whole picture that the scene does not explain (one model family, since March 2025). Another family leans orange and teal | Strong | Search summaries only [30] | Yes: it became a public joke [30] | Correct the white balance after generation. Asking the generator to avoid it often fails [30] |
| P7 | Too clean | Plastic sheen, blown highlights, texture averaged away, a product that floats with no contact shadow, staged symmetry, a glossy cinematic finish | Combo | Search summaries only, one vendor [31] | | Start from a real photo of the real thing |
| P8 | Garbled text in the scene | Signs and labels that almost read. Now rare | Strong where present | Confirmed as fading [28] | | Set the text yourself over the picture |

## Graphics with text

| ID | Sign | What gives it away | Strength | Evidence | Viewers notice? | Fix |
|---|---|---|---|---|---|---|
| P9 | The generated-flyer look | Big bright text on a dark ground over a generated picture; a small box of generic icons in a bulleted list; lines coming off the text; bold or underlined words; arrows and ticks scattered about | Strong | Confirmed [24][25] | **Yes.** This is the one look with a recorded public reaction. A widely shared parody reads "if this is your flyer, I'm not going, I'm not donating, I'm not sharing" [24] | Set type and layout by hand or in code. Use the generator for the picture only |
| P10 | Type that is almost right | Uneven spacing and baselines; the same letter drawn differently in two places; stroke weight that changes | Strong | Confirmed [25][34] | | Real fonts, set outside the generator |
| P11 | Misspelled or invented labels | "diaphagm" on a school poster | Strong | Search summaries only [34] | Yes: examples spread as public mockery [34] | Never let the generator write the words |
| P12 | Clutter | Too many photos, icons, badges, checklists and calls to action, all competing | Combo | One source [25] | | Cut to one message |
| P13 | The same props on unrelated designs | Brushstroke banners, circular icons and horizontal dividers on a charity poster and a shop flyer alike | Combo | One source [25] | | A layout specific to the purpose |
| P14 | Polished but says nothing | Glossy and vivid with no clear message | Combo | One source [25] | | Decide the one thing the image must say |
| P15 | Wrong content | A diagram that looks right and is not | Strong | Search summaries only [34] | | Check the content before the look |

## Icons, logos and patterns

| ID | Sign | What gives it away | Strength | Evidence | Fix |
|---|---|---|---|---|---|
| P16 | Icon set that does not match itself | Stroke width and level of detail change from icon to icon; too many tiny details; shapes off the pixel grid. Cause: each generation starts from nothing | Strong within a set | Search summaries only; one source sells icons [32] | Fix stroke, corners and grid in a vector editor, or use a drawn set |
| P17 | Logo lettering | Letters that turn unreadable; mismatched stroke weights; one letter that seems to come from another font | Strong | Search summaries only [33] | Set the wordmark in a real font |
| P18 | Logo symbol | Too symmetrical, generic motif, "looks good and means nothing" | Weak | Search summaries only [33] | |
| P19 | Pattern that does not tile | Tiles that do not join; motifs that change shape from repeat to repeat | Combo | No source: a practical check | Repeat the tile three by three and look at the joins |

## How viewers react

- Generated ads were rated more "annoying", "boring" and "confusing" than traditional ads, and were remembered less (NIQ, 2,000 people, December 2024) [37].
- Almost 90% of consumers say they want to know whether an image is generated; 87% say authenticity matters (Getty Images survey) [37]. Both sources have a commercial interest.
- In ad studies the loss of trust appears mainly when people are told the image is generated. Undisclosed generated ad images reached the click rates of human-made ones, and more than 45% of them were taken for human-made [38].

The practical reading: a picture is punished when viewers know or suspect. The signs above are what raise the suspicion.

## Picture verdict

Give this separately from the layout score.

- **Shows it**: any Strong sign is visible, or the flyer look (P9) is present.
- **Some marks**: two or more Combo signs.
- **No visible marks**: nothing found. Add that this proves nothing about how the picture was made.
