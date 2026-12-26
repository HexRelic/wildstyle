# Wildstyle for Waybar

Three stickers on the wall, each with a hard shadow.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 📝 [Good to know](#good-to-know)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

```bash
mkdir -p ~/.config/waybar
cp -n ~/.config/waybar/style.css ~/.config/waybar/style.css.before-wildstyle
cp wildstyle-night-yard.css ~/.config/waybar/style.css
```

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## Good to know

It styles the modules you have; the layout in `config` stays yours.

## How far it's tested

🟢 loaded: GTK 3 reads both sheets without a warning. It still needs a longer look in daily use. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
