# Nord for Claude Code

The [Nord](https://www.nordtheme.com) palette as a [Claude Code](https://code.claude.com) theme. Every colour of Claude Code's built-in `dark` theme is mapped to the Nord colour nearest in hue, so each element keeps the colour family it has in Claude's own theme: blue stays blue, purple stays purple, grey stays grey.

![Claude Code with the Nord theme](screenshot.png)

> [!NOTE]
> Code blocks, inline code and diff backgrounds take their colours from your terminal, not from the theme: the theme is based on Claude Code's `dark-ansi` preset, and themes can't override syntax colours. They look like the screenshot in a terminal that uses a [Nord colour scheme](https://www.nordtheme.com/ports), such as [Nord for Alacritty](https://github.com/nordtheme/alacritty/blob/9949642f3903e8fcb62bfc03f09410e3d78440c2/src/nord.yaml), with the two tweaks in [Readable diffs](#readable-diffs).

## Install

### As a plugin

Inside Claude Code:

```text
/plugin install nord-claude-code --marketplace dnjstrom/nord-claude-code
```

On Claude Code older than 2.1.275, add the marketplace first:

```text
/plugin marketplace add dnjstrom/nord-claude-code
/plugin install nord-claude-code@nord-claude-code
```

Then open `/theme` and pick **Nord** (listed as "from nord-claude-code"). If it isn't listed, run `/reload-plugins` and open `/theme` again. Plugin updates follow this repository's `main` branch.

### As a file

Copy [`themes/nord.json`](themes/nord.json) into `~/.claude/themes/`:

```bash
mkdir -p ~/.claude/themes
curl -fsSLo ~/.claude/themes/nord.json https://raw.githubusercontent.com/dnjstrom/nord-claude-code/main/themes/nord.json
```

Then pick **Nord** in `/theme`, or set it in `~/.claude/settings.json`:

```json
{ "theme": "custom:nord" }
```

With home-manager, pin a commit:

```nix
home.file.".claude/themes/nord.json".source = "${
  pkgs.fetchFromGitHub {
    owner = "dnjstrom";
    repo = "nord-claude-code";
    rev = "<commit>";
    hash = "<hash>"; # nix flake prefetch github:dnjstrom/nord-claude-code/<commit>
  }
}/themes/nord.json";
```

## Colour mapping

| Role | Claude `dark` | Nord colour |
| --- | --- | --- |
| Main text and inverse text | white, black | `nord6` `#eceff4`, `nord0` `#2e3440` |
| Prompts | grey | `nord1` `#3b4252`, `nord2` `#434c5e` on hover |
| Message action, shell message, sidebar and memory surfaces | dark grey | `nord1` `#3b4252` |
| Selection and empty rate limit | dark blue, dark grey | `nord3` `#4c566a` |
| Inactive text and its shimmer | mid grey | `#7b88a1`, `#8f9cb5` (lighter `nord3` shades) |
| Subtle text | dark grey | `#6d7a96` (a lighter `nord3` shade, readable on the prompt background, where Claude Code pins your prompt while you scroll) |
| Prompt border | dark grey | `#6d7a96`, like subtle text (shimmer `#818eaa`); `nord3` was too faint to see |
| Claude, Clawd, fast mode and assistant label | orange | `nord12` `#d08770` |
| Permission, spinner, suggestions, memory indicator, rate-limit fill, user label | periwinkle blue | `nord9` `#81a1c1` |
| IDE, rainbow indigo | medium blue, indigo | `nord10` `#5e81ac` |
| Plan mode | teal | `nord7` `#8fbcbb` |
| Background tasks, cyan subagents | cyan | `nord8` `#88c0d0` |
| Accept edits, skills, ultra effort, merged | violet | `nord15` `#b48ead` |
| Shell mode border, pink subagents | pink | `nord15` `#b48ead` (Nord has no pink) |
| Success, warning (and Chrome yellow) and error | green, amber, red | `nord14` `#a3be8c`, `nord13` `#ebcb8b`, `nord11` `#bf616a` |
| Blue subagents, professional blue and rainbow blue | blue | `nord9` `#81a1c1` |
| Diff backgrounds: added and removed lines, changed words | green, red tints | 256-colour slots 22, 28, 52 and 88 (see [Readable diffs](#readable-diffs)) |

Every accent shimmer adds 20 to each RGB channel, capped at 255.

The theme is based on `dark-ansi` rather than `dark` because Claude Code colours inline code in replies from the base preset, not from the overrides; `dark-ansi` makes it bright blue, which is `nord9` in a Nord terminal. Every other token is overridden.

## Readable diffs

While syntax highlighting is on (always, with this theme's base), Claude Code reduces RGB diff backgrounds to the nearest colour in the terminal's 256-colour palette, which has no Nord blue-greys: Nord-tinted reds and greens come out as neutral grey. Numbered 256-colour slots pass through unchanged, so the theme puts diffs on four of them. Out of the box they are dark green and red, which read fine in any terminal:

| Slot | Used for | Default | Nord tint |
| --- | --- | --- | --- |
| 22 | added lines and their line numbers | `#005f00` | `#45504f` (`nord14` at 20% over `nord0`) |
| 28 | changed words on added lines | `#008700` | `#5a685d` (`nord14` at 38%) |
| 52 | removed lines and their line numbers | `#5f0000` | `#4b3d48` (`nord11` at 20%) |
| 88 | changed words on removed lines | `#870000` | `#654550` (`nord11` at 38%) |

To get the Nord tints, have the terminal repaint those slots. Comments in added code use the terminal's bright black, which in the Nord palette (`nord3` `#4c566a`) is too dim to read on a tinted line, so raise it too. For Alacritty, [Nord for Alacritty](https://github.com/dnjstrom/nord-alacritty) is the Nord palette with both changes; to add them to another Alacritty config instead:

```toml
[colors.bright]
black = "#7b88a1"

[[colors.indexed_colors]]
index = 22
color = "#45504f"

[[colors.indexed_colors]]
index = 28
color = "#5a685d"

[[colors.indexed_colors]]
index = 52
color = "#4b3d48"

[[colors.indexed_colors]]
index = 88
color = "#654550"
```

Raising bright black also lightens everything else your terminal draws in it, such as shell autosuggestions and tmux borders.

## Changing the theme

Link your working copy into Claude Code's themes folder, then pick it in `/theme`; edits show up live:

```bash
mkdir -p ~/.claude/themes
ln -sf "$PWD/themes/nord.json" ~/.claude/themes/nord.json
```

Claude Code silently ignores unknown or misspelt tokens, so validate every change against the schema:

```bash
uvx check-jsonschema --schemafile schemas/theme.schema.json themes/nord.json
```

With Nix, `nix develop` (or direnv) provides `check-jsonschema`. CI runs the same check on every pull request.

[`tests/color-cases.toml`](tests/color-cases.toml) collects colour combinations that have been hard to read on real screens, such as the prompt pinned while scrolling, comments on diff lines and fzf's selected row, each with minimum contrasts. Check them, and render them as a sheet to compare before and after a change:

```bash
python3 scripts/color_cases.py --html sheet.html
```

## Credits and licence

Forked from [matcra587/claude-themes](https://github.com/matcra587/claude-themes) by Matt Craven, which ports many palettes to Claude Code; this repository keeps only Nord and remaps it to follow Claude's `dark` theme. The theme JSON schema in [`schemas/`](schemas/theme.schema.json) is Matt Craven's, copied from that repository.

The [Nord palette](https://github.com/nordtheme/nord/blob/1cef71605416a222e57225b544540ce0fcec18d4/src/nord.scss) is by Sven Greb and licensed under MIT; its notice is in [`LICENSES/nord.txt`](LICENSES/nord.txt). The theme is licensed under [MIT](LICENSE).
