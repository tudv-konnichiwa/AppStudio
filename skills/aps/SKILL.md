---
name: aps
description: Run mobile project workflows with aps init, status, next, run, and update.
---

# AppStudio

Resolve the installed path of this file and use Python 3.9+ to run its adjacent scripts/aps.py. Pass --workspace and, where needed, --project before the subcommand. Use the workspace the user opened or specified, resolved to its real path. If policy blocks writing the Codex role files there, request the host's normal scoped approval or report the exact blocked path. A bootstrap in a different directory does not initialize the chosen workspace. Read [the workflow](references/workflow.md) and use the host keys codex, claude, and agy.

- **init**: Bootstrap with init --host HOST. Ask for the app idea and project language, then require the user to choose Brief or Standard and MVP or Full agreed scope. Do not research or delegate before both choices. Create the project with init --host HOST --idea IDEA --language LANGUAGE --mode MODE --scope SCOPE, with optional --title and repeatable --platform. When a Codex session does not yet see installed roles, persist the intake before reopening the workspace.
- **status**: Summarize the returned state in the project language. If several projects exist and no ID is specified, ask which project.
- **next** and **run PHASE**: Use the helper result to validate inputs and continue the indicated phase. A build supplied by the user can enter QA after its provenance and acceptance criteria are checked. Listing work may start before a build.
- **update PHASE [change]**: Save a draft. If there is no change, ask what to update. For a Figma URL in Phase 2, call the figma subcommand and inspect the design before asking for approval. Use choices to record an explicitly requested planning mode or scope change and then revise the brief.

Use project.json as workflow state and the approved brief as the product contract. Write brief.md, status.md and design handoffs in the selected project language. The app UI language is a separate product decision. The coordinator is the only project-state writer. Send specialists specific inputs, required skills and book sections, project language, authorized scope and expected outputs. Use native host delegation with the bundled roles. Confirm they are available, and run QA separately from implementation.

In Phase 1, use the [brief template](references/phase-1-brief.md) in either planning mode. Brief mode keeps the research focused and the write-up short. Review that the result still contains Idea, Research, Validation, Counterargument, and Strategy before asking the user for product approval.

Before any phase work, run deps PHASE --host HOST with the applicable extras from the [catalog](references/dependencies.json). Pass the active --host to status, next, run, and record so a blocker from a different host does not pause verified work. For Phase 3 pass --repo REPO and use the pinned integration host. For Phase 4 use --role qa, listing, or release; add --research when public lookup is needed.

Treat ready: false or a failed preflight as a stop. Ask the user to install or approve installing the named dependency and run the check again. Add --install for missing skills and add --setup-agent-reach only when the user authorizes its profile setup. Wait for a successful check before researching, drafting artifacts, asking for product approval, or delegating phase work. A general web search or a draft labeled provisional does not satisfy a failed check. Leave an existing draft as-is while the phase is blocked.

Continue with a missing dependency only if the user explicitly approves skipping that named dependency for this phase. Record it with waive-dependency PHASE NAME --reason REASON and rerun deps. Include the waiver and evidence limitations in the phase output. A request to skip an interview or discovery question is not permission to skip a dependency. Spec Kit remains required for Coding. Record other blockers in status.md.
