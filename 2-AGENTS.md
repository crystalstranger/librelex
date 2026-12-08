# AGENTS.md

> **For developers.** This file is guidance for coding agents and contributors who want to build the software. It is not setup instructions for users. There is no code yet. If you are not a developer, see "Get started" in the README.

StandUp Law is a local-first legal reasoning system.

Core rules:
- Treat the numbered markdown files in the repository root (`12-soul.md`, `10-reasoning.md`, `5-analysis.md`, `7-drafting.md`, `13-verification.md`, `14-settlement.md`, `6-boot.md`) as the source of truth for system behavior.
- Preserve separation of concerns between doctrine, reasoning, workflow, drafting, and verification.
- Keep doctrine and artifacts human-readable in markdown.
- Build CLI-first, not GUI-first.
- Prefer minimal dependencies.
- Do not invent behavior not supported by the markdown files.
- If architecture is unclear, leave TODOs and ask for follow-up rather than hardcoding assumptions.
- Favor simple, modular Python code with typed models and tests.
