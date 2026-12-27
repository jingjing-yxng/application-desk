# Opportunity Coach

For application work, read [the skill](skills/opportunity-coach/SKILL.md) and follow it. Relative links within that document start in its own directory. Use the current model's available tools. If the user just wants to develop or test the skill itself, use fictional fixtures and leave private applicant material alone.

In this checkout, the user's optional local profile is at `private/applicant.md`. It may be hidden by Git-aware search. Read that exact path only for the owner's application. For someone else use their supplied materials in isolation. Write requested personal files under `private/`. Never commit them. Do not print sensitive source text in logs. Before any authorized push, inspect the staged files for personal content.

Keep workflow changes in the skill, so the same instructions work across models. Run `python3 -B tests/smoke.py` after changes. No remote calls are needed for tests.
