#!/usr/bin/env python3
"""Render a deterministic brick-clearing Bomberman contribution animation.

The upstream arcade generator runs two bots that mostly duel in empty cells,
drops only a few bombs, and leaves most contribution bricks untouched. It also
clears a 2x2 block around the second player spawn.

This script keeps the upstream pixel-art sprites (read from the generated
template SVG) and the live GitHub contribution calendar, then builds a real
brick-clearing game on the contribution grid:

- colored contribution cells are the only bricks;
- both bombers walk on empty cells, pick safe bomb spots next to bricks,
  escape the blast, and repeat until every brick is cleared;
- bricks, bombs, blasts and players use SMIL animation, so the SVG works in a
  README image without scripts.

The output grid is identical to the GitHub contribution calendar. The script
also compares the grid with the published SVG and reports whether it changed.
"""

from __future__ import annotations

import argparse
import calendar
import re
import sys
from collections import deque
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import fix_bomberman_grid as grid  # noqa: E402

GRID_WIDTH = 53
GRID_HEIGHT = 7
CELL_SIZE = 20
GAP_SIZE = 2
STEP = CELL_SIZE + GAP_SIZE
HEADER_HEIGHT = 15
SVG_WIDTH = GRID_WIDTH * STEP
SVG_HEIGHT = GRID_HEIGHT * STEP + HEADER_HEIGHT
FRAME_MS = 100
BLAST_RANGE = 2
BOMB_FUSE_FRAMES = 6
BLAST_FRAMES = 4
MAX_FRAMES = 800
STALL_FRAMES = 30
# Bombers finish bricks near them before walking to a far cluster, so no
# single brick is left behind for a long trip at the end.
LOCAL_RADIUS = 7
# Bump this when the animation logic changes so the published SVG refreshes
# even when the contribution grid itself did not change.
RENDERER_VERSION = "brick-clearing-v1"

DIRS = ((1, 0), (-1, 0), (0, 1), (0, -1))
PLAYER_IDS = (1, 2)
THEME_STYLE = {
    "dark": {"background": "#0d1117", "text": "#8b949e"},
    "light": {"background": "#ffffff", "text": "#57606a"},
}
BLAST_PREFIXES = {
    kind: f"bm-blast-{kind}" for kind in ("center", "segment", "end")
}

SYMBOL_RE = re.compile(r"<symbol\b([^>]*)>(.*?)</symbol>", re.S)
ATTR_ID_RE = re.compile(r'\bid="([^"]+)"')
ALLOWED_SYMBOL_RE = re.compile(
    r"^bm-(?:bomb|blast-(?:center|segment|end)-[0-3]|player-[12]-(?:right|left|up|down)-\d+)$"
)
PLAYER_SYMBOL_RE = re.compile(r"^bm-player-([12])-(right|left|up|down)-(\d+)$")


@dataclass
class PlayerFrame:
    x: int
    y: int
    direction: str


@dataclass
class Bomb:
    x: int
    y: int
    placed: int
    explode: int
    owner: int


@dataclass
class Blast:
    x: int
    y: int
    frame: int


@dataclass
class Sprites:
    symbols: dict[str, str]
    player_symbols: dict[tuple[int, str], list[str]] = field(default_factory=dict)


@dataclass
class GameResult:
    frames: list[list[PlayerFrame]]
    destroyed: dict[tuple[int, int], int]
    bombs: list[Bomb]
    blasts: list[Blast]
    total_bricks: int
    cleared: int
    duration_frames: int


# --------------------------------------------------------------------------- #
# Sprites and calendar helpers
# --------------------------------------------------------------------------- #

