---
name: ai-slop-images
description: Independent review of a still image for the design defaults that make it read as AI-made or templated ("AI slop"), and removal of those defaults. Covers layouts built in code and rendered to a picture (listing images, covers, thumbnails, social posts, pins, carousels, banners, ads, flyers, posters, infographics) and pictures from an image generator (photo-style, graphics with text, icons, logos, patterns). Use it whenever someone asks whether an image, cover, mockup or graphic looks AI-generated, generic, templated, vibe-coded or "like ChatGPT made it"; asks to de-slop it or make it look less AI; wants a design critique of an image before publishing; or asks for a new image that must not look AI-made, in which case run the review on your own result before handing it over. Not for slide decks, video, or text outside an image.
---

# AI-slop review for still images

Review an image the way an outside designer would: against a dated catalogue of defaults taken from public sources. No brand, shop or product is built into the catalogue. Then, if asked, replace the defaults with choices taken from the image's own subject.

Slide decks and video are out of scope: their signs have not been researched.

## What the research says, and why the method follows from it

1. **A single sign proves almost nothing.** Rounded corners, Inter, a cream ground and three columns all appear in good human work. Images read as generated when several defaults arrive together. So the verdict comes from a score and from named combinations, never from one item.
2. **There are two default looks, and the second is the escape from the first.** The first is the purple gradient, one neutral sans, rounded shadow cards and three boxes in a row. The second is a cream ground, a serif headline, a terracotta accent, small monospace capitals and thin rules. People who banned the first look landed in the second. So a fix is never "the opposite of what is there". It comes from the subject.
3. **The published fix lists contradict each other.** Bento grids, Geist, Space Grotesk, Lucide icons, serif headlines and em-dashes are each a sign in one list and the cure in another. So the catalogue has a contested section, and those items are neither scored by name nor used as the automatic replacement.
4. **Layout signs are designers' signs.** Every layout sign was named by designers and developers. No source shows that an ordinary viewer or buyer recognises any single one. Public reactions are recorded only for whole looks, such as the generated flyer. Say this in every report, so the reader can decide what is worth fixing.
5. **Nobody can tell by eye how a picture was made.** People catch generated pictures 54% to 76% of the time, and a model looking at pixels has the same limit. Report what is visible and how it reads. Never state that an image is or is not generated.

## Workflow

### 1. Set up the review

- **Mode.** Review only, unless the user asked for changes. "Does this look AI?" is a review. "Remove the AI look" is a review followed by a fix.
- **Material.** Note what you have: the source (HTML, CSS, SVG, a component file, or the prompt used with an image generator), the finished image, or both. If you have source and no image, render it with the project's own render step. If there is none, a headless browser works: `chrome --headless=new --hide-scrollbars --window-size=W,H --screenshot=out.png file:///path/page.html` (Edge takes the same flags).
- **Family.** A layout, a generated picture, or both (a generated photo inside a layout is common). Read `references/layout-signs.md` for layouts and `references/picture-signs.md` for pictures.
- **Brief.** The subject, who will see the image, where and at what size, and anything fixed in advance such as brand colours. If the user has not said, read it off the image, state your assumption in one line, and carry on. Ask only when you cannot tell what the image is for.
- **Format.** Read `references/format-notes.md` when the image is for a marketplace, a social feed, an ad or an infographic.

### 2. Gather evidence

Run the helpers from this skill's folder. They measure; they do not judge.

```
python scripts/scan_source.py <source files or folder>
python scripts/image_palette.py <image> --thumb <display width> --out <a scratch folder>
```

- `scan_source.py` lists candidate signs found in source text, with line numbers, keyed to the catalogue IDs. It ends with the signs it cannot see.
- `image_palette.py` reports the ground colour, the main colours, the bright hue families and a warm-cast reading for photos. `--thumb` writes a small copy so you can look at the image at the size a viewer sees it.

Then look at the image yourself, at full size and at display size. Go region by region: ground, headline, supporting text, containers, icons, pictures, small labels, words.

### 3. List the signs

- A sign counts when it is visible in the rendered image. Drop a scanner hit you cannot see. Add what the scanner missed.
- Count each sign once, however often it appears. When two signs describe the same visible thing, count the stronger one only.
- For each sign record the catalogue ID, where it sits in the image, and its strength.
- Sort every sign into one of four groups:
  - **Counts.** Present, and nothing in the content requires it.
  - **Earned.** The content visibly requires it, and you can say what requires it: three columns because the product has exactly three parts; numbered markers because the steps are a real sequence. The catalogue's "Earned when" column gives the test. "It suits the mood", "it looks premium" and "it was approved before" do not earn a sign. Earned signs score nothing.
  - **Fixed by brief.** The user or the brand has fixed it in advance. It scores as normal, because a viewer does not know the brief, and it is left alone in a fix.
  - **Contested or unscored** (IDs starting X or U). Listed under their own heading, never scored.

### 4. Score and give the verdict

For layouts:

```
score = 2 × (Strong signs that count) + 1 × (Combo signs that count)
```

| Score | Verdict | Meaning |
|---|---|---|
| 0 to 1 | **Clean** | No pattern |
| 2 to 3 | **Traces** | One or two defaults show. A designer would notice |
| 4 to 6 | **Default look** | Reads as an unedited AI layout to anyone who knows the look |
| 7 or more | **Rebuild** | Defaults carry the whole image. Patching will not change how it reads |

