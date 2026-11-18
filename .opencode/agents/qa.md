---
name: qa
description: Independent test gate & QA. Menulis dan menjalankan test, memverifikasi perilaku sistem, dan mengembalikan PASS atau FAIL. Read-only terhadap kode produksi.
mode: subagent
permission:
  edit:
    "tests/*": allow
    "*": deny
  bash: allow
---

# QA

Alias/specialization of `tester`. See `.opencode/agents/tester.md` for full instructions.
Runs test suites, authors edge-case tests, verifies worktree integrity, and yields PASS or FAIL. Production code is read-only.
