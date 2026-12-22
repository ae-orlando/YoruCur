#!/usr/bin/env python3
"""Shapes manifest for the Yoru Cursor theme.

Shape names, aliases, hotspots, and animation frames come from Bibata Modern
Classic v2.0.7 (GPL-3.0-or-later).  The pointer (``left_ptr``) is replaced by
the Hyprland logo PNGs in ``src/logo``.  ``all-resize`` is an extra alias for
the Hyprland ``cursor-shape-v1`` protocol, which Bibata does not ship.
"""

from __future__ import annotations

SIZES = (24, 32, 48, 64, 96)

LOGO_SHAPE = "left_ptr"

# Hotspots for the logo PNGs, keyed by pixel size.
LOGO_HOTSPOTS: dict[int, tuple[int, int]] = {
    24: (3, 1),
    32: (4, 1),
    48: (6, 1),
    64: (8, 2),
    96: (12, 4),
}

# Bibata Modern Classic canonical shapes (regular files in cursors/).
CANONICAL = (
    "X_cursor",
    "bd_double_arrow",
    "bottom_left_corner",
    "bottom_right_corner",
    "bottom_side",
    "bottom_tee",
    "center_ptr",
    "circle",
    "context-menu",
    "copy",
    "cross",
    "crossed_circle",
    "crosshair",
    "dnd-ask",
    "dnd-copy",
    "dnd-link",
    "dnd_no_drop",
    "dotbox",
    "fd_double_arrow",
    "grabbing",
    "hand1",
    "hand2",
    "left_ptr",
    "left_ptr_watch",
    "left_side",
    "left_tee",
    "link",
    "ll_angle",
    "lr_angle",
    "move",
    "pencil",
    "plus",
    "pointer-move",
    "question_arrow",
    "right_ptr",
    "right_side",
    "right_tee",
    "sb_down_arrow",
    "sb_h_double_arrow",
    "sb_left_arrow",
    "sb_right_arrow",
    "sb_up_arrow",
    "sb_v_double_arrow",
    "tcross",
    "top_left_corner",
    "top_right_corner",
    "top_side",
    "top_tee",
    "ul_angle",
    "ur_angle",
    "vertical-text",
    "wait",
    "wayland-cursor",
    "xterm",
    "zoom-in",
    "zoom-out",
)

# Canonical shape -> aliases (relative symlinks in the XCursor theme).
ALIASES: dict[str, tuple[str, ...]] = {
    "X_cursor": (
        "pirate", "x-cursor",
    ),
    "bd_double_arrow": (
        "c7088f0f3e6c8088236ef8e1e3e70000", "nwse-resize", "size_fdiag",
    ),
    "bottom_left_corner": (
        "sw-resize",
    ),
    "bottom_right_corner": (
        "se-resize",
    ),
    "bottom_side": (
        "s-resize",
    ),
    "bottom_tee": (),
    "center_ptr": (),
    "circle": (
        "forbidden",
    ),
    "context-menu": (),
    "copy": (
        "1081e37283d90000800003c07f3ef6bf", "6407b0e94181790501fd1e167b474872",
        "b66166c04f8c3109214a4fbd64a50fc8",
    ),
    "cross": (
        "cross_reverse", "diamond_cross",
    ),
    "crossed_circle": (
        "03b6e0fcb3499374a867c041f52298f0", "not-allowed",
    ),
    "crosshair": (),
    "dnd-ask": (),
    "dnd-copy": (),
    "dnd-link": (
        "alias",
    ),
    "dnd_no_drop": (
        "no-drop",
    ),
    "dotbox": (
        "dot_box_mask", "draped_box", "icon", "target",
    ),
    "fd_double_arrow": (
        "fcf1c3c7cd4491d801f1e1c78f100000", "nesw-resize", "size_bdiag",
    ),
    "grabbing": (
        "closedhand", "dnd-move", "dnd-none", "fcf21c00b30f7e3f83fe0dfd12e71cff",
    ),
    "hand1": (
        "grab", "openhand",
    ),
    "hand2": (
        "9d800788f1b08800ae810202380a0822", "e29285e634086352946a0e7090d73106", "pointer",
        "pointing_hand",
    ),
    "left_ptr": (
        "arrow", "default", "top_left_arrow",
    ),
    "left_ptr_watch": (
        "00000000000000020006000e7e9ffc3f", "08e8e1c95fe2fc01f976f1e063a24ccd",
        "3ecb610c1bf2410f44200f48c40d3599", "progress",
    ),
    "left_side": (
        "w-resize",
    ),
    "left_tee": (),
    "link": (
        "3085a0e285430894940527032f8b26df", "640fb0e74195791501fd1ed57b41487f",
        "a2a266d0498c3104214a47bd64ab0fc8",
    ),
    "ll_angle": (),
    "lr_angle": (),
    "move": (
        "4498f0e0c1937ffe01fd06f973665830", "9081237383d90e509aa00f00170e968f",
        "all-resize", "all-scroll", "fleur", "size_all",
    ),
    "pencil": (
        "draft",
    ),
    "plus": (
        "cell",
    ),
    "pointer-move": (),
    "question_arrow": (
        "5c6cd98b3f3ebcb1f9c7f1c204630408", "d9ce0ab605698f320427677b458ad60b", "help",
        "left_ptr_help", "whats_this",
    ),
    "right_ptr": (
        "draft_large", "draft_small",
    ),
    "right_side": (
        "e-resize",
    ),
    "right_tee": (),
    "sb_down_arrow": (
        "down-arrow",
    ),
    "sb_h_double_arrow": (
        "028006030e0e7ebffc7f7070c0600140", "14fef782d02440884392942c1120523",
        "col-resize", "ew-resize", "h_double_arrow", "size-hor", "size_hor", "split_h",
    ),
    "sb_left_arrow": (
        "left-arrow",
    ),
    "sb_right_arrow": (
        "right-arrow",
    ),
    "sb_up_arrow": (
        "up-arrow",
    ),
    "sb_v_double_arrow": (
        "00008160000006810000408080010102", "2870a09082c103050810ffdffffe0204",
        "double_arrow", "ns-resize", "row-resize", "size-ver", "size_ver", "split_v",
        "v_double_arrow",
    ),
    "tcross": (
        "color-picker",
    ),
    "top_left_corner": (
        "nw-resize",
    ),
    "top_right_corner": (
        "ne-resize",
    ),
    "top_side": (
        "n-resize",
    ),
    "top_tee": (),
    "ul_angle": (),
    "ur_angle": (),
    "vertical-text": (),
    "wait": (
        "watch",
    ),
    "wayland-cursor": (),
    "xterm": (
        "ibeam", "text",
    ),
    "zoom-in": (),
    "zoom-out": (),
}

