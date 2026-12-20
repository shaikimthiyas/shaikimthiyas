<div align="center">

<a href="https://github.com/shaikimthiyas">
  <img src="assets/angel-pointing-tight.png" alt="" style="display:block;margin:0 auto;" width="560">
</a>

</div>

<p align="center"><img src="assets/weathered-balustrade-divider.png" alt="" width="100%"></p>

<table border="0" width="100%">
  <tr>
    <td width="62%" valign="middle">
      <h1>SHAIK MOHAMED IMTHIYAS T</h1>
      <h3><code>f(patterns, people, systems) → solutions</code></h3>
      <p><code>AI SYSTEMS · SOFTWARE ENGINEERING · PRODUCT THINKING</code></p>
      <p><strong>Curiosity finds the pattern. Engineering gives it form.</strong></p>
      <p>Engineering student exploring the connections between human behaviour, intelligent systems and the structures that make technology work.</p>
      <p><code>OPEN TO INTERNSHIPS · COLLABORATIONS · OPEN SOURCE</code></p>
    </td>
    <td width="38%" align="center" valign="middle">
      <div align="center">
        <a href="#02--selected-projects">
          <img src="assets/portrait-bust.png" alt="" align="center" width="240">
        </a>
      </div>
    </td>
  </tr>
</table>

<hr>

<div align="center">

<p><strong>EXPLORE</strong><br>
<a href="#01--about">01 // About</a> · <a href="#02--selected-projects">02 // Selected Projects</a> · <a href="#03--engineering-domains">03 // Engineering Domains</a> · <a href="#04--technology-matrix">04 // Technology Matrix</a> · <a href="#05--github-activity">05 // GitHub Activity</a> · <a href="#06--engineering-method">06 // Engineering Method</a> · <a href="#07--research--investigations">07 // Research &amp; Investigations</a> · <a href="#08--contact">08 // Contact</a></p>

</div>

---

## 01 // ABOUT

Most problems look unrelated until you find the structure connecting them.

I'm drawn to those connections — between people and systems, behaviour and information, abstract ideas and working software. I look for patterns, question assumptions, build mental models, and test what survives contact with reality.

That curiosity takes shape in the systems I build: **Cambium Research**, exploring how scholarly information becomes actionable discovery, and **Horologium**, exploring how temporal complexity becomes reliable coordination.

I don't just want to make systems work. I want to understand *why* they work, where they break, and what makes them worth building.

---

## 02 // SELECTED PROJECTS

<table class="card" width="100%" style="border:1px solid #30363d;border-radius:8px;background:#161b22;padding:4px;">
<tr>
<td width="720" valign="top">
<h3>01.1 CAMBIUM RESEARCH</h3>
<p><em>Research opportunity discovery &amp; grant intelligence for modern scholarship.</em></p>
<p><code>ACTIVE DEVELOPMENT · DEPLOYED</code></p>
<blockquote><p>"Source before answer."</p></blockquote>
<p><strong>Build.</strong> Next.js 16/React 19, NestJS 12, PostgreSQL 16 + pgvector, Redis + BullMQ, TypeORM, Zod, Socket.IO. Twelve SQL migrations.</p>
<p><strong>Evidence.</strong> 103 test and spec files. Latest CI run (19 Dec 2026): backend, root unit tests, database migration gate and frontend build passed. Dependency/secret audit and Playwright E2E failed. Docker build was skipped.</p>
<p><strong>Limits.</strong> Email, SAML, Redis cache and PDF OCR need provider credentials. The web app is reachable; the API health check timed out during the 19 Dec 2026 audit.</p>
<p><kbd>Next.js 16</kbd> <kbd>React 19</kbd> <kbd>NestJS 12</kbd> <kbd>PostgreSQL 16</kbd> <kbd>pgvector</kbd> <kbd>Redis + BullMQ</kbd></p>
<p><strong>Live:</strong> <a href="https://cambium-research.vercel.app">Web app</a> · <a href="https://cambium-api-ufj3.onrender.com/health">API health</a><br>
<strong>Repository:</strong> <a href="https://github.com/kalviumcommunity/S92_Imthiyas_Capstone_Cambium">Institution capstone</a> (original repository, built from scratch) · <a href="https://github.com/shaikimthiyas/cambium-research">Personal parallel repository</a> (created later from the capstone; currently mirrored)</p>
</td>
<td width="200" align="center" valign="middle">
<img src="assets/beard-fragment-tight.png" alt="" style="display:block;margin:0 auto;" width="150">
</td>
</tr>
</table>

