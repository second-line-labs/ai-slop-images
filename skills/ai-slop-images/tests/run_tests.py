#!/usr/bin/env python3
"""Check the two helper scripts against small sample files.

Run after changing the catalogue or the scripts:
    python tests/run_tests.py

The samples are invented pages with no real brand: one built from first-wave
defaults, two from second-wave defaults, and one whose choices come from its
subject (a seed packet). The last one must come back clean.
"""
from __future__ import annotations

import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import image_palette  # noqa: E402
import scan_source  # noqa: E402

FIXTURES = os.path.join(HERE, "fixtures")

SOURCE_CASES = {
    "wave1.html": {
        "must": "C1 C2 C10 G1 G3 G4 G6 S3 S5 Y1 Y3 Y8 T1 T7 I2 I3 I4 W1 W2 W4 W7 W8".split(),
        "must_not": "C6 C7 T2 T4 T5 W6".split(),
        "combos": ["D1", "D5"],
    },
    "wave1_tailwind.jsx": {
        "must": "C1 C2 C4 C10 G1 G3 G4 G6 S3 S5 Y1 Y3 T1 T4 T7 I1 I3 I4 W1 W4 X4".split(),
        "must_not": "C6 C7 G5 T2 W6".split(),
        "combos": ["D1", "D2", "D5"],
    },
    "wave2.html": {
        "must": "C6 C7 C12 S4 T2 T3 T4 T5 T6 T7 Y6 I4 W6".split(),
        "must_not": "C1 C2 G1 G4 Y1 T1 I2 I3".split(),
        "combos": ["D3", "D4"],
    },
    "wave2.svg": {
        "must": "C6 C7 C12 S4 T2 T3 T4 T5 T6 I4 W4".split(),
        "must_not": "C1 C2 T1".split(),
        "combos": ["D3", "D4"],
    },
    "plain.html": {
        "must": [],
        "must_not": "C1 C2 C4 C6 C7 G1 G2 G6 S3 Y1 T1 T2 I3 W1".split(),
        "combos": [],
    },
}

failures = []


def check(label, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + label + ("" if ok else "  -> " + detail))
    if not ok:
        failures.append(label)


def test_sources():
    for name, expect in SOURCE_CASES.items():
        result = scan_source.scan([os.path.join(FIXTURES, name)])
        found = {f["id"] for f in result["findings"]}
        combos = {c["id"] for c in result["combinations"]}
        missing = [s for s in expect["must"] if s not in found]
        check(name + ": expected signs found", not missing, "missing " + " ".join(missing))
        extra = [s for s in expect["must_not"] if s in found]
        check(name + ": no false signs", not extra, "unexpected " + " ".join(extra))
        check(name + ": combinations", combos == set(expect["combos"]),
              "got " + " ".join(sorted(combos)))
    plain = scan_source.scan([os.path.join(FIXTURES, "plain.html")])
    strong = [f["id"] for f in plain["findings"] if f["strength"] == "Strong"]
    check("plain.html: no Strong candidates", not strong, " ".join(strong))


def flags_of(image, folder, name):
    path = os.path.join(folder, name)
    image.save(path)
    result = image_palette.analyse(path)
    return {f["id"] for f in result["flags"]}, result


def test_images():
    from PIL import Image, ImageDraw
    with tempfile.TemporaryDirectory() as folder:
        cream = Image.new("RGB", (800, 800), "#F4F1EA")
        ImageDraw.Draw(cream).rectangle((100, 500, 400, 580), fill="#D97757")
        flags, result = flags_of(cream, folder, "cream.png")
        check("image: cream ground flagged", "C6" in flags, str(flags))
        check("image: terracotta accent flagged", "C7" in flags, str(flags))
        check("image: flat ground has no cast reading", result["cast"] is None)

        white = Image.new("RGB", (800, 800), "#FFFFFF")
        ImageDraw.Draw(white).rectangle((200, 200, 600, 600), fill="#6366F1")
        flags, _ = flags_of(white, folder, "white.png")
        check("image: pure white ground flagged", "C10" in flags, str(flags))
        check("image: violet area flagged", "C1" in flags, str(flags))

        dark = Image.new("RGB", (800, 800), "#0B0B0B")
        ImageDraw.Draw(dark).rectangle((100, 600, 300, 640), fill="#C6FF00")
        flags, _ = flags_of(dark, folder, "dark.png")
        check("image: dark ground with acid accent flagged", "C8" in flags, str(flags))

        packet = Image.new("RGB", (800, 800), "#E9EDE4")
        ImageDraw.Draw(packet).rectangle((500, 0, 800, 800), fill="#B3261E")
        flags, _ = flags_of(packet, folder, "packet.png")
        check("image: subject palette raises no flag", not flags, str(flags))

        warm = Image.new("RGB", (400, 400))
        warm.putdata([(min(255, 60 + (x + y) // 3), min(255, 50 + (x + y) // 3),
                       max(0, (x + y) // 5)) for y in range(400) for x in range(400)])
        flags, result = flags_of(warm, folder, "warm.png")
        check("image: warm lean measured on a photo-like image", "P6" in flags, str(result["cast"]))

        _, result = flags_of(cream, folder, "cream.png")
        thumb = image_palette.analyse(os.path.join(folder, "cream.png"), thumb=200, out=folder)
        check("image: small copy written", os.path.isfile(thumb["thumb"]))


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    test_sources()
    if image_palette.Image is None:
        print("SKIP  image tests (Pillow is not installed)")
    else:
        test_images()
    print()
    print("%d failure(s)" % len(failures))
    sys.exit(1 if failures else 0)
