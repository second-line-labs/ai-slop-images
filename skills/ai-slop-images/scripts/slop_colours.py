"""Colour tests shared by scan_source.py and image_palette.py.

The colour families here are the measurable part of references/layout-signs.md:
which colours count as "violet", "cream", "terracotta" and so on. Keep the two
in step when the catalogue changes.
"""
from __future__ import annotations

import colorsys
import re

# Named colours that appear in gradients and backgrounds often enough to matter.
NAMED = {
    "white": (255, 255, 255), "black": (0, 0, 0), "red": (255, 0, 0),
    "orange": (255, 165, 0), "yellow": (255, 255, 0), "green": (0, 128, 0),
    "lime": (0, 255, 0), "teal": (0, 128, 128), "cyan": (0, 255, 255),
    "aqua": (0, 255, 255), "blue": (0, 0, 255), "navy": (0, 0, 128),
    "indigo": (75, 0, 130), "violet": (238, 130, 238), "purple": (128, 0, 128),
    "magenta": (255, 0, 255), "fuchsia": (255, 0, 255), "pink": (255, 192, 203),
    "hotpink": (255, 105, 180), "coral": (255, 127, 80), "gold": (255, 215, 0),
}

# Approximate hue of each Tailwind colour name, in degrees.
TAILWIND_HUE = {
    "red": 0, "orange": 25, "amber": 38, "yellow": 50, "lime": 85, "green": 140,
    "emerald": 160, "teal": 172, "cyan": 190, "sky": 200, "blue": 217,
    "indigo": 239, "violet": 258, "purple": 271, "fuchsia": 292, "pink": 330,
    "rose": 350,
}
TAILWIND_NEUTRAL = {"slate", "gray", "grey", "zinc", "neutral", "stone"}

HEX_RE = re.compile(r"#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})(?![\w-])")
RGB_RE = re.compile(
    r"rgba?\(\s*(\d{1,3})[\s,]+(\d{1,3})[\s,]+(\d{1,3})(?:\s*[,/]\s*([\d.]+%?))?\s*\)", re.I)
HSL_RE = re.compile(
    r"hsla?\(\s*([\d.]+)(?:deg)?[\s,]+([\d.]+)%[\s,]+([\d.]+)%(?:\s*[,/]\s*([\d.]+%?))?\s*\)", re.I)


def _alpha(text):
    if not text:
        return 1.0
    try:
        return float(text[:-1]) / 100 if text.endswith("%") else float(text)
    except ValueError:
        return 1.0


def parse_hex(digits):
    """'fff', 'ffffff' or 'ffffffaa' -> ((r, g, b), alpha)."""
    if len(digits) in (3, 4):
        digits = "".join(ch * 2 for ch in digits)
    rgb = tuple(int(digits[i:i + 2], 16) for i in (0, 2, 4))
    alpha = int(digits[6:8], 16) / 255 if len(digits) == 8 else 1.0
    return rgb, alpha


def find_colours(text):
    """Every hex, rgb() and hsl() colour in text: (start, end, rgb, alpha, raw)."""
    found = []
    for m in HEX_RE.finditer(text):
        before = text[max(0, m.start() - 12):m.start()].lower()
        if before.endswith(("href=\"", "href='", "url(", "url(\"", "url('")):
            continue  # a link to an anchor or an SVG reference, not a colour
        rgb, alpha = parse_hex(m.group(1))
        found.append((m.start(), m.end(), rgb, alpha, m.group(0)))
    for m in RGB_RE.finditer(text):
        rgb = tuple(min(255, int(m.group(i))) for i in (1, 2, 3))
        found.append((m.start(), m.end(), rgb, _alpha(m.group(4)), m.group(0)))
    for m in HSL_RE.finditer(text):
        h = float(m.group(1)) % 360 / 360
        s = min(100.0, float(m.group(2))) / 100
        light = min(100.0, float(m.group(3))) / 100
        r, g, b = colorsys.hls_to_rgb(h, light, s)
        rgb = (round(r * 255), round(g * 255), round(b * 255))
        found.append((m.start(), m.end(), rgb, _alpha(m.group(4)), m.group(0)))
    found.sort()
    return found


