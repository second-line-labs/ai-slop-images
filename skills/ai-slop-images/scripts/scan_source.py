#!/usr/bin/env python3
"""Scan layout source for the mechanical signs of the default AI looks.

Reads HTML, CSS, SVG, JSX/TSX, Vue, Svelte and Astro files and prints candidate
signs keyed to references/layout-signs.md. Standard library only.

The output is a list of candidates, not a verdict. A hit counts only when the
sign is visible in the rendered image, and many signs cannot be found in source
text at all (the list is printed at the end of every run).

Usage:
    python scan_source.py FILE_OR_FOLDER [FILE_OR_FOLDER ...] [--json]
"""
from __future__ import annotations

import argparse
import bisect
import json
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slop_colours as sc  # noqa: E402

EXTS = {".html", ".htm", ".css", ".scss", ".svg", ".jsx", ".tsx", ".vue", ".svelte", ".astro"}
STYLE_ONLY = {".css", ".scss"}

# id: (name, wave, strength). Names match references/layout-signs.md.
SIGNS = {
    "C1": ("Indigo or violet as the brand colour", "1", "Strong"),
    "C2": ("Two-colour gradient", "1", "Strong"),
    "C3": ("Rainbow colours", "1", "Combo"),
    "C4": ("Coloured glow on near-black", "1", "Strong"),
    "C5": ("Neon accents", "1", "Combo"),
    "C6": ("Cream ground", "2", "Combo"),
    "C7": ("Terracotta or clay accent", "2", "Combo"),
    "C8": ("Near-black with one acid-green or vermilion accent", "2", "Combo"),
    "C10": ("Pure white or pure black ground", "any", "Weak"),
    "C11": ("Stock emerald for success", "1", "Weak"),
    "C12": ("Tinted near-black standing in for black", "2", "Weak"),
    "G1": ("Blurred orbs", "1", "Strong"),
    "G2": ("Mesh or aurora background", "1", "Strong"),
    "G3": ("Glass panels", "1", "Combo"),
    "G4": ("The same soft shadow under everything", "1", "Combo"),
    "G5": ("Glowing hairline borders", "1", "Combo"),
    "G6": ("Gradient-filled text", "1", "Strong"),
    "S3": ("One radius on everything", "1", "Combo"),
    "S4": ("Lines and rectangles as filler", "any", "Combo"),
    "S5": ("One-edge accent on a card", "1", "Combo"),
    "Y1": ("Three in a row", "1", "Strong"),
    "Y3": ("Centred symmetrical composition", "1", "Combo"),
    "Y6": ("01 / 02 / 03 markers", "2", "Combo"),
    "Y8": ("Uniform spacing", "any", "Weak"),
    "T1": ("One neutral sans for everything", "1", "Combo"),
    "T2": ("Serif display or italic serif headline", "2", "Combo"),
    "T3": ("One accented word in the headline", "2", "Combo"),
    "T4": ("Small spaced capitals above every heading", "2", "Combo"),
    "T5": ("Monospace for small labels", "2", "Combo"),
    "T6": ("Strings joined with middle dots", "2", "Weak"),
    "T7": ("Micro type", "any", "Weak"),
    "I1": ("Uniform thin-line icons", "1", "Combo"),
    "I2": ("Emoji", "1", "Combo"),
    "I3": ("Sparkles", "1", "Strong"),
    "I4": ("Arrows", "any", "Combo"),
    "I5": ("Tick lists", "any", "Combo"),
    "W1": ("Invented stats and testimonials", "any", "Strong"),
    "W2": ("Three-word slogans", "any", "Combo"),
    "W4": ("Generic button labels", "any", "Combo"),
    "W6": ("Dash label", "2", "Combo"),
    "W7": ("Filler verbs", "any", "Combo"),
    "W8": ('"AI-powered" label', "any", "Combo"),
    "X1": ("Bento grid", "-", "Contested"),
    "X2": ("Geist", "-", "Contested"),
    "X3": ("Space Grotesk", "-", "Contested"),
    "X4": ("Lucide icons, by name", "-", "Contested"),
    "U1": ("Dotted grid background", "-", "Unscored"),
    "U4": ("Coloured line on the bottom edge", "-", "Unscored"),
    "U5": ("Grain over gradients", "-", "Unscored"),
}
ORDER = list(SIGNS)

# Signs this script cannot see. The reviewer checks them in the rendered image.
NEEDS_EYES = ("C9 C13 S1 S2 S6 S7 S8 Y2 Y4 Y5 Y7 Y9 T8 I6 I7 W3 W5 U2 U3, and Y1 or S3 "
              "when the layout is built with flexbox or drawn in SVG")

NEUTRAL_FONTS = {
    "inter", "roboto", "arial", "helvetica", "helvetica neue", "open sans", "system-ui",
    "-apple-system", "blinkmacsystemfont", "segoe ui", "sans-serif", "ui-sans-serif",
}
SERIF_FONTS = {
    "instrument serif", "fraunces", "playfair display", "cormorant", "cormorant garamond",
    "dm serif display", "dm serif text", "newsreader", "eb garamond", "libre caslon text",
    "libre baskerville", "lora", "georgia", "times new roman", "times", "serif", "ui-serif",
    "source serif 4", "source serif pro", "crimson text", "crimson pro", "spectral",
    "bodoni moda", "young serif", "canela", "gt sectra", "tiempos headline", "tiempos text",
}
MONO_FONTS = {
    "jetbrains mono", "ibm plex mono", "geist mono", "space mono", "dm mono", "fira code",
    "fira mono", "sf mono", "ui-monospace", "menlo", "monaco", "consolas", "courier",
    "courier new", "monospace", "roboto mono", "source code pro", "inconsolata",
}
VIOLET_NAMES = {"indigo", "violet", "purple", "fuchsia"}

