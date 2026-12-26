# Wildstyle for Alacritty

The 16 terminal colours, cursor, selection, search and hints.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

```bash
mkdir -p ~/.config/alacritty
cp wildstyle-night-yard.toml ~/.config/alacritty/
```

Then add this to `~/.config/alacritty/alacritty.toml`:

```toml
[general]
import = ["~/.config/alacritty/wildstyle-night-yard.toml"]
```

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## How far it's tested

🟢 loaded: `alacritty migrate --dry-run` reads both files. It still needs a longer look in daily use. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
