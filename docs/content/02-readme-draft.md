<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&amp;color=14130F&amp;height=100&amp;section=header&amp;reversal=false&amp;fontSize=70&amp;fontColor=EDE6D8&amp;fontAlign=50&amp;fontAlignY=50&amp;stroke=-&amp;descSize=20&amp;descAlign=50&amp;descAlignY=50" alt="" width="100%">

<a href="https://github.com/shaikimthiyas">
  <img src="assets/angel-pointing-tight.png" alt="Classical Winged Sculpture · Guardian of Inquiry" width="560">
</a>

</div>

<hr>

<table border="0" width="100%">
  <tr>
    <td width="62%" valign="middle">
      <p><sub>THE ARCHAEOLOGY OF INTELLIGENCE</sub></p>
      <h1>SHAIK MOHAMED IMTHIYAS T</h1>
      <h3><code>f(patterns, people, systems) → solutions</code></h3>
      <p><code>AI &amp; INTELLIGENT SYSTEMS · SOFTWARE ENGINEERING · PRODUCT THINKING</code></p>
      <p><img src="https://readme-typing-svg.demolab.com?font=IBM+Plex+Mono&amp;size=15&amp;duration=3500&amp;pause=900&amp;color=C6A15B&amp;center=false&amp;vCenter=true&amp;width=650&amp;lines=AI+%26+Intelligent+Systems;Software+Engineering;Backend+%26+Distributed+Systems;Product+Thinking+%26+Design" alt="AI &amp; Intelligent Systems, Software Engineering, Backend &amp; Distributed Systems, Product Thinking &amp; Design"></p>
      <p><strong>"I study connections. Then I build what they make possible."</strong></p>
      <p>Student · open to opportunities, work, and open source</p>
      <p><sub>EXPLORE</sub><br>
      <a href="#00--authors-plate">00 // Author's Plate</a> · <a href="#01--system-register">01 // Systems</a> · <a href="#02--engineering-domains">02 // Domains</a> · <a href="#03--technology">03 // Technology</a> · <a href="#04--engineering-telemetry">04 // Telemetry</a> · <a href="#05--engineering-method">05 // Method</a> · <a href="#06--current-investigations">06 // Investigations</a> · <a href="#07--developer-presence--correspondence">07 // Presence</a> · <a href="#08--soundtrack">08 // Soundtrack</a></p>
    </td>
    <td width="38%" align="center" valign="middle">
      <a href="#01--system-register" title="Open the System Register">
        <img src="assets/portrait-bust.png" alt="Stone bust portrait of Shaik Mohamed Imthiyas T" width="255">
      </a>
      <br>
      <sub>FIG. 00 · THE OBSERVER</sub>
    </td>
  </tr>
</table>

---

## 00 // AUTHOR'S PLATE

I build software where grounded AI, backend systems, and time data meet. Current work ships **Cambium Research** (research discovery and grant intelligence) and **Horologium** (time coordination). I care about evidence over claims, testable code, and honest limits.

---

## 01 // SYSTEM REGISTER

<table class="card" width="100%" style="border:1px solid #30363d;border-radius:8px;background:#161b22;padding:4px;">
<tr>
<td width="77%" valign="top">
<h3>01.1 CAMBIUM RESEARCH</h3>
<p><em>Research opportunity discovery &amp; grant intelligence for modern scholarship.</em></p>
<blockquote><p>"Source before answer."</p></blockquote>
<p><strong>Build.</strong> Next.js 16/React 19 client, NestJS 12 server. PostgreSQL 16 + pgvector. Redis + BullMQ ingestion (OpenAlex, arXiv, Crossref, DOAJ, Grants.gov). TypeORM, Zod, Socket.IO. Eight SQL migrations. Citation verifier service.</p>
<p><strong>Evidence.</strong> 92 spec/test files. CI: backend tests, PG+pgvector migration gate, frontend build, Jest, dependency/secret audit, Playwright E2E, Docker build. Last run (2026-12-15): backend/DB/frontend/Jest passed; audit+Playwright failed; Docker skipped. Web HTTP 200; API health timed out.</p>
<p><strong>Limits.</strong> Email, SAML login, Redis cache, PDF OCR need real provider credentials in production.</p>
<p><kbd>Next.js 16</kbd> <kbd>React 19</kbd> <kbd>NestJS 12</kbd> <kbd>PostgreSQL 16</kbd> <kbd>pgvector</kbd> <kbd>Redis + BullMQ</kbd></p>
<p><strong>Live:</strong> <a href="https://cambium-research.vercel.app">Web app</a> · <a href="https://cambium-api-ufj3.onrender.com/health">API health</a><br>
<strong>Repository:</strong> <a href="https://github.com/kalviumcommunity/S92_Imthiyas_Capstone_Cambium">Institution capstone</a> (built from scratch) · <a href="https://github.com/shaikimthiyas/cambium-research">Personal parallel repo</a> (cloned after the capstone)</p>
</td>
<td width="23%" align="center" valign="middle">
<img src="assets/beard-fragment-tight.png" alt="Classical Bearded Philosopher Bust Fragment" width="125"><br>
<sub>OBJECT 001<br>THE SCHOLAR</sub>
</td>
</tr>
</table>