<table class="card" width="100%" style="border:1px solid #30363d;border-radius:8px;background:#161b22;padding:4px;">
<tr>
<td width="200" align="center" valign="middle">
<img src="assets/temple-ruins-tight.png" alt="" style="display:block;margin:0 auto;" width="144">
</td>
<td width="720" valign="top">
<h3>01.2 HOROLOGIUM</h3>
<p><em>Time zone conversion, global scheduling &amp; meeting coordination.</em></p>
<p><code>ACTIVE DEVELOPMENT · NOT DEPLOYED</code></p>
<blockquote><p>"Keep time correct at the edges."</p></blockquote>
<p><strong>Build.</strong> Node.js/Express gateway, Vite client, Go NTP service, Redis, PostgreSQL, WebSocket, Zod, Docker.</p>
<p><strong>NTP service.</strong> The Go service in <code>server/ntp-stratum1</code> queries Stratum-1 time sources and serves time, consensus diagnostics and WebSocket pulse endpoints.</p>
<p><strong>Implementation.</strong> Marzullo intersection consensus in the gateway; DST-safe time math.</p>
<p><strong>Evidence.</strong> Local run (19 Dec 2026): 127 tests in 19 suites, all passed. Latest CI run (10 Nov 2026): passed.</p>
<p><kbd>Node.js</kbd> <kbd>Express</kbd> <kbd>Vite</kbd> <kbd>JavaScript</kbd> <kbd>Go</kbd> <kbd>Redis</kbd> <kbd>PostgreSQL</kbd> <kbd>Docker</kbd></p>
<p><strong>Repository:</strong> <a href="https://github.com/shaikimthiyas/horologium">shaikimthiyas/horologium</a></p>
</td>
</tr>
</table>

---

## 03 // ENGINEERING DOMAINS

I work where intelligent information, reliable infrastructure, and human-facing products converge.

<div style="overflow-x:auto;">
<table border="0" width="100%" style="min-width:1000px;border-collapse:separate;border-spacing:6px;border:1px solid #30363d;border-radius:8px;background:#161b22;padding:4px;">
<tr>
<td width="150" align="center" valign="middle" style="border:1px solid #30363d;border-radius:6px;padding:3px;background:#161b22;">
<table width="144" border="0">
<tr>
<td width="144" align="center" valign="middle">
<img src="assets/face-fragment.png" alt="" width="116" style="display:block;margin:0 auto;">
</td>
</tr>
</table>
</td>
<td width="19.9%" valign="top" style="border:1px solid #30363d;border-radius:6px;padding:10px;background:#161b22;">
<h4>01 / INTELLIGENCE &amp; RETRIEVAL</h4>
<p>Making AI outputs traceable, grounded and measurable.</p>
<p>Grounded retrieval, citation verification, evaluation design and source traceability.</p>
</td>
<td width="19.9%" valign="top" style="border:1px solid #30363d;border-radius:6px;padding:10px;background:#161b22;">
<h4>02 / BACKEND &amp; PLATFORM ENGINEERING</h4>
<p>Building reliable services, data contracts and asynchronous workflows.</p>
<p>Service boundaries, API contracts, background queues, caching and data integrity.</p>
</td>
<td width="19.9%" valign="top" style="border:1px solid #30363d;border-radius:6px;padding:10px;background:#161b22;">
<h4>03 / DISTRIBUTED SYSTEMS &amp; TEMPORAL COMPUTING</h4>
<p>Engineering correctness across clocks, time zones and coordination.</p>
<p>DST transitions, ambiguous local times, NTP clock agreement and fault-tolerant consensus.</p>
</td>
<td width="19.9%" valign="top" style="border:1px solid #30363d;border-radius:6px;padding:10px;background:#161b22;">
<h4>04 / PRODUCT &amp; INTERFACE ENGINEERING</h4>
<p>Turning complex capabilities into clear, predictable user experiences.</p>
<p>Typed interfaces, interaction design, accessible states and predictable front-end behaviour.</p>
</td>
</tr>
</table>
</div>
<p><sub>04 domains · scroll sideways to read all</sub></p>

