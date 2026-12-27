# Yoru Cursor Theme

This was first inspired by the hyprland theme from `hyprcow` I had installed the cursor theme
because I liked the `hyprland waterdrop log for a cursor` I saw it from a YoutTube video.

After installing the theme I noticed that it was missing some shapes so I decided to add
matching ones for consistency. Thus `yorucur` was born.
Incase you're wondering about the name, well... I call almost everything built for my hyprland
rice somthing that starts with `Yoru`, the name of Mihawk's blade from _**One piece**_

The cursor shpae are exactly like the ones in [Bibata cursor theme](https://github.com/ful1e5/Bibata_Cursor). Only difference is the main mouse pointer is the`hyprland` water drop-like log and the shapes colors are matched to it.

And by the way checkout [HyprYoru](https://github.com/ae-orlando/HyprYoru) and [YoruNeovim](https://github.com/ae-orlando/YoruNeovim), my `neovim config`. They're amazing.🙂‍↕️

## Showcase

I used AI to generate the image showcasing the cursor theme to give you a glimpse of what
to expect at a glance gut I did a shady job.
The shapes look exactly like the `Bibata Cursor theme` shapes except for the different colors
and `hypland` shaped pointer.

![Cursor Theme Showcase image](./assets/Yoru_Cursor_Showcase_Board.png)

## Overview

Cursor geometry, hotspots, aliases, and the `wait`/`progress` animations come
from Bibata Modern Classic v2.0.7.  `src/build.py` recolors the Bibata PNGs
to the Yoru gradient (`#00CFBF` → `#0099E2`): the dark body and monochrome
shapes become the gradient, colored badges and corner wedges become the same
gradient, and spinner slices map to four Yoru accent tones.  White outlines
and glyphs stay white.  `crossed_circle` (`not-allowed`) is left unrecolored:
it keeps Bibata's original red disc and pixel-identical white ring and X.

The pointer (`left_ptr`, aliased as `default`, `arrow`, `top_left_arrow`) is
built from the Hyprland logo PNGs in `src/logo/`.  The five supplied sizes keep
their original hotspots; the remaining nine sizes are Lanczos-resampled from
the 96px source.  `person` and `pin` are Bibata's SVG-only shapes, rendered
from `src/bibata/svg/` and recolored with the same pipeline.  `progress`
remains Bibata's arrow plus spinner, and `wait` is Bibata's spinner.

`src/shapes.py` is the manifest: 58 canonical shapes and 156 aliases (214
names), covering every Hyprland `cursor-shape-v1` shape, including the extra
`all-resize` alias of `move`, plus compatibility aliases for legacy X11 and
other popular cursor-theme names.  `src/theme/` holds metadata and the theme
README copied into the build.

## Build

> [!IMPORTANT]
> You must have `Bibata clasic cursor theme` installed as it is needed to 
> source the shapes if you are building from this source.

Requirements:

| Requirement | Arch package | Purpose |
| --- | --- | --- |
| Bibata Modern Classic cursors | `bibata-cursor-theme-bin` (AUR) | Source shapes; expected at `/usr/share/icons/Bibata-Modern-Classic/cursors` (override with `--bibata-dir`) |
| `xcur2png` | `xcur2png` | Extract source PNGs from Bibata XCursors |
| `xcursorgen` | `xorg-xcursorgen` | Build XCursor files |
| `hyprcursor-util` | `hyprcursor` | Compile `.hlc` HyprCursor files |
| `rsvg-convert` | `librsvg` | Render SVG-only shapes (`person`, `pin`) |
| Python 3, Pillow, numpy | `python`, `python-pillow`, `python-numpy` | Recolor and build the theme |

```bash
python3 src/build.py
# writes dist/yoru_cursor_theme/
```

The build validates the manifest against the installed Bibata cursors, recolors
the extracted PNGs, builds XCursor files at 16/20/22/24/28/32/40/48/56/64/72/80/88/96px,
creates alias symlinks, compiles HyprCursor `.hlc` files from the XCursor set,
and copies the licenses and theme metadata.  Sync to
[HyprYoru](https://github.com/ae-orlando/HyprYoru) by replacing
`cursors/yoru_cursor_theme` in your HyprYoru checkout with
`dist/yoru_cursor_theme`.

## Credits and license

- Shapes, hotspots, aliases, and animations are based on
  [Bibata Cursor](https://github.com/ful1e5/Bibata_Cursor) (Bibata Modern
  Classic v2.0.7) by Abdulkaiz Khatri (ful1e5), licensed GPL-3.0-or-later.
  The recolored derivatives, including `src/bibata/svg/person.svg` and
  `src/bibata/svg/pin.svg`, remain GPL-3.0-or-later; see `LICENSE` and
  `src/bibata/LICENSE`.
- The pointer logo comes from
  [hyprcow/hyprland_theme](https://github.com/hyprcow/hyprland_theme) by
  JBluemchen80, MIT licensed; see `src/logo/LICENSE`.

TL;DR: Well this is just a Bibata Cursor  Theme with difference colors and hyprland logo pointer which is pretty slick
