# Wildstyle for eza and ls

File lists: folders, links, permissions, sizes, git state and file types.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 📝 [Good to know](#good-to-know)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

```bash
mkdir -p ~/.config/eza
cp wildstyle-night-yard.yml ~/.config/eza/theme.yml
```

For `ls`, `tree` and everything else that reads `LS_COLORS`, load the other file from your shell's file:

```bash
source ~/.config/wildstyle/wildstyle-night-yard-ls-colors.sh
```

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## Good to know

If `LS_COLORS` or `EZA_COLORS` is set in your shell, eza prefers it to its theme file.

## How far it's tested

🟢 loaded: listed files with both themes. It still needs a longer look in daily use. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
