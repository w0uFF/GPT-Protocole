# Contributing

1. Open a focused issue or pull request explaining the problem, proposed change and practical benefits.
2. Keep the English and French protocols structurally and semantically in sync. Preserve the 15 core rules, three-tier table, numbered sections and ten-field specification unless a deliberate versioned change is approved.
3. Update matching starter prompts and setup guides when behavior changes. Keep legacy contents, pointers and release links intact.
4. Run `python3 tools/check-links.py`, `python3 tools/check-skill.py`, and `python3 tools/package-skill.py --check` from the repository root. If canonical protocol files change in an approved revision, synchronize both Skill references and regenerate the ZIP with `python3 tools/package-skill.py`. Check language parity and license attribution, then review staged changes for accidental secrets or personal data.
5. Provide reproducible verification and note limitations. Use one logical change per commit and a descriptive commit message. Do not publish a release or tag without maintainer approval.

The repository is MIT-licensed; see [LICENSE](LICENSE). Read the [current protocol](protocol/DEVELOPMENT_PROTOCOL.en.md) before proposing a substantial workflow change.

When reporting a problem, include the protocol version, installation method, AI application/agent and reproducible expected versus actual behavior. Never include secret keys, private repository content or personal information.
