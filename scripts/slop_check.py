#!/usr/bin/env python3
"""Flag common template habits in HTML, JSX, TSX, and CSS files.

Heuristic and line-based. It cannot judge whether a design is good.
Exit codes: 0 no findings, 1 findings, 2 usage or file error.
"""
import argparse
import colorsys
import html
import re
import sys
from pathlib import Path

EXTENSIONS = {".html", ".htm", ".jsx", ".tsx", ".css"}

SLOGANS = re.compile(
    r"\b(supercharg\w*|seamless(?:ly)?|next[- ]gen(?:eration)?|revolutioni[sz]\w*|"
    r"game[- ]chang\w*|cutting[- ]edge|unleash\w*|unlock the (?:power|potential)|"
    r"elevate your [\w-]+|to the next level)\b", re.I)
EMOJI = re.compile(
    "[\U0001F300-\U0001FAFF\u231A\u231B\u23F0-\u23F3\u2600\u2601\u2614\u2615"
    "\u2699\u26A0\u26A1\u2705\u2728\u274C\u2764\u2B50]")
HEX = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})(?![\w-])")
TW_GRADIENT = re.compile(
    r"\b(?:from|via|to)-(?:purple|indigo|violet|fuchsia)-\d{2,3}\b")
CSS_BLUR = re.compile(r"(?<!-)\bfilter\s*:[^;}]*?blur\(\s*(\d+(?:\.\d+)?)px", re.I)
TW_BLUR = re.compile(r"(?<![-\w])blur-(?:2xl|3xl|\[(?:[4-9]\d|\d{3,})px\])")
TW_GRAY = re.compile(
    r"(?<![-\w:])text-(?:gray|slate|zinc|neutral|stone)-(?:300|400)\b")
DARK_TW = re.compile(
    r"(?<![-\w:])bg-(?:black|(?:gray|slate|zinc|neutral|stone)-(?:800|900|950))\b")
MOTION = re.compile(
    r"@keyframes|(?<![-\w])(?:transition|animation)(?:-[a-z]+)?\s*:(?!\s*none)|"
    r"(?<![-\w])animate-(?!none)[a-z]|(?<![-\w])transition(?:-(?:all|colors|opacity|"
    r"transform|shadow))?(?=[\s\"'`])(?=[^<>]*(?:duration-|[\"'`]))|"
    r"from [\"'](?:framer-motion|motion/react)[\"']")
REDUCED = re.compile(r"prefers-reduced-motion|motion-reduce:|motion-safe:|useReducedMotion")


def blank(match):
    """Replace a comment with spaces but keep its newlines."""
    return re.sub(r"[^\n]", " ", match.group(0))


def strip_comments(text):
    text = re.sub(r"<!--.*?-->", blank, text, flags=re.S)
    text = re.sub(r"(?<![^\s{};>])/\*.*?\*/", blank, text, flags=re.S)
    return re.sub(r"^[ \t]*//.*$", blank, text, flags=re.M)


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def rgb(value):
    h = value.lstrip("#")
    if len(h) in (3, 4):
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def luminance(color):
    r, g, b = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
               for c in color)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def is_purple(value):
    hue, _, sat = colorsys.rgb_to_hls(*rgb(value))
    return 235 <= hue * 360 <= 300 and sat >= 0.4


def is_gray(color):
    return max(color) - min(color) <= 0.2


def resolve(value, variables):
    """Return the RGB color of a CSS value, or None if it cannot be known."""
    if "gradient" in value:
        return None
    var = re.search(r"var\(\s*(--[\w-]+)", value)
    if var:
        value = variables.get(var.group(1), "")
    found = HEX.search(value)
    if found:
        return rgb(found.group(0))
    word = value.replace("!important", "").strip().lower()
    return {"white": (1, 1, 1), "black": (0, 0, 0)}.get(word)


def check_gradients(text):
    for start in re.finditer(r"(?:linear|radial|conic)-gradient\(", text):
        depth, pos = 1, start.end()
        while pos < len(text) and depth:
            depth += {"(": 1, ")": -1}.get(text[pos], 0)
            pos += 1
        body = text[start.start():pos]
        if any(is_purple(h) for h in HEX.findall(body)) or re.search(
                r"\b(purple|indigo|violet)\b", body, re.I):
            yield line_of(text, start.start())


