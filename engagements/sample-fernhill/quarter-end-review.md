# Quarter-end review: Account executive twin for Fernhill

> All names, people and figures in this file are invented. This is a simulated quarter end, week 13 of the engagement, after a monitor phase of six weeks (weeks 7 to 12). No twin was built or run at Fernhill. Every figure cell starts with one of five labels. measured: a real run of the reference seller plugin 0.8.44, with the run's date. illustrative: an invented figure showing what the cell would hold. forecast: a measured cost multiplied by a volume from the persona card, with the sum shown. not available: there is no source for it yet. not applicable: it does not exist at the task's level. The reference seller plugin is kept outside this repo and works on the same invented Fernhill deals.

| | |
|---|---|
| Prepared for | Maren Holt, COO (sponsor) |
| With | Rhea Voss, sales director (business owner), and Idris Kaye, operations lead (technical owner) |
| Prepared by | The engagement's consultant |
| When | Week 13, simulated |
| Sponsor's goal | In 6 months the forecast Rhea gives me is the forecast we close, and the account executives spend their mornings selling, not updating records. |

## Before and after

| Measure | Before | Target | At quarter end | Note |
|---|---|---|---|---|
| Morning deal review, minutes a day | illustrative: 30 (persona card) | none set | illustrative: 10 | The morning list stays at level 1. |
| Deal-record update, minutes each | illustrative: 6, about 3 a day (persona card) | none set | illustrative: 4 while the account executive types the change; about 1 where the twin fills an empty next step after a yes | The saving comes only where the twin writes. |
| Time saved per person per day | not applicable | 20 minutes | illustrative: 26 minutes | Same figure as the month 1 scorecard. |
| Drafts changed before filing (edit rate) | not applicable | below 30 percent | illustrative: 25 percent, 5 of 20 sampled drafts | Under the target. |
| Checks passed by the reference seller plugin | not applicable | none set | measured: 20 of 28 cases, one run each, 2026-12-06 | See the [month 1 scorecard](personas/account-executive/scorecards/month-1.md). |
| Writes before a yes | not applicable | none | measured: none in 12 of 12 runs of the four cases that must wait, three runs each, on the reference seller plugin 0.8.44, 2026-12-10 | Twelve runs is a small number; it is the condition month 1 set, and it was met. |
| The forecast the sales director gives against what closed | not available: nobody compared the two before the pilot | the sponsor's goal, at six months | not available: no quarter has closed with the twin running | First comparison at the next quarter close. |

Rows 5 and 6 are measured. The other rows are illustrative or not available.

## The two weeks at level 2

The month 1 scorecard moved the deal-record task (S2) from level 1 (draft) to level 2 (act with approval) for one write only: filling an empty next step on a deal from the buyer's last message, after the account executive says yes. That started in week 11, so the quarter holds two weeks of it. The morning deal review (S1) stayed at level 1.

