# Public Skills

A portable collection of AI-agent skills, practical engineering playbooks, and public upstream references. The library is intended for coding assistants and other agents that can read Markdown instructions. It does not install tools or alter model training.

## Get started

- [Working instructions](AGENTS.md) — how to approach, implement, verify and hand off a task.
- [Application development playbook](playbooks/app-development.md) — from an actual user flow to a tested release artifact.
- [Skill index](SKILLS.md) — 51 skill entrypoints covering design, engineering, game development, marketing, writing and media.
- [Public upstream catalog](references/CATALOG.md) — maintained source links for additional tools and skill packs.
- [Source and license notes](SOURCES.md) — attribution and scope.

### Use a skill

Ask your coding assistant to read `AGENTS.md` and the relevant `SKILL.md` files. Keep each skill folder and its supporting references together, and adapt the instructions to the tools and permissions actually available. For example:

> Read AGENTS.md and the relevant application development, UI design and performance skills. Implement the requested feature in the existing project and verify it through the real user journey. Report the checks and any limitations.

Only load skills that apply; more context is not automatically better. Treat external code and scripts as untrusted until reviewed. Never include secrets or personal information in fixtures, screenshots or reports.

## Scope

This is a curated public library, not a backup. It includes reusable text guidance, selected MIT-licensed packages with their notices, a procedural wallpaper example, and links to additional upstream material. Private project histories, device-specific configuration, account data, caches, credentials, media recordings, signing material and bulky binary assets are not included. Examples are synthetic. Some references require tools or packages available separately.

New contributions should be portable, documented, license-compatible and privacy-safe. See [CONTRIBUTING.md](CONTRIBUTING.md).
