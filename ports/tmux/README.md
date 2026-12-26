# Wildstyle for tmux

A sticker bar: the session is a lime tag, the current window a magenta one, and while tmux waits for a key it says *shake it*.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 📝 [Good to know](#good-to-know)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

```bash
mkdir -p ~/.config/tmux
cp wildstyle-night-yard.conf ~/.config/tmux/
```

Then add this as the last line of `~/.tmux.conf`:

```tmux
source-file ~/.config/tmux/wildstyle-night-yard.conf
```

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## Good to know

The slanted ends need a [Nerd Font](https://www.nerdfonts.com). The bar moves to the top; change `status-position` to put it back.

## How far it's tested

🟢 loaded: loaded in a fresh tmux server. It still needs a longer look in daily use. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
