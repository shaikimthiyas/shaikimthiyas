# Live Stats, Theme, Matrix & Exhibit — Plan and Decisions

**Date:** 2026-12-16 (revised)
**Status:** Implemented in `docs/content/02-readme-draft.md` and both preview files. `README.md` is not changed yet.

---

## 1. Visual theme: Gilded Stone (silver, gold, bronze)

All generated README cards use one palette:

| Token | Hex | Use |
|---|---|---|
| Stone | `14130F` | Card background, capsule header |
| Limestone | `EDE6D8` | Titles, main values |
| Silver | `C9C2B4` | Body text |
| Gilt | `C6A15B` | Icons, labels, activity line and points, ring, OK status |
| Bronze | `C98B4E` | Streak fire, warm accents |
| Aged bronze | `544B3C` | Borders |
| Dim | `8C8578` | Dates |
| Terracotta | `C46A55` | CI or health warnings |
| Soft rule | `2E2A22` | Inner rules |
| Muted date | `8A8478` | Dates, footer text, unavailable status |

Trophy action supports named presets only. It uses `gruvbox`, the closest warm dark preset to Gilded Stone. The local preview recolours the cached trophy SVG to the Gilded Stone palette.

---

## 2. Widgets in the draft

| Widget | Where it comes from | README image source |
|---|---|---|
| Typing SVG identity | `readme-typing-svg.demolab.com`, live | Direct URL (gilt `C6A15B`) |
| GitHub stats card | `readme-tools/github-readme-stats-action@v2.1.1` in `profile-stats.yml` | `stats-output` branch |
| Top languages card | `readme-tools/github-readme-stats-action@v2.1.1` in `profile-stats.yml` | `languages-output` branch |
| Streak card | `streak-stats.demolab.com` fetched in `profile-stats.yml` | `streak-output` branch |
| Trophy card | `Erik-Donath/github-profile-trophy@feature/generate-svg` in `trophy.yml` (`gruvbox`) | `trophy-output` branch |
| Contribution activity graph | `maurodesouza/github-readme-activity-graph-action@v1` in `activity-graph.yml` | `activity-graph-output` branch |
| Bomberman arcade animation | `abozanona/pacman-contribution-graph@main` in `arcade.yml` | `pacman-output` branch (dark and light SVGs) |
| Profile views badge | `visitor-badge.laobi.icu`, live | Direct URL (Gilded Stone colors) |
| Capsule header | `capsule-render.vercel.app`, live | Direct URL (Gilded Stone colors) |
| Technology hive | Local file `assets/technology-hive.svg` | Relative path in README |
| Hero GIF (The Digital Touch) | Local file `assets/digital-touch.gif` | Relative path in README (272 px) |
| Balustrade divider | Local SVG `assets/balustrade-rule.svg` | Relative path in README |
| Engineering telemetry plate | Our Python pipeline (`update_telemetry.py`) | `assets/engineering-telemetry.svg` |
| Interactive exhibit | Our builder (`build_exhibit.py`) + `site/exhibit.template.html` | GitHub Pages (deployed by `pages.yml`) |

The custom 30-day commit chart and the bootstrap `assets/stats/*.svg` files were removed. Card files are generated only by GitHub Actions workflows and stored on their output branches.

---

## 3. Workflows

All workflows run twice a day at separate minutes (cron `17/27/37/47 5,17 * * *` UTC), on `workflow_dispatch`, and when their own workflow file changes on `main`.

| File | Jobs | Output |
|---|---|---|
| `.github/workflows/profile-stats.yml` | stats, languages, streak | `stats-output`, `languages-output`, `streak-output` branches |
| `.github/workflows/trophy.yml` | trophy | `trophy-output` branch |
| `.github/workflows/activity-graph.yml` | activity graph | `activity-graph-output` branch |
| `.github/workflows/arcade.yml` | Bomberman arcade | `pacman-output` branch |
| `.github/workflows/profile-telemetry.yml` | tests + telemetry collector | commits `assets/data/engineering-data.json` and `assets/engineering-telemetry.svg` when state changes |
| `.github/workflows/pages.yml` | build + deploy exhibit | GitHub Pages (`_site/index.html` plus telemetry data and plate) |

Each stats job writes to its own output folder: `dist/stats/`, `dist/languages/`, and `dist/streak/`. A job never reads or pushes another job's folder.

Stats and languages use `readme-tools/github-readme-stats-action@v2.1.1` with `fail_on_error: true` so a failed fetch does not commit an error card. Every job checks that its SVG exists and contains `<svg` before it pushes.

---

## 4. Reliability verification (2026-12-16)

I ran every generator locally with the same actions and options, a real GitHub token, and the user's data:

| Generator | Result |
|---|---|
| readme-stats action `stats` | Wrote `stats.svg` (5.8 KB). Text shows 844 total commits, 249 PRs. |
| readme-stats action `top-langs` | Wrote `languages.svg` (5.4 KB). TypeScript 76.11%, JavaScript 8.28%, HTML 7.28%. |
| activity-graph action | Wrote `activity-graph.svg` (18.3 KB) with real contribution data. The old public endpoint returned 402; the action uses the GitHub token directly. |
| pacman-contribution-graph action | Wrote `bomberman-contribution-graph.svg` and `bomberman-contribution-graph-dark.svg` (about 150 KB each). |
| trophy action | Wrote `trophy.svg` (35.4 KB) with Commits, Repositories, Followers, Stars, Issues cards (dracula at that time; now `gruvbox`). |
| streak card | HTTP 200, 7.0 KB SVG. Gilded Stone fetch returned 7,028 bytes. |
| capsule-render and visitor-badge | HTTP 200, valid SVG. Gilded Stone fetches returned 2,007 and 1,318 bytes. |
| telemetry unit tests | 7 tests pass, including XML parse, animation keyframes, and reduced-motion fallback. |
| exhibit builder | Builds a self-contained page with 26 hexagon cells and the embedded snapshot. |
| workflow YAML | All 6 workflow files parse with PyYAML. |

The preview embeds generated SVGs with base64 so the preview shows their real output. The preview builder is temporary and is not committed.

---

## 5. Known limits

- The output branches do not exist until the workflows run after the first push to `main`. Raw URLs work for others after the repository becomes public.
- `GITHUB_TOKEN` counts public repository data only. Private contribution counts need a PAT secret and `count_private=true`.
- The trophy action supports named themes only; `gruvbox` is used for new runs. The preview shows the previous trophy SVG recolored toward gruvbox; the workflow will render the real preset.
- The exhibit page fetches `assets/data/engineering-data.json` on GitHub Pages. In the local preview it uses the embedded snapshot.
- GitHub Pages must be enabled with **Source: GitHub Actions** after the repository becomes public.
- `README.md` replacement is still pending user approval.
