# Setup — Development Protocol v1.3 (English)

[Home](../README.md) · [Français](SETUP.fr.md) · [Protocol](../protocol/DEVELOPMENT_PROTOCOL.en.md) · [Starter prompt](../protocol/START_PROMPT.en.md)

## 1. Choose your tier

- **Lite:** script, small tool or prototype. A short roadmap, acceptance note and focused real tests; no mandatory BAT suite, full spec or F9.
- **Standard:** web app, library, API or desktop app. Core docs, automated tests and packaged/staged checks.
- **Full:** complete commercial game/product. Ten-field milestone specs, one-click launcher, F9 controls, commercial asset registry and native checks.

Discuss an upgrade only when the project grows. Never use a tier to waive privacy, approval, validation or security.

## 2. Add the single file

Download the [English Markdown file from the v1.3.0 release](https://github.com/w0uFF/AI-Development-Protocol/releases/download/v1.3.0/DEVELOPMENT_PROTOCOL.en.md) to use the published version.

### ChatGPT Projects / Claude Projects

Create or open the intended Project. Add the one Markdown file to project sources/knowledge; where offered, add project instructions telling the assistant to read the protocol and the repository AGENTS.md before changing anything. Start a conversation in that Project with the starter prompt. Files and instructions may not follow you to other conversations; verify accessibility.

### Autonomous / asynchronous agents (e.g. OpenAI Dot)

Provide access to the protocol and specific repository. Specify the tier, owner decisions and scope. Authorize only required tools, runners and destinations. Ask for proactive updates only at verified milestones, failures and real blockers. Inspect results before approving an external or public action. Availability of background execution and notifications depends on the client.

### CLI / IDE coding agents (Codex, Cursor, Claude Code, etc.)

Place the protocol in a suitable project-local location, reference it from AGENTS.md or the client's supported repository instruction mechanism, and start in the correct checkout. Follow project-specific rules, approvals and scoped permissions. Never assume the file authorizes new access, credentials, hosted CI, or a release. Use native test commands and exact package/staging checks.

### Plain turn-based chat

Attach the protocol and paste the starter prompt. Get a concise end-of-turn status and copyable continuation when meaningful work remains. Do not expect unsolicited notifications or unattended work; those require a supported background workflow. Reattach context in a new chat when necessary.

## 3. Start and keep it current

Discovery and Roadmap approval precede separate Specification approval (an acceptance note in Lite), then implementation. Keep approved artifacts and test evidence in the repo. Where supported, use a real Continue action; otherwise copy the next prompt. Continue is neither approval nor proof of a passed test. The protocol is a workflow, not a permission grant or guarantee that any tool/UI is available.

Looking for the original everyday workflow? See the [Old Version](../legacy/v1.0.0/README.md).
