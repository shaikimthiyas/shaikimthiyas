"""Unit tests for the profile telemetry collector and SVG renderer."""

import importlib.util
import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

SCRIPT_PATH = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "update_telemetry.py"
spec = importlib.util.spec_from_file_location("update_telemetry", SCRIPT_PATH)
telemetry = importlib.util.module_from_spec(spec)
spec.loader.exec_module(telemetry)


def make_fetcher(fail=False):
    def fetcher(url, token=None, timeout=10):
        if fail:
            return None, "HTTP 503 for test: service unavailable"
        if url.endswith("/repos/shaikimthiyas/cambium-research"):
            return {
                "description": "Cambium test repo",
                "pushed_at": "2026-12-15T10:00:00Z",
                "created_at": "2026-11-12T06:28:01Z",
                "default_branch": "main",
                "language": "TypeScript",
                "stargazers_count": 1,
                "forks_count": 0,
                "open_issues_count": 2,
            }, None
        if url.endswith("/repos/shaikimthiyas/horologium"):
            return {
                "description": "Horologium test repo",
                "pushed_at": "2026-11-10T09:05:48Z",
                "created_at": "2025-05-05T05:15:44Z",
                "default_branch": "main",
                "language": "HTML",
                "stargazers_count": 0,
                "forks_count": 0,
                "open_issues_count": 0,
            }, None
        if url.endswith("/languages"):
            if "cambium" in url:
                return {"TypeScript": 800, "CSS": 200}, None
            return {"JavaScript": 900, "HTML": 100}, None
        if "/actions/runs" in url:
            if "cambium" in url:
                return {"workflow_runs": [{
                    "name": "Cambium CI",
                    "conclusion": "failure",
                    "status": "completed",
                    "event": "push",
                    "head_branch": "main",
                    "updated_at": "2026-12-15T15:10:00Z",
                    "html_url": "https://example.test/run/1",
                }]}, None
            return {"workflow_runs": [{
                "name": "Horologium CI",
                "conclusion": "success",
                "status": "completed",
                "event": "push",
                "head_branch": "main",
                "updated_at": "2026-11-10T09:10:00Z",
                "html_url": "https://example.test/run/2",
            }]}, None
        if "/commits?" in url:
            return [{"sha": "a"}, {"sha": "b"}, {"sha": "c"}], None
        return None, "Unexpected test URL: " + url
    return fetcher


def make_status_getter(ok=True):
    def getter(url, timeout=10):
        if ok:
            return 200, None
        return None, "TimeoutError: timed out"
    return getter


NOW = datetime(2026, 12, 15, 16, 0, 0, tzinfo=timezone.utc)


