# Sample engagement: Fernhill (Team plan, a seller role)

> **All names, people and figures in this folder are invented.** Fernhill is a fictional company, and so is every buyer named in the notes. Copy the structure for a real customer, not the content.

Fernhill is an invented company of 40 people that sells operations analytics software to mid-sized firms. It runs Claude **Team** (12 seats), signs in with Google Workspace (no SSO, no SCIM), and manages no devices. Its sales team keeps deals in HubSpot, and some account executives also keep a Google Sheet of deals not yet in HubSpot. Mail and meetings are in Gmail and Google Calendar, and the team talks in Slack. Its data is internal or confidential only: no PHI, no MNPI, no walls.

## What this sample proves

The seller path: the first role is the **account executive**, and the work picked is keeping the pipeline true (the morning review, updating the record after a buyer writes, the Thursday forecast list), with the buyer follow-up kept out of the pilot. It is the Assess phase of a worked engagement, written as raw input first (discovery, then three sets of interview notes), with the card filled only from those notes. The same invented company is the world of a seller demo kept outside this repo, so the deals the interviewees name (Ostrander Labs, open; Gorsehaven Partners, lost) are deals in that world. The notes are dated the week before that demo's filmed days: on film, Assess comes first and the calendar is compressed. No interviewee names a deal the demo later surfaces as a surprise.

`cli.py validate` prints `Completeness: 100% (102 of 102 required fields answered or default)` and `Valid.`. `cli.py all` exits 0 with no blocker and 20 warnings, which the dashboard lists.

Discovery was one call with the operations lead, who also runs IT. The sponsor, the COO, joined for section A and stated the six-month goal: the forecast the sales director gives her is the forecast they close, and the account executives spend their mornings selling, not updating records. The sales director joined for sections A and F. The role is 5 account executives, with 2 in the pilot. The answers are in [discovery.md](discovery.md).

The figures are illustrative. The four tasks add up to 7 hours a week for each account executive (5 x 30 + 15 x 6 + 1 x 60 + 6 x 20 = 420 minutes); nothing here was measured.

| File | What it is | Status |
|---|---|---|
| [discovery.md](discovery.md) | The discovery answers, A1 to G4, all answered | Done |
| [customer-profile.json](customer-profile.json) | The customer profile: plan, identity, devices, compliance, systems, governance | Done |
| [personas/account-executive/card.json](personas/account-executive/card.json) | The persona card: role, voice, two features, four tasks S1 to S4 | Done; validates at 100% |
| [personas/account-executive/interviews/2026-11-24-account-executive.md](personas/account-executive/interviews/2026-11-24-account-executive.md) | Interview notes: an account executive (S1, S2, S4) | Done |
| [personas/account-executive/interviews/2026-11-25-account-executive-b.md](personas/account-executive/interviews/2026-11-25-account-executive-b.md) | Interview notes: a second account executive (S3) | Done |
| [personas/account-executive/interviews/2026-11-25-sales-director.md](personas/account-executive/interviews/2026-11-25-sales-director.md) | Follow-up notes: the sales director (S1, S2, S3) | Done |
| [personas/account-executive/scorecards/month-1.md](personas/account-executive/scorecards/month-1.md) | The first monthly scorecard: month 1 of the monitor phase, a simulated month | Done; simulated |
| [quarter-end-review.md](quarter-end-review.md) | The quarter-end review for the sponsor: before and after, running cost, three decisions, the hand-over pack; week 13, a simulated quarter end | Done; simulated |

The first four files below are generated from the card; none is written by hand. The last two rows are made by a command and, for the drafted skills, finished by a person. Regenerate the first four with:

```
python3 partner-kit/plugins/twin-consultant/scripts/twincard/cli.py all engagements/sample-fernhill/personas/account-executive --date 2026-11-29
```

| File | What it is | Person or command |
|---|---|---|
| [personas/account-executive/levelled.json](personas/account-executive/levelled.json) | The levelled plan: each task's decisions with rule, cite and reason, plus warnings | Command |
| [personas/account-executive/backlog.json](personas/account-executive/backlog.json) | The generated backlog; a person edits only a task's `status` | Command |
| [personas/account-executive/backlog.md](personas/account-executive/backlog.md) | The same backlog, readable | Command |
| [personas/account-executive/dashboard.html](personas/account-executive/dashboard.html) | One self-contained status page | Command |
| [personas/account-executive/build/](personas/account-executive/build/) | The build: `build.json` and the two drafted pilot skills (S1 morning deal review, S2 update the deal record) with their evals and references, the S1 scheduled-task sheet and the role plugin's manifest; both artifacts are at drafted | Command, then a person drafts the files: `python3 partner-kit/plugins/twin-consultant/scripts/twincard/cli.py build engagements/sample-fernhill/personas/account-executive`, then `build` again once no `FILL IN` is left; `cli.py check engagements/sample-fernhill/personas/account-executive` must exit 0 |
| [build/](build/) | The draft package: `marketplace-draft/`, `bundles-draft/` and [deploy.md](build/deploy.md), the deploy checklist | Command: `python3 partner-kit/plugins/twin-consultant/scripts/twincard/cli.py package engagements/sample-fernhill --include-drafts` (run it after `all`, so the checklist has this persona's steps) |

Not here yet: no eval has been run on this twin, so no artifact is evals-passing; the build is at drafted for S1 and S2, and S3 and S4 are not built. The package is a draft, made with `--include-drafts`, and records nothing. The scorecard's measured cells come from runs of the reference seller plugin outside this repo, not from a build of this twin. The sales director's own work (rolling the team's lists into one forecast) is a second persona, later.
