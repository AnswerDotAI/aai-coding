---
name: pyskills
description: TRIGGER — read before ANY local file, code, notebook, search, edit, web, docs, prose, git/GitHub, debugging, data, browser, or tool task if the baseline `doc()` outputs and `list_pyskills()` catalog are not in full in context (a summary doesn't count). The tooling catalog lives in the kernel, not in this skill list.
---

# Pyskills

- bootstrap (before local reads, searches, edits, notebook work, or Python execution): MUST run any kernel-startup `doc()` calls and `list_pyskills()` not in full in context (a summary doesn't count) in one parallel batch of bare calls via `clikernel`, follow their instructions, and think hard about each tool's capabilities before acting
- each task: match it to `list_pyskills()` rows; `doc(<module>)` for every candidate (doubtful ones too) and `doc(fn)` for functions whose overview row ends in `…` before first use; prefer matching pyskill over ad hoc code or shell
