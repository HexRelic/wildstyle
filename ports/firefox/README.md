# Wildstyle for Firefox, LibreWolf, Zen, Floorp, Waterfox

Tabs, address bar and menus, and the new-tab page.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 📝 [Good to know](#good-to-know)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

Open `about:support` and click Open Folder next to Profile Folder. Close the browser. Then, with that folder in place of `PROFILE`:

```bash
cp -r wildstyle-night-yard/chrome PROFILE/
cat wildstyle-night-yard/user.js >> PROFILE/user.js
```

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## Good to know

`user.js` has two switches: one lets the browser load `userChrome.css`, the other tells websites whether you prefer dark or light. If you have a `chrome` folder already, merge the files.

## How far it's tested

⚪ not checked yet: its files were converted, but not read by a program yet. It hasn't been looked at in the app from this folder yet. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
