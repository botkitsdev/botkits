---
name: botkits-agent-text-audit
description: >-
  Use this when you audit AGENTS.md, skills, cursor rules or architecture
  docs, or ask what instruction text earns its context window.
  It inventories claims, turns enforceable rules into lints or tests,
  and runs a blinded ablation before any text is kept. It does not
  delete files until you approve.
license: MIT
---
# Agent text audit

Agent-facing markdown can repeat what the code already enforces, or sit in the prompt and never help. This skill walks a repo's instruction files, moves what a machine can check into lints or tests, and keeps only the text that beats a smaller set on an eval you register first.

Based on a prompt by @poteto: https://x.com/poteto/status/2128595523787431957

## When to use it

- "Audit the agent text in this repo"
- "What in AGENTS.md can become a lint?"
- "Run an ablation on our skills"
- "Does this instruction earn its context window?"
- "Replace prose with tests"

For a version bump of one skill, or a model switch, use [botkits-skill-upgrade-check](../../bots/botkits-skill-upgrade-check/) instead.

## 1. Inventory

List every agent-facing file: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, Cursor rules, skill `SKILL.md` files, and architecture or spec markdown that agents are told to load. For each file, record the path and the size in bytes.

Then split every claim in those files into one of three buckets:

| Bucket | Meaning | Next step |
| --- | --- | --- |
| Restates code or types | The same fact already lives in types, schemas, or running code | Mark for removal |
| Machine-checkable | A linter, compiler, typed API, or test can catch it | Write that check, then mark the prose for removal |
| Judgment call | A human or model has to decide; no check can catch it | Keep only if the wording is short |

Do not skip a file because it looks official. Root instruction files count.

## 2. Enforce, then cut

Do the checks first, then cut the prose.

1. Add the lints, compiler checks, typed APIs, or tests for every machine-checkable claim.
2. Confirm those checks fail on a broken example and pass on a good one.
3. Propose a shorter root instruction file that keeps only the judgment calls that a check cannot catch.
4. Show the user a list of files and passages to remove. Do not delete or overwrite anything until they approve the list.

## 3. Blinded ablation, before you keep the rest

Do not keep leftover instructions or skills on taste. Run this eval first.

1. Pick 1 or 2 real tasks from this repo. Write an objective rubric and a few stress cases for each.
2. Write the prune rule down before any run. Example: keep the shorter set unless the longer set's median is at least 2 points higher. Do not change the rule after you see scores.
3. Prepare three clean commits that differ only in the instruction text under test:
   - A: the current instructions and skills, in full
   - B: domain instructions only
   - C: a short root file only, with no skills and no extra docs
4. For each condition, run 3 new isolated replicates (9 runs in total). Start each run from a clean tree. Do not reuse a context window.
5. After each run, check the transcript: which instruction files did the agent actually open, and which ones only sat in the system prompt unused?
6. Grade only blinded diffs and built artifacts. Strip branch names, commit SHAs, and notes that would reveal the condition. Use a separate judge model, plus automated probe tests.

## 4. Report, then apply the rule

Return, in this order:

1. The inventory table (file, bytes, claim counts per bucket).
2. The checks you added, and the prose they replace.
3. The pre-registered prune rule.
4. The scorecard: median (and spread) for A, B, and C on each task.
5. Instruction files or skills that were never opened.
6. Where extra text helped, and where it hurt.
7. What the prune rule says to drop, and a deletion list for the user to approve.
8. Recurring failure modes, each turned into a test or a lint, not a new paragraph of instructions.

Apply deletions only after approval. If a later run fails in the same way twice, add a check, not more prose.

## Limits

- It does not delete, rewrite history, or force-push.
- A win on the scorecard is not a safety proof.
- It does not invent tasks that the repo would never run.
- Isolated replicates need a coding agent that can work on a clean commit. Say so if the current environment cannot do that.

## Inspired by

| source | gives | lacks | this skill adds |
| --- | --- | --- | --- |
| [Lauren Tan (@poteto), prompt on X, 3 Dec 2026](https://x.com/poteto/status/2128595523787431957) | A four-step method: sort claims, move machine-checkable rules into checks, run a blinded three-condition eval, then drop text that fails a rule you wrote down first. | A social post, not a skill. No approval step before deletions. No pointer to a one-skill upgrade check. | BotKits skill shape, a user-approval gate before any delete, a link to `botkits-skill-upgrade-check` for a single skill or model change, and a pack slot in `botkits-agent-tooling-coach`. |
