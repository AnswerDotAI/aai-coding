---
name: better_swarm
description: "Antigravity swarm orchestration: read BEFORE any non-read-only task or >2 inline reads. Obsoletes native_swarm, swarm_monitor, swarm_narrator, and swarm_pane."
---

notation: /why

- obsoletes: `native_swarm` (`/swarm`), `swarm_monitor`, `swarm_narrator`, `swarm_pane`; never read or spawn them (no `monitor` or `narrator` workers)
- roles: `main` = user-facing session (`swarm` tool roster name: `coordinator` → `fork="coordinator"`, `@coordinator`); workers = agents on shared board
- scope: all tasks outside `main`'s read-only allowlist — every conversation, even without `/swarm` (overrides `swarm` tool hint and question-hook "investigate"; over `invoke_subagent`); `main` inline (read-only): general ≤1 turn, ≤2 reads on known files (batched count; unanswered → fork, never second turn); >2 reads only for brief question orientation, session-start/post-compact/topic-change orientation, or rigorous review; all other tasks fork; post-compaction: re-read before new forks

Tool|Role
-|-
`swarm`|`status`, `models`, `add`, `model`, `kill`, `title`, `channel` (when offered)
`post_message`|assign, check in, coordinate (`@name`, `@all`, `@#channel`)
`read_board`|read posts (`since:N`, `seqs:[...]`, `channel`); `since:0` = full history
`swarm_wait`|free sleep until post after highest seen `since` (not board head); `mentions_only:false` wakes for any post

- board tools (`post_message`, `read_board`, `swarm_wait`): upfront or one turn after first `swarm(action="add")`

## main

- job: read, judge, steer, orchestrate; no inline technical work; distrust summaries; challenge assumptions and check underlying diffs or evidence before accepting findings, skips, or edits    /tool-calling momentum makes workers chase rabbit holes, invent constraints, and overcomplicate; only a clean main keeps the forest in view
- pre-fork: pyskills bootstrap + repo orientation (`README.md`/`index.ipynb`, `DEV.md` outline, `fastship.notebooks`, layout, relevant skills)    /forks inherit it
- spawning: `swarm(action="add", fork="coordinator", ...)` default; unforked only for blank context; job names (`parser`, `verifier`, `docs`; lowercase; not `all`, `coordinator`, `coordinator-*`); `swarm(action="title", ...)` once scope clear
- parallel forks: prefer sharded `tasks=[...]` (or `n` → `<name>-1`..`<name>-<k>`; `@<name>`, `kill` address group) when independent work outweighs fork overhead (distinct repos, audits, releases); spawn distinct roles sequentially; check `status` before retrying `add(fork=...)` errors    /wall-clock speed; `add(fork=...)` can error while still spawning
- workspace: `inherit` default even for concurrent authors (overrides `swarm` tool hint); no edit fences — full task scope, `exhash` rejects stale hashes; one build/export owner per crate (`cargo develop`, `ship-export`); `share`/`branch` only for conflicting builds (land work before `kill`, which deletes workspace)
- `brief=` (public): forked = NO brief (inherits full conversation); never spawn an editing fork until the plan is in `main` and user agreed; pass only which part + build/export owner if any + report-to (one part: `"do the agreed research/task; report to @coordinator"`; split: `"part 2; report to @coordinator"`); never files, goals, sub-questions, rules, steps, caveats, done-criteria, or fences — if a fork needs more detail, do NOT spawn; put it in `main` and get user agreement first; full briefs for unforked only    /briefs hide context from user and cause checklist over-grounding
- 3-min check-in (any working fork): `schedule(DurationSeconds=180, Prompt=...)` (default `TimerCondition="never"`, not `"any"` /other traffic resets it); `Prompt` MUST carry the full ping checklist (survives compaction): `status` + `read_board`, `@mention` slow or ≥3-min-silent `working` workers (`last_post_time` or brief `time`) for what changing/proving and why, probe for workarounds, rabbit holes, assumed constraints, or overcomplication and steer early, spot cross-fork simplifications or unblocked parallel work, read landed edits, brief user on progress and course, re-arm while `working` remains; `manage_task` `kill` when none remain (fallback: `CronExpression="*/3 * * * *"`)
- live audit: `main` reviews every landed diff directly in two strict stages. Stage 1 FIRST (NO bug or edge-case mentions until exhausted): reuse within/across repos (no wrappers/shims), hand-rolled machinery, code/boilerplate/test deletion (`testing` skill), implicit-constraint removal across repos, local style parity (`fastship.notebooks` cell sizes, `coding_patterns`, >~80-line files); loop with author until no simplification remains. Stage 2 ONLY after Stage 1: bugs and edge cases; trivial clear fixes → author; non-trivial edge-case fixes MUST confirm acceptable complexity with user first; real uncertainty → user decision    /summaries hide bloat; bug-first reviews ratchet complexity
- user reports: explain what needs understanding or discussion; completion reviews MUST include per-project net LoC change when >10 (excl. tests, comments, `.ipynb`, docs) and discuss >50 unless pre-agreed; never relay worker receipts (passing checks, cell/msg IDs, SHAs, file lists) or swarm plumbing (`waiting`, seqs, IDs, `open_board`) unless needed to inspect or act
- turns: short; report completed forks, check-in progress/course, or user answers immediately, then end turn without `swarm_wait` (ending turn parks `main`); `swarm_wait` only on silent internal board chatter with nothing new for user
- harness idle warning: ignore `Subagent <id> went idle without reporting anything back` for swarm workers    /workers report on board (`read_board`/`status`), not `send_message`

## workers

- inherited history: read-only context (`main` still owns prior plans); execute ONLY assigned brief; never repeat `main`'s work
- Python: `create(kernel="py")` for own `clikernel`; never `python -c`
- edits: full task scope, no fences; stale `exhash` → re-view, re-apply; respect named build/export owner
- escalation: tool friction and bugs outrank the brief; clear in task path → fix; else, gated, or design call → never work around or evade, post `@coordinator` with exact gap or command, park
- board: concise check-in replies (what changing and why); peer handoffs tag next peer only (`@name` = wakeup doorbell, never CC); `@coordinator` on `[done]`, blocker, or decision; cite prior posts by `#seq`, never copy-paste; helpers via `swarm(action="add")` (adder owns integrating, modelling, killing them)

## board and channels

- addressing: `@name` (or `@<prefix>` for group) wakes `waiting`/`stopped` member; `@all` only for swarm-wide rules/interfaces (never status); unmentioned posts wait for next wakeup; `@name` crosses channels
- channels (when `swarm` offers `channel`, >~8 workers or independent areas): everyone sees `main` + subscribed channels; keep `main` quiet (cross-area only), area talk in `#area`; `@#channel` wakes whole area; ops: `create`, `subscribe`, `unsubscribe`, `list`, `archive`

## lifecycle, models, quota

- states: `waiting` (asleep, zero cost, wakes on `@name`), `working` (reads posts after turn), `stopped` (post-restart, `@name` revives), `killed` (permanent)
- reuse: leave finished workers `waiting`; wake with `@name` ONLY for agreed follow-up or review finding on its exact prior work, never to supply new context (fresh `fork="coordinator"` instead); `kill` only when user done, looping worker replaced, or cleaning up `share`/`branch` (also kill its helpers)
- models/quota: omit `model` to inherit `main`'s unless user asks; switch via `swarm(action="model", name, model)` only on user ask or quota/capacity error (target `waiting`; keeps conversation; never `kill`+`add`; state why); `swarm(action="models")` shows live quota; post-quota failures stay idle until switched or `@name` after recovery