CSS_GRAD_RE = re.compile(r"(repeating-)?(linear|radial|conic)-gradient\(", re.I)
SVG_GRAD_RE = re.compile(r"<(linearGradient|radialGradient)\b[\s\S]*?</\1\s*>")
NAMED_RE = re.compile(r"(?<![\w#-])(" + "|".join(sc.NAMED) + r")(?![\w-])", re.I)
ROLE_RE = re.compile(r"([A-Za-z-][\w-]*)\s*[:=]\s*[\"'`{(\[]*[^;:=\"'{}<>]*$")
TW_ARB_RE = re.compile(
    r"(?:^|[\s\"'`:])(bg|text|border|from|via|to|ring|shadow|fill|stroke|outline|decoration)-\[$")
CLASS_RE = re.compile(
    r"""class(?:Name)?\s*=\s*(?:"([^"]*)"|'([^']*)'|\{\s*[`"']([^`"']*)[`"']\s*\})""")
APPLY_RE = re.compile(r"@apply\s+([^;]+);")
TW_COLOUR_RE = re.compile(
    r"^(bg|text|border|ring|shadow|from|via|to|fill|stroke|decoration|outline|divide|accent)"
    r"-([a-z]+)-(\d{2,3})(?:/\d+)?$")
LEN_RE = re.compile(r"(?<![\w.#])(-?\d*\.?\d+)(px|rem|em)?(?![\w.%])")
BLOCK_RE = re.compile(r"\{([^{}]*)\}")
STYLE_ATTR_RE = re.compile(r"style\s*=\s*\"([^\"]*)\"", re.I)
UPPER_RE = re.compile(r"text-transform\s*:\s*uppercase|textTransform\s*:\s*['\"]uppercase", re.I)
TRACK_RE = re.compile(r"letter-spacing\s*:\s*(?!0(?:[;\s}\"']|$)|normal)|letterSpacing\s*:", re.I)
CAPS_RUN_RE = re.compile(r"(?<![A-Za-z])[A-Z][A-Z0-9 &'/.,:+·—–-]{6,}[A-Z0-9](?![a-z])")

EMDASH = "(?:—|&mdash;|&#8212;|&#x2014;)"
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF☀-⛿✅❌✨⭐❤]")
SPARKLE_RE = re.compile("[✨✦✧]")
SPARKLE_NAME_RE = re.compile(r"(?<![a-z])(sparkles?|magic-?wand|wand-?(?:2|magic|sparkles)?)(?![a-z])", re.I)
TICK_RE = re.compile("[✓✔✅☑]")
TICK_NAME_RE = re.compile(r"(?:data-lucide|data-feather|icon)[=\"'\s-]+(?:circle-)?check", re.I)
ARROW_RE = re.compile("[→➜➔⟶➝⇒]|&rarr;|&#8594;|&#x2192;", re.I)
MIDDOT_RE = re.compile("·|&middot;|&#183;|&#xb7;", re.I)
DASH_LABEL_RE = re.compile(r"\b[A-Z][A-Z0-9&]+(?:[ \t]+[A-Z0-9&]+)*[ \t]+" + EMDASH + r"[ \t]+\S")
DASH_OPEN_RE = re.compile(r">\s*" + EMDASH + r"\s*\w")
STATS_RE = re.compile(
    r"\b\d{1,3}(?:,\d{3})+\+|\b\d+(?:\.\d+)?[kKmM]\+"
    r"|\b\d+(?:\.\d+)?\s?[x×]\s+(?:faster|more|better|cheaper)|\b99(?:\.9+)?%")
SLOGAN_RE = re.compile(
    r"\b[A-Z][a-z]+\.[ \t]+[A-Z][a-z]+\.[ \t]+[A-Z][a-z]+\."
    r"|\b[A-Z][a-z]+ (?:faster|smarter|better|more)\.[ \t]+[A-Z][a-z]+ (?:faster|smarter|better|more)\.")
CTA_RE = re.compile(
    r"\b(get started|learn more|start now|sign up free|try (?:it )?(?:for )?free"
    r"|start (?:your )?free trial|book a demo|join now|discover more)\b", re.I)
FILLER_RE = re.compile(r"\b(empower\w*|leverag\w+|unlock\w*|elevat\w+)\b", re.I)
AI_RE = re.compile(r"\bAI[- ]powered\b|\bpowered by AI\b|\bAI[- ]driven\b", re.I)
MARKER_RE = re.compile(r"(?<![\w.:/,\-–#$€£])0[1-9](?![\w.:,%\-–])")
HEAD_ACCENT_RE = re.compile(
    r"<h([12])\b[^>]*>(?:(?!</h\1)[\s\S]){0,400}?<(em|i|span|strong|b|mark)\b", re.I)
TSPAN_ACCENT_RE = re.compile(r"<tspan\b[^>]*(?:fill=|font-style=\"italic\"|font-weight=)", re.I)
SVG_CAPS_RE = re.compile(r"<text\b[^>]*letter-spacing=\"[^\"]+\"[^>]*>([^<]+)<", re.I)
ICON_SET_RE = re.compile(r"lucide|heroicons|data-feather|feather-icons|phosphor|tabler", re.I)
LINE_SVG_RE = re.compile(r"<svg\b[^>]*fill=\"none\"[^>]*stroke-width=\"(?:1|1\.5|2)\"", re.I)
DOT_PATTERN_RE = re.compile(
    r"<pattern\b[\s\S]{0,400}?<circle[^>]*\br=\"(?:0?\.\d+|1(?:\.\d+)?|2)\"", re.I)


def decl(*names):
    """A regex for 'name: value' in CSS, an inline style or a JSX style object."""
    return re.compile(r"(?<![\w-])(?:%s)\s*[:=]\s*([^;{}\n<>]+)" % "|".join(names), re.I)


