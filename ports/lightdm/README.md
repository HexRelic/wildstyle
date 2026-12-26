# Wildstyle for LightDM

A theme for the GTK and Slick greeters.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 📝 [Good to know](#good-to-know)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

This writes outside your home folder, so it needs administrator rights. 

```bash
sudo cp -r Wildstyle-* /usr/share/themes/
```

Then, in `/etc/lightdm/lightdm-gtk-greeter.conf`, under `[greeter]`:

```ini
theme-name=Wildstyle-Night-Yard-Login
```

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## Good to know

For the background, copy one of the [wallpapers](../wallpapers/) to `/usr/share/backgrounds/` and name it in `background=`.

## How far it's tested

🟢 loaded: GTK 3 reads both sheets without a warning. It still needs a longer look in daily use. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
