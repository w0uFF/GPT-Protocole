<div align="center">

# AI Development Protocol

**Structured AI development workflow — From DrunkGPT to GigaChadGPT.**

**v1.3.0 · [MIT License](LICENSE) · English / Français**

[**English protocol**](protocol/DEVELOPMENT_PROTOCOL.en.md) · [**Protocole français**](protocol/DEVELOPMENT_PROTOCOL.fr.md)

[Download v1.3.0 (EN)](https://github.com/w0uFF/AI-Development-Protocol/releases/download/v1.3.0/DEVELOPMENT_PROTOCOL.en.md) · [Télécharger v1.3.0 (FR)](https://github.com/w0uFF/AI-Development-Protocol/releases/download/v1.3.0/DEVELOPMENT_PROTOCOL.fr.md)

Use the release downloads for a fixed copy, or open either source file to read the current edition.

</div>

AI Development Protocol is a single-file workflow for AI-assisted software development. It defines what to agree on before implementation, how to verify changes, and when a project is ready for release. It works with scripts, applications and commercial games without requiring a specific AI provider or toolchain.

## Quick start

Choose **one** installation method. Both use the same protocol and support all three project tiers.

### Recommended: Agent Skill (if supported)

If your AI application or coding agent supports the open [Agent Skills standard](https://agentskills.io/), install the [AI Development Protocol skill](skills/ai-development-protocol/SKILL.md). It requires a client that can discover and load local skills, including their bundled reference files. Codex, Claude Code and Gemini CLI are examples; check your client's supported installation method and version.

1. Download the repository ZIP from GitHub using **Code → Download ZIP**, then extract the complete `skills/ai-development-protocol/` folder.
2. Install it in the appropriate skills directory for your client, as described in the [English setup guide](docs/SETUP.en.md) or [guide français](docs/SETUP.fr.md).
3. Activate the skill and describe your project. The assistant recommends the appropriate tier during Discovery.

### Alternative: single Markdown file (works without skills)

If your client does not support Agent Skills, or you prefer a plain chat or Project, download **one Markdown file** in English or French using the links above. Attach it to your ChatGPT Project, Claude Project, or coding agent's workspace, then use the [English starter prompt](protocol/START_PROMPT.en.md) or [prompt français](protocol/START_PROMPT.fr.md).

**No additional setup or tier-specific download is required for the Markdown method.** Do not install both methods. Neither method requires a paid service, MCP server or specific AI model. The assistant applies the relevant requirements based on your project's scope.

[Detailed English setup guide](docs/SETUP.en.md) · [Guide d'installation français](docs/SETUP.fr.md)

## How the assistant adapts to your project

You do not need to prepare any of the documents, scripts or tests listed below. Once you activate the skill or share the Markdown file and describe your project, the assistant recommends a tier and creates or updates the relevant material as development progresses.

| Tier | Typical project | What the assistant applies |
| --- | --- | --- |
| Lite | Scripts, prototypes, small tools | AGENTS.md, short Roadmap, compact acceptance note, focused real tests |
| Standard | Web apps, libraries, APIs, desktop software | Core docs, automated integration/regression tests, actual staging or packaged check |
| Full / Commercial Game or Product | Complete games and commercial products | Complete workflow, ten-field scene specs, one-click test launcher, F9 live tuning, license registry, fresh-eyes QA |

The assistant recommends the smallest suitable tier at Discovery and confirms it with you. If the project grows, you can increase the tier without replacing the protocol. All three share the same approval, safety and verification principles.

## Core workflow

- **Five stages:** Discovery → approved Roadmap → separately approved Specification → Implementation → Release readiness.
- **CI cost control:** avoid unnecessary hosted-runner usage and Actions Artifacts. Public open-source projects may use standard hosted CI with explicit approval; self-hosted runners are optional.
- **One-click testing:** stable launcher, SHA-256 verification, verified deltas, isolated test scenarios and rollback.
- **F9 live tuning:** developer-only, typed bounded controls and versioned tuning profiles, removed from production.
- **Two-attempt reset:** one code/config change plus rebuild/test per attempt; stop blind retries after two failures.
- **Input-release invariant:** never drop release/cancel for an already active input, even during menus, IME or focus changes.
- **Secret hygiene:** treat external content as untrusted; check .gitignore and accidental secrets before pushing.
- **Commercial rights:** verify provenance and redistribution permissions; keep a credits/license registry.
- **Fresh-eyes QA:** actual runtime and exact package/staging verification, honest limitations, and a concrete continuation.

## Limitations

This is a set of instructions, not a software agent, browser extension, CI provider or guarantee of results. It cannot grant permissions, create reliable persistent memory, guarantee interactive buttons or make a turn-based chat work unattended. Behavior depends on the client, tools, context, model and applicable policies. Review actual changes and approvals before public release.

## Legacy release (v1.0.0)

The original 13-file **ChatGPT General Protocol** remains available for everyday non-technical tasks (writing, learning, personal planning) and users who prefer the modular pack. Its original tags and ZIPs are preserved; the previous repository URLs redirect to this repository.

- [Old version archive](legacy/v1.0.0/README.md)
- [English ZIP](https://github.com/w0uFF/AI-Development-Protocol/releases/download/ENv1.0.0/GPT-Protocol-EN.zip) · [English guide](legacy/v1.0.0/docs/README.en.md) · [English release](https://github.com/w0uFF/AI-Development-Protocol/releases/tag/ENv1.0.0)
- [French ZIP](https://github.com/w0uFF/AI-Development-Protocol/releases/download/v1.0.0/GPT-Protocol-FR.zip) · [Guide français](legacy/v1.0.0/docs/README.fr.md) · [French release](https://github.com/w0uFF/AI-Development-Protocol/releases/tag/v1.0.0)
- [YouTube installation and usage tutorial](https://www.youtube.com/watch?v=coU8KSVffeQ) — demonstrates **v1.0.0**, not v1.3.

## Project

[MIT License](LICENSE) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md)

Independent, unofficial project; not affiliated with OpenAI, Anthropic, or any coding-agent vendor.
