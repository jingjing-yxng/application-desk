# Application Desk

A skill that helps you apply to colleges, graduate programs, scholarships, conferences, panels and fellowships. Give your AI assistant the link to what you're applying for. It asks for your résumé and links, researches what the selectors want, interviews you about the gaps, then scores your answers and helps you revise them. It never submits anything for you.

## Install

**Claude Code**

```sh
git clone https://github.com/jingjing-yxng/application-desk.git
mkdir -p ~/.claude/skills
cp -r application-desk/skills/application-desk ~/.claude/skills/
```

**Codex**

```sh
git clone https://github.com/jingjing-yxng/application-desk.git
mkdir -p ~/.codex/skills
cp -r application-desk/skills/application-desk ~/.codex/skills/
```

Start a new session and ask in plain language:

> Help me apply to [school, program or event]. Here's the link.

**Without installing.** Open the cloned folder in T3 Code, Codex or another assistant that reads Markdown, and say:

> Read AGENTS.md and help me apply to [school, program or event]. Here's the link.

## What happens first

**First application.** The assistant asks for missing sources in one short message. For a conference it might ask for your latest résumé, LinkedIn and relevant GitHub or portfolio. For college it starts with your school list, entry year, studies and activities. For graduate study it asks about your degree, CV and academic or professional direction. Send whatever you have. A few rough notes are fine.

**Next application.** When the assistant has the links from your previous conversation or private memory, it reuses them and asks only what may have changed. A typical check is “Is your résumé still current? Does GitHub reflect your latest projects?” If you already supplied the updates, it goes straight to work.

There is no applicant database or personal setup file. A new session, even with the same model, may lack earlier messages or attachments. Stay in the same chat to preserve context, or ask the host to remember stable links if it supports private memory. In a fresh chat the assistant requests only the missing information. A different applicant should start a separate conversation.

## Choose your path

| Application | What the assistant works through |
|---|---|
| [First-year and Common App](skills/application-desk/references/undergraduate.md) | School list, shared essay, supplements, activity descriptions, honors, course history, recommendations and interviews |
| [Transfer or returning student](skills/application-desk/references/undergraduate.md) | Enrollment history, route eligibility, credits, prerequisites, reasons for changing schools and program fit |
| [Master's, MBA and professional programs](skills/application-desk/references/graduate.md) | Readiness, career goals, statement of purpose, personal history, CV, work samples, references and interviews |
| [PhD and research degrees](skills/application-desk/references/graduate.md) | Research direction, prior contributions, faculty and supervisor fit, proposal, methods, funding and outreach rules |
| [Scholarships and admissions planning](skills/application-desk/references/admissions.md) | School comparison, funding, timing, supporting documents and a final check for each recipient |
| [Conferences, panels and fellowships](skills/application-desk/references/research.md) | Selection criteria, previous cohorts, professional work, distinct contributions, pitches and video scripts |

For multi-school work, ask for a table of requirements, deadlines, sources and next steps. The assistant distinguishes shared writing from each destination's requirements. It checks current authorship rules before drafting. It can give feedback or interview you when the writing must be yours.

## Sample requests

> I’m applying to four colleges through Common App. Map what they share and what each one asks for separately. Interview me about gaps before we work on my essays.

> Compare these two master's programs and this PhD. Check prerequisites, faculty availability and funding deadlines. Tell me what I need to verify before contacting anyone.

> Review my existing panel proposal. Show me what is missing, ask for the strongest example and give me the full revised set once I answer.

[The review guide](skills/application-desk/references/review.md) sets a 9/10 editorial target for substantive responses. Scores measure the writing. They cannot predict admission or clear a missing requirement.

## Use with other models

Point a model at [SKILL.md](skills/application-desk/SKILL.md) or copy the entire `skills/application-desk/` directory into a supported skills directory. Where supported, invoke `$application-desk`. If the model cannot open files, provide the skill and the relevant guides in the chat. Browser access, memory and connectors depend on the host.

Nothing is submitted automatically. If you request saved drafts, use a private location such as `private/event-name/`. Git ignores this folder. Anyone with filesystem access may still read it.

## Local checks

With Python 3.9 or newer, run these from the repo root. The measurement tool reads only the response body from standard input. Exit codes are 0 for within limit, 1 for over limit and 2 for invalid input.

```sh
python3 -B tests/smoke.py
python3 skills/application-desk/scripts/measure.py --limit 200 < private/essay.txt
python3 skills/application-desk/scripts/measure.py --unit characters --limit 150 < private/activity.txt
python3 skills/application-desk/scripts/measure.py --unit seconds --limit 60 --wpm 125 < private/video.txt
```

Counts use whitespace-separated words and Unicode characters including internal spaces. Speaking times exclude pauses. Verify exact form counts and recordings before submission.

To compare model behavior, try the [fictional interview scenarios](tests/scenarios.md) in separate chats.

## License

[MIT](LICENSE)
