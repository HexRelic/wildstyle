# Wildstyle for Oh My Posh

Where you are is a lime tag, the git branch a magenta one. A command that fails gets *buffed*, painted over, with its exit code.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

```bash
mkdir -p ~/.config/wildstyle
cp wildstyle-night-yard.omp.json ~/.config/wildstyle/
```

Then, for Zsh (use `bash` or `fish` for the others):

```bash
eval "$(oh-my-posh init zsh --config ~/.config/wildstyle/wildstyle-night-yard.omp.json)"
```

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## How far it's tested

🟡 format checked: the files read as valid JSON, TOML, YAML, XML or INI. It hasn't been looked at in the app from this folder yet. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
