# Wildstyle for Neovim

A Lua colour scheme with Treesitter, LSP and diagnostics, and themes for vim-airline and lightline.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

```bash
mkdir -p ~/.config/nvim
cp -r colors autoload ~/.config/nvim/
```

Then, in `init.lua`:

```lua
vim.o.termguicolors = true
vim.cmd.colorscheme('wildstyle_night_yard')
```

For Chrome Wall, the name is `wildstyle_chrome_wall`.

## How far it's tested

🟢 loaded: `:colorscheme` in Neovim, both schemes. It still needs a longer look in daily use. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
