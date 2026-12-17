# AGENTS.md

This repo is a single Claude Code theme: Nord, mapped onto Claude Code's
built-in `dark` theme. See the [README](./README.md) for the colour mapping
and how people install it. It's also Daniel's own theme, pinned by commit
in `~/dotfiles/configuration.nix`.

## Layout

- `themes/nord.json`: the theme (`name`, `base`, `overrides`).
- `.claude-plugin/`: the repo is both a plugin marketplace and its only
  plugin (`"source": "./"`); Claude Code finds the theme in `themes/`.
  `plugin.json` has no `version` on purpose, so installs follow `main`.
- `schemas/theme.schema.json`: token names and colour formats, copied from
  matcra587/claude-themes.
- `screenshot.png`: shown in the README. `scripts/ansi2html.py` renders it.
- `flake.nix`: devShell with `check-jsonschema` and `jq`.

## Commands

- Validate: `check-jsonschema --schemafile schemas/theme.schema.json themes/nord.json`
  (in the devShell, or `uvx check-jsonschema …`). CI runs it on every PR.
- Check the manifests: `claude plugin validate .` (local only; CI checks
  they parse with `jq`). The `ICON_MISSING` warning is expected.
- Try the plugin without installing it: `claude --plugin-dir .`, then
  `/theme` lists "Nord — from nord".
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
- Shimmers add 20 to each RGB channel, capped at 255. Diff backgrounds blend
  `nord14` (added) or `nord11` (removed) over `nord0`: 20% for lines, 10% for
  dimmed, 15% for words, each channel rounded.
- Keep the README's colour-mapping table in step with the JSON.
- When Claude Code adds tokens, update `schemas/theme.schema.json` (from
  upstream's newer copy, or by adding the token), then map the new token.

## Retaking the screenshot

Retake it when colours change. In a detached tmux session (its own pane, so
its hooks can't touch yours), in an empty scratch folder:

1. `tmux new-session -d -s nordshot -x 110 -y 45 "COLORTERM=truecolor claude --plugin-dir <repo>"`,
   accept the folder-trust prompt, and select the Nord theme in `/theme`.
2. Send a prompt that gets a reply with a code block, inline code, bold
   text and a list, without tools.
3. `tmux capture-pane -t nordshot -e -N -p > capture.ansi`, drop the header
   lines and repeated blank lines, then
   `python3 scripts/ansi2html.py capture.ansi <first-line> shot.html`.
   The script colours the terminal's 16 ANSI slots with the Nord Alacritty
   palette (nordtheme/alacritty@9949642, `src/nord.yaml`).
4. Screenshot the `#term` element of `shot.html` at device scale in a
   headless browser, save it as `screenshot.png`, and look at it.