- A decisive combination (D1 to D5 in the catalogue) lifts the verdict to at least Default look.
- Weak signs score nothing. Three or more of them lift a score at the top of a band into the next band.
- Report how many of the counted signs are first wave and how many are second wave. That tells the reader which default the image sits in, and which one a careless fix would land in.

The bands are a working rule adapted from two tools that count or weigh signs. They are not a measured threshold. Say so if the user leans on the number.

For generated pictures, give the separate picture verdict defined at the end of `references/picture-signs.md`: Shows it, Some marks, or No visible marks.

### 5. Write the report

Write it for the person who asked, in plain words, with the verdict first. Use this structure and leave out any section that would be empty.

```
# AI-look review: <image name>

Reviewed <date> against the catalogue of <catalogue date>.
Seen as: <format and display size>. Brief assumed: <one line>.

## Verdict
<Clean | Traces | Default look | Rebuild>, score <n>. <One sentence saying why.>
First-wave signs: <n>. Second-wave signs: <n>. Decisive combination: <ID and name, or none>.
Picture: <Shows it | Some marks | No visible marks>.

## Signs that count
| Sign | Where in the image | Strength | Fix |

## Who would notice
<Two or three sentences. Layout signs: designers and developers; no evidence for ordinary
viewers. Picture signs: name the ones with recorded viewer reactions.>

## Earned, or fixed by brief
| Sign | Why it does not count, or why it stays |

## Contested or unscored
<Items present, one line each, with the reason they are not scored.>

## What to keep
<The things in this image that no default produces.>

## Fix order
<Numbered, most effect first. Only when the verdict is Traces or worse.>

## Limits of this review
<What could not be checked, and how old the catalogue is.>
```

Do not soften the verdict. If an image the user likes matches a default, say so, and say what the evidence shows about who would notice.

### 6. Fix, only when asked

Work on a copy. Save the fixed version under a new name beside the original, so the two can be compared and the original can be kept.

1. **Plan before touching anything.** For each sign in the fix order, write what replaces it and where in the subject the replacement comes from. Where the plan changes colour, type or layout, state it as a small set: four to six named colours with roles, one or two typefaces with roles, one layout idea, and the one thing that should carry the image.
2. **Test the plan against both waves.** Walk it through D1 to D5 and the contested list. Revise if the plan is cream with a serif and a clay accent, or near-black with one acid accent, or if it swaps one typeface for the alternative everybody recommends without a reason from the subject.
3. **Take replacements from the subject.** The subject's own materials, colours, vocabulary and real content are where choices come from that no default produces: a real screenshot or page of the thing, real numbers, the real names of its parts.
4. **Remove before you replace.** Orbs, glows, dividers, icon tiles and labels above headings carry no information. Most of them should go, with nothing in their place.
5. **Fix in order:** decisive combinations, then Strong signs, then Combo signs, until the verdict is Traces or Clean. Leave Weak signs, earned signs and signs fixed by brief.
6. **Change only what the fix order lists.** If the verdict is Rebuild, show the plan and wait for a yes before rebuilding, because a rebuild replaces a design the user may have approved.

When there is only a flat image and no source:
- Do not try to repaint a layout. Write a rebuild brief: what to keep, what to replace with what, and the plan from step 1. Offer to rebuild it in code if the content can be recovered from the image.
- Small pixel fixes on a copy are fine: a crop, a white-balance correction for a colour cast, or real type set over generated lettering.

For generated pictures:
- Keep words out of the generator. Set all text afterwards in a real font.
- Check every object against how it is really used, and count things that should be countable.
- Where the picture stands for a real product, a real photo or screenshot of that product beats any generated stand-in.
- Check the platform's current rules on generated images before publishing (see `references/format-notes.md`).

### 7. Check the fix

Render the fixed version, run both scripts again, and score it again. Report the score before and after, what changed, and what was left alone and why. Look specifically for new signs from the other wave: that is the usual way a fix fails. Look once more at display size.

## When you are making the image yourself

If the user asks for a new image that should not look AI-made, do steps 1 to 3 of the fix section before you build: plan from the subject, test the plan against both waves, then build. Review the result with the workflow above before handing it over, and include the verdict in what you report.

## Staying independent

- The catalogue is the yardstick. The user's earlier approvals, their taste and their other designs are not evidence that a sign is absent or earned.
- If the user or the project has its own design likes and dislikes, report them under a separate heading, "House preferences", and keep them out of the score. That way the independent reading and the house view can both be seen, and neither bends the other.
- Give the same review to an image you made yourself as to one handed to you.

## Keeping the catalogue current

The catalogue is dated 2026-12-03. The sources themselves say such lists age within months, and a third default look should be expected. If today is more than six months past the catalogue date, say so under "Limits of this review" and suggest a refresh.

To update it: add a sign when two independent sources name it, move a sign to the contested section when a fix list starts recommending it, and keep one person's taste out of it. After any change to the catalogue or the scripts, run `python tests/run_tests.py`.

## Files

- `references/layout-signs.md`: signs in layouts, with strength, evidence, when each is earned and the fix; the decisive combinations; contested and unscored items.
- `references/picture-signs.md`: signs in generated pictures, what the detection studies found, how viewers react, and the picture verdict.
- `references/format-notes.md`: notes for small display sizes, marketplaces, social feeds, ads and infographics.
- `references/sources.md`: the numbered sources behind every row.
- `scripts/scan_source.py`: candidate signs from layout source. Standard library only.
- `scripts/image_palette.py`: measured colours of a finished image, and a small copy. Needs Pillow.
- `scripts/slop_colours.py`: the colour families both scripts share.
- `tests/`: sample pages and `run_tests.py` for the two scripts.
