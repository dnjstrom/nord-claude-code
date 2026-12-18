"""The terminal palette the README recommends: Nord for Alacritty.

Nord's Alacritty palette (nordtheme/alacritty@9949642, src/nord.yaml) with the
README's "Readable diffs" tweaks, as shipped by
https://github.com/dnjstrom/nord-alacritty: a brighter bright black, and the
diff slots repainted with Nord tints. Keep it in step with that repo.
"""

ANSI = [
    "#3b4252", "#bf616a", "#a3be8c", "#ebcb8b", "#81a1c1", "#b48ead", "#88c0d0", "#e5e9f0",
    "#7b88a1", "#bf616a", "#a3be8c", "#ebcb8b", "#81a1c1", "#b48ead", "#8fbcbb", "#eceff4",
]
# Alacritty draws dim (SGR 2) text in these instead of the normal colours.
DIM = [
    "#373e4d", "#94545d", "#809575", "#b29e75", "#68809a", "#8c738c", "#6d96a5", "#aeb3bb",
]
NAMES = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]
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


def named(name):
    """Colour of an ANSI name such as "blue", "blackBright" or "whiteDim"."""
    if name.endswith("Dim"):
        return DIM[NAMES.index(name.removesuffix("Dim"))]
    bright = name.endswith("Bright")
    return ANSI[NAMES.index(name.removesuffix("Bright")) + (8 if bright else 0)]
