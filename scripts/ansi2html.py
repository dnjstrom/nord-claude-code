"""Render a `tmux capture-pane -e -p` dump as HTML in the Nord terminal palette.

Usage: ansi2html.py <capture> <first-line> <out.html>
"""

import html
import re
import sys

# Nord Alacritty palette (nordtheme/alacritty@9949642, src/nord.yaml), with
# the README's "Readable diffs" tweaks: brighter bright black, and the diff
# slots repainted with Nord tints.
ANSI = [
    "#3b4252", "#bf616a", "#a3be8c", "#ebcb8b", "#81a1c1", "#b48ead", "#88c0d0", "#e5e9f0",
    "#7b88a1", "#bf616a", "#a3be8c", "#ebcb8b", "#81a1c1", "#b48ead", "#8fbcbb", "#eceff4",
]
FG, BG = "#d8dee9", "#2e3440"


INDEXED = {22: "#45504f", 28: "#5a685d", 52: "#4b3d48", 88: "#654550"}


def xterm256(n):
    if n in INDEXED:
        return INDEXED[n]
    if n < 16:
        return ANSI[n]
    if n < 232:
        n -= 16
        steps = [0, 95, 135, 175, 215, 255]
        return "#%02x%02x%02x" % (steps[n // 36], steps[n // 6 % 6], steps[n % 6])
    v = 8 + (n - 232) * 10
    return "#%02x%02x%02x" % (v, v, v)


def render(text):
    out, state = [], {"fg": None, "bg": None, "bold": False, "dim": False, "italic": False, "ul": False, "rev": False}
    for part in re.split(r"(\x1b\[[0-9;:]*m)", text):
        m = re.fullmatch(r"\x1b\[([0-9;:]*)m", part)
        if not m:
            if not part:
                continue
            fg, bg = state["fg"] or FG, state["bg"]
            if state["rev"]:
                fg, bg = bg or BG, fg
            style = [f"color:{fg}"]
            if bg:
                style.append(f"background:{bg}")
            if state["bold"]:
                style.append("font-weight:bold")
            if state["dim"]:
                style.append("opacity:.6")
            if state["italic"]:
                style.append("font-style:italic")
            if state["ul"]:
                style.append("text-decoration:underline")
            out.append(f'<span style="{";".join(style)}">{html.escape(part)}</span>')
            continue
        codes = [int(c) if c else 0 for c in m.group(1).replace(":", ";").split(";")]
        i = 0
        while i < len(codes):
            c = codes[i]
            if c == 0:
                state = {k: (False if isinstance(v, bool) else None) for k, v in state.items()}
            elif c == 1:
                state["bold"] = True
            elif c == 2:
                state["dim"] = True
            elif c == 3:
                state["italic"] = True
            elif c == 4:
                state["ul"] = True
            elif c == 7:
                state["rev"] = True
            elif c == 27:
                state["rev"] = False
            elif c == 22:
                state["bold"] = state["dim"] = False
            elif c == 23:
                state["italic"] = False
            elif c == 24:
                state["ul"] = False
            elif 30 <= c <= 37:
                state["fg"] = ANSI[c - 30]
            elif 90 <= c <= 97:
                state["fg"] = ANSI[c - 90 + 8]
            elif 40 <= c <= 47:
                state["bg"] = ANSI[c - 40]
            elif 100 <= c <= 107:
                state["bg"] = ANSI[c - 100 + 8]
            elif c == 39:
                state["fg"] = None
            elif c == 49:
                state["bg"] = None
            elif c in (38, 48):
                key = "fg" if c == 38 else "bg"
                if codes[i + 1] == 5:
                    state[key] = xterm256(codes[i + 2])
                    i += 2
                elif codes[i + 1] == 2:
                    state[key] = "#%02x%02x%02x" % tuple(codes[i + 2 : i + 5])
                    i += 4
            i += 1
    return "".join(out)


capture, first, dest = sys.argv[1], int(sys.argv[2]), sys.argv[3]
# Drop OSC sequences (hyperlinks, titles); only their visible text belongs in the image.
raw = re.sub(r"\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)", "", open(capture).read())
lines = raw.split("\n")[first:]
while lines and not re.sub(r"\x1b\[[0-9;:]*m", "", lines[-1]).strip():
    lines.pop()
# One pass, so colours set on one line carry over to the next, as in the terminal.
body = render("\n".join(lines) + "\x1b[0m")
open(dest, "w").write(
    f"""<!doctype html><meta charset="utf-8"><style>
body{{margin:0;background:{BG}}}
pre{{margin:0;padding:20px 24px;display:inline-block;background:{BG};color:{FG};
font:15px/1.35 "Menlo","SF Mono",monospace}}
</style><pre id="term">{body}</pre>"""
)
