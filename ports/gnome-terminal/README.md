# Wildstyle for GNOME Terminal

Colours for one of your profiles.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

Make a new profile in Preferences and copy its ID from the bottom of its first tab. Then load the colours into it, with your ID in place of `PROFILE_ID`:

```bash
dconf load /org/gnome/terminal/legacy/profiles:/:PROFILE_ID/ < wildstyle-night-yard.dconf
```

Only the colours of that profile change. Your font and the rest stay.

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## How far it's tested

🟡 format checked: the files read as valid JSON, TOML, YAML, XML or INI. It hasn't been looked at in the app from this folder yet. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
