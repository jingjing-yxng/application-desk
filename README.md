# Opportunity Coach

Turn an event link and evidence of your work into a focused application. Use the same files in T3 Code, Codex or another assistant that can read Markdown. The skill is a set of instructions, with no model-specific API or service to run.

## Start a session

Open the checkout as a project. Paste this into your model, replacing the brackets.

> Read AGENTS.md and use Opportunity Coach for [event URL] as a [role]. Review my recent work and the evidence about past selections. Recommend the strongest angle and what to leave out. Map the prompts before writing. Score each answer out of 10, interview me about the weakest parts, and revise the full set after I answer. Follow the organizer's application rules.

If you have an existing draft, ask for a review first. For a speaker proposal, provide the intended audience and any session length. If you have only a link, the assistant can start there and request missing evidence. Access to browsers, personal files and connectors depends on your model and permissions.

## Give it your background once

1. Work in a personal checkout. Copy [the optional template](skills/opportunity-coach/assets/applicant-template.md) to `private/applicant.md`, or ask your model to build that file from a résumé, selected work and your corrections. Leave unknown fields blank.
2. Keep application-specific work in a separate directory such as `private/repair-week/`. To switch models, ask the first model to save a short `handoff.md` there with the sources, constraints, approved framing, open questions and latest version. Tell the next model to read that file. Do not use one person's profile for someone else.
3. Git ignores these local files. They stay on this machine and do not appear on a fresh clone or separate worktree. Check the directory before switching. Git exclusions do not prevent a model from reading data. Choose what to share with each provider and avoid sensitive third-party details.

## How it works

[SKILL.md](skills/opportunity-coach/SKILL.md) is the single source of workflow instructions. [Research](skills/opportunity-coach/references/research.md) distinguishes official criteria from evidence about past participants. [Review](skills/opportunity-coach/references/review.md) explains the interview, scoring and response formats. The 9/10 target measures editorial quality. It cannot predict admission.

For example, if someone says they hope to learn from a panel, a useful follow-up asks which decision at work could change after that conversation. A convincing answer might identify an unresolved decision, a stakeholder the applicant hasn't heard from, and what they would do with the information. Nothing is submitted automatically.

## Use only the skill

Copy the entire [opportunity-coach directory](skills/opportunity-coach/SKILL.md) containing SKILL.md, agents, references, assets and scripts into your assistant's skill directory. Alternatively, point the assistant at SKILL.md directly. In a standalone setup explicitly point it at your personal profile outside the distribution. For models with no filesystem, supply the skill and the relevant reference documents along with selected applicant evidence.

## Optional local checks

With Python 3.9 or newer, run these from the repo root. The measurement tool reads only the response body from standard input. Exit codes are 0 for within limit, 1 for over limit and 2 for invalid input.

```sh
python3 -B tests/smoke.py
python3 skills/opportunity-coach/scripts/measure.py --limit 200 < private/essay.txt
python3 skills/opportunity-coach/scripts/measure.py --unit seconds --limit 60 --wpm 125 < private/video.txt
```

Counts use whitespace-separated words and Unicode characters including internal spaces. Speaking times exclude pauses. Verify exact form counts and recordings before submission.

To compare model behavior, try the [fictional interview scenarios](tests/scenarios.md) in separate chats.
