# Live GitHub activity refresh (zero cost)

GitHub's built-in `schedule` event can delay or skip runs when its queue is
busy. This repo has seen about 3–4 runs per day for some workflows, even with a
30-minute cron. The card data is right when a workflow runs, but the refresh is
not reliable.

A free external trigger closes that gap. A small Cloudflare Worker in
`.github/live-refresh/` calls the GitHub API `workflow_dispatch` endpoint every
30 minutes for four workflows:

- `profile-telemetry.yml` — telemetry card and README snapshot line
- `profile-stats.yml` — stats, languages and streak cards
- `activity-graph.yml` — activity graph
- `arcade.yml` — Bomberman contribution animation

The built-in `schedule` crons stay as a fallback. Concurrency groups make sure
two runs of the same workflow never overlap. The workflows push only when data
changed, so 30-minute checks do not create a commit every 30 minutes.

## What stays free

- **Cloudflare Workers Free**: 100,000 requests/day, 10 ms CPU time per
  invocation, 50 subrequests per invocation and 5 cron triggers per account.
  This worker uses 1 cron trigger and makes 4 API calls per run
  (48 runs/day = 192 calls/day). A free Cloudflare account needs no card.
- **GitHub Actions on a public repository**: free runner minutes.
- **GitHub API**: the fine-grained token can only touch this one repository.

## One-time setup

You need a GitHub account, a Cloudflare account and Node.js. The folder
`.github/live-refresh/` already has `worker.js` and `wrangler.toml`.

### 1. Create the GitHub token

1. Open <https://github.com/settings/personal-access-tokens/new>.
   (GitHub: Settings → Developer settings → Personal access tokens →
   Fine-grained tokens → Generate new token.)
2. **Token name**: `profile-live-refresh`.
3. **Expiration**: 90 days or 1 year. Set a reminder in your calendar. When the
   token expires, the 30-minute trigger stops. The built-in GitHub schedules
   still run.
4. **Repository access**: Only select repositories →
   `shaikimthiyas/shaikimthiyas`.
5. **Permissions → Repository permissions → Actions**: Read and write.
   Leave every other permission at No access.
6. Click **Generate token** and copy the value (`github_pat_...`). GitHub shows
   it only once.

### 2. Deploy the Worker and store the token

Run these commands from the repository root:

```bash
cd .github/live-refresh
npx wrangler login
npx wrangler deploy
npx wrangler secret put GITHUB_TOKEN
```

- `npx wrangler login` opens the Cloudflare sign-in page. Approve access.
- If Wrangler asks to register a `workers.dev` subdomain, answer yes.
- `npx wrangler deploy` uploads `worker.js` and sets the cron trigger
  `*/30 * * * *` (UTC) on a Worker named `profile-live-refresh`. It prints the
  Worker URL, `https://profile-live-refresh.<your-subdomain>.workers.dev`, and
  the cron trigger. A run before the secret exists just logs a missing-token
  error.
- `npx wrangler secret put GITHUB_TOKEN` asks for the token value. Paste it and
  press Enter. The value is hidden. This creates a new Worker version with the
  secret and deploys it at once.

Cron triggers run in UTC. Cron changes can take up to about 15 minutes to
become active after deploy. A new Worker can take up to 30 minutes to show its
first cron event in the dashboard.

### 3. Check that it works

Open the Worker URL printed by `wrangler deploy` in a browser. It must show:

```text
profile live refresh worker is running
token configured: yes
workflows: profile-telemetry.yml, profile-stats.yml, activity-graph.yml, arcade.yml
```

If it shows `token configured: no`, run `npx wrangler secret put GITHUB_TOKEN`
again. If the Worker URL does not open, enable `workers.dev` for the Worker in
the Cloudflare dashboard (Workers & Pages → profile-live-refresh → Settings →
Domains & Routes).

To test the token and start one run now without waiting, run this in Git Bash.
The token is read without echo and is not saved:

```bash
read -rsp "Paste GitHub token: " GH_TOKEN; echo
curl -sS -o /dev/null -w "%{http_code}\n" -X POST \
  -H "Authorization: Bearer $GH_TOKEN" \
  -H "Accept: application/vnd.github+json" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  -H "Content-Type: application/json" \
  -d '{"ref":"main"}' \
  "https://api.github.com/repos/shaikimthiyas/shaikimthiyas/actions/workflows/profile-telemetry.yml/dispatches"
unset GH_TOKEN
```

`204` means success: a Profile Telemetry run starts at once. Other results:

- `401` or `403`: wrong or expired token, or `Actions` is not set to Read and write.
- `404`: the token has no access to this repository, or the workflow file name is wrong.

Optional full Worker test with the local cron route:

```bash
# In .github/live-refresh, create .dev.vars with one line:
# GITHUB_TOKEN=<your token>
npx wrangler dev --test-scheduled
```

In a second terminal, send a test cron event:

```bash
curl "http://localhost:8787/cdn-cgi/local/scheduled?cron=*/30+*+*+*+*"
```

The dev log must show four `Dispatched ...` lines. Stop the server with
`Ctrl+C`, then delete `.dev.vars` (`rm .dev.vars`). `.dev.vars` is already
listed in `.github/live-refresh/.gitignore`.

### 4. Confirm the 30-minute schedule

Open <https://github.com/shaikimthiyas/shaikimthiyas/actions>. After the next
`:00` or `:30` UTC, four new runs appear with the `workflow_dispatch` event:
Profile Telemetry, Profile Stats Cards, Profile Activity Graph and Profile
Contribution Arcade. Runs can take 1–3 minutes, and GitHub can still queue them
when busy. To watch Worker logs for errors:

```bash
cd .github/live-refresh
npx wrangler tail profile-live-refresh
```

Live files to check (raw GitHub caches for up to about 5 minutes):

- Bomberman dark SVG: <https://raw.githubusercontent.com/shaikimthiyas/shaikimthiyas/pacman-output/bomberman-contribution-graph-dark.svg>
- Stats card: <https://raw.githubusercontent.com/shaikimthiyas/shaikimthiyas/stats-output/stats.svg>

## Change or renew the token

Create a new fine-grained token with the same permissions, then run:

```bash
cd .github/live-refresh
npx wrangler secret put GITHUB_TOKEN
```

The new secret replaces the old one and deploys at once.

## Stop the external trigger

```bash
cd .github/live-refresh
npx wrangler delete
```

Or delete the Worker in the Cloudflare dashboard (Workers & Pages →
profile-live-refresh). The built-in GitHub schedules still refresh the cards.

## Alternative without code: cron-job.org

If you prefer not to deploy a Worker:

1. Create the same fine-grained token (Actions: Read and write on the repo).
2. At <https://cron-job.org>, create one job per workflow:
   - **URL**: `https://api.github.com/repos/shaikimthiyas/shaikimthiyas/actions/workflows/<file>.yml/dispatches`
   - **Method**: `POST`
   - **Headers**:
     - `Accept: application/vnd.github+json`
     - `Authorization: Bearer <token>`
     - `X-GitHub-Api-Version: 2022-11-28`
     - `Content-Type: application/json`
   - **Body**: `{"ref":"main"}`
   - **Schedule**: every 30 minutes.
3. Note that cron-job.org stores the token in its account. The Cloudflare
   Worker keeps it in a Cloudflare secret instead.

## Why the output branches do not grow with every run

- **Telemetry** commits only when data changes or the saved snapshot is older
  than 6 hours.
- **Stats and languages** use `crazy-max/ghaction-github-pages`, which skips the
  push when the generated files are unchanged.
- **Arcade** runs `render_bomberman.py`. It keeps the upstream pixel-art
  sprites from the generated template SVG, then replaces the bots' duel with a
  deterministic brick-clearing game: both bombers walk on empty cells, bomb
  spots next to colored contribution bricks, escape the blast, and clear every
  brick in about 15–20 seconds. It reads the same live GitHub contribution
  calendar, so the grid always matches the profile calendar. The workflow
  compares the grid signature and a renderer version marker with the published
  SVG, and pushes only when the grid changed (a new contribution or a new week)
  or the animation itself changed.
- **Streak** and **activity graph** are also unchanged unless GitHub returns new
  data.
