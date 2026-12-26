# Third-party licenses

What Wildstyle uses from other people, and under which terms.
Short answer: nothing by others is bundled. The rest of this page credits the fonts the ports ask for.

- 📦 [Bundled components](#bundled-components)
- 🔤 [Fonts named by the ports](#fonts-named-by-the-ports)
- 🛠️ [Tools used to work on the repository](#tools-used-to-work-on-the-repository)

## Bundled components

None. The palette, the ports, the drawings and the tools are HexRelic's own work, under the [MIT License](LICENSE).

The desktop ports were made with [LinuxRicer](https://github.com/HexRelic/LinuxRicer), also by HexRelic. The program itself is under the GPL; the files published here are under MIT.

The ports ship no fonts and no app logos. Icon signs in prompts, bars and Fastfetch are characters, drawn by a [Nerd Font](https://www.nerdfonts.com) if you have one.

## Fonts named by the ports

The ports name these typefaces in their font stacks. If one is installed on your system, the app uses it; if not, it falls back to the next one. Wildstyle never downloads or redistributes them, so their licenses only matter if you install them yourself.

| Typeface | Designers | License |
| --- | --- | --- |
| Anton | Vernon Adams | SIL Open Font License 1.1 |
| Sedgwick Ave Display | Pedro Vergani, Kevin Burke | SIL Open Font License 1.1 |
| Bebas Neue | Ryoichi Tsunekawa | SIL Open Font License 1.1 |
| Oswald | Vernon Adams, Kalapi Gajjar, Cyreal | SIL Open Font License 1.1 |
| Archivo Black | Omnibus-Type | SIL Open Font License 1.1 |
| Poppins | Indian Type Foundry, Jonny Pinhorn, Ninad Kale | SIL Open Font License 1.1 |
| Nunito | Vernon Adams, Cyreal, Jacques Le Bailly | SIL Open Font License 1.1 |
| Nunito Sans | Vernon Adams, Jacques Le Bailly, Manvel Shmavonyan, Alexei Vanyashin | SIL Open Font License 1.1 |
| Inter | Rasmus Andersson | SIL Open Font License 1.1 |
| Permanent Marker | Font Diner | Apache License 2.0 |
| Caveat Brush | Impallari Type | SIL Open Font License 1.1 |
| JetBrains Mono | JetBrains, Philipp Nurullin, Konstantin Bulenkov | SIL Open Font License 1.1 |
| Fira Code | The Mozilla Foundation, Telefonica S.A., Nikita Prokopov | SIL Open Font License 1.1 |
| Cascadia Code | Aaron Bell, Mohamad Dakak, Viktoriya Grabowska, Liron Lavi Turkenich | SIL Open Font License 1.1 |
| IBM Plex Mono | Mike Abbink, Bold Monday | SIL Open Font License 1.1 |

Designers and licenses as listed in the [Google Fonts repository](https://github.com/google/fonts), where each family's folder also has the full license text.

The stacks also name fonts that come with operating systems (Arial Black, Impact, Segoe UI, Avenir Next, Futura, SF Mono, Menlo, Consolas and others). Those belong to their owners and are used only if your system already has them.

## Tools used to work on the repository

The check workflow runs on GitHub Actions and uses `actions/checkout` and `actions/setup-python` (MIT License, copyright GitHub, Inc. and contributors). They aren't part of any port.
