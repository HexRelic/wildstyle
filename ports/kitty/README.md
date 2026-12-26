# Wildstyle for kitty

The 16 terminal colours, cursor, selection, marks, borders and tab bar colours.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 📝 [Good to know](#good-to-know)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

```bash
mkdir -p ~/.config/kitty
cp wildstyle-night-yard.conf ~/.config/kitty/
```

Then add this to `~/.config/kitty/kitty.conf`:

```conf
include wildstyle-night-yard.conf
```

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## Good to know

For the paste-up tab bar, add `tab_bar_style powerline` and `tab_powerline_style slanted` as well.

## How far it's tested

🟢 loaded: kitty's own config parser, no bad lines. It still needs a longer look in daily use. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