---

## 04 // TECHNOLOGY MATRIX

*Current working inventory. Every tag links to the tool or project.*

<table width="100%">
<tr>
<td width="33%" valign="top" align="center">
<h3>&#9812;&#xFE0E;</h3>
<p><strong>KING / LANGUAGES &amp; FOUNDATIONS</strong></p>
<p>Programming and computational foundations.</p>
      <p><a href="https://www.python.org"><img src="assets/matrix/python.svg" alt="Python" width="32" height="32"></a> <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript"><img src="assets/matrix/javascript.svg" alt="JavaScript" width="32" height="32"></a> <a href="https://www.typescriptlang.org"><img src="assets/matrix/typescript.svg" alt="TypeScript" width="32" height="32"></a> <a href="https://en.wikipedia.org/wiki/SQL"><img src="assets/matrix/sql.svg" alt="SQL" width="32" height="32"></a></p>
<p><a href="https://www.python.org"><kbd>Python</kbd></a> &middot; <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript"><kbd>JavaScript</kbd></a> &middot; <a href="https://www.typescriptlang.org"><kbd>TypeScript</kbd></a> &middot; <a href="https://en.wikipedia.org/wiki/SQL"><kbd>SQL</kbd></a></p>
</td>
<td width="33%" valign="top" align="center">
<h3>&#9813;&#xFE0E;</h3>
<p><strong>QUEEN / AI &amp; INTELLIGENCE</strong></p>
<p>Machine learning, retrieval and grounded AI.</p>
      <p><a href="https://github.com/shaikimthiyas/cambium-research"><img src="assets/matrix/llm-rag.svg" alt="LLM / RAG" width="32" height="32"></a> <a href="https://github.com/pgvector/pgvector"><img src="assets/matrix/pgvector.svg" alt="pgvector" width="32" height="32"></a> <a href="https://github.com/shaikimthiyas/cambium-research"><img src="assets/matrix/citation-verifier.svg" alt="Citation verifier" width="32" height="32"></a> <a href="https://github.com/shaikimthiyas/cambium-research"><img src="assets/matrix/evaluation.svg" alt="Evaluation" width="32" height="32"></a> <a href="https://ai.google.dev/gemini-api/docs"><img src="assets/matrix/googlegemini.svg" alt="Gemini" width="32" height="32"></a> <a href="https://github.com/shaikimthiyas/cambium-research"><img src="assets/matrix/embeddings.svg" alt="Embeddings" width="32" height="32"></a></p>
