<p align="center">
  <img src="docs/assets/banner.png" alt="Wildstyle: neon crew colours sprayed on a night wall" width="720">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT"></a>
  <a href="ports/README.md"><img src="https://img.shields.io/badge/ports-77-C6FF3D" alt="77 ports"></a>
  <a href="ports/obsidian/README.md"><img src="https://img.shields.io/badge/Obsidian-1.5%2B-A45CFF" alt="Obsidian 1.5 or later"></a>
</p>

<p align="center">
  <a href="https://hexrelic.github.io/wildstyle/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/assets/website-card-dark.svg">
      <img src="docs/assets/website-card-light.svg" alt="See it on the wall first: open hexrelic.github.io/wildstyle" width="720">
    </picture>
  </a>
</p>

# Wildstyle

A graffiti paste-up colour scheme: eight neon crew hues sprayed on a night wall, or slapped on chrome paper.
One palette, two schemes, and 77 ports: the whole Linux desktop, from the boot menu to Obsidian.

- 🖱️ [The whole desktop in one click](#the-whole-desktop-in-one-click)
- 🖼️ [What it looks like](#what-it-looks-like)
- 🎨 [The palette](#the-palette)
- 🧱 [Ports](#ports)
- 📦 [Install](#install)
- 🧭 [Design rules](#design-rules)
- 🛠️ [Tools](#tools)
- 🗂️ [Repository layout](#repository-layout)
- 🤝 [Contributing](#contributing)
- 🔐 [Security](#security)
- 🤖 [AI disclosure](#ai-disclosure)
- ⚖️ [License and legal](#license-and-legal)
- 🙏 [Credits](#credits)

## The whole desktop in one click

Don't want to copy files by hand? **[Download LinuxRicer](https://github.com/HexRelic/LinuxRicer)**, my app for theming Linux, and it puts Wildstyle on your desktop and your apps together:

1. Open LinuxRicer and pick **Wildstyle Graffiti** for the night, or **Wildstyle Chrome Wall** for the day.
2. Press **Apply**. It shows you every change first.
3. Changed your mind? **Undo** puts everything back.

To theme a single app instead, go to [Install](#install).

## What it looks like

<p align="center">
  <img src="docs/assets/desktop-night-yard.png" alt="Night Yard: a file manager with paint-dripping folders and a window of buttons, over a train yard at night with a finished graffiti piece" width="820">
</p>

<p align="center">
  <img src="docs/assets/apps.png" alt="Six apps: Obsidian with a page of Markdown, GNOME Files in the light Chrome Wall with the folder icons, a kitty terminal with tmux, bat and eza, GNOME Text Editor, Yazi and lazygit, all in Night Yard except Files" width="820">
</p>

The first picture is a mock-up drawn from the files in this repository: the [GTK theme](ports/gtk/) with its Xfwm4 title bars, the [icons](ports/icons/) and the [wallpaper](ports/wallpapers/). The second one shows the real apps, with demo files and nothing but these ports: Files wears Chrome Wall, the light scheme, and the others Night Yard.

## The palette

<p align="center">
  <img src="docs/assets/palette-night-yard.svg" alt="Night Yard: eight neon stickers (lime, sun, mint, cyan, coral, blue, magenta, purple) on a deep navy wall" width="820">
  <img src="docs/assets/palette-chrome-wall.svg" alt="Chrome Wall: the same eight stickers on blue-white paper, each with a darker type tone under it" width="820">
</p>

Wildstyle has two schemes:

- **Night Yard** (dark): a deep navy-teal wall, `#0B1026`, with the crew sprayed straight on it. All eight hues clear 4.5:1 on the wall, so here they're allowed to be type.
- **Chrome Wall** (light): cool blue-white paper, `#F7F9FF`. Saturated neon can't be read on paper, so every hue is split into three tones: a **fill** for stickers and buttons, a **rule** for lines, and a **deep** tone that is the only one ever set as text.

| Crew | Night Yard | Chrome Wall fill | Chrome Wall rule | Chrome Wall deep |
| --- | --- | --- | --- | --- |
| lime (captain) | `#C6FF3D` | `#B6F224` | `#7FB400` | `#446900` |
| sun | `#FFD84D` | `#FFC91F` | `#D19A00` | `#7E5A00` |
| mint | `#3BF0A5` | `#22DE96` | `#10AE73` | `#0A6E4A` |
| cyan | `#22E6F2` | `#16D2E0` | `#0FA3B8` | `#08657B` |
| coral | `#FF7A45` | `#FF6524` | `#E64A00` | `#B23A00` |
| blue | `#5B8CFF` | `#3F72FF` | `#3160E8` | `#2549C9` |
| magenta | `#FF3D9E` | `#FF2E93` | `#E00077` | `#B3005E` |
| purple | `#A45CFF` | `#8E42F5` | `#7A34E0` | `#6B2ECF` |

<p align="center">
  <img src="docs/assets/desktop-chrome-wall.png" alt="Chrome Wall: the desktop the morning after, with ink outlines on pale paper" width="820">
</p>

The same mock-up on Chrome Wall, the morning after.

Surfaces, text ramps, contrast figures and the draft terminal palette are in [docs/PALETTE.md](docs/PALETTE.md). The machine-readable source is [palette/palette.json](palette/palette.json).

## Ports

77 ports, each in Night Yard and Chrome Wall. Every folder has a README with the install steps.

| | |
| --- | --- |
| 🖥️ Desktop | [GTK 2](ports/gtk/), [GNOME Shell](ports/gnome-shell/), [Icons](ports/icons/), [Mouse pointers](ports/cursors/), [Wallpapers](ports/wallpapers/), [KDE Plasma](ports/kde/), [COSMIC](ports/cosmic/), [Hyprland](ports/hyprland/), [Hyprlock](ports/hyprlock/), [i3](ports/i3/), [Sway and SwayFX](ports/sway/), [Xfce panel and Whisker Menu](ports/xfce-panel/) |
| 🧷 Bars, launchers and notifications | [Waybar](ports/waybar/), [Polybar](ports/polybar/), [Rofi](ports/rofi/), [Wofi](ports/wofi/), [Fuzzel](ports/fuzzel/), [Ulauncher](ports/ulauncher/), [Dunst](ports/dunst/), [mako](ports/mako/), [Plank](ports/plank/), [Conky](ports/conky/) |
| ⌨️ Terminals | [Alacritty](ports/alacritty/), [foot](ports/foot/), [Ghostty](ports/ghostty/), [GNOME Terminal](ports/gnome-terminal/), [kitty](ports/kitty/), [Konsole](ports/konsole/), [Ptyxis](ports/ptyxis/), [Tilix](ports/tilix/), [WezTerm](ports/wezterm/), [Xfce Terminal](ports/xfce4-terminal/) |
| 🐚 Shells and prompts | [Bash](ports/bash/), [Bash-it](ports/bash-it/), [fish](ports/fish/), [Zsh](ports/zsh/), [Oh My Zsh](ports/oh-my-zsh/), [Starship](ports/starship/), [Oh My Posh](ports/oh-my-posh/) |
| 🧰 Terminal programs | [bat](ports/bat/), [btop](ports/btop/), [cava](ports/cava/), [eza and ls](ports/eza/), [Fastfetch](ports/fastfetch/), [fcmgr](ports/fcmgr/), [fzf](ports/fzf/), [herdr](ports/herdr/), [lazygit](ports/lazygit/), [Neofetch](ports/neofetch/), [tmux](ports/tmux/), [TUIOS](ports/tuios/), [Yazi](ports/yazi/), [Zellij](ports/zellij/), [Claude Code](ports/claude-code/), [OpenCode](ports/opencode/), [Hermes Agent](ports/hermes/) |
| ✍️ Editors and notes | **[Obsidian](ports/obsidian/)**, [Vim](ports/vim/), [Neovim](ports/neovim/), [VS Code and VSCodium](ports/vscode/), [Zed](ports/zed/), [micro](ports/micro/), [GtkSourceView](ports/gtksourceview/), [Joplin](ports/joplin/), [mdpad](ports/mdpad/) |
| 🌐 Browsers and apps | [Firefox](ports/firefox/), [Thunderbird and Betterbird](ports/thunderbird/), [Chromium](ports/chromium/), [Discord](ports/discord/), [Spotify](ports/spicetify/), [LibreOffice](ports/libreoffice/), [Qt apps](ports/qtct/) |
| 🔑 Login and boot | [SDDM](ports/sddm/), [LightDM](ports/lightdm/), [ReGreet](ports/regreet/), [GRUB](ports/grub/), [Plymouth](ports/plymouth/) |

The Obsidian port is the one everything else follows, and the only finished one so far. 25 more have been loaded by the app or its toolkit, 30 have had their files checked, and 21 still wait for a first try. [ports/README.md](ports/README.md) says which is which.

## Install

Clone the repository and open the folder of your app in [ports/](ports/): its README has the steps. Most ports are one file to copy and one line to add. To do the whole desktop at once, use [LinuxRicer](#the-whole-desktop-in-one-click).

**Obsidian.** Wildstyle is in [Obsidian's directory](https://community.obsidian.md/themes/wildstyle): open Settings, Appearance, Themes, **Manage**, search for **Wildstyle** and install it. Updates come the same way.

To install it by hand, copy two files into your vault. The theme folder must be called exactly `Wildstyle`, because Obsidian matches it against the name in `manifest.json`.

```bash
git clone https://github.com/HexRelic/wildstyle
```

```bash
mkdir -p "/path/to/vault/.obsidian/themes/Wildstyle"
```

```bash
cp wildstyle/ports/obsidian/theme.css wildstyle/ports/obsidian/manifest.json "/path/to/vault/.obsidian/themes/Wildstyle/"
```

Then pick it in Settings, Appearance, Themes.

Tuning knobs, opt-in classes and fonts are explained in the [Obsidian port's README](ports/obsidian/README.md).

**The palette in other tools.** The [palette](palette/) folder has the colours ready to use:

| File | For |
| --- | --- |
| `palette.json` | scripts and port generators; the single source of every colour |
| `wildstyle.css` | web pages, userstyles, Electron apps: `--wildstyle-*` custom properties for both schemes |
| `blends.json` | the blended colours the ports use on top of the palette (hovers, tints, outlines) |
| `wildstyle-night-yard.gpl`, `wildstyle-chrome-wall.gpl` | GIMP, Inkscape and Krita swatches |

## Design rules

Wildstyle is more than a list of hex codes. Every port follows the same few rules:

- **Paste-up.** Surfaces are stickers: cut with a 2px ink keyline and dropped with a hard, blur-free offset shadow. Nothing is soft, nothing glows on light paper, nothing moves.
- **A crew, with a captain.** Eight hues rotate by role and by depth. Lime leads (accent, H1, buttons), magenta is the hot second (caret, bullets, errors).
- **Fill, rule, deep.** On paper a saturated hue is never text. Type uses the deep tone and clears 4.5:1; rules are 1 to 6px lines and clear 2:1.
- **Nothing remote.** No web fonts, no images fetched from anywhere. What a port draws, it brings along.

The [style guide](docs/STYLE-GUIDE.md) explains each rule and how to carry it to an app that has no CSS.

## Tools

[tools/palette.py](tools/palette.py) needs only Python 3.9 or later:

```bash
python3 tools/palette.py contrast
```

```bash
python3 tools/palette.py check ports/obsidian/theme.css
```

```bash
python3 tools/palette.py ports
```

```bash
python3 tools/palette.py build
```

`contrast` prints every ratio and fails if a type colour drops below 4.5:1 or a rule below 2:1. `check` fails if the Obsidian theme's colours drift from `palette.json`. `ports` goes through every port: README and license, files that parse, no network address, no colour from outside the palette and its list of blends. `build` regenerates the CSS variables, the GIMP palettes and the swatch images above. All four run on every push.

## Repository layout

| Path | What's there |
| --- | --- |
| [palette/](palette/) | `palette.json` and the files generated from it |
| [ports/](ports/) | one folder per app, each with its own README and LICENSE |
| [tools/](tools/) | the palette tool |
| [docs/](docs/) | palette reference, style guide, porting guide, legal documents, images |
| [ARCHITECTURE.md](ARCHITECTURE.md) | how the palette, the tool and the ports fit together |

## Contributing

Bug reports, screenshots of something that looks wrong, and new ports are all welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md); for a new app, read [docs/PORTING.md](docs/PORTING.md) first.

## Security

Nearly every port is passive: CSS, colours and settings. A few contain code because the app needs it, such as the shell prompts, which ask git for the branch. No port may load anything from the network, because a stylesheet that fetches a URL can leak what's on your screen. [SECURITY.md](SECURITY.md) lists the ports with code and explains how to report a problem privately.

## AI disclosure

I designed Wildstyle myself. To get there faster, I worked with frontier large language models (LLMs) as assistants. How far each port has been tested is written in [ports/README.md](ports/README.md).

## License and legal

Wildstyle is released under the [MIT License](LICENSE). The name "Wildstyle" as the name of this colour scheme and the Wildstyle logo aren't covered by it: see [TRADEMARKS.md](TRADEMARKS.md).

- [Privacy policy](docs/legal/PRIVACY.md) ([italiano](docs/legal/PRIVACY.it.md)): the theme collects nothing.
- [Terms of use](docs/legal/TERMS.md) ([italiano](docs/legal/TERMS.it.md))
- [Legal notice](docs/legal/LEGAL-NOTICE.md) ([italiano](docs/legal/LEGAL-NOTICE.it.md)): who publishes Wildstyle and how to reach them.
- [NOTICE](NOTICE) and [third-party licenses](THIRD_PARTY_LICENSES.md)

## Credits

The name and the lettering spirit come from wildstyle, the interlocking, arrow-heavy graffiti style. The way this repository is organised, one palette with a port per app, follows the example of colour scheme projects like Catppuccin and Nord. Wildstyle isn't affiliated with either of them, or with any app it has a port for.

The desktop ports were drawn with [LinuxRicer](https://github.com/HexRelic/LinuxRicer), another project by the same author.

The fonts named in the ports (Anton, Sedgwick Ave Display, Poppins, Nunito, JetBrains Mono and others) are only referred to by name and are never shipped or downloaded; see [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).
