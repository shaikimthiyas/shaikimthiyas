# Identity Spec — Profile README

**Mission:** 01
**Date:** 2026-12-15
**Repository:** `shaikimthiyas/shaikimthiyas` (local path `archaeology_of_intelligence_readme_bundle/archaeology_of_intelligence_readme`)
**Base commit:** `979d979` (equal to `origin/main`, clean working tree)
**Status:** Draft for user review. Nothing in `README.md` is changed.

---

## 1. How to read this document

Every statement has one label:

| Label | Meaning |
|---|---|
| **VERIFIED** | Checked directly from a live source on 2026-12-15 (GitHub API, local Git, local files). |
| **AUTHOR-STATED** | Written by the user or by earlier project docs. Not yet checked against code. |
| **INFERRED** | A reasonable reading of the data. Not a fact. |
| **UNKNOWN** | No reliable source. Listed as a question in Section 10. |

Rule for the README: only VERIFIED facts and user-confirmed AUTHOR-STATED facts go into final copy. UNKNOWN items stay out until the user answers.

---

## 2. Verified identity facts

| Field | Value | Source | Label |
|---|---|---|---|
| GitHub login | `shaikimthiyas` | GitHub API `/users/shaikimthiyas` | VERIFIED |
| Display name | Shaik Mohamed Imthiyas T | GitHub API; `README.md`; local `git config user.name` | VERIFIED |
| GitHub bio | "Building systems with clarity and intent. AI • Product Engineering • Design" | GitHub API | VERIFIED |
| Account created | 2024-10-14 | GitHub API | VERIFIED |
| Public repos | 9 (1 fork: `streamly-api`) | GitHub API `/users/shaikimthiyas/repos` | VERIFIED |
| Followers / following | 1 / 0 | GitHub API | VERIFIED |
| Public profile location, company, blog | Empty | GitHub API | VERIFIED |
| Public social accounts (GitHub API field) | Empty list | GitHub API `/users/.../social_accounts` | VERIFIED |
| Profile repository | `shaikimthiyas/shaikimthiyas` returns HTTP 404 anonymously. Earlier authenticated `git ls-remote` worked, so the repo exists and is private. | API check 2026-12-15; Mission 00 | VERIFIED |
| Local Git author email | Same Gmail address that appears in README section 08 | `git config user.email` | VERIFIED |
| Repo remote | `https://github.com/shaikimthiyas/shaikimthiyas.git` | `git remote -v` | VERIFIED |
| Default branch | `main` | Git | VERIFIED |
| Public project URLs in README | GitHub, LinkedIn, LeetCode, X, Hugging Face, Kaggle, Stack Overflow, Hashnode, Dev.to, GitBook, email | `README.md` section 07–08 | URLs exist in the file; **activity is UNKNOWN** |

---

## 3. Identity core (positioning)

These lines are the current public voice. They are AUTHOR-STATED, not external facts. Keep, edit, or drop with user approval.

| Element | Current text | Status |
|---|---|---|
| Name block | `SHAIK MOHAMED IMTHIYAS T` | VERIFIED |
| Formula | `f(patterns, people, systems) → solutions` | AUTHOR-STATED |
| Focus line | `AI & INTELLIGENT SYSTEMS · SOFTWARE ENGINEERING · PRODUCT THINKING` | AUTHOR-STATED |
| Identity statement | "I study connections. Then I build what they make possible." | AUTHOR-STATED |
| Brand title | "The Archaeology of Intelligence" | AUTHOR-STATED |
| Closing inscription | "The work is the argument." / "Human × Nature × Beyond" | AUTHOR-STATED |
| GitHub bio (alternative positioning) | "Building systems with clarity and intent. AI • Product Engineering • Design" | VERIFIED as profile text |

**Decision needed (Q08):** the README focus line and the GitHub bio use different wording. The final README should use one positioning line, and the GitHub bio should match it. Proposed direction from the plan: keep the formula and the "I study connections" line, align the focus line with the bio's three areas (AI, software engineering, product thinking).

---

## 4. Who this profile is for (INFERRED, needs confirmation)

| Audience | What they should get in 30 seconds |
|---|---|
| Recruiter / hiring reviewer | Who you are, what kind of engineer you are, strongest work, contact |
| Engineering interviewer | Real systems, real decisions, real test/CI evidence, honest limits |
| Peers and collaborators | Domains, current investigations, ways to work with you |

Goal from the brief: **70% engineering evidence, 30% editorial identity**. The README is a field record, not a landing page.

---

## 5. Engineering domains (AUTHOR-STATED; map to audit evidence in Mission 02)

Current README lists four areas:

1. **Intelligence & Retrieval** — grounded AI, retrieval, evaluation.
2. **Backend & Platform** — services, typed APIs, queues, relational data.
3. **Distributed Systems** — caching, state, timezone invariants, latency.
4. **Product Architecture** — interfaces, information design.

Proposed final domain names (from plan, subject to audit):

1. AI & Intelligent Systems
2. Backend & Platform Engineering
3. Distributed Systems & Data
4. Product & Interface Engineering

Each domain needs one real example from a verified repo. Domain claims stay generic until Mission 02 checks the code.

---

## 6. Project identity map

### 6.1 Public repository facts (VERIFIED, GitHub API 2026-12-15)

| Repository | Fork | Language | Created | Last push | Description |
|---|---|---|---|---|---|
| `shaikimthiyas/cambium-research` | No | TypeScript | 2026-11-12 | 2026-12-15 | "Cambium - AI-Powered Research Opportunity Discovery & Intelligence Platform for Modern Scholarship" |
| `kalviumcommunity/S92_Imthiyas_Capstone_Cambium` | No | TypeScript | 2026-08-03 | 2026-12-15 | "AI-powered research intelligence platform for discovering opportunities, connecting knowledge, and accelerating research workflows." |
| `shaikimthiyas/horologium` | No | HTML | 2025-05-05 | 2026-11-10 | "Intelligent time intelligence platform for timezone conversion, global scheduling, and optimal meeting coordination across time zones." |
| `shaikimthiyas/mycelium` | No | None | 2026-10-17 | 2026-10-17 | "A community-driven growth ecosystem connecting students, mentors, and knowledge to cultivate collaboration and shared learning." |
| `shaikimthiyas/threadbase-vote-endpoint` | No | TypeScript | — | 2026-08-11 | (none) |
| `shaikimthiyas/hospital-appointment-api` | No | TypeScript | — | 2026-08-08 | (none) |
| `shaikimthiyas/streamly-api` | Yes | None | — | 2026-07-23 | Fork of a Mongoose API starter (Module 3, ADS) |
| `shaikimthiyas/api_deployment` | No | JavaScript | — | 2026-03-12 | "1st deployment" |
| `shaikimthiyas/deployment_Practice` | No | None | — | 2026-03-11 | (none) |
| `shaikimthiyas/blogify-api` | No | None | — | 2026-02-21 | (none) |

### 6.2 Candidate projects for the System Register

| Project | Role in profile | Current README claims (AUTHOR-STATED, need audit) | Open identity issue |
|---|---|---|---|
| **Cambium Research** | Primary engineering showcase | Grounded RAG with DOI citations, PostgreSQL + pgvector, NestJS, Redis/BullMQ ingestion of OpenAlex, RAG evaluation | Two active repos push at almost the same time (2026-12-15 15:00:54Z and 15:00:59Z). Likely mirror or sync. **Canonical link unknown.** Team vs personal ownership unknown. |
| **Horologium** | Temporal engineering | IANA/DST edge cases, Marzullo clock agreement, Zod validation, WebSockets, Redis cache, PostgreSQL, Docker multi-stage, "21 test suites passing" | Repo language reports HTML, which contradicts a Node/TypeScript backend claim. **Needs audit.** |
| **Meridian Sync** | Separate project or alias? | Current README merges it with Horologium as "04.2 Meridian Sync (Horologium)". Artifact files exist for both (`artifact-meridian.svg`, `artifact-horologium.png`). | **Identity unresolved.** No separate Meridian repo is public. |
| **Mycelium** | Product and system design | "Architectural proposal"; no code claims in README | Repo lists no language and has only a short push window. **Must be shown as design work, not software, unless audit finds code.** |

### 6.3 Other repos

Six other public repos exist. They are learning/practice repos based on names, descriptions, and dates (INFERRED). Proposed treatment: **do not give them sections**. Optionally mention them in one line, or leave them out. No evidence yet that they belong on the profile.

---

## 7. Technology claims

The current matrix lists 31 technologies across 6 groups (37 SVGs exist in both `assets/tech/` and `assets/hex/`). All status labels (`USED`, `FAMILIAR`, `EXPLORING`) are AUTHOR-STATED and are not yet checked against code.

Proposed rule for the rebuild:
- A technology moves to "Used in projects" only if Mission 02 finds it in a real repo (manifest, imports, config, or schema).
- "Learning" stays only for tools the user confirms.
- Tools with no evidence get removed.
- Logos must be the official shape. Both `assets/tech/<name>.svg` and `assets/hex/<name>.svg` exist; one set should be chosen after visual QA.
- `Antigravity` appears in the list. It is the old development environment, not part of the current workflow. **Proposed: remove from the matrix (Q09).**

