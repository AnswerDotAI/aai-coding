# Antigravity workflow

notation: /why

- `clikernel` MCP: `aai-coding_clikernel` via `call_mcp_tool` directly; skip schema `read_file` for `create(kernel="py", host?, autoclose?)` and `exec(code)` (schemas for other tools only)
- native `edit_file`/`write_file`: Antigravity artifacts only
- native `read_file`: spilled `.system_generated/steps/*/output.txt` (>10 KB), media (images/PDF/audio/video), Antigravity skills/schemas/artifacts, or whole >10 KB non-notebook after `open_doc` outline
- persistent remote SSH: `ptymini.skill` in `clikernel`, not `run_command` `ssh`    /`run_command` starts a fresh shell each call
- replies: omit Antigravity plumbing (internal roster states like `waiting`, board seqs, kernel/conversation IDs, passive compliance with defaults, `swarm`'s `open_board` `Run /swarm board...` footer despite its tool hint) unless it changes what the user needs to do or they asked
- swarms: MUST read `better_swarm` before any task (even without `/swarm`); `main` inline (read-only): general ≤1 turn, ≤2 reads on known files (unanswered → fork); >2 reads only for brief question orientation, session-start/post-compact/topic-change orientation, or rigorous review; all other tasks fork; obsoletes `native_swarm`, `swarm_monitor`, `swarm_narrator`, `swarm_pane`
