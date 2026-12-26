# Wildstyle for Zsh

Where you are is a lime tag, the git branch a magenta one. A command that fails gets *buffed*, painted over, with its exit code. Also colours for zsh-syntax-highlighting, zsh-autosuggestions and the completion menu.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 📝 [Good to know](#good-to-know)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

```bash
mkdir -p ~/.config/wildstyle
cp wildstyle-night-yard.zsh ~/.config/wildstyle/
```

Then add this to `~/.zshrc`:

```bash
source ~/.config/wildstyle/wildstyle-night-yard.zsh
```

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## Good to know

The prompt runs `git symbolic-ref` to show the branch.

## How far it's tested

🟢 loaded: loaded in Zsh, prompt drawn. It still needs a longer look in daily use. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
