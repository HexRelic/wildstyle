# Wildstyle for Icons

Every folder is a throw-up of its own that fades from one can into another. Folders, places, file types and the small symbols of side bars.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 📝 [Good to know](#good-to-know)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

```bash
mkdir -p ~/.local/share/icons
cp -r Wildstyle-* ~/.local/share/icons/
gsettings set org.gnome.desktop.interface icon-theme Wildstyle-Night-Yard
```

On Xfce, pick it in Appearance, Icons.

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## Good to know

App icons aren't part of it: those logos belong to the apps. [LinuxRicer](https://github.com/HexRelic/LinuxRicer) can redraw the ones on your computer as stickers. What the set doesn't have comes from Adwaita.

## How far it's tested

🟢 loaded: GTK 3 finds and draws them; GNOME Files shows them with Night Yard. It still needs a longer look in daily use. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
