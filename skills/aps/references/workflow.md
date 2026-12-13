# AppStudio workflow

## 1. Idea and strategy

Run the dependency check before research, delegation, or drafting the brief. If Agent Reach is missing or unavailable, stop and ask the user to install it or authorize setup. Resume after a successful check, or after the user explicitly waives Agent Reach for this phase and you record and recheck the waiver. In the latter case disclose the waiver and evidence limitations in the brief.

Delegate to product-discovery. Use Agent Reach to find alternatives and observed problems. Ask only material follow-up questions. When the user skips a discovery question, use the approved research route to look for evidence and label remaining assumptions. Never invent user observations.

Use the [Phase 1 brief template](phase-1-brief.md) in both planning modes. Keep all five sections: Idea, Research, Validation, Counterargument, and Strategy. In Brief mode, Discovery focuses on the evidence and assumptions most likely to change the decision. Strategy turns that work into one concise brief for a single approval. In Standard mode, compare viable directions and evidence, wait for the user's choice, then ask Strategy to draft an expanded brief. MVP covers the flows needed to test a material assumption. Full scope includes all features approved for the first release.

Review the brief against the template before asking for approval. If research is inconclusive, say what remains unknown and make the next test actionable. If the strongest objection changes the recommendation, update Strategy accordingly. Store the brief separately from draft changes. With explicit approval and a passing dependency check, use record 1 --host HOST --artifact LOCAL_BRIEF_MD --approved --platforms ios android, selecting actual platforms. Keep the template's hidden heading markers when translating. For a revision affecting just one platform, use --platform to preserve the other platform's approvals.

## 2. Design

Delegate to ux-designer. Use stable screen IDs and the [screen contract](screen-contract.md). Use wireframe-first for structure, UI UX Pro Max for visual design and Taste Skill for appropriate finishing. Use its browser check on applicable web previews and native conventions for mobile app screens. Follow the [image policy](image-policy.md) throughout.

After the wireframe, ask the user to choose **Continue in AppStudio** or **Design in Figma**.

- **AppStudio:** record design studio --wireframe WIRE_REFERENCE. Finish the design and ask for approval. Call record 2 --artifact APPROVED_PACKAGE --approved.
- **Figma:** write design-handoff.md with goal, users, approved scope, flow, wireframe links, screen IDs, states, interactions, platform variants, image placeholders, accessibility and acceptance criteria. Call design figma --wireframe WIRE_REFERENCE --handoff HANDOFF and present the handoff. Wait for the Figma link. Call figma URL with optional --platform when it arrives. Inspect the relevant design through available authorized Figma access or supplied exports. Produce a mapping of each screen ID to approved frame URL or named export, platform, states, layout, tokens/assets, accessibility and relevant gaps. After user approval, call record 2 --artifact APPROVED_MAPPING --approved. Use --platform on platform-specific revisions.

Approved Figma frames govern visual UI, while the approved brief governs behavior and scope. Resolve contradictions or inaccessible frames before building affected screens. No Figma editing permissions are needed for a manual handoff.

## 3. Coding

Delegate separately to ios-engineer and android-engineer for approved platforms. Give both the same brief revision, acceptance criteria and approved design mapping, with platform-specific differences. The pinned integration in each code repo can be claude, codex or agy and is independent of the coordinating host. Reuse existing configuration. On first setup inspect installed Specify help and select the correct integration. Check Git state and avoid merging generated configurations over user files. For incompatible host changes keep the current integration and report the required host as a blocker if it cannot be used.

In the native repository, identify the exact Spec Kit feature directory. Use Specify, Plan, Tasks and Implement, with Analyze/Converge when available. Amend affected artifacts before implementing scope revisions. Record configure-code --platform PLATFORM --repo REPO --integration HOST --feature specs/FEATURE. Load native-screen-implementation for UI, swiftui-expert-skill for SwiftUI, and edge-to-edge or adaptive for matching Android work. Deliver the spec, plan, tasks, change link, build ID and test evidence. Record with record 3 --platform PLATFORM --artifact DELIVERY_PACKET --build ID.

## 4. QA and release

Keep QA, listing and release separate. The growth-marketer creates app-marketing-context.md from the brief and drafts the launch and listing with app-launch and metadata-optimization. Record with record 4 --kind listing --artifact LISTING.

Run qa-reviewer in a separate session from coding. Verify the exact build and acceptance criteria. Use existing tests, or Maestro for a needed UI end-to-end flow when there is no runner. A supplied external build is acceptable when its provenance and acceptance criteria are clear. Check it with run 4 --role qa --platform PLATFORM --build ID. Record passing QA with record 4 --kind qa --platform PLATFORM --build ID --artifact REPORT. Record failed tests in status.md and route code changes through Spec Kit.

The release-owner ties QA, listing, disclosures, rollout and rollback to the candidate. Check Google Play with play-policy-insights when relevant. Only after the user approves this exact candidate, use record 4 --kind release --platform PLATFORM --build ID --artifact RELEASE_PACKET --approved. Publishing requires explicit authorization. Record actual publication with record 4 --kind published --platform PLATFORM --build ID --artifact PUBLISHED_REFERENCE --approved.

## 5. Growth

Use growth-marketer and growth-experiments. Look at actual app data and identify one experiment with a baseline, primary metric, guardrail, window and stop rule. Report insufficient data as such. Use record 5 --artifact EXPERIMENT for the decision artifact.

## Books

Read the assigned sections and use the books as methods. Evidence and assumptions about the app belong in the project artifacts.
