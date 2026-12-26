# Wildstyle for Xfce panel and Whisker Menu

Buttons, task list and menu.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

Add the contents of `wildstyle-night-yard.css` to `~/.config/gtk-3.0/gtk.css`, then set the panel's colour and restart it:

```bash
xfconf-query -c xfce4-panel -p /panels/panel-1/background-style -n -t uint -s 1
xfconf-query -c xfce4-panel -p /panels/panel-1/background-rgba -n -t double -s 0.0588 -t double -s 0.0824 -t double -s 0.2 -t double -s 1
xfce4-panel -r
```

For Chrome Wall the four numbers are `0.9137`, `0.9294`, `0.9843` and `1`.

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## How far it's tested

🟢 loaded: GTK 3 reads both sheets without a warning. It still needs a longer look in daily use. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
