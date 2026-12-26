# Antigravity workflow

notation: /why

- `clikernel` MCP: `aai-coding_clikernel` via `call_mcp_tool` directly; skip schema `read_file` for `create(kernel="py", host?, autoclose?)`, `exec(code)`, and `docs()` (schemas for other tools only)
- `clikernel` without `call_mcp_tool` (swarm workers): `ck` via `run_command` (`ck docs`, `ck exec`, `ck <<'PY'`, `ck close`); isolated persistent kernel, same workbench as MCP; never shell `python` or `uv run`
- native `edit_file`/`write_file`: Antigravity artifacts only
- native `read_file`: spilled `.system_generated/steps/*/output.txt` (>10 KB), media (images/PDF/audio/video), Antigravity skills/schemas/artifacts, or whole >10 KB non-notebook after `open_doc` outline
- persistent remote SSH: `ptymini.skill` in `clikernel`, not `run_command` `ssh`    /`run_command` starts a fresh shell each call
- replies: omit Antigravity plumbing (kernel/conversation IDs, passive compliance with defaults, swarm internals and `open_board` footer despite its tool hint) unless asked or actionable
- swarms: MUST read `better_swarm` before any non-read-only task or >2 inline reads (even without `/swarm`); never load `native_swarm`, `swarm_monitor`, `swarm_narrator`, or `swarm_pane`
