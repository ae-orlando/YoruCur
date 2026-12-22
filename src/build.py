#!/usr/bin/env python3
"""Build the Yoru Cursor theme from Bibata shapes and the Hyprland logo.

Extracts Bibata Modern Classic cursors, recolors them to the Yoru gradient,
compiles XCursor files with xcursorgen, and compiles matching HyprCursor
files with hyprcursor-util.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT_DIR = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from shapes import (  # noqa: E402
    ALIASES,
    CANONICAL,
    LOGO_HOTSPOTS,
    LOGO_SHAPE,
    SIZES,
    check,
)

DEFAULT_BIBATA_DIR = Path("/usr/share/icons/Bibata-Modern-Classic/cursors")
DEFAULT_OUTPUT = ROOT_DIR / "dist" / "yoru_cursor_theme"
LOGO_DIR = ROOT_DIR / "src" / "logo"
THEME_SRC_DIR = ROOT_DIR / "src" / "theme"
LICENSE_GPL = ROOT_DIR / "src" / "bibata" / "LICENSE"
LICENSE_LOGO = LOGO_DIR / "LICENSE"

# Yoru logo gradient endpoints.
GRADIENT_TOP = np.array([0, 207, 191], dtype=np.float32)
GRADIENT_BOTTOM = np.array([0, 153, 226], dtype=np.float32)
WHITE = np.array([255, 255, 255], dtype=np.float32)
GRAY_CHROMA_THRESHOLD = 22.0

# Bibata spinner slice colors -> Yoru accent tones.
SPINNER_ANCHORS = (
    (np.array([40, 128, 174], dtype=np.float32), np.array([125, 211, 252], dtype=np.float32)),
    (np.array([101, 149, 52], dtype=np.float32), np.array([34, 211, 238], dtype=np.float32)),
    (np.array([202, 147, 15], dtype=np.float32), np.array([0, 207, 191], dtype=np.float32)),
    (np.array([192, 64, 29], dtype=np.float32), np.array([0, 102, 168], dtype=np.float32)),
)
SPINNER_SHAPES = frozenset({"wait", "left_ptr_watch"})
EXTRA_ALIASES = {"all-resize"}

# One entry parsed from an xcur2png xcursorgen config.
XCursorEntry = tuple[int, int, int, Path, str]


class BuildError(SystemExit):
    pass


def run(cmd: list[str], *, cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    proc = subprocess.run(cmd, cwd=cwd, text=True, capture_output=True)
    if proc.returncode != 0:
        raise BuildError(
            f"command failed ({proc.returncode}): {' '.join(cmd)}\n"
            f"{proc.stdout}{proc.stderr}"
        )
    return proc


def require_tools() -> None:
    missing = [tool for tool in ("xcur2png", "xcursorgen", "hyprcursor-util")
               if shutil.which(tool) is None]
    if missing:
        raise BuildError("missing required tools: " + ", ".join(missing))


def verify_bibata_dir(bibata_dir: Path) -> None:
    if not bibata_dir.is_dir():
        raise BuildError(
            f"Bibata cursors not found at {bibata_dir}\n"
            "Install bibata-cursor-theme-bin or pass --bibata-dir."
        )
    actual_canonical = {
        p.name for p in bibata_dir.iterdir() if p.is_file() and not p.is_symlink()
    }
    expected_canonical = set(CANONICAL)
    if actual_canonical != expected_canonical:
        missing = sorted(expected_canonical - actual_canonical)
        extra = sorted(actual_canonical - expected_canonical)
        raise BuildError(
            f"Bibata canonical shape mismatch at {bibata_dir}\n"
            f"missing: {missing}\nextra: {extra}"
        )

    actual_aliases: dict[str, str] = {}
    for p in bibata_dir.iterdir():
        if p.is_symlink():
            target = os.readlink(p)
            while target.startswith("./"):
                target = target[2:]
            actual_aliases[p.name] = target
    expected_aliases = {
        alias: canonical
        for canonical, aliases in ALIASES.items()
        for alias in aliases
        if alias not in EXTRA_ALIASES
    }
    if actual_aliases != expected_aliases:
        missing = sorted(set(expected_aliases) - set(actual_aliases))
        extra = sorted(set(actual_aliases) - set(expected_aliases))
        wrong = sorted(
            alias for alias in set(actual_aliases) & set(expected_aliases)
            if actual_aliases[alias] != expected_aliases[alias]
        )
        raise BuildError(
            f"Bibata alias mismatch at {bibata_dir}\n"
            f"missing: {missing}\nextra: {extra}\nwrong targets: {wrong}"
        )


def yoru_gradient(height: int, width: int) -> np.ndarray:
    t = np.linspace(0.0, 1.0, height, dtype=np.float32)
    rows = GRADIENT_TOP[None, :] * (1.0 - t[:, None]) + GRADIENT_BOTTOM[None, :] * t[:, None]
    return np.broadcast_to(rows[:, None, :], (height, width, 3)).astype(np.float32)


def recolor_image(image: Image.Image, *, spinner: bool) -> Image.Image:
    arr = np.asarray(image.convert("RGBA"), dtype=np.float32)
    height, width = arr.shape[:2]
    rgb = arr[..., :3]
    gradient = yoru_gradient(height, width)

    chroma = rgb.max(axis=2) - rgb.min(axis=2)
    lum = (
        0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2]
    ) / 255.0

    gray = chroma < GRAY_CHROMA_THRESHOLD
    out = np.empty_like(rgb)
    lum_gray = lum[..., None]
    out[gray] = (gradient * (1.0 - lum_gray) + WHITE * lum_gray)[gray]

    colored = ~gray
    if colored.any():
        pixels = rgb[colored]
        if not spinner:
            out[colored] = gradient[colored]
        else:
            best_dist = np.full(len(pixels), np.inf, dtype=np.float32)
            best_rgb = np.zeros_like(pixels)
            for anchor, target in SPINNER_ANCHORS:
                vec = WHITE - anchor
                blend = np.clip(((pixels - anchor) @ vec) / (vec @ vec), 0.0, 1.0)
                projected = anchor[None, :] + blend[:, None] * vec[None, :]
                dist = np.linalg.norm(pixels - projected, axis=1)
                mapped = target[None, :] * (1.0 - blend[:, None]) + WHITE[None, :] * blend[:, None]
                better = dist < best_dist
                best_dist[better] = dist[better]
                best_rgb[better] = mapped[better]
            out[colored] = best_rgb

    result = np.empty((height, width, 4), dtype=np.uint8)
    result[..., :3] = np.clip(np.rint(out), 0, 255).astype(np.uint8)
    result[..., 3] = np.clip(np.rint(arr[..., 3]), 0, 255).astype(np.uint8)
    return Image.fromarray(result, "RGBA")


def parse_xcur2png_conf(conf_path: Path, work_dir: Path) -> list[XCursorEntry]:
    entries: list[XCursorEntry] = []
    for raw in conf_path.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) not in (4, 5):
            raise BuildError(f"unexpected xcur2png config line: {raw!r}")
        size, xhot, yhot = (int(part) for part in parts[:3])
        png = Path(parts[3])
        if not png.is_absolute():
            png = (work_dir / png).resolve()
        delay = parts[4] if len(parts) == 5 else "0"
        if not png.is_file():
            raise BuildError(f"xcur2png did not produce expected image: {png}")
        entries.append((size, xhot, yhot, png, delay))
    if not entries:
        raise BuildError(f"empty xcur2png config: {conf_path}")
    return entries


def extract_bibata_shape(
    shape: str, bibata_dir: Path, work_dir: Path
) -> list[XCursorEntry]:
    shape_work = work_dir / "extracted" / shape
    png_dir = shape_work / "png"
    png_dir.mkdir(parents=True, exist_ok=True)
    conf_path = shape_work / f"{shape}.conf"
    run([
        "xcur2png",
        "-q",
        "-d", str(png_dir),
        str(bibata_dir / shape),
        "-c", str(conf_path),
    ])
    entries = parse_xcur2png_conf(conf_path, shape_work)
    selected = [entry for entry in entries if entry[0] in SIZES]
    if {entry[0] for entry in selected} != set(SIZES):
        raise BuildError(f"{shape}: xcur2png output does not contain all sizes {SIZES}")
    counts = {size: sum(1 for entry in selected if entry[0] == size) for size in SIZES}
    if len(set(counts.values())) != 1:
        raise BuildError(f"{shape}: uneven frame counts per size: {counts}")
    return selected


def build_bibata_shape(
    shape: str, bibata_dir: Path, cursors_dir: Path, work_dir: Path
) -> int:
    entries = extract_bibata_shape(shape, bibata_dir, work_dir)
    spinner = shape in SPINNER_SHAPES
    recolored_dir = work_dir / "recolored" / shape
    recolored_dir.mkdir(parents=True, exist_ok=True)

    config_lines = ["#size\txhot\tyhot\tPath to PNG image\tdelay"]
    for index, (size, xhot, yhot, png, delay) in enumerate(entries):
        image = Image.open(png)
        output_png = recolored_dir / f"{shape}_{index:03d}.png"
        recolor_image(image, spinner=spinner).save(output_png, format="PNG")
        config_lines.append(f"{size}\t{xhot}\t{yhot}\t{output_png}\t{delay}")

    conf_path = work_dir / "conf" / f"{shape}.conf"
    conf_path.parent.mkdir(parents=True, exist_ok=True)
    conf_path.write_text("\n".join(config_lines) + "\n")
    run(["xcursorgen", str(conf_path), str(cursors_dir / shape)])
    return len(entries)


def build_logo_shape(cursors_dir: Path, work_dir: Path) -> None:
    config_lines = []
    for size in SIZES:
        png = (LOGO_DIR / f"hyprland_logo_cursor{size}.png").resolve()
        if not png.is_file():
            raise BuildError(f"missing logo source image: {png}")
        xhot, yhot = LOGO_HOTSPOTS[size]
        config_lines.append(f"{size} {xhot} {yhot} {png} 50")
    conf_path = work_dir / "conf" / f"{LOGO_SHAPE}.conf"
    conf_path.parent.mkdir(parents=True, exist_ok=True)
    conf_path.write_text("\n".join(config_lines) + "\n")
    run(["xcursorgen", str(conf_path), str(cursors_dir / LOGO_SHAPE)])


def create_aliases(cursors_dir: Path) -> int:
    count = 0
    for canonical, aliases in ALIASES.items():
        for alias in aliases:
            link = cursors_dir / alias
            if link.exists() or link.is_symlink():
                raise BuildError(f"alias would overwrite existing cursor: {alias}")
            link.symlink_to(canonical)
            count += 1
    return count


def copy_theme_metadata(output_dir: Path) -> None:
    for name in ("index.theme", "cursor.theme", "manifest.hl", "README.md"):
        source = THEME_SRC_DIR / name
        if not source.is_file():
            raise BuildError(f"missing theme metadata file: {source}")
        shutil.copy2(source, output_dir / name)
    shutil.copy2(LICENSE_GPL, output_dir / "LICENSE")
    shutil.copy2(LICENSE_LOGO, output_dir / "LICENSE.logo")


def build_hyprcursor(output_dir: Path, work_dir: Path) -> int:
    extract_root = work_dir / "hyprcursor-extract"
    extract_root.mkdir(parents=True, exist_ok=True)
    run(["hyprcursor-util", "--extract", str(output_dir), "-o", str(extract_root)])
    extracted_dirs = [p for p in extract_root.iterdir() if p.is_dir()]
    if len(extracted_dirs) != 1:
        raise BuildError(f"unexpected hyprcursor-util extract output: {extracted_dirs}")
    extracted_dir = extracted_dirs[0]
    if not (extracted_dir / "hyprcursors").is_dir():
        raise BuildError(f"no hyprcursors directory in extracted output: {extracted_dir}")

    shutil.copy2(THEME_SRC_DIR / "manifest.hl", extracted_dir / "manifest.hl")

    compile_root = work_dir / "hyprcursor-compile"
    compile_root.mkdir(parents=True, exist_ok=True)
    run(["hyprcursor-util", "--create", str(extracted_dir), "-o", str(compile_root)])
    compiled_themes = [p for p in compile_root.iterdir() if p.is_dir()]
    if len(compiled_themes) != 1:
        raise BuildError(f"unexpected hyprcursor-util create output: {compiled_themes}")
    compiled_cursors = compiled_themes[0] / "hyprcursors"
    if not compiled_cursors.is_dir():
        raise BuildError(f"no compiled hyprcursors directory in {compiled_themes[0]}")

    hypr_dir = output_dir / "hyprcursors"
    if hypr_dir.exists():
        shutil.rmtree(hypr_dir)
    shutil.copytree(compiled_cursors, hypr_dir)
    hlcs = sorted(hypr_dir.glob("*.hlc"))
    if len(hlcs) != len(CANONICAL):
        raise BuildError(f"expected {len(CANONICAL)} .hlc files, found {len(hlcs)}")
    expected_stems = set(CANONICAL)
    actual_stems = {path.stem for path in hlcs}
    if actual_stems != expected_stems:
        raise BuildError(
            "HyprCursor shape mismatch: "
            f"missing {sorted(expected_stems - actual_stems)}, "
            f"extra {sorted(actual_stems - expected_stems)}"
        )
    return len(hlcs)


def validate_output(output_dir: Path) -> None:
    cursors_dir = output_dir / "cursors"
    regular = {p.name for p in cursors_dir.iterdir() if p.is_file() and not p.is_symlink()}
    links = {p.name: os.readlink(p) for p in cursors_dir.iterdir() if p.is_symlink()}
    if regular != set(CANONICAL):
        raise BuildError("built XCursor canonical files do not match manifest")
    expected_links = {alias: canonical for canonical, aliases in ALIASES.items() for alias in aliases}
    if links != expected_links:
        raise BuildError("built XCursor aliases do not match manifest")
    for name in ("index.theme", "cursor.theme", "manifest.hl", "README.md", "LICENSE", "LICENSE.logo"):
        if not (output_dir / name).is_file():
            raise BuildError(f"missing output file: {name}")
    for required in ("hyprcursors",):
        if not (output_dir / required).is_dir():
            raise BuildError(f"missing output directory: {required}")


def build(bibata_dir: Path, output_dir: Path) -> None:
    check()
    require_tools()
    verify_bibata_dir(bibata_dir)

    if output_dir.exists():
        if output_dir.resolve() in (Path("/"), ROOT_DIR, ROOT_DIR / "src"):
            raise BuildError(f"refusing to remove output directory: {output_dir}")
        shutil.rmtree(output_dir)
    cursors_dir = output_dir / "cursors"
    cursors_dir.mkdir(parents=True)
    (output_dir / "hyprcursors").mkdir()

    with tempfile.TemporaryDirectory(prefix="yorucur-build-") as tmp:
        work_dir = Path(tmp)
        total_images = 0
        for shape in CANONICAL:
            if shape == LOGO_SHAPE:
                build_logo_shape(cursors_dir, work_dir)
            else:
                total_images += build_bibata_shape(shape, bibata_dir, cursors_dir, work_dir)
        alias_count = create_aliases(cursors_dir)
        copy_theme_metadata(output_dir)
        hlc_count = build_hyprcursor(output_dir, work_dir)
    validate_output(output_dir)

    print(
        f"Built {output_dir}: {len(CANONICAL)} canonical shapes, "
        f"{alias_count} aliases, {total_images} recolored images, "
        f"{hlc_count} HyprCursor files."
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--bibata-dir",
        type=Path,
        default=DEFAULT_BIBATA_DIR,
        help=f"Bibata Modern Classic cursors directory (default: {DEFAULT_BIBATA_DIR})",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"theme output directory (default: {DEFAULT_OUTPUT})",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    build(args.bibata_dir, args.output)


if __name__ == "__main__":
    main()
