#!/usr/bin/env python3
"""Build the original pixel-art SVG assets for Pardofel1s/Pardofel1s.

Zero third-party dependencies. Every shape is drawn as integer pixel rectangles
so the SVGs stay crisp inside GitHub READMEs and do not depend on web fonts.
"""

from __future__ import annotations

import html
import math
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
# Hero banner: "The Pixel Knighthood" autumn forest scene (400x150 @ 4x)
# ---------------------------------------------------------------------------

BANNER_W, BANNER_H, BANNER_SCALE = 400, 150, 4
W, H, SCALE = BANNER_W, BANNER_H, BANNER_SCALE
MOON_CX, MOON_CY, MOON_R = 116, 41, 19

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


def bayer(x: int, y: int) -> float:
    return (BAYER4[y % 4][x % 4] + 0.5) / 16.0


def clamp(v: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, v))


def quant(color: str, step: int = 4) -> str:
    r, g, b = hex_to_rgb(color)
    return "#%02x%02x%02x" % tuple(min(255, round(v / step) * step) for v in (r, g, b))


def hash01(x: int, y: int, seed: int = 0) -> float:
    n = (x * 374761393 + y * 668265263 + seed * 2246822519) & 0xFFFFFFFF
    n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
    n = n ^ (n >> 16)
    return (n & 0xFFFFFF) / float(0xFFFFFF)


# ---------------------------------------------------------------------------
# Sky
# ---------------------------------------------------------------------------

SKY_STOPS = [
    (0, "#060a1b"),
    (14, "#0a1230"),
    (30, "#101c44"),
    (48, "#172755"),
    (66, "#1e3060"),
    (82, "#243864"),
    (94, "#293a60"),
    (106, "#293453"),
    (118, "#222a43"),
    (132, "#1a2034"),
    (150, "#121626"),
]


def sky_base(x: int, y: int) -> str:
    for i in range(len(SKY_STOPS) - 1):
        y0, c0 = SKY_STOPS[i]
        y1, c1 = SKY_STOPS[i + 1]
        if y0 <= y < y1:
            t = (y - y0) / (y1 - y0)
            return c1 if t > bayer(x, y) else c0
    return SKY_STOPS[-1][1]


def paint_sky(g: Grid) -> None:
    for y in range(H):
        for x in range(W):
            g.set(x, y, sky_base(x, y))
    # moon glow
    for y in range(H):
        for x in range(W):
            d = math.hypot(x - MOON_CX, y - MOON_CY)
            if d >= 104:
                continue
            s = (1 - d / 104) ** 1.9 * 0.95
            q = clamp(int(s * 7 + bayer(x, y)) / 7, 0, 1)
            if q > 0:
                warm = mix("#ffc46a", "#f7a94f", clamp(d / 104))
                g.set(x, y, quant(mix(g.get(x, y), warm, q * 0.85)))
    # horizon afterglow centred behind the castle
    for y in range(84, 136):
        for x in range(W):
            fx = clamp(1 - abs(x - 118) / 268)
            fy = math.exp(-((y - 110) / 14.5) ** 2)
            s = fx ** 1.4 * fy * 0.62
            if s <= 0.02:
                continue
            q = clamp(int(s * 7 + bayer(x, y)) / 7, 0, 1)
            if q > 0:
                warm = mix("#f59b4a", "#e2603a", clamp((y - 96) / 30))
                g.set(x, y, quant(mix(g.get(x, y), warm, q)))


def draw_stars(g: Grid) -> None:
    rng = random.Random(1207)
    stars = []
    # upper strip, sparse across the right where text lives
    for _ in range(70):
        x = rng.randint(2, W - 3)
        y = rng.randint(1, 58)
        if math.hypot(x - MOON_CX, y - MOON_CY) < 34:
            continue
        if 170 <= x <= 386 and 18 <= y <= 122:
            continue
        stars.append((x, y, rng.choice(["#fff0be", "#fff7df", "#b8d0ff", "#ffe3a8", "#d7c4ff"]), rng.random() < 0.14))
    for x, y, col, big in stars:
        g.set(x, y, col)
        if big:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if g.get(nx, ny) is not None:
                    g.set(nx, ny, mix(g.get(nx, ny), col, 0.55))


def draw_moon(g: Grid) -> None:
    cx, cy, r = MOON_CX, MOON_CY, MOON_R
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            d = math.hypot(x - cx, y - cy)
            if d > r:
                continue
            dx, dy = x - cx, y - cy
            col = "#ffe6a8"
            face = dx * 0.62 + dy * 0.78
            if d > r - 1.4 and face < -3.5:
                col = "#fff7da"
            elif d > r - 2.2 and face > 2.5:
                col = "#e6b060"
            elif d > r - 3.0 and face < -7.5:
                col = "#fff2c8"
            g.set(x, y, col)
    craters = [
        (-7, -6, 2.4, "#f1cd86"),
        (-7, -6, 1.1, "#e3b76c"),
        (4, -8, 1.6, "#f3d494"),
        (8, -1, 2.4, "#edc47c"),
        (8, -1, 1.2, "#dfae62"),
        (2, 5, 2.8, "#eec77e"),
        (2, 5, 1.3, "#dcab61"),
        (-8, 6, 2.2, "#efcb85"),
        (-8, 6, 1.0, "#dfb066"),
        (-1, -2, 1.2, "#f4d695"),
    ]
    for dx, dy, cr, col in craters:
        for y in range(int(cy + dy - cr) - 1, int(cy + dy + cr) + 2):
            for x in range(int(cx + dx - cr) - 1, int(cx + dx + cr) + 2):
                if (x - (cx + dx)) ** 2 + (y - (cy + dy)) ** 2 <= cr * cr and math.hypot(x - cx, y - cy) <= r - 1.2:
                    g.set(x, y, col)


# ---------------------------------------------------------------------------
# Mountains & distant forest
# ---------------------------------------------------------------------------

def draw_ridge(
    g: Grid,
    peaks: list[tuple[int, int, float]],
    base_y: int,
    dark: str,
    mid: str,
    lit: str,
    rim_range: tuple[int, int] | None = None,
) -> None:
    for x in range(W):
        top = base_y
        p_it = None
        for px, py, slope in peaks:
            val = py + abs(x - px) * slope
            if val < top:
                top = int(round(val))
                p_it = (px, py)
        if top >= base_y or p_it is None:
            continue
        px, py = p_it
        for y in range(top, base_y):
            depth = y - top
            # lit left face toward moon, shaded right face
            if depth == 0:
                col = lit if (px <= x) == (px >= 110) else mix(lit, mid, 0.55)
            elif depth <= 2:
                col = mix(lit, mid, 0.45 + depth * 0.15)
            elif depth <= 6:
                col = mid
            else:
                col = dark
            if depth > 6 and (x * 3 + y * 5 + (px or 0)) % 23 == 0:
                col = mix(dark, mid, 0.5)
            g.set(x, y, col)


def draw_pine(g: Grid, cx: int, base_y: int, h: int, hw: int, dark: str, mid: str, lit: str, trunk: str) -> None:
    top = base_y - h
    for y in range(top, base_y - 2):
        t = (y - top) / max(1, h - 1)
        tier = min(2, int(t * 3))
        # tiered silhouette: saw-tooth tiers
        local = (t * 3) - tier
        width = hw * (0.16 + 0.36 * tier + 0.50 * local)
        w = max(1, int(round(width)))
        for x in range(cx - w, cx + w + 1):
            if x == cx - w:
                col = lit
            elif x < cx - w + 2:
                col = mid
            elif x > cx + w - 2:
                col = dark
            else:
                col = mid if hash01(x, y, cx) > 0.3 else dark
            g.set(x, y, col)
    for y in range(base_y - 3, base_y + 1):
        g.set(cx, y, trunk)
        g.set(cx - 1, y, trunk) if y < base_y else None