<table class="card" width="100%" style="border:1px solid #30363d;border-radius:8px;background:#161b22;padding:4px;">
<tr>
<td width="23%" align="center" valign="middle">
<img src="assets/temple-ruins-tight.png" alt="Roman Corinthian Temple Ruins · Temporal Invariance" width="120"><br>
<sub>OBJECT 002<br>THE TEMPLE</sub>
</td>
<td width="77%" valign="top">
<h3>01.2 HOROLOGIUM</h3>
<p><em>Time zone conversion, global scheduling &amp; meeting coordination.</em></p>
<blockquote><p>"Keep time correct at the edges."</p></blockquote>
<p><strong>Build.</strong> Express API gateway, Vite multi-page client, small JS SDK with TS declaration types, Go Stratum-1 NTP service. Redis (ioredis), PostgreSQL (pg), WebSocket (ws), Zod. Multi-stage Node 22 Alpine Docker, non-root.</p>
<p><strong>Design.</strong> Marzullo interval agreement for clock consensus. Timezone/DST edge cases in pure, testable time math.</p>
<p><strong>Evidence.</strong> 127 tests in 19 suites passed locally (2026-12-15, Node v24.18.1). CI: Node 20.x/22.x, tests, Vite build, gateway + Go NTP Docker builds, Compose config check. Latest CI passed (2026-11-10).</p>
<p><strong>State.</strong> Active solo project. The repo language field says HTML because of the multi-page client; application code is JavaScript. No deployed URL verified.</p>
<p><kbd>Express</kbd> <kbd>Vite</kbd> <kbd>TypeScript types</kbd> <kbd>Go</kbd> <kbd>Redis</kbd> <kbd>PostgreSQL</kbd> <kbd>Docker</kbd></p>
<p><strong>Repository:</strong> <a href="https://github.com/shaikimthiyas/horologium">shaikimthiyas/horologium</a></p>
</td>
</tr>
</table>

---

## 02 // ENGINEERING DOMAINS

<table border="0" width="100%" style="border:1px solid #30363d;border-radius:8px;background:#161b22;padding:4px;">
<tr>
<td width="18%" align="center" valign="middle">
<img src="assets/face-fragment-tight.png" alt="Classical sculpted face fragment" width="100"><br>
<sub>OBJECT 003<br>SCRUTINY</sub>
</td>
<td width="82%" valign="top">
<div style="overflow-x:auto;">
<table border="0" width="100%" style="min-width:900px;border-collapse:separate;border-spacing:6px;">
<tr>
<td width="25%" valign="top" style="border:1px solid #30363d;border-radius:6px;padding:10px;background:#161b22;">
<h4>01 / INTELLIGENCE &amp; RETRIEVAL</h4>
<p>Verifiable AI: retrieval, structured prompts, deterministic eval.</p>
<p><sub>Cambium: AI module, citation verifier, eval harness, pgvector.</sub></p>
<p><kbd>RAG</kbd> <kbd>Citation verifier</kbd> <kbd>pgvector</kbd></p>
</td>
<td width="25%" valign="top" style="border:1px solid #30363d;border-radius:6px;padding:10px;background:#161b22;">
<h4>02 / BACKEND &amp; PLATFORM</h4>
<p>Modular services, typed APIs, async queues, relational models.</p>
<p><sub>Cambium: NestJS 12, TypeORM, Redis, BullMQ. Horologium: Express, PostgreSQL, Redis, Zod.</sub></p>
<p><kbd>NestJS 12</kbd> <kbd>TypeORM</kbd> <kbd>Redis</kbd> <kbd>BullMQ</kbd></p>
</td>
<td width="25%" valign="top" style="border:1px solid #30363d;border-radius:6px;padding:10px;background:#161b22;">
<h4>03 / DISTRIBUTED SYSTEMS &amp; TIME</h4>
<p>Time correct at the edges: ambiguous local times, DST, clock agreement.</p>
<p><sub>Horologium: Marzullo consensus, pure TZ/DST math, Go Stratum-1 NTP.</sub></p>
<p><kbd>Marzullo</kbd> <kbd>TZ/DST math</kbd> <kbd>Go NTP</kbd></p>
</td>
<td width="25%" valign="top" style="border:1px solid #30363d;border-radius:6px;padding:10px;background:#161b22;">
<h4>04 / PRODUCT &amp; INTERFACE</h4>
<p>Clear research and scheduling interfaces with typed clients and fast builds.</p>
<p><sub>Cambium: Next.js 16, React 19, Tailwind CSS 3. Horologium: Vite multi-page client, typed JS SDK.</sub></p>
<p><kbd>Next.js 16</kbd> <kbd>React 19</kbd> <kbd>Vite</kbd></p>
</td>
</tr>
</table>
</div>
<p><sub>04 domains · scroll sideways to read all · <a href="https://shaikimthiyas.github.io/shaikimthiyas/#territory">OPEN IN THE EXHIBIT &#8599;</a></sub></p>
</td>
</tr>
</table>