def css_blocks(text):
    """Yield (offset, body) for CSS rule blocks and inline style attributes."""
    for m in re.finditer(r"\{([^{}]*)\}", text):
        yield m.start(1), m.group(1)
    for m in re.finditer(r"style\s*=\s*([\"'])(.*?)\1", text, re.S):
        yield m.start(2), m.group(2)


def check_contrast(text):
    variables = {}
    for name, value in re.findall(r"(--[\w-]+)\s*:\s*(#[0-9a-fA-F]{3,8})", text):
        variables.setdefault(name, value)
    blocks = list(css_blocks(text))
    decl = re.compile(r"(?<![-\w])(color|background(?:-color)?)\s*:\s*([^;}]+)", re.I)
    dark_page = bool(DARK_TW.search(text))
    for _, body in blocks:
        for m in decl.finditer(body):
            if m.group(1).lower() != "color":
                bg = resolve(m.group(2), variables)
                if bg and luminance(bg) < 0.2:
                    dark_page = True
    for offset, body in blocks:
        fg = bg = None
        fg_pos = 0
        has_bg = False
        for m in decl.finditer(body):
            if m.group(1).lower() == "color":
                fg, fg_pos = resolve(m.group(2), variables), m.start()
            else:
                has_bg, bg = True, resolve(m.group(2), variables)
        if not fg:
            continue
        line = line_of(text, offset + fg_pos)
        if bg:
            ratio = contrast(fg, bg)
            if ratio < 4.5:
                yield line, f"text is {ratio:.2f}:1 on its background"
        elif not has_bg and not dark_page and is_gray(fg):
            ratio = contrast(fg, (1, 1, 1))
            if 1.5 < ratio < 4.5:
                yield line, f"gray text is {ratio:.2f}:1 on white"
    if not dark_page:
        for m in TW_GRAY.finditer(text):
            yield line_of(text, m.start()), f"{m.group(0)} is likely too faint"


def check(text, has_global_reduced_motion):
    text = strip_comments(text)
    found = []

    def add(line, rule, tip):
        found.append((line, rule, tip))

    for line in check_gradients(text):
        add(line, "purple-gradient", "Use a flat color and show the real product.")
    for number, raw in enumerate(text.split("\n"), 1):
        if TW_GRADIENT.search(raw):
            add(number, "purple-gradient", "Use a flat color and show the real product.")
        blur = CSS_BLUR.search(raw)
        if (blur and float(blur.group(1)) >= 40) or TW_BLUR.search(raw):
            add(number, "blur-blob", "Remove the decorative blur.")
        line = html.unescape(raw)
        for m in SLOGANS.finditer(line):
            add(number, "vague-slogan",
                f'"{m.group(0)}": say what it does, to what, for whom.')
        if EMOJI.search(line):
            add(number, "emoji-icon", "Use one icon set, or no icon.")
    for line, detail in check_contrast(text):
        add(line, "low-contrast", f"{detail}; aim for 4.5:1 (3:1 if large).")
    motion = MOTION.search(text)
    if motion and not has_global_reduced_motion and not REDUCED.search(text):
        add(line_of(text, motion.start()), "reduced-motion",
            "Add a prefers-reduced-motion alternative.")
    return sorted(set(found))


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Flag template habits in HTML, JSX, TSX, and CSS files.",
        epilog="example: python scripts/slop_check.py examples/before.html")
    parser.add_argument("files", nargs="+", help="files to check")
    args = parser.parse_args(argv)

    sources, failed = [], False
    for name in args.files:
        path = Path(name)
        try:
            if path.suffix.lower() not in EXTENSIONS:
                raise ValueError("unsupported type (use .html, .htm, .jsx, .tsx, .css)")
            sources.append((name, path.read_text(encoding="utf-8-sig")))
        except (OSError, ValueError) as error:
            print(f"error: {name}: {error}", file=sys.stderr)
            failed = True

    # A reduced-motion rule in a passed stylesheet covers the other files.
    global_reduced = any(
        name.lower().endswith(".css") and "prefers-reduced-motion" in strip_comments(text)
        for name, text in sources)

    total = 0
    for name, text in sources:
        for line, rule, tip in check(text, global_reduced):
            print(f"{name}:{line}: [{rule}] {tip}")
            total += 1
    if sources:
        print(f"{total} finding(s) in {len(sources)} file(s).")
    if failed:
        parser.print_usage(sys.stderr)
        return 2
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