def draw_treeline(g: Grid) -> None:
    dark, mid, lit, trunk = "#0e1a2b", "#16263a", "#3a3f5c", "#1a1a2a"
    pines = [
        (4, 120, 24, 9), (18, 120, 17, 7), (33, 121, 21, 8), (50, 121, 15, 6),
        (68, 121, 18, 7), (80, 122, 13, 5), (178, 122, 13, 5), (192, 121, 17, 6),
        (208, 121, 14, 5), (228, 122, 16, 6), (245, 122, 11, 4), (264, 121, 14, 5),
        (282, 122, 11, 4), (302, 122, 13, 5), (322, 122, 10, 4), (342, 122, 13, 5),
        (362, 122, 11, 4), (378, 121, 15, 6), (390, 121, 12, 5),
    ]
    for cx, by, h, hw in pines:
        draw_pine(g, cx, by, h, hw, dark, mid, lit, trunk)
    # rounded far bushes between the pines
    for cx, by, r, sd in [(12, 121, 7, 1), (41, 121, 6, 2), (60, 122, 6, 3), (186, 122, 6, 4), (216, 122, 7, 5), (254, 122, 6, 6), (292, 122, 6, 7), (330, 122, 7, 8), (352, 122, 6, 9), (371, 122, 6, 10)]:
        for y in range(by - r, by + 1):
            for x in range(cx - r - 2, cx + r + 3):
                d = ((x - cx) / (r + 2)) ** 2 + ((y - by) / r) ** 2
                if d <= 1 and hash01(x, y, sd) > 0.1:
                    g.set(x, y, mid if y < by - r * 0.4 else dark)


# ---------------------------------------------------------------------------
# Castle on the hill
# ---------------------------------------------------------------------------

def draw_tower(
    g: Grid,
    x0: int,
    x1: int,
    y_top: int,
    y_bot: int,
    apex_x: int,
    apex_y: int,
    roof_hw: int,
    wall_base: str = "#151a35",
    wall_lit: str = "#2c3760",
    wall_dark: str = "#0c1024",
    roof_lit: str = "#6c4d7a",
    roof_mid: str = "#3c2b57",
    roof_dark: str = "#221a3c",
    warm_lit: str = "#a56a7c",
) -> None:
    # walls
    for x in range(x0, x1 + 1):
        for y in range(y_top, y_bot + 1):
            if x == x0:
                col = wall_lit
            elif x <= x0 + 1:
                col = mix(wall_lit, wall_base, 0.5)
            elif x >= x1:
                col = wall_dark
            elif x >= x1 - 1:
                col = mix(wall_base, wall_dark, 0.5)
            else:
                col = wall_base
                if (x * 7 + y * 3) % 29 == 0:
                    col = mix(wall_base, wall_lit, 0.45)
            g.set(x, y, col)
    # roof cone
    height = max(1, y_top - apex_y)
    for y in range(apex_y, y_top):
        t = (y - apex_y) / height
        half = int(round(roof_hw * t))
        for x in range(apex_x - half, apex_x + half + 1):
            u = (x - (apex_x - half)) / max(1, 2 * half)
            if x <= apex_x - half + 1:
                col = roof_lit
            elif x >= apex_x + half - 1:
                col = roof_dark
            elif u < 0.45:
                col = warm_lit if (y % 5 != 0) else roof_lit
            elif u < 0.72:
                col = roof_mid
            else:
                col = mix(roof_mid, roof_dark, 0.5)
            if (y + x * 2) % 9 == 0 and half > 2:
                col = mix(col, roof_dark, 0.35)
            g.set(x, y, col)
    # eave shadow
    for x in range(max(0, apex_x - roof_hw - 1), min(W - 1, apex_x + roof_hw + 2) + 1):
        g.set(x, y_top, wall_dark)
    g.set(apex_x, apex_y, warm_lit)
    g.set(apex_x, apex_y - 1, warm_lit)


def draw_window(g: Grid, x: int, y: int, w: int, h: int, wall_cols: tuple[str, ...]) -> None:
    # warm halo on surrounding stone
    for yy in range(y - 2, y + h + 1):
        for xx in range(x - 2, x + w + 1):
            if 0 <= xx < W and 0 <= yy < H and g.get(xx, yy) in wall_cols:
                d = max(abs(xx - x), abs(yy - y))
                if d == 2 and (xx + yy) % 2 == 0:
                    continue
                g.set(xx, yy, "#5e352d" if d == 1 else "#3b2229")
    for yy in range(y, y + h):
        for xx in range(x, x + w):
            col = "#ffd36a"
            if yy == y:
                col = "#fff0b0"
            elif yy == y + h - 1:
                col = "#e69a3e"
            elif xx == x + w - 1:
                col = "#f2a94a"
            g.set(xx, yy, col)


def draw_hero_castle(g: Grid) -> None:
    wall_cols = ("#151a35", "#2c3760", "#0c1024", "#1f2748")
    # far-left tower
    draw_tower(g, 86, 95, 90, 116, 90, 76, 6)
    # left tower
    draw_tower(g, 98, 111, 80, 116, 104, 60, 9)
    # connecting wall left
    for y in range(97, 117):
        for x in range(110, 119):
            g.set(x, y, "#121730" if x < 118 else "#0d1126")
    for bx in (111, 114, 117):
        for yy in range(94, 97):
            g.set(bx, yy, "#1b2240")
            g.set(bx + 1 if bx + 1 < 118 else bx, yy, "#10142a")
    # keep
    draw_tower(g, 117, 149, 76, 116, 133, 58, 11)
    # crenellations along keep top
    for bx in (117, 118, 119, 123, 124, 125, 128, 129, 130, 137, 138, 139, 142, 143, 144, 147, 148):
        g.set(bx, 74, "#2c3760")
        g.set(bx, 75, "#1b2240")
        g.set(bx, 73, "#3b4878" if bx % 2 else "#2c3760")
    # central spire tower
    draw_tower(g, 125, 141, 60, 116, 133, 40, 11, warm_lit="#b87a86")
    # right tower
    draw_tower(g, 146, 161, 86, 116, 154, 66, 9, warm_lit="#b87a86")
    # far right tower
    draw_tower(g, 161, 169, 96, 116, 165, 84, 5, warm_lit="#b87a86")
    # small linking wall right
    for y in range(102, 117):
        for x in range(159, 163):
            g.set(x, y, "#121730")
    # gatehouse protrusion + arch
    for x in range(122, 144):
        for y in range(98, 116):
            if x in (122, 123):
                col = "#2c3760"
            elif x in (142, 143):
                col = "#0c1024"
            else:
                col = "#151a35"
            g.set(x, y, col)
    for bx in (122, 123, 126, 127, 130, 131, 134, 135, 138, 139, 142, 143):
        g.set(bx, 96, "#2c3760")
        g.set(bx, 97, "#1b2240")
    # gate glowing opening
    for y in range(104, 117):
        half = 5 if y >= 107 else (4 if y == 106 else 3)
        for x in range(133 - half, 134 + half):
            if y == 104 and abs(x - 133.5) > 2:
                continue
            col = mix("#ffd36a", "#e0702c", clamp((y - 104) / 13))
            if abs(x - 133.5) <= 1.2:
                col = mix(col, "#fff2b8", 0.55)
            if x in (130, 137) and y >= 108:
                col = "#3a2018"
            g.set(x, y, col)
    # gate arch stones
    for (x, y, c) in [(127, 104, "#2f3a62"), (128, 103, "#3a4774"), (129, 102, "#3a4774"), (130, 102, "#2c3760"), (131, 101, "#3a4774"), (132, 101, "#2c3760"), (133, 101, "#3a4774"), (134, 101, "#2c3760"), (135, 101, "#3a4774"), (136, 102, "#2c3760"), (137, 102, "#3a4774"), (138, 103, "#2c3760"), (139, 104, "#2f3a62")]:
        g.set(x, y, c)
    # portcullis
    for x in (131, 133, 135, 137):
        for y in range(106, 114):
            if x > 133 and y < 108:
                continue
            g.set(x, y, "#3b201b")
    # steps
    for i, (x0, x1, y, c) in enumerate([
        (126, 141, 116, "#2c3558"), (125, 142, 117, "#3a4670"), (123, 144, 118, "#232c4c"), (121, 146, 119, "#1a213c"),
    ]):
        for x in range(x0, x1 + 1):
            g.set(x, y, c)
            if i < 2 and (x + y) % 4 == 0:
                g.set(x, y, "#4d5d8a")
    # small banners beside gate
    for bx in (124, 141):
        for y in range(100, 108):
            g.set(bx, y, "#8f1c30" if y < 106 else "#5e1222")
            g.set(bx + 1, y, "#b3263c" if y < 106 else "#7c172a")
        g.set(bx, 100, "#e0a43a")
        g.set(bx + 1, 100, "#c88f36")
        g.set(bx + 1, 103, "#ffd76a")
    # flagpole + waving pennant on central spire
    for y in range(26, 41):
        g.set(133, y, "#e0b25a" if y % 4 else "#b98a3f")
    g.set(133, 25, "#fff0b0")
    flag = [
        (134, 27, "#c93448"), (135, 27, "#e95460"), (136, 28, "#b3263c"), (137, 28, "#e95460"), (138, 29, "#b3263c"), (139, 29, "#e95460"), (140, 30, "#b3263c"), (141, 30, "#d9465a"), (142, 31, "#a8213a"), (143, 31, "#c93448"), (144, 32, "#8f1c30"),
        (134, 28, "#b3263c"), (135, 28, "#d9465a"), (136, 28, "#c93448"), (137, 29, "#b3263c"), (138, 29, "#d9465a"), (139, 30, "#b3263c"), (140, 30, "#d9465a"), (141, 31, "#b3263c"), (142, 31, "#c93448"), (143, 32, "#9b2034"),
        (134, 29, "#8f1c30"), (135, 29, "#b3263c"), (136, 29, "#9b2034"), (137, 30, "#8f1c30"), (138, 30, "#b3263c"), (139, 31, "#9b2034"), (140, 31, "#b3263c"), (141, 32, "#8f1c30"),
        (134, 30, "#6e1526"), (135, 30, "#8f1c30"), (136, 30, "#7c172a"), (137, 31, "#6e1526"), (138, 31, "#8f1c30"),
    ]
    for x, y, c in flag:
        g.set(x, y, c)
    # lit windows
    draw_window(g, 132, 66, 2, 5, wall_cols)
    draw_window(g, 128, 82, 2, 4, wall_cols)
    draw_window(g, 120, 82, 2, 5, wall_cols)
    draw_window(g, 143, 84, 2, 5, wall_cols)
    draw_window(g, 103, 88, 2, 4, wall_cols)
    draw_window(g, 153, 93, 2, 4, wall_cols)
    draw_window(g, 90, 98, 1, 3, wall_cols)
    draw_window(g, 165, 102, 1, 3, wall_cols)
    # tiny hanging banners on keep
    for bx, y0 in ((119, 80), (146, 82)):
        for y in range(y0, y0 + 8):
            col = "#9b2034" if y < y0 + 6 else "#6e1526"
            g.set(bx, y, col)
            g.set(bx + 1, y, "#c93448" if y < y0 + 6 else "#8f1c30")
        g.set(bx, y0, "#f2be50")
        g.set(bx + 1, y0, "#c88f36")
        g.set(bx + 1, y0 + 3, "#ffd76a")


