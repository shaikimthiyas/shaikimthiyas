"""Unit tests for the deterministic Bomberman renderer."""

import importlib.util
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from datetime import date, timedelta
from pathlib import Path
from unittest import mock

SCRIPT_PATH = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "render_bomberman.py"
spec = importlib.util.spec_from_file_location("render_bomberman", SCRIPT_PATH)
renderer = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = renderer
spec.loader.exec_module(renderer)


def make_template():
    symbols = ['<symbol id="bm-bomb" viewBox="0 0 16 16"><rect width="16" height="16"/></symbol>']
    for kind in ("center", "segment", "end"):
        for index in range(4):
            symbols.append(
                f'<symbol id="bm-blast-{kind}-{index}" viewBox="0 0 16 16">'
                f'<rect width="16" height="16"/></symbol>'
            )
    for player in (1, 2):
        for direction in ("right", "left", "up", "down"):
            for index in range(3):
                symbols.append(
                    f'<symbol id="bm-player-{player}-{direction}-{index}" viewBox="0 0 16 24">'
                    f'<rect width="16" height="24"/></symbol>'
                )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg">'
        "<style>image { image-rendering: pixelated; }</style>"
        "<defs>" + "".join(symbols) + "</defs></svg>"
    )


def make_bricks():
    return {
        (8, 3): 1,
        (8, 6): 1,
        (11, 3): 2,
        (11, 4): 2,
        (26, 2): 3,
        (32, 0): 4,
    }


def calendar_html(year, active):
    day = date(year, 1, 1)
    end = date(year, 12, 31)
    cells = []
    while day <= end:
        level = active.get(day.isoformat(), 0)
        cells.append(f'<td data-date="{day.isoformat()}" data-level="{level}"></td>')
        day += timedelta(days=1)
    return "<table>" + "".join(cells) + "</table>"


class SpriteTests(unittest.TestCase):
    def test_extract_sprites_keeps_allowed_symbols_and_player_frames(self):
        sprites = renderer.extract_sprites([make_template()])
        self.assertIn("bm-bomb", sprites.symbols)
        self.assertEqual(
            sprites.player_symbols[(1, "right")],
            ["bm-player-1-right-0", "bm-player-1-right-1", "bm-player-1-right-2"],
        )
        self.assertNotIn("bm-explosion-shape-0-center", sprites.symbols)

    def test_missing_blast_symbols_raise(self):
        with self.assertRaises(RuntimeError):
            renderer.extract_sprites(['<svg><symbol id="bm-bomb"></symbol></svg>'])


class SimulationTests(unittest.TestCase):
    def test_game_clears_every_brick_and_keeps_players_safe(self):
        bricks = make_bricks()
        game = renderer.simulate(bricks)
        self.assertEqual(game.total_bricks, len(bricks))
        self.assertEqual(game.cleared, len(bricks))
        self.assertEqual(set(game.destroyed), set(bricks))
        self.assertTrue(game.blasts)
        self.assertTrue(game.bombs)
        self.assertGreater(game.duration_frames, 0)

        # No bomber stands on a brick while it still exists, and no bomber is
        # inside a blast when it explodes.
        for frame_index, players in enumerate(game.frames):
            for blast in game.blasts:
                if blast.frame == frame_index:
                    affected = renderer.blast_cells(blast.x, blast.y)
                    for player in players:
                        self.assertNotIn((player.x, player.y), affected)
            for cell, destroyed_frame in game.destroyed.items():
                if frame_index < destroyed_frame:
                    for player in players:
                        self.assertNotEqual((player.x, player.y), cell)
        self.assertGreater(len(game.blasts), 1)
        self.assertGreater(len(game.bombs), 1)

    def test_empty_grid_renders_idle_players(self):
        game = renderer.simulate({})
        self.assertEqual(game.total_bricks, 0)
        self.assertEqual(game.cleared, 0)
        self.assertFalse(game.bombs)
        self.assertEqual(len(game.frames), 20)

    def test_simulation_is_deterministic(self):
        first = renderer.simulate(make_bricks())
        second = renderer.simulate(make_bricks())
        self.assertEqual(first.destroyed, second.destroyed)
        self.assertEqual(
            [(b.x, b.y, b.placed) for b in first.bombs],
            [(b.x, b.y, b.placed) for b in second.bombs],
        )
        self.assertEqual(
            [(p.x, p.y, p.direction) for p in first.frames[-1]],
            [(p.x, p.y, p.direction) for p in second.frames[-1]],
        )


