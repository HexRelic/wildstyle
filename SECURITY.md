# Security

How to report a security problem in Wildstyle, and why a colour scheme has a security policy at all.
A stylesheet runs inside apps that hold your notes and your browsing, and CSS that fetches a URL can leak what's on screen.

- 📮 [Reporting a vulnerability](#reporting-a-vulnerability)
- ✅ [Supported versions](#supported-versions)
- 🛡️ [Security model](#security-model)
- 🧾 [Ports that contain code](#ports-that-contain-code)
- ⚠️ [Known limits](#known-limits)
- 🎯 [What counts as a vulnerability](#what-counts-as-a-vulnerability)

## Reporting a vulnerability

Please don't open a public issue for a security problem. Use GitHub's private reporting: open the repository's **Security** tab and click **Report a vulnerability**. Only the maintainer can see what you send there. If you can't use GitHub, write to [roundish-old-comic@duck.com](mailto:roundish-old-comic@duck.com).

It helps if you include the port and its version, the app and its version, and what goes wrong.

You'll get a first answer within 30 days. Once a fix is released, the advisory is published with credit to you, unless you'd rather stay anonymous.

## Supported versions

Only the latest version of each port gets fixes.

## Security model

| Area | What Wildstyle does |
| --- | --- |
| Network | Nothing. No port may load a remote resource: no `@import` of a URL, no web fonts, no `url()` that leads to the network. `tools/palette.py ports` checks this on every push. The Obsidian port contains no `url()` at all. |
| Code | Most ports are passive files (CSS, colours, app settings). The ones that contain code are listed under [Ports that contain code](#ports-that-contain-code). The only program in the repository is `tools/palette.py`, which reads `palette/palette.json`, writes files inside the repository, and uses only the Python standard library. |
| Telemetry | None. |
| Fonts | Never shipped and never downloaded. They are named, and resolved by your system. |
| Pictures | Icons, pointers, frames and wallpapers are part of the ports. The icons are plain SVG without scripts. |
| Administrator rights | Only the [login and boot ports](ports/README.md#login-and-boot) need them, to copy files into system folders. No script in this repository asks for a password. |

## Ports that contain code

| Port | What runs, and when |
| --- | --- |
| Bash, Bash-it, Zsh, Oh My Zsh | the prompt, in your shell: it asks git for the branch of the current folder. Branch names are never run as code |
| fzf, eza | set one environment variable each |
| Vim, Neovim | colour scheme scripts that set highlight groups |
| tmux | settings only, no `run-shell` |
| Hyprlock | runs `date` once a minute |
| Conky | a card that shows system figures: name, kernel, processor, memory, disk, uptime |
| SDDM, Plymouth | the login screen and the boot splash are small programs in the languages of those two, and they show the field you type a password into. The SDDM theme hands it to SDDM when you log in. The Plymouth script only learns how many characters you typed |

Read these before you install them, as you would with anyone's.

## Known limits

- An Obsidian theme is CSS with full access to how Obsidian draws your vault. Wildstyle doesn't read or send anything, but you should only install themes, from anyone, whose CSS you or someone you trust has read.
- Config files are read by the apps with their own parsers. Wildstyle can't protect you from a bug in them.

## What counts as a vulnerability

Yes, please report:

- anything in a port that makes the app contact the network, or that could reveal content through a request (for example an attribute selector combined with a URL),
- a port file that makes an app run a command or load code it otherwise wouldn't,
- `tools/palette.py` writing outside the repository or misbehaving on a crafted `palette.json`.

Probably not a Wildstyle problem:

- bugs in the apps themselves (report those to the app),
- something that looks wrong: that's a normal bug, please open an issue.
