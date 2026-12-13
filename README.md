# AppStudio

AppStudio is an agent plugin for taking a mobile product from a raw idea to research, design, Spec Kit implementation, release, and growth. The same project can be resumed across Claude Code, Codex, and Google Antigravity. Plugin source and bundled references are English; each project selects its conversation and document language.

## Install

Install from the [AppStudio GitHub repository](https://github.com/tudv-konnichiwa/AppStudio). Use the copy icon in the upper-right corner of a code block.

### Claude Code

Run in your terminal:

```bash
claude plugin marketplace add tudv-konnichiwa/AppStudio
claude plugin install appstudio@appstudio
```

Open your project workspace in Claude Code and start in chat:

```text
/appstudio:aps init
```

### Codex

Run in your terminal:

```bash
codex plugin marketplace add tudv-konnichiwa/AppStudio
codex plugin add appstudio@appstudio
```

You can also select AppStudio in the desktop Plugins Directory after adding the marketplace. Open your project workspace in Codex and start in chat:

```text
$aps init
```

Codex may need a new workspace session to discover the project agents registered by the first init.

### Google Antigravity

Run in your terminal:

```bash
agy plugin install https://github.com/tudv-konnichiwa/AppStudio
```

Open your project workspace in Antigravity and start in chat:

```text
/aps init
```

### Test from a local checkout

Use `claude --plugin-dir /path/to/AppStudio`, add the checkout with `codex plugin marketplace add /path/to/AppStudio`, or run `agy plugin install /path/to/AppStudio`. Start the skill from the workspace where you want project data to be stored.

AppStudio needs Python 3.9 or newer. Project skills are checked as needed. Missing external skills use the Skills CLI and the project's lockfile. Public discovery uses Agent Reach 1.6.2, installed from the upstream GitHub release with uv; its setup can affect your local tool profile. Coding uses GitHub Spec Kit in each native code repository. AppStudio uses existing Figma access or an export supplied by you.

A missing required dependency pauses the phase before work starts. Install it and rerun the check, or explicitly ask to skip that named dependency for the current phase. AppStudio records the exception. Skipping a discovery question leaves the dependency check in effect.

## Commands

Replace `aps` with the host-specific skill invocation shown above.

- **aps init** — set up the workspace and choose the project language, Brief or Standard planning, and MVP or Full agreed scope.
- **aps status** — show phase, approvals, blockers and artifact links.
- **aps next** — resume the next applicable step or explain what is missing.
- **aps run 1–5** — choose a phase explicitly when the required inputs are available.
- **aps update 1–5 [change]** — reopen a phase as a draft and track downstream changes when a revision is approved.

Both planning modes cover **Idea, Research, Validation, Counterargument, and Strategy**. Brief mode keeps the research focused and the write-up concise. Standard mode compares directions in more depth before asking you to select one.

After wireframing, continue design in AppStudio or request a Markdown handoff for manual Figma design. For Figma, return the approved frame links with `aps update 2 <Figma URL>`. AppStudio checks the mapping before handing it to Spec Kit in iOS and Android. A coordinator can move between hosts while the coding integration stays pinned separately for each native repository.

State and documents live under `.appstudio/projects/<project-id>/` in the target workspace. Project metadata and approvals are stored in `project.json`. The approved brief, handoffs and status Markdown are created in the project language. The app's UI language is a separate brief decision.

## Validate the plugin

From the repository root run `claude plugin validate --strict .`, `agy plugin validate .`, and review the AppStudio entry with `codex plugin list` after adding the local marketplace. The Antigravity validator can report expected notices about manifests and contributor instructions belonging to other hosts. For a runtime smoke check, run `python3 -m unittest discover -s tests`.

For a live smoke test, use a disposable workspace and start the skill through the host's chat command. The first invocation should ask for the idea, document language, planning mode, and release scope without starting discovery. Claude Code needs an authenticated CLI session. For Antigravity headless testing, allow only the exact AppStudio bootstrap command in the temporary session settings. If Codex protects the workspace's agent configuration, use the host's scoped approval for those files in that workspace.