def draw_castle_hill(g: Grid) -> None:
    cx, cy, rx, ry = 132, 129, 68, 16
    for x in range(cx - rx, cx + rx + 1):
        dx = (x - cx) / rx
        top = cy - ry * math.sqrt(max(0.0, 1 - dx * dx))
        ty = int(round(top))
        for y in range(ty, 134):
            depth = y - ty
            if depth == 0:
                col = "#5c6b4c" if abs(dx) > 0.25 else "#3b4a44"
            elif depth <= 2:
                col = mix("#3f5140", "#263340", depth / 3)
            elif depth <= 6:
                col = "#233242" if (x * 3 + y * 7) % 11 else "#2f3f50"
            else:
                col = "#182333" if (x + y) % 5 else "#121b2b"
            if abs(dx) < 0.38 and y > 117:
                col = mix(col, "#5e3a2d", 0.25)
            g.set(x, y, col)
    # grassy tufts on the silhouette
    for tx in range(cx - rx + 3, cx + rx - 2, 5):
        dx = (tx - cx) / rx
        ty = int(round(cy - ry * math.sqrt(max(0.0, 1 - dx * dx))))
        if abs(tx - 132) < 11:
            continue
        g.set(tx, ty - 1, "#6f8256")
        g.set(tx + 1, ty - 2, "#8a9b60")
        g.set(tx + 2, ty - 1, "#4c6048")


# ---------------------------------------------------------------------------
# Foliage puffs
# ---------------------------------------------------------------------------

PAL_RED = ("#2d1220", "#551824", "#84212b", "#b23634", "#de5c3e", "#f89a58")
PAL_ORANGE = ("#34141d", "#632220", "#9b3a21", "#d16224", "#f39433", "#ffd06a")
PAL_GOLD = ("#3a191d", "#722e20", "#ad4f22", "#e08228", "#f8b23c", "#ffe27a")
PAL_DEEP = ("#24101c", "#451622", "#6e1f26", "#982c2c", "#c24936", "#eb7448")
PAL_GREEN = ("#0a1c20", "#10292b", "#193c34", "#26553e", "#3a7449", "#5f9a5c")
PAL_FAR = ("#151b32", "#1e2540", "#2b2c47", "#3f3249", "#5b3d4b", "#7a4d4e")
PAL_SHRUB = ("#24111c", "#451a22", "#6e2523", "#9a3924", "#c75a27", "#ec8a3a")


def puff(g: Grid, cx: float, cy: float, r: float, pal: tuple[str, ...], seed: int, squash: float = 0.88) -> None:
    x0, x1 = int(cx - r - 2), int(cx + r + 2)
    y0, y1 = int(cy - r * squash - 2), int(cy + r * squash + 2)
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if not (0 <= x < W and 0 <= y < H):
                continue
            dx = (x - cx) / r
            dy = (y - cy) / (r * squash)
            d2 = dx * dx + dy * dy
            if d2 > 1.0:
                continue
            # scalloped, leafy edge
            if d2 > 0.80 and hash01(x, y, seed * 3 + 1) < 0.30:
                continue
            v = -(dx * 0.58 + dy * 0.72)  # upper-left is lit
            v += (hash01(x, y, seed) - 0.5) * 0.55
            # darken the lower-right rim
            if d2 > 0.72 and (dx * 0.6 + dy * 0.8) > 0.25:
                v -= 0.38
            # small leaf-cluster texture
            sp = hash01(x, y, seed + 41)
            if sp < 0.07:
                v += 0.34
            elif sp > 0.93:
                v -= 0.30
            if v > 0.66:
                col = pal[5]
            elif v > 0.34:
                col = pal[4]
            elif v > 0.02:
                col = pal[3]
            elif v > -0.30:
                col = pal[2]
            elif v > -0.62:
                col = pal[1]
            else:
                col = pal[0]
            g.set(x, y, col)


def draw_leaf_clusters(g: Grid, clusters: list[tuple[float, float, float, tuple[str, ...], int]]) -> None:
    for cx, cy, r, pal, seed in clusters:
        puff(g, cx, cy, r, pal, seed)


def draw_mid_trees(g: Grid) -> None:
    # far autumn tree behind knight/castle left
    for y in range(84, 127):
        w = 2 if y < 104 else 3
        for x in range(84 - w, 85 + w):
            g.set(x, y, "#22151c" if x < 85 else "#4c2d25")
    g.set(84, 108, "#7a4630")
    clusters = [
        (86, 81, 15, PAL_GOLD, 101),
        (73, 86, 10, PAL_ORANGE, 102),
        (99, 86, 10, PAL_GOLD, 103),
        (78, 70, 10, PAL_ORANGE, 104),
        (93, 70, 9, PAL_RED, 105),
        (86, 60, 7, PAL_GOLD, 106),
    ]
    draw_leaf_clusters(g, clusters)
    # shadowed underside on the trunk side
    # small leaf scatter around the crown
    for i in range(26):
        x = 62 + int(hash01(i, 1, 7) * 50)
        y = 52 + int(hash01(i, 2, 7) * 44)
        if hash01(i, 3, 7) < 0.55:
            c = [PAL_GOLD[4], PAL_ORANGE[4], PAL_RED[4], PAL_GOLD[5]][i % 4]
            g.set(x, y, c)
            if i % 3 == 0:
                g.set(x + 1, y, mix(c, "#7a2a1e", 0.4))


def draw_shrubs(g: Grid) -> None:
    shrubs = [
        (188, 122, 9, PAL_SHRUB, 201), (204, 120, 10, PAL_SHRUB, 202), (221, 123, 8, PAL_RED, 203),
        (240, 121, 9, PAL_SHRUB, 204), (260, 124, 8, PAL_DEEP, 205), (280, 122, 9, PAL_SHRUB, 206),
        (300, 124, 8, PAL_RED, 207), (322, 122, 10, PAL_SHRUB, 208), (343, 124, 8, PAL_DEEP, 209),
        (362, 121, 10, PAL_SHRUB, 210), (381, 123, 8, PAL_RED, 211),
    ]
    for cx, cy, r, pal, seed in shrubs:
        puff(g, cx, cy, r, pal, seed, squash=0.82)
    # little warm rim leaves
    for x, y, c in [(186, 114, "#f2a63a"), (198, 111, "#e8822c"), (216, 116, "#f2a63a"), (247, 114, "#e8822c"), (287, 115, "#f2a63a"), (328, 113, "#e8822c"), (369, 112, "#f2a63a"), (389, 117, "#e8822c")]:
        g.set(x, y, c)


