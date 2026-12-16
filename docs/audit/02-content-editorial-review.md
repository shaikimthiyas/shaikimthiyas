# Content Editorial Review — Phase 2

**Date:** 2026-12-15
**Scope:** Review of the old README and the new draft in `docs/content/02-readme-draft.md`. `README.md` is unchanged.
**Standard:** Natural, specific, evidence-first engineering writing. No generic portfolio copy.

---

## 1. Removed or replaced elements

| Old element | Action | Reason |
|---|---|---|
| Long opening paragraph ("I design and build software around human constraints and distributed systems…") | Removed; replaced with one short intro in 00 | Repeats identity and makes broad claims before the evidence. |
| "Every project begins with a structural question and ends with code that can be tested, measured, and verified." | Removed | Generic promise. The telemetry and project cards show evidence directly. |
| Section `03 // LIVE SYSTEMS` badges (`PASSING (100%)`, `21 Suites Passing` / `98`, `OpenAlex 250M+`, `Docker Multi-Stage`) | Removed; replaced by dated, verified table | Numbers were hardcoded, contradicted each other, or were external marketing data. |
| "Live telemetry tracking repository commits, test suites, container builds, and external API pipelines across active projects." | Removed | Not true of the old script, which only used two `pushed_at` dates and fixed text. |
| "Currently in Motion" Horologium card with "Meridian Engine" | Removed; merged into Horologium record | The card duplicated the project card and mixed Horologium with Meridian. |
| `NEXT.JS 14` tag on Cambium | Replaced with Next.js 16 | `client/package.json` uses `next ^16.4.6`. |
| `TYPESCRIPT` tag on Horologium | Replaced with JavaScript / Node.js | App code is `.js`; only `packages/client/index.d.ts` is TypeScript. |
| "21 Test Suites" / "Active Invariant Engine" status | Replaced with verified local run: 127 tests, 19 suites, 2026-12-15 | Matches real test output. |
| "Marzullo's algorithm" mention in a marketing card | Moved into Horologium record with test evidence | Kept because code and tests exist. |
| `04 // THINGS UNDER CONSTRUCTION` framing | Renamed to `SYSTEM REGISTER` | "Under construction" hides the status differences between projects. |
| "Three systems exploring how people, information, and time behave under real-world constraints." | Removed | Poetic summary with no technical content. |
| Three long project "Engineering Dimensions" lists | Replaced with one record template (Problem / System / Architecture / Engineering decisions / Verification / Current state / Known limitations / Links) | Consistent, testable, shorter. |
| Cambium blockquote slogan | Removed | Marketing copy, adds no engineering fact. |
| Horologium blockquote "Time is local. Coordination isn't." | Removed | Nice line, but not evidence. Can return as a caption if the user wants. |
| Mycelium blockquote "Share a root. Grow a forest." | Removed | Same reason. |
| Mycelium claims about features ("Non-Algorithmic Indexing", "Progressive Peer Workflows", "Institutional Memory Schema") | Removed | No code exists. Draft states docs only and lists planned baseline as planned. |
| "OpenAlex (250M+)" and "WCAG AAA · OpenAPI 3.1" in telemetry script | Removed | Not project metrics and not verified. |
| `06 // NOTES FROM THE WORKBENCH` five generic paragraphs ("Exploring…", "Studying…", "Deepening my understanding…") | Replaced with four specific investigations | Each new item ties to real code or docs. |
| Platform 10-icon grid with subtitles ("Technical Discourse", "Models & Datasets", etc.) | Condensed to one link line | Reduces height and decorative labels. User asked to keep current links for now. |
| Long correspondence paragraph ("Have an interesting problem… Let's connect") and badge row | Replaced with one short invitation and email link | Less repetition, clearer contact. |
| Multiple statue captions (`OBJECT 001 · SCRUTINY`, `MERIDIAN ENGINE`, etc.) | Removed | Repeated decoration with low information value. Hero and closing art remain. |
| Closing falling-figure image | Removed from draft | Extra visual weight; closing inscription is enough. |
| "Human × Nature × Beyond" | Kept | User decision Q10. |
| "The Archaeology of Intelligence" title | Kept | User decision Q10. |

---

## 2. Language rules applied in the draft

- No banned phrases: "cutting-edge", "passionate technologist", "visionary", "next-generation", "groundbreaking", "revolutionary", "seamless", "deepening my understanding of", "exploring the world of".
- Short sentences. Active voice where possible.
- One idea per line in project records.
- Technical terms appear only when they name something real in the repo (pgvector, BullMQ, Marzullo, etc.).
- No em dash overuse. Current draft uses colons and full stops.
- Claims that are only user statements (for example "open to opportunities") are used only where the user confirmed them.
- No simulated metrics or ranking.

---

## 3. Claims marked or dropped

| Item | Treatment |
|---|---|
| Cambium two-repo labels | Confirmed by user (Q03). Both repos shown in one card with labels; no marker left. |
| Meridian Sync | Removed from draft per user (Q04): no repo, no card until later. |
| Mycelium | Removed from draft per user (Q03/Q05 follow-up): no repo or card until later. |
| Unverified tech list (Python, Java, LangChain, FastAPI, MySQL, scikit-learn, PyTorch, Hugging Face, Figma, Miro, Obsidian, Notion) | Left out of the main inventory. Kept in a visible draft note for user decision. |
| Antigravity | Kept in the inventory because the user confirmed it (Q09). |
| Institution/program wording | Not written. Status line says "Student" only. |
| RAG evaluation result | Not claimed. Draft says an evaluation harness and dataset exist, with no published result. |
| "Production-ready" | Never used. CI is currently failing 2 jobs on Cambium and this is stated. |

---

## 4. Tone check against the anti-slop questions

| Question | Draft answer |
|---|---|
| Is each section useful? | Yes: domains, tools, evidence, project records, method, investigations, links. |
| Is it specific? | Yes: named frameworks, versions where read from manifest, test counts, CI jobs, endpoints. |
| Is it true? | Verified facts carry dates and sources in `02-readme-architecture.md`. |
| Is it repeated? | Horologium appears once in domains as a short example and once in the register. No duplicate cards. |
| Can it be shorter? | Yes. Telemetry notes and confirmation markers are temporary and will be trimmed after pipeline and answers. |
| Would an interviewer challenge it? | They can check the links, test counts, CI runs, and live endpoints. Known limits are stated. |

---

## 5. Word count and next edit pass

- Final candidate is about 1,035 words after removing Meridian Sync and Mycelium cards, draft notes, and the static telemetry table.
- The live telemetry SVG replaces the static table in section 03.
- Next pass: user reviews the local preview, then replaces `README.md` with approval.
