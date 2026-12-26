# Wildstyle for fzf

Matches, pointer, border and prompt.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 📝 [Good to know](#good-to-know)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

```bash
mkdir -p ~/.config/wildstyle
cp wildstyle-night-yard.sh wildstyle-night-yard.fish ~/.config/wildstyle/
```

Then, in `~/.bashrc` or `~/.zshrc` (fish has its own file):

```bash
source ~/.config/wildstyle/wildstyle-night-yard.sh
```

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## Good to know

It sets `FZF_DEFAULT_OPTS`. If you have options of your own there, merge the two.

## How far it's tested

🟢 loaded: fzf accepts both. It still needs a longer look in daily use. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
