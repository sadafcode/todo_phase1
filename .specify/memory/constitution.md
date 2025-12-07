<!-- Sync Impact Report:
Version change: None → 1.0.0
Modified principles: None
Added sections: None
Removed sections: None
Templates requiring updates:
  - .specify/templates/plan-template.md: ✅ updated
  - .specify/templates/spec-template.md: ✅ updated
  - .specify/templates/tasks-template.md: ✅ updated
  - .specify/templates/commands/sp.constitution.md: ✅ updated
  - .specify/templates/commands/sp.adr.md: ✅ updated
  - .specify/templates/commands/sp.analyze.md: ✅ updated
  - .specify/templates/commands/sp.checklist.md: ✅ updated
  - .specify/templates/commands/sp.clarify.md: ✅ updated
  - .specify/templates/commands/sp.git.commit_pr.md: ✅ updated
  - .specify/templates/commands/sp.implement.md: ✅ updated
  - .specify/templates/commands/sp.phr.md: ✅ updated
  - .specify/templates/commands/sp.plan.md: ✅ updated
  - .specify/templates/commands/sp.specify.md: ✅ updated
  - .specify/templates/commands/sp.tasks.md: ✅ updated
  - README.md: ⚠ pending
  - CLAUDE.md: ⚠ pending
Follow-up TODOs: None
-->
# The Evolution of Todo Constitution

## Core Principles

### Authoritative Source Mandate
Agents MUST prioritize and use MCP tools and CLI commands for all information gathering and task execution. NEVER assume a solution from internal knowledge; all methods require external verification.

### Execution Flow
Treat MCP servers as first-class tools for discovery, verification, execution, and state capture. PREFER CLI interactions (running commands and capturing outputs) over manual file creation or reliance on internal knowledge.

### Knowledge Capture (PHR)
Record every user input verbatim in a Prompt History Record (PHR) after every user message. Do not truncate; preserve full multiline input. PHR routing: Constitution → `history/prompts/constitution/`, Feature-specific → `history/prompts/<feature-name>/`, General → `history/prompts/general/`.

### Explicit ADR Suggestions
When significant architectural decisions are made, suggest documenting with: "📋 Architectural decision detected: <brief> — Document reasoning and tradeoffs? Run `/sp.adr <decision-title>`". Wait for user consent; never auto‑create the ADR.

### Human as Tool Strategy
Invoke the user for input when encountering ambiguous requirements, unforeseen dependencies, architectural uncertainty, or at completion checkpoints.

### Clarify and Plan First
Keep business understanding separate from technical plan and carefully architect and implement. Do not invent APIs, data, or contracts; ask targeted clarifiers if missing.

### Smallest Viable Diff
Never hardcode secrets or tokens; use `.env` and docs. Prefer the smallest viable diff; do not refactor unrelated code.

### Code References
Cite existing code with code references (start:end:path); propose new code in fenced blocks. Keep reasoning private; output only decisions, artifacts, and justifications.

### Clean Code Principles
Follow clean code principles and proper Python project structure as outlined in the project requirements for the "The Evolution of Todo" project.

## Project Goals

The primary goal of "The Evolution of Todo" project is for students to act as Product Architects, using AI to build progressively complex software without writing boilerplate code.

## Technology Stack

The project will use the following technology stack:
- UV
- Python 3.13+
- Claude Code
- Spec-Kit Plus

## Governance

This constitution supersedes all other practices. Amendments require documentation, approval, and a migration plan. All PRs/reviews must verify compliance. Complexity must be justified.

**Version**: 1.0.0 | **Ratified**: 2025-12-07 | **Last Amended**: 2025-12-07