---

## 03 // TECHNOLOGY

*Verified tools from the audited source. Antigravity is confirmed by me; it is not in the source.*

<p align="center"><sub><a href="https://shaikimthiyas.github.io/shaikimthiyas/#matrix">OPEN THE INTERACTIVE EXHIBIT &#8599;</a></sub></p>

<table border="0" width="100%" style="border-collapse: collapse; margin: 0 auto; max-width: 1200px;">
  <tr>
    <td width="33%" valign="top" align="center" style="padding: 14px; border: 1px solid #30363d; background: #161b22;">
      <p style="margin: 0 0 8px 0; font-family: 'Cinzel', Georgia, serif; font-size: 16px; color: #A27C50;">&#9812;</p>
      <p style="margin: 0 0 2px 0; font-family: 'Cinzel', Georgia, serif; font-size: 13px; color: #EDE6D8; letter-spacing: 1px;">KING / FOUNDATIONS</p>
      <hr style="border: none; border-top: 1px solid #A27C50; margin: 8px 20px;">
      <p style="margin: 4px 0;">
        <a href="https://www.typescriptlang.org" target="_blank"><img src="assets/matrix/typescript.svg" alt="TypeScript" width="34" height="34"></a>
        <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript" target="_blank"><img src="assets/matrix/javascript.svg" alt="JavaScript" width="34" height="34"></a>
        <a href="https://en.wikipedia.org/wiki/SQL" target="_blank"><img src="assets/matrix/sql.svg" alt="SQL" width="34" height="34"></a>
        <a href="https://go.dev" target="_blank"><img src="assets/matrix/go.svg" alt="Go" width="34" height="34"></a>
      </p>
      <p style="margin: 2px 0 0 0; font-family: 'IBM Plex Mono', monospace; font-size: 10px; color: #77766D;">
        <a href="https://www.typescriptlang.org" style="color: #77766D; text-decoration: none;">TypeScript</a> &middot;
        <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript" style="color: #77766D; text-decoration: none;">JavaScript</a> &middot;
        <a href="https://en.wikipedia.org/wiki/SQL" style="color: #77766D; text-decoration: none;">SQL</a> &middot;
        <a href="https://go.dev" style="color: #77766D; text-decoration: none;">Go</a>
      </p>
    </td>
    <td width="33%" valign="top" align="center" style="padding: 14px; border: 1px solid #30363d; background: #161b22;">
      <p style="margin: 0 0 8px 0; font-family: 'Cinzel', Georgia, serif; font-size: 16px; color: #A27C50;">&#9813;</p>
      <p style="margin: 0 0 2px 0; font-family: 'Cinzel', Georgia, serif; font-size: 13px; color: #EDE6D8; letter-spacing: 1px;">QUEEN / INTELLIGENCE</p>
      <hr style="border: none; border-top: 1px solid #A27C50; margin: 8px 20px;">
      <p style="margin: 4px 0;">
        <a href="https://openai.com" target="_blank"><img src="assets/matrix/llm-rag.svg" alt="LLM / RAG" width="34" height="34"></a>
        <a href="https://github.com/pgvector/pgvector" target="_blank"><img src="assets/matrix/pgvector.svg" alt="pgvector" width="34" height="34"></a>
      </p>
      <p style="margin: 2px 0 0 0; font-family: 'IBM Plex Mono', monospace; font-size: 10px; color: #77766D;">
        <a href="https://openai.com" style="color: #77766D; text-decoration: none;">LLM / RAG</a> &middot;
        <a href="https://github.com/pgvector/pgvector" style="color: #77766D; text-decoration: none;">pgvector</a>
      </p>
    </td>
    <td width="33%" valign="top" align="center" style="padding: 14px; border: 1px solid #30363d; background: #161b22;">
      <p style="margin: 0 0 8px 0; font-family: 'Cinzel', Georgia, serif; font-size: 16px; color: #A27C50;">&#9814;</p>
      <p style="margin: 0 0 2px 0; font-family: 'Cinzel', Georgia, serif; font-size: 13px; color: #EDE6D8; letter-spacing: 1px;">ROOK / BACKEND</p>
      <hr style="border: none; border-top: 1px solid #A27C50; margin: 8px 20px;">
      <p style="margin: 4px 0;">
        <a href="https://nodejs.org" target="_blank"><img src="assets/matrix/nodejs.svg" alt="Node.js" width="34" height="34"></a>
        <a href="https://nestjs.com" target="_blank"><img src="assets/matrix/nestjs.svg" alt="NestJS" width="34" height="34"></a>
        <a href="https://expressjs.com" target="_blank"><img src="assets/matrix/express.svg" alt="Express" width="34" height="34"></a>
        <a href="https://typeorm.io" target="_blank"><img src="assets/matrix/typeorm.svg" alt="TypeORM" width="34" height="34"></a>
        <a href="https://zod.dev" target="_blank"><img src="assets/matrix/zod.svg" alt="Zod" width="34" height="34"></a>
        <a href="https://socket.io" target="_blank"><img src="assets/matrix/socketio.svg" alt="Socket.IO" width="34" height="34"></a>
      </p>
      <p style="margin: 2px 0 0 0; font-family: 'IBM Plex Mono', monospace; font-size: 10px; color: #77766D;">
        <a href="https://nodejs.org" style="color: #77766D; text-decoration: none;">Node.js</a> &middot;
        <a href="https://nestjs.com" style="color: #77766D; text-decoration: none;">NestJS</a> &middot;
        <a href="https://expressjs.com" style="color: #77766D; text-decoration: none;">Express</a> &middot;
        <a href="https://typeorm.io" style="color: #77766D; text-decoration: none;">TypeORM</a> &middot;
        <a href="https://zod.dev" style="color: #77766D; text-decoration: none;">Zod</a> &middot;
        <a href="https://socket.io" style="color: #77766D; text-decoration: none;">Socket.IO</a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top" align="center" style="padding: 14px; border: 1px solid #30363d; background: #161b22;">
      <p style="margin: 0 0 8px 0; font-family: 'Cinzel', Georgia, serif; font-size: 16px; color: #A27C50;">&#9815;</p>
      <p style="margin: 0 0 2px 0; font-family: 'Cinzel', Georgia, serif; font-size: 13px; color: #EDE6D8; letter-spacing: 1px;">BISHOP / DATA</p>
      <hr style="border: none; border-top: 1px solid #A27C50; margin: 8px 20px;">
      <p style="margin: 4px 0;">
        <a href="https://www.postgresql.org" target="_blank"><img src="assets/matrix/postgresql.svg" alt="PostgreSQL" width="34" height="34"></a>
        <a href="https://redis.io" target="_blank"><img src="assets/matrix/redis.svg" alt="Redis" width="34" height="34"></a>
        <a href="https://github.com/taskforcesh/bullmq" target="_blank"><img src="assets/matrix/bullmq.svg" alt="BullMQ" width="34" height="34"></a>
      </p>
      <p style="margin: 2px 0 0 0; font-family: 'IBM Plex Mono', monospace; font-size: 10px; color: #77766D;">
        <a href="https://www.postgresql.org" style="color: #77766D; text-decoration: none;">PostgreSQL</a> &middot;
        <a href="https://redis.io" style="color: #77766D; text-decoration: none;">Redis</a> &middot;
        <a href="https://github.com/taskforcesh/bullmq" style="color: #77766D; text-decoration: none;">BullMQ</a>
      </p>
    </td>
    <td width="33%" valign="top" align="center" style="padding: 14px; border: 1px solid #30363d; background: #161b22;">
      <p style="margin: 0 0 8px 0; font-family: 'Cinzel', Georgia, serif; font-size: 16px; color: #A27C50;">&#9816;</p>
      <p style="margin: 0 0 2px 0; font-family: 'Cinzel', Georgia, serif; font-size: 13px; color: #EDE6D8; letter-spacing: 1px;">KNIGHT / INTERFACES</p>
      <hr style="border: none; border-top: 1px solid #A27C50; margin: 8px 20px;">
      <p style="margin: 4px 0;">
        <a href="https://nextjs.org" target="_blank"><img src="assets/matrix/nextjs.svg" alt="Next.js" width="34" height="34"></a>
        <a href="https://react.dev" target="_blank"><img src="assets/matrix/react.svg" alt="React" width="34" height="34"></a>
        <a href="https://tailwindcss.com" target="_blank"><img src="assets/matrix/tailwind.svg" alt="Tailwind CSS" width="34" height="34"></a>
        <a href="https://developer.mozilla.org/en-US/docs/Web/HTML" target="_blank"><img src="assets/matrix/html5.svg" alt="HTML5" width="34" height="34"></a>
        <a href="https://developer.mozilla.org/en-US/docs/Web/CSS" target="_blank"><img src="assets/matrix/css3.svg" alt="CSS3" width="34" height="34"></a>
        <a href="https://vitejs.dev" target="_blank"><img src="assets/matrix/vite.svg" alt="Vite" width="34" height="34"></a>
      </p>
      <p style="margin: 2px 0 0 0; font-family: 'IBM Plex Mono', monospace; font-size: 10px; color: #77766D;">
        <a href="https://nextjs.org" style="color: #77766D; text-decoration: none;">Next.js</a> &middot;
        <a href="https://react.dev" style="color: #77766D; text-decoration: none;">React</a> &middot;
        <a href="https://tailwindcss.com" style="color: #77766D; text-decoration: none;">Tailwind CSS</a> &middot;
        <a href="https://developer.mozilla.org/en-US/docs/Web/HTML" style="color: #77766D; text-decoration: none;">HTML5</a> &middot;
        <a href="https://developer.mozilla.org/en-US/docs/Web/CSS" style="color: #77766D; text-decoration: none;">CSS3</a> &middot;
        <a href="https://vitejs.dev" style="color: #77766D; text-decoration: none;">Vite</a>
      </p>
    </td>
    <td width="33%" valign="top" align="center" style="padding: 14px; border: 1px solid #30363d; background: #161b22;">
      <p style="margin: 0 0 8px 0; font-family: 'Cinzel', Georgia, serif; font-size: 16px; color: #A27C50;">&#9823;</p>
      <p style="margin: 0 0 2px 0; font-family: 'Cinzel', Georgia, serif; font-size: 13px; color: #EDE6D8; letter-spacing: 1px;">PAWN / INSTRUMENTS</p>
      <hr style="border: none; border-top: 1px solid #A27C50; margin: 8px 20px;">
      <p style="margin: 4px 0;">
        <a href="https://www.docker.com" target="_blank"><img src="assets/matrix/docker.svg" alt="Docker" width="34" height="34"></a>
        <a href="https://git-scm.com" target="_blank"><img src="assets/matrix/git.svg" alt="Git" width="34" height="34"></a>
        <a href="https://github.com" target="_blank"><img src="assets/matrix/github.svg" alt="GitHub" width="34" height="34"></a>
        <a href="https://github.com/features/actions" target="_blank"><img src="assets/matrix/githubactions.svg" alt="GitHub Actions" width="34" height="34"></a>
        <a href="https://github.com/shaikimthiyas" target="_blank"><img src="assets/matrix/antigravity.svg" alt="Antigravity" width="34" height="34"></a>
      </p>
      <p style="margin: 2px 0 0 0; font-family: 'IBM Plex Mono', monospace; font-size: 10px; color: #77766D;">
        <a href="https://www.docker.com" style="color: #77766D; text-decoration: none;">Docker</a> &middot;
        <a href="https://git-scm.com" style="color: #77766D; text-decoration: none;">Git</a> &middot;
        <a href="https://github.com" style="color: #77766D; text-decoration: none;">GitHub</a> &middot;
        <a href="https://github.com/features/actions" style="color: #77766D; text-decoration: none;">GitHub Actions</a> &middot;
        <a href="https://github.com/shaikimthiyas" style="color: #77766D; text-decoration: none;">Antigravity</a>
      </p>
    </td>
  </tr>
