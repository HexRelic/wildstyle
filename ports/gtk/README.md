# Wildstyle for GTK 2, 3 and 4, libadwaita and Xfwm4

Buttons, menus, lists and fields as stickers with an ink line and a hard shadow. The Xfwm4 part draws the title bars.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 📝 [Good to know](#good-to-know)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

```bash
mkdir -p ~/.local/share/themes
cp -r Wildstyle-* ~/.local/share/themes/
```

On Xfce:

```bash
xfconf-query -c xsettings -p /Net/ThemeName -s Wildstyle-Night-Yard
xfconf-query -c xfwm4 -p /general/theme -s Wildstyle-Night-Yard
```

On GNOME, Cinnamon and others with GSettings:

```bash
gsettings set org.gnome.desktop.interface gtk-theme Wildstyle-Night-Yard
```

**GNOME's own newer apps** use libadwaita, which ignores themes. They read one file instead. Keep yours if you have one:

```bash
mkdir -p ~/.config/gtk-4.0
cp -n ~/.config/gtk-4.0/gtk.css ~/.config/gtk-4.0/gtk.css.before-wildstyle
cp libadwaita/wildstyle-night-yard.css ~/.config/gtk-4.0/gtk.css
```

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## Good to know

Apps read the theme when they start, so restart the ones that are open.

## How far it's tested

🟢 loaded: GTK 3 and GTK 4 read every sheet without a warning; windows drawn with GTK 3; GNOME Files and Text Editor opened with Night Yard. It still needs a longer look in daily use. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
