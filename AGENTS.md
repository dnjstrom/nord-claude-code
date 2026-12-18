# AGENTS.md

This repo is a single Claude Code theme: Nord, mapped onto Claude Code's
built-in `dark` theme. See the [README](./README.md) for the colour mapping
and how people install it. It's also Daniel's own theme: his dotfiles link
`~/.claude/themes/nord.json` to this checkout's `themes/nord.json`, so an
edit applies to every new Claude session at once. Iterate on `main` and
commit and push there; no PRs or dotfiles bumps are needed.

## Layout

- `themes/nord.json`: the theme (`name`, `base`, `overrides`).
- `.claude-plugin/`: the repo is both a plugin marketplace and its only
  plugin (`"source": "./"`); Claude Code finds the theme in `themes/`.
  `plugin.json` has no `version` on purpose, so installs follow `main`.
- `schemas/theme.schema.json`: token names and colour formats, copied from
  matcra587/claude-themes.
- `screenshot.png`: shown in the README. `scripts/ansi2html.py` renders it.
- `tests/color-cases.toml`: colour combinations from real screens (pinned
  prompt, diff lines, fzf rows…), each with contrast checks and minimums.
  `scripts/color_cases.py` checks and renders them; `scripts/nord_terminal.py`
  is the terminal palette both scripts use (keep it in step with
  nord-alacritty).
- `flake.nix`: devShell with `check-jsonschema`, `jq` and `python3`.

## Commands

- Validate: `check-jsonschema --schemafile schemas/theme.schema.json themes/nord.json`
  (in the devShell, or `uvx check-jsonschema …`). CI runs it on every PR,
  pinned to 0.38.2; the devShell has whatever nixpkgs ships.
- Check the manifests: `claude plugin validate .` (local only; CI checks
  they parse with `jq`). The `ICON_MISSING` warning and the one about the plugin name reading as Anthropic's (it contains "claude") are expected.
- Try the plugin without installing it: `claude --plugin-dir .`, then
  `/theme` lists "Nord — from nord-claude-code".
- Check colour cases: `python3 scripts/color_cases.py` (CI runs it).
  `--html sheet.html` renders every case in its real colours; screenshot it
  before and after a change and compare. `--theme <file>` checks a candidate
  copy of the theme without editing it; `--suggest-min` prints each check's
  current ratio, rounded down, as a candidate minimum.
- Format the flake: `nix fmt -- flake.nix`.

## Rules for theme changes

- Claude Code silently ignores unknown or misspelt tokens: a typo is an
  invisible no-op. Validate every change.
- Tokens absent from `overrides` fall through to the `base` preset. This
  theme deliberately overrides every token except what `dark-ansi` should
  supply (inline code colour; see README).
- Mapping rule: each token takes the Nord colour nearest in hue to its value
  in Claude's `dark` theme. Keep `claude` (orange) and `permission` (blue) in
  different hue families, and keep `subtle`, `inactive` and
  `inactiveShimmer` distinct (three tiers of dim text).
- `subtle` is also the text of the prompt Claude Code pins to the top while
  you scroll, drawn on `userMessageBackground`. Keep that pair readable
  (about 2.3:1 now); `nord3` on `nord2` was invisible.
- Shimmers add 20 to each RGB channel, capped at 255.
- Diff tokens must be numbered 256-colour slots (`ansi256(n)`), never RGB:
  with syntax highlighting on (always, with an ANSI base), Claude Code
  reduces RGB diff backgrounds to the nearest 256-colour grey. Lines use
  22/52 and changed words 28/88, which terminals can repaint with Nord tints
  (README, "Readable diffs"). Don't use `ansi:blackBright` (`nord3`) behind
  code: comments are drawn in it. `diffAddedDimmed`/`diffRemovedDimmed`
  colour the line-number gutter, so keep each equal to its line's token.
  Check a diff change in the `/theme` preview, which shows one.
- Keep the README's colour-mapping table in step with the JSON.
- Before changing colours, render `tests/color-cases.toml` with `--html` and
  screenshot it, then again after. When a real screen shows a new hard
  combination, add it as a case (with where it shows up). Raise a `min` when
  a check improves; lower one only on purpose, saying why in its `what`.
- When Claude Code adds tokens, update `schemas/theme.schema.json` (from
  upstream's newer copy, or by adding the token), then map the new token.

## Retaking the screenshot

Retake it when colours change. In a detached tmux session (its own pane, so
its hooks can't touch yours), in an empty scratch folder:

1. Copy `themes/nord.json` to `~/.claude/themes/nord-preview.json` (removed
   again at the end), then
   `tmux new-session -d -s nordshot -x 110 -y 50 "COLORTERM=truecolor claude --settings '{\"theme\":\"custom:nord-preview\"}'"`
   and accept the folder-trust prompt. `--settings` applies the theme to
   this session only, without touching your own settings.
2. Send a prompt that makes a small edit with the Edit tool (so a diff
   shows) and replies with inline code, e.g. changing one line of a short
   Python file.
3. `tmux capture-pane -t nordshot -e -N -p > capture.ansi`, drop the header
   lines and repeated blank lines, then
   `python3 scripts/ansi2html.py capture.ansi <first-line> shot.html`.
   The script colours the terminal with the Nord Alacritty palette
   (nordtheme/alacritty@9949642, `src/nord.yaml`) plus the README's
   "Readable diffs" tweaks, so it shows the recommended setup.
4. Screenshot the `#term` element of `shot.html` at device scale in a
   headless browser, save it as `screenshot.png`, and look at it.