SHADOW_RE = decl("box-shadow", "boxShadow")
TEXT_SHADOW_RE = decl("text-shadow", "textShadow")
FILTER_RE = decl("filter")
BACKDROP_RE = re.compile(r"(?<!-webkit-)(?:backdrop-filter|backdropFilter)\s*:\s*([^;{}\n]+)", re.I)
CLIP_RE = re.compile(
    r"(?<!-webkit-)background-clip\s*:\s*text|backgroundClip\s*:\s*['\"]text"
    r"|<text\b[^>]*fill=\"url\(#", re.I)
RADIUS_RE = decl("border-radius", "borderRadius")
EDGE_RE = re.compile(
    r"border-(left|top|bottom|right)(?:-width)?\s*:\s*(\d+(?:\.\d+)?)px", re.I)
RULE_RE = re.compile(r"border-(?:top|bottom)\s*:\s*(?:0?\.5|1)px\s+solid", re.I)
GRID_RE = decl("grid-template-columns", "gridTemplateColumns")
CENTRE_RE = re.compile(r"text-align\s*:\s*center|textAlign\s*:\s*['\"]center", re.I)
FONT_SIZE_RE = re.compile(r"font-size\s*:\s*(\d+(?:\.\d+)?)px", re.I)
PADDING_RE = decl("padding")
FONT_RE = decl("font-family", "fontFamily", r"--[\w-]*font[\w-]*")
GOOGLE_FONT_RE = re.compile(r"fonts\.googleapis\.com/css2?\?([^\"'\s>)]+)", re.I)
NAMED_GROUND_RE = re.compile(r"background(?:-color)?\s*:\s*(white|black)\b", re.I)
BORDER_IMAGE_RE = re.compile(r"border-image(?:-source)?\s*:\s*[^;{}\n]*gradient", re.I)
BLUR_RE = re.compile(r"blur\(\s*(\d+(?:\.\d+)?)(px|rem)?", re.I)
SVG_BLUR_RE = re.compile(r"<feGaussianBlur\b[^>]*stdDeviation=\"(\d+(?:\.\d+)?)", re.I)


class Src:
    def __init__(self, path):
        self.path = path
        self.name = os.path.basename(path)
        with open(path, "rb") as handle:
            self.text = handle.read().decode("utf-8", errors="replace")
        self.ext = os.path.splitext(path)[1].lower()
        self.newlines = [m.start() for m in re.finditer("\n", self.text)]
        self.visible = "" if self.ext in STYLE_ONLY else visible_text(self.text)

    def line(self, pos):
        return bisect.bisect_left(self.newlines, pos) + 1


class State:
    """Everything collected across the files of one design."""

    def __init__(self):
        self.hits = defaultdict(list)   # sign id -> [(file, line, sample)]
        self.notes = {}                 # sign id -> note
        self.colours = []               # (src, pos, rgb, alpha, raw, role)
        self.dark_ground = []           # (src, pos, sample)
        self.glows = []                 # (src, pos, sample)
        self.radii = []                 # (value, src, pos)
        self.paddings = []
        self.fonts = Counter()          # first-choice family -> uses
        self.font_where = {}            # family -> (src, pos)
        self.bright = set()             # bright hue families outside gradients
        self.shadows = []               # (value, src, pos)
        self.soft_grey = 0
        self.tw_shadows = []            # (src, pos, token)
        self.spots = []                 # chromatic radial gradients
        self.rules = []                 # hairlines and dividers
        self.centred = []
        self.tracked = []               # letter-spacing declarations
        self.violet_uses = []

    def add(self, sign, src, pos, sample=""):
        sample = re.sub(r"\s+", " ", sample).strip()[:72]
        self.hits[sign].append((src.name, src.line(pos), sample))

    def note(self, sign, text):
        self.notes[sign] = text


def blank(match):
    return re.sub(r"[^\n]", " ", match.group(0))


def visible_text(text):
    """The text a viewer reads, at the same offsets as the source."""
    text = re.sub(r"<!--[\s\S]*?-->", blank, text)
    text = re.sub(r"<(script|style)\b[\s\S]*?</\1\s*>", blank, text, flags=re.I)
    return re.sub(r"<[^<>]+>", blank, text)


def kebab(name):
    return re.sub(r"(?<=[a-z])(?=[A-Z])", "-", name).lower()


def clean_value(value):
    return value.replace("!important", "").strip().strip("'\"`,").strip()


def balanced(text, open_pos):
    depth = 0
    for i in range(open_pos, min(len(text), open_pos + 3000)):
        if text[i] == "(":
            depth += 1
        elif text[i] == ")":
            depth -= 1
            if depth == 0:
                return i
    return -1


def gradient_spans(text):
    spans = []
    for m in CSS_GRAD_RE.finditer(text):
        close = balanced(text, m.end() - 1)
        if close > 0:
            spans.append((m.start(), close + 1, m.group(2).lower()))
    for m in SVG_GRAD_RE.finditer(text):
        spans.append((m.start(), m.end(), m.group(1).lower().replace("gradient", "")))
    return spans


def stop_colours(body):
    out = [(rgb, alpha) for _, _, rgb, alpha, _ in sc.find_colours(body)]
    out += [(sc.NAMED[m.group(1).lower()], 1.0) for m in NAMED_RE.finditer(body)]
    return out


def hue_spread(hues):
    return max((sc.hue_distance(a, b) for a in hues for b in hues), default=0)


def svg_rect_is_ground(text, pos):
    lt = text.rfind("<", 0, pos)
    if lt < 0 or not text.startswith("<rect", lt):
        return False
    gt = text.find(">", pos)
    tag = text[lt:gt + 1] if gt > 0 else text[lt:pos]
    if re.search(r"(?:width|height)\s*=\s*\"100%\"", tag):
        return True
    return text.find("<rect") == lt  # the first rectangle is usually the ground


