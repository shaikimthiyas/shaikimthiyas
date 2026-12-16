# Engineering Evidence Audit

**Mission:** Phase 1 (plan)
**Date:** 2026-12-15
**Auditor:** Freebuff
**Scope:** Public repositories of `shaikimthiyas` plus `kalviumcommunity/S92_Imthiyas_Capstone_Cambium`.
**Method:** Full Git clones into a temporary folder outside the Git repo; source, manifests, workflows, and tests inspected locally. GitHub Actions status read from the public GitHub API. Horologium tests were run locally. No tokens printed. No project files changed.

---

## 0. Labels used

| Label | Meaning |
|---|---|
| VERIFIED | Found in source, manifest, Git history, test output, or API response on 2026-12-15. |
| PARTIALLY VERIFIED | Some code or config exists, but no runtime result or full end-to-end proof. |
| NOT IMPLEMENTED | Only docs/design exist, or no code found. |
| NOT FOUND | Claimed or listed, but no file or dependency found in the audited repos. |
| NEEDS USER | Cannot be resolved from the repositories. |

---

## 1. Summary table

| Repo | Commits (first–last) | Stack found | Tests | CI latest completed | Classification | Profile use |
|---|---|---|---|---|---|---|
| `shaikimthiyas/cambium-research` | 348 (2026-08-03 – 2026-12-15) | Next.js 16, React 19, NestJS 12, TypeORM, PostgreSQL + pgvector, Redis, BullMQ, Zod, Socket.IO | 92 spec/test files | **failure** (2 jobs failed) on 2026-12-15 | Primary engineering showcase | Yes, main card |
| `kalviumcommunity/S92_Imthiyas_Capstone_Cambium` | 348 (same history) | Same tree, byte-identical | Same | **failure** (same) | Mirror of the personal repo | Link choice needs user (Q03) |
| `shaikimthiyas/horologium` | 93 (2025-05-05 – 2026-11-09) | Node/Express, JavaScript, ioredis, pg, ws, Zod; one Go NTP service | 22 test files. Local run: **127 tests, 19 suites, 127 pass, 0 fail** | **success** on 2026-11-10 | Secondary, real project | Yes, own card |
| `shaikimthiyas/mycelium` | 1 (2026-10-17) | None. 8 Markdown files only | None | None | Product/architecture proposal | Only as design work |
| `shaikimthiyas/threadbase-vote-endpoint` | 1 (2026-08-11) | TypeScript, Express, Prisma, PostgreSQL | No test script | None | Small practice API | No |
| `shaikimthiyas/hospital-appointment-api` | 1 (2026-08-08) | TypeScript, Prisma | No test script | None | Small practice API | No |
| `shaikimthiyas/streamly-api` | 1 (2026-07-23) | JavaScript, Express, Mongoose | None | None | Fork of a learning starter by another author | No |
| `shaikimthiyas/api_deployment` | 4 (2026-03-12) | JavaScript, Express | None | None | Practice deployment | No |
| `shaikimthiyas/deployment_Practice` | 1 (2026-03-11) | None. One README | None | None | Empty practice repo | No |
| `shaikimthiyas/blogify-api` | 1 (2026-02-18) | One JS file, no dependencies | None | None | Skeleton | No |

---

## 2. Cambium Research

### 2.1 Repository identity — VERIFIED

| Fact | `shaikimthiyas/cambium-research` | `kalviumcommunity/S92_Imthiyas_Capstone_Cambium` |
|---|---|---|
| Public, non-fork | Yes | Yes |
| Created | 2026-11-12 | 2026-08-03 |
| Last push | 2026-12-15 15:00:59Z | 2026-12-15 15:00:54Z |
| HEAD | `faa6e5f8bad9dee8fd9a373bba75c16107844433` | `faa6e5f8bad9dee8fd9a373bba75c16107844433` |
| Tree | `45ba3524ee742ec3ba0c93a236deee9f9793a48c` | `45ba3524ee742ec3ba0c93a236deee9f9793a48c` |
| Shared commits | 348 shared, 0 unique each | 348 shared, 0 unique each |
| First commit date | 2026-08-03 | 2026-08-03 |
| Commit authors | Only Shaik Mohamed Imthiyas T / shaikimthiyas, same Gmail | Same |