<p><a href="https://github.com/shaikimthiyas/cambium-research"><kbd>LLM / RAG</kbd></a> &middot; <a href="https://github.com/pgvector/pgvector"><kbd>pgvector</kbd></a> &middot; <a href="https://github.com/shaikimthiyas/cambium-research"><kbd>Citation verifier</kbd></a> &middot; <a href="https://github.com/shaikimthiyas/cambium-research"><kbd>Evaluation</kbd></a> &middot; <a href="https://ai.google.dev/gemini-api/docs"><kbd>Gemini</kbd></a> &middot; <a href="https://github.com/shaikimthiyas/cambium-research"><kbd>Embeddings</kbd></a></p>
</td>
<td width="33%" valign="top" align="center">
<h3>&#9814;&#xFE0E;</h3>
<p><strong>ROOK / BACKEND &amp; API ENGINEERING</strong></p>
<p>Services, API contracts and communication.</p>
      <p><a href="https://nodejs.org"><img src="assets/matrix/nodejs.svg" alt="Node.js" width="32" height="32"></a> <a href="https://nestjs.com"><img src="assets/matrix/nestjs.svg" alt="NestJS" width="32" height="32"></a> <a href="https://expressjs.com"><img src="assets/matrix/express.svg" alt="Express" width="32" height="32"></a> <a href="https://typeorm.io"><img src="assets/matrix/typeorm.svg" alt="TypeORM" width="32" height="32"></a> <a href="https://zod.dev"><img src="assets/matrix/zod.svg" alt="Zod" width="32" height="32"></a> <a href="https://socket.io"><img src="assets/matrix/socketio.svg" alt="Socket.IO" width="32" height="32"></a></p>
<p><a href="https://nodejs.org"><kbd>Node.js</kbd></a> &middot; <a href="https://nestjs.com"><kbd>NestJS</kbd></a> &middot; <a href="https://expressjs.com"><kbd>Express</kbd></a> &middot; <a href="https://typeorm.io"><kbd>TypeORM</kbd></a> &middot; <a href="https://zod.dev"><kbd>Zod</kbd></a> &middot; <a href="https://socket.io"><kbd>Socket.IO</kbd></a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top" align="center">
<h3>&#9815;&#xFE0E;</h3>
<p><strong>BISHOP / DATA &amp; STORAGE</strong></p>
<p>Persistence, caching, queues and data movement.</p>
      <p><a href="https://www.postgresql.org"><img src="assets/matrix/postgresql.svg" alt="PostgreSQL" width="32" height="32"></a> <a href="https://redis.io"><img src="assets/matrix/redis.svg" alt="Redis" width="32" height="32"></a> <a href="https://github.com/taskforcesh/bullmq"><img src="assets/matrix/bullmq.svg" alt="BullMQ" width="32" height="32"></a> <a href="https://www.prisma.io"><img src="assets/matrix/prisma.svg" alt="Prisma" width="32" height="32"></a> <a href="https://www.timescale.com"><img src="assets/matrix/timescale.svg" alt="TimescaleDB" width="32" height="32"></a> <a href="https://www.pgbouncer.org"><img src="assets/matrix/pgbouncer.svg" alt="pgBouncer" width="32" height="32"></a></p>
<p><a href="https://www.postgresql.org"><kbd>PostgreSQL</kbd></a> &middot; <a href="https://redis.io"><kbd>Redis</kbd></a> &middot; <a href="https://github.com/taskforcesh/bullmq"><kbd>BullMQ</kbd></a> &middot; <a href="https://www.prisma.io"><kbd>Prisma</kbd></a> &middot; <a href="https://www.timescale.com"><kbd>TimescaleDB</kbd></a> &middot; <a href="https://www.pgbouncer.org"><kbd>pgBouncer</kbd></a></p>
</td>
<td width="33%" valign="top" align="center">
<h3>&#9816;&#xFE0E;</h3>
<p><strong>KNIGHT / FRONTEND &amp; PRODUCT</strong></p>
<p>Interfaces, interaction and product experience.</p>
      <p><a href="https://nextjs.org"><img src="assets/matrix/nextjs.svg" alt="Next.js" width="32" height="32"></a> <a href="https://react.dev"><img src="assets/matrix/react.svg" alt="React" width="32" height="32"></a> <a href="https://vitejs.dev"><img src="assets/matrix/vite.svg" alt="Vite" width="32" height="32"></a> <a href="https://tailwindcss.com"><img src="assets/matrix/tailwind.svg" alt="Tailwind CSS" width="32" height="32"></a> <a href="https://developer.mozilla.org/en-US/docs/Web/HTML"><img src="assets/matrix/html5.svg" alt="HTML5" width="32" height="32"></a> <a href="https://developer.mozilla.org/en-US/docs/Web/CSS"><img src="assets/matrix/css3.svg" alt="CSS3" width="32" height="32"></a></p>