def role_at(text, pos):
    """What a colour is used for, read from the property or attribute before it."""
    line_start = text.rfind("\n", 0, pos) + 1
    back = text[max(line_start, pos - 160):pos]
    m = TW_ARB_RE.search(back)
    if m:
        return {"bg": "background", "text": "text", "from": "gradient", "via": "gradient",
                "to": "gradient", "shadow": "shadow"}.get(m.group(1), "border")
    m = ROLE_RE.search(back)
    prop = kebab(m.group(1)) if m else ""
    if prop.startswith("--"):
        if re.search(r"bg|background|paper|surface|ground|canvas|page|base", prop):
            return "background"
        if re.search(r"text|ink|fg|foreground", prop):
            return "text"
        if re.search(r"shadow|glow", prop):
            return "shadow"
        return "variable"
    if prop in ("background", "background-color", "background-image"):
        return "background"
    if prop == "color":
        return "text"
    if prop in ("box-shadow", "text-shadow", "filter"):
        return "shadow"
    if prop.startswith("border") or prop in ("outline", "outline-color", "stroke"):
        return "border"
    if prop in ("fill", "stop-color", "flood-color"):
        return "background" if prop == "fill" and svg_rect_is_ground(text, pos) else "fill"
    return "other"


def split_top(value):
    parts, depth, cur = [], 0, []
    for ch in value:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        if ch == "," and depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    parts.append("".join(cur))
    return [p.strip() for p in parts if p.strip()]


def shadow_parts(value):
    """[(blur in px, rgb or None, alpha)] for each shadow in a shadow value."""
    out = []
    for part in split_top(value):
        cols = sc.find_colours(part)
        bare = part
        for start, end, *_ in reversed(cols):
            bare = bare[:start] + " " + bare[end:]
        nums = [float(n) * (16 if unit in ("rem", "em") else 1) for n, unit in LEN_RE.findall(bare)]
        blur = nums[2] if len(nums) >= 3 else 0.0
        named = NAMED_RE.search(bare)
        if cols:
            rgb, alpha = cols[0][2], cols[0][3]
        elif named:
            rgb, alpha = sc.NAMED[named.group(1).lower()], 1.0
        else:
            rgb, alpha = None, 1.0
        out.append((blur, rgb, alpha))
    return out


def is_glow(blur, rgb, alpha, min_blur):
    return rgb is not None and sc.is_chromatic(rgb) and alpha >= 0.15 and blur >= min_blur


def scan_colours(src, st, spans):
    text = src.text
    for start, _, rgb, alpha, raw in sc.find_colours(text):
        in_gradient = any(s <= start < e for s, e, _ in spans)
        role = "gradient" if in_gradient else role_at(text, start)
        st.colours.append((src, start, rgb, alpha, raw, role))
        if role == "background" and sc.is_near_black(rgb) and alpha >= 0.8:
            st.dark_ground.append((src, start, raw))
        if role == "background" and alpha >= 0.99 and (sc.is_pure_white(rgb) or sc.is_pure_black(rgb)):
            st.add("C10", src, start, raw)
        if role != "gradient" and alpha >= 0.5 and sc.is_bright(rgb):
            st.bright.add(sc.hue_family(sc.hls(rgb)[0]))
    for m in NAMED_GROUND_RE.finditer(text):
        st.add("C10", src, m.start(), m.group(0))
        if m.group(1).lower() == "black":
            st.dark_ground.append((src, m.start(), m.group(0)))


def scan_gradients(src, st, spans):
    text = src.text
    for start, end, kind in spans:
        body = text[start:end]
        stops = [rgb for rgb, alpha in stop_colours(body) if alpha >= 0.15 and sc.is_chromatic(rgb)]
        hues = [sc.hls(rgb)[0] for rgb in stops]
        families = {sc.hue_family(h) for h in hues}
        sample = body[:72]
        if kind == "linear":
            if len(families) >= 4:
                st.add("C3", src, start, sample)
            elif hue_spread(hues) >= 25:
                st.add("C2", src, start, sample)
                if any(sc.is_violet(rgb) for rgb in stops):
                    st.note("C2", "includes the purple pair the sources name")
        elif kind == "radial":
            dot = re.search(r"(?<![\d.])(?:0?\.\d+|[12](?:\.\d+)?)px", body)
            if dot and len(body) < 160:
                st.add("U1", src, start, sample)
            elif stops:
                st.spots.append((src, start, sample))
        elif kind == "conic" and len(families) >= 3:
            st.add("C3", src, start, sample)


def base_token(token):
    """A Tailwind class without its variants: 'md:hover:bg-indigo-500' -> 'bg-indigo-500'."""
    token = token.strip()
    bracket = token.find("[")
    cut = token.rfind(":", 0, bracket) if bracket >= 0 else token.rfind(":")
    return token[cut + 1:].lstrip("!-")


def class_lists(src):
    for m in CLASS_RE.finditer(src.text):
        yield m.start(), (m.group(1) or m.group(2) or m.group(3) or "").split()
    for m in APPLY_RE.finditer(src.text):
        yield m.start(), m.group(1).split()


