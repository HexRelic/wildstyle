# Wildstyle ports

Every app Wildstyle covers, and how far each port has been tested: 77 ports, all of them in both schemes.
If you want to write one, read [docs/PORTING.md](../docs/PORTING.md) first.

- 📏 [What the marks mean](#what-the-marks-mean)
- 🖥️ [Desktop](#desktop)
- 🧷 [Bars, launchers and notifications](#bars-launchers-and-notifications)
- ⌨️ [Terminals](#terminals)
- 🐚 [Shells and prompts](#shells-and-prompts)
- 🧰 [Terminal programs](#terminal-programs)
- ✍️ [Editors and notes](#editors-and-notes)
- 🌐 [Browsers and apps](#browsers-and-apps)
- 🔑 [Login and boot](#login-and-boot)
- 🐧 [What only LinuxRicer does](#what-only-linuxricer-does)

## What the marks mean

| Mark | Meaning | Ports |
| --- | --- | --- |
| ✅ finished | meets the whole [definition of done](../docs/PORTING.md#definition-of-done) | 1 |
| 🟢 loaded | the app itself, or the toolkit that draws it, has read the files without a complaint | 25 |
| 🟡 format checked | the files are correct for their format, but this folder hasn't been tried in the app yet | 30 |
| ⚪ not checked yet | converted from settings LinuxRicer generates, and read by no program yet from this folder | 21 |

## Desktop

| Port | Mark | Checked how |
| --- | --- | --- |
| [GTK 2, 3 and 4, libadwaita and Xfwm4](gtk/) | 🟢 loaded | GTK 3 and GTK 4 read every sheet without a warning; windows drawn with GTK 3; GNOME Files and Text Editor opened with Night Yard |
| [GNOME Shell](gnome-shell/) | 🟢 loaded | the shell's own toolkit reads both sheets |
| [Icons](icons/) | 🟢 loaded | GTK 3 finds and draws them; GNOME Files shows them with Night Yard |
| [Mouse pointers](cursors/) | 🟢 loaded | libXcursor reads all of them in the three sizes |
| [Wallpapers](wallpapers/) | 🟢 loaded | looked at in both schemes |
| [KDE Plasma](kde/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [COSMIC](cosmic/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [Hyprland](hyprland/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [Hyprlock](hyprlock/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [i3](i3/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [Sway and SwayFX](sway/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [Xfce panel and Whisker Menu](xfce-panel/) | 🟢 loaded | GTK 3 reads both sheets without a warning |

## Bars, launchers and notifications

| Port | Mark | Checked how |
| --- | --- | --- |
| [Waybar](waybar/) | 🟢 loaded | GTK 3 reads both sheets without a warning |
| [Polybar](polybar/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [Rofi](rofi/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [Wofi](wofi/) | 🟢 loaded | GTK 3 reads both sheets without a warning |
| [Fuzzel](fuzzel/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [Ulauncher](ulauncher/) | 🟢 loaded | GTK 3 reads both sheets without a warning |
| [Dunst](dunst/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [mako](mako/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [Plank](plank/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [Conky](conky/) | 🟡 format checked | Lua's syntax check |

## Terminals

| Port | Mark | Checked how |
| --- | --- | --- |
| [Alacritty](alacritty/) | 🟢 loaded | `alacritty migrate --dry-run` reads both files |
| [foot](foot/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [Ghostty](ghostty/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [GNOME Terminal](gnome-terminal/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [kitty](kitty/) | 🟢 loaded | kitty's own config parser, no bad lines |
| [Konsole](konsole/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [Ptyxis](ptyxis/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [Tilix](tilix/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [WezTerm](wezterm/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [Xfce Terminal](xfce4-terminal/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |

## Shells and prompts

| Port | Mark | Checked how |
| --- | --- | --- |
| [Bash](bash/) | 🟢 loaded | loaded in Bash, prompt drawn |
| [Bash-it](bash-it/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [fish](fish/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [Zsh](zsh/) | 🟢 loaded | loaded in Zsh, prompt drawn |
| [Oh My Zsh](oh-my-zsh/) | 🟡 format checked | Zsh's syntax check |
| [Starship](starship/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [Oh My Posh](oh-my-posh/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |

## Terminal programs

| Port | Mark | Checked how |
| --- | --- | --- |
| [bat](bat/) | 🟢 loaded | bat builds its cache with both and lists them |
| [btop](btop/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [cava](cava/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [eza and ls](eza/) | 🟢 loaded | listed files with both themes |
| [Fastfetch](fastfetch/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [fcmgr](fcmgr/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [fzf](fzf/) | 🟢 loaded | fzf accepts both |
| [herdr](herdr/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [lazygit](lazygit/) | 🟢 loaded | opened a repository in lazygit with Night Yard |
| [Neofetch](neofetch/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [tmux](tmux/) | 🟢 loaded | loaded in a fresh tmux server |
| [TUIOS](tuios/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [Yazi](yazi/) | 🟢 loaded | opened in Yazi with both, colours as expected |
| [Zellij](zellij/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [Claude Code](claude-code/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [OpenCode](opencode/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [Hermes Agent](hermes/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |

## Editors and notes

| Port | Mark | Checked how |
| --- | --- | --- |
| [Obsidian](obsidian/) | ✅ finished, 1.0.1 | see its [README](obsidian/README.md) |
| [Vim](vim/) | 🟢 loaded | `:colorscheme` in Vim, both schemes |
| [Neovim](neovim/) | 🟢 loaded | `:colorscheme` in Neovim, both schemes |
| [VS Code and VSCodium](vscode/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [Zed](zed/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [micro](micro/) | 🟢 loaded | opened a file in micro with both |
| [GtkSourceView: Mousepad, gedit, Text Editor](gtksourceview/) | 🟢 loaded | GtkSourceView 4 finds and lists both; a file opened in GNOME Text Editor with Night Yard |
| [Joplin](joplin/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [mdpad](mdpad/) | ⚪ not checked yet | its files were converted, but not read by a program yet |

## Browsers and apps

| Port | Mark | Checked how |
| --- | --- | --- |
| [Firefox, LibreWolf, Zen, Floorp, Waterfox](firefox/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [Thunderbird and Betterbird](thunderbird/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [Chromium, Chrome, Brave, Vivaldi, Edge](chromium/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [Discord, through Vesktop or Vencord](discord/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [Spotify, through Spicetify](spicetify/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [LibreOffice](libreoffice/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |
| [Qt apps, through qt5ct and qt6ct](qtct/) | 🟡 format checked | the files read as valid JSON, TOML, YAML, XML or INI |

## Login and boot

| Port | Mark | Checked how |
| --- | --- | --- |
| [SDDM](sddm/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [LightDM](lightdm/) | 🟢 loaded | GTK 3 reads both sheets without a warning |
| [ReGreet](regreet/) | 🟢 loaded | GTK 4 reads both sheets without a warning |
| [GRUB](grub/) | ⚪ not checked yet | its files were converted, but not read by a program yet |
| [Plymouth](plymouth/) | ⚪ not checked yet | its files were converted, but not read by a program yet |

## What only LinuxRicer does

These ports were drawn and generated with [LinuxRicer](https://github.com/HexRelic/LinuxRicer), by the same author, and then made to stand on their own. A few things need a program and can't be a folder of files, so they stay there:

- app icons: every logo on your computer redrawn as a sticker,
- the GDM login screen, Dash to Dock and Open Bar, which are settings of GNOME extensions,
- Claude Desktop, whose colours need a mod,
- switching between Night Yard and Chrome Wall at sunset, with undo.
