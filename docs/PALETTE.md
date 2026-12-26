# The Wildstyle palette

Every colour in Wildstyle, what it's for, and how far it clears its contrast floor.
For port authors and anyone who wants to use the colours elsewhere. The source is [palette/palette.json](../palette/palette.json); the tables at the end are printed by `python3 tools/palette.py contrast --markdown`.

- 🌃 [Night Yard](#night-yard)
- 🪩 [Chrome Wall](#chrome-wall)
- 🎯 [Roles](#roles)
- 🖥️ [Terminal colours](#terminal-colours)
- 📏 [Contrast figures](#contrast-figures)

## Night Yard

<img src="assets/palette-night-yard.svg" alt="Night Yard swatches: eight neon stickers on a navy wall, with the seven surface tones below" width="820">

A deep navy-teal city sky. The surfaces step in one blue-violet family, so the eight crew hues are the only saturated things on screen.

| Name | Hex | Used for |
| --- | --- | --- |
| void | `#0B1026` | the wall: the editor sheet, the furthest surface |
| night | `#0F1533` | sidebars |
| panel | `#141B3F` | modals, code blocks, form fields |
| panel-alt | `#1A2350` | buttons, notices |
| elevated | `#212C5E` | hovered buttons |
| line | `#2E3B78` | hairlines |
| line-hot | `#4655A8` | the second keyline around chrome |
| ink | `#05070F` | the black every sticker is cut with |
| shadow | `#05070F` | the hard slap shadow |
| text | `#F2F5FF` | body text |
| text-dim | `#B9C3E8` | secondary text |
| text-faint | `#8892C4` | hints, metadata |

On this wall all eight crew hues clear 4.5:1, so fill, rule and deep are the same colour.

| Crew | Hex | In the Obsidian port |
| --- | --- | --- |
| lime (accent) | `#C6FF3D` | H1, tags, buttons, table tape, the active file swipe |
| sun | `#FFD84D` | H4, highlight swipe, the rule band |
| mint | `#3BF0A5` | H6, success, tip callouts |
| cyan | `#22E6F2` | H3, external links, footnote chips |
| coral | `#FF7A45` | italics, operators, bug callouts |
| blue | `#5B8CFF` | todo callouts, canvas |
| magenta | `#FF3D9E` | H2, caret, bullets, errors, the focused pane's corner bracket |
| purple | `#A45CFF` | H5, question callouts, properties |

## Chrome Wall

<img src="assets/palette-chrome-wall.svg" alt="Chrome Wall swatches: the same eight stickers on blue-white paper, each with its deep type tone underneath" width="820">

Cool blue-white concrete, with the same crew painted on it rather than staining it. The ramp was built upward from the paper's hue, so every derived tone (hovers, shadows, scrollbar thumbs, the backdrop spray) belongs to the same family.

| Name | Hex | Used for |
| --- | --- | --- |
| void | `#F7F9FF` | the lit editor sheet |
| night | `#E9EDFB` | sidebars, the shaded side of the wall |
| panel | `#EFF2FE` | modals, code blocks |
| panel-alt | `#E1E7F8` | secondary panels, notices |
| elevated | `#FFFFFF` | form fields and buttons: white is kept for controls |
| line | `#C6CFEC` | hairlines |
| line-hot | `#9EAAD8` | the second keyline around chrome |
| ink | `#0B1026` | every keyline and sticker cut |
| shadow | `#161B42` | the slap shadow: inky navy, not pure black, so it reads as ink |
| text | `#14183A` | body text |
| text-dim | `#464F80` | secondary text |
| text-faint | `#5A6394` | hints, metadata |

| Crew | Fill | Rule | Deep |
| --- | --- | --- | --- |
| lime (accent) | `#B6F224` | `#7FB400` | `#446900` |
| sun | `#FFC91F` | `#D19A00` | `#7E5A00` |
| mint | `#22DE96` | `#10AE73` | `#0A6E4A` |
| cyan | `#16D2E0` | `#0FA3B8` | `#08657B` |
| coral | `#FF6524` | `#E64A00` | `#B23A00` |
| blue | `#3F72FF` | `#3160E8` | `#2549C9` |
| magenta | `#FF2E93` | `#E00077` | `#B3005E` |
| purple | `#8E42F5` | `#7A34E0` | `#6B2ECF` |

Against the sidebar, the darker of the two reading surfaces, the fills run from 1.14 to 4.23:1, the rules from 2.13 to 5.29:1, and the deep tones from 5.14 to 6.25:1. The weakest type colour is coral deep at 5.14:1.

## Roles

| Role | Night Yard | Chrome Wall | Notes |
| --- | --- | --- | --- |
| accent | lime | lime fill, lime deep for text | buttons, the active file, H1 |
| accent-hot | magenta | magenta | caret, bullets, errors, the focus bracket |
| link-external | cyan | cyan deep | |
| selection | magenta at 30% | cyan at 35% | drawn under the text |
| text on a fill | ink | ink | a fill never carries light text |

The three tones mean:

- **fill** keeps the saturated hue. It is always a surface (a sticker, a button, a tag, a callout title bar, a heading's drop shadow) and the text on it is ink. Fills have no floor.
- **rule** is only ever a line, 1 to 6px. Floor 2:1. This is Wildstyle's own floor for decoration. The WCAG 2 non-text contrast criterion (1.4.11) asks 3:1 of graphics that are needed to understand the content; Wildstyle never relies on a rule alone to carry meaning (a link is also set in a deep tone, for example). One place where this shows: graph view nodes are drawn in rule tones, and the lime and sun rules sit at 2.1 to 2.4:1 on paper, so nodes in those two hues look faint on Chrome Wall.
- **deep** is the only tone ever set as type. Floor 4.5:1 (WCAG 2 AA for body text) on both reading surfaces.

## Terminal colours

The 16 ANSI colours in `palette.json` are marked **draft**. They are the values LinuxRicer uses today, and all terminal ports share them. They will be retuned together, in the palette first. Known weak spots:

- Night Yard bright black (`#4655A8`, 2.80:1) is too faint for comments in some apps.
- Chrome Wall bright yellow (`#D19A00`, 2.39:1) and bright cyan (`#0FA3B8`, 2.87:1) reuse the rule tones and are hard to read as text.

The tool prints these figures but doesn't fail on them until the draft label comes off.

## Contrast figures

WCAG 2 contrast ratios, against the editor sheet (void) and the sidebars (night) of each scheme. A floor of "none" means the colour isn't gated (fills always carry ink-coloured text, so their own contrast with the wall doesn't decide legibility).

#### Night Yard (dark), against void #0B1026 and night #0F1533

| Colour | Role | Hex | on void | on night | Floor |
| --- | --- | --- | ---: | ---: | ---: |
| text | type | `#F2F5FF` | 17.27 | 16.40 | 4.5 |
| text-dim | type | `#B9C3E8` | 10.78 | 10.24 | 4.5 |
| text-faint | type | `#8892C4` | 6.23 | 5.92 | 4.5 |
| lime | fill, rule, type | `#C6FF3D` | 15.92 | 15.12 | 4.5 |
| sun | fill, rule, type | `#FFD84D` | 13.60 | 12.92 | 4.5 |
| mint | fill, rule, type | `#3BF0A5` | 12.71 | 12.08 | 4.5 |
| cyan | fill, rule, type | `#22E6F2` | 12.24 | 11.63 | 4.5 |
| coral | fill, rule, type | `#FF7A45` | 7.28 | 6.91 | 4.5 |
| blue | fill, rule, type | `#5B8CFF` | 5.95 | 5.65 | 4.5 |
| magenta | fill, rule, type | `#FF3D9E` | 5.74 | 5.46 | 4.5 |
| purple | fill, rule, type | `#A45CFF` | 4.97 | 4.72 | 4.5 |

#### Night Yard terminal (draft), against #0B1026

| Slot | Hex | Ratio |
| --- | --- | ---: |
| black | `#1A2350` | 1.25 |
| red | `#FF3D9E` | 5.74 |
| green | `#C6FF3D` | 15.92 |
| yellow | `#FFD84D` | 13.60 |
| blue | `#5B8CFF` | 5.95 |
| magenta | `#A45CFF` | 4.97 |
| cyan | `#22E6F2` | 12.24 |
| white | `#B9C3E8` | 10.78 |
| bright black | `#4655A8` | 2.80 |
| bright red | `#FF7A45` | 7.28 |
| bright green | `#3BF0A5` | 12.71 |
| bright yellow | `#FFE27A` | 14.70 |
| bright blue | `#8FB0FF` | 8.80 |
| bright magenta | `#C08CFF` | 7.56 |
| bright cyan | `#7DF3FA` | 14.40 |
| bright white | `#F2F5FF` | 17.27 |

#### Chrome Wall (light), against void #F7F9FF and night #E9EDFB

| Colour | Role | Hex | on void | on night | Floor |
| --- | --- | --- | ---: | ---: | ---: |
| text | type | `#14183A` | 16.33 | 14.71 | 4.5 |
| text-dim | type | `#464F80` | 7.41 | 6.68 | 4.5 |
| text-faint | type | `#5A6394` | 5.47 | 4.93 | 4.5 |
| lime fill | fill | `#B6F224` | 1.27 | 1.14 | none |
| lime rule | rule | `#7FB400` | 2.37 | 2.13 | 2 |
| lime deep | type | `#446900` | 6.11 | 5.50 | 4.5 |
| sun fill | fill | `#FFC91F` | 1.46 | 1.32 | none |
| sun rule | rule | `#D19A00` | 2.39 | 2.16 | 2 |
| sun deep | type | `#7E5A00` | 5.96 | 5.37 | 4.5 |
| mint fill | fill | `#22DE96` | 1.67 | 1.50 | none |
| mint rule | rule | `#10AE73` | 2.72 | 2.45 | 2 |
| mint deep | type | `#0A6E4A` | 5.97 | 5.38 | 4.5 |
| cyan fill | fill | `#16D2E0` | 1.76 | 1.59 | none |
| cyan rule | rule | `#0FA3B8` | 2.87 | 2.59 | 2 |
| cyan deep | type | `#08657B` | 6.32 | 5.69 | 4.5 |
| coral fill | fill | `#FF6524` | 2.79 | 2.52 | none |
| coral rule | rule | `#E64A00` | 3.73 | 3.36 | 2 |
| coral deep | type | `#B23A00` | 5.70 | 5.14 | 4.5 |
| blue fill | fill | `#3F72FF` | 3.94 | 3.55 | none |
| blue rule | rule | `#3160E8` | 5.03 | 4.53 | 2 |
| blue deep | type | `#2549C9` | 6.94 | 6.25 | 4.5 |
| magenta fill | fill | `#FF2E93` | 3.29 | 2.96 | none |
| magenta rule | rule | `#E00077` | 4.50 | 4.05 | 2 |
| magenta deep | type | `#B3005E` | 6.48 | 5.84 | 4.5 |
| purple fill | fill | `#8E42F5` | 4.70 | 4.23 | none |
| purple rule | rule | `#7A34E0` | 5.88 | 5.29 | 2 |
| purple deep | type | `#6B2ECF` | 6.84 | 6.16 | 4.5 |

#### Chrome Wall terminal (draft), against #F7F9FF

| Slot | Hex | Ratio |
| --- | --- | ---: |
| black | `#14183A` | 16.33 |
| red | `#B3005E` | 6.48 |
| green | `#446900` | 6.11 |
| yellow | `#7E5A00` | 5.96 |
| blue | `#2549C9` | 6.94 |
| magenta | `#6B2ECF` | 6.84 |
| cyan | `#08657B` | 6.32 |
| white | `#464F80` | 7.41 |
| bright black | `#5A6394` | 5.47 |
| bright red | `#B23A00` | 5.70 |
| bright green | `#0A6E4A` | 5.97 |
| bright yellow | `#D19A00` | 2.39 |
| bright blue | `#3160E8` | 5.03 |
| bright magenta | `#7A34E0` | 5.88 |
| bright cyan | `#0FA3B8` | 2.87 |
| bright white | `#0B1026` | 17.87 |
