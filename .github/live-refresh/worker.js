const DEFAULT_REPO = "shaikimthiyas/shaikimthiyas";
const WORKFLOWS = [
  "profile-telemetry.yml",
  "profile-stats.yml",
  "activity-graph.yml",
  "arcade.yml",
];

function tokenFrom(env) {
  return (env.GITHUB_TOKEN || "").trim();
}

async function dispatch(env, workflow) {
  const repo = env.GITHUB_REPO || DEFAULT_REPO;
  const response = await fetch(
    `https://api.github.com/repos/${repo}/actions/workflows/${workflow}/dispatches`,
    {
      method: "POST",
      headers: {
        Authorization: `Bearer ${tokenFrom(env)}`,
        Accept: "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "Content-Type": "application/json",
        "User-Agent": "profile-live-refresh",
      },
      body: JSON.stringify({ ref: env.GITHUB_REF || "main" }),
    },
  );
  if (!response.ok) {
    const detail = await response.text();
    throw new Error(`${workflow}: HTTP ${response.status} ${detail.slice(0, 200)}`);
  }
  return workflow;
}

export default {
  async scheduled(controller, env, ctx) {
    if (!tokenFrom(env)) {
      console.error("Missing GITHUB_TOKEN secret. Run: npx wrangler secret put GITHUB_TOKEN");
      return;
    }
    const at = new Date(controller?.scheduledTime || Date.now()).toISOString();
    console.log(`Refreshing ${WORKFLOWS.length} workflows at ${at}`);
    const results = await Promise.allSettled(WORKFLOWS.map((workflow) => dispatch(env, workflow)));
    for (const result of results) {
      if (result.status === "fulfilled") {
        console.log(`Dispatched ${result.value}`);
      } else {
        console.error(result.reason?.message || String(result.reason));
      }
    }
  },

  async fetch(request, env) {
    const tokenReady = Boolean(tokenFrom(env));
    return new Response(
      "profile live refresh worker is running\n" +
        `token configured: ${tokenReady ? "yes" : "no"}\n` +
        `workflows: ${WORKFLOWS.join(", ")}\n`,
      { headers: { "content-type": "text/plain; charset=utf-8" } },
    );
  },
};
