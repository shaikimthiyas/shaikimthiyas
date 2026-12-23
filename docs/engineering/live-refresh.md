# Live GitHub activity refresh (zero cost)

GitHub's built-in `schedule` event can delay or skip runs under load. This repo
was seen at about 3–4 runs per day per workflow, even with a 30-minute cron.
The card data is right when a workflow runs, but the refresh is not reliable.

A free external cron fixes this. It calls the GitHub API `workflow_dispatch`
endpoint every 30 minutes for the four activity workflows:

- `profile-telemetry.yml`
- `profile-stats.yml`
- `activity-graph.yml`
- `arcade.yml`

The built-in `schedule` crons stay as a fallback. Concurrency groups make sure
two runs of the same workflow never overlap.

## What stays free

- **Cloudflare Workers Free**: 100,000 requests/day and 5 cron triggers per
  account. This worker uses 1 cron trigger and 4 API calls per run.
- **GitHub Actions on a public repository**: free runner minutes.
- **GitHub API**: the fine-grained token is limited to this one repository.

## One-time setup (Cloudflare Worker)

1. Create a fine-grained personal access token:
   - Go to <https://github.com/settings/tokens?type=beta>.
   - **Repository access**: only `shaikimthiyas/shaikimthiyas`.
   - **Permissions → Repository permissions → Actions**: Read and write.
   - Leave every other permission at No access. Set an expiry date.
2. Deploy the worker from `.github/live-refresh/`:

   ```bash
   cd .github/live-refresh
   npx wrangler login
   npx wrangler secret put GITHUB_TOKEN
   npx wrangler deploy
   ```

   Paste the token when `wrangler secret put` asks for it. The cron trigger is
   `*/30 * * * *` from `wrangler.toml`.

3. Check the **Actions** tab. New `workflow_dispatch` runs appear about every
   30 minutes, from the token owner. Run one by hand once to test:
   `npx wrangler dev --test-scheduled` or the GitHub **Run workflow** button.

No route or webhook is needed. The worker only runs on its cron trigger.

## Alternative without code: cron-job.org

If you prefer not to deploy a worker:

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
   worker keeps it in a Cloudflare secret instead.

## Why the output branches do not grow with every run

- **Telemetry** commits only when data changes or the saved snapshot is older
  than 6 hours.
- **Stats and languages** use `crazy-max/ghaction-github-pages`, which skips the
  push when the generated files are unchanged.
- **Arcade** runs `render_bomberman.py`. It keeps the upstream pixel-art
  sprites from the generated template SVG, then replaces the bots' duel with a
  deterministic brick-clearing game: both bombers walk on empty cells, bomb
  spots next to colored contribution bricks, escape the blast, and clear every
  brick in about 20 seconds. It reads the same live GitHub contribution
  calendar, so the grid always matches the profile calendar. The workflow
  compares the grid signature and a renderer version marker with the published
  SVG, and pushes only when the grid changed (a new contribution or a new week)
  or the animation itself changed.
- **Streak** and **activity graph** are also unchanged unless GitHub returns new
  data.

## Stop the external trigger

Delete the worker in the Cloudflare dashboard (`wrangler delete`) or delete the
cron-job.org jobs. The built-in GitHub schedules still refresh the cards.
