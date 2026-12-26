# Contributing to Wildstyle

Thanks for wanting to help. This page covers how to report problems, change colours, add a port, and what makes a change easy to accept.
Screenshots of something that looks wrong are as useful as code.

- 🐛 [Reporting a problem](#reporting-a-problem)
- 🎨 [Changing a colour](#changing-a-colour)
- 🧱 [Adding or improving a port](#adding-or-improving-a-port)
- 🧪 [Checks](#checks)
- 📬 [Sending a change](#sending-a-change)
- ⚖️ [Keeping the legal documents true](#keeping-the-legal-documents-true)
- 📜 [Licensing of contributions](#licensing-of-contributions)

## Reporting a problem

Open an issue with the port, the app and its version, the scheme (Night Yard or Chrome Wall), and a screenshot. Check the screenshot for personal details (note titles, file names, your user name) before you post it. Security problems go through private reporting instead, see [SECURITY.md](SECURITY.md).

For the Obsidian port, look at [Known soft spots](ports/obsidian/README.md#known-soft-spots) first: an unthemed surface is usually a renamed selector, and the issue is most useful if it includes the element's class names from the developer tools (Ctrl+Shift+I).

## Changing a colour

1. Edit [palette/palette.json](palette/palette.json), never a generated file.
2. Run `python3 tools/palette.py build` to regenerate the CSS variables, GIMP palettes and swatch images.
3. Run `python3 tools/palette.py contrast`. Text colours must clear 4.5:1 and rules 2:1 on both reading surfaces.
4. Update every port that uses the colour. For Obsidian, change the matching `--gf-*` line in `ports/obsidian/theme.css` and run the `check` command.
5. Update the figures in [docs/PALETTE.md](docs/PALETTE.md) (the tables come from `contrast --markdown`).

Colour changes are design changes, so please open an issue first with before and after screenshots.

## Adding or improving a port

Read [docs/PORTING.md](docs/PORTING.md) and the [style guide](docs/STYLE-GUIDE.md). Open an issue naming the app, so nobody else starts the same one.

## Checks

The workflow in `.github/workflows/check.yml` runs these on every push and pull request. You only need Python 3.9 or later:

```bash
python3 tools/palette.py build --check
```

```bash
python3 tools/palette.py contrast
```

```bash
python3 tools/palette.py check ports/obsidian/theme.css
```

```bash
python3 tools/palette.py ports
```

The last one goes through every port. It fails if a README or a license is missing, a file doesn't parse, a port names an address on the network, or a colour is neither in the palette nor in `palette/blends.json`.

## Sending a change

1. Keep a pull request to one topic: one port, or one palette change.
2. Make sure the checks pass.
3. Include screenshots in both schemes for anything visual.
4. Don't use em dashes or en dashes in docs or comments; the project's writing uses commas, colons and parentheses.

## Keeping the legal documents true

The privacy policy, terms of use and legal notice in [docs/legal/](docs/legal/) exist in English and Italian. Both languages change together, in the same pull request. A change that alters what Wildstyle does with data (for example a port that would contact the network, which the rules forbid anyway) must update the privacy policy in the same pull request.

## Licensing of contributions

Wildstyle is published under the [MIT License](LICENSE). By sending a contribution you confirm that you wrote it (or have the right to submit it), and you agree that it is distributed under that license and that the maintainer may also license it under other terms. You keep the copyright of your contribution, and you'll be credited in the release notes.
