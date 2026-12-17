# Nord

The official Nord palette (`nord0`..`nord15`) ported to Claude.

## Installation

Run these commands inside Claude Code.

1. **Add the marketplace.** You only need to do this once.

   ```text
   /plugin marketplace add matcra587/claude-themes
   ```

2. **Install the theme family.**

   ```text
   /plugin install nord@claude-themes
   ```

   Choose **Install for you** to use the themes across your projects.

3. **Choose a theme.**

   ```text
   /theme
   ```

   Select a variant from the family you installed. If it does not appear, run `/reload-plugins`, then open `/theme` again.

## Themes

| Theme       | Base        | Source                                |
| ----------- | ----------- | ------------------------------------- |
| Nord        | `dark-ansi` | Claude's `dark` theme in Nord shades  |
| Nord (ANSI) | `dark-ansi` | Official Nord palette (nord0..nord15) |

## Variants

Choose the regular theme for fixed colours. Choose **(ANSI)** when your terminal uses the official Nord Alacritty palette described below. See the [theme previews](PREVIEWS.md) and [ANSI guide](../../README.md#ansi-variants).

## Colour mapping

This fork maps every colour of Claude Code's built-in `dark` theme to the Nord colour nearest in hue, so each element keeps the colour family it has in Claude's own theme: blue stays blue, purple stays purple, grey stays grey.

| Role | Claude `dark` | Nord colour |
| --- | --- | --- |
| Main text and background | white, black | `nord6` `#eceff4`, `nord0` `#2e3440` |
| Prompts | grey | `nord2` `#434c5e`, `nord3` `#4c566a` on hover |
| Message action, sidebar and memory surfaces | dark grey | `nord1` `#3b4252` |
| Selection and empty rate limit | dark blue, dark grey | `nord3` `#4c566a` |
| Inactive text and its shimmer | mid grey | `#7b88a1`, `#8f9cb5` (lighter `nord3` shades) |
| Subtle text, prompt border | dark grey | `nord3` `#4c566a` (border shimmer `#616e88`) |
| Claude, Clawd, fast mode and assistant label | orange | `nord12` `#d08770` |
| Permission, spinner, suggestions, memory indicator, rate-limit fill, user label | periwinkle blue | `nord9` `#81a1c1` |
| IDE, rainbow indigo | medium blue, indigo | `nord10` `#5e81ac` |
| Plan mode | teal | `nord7` `#8fbcbb` |
| Background tasks, cyan subagents | cyan | `nord8` `#88c0d0` |
| Accept edits, skills, ultra effort, merged | violet | `nord15` `#b48ead` |
| Shell mode border, pink subagents | pink | `nord15` `#b48ead` (Nord has no pink) |
| Success, warning and error | green, amber, red | `nord14` `#a3be8c`, `nord13` `#ebcb8b`, `nord11` `#bf616a` |
| Blue subagents, professional blue and rainbow blue | blue | `nord9` `#81a1c1` |

Every RGB accent shimmer adds 20 to each channel, capped at 255. Diff backgrounds blend `nord14` or `nord11` over `nord0`: 20% accent for lines, 10% for dimmed context and 15% for words, rounding each channel to the nearest integer.

The theme is based on `dark-ansi` instead of `dark`: Claude Code colours inline code in replies from the base preset rather than the overrides, and `dark-ansi` makes it bright blue, `nord9` in the Nord terminal palette below. Every other token is overridden.

## ANSI terminal palette

The ANSI theme assumes the [official Nord Alacritty palette](https://github.com/nordtheme/alacritty/blob/9949642f3903e8fcb62bfc03f09410e3d78440c2/src/nord.yaml). Normal slots 0–7 contain `nord1`, `nord11`, `nord14`, `nord13`, `nord9`, `nord15`, `nord8` and `nord5`. Bright black is `nord3`, bright cyan is `nord7`, and bright white is `nord6`; the other bright accents equal their normal partners. The previews use that same terminal palette.

Normal slots provide exact accent matches. ANSI text uses `white` (`nord5`), the closest Snow Storm text slot. The background token uses fixed xterm 237 (`#3a3a3a`). Inactive text, its shimmer and subtle text use 243 (`#767676`), 244 (`#808080`) and 245 (`#8a8a8a`). Hover and selection use 239 (`#4e4e4e`) to stay distinct from the `black` message surface. These neutral approximations lose Nord's blue tint.

Orange uses fixed xterm 173 (`#d7875f`) with shimmer 180 (`#d7af87`); indigo uses 67 (`#5f87af`). Other unpaired shimmers use fixed xterm approximations: 110 (blue), 151 (green), 152 (cyan), 174 (red), 181 (purple) and 223 (yellow). The terminal must retain the standard xterm cube and greys above slot 15. ANSI diff tokens inherit the ANSI base preset.

## Sources and licence

The [canonical palette and role comments](https://github.com/nordtheme/nord/blob/1cef71605416a222e57225b544540ce0fcec18d4/src/nord.scss), Alacritty port and Vim theme are by Sven Greb and licensed under MIT. This plugin adapts them into Claude theme roles, brighter dim text, derived shimmers, blended diff backgrounds and ANSI approximations. Upstream licence notices are packaged in [LICENSES](LICENSES/). Exact source revisions and SHA-256 checksums are recorded in [.claude-plugin/plugin.json](.claude-plugin/plugin.json) and [palettes/nord.json](palettes/nord.json).