---

## 8. Voice and writing constraints

| Rule | Detail |
|---|---|
| Plain, specific English | Concrete facts over adjectives. Short sentences. |
| Identity language | Keep "I study connections. Then I build what they make possible." unless changed by the user. |
| Keep the distinct idea | The Convergence Engine and its nine signals: Perspective, Inference, Conversation, Migration, Diffusion, Inertia, Signal/Noise, Interference, Calibration. Present as a working method, not a scientific law. |
| Banned phrases | cutting-edge, passionate technologist, visionary, next-generation, groundbreaking, revolutionary, seamless, "ecosystem of innovation", "deepening my understanding of", "exploring the world of" |
| Remove | Repeated intro paragraphs, ten-platform wall, multiple statue captions, overuse of em dashes, claims that imply code where only docs exist |
| Length target | 1,200–1,600 words (current: 2,556) |
| Honesty rule | Unknown or not-built features are labeled as design or future work, or left out |

---

## 9. Visual identity (from `docs/design/readme-art-direction.md` and current README)

Palette is established and currently used by SVGs and README inline styles:

| Token | Hex | Use |
|---|---|---|
| Obsidian | `#10120F` | Background |
| Basalt | `#191C18` | Panels |
| Warm White | `#F5F3EC` | Priority headings |
| Limestone | `#D9D2C2` | Body text |
| Archival Paper | `#E9E2D3` | Light panels |
| Graphite | `#77766D` | Metadata |
| Mineral Green | `#718765` | Main accent |
| Deep Forest | `#354C38` | Frames |
| Oxidized Bronze | `#A27C50` | Time/Horologium accent |
| Faint Rule | `#393B34` | Lines |

Portrait: the current design uses **classical statue photographs** (angel, face fragment, busts, hands, ruins), not a personal portrait. No personal photo exists in the workspace. The proposed "sculptural portrait of Imthiyas" cannot be made without a real photo you supply. **See Q06.**

Typography: headings in Cinzel/EB Garamond/Cormorant style; labels in monospace (IBM Plex Mono). GitHub strips custom CSS and web fonts in Markdown, so custom fonts only work inside baked images/SVGs. Text content must use system fonts.

---

## 10. Unknowns — questions for you

Please answer with the question number. Defaults are what I will use if you do not answer.

| # | Question | Why it matters | Default if unanswered |
|---|---|---|---|
| Q01 | Is the profile repo meant to become **public**? When? | The whole result cannot be verified on GitHub while private. Visibility needs your explicit approval. | Stay private. Build and QA locally. |
| Q02 | What is your **current status**? (student, final-year, graduate, open to internships/jobs, freelance) and which institution/program? "Kalvium" is implied by the capstone repo name, not confirmed. | Recruiters expect one clear line. Avoid wrong claims about education or availability. | Do not mention status or institution. |
| Q03 | Which is the **canonical Cambium repository**: `shaikimthiyas/cambium-research` or `kalviumcommunity/S92_Imthiyas_Capstone_Cambium`? Is one a mirror of the other? | Two active links confuse reviewers and split stars/issues. Only one should be primary. | Mission 02 compares both and shows evidence. Both links stay in docs only. |
| Q04 | Are **Horologium** and **Meridian Sync** the same project (renamed), or two separate projects? If separate, where is Meridian's repo? | The current README merges them into one card labeled "Meridian Sync (Horologium)". | Treat as separate names if evidence separates them; otherwise ask again after audit. |
| Q05 | What is **Mycelium** today: proposal only, design docs, or any code? And is it a solo or team project? | Must not describe design documents as working software. | Audit the repo; show as design work only. |
| Q06 | Do you have a **personal photo** you want turned into a classical sculptural portrait? If yes, where is the file, and do you approve editing a copy of it? | A personal portrait must come from your real photo. I will not invent a face. | Keep the current statue-based hero. Leave a documented portrait slot. |
| Q07 | Which accounts do you want listed, and which are active? Current list: GitHub, LinkedIn, LeetCode, X, Hugging Face, Kaggle, Stack Overflow, Hashnode, Dev.to, GitBook. | ChatGPT feedback says reduce 10 links to the useful ones. | Keep GitHub, LinkedIn, LeetCode, email; drop the rest until you confirm they are active. |
| Q08 | Which positioning do you prefer: current README focus line (`AI & INTELLIGENT SYSTEMS · SOFTWARE ENGINEERING · PRODUCT THINKING`), the GitHub bio (`AI • Product Engineering • Design`), or one aligned line? | Two different taglines reduce clarity. | Use one aligned line: AI & Intelligent Systems · Software Engineering · Product Thinking, and update the bio later with approval. |
| Q09 | Remove **Antigravity** from the tech matrix and docs? | It was the old tooling environment. The current environment is Freebuff. | Remove it. |
| Q10 | Keep or drop the closing line **"Human × Nature × Beyond"** and the "Archaeology of Intelligence" brand? | ChatGPT feedback says reconsider. It is also the strongest visual signature. | Keep "The Archaeology of Intelligence" title and "The work is the argument." Closing inscription image stays unless you cut it. |
| Q11 | Is your **Gmail address** in README section 08 still the address you want public? | It is already in README and local git config. Any change needs your decision. | Keep it public. |
| Q12 | Are you applying for roles now? If yes, what kind? | Changes emphasis between hiring and collaboration. | No availability line. |