def extract_sprites(template_svgs: list[str]) -> Sprites:
    """Collect the Bomberman sprite symbols and player frame lists."""
    symbols: dict[str, str] = {}
    for svg in template_svgs:
        for match in SYMBOL_RE.finditer(svg or ""):
            id_match = ATTR_ID_RE.search(match.group(1))
            if not id_match:
                continue
            symbol_id = id_match.group(1)
            if not ALLOWED_SYMBOL_RE.match(symbol_id) or symbol_id in symbols:
                continue
            symbols[symbol_id] = match.group(0)

    required = ["bm-bomb"] + [
        f"{prefix}-{index}" for prefix in BLAST_PREFIXES.values() for index in range(4)
    ]
    missing = [symbol_id for symbol_id in required if symbol_id not in symbols]
    if missing:
        raise RuntimeError(
            "Bomberman template is missing sprite symbols: " + ", ".join(missing)
        )

    player_symbols: dict[tuple[int, str], list[str]] = {}
    found = False
    for symbol_id in sorted(symbols):
        match = PLAYER_SYMBOL_RE.match(symbol_id)
        if not match:
            continue
        found = True
        key = (int(match.group(1)), match.group(2))
        player_symbols.setdefault(key, []).append(symbol_id)
    for key in player_symbols:
        player_symbols[key].sort(key=lambda value: int(value.rsplit("-", 1)[1]))
    if not found:
        raise RuntimeError("Bomberman template has no player sprite symbols.")
    return Sprites(symbols=symbols, player_symbols=player_symbols)