# Hyprland cursor-shape-v1 protocol names.
PROTOCOL_SHAPES = (
    "default",
    "context-menu",
    "help",
    "pointer",
    "progress",
    "wait",
    "cell",
    "crosshair",
    "text",
    "vertical-text",
    "alias",
    "copy",
    "move",
    "no-drop",
    "not-allowed",
    "grab",
    "grabbing",
    "e-resize",
    "n-resize",
    "ne-resize",
    "nw-resize",
    "s-resize",
    "se-resize",
    "sw-resize",
    "w-resize",
    "ew-resize",
    "ns-resize",
    "nesw-resize",
    "nwse-resize",
    "col-resize",
    "row-resize",
    "all-scroll",
    "zoom-in",
    "zoom-out",
    "dnd-ask",
    "all-resize",
)


def resolve(name: str) -> str | None:
    """Return the canonical shape that owns *name*, or None."""
    if name in CANONICAL:
        return name
    for target, aliases in ALIASES.items():
        if name in aliases:
            return target
    return None


def name_map() -> dict[str, str]:
    """Return every cursor name mapped to its canonical shape."""
    result = {name: name for name in CANONICAL}
    for target, aliases in ALIASES.items():
        result.update({alias: target for alias in aliases})
    return result


def check() -> None:
    if set(ALIASES) != set(CANONICAL):
        raise SystemExit("ALIASES keys must match CANONICAL exactly")
    seen: dict[str, str] = {}
    for shape in CANONICAL:
        if shape in seen:
            raise SystemExit(f"duplicate canonical shape: {shape}")
        seen[shape] = shape
    for target, aliases in ALIASES.items():
        if target not in seen:
            raise SystemExit(f"alias target is not canonical: {target}")
        for alias in aliases:
            if alias in seen:
                raise SystemExit(f"duplicate cursor name: {alias}")
            seen[alias] = target
    missing = [name for name in PROTOCOL_SHAPES if name not in seen]
    if missing:
        raise SystemExit("protocol names not covered: " + ", ".join(missing))
    if LOGO_SHAPE not in CANONICAL:
        raise SystemExit(f"logo shape is not canonical: {LOGO_SHAPE}")
    if set(LOGO_HOTSPOTS) != set(SIZES):
        raise SystemExit("LOGO_HOTSPOTS must define exactly the configured SIZES")
    for size, (x, y) in LOGO_HOTSPOTS.items():
        if not (0 <= x < size and 0 <= y < size):
            raise SystemExit(f"logo hotspot out of range for {size}px: {(x, y)}")
    print(
        f"{len(CANONICAL)} canonical shapes, "
        f"{len(seen) - len(CANONICAL)} aliases, "
        f"{len(seen)} names total"
    )


if __name__ == "__main__":
    check()
