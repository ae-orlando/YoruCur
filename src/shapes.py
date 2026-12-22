#!/usr/bin/env python3
"""Shapes manifest for Yoru Cursor theme.

see README
"""

from __future__ import annotations

from enum import show_flag_values

DESIGN_SIZE = 24
SIZES = (24, 32, 48, 64, 96)

# Canonical shape -> hotspot in 24x24 shapes.
SHAPES: dict[str, tuple[float, float]] = {
    # Pointer & navigation
    "default": (3, 1),
    "context-menu": (5, 1),
    "help": (5, 1),
    "pointer": (10, 1),
    "progress": (5, 1),
    "wait": (12, 12),
    # Selection
    "cell": (12, 12),
    "crosshair": (12, 12),
    "text": (12, 12),
    "vertical-text": (12, 12),
    # Drag and drop
    "alias": (5, 1),
    "copy": (5, 1),
    "move": (12, 12),
    "not-allowed": (12, 12),
    "grab": (13, 7),
    "grabbing": (12, 6),
    # resize
    "ew-resize": (12, 12),
    "ns-resize": (12, 12),
    "nesw-resize": (12, 12),
    "nwse-resize": (12, 12),
    # zoome
    "zoom-in": (10, 10),
    "zoom-out": (10, 10),
}

# For the hyprland logo cursor pinter from src/logo
LOGO_SHAPES = frozenset({"default"})

# hotspots for logo PNGs
LOGO_HOTSPOTS = {
    24: (3, 1),
    32: (4, 1),
    48: (6, 1),
    64: (8, 2),
    96: (12, 4),
}

# Canonical shape
ALIASES: dict[str, tuple[str, ...]] = {
    "default": (
        "left_ptr",
        "arrow",
        "top_left_arrow",
        "right_ptr",
        "center_ptr",
        "wayland-cursor",
        "pencil",
        "draft",
        "draft_large",
        "draft_small",
        "dnd-none",
    ),
    "context-menu": ("menu",),
    "help": (
        "question_arrow",
        "quest",
        "whats_this",
        "left_ptr_help",
        "dnd-ask",
        "5c6cd98b3f3ebcb1f9c7f1c204630408",
        "d9ce0ab605698f320427677b458ad60b",
    ),
    "pointer": (
        "hand2",
        "pointer_hand",
        "hand",
        "9d800788f1b08800ae810202380a0822",
        "e29285e634086352946a0e7090d73106",
    ),
    "progress": (
        "left_ptr_watch",
        "half-busy",
        "00000000000000020006000e7e9ffc3f",
        "08e8e1c95fe2fc01f976f1e063a24ccd",
        "3ecb610c1bf2410f44200f48c40d3599",
    ),
    "wait": ("watch",),
    "cell": ("plus", "dotbox", "dot_box_mask", "draped_box", "target", "icon"),
    "crosshair": (
        "cross",
        "cross_reverse",
        "diamond_cross",
        "tcross",
        "color-picker",
        "X_cursor",
        "x-cursor",
        "pirate",
    ),
    "text": ("xterm", "ibeam"),
    "vertical-text": (),
    "alias": (
        "link",
        "dnd-link",
        "3085a0e285430894940527032f8b26df",
        "640fb0e74195791501fd1ed57b41487f",
        "a2a266d0498c3104214a47bd64ab0fc8",
    ),
    "copy": (
        "dnd-copy",
        "1081e37283d90000800003c07f3ef6bf",
        "6407b0e94181790501fd1e167b474872",
        "b66166c04f8c3109214a4fbd64a50fc8",
    ),
    "move": (
        "fleur",
        "size_all",
        "all-scroll",
        "pointer-move",
        "dnd-move",
        "all-resize",
        "4498f0e0c1937ffe01fd06f973665830",
        "9081237383d90e509aa00f00170e968f",
    ),
    "not-allowed": (
        "crossed_circle",
        "forbidden",
        "circle",
        "no-drop",
        "dnd_no_drop",
        "03b6e0fcb3499374a867c041f52298f0",
    ),
    "grab": ("hand1", "openhand"),
    "grabbing": (
        "closedhand",
        "fcf21c00b30f7e3f83fe0dfd12e71cff",
    ),
    "ew-resize": (
        "sb_h_double_arrow",
        "h_double_arrow",
        "size_hor",
        "size-hor",
        "split_h",
        "col-resize",
        "e-resize",
        "w-resize",
        "left_side",
        "right_side",
        "left_tee",
        "right_tee",
        "sb_left_arrow",
        "sb_right_arrow",
        "left-arrow",
        "right-arrow",
        "028006030e0e7ebffc7f7070c0600140",
        "14fef782d02440884392942c1120523",
    ),
    "ns-resize": (
        "sb_v_double_arrow",
        "v_double_arrow",
        "double_arrow",
        "size_ver",
        "size-ver",
        "split_v",
        "row-resize",
        "n-resize",
        "s-resize",
        "top_side",
        "bottom_side",
        "top_tee",
        "bottom_tee",
        "sb_up_arrow",
        "sb_down_arrow",
        "up-arrow",
        "down-arrow",
        "00008160000006810000408080010102",
        "2870a09082c103050810ffdffffe0204",
    ),
    "nesw-resize": (
        "fd_double_arrow",
        "size_bdiag",
        "ne-resize",
        "sw-resize",
        "top_right_corner",
        "bottom_left_corner",
        "ur_angle",
        "ll_angle",
        "fcf1c3c7cd4491d801f1e1c78f100000",
    ),
    "nwse-resize": (
        "bd_double_arrow",
        "size_fdiag",
        "nw-resize",
        "se-resize",
        "top_left_corner",
        "bottom_right_corner",
        "ul_angle",
        "lr_angle",
        "c7088f0f3e6c8088236ef8e1e3e70000",
    ),
    "zoom-in": (),
    "zoom-out": (),
}

# hyprland cursor-shape-v1 protocol names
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
    """Returns the canonical shape that owns *name*, or None."""
    if name in SHAPES:
        return name
    for target, aliases in ALIASES.items():
        if name in aliases:
            return target
    return None


def name_map() -> dict[str, str]:
    """Returns every cursor name -> canonical shape."""
    result = {name: name for name in SHAPES}

    for target, aliases in ALIASES.items():
        result.update({alias: target for alias in aliases})
    return result


def check() -> None:
    seen: dict[str, str] = {name: name for name in SHAPES}
    for target, aliases in ALIASES.items():
        if target not in SHAPES:
            raise SystemExit(f"alias target is not canonical: {target}")
        for alias in aliases:
            if alias in seen:
                raise SystemExit(f"duplicate cursor name: {alias}")
            seen[alias] = target
    missing = [name for name in PROTOCOL_SHAPES if name not in seen]
    if missing:
        raise SystemExit("protocol names not covered: " + ", ".join(missing))
    for name, (x, y) in SHAPES.items():
        if not (0 <= x < DESIGN_SIZE and 0 <= y < DESIGN_SIZE):
            raise SystemExit(f"hotspot out of range for {name}: {(x, y)}")
    print(
        f"{len(SHAPES)} canonical shapes, "
        f"{len(seen) - len(SHAPES)} aliases, "
        f"{len(seen)} names total"
    )


if __name__ == "__main__":
    check()