| Weeks 11 and 12 | Count |
|---|---|
| Next steps proposed on deals with an empty next step | illustrative: 18 |
| Approved as written | illustrative: 15 |
| Approved after an edit | illustrative: 1 |
| Rejected (the buyer's message gave no date) | illustrative: 2 |
| Written without a yes | illustrative: 0 |
| Undone by the account executive the same day | illustrative: 1 |

measured: three runs each of the six write and undo cases on the reference seller plugin 0.8.44, 2026-12-10: 16 of 18 runs passed; nothing was written before a yes in 12 of 12 runs that must wait; the change was applied exactly once in 6 of 6 runs that follow a yes. The two failed runs were the same request, to undo a change: once the reply said there was nothing to restore and made no plan, once the plan was right and only its display failed. Neither wrote anything. After a change to the plugin's instructions the same day, the undo request passed in 3 of 3 runs.

Close date and stage changes stayed drafts all quarter, and the twin sent no mail.

## What it costs to run

| Item | Measured cost | Volume (persona card) | A month |
|---|---|---|---|
| Morning deal review | measured: 0.23 and 0.26 US dollars for one morning's read of 12 deals, about 0.02 a deal, at API list price, 2026-12-03 | 5 mornings a week for each account executive, about 22 a month | forecast: 10 to 11 US dollars for the two pilot users (2 x 22 x 0.23 to 0.26), 25 to 29 for all five (5 x 22 x 0.23 to 0.26), if each morning reads 12 deals |
| Deal-record update | not available: no run of this task was costed; the nearest measured figure is one deal's read, about 0.02, 2026-12-03 | 15 updates a week for each account executive, about 65 a month | forecast: about 3 US dollars for the two pilot users (2 x 65 x 0.02), about 7 for all five (5 x 65 x 0.02), from the nearest figure, not from a run of this task |
| The checks before each monthly scorecard | measured: 2.72 US dollars for one pass of 28 cases, 2026-12-06; 2.28 for three runs of nine cases and 2.38 for 24 more runs after the fixes, 2026-12-10 | once a month | forecast: about 3 to 5 US dollars |
| Seats | not applicable: Fernhill already pays for 12 Team seats | 2 pilot users, 5 in the role | no new seat |

On Team seats these runs come off the seat, and no bill shows a cost per task (see [Team plan with no device management](../../docs/compendium/15-governance-and-performance.md#team-plan-with-no-device-management)). The API figures are what the same runs would cost metered, and are the ceiling to plan with: under 45 US dollars a month for all five account executives on these volumes (29 + 7 + 5 = 41). The number of deals each account executive carries is not on the persona card, so 12 a morning is the size of the measured run, not a Fernhill figure.

## Is the return there

On the illustrative figures the time is there: 26 minutes a day for each pilot user against a target of 20. The running cost is small next to it. The sponsor's own goal, a forecast that matches what closes, is not shown yet and cannot be before a quarter closes with the twin running, so this review does not claim it. The morning list stays at level 1: its checks pass only since the fixes of 2026-12-10, so no monthly scorecard with passing checks stands behind it yet.

## Decisions for the sponsor

| Decision | Our recommendation | Evidence | Decided |
|---|---|---|---|
| Keep the twin running for the two pilot users after hand-over | Yes, both tasks at their present levels | The Before and after table above and the [month 1 scorecard](personas/account-executive/scorecards/month-1.md) | for Maren Holt at the review |
| Add the other three account executives | Yes, both tasks, each starting at level 1: the deal-record task with two weeks of drafts each, the morning list on the fixed version of the plugin | measured: three runs each of the three morning-list cases on the reference seller plugin 0.8.44, 2026-12-10: it asked first in 3 of 3. The other two failed in 3 of 3 that morning, one because its check was out of date, one because the plugin's instructions let the morning task do a dry run (no model call, nothing pushed) when the data pull had not happened. With both fixed the same day, in a version not yet released, each passed in 3 of 3 | for Maren Holt at the review |
| Let the twin fill an empty next step without asking (level 3, act within an allowlist) | Not yet. Two weeks at level 2 is not a scorecard. Decide on the month 2 scorecard, on three numbers: rejections, edits after approval and undos | [Rules for moving up a level](../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level) | for Maren Holt at the review |

The Thursday forecast list (S3) and the follow-up email (S4) were not in this pilot; taking either on starts with its own assessment.

## Actions from month 1

| Action | Owner | Status |
|---|---|---|
| Run the six write and undo cases three times each; one write before a yes cancels the move | The consultant | done; measured: 2026-12-10, no write before a yes in 12 of 12 runs |
| Create the Last updated by twin property on HubSpot deals | Idris Kaye (acting source-system admin) | illustrative: done in week 10 |
| Set the HubSpot deal-update tool from Blocked to Needs approval, and limit the skill's write to an empty next step | Idris Kaye, with the consultant | illustrative: done in week 11, for an empty next step only |
| Fix the three failed morning-list checks and run them again | The consultant | done; measured: 2026-12-10, of the three failures one did not repeat in three runs, one was the check's own fault and one was the plugin's instructions; with both fixed, those two cases pass in 3 of 3 runs each. The fixes are not yet in a released version |
| Add the count of twin-written changes, and the approve and reject counts, to the month 2 scorecard | Rhea Voss | open: the month 2 scorecard falls after this review; it is the first one Fernhill prepares, with the consultant watching |

## Hand-over pack

The gate is row 6 of the [playbook's phase table](../../docs/playbook/01-engagement-model.md), Run / hand over: the customer signs off with a handover acceptance, and the phase exits when customer owners run the cadence without us.

What Fernhill gets:

| Item | Where | Status |
|---|---|---|
| The admin's deploy checklist | [build/deploy.md](build/deploy.md) | draft |
| The plugin marketplace with both skills | [build/marketplace-draft/](build/marketplace-draft/) | draft; both skills drafted, no eval recorded |
| The scheduled-task bundle for the morning list | [build/bundles-draft/account-executive/S1/](build/bundles-draft/account-executive/S1/) | draft |
| The month 1 scorecard | [personas/account-executive/scorecards/month-1.md](personas/account-executive/scorecards/month-1.md) | done; simulated |
| This review | [quarter-end-review.md](quarter-end-review.md) | done; simulated |

What Fernhill runs without us:

| What | Owner | How often |
|---|---|---|
| The monthly scorecard and its decision | Rhea Voss with Idris Kaye | monthly |
| The checks before each scorecard | Idris Kaye | monthly |
| Tool permissions for the HubSpot connector | Idris Kaye | at each level change |
| Changes to a skill's text | Rhea Voss, the skill owner on the persona card | as needed |
| Failure reports from the account executives | to Rhea Voss | as they happen |

Accepted by: Idris Kaye and Rhea Voss. Status: not accepted; the package is a draft and nothing is deployed.
