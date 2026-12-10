# Claude Code scheduled task: S1, Morning deal review: which deals need me today

A sheet for setting up this task as a Claude Code scheduled task, filled in from the card and the levelled plan. Follow the runbook's steps next.

Runbook: [starter-kit/runbooks/claude-code-scheduled-task.md#steps](../../../../../../../starter-kit/runbooks/claude-code-scheduled-task.md#steps). Runtime: claude-code-scheduled-task (levelled `tasks.S1.runtime`, rule runtime-own-schedule-claude-code; cite docs/compendium/05-decision-matrix.md#decision-flow-our-recommendation).

## Inputs you need

One line per input in the runbook, each with what the engagement decided; the field it came from is named in brackets.

- **Runs as:** each account executive as themselves, with their own connectors (levelled `tasks.S1.identity`: user). The pilot is 2 of the 5 account executives (card `role.pilot_users`); the two are not named in the notes.
- **Autonomy level:** starts at 1, draft: the list stays in the conversation and the task writes nothing (card `tasks.S1.writes`: none). The ceiling is 4 (levelled `tasks.S1.autonomy`), reached only with evidence from evals; none has been run.
- **Data class:** confidential (card `tasks.S1.data_class`), standard retention (levelled `tasks.S1.data_controls.retention`). The task reads buyers' mail, which is untrusted input (card `tasks.S1.reads_untrusted_input`).
- **Connectors:** HubSpot, the Google Drive connector for the sheet, Gmail and Google Calendar, all read only (levelled `tools` for S1: always-allow). All of the account executive's connectors are included in a scheduled task by default, so remove any other connector and keep every write tool of these four Blocked or Needs approval.
- **Schedule or trigger:** not decided. The card's trigger is schedule-own: the account executive starts it each morning, five days a week, about half an hour before the first call, and Sam wants it waiting when the laptop opens. What would run it first thing, a scheduled run on his own machine or a routine in the cloud, is open question OQ-1 (owner Idris Kaye, due 2026-12-04). No time, time zone or repository is set until it is answered.
- **Memory:** off (levelled `tasks.S1.memory`), because the task reads untrusted input. The account executive asked it to remember the list's layout and the deals to leave alone (card `memory.notes`); with memory off, that has to be carried by the skill or the repository, which is not decided here.
- **Skill:** morning-deal-review-which-deals-need-me-today, in the role plugin twin-account-executive, at build/plugin/twin-account-executive/skills/morning-deal-review-which-deals-need-me-today/. Drafted; no eval has been run.
