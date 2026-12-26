<p align="center">
  <img src="../../docs/assets/banner.png" alt="Wildstyle: neon crew colours sprayed on a night wall" width="720">
</p>

# Wildstyle for Obsidian

A graffiti paste-up for Obsidian: neon crew colours sprayed on a night wall, or slapped on chrome paper.
Install it, tune it, and find out which corners of Obsidian it reaches. Version 1.0.1, for Obsidian 1.5.0 or later.

- 📦 [Install](#install)
- 🧱 [The layout model](#the-layout-model)
- 🎛️ [Tuning knobs](#tuning-knobs)
- 🏷️ [Opt-in classes](#opt-in-classes)
- 🎨 [Colours](#colours)
- 🔤 [Typography](#typography)
- 🗺️ [Coverage](#coverage)
- ⚠️ [Known soft spots](#known-soft-spots)
- ⚖️ [License](#license)

Two schemes, following Obsidian's light and dark setting:

- **Night Yard** (dark): a deep navy-teal city sky, a halftone screen, four cans emptied into the corners, eight neon hues.
- **Chrome Wall** (light): cool blue-white concrete, the same crew, painted on rather than staining it.

![Night Yard in Obsidian: headings, a callout, lists, tasks, code and a table](../../docs/assets/obsidian-night-yard.png)

Everything is a CSS gradient. No stylesheet imports, no font downloads, no image files, no animation.

## Install

**From Obsidian:** Wildstyle is in [Obsidian's directory](https://community.obsidian.md/themes/wildstyle). Open Settings, Appearance, Themes, **Manage**, search for **Wildstyle** and install it. It updates from there too.

**By hand:**

1. Create the folder `<your vault>/.obsidian/themes/Wildstyle/`.
2. Copy `theme.css` and `manifest.json` from this folder into it.
3. Settings, Appearance, Themes: pick **Wildstyle**.

The folder name must be exactly `Wildstyle`. Obsidian matches it against the `name` field in `manifest.json`; if you rename the folder, the theme silently stops loading.

## The layout model

The chrome is a **paste-up**: every region is a sticker cut with a 2px ink keyline and dropped with a hard, blur-free offset shadow. Nothing is soft, nothing is blurred, nothing moves.

```mermaid
flowchart LR
  W["The wall<br/>.app-container<br/>halftone + spray + grain<br/>background-attachment: fixed"]
  R["Ribbon<br/>flush, grain-raked<br/>active tool = colour chip + outer rail"]
  S["Sidebars<br/>edgeless, dimmed<br/>divider only"]
  P["Note panes<br/>rounded, ink keyline,<br/>chrome glint, hard slap shadow<br/>focus = magenta corner bracket"]
  B["Status bar<br/>monospace, tracked out"]

  W --> R --> S --> P
  W --> B
```

What that one decision means for each surface:

| Surface | Treatment |
| --- | --- |
| Active file row | a marker swipe: a wash fading out to the right, plus a 3px rail in the margin |
| Active tab | a seated pill with a lime rail under it; the rail turns grey when the pane loses focus |
| Focused pane | a magenta corner bracket, top left |
| Ribbon active tool | a lime chip with an ink cut and a magenta rail on the outer edge |
| Explorer toolbar | one recessed pill-shaped well; "collapse all" is parked at the far end |
| Callouts, tables, code, images, notices | ink cut, hard slap, and a coloured ring |
| Mobile | all of it reverted: no insets, no radii, no slaps |

## Tuning knobs

Put these in a CSS snippet (Settings, Appearance, CSS snippets) inside a `body { }` block. They belong to the theme and are safe to change.

| Variable | Default | Effect |
| --- | --- | --- |
| `--gf-round` | `1` | one multiplier behind every radius. `0` is brutalist, `2` is bubble letters |
| `--gf-slap-strength` | `1` | depth of the hard offset shadow. `0` flattens every sticker |
| `--gf-glow-strength` | `0.55` | neon halo on the active tab rail (Night Yard only) |
| `--gf-texture-strength` | `1` | halftone dot density on the wall. Higher means a finer screen |
| `--gf-outline-width` | `2px` | the black keyline around H1 and the inline title |
| `--gf-pane-gap` | `9px` | the gutter around and between note panes |
| `--gf-keyline` | `2px` | the ink cut on panes, modals and menus |
| `--gf-tracking-ui` | `0.04em` | letter spacing on interface caps |
| `--gf-tracking-display` | `0.02em` | letter spacing on headings |
| `--gf-font-display` | condensed stack | the heading face, see [Typography](#typography) |

Example snippet:

```css
body {
  --gf-round: 1.6;
  --gf-slap-strength: 0.5;
  --gf-texture-strength: 1.4;
}
```

## Opt-in classes

Add these to a note's frontmatter as `cssclasses`, or to `body` in a snippet where the scope says *body*.

| Class | Scope | Effect |
| --- | --- | --- |
| `gf-sharp` | body | `--gf-round: 0`: every corner square |
| `gf-soft` | body | `--gf-round: 1.9`: bubble letters |
| `gf-flat` | body or note | removes every glow, slap shadow and text outline at once |
| `gf-quiet` | body | half-strength texture and shadows, for long writing sessions |
| `gf-no-texture` | body | removes the wall backdrop and the code-block halftone |
| `gf-wide` | note | drops `--file-line-width`, so the note fills the pane |
| `gf-piece` | note | the full spraycan treatment (outline and hard drop) on H2 and H3 as well as H1 |
| `gf-tag` | note | body text switches to the marker hand, for scrappy notes |
| `gf-blackbook` | note | rules the page like a sketchbook |
| `gf-sticker` | note | every top-level paragraph and list is cut and slapped as its own sticker |

Frontmatter example:

```yaml
---
cssclasses:
  - gf-piece
  - gf-wide
---
```

`gf-flat` removes the heading outline as well as the glow, on purpose: the outline is built from `text-shadow`, and flat means flat.

## Colours

The port uses the Wildstyle palette exactly; the full tables, with contrast figures, are in [docs/PALETTE.md](../../docs/PALETTE.md). In short:

- On Night Yard all eight crew hues clear 4.5:1 against the wall, so they're used directly as type: lime for H1, tags and buttons; magenta for H2, the caret and bullets; cyan for H3 and external links; sun for H4 and highlights; purple for H5 and properties; mint for H6 and tips; coral for italics and bug callouts; blue for todo callouts and the canvas.
- On Chrome Wall each hue splits into a fill (stickers, buttons, tags), a rule (underlines, caret, stripes) and a deep tone, the only one set as text. The deep tones run from 5.14 to 6.25:1 against the sidebar, the darker of the two reading surfaces; white is kept for form fields and buttons.

To check that this file still matches the palette, from the repository root:

```bash
python3 tools/palette.py check ports/obsidian/theme.css
```

## Typography

| Role | Stack |
| --- | --- |
| Headings, tabs, pane titles, callout titles, table headers | Anton, Bebas Neue, Oswald, Archivo Black, Arial Black, Haettenschweiler, Franklin Gothic Heavy, Impact, then a generic sans |
| Interface | Poppins, Nunito Sans, Avenir Next, Futura, Segoe UI, Inter, then the system font |
| Body text | Nunito, Poppins, Avenir Next, Segoe UI, Inter, then the system font |
| Monospace | JetBrains Mono, Fira Code, Cascadia Code, IBM Plex Mono, DejaVu Sans Mono, SF Mono, Menlo, Consolas |

**The display face is what makes the headings look sprayed.** Nothing is downloaded, so if none of the first stack is installed, headings fall back to your generic sans: they still work, they just lose the condensed throw-up shape. Installing **Anton** or **Bebas Neue** on your system is the biggest visual upgrade available.

To use one specific face:

```css
body { --gf-font-display: "Bebas Neue", sans-serif; }
```

Headings, tabs, pane titles, callout titles, table headers and property keys are tracked-out capitals. That's a taste call, and one snippet turns it off:

```css
.markdown-rendered h1, .markdown-rendered h2, .markdown-rendered h3,
.markdown-rendered h4, .markdown-rendered h5, .markdown-rendered h6,
.HyperMD-header, .cm-s-obsidian .cm-header, .inline-title,
.view-header-title, .callout-title, .markdown-rendered th,
.metadata-property-key, .vertical-tab-header-group-title,
.setting-item-heading .setting-item-name, .modal-title,
.workspace-drawer-vault-name, .titlebar-text, .kanban-plugin__lane-title,
.markdown-embed-title, .metadata-properties-heading {
  text-transform: none;
}
```

## Coverage

Styled: the titlebar, ribbon (with the active tool), status bar, splits, resize handles, scrollbars, drop overlay; the tab container with hover, active, stacked and sidebar strips; folder and file rows with hover, active, selected, renaming and drag-target states; collapse arrows, flair counts, the explorer toolbar; search, backlinks, outline, tag pane, bookmarks, graph, canvas; modals, quick switcher, command palette, suggestions, context menus, settings (both the vertical rail and the rows), notices, tooltips, hover popovers; buttons, call-to-action buttons, inputs, dropdowns, checkboxes, toggles, sliders, colour swatches; H1 to H6, the inline title, bold, italic, highlight, strikethrough; internal, external and unresolved links, tags, footnotes; lists, task lists, blockquotes, rules, tables; inline code, code blocks and syntax tokens; every callout type, properties, embeds, block references; Dataview, Mermaid, chart blocks, Kanban; selection, caret, focus ring, print and mobile.

Both reading view and Live Preview are styled. No rule applies padding, margin or transform to a Live Preview line, so the text cursor never shifts.

Checked by rendering, in both schemes: the paste-up panes, the backdrop, headings and their ornaments, tables, code blocks and their registration marks, callouts, tags, links, highlights, task lists, buttons, the explorer swipe and the ribbon chip. The horizontal rule and its paint drips were also checked against all three shapes an `hr` takes: reading view, `hr.cm-hr` inside a `.cm-line`, and the older `.cm-s-obsidian .cm-hr` div.

## Known soft spots

The selectors below come from Obsidian's documented set and from experience with its markup, not from a check against every build. An unknown selector or custom property is simply ignored by Obsidian, so if one of these has been renamed, that element keeps Obsidian's default look: nothing breaks, nothing moves. If a surface looks unthemed, it is almost certainly one of these.

- **The vault switcher** at the foot of the left sidebar: `.workspace-sidedock-vault-profile`, with `.workspace-drawer-vault-switcher` and `.workspace-drawer-active-tab-header` as fallbacks for other builds.
- **Live Preview internals:** `.HyperMD-header-1` to `-6`, `.cm-header-*`, `.cm-hashtag-begin`, `-middle` and `-end`, `.cm-inline-code`, `.HyperMD-codeblock-begin` and `-end`, `.HyperMD-frontmatter`. These change more often than anything else in Obsidian.
- **The three-span hashtag pill.** Live Preview splits `#tag` into begin, middle and end spans, reassembled here with three separate box shadows. If Obsidian changes that structure, the pill will look segmented.
- **`.workspace-tabs.mod-active`** for the focused pane's tab rail, and `.workspace-leaf.mod-active` for the corner bracket.
- **`.nav-buttons-container`** for the explorer toolbar well, and the `[aria-label*="ollapse"]` match that parks the collapse button at the end. That match depends on the label text and won't survive a change of interface language.
- **Community plugin selectors:** Dataview, Mermaid, chart blocks and Kanban are styled from the plugins' markup as documented, not tested against each plugin version.

## License

MIT, see [LICENSE](LICENSE). The Wildstyle name and logo aren't covered by the license: see [TRADEMARKS.md](../../TRADEMARKS.md).

The theme loads nothing from the network and collects no data. The [privacy policy](../../docs/legal/PRIVACY.md), [terms of use](../../docs/legal/TERMS.md) and [legal notice](../../docs/legal/LEGAL-NOTICE.md) are in the repository, in English and Italian.
