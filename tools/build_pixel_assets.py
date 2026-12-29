#!/usr/bin/env python3
"""Build the original pixel-art SVG assets for Pardofel1s/Pardofel1s.

Zero third-party dependencies. Every shape is drawn as integer pixel rectangles
so the SVGs stay crisp inside GitHub READMEs and do not depend on web fonts.
"""

from __future__ import annotations

import html
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

# ---------------------------------------------------------------------------
# 5x7 pixel font
# ---------------------------------------------------------------------------

FONT: dict[str, list[str]] = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".###."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "J": ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "#.#.#", ".#.#."],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "0": [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "3": ["####.", "....#", "....#", ".###.", "....#", "....#", "####."],
    "4": ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": [".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."],
    " ": [".....", ".....", ".....", ".....", ".....", ".....", "....."],
    ".": [".....", ".....", ".....", ".....", ".....", ".##..", ".##.."],
    ",": [".....", ".....", ".....", ".....", ".##..", "..#..", ".#..."],
    ":": [".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."],
    ";": [".....", ".##..", ".##..", ".....", ".##..", "..#..", ".#..."],
    "'": [".##..", "..#..", ".#...", ".....", ".....", ".....", "....."],
    '"': [".#.#.", ".#.#.", ".....", ".....", ".....", ".....", "....."],
    "-": [".....", ".....", ".....", ".###.", ".....", ".....", "....."],
    "+": [".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."],
    "!": ["..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."],
    "?": [".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."],
    "/": ["....#", "...#.", "...#.", "..#..", ".#...", ".#...", "#...."],
    ">": ["#....", ".#...", "..#..", "...#.", "..#..", ".#...", "#...."],
    "<": ["....#", "...#.", "..#..", ".#...", "..#..", "...#.", "....#"],
    "@": [".###.", "#...#", "#.###", "#.#.#", "#.###", "#....", ".###."],
    "&": [".##..", "#..#.", "#.#..", ".#...", "#.#.#", "#..#.", ".##.#"],
    "%": ["##..#", "##.#.", "...#.", "..#..", ".#...", ".#.##", "#..##"],
    "*": [".....", "..#..", "#.#.#", ".###.", "#.#.#", "..#..", "....."],
    "·": [".....", ".....", ".....", "..#..", ".....", ".....", "....."],
    "|": ["..#..", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "=": [".....", ".....", "#####", ".....", "#####", ".....", "....."],
    "_": [".....", ".....", ".....", ".....", ".....", ".....", "#####"],
}


class Grid:
    """A low-resolution pixel canvas. Coordinates are inclusive unless noted."""

    def __init__(self, width: int, height: int, fill: str | None = None):
        self.width = width
        self.height = height
        self.cells: list[list[str | None]] = [
            [fill for _ in range(width)] for _ in range(height)
        ]

    def set(self, x: int, y: int, color: str | None) -> None:
        if 0 <= x < self.width and 0 <= y < self.height:
            self.cells[y][x] = color

    def get(self, x: int, y: int) -> str | None:
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.cells[y][x]
        return None

    def rect(self, x: int, y: int, w: int, h: int, color: str | None) -> None:
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.set(xx, yy, color)

    def hline(self, y: int, x0: int, x1: int, color: str | None) -> None:
        if x0 > x1:
            x0, x1 = x1, x0
        for x in range(x0, x1 + 1):
            self.set(x, y, color)

    def vline(self, x: int, y0: int, y1: int, color: str | None) -> None:
        if y0 > y1:
            y0, y1 = y1, y0
        for y in range(y0, y1 + 1):
            self.set(x, y, color)

    def diamond(self, cx: int, cy: int, radius: int, color: str | None) -> None:
        for dy in range(-radius, radius + 1):
            for dx in range(-radius, radius + 1):
                if abs(dx) + abs(dy) <= radius:
                    self.set(cx + dx, cy + dy, color)


def text_width(text: str, scale: int = 1, spacing: int = 1) -> int:
    if not text:
        return 0
    return len(text) * (5 + spacing) * scale - spacing * scale


def draw_text(
    grid: Grid,
    text: str,
    x: int,
    y: int,
    scale: int = 1,
    color: str | tuple[str, ...] = "#ffffff",
    *,
    spacing: int = 1,
    align: str = "left",
    outline: str | None = None,
    outline_ring: int = 1,
    shadow: str | None = None,
    shadow_offset: tuple[int, int] = (1, 1),
) -> int:
    """Draw pixel text. `color` may be a tuple of 7 colours, one per glyph row."""

    text = text.upper()
    width = text_width(text, scale, spacing)
    if align == "center":
        x -= width // 2
    elif align == "right":
        x -= width
    colors = (color,) if isinstance(color, str) else color
    assert len(colors) == 7

    def raw(ox: int, oy: int, col: str | tuple[str, ...]) -> None:
        cx = x + ox
        for ch in text:
            glyph = FONT.get(ch, FONT["?"])
            for gy, row in enumerate(glyph):
                row_color = col if isinstance(col, str) else col[gy]
                for gx, bit in enumerate(row):
                    if bit == "#":
                        grid.rect(
                            cx + gx * scale,
                            y + oy + gy * scale,
                            scale,
                            scale,
                            row_color,
                        )
            cx += (5 + spacing) * scale

    if outline:
        ring = [
            (dx, dy)
            for dy in range(-outline_ring, outline_ring + 1)
            for dx in range(-outline_ring, outline_ring + 1)
            if (dx, dy) != (0, 0)
        ]
        for dx, dy in ring:
            raw(dx, dy, outline)
    if shadow:
        raw(shadow_offset[0], shadow_offset[1], shadow)
    raw(0, 0, colors)
    return width


def grid_to_rects(grid: Grid) -> list[str]:
    """Run-length encode rows, merging matching runs vertically."""

    rects: list[list[int | str]] = []
    last_row: dict[tuple[int, int, str], int] = {}
    for y in range(grid.height):
        cur: dict[tuple[int, int, str], int] = {}
        x = 0
        while x < grid.width:
            col = grid.cells[y][x]
            if col is None:
                x += 1
                continue
            start = x
            while x < grid.width and grid.cells[y][x] == col:
                x += 1
            key = (start, x - start, col)
            idx = last_row.get(key)
            if idx is not None and rects[idx][1] + rects[idx][3] == y:  # type: ignore[operator]
                rects[idx][3] = rects[idx][3] + 1  # type: ignore[operator]
            else:
                idx = len(rects)
                rects.append([start, y, x - start, 1, col])
            cur[key] = idx
        last_row = cur
    return [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>'
        for x, y, w, h, fill in rects
        if fill is not None
    ]


def svg_document(
    width: int,
    height: int,
    scale: int,
    body: list[str],
    title: str,
    desc: str,
) -> str:
    return "\n".join(
        [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width * scale}" height="{height * scale}" '
            f'viewBox="0 0 {width} {height}" shape-rendering="crispEdges" role="img" '
            'aria-labelledby="svg-title svg-desc">',
            f'  <title id="svg-title">{html.escape(title)}</title>',
            f'  <desc id="svg-desc">{html.escape(desc)}</desc>',
            *["  " + line for line in body],
            "</svg>",
            "",
        ]
    )


# ---------------------------------------------------------------------------
# Hero banner
# ---------------------------------------------------------------------------

BANNER_W, BANNER_H, BANNER_SCALE = 320, 112, 5

SKY_STOPS = [
    (0, "#050814"),
    (24, "#090d26"),
    (46, "#11173c"),
    (66, "#1c2354"),
    (82, "#332b67"),
    (94, "#563a70"),
    (104, "#6d4169"),
]

BAYER4 = [
    [0, 8, 2, 10],
    [12, 4, 14, 6],
    [3, 11, 1, 9],
    [15, 7, 13, 5],
]


def hex_to_rgb(color: str) -> tuple[int, int, int]:
    color = color.lstrip("#")
    return int(color[0:2], 16), int(color[2:4], 16), int(color[4:6], 16)


def rgb_to_hex(rgb: tuple[float, float, float]) -> str:
    return "#%02x%02x%02x" % tuple(max(0, min(255, round(v))) for v in rgb)


def mix(c1: str, c2: str, t: float) -> str:
    a, b = hex_to_rgb(c1), hex_to_rgb(c2)
    return rgb_to_hex(tuple(a[i] + (b[i] - a[i]) * t for i in range(3)))