def scan_tailwind(src, st):
    for pos, raw_tokens in class_lists(src):
        tokens = [base_token(t) for t in raw_tokens]
        joined = " ".join(tokens)
        stops = []
        for tok in tokens:
            m = TW_COLOUR_RE.match(tok)
            if m:
                prefix, name, shade = m.group(1), m.group(2), int(m.group(3))
                if prefix in ("from", "via", "to"):
                    if name in sc.TAILWIND_HUE:
                        stops.append(name)
                    continue
                if name in VIOLET_NAMES and prefix != "shadow":
                    st.violet_uses.append((src, pos, tok))
                if prefix == "shadow" and name in sc.TAILWIND_HUE:
                    st.glows.append((src, pos, tok))
                if prefix == "bg" and name in sc.TAILWIND_NEUTRAL and shade >= 900:
                    st.dark_ground.append((src, pos, tok))
                if prefix == "bg" and name in ("amber", "orange", "yellow", "stone") and shade == 50:
                    st.add("C6", src, pos, tok)
                if name == "emerald" and shade == 500:
                    st.add("C11", src, pos, tok)
                if prefix in ("bg", "text", "border") and name in sc.TAILWIND_HUE and 400 <= shade <= 600:
                    st.bright.add(sc.hue_family(sc.TAILWIND_HUE[name]))
            elif tok in ("bg-white", "bg-black"):
                st.add("C10", src, pos, tok)
                if tok == "bg-black":
                    st.dark_ground.append((src, pos, tok))
            elif tok == "bg-clip-text":
                st.add("G6", src, pos, joined)
            elif tok.startswith("backdrop-blur"):
                st.add("G3", src, pos, tok)
            elif re.fullmatch(r"blur-(?:2xl|3xl)", tok):
                st.add("G1", src, pos, tok)
            elif re.fullmatch(r"blur-\[(\d+)px\]", tok):
                if int(re.fullmatch(r"blur-\[(\d+)px\]", tok).group(1)) >= 30:
                    st.add("G1", src, pos, tok)
            elif re.fullmatch(r"shadow(?:-(?:sm|md|lg|xl|2xl))?", tok):
                st.tw_shadows.append((src, pos, tok))
            elif re.fullmatch(r"rounded(?:-(?:sm|md|lg|xl|2xl|3xl))?", tok):
                st.radii.append((tok, src, pos))
            elif re.fullmatch(r"border-[ltbr]-(?:4|8)", tok):
                edge = {"l": "left", "t": "top", "b": "bottom", "r": "right"}[tok[7]]
                st.add("U4" if edge == "bottom" else "S5", src, pos, tok)
            elif tok == "grid-cols-3":
                st.add("Y1", src, pos, tok)
            elif tok == "text-center":
                st.centred.append((src, pos, tok))
            elif re.fullmatch(r"text-\[(\d+)px\]", tok):
                if int(re.fullmatch(r"text-\[(\d+)px\]", tok).group(1)) < 12:
                    st.add("T7", src, pos, tok)
            elif tok == "font-sans":
                note_font(st, "sans-serif", src, pos)  # Tailwind's default system stack
            elif tok == "font-mono":
                st.add("T5", src, pos, tok)
            elif tok == "font-serif":
                st.add("T2", src, pos, tok)
            elif tok in ("divide-y", "border-t", "border-b"):
                st.rules.append((src, pos, tok))
        if "uppercase" in tokens and any(t.startswith("tracking-") and t != "tracking-normal"
                                         and t != "tracking-tight" for t in tokens):
            st.add("T4", src, pos, joined)
        if stops and any(re.match(r"bg-(?:gradient-to-|linear-|radial|conic)", t) for t in tokens):
            hues = [sc.TAILWIND_HUE[name] for name in stops]
            if hue_spread(hues) >= 25:
                st.add("C2", src, pos, joined)
                if VIOLET_NAMES & set(stops):
                    st.note("C2", "includes the purple pair the sources name")


def scan_style(src, st):
    text = src.text
    for m in SHADOW_RE.finditer(text):
        value = clean_value(m.group(1))
        if not value or value.lower() in ("none", "0", "inherit", "unset", "initial"):
            continue
        st.shadows.append((value, src, m.start()))
        for blur, rgb, alpha in shadow_parts(value):
            if rgb is not None and sc.is_soft_grey(rgb, alpha):
                st.soft_grey += 1
            if is_glow(blur, rgb, alpha, 12):
                st.glows.append((src, m.start(), value))
    for m in TEXT_SHADOW_RE.finditer(text):
        value = clean_value(m.group(1))
        if any(is_glow(blur, rgb, alpha, 3) for blur, rgb, alpha in shadow_parts(value)):
            st.add("C5", src, m.start(), "text-shadow: " + value)
    for m in FILTER_RE.finditer(text):
        value = clean_value(m.group(1))
        blur = BLUR_RE.search(value)
        if blur and float(blur.group(1)) * (16 if blur.group(2) == "rem" else 1) >= 30:
            st.add("G1", src, m.start(), "filter: " + value)
        if "drop-shadow" in value.lower():
            inner = value[value.lower().find("drop-shadow(") + 12:]
            if any(is_glow(blur_px, rgb, alpha, 8) for blur_px, rgb, alpha in shadow_parts(inner)):
                st.glows.append((src, m.start(), value))
    for m in SVG_BLUR_RE.finditer(text):
        if float(m.group(1)) >= 15:
            st.add("G1", src, m.start(), m.group(0))
    for m in BACKDROP_RE.finditer(text):
        if "blur" in m.group(1).lower():
            st.add("G3", src, m.start(), "backdrop-filter: " + clean_value(m.group(1)))
    for m in CLIP_RE.finditer(text):
        st.add("G6", src, m.start(), m.group(0))
    for m in BORDER_IMAGE_RE.finditer(text):
        st.add("G5", src, m.start(), m.group(0))
    for m in RADIUS_RE.finditer(text):
        st.radii.append((clean_value(m.group(1)).lower(), src, m.start()))
    for m in re.finditer(r"<rect\b[^>]*\brx=\"(\d+(?:\.\d+)?)\"", text):
        st.radii.append(("rx " + m.group(1), src, m.start()))
    for m in EDGE_RE.finditer(text):
        if float(m.group(2)) >= 3:
            st.add("U4" if m.group(1).lower() == "bottom" else "S5", src, m.start(), m.group(0))
    for m in RULE_RE.finditer(text):
        st.rules.append((src, m.start(), m.group(0)))
    for m in re.finditer(r"<hr\b|<line\b", text, re.I):
        st.rules.append((src, m.start(), m.group(0)))
    for m in GRID_RE.finditer(text):
        value = clean_value(m.group(1)).lower()
        if (re.match(r"repeat\(\s*3\s*,", value) or re.fullmatch(r"(\S+)\s+\1\s+\1", value)):
            st.add("Y1", src, m.start(), "grid-template-columns: " + value)
    for m in CENTRE_RE.finditer(text):
        st.centred.append((src, m.start(), m.group(0)))
    for m in re.finditer(r"text-anchor=\"middle\"", text, re.I):
        st.centred.append((src, m.start(), "svg"))
    for m in FONT_SIZE_RE.finditer(text):
        if float(m.group(1)) < 12:
            st.add("T7", src, m.start(), m.group(0))
    for m in PADDING_RE.finditer(text):
        st.paddings.append((clean_value(m.group(1)).lower(), src, m.start()))
    for block in list(BLOCK_RE.finditer(text)) + list(STYLE_ATTR_RE.finditer(text)):
        body = block.group(1)
        if TRACK_RE.search(body):
            st.tracked.append((src, block.start()))
            if UPPER_RE.search(body):
                st.add("T4", src, block.start(), body)
    for m in SVG_CAPS_RE.finditer(text):
        content = m.group(1).strip()
        if len(re.findall(r"[A-Z]", content)) >= 3 and content.upper() == content:
            st.add("T4", src, m.start(), content)
    if DOT_PATTERN_RE.search(text):
        st.add("U1", src, DOT_PATTERN_RE.search(text).start(), "svg dot pattern")
    for m in re.finditer(r"<feTurbulence\b", text, re.I):
        st.add("U5", src, m.start(), m.group(0))
    for m in re.finditer(r"\bbento\b", text, re.I):
        st.add("X1", src, m.start(), text[max(0, m.start() - 20):m.end() + 20])


