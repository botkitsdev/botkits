# botkits-agent-text-audit

Audit agent-facing instruction text, turn machine-checkable rules into lints or tests, and run a blinded ablation before any text is kept.

Use this when you want to thin AGENTS.md, skills, cursor rules or architecture docs, and keep only the text that earns its context window.

Based on a prompt by @poteto: https://x.com/poteto/status/2128595523787431957

## Install

```sh
npx skills add botkitsdev/botkits --skill botkits-agent-text-audit
```

To list every skill in the repo: `npx skills add botkitsdev/botkits --list`.

No CLI? Copy this folder into the skills folder your agent uses, and keep `SKILL.md` inside it. Copy the skill folder itself, not the category folder.

## What it does

- Inventories every agent-facing file (path and size in bytes) and sorts each claim: restates code or types, machine-checkable, or a short judgment call.
- Writes lints, compiler checks, typed APIs or tests for the machine-checkable claims, then proposes cuts to the leftover prose.
- Runs a blinded ablation on three instruction sets (full, domain-only, short root file), with 3 isolated replicates each, a prune rule written down before the runs, and a separate judge plus probe tests.
- Returns a scorecard, unused files, and a deletion list. It does not delete or overwrite files until you approve.
- It is not a one-skill upgrade check. Use [botkits-skill-upgrade-check](../../bots/botkits-skill-upgrade-check/) for a version bump or a model switch.

## Before / after (example)

### Before

Your repo has a long `AGENTS.md`, 20 skills, and a set of Cursor rules. Some lines repeat what TypeScript already enforces. Nobody has measured whether the extra text helps.

### After

The inventory marks those repeated lines for removal and adds a lint for them. A blinded eval on two real repo tasks shows the short root file matches the full set, so the prune rule drops the unused skills. You approve the deletion list. This is a made-up example.

## Use it in

- Built in Grok Bot. Not in daily use yet. Not run on a real project yet.
- Installs with `npx skills add` (tested 18 Nov 2026): Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and Grok Build.
- Supports the SKILL.md format (vendor docs): Claude apps (upload), ChatGPT (Business, Enterprise, Edu, Healthcare upload), and the other clients listed at [agentskills.io](https://agentskills.io/clients).
- Other agents that support the Agent Skills format can load it. We have not run it there.
- No direct install yet in ChatGPT dots or Meta Muse. Paste the instructions from [SKILL.md](SKILL.md) into a chat.

The ablation step needs a coding agent that can run tasks on a clean commit. A review-only pass can still do the inventory and the proposed checks.

| Agent | Put this folder here |
| --- | --- |
| Grok Bot | Paste [SKILL.md](SKILL.md) in a 1:1 chat and ask the Bot to save it as a skill. |
| Claude Code | `.claude/skills/botkits-agent-text-audit/` or `~/.claude/skills/botkits-agent-text-audit/` |
| Codex | `.agents/skills/botkits-agent-text-audit/` or `~/.agents/skills/botkits-agent-text-audit/` |
| Cursor | `.agents/skills/botkits-agent-text-audit/` or `.cursor/skills/botkits-agent-text-audit/` |
| Gemini CLI | `.gemini/skills/botkits-agent-text-audit/` or `.agents/skills/botkits-agent-text-audit/` (one folder deep only) |
| GitHub Copilot | `.github/skills/botkits-agent-text-audit/` or `.agents/skills/botkits-agent-text-audit/` |
| Grok Build | `.grok/skills/botkits-agent-text-audit/` or `~/.grok/skills/botkits-agent-text-audit/` |
| Claude apps | Turn on code execution. ZIP this folder and upload in Customize, Skills. |

Install tested is not run tested.

## Links

- [botkits.dev](https://botkits.dev)
- Instructions: [SKILL.md](SKILL.md)
- Inspired by: [Lauren Tan (@poteto), prompt on X, 3 Dec 2026](https://x.com/poteto/status/2128595523787431957)

Based on a prompt by @poteto: https://x.com/poteto/status/2128595523787431957

License: MIT