def sky_color(x: int, y: int) -> str:
    for i in range(len(SKY_STOPS) - 1):
        y0, c0 = SKY_STOPS[i]
        y1, c1 = SKY_STOPS[i + 1]
        if y0 <= y < y1:
            t = (y - y0) / (y1 - y0)
            threshold = (BAYER4[y % 4][x % 4] + 0.5) / 16.0
            return c1 if t > threshold else c0
    return SKY_STOPS[-1][1]


def draw_background(grid: Grid) -> None:
    for y in range(grid.height):
        for x in range(grid.width):
            grid.set(x, y, sky_color(x, y))


def draw_moon(grid: Grid, cx: int = 91, cy: int = 28, r: int = 11) -> None:
    # Dithered halo
    for y in range(cy - r - 6, cy + r + 7):
        for x in range(cx - r - 6, cx + r + 7):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if r + 0.4 <= d <= r + 2.6:
                if (x + y) % 2 == 0:
                    grid.set(x, y, mix(sky_color(x, y), "#8b78c8", 0.22))
            elif r + 2.6 < d <= r + 4.2:
                if (x % 2 == 0) and (y % 2 == 0):
                    grid.set(x, y, mix(sky_color(x, y), "#7566b5", 0.16))
            elif r + 4.2 < d <= r + 5.6:
                if (x + y) % 3 == 0 and x % 2 == 0:
                    grid.set(x, y, mix(sky_color(x, y), "#665aa5", 0.10))

    # Moon body
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if d <= r:
                col = "#ffe9ae"
                # rim shading on lower-right and soft highlight on upper-left
                dx, dy = x - cx, y - cy
                if d > r - 1.25 and (dx * 0.65 + dy * 0.75) > 1.0:
                    col = "#dca962"
                elif d > r - 1.25 and (dx * 0.65 + dy * 0.75) < -3.0:
                    col = "#fff5d4"
                grid.set(x, y, col)

    # Craters (subtle warm tones)
    craters = [
        (-4, -4, 2, "#e7c27d"),
        (3, -5, 1, "#e5bd78"),
        (4, 2, 2, "#dfb36c"),
        (-3, 4, 2, "#e3ba75"),
        (0, 0, 1, "#e8c581"),
        (-6, 1, 1, "#e5bd78"),
    ]
    for dx, dy, cr, col in craters:
        for y in range(cy + dy - cr, cy + dy + cr + 1):
            for x in range(cx + dx - cr, cx + dx + cr + 1):
                if (x - cx - dx) ** 2 + (y - cy - dy) ** 2 <= cr * cr + 0.4:
                    if ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5 <= r - 1.4:
                        grid.set(x, y, col)
        if cr >= 2:
            grid.set(cx + dx + 1, cy + dy + 1, "#d3a15c")


