# Wildstyle for Spotify, through Spicetify

Colours for the whole window.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

```bash
cp -r Wildstyle "$(spicetify path userdata)/Themes/"
spicetify config current_theme Wildstyle color_scheme night-yard
spicetify apply
```

The other scheme is called `chrome-wall`.

## How far it's tested

🟡 format checked: the files read as valid JSON, TOML, YAML, XML or INI. It hasn't been looked at in the app from this folder yet. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
