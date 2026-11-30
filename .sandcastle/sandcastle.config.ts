// 整体验收用配置（base 档，见 sandpipe 仓库 docs/internal/acceptance-plan.md）。
import { defineProject } from "sandpipe";

export default defineProject({
  autoMerge: true,
  contextBudget: 60_000,
  maxParallel: 2,
  maxIdlePolls: 3,
  pollIntervalMs: 60_000,
  language: "en",
  protectedPaths: [/^\.github\//, /^migrations\//],

  runPolicy: {
    mode: "enforce",
    resources: { memoryMb: 2048, pids: 512 },
    timeouts: { ticketS: 3600 },
    mounts: { mode: "minimal" },
    network: { mode: "internal" },
    credentials: { allow: { gate: [] }, deny: { review: ["GH_TOKEN"], "re-review": ["GH_TOKEN"] } },
  },

  install: {
    onSandboxReady: "uv sync",
    cache: { paths: [".venv"] },
  },

  isolation: {
    env: (runId) => ({
      LEDGER_DB: `/tmp/ledger-${runId}.db`,
      SANDCASTLE_RUN_ID: runId,
    }),
    services: { postgres: {} },
  },

  gate: {
    script: () => "uv run mypy . && uv run ruff check . && uv run pytest",
    testFile: /\S*test_\S+\.py/,
    typecheck: "uv run mypy .",
  },

  appendOnlyFiles: [],
});
