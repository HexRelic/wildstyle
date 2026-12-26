# Wildstyle for Yazi

A flavor for the file manager: panes, tabs, status, file types.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

```bash
mkdir -p ~/.config/yazi/flavors
cp -r *.yazi ~/.config/yazi/flavors/
```

Then, in `~/.config/yazi/theme.toml`:

```toml
[flavor]
dark = "wildstyle-night-yard"
light = "wildstyle-chrome-wall"
```

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## How far it's tested

🟢 loaded: opened in Yazi with both, colours as expected. It still needs a longer look in daily use. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
