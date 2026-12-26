# How Wildstyle is put together

How one JSON file becomes a theme in many apps, and why some of the code looks the way it does.
Read this before changing a colour, writing a port, or wondering why the Obsidian CSS is so careful about Live Preview.

- 📐 [Design rules](#design-rules)
- 🗺️ [The big picture](#the-big-picture)
- 🗂️ [Layout](#layout)
- 🎨 [The palette and its three roles](#the-palette-and-its-three-roles)
- 🛠️ [The palette tool](#the-palette-tool)
- 🧱 [The Obsidian port](#the-obsidian-port)
- 🖥️ [The other ports](#the-other-ports)
- 🐧 [Wildstyle and LinuxRicer](#wildstyle-and-linuxricer)
- 🧯 [Problems we hit and how they were solved](#problems-we-hit-and-how-they-were-solved)

## Design rules

1. **One source of colour.** Every hex value lives in `palette/palette.json`. A port may derive tints from it (an alpha, a mix), but a new base colour goes into the JSON first.
2. **Type is measured.** Anything set as text clears 4.5:1 against the surfaces it sits on. The tool checks it; a change that fails doesn't go in.
3. **Fill, rule, deep.** A saturated hue on light paper is a fill or a line, never text.
4. **No network.** Ports load nothing remote: no `@import` of a URL, no web fonts, no `url()` pointing outside the port.
5. **No motion, no blur.** The look is a hard paste-up; shadows are offsets, not blurs.
6. **Degrade quietly.** When a font, a selector or an app feature is missing, the port falls back to the app's default for that one element instead of breaking the layout.

## The big picture

```mermaid
flowchart LR
  J["palette/palette.json<br/>two schemes, eight crew hues,<br/>fill, rule and deep tones"]
  T["tools/palette.py"]
  G["Generated files<br/>wildstyle.css, *.gpl,<br/>swatch SVGs"]
  C["Checks<br/>contrast floors, ports complete,<br/>in sync and off the network"]
  O["ports/obsidian<br/>hand-written theme.css"]
  P["ports/*, 76 more<br/>desktop, terminals, editors,<br/>browsers, login, boot"]
  B["palette/blends.json<br/>hovers, tints, outlines"]
  L["LinuxRicer<br/>the same palette, and the<br/>drawing of the desktop ports"]

  J --> T
  T -->|"build"| G
  T -->|"contrast, check, ports"| C
  C -.->|"verifies"| O
  J -.->|"colours copied by hand,<br/>checked by the tool"| O
  C -.->|"verifies"| P
  B -.->|"allowed on top<br/>of the palette"| P
  J -->|"same values"| L
  L -->|"exported once, renamed,<br/>colours set to the palette"| P
```

The JSON is the contract. The Obsidian port is written by hand, because a good Obsidian theme is mostly structure (which selector gets which role), but its colours are checked against the JSON on every push, so the two can't drift apart.

## Layout

| Path | Purpose |
| --- | --- |
| `palette/palette.json` | the colours: surfaces, ink, text ramp, crew with three tones, roles, draft terminal colours |
| `palette/wildstyle.css`, `palette/*.gpl` | generated; never edit by hand |
| `palette/blends.json` | the colours ports use on top of the palette; written by `ports --accept` |
| `tools/palette.py` | contrast report, port checks, generator |
| `ports/<app>/` | one port per app, each with its own README and a copy of LICENSE |
| `docs/PALETTE.md` | every colour with its contrast figures |
| `docs/STYLE-GUIDE.md` | the visual language, for port authors |
| `docs/PORTING.md` | how to add a port |
| `docs/assets/` | logo, banner, swatch images |
| `docs/legal/` | privacy policy, terms of use, legal notice, in English and Italian |
| `.github/` | the check workflow, issue and pull request templates |

## The palette and its three roles

Each crew hue has a `fill`, a `rule` and a `deep` tone:

| Tone | Used for | Floor |
| --- | --- | --- |
| fill | stickers, buttons, tags, callout title bars, heading drop shadows | none: a fill always carries ink-coloured text on top of it |
| rule | lines from 1 to 6px: link underlines, the caret, blockquote stripes, indentation guides | 2:1 |
| deep | text: headings, bullets, links, code tokens, italics | 4.5:1 |

On Night Yard the wall is dark enough that all eight saturated hues clear 4.5:1, so the three tones are the same colour. The split still exists in the JSON so that a port can always ask for "the deep tone of cyan" and get the right answer in both schemes.

The light ramp was built upward from the paper's own blue-white, not by darkening a white. Hovers, shadows, scrollbar thumbs and the backdrop spray are tinted from the same family, so nothing on Chrome Wall reads as dirt.

## The palette tool

`tools/palette.py` is one file with no dependencies and no network access.

- **contrast** computes WCAG 2 relative luminance for each colour against the two reading surfaces of its scheme (`void`, the editor sheet, and `night`, the sidebars) and fails on any type colour under 4.5:1 or rule under 2:1. Fills aren't gated. The terminal colours are printed but not gated while they're a draft.
- **check** strips comments from a CSS file, collects every `--gf-*: #RRGGBB` declaration from the top-level `.theme-dark` and `.theme-light` blocks (later blocks override earlier ones, as in the browser), and compares them with the JSON.
- **ports** goes through every folder in `ports/`. It wants a README and a LICENSE, parses the formats Python can read, refuses any address on the network and any link that leaves the repository, and compares every `#RRGGBB` with the palette of its scheme plus `palette/blends.json`. A new blend is a deliberate step: `ports --accept` writes it into that list, where a reviewer sees it. Pictures, icons and mouse pointers aren't compared, because a drawing has shades of its own.
- **build** writes the generated files. Its output is deterministic, so `build --check` in CI fails if someone edits the JSON without regenerating.

## The Obsidian port

`ports/obsidian/theme.css` is organised in 21 numbered sections, listed in its header. The ones that matter for understanding the rest:

- **01 to 04: tokens.** Scheme-independent geometry first, then the two raw palettes (`--gf-*`), then one semantic mapping onto Obsidian's own variables, shared by both schemes. Components below section 04 only ever use semantic names, which is why the light scheme is a palette swap and not a second theme.
- **05 and 06: the paste-up chrome.** Section 05 paints the wall and the window chrome; in section 06, note panes become stickers: rounded, an ink keyline, a hard offset slap shadow, and a magenta corner bracket on the focused pane. Sidebars stay edgeless so the panes read as pasted on top of the wall.
- **The wall.** `.app-container` (section 05) carries the backdrop: a halftone dot screen, four spray blooms in the corners and a grain, all CSS gradients with `background-attachment: fixed`.
- **19: opt-in classes** (`gf-piece`, `gf-sticker`, `gf-flat` and others) are plain class switches on body or on a note.
- **21: light legibility overrides** is where Chrome Wall swaps fills for deep tones wherever a hue would otherwise be set as text.

The port's [README](ports/obsidian/README.md) documents the knobs and classes.

## The other ports

The desktop, terminal, editor and login ports come from one drawing. LinuxRicer describes the look once (how a button, a menu or a selected row is cut) and writes it out for each toolkit. For this repository that output was exported on 25 December 2026, from LinuxRicer 1.10.1, and made to stand on its own:

- **Names.** Every theme, file and variable is called Wildstyle, so it can live next to a LinuxRicer theme.
- **Colours.** LinuxRicer works out some colours for any palette. Where Wildstyle has its own for the same job (coral, ink, the hot line), the port uses that one.
- **Only what belongs to a theme.** Terminal ports set colours, not your font, padding or opacity. The bars, launchers and lock screen keep their fonts, because lettering is part of the drawing.
- **Links instead of copies.** Icon and cursor themes give one picture many names. One file is real and the others are links.
- **No app icons.** LinuxRicer redraws the logos of installed apps. Those logos belong to other people, so they aren't published here.

From here on the files in `ports/` are the source: a fix goes into them directly.

## Wildstyle and LinuxRicer

[LinuxRicer](https://github.com/HexRelic/LinuxRicer), by the same author, ships Wildstyle as two built-in palettes ("Wildstyle Night Yard" and "Wildstyle Chrome Wall") with the same values as `palette.json`, and generates configs for the apps it supports. It also bundles this Obsidian theme.

For Catppuccin and Nord, LinuxRicer bundles the projects' official ports under `data/ports/<scheme>/` and, with its "Use the official theme when there is one" option (on by default), uses them instead of its own generated configs. The plan for Wildstyle is the same: LinuxRicer can bundle a finished port from this repository at a fixed commit. Until then it keeps generating its own, and the two can differ in small things that were fixed here.

## Problems we hit and how they were solved

- **The horizontal rule in Live Preview.** `.cm-s-obsidian .cm-hr` alone didn't reach the `<hr class="cm-hr">` that Live Preview actually emits inside a `.cm-line`. The rule is now matched by six selectors covering reading view, Live Preview and the older markup, and was checked against all three DOM shapes.
- **The text cursor jumping in Live Preview.** Any padding, margin or transform on a Live Preview line shifts the caret off the text. No rule in the theme applies those to a Live Preview line.
- **Hashtags in three pieces.** Live Preview splits `#tag` into begin, middle and end spans. The pill shape is rebuilt from three separate box shadows. If Obsidian changes that structure, the pill looks segmented rather than broken.
- **The collapse button.** The explorer toolbar parks "collapse all" at the far end with an `[aria-label*="ollapse"]` match. It depends on the English label and won't survive a UI language change; everything else in the toolbar does.
- **Contrast figures drifting from the CSS.** That is why the colours live in JSON and every figure in the docs comes from `tools/palette.py contrast`.
- **`gf-flat` removes the heading outline too.** The display type outline is built from `text-shadow`, and `gf-flat` removes every shadow. That is deliberate: flat means flat.
