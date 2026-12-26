# Wildstyle for Hyprlock

A lock screen like a name tag: "HELLO, IT IS", and then the time.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 📝 [Good to know](#good-to-know)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

```bash
cp wildstyle-night-yard.conf ~/.config/hypr/
```

Then, in `~/.config/hypr/hyprlock.conf`:

```ini
source = ~/.config/hypr/wildstyle-night-yard.conf
```

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## Good to know

The date comes from the `date` command, once a minute.

## How far it's tested

⚪ not checked yet: its files were converted, but not read by a program yet. It hasn't been looked at in the app from this folder yet. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
