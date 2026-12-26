# Wildstyle for Vim

A colour scheme, with matching themes for vim-airline and lightline.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 📝 [Good to know](#good-to-know)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

```bash
mkdir -p ~/.vim
cp -r colors autoload ~/.vim/
```

Then, in `~/.vimrc`:

```vim
set termguicolors
colorscheme wildstyle_night_yard
let g:airline_theme = 'wildstyle_night_yard'
let g:lightline = {'colorscheme': 'wildstyle_night_yard'}
```

For Chrome Wall, the name is `wildstyle_chrome_wall`.

## Good to know

The names have underscores because airline and lightline build function names from them.

## How far it's tested

🟢 loaded: `:colorscheme` in Vim, both schemes. It still needs a longer look in daily use. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
