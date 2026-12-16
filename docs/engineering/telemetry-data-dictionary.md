# Telemetry Data Dictionary — Schema v1

**File:** `assets/data/engineering-data.json`
**Schema version:** `1`
**Updated by:** `.github/scripts/update_telemetry.py`

---

## Top-level object

| Field | Type | Description |
|---|---|---|
| `schema_version` | integer | Must be `1` for this document. |
| `generated_at` | string (UTC ISO-8601, `YYYY-MM-DDTHH:MM:SSZ`) | Time the current state was written. Unchanged runs do not rewrite it. |
| `source` | string | Human note: GitHub REST API v3 and configured HTTP health endpoints. |
| `projects` | array of project objects | Tracked projects in fixed order: Cambium Research, Horologium. |

---

## Project object

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable id: `cambium`, `horologium`. |
| `name` | string | Display name. |
| `repository` | object | Main GitHub repository data. |
| `related_repositories` | array of string | Other repos related to the project. Cambium lists the Kalvium capstone mirror. |
| `languages` | object | Language byte counts from GitHub. |
| `commits` | object | Commit counts for 30 days and 12 months. |
| `ci` | object | Latest completed GitHub Actions workflow run. |
| `health` | array of health objects | Configured HTTP checks. Empty array when none. |

---

## `repository`

| Field | Type | Nullable | Description |
|---|---|---|---|
| `state` | string | no | `ok` or `unavailable`. |
| `full_name` | string | no | `owner/name`. |
| `url` | string | no | Public GitHub URL. |
| `description` | string | yes | Repo description from GitHub. |
| `pushed_at` | string | yes | GitHub last push timestamp. |
| `created_at` | string | yes | Repo creation timestamp. |
| `default_branch` | string | yes | Default branch name. |
| `primary_language` | string | yes | GitHub's main language label. Can differ from real stack (Horologium shows HTML). |
| `stars` | integer | yes | Star count at fetch time. |
| `forks` | integer | yes | Fork count at fetch time. |
| `open_issues_and_prs` | integer | yes | GitHub `open_issues_count`, which includes pull requests. |
| `fetched_at` | string | no | Fetch time. |
| `error` | string | yes | Short error text when state is `unavailable`. No tokens. |

---

## `languages`

| Field | Type | Nullable | Description |
|---|---|---|---|
| `state` | string | no | `ok` or `unavailable`. |
| `fetched_at` | string | no | Fetch time. |
| `bytes` | object | yes | Map of language name to byte count. `null` when unavailable. |
| `top` | array | no | Up to five entries sorted by bytes descending, then name. Empty when unavailable. |
| `top[].language` | string | no | Language name. |
| `top[].bytes` | integer | no | Byte count. |
| `top[].share_percent` | number | no | Share of total bytes, rounded to 1 decimal. |
| `error` | string | yes | Error text when unavailable. |

---

## `commits`

Contains two objects: `last_30d` and `last_12m`. Both use the same shape.

| Field | Type | Nullable | Description |
|---|---|---|---|
| `state` | string | no | `ok` or `unavailable`. |
| `count` | integer | yes | Commits returned for the window. `null` when unavailable. |
| `truncated` | boolean | no | `true` when the pagination page cap was hit, so the real count is higher. |
| `fetched_at` | string | no | Fetch time. |
| `error` | string | yes | Error text when unavailable. |

Window start is `generated_at - 30 days` and `generated_at - 365 days`. Pagination stops when a page returns fewer than 100 items. Page cap is 6 (600 commits per window).

---

## `ci`

Latest completed workflow run from `/repos/{owner}/{repo}/actions/runs?status=completed&per_page=1`.

| Field | Type | Nullable | Description |
|---|---|---|---|
| `state` | string | no | `ok` or `unavailable`. |
| `fetched_at` | string | no | Fetch time. |
| `name` | string | yes | Workflow name. |
| `conclusion` | string | yes | `success`, `failure`, `cancelled`, `timed_out`, etc. `null` when unavailable. |
| `status` | string | yes | Run status (normally `completed`). |
| `event` | string | yes | Trigger: `push`, `pull_request`, etc. |
| `head_branch` | string | yes | Branch of the run. |
| `run_updated_at` | string | yes | GitHub `updated_at` of the run. |
| `url` | string | yes | Run HTML URL. |
| `error` | string | yes | Error text when unavailable. |

In-progress runs are not returned by this query, so the plate never shows a green result for an unfinished run.

---

## `health[]`

| Field | Type | Nullable | Description |
|---|---|---|---|
| `name` | string | no | Check label, e.g. `Web app`. |
| `url` | string | no | Checked URL. |
| `state` | string | no | `ok` when HTTP status is 200–399, else `unavailable`. |
| `http_status` | integer | yes | HTTP status code. `null` on network failure or timeout. |
| `checked_at` | string | no | Check time. |
| `error` | string | yes | Network error text when no status. |

---

## Change detection

The script strips `generated_at`, `fetched_at`, and `checked_at` from both old and new snapshots, then compares canonical JSON. If they are equal, no files are written. If they differ, both JSON and SVG are rewritten with fresh timestamps.

---

## Explicitly not in schema

| Missing field | Reason |
|---|---|
| `tests` count | No reliable test report artifact is available to the workflow. Not hardcoded. |
| `coverage` | No real coverage tool output. |
| `uptime` | No time-series monitor. |
| `latency_ms` | Volatile; would create daily churn. Not displayed. |
| secrets / tokens | Never written. Error text redacts token values. |