**Finding:** the two repos are exact mirrors in commit history and file tree. The Kalvium repo is the older org-hosted copy. The personal repo is a copy created later. Both are active and push together.

**Ownership:** every commit in both histories has the user's name and email. No other committer appears in the Git history. This does not prove who did team planning outside Git. The school context (Kalvium org) is real.

**Which is canonical?** NEEDS USER (Q03). Evidence for `shaikimthiyas/cambium-research`: its README badge links to its own Actions, its clone command uses its URL, and it is the personal account repo. Evidence for the Kalvium repo: it is the older repo and is hosted by the school org. Do not pick without confirmation.

### 2.2 Stack and structure — VERIFIED from manifests and code

- Monorepo: root scripts, `server/`, `client/`, `tests/`, `docs/`, `scripts/`, `.github/`, `bruno/`, `nginx/`, `backups/`.
- Backend (`server/package.json`):
  - `@nestjs/core ^12.0.1`, `typeorm ^1.1.1`, `pg ^8.23.0`, `pgvector ^0.3.0`
  - `bullmq ^6.3.15`, `ioredis ^5.11.1`
  - `socket.io`, `@nestjs/websockets`, `@nestjs/platform-socket.io`
  - `zod`, `class-validator`, `jsonwebtoken`, `bcryptjs`, `google-auth-library`
  - `vitest` for unit tests
- Frontend (`client/package.json`): `next ^16.4.6`, `react ^19.0.0`, `tailwindcss ^3.4.17`, `@tanstack/react-query`, `zustand`, `zod`, `socket.io-client`, Radix UI, `framer-motion`.
- 92 spec/test files (30 in `tests/unit` + `tests/e2e`, 62 next to server/client source). Wait: breakdown: 20 `tests/unit`, 12 `tests/e2e`, plus unit specs beside source such as `server/src/**/*.spec.ts`.
- 8 SQL migrations plus `schema.sql` (vector/RAG, RBAC, auth OTP, analytics, privacy, indexes).
- Ingestion crawlers exist for OpenAlex, arXiv, Crossref, DOAJ, Grants.gov, plus `grants-gov.crawler.ts`.
- AI/RAG: `server/src/modules/ai/`, `assistant/citation-verifier.service.ts`, `document-retrieval.service.ts`, `client/lib/ai/rag-engine.ts`, `ai-evaluation.harness.spec.ts`, `golden-dataset.json`.
- Deploy config: `Dockerfile`, `client/Dockerfile`, `server/Dockerfile`, `docker-compose.yml`, `render.yaml`, `netlify.toml`, `Caddyfile`, `nginx/`.
- Docs: 181 Markdown files, including ADRs, test strategy, and audit reports.

### 2.3 CI — VERIFIED from GitHub API

- Workflow: `.github/workflows/ci.yml` ("Cambium Enterprise CI/CD Pipeline"), plus `release-verify.yml`.
- Trigger: push to main/develop/feature branches, pull requests.
- Jobs: backend unit tests (Vitest, Node 20, Redis service), DB migration gate (pgvector/pgvector:pg16, schema + migrations twice for idempotency), frontend lint/build (Next.js), root Jest unit tests, production dependency/secret/env audit, Playwright E2E + accessibility, Docker multi-stage build.
- Total workflow runs: 237 (personal repo).
- Latest runs (2026-12-15):
  - 15:18:23Z — in progress at check time
  - 15:01:02Z — completed, **failure**
  - 14:16:59Z — completed, **failure**
  - 10:37:55Z — completed, **failure**
  - 10:21:14Z — completed, **failure**