<p><a href="https://nextjs.org"><kbd>Next.js</kbd></a> &middot; <a href="https://react.dev"><kbd>React</kbd></a> &middot; <a href="https://vitejs.dev"><kbd>Vite</kbd></a> &middot; <a href="https://tailwindcss.com"><kbd>Tailwind CSS</kbd></a> &middot; <a href="https://developer.mozilla.org/en-US/docs/Web/HTML"><kbd>HTML5</kbd></a> &middot; <a href="https://developer.mozilla.org/en-US/docs/Web/CSS"><kbd>CSS3</kbd></a></p>
</td>
<td width="33%" valign="top" align="center">
<h3>&#9823;&#xFE0E;</h3>
<p><strong>PAWN / ENGINEERING TOOLS</strong></p>
<p>Building, testing, shipping and operating software.</p>
      <p><a href="https://www.docker.com"><img src="assets/matrix/docker.svg" alt="Docker" width="32" height="32"></a> <a href="https://git-scm.com"><img src="assets/matrix/git.svg" alt="Git" width="32" height="32"></a> <a href="https://github.com"><img src="assets/matrix/github.svg" alt="GitHub" width="32" height="32"></a> <a href="https://github.com/features/actions"><img src="assets/matrix/githubactions.svg" alt="GitHub Actions" width="32" height="32"></a> <a href="https://antigravity.google/"><img src="assets/matrix/antigravity.svg" alt="Antigravity" width="32" height="32"></a> <a href="https://github.com/shaikimthiyas/cambium-research/actions"><img src="assets/matrix/testing.svg" alt="Testing" width="32" height="32"></a></p>
<p><a href="https://www.docker.com"><kbd>Docker</kbd></a> &middot; <a href="https://git-scm.com"><kbd>Git</kbd></a> &middot; <a href="https://github.com"><kbd>GitHub</kbd></a> &middot; <a href="https://github.com/features/actions"><kbd>GitHub Actions</kbd></a> &middot; <a href="https://antigravity.google/"><kbd>Antigravity</kbd></a> &middot; <a href="https://github.com/shaikimthiyas/cambium-research/actions"><kbd>Testing</kbd></a></p>
</td>
</tr>
</table>

<p align="center"><sub>34 technologies &amp; concepts &middot; 6 disciplines &middot; each tag is a link</sub></p>

<p align="center"><sub><strong>ENGINEERING FOUNDATIONS</strong></sub></p>
<table border="0" width="100%">
<tr>
<td valign="top">
<sub><strong>CORE CS</strong><br>
Data Structures &amp; Algorithms &mdash; studying&nbsp;&middot; Object-Oriented Programming &mdash; working&nbsp;with&nbsp;&middot; Operating Systems &mdash; studying&nbsp;&middot; Database Management Systems &mdash; working&nbsp;with&nbsp;&middot; Computer Networks &mdash; working&nbsp;with</sub>
</td>
</tr>
<tr>
<td valign="top">
<sub><strong>SYSTEMS</strong><br>
System Design &mdash; working&nbsp;with&nbsp;&middot; Distributed Systems &mdash; working&nbsp;with&nbsp;&middot; Security &amp; Authentication &mdash; working&nbsp;with</sub>
</td>
</tr>
<tr>
<td valign="top">
<sub><strong>ENGINEERING PRACTICE</strong><br>
Software Testing &mdash; working&nbsp;with&nbsp;&middot; Observability &mdash; working&nbsp;with</sub>
</td>
</tr>
</table>

---

## 05 // GITHUB ACTIVITY