# ---------------------------------------------------------------------------
# Ground, path, campfire
# ---------------------------------------------------------------------------

def ground_top(x: int) -> int:
    v = 125.4 + 1.5 * math.sin(x * 0.052 + 0.7) + 0.7 * math.sin(x * 0.13 + 1.3)
    return int(round(v))


def draw_ground(g: Grid) -> None:
    for x in range(W):
        top = ground_top(x)
        for y in range(top, H):
            d = y - top
            h = hash01(x, y, 31)
            if d == 0:
                col = "#3f5c36" if h > 0.35 else "#2d482f"
            elif d == 1:
                col = "#2c462c" if h > 0.3 else "#233c2a"
            elif d == 2:
                col = "#1d3428" if h > 0.25 else "#263d2a"
            elif d <= 5:
                col = "#162a24" if h > 0.35 else "#192e26"
            elif d <= 10:
                col = "#111f1f" if h > 0.3 else "#0f1b1c"
            else:
                col = "#0b1418" if h > 0.3 else "#0a1116"
            g.set(x, y, col)
    # subtle strata / moss patches
    for i in range(120):
        x = int(hash01(i, 5, 12) * W)
        y = ground_top(x) + 2 + int(hash01(i, 6, 12) * 22)
        c = ["#243b2b", "#1f3328", "#2a4430", "#1a2a27"][i % 4]
        g.set(x, y, c)
        if i % 3 == 0:
            g.set(x + 1, y, c)
            g.set(x, y + 1, mix(c, "#0b1418", 0.4))
    # grass tufts along ridge
    for tx in range(2, W - 2, 6):
        if hash01(tx, 9, 4) < 0.42:
            continue
        top = ground_top(tx)
        c_hi = "#6f8a4a" if tx < 90 or tx > 200 else "#557744"
        g.set(tx, top - 1, c_hi)
        g.set(tx + 1, top - 2, "#8ca45c" if hash01(tx, 2, 4) > 0.5 else c_hi)
        g.set(tx + 2, top - 1, "#3c5938")
    # campfire light pooling on the grass
    for y in range(122, H):
        for x in range(66, 140):
            d = math.hypot((x - 101) * 0.9, (y - 133) * 1.25)
            if d > 34:
                continue
            s = (1 - d / 34) ** 1.8 * 0.55
            q = clamp(int(s * 6 + bayer(x, y)) / 6, 0, 1)
            if q <= 0:
                continue
            cur = g.get(x, y)
            if cur is not None:
                g.set(x, y, quant(mix(cur, "#f08a3a", q * 0.75)))


