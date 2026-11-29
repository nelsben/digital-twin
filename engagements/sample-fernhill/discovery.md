# Discovery: Fernhill

> **Fictional customer.** Fernhill and every name, person and figure on this page are invented. This is the worked example of a seller engagement for the [discovery questionnaire](../../docs/playbook/02-discovery.md). Copy the structure for a real customer, not the content.

Scope: the **account executives** on the sales team, the first role. Section order and numbering follow the questionnaire (A1 to G4). Status is **answered** or **open**; every open item has an owner and a due date. Every answer below is answered.

Discovery date: 2026-11-23. One call with Idris Kaye, the operations lead, who also runs IT. Maren Holt, the COO and the sponsor, joined for section A, and Rhea Voss, the sales director, for sections A and F. The interviews followed on 2026-11-24 and 2026-11-25. The answers are written as they gave them.

## A. Sponsor and scope

| # | Question (short) | Answer | Status |
|---|---|---|---|
| A1 | Sponsor and 6-month outcome | Maren Holt, COO at Fernhill, sponsors it. In her words: "In 6 months the forecast Rhea gives me is the forecast we close, and the account executives spend their mornings selling, not updating records." Asked for numbers, she added: "Keep the edit rate below 30 percent on what it suggests, and give each account executive back at least 20 minutes a day." | answered |
| A2 | First roles; is private equity in scope? | The account executives first. We sell operations analytics software to mid-sized firms; private equity is not in scope. | answered |
| A3 | Headcount per role; pilot size | Fernhill is 40 people. Sales is 8: five account executives, two sales development reps and Rhea. The role is the five account executives, and 2 of them will pilot. | answered |

## B. Claude plans and licensing

| # | Question (short) | Answer | Status |
|---|---|---|---|
| B1 | Plans in use, and how many | Claude Team, 12 seats: sales and the leadership team. No Enterprise and no API use. | answered |
| B2 | Individual licenses on the company domain? | None. We checked: 0 individual accounts on our domain. | answered |
| B3 | Who holds Owner and Primary Owner? | Idris Kaye is Primary Owner. Lucia Ferro, the revenue operations analyst, is the second Owner. | answered |

## C. Data classes and compliance

| # | Question (short) | Answer | Status |
|---|---|---|---|
| C1 | Data classes per role | Internal and confidential only. Deal records, pricing and our buyers' emails are confidential; nothing is more sensitive than that. | answered |
| C2 | Any PHI? Is there a BAA? | No PHI, so no BAA. Some of our buyers are clinics and health groups, but we never hold patient data. | answered |
| C3 | Required retention; accept the ZDR exceptions? | No special requirement: standard retention is fine for us. We have no zero-data-retention agreement and do not need one. Compliance is Tomas Reyes, our finance lead. | answered |
| C4 | Information barriers: soft or hard? | None. We have no walls; every account executive can see every deal. | answered |
| C5 | Is there MNPI? | No MNPI. | answered |

## D. Identity and devices

| # | Question (short) | Answer | Status |
|---|---|---|---|
| D1 | Identity provider; SSO and SCIM? | Everyone signs in with Google Workspace. No SSO and no SCIM for Claude. | answered |
| D2 | MDM, and managed versus unmanaged share | No device management at all (none). We buy the laptops, but nobody manages them: all 40 staff are unmanaged. | answered |
| D3 | Contractors or other external users? | No contractors or outside users. | answered |

## E. Systems and connectors

| # | Question (short) | Answer | Status |
|---|---|---|---|
| E1 | Which CRM, and which edition? | HubSpot is our CRM, on Sales Hub Professional. One pipeline for new business, "Fernhill sales". | answered |
| E2 | Where do documents live? | Google Workspace Business Standard: Gmail for mail, Google Calendar for meetings, Google Sheets for the side sheets some account executives keep for deals not yet in HubSpot. | answered |
| E3 | Which messaging tools? | Slack, on Slack Pro. No ticketing system in sales. | answered |
| E4 | How is access controlled in each system? | HubSpot: teams and record permissions; each account executive owns their deals. Google Sheets: each sheet is its owner's, shared by hand. Gmail: each user's own mailbox. Google Calendar: each user's own calendar. Slack: public and private channels. | answered |
| E5 | Any systems on a private network only? | None. HubSpot, Google Sheets, Gmail, Google Calendar and Slack are all cloud services. | answered |
| E6 | Can they allowlist Anthropic's IP range (`160.79.104.0/21`)? | Yes, we can allowlist it. | answered |

## F. Roles and tasks (account executives)

| # | Question (short) | Answer | Status |
|---|---|---|---|
| F1 | Which tasks take most of the week; how often and how long? | Asked in the role interviews; the answers are in the notes under [personas/account-executive/interviews/](personas/account-executive/interviews/). | answered |
| F2 | Inputs, systems, output and audience | Asked in the role interviews, per task (same notes). | answered |
| F3 | What does good look like? 2 to 3 real examples | Asked in the role interviews, per task (same notes). | answered |
| F4 | What if it goes wrong? | Asked in the role interviews, per task (same notes). | answered |
| F5 | Scheduled, event-driven or person-started? | Asked in the role interviews, per task (same notes). | answered |

## G. Governance, logging and spend

| # | Question (short) | Answer | Status |
|---|---|---|---|
| G1 | Which security log system or warehouse? | None: we run no security log system. Nobody here requires a log of every action the twin takes; HubSpot's change history is enough for us. | answered |
| G2 | Salesforce logging; any Salesforce-Anthropic integration? | We don't use Salesforce. What we have is HubSpot's change history on each deal and Google's version history on each sheet. | answered |
| G3 | Who owns tooling and spend; budget and limits? | The operations lead owns tooling and spend. The limit is a monthly cap set by the operations lead. | answered |
| G4 | Technical owner, business owner, backup Owner? | Technical owner: Idris Kaye, operations lead. Business owner: Rhea Voss, sales director. Backup Owner: Lucia Ferro, revenue operations analyst. | answered |