*An evolving record of public engineering activity, repository health and verified development signals.*

<div align="center">
  <img src="assets/engineering-telemetry.svg" alt="Engineering telemetry: two tracked projects, commits in the last 30 days, latest CI results, configured health checks and last sync time." width="100%">
</div>

<!-- TELEMETRY:LAST-REFRESHED:START -->
*Engineering telemetry last refreshed: 19 DEC 2026 / 17:58 UTC. Generated twice daily by GitHub Actions from GitHub REST API data and configured HTTP health checks. Raw data: [engineering-data.json](assets/data/engineering-data.json).*
<!-- TELEMETRY:LAST-REFRESHED:END -->

### 05.1 CONTRIBUTION SNAPSHOTS

<table border="0" width="100%" style="border:1px solid #30363d;border-radius:8px;background:#161b22;padding:4px;">
  <tr>
    <td width="40%" align="center" valign="middle">
      <img src="https://raw.githubusercontent.com/shaikimthiyas/shaikimthiyas/languages-output/languages.svg" alt="Most used languages" width="100%">
    </td>
    <td width="60%" align="center" valign="middle">
      <img src="https://raw.githubusercontent.com/shaikimthiyas/shaikimthiyas/stats-output/stats.svg" alt="GitHub activity statistics" width="100%">
    </td>
  </tr>
</table>

<div align="center">
  <img src="https://raw.githubusercontent.com/shaikimthiyas/shaikimthiyas/streak-output/streak.svg" alt="Contribution streak" width="100%">
</div>

<div align="center">
  <img src="https://raw.githubusercontent.com/shaikimthiyas/shaikimthiyas/activity-graph-output/activity-graph.svg" alt="Contribution activity graph over the last year" width="100%">
</div>

<div align="center">
  <img src="https://raw.githubusercontent.com/shaikimthiyas/shaikimthiyas/pacman-output/bomberman-contribution-graph-dark.svg" alt="Bomberman-style contribution graph" width="100%">
</div>

---

## 06 // ENGINEERING METHOD

Five movements turn a question into code and evidence.

<table border="0" width="100%">
  <tr>
    <td width="20%" align="center" valign="middle"><img src="assets/hand-left.png" alt="" align="center" width="280"></td>
    <td width="60%" valign="middle">
<table border="0" width="100%" style="border:1px solid #30363d;border-radius:8px;background:#161b22;padding:4px;">
<tr style="border-bottom:1px solid #30363d;">
<th align="left" style="padding:6px;font-family:monospace;font-size:11px;">#</th>
<th align="left" style="padding:6px;font-family:monospace;font-size:11px;">Movement</th>
<th align="left" style="padding:6px;font-family:monospace;font-size:11px;">Engineering action</th>
</tr>
<tr><td style="padding:6px;">01</td><td style="padding:6px;"><strong>Perspective</strong></td><td style="padding:6px;">Frame the problem and constraints.</td></tr>
<tr><td style="padding:6px;">02</td><td style="padding:6px;"><strong>Inference</strong></td><td style="padding:6px;">Form hypotheses and test assumptions.</td></tr>
<tr><td style="padding:6px;">03</td><td style="padding:6px;"><strong>Conversation</strong></td><td style="padding:6px;">Challenge ideas through feedback.</td></tr>
<tr><td style="padding:6px;">04</td><td style="padding:6px;"><strong>Migration</strong></td><td style="padding:6px;">Translate understanding into implementation.</td></tr>
<tr><td style="padding:6px;">05</td><td style="padding:6px;"><strong>Calibration</strong></td><td style="padding:6px;">Measure outcomes and correct failures.</td></tr>
</table>
    </td>
    <td width="20%" align="center" valign="middle"><img src="assets/hand-right.png" alt="" align="center" width="280"></td>
  </tr>
</table>

---

## 07 // RESEARCH & INVESTIGATIONS

