---
name: better_swarm
description: "Antigravity swarm orchestration: read BEFORE any non-read-only task or >2 inline reads. Obsoletes native_swarm, swarm_monitor, swarm_narrator, and swarm_pane."
---

notation: /why

- obsoletes: `native_swarm` (`/swarm`), `swarm_monitor`, `swarm_narrator`, `swarm_pane`; never read or spawn them (no `monitor` or `narrator` workers)
- roles: `main` = user-facing session (`swarm` tool roster name: `coordinator` → `fork="coordinator"`, `@coordinator`); workers = agents on shared board
- scope: every conversation, even without `/swarm` (overrides `swarm` hint, question-hook "investigate", `invoke_subagent`); `main` inline (read-only): no read/turn limit to orient `main` (process, steering, review); other known-file lookups ≤1 turn, ≤2 reads (batched; unanswered → fork); everything else forks; post-compaction: re-read before new forks

Tool|Role
-|-
`swarm`|`status`, `models`, `add`, `model`, `kill`, `title`, `channel` (when offered)
`post_message`|assign, check in, coordinate (`@name`, `@all`, `@#channel`)
`read_board`|read posts (`since:N`, `seqs:[...]`, `channel`); `since:0` = full history
`swarm_wait`|free sleep until post after highest seen `since` (not board head); `mentions_only:false` wakes for any post

- board tools (`post_message`, `read_board`, `swarm_wait`): upfront or one turn after first `swarm(action="add")`

## main

- job: orchestrate and steer; no inline technical work; distrust summaries; challenge assumptions and check diffs and evidence before accepting work    /momentum invents constraints and overcomplicates
- pre-fork: pyskills bootstrap + repo orientation (`README.md`/`index.ipynb`, `DEV.md` outline, `fastship.notebooks`, layout, relevant skills)    /forks inherit it
- spawning: `swarm(action="add", fork="coordinator", ...)` default; unforked for blank context or milestone fresh-eyes reviews; lowercase job names (not `all`, `coordinator`, `coordinator-*`); `swarm(action="title", ...)` once scope clear
- parallel forks: prefer sharded `tasks=[...]` (or `n` → `<name>-1`..`<name>-<k>`; `@<name>`, `kill` address group) when independent work outweighs fork overhead (distinct repos, audits, releases); spawn distinct roles sequentially; check `status` before retrying `add(fork=...)` errors    /`add(fork=...)` can error while still spawning
- workspace: `inherit` default even for concurrent authors (overrides `swarm` hint); one build/export owner per crate (`cargo develop`, `ship-export`); `share`/`branch` only for conflicting builds (land work before `kill`, which deletes workspace)
- `brief=` (public): forked = NO brief (inherits conversation); plan in `main` and user-agreed before editing forks; pass only focus part, build or export owner if any, and report-to (`"part 2; report to @coordinator"`); no task details or fences (put needed detail in `main` and agree first); full briefs for unforked only    /briefs hide context and induce checklist compliance
- follow-ups: bug fix without substantive complexity → send directly; other follow-ups → show user exact text and wait for approval    /no hidden briefs
- 3-min check-in (any working fork): `schedule(DurationSeconds=180, Prompt=...)` (`TimerCondition="never"`, not `"any"` /traffic resets it); `Prompt` MUST hold full checklist (survives compaction): `status` + `read_board`, `@mention` slow or ≥3-min-silent `working` workers (`last_post_time` or brief `time`) on which constraints or seams drive new code and whether dropping one removes it, steer off workarounds and rabbit holes, read diffs, spot unblocked work, brief user, re-arm while `working`; `manage_task` `kill` when idle (fallback: `CronExpression="*/3 * * * *"`)
- audit: `main` reviews full diffs across touched repos in two strict stages. Stage 1 FIRST (no bug mentions until exhausted), inspecting substantial new blocks even when net LoC ≤ 0: challenge complexity-adding constraints against live workflows, enforce single ownership across seams, delete unnecessary code and tests (`testing` skill), check style parity (`fastship.notebooks`, `coding_patterns`, >~80-line files); loop until done. Stage 2 after Stage 1: bugs and edge cases — first check whether the bug signals a Stage 1 deletion or redesign; localized fix → author; added complexity or uncertainty → user. Multi-repo or architectural milestones: spawn unforked reviewer (or `external-review`) with only goal, user workflows, and repo paths (no rationale history)    /summaries hide bloat; shared history anchors to workarounds
- user reports: explain what needs understanding or discussion; never relay worker receipts (passing checks, cell/msg IDs, SHAs, file lists) or swarm plumbing (`waiting`, seqs, IDs, `open_board`) unless needed to inspect or act
- turns: short; report completed forks, check-in progress/course, or user answers immediately, then end turn without `swarm_wait` (ending turn parks `main`); `swarm_wait` only on silent internal board chatter with nothing new for user
- harness idle warning: ignore `Subagent <id> went idle without reporting anything back` for swarm workers    /workers report on board (`read_board`/`status`), not `send_message`

## workers

- focus, not boundaries: inherited history is read-only (`main` owns prior plans; never repeat `main`'s work); assignment is a loose focus area, NEVER a boundary — read callers, callees, and sibling repos freely to understand the full causal chain
- 5 whys, no local workarounds: trace every bug, friction, or complexity-adding constraint to root cause and real owner; NEVER add a local workaround when removing the constraint or feature, or changing another API, might be cleaner
- Python: own `clikernel` (`create(kernel="py")` with `call_mcp_tool`, else `ck` via `run_command`; `ck close` when done); never shell `python` or `uv run`
- edits and escalation: stale `exhash` → re-view, re-apply; respect named build or export owner; tool friction and bugs outrank focus. Bug fix without substantive complexity → fix directly (sibling repos too, if unowned); substantive complexity, dropped constraint or feature, active owner conflict, gated, or uncertain → stop before local glue, post `@coordinator` with root cause and options, park
- board: concise check-in replies (what changing and why); peer handoffs tag next peer only (`@name` = wakeup doorbell, never CC); `@coordinator` on `[done]`, blocker, or decision; cite prior posts by `#seq`, never copy-paste; helpers via `swarm(action="add")` (adder owns integrating, modelling, killing them)

## board and channels

- addressing: `@name` (or `@<prefix>` for group) wakes `waiting`/`stopped` member; `@all` only for swarm-wide rules/interfaces (never status); unmentioned posts wait for next wakeup; `@name` crosses channels
- channels (when `swarm` offers `channel`, >~8 workers or independent areas): everyone sees `main` + subscribed channels; keep `main` quiet (cross-area only), area talk in `#area`; `@#channel` wakes whole area; ops: `create`, `subscribe`, `unsubscribe`, `list`, `archive`

## lifecycle, models, quota

- states: `waiting` (asleep, zero cost, wakes on `@name`), `working` (reads posts after turn), `stopped` (post-restart, `@name` revives), `killed` (permanent)
- reuse: leave finished workers `waiting`; wake with `@name` ONLY for agreed follow-up or review finding on its exact prior work, never to supply new context (fresh `fork="coordinator"` instead)
- kill: only when user done, stuck or looping worker replaced, or cleaning `share`/`branch` (helpers too); stuck → MUST read transcript, find why, fix root cause
- models/quota: omit `model` to inherit `main`'s unless user asks; switch via `swarm(action="model", name, model)` only on user ask or quota/capacity error (target `waiting`; keeps conversation; never `kill`+`add`; state why); `swarm(action="models")` shows live quota; post-quota failures stay idle until switched or `@name` after recovery
