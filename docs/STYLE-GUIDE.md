# The Wildstyle style guide

The visual language behind every Wildstyle port, written down so that a terminal, an editor and a GTK theme can look like the same crew painted them.
Read it before starting a port. Every rule here comes from the Obsidian port, which is the reference implementation.

- 🧱 [The wall](#the-wall)
- 🏷️ [Stickers](#stickers)
- 🎨 [The crew](#the-crew)
- 🔤 [Type](#type)
- 🧩 [Mappings](#mappings)
- 🖥️ [Apps without CSS](#apps-without-css)
- 🚫 [What Wildstyle never does](#what-wildstyle-never-does)

## The wall

The furthest surface is the wall: `void` in each scheme. Where an app allows a background image or gradient, the wall carries three layers:

- a fine halftone dot screen, white on Night Yard and ink on Chrome Wall, at about 5% opacity,
- four spray blooms in the corners, one each of magenta, cyan, lime and purple, at 10 to 17% opacity,
- a faint grain.

All three are gradients, never image files, and they stay fixed while content scrolls. Where an app can't draw any of this, the wall is just the flat `void` colour; that's fine.

Sidebars sit one step closer (`night`), stay edgeless, and are separated from the panes by a single divider. Content panes sit on top of everything as stickers.

## Stickers

A sticker is any surface that is "pasted on" the wall: a note pane, a modal, a menu, a callout, a table, a code block, a button.

| Part | Value | Notes |
| --- | --- | --- |
| Keyline | 2px solid `ink` | the cut around the sticker |
| Slap shadow | offset 5px, 5px, no blur, in `shadow` | small elements use 3px, 3px |
| Radii | 5, 9, 14 and 20px | all scaled by one roundness multiplier |
| Hand-cut radius | 14px 5px 16px 7px | the signature: a cut sticker is never symmetrical |
| Pill | fully round | tags, toggles |
| Focus | a magenta bracket on the top-left corner | marks the focused pane |

The slap shadow is the most important part. It is always an offset copy of the shape in a solid colour, never a blur. On a dark scheme an optional neon halo may sit around active elements; on Chrome Wall there is no glow at all.

**On the desktop, Night Yard turns the keyline round.** Ink can't be seen on a dark wall, so windows, buttons and menus are cut with a chrome line (`#D6DAE5`) and their slap shadow is magenta. Chrome Wall keeps the ink line. Tooltips and the lock screen's name tag are chrome stickers (`#F8FAFF`) with ink letters.

## The crew

Eight hues, always in this order: lime, sun, mint, cyan, coral, blue, magenta, purple. Lime is the captain (the accent). Magenta is the hot second (the caret, bullets, errors, focus).

On Night Yard, every hue may be used as text. On Chrome Wall each hue has three tones, and the rule is mechanical:

| Tone | Is | Never |
| --- | --- | --- |
| fill | a surface with ink-coloured text on it | text, or a thin line |
| rule | a line from 1 to 6px | text, or a large surface |
| deep | text | a large surface |

If you're not sure which tone to use on Chrome Wall, ask: is this colour the letters? Then it's deep.

## Type

| Role | Faces, in order of preference | Style |
| --- | --- | --- |
| Display (headings, tabs, titles, table headers) | Anton, Bebas Neue, Oswald, Archivo Black, Arial Black, Impact | upper case, tracked out by 0.02em, heavy |
| Interface | Poppins, Nunito Sans, Avenir Next, Futura, Segoe UI, Inter, system sans | labels in caps, tracked 0.04em |
| Body | Nunito, Poppins, Avenir Next, Segoe UI, Inter, system sans | normal case |
| Monospace | JetBrains Mono, Fira Code, Cascadia Code, IBM Plex Mono, DejaVu Sans Mono | |
| Marker (opt-in) | Permanent Marker, Caveat Brush, Marker Felt | scrappy notes only |

The desktop ports letter their titles, clocks and launchers in **Sedgwick Ave Display**, which looks like a marker tag, and fall back to the system font.

Fonts are never shipped or downloaded. A port names the stack and lets the system resolve it; if none of the display faces is installed, headings fall back to a heavy sans and still work, only less condensed.

The H1 carries a 2px ink outline and a hard 6px drop in a crew fill, the spraycan "throw-up" look: lime letters with a magenta drop on Night Yard, plain text-coloured letters with a lime drop on Chrome Wall.

## Mappings

These are the assignments in the Obsidian port. A new port should keep them, so that the same thing has the same colour everywhere.

**Headings.** Night Yard uses the hue itself; Chrome Wall uses its deep tone (H1 is plain text with a lime shadow).

| H1 | H2 | H3 | H4 | H5 | H6 |
| --- | --- | --- | --- | --- | --- |
| lime | magenta | cyan | sun | purple | mint |

**Syntax.**

| Token | Night Yard | Chrome Wall |
| --- | --- | --- |
| normal text | text-dim | text |
| comment | text-faint | text-faint |
| keyword, tag | magenta | magenta deep |
| function | cyan | cyan deep |
| string | lime | mint deep |
| value, number | sun | sun deep |
| property | purple | purple deep |
| operator, important | coral | coral deep |
| punctuation | text-faint | text-dim |

**States and callouts.**

| Meaning | Hue |
| --- | --- |
| accent; note and success callouts | lime |
| error, failure, danger | magenta |
| warning | sun |
| success text, tip | mint |
| info, abstract, external links | cyan |
| bug, important | coral |
| todo, summary | blue |
| question, example, properties | purple |
| highlight | sun, as a translucent swipe behind the text |
| selection | magenta at 30% (Night Yard), cyan at 35% (Chrome Wall) |

## Apps without CSS

Terminals, Vim, btop and the like can't draw keylines or shadows. For them, Wildstyle is the palette plus the mappings above:

- background `void`, foreground `text`, cursor magenta (the magenta rule tone on Chrome Wall),
- the 16 terminal colours from `palette.json` (still a draft, see [the palette](PALETTE.md#terminal-colours)),
- syntax as in the table above,
- borders, where the app has them, in `line-hot`, and the focused one in lime,
- status bars and tab bars on `night`, with the active item as a lime fill with ink text: the sticker idea, reduced to a block of colour.

## What Wildstyle never does

- Load anything from the network: fonts, images, stylesheets.
- Animate. No transitions beyond what the app does by default, no pulsing, no glow that moves.
- Blur a shadow.
- Put light text on a fill, or a saturated hue as text on Chrome Wall.
- Shift text while you edit (in Obsidian: no padding, margin or transform on Live Preview lines).
