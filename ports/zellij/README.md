# Wildstyle for Zellij

Colours for frames, tabs and the status bar.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

```bash
mkdir -p ~/.config/zellij/themes
cp *.kdl ~/.config/zellij/themes/
```

Then, in `~/.config/zellij/config.kdl`:

```kdl
theme "wildstyle-night-yard"
```

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## How far it's tested

⚪ not checked yet: its files were converted, but not read by a program yet. It hasn't been looked at in the app from this folder yet. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
