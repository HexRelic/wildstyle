# Wildstyle for LibreOffice

A colour scheme for the window. The page stays white, as it will be printed.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 📝 [Good to know](#good-to-know)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

Close LibreOffice and make a copy of its settings, `~/.config/libreoffice/4/user/registrymodifications.xcu`. Open the file in a text editor and paste the contents of `wildstyle-night-yard.xcu` just before the last line, `</oor:items>`.

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## Good to know

Your documents don't change. To go back, put the copy back.

## How far it's tested

🟡 format checked: the files read as valid JSON, TOML, YAML, XML or INI. It hasn't been looked at in the app from this folder yet. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