class SvgTests(unittest.TestCase):
    def setUp(self):
        self.template = make_template()
        self.sprites = renderer.extract_sprites([self.template])
        self.bricks = make_bricks()
        self.game = renderer.simulate(self.bricks)
        self.start = date(2025, 12, 21)

    def test_svg_is_valid_xml_with_sprites_bricks_and_animation(self):
        svg = renderer.render_svg("dark", self.start, self.bricks, self.game, self.sprites)
        root = ET.fromstring(svg)
        self.assertTrue(root.tag.endswith("svg"))
        self.assertEqual(root.attrib["viewBox"], "0 0 1166 169")
        self.assertIn('id="bm-bomb"', svg)
        self.assertIn("animateTransform", svg)
        self.assertIn("#bm-player-1-", svg)
        self.assertIn("#bm-player-2-", svg)
        self.assertEqual(svg.count('fill="#0e4429"'), 2)
        self.assertEqual(svg.count('fill="#006d32"'), 2)
        self.assertIn('fill="url(#bm-grid)"', svg)
        self.assertIn('aria-label="Bomberman-style contribution graph', svg)

    def test_light_theme_uses_light_palette_and_month_labels(self):
        svg = renderer.render_svg("light", self.start, self.bricks, self.game, self.sprites)
        self.assertIn('fill="#9be9a8"', svg)
        self.assertIn('fill="#ffffff"', svg)
        self.assertIn(">Dec</text>", svg)
        self.assertIn(">Jan</text>", svg)

    def test_grid_signature_matches_grid_helper(self):
        svg = renderer.render_svg("dark", self.start, self.bricks, self.game, self.sprites)
        expected = renderer.grid.grid_signature(svg)
        self.assertEqual(len(expected), 64)
        self.assertEqual(expected, renderer.grid.grid_signature(svg))

    def test_publish_changed_handles_grid_and_renderer_version(self):
        svg = renderer.render_svg("dark", self.start, self.bricks, self.game, self.sprites)
        signature = renderer.grid.grid_signature(svg)
        self.assertFalse(renderer.publish_changed(svg, signature))
        self.assertTrue(renderer.publish_changed(svg.replace('data-bomberman-renderer="', 'data-x="'), signature))
        self.assertTrue(renderer.publish_changed(svg.replace('fill="#0e4429"', 'fill="#26a641"', 1), signature))
        self.assertTrue(renderer.publish_changed(None, signature))

    def test_all_key_times_are_monotonic(self):
        svg = renderer.render_svg("dark", self.start, self.bricks, self.game, self.sprites)
        root = ET.fromstring(svg)
        for element in root.iter():
            key_times = element.attrib.get("keyTimes")
            if not key_times:
                continue
            values = [float(part) for part in key_times.split(";")]
            self.assertEqual(values[0], 0.0)
            self.assertEqual(values[-1], 1.0)
            self.assertEqual(values, sorted(values))
            self.assertEqual(len(values), len(set(values)))


class MainTests(unittest.TestCase):
    def test_main_writes_outputs_and_reports_changes(self):
        active = {"2026-12-18": 2, "2026-12-23": 4}
        pages = {
            "2025": calendar_html(2025, {}),
            "2026": calendar_html(2026, active),
        }

        def fake_fetch(url, timeout=30, attempts=1):
            return pages["2025"] if "from=2025" in url else pages["2026"]

        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            template = root / "template.svg"
            template.write_text(make_template(), encoding="utf-8")
            out_dir = root / "arcade"
            output = root / "output.txt"
            previous = root / "previous.svg"
            previous.write_text(make_template(), encoding="utf-8")

            with mock.patch.object(renderer.grid, "_get", side_effect=fake_fetch):
                code = renderer.main(
                    [
                        "--user",
                        "tester",
                        "--today",
                        "2026-12-23",
                        "--template",
                        str(template),
                        "--out-dir",
                        str(out_dir),
                        "--previous-svg",
                        str(previous),
                        "--output",
                        str(output),
                    ]
                )
            self.assertEqual(code, 0)
            dark = (out_dir / "bomberman-contribution-graph-dark.svg").read_text(encoding="utf-8")
            light = (out_dir / "bomberman-contribution-graph.svg").read_text(encoding="utf-8")
            self.assertTrue(dark.startswith("<svg"))
            self.assertTrue(light.startswith("<svg"))
            text = output.read_text(encoding="utf-8")
            self.assertIn("changed=true", text)
            self.assertIn("bricks=2", text)
            self.assertIn("cleared=2", text)

            second_output = root / "output2.txt"
            with mock.patch.object(renderer.grid, "_get", side_effect=fake_fetch):
                code = renderer.main(
                    [
                        "--user",
                        "tester",
                        "--today",
                        "2026-12-23",
                        "--template",
                        str(template),
                        "--out-dir",
                        str(out_dir),
                        "--previous-svg",
                        str(out_dir / "bomberman-contribution-graph-dark.svg"),
                        "--output",
                        str(second_output),
                    ]
                )
            self.assertEqual(code, 0)
            self.assertIn("changed=false", second_output.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