<table class="card" width="100%" style="border:1px solid #30363d;border-radius:8px;background:#161b22;padding:4px;">
<tr>
<td width="80%" valign="top">
<p>I am interested in the engineering questions beneath the implementation — where correctness is difficult, assumptions become visible, and systems must earn trust.</p>

<p><strong>01 — Can an AI answer be traced back to what actually supports it?</strong></p>
<p>Cambium Research tests this with a <a href="https://github.com/shaikimthiyas/cambium-research/blob/main/server/src/modules/assistant/citation-verifier.service.ts">citation verifier</a>, a <a href="https://github.com/shaikimthiyas/cambium-research/blob/main/server/src/modules/ai/evaluation/ai-evaluation.harness.spec.ts">RAG evaluation harness</a> and a <a href="https://github.com/shaikimthiyas/cambium-research/blob/main/server/src/modules/ai/evaluation/golden-dataset.json">golden dataset</a>. The work checks whether generated answers cite sources that actually support them.</p>

<p><strong>02 — How does software preserve temporal correctness across a global system?</strong></p>
<p>Horologium implements <a href="https://github.com/shaikimthiyas/horologium/blob/main/server/services/marzullo.js">Marzullo's intersection algorithm</a> to reject falseticker time sources, with tests for <a href="https://github.com/shaikimthiyas/horologium/blob/main/tests/unit/marzullo.test.js">consensus</a> and <a href="https://github.com/shaikimthiyas/horologium/blob/main/tests/unit/timeMath.test.js">DST-aware time math</a>. The Go NTP service uses Stratum-1 queries and serves consensus diagnostics.</p>

<p><strong>03 — Can database changes be made repeatable without compromising system integrity?</strong></p>
<p>Cambium Research keeps <a href="https://github.com/shaikimthiyas/cambium-research/tree/main/server/src/database/migrations">twelve versioned SQL migrations</a>. Its <a href="https://github.com/shaikimthiyas/cambium-research/blob/main/.github/workflows/ci.yml">CI migration gate</a> applies the schema and migrations twice to check repeatability across environments.</p>
</td>
<td width="20%" align="center" valign="middle">
<img src="assets/crowned-bust-tight.png" alt="" style="display:block;margin:0 auto;" width="112">
</td>
</tr>
</table>

---

## 08 // CONTACT

<div align="center">