def note_font(st, family, src, pos):
    family = family.strip().strip("'\"`").strip().lower()
    if not family or family.startswith("var(") or family in ("inherit", "initial", "unset"):
        return
    st.fonts[family] += 1
    st.font_where.setdefault(family, (src, pos))


def first_family(value):
    """The first-choice family of a font-family value, quoted or not."""
    value = value.strip()
    if value[:1] in "\"'`":
        # CSS '"Instrument Serif", serif' or an attribute '"Inter, sans-serif" font-size=...'
        value = value[1:].split(value[0])[0]
    return value.split(",")[0]


def scan_fonts(src, st):
    text = src.text
    for m in FONT_RE.finditer(text):
        note_font(st, first_family(m.group(1)), src, m.start())
    for m in GOOGLE_FONT_RE.finditer(text):
        for family in re.findall(r"family=([^&:;|]+)", m.group(1)):
            note_font(st, family.replace("+", " ").replace("%20", " "), src, m.start())


def scan_markup(src, st):
    text = src.text
    for m in HEAD_ACCENT_RE.finditer(text):
        st.add("T3", src, m.start(), re.sub(r"\s+", " ", m.group(0))[-72:])
    for m in TSPAN_ACCENT_RE.finditer(text):
        st.add("T3", src, m.start(), m.group(0))
    for m in ICON_SET_RE.finditer(text):
        st.add("I1", src, m.start(), text[max(0, m.start() - 16):m.end() + 16])
        if m.group(0).lower() == "lucide":
            st.add("X4", src, m.start(), "lucide")
    line_icons = list(LINE_SVG_RE.finditer(text))
    if len(line_icons) >= 3:
        for m in line_icons:
            st.add("I1", src, m.start(), "inline line icon")
    for m in SPARKLE_NAME_RE.finditer(text):
        st.add("I3", src, m.start(), text[max(0, m.start() - 16):m.end() + 16])
    ticks = list(TICK_NAME_RE.finditer(text))
    if len(ticks) >= 3:
        for m in ticks:
            st.add("I5", src, m.start(), m.group(0))
    for m in DASH_OPEN_RE.finditer(text):
        st.add("W6", src, m.start() + 1, "line opens with a dash: " + m.group(0)[1:].strip())


def scan_words(src, st):
    text = src.visible
    if not text:
        return
    for m in EMOJI_RE.finditer(text):
        st.add("I2", src, m.start(), text[max(0, m.start() - 12):m.end() + 24])
    for m in SPARKLE_RE.finditer(text):
        st.add("I3", src, m.start(), text[max(0, m.start() - 12):m.end() + 24])
    ticks = list(TICK_RE.finditer(text))
    if len(ticks) >= 3:
        for m in ticks:
            st.add("I5", src, m.start(), text[m.start():m.end() + 30])
    for m in ARROW_RE.finditer(text):
        st.add("I4", src, m.start(), text[max(0, m.start() - 24):m.end()])
    dots = list(MIDDOT_RE.finditer(text))
    if len(dots) >= 2:
        for m in dots:
            st.add("T6", src, m.start(), text[max(0, m.start() - 20):m.end() + 20])
    for m in DASH_LABEL_RE.finditer(text):
        st.add("W6", src, m.start(), m.group(0) + text[m.end():m.end() + 16])
    for m in STATS_RE.finditer(text):
        st.add("W1", src, m.start(), text[max(0, m.start() - 8):m.end() + 16])
    for m in SLOGAN_RE.finditer(text):
        st.add("W2", src, m.start(), m.group(0))
    for m in CTA_RE.finditer(text):
        st.add("W4", src, m.start(), m.group(0))
    for m in FILLER_RE.finditer(text):
        st.add("W7", src, m.start(), m.group(0))
    for m in AI_RE.finditer(text):
        st.add("W8", src, m.start(), m.group(0))
    markers = list(MARKER_RE.finditer(text))
    if len({m.group(0) for m in markers}) >= 2 or re.search(r"0[1-9]\s*/\s*\d{2}\b", text):
        for m in markers:
            st.add("Y6", src, m.start(), text[max(0, m.start() - 4):m.end() + 20])
    caps = list(CAPS_RUN_RE.finditer(text))
    if st.tracked and len(caps) >= 2 and "T4" not in st.hits:
        for m in caps[:6]:
            st.add("T4", src, m.start(), m.group(0))
        st.note("T4", "letter-spacing in the styles and capitals in the text: check they meet")


