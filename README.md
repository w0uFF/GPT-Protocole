# AI Development Protocol

**Get the 80% right. Make the last 20% easier.**

[![Protocol v1.3.0](docs/assets/version.svg)](https://github.com/w0uFF/AI-Development-Protocol/releases/tag/v1.3.0) [![MIT License](docs/assets/license.svg)](LICENSE) [![English protocol](docs/assets/english.svg)](protocol/DEVELOPMENT_PROTOCOL.en.md) [![Protocole français](docs/assets/french.svg)](protocol/DEVELOPMENT_PROTOCOL.fr.md)

Build software with AI from an agreed plan to a verified release, from prototypes to production.

**Works with:**

<p><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/agents/chatgpt-dark.svg"><img src="docs/assets/agents/chatgpt-light.svg" width="20" height="20" alt=""></picture>&nbsp;<b>ChatGPT</b> &nbsp;·&nbsp; <img src="docs/assets/agents/claude.svg" width="20" height="20" alt="">&nbsp;<b>Claude</b> &nbsp;·&nbsp; <img src="docs/assets/agents/codex.svg" width="20" height="20" alt="">&nbsp;<b>Codex</b> &nbsp;·&nbsp; <img src="docs/assets/agents/gemini.svg" width="20" height="20" alt="">&nbsp;<b>Gemini&nbsp;CLI</b> &nbsp;·&nbsp; <img src="docs/assets/agents/other.svg" width="20" height="20" alt="">&nbsp;<b>Other&nbsp;coding&nbsp;agents</b></p>

## Get started

Choose **one** method. The assistant applies the same protocol either way.

- **Agent Skill (recommended):** [Download Skill ZIP](https://raw.githubusercontent.com/w0uFF/AI-Development-Protocol/main/downloads/AI-Development-Protocol-Skill.zip) · for clients that support [Agent Skills](https://agentskills.io/).
- **Standalone Markdown:** [Download EN](https://github.com/w0uFF/AI-Development-Protocol/releases/download/v1.3.0/DEVELOPMENT_PROTOCOL.en.md) · [Télécharger FR](https://github.com/w0uFF/AI-Development-Protocol/releases/download/v1.3.0/DEVELOPMENT_PROTOCOL.fr.md) · works without Skills.

### Which application do you use?

For **Codex, Claude Code or Gemini CLI**, extract the `ai-development-protocol` folder from the Skill ZIP into the corresponding project directory:

- **Codex:** `.agents/skills/` · activate `$ai-development-protocol`.
- **Claude Code:** `.claude/skills/` · activate `/ai-development-protocol`.
- **Gemini CLI:** `.agents/skills/` or `.gemini/skills/` · discover with `/skills list`.

[Skill install guide (EN)](docs/SETUP.en.md#recommended-agent-skill) · [Guide (FR)](docs/SETUP.fr.md#recommandé--agent-skill)

- **ChatGPT Projects / Claude Projects:** attach one Markdown file to project knowledge or sources if Skills are unavailable.
- **Regular chat:** attach the Markdown directly to the conversation.
- **Other AI apps and coding agents:** use the Skill when supported; otherwise attach or reference the Markdown in your workspace.

**Start with one request:**

> Use AI Development Protocol for this project. Recover any existing decisions, recommend the appropriate tier, and begin with Discovery.

No specific AI model, MCP server, paid service or tier-specific download is required. You do not need to prepare any project documents before starting. The assistant creates them as needed.

[Full setup guide (EN)](docs/SETUP.en.md) · [Guide complet (FR)](docs/SETUP.fr.md) · [Starter prompt (EN)](protocol/START_PROMPT.en.md) · [Prompt (FR)](protocol/START_PROMPT.fr.md)

## Video walkthrough

A 3-minute introduction to the protocol, a real regression-test example, and the two installation methods.

<a href="https://www.youtube.com/watch?v=GZ_GVixeCqg"><img src="https://i.ytimg.com/vi/GZ_GVixeCqg/maxresdefault.jpg" alt="Watch AI Development Protocol: I Fixed the Endless AI Coding Loop (Here's How You Can Too)" width="640"></a>

[Watch on YouTube](https://www.youtube.com/watch?v=GZ_GVixeCqg) · 2:57 · English narration and captions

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

## Compatibility and limitations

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

Independent project; not affiliated with OpenAI, Anthropic, Google or any coding-agent vendor. [Platform mark credits](docs/assets/agents/CREDITS.md).
