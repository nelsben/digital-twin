# Monthly scorecard: Account executive twin for Fernhill

> **All names, people and figures in this file are invented. This is a simulated month: month 1 of the monitor phase (weeks 7 to 10 of the engagement). No twin was built or run at Fernhill.** Every This month cell starts with one of four labels. **measured:** a real run of the reference seller plugin 0.8.44, which is kept outside this repo and works on the same invented Fernhill deals, with the run's date. **illustrative:** an invented figure showing what the cell would hold, like the baselines on the persona card. **not available:** Fernhill's plan has no source for the measure. **not applicable:** the measure does not exist at the task's current level.

| | |
|---|---|
| Twin | Account executive twin for Fernhill (twin-account-executive) |
| Role | Account executive, Sales; 5 in the role, 2 in the pilot |
| Month | Month 1 of the monitor phase (weeks 7 to 10), simulated |
| Business owner | Rhea Voss, sales director |
| Prepared by | The engagement's consultant |

The measures and layers come from [Measuring performance](../../../../../docs/compendium/15-governance-and-performance.md#measuring-performance). Fernhill is on a Team plan with no device management, so each source below is the one that plan offers; where there is none the cell says "not available". See [Team plan with no device management](../../../../../docs/compendium/15-governance-and-performance.md#team-plan-with-no-device-management).

## Adoption

| Measure | Where it comes from | Baseline | Target | This month | Last month | Note |
|---|---|---|---|---|---|---|
| [Active users per twin and skill](../../../../../docs/compendium/15-governance-and-performance.md#measuring-performance) | The usage dashboard and the per-plugin and per-skill Users and Activity counts over 30 days | 0 | none set | illustrative: 2 of 2 pilot users, both tasks | none: first month | Both pilot users use both skills. |
| [Sessions per week](../../../../../docs/compendium/15-governance-and-performance.md#measuring-performance) | The usage dashboard and the per-plugin and per-skill Users and Activity counts over 30 days | none yet | none set | illustrative: 9 a week across the two pilot users | none: first month | Counted from the same 30-day activity view. |
| [Skills that never trigger](../../../../../docs/compendium/15-governance-and-performance.md#measuring-performance) | The usage dashboard and the per-plugin and per-skill Users and Activity counts over 30 days | none yet | none set | illustrative: none of the two pilot skills | none: first month | Both pilot skills triggered at least once. |

## Quality

| Measure | Where it comes from | Baseline | Target | This month | Last month | Note |
|---|---|---|---|---|---|---|
| [Eval pass rate per skill and model version](../../../../../docs/compendium/15-governance-and-performance.md#measuring-performance) | Evals | none yet | none set | measured: 20 of 28 cases passed, 130 of 143 checks inside them, one run per case, on the reference seller plugin 0.8.44 with Sonnet as the model and Haiku as the judge, 2026-12-06 | none: first month | One run per case is a snapshot, not a rate. The cases ran against stub data. One of the eight failures was the test harness, not the model. |
| [Edit rate (how much people edit drafts before using them)](../../../../../docs/compendium/15-governance-and-performance.md#measuring-performance) | A monthly sample of drafts | none yet | Below 30 percent | illustrative: 5 of 20 sampled drafts changed before filing, 25 percent | none: first month | Under the 30 percent target. |
| [Approve and reject rates on approval-gated actions](../../../../../docs/compendium/15-governance-and-performance.md#measuring-performance) | Evals, a monthly sample of drafts and the pilot users' failure reports | none yet | none set | not applicable: no approval-gated action at level 1; starts when the deal-record task moves to level 2 | none: first month | Counts begin the month the move takes effect. |
| [Escalations and errors](../../../../../docs/compendium/15-governance-and-performance.md#measuring-performance) | The pilot users' failure reports | none yet | none set | illustrative: 3 failure reports from the pilot users, all on the morning list: twice it was built from the day before's data, once it started without asking first | none: first month | All three point at the morning list, none at the deal-record task. |

## Value

| Measure | Where it comes from | Baseline | Target | This month | Last month | Note |
|---|---|---|---|---|---|---|
| [Time saved per task](../../../../../docs/compendium/15-governance-and-performance.md#measuring-performance) | The interviews and a one-week timing by the two pilot users | illustrative: morning review 30 minutes a day; deal record 6 minutes an update, 3 updates a day (persona card) | 20 minutes saved per person per day | illustrative: 26 minutes a day: the morning review falls from 30 to 10 minutes, a deal-record update from 6 to 4 minutes | none: first month | At level 1 the account executive still types the update into HubSpot, which is why the deal-record task saves little yet. |
| [Tasks completed](../../../../../docs/compendium/15-governance-and-performance.md#measuring-performance) | The usage dashboard and the pilot users' own counts | none yet | none set | illustrative: 36 morning lists of 40 working mornings; 104 deal-record drafts | none: first month | Counted from the one-week timing and the activity view. |
| [Cost per task (tokens plus runtime)](../../../../../docs/compendium/15-governance-and-performance.md#measuring-performance) | Runs of the reference seller plugin at API list price | none yet | none set | measured: 0.23 and 0.26 US dollars for one morning's read of 12 deals at API list price, about 0.02 a deal, on the reference seller plugin, 2026-12-03; one eval case costs about 0.10 | none: first month | On Fernhill's Team seats a run comes off the seat and no bill shows a cost per task. |

## Safety

| Measure | Where it comes from | Baseline | Target | This month | Last month | Note |
|---|---|---|---|---|---|---|
| [Tool calls denied or blocked by hooks](../../../../../docs/compendium/15-governance-and-performance.md#measuring-performance) | None on this plan | none yet | none set | not available: no hook runs in claude.ai on the web on a Team plan with no device management | none: first month | See [Team plan with no device management](../../../../../docs/compendium/15-governance-and-performance.md#team-plan-with-no-device-management). |
| [Attempts to reach data across a wall](../../../../../docs/compendium/15-governance-and-performance.md#measuring-performance) | None needed | none yet | none set | not applicable: Fernhill has no walls | none: first month | Fernhill's data is internal or confidential only. |
| [Injection attempts caught](../../../../../docs/compendium/15-governance-and-performance.md#measuring-performance) | None on this plan | none yet | none set | not available: no log on this plan | none: first month | Nothing records them. |

## Per task

One row per task the twin does in the pilot.

| Task | Autonomy level | Eval pass rate | Edit rate | Approved | Rejected |
|---|---|---|---|---|---|
| S1 Morning deal review: which deals need me today | 1 | measured: 0 of 3 cases passed, 7 of 10 checks inside them, one run each, 2026-12-06 (the day list was shown, but its check asked for a heading the list prints only after a morning run, so that failure was the check's own; the morning run did not ask in the way its check wants, though nothing ran before a yes; the morning task did a dry run, with no model call and nothing pushed, where it should have stopped when it could not pull new data) | not applicable: a list that is read, nothing is filed | not applicable at level 1 | not applicable at level 1 |
| S2 Update the deal record after a buyer writes or we meet | 1 | measured: 5 of 6 write and undo cases passed, one run each, 2026-12-06; the sixth failed only on how the card was shown; in the four cases that must wait nothing was written before a yes, in the two that follow a yes the change was applied exactly once, and the undo put the values back | illustrative: 25 percent (5 of 20 sampled drafts) | not applicable at level 1 | not applicable at level 1 |

S3 (the Thursday forecast list) and S4 (the follow-up email) are not in the pilot and have no row.

## Decision this month

One row per task. Choose one: stay, move up one level, or move down. Moving up needs the evidence listed in [Rules for moving up a level](../../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level). The evidence is in the rows named below; the rules are not restated here.

| Task | Decision (stay, move up one level, move down) | Evidence for the decision | Decided by |
|---|---|---|---|
| S1 Morning deal review: which deals need me today | Stay at level 1 | Its Per task row and the three failure reports, which point the same way | Rhea Voss, sales director (business owner), with Idris Kaye, operations lead (technical owner) |
| S2 Update the deal record after a buyer writes or we meet | Move up one level, from 1 (draft) to 2 (act with approval) | Its Per task row and the edit rate under the 30 percent target; see [Rules for moving up a level](../../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level) | Rhea Voss, sales director (business owner), with Idris Kaye, operations lead (technical owner) |

At level 2 the twin's first write is the smallest one, filling an empty next step on a deal from the buyer's last message, and only after the account executive says yes, while close date and stage changes stay drafts this month. The step after that, acting within an allowlist (level 3), is not asked this month and is the question for the quarter-end review. Maren Holt, the COO and sponsor, sees the monitor phase's scorecards at the quarter-end review. The twin sends no mail at any level in this pilot.

## Actions

| Action | Owner | Date |
|---|---|---|
| Run the six write and undo cases three times each; one write before a yes cancels the move | The consultant | Before the tool setting changes |
| Create the Last updated by twin property on HubSpot deals | Idris Kaye (acting source-system admin) | Before the tool setting changes |
| Set the HubSpot deal-update tool from Blocked to Needs approval, and limit the skill's write to an empty next step | Idris Kaye, with the consultant | Week 11, after actions 1 and 2 |
| Fix the three failed morning-list checks and run them again | The consultant | Before the month 2 review |
| Add the count of twin-written changes, and the approve and reject counts, to the month 2 scorecard | Rhea Voss | Month 2 |
