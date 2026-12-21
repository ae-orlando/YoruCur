# Yoru Cursor Theme

This was first inspired by the hyprland theme from `hyprcow` I had installed the cursor theme
because I liked the `hyprland waterdrop log for a cursor` I saw it from a YoutTube video.

After installing the theme I noticed that it was missing some shapes so I decided to add
matching ones for consistency. Thus `yorucur` was born.
Incase you're wondering about the name, well... I call almost everything built for my hyprland
rice somthing that starts with `Yoru`, the name of Mihawk's blade from _**One piece**_

And by the way checkout [HyprYoru](https://github.com/ae-orlando/HyprYoru) and [YoruNeovim](https://github.com/ae-orlando/YoruNeovim), my `neovim config`. They're amazing.🙂‍↕️

## Overview
Hotspots are expressed in the 24x24 design space.  build.py scales them
for SVG shapes and uses the hand-tuned per-size values for the upstream
logo PNGs.

Each canonical shape owns one SVG in ``src/svg`` (``default`` uses the
logo PNGs instead) and is compiled to both XCursor and HyprCursor
files.  Aliases become relative symlinks in the XCursor theme and
``define_override`` lines in the HyprCursor theme.

