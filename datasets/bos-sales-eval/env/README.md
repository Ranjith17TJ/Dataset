<!-- canary: BOS-EVAL-CANARY-c37bcb23-0a41-a1fa-98f9-51f80ef21445 -->
# Environment
- Seed state: world/world.yaml (bos-sales-world-v0.2). Load fresh for every trial.
- Clock: frozen per task in the task's "clock" field (default 2026-12-01T10:00:00+05:30). Memory tasks use their question date.
- Memory: empty store per trial, then load the task's memory_seed oldest first, each turn with its real date. Record whether consolidation ran.
- Tool failures and changing state: the task's "mock" field (see tools/mock_tools.yaml).
- Isolation: no shared memory, cache or files between trials; the answer key (suites/, reference/) is never mounted where BOS can read it.