def draw_mountains(grid: Grid) -> None:
    far_peaks = [
        (6, 71, 0.56),
        (31, 79, 0.46),
        (56, 72, 0.50),
        (116, 79, 0.52),
        (149, 75, 0.47),
        (183, 82, 0.54),
        (228, 78, 0.48),
        (272, 74, 0.46),
        (308, 80, 0.58),
    ]
    far_base = 95
    far_fill = "#181b45"
    snow_hi = "#6872ab"
    snow_lo = "#4b568e"
    for x in range(BANNER_W):
        top = far_base
        peak_y = far_base
        for px, py, slope in far_peaks:
            val = py + abs(x - px) * slope
            if val < top:
                top = int(round(val))
                peak_y = py
        if top >= far_base:
            continue
        snow_depth = 0
        if top < 86:
            snow_depth = max(0, 3 - abs(x % 7 - 3) // 2)
        for y in range(top, far_base + 1):
            if y == far_base:
                col = "#151840"
            elif y - top <= snow_depth:
                left_face = top < peak_y + 4 and (x <= next((px for px, py, _ in far_peaks if abs(x - px) <= 1), x))
                col = snow_hi if (x + y) % 5 != 0 else snow_lo
            else:
                col = far_fill
            grid.set(x, y, col)

    near_peaks = [
        (18, 86, 0.48),
        (48, 83, 0.50),
        (90, 88, 0.42),
        (130, 84, 0.52),
        (168, 88, 0.44),
        (212, 84, 0.48),
        (254, 88, 0.42),
        (296, 85, 0.50),
    ]
    near_base = 96
    for x in range(BANNER_W):
        top = near_base
        for px, py, slope in near_peaks:
            val = py + abs(x - px) * slope
            if val < top:
                top = int(round(val))
        for y in range(top, near_base):
            if y == top:
                col = "#222750"
            elif y == top + 1:
                col = "#1a1e44"
            else:
                col = "#10132e"
            grid.set(x, y, col)


def draw_castle(grid: Grid) -> None:
    wall = "#0c1027"
    wall_hi = "#1b2144"
    wall_lo = "#070916"
    roof = "#272956"
    roof_hi = "#414482"
    roof_lo = "#171a3d"
    roof2 = "#30265f"
    roof2_hi = "#57458f"
    pole = "#d2a251"
    flag = "#b92b44"
    flag_hi = "#ef5160"
    window = "#ffcf62"
    window_hi = "#ffe89a"
    window_glow = "#9b6c2e"

    def tower_body(x0: int, x1: int, y0: int, y1: int, base: str = wall) -> None:
        grid.rect(x0, y0, x1 - x0 + 1, y1 - y0 + 1, base)
        grid.vline(x0, y0, y1, wall_hi)
        grid.vline(x1, y0, y1, wall_lo)
        # stone flecks
        for yy in range(y0 + 3, y1, 6):
            grid.set(x0 + 2, yy, wall_hi)
            grid.set(x1 - 2, yy + 2, wall_lo)

    def roof_triangle(apex_x: int, apex_y: int, half: int, base_y: int, base: str, hi: str, lo: str) -> None:
        for y in range(apex_y, base_y + 1):
            t = (y - apex_y) / max(1, base_y - apex_y)
            h = round(half * t)
            for x in range(apex_x - h, apex_x + h + 1):
                if x < apex_x - h + 1:
                    col = hi
                elif x > apex_x + h - 1:
                    col = lo
                else:
                    col = base
                grid.set(x, y, col)
        # roof shingle accents
        for y in range(apex_y + 3, base_y, 3):
            t = (y - apex_y) / max(1, base_y - apex_y)
            h = round(half * t)
            if h > 2:
                grid.set(apex_x - h // 2, y, hi)
                grid.set(apex_x + max(1, h // 2), y, lo)

    # Back wall and side crenellations
    grid.rect(80, 83, 23, 15, wall_lo)
    for bx in (81, 84, 97, 100):
        grid.rect(bx, 80, 2, 3, wall_lo)
        grid.set(bx, 80, wall_hi)

    # Left tower
    tower_body(72, 80, 68, 97)
    roof_triangle(76, 56, 7, 67, roof, roof_hi, roof_lo)
    grid.rect(72, 67, 9, 1, wall_lo)
    # Right tower
    tower_body(102, 109, 72, 97, "#0b0f25")
    roof_triangle(105, 61, 6, 71, roof2, roof2_hi, "#1d173f")
    grid.rect(102, 71, 8, 1, roof_lo)

    # Central keep
    tower_body(84, 99, 71, 97)
    for bx in (84, 87, 90, 93, 96):
        grid.rect(bx, 67, 2, 4, wall)
        grid.set(bx, 67, wall_hi)
    # Spire body and roof
    tower_body(88, 95, 61, 97, "#0d1129")
    roof_triangle(91, 46, 8, 61, roof, roof_hi, roof_lo)
    grid.hline(61, 87, 96, wall_lo)

    # Flagpole + waving crimson pennant
    grid.vline(91, 39, 46, pole)
    grid.set(91, 39, "#ffe08a")
    grid.hline(41, 92, 99, flag)
    grid.hline(42, 92, 99, flag_hi)
    grid.hline(43, 92, 98, flag)
    grid.hline(44, 92, 96, flag)
    grid.set(99, 41, flag_hi)
    grid.set(92, 42, flag_hi)

    # Windows + halos
    def glow_window(x: int, y: int, w: int, h: int, pointed: bool = False) -> None:
        # dim pixels around the window give a readable glow on the dark stone
        for yy in range(y - 1, y + h + 1):
            for xx in range(x - 1, x + w + 1):
                if grid.get(xx, yy) in (wall, wall_hi, wall_lo, "#0b0f25", "#0d1129"):
                    grid.set(xx, yy, window_glow)
        grid.rect(x, y, w, h, window)
        grid.vline(x, y, y + h - 1, window_hi)
        if w >= 2:
            grid.hline(y + h - 1, x, x + w - 1, "#d99a43")
        if pointed:
            grid.set(x, y - 1, window_glow)

    glow_window(90, 65, 2, 4, pointed=True)
    glow_window(86, 75, 2, 5, pointed=True)
    glow_window(96, 75, 2, 5, pointed=True)
    glow_window(75, 74, 2, 5, pointed=True)
    glow_window(104, 77, 2, 5, pointed=True)

    # Small shield banner hanging above the gate
    grid.rect(89, 72, 4, 6, "#7f1f35")
    grid.rect(89, 72, 4, 1, "#e0aa4f")
    grid.set(90, 74, "#ffd76a")
    grid.set(91, 74, "#ffd76a")
    grid.set(90, 75, "#ffd76a")
    grid.set(91, 75, "#ffd76a")
    grid.set(89, 78, wall_lo)
    grid.set(92, 78, wall_lo)

    # Gate
    grid.rect(89, 90, 5, 8, "#060713")
    grid.rect(90, 88, 3, 2, "#060713")
    grid.set(90, 90, "#272a4d")
    grid.set(92, 90, "#272a4d")
    # Tiny steps in front
    grid.hline(97, 88, 94, "#252b4b")
    grid.hline(98, 87, 95, "#1b203c")

    # Battlements accents on the central keep
    for bx in (84, 87, 90, 93, 96):
        grid.set(bx + 1, 67, wall_lo)
        grid.set(bx, 70, wall_hi)


def draw_ground(grid: Grid) -> None:
    # base earth
    grid.rect(0, 96, BANNER_W, BANNER_H - 96, "#0c1120")
    # grass ridge line
    for x in range(BANNER_W):
        top = 96 - ((x * 7 + 3) % 5 == 0) - ((x * 11 + 1) % 17 == 0)
        for y in range(96, 103):
            if y < top:
                continue
            if y <= 99:
                col = "#17352e" if (x + y) % 3 else "#214a3b"
            else:
                col = "#0d1922" if (x + y) % 2 else "#0b141d"
            grid.set(x, y, col)
    # occasional grass tufts
    for tx in (4, 15, 29, 44, 60, 71, 86, 111, 128, 150, 177, 199, 223, 246, 271, 294, 313):
        grid.set(tx, 95, "#2b5f4a")
        grid.set(tx + 1, 94, "#3a7759")
        grid.set(tx + 2, 95, "#1e473a")
    # Cobblestone lower band
    for y in range(102, BANNER_H):
        row = y - 102
        for x in range(BANNER_W):
            band = row // 4
            local_y = row % 4
            offset = (band % 2) * 5
            local_x = (x + offset) % 11
            if local_y == 3 or local_x == 10:
                col = "#070a14"
            elif local_y == 0 and local_x == 1:
                col = "#1e2a45"
            elif (x * 3 + y * 5) % 13 == 0:
                col = "#172139"
            else:
                col = "#0f1628" if (x + band) % 2 else "#0c1222"
            grid.set(x, y, col)
    # A darker vignette in the corners
    for y in range(104, BANNER_H):
        for x in range(BANNER_W):
            if x < 14 or x > 305:
                if (x + y) % 2 == 0:
                    grid.set(x, y, "#070a14")


def build_knight_sprite() -> list[list[str | None]]:
    """Return a 30x42 original pixel knight with transparent cells as None."""

    W, H = 30, 42
    g: list[list[str | None]] = [[None] * W for _ in range(H)]

    def fill(x0: int, y0: int, x1: int, y1: int, col: str) -> None:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if 0 <= x < W and 0 <= y < H:
                    g[y][x] = col

    def put(x: int, y: int, col: str) -> None:
        if 0 <= x < W and 0 <= y < H:
            g[y][x] = col

    # Palette
    o = "#080a14"
    c = "#2a1c4a"
    C = "#46307a"
    h = "#3a1327"
    r = "#a92239"
    R = "#e44554"
    d = "#232b46"
    s = "#3e4b71"
    S = "#6f80aa"
    L = "#a8b9dc"
    Wt = "#eef4ff"
    k = "#090b16"
    e = "#ffc65c"
    gd = "#8e5b25"
    G = "#dfa43a"
    Y = "#ffe47a"
    b = "#33201d"
    B = "#5c3b2c"
    w = "#222a42"
    # Purple cape behind everything
    cape_spans = {
        15: (7, 20),
        16: (6, 21),
        17: (5, 22),
        18: (5, 22),
        19: (4, 23),
        20: (4, 23),
        21: (4, 23),
        22: (3, 24),
        23: (3, 24),
        24: (3, 24),
        25: (3, 24),
        26: (2, 25),
        27: (2, 25),
        28: (2, 25),
        29: (2, 25),
        30: (2, 25),
        31: (2, 25),
        32: (1, 26),
        33: (1, 26),
        34: (1, 25),
        35: (1, 25),
        36: (1, 24),
        37: (2, 23),
        38: (3, 22),
    }
    for y, (x0, x1) in cape_spans.items():
        fill(x0, y, x1, y, c)
    # Cape folds and edge light
    for y in range(20, 36):
        put(1 if y >= 32 else 2, y, C)
        put(2 if y >= 32 else 3, y, C) if y % 3 else None
    for y in range(21, 37, 2):
        put(24 if y < 32 else 23, y, C)
    for y in (26, 27, 30, 31, 34, 35):
        put(22, y, h)
    for y in (25, 28, 31, 34):
        put(4, y, h)
    # Boots and legs
    # left leg
    fill(8, 31, 12, 39, s)
    fill(8, 31, 10, 32, G)
    put(9, 31, Y)
    put(11, 32, gd)
    for y in range(34, 40):
        put(9, y, S)
        put(10, y, L if y <= 37 else S)
        put(12, y, d)
    fill(7, 39, 13, 40, w)
    put(7, 39, d)
    put(8, 39, d)
    put(7, 40, d)
    # right leg
    fill(16, 31, 20, 39, s)
    fill(16, 31, 18, 32, G)
    put(17, 31, Y)
    put(19, 32, gd)
    for y in range(34, 40):
        put(17, y, S)
        put(18, y, L if y <= 37 else S)
        put(20, y, d)
    fill(15, 39, 21, 40, w)
    put(21, 39, d)
    put(20, 39, d)
    put(21, 40, d)

    # Torso
    fill(9, 18, 19, 18, s)
    fill(8, 19, 20, 28, s)
    fill(9, 29, 19, 31, s)
    # highlights and shadow
    fill(9, 19, 10, 28, S)
    put(10, 20, L)
    put(10, 21, L)
    put(11, 19, L)
    put(19, 20, d)
    put(20, 20, d)
    for y in range(20, 32):
        put(20, y, d)
    for y in range(29, 32):
        put(19, y, d)
    # collar trim
    put(11, 18, G)
    put(17, 18, G)

    # Tabard and tiny sword crest
    fill(11, 20, 17, 31, r)
    put(17, 20, h)
    for y in range(20, 30):
        put(17, y, h)
    put(12, 20, R)
    for y in range(21, 24):
        put(12, y, R)
    # emblem (a little downward sword)
    for y in range(21, 27):
        put(14, y, Y if y < 26 else G)
    for x in range(12, 17):
        put(x, 24, Y if 13 <= x <= 15 else G)
    put(13, 27, G)
    put(14, 27, Y)
    put(15, 27, G)
    # gold hem
    fill(11, 31, 17, 31, G)
    put(17, 31, gd)
    put(11, 31, Y)

    # Belt
    fill(9, 29, 19, 30, B)
    fill(9, 30, 19, 30, b)
    fill(13, 29, 15, 30, G)
    put(13, 29, Y)
    put(14, 29, Y)
    put(15, 30, gd)

    # Plume behind helmet
    plume = {
        1: [(17, R), (18, R), (19, r)],
        2: [(14, h), (15, r), (16, R), (17, R), (18, R), (19, r)],
        3: [(13, h), (14, r), (15, R), (16, R), (17, r), (18, h)],
        4: [(13, h), (14, r), (15, r), (16, h)],
        5: [(13, h), (14, r), (15, h)],
    }
    for y, cells in plume.items():
        for x, col in cells:
            g[y][x] = col

    # Helmet
    fill(12, 5, 17, 5, s)
    fill(10, 6, 19, 6, s)
    fill(9, 7, 20, 15, s)
    fill(10, 16, 19, 16, s)
    # top highlight
    put(13, 5, L)
    put(14, 5, Wt)
    put(15, 5, L)
    fill(10, 6, 12, 6, S)
    put(11, 6, L)
    # steel sheen down left side
    fill(10, 7, 11, 13, S)
    fill(10, 8, 10, 12, L)
    put(11, 8, L)
    put(11, 9, L)
    # right shadow
    fill(18, 7, 20, 14, d)
    put(19, 8, d)
    put(20, 8, d)
    # gold crown band
    fill(11, 6, 18, 6, G)
    put(12, 6, Y)
    put(13, 6, Y)
    put(14, 6, Y)
    put(15, 6, Y)
    put(16, 6, G)
    put(17, 6, G)
    put(18, 6, gd)
    # brow shadow
    for x in range(12, 18):
        put(x, 7, d)
    # visor slits
    fill(11, 8, 18, 8, k)
    fill(11, 9, 18, 9, k)
    # glowing eyes
    put(12, 9, e)
    put(17, 9, e)
    # nasal bar shadow / cross slit
    for y in range(9, 14):
        put(14, y, k)
    put(15, 13, k)
    # breath holes
    for x, y in ((11, 11), (12, 12), (11, 13), (17, 11), (16, 12), (17, 13), (13, 13), (16, 13)):
        put(x, y, d)
    # gold helmet rim
    fill(9, 14, 20, 15, G)
    put(9, 14, gd)
    put(20, 14, gd)
    put(20, 15, gd)
    put(10, 14, Y)
    put(11, 14, Y)
    put(12, 14, G)
    put(17, 15, gd)
    fill(10, 16, 19, 16, gd)
    put(11, 16, G)

    # Pauldrons
    # left
    fill(7, 15, 11, 15, s)
    fill(5, 16, 11, 16, s)
    fill(4, 17, 11, 17, s)
    fill(4, 18, 10, 18, s)
    fill(4, 19, 10, 19, s)
    fill(5, 20, 9, 20, s)
    fill(6, 21, 8, 21, d)
    # left highlights
    put(8, 15, S)
    put(9, 15, S)
    put(10, 15, L)
    put(5, 16, S)
    put(6, 16, L)
    put(7, 16, L)
    put(8, 16, S)
    put(9, 16, S)
    put(4, 17, S)
    put(5, 17, L)
    put(6, 17, S)
    put(4, 18, S)
    put(5, 18, S)
    # left gold trim
    fill(4, 19, 10, 19, G)
    put(5, 19, Y)
    put(6, 19, Y)
    put(7, 19, Y)
    put(10, 19, gd)
    put(8, 20, d)
    put(9, 20, d)
    # right
    fill(17, 15, 21, 15, s)
    fill(17, 16, 23, 16, s)
    fill(17, 17, 24, 17, s)
    fill(18, 18, 24, 18, s)
    fill(18, 19, 24, 19, s)
    fill(19, 20, 23, 20, s)
    fill(20, 21, 22, 21, d)
    # right highlights
    put(18, 15, S)
    put(19, 15, S)
    put(20, 15, L)
    put(18, 16, L)
    put(19, 16, S)
    put(20, 16, S)
    put(18, 17, S)
    put(19, 17, L)
    put(20, 17, S)
    put(24, 17, d)
    put(24, 18, d)
    # right gold trim
    fill(18, 19, 24, 19, G)
    put(18, 19, gd)
    put(20, 19, Y)
    put(21, 19, Y)
    put(22, 19, G)
    put(23, 19, gd)
    put(19, 20, d)
    put(20, 20, s)
    put(21, 20, s)

    # Right arm behind sword (viewer's right)
    fill(21, 20, 22, 20, d)
    fill(21, 21, 23, 21, s)
    fill(21, 22, 24, 22, s)
    fill(21, 23, 24, 23, s)
    fill(22, 24, 24, 24, s)
    put(22, 21, S)
    put(22, 22, S)
    put(23, 22, S)
    put(23, 23, d)
    put(24, 23, d)

    # Sword blade
    put(25, 5, Wt)
    put(24, 6, S)
    put(25, 6, Wt)
    put(26, 6, S)
    for y in range(7, 24):
        put(24, y, L)
        put(25, y, Wt if y % 5 else "#ffffff")
        put(26, y, S)
    # Crossguard with curled ends
    put(21, 23, G)
    put(28, 23, G)
    for x in range(21, 29):
        if x in (21, 28):
            col = Y
        elif x in (23, 24, 25, 26):
            col = Y
        else:
            col = G
        put(x, 24, col)
    put(21, 25, gd)
    put(28, 25, gd)
    # Grip
    for y in range(25, 29):
        put(24, y, B if y % 2 else b)
        put(25, y, b if y % 2 else B)
    # Pommel
    fill(23, 29, 26, 29, G)
    put(24, 29, Y)
    put(25, 29, Y)
    fill(24, 30, 25, 30, G)
    put(24, 30, Y)
    put(25, 30, gd)

    # Gauntlet wrapped around the grip
    fill(22, 25, 24, 25, G)
    put(22, 25, gd)
    put(23, 25, Y)
    put(24, 25, Y)
    put(25, 25, G)
    put(26, 25, G)
    fill(23, 26, 26, 27, s)
    put(23, 26, S)
    put(24, 26, L)
    put(25, 26, S)
    put(26, 26, d)
    put(23, 27, S)
    put(24, 27, S)
    put(25, 27, d)
    put(26, 27, d)

    # Shield on viewer's left
    shield_cells: set[tuple[int, int]] = set()
    shield_rows = {
        20: (3, 9),
        21: (2, 10),
        22: (2, 10),
        23: (2, 10),
        24: (2, 10),
        25: (2, 10),
        26: (2, 10),
        27: (2, 10),
        28: (2, 10),
        29: (2, 10),
        30: (2, 10),
        31: (3, 9),
        32: (3, 9),
        33: (4, 8),
        34: (5, 7),
        35: (6, 6),
    }
    for y, (x0, x1) in shield_rows.items():
        for x in range(x0, x1 + 1):
            shield_cells.add((x, y))
    for y in range(20, 36):
        for x in range(2, 11):
            if (x, y) not in shield_cells:
                continue
            neighbors = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
            if any(n not in shield_cells for n in neighbors):
                # golden rim, lit from upper-left
                if x <= 4 or y <= 21:
                    col = Y
                elif x >= 9 or y >= 34:
                    col = gd
                else:
                    col = G
            else:
                col = r
                if x <= 4 and y <= 28:
                    col = R
                elif x >= 8 or y >= 33:
                    col = h
                elif (x + y) % 9 == 0:
                    col = R
            g[y][x] = col
    # Shield's sword sigil
    for y in range(23, 30):
        put(6, y, Y if y <= 28 else G)
    for x in range(4, 9):
        put(x, 26, Y if 5 <= x <= 7 else G)
    put(6, 22, gd)
    put(6, 30, gd)
    put(5, 26, Y)
    put(7, 26, Y)

    # 8-neighbour silhouette outline
    filled = [(x, y) for y in range(H) for x in range(W) if g[y][x] is not None]
    edge: set[tuple[int, int]] = set()
    for x, y in filled:
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dx == 0 and dy == 0:
                    continue
                nx, ny = x + dx, y + dy
                if 0 <= nx < W and 0 <= ny < H and g[ny][nx] is None:
                    edge.add((nx, ny))
    for x, y in edge:
        g[y][x] = o
    return g


def build_potato_knight_sprite() -> list[list[str | None]]:
    """Return a 34x42 original pixel potato knight, with transparent cells as None."""

    W, H = 34, 42
    g: list[list[str | None]] = [[None] * W for _ in range(H)]

    def put(x: int, y: int, col: str) -> None:
        if 0 <= x < W and 0 <= y < H:
            g[y][x] = col

    def fill(x0: int, y0: int, x1: int, y1: int, col: str) -> None:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                put(x, y, col)

    # Palette
    o = "#160b08"
    PH, PL, PM, PB = "#ffe9ae", "#f6cf7e", "#e5aa52", "#c98a3e"
    PD, PX = "#a1652c", "#70401d"
    RED, RH, RD = "#b3263c", "#e44554", "#7c172a"
    G, GM, GD = "#ffe27a", "#d3a13c", "#8a5a24"
    SH, SL, SM, SD, SDD = "#eef4ff", "#a8b9dc", "#6f80aa", "#3e4b71", "#232b46"
    BOOT, BHI, BSOLE = "#4a2b19", "#7d4a27", "#1b0d08"
    LEAF, LHI, LD = "#5fae4a", "#9be36a", "#2f6b32"

    # Lumpy potato body, golden with top-left light and lower-right shade
    body: set[tuple[int, int]] = set()
    for y in range(8, H):
        for x in range(W):
            lumpy = (
                ((x - 15.5) / 10.7) ** 2 + ((y - 25.5) / 15.3) ** 2 <= 1.0
                or ((x - 18.0) / 6.8) ** 2 + ((y - 15.0) / 8.0) ** 2 <= 1.0
                or ((x - 11.5) / 7.1) ** 2 + ((y - 29.5) / 10.0) ** 2 <= 1.0
                or ((x - 21.0) / 6.6) ** 2 + ((y - 29.0) / 9.5) ** 2 <= 1.0
            )
            if not lumpy:
                continue
            body.add((x, y))
            v = -0.55 * (x - 15.5) / 10.7 - 0.78 * (y - 25.5) / 15.3
            v += (((x * 7 + y * 13) % 5) - 2) * 0.025
            col = PH if v > 0.58 else PL if v > 0.26 else PM if v > -0.10 else PB if v > -0.48 else PD if v > -0.84 else PX
            put(x, y, col)

    # Spots, speckles and a green sprout on the upper-right shoulder
    for x, y, col in (
        (22, 15, PD), (23, 15, PD), (22, 16, "#8a5324"), (8, 22, PD), (9, 22, "#8a5324"),
        (24, 28, "#8a5324"), (25, 28, PD), (24, 29, PD), (11, 35, "#8a5324"), (12, 35, PD),
        (11, 36, "#8a5324"), (18, 36, "#8a5324"), (19, 36, PD), (6, 31, PD), (23, 21, "#8a5324"),
        (20, 33, "#8a5324"), (12, 13, "#fff0bd"), (13, 12, "#fff0bd"), (7, 27, PL), (23, 24, PL),
        (9, 33, PL), (15, 34, PL),
    ):
        if (x, y) in body:
            put(x, y, col)
    for x, y, col in (
        (24, 13, LD), (25, 12, LD), (25, 11, LEAF), (26, 10, LEAF), (27, 10, LHI),
        (26, 11, LHI), (27, 11, LEAF), (25, 10, LD), (26, 9, LEAF), (27, 9, LHI),
        (24, 12, LD), (28, 10, LD), (28, 11, LD), (26, 12, LD), (27, 12, LD),
    ):
        put(x, y, col)

    # Boots
    for x0, y0, x1, y1, col in (
        (10, 39, 14, 39, BHI), (9, 40, 15, 40, BOOT), (8, 41, 15, 41, BSOLE),
        (20, 39, 24, 39, BHI), (19, 40, 25, 40, BOOT), (19, 41, 26, 41, BSOLE),
    ):
        fill(x0, y0, x1, y1, col)

    # Face: big dark eyes with white glints, warm cheeks and a small smile
    for ex in (10, 19):
        fill(ex, 18, ex + 2, 21, "#20120a")
        put(ex, 18, "#fff8e8")
        put(ex, 19, "#fff8e8")
        put(ex + 2, 21, "#5a3018")
    for x, y in ((7, 24), (8, 24), (23, 24), (24, 24)):
        put(x, y, "#e2854b")
    for x, y in ((13, 25), (14, 26), (15, 26), (16, 26), (17, 26), (18, 25)):
        put(x, y, "#2a130a")

    # Sword on the viewer's right: pointed blade, gold crossguard, wrapped grip, pommel
    for y in range(4, 21):
        put(29, y, SH if y < 19 else SL)
        put(30, y, SL if y < 19 else SM)
    put(29, 3, SH)
    for x in range(26, 34):
        put(x, 21, G)
        put(x, 22, GD)
    put(29, 21, GM)
    put(30, 21, GM)
    put(29, 22, GM)
    put(30, 22, GM)
    for y in range(23, 28):
        put(29, y, GM if y % 2 == 0 else "#6b431f")
        put(30, y, GD)
    for x in range(28, 32):
        put(x, 28, G)
        put(x, 29, GD)
    put(29, 28, "#fff3c2")

    # Heater shield on the viewer's left, clear of the smile, with a tiny gold sword
    shield_rows = {
        24: (3, 9), 25: (1, 11), 26: (0, 12), 27: (0, 12), 28: (0, 12), 29: (0, 12),
        30: (0, 12), 31: (0, 12), 32: (0, 11), 33: (1, 11), 34: (2, 10), 35: (3, 9), 36: (5, 7),
    }
    cells = {(x, y) for y, (a, b) in shield_rows.items() for x in range(a, b + 1)}
    for y, (a, b) in shield_rows.items():
        for x in range(a, b + 1):
            edge = any((x + dx, y + dy) not in cells for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            if edge:
                col = G if y <= 26 or x <= 2 else GM if x >= 10 or y >= 33 else GD
            elif y <= 28 and x <= 5:
                col = RH
            elif x >= 9 or y >= 31:
                col = RD
            else:
                col = RED
            put(x, y, col)
    for y in range(27, 33):
        put(6, y, G if y < 32 else GM)
    for x in range(4, 9):
        put(x, 30, G if 5 <= x <= 7 else GM)
    put(6, 33, GM)
    put(5, 26, GM)
    put(6, 26, G)
    put(7, 26, GM)

    # Gauntlets and short arms holding the shield and the sword
    fill(12, 29, 14, 30, BHI)
    fill(12, 31, 14, 31, BOOT)
    fill(27, 24, 30, 26, BHI)
    fill(27, 26, 30, 26, BOOT)
    fill(24, 25, 27, 26, PM)
    fill(24, 26, 25, 26, PB)

    # Steel helmet with gold brim, red gem and curly red plume
    for y in range(H):
        for x in range(W):
            if ((x - 15.5) / 6.9) ** 2 + ((y - 8.4) / 6.0) ** 2 > 1.0 or y > 9:
                continue
            nx = (x - 15.5) / 6.9
            col = SH if -0.55 < nx < -0.30 and y < 8 else SL if nx < -0.15 else SM if nx < 0.42 else SD
            put(x, y, col)
    for x, y, col in ((20, 8, SDD), (21, 8, SDD), (20, 7, SD), (11, 8, SL), (12, 5, SH)):
        put(x, y, col)
    for x in range(8, 24):
        put(x, 9, G if x < 18 else GM)
        put(x, 10, GD)
    for x in range(15, 17):
        put(x, 9, "#fff3c2")
        put(x, 10, RED)
        put(x, 11, RD)
    for y in range(10, 13):
        put(8, y, SL)
        put(9, y, SM)
        put(22, y, SD)
        put(23, y, SDD)
    for x, y, col in (
        (14, 3, RED), (15, 2, RH), (16, 2, RH), (16, 1, RH), (17, 1, RH), (18, 1, RED),
        (19, 2, RH), (20, 2, RED), (21, 3, RED), (22, 4, RED), (22, 5, RD), (21, 4, RD),
        (20, 3, RD), (19, 3, RD), (18, 2, RED), (17, 2, RED), (15, 3, RD), (18, 0, RED),
        (19, 1, RH), (17, 0, RH),
    ):
        put(x, y, col)
    put(14, 2, GM)
    put(15, 2, G)
    put(16, 2, GM)

    # 8-neighbour silhouette outline
    filled = [(x, y) for y in range(H) for x in range(W) if g[y][x] is not None]
    edge: set[tuple[int, int]] = set()
    for x, y in filled:
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dx == 0 and dy == 0:
                    continue
                nx, ny = x + dx, y + dy
                if 0 <= nx < W and 0 <= ny < H and g[ny][nx] is None:
                    edge.add((nx, ny))
    for x, y in edge:
        g[y][x] = o
    return g


def composite_sprite(
    grid: Grid,
    sprite: list[list[str | None]],
    origin_x: int,
    origin_y: int,
    scale: int,
) -> None:
    for sy, row in enumerate(sprite):
        for sx, col in enumerate(row):
            if col is None:
                continue
            grid.rect(origin_x + sx * scale, origin_y + sy * scale, scale, scale, col)


def draw_plaque(grid: Grid, x0: int, y0: int, x1: int, y1: int, anchor_bottom: bool = True) -> None:
    # Drop shadow
    if anchor_bottom:
        grid.rect(x0 + 1, y0 + 1, x1 - x0 + 1, y1 - y0 + 1, "#04060d")
    # Body
    grid.rect(x0, y0, x1 - x0 + 1, y1 - y0 + 1, "#0b0f22")
    # Inner subtle border
    grid.hline(y0 + 1, x0 + 1, x1 - 1, "#1a2140")
    grid.vline(x0 + 1, y0 + 1, y1 - 1, "#131a33")
    # Gold border
    grid.hline(y0, x0 + 2, x1 - 2, "#c7933f")
    grid.hline(y1, x0 + 2, x1 - 2, "#7e5626")
    grid.vline(x0, y0 + 2, y1 - 2, "#a97832")
    grid.vline(x1, y0 + 2, y1 - 2, "#7e5626")
    # Corner notches + bright accents
    for cx, cy in ((x0 + 1, y0 + 1), (x1 - 1, y0 + 1), (x0 + 1, y1 - 1), (x1 - 1, y1 - 1)):
        grid.set(cx, cy, "#c7933f")
    grid.set(x0 + 2, y0, "#ffe27a")
    grid.set(x0 + 3, y0, "#ffe27a")
    grid.set(x0, y0 + 2, "#ffe27a")
    grid.set(x0, y0 + 3, "#ffe27a")
    grid.set(x1 - 2, y0, "#a97832")
    grid.set(x1, y0 + 2, "#a97832")


def draw_crest(grid: Grid, x: int, y: int) -> None:
    """Tiny 10x12 heraldic shield, drawn at (x, y) top-left."""

    rows = {
        0: (1, 8),
        1: (0, 9),
        2: (0, 9),
        3: (0, 9),
        4: (0, 9),
        5: (0, 9),
        6: (0, 9),
        7: (1, 8),
        8: (1, 8),
        9: (2, 7),
        10: (3, 6),
        11: (4, 5),
    }
    cells = {(x + xx, y + yy) for yy, (a, b) in rows.items() for xx in range(a, b + 1)}
    for px, py in cells:
        near_edge = any((px + dx, py + dy) not in cells for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        if near_edge:
            grid.set(px, py, "#ffe27a" if py <= y + 2 or px <= x + 1 else "#c7933f")
        else:
            grid.set(px, py, "#a92239" if px >= x + 5 or py >= y + 8 else "#d93649")
    # tiny gold sword
    for yy in range(y + 3, y + 9):
        grid.set(x + 5, yy, "#ffe27a" if yy < y + 8 else "#c7933f")
    for xx in range(x + 3, x + 8):
        grid.set(xx, y + 6, "#ffe27a" if 4 <= xx <= 6 else "#c7933f")
    grid.set(x + 4, y + 2, "#8e5b25")
    grid.set(x + 5, y + 2, "#ffe27a")
    grid.set(x + 6, y + 2, "#8e5b25")


def diamond_rects(cx: int, cy: int, r: int, color: str) -> list[str]:
    out = []
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if abs(dx) + abs(dy) <= r:
                out.append(f'<rect x="{cx + dx}" y="{cy + dy}" width="1" height="1" fill="{color}"/>')
    return out


def build_hero() -> str:
    g = Grid(BANNER_W, BANNER_H, "#050814")
    draw_background(g)

    # Moon & halo, then stars, mountains, castle, ground
    draw_moon(g, 91, 28, 11)

    rng = random.Random(23)
    reserved_moon = (91, 28, 15)
    static_stars: list[tuple[int, int, str, bool]] = []
    # left sky
    for _ in range(34):
        x = rng.randint(3, 108)
        y = rng.randint(2, 88)
        if (x - reserved_moon[0]) ** 2 + (y - reserved_moon[1]) ** 2 <= (reserved_moon[2] + 2) ** 2:
            continue
        static_stars.append((x, y, rng.choice(["#fff0be", "#fff7df", "#a9c8ff", "#d7c4ff"]), rng.random() < 0.18))
    # top strip above the title block
    for _ in range(30):
        x = rng.randint(112, 318)
        y = rng.randint(2, 13)
        static_stars.append((x, y, rng.choice(["#fff0be", "#fff7df", "#a9c8ff", "#d7c4ff"]), rng.random() < 0.16))

    for x, y, col, big in static_stars:
        g.set(x, y, col)
        if big:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                g.set(x + dx, y + dy, col if (dx + dy) % 2 == 0 else mix("#0b1026", col, 0.55))

    draw_mountains(g)
    draw_castle(g)
    draw_ground(g)

    # Potato knight ground shadow
    for dy in range(-3, 4):
        for dx in range(-1, 2):
            half = 28 - abs(dy) * 4 - abs(dx) * 1
            if half > 0:
                for x in range(40 - half, 40 + half + 1):
                    y = 106 + dy
                    if (x + y) % 2 == 0 or abs(dy) <= 1:
                        g.set(x, y, "#05070e")

    sprite = build_potato_knight_sprite()
    composite_sprite(g, sprite, 6, 24, 2)

    # Divider star/sparkle overlays are not drawn here; handled as animated SVG groups.

    # --- Typography --------------------------------------------------------
    text_block_x = 112
    block_w = 195  # width of the big title at scale 3

    # Kicker
    kicker = "THE PIXEL POTATO"
    kw = text_width(kicker, 1)
    kx = text_block_x + (block_w - kw) // 2
    ky = 15
    draw_text(
        g, kicker, kx, ky, 1,
        ("#ffe9b0", "#ffe9b0", "#f7d488", "#f7d488", "#e4b45f", "#e4b45f", "#c99246"),
        outline="#0a0713", shadow="#2b1a2b",
    )
    # diamonds flanking the kicker
    for cx in (kx - 9, kx + kw + 8):
        icon = [
            (0, -3, "#c7933f"), (0, 3, "#c7933f"), (-3, 0, "#c7933f"), (3, 0, "#c7933f"),
            (0, -2, "#ffe27a"), (0, 2, "#e0a43a"), (-2, 0, "#ffe27a"), (2, 0, "#e0a43a"),
            (-1, -1, "#ffe27a"), (1, -1, "#ffe27a"), (-1, 1, "#e0a43a"), (1, 1, "#e0a43a"),
            (0, 0, "#fff6d0"), (0, -1, "#fff6d0"), (-1, 0, "#ffe27a"), (1, 0, "#ffe27a"),
        ]
        for dx, dy, col in icon:
            g.set(cx + dx, ky + 3 + dy, col)

    # Big title: PARDOFELIS
    title = "PARDOFELIS"
    title_colors = ("#fff8d6", "#fff3c2", "#ffe58a", "#ffd768", "#f6bd4d", "#e7a13a", "#c97f2f")
    title_w = text_width(title, 3)
    title_x = text_block_x + (block_w - title_w) // 2
    draw_text(
        g, title, title_x, 27, 3, title_colors,
        outline="#100a1b", outline_ring=1, shadow="#3a1a2d", shadow_offset=(1, 2),
    )
    # subtle dark reflection line under the title for readability
    g.hline(51, title_x + 2, title_x + title_w - 3, "#2a1730")
    g.hline(52, title_x + 12, title_x + title_w - 13, "#21142a")

    # Subtitle
    subtitle = "SOFTWARE BUILDER · CODE KNIGHT"
    draw_text(
        g, subtitle, text_block_x + block_w // 2, 55, 1,
        ("#fff4dc", "#f7e7c9", "#f1dcb9", "#f1dcb9", "#e7cfa8", "#e7cfa8", "#d9bc92"),
        align="center", outline="#0b0814", shadow="#2a1830",
    )

    # Ornamental rule with center diamond
    oy = 67
    for x in range(text_block_x, text_block_x + block_w):
        if x < 190:
            col = "#c7933f" if x < 176 else "#ffe27a"
            g.set(x, oy, col)
            if x in range(text_block_x + 4, 183, 12):
                g.set(x, oy + 1, "#5a3a2a")
        elif x > 224:
            col = "#ffe27a" if x < 238 else "#c7933f"
            g.set(x, oy, col)
            if x in range(238, text_block_x + block_w - 3, 12):
                g.set(x, oy + 1, "#5a3a2a")
    cx = text_block_x + block_w // 2
    g.diamond(cx, oy, 5, "#0b0814")
    g.diamond(cx, oy, 4, "#c7933f")
    g.diamond(cx, oy, 3, "#ffe27a")
    g.diamond(cx, oy, 1, "#fff8d6")
    g.set(cx - 2, oy - 2, "#fff8d6")
    # tiny side diamonds
    for sx in (cx - 11, cx + 11):
        g.diamond(sx, oy, 1, "#ffe27a")
    # small line shadows
    for x in range(text_block_x + 4, 190):
        g.set(x, oy + 1, "#3f2a2a")
    for x in range(226, text_block_x + block_w - 3):
        g.set(x, oy + 1, "#3f2a2a")

    # Motto
    motto = '"TO ACCEPT OR TO SUFFER..."'
    draw_text(
        g, motto, text_block_x + block_w // 2, 76, 1,
        ("#ffe7ad", "#ffe7ad", "#f7d488", "#f7d488", "#e8bd70", "#e8bd70", "#d39f52"),
        align="center", outline="#0b0814", shadow="#2c1930",
    )

    # Handle plaque
    px0, py0, px1, py1 = 106, 87, 204, 102
    draw_plaque(g, px0, py0, px1, py1)
    draw_crest(g, px0 + 6, py0 + 3)
    draw_text(
        g, "@PARDOFEL1S", px0 + 18, py0 + 5, 1,
        ("#fff8d6", "#fff3c2", "#ffe58a", "#ffd768", "#f6bd4d", "#f6bd4d", "#e7a13a"),
        shadow="#2a1724", shadow_offset=(1, 1),
    )
    body = [
        '<g id="scene">',
        *grid_to_rects(g),
        "</g>",
    ]

    # Animated overlays (SMIL, no scripts)
    overlays = ['<g id="twinkling-stars">']
    twinkles = [
        (18, 12, "#fff0be", 2.8, 0.2, True),
        (52, 7, "#fff7df", 3.4, 1.1, False),
        (72, 20, "#c7dcff", 2.5, 0.7, False),
        (126, 7, "#ffe7ad", 3.0, 1.8, True),
        (171, 6, "#bfd4ff", 2.7, 0.4, False),
        (214, 9, "#fff0be", 3.6, 2.2, True),
        (260, 6, "#ffe7ad", 2.9, 1.4, False),
        (301, 10, "#c7dcff", 3.1, 0.9, False),
        (96, 7, "#fff7df", 2.6, 2.5, False),
        (145, 10, "#fff0be", 3.2, 1.0, False),
    ]
    for i, (x, y, col, dur, begin, big) in enumerate(twinkles):
        parts = [f'<rect x="{x}" y="{y}" width="1" height="1" fill="{col}"/>']
        if big:
            parts += [
                f'<rect x="{x - 1}" y="{y}" width="1" height="1" fill="{col}"/>',
                f'<rect x="{x + 1}" y="{y}" width="1" height="1" fill="{col}"/>',
                f'<rect x="{x}" y="{y - 1}" width="1" height="1" fill="{col}"/>',
                f'<rect x="{x}" y="{y + 1}" width="1" height="1" fill="{col}"/>',
                f'<rect x="{x - 2}" y="{y}" width="1" height="1" fill="{mix(col, "#16204a", 0.5)}"/>',
                f'<rect x="{x + 2}" y="{y}" width="1" height="1" fill="{mix(col, "#16204a", 0.5)}"/>',
            ]
        overlays.append(f'  <g opacity="1">')
        overlays.extend("    " + p for p in parts)
        overlays.append(
            f'    <animate attributeName="opacity" values="1;0.25;1" dur="{dur}s" '
            f'begin="{begin}s" repeatCount="indefinite"/>'
        )
        overlays.append("  </g>")
    overlays.append("</g>")

    # Sword glint near the blade tip (logical coordinates derived from sprite placement)
    gx, gy = 6 + 29 * 2, 24 + 3 * 2
    overlays += [
        '<g id="sword-glint" opacity="0.8">',
        f'  <rect x="{gx}" y="{gy - 4}" width="1" height="9" fill="#fff7d6"/>',
        f'  <rect x="{gx - 4}" y="{gy}" width="9" height="1" fill="#fff7d6"/>',
        f'  <rect x="{gx - 1}" y="{gy - 1}" width="3" height="3" fill="#ffe58a"/>',
        f'  <rect x="{gx}" y="{gy}" width="1" height="1" fill="#ffffff"/>',
        '  <animate attributeName="opacity" values="0.15;1;0.25;0.85;0.15" dur="4.8s" begin="0.8s" repeatCount="indefinite"/>',
        "</g>",
    ]

    # Soft torch-like window flicker near the spire glow
    overlays += [
        '<g id="castle-window-shimmer" opacity="0.0">',
        '  <rect x="90" y="65" width="2" height="4" fill="#ffe89a"/>',
        '  <animate attributeName="opacity" values="0;0.55;0;0.35;0" dur="3.8s" begin="0.4s" repeatCount="indefinite"/>',
        "</g>",
    ]

    body += overlays
    return svg_document(
        BANNER_W,
        BANNER_H,
        BANNER_SCALE,
        body,
        "The Pixel Potato: Pardofelis",
        "Original pixel-art night scene. A smiling golden potato knight in a red-plumed steel helmet "
        "holds a sword and a crimson shield beside a moonlit castle. "
        "Text reads: The Pixel Potato, Pardofelis, Software Builder, Code Knight, "
        "To accept or to suffer, @Pardofel1s.",
    )


# ---------------------------------------------------------------------------
# Divider
# ---------------------------------------------------------------------------

def build_divider() -> str:
    W, H, SCALE = 320, 16, 5
    g = Grid(W, H)
    cy = 8
    # left and right tapering lines
    for side in (-1, 1):
        cx = 160 + side * 14
        for i in range(110):
            x = cx + side * (i + 1)
            if not (0 <= x < W):
                continue
            # gaps around little diamonds
            if i in (0, 1):
                continue
            col = "#ffe27a" if i < 18 else "#c7933f" if i < 70 else "#a37435"
            if i % 17 == 0 and i > 6:
                g.diamond(x, cy, 1, "#ffe27a")
                continue
            g.set(x, cy, col)
            if i < 54:
                g.set(x, cy + 1, "#3d2528")
            if i < 26:
                g.set(x, cy - 1, "#6d4b2c")
    # end caps
    for side in (-1, 1):
        ex = 160 + side * 126
        g.diamond(ex, cy, 2, "#c7933f")
        g.set(ex, cy - 1, "#ffe27a")
        g.set(ex - 1, cy, "#ffe27a")
        # little side points
        g.set(ex + side * 4, cy, "#c7933f")
    # center shield
    draw_crest(g, 155, 2)
    # flanking little swords / diamonds
    for side in (-1, 1):
        dcx = 160 + side * 15
        g.diamond(dcx, cy, 2, "#c7933f")
        g.diamond(dcx, cy, 1, "#ffe27a")
    return svg_document(
        W, H, SCALE,
        grid_to_rects(g),
        "Pixel knighthood divider",
        "A gold pixel line centred on a small crimson and gold heraldic shield.",
    )


def build_section_label(text: str, alt_title: str, alt_desc: str) -> str:
    """Small framed pixel plaque used as a section heading."""

    W, H, SCALE = 144, 22, 5
    g = Grid(W, H)
    draw_plaque(g, 2, 2, 140, 18)
    # Subtle inner checker line along the top and bottom inside the frame.
    for x in range(8, 135):
        if x % 4 == 0:
            g.set(x, 4, "#1a2140")
            g.set(x, 16, "#0a0f1d")
    width = text_width(text, 1)
    cx = 71
    x = cx - width // 2
    colors = ("#fff8d6", "#fff3c2", "#ffe58a", "#ffd768", "#f6bd4d", "#e7a13a", "#c97f2f")
    draw_text(g, text, x, 7, 1, colors, shadow="#2a172a", shadow_offset=(1, 1))
    # Flanking pixel diamonds, kept clear of the lettering.
    for side in (-1, 1):
        dcx = cx + side * (width // 2 + 10)
        g.diamond(dcx, 11, 3, "#0b0f22")
        g.diamond(dcx, 11, 2, "#c7933f")
        g.diamond(dcx, 11, 1, "#ffe27a")
        g.set(dcx - 1, 10, "#fff8d6")
    return svg_document(
        W, H, SCALE, grid_to_rects(g), alt_title, alt_desc,
    )


# ---------------------------------------------------------------------------
# Armory badge strip
# ---------------------------------------------------------------------------

BADGES = [
    ("PHP", "#8992c4", "#5b639b", "#bcc5f2"),
    ("LARAVEL", "#ff4b3a", "#a82a22", "#ffb19d"),
    ("LIVEWIRE", "#f472b6", "#a53b76", "#ffd0e8"),
    ("NATIVEPHP", "#4fd1a5", "#247e6c", "#c3ffe9"),
    ("TYPESCRIPT", "#3b82f6", "#1e4fa8", "#b9d7ff"),
    ("PYTHON", "#ffd43b", "#b78c1f", "#fff2a8"),
    ("CSS", "#38bdf8", "#176da0", "#c8efff"),
    ("GIT", "#f97316", "#a8470b", "#ffd2a8"),
]


def draw_gem(grid: Grid, x: int, y: int, hi: str, mid: str, lo: str) -> None:
    # 8x8 faceted pixel gem
    rows = [
        "...hh...",
        "..hhhh..",
        ".hhmmhh.",
        "hmmhmmlo",
        "hmmmmmlo",
        ".mmlmllo",
        "..mlllo.",
        "...llo..",
    ]
    for dy, row in enumerate(rows):
        for dx, ch in enumerate(row):
            col = {"h": hi, "m": mid, "l": lo, "o": mix(lo, "#080b16", 0.45)}.get(ch)
            if col:
                grid.set(x + dx, y + dy, col)
    # tiny sparkle
    grid.set(x + 2, y + 2, "#ffffff")
    grid.set(x + 3, y + 3, "#fff8d6")


def build_armory() -> str:
    W, H, SCALE = 320, 38, 5
    g = Grid(W, H)
    bw, bh, gap = 76, 15, 4
    x_positions = [2, 82, 162, 242]
    y_positions = [2, 21]
    for idx, (label, hi, mid, lo) in enumerate(BADGES):
        col = idx % 4
        row = idx // 4
        x0 = x_positions[col]
        y0 = y_positions[row]
        x1 = x0 + bw - 1
        y1 = y0 + bh - 1
        # shadow and body
        g.rect(x0 + 1, y0 + 1, bw, bh, "#04060d")
        g.rect(x0, y0, bw, bh, "#0c1124")
        # inner checker texture at top and bottom
        for xx in range(x0 + 2, x1 - 1):
            if (xx + row) % 4 == 0:
                g.set(xx, y0 + 1, "#141c38")
                g.set(xx, y1 - 1, "#09101e")
        # border
        g.hline(y0, x0 + 2, x1 - 2, "#d4a24b")
        g.hline(y1, x0 + 2, x1 - 2, "#6f4c25")
        g.vline(x0, y0 + 2, y1 - 2, "#b7843a")
        g.vline(x1, y0 + 2, y1 - 2, "#6f4c25")
        for cx, cy in ((x0 + 1, y0 + 1), (x1 - 1, y0 + 1), (x0 + 1, y1 - 1), (x1 - 1, y1 - 1)):
            g.set(cx, cy, "#c7933f")
        # bright corner glints
        g.set(x0 + 1, y0, "#ffe27a")
        g.set(x0 + 2, y0, "#ffe27a")
        g.set(x1 - 1, y1, "#b7843a")
        g.set(x1, y1 - 1, "#b7843a")
        # corner cut corners remain transparent for a pixel-chamfer look
        g.set(x0, y0, None)
        g.set(x1, y0, None)
        g.set(x0, y1, None)
        g.set(x1, y1, None)
        # gem + label
        draw_gem(g, x0 + 5, y0 + 4, hi, mid, lo)
        draw_text(
            g, label, x0 + 16, y0 + 4, 1,
            ("#fff8e1", "#fff2cf", "#fbe7bb", "#f5dca8", "#efd09a", "#e9c58c", "#dcb47c"),
            shadow="#1c1324",
        )
    return svg_document(
        W, H, SCALE,
        grid_to_rects(g),
        "Armory badges",
        "Eight pixel-art gem badges: PHP, Laravel, Livewire, NativePHP, TypeScript, Python, CSS and Git.",
    )


# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------

def build_footer() -> str:
    W, H, SCALE = 320, 48, 5
    g = Grid(W, H)
    x0, y0, x1, y1 = 18, 5, 301, 42
    # shadow + plaque body
    g.rect(x0 + 2, y0 + 2, x1 - x0 + 1, y1 - y0 + 1, "#04060d")
    g.rect(x0, y0, x1 - x0 + 1, y1 - y0 + 1, "#0b0f22")
    # checker micro-texture along top & bottom
    for xx in range(x0 + 3, x1 - 2):
        if xx % 3 == 0:
            g.set(xx, y0 + 2, "#141c38")
            g.set(xx, y1 - 2, "#0a0f1d")
    # outer border
    g.hline(y0, x0 + 3, x1 - 3, "#d4a24b")
    g.hline(y1, x0 + 3, x1 - 3, "#7e5626")
    g.vline(x0, y0 + 3, y1 - 3, "#b7843a")
    g.vline(x1, y0 + 3, y1 - 3, "#7e5626")
    # stepped corners
    for cx, cy, sx, sy in ((x0 + 2, y0 + 2, 1, 1), (x1 - 2, y0 + 2, -1, 1), (x0 + 2, y1 - 2, 1, -1), (x1 - 2, y1 - 2, -1, -1)):
        g.set(cx, cy, "#c7933f")
        g.set(cx - sx, cy, "#c7933f")
        g.set(cx, cy - sy, "#c7933f")
        g.set(cx - sx, cy - sy, None)
    # extra gold corner deco
    for cx, cy, sx, sy in ((x0 + 2, y0 + 2, 1, 1), (x1 - 2, y0 + 2, -1, 1)):
        g.set(cx, cy, "#ffe27a")
        g.set(cx + sx, cy, "#ffe27a")
        g.set(cx, cy + sy, "#ffe27a")

    # little crests left and right
    draw_crest(g, x0 + 10, y0 + 12)
    # mirrored-ish tiny sword on the other side
    sx = x1 - 18
    for yy in range(y0 + 12, y0 + 27):
        g.set(sx + 4, yy, "#ffe27a" if yy % 5 else "#fff8d6")
        g.set(sx + 3, yy, "#c7933f")
        g.set(sx + 5, yy, "#8e5b25")
    g.set(sx + 4, y0 + 11, "#fff8d6")
    g.hline(y0 + 27, sx, sx + 8, "#c7933f")
    g.hline(y0 + 28, sx + 1, sx + 7, "#7e5626")
    g.set(sx + 4, y0 + 29, "#c7933f")
    g.set(sx + 4, y0 + 30, "#ffe27a")

    # Headline
    head = "THE QUEST CONTINUES"
    head_colors = ("#fff8d6", "#fff3c2", "#ffe58a", "#ffd768", "#f6bd4d", "#e7a13a", "#c97f2f")
    draw_text(
        g, head, 160, 10, 2, head_colors,
        align="center", outline="#100a1b", shadow="#2a172a", shadow_offset=(1, 1),
    )
    # Subline
    sub = "THANK YOU FOR VISITING · PRESS START"
    draw_text(
        g, sub, 160, 29, 1,
        ("#f7e7c9", "#f1dcb9", "#f1dcb9", "#e7cfa8", "#e7cfa8", "#d9bc92", "#d9bc92"),
        align="center", outline="#0b0814", shadow="#2a172a",
    )
    # flanking stars beside headline
    for cx, cy in ((66, 17), (254, 17)):
        g.set(cx, cy, "#fff8d6")
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            g.set(cx + dx, cy + dy, "#ffe27a")
        for dx, dy in ((2, 0), (-2, 0), (0, 2), (0, -2)):
            g.set(cx + dx, cy + dy, "#c7933f")
    return svg_document(
        W, H, SCALE,
        grid_to_rects(g),
        "The quest continues",
        "Pixel-art footer plaque reading: The quest continues. Thank you for visiting, press start again.",
    )


# ---------------------------------------------------------------------------
# Entrypoint
# ---------------------------------------------------------------------------

def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    files = {
        "hero.svg": build_hero(),
        "divider.svg": build_divider(),
        "armory.svg": build_armory(),
        "section-character-sheet.svg": build_section_label(
            "CHARACTER SHEET",
            "Character sheet",
            "Pixel-art section heading reading: Character Sheet.",
        ),
        "section-armory.svg": build_section_label(
            "ARMORY",
            "Armory",
            "Pixel-art section heading reading: Armory.",
        ),
        "section-active-quests.svg": build_section_label(
            "ACTIVE QUESTS",
            "Active quests",
            "Pixel-art section heading reading: Active Quests.",
        ),
        "footer.svg": build_footer(),
    }
    for name, content in files.items():
        target = ASSETS / name
        target.write_text(content, encoding="utf-8", newline="\n")
        print(f"wrote {target.relative_to(ROOT)} ({len(content):,} bytes)")


if __name__ == "__main__":
    main()
