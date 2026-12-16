# Technology Hive, Gilded Stone & Interactive Exhibit

**Date:** 2026-12-16 (revised)
**Status:** Built and previewed. `README.md` is not changed yet. The repository is still private, so no Pages deploy has run.

---

## 1. Decisions taken

| Item | Decision |
|---|---|
| Matrix format | README shows one honeycomb hive plate (`assets/technology-hive.svg`) with original-colour tool marks, plus the Markdown indices table. The interactive exhibit shows clickable hexagon cells. |
| Tools shown | Verified tools only. Antigravity stays because the user confirmed it (Q09), and is labelled user-confirmed. The 22 unverified tools from the old matrix are excluded. |
| Stats theme | Gilded Stone (silver, gold, bronze) on every generated card and on the telemetry plate. Trophy uses `gruvbox` because that action accepts preset names only. |
| Telemetry | Both options: interactive exhibit page reading `engineering-data.json` (Option A), and an animated SVG plate in the README (Option B). |
| Pages | Yes. `pages.yml` builds and deploys the exhibit after the repo becomes public and Pages is set to GitHub Actions. |

---

## 2. Verified matrix entries

| Index | Discipline | Entries | Status |
|---|---|---|---|
| 01 | Languages | TypeScript, JavaScript, SQL, Go | Verified in source |
| 02 | AI & Retrieval | LLM/RAG modules, pgvector (plus citation verifier and evaluation harness in the table) | Verified in source |
| 03 | Backend & Data | Node.js, NestJS 12, Express, TypeORM, PostgreSQL, Redis, BullMQ, Zod, Socket.IO | Verified in source |
| 04 | Frontend | Next.js 16, React 19, Tailwind CSS 3, HTML5, CSS3, Vite | Verified in source |
| 05 | DevOps & Tooling | Docker, Git, GitHub, GitHub Actions, Antigravity | Verified in source; Antigravity user-confirmed |

Excluded until the user confirms use: Python, Java, Rust, Kubernetes, TensorFlow, GitLab, Firebase, Supabase, MongoDB, MySQL, Notion, PowerShell, NumPy, VS Code, Figma, JetBrains, Visual Studio, Linux, LangChain, FastAPI, scikit-learn, PyTorch, Hugging Face, Miro, Obsidian.

---

## 3. Honeycomb hive and cells

- `assets/technology-hive.svg`: one plate (1000×626) with 5 zone plates — Languages, AI & Retrieval, Backend & Data, Frontend, DevOps. Pointy-top hexagons tessellate with gold joint rivets. Original tool colours are kept; hexagon rims are silver-grey with a thin bronze inner rim.
- Logos come from Simple Icons (original brand colours) except CSS3 (local original shield) and five neutral marks: SQL, LLM/RAG, pgvector, BullMQ, Antigravity. No official logo exists for those five; the README legend and exhibit say so.
- Express, Socket.IO, Next.js, and GitHub use light ink because their official marks are black and would vanish on the dark plate.
- `assets/matrix/*.svg`: 26 matching hexagon cells (104×120) for the interactive exhibit. README does not embed them individually.
- README section 03 shows the hive plate, then the Markdown "03.1 TECHNOLOGY INDICES" table.

## 3.1 Gilded Stone palette

| Token | Hex | Role |
|---|---|---|
| Stone | `14130F` | Card background |
| Limestone | `EDE6D8` | Titles, main values |
| Silver | `C9C2B4` | Body text |
| Gilt | `C6A15B` | Icons, labels, activity line, ok status |
| Bronze | `B08955` | Accents, section codes |
| Aged bronze | `544B3C` | Borders |
| Dim | `8C8578` | Dates and footnotes |
| Terracotta | `C46A55` | CI or health warnings |

---

## 4. Interactive exhibit

| File | Role |
|---|---|
| `site/exhibit.template.html` | Page template: layout, CSS, vanilla JS, tool evidence text, filters, telemetry rendering |
| `.github/scripts/build_exhibit.py` | Injects base64 icon boxes, telemetry snapshot fallback, and the telemetry plate into the template |
| `.github/workflows/pages.yml` | Builds `_site/index.html`, copies telemetry JSON and plate, deploys GitHub Pages |
| `docs/content/03-exhibit-preview.html` | Standalone local preview with embedded data and icons |
| `docs/content/02-readme-preview.html` | Rebuilt README preview with a top switcher: **README** / **Interactive Exhibit** |

Exhibit features:

1. Technology matrix: 26 clickable hexagon cells with original-colour marks, index filter chips, text search, evidence detail panel, and clickable indices table.
2. Live telemetry: summary tiles, project cards for Cambium and Horologium, language bars, latest completed CI run with link, health checks, related repo links, per-project raw JSON, refresh button, and 5-minute auto-refresh toggle.
3. Honest failure states: failed CI stays red, unavailable data reads as unavailable, missing health endpoints read as not configured.
4. Local preview uses the embedded snapshot. On GitHub Pages the page fetches `assets/data/engineering-data.json` on load and on refresh.

---

## 5. How to enable GitHub Pages later

1. Make the repository public (separate approval).
2. Open **Settings → Pages → Build and deployment → Source** and choose **GitHub Actions**.
3. Run the **Deploy Interactive Exhibit** workflow (or push to `main`). The site URL will be `https://shaikimthiyas.github.io/shaikimthiyas/`.
4. The README links `#matrix` and `#telemetry` on that URL resolve after this deploy.

If the profile repository is renamed, update the two exhibit links in `README.md` (section 02 and section 03).
