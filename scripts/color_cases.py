"""Check and render the colour cases in tests/color-cases.toml.

Usage: color_cases.py [--theme themes/nord.json] [--html out.html]

Prints the contrast of every check and exits 1 if any is below its `min`.
With --html, also writes a sheet that renders each case's lines in their real
colours next to its checks, to screenshot and compare before and after a
colour change. --theme checks another theme file, such as a candidate copy.
"""

import argparse
import html
import json
import math
import sys
import tomllib
from pathlib import Path

from nord_terminal import BG, FG, named, xterm256

ROOT = Path(__file__).resolve().parents[1]


def theme_hex(value):
    """Hex for a theme value: rgb(), #hex, ansi:<name> or ansi256(<n>)."""
    if value.startswith("rgb("):
        return "#%02x%02x%02x" % tuple(int(c) for c in value[4:-1].split(","))
    if value.startswith("ansi:"):
        return named(value[5:])
    if value.startswith("ansi256("):
        return xterm256(int(value[8:-1]))
    return value


def resolve(ref, overrides):
    """Hex for "theme:<token>", "terminal:<name or slot>" or "#rrggbb"."""
    kind, _, name = ref.partition(":")
    if kind == "theme":
        return theme_hex(overrides[name])
    if kind == "terminal":
        if name == "background":
            return BG
        if name == "foreground":
            return FG
        return xterm256(int(name)) if name.isdigit() else named(name)
    return ref


def luminance(hex_colour):
    channels = [int(hex_colour[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(a, b):
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def evaluate(cases, overrides):
    """Resolve every colour and check, adding hex values and results."""
    for case in cases:
        case["rendered"] = [
            [(text, resolve(fg, overrides), resolve(bg, overrides)) for text, fg, bg in line]
            for line in case["lines"]
        ]
        for check in case["check"]:
            check["ratio"] = contrast(resolve(check["a"], overrides), resolve(check["b"], overrides))
            check["fail"] = check["ratio"] < check["min"]
    return cases


def sheet(cases):
    blocks = []
    for case in cases:
        lines = "\n".join(
            "".join(
                f'<span style="color:{fg};background:{bg}">{html.escape(text)}</span>'
                for text, fg, bg in line
            )
            for line in case["rendered"]
        )
        checks = "".join(
            f'<li class="{"fail" if c["fail"] else ""}">{c["ratio"]:.2f} (min {c["min"]}): {html.escape(c["what"])}</li>'
            for c in case["check"]
        )
        blocks.append(
            f'<section><h2>{html.escape(case["name"])}</h2><p>{html.escape(case["where"])}</p>'
            f"<pre>{lines}</pre><ul>{checks}</ul></section>"
        )
    return (
        '<!doctype html><meta charset="utf-8"><style>'
        f"body{{margin:0;background:{BG};color:#d8dee9;font:13px sans-serif}}"
        "#cases{display:inline-block;padding:4px 20px 12px}"
        "section{margin:14px 0}h2{font-size:14px;margin:0 0 2px;color:#eceff4}p{margin:0 0 6px;color:#a5abb6}"
        "pre{margin:0;font:15px/1.4 Menlo,monospace}ul{margin:4px 0 0;padding-left:18px;color:#a5abb6}"
        "li.fail{color:#bf616a}"
        f'</style><div id="cases">{"".join(blocks)}</div>'
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--theme", type=Path, default=ROOT / "themes/nord.json", help="theme file to check")
    parser.add_argument("--html", type=Path, help="write the rendered sheet here")
    parser.add_argument(
        "--suggest-min",
        action="store_true",
        help="print each check's ratio rounded down to one decimal, to use as its min",
    )
    args = parser.parse_args()

    overrides = json.loads(args.theme.read_text())["overrides"]
    cases = evaluate(tomllib.loads((ROOT / "tests/color-cases.toml").read_text())["case"], overrides)
    failed = []
    for case in cases:
        print(case["name"])
        for check in case["check"]:
            if args.suggest_min:
                print(f'  {math.floor(check["ratio"] * 10) / 10:4}  {check["what"]}')
                continue
            print(f'  {"FAIL" if check["fail"] else "ok  "} {check["ratio"]:5.2f} (min {check["min"]:4})  {check["what"]}')
            if check["fail"]:
                failed.append(f'{case["name"]}: {check["what"]}')

    if args.html:
        args.html.write_text(sheet(cases))
    if failed:
        print(f"{len(failed)} check(s) below their minimum:", *failed, sep="\n  ", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