</table>

<p align="center"><sub>26 technologies &middot; 6 disciplines &middot; each logo is independently clickable</sub></p>

---

### 03.1 TECHNOLOGY INDICES

| Index | Discipline | Verified instruments and tooling | Evidence status |
|---|---|---|---|
| 01 | **Languages** | TypeScript, JavaScript, SQL, Go | ● Verified in source |
| 02 | **AI & Retrieval** | LLM/RAG modules, citation verifier, evaluation harness, pgvector | ● Verified in source |
| 03 | **Backend & Data** | Node.js, NestJS 12, Express, TypeORM, PostgreSQL, Redis, BullMQ, Zod, Socket.IO | ● Verified in source |
| 04 | **Frontend** | Next.js 16, React 19, Tailwind CSS 3, HTML5, CSS3, Vite | ● Verified in source |
| 05 | **DevOps & Tooling** | Docker, Git, GitHub, GitHub Actions, Antigravity | ● Verified in source · ◐ Antigravity is user-confirmed |

*Legend: ● verified in the audited source · ◐ confirmed by me, not found in the audited source. Real brand marks keep their original colours. Neutral marks where no official logo exists: SQL, LLM/RAG, pgvector, BullMQ, Antigravity. Light ink for contrast: Express, Socket.IO, Next.js, GitHub.*

