# AI Development Protocol

**Structured AI development workflow — From DrunkGPT to GigaChadGPT.**

[![Protocol v1.3.0](docs/assets/version.svg)](https://github.com/w0uFF/AI-Development-Protocol/releases/tag/v1.3.0) [![MIT License](docs/assets/license.svg)](LICENSE) · [English](protocol/DEVELOPMENT_PROTOCOL.en.md) / [Français](protocol/DEVELOPMENT_PROTOCOL.fr.md)

Build software with AI from an agreed plan to a verified release. A provider-independent workflow for developers using ChatGPT, Claude, Codex, Gemini CLI and other coding agents, from quick scripts to commercial games.

## Get started

Choose **one** method. The assistant applies the same protocol either way.

### Agent Skill · Recommended

For coding agents that support [Agent Skills](https://agentskills.io/). Download, extract, install and activate.

[**Download Skill ZIP**](https://raw.githubusercontent.com/w0uFF/AI-Development-Protocol/main/downloads/AI-Development-Protocol-Skill.zip) · [Install (EN)](docs/SETUP.en.md#recommended-agent-skill) · [Installer (FR)](docs/SETUP.fr.md#recommandé--agent-skill)

### Markdown · No Skills support required

For ChatGPT/Claude Projects, plain chats and other agents. Download one file and attach it.

[**Download English (.md)**](https://github.com/w0uFF/AI-Development-Protocol/releases/download/v1.3.0/DEVELOPMENT_PROTOCOL.en.md) · [**Télécharger français (.md)**](https://github.com/w0uFF/AI-Development-Protocol/releases/download/v1.3.0/DEVELOPMENT_PROTOCOL.fr.md)

**Start with one request:**

> Use AI Development Protocol for this project. Recover any existing decisions, recommend the appropriate tier, and begin with Discovery.

No specific AI model, MCP server, paid service or tier-specific download is required. You do not need to prepare any project documents before starting. The assistant creates them as needed.

[Full setup guide (EN)](docs/SETUP.en.md) · [Guide complet (FR)](docs/SETUP.fr.md) · [Starter prompt (EN)](protocol/START_PROMPT.en.md) · [Prompt (FR)](protocol/START_PROMPT.fr.md)

## How it works

**Discovery → Roadmap approval → Specification approval → Implementation → Release readiness**

| Tier | Example | What the assistant applies |
| --- | --- | --- |
| Lite | Script, prototype, small utility | Short plan, acceptance criteria, focused execution tests |
| Standard | Web app, desktop app, API, library | Core documentation, regression tests, packaged/staged check |
| Full | Commercial game or product | Complete milestone specifications, one-click testing, F9 live tuning, fresh-eyes QA and asset licensing |

The assistant recommends the smallest suitable tier at Discovery, then confirms it with you. Grow into a larger tier without changing protocols.

### Example: an input regression

A menu opens while a player holds a key. The game misses the release event, leaving the player stuck moving. Rather than guessing at fixes, the assistant reproduces the issue in the real runtime, traces the input lifecycle, preserves release events for tracked inputs, and adds a regression test. The changed app is tested in the exact package or staging environment before reporting readiness. This is an illustrative workflow, not a claim about a real project test.

## What the protocol enforces

- **Agreed scope and decisions.** Separate roadmap and specification approvals; preserve existing behavior and rollback.
- **Verified results.** Actual runtime checks and exact deliverables; compilation alone is not acceptance.
- **Root-cause investigation.** Stop blind retries after two failed change-and-test attempts on the same symptom.
- **Safe development.** Input-release invariant, scoped permissions, secret hygiene, clear commits, commercial asset rights.
- **Cost-conscious testing.** Avoid unnecessary hosted CI and artifacts; use isolated authorized runners when needed.
- **Full-tier tooling.** One-click verified test launches, isolated F9 tuning, versioned profiles and fresh-eyes QA.
- **Honest handoffs.** Distinguish verified outcomes, remaining defects, human verification and next actions.

## Compatibility

| Environment | Recommended approach |
| --- | --- |
| Codex, Claude Code, Gemini CLI with local Agent Skills support | [Skill](docs/SETUP.en.md#recommended-agent-skill) |
| ChatGPT Projects, Claude Projects, plain chat | [Markdown](docs/SETUP.en.md#alternative-single-markdown-file) |
| Other CLI/IDE agents or AI apps | Skill if supported; otherwise Markdown |

Installation and automatic discovery depend on the client and version. The protocol is a set of instructions, not a new model, plugin permission, persistent memory service or guarantee of flawless code. It does not grant tool permissions or unattended execution. Always review real results and approve releases separately.

## Project resources

[English protocol](protocol/DEVELOPMENT_PROTOCOL.en.md) · [Protocole français](protocol/DEVELOPMENT_PROTOCOL.fr.md) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [MIT License](LICENSE)

<details>
<summary>Legacy v1.0.0 (original general-purpose protocol)</summary>

The original 13-file ChatGPT General Protocol remains available for everyday non-technical work and users who prefer the modular pack. Its original files, tags and ZIPs remain unchanged.

- [Archive](legacy/v1.0.0/README.md)
- [English ZIP](https://github.com/w0uFF/AI-Development-Protocol/releases/download/ENv1.0.0/GPT-Protocol-EN.zip) · [English guide](legacy/v1.0.0/docs/README.en.md) · [English release](https://github.com/w0uFF/AI-Development-Protocol/releases/tag/ENv1.0.0)
- [French ZIP](https://github.com/w0uFF/AI-Development-Protocol/releases/download/v1.0.0/GPT-Protocol-FR.zip) · [Guide français](legacy/v1.0.0/docs/README.fr.md) · [French release](https://github.com/w0uFF/AI-Development-Protocol/releases/tag/v1.0.0)
- [Original video tutorial](https://www.youtube.com/watch?v=coU8KSVffeQ) (v1.0.0, not v1.3.0)

</details>

Independent project; not affiliated with OpenAI, Anthropic, Google or any coding-agent vendor.
