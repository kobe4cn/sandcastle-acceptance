// 整体验收用配置（base 档，见 sandpipe 仓库 docs/internal/acceptance-plan.md）。
import { defineProject } from "sandpipe";

export default defineProject({
  autoMerge: true,
  contextBudget: 60_000,
  maxParallel: 2,
  maxIdlePolls: 3,
  pollIntervalMs: 60_000,
  language: "zh",
  protectedPaths: [/^\.github\//, /^migrations\//],

  runPolicy: {
    mode: "enforce",
    resources: { memoryMb: 2048, pids: 512 },
    timeouts: { commandS: 600, ticketS: 3600 },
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
    // 演练标记（仅验收用）：分支根目录有 DRILL_OOM / DRILL_PIDS / DRILL_HANG / DRILL_SVC 时门槛故意吃内存、开进程、挂住、连 Postgres；DRILL_SELECTED 时（非 GATE_FULL）报按依赖选测试并跳过坏测试（M4）。
    script: () =>
      [
        "set -e",
        "if [ -f DRILL_OOM ]; then python3 -c 'b = bytearray(3 << 30); print(len(b))'; fi",
        "if [ -f DRILL_PIDS ]; then for i in $(seq 1 2000); do sleep 120 & done; wait; fi",
        "if [ -f DRILL_HANG ]; then sleep 100000; fi",
        "if [ -f DRILL_SVC ]; then python3 -c 'import socket; socket.create_connection((\"postgres\", 5432), 5).close(); print(\"postgres reachable\")'; fi",
        "if [ -f DRILL_SELECTED ] && [ -z \"${GATE_FULL:-}\" ]; then echo 'GATE_TIER: selected (drill)'; uv run mypy . && uv run ruff check . && uv run pytest --ignore=tests/test_main_broken_drill.py; exit $?; fi",
        "uv run mypy . && uv run ruff check . && uv run pytest",
      ].join("\n"),
    testFile: /\S*test_\S+\.py/,
    typecheck: "uv run mypy .",
  },

  appendOnlyFiles: [],
});