- Jobs in latest completed run (`49570218538`):
  - Frontend UI Verification (Next.js 16) — success
  - Root Unit Tests (Jest) — success
  - Backend API Verification (NestJS) — success
  - Database Schema & Migration Gate (PG16 + pgvector) — success
  - Production Dependency, Secret & Env Audit — **failure**
  - Playwright E2E & Accessibility Suite — **failure**
  - Docker Multi-Stage Build Quality Gate — skipped

**Rule for profile:** do not show a green CI badge or claim all checks pass. If CI is shown, use the real latest result with date, or omit CI and show the verified green jobs only. The green backend, DB, and frontend jobs are real evidence of working tests/build.

### 2.4 Live deployment — VERIFIED reachable

| URL | Result on 2026-12-15 |
|---|---|
| `https://cambium-research.vercel.app` | HTTP 200 |
| `https://cambium-api-ufj3.onrender.com/health` | HTTP 200 |

Reachable does not prove every feature works. It proves the sites respond.

### 2.5 Claim-by-claim check against profile README

| Claim in profile README | Evidence | Verdict |
|---|---|---|
| Grounded RAG pipeline with DOI citations | RAG/citation code and tests exist (`citation-verifier.service.ts`, `golden-dataset.json`) | PARTIALLY VERIFIED (code exists; no evaluation results run) |
| PostgreSQL + pgvector schema for papers, grants, authors | `pgvector ^0.3.0`, migrations `003_ai_rag_and_memory.sql`, schema.sql | VERIFIED |
| NestJS + Redis + BullMQ for OpenAlex ingestion | NestJS deps, BullMQ deps, ioredis, OpenAlex crawler | VERIFIED |
| RAG evaluation | `ai-evaluation.harness.spec.ts`, `golden-dataset.json`, `docs/audit/AI_AND_RAG_AUDIT.md` | PARTIALLY VERIFIED (harness exists; no displayed metric) |
| `NEXT.JS 14` tag | `client/package.json` has `next ^16.4.6`; README badge says Next.js 16.4 | **OUTDATED / WRONG** — update to Next.js 16 |
| Team project / own contribution | All 348 commits by the user; org-hosted copy exists | NEEDS USER for honest wording |
| Live deployment | Both URLs return 200 | VERIFIED reachable |

**Honest limitations already documented in repo:** `docs/audit/KNOWN_LIMITATIONS.md` lists fallback/mock paths (email outbox without Resend key, mock SAML IdP, in-memory Redis fallback, PDF OCR fallback). These should shape "known limitations" in the project card.

---

## 3. Horologium

### 3.1 Repository identity — VERIFIED

- `shaikimthiyas/horologium`, public, non-fork.
- Created 2025-05-05. Last push 2026-11-10 09:05:48Z. Last commit on main `8a176d5` (2026-11-09).
- 93 commits. Authors: Shaik Mohamed Imthiyas T, shaikimthiyas (same personal email), and earlier commits from `shaik.mohamed.s92@kalvium.community`.
- GitHub language field says HTML because the repo contains 13 large HTML pages. The app code is JavaScript (81 `.js` files), not TypeScript.

### 3.2 Stack — VERIFIED from manifests and code

