# Wildstyle for SDDM

The train yard with a login card.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 📝 [Good to know](#good-to-know)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

This writes outside your home folder, so it needs administrator rights. 

```bash
sudo cp -r wildstyle-night-yard /usr/share/sddm/themes/
```

Look at it first. This opens a window and changes nothing:

```bash
sddm-greeter --test-mode --theme /usr/share/sddm/themes/wildstyle-night-yard
```

If you like it, put this in `/etc/sddm.conf.d/wildstyle.conf`:

```ini
[Theme]
Current=wildstyle-night-yard
```

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## Good to know

With a broken theme SDDM shows its own. Colours, clock and corner radius are in `theme.conf`.

## How far it's tested

⚪ not checked yet: its files were converted, but not read by a program yet. It hasn't been looked at in the app from this folder yet. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