def dominant(values, minimum, share):
    """The most common value, if there are enough values and it covers enough of them."""
    if len(values) < minimum:
        return None
    value, count = Counter(v for v, _, _ in values).most_common(1)[0]
    return (value, count) if count / len(values) >= share else None


def is_pill(value):
    return bool(re.fullmatch(r"50%|100%|\d{3,}px|\d{3,}", value))


def finish(st):
    """Signs that depend on everything seen across the files."""
    for src, pos, rgb, alpha, raw, role in st.colours:
        if role != "gradient" and alpha >= 0.5 and sc.is_violet(rgb):
            st.violet_uses.append((src, pos, raw + " (" + role + ")"))
        if alpha >= 0.9 and sc.is_cream(rgb) and role not in ("text", "border", "shadow"):
            st.add("C6", src, pos, raw + " (" + role + ")")
        if alpha >= 0.5 and sc.is_terracotta(rgb):
            st.add("C7", src, pos, raw + " (" + role + ")")
        if (alpha >= 0.9 and max(rgb) <= 26 and max(rgb) - min(rgb) <= 12
                and not sc.is_pure_black(rgb) and role in ("background", "text", "variable", "fill")):
            st.add("C12", src, pos, raw + " (" + role + ")")
        if raw.upper() == "#10B981":
            st.add("C11", src, pos, raw)
    for src, pos, sample in st.violet_uses:
        st.add("C1", src, pos, sample)
    if "C1" in st.hits:
        st.note("C1", "Strong when it is the main colour across several surfaces")
    if "C6" in st.hits and not any("(background)" in s for _, _, s in st.hits["C6"]):
        st.note("C6", "not in a background declaration: confirm that it is the ground")

    if st.dark_ground and st.glows:
        for src, pos, sample in st.glows:
            st.add("C4", src, pos, sample)
        st.note("C4", "dark ground at " + st.dark_ground[0][0].name + ":" +
                str(st.dark_ground[0][0].line(st.dark_ground[0][1])))
    else:
        for src, pos, sample in st.glows:
            st.add("G5", src, pos, sample)

    accents = [(src, pos, raw) for src, pos, rgb, alpha, raw, role in st.colours
               if alpha >= 0.5 and role != "gradient"
               and (sc.is_acid_green(rgb) or sc.is_vermilion(rgb))]
    if st.dark_ground and accents:
        own = {sc.hue_family(sc.hls(rgb)[0]) for _, _, rgb, alpha, _, role in st.colours
               if alpha >= 0.5 and role != "gradient"
               and (sc.is_acid_green(rgb) or sc.is_vermilion(rgb))}
        if len(st.bright - own) <= 1:
            for src, pos, raw in accents:
                st.add("C8", src, pos, raw)
    if len(st.bright) >= 5:
        src, pos = st.colours[0][0], st.colours[0][1]
        st.add("C3", src, pos, "bright hue families: " + ", ".join(sorted(st.bright)))

    if len(st.spots) >= 3:
        for src, pos, sample in st.spots:
            st.add("G2", src, pos, sample)
    else:
        for src, pos, sample in st.spots:
            st.add("G1", src, pos, sample)
    if "G3" in st.hits:
        count = len(st.hits["G3"])
        st.note("G3", "three or more is a pattern" if count >= 3 else "one or two are fine")

    if len(st.shadows) >= 3:
        distinct = len({value for value, _, _ in st.shadows})
        for value, src, pos in st.shadows:
            st.add("G4", src, pos, value)
        st.note("G4", "%d shadow declarations, %d distinct, %d in soft grey"
                % (len(st.shadows), distinct, st.soft_grey))
    if len(st.tw_shadows) >= 3:
        for src, pos, tok in st.tw_shadows:
            st.add("G4", src, pos, tok)

    radii = [r for r in st.radii if not is_pill(r[0])]
    top = dominant(radii, 4, 0.7)
    if top:
        for value, src, pos in radii:
            if value == top[0]:
                st.add("S3", src, pos, value)
        st.note("S3", "%d of %d radius values are %s" % (top[1], len(radii), top[0]))
    top = dominant(st.paddings, 5, 0.7)
    if top:
        value, src, pos = next(p for p in st.paddings if p[0] == top[0])
        st.add("Y8", src, pos, "padding: " + value)
        st.note("Y8", "%d of %d padding values are %s" % (top[1], len(st.paddings), top[0]))

    if len(st.rules) >= 4:
        for src, pos, sample in st.rules:
            st.add("S4", src, pos, sample)
        st.note("S4", "thin rules and dividers; a sign only where they mark no real break")
    css_centred = [c for c in st.centred if c[2] != "svg"]
    svg_centred = [c for c in st.centred if c[2] == "svg"]
    if len(css_centred) >= 2 or len(svg_centred) >= 4:
        for src, pos, sample in css_centred + svg_centred:
            st.add("Y3", src, pos, sample if sample != "svg" else 'text-anchor="middle"')
        st.note("Y3", "a sign only when the whole composition is centred and stacked")
    if "Y6" in st.hits:
        st.note("Y6", "a sign only when the content is not a real sequence")
    if "T7" in st.hits:
        st.note("T7", "judge against the size the image is shown at")
    if "U4" in st.hits:
        st.note("U4", "the bottom edge is not named by any source; do not score")

    display = [f for f in st.fonts if f not in MONO_FONTS]
    if display and all(f in NEUTRAL_FONTS for f in display):
        for family in display:
            src, pos = st.font_where[family]
            st.add("T1", src, pos, family)
    for family in st.fonts:
        src, pos = st.font_where[family]
        if family in SERIF_FONTS:
            st.add("T2", src, pos, family)
        if family in MONO_FONTS:
            st.add("T5", src, pos, family)
        if family == "geist":
            st.add("X2", src, pos, family)
        if family == "space grotesk":
            st.add("X3", src, pos, family)
    if "T2" in st.hits:
        st.note("T2", "a sign when it is a large or italic headline, most of all on a warm ground")
    if "T5" in st.hits:
        st.note("T5", "a sign only on labels that are not code or data")
    if "I4" in st.hits:
        st.note("I4", "a sign after link and button labels; fine where it shows a real direction")
    if "X4" in st.hits:
        st.note("X4", "the name is contested; count I1 only if the icons are uniform and on every card")