- Runtime: Node.js, Express, vanilla frontend with Vite (multi-page HTML).
- Dependencies: `express`, `cors`, `dotenv`, `ioredis`, `pg`, `ws`, `zod`.
- Dev: `concurrently`, `vite`. No TypeScript, no React.
- One TypeScript file: `packages/client/index.d.ts` (type declarations for the JS client SDK).
- Go service: `server/ntp-stratum1` (4 `.go` files, own Dockerfile) — a Stratum-1 NTP daemon.
- Server modules: routes, controllers, middleware (API key, auth, rate limit, Redis rate limit, schema validator, problem details, metrics, health probes), db (SQLite/Turso, PostgreSQL), cache (Redis client), lifecycle shutdown, WebSocket SNTP.
- Marzullo logic: `tests/unit/marzullo.test.js` exists; source matches in `server/` services (Marzullo truechimer NTP / WebSocket SNTP engine).
- Timezone/DST logic: IANA/time math exists (`tests/unit/timeMath.test.js`, time controller/services).
- Docker: root multi-stage `Dockerfile` (Node 22 Alpine, builder + hardened runner, non-root, healthcheck) and NTP Dockerfile.
- Deploy files: `docker-compose.yml`, `deploy/` (Grafana dashboard etc.). README mentions `horologium.io` examples, but no live URL was verified. No GitHub homepage set.

### 3.3 Tests and CI — VERIFIED

- 22 test files under `tests/` (20 unit + 2 integration per listing), using `node --test`.
- **Local run on 2026-12-15:** `npm ci` succeeded; `npm test` exited 0.
  - tests 127
  - suites 19
  - pass 127
  - fail 0
  - skipped 0
  - duration about 10.5 s
  - Environment: Windows, Node v24.18.1, npm 11.16.0.
- Horologium's own README badge says "123 Passing · 18 Suites". The profile README says "21 Suites Passing". The telemetry script says "98 PASSING SUITES". **All three are stale.** Current verified count is 127 tests / 19 suites, dated 2026-12-15.
- CI (`ci.yml`): Node matrix 20.x and 22.x, `npm ci`, `npm test`, `npm run build`; then Docker build of gateway and Go NTP service, and `docker compose config`.
- Latest completed CI run: 2026-11-10 09:05:50Z, push, branch `feature/enterprise-design-system-and-ui-polish`, **success**.
- Total workflow runs: 111.

### 3.4 Claim-by-claim check against profile README

| Claim in profile README | Evidence | Verdict |
|---|---|---|
| IANA timezone / DST edge cases | Time math code + tests exist | VERIFIED (code + tests) |
| Marzullo interval agreement / clock skew | Marzullo module + `marzullo.test.js` + SNTP/Go NTP service | VERIFIED |
| Typed Zod request schemas | `zod` dependency, `schemaValidator.js`, schema validation test | VERIFIED |
| WebSocket event broadcasting | `ws` dependency, WebSocket SNTP server, `sntp.test.js` | VERIFIED |
| Redis-cached availability | `ioredis`, `server/cache/redisClient.js`, `redisRateLimiter.js` | VERIFIED |
| PostgreSQL | `pg`, `server/db/postgresClient.js` | VERIFIED |
| Docker multi-stage | Root `Dockerfile` has builder + runner stages; CI builds it | VERIFIED |
| `TYPESCRIPT` tag | App is JS; only `index.d.ts` declaration file | **MISLEADING** — change to Node.js/JavaScript |
| `21 Test Suites Passing` | Real: 127 tests in 19 suites; old badge says 18 suites | **WRONG** — replace with verified dated value |
| Node 20 / 22 | CI matrix 20.x and 22.x | VERIFIED |
| `MERIDIAN ENGINE` / Meridian Sync | Repo mentions "meridian" only as geographic meridian / meridian telemetry (UTC line). No second project, no separate repo, no "Meridian Sync" code. | **NEEDS USER (Q04)** |

---

## 4. Mycelium

- Repo: `shaikimthiyas/mycelium`, public, non-fork, created 2026-10-17, 1 commit `b666802` on 2026-10-17.
- Files: `README.md`, `AGENTS.md`, `docs/README.md`, `docs/architecture/overview.md`, `docs/design/design-system.md`, `docs/product/prd.md`, `docs/product/roadmap.md`, `docs/product/vision-brief.md`, `.gitignore`. That is 8 Markdown files and no source code.
- README describes a Kalvium-wide community platform and lists a "Tech Stack Baseline": TypeScript, Next.js, Node.js 24, pnpm, Tailwind v4, Supabase PostgreSQL + RLS, Supabase Auth, full-text search, Vitest + Playwright. No code exists for these yet.
- No tests. No CI. No deployment.

