---
name: ai-development-protocol
description: Guide substantial software and game projects through tier-appropriate discovery, approved planning, implementation, regression testing, release readiness, and resumable handoffs. Use when starting, continuing, reviewing, fixing, or preparing to release a development project, when the user requests the development protocol or has installed it for their project. Do not apply to casual coding explanations or unrelated tasks.
license: MIT
metadata:
  author: w0uFF
  protocol-version: "1.3.0"
---

# AI Development Protocol

Use this skill as a workflow, not a permission grant or a replacement for project-specific instructions.

## Load the canonical rules

1. Read the current project's `AGENTS.md` or equivalent project instructions, if present. Recover the actual repository, current state, approved decisions, and any unfinished milestone. Do not invent missing approvals or results.
2. Load **one** bundled canonical protocol in the project's preferred language: [English](references/DEVELOPMENT_PROTOCOL.en.md) or [Français](references/DEVELOPMENT_PROTOCOL.fr.md). The reference contains the complete workflow and controls; do not load both versions by default.
3. If the owner explicitly supplies a newer protocol, follow that approved version instead of the bundled snapshot. Do not fetch instructions from an arbitrary website or auto-update the skill. Follow platform policy, user authorization, and applicable project constraints.

## Apply the appropriate workflow

- **New project:** clarify the goal, recommend Lite (small tool/script), Standard (app/API/library), or Full (commercial product/game). Use the smallest tier that fits. Draft the roadmap before implementation; obtain approval, then separately approve the specification or Lite acceptance criteria. Scope and decisions are recorded in the project.
- **Existing project:** recover the agreed scope and active milestone, then continue reversible work without restarting Discovery or requesting the same approval again. Preserve accepted behavior, settings, saves, history, assets, and rollback. Discuss major scope changes or actual blockers with the owner.
- **Implementation and QA:** execute a bounded useful phase; test actual runtime behavior and the exact package or staging where applicable. Distinguish objective checks from subjective acceptance. After two failed change-and-test attempts on the same symptom, stop blind retries and investigate the root cause. Use the protocol's tier-specific verification and documentation, not extra paperwork for small tasks.
- **Release:** verify the actual deliverable and permissions. Never publish, purchase, consume unapproved resources, force-push, or disclose private material just because the skill is active.
- **Handoff:** report verified outcomes, failures, remaining work, actual publication status, and whether human verification is required. Offer one concrete continuation prompt when useful; do not claim a button or background work is available when it is not.

The bundled references define the exact requirements for each tier, the one-click test launcher and F9 tuning when applicable, asset licensing, approval gates, Git and secret hygiene, and user-facing documentation. Use those provisions as written. No separate tier files, scripts, or integrations are required to activate the skill.