---

## 11. What this spec fixes for Mission 02

1. README must use only VERIFIED or confirmed facts.
2. Three identity conflicts block project cards: **Q03 (Cambium)**, **Q04 (Horologium/Meridian)**, **Q05 (Mycelium)**.
3. Telemetry must drop all hardcoded values ("98 passing suites", "21 Suites Passing", "PASSING (100%)", "OpenAlex 250M+").
4. "21 test suites" and "98 passing suites" contradict each other. Neither is verified.
5. No personal portrait is possible without a real photo (Q06).
6. The tech matrix cannot be finalized until Mission 02 checks each tool against code.

---

## 12. Next step

Mission 02: engineering evidence audit of the public repositories (read-only, temp clones, safe test runs). After that, return to this spec and resolve Q02–Q05 and technology labels with evidence.

---

## 13. User answers resolved (2026-12-15)

Questions from Section 10 are now answered. These answers override the earlier defaults.

| # | Decision | Effect on the README |
|---|---|---|
| Q01 | Keep the profile repo **private** until the build and upgrade are finished. | No visibility change. Build and QA locally. Publication is a separate approval later. |
| Q02 | **Student**, open to opportunities, work, and open source. | One short status line is allowed. Institution name and program still need exact wording before writing (Kalvium is implied by the capstone repo). |
| Q03 | **Both Cambium repos stay** (confirmed yes). `kalviumcommunity/S92_Imthiyas_Capstone_Cambium` is the original capstone built from scratch for the institution. `shaikimthiyas/cambium-research` is a clone and parallel build made after the capstone. | Show both links under **one Cambium Research card** with clear labels: institution capstone repo and personal parallel repo. Do not merge the histories as two projects. |
| Q04 | **Horologium** is your own project and is actively updated. **Meridian Sync** is a future full-stack group project with a friend. No repo now; user will tell later after starting it. | Keep them separate. Horologium gets the current project record. **No Meridian Sync card or link** in the README until the user says so. |
| Q05 | **Mycelium** is a full-stack community project. Solo or group is not decided. Current repo has design docs only. User says: no repo or card until later. | **Do not show Mycelium in the README** until the user says it is ready or planned. |
| Q06 | No personal photo yet. You will provide one later. | Keep the current statue-based hero. Leave a documented portrait slot. No invented face. |
| Q07 | Keep the current platform links for now. You will send exact links for Dev.to, Hashnode, and others later. | Keep the existing links that are already in README. Update or add the rest when you send them. |
| Q08 | Positioning line will be planned later. | Keep the current focus line for now. Do not rewrite the bio yet. |
| Q09 | Keep **Antigravity** in the matrix. | Keep Antigravity as a listed tool. Note in docs that it is user-confirmed, not proven by repo code. |
| Q10 | Keep **The Archaeology of Intelligence** and **Human × Nature × Beyond** unless something stronger replaces them. | Keep the title, the closing inscription, and the brand language. |
| Q11 | Keep the **Gmail** address public. | Keep the email link in the correspondence section. |
| Q12 | No availability line for now. | Do not add an availability line. Mentioning "open to opportunities" in Q02 is enough until you ask for more. |

### Still open after these answers

| Item | Status |
|---|---|
| Institution and program wording for the student status line | Needs exact text from user (Kalvium implied). |
| Personal portrait photo | Waiting for user. |
| Remaining platform links (Dev.to, Hashnode, etc.) | Waiting for user to send exact links. |
| Positioning line and GitHub bio alignment | Plan later (Q08). |
| Tech matrix: Python, Java, LangChain, FastAPI, MySQL, scikit-learn, PyTorch, Hugging Face | Audit found no code use in the two main repos. User has not decided. Proposed: keep only if you confirm as learning/other work. |
| Meridian Sync repo and timeline | Not started. No card or link until user says. |
| Mycelium repo/card | No card or link until user says. |
