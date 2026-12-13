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

Before dispatch, check dependencies with deps PHASE --host HOST, selecting applicable named extras from the [catalog](references/dependencies.json). Add --install for missing skills. For Phase 3 pass --repo REPO and use the pinned integration host. For Phase 4 use --role qa, listing, or release; add --research when public lookup is needed. Agent Reach setup can write to the user tool profile. Add --setup-agent-reach only when actual setup is authorized. Prerequisites that cannot be verified remain blockers. Record other blockers in status.md. The helper coordinates state; actual research, design, Spec Kit, QA, and publishing use the host's tools and explicit approval gates.
