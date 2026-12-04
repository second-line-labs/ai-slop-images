#!/usr/bin/env python3
"""Measure the colours of a finished image, and optionally write a small copy.

Prints the ground colour, the main colours with their share of the image, the
bright hue families, and flags keyed to references/layout-signs.md and
references/picture-signs.md. Needs Pillow.

The flags are measurements, not a verdict. A cream ground is a fact about the
pixels; whether it is a default or a choice is for the reviewer to decide.

Usage:
    python image_palette.py IMAGE [IMAGE ...] [--thumb WIDTH] [--out FOLDER] [--json]

    --thumb WIDTH   also write a copy WIDTH pixels wide, to look at the image at
                    the size a viewer sees it
    --out FOLDER    where to write the small copy (default: the system temp folder)
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slop_colours as sc  # noqa: E402

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    Image = None

WORK_SIZE = 360       # ground and main colours are measured on a copy this size
FINE_SIZE = 900       # accents are counted on a larger copy
GROUND_TOLERANCE = 12  # how far a border pixel may differ from the ground and still count


def load(path):
    image = Image.open(path)
    if image.mode in ("RGBA", "LA") or (image.mode == "P" and "transparency" in image.info):
        image = image.convert("RGBA")
        backdrop = Image.new("RGBA", image.size, (255, 255, 255, 255))
        image = Image.alpha_composite(backdrop, image)
    return image.convert("RGB")


def mean(pixels):
    count = max(1, len(pixels))
    return tuple(round(sum(p[i] for p in pixels) / count) for i in range(3))


def ground_of(pixels, width, height):
    """The colour of the outer edge of the image, and how much of the edge it covers."""
    ring = max(2, round(min(width, height) * 0.04))
    border = [pixels[y * width + x] for y in range(height) for x in range(width)
              if x < ring or x >= width - ring or y < ring or y >= height - ring]
    bucket = Counter((r >> 3, g >> 3, b >> 3) for r, g, b in border).most_common(1)[0][0]
    colour = mean([p for p in border if (p[0] >> 3, p[1] >> 3, p[2] >> 3) == bucket])
    near = sum(1 for p in border if max(abs(p[i] - colour[i]) for i in range(3)) <= GROUND_TOLERANCE)
    return colour, near / len(border)


def main_colours(small):
    quantised = small.quantize(colors=10, method=Image.Quantize.MEDIANCUT)
    palette = quantised.getpalette()
    total = small.size[0] * small.size[1]
    colours = []
    for count, index in sorted(quantised.getcolors(), reverse=True):
        rgb = tuple(palette[index * 3:index * 3 + 3])
        if count / total >= 0.015:
            colours.append((rgb, count / total))
    return colours


def analyse(path, thumb=None, out=None):
    image = load(path)
    small = image.copy()
    small.thumbnail((WORK_SIZE, WORK_SIZE))
    width, height = small.size
    pixels = list(small.getdata())
    total = len(pixels)

    ground, ground_share = ground_of(pixels, width, height)
    flat = ground_share >= 0.5

    # Accents are often thin type, which a small copy blends into the ground. Count
    # them on a larger copy, one test per distinct colour (low bits dropped).
    fine = image.copy()
    fine.thumbnail((FINE_SIZE, FINE_SIZE))
    fine_total = fine.size[0] * fine.size[1]
    distinct = fine.point(lambda v: v & 0xFC).getcolors(maxcolors=fine_total)
    family_count = Counter()
    family_sum = defaultdict(lambda: [0, 0, 0])
    special = Counter()
    for count, p in distinct:
        if sc.is_bright(p):
            name = sc.hue_family(sc.hls(p)[0])
            family_count[name] += count
            for i in range(3):
                family_sum[name][i] += p[i] * count
        if sc.is_violet(p):
            special["violet"] += count
        if sc.is_terracotta(p):
            special["terracotta"] += count
        if sc.is_acid_green(p):
            special["acid green"] += count
        if sc.is_vermilion(p):
            special["vermilion"] += count
    special = Counter({name: count * total / fine_total for name, count in special.items()})
    bright = {name: (count / fine_total, tuple(round(v / count) for v in family_sum[name]))
              for name, count in family_count.items() if count / fine_total >= 0.002}

    flags = []
    if flat:
        if sc.is_pure_white(ground) or sc.is_pure_black(ground):
            flags.append(("C10", "the ground is %s" % sc.describe(ground)))
        elif sc.is_cream(ground):
            flags.append(("C6", "cream ground %s, in the family of the #F4F1EA default" % sc.to_hex(ground)))
        if sc.is_near_black(ground) and not sc.is_pure_black(ground):
            flags.append(("C12", "near-black ground %s" % sc.to_hex(ground)))
    # Measured on flat grounds only: in a photo, skin, wood and brick fall in the same range.
    if flat and special["terracotta"] / total >= 0.0015:
        flags.append(("C7", "terracotta or clay covers %.1f%% of the image"
                      % (100 * special["terracotta"] / total)))
    if special["violet"] / total >= 0.03:
        flags.append(("C1", "indigo or violet covers %.1f%% of the image"
                      % (100 * special["violet"] / total)))
    if flat and sc.is_near_black(ground):
        if special["violet"] / total >= 0.005 or "cyan" in bright:
            flags.append(("C4", "dark ground with violet or cyan light: check for glow"))
        accent = (special["acid green"] + special["vermilion"]) / total
        others = [n for n in bright if n not in ("green", "yellow", "red", "orange")]
        if accent >= 0.003 and len(others) <= 1:
            flags.append(("C8", "dark ground with an acid-green or vermilion accent"))
    if len(bright) >= 5:
        flags.append(("C3", "%d bright hue families: %s" % (len(bright), ", ".join(sorted(bright)))))

    cast = None
    if not flat:
        ranked = sorted(pixels, key=sc.luminance, reverse=True)
        highlights = mean(ranked[:max(1, total // 10)])
        overall = mean(pixels)
        lean = ((highlights[0] + highlights[1]) / 2 - highlights[2]) / 255
        cast = {"highlights": sc.to_hex(highlights), "overall": sc.to_hex(overall),
                "warm_lean": round(lean, 3)}
        if lean >= 0.07:
            flags.append(("P6", "the highlights lean warm by %.2f (neutral is about 0.00 to 0.04): "
                                "if the scene has no warm light source, this is the yellow cast" % lean))

    result = {
        "file": os.path.basename(path),
        "size": "%dx%d" % image.size,
        "ground": {"hex": sc.to_hex(ground), "label": sc.describe(ground),
                   "share_of_border": round(ground_share, 2), "flat": flat},
        "colours": [{"hex": sc.to_hex(rgb), "share": round(share, 3), "label": sc.describe(rgb)}
                    for rgb, share in main_colours(small)],
        "bright_families": {name: {"share": round(share, 4), "hex": sc.to_hex(rgb)}
                            for name, (share, rgb) in sorted(bright.items())},
        "flags": [{"id": sign, "what": what} for sign, what in flags],
        "cast": cast,
    }
    if thumb:
        folder = out or tempfile.gettempdir()
        os.makedirs(folder, exist_ok=True)
        copy = image.copy()
        copy.thumbnail((thumb, 10 ** 6))
        stem = os.path.splitext(os.path.basename(path))[0]
        target = os.path.abspath(os.path.join(folder, "%s_thumb%d.png" % (stem, thumb)))
        copy.save(target)
        result["thumb"] = target
    return result


def print_text(result):
    ground = result["ground"]
    print("%s  %s" % (result["file"], result["size"]))
    if ground["flat"]:
        print("  ground   %s %s (%d%% of the border)"
              % (ground["hex"], ground["label"], round(100 * ground["share_of_border"])))
    else:
        print("  ground   no single ground colour: a photo, or a busy edge "
              "(most common %s, %d%% of the border)"
              % (ground["hex"], round(100 * ground["share_of_border"])))
    print("  colours  " + " | ".join("%s %d%% %s" % (c["hex"], round(100 * c["share"]), c["label"])
                                     for c in result["colours"]))
    if result["bright_families"]:
        print("  bright   " + " | ".join("%s %.1f%% %s" % (name, 100 * v["share"], v["hex"])
                                         for name, v in result["bright_families"].items()))
    else:
        print("  bright   none")
    if result["cast"]:
        cast = result["cast"]
        print("  cast     highlights %s, overall %s, warm lean %.2f"
              % (cast["highlights"], cast["overall"], cast["warm_lean"]))
    else:
        print("  cast     not measured (flat ground)")
    if result["flags"]:
        for flag in result["flags"]:
            print("  flag     %-4s %s" % (flag["id"], flag["what"]))
    else:
        print("  flag     none")
    if "thumb" in result:
        print("  thumb    " + result["thumb"])


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("images", nargs="+")
    parser.add_argument("--thumb", type=int, metavar="WIDTH")
    parser.add_argument("--out", metavar="FOLDER")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    if Image is None:
        print("image_palette.py needs Pillow: python -m pip install Pillow", file=sys.stderr)
        return 1
    results = []
    for path in args.images:
        if not os.path.isfile(path):
            print("not found: " + path, file=sys.stderr)
            continue
        results.append(analyse(path, args.thumb, args.out))
    if not results:
        return 1
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for i, result in enumerate(results):
            if i:
                print()
            print_text(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