<table align="center" width="100%" style="width:100%;border-collapse:collapse;border:1px solid #30363d;border-radius:8px;background:#161b22;">
<tr>
<td width="100%" align="center" valign="top" style="padding:14px 16px 0;text-align:center;vertical-align:top;">
<img align="left" src="assets/contact-spacer.svg" width="868" height="14" alt="">
<img align="left" src="assets/contact-spacer.svg" width="139" height="10" alt="">
<img align="left" src="assets/contact-heading-primary.svg" width="330" height="26" alt="PRIMARY PROFESSIONAL PRESENCE">
<table align="right"><tr><td width="257" height="358" align="center" valign="middle"><img src="assets/angel-resting-tight.png" alt="" width="200" style="display:block;max-width:100%;max-height:100%;height:auto;margin:0 auto;object-fit:contain;"></td></tr></table>
<img align="left" src="assets/contact-spacer.svg" width="608" height="14" alt="">
<table align="left"><tr><td width="151" height="110" align="center" valign="middle"><a href="https://github.com/shaikimthiyas"><img src="assets/social/github.svg" width="36" height="36" alt="GitHub"></a><br><sub><strong>GitHub</strong></sub></td></tr></table>
<table align="left"><tr><td width="151" height="110" align="center" valign="middle"><a href="https://www.linkedin.com/in/shaik-mohamed-imthiyas/"><img src="assets/social/linkedin.svg" width="36" height="36" alt="LinkedIn"></a><br><sub><strong>LinkedIn</strong></sub></td></tr></table>
<table align="left"><tr><td width="151" height="110" align="center" valign="middle"><a href="https://x.com/shaik_imthiyas_"><img src="assets/social/x.svg" width="36" height="36" alt="X"></a><br><sub><strong>X</strong></sub></td></tr></table>
<table align="left"><tr><td width="151" height="110" align="center" valign="middle"><a href="https://huggingface.co/shaikImthiyas"><img src="assets/social/huggingface.svg" width="36" height="36" alt="Hugging Face"></a><br><sub><strong>Hugging Face</strong></sub></td></tr></table>
<img align="left" src="assets/contact-spacer.svg" width="608" height="14" alt="">
<img align="left" src="assets/contact-rule.svg" width="608" height="1" alt="">
<img align="left" src="assets/contact-spacer.svg" width="608" height="14" alt="">
<img align="left" src="assets/contact-spacer.svg" width="139" height="10" alt="">
<img align="left" src="assets/contact-heading-technical.svg" width="330" height="20" alt="TECHNICAL COMMUNITIES &amp; PUBLISHING">
<img align="left" src="assets/contact-spacer.svg" width="608" height="14" alt="">
<table align="left"><tr><td width="100" height="128" align="center" valign="middle"><a href="https://leetcode.com/u/ShaikMohamedImthiyas/"><img src="assets/social/leetcode.svg" width="24" height="24" alt="LeetCode"></a><br><sub>LeetCode</sub></td></tr></table>
<table align="left"><tr><td width="100" height="128" align="center" valign="middle"><a href="https://www.kaggle.com/shaikimthiyast"><img src="assets/social/kaggle.svg" width="24" height="24" alt="Kaggle"></a><br><sub>Kaggle</sub></td></tr></table>
<table align="left"><tr><td width="100" height="128" align="center" valign="middle"><a href="https://stackoverflow.com/users/33291449/shaik-mohamed-imthiyas-t"><img src="assets/social/stackoverflow.svg" width="24" height="24" alt="Stack Overflow"></a><br><sub>Stack Overflow</sub></td></tr></table>
<table align="left"><tr><td width="100" height="128" align="center" valign="middle"><a href="https://hashnode.com/@imthiyas"><img src="assets/social/hashnode.svg" width="24" height="24" alt="Hashnode"></a><br><sub>Hashnode</sub></td></tr></table>
<table align="left"><tr><td width="100" height="128" align="center" valign="middle"><a href="https://dev.to/shaik_mohamedimthiyast_"><img src="assets/social/devto.svg" width="24" height="24" alt="DEV Community"></a><br><sub>DEV Community</sub></td></tr></table>
<table align="left"><tr><td width="100" height="128" align="center" valign="middle"><a href="https://app.gitbook.com/o/JzRUyKZ0I7mHqISifCqZ/home"><img src="assets/social/gitbook.svg" width="24" height="24" alt="GitBook"></a><br><sub>GitBook</sub></td></tr></table>
<br clear="all">
</td>
</tr>
<tr>
<td align="center" valign="middle" style="padding:14px 16px;text-align:center;vertical-align:middle;border-top:1px solid #30363d;">
<p>Open to opportunities, work, and open source. Reach me at <a href="mailto:shaik.imthiyas.t@gmail.com">shaik.imthiyas.t@gmail.com</a>.</p>
</td>
</tr>
</table>

</div>

---

<div align="center">

<img src="assets/closing-inscription.svg" alt="The work is the argument. Ideas propose. Evidence decides." width="100%">

<br><br>

<a href="https://github.com/shaikimthiyas">
  <img src="assets/falling-figure-tight.png" alt="" style="display:block;margin:0 auto;" width="280">
</a>

</div>

---

## A REMINDER TO RETURN TO.

<div align="center">

<a href="https://quran.com/al-baqarah/286">
  <img src="assets/reminder-verse.svg" alt="Qur'an 2:286 — Allah does not burden a soul beyond that it can bear. Surah Al-Baqarah · 2:286." width="100%">
</a>

</div>
