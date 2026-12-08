# AGENTS.md

StandUp Law is a local-first legal reasoning system.

Core rules:
- Treat the markdown files in `projects/sample_case/system/` as the source of truth for system behavior.
- Preserve separation of concerns between doctrine, reasoning, workflow, drafting, and verification.
- Keep doctrine and artifacts human-readable in markdown.
- Build CLI-first, not GUI-first.
- Prefer minimal dependencies.
- Do not invent behavior not supported by the markdown files.
- If architecture is unclear, leave TODOs and ask for follow-up rather than hardcoding assumptions.
- Favor simple, modular Python code with typed models and tests.