def draw_path(g: Grid) -> None:
    for y in range(116, H):
        t = clamp((y - 116) / 34.0)
        cx = 133 + 36 * (t ** 1.7)
        hw = 4 + 34 * (t ** 1.22)
        x0 = int(round(cx - hw))
        x1 = int(round(cx + hw))
        row = y // 3
        stone_w = max(4, int(round(4 + 6 * t)))
        off = (row % 2) * (stone_w // 2) - int(t * 4)
        for x in range(max(0, x0), min(W - 1, x1) + 1):
            # ragged edges
            if (x == x0 or x == x1) and hash01(x, y, 77) < 0.45:
                continue
            gap = (y % 3 == 0) or ((x + off) % stone_w == 0)
            if gap:
                col = "#191722"
            else:
                h = hash01((x + off) // stone_w, row, 53)
                if y % 3 == 1:
                    col = "#7b7284" if h > 0.45 else "#6c6477"
                else:
                    col = "#4d4759" if h > 0.4 else "#443f52"
                if h > 0.86 and y % 3 == 1:
                    col = "#9a8d96"
            # warm spill from the gate near the top of the path
            if y < 126:
                col = quant(mix(col, "#f29b52", (1 - (y - 116) / 10) * 0.42))
            # gentle firelight on lower-left edge of the path
            elif y > 132 and x < 160:
                col = quant(mix(col, "#c26a3a", 0.12))
            g.set(x, y, col)
    # edge pebbles + tufts hugging the path
    for i, y in enumerate(range(121, 149, 4)):
        t = clamp((y - 116) / 34.0)
        cx = 133 + 36 * (t ** 1.7)
        hw = 4 + 34 * (t ** 1.22)
        for side in (-1, 1):
            ex = int(round(cx + side * (hw + 1)))
            g.set(ex, y, "#3d5a36")
            g.set(ex, y + 1, "#253d2c")
            if i % 2 == 0:
                g.set(ex + side, y, "#7b8c52")
    # fallen leaves scattered on the path
    for i in range(34):
        y = 122 + int(hash01(i, 3, 88) * 27)
        t = clamp((y - 116) / 34.0)
        cx = 133 + 36 * (t ** 1.7)
        hw = 4 + 34 * (t ** 1.22)
        x = int(cx + (hash01(i, 4, 88) * 2 - 1) * hw * 0.82)
        c = ["#e0832e", "#c85a25", "#f2a63a", "#a9411f"][i % 4]
        g.set(x, y, c)
        if i % 2 == 0:
            g.set(x + 1, y, mix(c, "#7a2a1e", 0.35))


def draw_campfire(g: Grid) -> None:
    # glow stones ring
    stones = [(92, 136), (94, 138), (97, 139), (101, 140), (105, 139), (109, 138), (111, 136), (110, 134), (92, 134)]
    for i, (sx, sy) in enumerate(stones):
        g.set(sx, sy, "#4a4d60")
        g.set(sx + 1, sy, "#6d6f82")
        g.set(sx, sy + 1, "#2b2d3c")
        if i % 2 == 0:
            g.set(sx - 1, sy, "#3a3c4c")
    # logs
    for i in range(8):
        g.set(95 + i, 135 - (1 if i < 4 else 0) + (0 if i < 4 else 0), "#5e3a22" if i < 5 else "#8a5630")
        g.set(95 + i, 136, "#38200f" if i % 2 else "#4a2b18")
        g.set(108 - i, 135, "#7a4a28" if i % 2 else "#5a3520")
        g.set(108 - i, 136, "#3a2212")
    # flame pixel art (x 94..108, y 121..134)
    flame = [
        "........w........",
        ".......wyw.......",
        ".......ywy....w..",
        "......wyyw...wy..",
        "..w...oyyo..wyy..",
        ".wy...oyyo..yyo..",
        ".yyw..oyyow.wyyo.",
        "wyyywoyyyywyyyyow",
        "wyyyyoyyyyyyyyyyw",
        ".oyyyyyyyyyyyyyo.",
        ".ooyyyyyyyyyyoo..",
        "..oooyyyyyyooo...",
        ".rroooyyyyoorr...",
        "rrrrooooooooorrrr",
    ]
    fmap = {
        "w": "#fff2b0", "y": "#ffc44a", "o": "#f47a26", "r": "#c93a2a",
    }
    for j, row in enumerate(flame):
        y = 121 + j
        for i, ch in enumerate(row):
            if ch == ".":
                continue
            x = 93 + i
            col = fmap[ch]
            # brighter core near the base
            if ch == "y" and 126 <= y <= 132 and abs(x - 100) <= 2:
                col = "#ffe07a"
            g.set(x, y, col)
    # hot embers above the flame
    for x, y, c in [(99, 118, "#ffd36a"), (104, 116, "#f47a26"), (107, 119, "#ffc44a"), (95, 120, "#ffc44a"), (102, 114, "#ff9a3a")]:
        g.set(x, y, c)


# ---------------------------------------------------------------------------
# Big framing trees
# ---------------------------------------------------------------------------

def draw_left_tree(g: Grid) -> None:
    # trunk + root flare
    for y in range(0, H):
        if y < 56:
            x1 = 10
        elif y < 96:
            x1 = 11 + int((y - 56) / 20)
        elif y < 120:
            x1 = 13 + int((y - 96) / 8)
        else:
            x1 = int(16 + (y - 120) * 0.72)
        for x in range(0, x1 + 1):
            if x >= x1 - 1:
                col = "#6b402b" if (x + y) % 7 else "#8a5233"
            elif x >= x1 - 3:
                col = "#4a2c24"
            else:
                col = "#2c1a1e" if (x * 5 + y * 3) % 11 else "#1e1218"
            g.set(x, y, col)
    # roots trailing right over the ground
    for y in range(130, 148):
        reach = int(18 + (y - 130) * 1.7 + 4 * math.sin(y * 0.6))
        for x in range(0, reach + 1):
            if x > reach - 2:
                col = "#6b402b" if (x + y) % 5 else "#8a5233"
            elif x > reach - 5:
                col = "#3a2320"
            else:
                col = "#22151a" if (x + y) % 3 else "#180f15"
            g.set(x, y, col)
    # bark knots and grooves
    for y in range(18, 126, 13):
        g.set(4 + (y // 13) % 3, y, "#120b11")
        g.set(5 + (y // 13) % 3, y + 1, "#120b11")
        g.set(7, y + 5, "#543125")
    # tiny bark highlights
    for i in range(26):
        y = 4 + i * 5
        x = 8 if y < 100 else 12 + (y - 100) // 6
        g.set(x, y, "#9a6038" if i % 3 else "#c07a44")
    # canopy
    clusters = [
        (10, 26, 15, PAL_DEEP, 301),
        (6, 10, 16, PAL_RED, 302),
        (24, 7, 14, PAL_ORANGE, 303),
        (42, 5, 12, PAL_GOLD, 304),
        (55, 11, 9, PAL_ORANGE, 305),
        (16, 22, 12, PAL_ORANGE, 306),
        (32, 19, 11, PAL_RED, 307),
        (46, 21, 9, PAL_GOLD, 308),
        (4, 36, 10, PAL_RED, 309),
        (21, 33, 8, PAL_ORANGE, 310),
        (59, 20, 6, PAL_GOLD, 311),
    ]
    draw_leaf_clusters(g, clusters)
    # dark underside near trunk junction
    for x, y, c in [(8, 30, "#2d1220"), (12, 32, "#451622"), (15, 29, "#551824"), (5, 27, "#2d1220")]:
        g.set(x, y, c)


def draw_right_tree(g: Grid) -> None:
    for y in range(0, H):
        if y < 64:
            x0 = 389
        elif y < 104:
            x0 = 387
        elif y < 124:
            x0 = 383 - int((y - 104) / 5)
        else:
            x0 = int(379 - (y - 124) * 0.8)
        for x in range(max(0, x0), W):
            if x <= x0 + 1:
                col = "#8a5233" if (x + y) % 6 else "#b8703f"
            elif x <= x0 + 3:
                col = "#5a3525"
            else:
                col = "#2e1c20" if (x * 3 + y * 5) % 13 else "#1e1319"
            g.set(x, y, col)
    # roots trailing left over the ground
    for y in range(132, 149):
        reach = int(384 - (y - 132) * 2.1 - 4 * math.sin(y * 0.55))
        for x in range(max(0, reach), W):
            if x < reach + 2:
                col = "#8a5233" if (x + y) % 5 else "#b8703f"
            elif x < reach + 5:
                col = "#4a2c24"
            else:
                col = "#23161b" if (x + y) % 3 else "#170f15"
            g.set(x, y, col)
    # grooves
    for y in range(14, 130, 15):
        g.set(393, y, "#140c12")
        g.set(392, y + 1, "#140c12")
        g.set(390, y + 6, "#6b402b")
    # canopy (kept above the text block; only x>=386 continues lower on the right edge)
    clusters = [
        (397, 10, 15, PAL_RED, 401),
        (382, 7, 12, PAL_ORANGE, 402),
        (369, 4, 10, PAL_GOLD, 403),
        (358, 1, 8, PAL_ORANGE, 404),
        (394, 26, 11, PAL_DEEP, 405),
        (382, 20, 8, PAL_GOLD, 406),
        (397, 40, 9, PAL_ORANGE, 407),
        (397, 54, 7, PAL_RED, 408),
    ]
    draw_leaf_clusters(g, clusters)
    for x, y, c in [(388, 30, "#451a22"), (390, 34, "#551824"), (394, 33, "#6e2523")]:
        g.set(x, y, c)


def draw_falling_leaves(g: Grid, rng: random.Random) -> None:
    # static drifting leaves (kept out of the typography block)
    spots = [
        (66, 40, "o"), (84, 46, "y"), (120, 64, "r"), (146, 30, "y"), (158, 52, "o"),
        (64, 58, "r"), (112, 74, "y"), (150, 88, "o"), (90, 100, "y"), (126, 100, "r"),
        (166, 68, "y"), (172, 34, "o"), (136, 22, "r"), (104, 20, "y"), (74, 98, "o"),
        (58, 82, "y"), (140, 112, "o"), (78, 116, "r"), (160, 118, "y"),
        (352, 74, "o"), (374, 88, "y"), (388, 108, "o"), (348, 106, "r"), (330, 66, "y"),
        (300, 28, "o"), (266, 16, "y"), (238, 14, "r"), (204, 18, "o"),
        (150, 130, "o"), (176, 128, "r"), (234, 130, "y"), (270, 136, "o"), (310, 142, "r"),
    ]
    cols = {"o": "#f0932f", "y": "#ffc857", "r": "#e2582f"}
    for i, (x, y, k) in enumerate(spots):
        c = cols[k]
        c2 = mix(c, "#7a2a1e", 0.35)
        g.set(x, y, c)
        if i % 3 == 0:
            g.set(x + 1, y, c2)
            g.set(x, y - 1, c2)
        elif i % 3 == 1:
            g.set(x + 1, y, c)
            g.set(x + 1, y + 1, c2)
        else:
            g.set(x, y + 1, c)
            g.set(x - 1, y + 1, c2)


# ---------------------------------------------------------------------------
# Knight sprite (62 x 94)
# ---------------------------------------------------------------------------

def build_hero_knight_sprite() -> list[list[str | None]]:
    KW, KH = 62, 94
    g: list[list[str | None]] = [[None] * KW for _ in range(KH)]

    def put(x: int, y: int, c: str) -> None:
        if 0 <= x < KW and 0 <= y < KH:
            g[y][x] = c

    def rect(x0: int, y0: int, x1: int, y1: int, c: str) -> None:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                put(x, y, c)

    OUT = "#120b17"
    SDD = "#1f2942"; SD = "#2f3d5c"; SM = "#4a5f88"; SL = "#728ab8"; SH = "#a9bfe3"; SW = "#e8f1ff"
    WARM = "#e8a057"; WARMI = "#ffd28a"
    GDD = "#5d3a18"; GD = "#8f5c24"; GM = "#c88f36"; GL = "#f2be50"; GH = "#ffe694"; GW = "#fff9de"
    RDD = "#3f0d19"; RD = "#5e1222"; RM = "#8d1c30"; RL = "#bd2f43"; RH = "#e95460"; RHI = "#ff8a8a"
    BD = "#34211a"; BM = "#553526"

    # ---------- CAPE ----------
    for y in range(36, 86):
        t = (y - 36) / 50
        ox = int(round(8 - 3 * t + (1.5 if 62 <= y <= 74 else 0)))
        ix = int(round(16 + 2 * t))
        for x in range(ox, ix + 1):
            if x <= ox + 1:
                c = RL if y < 60 else RM
            elif (x - ox) % 5 == 1:
                c = RD
            elif (x - ox) % 5 == 2:
                c = RM
            else:
                c = RD if y > 62 else RM
            put(x, y, c)
    for x, y in [(7, 86), (9, 87), (11, 85), (13, 87), (15, 85), (17, 86), (8, 88), (14, 88)]:
        put(x, y, RD)
    for y in range(36, 88):
        t = (y - 36) / 52
        ix = int(round(43 - 1 * t))
        ox = int(round(52 + 3 * t + (2 if 58 <= y <= 76 else 0)))
        for x in range(ix, ox + 1):
            d = x - ix
            if x >= ox - 1:
                c = RL if y < 58 else RM
            elif d % 6 == 2:
                c = RD
            elif d % 6 in (3, 4):
                c = RM
            else:
                c = RD if y > 60 else RM
            put(x, y, c)
    for x, y in [(54, 88), (56, 87), (58, 88), (51, 87), (53, 86)]:
        put(x, y, RD)

    # ---------- SHIELD ARM (viewer left) ----------
    for y in range(38, 50):
        for x in range(11, 19):
            c = SL if x <= 13 else SM if x <= 15 else SD
            put(x, y, c)
    for y in range(47, 52):
        for x in range(10, 18):
            if (x - 14) ** 2 + (y - 49) ** 2 <= 12:
                put(x, y, GL if y <= 48 and x <= 14 else GM if y <= 50 else GD)
    for y in range(51, 57):
        for x in range(13, 22):
            put(x, y, SM if x < 18 else SL if x == 18 else SM)

    # ---------- LEGS ----------
    for y in range(60, 84):
        t = (y - 60) / 24
        x0 = int(round(19 - 1.0 * t))
        for x in range(x0, 29):
            if x == x0:
                c = SH if y < 72 else SL
            elif x == x0 + 1:
                c = SL
            elif x <= 24:
                c = SM
            elif x <= 26:
                c = SD
            else:
                c = SDD
            put(x, y, c)
    for y in range(67, 73):
        for x in range(19, 29):
            if (x - 24) ** 2 / 26 + (y - 69.5) ** 2 / 7 <= 1.0:
                put(x, y, GH if y <= 68 and x <= 23 else GL if y <= 69 else GM if y <= 70 else GD)
                if x == 24 and y == 68:
                    put(x, y, GW)
    for y in range(60, 84):
        t = (y - 60) / 24
        x1 = int(round(42 + 1.0 * t))
        for x in range(33, x1 + 1):
            if x == 33:
                c = SDD
            elif x <= 36:
                c = SD
            elif x <= 39:
                c = SM
            elif x == x1:
                c = WARM if y > 66 else SL
            else:
                c = SL
            put(x, y, c)
    for y in range(67, 73):
        for x in range(32, 42):
            if (x - 37) ** 2 / 26 + (y - 69.5) ** 2 / 7 <= 1.0:
                put(x, y, GH if y <= 68 and x <= 36 else GL if y <= 69 else GM if y <= 70 else GD)
                if x == 37 and y == 68:
                    put(x, y, GW)
    for y in (74, 75):
        for x in range(34, 42):
            put(x, y, GM if y == 74 else GD)

    # ---------- BOOTS ----------
    for y in range(82, 89):
        for x in range(14, 29):
            if x < 16 and y < 84:
                continue
            if x > 28 and y < 84:
                continue
            if x < 15 or y == 88:
                continue
            if y == 82:
                c = SL if x < 26 else SM
            elif y == 83:
                c = SH if x < 18 else SL if x < 26 else SM
            elif y == 84:
                c = SM if x < 24 else SD
            elif y == 85:
                c = SD if x < 26 else SDD
            elif y == 86:
                c = SM if 14 <= x <= 20 else SD
            else:
                c = SDD
            put(x, y, c)
    for x, y, c in [(14, 85, GM), (15, 84, GL), (15, 85, GM), (16, 84, GL), (16, 85, GM), (17, 84, GM), (14, 84, GL), (14, 86, GD), (16, 86, GD)]:
        put(x, y, c)
    for y in range(82, 89):
        for x in range(32, 48):
            if x > 45 and y < 84:
                continue
            if x > 46 or y == 88:
                continue
            if x < 33 and y > 84:
                continue
            if y == 82:
                c = SM if x < 42 else WARM
            elif y == 83:
                c = SL if x < 41 else WARMI if x >= 43 else SM
            elif y == 84:
                c = SD if x < 42 else SM
            elif y == 85:
                c = SD if x < 42 else SDD
            elif y == 86:
                c = SD if x < 44 else SM
            else:
                c = SDD
            put(x, y, c)
    for x, y, c in [(46, 84, GL), (46, 85, GM), (45, 84, GM), (47, 84, GD), (46, 86, GD)]:
        put(x, y, c)
    for x in range(15, 29):
        put(x, 88, "#0d0a12")
    for x in range(33, 47):
        put(x, 88, "#0d0a12")

    # ---------- TABARD ----------
    for y in range(56, 77):
        for x in range(24, 38):
            put(x, y, RM)
    for x in range(24, 39):
        put(x, 56, GM)
        put(x, 57, GD)
    for y in range(58, 78):
        left_x = 24 if y < 70 else 24 + (y - 70) // 2
        right_x = 38 if y < 68 else 38 - (y - 68) // 2
        for x in range(left_x, right_x + 1):
            if x in (left_x, right_x):
                c = GM if y < 66 else GD
            elif (x - left_x) % 5 == 0:
                c = RL if y < 66 else RM
            elif (x - left_x) % 5 == 3:
                c = RD
            else:
                c = RM if y < 70 else RD
            put(x, y, c)
    for y in range(60, 72):
        put(31, y, GL if y < 70 else GM)
    for x in range(27, 36):
        put(x, 64, GL if 29 <= x <= 33 else GM)
    put(31, 59, GM)
    put(31, 58, GH)
    for y in range(73, 79):
        put(31, y, None)
        if y == 73:
            put(30, y, None)
            put(32, y, None)
        if y >= 76:
            put(30, y, None)
            put(32, y, None)

    # ---------- TORSO ----------
    for y in range(28, 57):
        t = (y - 28) / 29
        hw = int(round(11 + 1.5 * t))
        for x in range(31 - hw, 30 + hw):
            dx = x - 30
            if dx < -8:
                c = SH if y < 44 else SL
            elif dx < -5:
                c = SL
            elif dx < -1:
                c = SM
            elif dx <= 1:
                c = SH if 32 <= y <= 46 else SL
            elif dx <= 5:
                c = SM
            elif dx <= 8:
                c = SD
            else:
                c = WARM if y < 52 else SD
            put(x, y, c)
    for y in range(32, 46):
        put(23, y, SH if y in (34, 35, 40, 41) else SL)
    for x in range(22, 39):
        put(x, 29, GL if 25 <= x <= 34 else GM)
        put(x, 30, GD)
    for y in range(36, 47):
        put(30, y, GL if y < 44 else GM)
    put(30, 35, GH)
    for x in range(26, 35):
        put(x, 40, GL if 28 <= x <= 32 else GM)
    put(27, 39, GM); put(28, 38, GM); put(32, 39, GM); put(33, 38, GM)
    put(27, 41, GM); put(28, 42, GM); put(32, 41, GM); put(33, 42, GM)
    for x in range(20, 42):
        put(x, 54, GD)
        put(x, 55, GDD)
    for x in range(23, 39):
        put(x, 54, GM if x not in (29, 30, 31, 32) else GD)
        put(x, 55, GM if 29 <= x <= 32 else GD)
    for x in range(28, 34):
        put(x, 53, GL)
        put(x, 54, GH if x == 30 else GL)
        put(x, 55, GM)
        put(x, 56, GD)

    # ---------- PAULDRONS ----------
    def pauldron(cx: int, cy: int, rx: int, ry: int, left: bool) -> None:
        for y in range(cy - ry, cy + ry + 1):
            for x in range(cx - rx, cx + rx + 1):
                if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0:
                    v = (y - (cy - ry)) / (2 * ry)
                    u = (x - cx) / rx
                    if v < 0.18:
                        c = SH if not left else SW
                    elif v < 0.45:
                        c = SL if u < 0.2 else SM
                    elif v < 0.72:
                        c = SM if u < 0.3 else SD
                    else:
                        c = SD if u < 0.4 else SDD
                    put(x, y, c)
        for x in range(cx - rx, cx + rx + 1):
            for y in range(cy, cy + ry + 2):
                if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0 and ((x - cx) / rx) ** 2 + ((y - cy + 1) / ry) ** 2 > 1.0:
                    put(x, y, GL if x < cx else GM)
        for x in range(cx - rx + 2, cx + rx - 1):
            put(x, cy - 1, GL if x < cx + 1 else GD)

    pauldron(18, 33, 9, 7, True)
    pauldron(43, 33, 9, 7, False)
    for x, y in [(13, 32), (17, 29), (22, 32), (40, 29), (45, 32), (48, 33)]:
        put(x, y, GH)

    # ---------- SWORD ARM ----------
    for y in range(36, 49):
        for x in range(40, 49):
            c = SD if x < 42 else SM if x < 45 else SL if x < 47 else SD
            put(x, y, c)
    for y in range(45, 51):
        for x in range(39, 49):
            if ((x - 44) / 5) ** 2 + ((y - 48) / 3) ** 2 <= 1.0:
                put(x, y, GL if y <= 46 else GM if y <= 48 else GD)
    for y in range(49, 56):
        for x in range(43, 51):
            put(x, y, SL if x in (44, 45) else SM if x < 48 else SD)

    # ---------- SWORD ----------
    for y in range(4, 46):
        put(51, y, SW)
        put(52, y, SH if y < 24 else SL)
        put(53, y, SL if y < 24 else SM)
        put(54, y, SM)
    put(52, 1, SW); put(53, 1, SH)
    for y in (2, 3):
        for x in (51, 52, 53, 54):
            put(x, y, SW if x == 51 else SH if x in (52, 53) else SL)
    for y in range(8, 44):
        if y % 7 in (0, 1, 2):
            put(52, y, SW)
    for x in range(45, 59):
        put(x, 46, GL if x < 54 else GM)
        put(x, 47, GM if x < 55 else GD)
    for x, y in [(45, 45), (45, 46), (45, 47), (46, 45), (46, 46), (58, 45), (58, 46), (58, 47), (57, 45), (57, 46)]:
        put(x, y, GL if y == 45 or x < 54 else GM)
    for y in range(48, 56):
        for x in range(51, 54):
            if y % 2 == 0:
                c = GD if x == 51 else GM
            else:
                c = BD if x == 51 else BM
            put(x, y, c)
    for y in range(56, 61):
        for x in range(49, 56):
            if ((x - 52.5) / 3.5) ** 2 + ((y - 58) / 3) ** 2 <= 1.0:
                put(x, y, GH if y <= 57 and x <= 52 else GL if y <= 58 else GM if y <= 59 else GD)
    put(51, 57, GW)

    # ---------- GAUNTLET ----------
    for y in range(51, 56):
        for x in range(45, 53):
            c = SL if x < 48 else SH if x < 50 else SM
            put(x, y, c)
    for y in (51, 53, 55):
        put(45, y, SD)
    put(47, 52, SW)
    for x, y in [(50, 51), (51, 51), (50, 52)]:
        put(x, y, SL)

    # ---------- HELMET ----------
    for y in range(6, 29):
        if y <= 10:
            hw = [7, 8, 9, 10, 10][y - 6]
        elif y <= 24:
            hw = 10
        else:
            hw = 10 - (y - 24)
        for x in range(29 - hw, 30 + hw):
            dx = x - 29.5
            if dx < -7:
                c = SH if y < 22 else SL
            elif dx < -4.5:
                c = SL
            elif dx < -1.5:
                c = SM
            elif dx <= 1.5:
                c = SH if 10 <= y <= 20 else SL
            elif dx < 4.5:
                c = SM
            elif dx < 7:
                c = SD
            else:
                c = WARM if 12 <= y <= 24 else SD
            put(x, y, c)
    for x, y in [(24, 8), (25, 7), (26, 7), (27, 7), (28, 7), (23, 9), (24, 8), (25, 8), (26, 8)]:
        put(x, y, SW if y <= 7 else SH)
    for y in range(11, 24):
        put(39, y, WARMI if y in (14, 15, 19, 20) else WARM)
    for x in range(20, 40):
        put(x, 12, GL if x < 34 else GM)
        put(x, 13, GM if x < 30 else GD)
        put(x, 14, GD)
    put(29, 12, GH); put(30, 12, GH)
    put(29, 13, RHI); put(30, 13, RL)
    put(29, 14, RD); put(30, 14, RD)
    for x in range(22, 38):
        put(x, 17, "#160d17")
        put(x, 18, "#160d17")
    for x in range(22, 38):
        put(x, 16, SD if x > 24 else SM)
        put(x, 19, SL if x > 24 else SM)
    for x, y, c in [(25, 17, GH), (26, 17, GL), (26, 18, GM), (34, 17, GH), (33, 17, GL), (33, 18, GM)]:
        put(x, y, c)
    for y in range(15, 25):
        put(29, y, SL if y < 21 else SM)
        put(30, y, SH if y < 20 else SM)
    for y in range(22, 26):
        for x in (34, 35, 37):
            put(x, y, "#1a1018" if y in (23, 24) else SD)
    for x in range(22, 38):
        put(x, 26, GD if x < 30 else GDD)
        if x < 36:
            put(x, 27, SD)
    for x in range(26, 34):
        put(x, 7, GM if x in (27, 32) else GL)
        put(x, 6, GD)
    put(29, 6, GH); put(30, 6, GH)

    # ---------- PLUME (sweeps high-left with a tail feather to the right) ----------
    plume = [
        # left sweeping crest
        (17, 2, RM), (18, 2, RH), (19, 2, RH), (20, 2, RL), (21, 2, RM), (22, 2, RD),
        (15, 3, RD), (16, 3, RM), (17, 3, RH), (18, 3, RL), (19, 3, RH), (20, 3, RL), (21, 3, RM), (22, 3, RM), (23, 3, RD),
        (14, 4, RD), (15, 4, RM), (16, 4, RL), (17, 4, RH), (18, 4, RL), (19, 4, RL), (20, 4, RM), (21, 4, RM), (22, 4, RD), (23, 4, RM), (24, 4, RD), (25, 4, RD),
        (14, 5, RD), (15, 5, RM), (16, 5, RL), (17, 5, RL), (18, 5, RH), (19, 5, RL), (20, 5, RM), (21, 5, RM), (22, 5, RD), (23, 5, RM), (24, 5, RL), (25, 5, RM), (26, 5, RD), (27, 5, RD), (28, 5, RD),
        (16, 6, RD), (17, 6, RM), (18, 6, RL), (19, 6, RL), (20, 6, RM), (21, 6, RM), (22, 6, RD), (23, 6, RM), (24, 6, RL), (25, 6, RH), (26, 6, RL), (27, 6, RM), (28, 6, RD), (29, 6, RD), (30, 6, RD), (31, 6, RD),
        (20, 7, RD), (21, 7, RD), (22, 7, RM), (23, 7, RL), (24, 7, RH), (25, 7, RL), (26, 7, RL), (27, 7, RM), (28, 7, RM), (29, 7, MD := "#7a1e2e"),
        (30, 7, RM), (31, 7, RL), (32, 7, RM), (33, 7, RD),
        (30, 8, RD), (31, 8, RM), (32, 8, RL), (33, 8, RM), (34, 8, RD),
        # upright tuft behind the socket
        (29, 5, RL), (30, 5, RH), (31, 5, RL), (32, 5, RM), (33, 5, RD), (30, 4, RM), (31, 4, RL), (32, 4, RH), (33, 4, RL), (34, 4, RM), (35, 4, RD),
        (31, 3, RD), (32, 3, RM), (33, 3, RL), (34, 3, RH), (35, 3, RL), (36, 3, RM), (37, 3, RD),
        (33, 2, RM), (34, 2, RL), (35, 2, RH), (36, 2, RL), (37, 2, RM), (38, 2, RD),
        (35, 1, RD), (36, 1, RM), (37, 1, RL), (38, 1, RM), (39, 1, RD),
        # trailing tail feather to the right
        (35, 5, RL), (36, 5, RH), (37, 5, RL), (38, 5, RM), (39, 5, RD),
        (37, 6, RM), (38, 6, RL), (39, 6, RM), (40, 6, RD), (41, 6, RD),
        (39, 7, RM), (40, 7, RL), (41, 7, RM), (42, 7, RD), (40, 8, RD), (41, 8, RM), (42, 8, RD),
        (34, 6, RM), (35, 6, RL), (36, 6, RL), (37, 6, RL), (38, 6, RM), (39, 6, RM), (40, 6, RD),
        (33, 6, RD), (34, 5, RM), (35, 4, RM),
        # lower left wisps
        (13, 4, RD), (14, 3, RD), (15, 2, RD),
    ]
    for x, y, c in plume:
        if x > 30 or (x >= 29 and y < 5):
            continue
        put(x, y, c)

    # ---------- SHIELD ----------
    sx0, sx1, sy0, sy1 = 4, 28, 44, 77
    scx = (sx0 + sx1) / 2
    shield_cells = set()
    for y in range(sy0, sy1 + 1):
        if y <= sy0 + 13:
            if y == sy0:
                a, b = sx0 + 4, sx1 - 4
            elif y == sy0 + 1:
                a, b = sx0 + 2, sx1 - 2
            elif y == sy0 + 2:
                a, b = sx0 + 1, sx1 - 1
            else:
                a, b = sx0, sx1
        else:
            t = (y - (sy0 + 13)) / (sy1 - (sy0 + 13))
            inset = round(13 * t ** 1.55)
            if y == sy1:
                a, b = int(scx), int(scx)
            else:
                a, b = sx0 + inset, sx1 - inset
        for x in range(a, b + 1):
            shield_cells.add((x, y))
    for (x, y) in shield_cells:
        edge = any((x + dx, y + dy) not in shield_cells for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        if edge:
            if y <= sy0 + 2 or x <= sx0 + 1:
                put(x, y, GH)
            elif x >= sx1 - 1 or y >= sy1 - 5:
                put(x, y, GD)
            else:
                put(x, y, GL if x < scx else GM)
        else:
            u = (x - sx0) / (sx1 - sx0)
            v = (y - sy0) / (sy1 - sy0)
            if y <= sy0 + 5 or x <= sx0 + 4:
                c = RL
            elif u > 0.62 or v > 0.66:
                c = RD if u > 0.75 or v > 0.78 else RM
            else:
                c = RM if (x + y) % 7 else RL
            if -7 <= (x - sx0) - (y - sy0) <= -2 and 50 <= y <= 62:
                c = RH if (x + y) % 2 else RL
            put(x, y, c)
    for x, y, c in [(9, 45, GW), (10, 44, GH), (11, 44, GH), (12, 44, GH), (13, 44, GW), (5, 48, GH), (4, 50, GH), (4, 51, GL)]:
        put(x, y, c)
    for y in range(49, 68):
        put(16, y, GW if y in (50, 51, 58, 59) else GL if y < 65 else GM)
        put(17, y, GL if y < 64 else GD)
    put(16, 68, GM); put(17, 68, GD)
    for x in range(10, 24):
        put(x, 56, GL if x < 20 else GM)
        put(x, 57, GM if x < 21 else GD)
    put(16, 47, GM); put(17, 47, GD)
    put(16, 48, GH); put(17, 48, GL)
    put(16, 49, GM); put(17, 49, GD)
    for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0), (0, 0)]:
        put(16 + dx, 46 + dy, GH if (dx, dy) == (0, 0) else GL)
    for x, y in [(8, 46), (24, 46), (6, 58), (26, 58), (10, 70), (22, 70), (16, 75)]:
        put(x, y, GW if y < 60 else GH)

    # ---------- OUTLINE ----------
    filled = {(x, y) for y in range(KH) for x in range(KW) if g[y][x] is not None}
    outline_px = set()
    for x, y in filled:
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dx == 0 and dy == 0:
                    continue
                nx, ny = x + dx, y + dy
                if 0 <= nx < KW and 0 <= ny < KH and g[ny][nx] is None:
                    outline_px.add((nx, ny))
    for x, y in outline_px:
        g[y][x] = OUT
    return g


def composite_sprite(g: Grid, sprite: list[list[str | None]], ox: int, oy: int) -> None:
    for y, row in enumerate(sprite):
        for x, col in enumerate(row):
            if col is not None:
                g.set(ox + x, oy + y, col)


def draw_knight_shadow(g: Grid, cx: int, cy: int) -> None:
    for dy in range(-4, 5):
        for dx in range(-1, 2):
            half = 36 - abs(dy) * 6 - abs(dx) * 2
            for x in range(cx - half, cx + half + 1):
                y = cy + dy
                if 0 <= y < H:
                    if (x + y) % 2 == 0 or abs(dy) <= 1:
                        g.set(x, y, "#060d0e")


# ---------------------------------------------------------------------------
# Typography
# ---------------------------------------------------------------------------

def draw_text_block(g: Grid) -> None:
    cx = 282
    # Kicker
    kicker = "THE PIXEL KNIGHTHOOD"
    kw = text_width(kicker, 1)
    kx = cx - kw // 2
    ky = 22
    draw_text(
        g, kicker, kx, ky, 1,
        ("#ffe9b0", "#ffe9b0", "#f7d488", "#f7d488", "#e4b45f", "#e4b45f", "#c99246"),
        outline="#0a0713", shadow="#2b1a2b",
    )
    icon = [
        (0, -3, "#c7933f"), (0, 3, "#c7933f"), (-3, 0, "#c7933f"), (3, 0, "#c7933f"),
        (0, -2, "#ffe27a"), (0, 2, "#e0a43a"), (-2, 0, "#ffe27a"), (2, 0, "#e0a43a"),
        (-1, -1, "#ffe27a"), (1, -1, "#ffe27a"), (-1, 1, "#e0a43a"), (1, 1, "#e0a43a"),
        (0, 0, "#fff6d0"), (0, -1, "#fff6d0"), (-1, 0, "#ffe27a"), (1, 0, "#ffe27a"),
    ]
    for icx in (kx - 10, kx + kw + 9):
        for dx, dy, col in icon:
            g.set(icx + dx, ky + 3 + dy, col)

    # Big title
    title = "PARDOFELIS"
    tw = text_width(title, 3, spacing=2)
    tx = cx - tw // 2
    ty = 32
    title_colors = ("#fff8d6", "#fff3c2", "#ffe58a", "#ffd768", "#f6bd4d", "#e7a13a", "#c97f2f")
    draw_text(
        g, title, tx, ty, 3, title_colors,
        spacing=2, outline="#140c1c", outline_ring=1, shadow="#4a1c28", shadow_offset=(1, 2),
    )
    # top-row sparkle on the P and S bowl rims is already given by the font gradient

    # Subtitle
    subtitle = "SOFTWARE BUILDER · CODE KNIGHT"
    draw_text(
        g, subtitle, cx, 64, 1,
        ("#fff4dc", "#f7e7c9", "#f1dcb9", "#f1dcb9", "#e7cfa8", "#e7cfa8", "#d9bc92"),
        align="center", outline="#0b0814", shadow="#2a1830",
    )

    # Ornamental rule
    oy = 77
    half = 102
    left_gap, right_gap = cx - 11, cx + 11
    for x in range(cx - half, cx + half + 1):
        if left_gap <= x <= right_gap:
            continue
        d = abs(x - cx)
        if d < 22:
            col = "#ffe27a"
        elif d < 70:
            col = "#d9a848"
        else:
            col = "#a37435"
        g.set(x, oy, col)
        if d < 84 and (x - (cx - half)) % 13 == 0:
            g.set(x, oy + 1, "#4f3124")
    g.diamond(cx, oy, 5, "#0b0814")
    g.diamond(cx, oy, 4, "#c7933f")
    g.diamond(cx, oy, 3, "#ffe27a")
    g.diamond(cx, oy, 1, "#fff8d6")
    g.set(cx - 2, oy - 2, "#fff8d6")
    for sx in (cx - 13, cx + 13):
        g.diamond(sx, oy, 1, "#ffe27a")

    # Motto
    motto = '"TO ACCEPT OR TO SUFFER..."'
    draw_text(
        g, motto, cx, 86, 1,
        ("#ffe7ad", "#ffe7ad", "#f7d488", "#f7d488", "#e8bd70", "#e8bd70", "#d39f52"),
        align="center", outline="#0b0814", shadow="#2c1930",
    )

    # Handle plaque
    px0, py0 = 235, 101
    px1, py1 = 329, 118
    draw_plaque(g, px0, py0, px1, py1)
    draw_crest(g, px0 + 7, py0 + 3)
    draw_text(
        g, "@PARDOFEL1S", px0 + 22, py0 + 5, 1,
        ("#fff8d6", "#fff3c2", "#ffe58a", "#ffd768", "#f6bd4d", "#f6bd4d", "#e7a13a"),
        shadow="#2a1724", shadow_offset=(1, 1),
    )


# ---------------------------------------------------------------------------
# Assemble
# ---------------------------------------------------------------------------

def build_hero() -> str:
    g = Grid(W, H, "#060a1b")
    paint_sky(g)
    draw_stars(g)
    draw_moon(g)

    draw_ridge(
        g,
        [(18, 88, 0.56), (64, 95, 0.45), (104, 89, 0.5), (150, 85, 0.48), (176, 93, 0.5),
         (224, 82, 0.52), (268, 91, 0.45), (310, 84, 0.55), (356, 92, 0.48), (392, 86, 0.55)],
        109, "#20264a", "#2a3159", "#8f6f8c",
    )
    draw_ridge(
        g,
        [(8, 97, 0.42), (46, 101, 0.4), (86, 97, 0.36), (160, 99, 0.34), (206, 95, 0.42),
         (250, 101, 0.4), (294, 96, 0.44), (338, 101, 0.38), (380, 97, 0.42)],
        115, "#151c35", "#1c2541", "#65506a",
    )
    draw_treeline(g)
    draw_castle_hill(g)
    draw_hero_castle(g)
    draw_mid_trees(g)
    draw_ground(g)
    draw_path(g)
    draw_shrubs(g)
    draw_left_tree(g)
    draw_right_tree(g)

    rng = random.Random(77)
    draw_knight_shadow(g, 49, 134)
    sprite = build_hero_knight_sprite()
    composite_sprite(g, sprite, 18, 42)
    draw_campfire(g)
    draw_falling_leaves(g, rng)

    draw_text_block(g)

    body = [
        '<g id="scene">',
        *grid_to_rects(g),
        "</g>",
    ]
    return svg_document(
        W, H, SCALE, body,
        "The Pixel Knighthood: Pardofelis",
        "Original pixel-art autumn dusk scene. An armored knight in a red-plumed helmet holds a sword and a crimson shield "
        "in an autumn forest clearing with a campfire, falling leaves, and a moonlit castle on a hill. "
        "Text reads: The Pixel Knighthood, Pardofelis, Software Builder, Code Knight, "
        "To accept or to suffer, @Pardofel1s.",
    )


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