---

## 04 // ENGINEERING TELEMETRY

*Live commits, CI runs, health checks, and public GitHub activity.*

<div align="center">
  <img src="assets/engineering-telemetry.svg" alt="Silver-grey engineering telemetry: tracked projects, commits in the last 30 days, latest CI runs, live health checks, and last sync" width="100%">
</div>

*Generated by GitHub Actions from GitHub API data and live HTTP checks. Raw data: [engineering-data.json](assets/data/engineering-data.json) · [Live telemetry page &#8599;](https://shaikimthiyas.github.io/shaikimthiyas/#telemetry)*

### 04.1 GITHUB ACTIVITY

<table border="0" width="100%" style="border:1px solid #30363d;border-radius:8px;background:#161b22;padding:4px;">
  <tr>
    <td width="44%" align="center" valign="middle">
      <img src="https://raw.githubusercontent.com/shaikimthiyas/shaikimthiyas/languages-output/languages.svg" alt="Most used languages in public repositories" width="100%">
    </td>
    <td width="56%" align="center" valign="middle">
      <img src="https://raw.githubusercontent.com/shaikimthiyas/shaikimthiyas/stats-output/stats.svg" alt="GitHub stats: total commits, pull requests, and repositories contributed to" width="100%">
    </td>
  </tr>
</table>

<div align="center">
  <img src="https://raw.githubusercontent.com/shaikimthiyas/shaikimthiyas/streak-output/streak.svg" alt="Contribution streak: current streak, longest streak, and total contributions" width="100%">

  <img src="https://raw.githubusercontent.com/shaikimthiyas/shaikimthiyas/trophy-output/trophy.svg" alt="GitHub profile trophy cards" width="100%">

  <img src="https://raw.githubusercontent.com/shaikimthiyas/shaikimthiyas/activity-graph-output/activity-graph.svg" alt="Contribution activity graph over the last year" width="100%">
</div>

### 04.2 CONTRIBUTION ARCADE

<div align="center">
  <img src="https://raw.githubusercontent.com/shaikimthiyas/shaikimthiyas/pacman-output/bomberman-contribution-graph.svg" alt="Bomberman arcade animation from the GitHub contribution graph" width="100%">

  <br>

  <img src="https://visitor-badge.laobi.icu/badge?page_id=shaikimthiyas.shaikimthiyas&amp;left_color=141518&amp;right_color=AEB8C1" alt="Profile views">
</div>

*Cards, trophies, the activity graph, and the arcade are rebuilt twice a day. The telemetry plate is rendered from `assets/data/engineering-data.json`.*

---

## 05 // ENGINEERING METHOD

The Convergence Engine is a working checklist, not a scientific law. Five movements turn a question into code and evidence.

<table border="0" width="100%">
  <tr>
    <td width="15%" align="center" valign="middle"><img src="assets/hand-left.png" alt="Human Architectural Intent" width="115"></td>
    <td width="70%" align="center" valign="middle"><img src="assets/convergence-engine.svg" alt="The Convergence Engine" width="100%"></td>
    <td width="15%" align="center" valign="middle"><img src="assets/hand-right.png" alt="Systemic Computational Execution" width="110"></td>
  </tr>
</table>

<table border="0" width="100%" style="border:1px solid #30363d;border-radius:8px;background:#161b22;padding:4px;">
<tr style="border-bottom:1px solid #30363d;">
<th align="left" style="padding:6px;font-family:monospace;font-size:11px;">#</th>
<th align="left" style="padding:6px;font-family:monospace;font-size:11px;">Movement</th>
<th align="left" style="padding:6px;font-family:monospace;font-size:11px;">Paired signal</th>
<th align="left" style="padding:6px;font-family:monospace;font-size:11px;">What it does</th>
</tr>
<tr><td style="padding:6px;">01</td><td style="padding:6px;"><strong>Perspective</strong></td><td style="padding:6px;">Signal / Noise</td><td style="padding:6px;">Frame the problem; separate signal from noise</td></tr>
<tr><td style="padding:6px;">02</td><td style="padding:6px;"><strong>Inference</strong></td><td style="padding:6px;">Interference</td><td style="padding:6px;">State a guess; test it against other views</td></tr>
<tr><td style="padding:6px;">03</td><td style="padding:6px;"><strong>Conversation</strong></td><td style="padding:6px;">Diffusion</td><td style="padding:6px;">Share and challenge across people and systems</td></tr>
<tr><td style="padding:6px;">04</td><td style="padding:6px;"><strong>Migration</strong></td><td style="padding:6px;">Inertia</td><td style="padding:6px;">Move the system; overcome resistance to change</td></tr>
<tr><td style="padding:6px;">05</td><td style="padding:6px;"><strong>Calibration</strong></td><td style="padding:6px;">—</td><td style="padding:6px;">Correct the work when evidence disagrees</td></tr>
</table>

They frame the problem, state a guess, test it against other views, move the system, and correct the work when evidence disagrees.

---

## 06 // CURRENT INVESTIGATIONS

<table class="card" width="100%" style="border:1px solid #30363d;border-radius:8px;background:#161b22;padding:4px;">
<tr>
<td width="80%" valign="top">
<ul>
<li><strong>Grounded retrieval:</strong> keep generated answers tied to real citations. Cambium's citation verifier and evaluation harness.</li>
<li><strong>Time correctness:</strong> how ambiguous local times and daylight-saving edges behave in tests. Horologium's time math and Marzullo tests.</li>
<li><strong>Repeatable data changes:</strong> make database migrations safe to run twice. Cambium's PostgreSQL + pgvector migration gate in CI.</li>
</ul>
</td>
<td width="20%" align="center" valign="middle">
<img src="assets/crowned-bust-tight.png" alt="Classical Crowned Scholar Bust · Collective Memory" width="112"><br>
<sub>OBJECT 005<br>MEMORY</sub>
</td>
</tr>
</table>

---

## 07 // DEVELOPER PRESENCE & CORRESPONDENCE

<table class="card" width="100%" style="border:1px solid #30363d;border-radius:8px;background:#161b22;padding:4px;">
<tr>
<td width="74%" valign="middle">
<table border="0" width="100%" class="inner">
<tr>
<td align="center" width="20%"><a href="https://github.com/shaikimthiyas"><img src="assets/social/github.svg" width="32" height="32" alt="GitHub"></a><br><sub><strong>GitHub</strong></sub></td>
<td align="center" width="20%"><a href="https://www.linkedin.com/in/shaik-mohamed-imthiyas/"><img src="assets/social/linkedin.svg" width="32" height="32" alt="LinkedIn"></a><br><sub><strong>LinkedIn</strong></sub></td>
<td align="center" width="20%"><a href="https://leetcode.com/u/ShaikMohamedImthiyas/"><img src="assets/social/leetcode.svg" width="32" height="32" alt="LeetCode"></a><br><sub><strong>LeetCode</strong></sub></td>
<td align="center" width="20%"><a href="https://x.com/shaik_imthiyas_"><img src="assets/social/x.svg" width="32" height="32" alt="X"></a><br><sub><strong>X</strong></sub></td>
<td align="center" width="20%"><a href="https://huggingface.co/shaikImthiyas"><img src="assets/social/huggingface.svg" width="32" height="32" alt="Hugging Face"></a><br><sub><strong>Hugging Face</strong></sub></td>
</tr>
<tr>
<td align="center" width="20%"><a href="https://www.kaggle.com/shaikimthiyast"><img src="assets/social/kaggle.svg" width="32" height="32" alt="Kaggle"></a><br><sub><strong>Kaggle</strong></sub></td>
<td align="center" width="20%"><a href="https://stackoverflow.com/users/33291449/shaik-mohamed-imthiyas-t"><img src="assets/social/stackoverflow.svg" width="32" height="32" alt="Stack Overflow"></a><br><sub><strong>Stack Overflow</strong></sub></td>
<td align="center" width="20%"><a href="https://hashnode.com/@imthiyas"><img src="assets/social/hashnode.svg" width="32" height="32" alt="Hashnode"></a><br><sub><strong>Hashnode</strong></sub></td>
<td align="center" width="20%"><a href="https://dev.to/shaik_mohamedimthiyast_"><img src="assets/social/devto.svg" width="32" height="32" alt="Dev.to"></a><br><sub><strong>Dev.to</strong></sub></td>
<td align="center" width="20%"><a href="https://app.gitbook.com/o/JzRUyKZ0I7mHqISifCqZ/home"><img src="assets/social/gitbook.svg" width="32" height="32" alt="GitBook"></a><br><sub><strong>GitBook</strong></sub></td>
</tr>
</table>
<p>Open to opportunities, work, and open source. Reach me at <a href="mailto:shaik.imthiyas.t@gmail.com">shaik.imthiyas.t@gmail.com</a>.</p>
</td>
<td width="26%" align="center" valign="middle">
<img src="assets/angel-resting-tight.png" alt="Pensive Classical Angel on Pedestal" width="145"><br>
<sub>OBJECT 006<br>THE MESSENGER</sub>
</td>
</tr>
</table>

---

## 08 // SOUNDTRACK

*Music I work to. Live data from Spotify.*

<div align="center">
  <!-- Live now-playing badge. Replace YOUR_SPOTIFY_USER_ID with your Spotify user id. -->
  <a href="https://open.spotify.com/user/YOUR_SPOTIFY_USER_ID">
    <img src="https://spotify-github-profile.kittinanx.com/api/view?uid=YOUR_SPOTIFY_USER_ID&cover_image=true&theme=default&show_offline=false&background_color=14130f&intercept=true" alt="Spotify now playing" width="420">
  </a>
</div>

### 08.1 TOP TRACKS

*My most played tracks. Replace the cover images, titles, artists, and links with your own. Keep 5 to 10 rows.*

| # | Cover | Track | Artist | Link |
|---|-------|-------|--------|------|
| 01 | `cover` | Your Top Track 1 | Artist 1 | [Open on Spotify](https://open.spotify.com/track/TRACK_ID_1) |
| 02 | `cover` | Your Top Track 2 | Artist 2 | [Open on Spotify](https://open.spotify.com/track/TRACK_ID_2) |
| 03 | `cover` | Your Top Track 3 | Artist 3 | [Open on Spotify](https://open.spotify.com/track/TRACK_ID_3) |
| 04 | `cover` | Your Top Track 4 | Artist 4 | [Open on Spotify](https://open.spotify.com/track/TRACK_ID_4) |
| 05 | `cover` | Your Top Track 5 | Artist 5 | [Open on Spotify](https://open.spotify.com/track/TRACK_ID_5) |

### 08.2 EMBEDDED PLAYLIST

<!-- Optional: embed a public playlist. Replace PLAYLIST_ID. -->
<div align="center">
  <iframe src="https://open.spotify.com/embed/playlist/PLAYLIST_ID" width="100%" height="380" frameborder="0" allowtransparency="true" allow="encrypted-media"></iframe>
</div>

<div align="center">
  <a href="https://open.spotify.com/user/YOUR_SPOTIFY_USER_ID">
    <img src="https://img.shields.io/badge/Spotify-Open%20Profile-1DB954?style=for-the-badge&logo=spotify&logoColor=white" alt="Open Spotify profile">
  </a>
</div>

---

<div align="center">

<img src="assets/closing-inscription.png" alt="The work is the argument. Human × Nature × Beyond." width="100%">

<br><br>

<a href="https://github.com/shaikimthiyas">
  <img src="assets/falling-figure-tight.png" alt="Classical Airborne Figure · The Descent into Matter" width="280">
</a>

</div>
