# Wildstyle for GRUB

The boot menu in front of the train yard.
Both schemes: Night Yard (dark) and Chrome Wall (light).

- 📦 [Install](#install)
- 📝 [Good to know](#good-to-know)
- 🧪 [How far it's tested](#how-far-its-tested)
- ⚖️ [License](#license)

## Install

Run the commands in this folder.

This writes outside your home folder, so it needs administrator rights. 

```bash
sudo mkdir -p /boot/grub/themes
sudo cp -r wildstyle-night-yard /boot/grub/themes/
```

Then set this line in `/etc/default/grub`:

```bash
GRUB_THEME="/boot/grub/themes/wildstyle-night-yard/theme.txt"
```

And rebuild the menu:

```bash
sudo update-grub
```

This installs Night Yard. For Chrome Wall, use the files with `chrome-wall` (or `Chrome-Wall`) in the name.

## Good to know

On Fedora and Arch the folder is `/boot/grub2` or `/boot/grub`, and the command is `grub-mkconfig -o` with the path of your `grub.cfg`.

## How far it's tested

⚪ not checked yet: its files were converted, but not read by a program yet. It hasn't been looked at in the app from this folder yet. If something looks wrong, please [open an issue](https://github.com/HexRelic/wildstyle/issues) with the version of the app and a screenshot.

## License

[MIT](LICENSE), copyright (c) 2026 HexRelic. The name and the logo aren't covered by it, see [TRADEMARKS.md](../../TRADEMARKS.md). [Privacy policy, terms of use and legal notice](../../docs/legal/), in English and Italian.
