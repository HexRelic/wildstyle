# Writing a Wildstyle port

How to bring Wildstyle to a new app, and what a port needs before it's merged.
For contributors, and for anyone who wants to bring an existing port to "finished".

- 🧭 [Before you start](#before-you-start)
- 📁 [What a port contains](#what-a-port-contains)
- 🎨 [Taking colours from the palette](#taking-colours-from-the-palette)
- ✅ [Definition of done](#definition-of-done)
- 🧪 [Checking your port](#checking-your-port)
- 🐧 [How LinuxRicer picks it up](#how-linuxricer-picks-it-up)

## Before you start

- Look at [ports/README.md](../ports/README.md): the app may already have a port that only needs testing.
- Open an issue saying which app and which version you're targeting, so two people don't do the same port.
- Read the [style guide](STYLE-GUIDE.md). It has the mappings (headings, syntax, states) that make ports look like one family.

## What a port contains

One folder per app, named after the app in lower case: `ports/kitty/`, `ports/neovim/`, `ports/gtk/`.

| File | Required | Notes |
| --- | --- | --- |
| the theme files | yes | in whatever format the app reads, named so that both schemes are obvious (`wildstyle-night-yard.conf`, `wildstyle-chrome-wall.conf`) |
| `README.md` | yes | install steps, supported app versions, screenshots, known gaps |
| `LICENSE` | yes | a copy of the root MIT license, so the folder can be copied on its own |
| a generator | optional | if the theme files are generated from `palette.json`, put the script next to them and commit its output too |

Both schemes, Night Yard and Chrome Wall, are expected. A port that only has one can still be merged if its README says so.

## Taking colours from the palette

- Read every colour from [palette/palette.json](../palette/palette.json). Don't eyeball hex values from screenshots or from another port.
- Use names, not positions: the crew hue `magenta` with its `deep` tone, not "the seventh colour".
- On Chrome Wall, letters use `deep` tones, lines use `rule` tones, surfaces use `fill` tones. Light text never sits on a fill.
- Derived colours (a hover, a translucent selection) are fine. Write down how you derived them in the port's README.
- Need a colour that doesn't exist? Propose it in an issue. New base colours go into the JSON first, with their contrast figures.

## Definition of done

[ports/README.md](../ports/README.md) marks each port as loaded, format checked or not checked yet. It becomes ✅ finished when:

1. it covers the app's main surfaces and every state the app has (focused and unfocused, selected, disabled, error),
2. every colour used as text clears 4.5:1 against the surface it sits on, checked in both schemes,
3. it loads nothing from the network,
4. it has been tried in the real app, in both schemes, and the README says which version,
5. its README shows at least one screenshot per scheme, with no personal details visible.

## Checking your port

Run the palette tool from the repository root:

```bash
python3 tools/palette.py contrast
```

Then let it go through every port, yours included:

```bash
python3 tools/palette.py ports
```

It names each colour that is neither in the palette nor in [palette/blends.json](../palette/blends.json). First ask whether the palette has a colour for that job. If you really need the blend, `python3 tools/palette.py ports --accept` adds it to the list, and the pull request shows it.

If your port is a CSS theme that uses the `--gf-*` names, check that it matches the JSON:

```bash
python3 tools/palette.py check ports/<app>/theme.css
```

For other formats, a small test that parses your file and compares it with `palette.json` is very welcome; add it to the workflow in `.github/workflows/check.yml`.

## How LinuxRicer picks it up

[LinuxRicer](https://github.com/HexRelic/LinuxRicer) bundles official ports of Catppuccin and Nord, each recorded with its upstream repository, commit and license, and uses them instead of its own generated config when its "Use the official theme when there is one" option is on. Finished Wildstyle ports will be bundled the same way, at a fixed commit of this repository. That's why a port should be a self-contained folder with its own LICENSE: it gets copied as it is.