def bricks_for_window(
    levels: dict[str, int], start: date, end: date
) -> dict[tuple[int, int], int]:
    """Map the live calendar onto the 53x7 grid: (column, row) -> level 1..4."""
    bricks: dict[tuple[int, int], int] = {}
    day = start
    while day <= end:
        level = levels.get(day.isoformat(), 0)
        if level > 0:
            offset = (day - start).days
            bricks[(offset // 7, offset % 7)] = max(1, min(level, 4))
        day += timedelta(days=1)
    return bricks


def _in_bounds(x: int, y: int) -> bool:
    return 0 <= x < GRID_WIDTH and 0 <= y < GRID_HEIGHT


def blast_cells(x: int, y: int) -> set[tuple[int, int]]:
    cells = {(x, y)}
    for dx, dy in DIRS:
        for distance in range(1, BLAST_RANGE + 1):
            nx, ny = x + dx * distance, y + dy * distance
            if _in_bounds(nx, ny):
                cells.add((nx, ny))
    return cells


# --------------------------------------------------------------------------- #
# Deterministic brick-clearing game
# --------------------------------------------------------------------------- #

def simulate(bricks_in: dict[tuple[int, int], int]) -> GameResult:
    """Run a deterministic two-bomber game that clears contribution bricks."""
    bricks = dict(bricks_in)
    total_bricks = len(bricks)
    destroyed: dict[tuple[int, int], int] = {}
    bombs: list[Bomb] = []
    placed_bombs: list[Bomb] = []
    blasts: list[Blast] = []
    frames: list[list[PlayerFrame]] = []

    if not bricks:
        frames = [
            [PlayerFrame(0, 0, "right"), PlayerFrame(GRID_WIDTH - 1, GRID_HEIGHT - 1, "left")]
            for _ in range(20)
        ]
        return GameResult(frames, destroyed, bombs, blasts, 0, 0, len(frames))

    def nearest_empty(cell: tuple[int, int], blocked=frozenset()) -> tuple[int, int]:
        queue = deque([cell])
        seen = {cell}
        while queue:
            x, y = queue.popleft()
            if _in_bounds(x, y) and (x, y) not in bricks and (x, y) not in blocked:
                return x, y
            for dx, dy in DIRS:
                nx, ny = x + dx, y + dy
                if _in_bounds(nx, ny) and (nx, ny) not in seen:
                    seen.add((nx, ny))
                    queue.append((nx, ny))
        return 0, 0

    left_brick = min(bricks, key=lambda cell: (cell[0], cell[1]))
    right_brick = max(bricks, key=lambda cell: (cell[0], -cell[1]))
    start_one = nearest_empty(left_brick)
    start_two = nearest_empty(right_brick, blocked={start_one})
    players = [
        {
            "id": 1,
            "x": start_one[0],
            "y": start_one[1],
            "target": None,
            "path": [],
            "direction": "right",
        },
        {
            "id": 2,
            "x": start_two[0],
            "y": start_two[1],
            "target": None,
            "path": [],
            "direction": "left",
        },
    ]

    def position(player):
        return player["x"], player["y"]

    def bomb_positions():
        return {(bomb.x, bomb.y) for bomb in bombs}

    def danger_map():
        danger = {}
        for bomb in bombs:
            for cell in blast_cells(bomb.x, bomb.y):
                danger[cell] = min(danger.get(cell, 10**6), bomb.explode)
        return danger

    def threatened_bricks():
        """Bricks already inside a live bomb blast, so nobody bombs them twice."""
        threatened = set()
        for bomb in bombs:
            for cell in blast_cells(bomb.x, bomb.y):
                if cell in bricks:
                    threatened.add(cell)
        return threatened

    def hits_at(cell, reserved=frozenset()):
        return sum(
            1
            for target in blast_cells(cell[0], cell[1])
            if target in bricks and target not in reserved
        )

    def escape_from(cell, frame, extra_bomb=None):
        active = list(bombs) + ([extra_bomb] if extra_bomb else [])
        danger = set()
        for bomb in active:
            danger |= blast_cells(bomb.x, bomb.y)
        blocked = {(bomb.x, bomb.y) for bomb in active}
        deadline = min(bomb.explode for bomb in active)
        moves_left = deadline - frame
        if moves_left <= 0:
            return None
        queue = deque([cell])
        parent = {cell: None}
        depth = {cell: 0}
        while queue:
            current = queue.popleft()
            steps = depth[current]
            if current != cell and current not in danger and current not in blocked:
                path = []
                node = current
                while parent[node] is not None:
                    path.append(node)
                    node = parent[node]
                path.reverse()
                return path if len(path) <= moves_left else None
            if steps >= moves_left:
                continue
            for dx, dy in DIRS:
                nxt = (current[0] + dx, current[1] + dy)
                if nxt in parent or not _in_bounds(*nxt) or nxt in bricks or nxt in blocked:
                    continue
                parent[nxt] = current
                depth[nxt] = steps + 1
                queue.append(nxt)
        return None

    def choose_target(player, frame):
        danger = danger_map()
        blocked = bomb_positions()
        other = players[1] if player["id"] == 1 else players[0]
        start_cell = position(player)
        # Do not target bricks already covered by a live bomb or by the other
        # bomber's current plan, so both bombers do not walk to the same brick.
        reserved = threatened_bricks()
        if other["target"] is not None:
            reserved |= {
                cell for cell in blast_cells(other["target"][0], other["target"][1]) if cell in bricks
            }

        def allowed(cell):
            return (
                _in_bounds(*cell)
                and cell not in bricks
                and cell not in blocked
                and cell not in danger
            )

        queue = deque([start_cell])
        parent = {start_cell: None}
        distance = {start_cell: 0}
        while queue:
            current = queue.popleft()
            for dx, dy in DIRS:
                nxt = (current[0] + dx, current[1] + dy)
                if nxt in parent or not allowed(nxt):
                    continue
                parent[nxt] = current
                distance[nxt] = distance[current] + 1
                queue.append(nxt)

        local = {
            cell
            for cell in bricks
            if cell not in reserved
            and abs(cell[0] - start_cell[0]) + abs(cell[1] - start_cell[1]) <= LOCAL_RADIUS
        }

        best = None
        for cell, steps in distance.items():
            if cell == position(other):
                continue
            hits = hits_at(cell, reserved)
            if not hits:
                continue
            if local:
                hits = sum(1 for target in blast_cells(cell[0], cell[1]) if target in local)
                if not hits:
                    continue
            escape = escape_from(
                cell,
                frame,
                extra_bomb=Bomb(cell[0], cell[1], frame, frame + BOMB_FUSE_FRAMES, player["id"]),
            )
            if not escape:
                continue
            score = hits * 10.0 - steps
            if player["id"] == 1:
                score -= 0.12 * cell[0]
            else:
                score -= 0.12 * (GRID_WIDTH - 1 - cell[0])
            key = (score, -steps, -cell[0], -cell[1])
            if best is None or key > best[0]:
                best = (key, cell)
        if best is None:
            return None, None
        target = best[1]
        if target == start_cell:
            return target, []
        path = []
        node = target
        while parent[node] is not None:
            path.append(node)
            node = parent[node]
        path.reverse()
        return target, path

    def move_to(player, cell):
        dx, dy = cell[0] - player["x"], cell[1] - player["y"]
        if dx > 0:
            player["direction"] = "right"
        elif dx < 0:
            player["direction"] = "left"
        elif dy > 0:
            player["direction"] = "down"
        elif dy < 0:
            player["direction"] = "up"
        player["x"], player["y"] = cell

    def step_player(player, frame):
        danger = danger_map()
        blocked = bomb_positions()
        current = position(player)

        if current in danger or current in blocked:
            escape = escape_from(current, frame)
            if escape:
                player["target"] = None
                player["path"] = []
                move_to(player, escape[0])
            return

        if player["path"]:
            nxt = player["path"][0]
            if nxt in danger or nxt in blocked or nxt in bricks:
                player["path"] = []
                player["target"] = None
            else:
                player["path"].pop(0)
                move_to(player, nxt)
                return

        if player["target"] is not None and player["target"] == current:
            target = player["target"]
            if hits_at(target, threatened_bricks()) and target not in blocked:
                bomb = Bomb(target[0], target[1], frame, frame + BOMB_FUSE_FRAMES, player["id"])
                escape = escape_from(target, frame, extra_bomb=bomb)
                if escape:
                    bombs.append(bomb)
                    placed_bombs.append(bomb)
                    player["target"] = None
                    move_to(player, escape[0])
                    return
            player["target"] = None

        target, path = choose_target(player, frame)
        if target is None:
            return
        player["target"] = target
        player["path"] = path
        if path:
            nxt = path.pop(0)
            move_to(player, nxt)

    frame = 0
    stall = 0
    while frame < MAX_FRAMES:
        for player in players:
            step_player(player, frame)

        for bomb in [item for item in bombs if item.explode == frame]:
            for cell in blast_cells(bomb.x, bomb.y):
                if cell in bricks:
                    destroyed[cell] = frame
                    del bricks[cell]
            blasts.append(Blast(bomb.x, bomb.y, frame))
            bombs.remove(bomb)

        frames.append(
            [PlayerFrame(player["x"], player["y"], player["direction"]) for player in players]
        )
        for blast in blasts:
            if blast.frame != frame:
                continue
            affected = blast_cells(blast.x, blast.y)
            for player in players:
                if position(player) in affected:
                    raise RuntimeError(
                        f"Bomberman safety check failed: player {player['id']} "
                        f"inside blast at frame {frame} on {position(player)}"
                    )

        if not bricks and not bombs:
            break
        if bombs or any(player["target"] is not None or player["path"] for player in players):
            stall = 0
        else:
            stall += 1
            if stall >= STALL_FRAMES:
                break
        frame += 1

    last_blast = max((blast.frame for blast in blasts), default=-1)
    minimum_frames = last_blast + BLAST_FRAMES if blasts else len(frames)
    target_frames = max(len(frames), minimum_frames)
    while len(frames) < target_frames:
        frames.append(
            [PlayerFrame(item.x, item.y, item.direction) for item in frames[-1]]
        )

    return GameResult(
        frames=frames,
        destroyed=destroyed,
        bombs=placed_bombs,
        blasts=blasts,
        total_bricks=total_bricks,
        cleared=len(destroyed),
        duration_frames=len(frames),
    )


def _format_fraction(frame: int, total: int) -> str:
    text = f"{frame / total:.5f}".rstrip("0").rstrip(".")
    return "0" if text in {"", "-0"} else text


def _key_time(frame: int, total: int) -> str:
    return _format_fraction(max(0, min(frame, total)), total)


def _display_window(start: int, end: int, total: int, duration_ms: int) -> tuple[str, str]:
    """Return (animate markup, initial display value) for a [start, end) window."""
    if start <= 0 and end >= total:
        return "", "inline"
    if start <= 0:
        key_times = f"0;{_key_time(end, total)};1"
        values = "inline;none;none"
        initial = "inline"
    elif end >= total:
        key_times = f"0;{_key_time(start, total)};1"
        values = "none;inline;inline"
        initial = "none"
    else:
        key_times = f"0;{_key_time(start, total)};{_key_time(end, total)};1"
        values = "none;inline;none;none"
        initial = "none"
    markup = (
        f'<animate attributeName="display" calcMode="discrete" dur="{duration_ms}ms" '
        f'repeatCount="indefinite" keyTimes="{key_times}" values="{values}"/>'
    )
    return markup, initial


def _blast_sprite_animation(prefix: str, start: int, total: int, duration_ms: int) -> str:
    """Cycle blast frames 0..3 across four ticks, starting at frame start."""
    points: list[tuple[int, str]] = [(0, f"#{prefix}-0")]
    for index in range(BLAST_FRAMES):
        frame = start + index
        if 0 < frame < total:
            value = f"#{prefix}-{index}"
            if value != points[-1][1]:
                points.append((frame, value))
    if points[-1][0] != total:
        points.append((total, points[-1][1]))
    key_times = ";".join(_key_time(frame, total) for frame, _ in points)
    values = ";".join(value for _, value in points)
    return (
        f'<animate attributeName="href" calcMode="discrete" dur="{duration_ms}ms" '
        f'repeatCount="indefinite" keyTimes="{key_times}" values="{values}"/>'
    )


def _player_sprite_sequence(
    sprites: Sprites, player_id: int, direction: str, moving: bool, phase: int
) -> str | None:
    symbols = sprites.player_symbols.get((player_id, direction))
    if not symbols:
        fallback_order = {
            "right": ("left", "down", "up"),
            "left": ("right", "down", "up"),
            "up": ("down", "right", "left"),
            "down": ("up", "right", "left"),
        }[direction]
        for alternate in fallback_order:
            symbols = sprites.player_symbols.get((player_id, alternate))
            if symbols:
                break
    if not symbols:
        return None
    index = phase % len(symbols) if moving else 0
    return "#" + symbols[index]


def _linear_keyframes(values: list[str], total: int) -> tuple[str, str]:
    points: list[tuple[int, str]] = [(0, values[0])]
    for frame in range(1, total):
        if values[frame] != values[frame - 1]:
            if points[-1][0] != frame - 1:
                points.append((frame - 1, values[frame - 1]))
            points.append((frame, values[frame]))
    if points[-1][0] != total:
        points.append((total, values[-1]))
    return (
        ";".join(_key_time(frame, total) for frame, _ in points),
        ";".join(value for _, value in points),
    )


def _discrete_keyframes(values: list[str], total: int) -> tuple[str, str]:
    points: list[tuple[int, str]] = [(0, values[0])]
    for frame in range(1, total):
        if values[frame] != values[frame - 1]:
            points.append((frame, values[frame]))
    if points[-1][0] != total:
        points.append((total, values[-1]))
    return (
        ";".join(_key_time(frame, total) for frame, _ in points),
        ";".join(value for _, value in points),
    )


def _month_labels(start: date, text_color: str) -> str:
    parts = []
    last_month = ""
    for week in range(GRID_WIDTH):
        day = start + timedelta(days=week * 7)
        month = calendar.month_abbr[day.month]
        if month != last_month:
            parts.append(
                f'<text x="{week * STEP + CELL_SIZE / 2:g}" y="10" text-anchor="middle" '
                f'font-size="10" fill="{text_color}">{month}</text>'
            )
            last_month = month
    return "".join(parts)


def render_svg(
    theme: str,
    start: date,
    bricks: dict[tuple[int, int], int],
    game: GameResult,
    sprites: Sprites,
) -> str:
    """Build one animated SVG for the given theme."""
    palette = grid.THEMES[theme]
    background = THEME_STYLE[theme]["background"]
    text_color = THEME_STYLE[theme]["text"]
    total = game.duration_frames
    duration_ms = total * FRAME_MS
    aria = (
        f"Bomberman-style contribution graph: {game.total_bricks} active days, "
        f"{game.cleared} cleared by two bombers."
    )

    def center(cell: tuple[int, int]) -> tuple[int, int]:
        return cell[0] * STEP + CELL_SIZE // 2, HEADER_HEIGHT + cell[1] * STEP + CELL_SIZE // 2

    symbol_markup = "\n".join(sprites.symbols[key] for key in sorted(sprites.symbols))

    brick_parts = []
    for cell in sorted(bricks):
        x = cell[0] * STEP
        y = HEADER_HEIGHT + cell[1] * STEP
        fill = palette[bricks[cell]]
        rect = (
            f'<rect x="{x}" y="{y}" width="{CELL_SIZE}" height="{CELL_SIZE}" '
            f'rx="3" fill="{fill}"/>'
        )
        if cell in game.destroyed:
            frame = game.destroyed[cell]
            brick_parts.append(
                f'<g><animate attributeName="display" calcMode="discrete" '
                f'dur="{duration_ms}ms" repeatCount="indefinite" '
                f'keyTimes="0;{_key_time(frame, total)};1" values="inline;none;none"/>{rect}</g>'
            )
        else:
            brick_parts.append(rect)

    bomb_parts = []
    for bomb in sorted(game.bombs, key=lambda item: (item.placed, item.x, item.y, item.owner)):
        cx, cy = center((bomb.x, bomb.y))
        window_anim, initial_display = _display_window(
            bomb.placed, bomb.explode, total, duration_ms
        )
        bomb_parts.append(
            f'<g transform="translate({cx} {cy})" display="{initial_display}">{window_anim}'
            f'<use x="-8" y="-9" width="16" height="18" href="#bm-bomb">'
            f'<animate attributeName="opacity" values="1;0.6;1" dur="0.5s" '
            f'repeatCount="indefinite"/></use></g>'
        )

    blast_parts = []
    for blast in sorted(game.blasts, key=lambda item: (item.frame, item.x, item.y)):
        cx, cy = center((blast.x, blast.y))
        window_anim, initial_display = _display_window(
            blast.frame, blast.frame + BLAST_FRAMES, total, duration_ms
        )
        parts = [
            f'<g transform="translate({cx} {cy})" opacity="0.9" display="{initial_display}">',
            window_anim,
        ]
        center_anim = _blast_sprite_animation(
            BLAST_PREFIXES["center"], blast.frame, total, duration_ms
        )
        parts.append(
            f'<use href="#{BLAST_PREFIXES["center"]}-0" x="-6" y="-6" width="12" height="12">'
            f"{center_anim}</use>"
        )
        arms = {
            "right": (blast.x, blast.y, 0, min(BLAST_RANGE, GRID_WIDTH - 1 - blast.x)),
            "left": (blast.x, blast.y, 180, min(BLAST_RANGE, blast.x)),
            "up": (blast.x, blast.y, -90, min(BLAST_RANGE, blast.y)),
            "down": (blast.x, blast.y, 90, min(BLAST_RANGE, GRID_HEIGHT - 1 - blast.y)),
        }
        for _, _, angle, length in arms.values():
            if length <= 0:
                continue
            segment_anim = _blast_sprite_animation(
                BLAST_PREFIXES["segment"], blast.frame, total, duration_ms
            )
            end_anim = _blast_sprite_animation(
                BLAST_PREFIXES["end"], blast.frame, total, duration_ms
            )
            span = length * STEP
            parts.append(
                f'<g transform="rotate({angle})">'
                f'<use href="#{BLAST_PREFIXES["segment"]}-0" y="-6" width="{span}" height="12">'
                f"{segment_anim}</use>"
                f'<use href="#{BLAST_PREFIXES["end"]}-0" x="{span - CELL_SIZE // 2}" y="-6" '
                f'width="{CELL_SIZE}" height="12">{end_anim}</use></g>'
            )
        parts.append("</g>")
        blast_parts.append("".join(parts))

    player_parts = []
    for player_id in PLAYER_IDS:
        positions: list[str] = []
        sprite_refs: list[str] = []
        phase = 0
        previous = None
        for frame_index in range(total):
            state = game.frames[frame_index][player_id - 1]
            cx, cy = center((state.x, state.y))
            positions.append(f"{cx} {cy}")
            moving = previous is not None and (state.x, state.y) != previous
            phase = phase + 1 if moving else 0
            sprite_ref = _player_sprite_sequence(
                sprites, player_id, state.direction, moving, phase
            )
            if not sprite_ref:
                raise RuntimeError(f"No player sprite available for player {player_id}.")
            sprite_refs.append(sprite_ref)
            previous = (state.x, state.y)

        transform_times, transform_values = _linear_keyframes(positions, total)
        href_times, href_values = _discrete_keyframes(sprite_refs, total)
        player_parts.append(
            f'<use id="player-{player_id}" x="-11" y="-18" width="22" height="28" '
            f'href="{sprite_refs[0]}" opacity="1" transform="translate({positions[0]})">'
            f'<animate attributeName="href" calcMode="discrete" dur="{duration_ms}ms" '
            f'repeatCount="indefinite" keyTimes="{href_times}" values="{href_values}"/>'
            f'<animateTransform attributeName="transform" type="translate" calcMode="linear" '
            f'dur="{duration_ms}ms" repeatCount="indefinite" '
            f'keyTimes="{transform_times}" values="{transform_values}"/>'
            f"</use>"
        )

    empty_color = palette[0]
    return "".join(
        [
            f'<svg width="{SVG_WIDTH}" height="{SVG_HEIGHT}" viewBox="0 0 {SVG_WIDTH} {SVG_HEIGHT}" '
            f'xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges" '
            f'color-interpolation="sRGB" role="img" aria-label="{aria}" '
            f'data-bomberman-renderer="{RENDERER_VERSION}">',
            "<title>Bomberman contribution graph</title>",
            '<style>image { image-rendering: pixelated; image-rendering: -moz-crisp-edges; }</style>',
            f"<defs>{symbol_markup}</defs>",
            f'<rect width="{SVG_WIDTH}" height="{SVG_HEIGHT}" fill="{background}"/>',
            _month_labels(start, text_color),
            f'<defs><pattern id="bm-grid" patternUnits="userSpaceOnUse" y="{HEADER_HEIGHT}" '
            f'width="{STEP}" height="{STEP}">'
            f'<rect width="{CELL_SIZE}" height="{CELL_SIZE}" rx="3" fill="{empty_color}"/>'
            f"</pattern></defs>",
            f'<rect y="{HEADER_HEIGHT}" width="{SVG_WIDTH}" height="{GRID_HEIGHT * STEP}" '
            f'fill="url(#bm-grid)"/>',
            "".join(brick_parts),
            "".join(bomb_parts),
            "".join(blast_parts),
            "".join(player_parts),
            "</svg>",
        ]
    )


def publish_changed(previous_svg: str | None, signature: str) -> bool:
    """Publish when the grid changed or the published SVG uses another renderer."""
    if not previous_svg:
        return True
    if grid.grid_signature(previous_svg) != signature:
        return True
    version_match = re.search(r'data-bomberman-renderer="([^"]+)"', previous_svg)
    return not version_match or version_match.group(1) != RENDERER_VERSION


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Render a brick-clearing Bomberman contribution graph."
    )
    parser.add_argument("--user", required=True, help="GitHub username")
    parser.add_argument(
        "--template",
        action="append",
        required=True,
        help="Upstream Bomberman SVG used as the sprite source (repeatable)",
    )
    parser.add_argument("--out-dir", required=True, help="Directory for the two SVG files")
    parser.add_argument("--previous-url", default=None, help="URL of the published dark SVG")
    parser.add_argument("--previous-svg", default=None, help="Local copy of the published dark SVG")
    parser.add_argument("--output", default=None, help="File for step outputs (for example $GITHUB_OUTPUT)")
    parser.add_argument("--today", default=None, help="UTC date override, YYYY-MM-DD")
    args = parser.parse_args(argv)

    end = date.fromisoformat(args.today) if args.today else datetime.now(timezone.utc).date()
    start = grid.grid_start(end)
    levels = grid.fetch_calendar_levels(args.user, start, end)
    bricks = bricks_for_window(levels, start, end)

    template_svgs = [Path(path).read_text(encoding="utf-8") for path in args.template]
    sprites = extract_sprites(template_svgs)
    game = simulate(bricks)

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs = {}
    for theme, name in (
        ("light", "bomberman-contribution-graph.svg"),
        ("dark", "bomberman-contribution-graph-dark.svg"),
    ):
        svg = render_svg(theme, start, bricks, game, sprites)
        path = out_dir / name
        path.write_text(svg, encoding="utf-8", newline="\n")
        outputs[theme] = svg
        print(f"Wrote {path} ({len(svg)} bytes)")

    signature = grid.grid_signature(outputs["dark"])
    previous_svg = None
    try:
        if args.previous_svg:
            previous_svg = Path(args.previous_svg).read_text(encoding="utf-8")
        elif args.previous_url:
            previous_svg = grid._get(args.previous_url, timeout=20, attempts=1)
    except Exception as exc:
        print(f"Previous published grid unavailable ({exc}); publishing.")
    changed = publish_changed(previous_svg, signature)

    print(
        f"Bomberman game: {game.total_bricks} bricks, {game.cleared} cleared by "
        f"{len(game.bombs)} bombs in {game.duration_frames * FRAME_MS / 1000:.1f}s, "
        f"{len(game.blasts)} blasts."
    )
    print(f"Grid changed: {'true' if changed else 'false'}")

    if args.output:
        with open(args.output, "a", encoding="utf-8") as handle:
            handle.write(f"changed={'true' if changed else 'false'}\n")
            handle.write(f"grid_signature={signature}\n")
            handle.write(f"bricks={game.total_bricks}\n")
            handle.write(f"cleared={game.cleared}\n")
            handle.write(f"bombs={len(game.bombs)}\n")
            handle.write(f"renderer={RENDERER_VERSION}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