**Verdict:** product and system architecture proposal only. It can be shown as design work (PRD, architecture, design system, roadmap). It must not be described as built software. NEEDS USER (Q05) for solo/team context.

---

## 5. Other repositories (brief)

| Repo | Evidence | Recommendation |
|---|---|---|
| `threadbase-vote-endpoint` | 1 commit, 17 TS files, Express + Prisma + pg, one migration, seed script, no test script | Exclude from profile (practice build) |
| `hospital-appointment-api` | 1 commit, Prisma schema, 6 TS files (patients, doctors, appointments, seed, test stub), no real tests | Exclude |
| `streamly-api` | Fork of another author's Mongoose API starter (`SrikarKumar20`); README says Channel module is provided as reference and asks the student to build the Video module | Exclude; do not present as own project |
| `api_deployment` | 4 commits, single Express `server.js`, README is UTF-16 text | Exclude |
| `deployment_Practice` | README only | Exclude |
| `blogify-api` | 1 commit, one `src/index.js`, no dependencies | Exclude |

---

## 6. Technology matrix classification

Based on the two main repos only. Tools like VS Code, Figma, Miro, Obsidian, Notion are working tools, not code evidence.

| Technology in current matrix | Classification | Evidence |
|---|---|---|
| TypeScript | Used in project | Cambium (`.ts`/`.tsx`); NOT in Horologium app |
| JavaScript | Used in project | Horologium, small repos |
| Python | NOT FOUND | 5 `.py` files in Cambium, 0 in Horologium; no main project uses it |
| Java | NOT FOUND | No `.java` files in Cambium or Horologium |
| SQL | Used in project | Cambium migrations and `schema.sql` |
| LLM / RAG | Used in project | Cambium AI modules, RAG engine, evaluation harness |
| LangChain | NOT FOUND | 0 files in Cambium or Horologium |
| scikit-learn | NOT FOUND | 0 files |
| PyTorch | NOT FOUND as real use | 5 mentions in Cambium (check whether docs/optional; no Python training code). Treat as exploring, not used |
| Hugging Face | NOT FOUND as real use | 1 mention in Cambium. Treat as exploring |
| FastAPI | NOT FOUND | 0 files |
| Node.js | Used in project | Both main repos |
| NestJS | Used in project | Cambium backend |
| PostgreSQL | Used in project | Cambium and Horologium |
| Redis | Used in project | Cambium and Horologium |
| MySQL | NOT FOUND | 2 mentions in Cambium (likely docs/compat); no dependency found |
| pgvector | Used in project | Cambium dependency and migrations |
| React | Used in project | Cambium client |
| Next.js | Used in project | Cambium client (`next ^16.4.6`) |
| Tailwind CSS | Used in project | Cambium client dev dependency |
| HTML5 / CSS3 | Used in project | Horologium multi-page app |
| Git / GitHub | Used (tooling) | All repos, workflows |
| Docker | Used in project | Cambium and Horologium Dockerfiles, compose, CI build |
| Zod | Used in project | Cambium and Horologium |
| Express | Used in project | Horologium, small repos |
| Go | Used in project | Horologium NTP stratum-1 service (small component) |
| VS Code / Figma / Miro / Obsidian / Notion | Tool claims, not verifiable from code | Keep only if user confirms current use |
| Antigravity | Not part of current workflow | Remove from matrix (Q09) |

---

## 7. Contradictions and errors found in the current profile README

