# Telemetry Architecture

**Date:** 2026-12-15
**Scope:** Engineering evidence pipeline for the profile README. Phase 3. `README.md` is not changed yet.

---

## 1. Purpose

Show a small, real, dated evidence plate on the profile. Every value comes from a live source. No passing test counts, percentages, or uptime values are written by hand.

---

## 2. Pipeline

```
GitHub REST API (repos, languages, commits, Actions runs)
        +
Configured HTTP health endpoints
        |
        v
.github/scripts/update_telemetry.py
  - fetch with timeouts and error handling
  - normalize into versioned JSON
  - compare stable state (timestamps removed)
  - write only when data changed
        |
        +--> assets/data/engineering-data.json   (source of truth)
        +--> assets/engineering-telemetry.svg    (rendered only from JSON snapshot)
        |
        v
.github/workflows/profile-telemetry.yml
  - runs unit tests
  - runs collector with GITHUB_TOKEN
  - commits only changed outputs
```

No server. No database. No third-party package. Python standard library only.

---

## 3. Files

| Path | Role |
|---|---|
| `.github/scripts/update_telemetry.py` | Collector and SVG renderer |
| `.github/workflows/profile-telemetry.yml` | Scheduled + manual sync, tests, commit |
| `tests/test_update_telemetry.py` | Unit tests (7 tests) |
| `assets/data/engineering-data.json` | Generated data, schema v1 |
| `assets/engineering-telemetry.svg` | Generated SVG plate |
| `docs/engineering/telemetry-data-dictionary.md` | Field contract |
| `site/exhibit.template.html` | Interactive exhibit page template (matrix + live telemetry) |
| `.github/scripts/build_exhibit.py` | Builds the exhibit page with honeycomb cells and a data fallback |
| `.github/workflows/pages.yml` | Deploys the exhibit to GitHub Pages |

The old file `assets/live-telemetry.svg` is left untouched. It is no longer written by the workflow. Delete it later only with user approval.

---

## 4. What is tracked

| Project | Repository | Health endpoints |
|---|---|---|
| Cambium Research | `shaikimthiyas/cambium-research` (related mirror: `kalviumcommunity/S92_Imthiyas_Capstone_Cambium`) | Web app, API `/health` |
| Horologium | `shaikimthiyas/horologium` | None configured |

Mycelium and Meridian Sync are not tracked. User decision: no repo or card until later.

---

## 5. Signals on the SVG

Four compact tiles only:

1. **Tracked projects** — count and names.
2. **Commits / 30d** — sum of commits in the last 30 days from GitHub commits API. Shows `+` when a repo hit the page cap. Shows `UNAVAILABLE` when no repo returned data.
3. **CI latest completed** — count of latest completed workflow runs that passed or failed. In-progress runs are ignored. Unknown or missing results are shown as unavailable, not green.
4. **Live checks** — configured HTTP health endpoints returning status 200–399 at update time. Shows `NOT CONFIGURED` when there are none.

Footer shows schema version and last update time.

The plate is animated with CSS only (scan line, pulsing status dots, drifting rule, blinking live dot). Status dots are green for OK, terracotta when CI fails or a health check is down, and grey when data is unavailable. Animations stop under `prefers-reduced-motion`. The SVG stays deterministic: it contains no random or time-based values beyond the snapshot timestamp.

The interactive exhibit page (`site/exhibit.template.html`, built by `build_exhibit.py`) shows the same values as summary tiles and project cards. It fetches `assets/data/engineering-data.json` on GitHub Pages and falls back to an embedded snapshot in local preview.

Not collected in v1:
- Test counts (no trusted test report source is exposed to this workflow; avoids hardcoded counts).
- Coverage (no coverage artifact).
- Uptime over time (single check only, no history).
- Latency (varies every run and would create noisy commits).
- Stars, followers, streaks, profile views.

---

## 6. Reliability rules

| Rule | Implementation |
|---|---|
| Never retain stale success data | Each source has `state: ok / unavailable`. Failed fetch sets fields to `null` and stores an error. |
| Distinguish unavailable from zero | Counts are `null` when unavailable, not `0`. |
| Show timestamps | `generated_at` on snapshot; `fetched_at` / `checked_at` per source. |
| Validate responses | Type checks before reading list or dict. |
| Handle rate limits and HTTP errors | HTTP error code and short detail captured. No crash. |
| Protect tokens | `GITHUB_TOKEN` is read from env, sent only to `api.github.com`, never written. Error text redacts the token. |
| Least privilege | Workflow permission is `contents: write` only. |
| No commit when unchanged | Timestamps are stripped before state comparison. If state is equal, no file is written and the workflow stops. |
| No concurrent overwrite | Workflow `concurrency` group `profile-telemetry`, `cancel-in-progress: false`. |
| No race on push | Workflow commits, runs `git pull --rebase origin main`, then pushes. |
| Rendering never breaks README | SVG is static and self-contained. Failure states render text, not broken markup. |

---

## 7. Workflow triggers

- `schedule`: `17 6,18 * * *` (twice daily, UTC).
- `workflow_dispatch`: manual run.
- `push` to `main` when the script, workflow, or test file changes.

It does not trigger on generated output pushes, and the commit message includes `[skip ci]`.

---

## 8. Local commands

```bash
# Run unit tests
python -m unittest discover -s tests -p "test_*.py" -v

# Run collector (no token needed for low-volume local checks; token optional)
# PowerShell:  $env:GITHUB_TOKEN = "..." ; python .github/scripts/update_telemetry.py
python .github/scripts/update_telemetry.py
```

The second local run should print "Engineering telemetry unchanged." when no source value changed and should not change any file.

---

## 9. Known limits

- GitHub API without a token allows about 60 requests per hour. The collector makes about 15 calls per run. In Actions, `GITHUB_TOKEN` raises the limit.
- Cambium's CI is currently failing two jobs; the plate shows `1 PASS / 1 FAIL`, not a green badge.
- Health check proves an HTTP response at update time only. It does not prove full functionality.
- `generated_at` is the last time the snapshot's state changed, because unchanged runs do not rewrite files. The footer label says "LAST UPDATED", not "last checked".
- The Pages deploy relies on `pages.yml` schedule (47 minutes past 06:00 and 18:00 UTC), because telemetry commits use `[skip ci]` and do not trigger push-based deploys.

---

## 10. Next integration step

When `README.md` is approved, section `03 // ENGINEERING TELEMETRY` embeds `assets/engineering-telemetry.svg` and links to `assets/data/engineering-data.json`. The static table in the current draft is then removed.