def to_hex(rgb):
    return "#%02X%02X%02X" % tuple(rgb)


def hls(rgb):
    """(hue in degrees, lightness 0-1, saturation 0-1)."""
    h, light, s = colorsys.rgb_to_hls(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255)
    return h * 360, light, s


def luminance(rgb):
    return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]


def hue_distance(a, b):
    d = abs(a - b) % 360
    return min(d, 360 - d)


def hue_family(hue):
    if hue >= 345 or hue < 15:
        return "red"
    if hue < 45:
        return "orange"
    if hue < 70:
        return "yellow"
    if hue < 165:
        return "green"
    if hue < 200:
        return "cyan"
    if hue < 226:
        return "blue"
    if hue < 296:
        return "violet"
    return "pink"


def is_chromatic(rgb):
    """Has a visible hue: not grey, not near white, not near black."""
    _, light, s = hls(rgb)
    return s >= 0.30 and 0.15 <= light <= 0.90


def is_bright(rgb):
    """A saturated mid-tone: the kind of colour that reads as an accent."""
    _, light, s = hls(rgb)
    return s >= 0.55 and 0.35 <= light <= 0.72


def is_violet(rgb):
    """C1: the indigo-to-purple family (#667eea, #6366f1, #8b5cf6, #764ba2)."""
    hue, light, s = hls(rgb)
    return 226 <= hue <= 295 and s >= 0.35 and 0.25 <= light <= 0.80


def is_cream(rgb):
    """C6: a warm off-white near #F4F1EA. Pale pinks and peaches are excluded."""
    r, g, b = rgb
    return (r >= 228 and min(rgb) >= 200 and r >= g >= b
            and 6 <= r - b <= 45 and (r - g) <= (g - b) + 4)


def is_terracotta(rgb):
    """C7: a muted clay or terracotta near #D97757."""
    hue, light, s = hls(rgb)
    return 8 <= hue <= 28 and 0.40 <= s <= 0.80 and 0.45 <= light <= 0.68


def is_vermilion(rgb):
    """C8: a hot red-orange at full strength."""
    hue, light, s = hls(rgb)
    return (hue <= 20 or hue >= 352) and s >= 0.85 and 0.42 <= light <= 0.60


def is_acid_green(rgb):
    """C8: a saturated yellow-green or neon green."""
    hue, light, s = hls(rgb)
    return 65 <= hue <= 125 and s >= 0.75 and 0.42 <= light <= 0.70


def is_near_black(rgb):
    return luminance(rgb) <= 30


def is_pure_white(rgb):
    return tuple(rgb) == (255, 255, 255)


def is_pure_black(rgb):
    return tuple(rgb) == (0, 0, 0)


def is_soft_grey(rgb, alpha):
    """G4: the default card shadow colour, a dark neutral at low opacity."""
    return max(rgb) - min(rgb) <= 24 and luminance(rgb) <= 70 and 0 < alpha <= 0.2


def describe(rgb):
    """A one-word label for a colour, for reports."""
    if is_pure_white(rgb):
        return "pure white"
    if is_pure_black(rgb):
        return "pure black"
    if is_cream(rgb):
        return "cream"
    if is_near_black(rgb):
        return "near-black"
    if is_terracotta(rgb):
        return "terracotta"
    if is_violet(rgb):
        return "violet"
    if is_acid_green(rgb):
        return "acid green"
    if is_vermilion(rgb):
        return "vermilion"
    hue, light, s = hls(rgb)
    if s < 0.12:
        return "light grey" if light > 0.8 else "dark grey" if light < 0.3 else "grey"
    tone = "pale " if light > 0.8 else "dark " if light < 0.3 else ""
    return tone + hue_family(hue)