class TelemetryTests(unittest.TestCase):
    def test_build_snapshot_parses_valid_data(self):
        snapshot = telemetry.build_snapshot(
            now=NOW,
            json_get=make_fetcher(),
            status_get=make_status_getter(ok=True),
        )
        self.assertEqual(snapshot["schema_version"], 1)
        self.assertEqual(snapshot["generated_at"], "2026-12-15T16:00:00Z")
        self.assertEqual(len(snapshot["projects"]), 2)

        cambium = snapshot["projects"][0]
        self.assertEqual(cambium["repository"]["state"], "ok")
        self.assertEqual(cambium["repository"]["primary_language"], "TypeScript")
        self.assertEqual(cambium["languages"]["top"][0]["language"], "TypeScript")
        self.assertEqual(cambium["languages"]["top"][0]["share_percent"], 80.0)
        self.assertEqual(cambium["commits"]["last_30d"]["count"], 3)
        self.assertEqual(cambium["ci"]["conclusion"], "failure")
        self.assertTrue(all(h["state"] == "ok" for h in cambium["health"]))

        horologium = snapshot["projects"][1]
        self.assertEqual(horologium["ci"]["conclusion"], "success")
        self.assertEqual(horologium["health"], [])

    def test_unavailable_sources_do_not_crash_or_show_success(self):
        with mock.patch.object(telemetry.time, "sleep"):
            snapshot = telemetry.build_snapshot(
                now=NOW,
                json_get=make_fetcher(fail=True),
                status_get=make_status_getter(ok=False),
            )
        for project in snapshot["projects"]:
            self.assertEqual(project["repository"]["state"], "unavailable")
            self.assertIsNone(project["repository"]["description"])
            self.assertEqual(project["commits"]["last_30d"]["state"], "unavailable")
            self.assertEqual(project["commits"]["last_12m"]["state"], "unavailable")
            self.assertEqual(project["ci"]["state"], "unavailable")
        self.assertTrue(all(h["state"] == "unavailable" for h in snapshot["projects"][0]["health"]))

        svg = telemetry.render_svg(snapshot)
        self.assertIn("UNAVAILABLE", svg)
        self.assertNotIn("PASS /", svg)
        self.assertIn("0 / 2 OK", svg)
        summary = telemetry.summarize(snapshot)
        self.assertEqual(summary["ci_status"], "idle")
        self.assertEqual(summary["health_status"], "warn")

    def test_same_state_ignores_timestamps(self):
        first = telemetry.build_snapshot(
            now=NOW,
            json_get=make_fetcher(),
            status_get=make_status_getter(ok=True),
        )
        later = telemetry.build_snapshot(
            now=datetime(2026, 12, 16, 16, 0, 0, tzinfo=timezone.utc),
            json_get=make_fetcher(),
            status_get=make_status_getter(ok=True),
        )
        self.assertTrue(telemetry.same_telemetry_state(first, later))

        later["projects"][0]["commits"]["last_30d"]["count"] = 4
        self.assertFalse(telemetry.same_telemetry_state(first, later))

    def test_render_svg_is_deterministic_and_valid_looking(self):
        snapshot = telemetry.build_snapshot(
            now=NOW,
            json_get=make_fetcher(),
            status_get=make_status_getter(ok=True),
        )
        first = telemetry.render_svg(snapshot)
        second = telemetry.render_svg(snapshot)
        self.assertEqual(first, second)
        self.assertTrue(first.startswith('<svg xmlns="http://www.w3.org/2000/svg"'))
        self.assertIn('viewBox="0 0 1000 160"', first)
        self.assertIn("1 PASS / 1 FAIL", first)
        self.assertIn("2 / 2 OK", first)
        self.assertIn("LAST UPDATED 15 DEC 2026 / 16:00 UTC", first)
        self.assertIn('fill="#141518"', first)
        self.assertIn('#B9C3CC', first)
        self.assertNotIn('#C6A15B', first)
        self.assertIn("@keyframes pulse", first)
        self.assertIn("prefers-reduced-motion", first)
        self.assertIn('class="scan"', first)
        self.assertIn("05 / LAST SYNC", first)
        self.assertIn("SILVER STONE PLATE", first)
        self.assertIn("GITHUB SCHEDULE / BEST EFFORT / 30 MIN TARGET", first)
        self.assertNotIn("AUTO / 30 MIN TARGET", first)
        self.assertIn("SAVED SNAPSHOT", first)
        self.assertNotIn("2X DAILY", first)
        ET.fromstring(first)
        self.assertNotIn("98 PASSING", first)
        self.assertNotIn("21 SUITES", first)
        self.assertNotIn("PASSING (100%)", first)

    def test_write_outputs_skips_unchanged_recent_snapshot(self):
        first = telemetry.build_snapshot(
            now=NOW,
            json_get=make_fetcher(),
            status_get=make_status_getter(ok=True),
        )
        with tempfile.TemporaryDirectory() as tmp:
            data_path = Path(tmp) / "engineering-data.json"
            svg_path = Path(tmp) / "engineering-telemetry.svg"

            changed, saved = telemetry.write_outputs(first, data_path, svg_path)
            self.assertTrue(changed)
            self.assertEqual(saved["generated_at"], "2026-12-15T16:00:00Z")
            before_json = data_path.read_bytes()
            before_svg = svg_path.read_bytes()

            # Same data 30 minutes later: keep the old snapshot so no commit happens.
            later = telemetry.build_snapshot(
                now=datetime(2026, 12, 15, 16, 30, 0, tzinfo=timezone.utc),
                json_get=make_fetcher(),
                status_get=make_status_getter(ok=True),
            )
            changed, saved = telemetry.write_outputs(later, data_path, svg_path)
            self.assertFalse(changed)
            self.assertEqual(saved["generated_at"], "2026-12-15T16:00:00Z")
            self.assertEqual(data_path.read_bytes(), before_json)
            self.assertEqual(svg_path.read_bytes(), before_svg)

            # Same data after 6 hours: write a fresh sync time.
            stale = telemetry.build_snapshot(
                now=datetime(2026, 12, 15, 22, 0, 0, tzinfo=timezone.utc),
                json_get=make_fetcher(),
                status_get=make_status_getter(ok=True),
            )
            changed, saved = telemetry.write_outputs(stale, data_path, svg_path)
            self.assertFalse(changed)
            self.assertEqual(saved["generated_at"], "2026-12-15T22:00:00Z")
            self.assertIn("LAST UPDATED 15 DEC 2026 / 22:00 UTC", svg_path.read_text(encoding="utf-8"))

            # Changed data is saved right away.
            changed_data = telemetry.build_snapshot(
                now=datetime(2026, 12, 15, 22, 30, 0, tzinfo=timezone.utc),
                json_get=make_fetcher(),
                status_get=make_status_getter(ok=True),
            )
            changed_data["projects"][0]["commits"]["last_30d"]["count"] = 4
            changed, saved = telemetry.write_outputs(changed_data, data_path, svg_path)
            self.assertTrue(changed)
            self.assertEqual(saved["generated_at"], "2026-12-15T22:30:00Z")

    def test_svg_escapes_xml_text(self):
        snapshot = telemetry.build_snapshot(
            now=NOW,
            json_get=make_fetcher(),
            status_get=make_status_getter(ok=True),
        )
        snapshot["projects"][0]["name"] = '<script>&"bad"'
        svg = telemetry.render_svg(snapshot)
        self.assertNotIn("<script>", svg)
        self.assertIn("&lt;script&gt;", svg)

    def test_token_is_redacted_from_errors_and_output(self):
        token = "supersecret-token-value"

        def failing_fetcher(url, token=None, timeout=10):
            return None, "request failed with token supersecret-token-value"

        with mock.patch.object(telemetry.time, "sleep"):
            snapshot = telemetry.build_snapshot(
                now=NOW,
                token=token,
                json_get=failing_fetcher,
                status_get=make_status_getter(ok=False),
            )
        self.assertNotIn(token, json.dumps(snapshot))
        self.assertNotIn(token, telemetry.render_svg(snapshot))
        self.assertEqual(
            telemetry.sanitize_error("bad supersecret-token-value", token),
            "bad [redacted]",
        )

    def test_summarize_handles_missing_projects(self):
        snapshot = {"schema_version": 1, "generated_at": "2026-12-15T16:00:00Z", "projects": []}
        rendered = telemetry.render_svg(snapshot)
        self.assertIn("NO TRACKED PROJECTS", rendered)
        self.assertIn("NOT CONFIGURED", rendered)

    def test_readme_timestamp_updates_between_markers_and_preserves_newlines(self):
        snapshot = telemetry.build_snapshot(
            now=NOW,
            json_get=make_fetcher(),
            status_get=make_status_getter(ok=True),
        )
        original = (
            "before\r\n"
            "<!-- TELEMETRY:LAST-REFRESHED:START -->\r\n"
            "*Engineering telemetry last saved snapshot: 01 JAN 2026 / 00:00 UTC. Old.*\r\n"
            "<!-- TELEMETRY:LAST-REFRESHED:END -->\r\n"
            "after\r\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "README.md"
            path.write_bytes(original.encode("utf-8"))

            self.assertTrue(telemetry.update_readme_timestamp(path, snapshot))
            updated = path.read_bytes().decode("utf-8")
            self.assertIn(
                "*Engineering telemetry last saved snapshot: 15 DEC 2026 / 16:00 UTC. "
                "Only the built-in GitHub Actions schedules refresh the cards: telemetry and stats target every 30 minutes, "
                "the activity graph hourly, and the arcade every 3 hours. GitHub can delay or skip these runs. "
                "No outside trigger is set up. "
                "A new snapshot is saved when data changes or the last sync is over 6 hours old. "
                "Source: GitHub REST API data and configured HTTP health checks. "
                "Raw data: [engineering-data.json](assets/data/engineering-data.json).*",
                updated,
            )
            self.assertNotIn("01 JAN 2026", updated)
            self.assertNotIn("\n", updated.replace("\r\n", ""))
            self.assertTrue(updated.startswith("before\r\n<!-- TELEMETRY:LAST-REFRESHED:START -->\r\n"))
            self.assertTrue(updated.endswith("<!-- TELEMETRY:LAST-REFRESHED:END -->\r\nafter\r\n"))
            self.assertFalse(telemetry.update_readme_timestamp(path, snapshot))
            self.assertEqual(path.read_bytes().decode("utf-8"), updated)

    def test_health_retries_transient_failures(self):
        responses = [(429, None), (503, None), (200, None)]
        calls = []

        def getter(url, timeout=10):
            calls.append(url)
            return responses.pop(0)

        results = telemetry.collect_health(
            [{"name": "API health", "url": "https://example.test/health"}],
            NOW,
            status_get=getter,
            sleep=lambda seconds: None,
        )
        self.assertEqual(len(calls), 3)
        self.assertEqual(results[0]["state"], "ok")
        self.assertEqual(results[0]["http_status"], 200)

    def test_health_gives_up_after_retries_and_keeps_last_status(self):
        calls = []

        def getter(url, timeout=10):
            calls.append(url)
            return 429, None

        results = telemetry.collect_health(
            [{"name": "API health", "url": "https://example.test/health"}],
            NOW,
            status_get=getter,
            sleep=lambda seconds: None,
        )
        self.assertEqual(len(calls), len(telemetry.HEALTH_RETRY_DELAYS) + 1)
        self.assertEqual(results[0]["state"], "unavailable")
        self.assertEqual(results[0]["http_status"], 429)

    def test_health_does_not_retry_permanent_client_error(self):
        calls = []

        def getter(url, timeout=10):
            calls.append(url)
            return 404, None

        results = telemetry.collect_health(
            [{"name": "Missing", "url": "https://example.test/missing"}],
            NOW,
            status_get=getter,
            sleep=lambda seconds: None,
        )
        self.assertEqual(len(calls), 1)
        self.assertEqual(results[0]["state"], "unavailable")
        self.assertEqual(results[0]["http_status"], 404)

    def test_readme_timestamp_skips_when_markers_are_missing(self):
        snapshot = telemetry.build_snapshot(
            now=NOW,
            json_get=make_fetcher(),
            status_get=make_status_getter(ok=True),
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "README.md"
            path.write_bytes(b"no markers\n")
            self.assertFalse(telemetry.update_readme_timestamp(path, snapshot))
            self.assertEqual(path.read_bytes(), b"no markers\n")


if __name__ == "__main__":
    unittest.main()
