# Setup — Development Protocol v1.3 (English)

[Home](../README.md) · [Français](SETUP.fr.md) · [Protocol](../protocol/DEVELOPMENT_PROTOCOL.en.md) · [Starter prompt](../protocol/START_PROMPT.en.md)

[Watch the quick-start video](https://www.youtube.com/watch?v=GZ_GVixeCqg&t=129s) (English, with captions) for a walkthrough of both installation methods.

## 1. Choose one installation method

### Recommended: Agent Skill

Use the [Agent Skill](../skills/ai-development-protocol/SKILL.md) if your application supports the open [Agent Skills standard](https://agentskills.io/), local skill discovery and bundled Markdown references. The skill is optional and contains the same v1.3.0 protocol in both languages; it loads only the appropriate reference. No MCP server, paid service or model-specific integration is required.

Download the [standalone Skill ZIP](https://raw.githubusercontent.com/w0uFF/AI-Development-Protocol/main/downloads/AI-Development-Protocol-Skill.zip) and extract the complete `ai-development-protocol/` folder. Copy that folder, including `SKILL.md`, `references/` and `LICENSE`, to the location supported by your client:

| Client | Project-local skill location |
| --- | --- |
| [Codex](https://developers.openai.com/codex/skills) | `.agents/skills/ai-development-protocol/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/ai-development-protocol/` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `.agents/skills/ai-development-protocol/` or `.gemini/skills/ai-development-protocol/` |

Activate it explicitly if necessary: `$ai-development-protocol` in Codex, `/ai-development-protocol` in Claude Code, or use your client's skills picker/list (e.g. `/skills list` in Gemini CLI). Ask it to follow the AI Development Protocol and describe your intended project. Desktop/IDE and web capability varies by client and version; verify that your application actually discovers the skill and can read its bundled references. If not, use the Markdown method below. Installing both is unnecessary.

### Alternative: single Markdown file

Download the [English Markdown file from the v1.3.0 release](https://github.com/w0uFF/AI-Development-Protocol/releases/download/v1.3.0/DEVELOPMENT_PROTOCOL.en.md) to use the published version. No support for skills is required. Follow the relevant instructions below.

### ChatGPT Projects / Claude Projects

Create or open the intended Project. Add the one Markdown file to project sources/knowledge; where offered, add project instructions telling the assistant to read the protocol and the repository AGENTS.md before changing anything. Start a conversation in that Project with the starter prompt. Files and instructions may not follow you to other conversations; verify accessibility.

### Autonomous / asynchronous agents (e.g. OpenAI Dot)

Provide access to the protocol and specific repository. Specify the tier, owner decisions and scope. Authorize only required tools, runners and destinations. Ask for proactive updates only at verified milestones, failures and real blockers. Inspect results before approving an external or public action. Availability of background execution and notifications depends on the client.

### CLI / IDE coding agents (Codex, Cursor, Claude Code, etc.)

Place the protocol in a suitable project-local location, reference it from AGENTS.md or the client's supported repository instruction mechanism, and start in the correct checkout. Follow project-specific rules, approvals and scoped permissions. Never assume the file authorizes new access, credentials, hosted CI, or a release. Use native test commands and exact package/staging checks.

### Plain turn-based chat

Attach the protocol and paste the starter prompt. Get a concise end-of-turn status and copyable continuation when meaningful work remains. Do not expect unsolicited notifications or unattended work; those require a supported background workflow. Reattach context in a new chat when necessary.

## 2. Let the assistant recommend a tier

- **Lite:** script, small tool or prototype. A short roadmap, acceptance note and focused real tests; no mandatory BAT suite, full spec or F9.
- **Standard:** web app, library, API or desktop app. Core docs, automated tests and packaged/staged checks.
- **Full:** complete commercial game/product. Ten-field milestone specs, one-click launcher, F9 controls, commercial asset registry and native checks.

The assistant recommends the smallest suitable tier at Discovery; you do not need to prepare tier-specific files. Discuss an upgrade only when the project grows. Never use a tier to waive privacy, approval, validation or security.

## 3. Start and keep it current

Discovery and Roadmap approval precede separate Specification approval (an acceptance note in Lite), then implementation. Keep approved artifacts and test evidence in the repo. Where supported, use a real Continue action; otherwise copy the next prompt. Continue is neither approval nor proof of a passed test. The protocol is a workflow, not a permission grant or guarantee that any tool/UI is available.

## 4. Troubleshooting

- Skill not found? Confirm the exact folder path in the table, keep `SKILL.md` and `references/` together, and restart or refresh the client’s skill list if supported.
- No skills feature? Use the single Markdown method. No additional installer or service is necessary.
- Unsure which tier? Describe the project and let the assistant recommend one at Discovery; you do not need to prepare tier-specific documents.
- Assistant skips a verification step? Ask it to recover the approved scope and show evidence from the actual runtime or exact build before continuing.

Looking for the original everyday workflow? See the [Old Version](../legacy/v1.0.0/README.md).