def combinations(st):
    has = lambda sign: sign in st.hits  # noqa: E731
    found = []
    if has("C2") and has("T1") and has("Y3") and has("Y1"):
        found.append(("D1", "C2 two-colour gradient + T1 neutral sans + Y3 centred + Y1 three in a row"))
    if has("C4"):
        found.append(("D2", "C4 near-black ground with coloured glow"))
    if has("C6") and has("T2") and has("C7"):
        found.append(("D3", "C6 cream ground + T2 serif display + C7 terracotta accent"))
    chrome = [s for s in ("T4", "T5", "T6", "W6", "I4", "C12") if has(s)]
    if len(chrome) >= 4:
        found.append(("D4", "template chrome: " + " ".join(chrome)))
    if has("S3") and has("G4"):
        found.append(("D5", "S3 one radius + G4 the same soft shadow: check for identical cards (S1, Y2)"))
    return found


def collect(paths):
    files = []
    for path in paths:
        if os.path.isdir(path):
            for root, dirs, names in os.walk(path):
                dirs[:] = [d for d in dirs if d not in ("node_modules", ".git", "dist", "build")]
                files += [os.path.join(root, n) for n in sorted(names)
                          if os.path.splitext(n)[1].lower() in EXTS]
        elif os.path.isfile(path):
            files.append(path)
        else:
            print("not found: " + path, file=sys.stderr)
    return files


def scan(paths):
    st = State()
    files = collect(paths)
    sources = [Src(path) for path in files]
    for src in sources:
        spans = gradient_spans(src.text)
        scan_colours(src, st, spans)
        scan_gradients(src, st, spans)
        scan_tailwind(src, st)
        scan_style(src, st)
        scan_fonts(src, st)
        if src.ext not in STYLE_ONLY:
            scan_markup(src, st)
    for src in sources:
        scan_words(src, st)
    finish(st)
    findings = []
    for sign in ORDER:
        hits = st.hits.get(sign)
        if not hits:
            continue
        seen, where, samples = set(), [], []
        for name, line, sample in hits:
            key = (name, line)
            if key in seen:
                continue
            seen.add(key)
            where.append("%s:%d" % (name, line))
            if sample and sample not in samples:
                samples.append(sample)
        name, wave, strength = SIGNS[sign]
        findings.append({
            "id": sign, "sign": name, "wave": wave, "strength": strength,
            "count": len(where), "where": where[:8], "samples": samples[:3],
            "note": st.notes.get(sign, ""),
        })
    return {
        "files": [os.path.basename(f) for f in files],
        "findings": findings,
        "combinations": [{"id": c, "what": what} for c, what in combinations(st)],
        "needs_eyes": NEEDS_EYES,
    }


def print_text(result):
    findings = result["findings"]
    print("scan_source: %d file(s), %d candidate sign(s)" % (len(result["files"]), len(findings)))
    print("Candidates only. Count a sign when it is visible in the rendered image.\n")
    groups = [
        ("FIRST WAVE", lambda f: f["wave"] == "1" and f["strength"] in ("Strong", "Combo")),
        ("SECOND WAVE", lambda f: f["wave"] == "2" and f["strength"] in ("Strong", "Combo")),
        ("EITHER WAVE", lambda f: f["wave"] == "any" and f["strength"] in ("Strong", "Combo")),
        ("WEAK (tie-break only)", lambda f: f["strength"] == "Weak"),
        ("CONTESTED OR UNSCORED (do not score)", lambda f: f["strength"] in ("Contested", "Unscored")),
    ]
    for title, test in groups:
        rows = [f for f in findings if test(f)]
        if not rows:
            continue
        print(title)
        for f in rows:
            print("  %-4s %-9s %s  x%d" % (f["id"], f["strength"], f["sign"], f["count"]))
            print("       at " + ", ".join(f["where"]) + (" ..." if f["count"] > len(f["where"]) else ""))
            for sample in f["samples"]:
                print("       > " + sample)
            if f["note"]:
                print("       note: " + f["note"])
        print()
    if result["combinations"]:
        print("POSSIBLE DECISIVE COMBINATIONS (confirm each part in the image)")
        for combo in result["combinations"]:
            print("  %-4s %s" % (combo["id"], combo["what"]))
        print()
    print("NOT CHECKED BY THIS SCRIPT (look for these yourself)")
    print("  " + result["needs_eyes"])


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("paths", nargs="+", help="source files or folders")
    parser.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = parser.parse_args()
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    result = scan(args.paths)
    if not result["files"]:
        print("no source files found", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print_text(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
