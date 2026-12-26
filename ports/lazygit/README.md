# Wildstyle for lazygit

Borders, selection, options and commits.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

```bash
mkdir -p ~/.config/wildstyle
cp wildstyle-night-yard.yml ~/.config/wildstyle/lazygit.yml
```

Then keep your own config and add this one after it:

```bash
export LG_CONFIG_FILE="$HOME/.config/lazygit/config.yml,$HOME/.config/wildstyle/lazygit.yml"
```

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## How far it's tested

🟢 loaded: opened a repository in lazygit with Night Yard. It still needs a longer look in daily use. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
