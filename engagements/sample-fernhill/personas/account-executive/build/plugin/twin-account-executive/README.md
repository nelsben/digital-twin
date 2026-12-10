# twin-account-executive

The twin for Fernhill's account executives: it keeps the pipeline true, starting with the morning deal review and the update of the deal record. (Card `role.name`: Account executive.)

Scaffolded by the build command; [build.json](../../build.json) lists each skill's task, runtime and status. Version 0.1.0.

## Skills

| Skill | Task | What it does |
|---|---|---|
| [morning-deal-review-which-deals-need-me-today](skills/morning-deal-review-which-deals-need-me-today/SKILL.md) | S1: Morning deal review: which deals need me today | Lists the deals that need the account executive today, each with what changed and the mail or meeting it comes from. Reads only. |
| [update-the-deal-record-after-a-buyer-writes-or-we-meet](skills/update-the-deal-record-after-a-buyer-writes-or-we-meet/SKILL.md) | S2: Update the deal record after a buyer writes or we meet | Drafts the deal's next step, close date and stage from what the buyer said, for the account executive to file. Its write tools are Blocked. |

## Persona

The persona's voice is on the card (`voice`: serves, tone, norms, never, ask before, escalate to) and is carried into each skill's guardrails. The persona files that `starter-kit/templates/role-plugin/twin-your-role/persona/README.md` describes are not built yet.

## Filled in by

Tasks S1 and S2, the pilot tasks. S3 and S4 are not built. No eval has been run, so both skills are drafted and none is evals-passing.