1. Test suites: README says 21; Horologium README badge says 18; telemetry script says 98; actual local run is 19 suites / 127 tests.
2. CI: hardcoded "PASSING (100%)" in telemetry SVG. Cambium CI is currently failing two jobs.
3. Cambium framework: profile card says `NEXT.JS 14`; actual dependency is Next.js 16.
4. Horologium stack: profile tag says `TYPESCRIPT`; actual app is JavaScript.
5. Horologium and Meridian Sync are merged into one project card. Evidence shows only Horologium. Meridian is not a separate repo.
6. Mycelium section uses "Architectural Dimensions" which is honest, but the showcase needs to state clearly that no code exists.
7. Tech matrix lists unverified tools (LangChain, FastAPI, MySQL, scikit-learn) and Antigravity.
8. Profile card says Cambium uses "RAG evaluation". An evaluation harness and dataset exist, but no verified result exists. Phrase as "evaluation harness" or omit.
9. OpenAlex "250M+ works" is external API marketing data, not project evidence.

---

## 8. Verified facts safe for README copy

- Cambium: Next.js 16 + React 19 client, NestJS + TypeORM server, PostgreSQL 16 with pgvector, Redis + BullMQ queues, Zod, Socket.IO, JWT/Google auth; OpenAlex/arXiv/Crossref/DOAJ/Grants.gov ingestion crawlers; 8 SQL migrations; 92 test files; backend, DB migration, and frontend CI jobs passed on the latest completed run; 2 CI jobs failed (dependency/secret audit, Playwright E2E); web app and API health endpoint return HTTP 200.
- Horologium: Node.js/Express + Vite multi-page app, ioredis, pg, ws, Zod; Marzullo NTP consensus module; Go Stratum-1 NTP service; multi-stage Docker (Node 22 Alpine, non-root); CI Node 20/22; latest CI success (2026-11-10); local test run 127/127 pass in 19 suites (2026-12-15).
- Mycelium: product/architecture documentation only: PRD, architecture overview, design system, roadmap; no code.

---

## 9. Questions this audit answers or raises

| # | Question | Answer from evidence and user |
|---|---|---|
| Q03 | Canonical Cambium repo | Both repos are byte-identical mirrors. User confirmed (2026-12-15): both stay. The Kalvium repo is the original institution capstone built from scratch. The personal `cambium-research` repo is a clone and parallel build made after the capstone. Show both links in one Cambium Research card with clear labels. |
| Q04 | Horologium vs Meridian Sync | Evidence: no Meridian project found, only geographic "meridian" references inside Horologium. User decided: Horologium is the user's active solo project; Meridian Sync is a future full-stack group project with a friend. No repo now; user will say later after starting it. |
| Q05 | Mycelium state | Docs only (8 Markdown files, 1 commit). No code. User states it is a planned full-stack community project; solo or group not decided. **No repo or card in README until user says.** |
| Q07 | Platform links | Not checked for activity in this audit. User will keep existing links for now and send the rest later. |
| Q09 | Antigravity | No code use in the two main repos. User decided to keep Antigravity in the matrix. |

---

## 10. Recommended content decisions before README rewrite

1. Cambium card: show verified stack and CI state honestly. Replace "Next.js 14" with Next.js 16. Mention 2 failing CI jobs if CI is shown. Show both repos in one card: the Kalvium institution capstone repo (built from scratch) and the personal `cambium-research` repo (clone and parallel build after the capstone).
2. Horologium card: remove TypeScript tag; show "Node.js • JavaScript • PostgreSQL • Redis • WebSockets • Docker". Use current test count with date: 127 tests / 19 suites, verified 2026-12-15. Or use live telemetry instead of static counts.
3. Meridian Sync: keep separate from Horologium. It is a future full-stack group project with a friend, not built yet. No repo and no README card until user says.
4. Mycelium: docs only. No repo link or card in README until user says.
5. Tech matrix: keep only verified tools. Keep Antigravity per user decision (Q09). Move PyTorch/Hugging Face/Python/Java/LangChain/FastAPI/MySQL/scikit-learn to "learning" only if user confirms; otherwise remove them.
6. Do not use the old telemetry script values. Rebuild telemetry in a later phase.
