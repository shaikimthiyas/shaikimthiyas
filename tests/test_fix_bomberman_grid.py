"""Unit tests for the Bomberman contribution grid restorer."""

import importlib.util
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path
from unittest import mock

SCRIPT_PATH = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "fix_bomberman_grid.py"
spec = importlib.util.spec_from_file_location("fix_bomberman_grid", SCRIPT_PATH)
grid = importlib.util.module_from_spec(spec)
spec.loader.exec_module(grid)


def make_svg(dark=True, bricks=""):
    background = "#0d1117" if dark else "#ffffff"
    empty = "#161b22" if dark else "#ebedf0"
    return (
        '<svg width="1166" height="169" xmlns="http://www.w3.org/2000/svg">'
        f'<rect width="100%" height="100%" fill="{background}"/>'
        f'<defs><pattern id="bm-grid" width="22" height="22"><rect width="20" height="20" rx="3" fill="{empty}"/></pattern></defs>'
        '<rect y="15" width="1166" height="154" fill="url(#bm-grid)"/>'
        f"{bricks}"
        "</svg>"
    )


def calendar_html(year, active):
    day = date(year, 1, 1)
    end = date(year, 12, 31)
    cells = []
    while day <= end:
        level = active.get(day.isoformat(), 0)
        cells.append(f'<td data-date="{day.isoformat()}" data-level="{level}"></td>')
        day += timedelta(days=1)
    return "<table>" + "".join(cells) + "</table>"


class CalendarParsingTests(unittest.TestCase):
    def test_parse_calendar_levels_reads_date_and_level(self):
        html = (
            '<td data-date="2026-12-18" id="x" data-level="2" class="ContributionCalendar-day"></td>'
            '<td data-date="2026-12-19" data-level="4"></td>'
            "<td>no calendar data</td>"
        )
        self.assertEqual(
            grid.parse_calendar_levels(html),
            {"2026-12-18": 2, "2026-12-19": 4},
        )

    def test_fetch_calendar_levels_merges_years_and_rejects_empty_page(self):
        pages = {
            "2025": calendar_html(2025, {"2025-12-21": 1}),
            "2026": calendar_html(2026, {"2026-12-18": 2}),
        }

        def fake_fetch(url):
            year = "2025" if "from=2025" in url else "2026"
            return pages[year]

        levels = grid.fetch_calendar_levels("user", date(2025, 12, 21), date(2026, 12, 23), fetch_text=fake_fetch)
        self.assertEqual(levels["2025-12-21"], 1)
        self.assertEqual(levels["2026-12-18"], 2)
        self.assertEqual(len(levels), 730)

        with self.assertRaises(RuntimeError):
            grid.fetch_calendar_levels("user", date(2025, 12, 21), date(2026, 12, 23), fetch_text=lambda url: "<html></html>")


class GridMathTests(unittest.TestCase):
    def test_grid_start_matches_generator_for_midweek_day(self):
        self.assertEqual(grid.grid_start(date(2026, 12, 23)), date(2025, 12, 21))

    def test_cell_positions_for_recent_days(self):
        start = grid.grid_start(date(2026, 12, 23))
        self.assertEqual(grid.cell_position(date(2026, 12, 18), start), (1122, 125))
        self.assertEqual(grid.cell_position(date(2026, 12, 19), start), (1122, 147))
        self.assertEqual(grid.cell_position(date(2026, 12, 23), start), (1144, 81))

    def test_active_cells_keeps_only_days_in_window(self):
        start = date(2025, 12, 21)
        end = date(2026, 12, 23)
        levels = {"2025-12-21": 1, "2026-12-18": 2, "2026-12-24": 4}
        cells = grid.active_cells(levels, start, end)
        self.assertEqual(set(cells), {(0, 15), (1122, 125)})


class RestoreTests(unittest.TestCase):
    def test_restores_missing_cells_with_dark_palette_and_is_idempotent(self):
        svg = make_svg(
            bricks='<rect x="1122" y="103" width="20" height="20" rx="3" fill="#0e4429"/>'
        )
        active = {(1122, 125): 2, (1144, 81): 4, (1122, 103): 1}
        restored, added, total = grid.restore_cells(svg, active, grid.THEMES["dark"])
        self.assertEqual(added, 2)
        self.assertEqual(total, 3)
        self.assertIn('<rect x="1122" y="125" width="20" height="20" rx="3" fill="#006d32"/>', restored)
        self.assertIn('<rect x="1144" y="81" width="20" height="20" rx="3" fill="#39d353"/>', restored)
        self.assertEqual(restored.count("fill=\"#006d32\""), 1)
        self.assertLess(restored.index("fill=\"url(#bm-grid)\"/>"), restored.index('x="1122" y="125"'))

        again, added_again, total_again = grid.restore_cells(restored, active, grid.THEMES["dark"])
        self.assertEqual(added_again, 0)
        self.assertEqual(total_again, 3)
        self.assertEqual(again, restored)

    def test_light_theme_uses_light_palette(self):
        svg = make_svg(dark=False)
        restored, added, _ = grid.restore_cells(svg, {(1122, 125): 3}, grid.THEMES["light"])
        self.assertEqual(added, 1)
        self.assertIn('fill="#30a14e"', restored)

    def test_signature_ignores_animation_and_detects_grid_changes(self):
        brick = '<rect x="1122" y="125" width="20" height="20" rx="3" fill="#0e4429"/>'
        first = make_svg(bricks=brick + '<g><animate attributeName="display" values="inline;none"/></g>')
        second = make_svg(bricks='<g><animate attributeName="display" values="inline;none"/></g>' + brick)
        changed = make_svg(bricks='<rect x="1122" y="125" width="20" height="20" rx="3" fill="#26a641"/>')
        self.assertEqual(grid.grid_signature(first), grid.grid_signature(second))
        self.assertNotEqual(grid.grid_signature(first), grid.grid_signature(changed))

    def test_missing_grid_background_is_reported(self):
        with self.assertRaises(RuntimeError):
            grid.restore_cells("<svg></svg>", {(0, 15): 1}, grid.THEMES["dark"])


class MainTests(unittest.TestCase):
    def _run(self, svg_path, previous_svg, output_path, today="2026-12-23"):
        pages = {
            "2025": calendar_html(2025, {}),
            "2026": calendar_html(2026, {"2026-12-18": 2, "2026-12-23": 4}),
        }

        def fake_fetch(url, timeout=30, attempts=1):
            return pages["2025"] if "from=2025" in url else pages["2026"]

        with mock.patch.object(grid, "_get", side_effect=fake_fetch):
            return grid.main(
                [
                    "--user",
                    "tester",
                    "--today",
                    today,
                    "--previous-svg",
                    str(previous_svg),
                    "--output",
                    str(output_path),
                    str(svg_path),
                ]
            )

    def test_main_restores_cells_and_marks_changed(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            svg_path = root / "dark.svg"
            previous = root / "previous.svg"
            output = root / "output.txt"
            svg_path.write_text(make_svg(), encoding="utf-8")
            previous.write_text(make_svg(), encoding="utf-8")

            self.assertEqual(self._run(svg_path, previous, output), 0)
            result = svg_path.read_text(encoding="utf-8")
            self.assertIn('x="1122" y="125"', result)
            self.assertIn('x="1144" y="81"', result)
            text = output.read_text(encoding="utf-8")
            self.assertIn("changed=true", text)
            self.assertIn("restored=2", text)

            second_output = root / "output2.txt"
            self.assertEqual(self._run(svg_path, svg_path, second_output), 0)
            self.assertIn("changed=false", second_output.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
