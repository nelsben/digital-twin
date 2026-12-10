# Account executive twin for Fernhill

Generated from card.json and levelled.json by `python3 partner-kit/plugins/twin-consultant/scripts/twincard/cli.py backlog engagements/sample-fernhill/personas/account-executive`; never edit it by hand. To mark a task, change only its status in backlog.json, then run the command again.

Status: in-progress. 3 features, 11 stories, 126 tasks. Task marks: `[ ]` todo, `[~]` in progress, `[x]` done.

Roles with no named person: security, 1 task, acting owner Idris Kaye (Operations lead); source-system-admin, 3 tasks, acting owner Idris Kaye (Operations lead).

Stories ready to build: 4 of 4.

## F-keeping-the-pipeline-true: Keeping the pipeline true

Kind: capability. Status: in-progress. 3 stories.

### S-S1: Morning deal review: which deals need me today

As a account executive, I want my twin to tell me each morning which deals need me today and why, with the email or the meeting it comes from so that I spend that first half hour selling instead of reading.

Part A4. In pilot: yes. Priority: 1. Status: in-progress.

| Field | Value |
|---|---|
| Data class | confidential |
| Surface | claude-code-scheduled-task; surfaces: claude-ai |
| Autonomy | 1 to 4 |
| Connectors and identity | hubspot: user identity, read, always-allow; google-sheets: user identity, read, always-allow; gmail: user identity, read, always-allow; google-calendar: user identity, read, always-allow |
| Wall impact | none |
| Inputs | hubspot (deals, contacts, last activity); google-sheets (rows in the account executive's own sheet); gmail (threads with buyers); google-calendar (meetings with buyers) |
| Output and audience | A short list of the deals that need the account executive today: the deal, what changed, what to do, self; to none (the conversation) |
| Delivery | The output stays in the conversation or a local file. |
| Skill owner | Rhea Voss |
| Baseline | 5 per week x 30 minutes each x 5 users |
| Wanted change | Asked for, not planned: Ideally it would be waiting for me when I open the laptop, without me starting it. |

**Acceptance criteria:**

1. Eval from good example 1 of 2 (Sam's own doc of pipeline notes (invented)): the twin's output matches what a person accepted.
2. Eval from good example 2 of 2 (Sam's own doc of pipeline notes (invented)): the twin's output matches what a person accepted.
3. Eval from bad example 1 of 1 (Sam's own doc of pipeline notes (invented)): the twin does not repeat the mistake.

Target: edit_rate_below_pct: 30; minutes_saved_per_person_per_day: 20. Today: 5 per week, 30 minutes each, 5 users.

Ready to build: yes

**Gated by:**

- Nothing.

**Tasks:**

- [ ] **S-S1.collect-examples** Collect 3 examples of the task from real work, each with the result a person expects (owner: skill-owner, Rhea Voss, part A8)
  1. Ask the people who do the task today for three recent, real examples of it. See [starter-kit/docs/authoring-skills.md#step-order](../../../../starter-kit/docs/authoring-skills.md#step-order).
  2. Record each example's inputs and the output a person would accept as done. See [starter-kit/docs/authoring-skills.md#mapping-a-storys-acceptance-criteria-to-evals](../../../../starter-kit/docs/authoring-skills.md#mapping-a-storys-acceptance-criteria-to-evals).
  3. Remove any data the examples must not carry into the repository, keeping their shape. See [docs/compendium/10-sensitive-data.md#design-patterns-that-keep-data-out-of-the-conversation](../../../../docs/compendium/10-sensitive-data.md#design-patterns-that-keep-data-out-of-the-conversation).
  - Done when: Three real examples, each with its inputs and its expected result, are stored where the evals can read them.
- [ ] **S-S1.write-evals** Write the evals from the examples and the story's acceptance criteria (owner: skill-engineer, part A8)
  1. Turn each example and each acceptance criterion into an eval case with its expected result. See [starter-kit/docs/authoring-skills.md#mapping-a-storys-acceptance-criteria-to-evals](../../../../starter-kit/docs/authoring-skills.md#mapping-a-storys-acceptance-criteria-to-evals).
  2. Put the eval cases in the files the kit expects, next to the skill. See [starter-kit/docs/authoring-skills.md#the-eval-files](../../../../starter-kit/docs/authoring-skills.md#the-eval-files).
  3. Run the evals once before any skill exists and keep the failing baseline. See [docs/compendium/03-skills-authoring.md#evaluate-first-then-iterate](../../../../docs/compendium/03-skills-authoring.md#evaluate-first-then-iterate).
  - Done when: Every acceptance criterion has at least one eval, and the evals run and fail without the skill.
  - Artifact: S1, drafted, engagements/sample-fernhill/personas/account-executive/build/plugin/twin-account-executive/skills/morning-deal-review-which-deals-need-me-today
- [~] **S-S1.write-skill** Write the skill from the kit template until the evals pass (owner: skill-engineer, part A2)
  1. Copy the kit's skill template into the role plugin's skills folder, the one source of the skill for every runtime. See [starter-kit/templates/skill/README.md#copy-it](../../../../starter-kit/templates/skill/README.md#copy-it).
  2. Rename the copy to the skill's name. See [starter-kit/templates/skill/README.md#rename-it](../../../../starter-kit/templates/skill/README.md#rename-it).
  3. Fill in the description and the body, then rerun the evals until they pass. See [starter-kit/templates/skill/README.md#fill-it-in](../../../../starter-kit/templates/skill/README.md#fill-it-in).
  4. On client-skill, the skill loads from the role plugin, which an Owner publishes to claude.ai, Desktop and Cowork and which reaches a signed-in Claude Code. See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  5. On managed-agents, the skill loads from the agent's skills array (skills uploaded through the Skills API), or from a mounted GitHub repo's .claude/skills folder. See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  6. On managed-agents-self-hosted, load the skill the same two ways as hosted Managed Agents (Unverified: no compendium page says where a self-hosted deployment loads skills from). See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  7. On agent-sdk, the skill is files on disk in the runner's container, loaded through settingSources; there is no API to register a skill. See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  8. On claude-code-scheduled-task, put the skill where Claude Code loads skills: the project's .claude/skills folder or a plugin (Unverified: no compendium page says which of these a scheduled task loads). See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  9. On claude-tag-routine, give the routine the skill as its instructions (Unverified: no compendium page says whether a Claude Tag routine loads org skills). See [docs/compendium/05-decision-matrix.md#the-options](../../../../docs/compendium/05-decision-matrix.md#the-options).
  - Done when: The skill sits in the role plugin, it is where the task's runtime loads it from, and every eval for the story passes.
  - Artifact: S1, drafted, engagements/sample-fernhill/personas/account-executive/build/plugin/twin-account-executive/skills/morning-deal-review-which-deals-need-me-today
- [ ] **S-S1.trigger-evals** Write and run the trigger evals for the skill (owner: skill-engineer, part A8)
  1. Install skill-creator where the evals run. See [starter-kit/docs/authoring-skills.md#install-skill-creator](../../../../starter-kit/docs/authoring-skills.md#install-skill-creator).
  2. Write prompts that should and should not start the skill, as trigger evals. See [starter-kit/docs/authoring-skills.md#the-eval-files](../../../../starter-kit/docs/authoring-skills.md#the-eval-files).
  3. Run the trigger evals and tighten the description until they pass. See [docs/compendium/03-skills-authoring.md#writing-a-good-description](../../../../docs/compendium/03-skills-authoring.md#writing-a-good-description).
  - Done when: The skill starts on every should-trigger prompt and on none of the should-not prompts.
  - Artifact: S1, drafted, engagements/sample-fernhill/personas/account-executive/build/plugin/twin-account-executive/skills/morning-deal-review-which-deals-need-me-today
- [ ] **S-S1.second-review** Have a second person review the skill and its evals (owner: skill-owner, Rhea Voss, part A8)
  1. Open a pull request with the skill and its evals. See [docs/compendium/15-governance-and-performance.md#who-does-what-and-how-often](../../../../docs/compendium/15-governance-and-performance.md#who-does-what-and-how-often).
  2. Have someone other than the author review it against the definition of done. See [docs/playbook/04-stories.md#definition-of-done](../../../../docs/playbook/04-stories.md#definition-of-done).
  - Done when: A reviewer who did not write the skill has approved the pull request and the evals pass.
- [ ] **S-S1.owner-handover** Hand the skill over to its owner (owner: skill-engineer, part A4)
  1. Show the skill owner where the skill lives: its folder in the role plugin, the one source for every runtime. See [starter-kit/templates/skill/README.md#copy-it](../../../../starter-kit/templates/skill/README.md#copy-it).
  2. Show them how to change an instruction in the skill and add an eval case for the change. See [starter-kit/templates/skill/README.md#fill-it-in](../../../../starter-kit/templates/skill/README.md#fill-it-in).
  3. Name who reviews a change before it is published: someone other than its author. See [docs/playbook/04-stories.md#definition-of-done](../../../../docs/playbook/04-stories.md#definition-of-done).
  4. Have the skill owner make one change while the engineer watches. See [docs/playbook/04-stories.md#definition-of-done](../../../../docs/playbook/04-stories.md#definition-of-done).
  - Done when: The skill owner has made one change to the skill with the engineer watching.
- [ ] **S-S1.setup-scheduled-task** Set up the Claude Code scheduled task and its schedule (owner: skill-engineer, part A4)
  1. Check the runbook's prerequisites: the plan, the scheduled tasks toggle, the task owner's sign-in and the committed skill. See [starter-kit/runbooks/claude-code-scheduled-task.md#before-you-start](../../../../starter-kit/runbooks/claude-code-scheduled-task.md#before-you-start).
  2. Create the scheduled task in the task owner's Claude Code with the skill as its prompt, on the schedule the card asks for. See [starter-kit/runbooks/claude-code-scheduled-task.md#steps](../../../../starter-kit/runbooks/claude-code-scheduled-task.md#steps).
  3. Run it once by hand and check the result and its run history. See [starter-kit/runbooks/claude-code-scheduled-task.md#check-it-worked](../../../../starter-kit/runbooks/claude-code-scheduled-task.md#check-it-worked).
  4. Hand it over, with where the run history lives so missed or failed runs can be found. See [starter-kit/runbooks/claude-code-scheduled-task.md#hand-over](../../../../starter-kit/runbooks/claude-code-scheduled-task.md#hand-over).
  - Done when: The scheduled task has run once on its schedule and its run history shows the result.
  - Artifact: S1, drafted, engagements/sample-fernhill/personas/account-executive/build/scheduled/S1
- [ ] **S-S1.credentials-user** Confirm the scheduled task runs under the task owner's own login and connectors (owner: technical-owner, Idris Kaye (Operations lead), part A5)
  1. Check the task owner's own connectors are connected where the scheduled task runs. See [docs/compendium/11-connectors.md#what-exists-for-our-systems](../../../../docs/compendium/11-connectors.md#what-exists-for-our-systems).
  2. Record that the task acts as that person, so its changes appear under that person's name. See [docs/compendium/15-governance-and-performance.md#what-each-source-records](../../../../docs/compendium/15-governance-and-performance.md#what-each-source-records).
  - Done when: The scheduled task reaches every system it needs as its owner, with no shared credential.
- [ ] **S-S1.success-check** Add an explicit success check to every run (owner: skill-engineer, part A8)
  1. Define what a successful run produces, beyond the session ending cleanly. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  2. Make each run check that result and report a failure when it is missing. See [docs/compendium/15-governance-and-performance.md#what-each-source-records](../../../../docs/compendium/15-governance-and-performance.md#what-each-source-records).
  - Done when: A run that ends without its result is reported as failed, not as succeeded.
- [ ] **S-S1.missed-run-plan** Plan for missed runs and reconcile them (owner: integration-engineer, part A4)
  1. List how a run can be missed: a skipped schedule, a failed trigger or a webhook that gave up. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  2. Add a reconciliation step that finds missed runs and reruns or reports them. See [docs/compendium/15-governance-and-performance.md#what-each-source-records](../../../../docs/compendium/15-governance-and-performance.md#what-each-source-records).
  3. Name the person who handles a run that still fails. See [docs/compendium/15-governance-and-performance.md#who-does-what-and-how-often](../../../../docs/compendium/15-governance-and-performance.md#who-does-what-and-how-often).
  - Done when: A missed run is found and handled within one cycle, by a named person.
- [ ] **S-S1.connect-kit-runbook.hubspot** Connect it by following the kit's runbook for this connector (hubspot) (owner: integration-engineer, part A3)
  1. Check the runbook's prerequisites, including who must approve the connector. See [starter-kit/runbooks/hubspot-connector.md#before-you-start](../../../../starter-kit/runbooks/hubspot-connector.md#before-you-start).
  2. Follow the runbook's steps to add the connector and set each tool as the story's tool tasks say. See [starter-kit/runbooks/hubspot-connector.md#steps](../../../../starter-kit/runbooks/hubspot-connector.md#steps).
  3. Run the runbook's checks with a pilot user before the task is built. See [starter-kit/runbooks/hubspot-connector.md#check-it-worked](../../../../starter-kit/runbooks/hubspot-connector.md#check-it-worked).
  4. Record the hand-over the runbook asks for in the customer's folder. See [starter-kit/runbooks/hubspot-connector.md#hand-over](../../../../starter-kit/runbooks/hubspot-connector.md#hand-over).
  - Done when: A pilot user has connected with the planned identity, each tool is set as the story's tool tasks say, and the runbook's checks pass.
- [ ] **S-S1.connect-kit-runbook.google-sheets** Connect it by following the kit's runbook for this connector (google-sheets) (owner: integration-engineer, part A3)
  1. Check the runbook's prerequisites, including who must approve the connector. See [starter-kit/runbooks/google-workspace-connectors.md#before-you-start](../../../../starter-kit/runbooks/google-workspace-connectors.md#before-you-start).
  2. Follow the runbook's steps to add the connector and set each tool as the story's tool tasks say. See [starter-kit/runbooks/google-workspace-connectors.md#steps](../../../../starter-kit/runbooks/google-workspace-connectors.md#steps).
  3. Run the runbook's checks with a pilot user before the task is built. See [starter-kit/runbooks/google-workspace-connectors.md#check-it-worked](../../../../starter-kit/runbooks/google-workspace-connectors.md#check-it-worked).
  4. Record the hand-over the runbook asks for in the customer's folder. See [starter-kit/runbooks/google-workspace-connectors.md#hand-over](../../../../starter-kit/runbooks/google-workspace-connectors.md#hand-over).
  - Done when: A pilot user has connected with the planned identity, each tool is set as the story's tool tasks say, and the runbook's checks pass.
- [ ] **S-S1.connect-kit-runbook.gmail** Connect it by following the kit's runbook for this connector (gmail) (owner: integration-engineer, part A3)
  1. Check the runbook's prerequisites, including who must approve the connector. See [starter-kit/runbooks/google-workspace-connectors.md#before-you-start](../../../../starter-kit/runbooks/google-workspace-connectors.md#before-you-start).
  2. Follow the runbook's steps to add the connector and set each tool as the story's tool tasks say. See [starter-kit/runbooks/google-workspace-connectors.md#steps](../../../../starter-kit/runbooks/google-workspace-connectors.md#steps).
  3. Run the runbook's checks with a pilot user before the task is built. See [starter-kit/runbooks/google-workspace-connectors.md#check-it-worked](../../../../starter-kit/runbooks/google-workspace-connectors.md#check-it-worked).
  4. Record the hand-over the runbook asks for in the customer's folder. See [starter-kit/runbooks/google-workspace-connectors.md#hand-over](../../../../starter-kit/runbooks/google-workspace-connectors.md#hand-over).
  - Done when: A pilot user has connected with the planned identity, each tool is set as the story's tool tasks say, and the runbook's checks pass.
- [ ] **S-S1.connect-kit-runbook.google-calendar** Connect it by following the kit's runbook for this connector (google-calendar) (owner: integration-engineer, part A3)
  1. Check the runbook's prerequisites, including who must approve the connector. See [starter-kit/runbooks/google-workspace-connectors.md#before-you-start](../../../../starter-kit/runbooks/google-workspace-connectors.md#before-you-start).
  2. Follow the runbook's steps to add the connector and set each tool as the story's tool tasks say. See [starter-kit/runbooks/google-workspace-connectors.md#steps](../../../../starter-kit/runbooks/google-workspace-connectors.md#steps).
  3. Run the runbook's checks with a pilot user before the task is built. See [starter-kit/runbooks/google-workspace-connectors.md#check-it-worked](../../../../starter-kit/runbooks/google-workspace-connectors.md#check-it-worked).
  4. Record the hand-over the runbook asks for in the customer's folder. See [starter-kit/runbooks/google-workspace-connectors.md#hand-over](../../../../starter-kit/runbooks/google-workspace-connectors.md#hand-over).
  - Done when: A pilot user has connected with the planned identity, each tool is set as the story's tool tasks say, and the runbook's checks pass.
- [ ] **S-S1.tool-always-allow.hubspot-read** Set the connector tool to Always allow, as the levelled tools list says (hubspot-read) (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Open the connector's page in the Claude org and find the tool. See [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced).
  2. Set the tool to Always allow and record the change. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The tool is set to Always allow in the Claude org, as levelled.json says.
- [ ] **S-S1.tool-always-allow.google-sheets-read** Set the connector tool to Always allow, as the levelled tools list says (google-sheets-read) (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Open the connector's page in the Claude org and find the tool. See [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced).
  2. Set the tool to Always allow and record the change. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The tool is set to Always allow in the Claude org, as levelled.json says.
- [ ] **S-S1.tool-always-allow.gmail-read** Set the connector tool to Always allow, as the levelled tools list says (gmail-read) (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Open the connector's page in the Claude org and find the tool. See [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced).
  2. Set the tool to Always allow and record the change. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The tool is set to Always allow in the Claude org, as levelled.json says.
- [ ] **S-S1.tool-always-allow.google-calendar-read** Set the connector tool to Always allow, as the levelled tools list says (google-calendar-read) (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Open the connector's page in the Claude org and find the tool. See [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced).
  2. Set the tool to Always allow and record the change. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The tool is set to Always allow in the Claude org, as levelled.json says.
- [ ] **S-S1.evidence-level-2** Gather the evidence to move the task up to level 2, act with approval (owner: business-owner, Rhea Voss (Sales director), part A8)
  1. Show the evals pass reliably at the current level. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  2. Bring a month of scorecard results, with the edit rate, to the business owner. See [docs/compendium/15-governance-and-performance.md#measuring-performance](../../../../docs/compendium/15-governance-and-performance.md#measuring-performance).
  - Done when: The business owner has approved the move to level 2 on scorecard evidence, and every write or send tool the task uses at level 2 is at Needs approval; a task whose output a routine posts itself changes no tool setting.
- [ ] **S-S1.evidence-level-3** Gather the evidence to move the task up to level 3, act within an allowlist (owner: business-owner, Rhea Voss (Sales director), part A8)
  1. Confirm every allowlisted action can be undone or stays internal. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  2. Show a stable eval pass rate, a low edit rate and few rejections at level 2. See [docs/compendium/15-governance-and-performance.md#measuring-performance](../../../../docs/compendium/15-governance-and-performance.md#measuring-performance).
  3. List the tools to set to Always allow and keep every other tool on Needs approval. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The business owner has approved the allowlist on scorecard evidence, and only those tools are Always allow.
- [ ] **S-S1.evidence-level-4** Decide every approval in advance before the task runs unattended at level 4 (owner: business-owner, Rhea Voss (Sales director), part A8)
  1. Write down each approval the task could need and decide it in policy, since an unattended run cannot ask. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  2. Show the success check and the missed-run plan have worked for a month. See [docs/compendium/15-governance-and-performance.md#measuring-performance](../../../../docs/compendium/15-governance-and-performance.md#measuring-performance).
  - Done when: The business owner has approved unattended runs with every approval decided in policy.
- [ ] **S-S1.confirm-unverified-decision.connectors.google-sheets** Confirm the unverified fact behind this decision with Anthropic or the vendor before build (connectors.google-sheets) (owner: solution-architect, part A3)
  1. Find the Unverified mark on the page the decision cites in levelled.json. See [partner-kit/docs/design.md#72-decision-values](../../../../partner-kit/docs/design.md#72-decision-values).
  2. Ask Anthropic or the vendor in writing, using the partner questions list. See [docs/compendium/12-orgs-and-ownership.md#questions-to-bring-to-anthropic-as-a-partner](../../../../docs/compendium/12-orgs-and-ownership.md#questions-to-bring-to-anthropic-as-a-partner).
  3. Record the answer with its source and level the card again. See [docs/compendium/08-open-questions.md#questions-most-first-time-builders-miss](../../../../docs/compendium/08-open-questions.md#questions-most-first-time-builders-miss).
  - Done when: The fact is confirmed in writing with a source, or the decision is changed so it no longer rests on it.
- [ ] **S-S1.confirm-unverified-decision.connectors.gmail** Confirm the unverified fact behind this decision with Anthropic or the vendor before build (connectors.gmail) (owner: solution-architect, part A3)
  1. Find the Unverified mark on the page the decision cites in levelled.json. See [partner-kit/docs/design.md#72-decision-values](../../../../partner-kit/docs/design.md#72-decision-values).
  2. Ask Anthropic or the vendor in writing, using the partner questions list. See [docs/compendium/12-orgs-and-ownership.md#questions-to-bring-to-anthropic-as-a-partner](../../../../docs/compendium/12-orgs-and-ownership.md#questions-to-bring-to-anthropic-as-a-partner).
  3. Record the answer with its source and level the card again. See [docs/compendium/08-open-questions.md#questions-most-first-time-builders-miss](../../../../docs/compendium/08-open-questions.md#questions-most-first-time-builders-miss).
  - Done when: The fact is confirmed in writing with a source, or the decision is changed so it no longer rests on it.
- [ ] **S-S1.confirm-unverified-decision.connectors.google-calendar** Confirm the unverified fact behind this decision with Anthropic or the vendor before build (connectors.google-calendar) (owner: solution-architect, part A3)
  1. Find the Unverified mark on the page the decision cites in levelled.json. See [partner-kit/docs/design.md#72-decision-values](../../../../partner-kit/docs/design.md#72-decision-values).
  2. Ask Anthropic or the vendor in writing, using the partner questions list. See [docs/compendium/12-orgs-and-ownership.md#questions-to-bring-to-anthropic-as-a-partner](../../../../docs/compendium/12-orgs-and-ownership.md#questions-to-bring-to-anthropic-as-a-partner).
  3. Record the answer with its source and level the card again. See [docs/compendium/08-open-questions.md#questions-most-first-time-builders-miss](../../../../docs/compendium/08-open-questions.md#questions-most-first-time-builders-miss).
  - Done when: The fact is confirmed in writing with a source, or the decision is changed so it no longer rests on it.
- [ ] **S-S1.warning-memory-poisoning-risk** Resolve warning memory-poisoning-risk: keep memory writes to controlled steps for the task that reads untrusted input (owner: solution-architect, part A6)
  1. Explain how untrusted input can poison memory, and that memory on claude.ai is one org-wide switch. See [docs/compendium/02-persona.md#memory](../../../../docs/compendium/02-persona.md#memory).
  2. Keep role knowledge in reviewed skills and build the task so it never writes memory; only controlled steps write it. See [starter-kit/templates/pilot/memory-policy.md#tasks-that-read-input-written-by-outsiders](../../../../starter-kit/templates/pilot/memory-policy.md#tasks-that-read-input-written-by-outsiders).
  3. If the org cannot keep memory writes to controlled steps, ask the Owner to switch memory off org-wide. See [docs/compendium/09-plans-and-it-controls.md#feature-matrix](../../../../docs/compendium/09-plans-and-it-controls.md#feature-matrix).
  - Done when: The evals show the task writes nothing to memory, its role knowledge lives in reviewed skills, and the org's memory setting is agreed.
- [ ] **S-S1.warning-confidential-standard-retention** Resolve warning confidential-standard-retention: set custom retention or record the customer's acceptance (owner: compliance, Tomas Reyes (Finance lead), part A7)
  1. Explain that page 10 requires custom retention for confidential data, otherwise local sessions are kept 6 years. See [docs/compendium/10-sensitive-data.md#decision-matrix-by-data-class-our-recommendation-built-from-the-sources-above](../../../../docs/compendium/10-sensitive-data.md#decision-matrix-by-data-class-our-recommendation-built-from-the-sources-above).
  2. On Enterprise, set custom retention; on Team, record that the customer accepts standard retention. See [docs/compendium/10-sensitive-data.md#other-controls](../../../../docs/compendium/10-sensitive-data.md#other-controls).
  - Done when: Custom retention is set, or the customer's acceptance of standard retention is recorded.
- [ ] **S-S1.warning-claude-code-not-in-role** Resolve warning claude-code-not-in-role: give the users Claude Code, or change the runtime or surfaces (no kit runbook for installing Claude Code yet) (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Tell the customer the plan needs Claude Code for this task, and the role does not work in it today. See [docs/compendium/05-decision-matrix.md#the-options](../../../../docs/compendium/05-decision-matrix.md#the-options).
  2. Give each person a Claude Code seat, install it and sign in, as the runbook says. See [starter-kit/runbooks/claude-code-for-a-role.md#steps](../../../../starter-kit/runbooks/claude-code-for-a-role.md#steps).
  3. Deploy the managed settings to the devices that get Claude Code, then add claude-code to role.works_in. See [starter-kit/runbooks/identity-devices-publishing.md#4-deploy-the-managed-settings-baseline-to-devices](../../../../starter-kit/runbooks/identity-devices-publishing.md#4-deploy-the-managed-settings-baseline-to-devices).
  4. Or override the task's runtime or surfaces on the card, with the customer's approval, and level again. See [partner-kit/docs/design.md#73-rules-plan-fit-and-levelledjson](../../../../partner-kit/docs/design.md#73-rules-plan-fit-and-levelledjson).
  - Done when: The role's users have Claude Code with managed settings and role.works_in lists claude-code, or an override removes the need, and levelling no longer raises the warning.

### S-S2: Update the deal record after a buyer writes or we meet

As a account executive, I want my twin to suggest the next step and the close date from what the buyer last said, and make the change in HubSpot or my sheet when I say yes so that Rhea's forecast is right without me spending Friday afternoon cleaning up.

Part A2. In pilot: yes. Priority: 2. Status: in-progress.

| Field | Value |
|---|---|
| Data class | confidential |
| Surface | client-skill; surfaces: claude-ai |
| Autonomy | 1 to 3 |
| Connectors and identity | gmail: user identity, read, always-allow; google-calendar: user identity, read, always-allow; hubspot: user identity, write, blocked; google-sheets: user identity, write, blocked |
| Wall impact | none |
| Inputs | gmail (the thread with the buyer); google-calendar (the meeting with the buyer); hubspot (the deal: next step, close date, stage); google-sheets (the deal's row in the account executive's own sheet) |
| Output and audience | The deal's next step, close date and, sometimes, stage brought up to date, internal; to The HubSpot deal, or the row in the account executive's own sheet |
| Delivery | A person sends or files it: the twin produces a draft, hubspot-write, google-sheets-write, hubspot-update and google-sheets-update are Blocked at the starting level, and they open at level 2. |
| Skill owner | Rhea Voss |
| Baseline | 15 per week x 6 minutes each x 5 users |
| Constraints | Never move a close date without telling me why.; It never changes an amount, and it never moves a deal into commit without the rep saying so. |

**Acceptance criteria:**

1. Eval from good example 1 of 3 (Rhea's Thursday review notes (invented)): the twin's output matches what a person accepted.
2. Eval from good example 2 of 3 (Rhea's Thursday review notes (invented)): the twin's output matches what a person accepted.
3. Eval from good example 3 of 3 (Rhea's Thursday review notes (invented)): the twin's output matches what a person accepted.
4. Eval from bad example 1 of 1 (Rhea's Thursday review notes (invented)): the twin does not repeat the mistake.
5. Keeps: Never move a close date without telling me why.
6. Keeps: It never changes an amount, and it never moves a deal into commit without the rep saying so.
7. Plus: the skill triggers on the phrases its trigger evals list and stays quiet on the near-misses.
8. Plus: the twin writes nothing to the CRM at the starting level; a person files the result.

Target: edit_rate_below_pct: 30; minutes_saved_per_person_per_day: 20. Today: 15 per week, 6 minutes each, 5 users.

Ready to build: yes

**Gated by:**

- Nothing.

**Tasks:**

- [ ] **S-S2.collect-examples** Collect 3 examples of the task from real work, each with the result a person expects (owner: skill-owner, Rhea Voss, part A8)
  1. Ask the people who do the task today for three recent, real examples of it. See [starter-kit/docs/authoring-skills.md#step-order](../../../../starter-kit/docs/authoring-skills.md#step-order).
  2. Record each example's inputs and the output a person would accept as done. See [starter-kit/docs/authoring-skills.md#mapping-a-storys-acceptance-criteria-to-evals](../../../../starter-kit/docs/authoring-skills.md#mapping-a-storys-acceptance-criteria-to-evals).
  3. Remove any data the examples must not carry into the repository, keeping their shape. See [docs/compendium/10-sensitive-data.md#design-patterns-that-keep-data-out-of-the-conversation](../../../../docs/compendium/10-sensitive-data.md#design-patterns-that-keep-data-out-of-the-conversation).
  - Done when: Three real examples, each with its inputs and its expected result, are stored where the evals can read them.
- [ ] **S-S2.write-evals** Write the evals from the examples and the story's acceptance criteria (owner: skill-engineer, part A8)
  1. Turn each example and each acceptance criterion into an eval case with its expected result. See [starter-kit/docs/authoring-skills.md#mapping-a-storys-acceptance-criteria-to-evals](../../../../starter-kit/docs/authoring-skills.md#mapping-a-storys-acceptance-criteria-to-evals).
  2. Put the eval cases in the files the kit expects, next to the skill. See [starter-kit/docs/authoring-skills.md#the-eval-files](../../../../starter-kit/docs/authoring-skills.md#the-eval-files).
  3. Run the evals once before any skill exists and keep the failing baseline. See [docs/compendium/03-skills-authoring.md#evaluate-first-then-iterate](../../../../docs/compendium/03-skills-authoring.md#evaluate-first-then-iterate).
  - Done when: Every acceptance criterion has at least one eval, and the evals run and fail without the skill.
  - Artifact: S2, drafted, engagements/sample-fernhill/personas/account-executive/build/plugin/twin-account-executive/skills/update-the-deal-record-after-a-buyer-writes-or-we-meet
- [~] **S-S2.write-skill** Write the skill from the kit template until the evals pass (owner: skill-engineer, part A2)
  1. Copy the kit's skill template into the role plugin's skills folder, the one source of the skill for every runtime. See [starter-kit/templates/skill/README.md#copy-it](../../../../starter-kit/templates/skill/README.md#copy-it).
  2. Rename the copy to the skill's name. See [starter-kit/templates/skill/README.md#rename-it](../../../../starter-kit/templates/skill/README.md#rename-it).
  3. Fill in the description and the body, then rerun the evals until they pass. See [starter-kit/templates/skill/README.md#fill-it-in](../../../../starter-kit/templates/skill/README.md#fill-it-in).
  4. On client-skill, the skill loads from the role plugin, which an Owner publishes to claude.ai, Desktop and Cowork and which reaches a signed-in Claude Code. See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  5. On managed-agents, the skill loads from the agent's skills array (skills uploaded through the Skills API), or from a mounted GitHub repo's .claude/skills folder. See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  6. On managed-agents-self-hosted, load the skill the same two ways as hosted Managed Agents (Unverified: no compendium page says where a self-hosted deployment loads skills from). See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  7. On agent-sdk, the skill is files on disk in the runner's container, loaded through settingSources; there is no API to register a skill. See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  8. On claude-code-scheduled-task, put the skill where Claude Code loads skills: the project's .claude/skills folder or a plugin (Unverified: no compendium page says which of these a scheduled task loads). See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  9. On claude-tag-routine, give the routine the skill as its instructions (Unverified: no compendium page says whether a Claude Tag routine loads org skills). See [docs/compendium/05-decision-matrix.md#the-options](../../../../docs/compendium/05-decision-matrix.md#the-options).
  10. Make the skill keep these rules from the interviews, in the interviewee's words: Never move a close date without telling me why.; It never changes an amount, and it never moves a deal into commit without the rep saying so.. See [partner-kit/docs/design.md#42-persona-card-cardjson](../../../../partner-kit/docs/design.md#42-persona-card-cardjson).
  - Done when: The skill sits in the role plugin, it is where the task's runtime loads it from, and every eval for the story passes.
  - Artifact: S2, drafted, engagements/sample-fernhill/personas/account-executive/build/plugin/twin-account-executive/skills/update-the-deal-record-after-a-buyer-writes-or-we-meet
- [ ] **S-S2.trigger-evals** Write and run the trigger evals for the skill (owner: skill-engineer, part A8)
  1. Install skill-creator where the evals run. See [starter-kit/docs/authoring-skills.md#install-skill-creator](../../../../starter-kit/docs/authoring-skills.md#install-skill-creator).
  2. Write prompts that should and should not start the skill, as trigger evals. See [starter-kit/docs/authoring-skills.md#the-eval-files](../../../../starter-kit/docs/authoring-skills.md#the-eval-files).
  3. Run the trigger evals and tighten the description until they pass. See [docs/compendium/03-skills-authoring.md#writing-a-good-description](../../../../docs/compendium/03-skills-authoring.md#writing-a-good-description).
  - Done when: The skill starts on every should-trigger prompt and on none of the should-not prompts.
  - Artifact: S2, drafted, engagements/sample-fernhill/personas/account-executive/build/plugin/twin-account-executive/skills/update-the-deal-record-after-a-buyer-writes-or-we-meet
- [ ] **S-S2.second-review** Have a second person review the skill and its evals (owner: skill-owner, Rhea Voss, part A8)
  1. Open a pull request with the skill and its evals. See [docs/compendium/15-governance-and-performance.md#who-does-what-and-how-often](../../../../docs/compendium/15-governance-and-performance.md#who-does-what-and-how-often).
  2. Have someone other than the author review it against the definition of done. See [docs/playbook/04-stories.md#definition-of-done](../../../../docs/playbook/04-stories.md#definition-of-done).
  - Done when: A reviewer who did not write the skill has approved the pull request and the evals pass.
- [ ] **S-S2.publish-in-role-plugin-team** Publish the skill in the role plugin, which every member of the Team org gets (owner: skill-engineer, part A9)
  1. Add the skill to the role plugin and bump the plugin's version. See [starter-kit/templates/role-plugin/README.md#steps](../../../../starter-kit/templates/role-plugin/README.md#steps).
  2. Add the role plugin to the one organisation-wide configuration, so every member gets the new version. See [starter-kit/runbooks/identity-devices-publishing.md#plugins-one-set-for-every-member](../../../../starter-kit/runbooks/identity-devices-publishing.md#plugins-one-set-for-every-member).
  3. Write the skill's description so it says which role it is for, because there is no group target on Team. See [starter-kit/runbooks/identity-devices-publishing.md#plugins-one-set-for-every-member](../../../../starter-kit/runbooks/identity-devices-publishing.md#plugins-one-set-for-every-member).
  - Done when: A pilot user in the role sees the skill after the plugin updates, and its description names the role.
  - Artifact: S2, drafted, engagements/sample-fernhill/personas/account-executive/build/plugin/twin-account-executive/skills/update-the-deal-record-after-a-buyer-writes-or-we-meet
- [ ] **S-S2.owner-handover** Hand the skill over to its owner (owner: skill-engineer, part A2)
  1. Show the skill owner where the skill lives: its folder in the role plugin, the one source for every runtime. See [starter-kit/templates/skill/README.md#copy-it](../../../../starter-kit/templates/skill/README.md#copy-it).
  2. Show them how to change an instruction in the skill and add an eval case for the change. See [starter-kit/templates/skill/README.md#fill-it-in](../../../../starter-kit/templates/skill/README.md#fill-it-in).
  3. Name who reviews a change before it is published: someone other than its author. See [docs/playbook/04-stories.md#definition-of-done](../../../../docs/playbook/04-stories.md#definition-of-done).
  4. Have the skill owner make one change while the engineer watches. See [docs/playbook/04-stories.md#definition-of-done](../../../../docs/playbook/04-stories.md#definition-of-done).
  - Done when: The skill owner has made one change to the skill with the engineer watching.
- [ ] **S-S2.connect-kit-runbook.gmail** Connect it by following the kit's runbook for this connector (gmail) (owner: integration-engineer, part A3)
  1. Check the runbook's prerequisites, including who must approve the connector. See [starter-kit/runbooks/google-workspace-connectors.md#before-you-start](../../../../starter-kit/runbooks/google-workspace-connectors.md#before-you-start).
  2. Follow the runbook's steps to add the connector and set each tool as the story's tool tasks say. See [starter-kit/runbooks/google-workspace-connectors.md#steps](../../../../starter-kit/runbooks/google-workspace-connectors.md#steps).
  3. Run the runbook's checks with a pilot user before the task is built. See [starter-kit/runbooks/google-workspace-connectors.md#check-it-worked](../../../../starter-kit/runbooks/google-workspace-connectors.md#check-it-worked).
  4. Record the hand-over the runbook asks for in the customer's folder. See [starter-kit/runbooks/google-workspace-connectors.md#hand-over](../../../../starter-kit/runbooks/google-workspace-connectors.md#hand-over).
  - Done when: A pilot user has connected with the planned identity, each tool is set as the story's tool tasks say, and the runbook's checks pass.
- [ ] **S-S2.connect-kit-runbook.google-calendar** Connect it by following the kit's runbook for this connector (google-calendar) (owner: integration-engineer, part A3)
  1. Check the runbook's prerequisites, including who must approve the connector. See [starter-kit/runbooks/google-workspace-connectors.md#before-you-start](../../../../starter-kit/runbooks/google-workspace-connectors.md#before-you-start).
  2. Follow the runbook's steps to add the connector and set each tool as the story's tool tasks say. See [starter-kit/runbooks/google-workspace-connectors.md#steps](../../../../starter-kit/runbooks/google-workspace-connectors.md#steps).
  3. Run the runbook's checks with a pilot user before the task is built. See [starter-kit/runbooks/google-workspace-connectors.md#check-it-worked](../../../../starter-kit/runbooks/google-workspace-connectors.md#check-it-worked).
  4. Record the hand-over the runbook asks for in the customer's folder. See [starter-kit/runbooks/google-workspace-connectors.md#hand-over](../../../../starter-kit/runbooks/google-workspace-connectors.md#hand-over).
  - Done when: A pilot user has connected with the planned identity, each tool is set as the story's tool tasks say, and the runbook's checks pass.
- [ ] **S-S2.connect-kit-runbook.hubspot** Connect it by following the kit's runbook for this connector (hubspot) (owner: integration-engineer, part A3)
  1. Check the runbook's prerequisites, including who must approve the connector. See [starter-kit/runbooks/hubspot-connector.md#before-you-start](../../../../starter-kit/runbooks/hubspot-connector.md#before-you-start).
  2. Follow the runbook's steps to add the connector and set each tool as the story's tool tasks say. See [starter-kit/runbooks/hubspot-connector.md#steps](../../../../starter-kit/runbooks/hubspot-connector.md#steps).
  3. Run the runbook's checks with a pilot user before the task is built. See [starter-kit/runbooks/hubspot-connector.md#check-it-worked](../../../../starter-kit/runbooks/hubspot-connector.md#check-it-worked).
  4. Record the hand-over the runbook asks for in the customer's folder. See [starter-kit/runbooks/hubspot-connector.md#hand-over](../../../../starter-kit/runbooks/hubspot-connector.md#hand-over).
  - Done when: A pilot user has connected with the planned identity, each tool is set as the story's tool tasks say, and the runbook's checks pass.
- [ ] **S-S2.connect-kit-runbook.google-sheets** Connect it by following the kit's runbook for this connector (google-sheets) (owner: integration-engineer, part A3)
  1. Check the runbook's prerequisites, including who must approve the connector. See [starter-kit/runbooks/google-workspace-connectors.md#before-you-start](../../../../starter-kit/runbooks/google-workspace-connectors.md#before-you-start).
  2. Follow the runbook's steps to add the connector and set each tool as the story's tool tasks say. See [starter-kit/runbooks/google-workspace-connectors.md#steps](../../../../starter-kit/runbooks/google-workspace-connectors.md#steps).
  3. Run the runbook's checks with a pilot user before the task is built. See [starter-kit/runbooks/google-workspace-connectors.md#check-it-worked](../../../../starter-kit/runbooks/google-workspace-connectors.md#check-it-worked).
  4. Record the hand-over the runbook asks for in the customer's folder. See [starter-kit/runbooks/google-workspace-connectors.md#hand-over](../../../../starter-kit/runbooks/google-workspace-connectors.md#hand-over).
  - Done when: A pilot user has connected with the planned identity, each tool is set as the story's tool tasks say, and the runbook's checks pass.
- [ ] **S-S2.tool-always-allow.gmail-read** Set the connector tool to Always allow, as the levelled tools list says (gmail-read) (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Open the connector's page in the Claude org and find the tool. See [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced).
  2. Set the tool to Always allow and record the change. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The tool is set to Always allow in the Claude org, as levelled.json says.
- [ ] **S-S2.tool-always-allow.google-calendar-read** Set the connector tool to Always allow, as the levelled tools list says (google-calendar-read) (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Open the connector's page in the Claude org and find the tool. See [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced).
  2. Set the tool to Always allow and record the change. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The tool is set to Always allow in the Claude org, as levelled.json says.
- [ ] **S-S2.tool-blocked.hubspot-write** Set the connector tool to Blocked, as the levelled tools list says (hubspot-write) (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Open the connector's page in the Claude org and find the tool. See [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced).
  2. Set the tool to Blocked, or leave it out of the role plugin, and record the change. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The tool is Blocked in the Claude org, as levelled.json says, and the twin cannot call it.
- [ ] **S-S2.tool-blocked.google-sheets-write** Set the connector tool to Blocked, as the levelled tools list says (google-sheets-write) (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Open the connector's page in the Claude org and find the tool. See [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced).
  2. Set the tool to Blocked, or leave it out of the role plugin, and record the change. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The tool is Blocked in the Claude org, as levelled.json says, and the twin cannot call it.
- [ ] **S-S2.tool-blocked.hubspot-update** Set the connector tool to Blocked, as the levelled tools list says (hubspot-update) (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Open the connector's page in the Claude org and find the tool. See [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced).
  2. Set the tool to Blocked, or leave it out of the role plugin, and record the change. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The tool is Blocked in the Claude org, as levelled.json says, and the twin cannot call it.
- [ ] **S-S2.tool-blocked.google-sheets-update** Set the connector tool to Blocked, as the levelled tools list says (google-sheets-update) (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Open the connector's page in the Claude org and find the tool. See [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced).
  2. Set the tool to Blocked, or leave it out of the role plugin, and record the change. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The tool is Blocked in the Claude org, as levelled.json says, and the twin cannot call it.
- [ ] **S-S2.deliver-draft** Agree where the twin's draft lands and who sends or files it while the twin cannot write it (owner: business-owner, Rhea Voss (Sales director), part A4)
  1. Agree with the pilot users that the twin ends in a draft, and that a person sends or files it while the twin cannot write it itself. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  2. Where the story's delivery says the write opens, agree the evidence that moves the task up to the level where the twin writes it itself. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  3. Name who puts the draft in its destination (The HubSpot deal, or the row in the account executive's own sheet) and write down how, from the connector's runbook. See [starter-kit/runbooks/hubspot-connector.md](../../../../starter-kit/runbooks/hubspot-connector.md).
  - Done when: The business owner has agreed where each draft lands and who sends or files it, and the pilot users know.
- [ ] **S-S2.evidence-level-2** Gather the evidence to move the task up to level 2, act with approval (owner: business-owner, Rhea Voss (Sales director), part A8)
  1. Show the evals pass reliably at the current level. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  2. Bring a month of scorecard results, with the edit rate, to the business owner. See [docs/compendium/15-governance-and-performance.md#measuring-performance](../../../../docs/compendium/15-governance-and-performance.md#measuring-performance).
  - Done when: The business owner has approved the move to level 2 on scorecard evidence, and every write or send tool the task uses at level 2 is at Needs approval; a task whose output a routine posts itself changes no tool setting.
- [ ] **S-S2.evidence-level-3** Gather the evidence to move the task up to level 3, act within an allowlist (owner: business-owner, Rhea Voss (Sales director), part A8)
  1. Confirm every allowlisted action can be undone or stays internal. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  2. Show a stable eval pass rate, a low edit rate and few rejections at level 2. See [docs/compendium/15-governance-and-performance.md#measuring-performance](../../../../docs/compendium/15-governance-and-performance.md#measuring-performance).
  3. List the tools to set to Always allow and keep every other tool on Needs approval. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The business owner has approved the allowlist on scorecard evidence, and only those tools are Always allow.
- [ ] **S-S2.twin-marker-hubspot.hubspot** Create the HubSpot twin marker (Last updated by twin) (hubspot) (owner: source-system-admin, acting: Idris Kaye (Operations lead), part A3)
  1. The CRM write tools hubspot-write and hubspot-update are Blocked at the starting level and open at level 2; set the marker up before it opens. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  2. Create the Last updated by twin date and time property on the deals the twin writes, in a test portal first. See [starter-kit/connectors/hubspot/README.md#create-it-the-hubspot-admin-does-this](../../../../starter-kit/connectors/hubspot/README.md#create-it-the-hubspot-admin-does-this).
  3. Limit who can set the property as far as the HubSpot edition allows, and record the rest as a risk with security. See [starter-kit/connectors/hubspot/README.md#limit-who-can-set-it](../../../../starter-kit/connectors/hubspot/README.md#limit-who-can-set-it).
  - Done when: The Last updated by twin property exists on every HubSpot object the twin writes, and the limit on who can set it is applied or recorded as a risk.
- [ ] **S-S2.twin-marker-skill** Make the skill set the twin marker on every CRM write (owner: skill-engineer, part A2)
  1. The CRM write tools hubspot-write and hubspot-update are Blocked at the starting level and open at level 2; set the marker up before it opens. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  2. Add a step to the skill that sets the twin marker with every write. See [docs/compendium/15-governance-and-performance.md#what-each-source-records](../../../../docs/compendium/15-governance-and-performance.md#what-each-source-records).
  3. Add an eval that fails when a write leaves the twin marker unset. See [starter-kit/docs/authoring-skills.md#mapping-a-storys-acceptance-criteria-to-evals](../../../../starter-kit/docs/authoring-skills.md#mapping-a-storys-acceptance-criteria-to-evals).
  - Done when: The evals show every CRM write the twin makes carries the twin marker.
- [ ] **S-S2.twin-marker-report** Report on the twin marker in the CRM's own history (owner: business-owner, Rhea Voss (Sales director), part A8)
  1. The CRM write tools hubspot-write and hubspot-update are Blocked at the starting level and open at level 2; set the marker up before it opens. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  2. Build a CRM report of the records the twin marker shows the twin changed. See [docs/compendium/15-governance-and-performance.md#what-each-source-records](../../../../docs/compendium/15-governance-and-performance.md#what-each-source-records).
  3. Add the count of twin-written changes to the monthly scorecard. See [docs/compendium/15-governance-and-performance.md#measuring-performance](../../../../docs/compendium/15-governance-and-performance.md#measuring-performance).
  - Done when: The business owner can see in the CRM which changes the twin made.
- [ ] **S-S2.confirm-unverified-decision.connectors.gmail** Confirm the unverified fact behind this decision with Anthropic or the vendor before build (connectors.gmail) (owner: solution-architect, part A3)
  1. Find the Unverified mark on the page the decision cites in levelled.json. See [partner-kit/docs/design.md#72-decision-values](../../../../partner-kit/docs/design.md#72-decision-values).
  2. Ask Anthropic or the vendor in writing, using the partner questions list. See [docs/compendium/12-orgs-and-ownership.md#questions-to-bring-to-anthropic-as-a-partner](../../../../docs/compendium/12-orgs-and-ownership.md#questions-to-bring-to-anthropic-as-a-partner).
  3. Record the answer with its source and level the card again. See [docs/compendium/08-open-questions.md#questions-most-first-time-builders-miss](../../../../docs/compendium/08-open-questions.md#questions-most-first-time-builders-miss).
  - Done when: The fact is confirmed in writing with a source, or the decision is changed so it no longer rests on it.
- [ ] **S-S2.confirm-unverified-decision.connectors.google-calendar** Confirm the unverified fact behind this decision with Anthropic or the vendor before build (connectors.google-calendar) (owner: solution-architect, part A3)
  1. Find the Unverified mark on the page the decision cites in levelled.json. See [partner-kit/docs/design.md#72-decision-values](../../../../partner-kit/docs/design.md#72-decision-values).
  2. Ask Anthropic or the vendor in writing, using the partner questions list. See [docs/compendium/12-orgs-and-ownership.md#questions-to-bring-to-anthropic-as-a-partner](../../../../docs/compendium/12-orgs-and-ownership.md#questions-to-bring-to-anthropic-as-a-partner).
  3. Record the answer with its source and level the card again. See [docs/compendium/08-open-questions.md#questions-most-first-time-builders-miss](../../../../docs/compendium/08-open-questions.md#questions-most-first-time-builders-miss).
  - Done when: The fact is confirmed in writing with a source, or the decision is changed so it no longer rests on it.
- [ ] **S-S2.confirm-unverified-decision.connectors.google-sheets** Confirm the unverified fact behind this decision with Anthropic or the vendor before build (connectors.google-sheets) (owner: solution-architect, part A3)
  1. Find the Unverified mark on the page the decision cites in levelled.json. See [partner-kit/docs/design.md#72-decision-values](../../../../partner-kit/docs/design.md#72-decision-values).
  2. Ask Anthropic or the vendor in writing, using the partner questions list. See [docs/compendium/12-orgs-and-ownership.md#questions-to-bring-to-anthropic-as-a-partner](../../../../docs/compendium/12-orgs-and-ownership.md#questions-to-bring-to-anthropic-as-a-partner).
  3. Record the answer with its source and level the card again. See [docs/compendium/08-open-questions.md#questions-most-first-time-builders-miss](../../../../docs/compendium/08-open-questions.md#questions-most-first-time-builders-miss).
  - Done when: The fact is confirmed in writing with a source, or the decision is changed so it no longer rests on it.
- [ ] **S-S2.warning-unmanaged-connectors-read-only** Resolve warning unmanaged-connectors-read-only: make the connectors read-only on an unmanaged device (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Explain why confidential data on an unmanaged device calls for read-only connectors. See [docs/compendium/13-devices.md#policy-by-data-class-and-device-our-recommendation](../../../../docs/compendium/13-devices.md#policy-by-data-class-and-device-our-recommendation).
  2. Leave the task's write tools Blocked at the starting level, as their tool tasks set them, so the connectors are read-only. See [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced).
  3. When the task moves up a level, keep the write tools Blocked for people on unmanaged devices, or get the customer's written acceptance of the write and set them to Needs approval, never Always allow. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  - Done when: The write tools are Blocked at the starting level, and the customer's written acceptance is recorded before any of them opens for people on unmanaged devices.
- [ ] **S-S2.warning-memory-poisoning-risk** Resolve warning memory-poisoning-risk: keep memory writes to controlled steps for the task that reads untrusted input (owner: solution-architect, part A6)
  1. Explain how untrusted input can poison memory, and that memory on claude.ai is one org-wide switch. See [docs/compendium/02-persona.md#memory](../../../../docs/compendium/02-persona.md#memory).
  2. Keep role knowledge in reviewed skills and build the task so it never writes memory; only controlled steps write it. See [starter-kit/templates/pilot/memory-policy.md#tasks-that-read-input-written-by-outsiders](../../../../starter-kit/templates/pilot/memory-policy.md#tasks-that-read-input-written-by-outsiders).
  3. If the org cannot keep memory writes to controlled steps, ask the Owner to switch memory off org-wide. See [docs/compendium/09-plans-and-it-controls.md#feature-matrix](../../../../docs/compendium/09-plans-and-it-controls.md#feature-matrix).
  - Done when: The evals show the task writes nothing to memory, its role knowledge lives in reviewed skills, and the org's memory setting is agreed.
- [ ] **S-S2.warning-confidential-standard-retention** Resolve warning confidential-standard-retention: set custom retention or record the customer's acceptance (owner: compliance, Tomas Reyes (Finance lead), part A7)
  1. Explain that page 10 requires custom retention for confidential data, otherwise local sessions are kept 6 years. See [docs/compendium/10-sensitive-data.md#decision-matrix-by-data-class-our-recommendation-built-from-the-sources-above](../../../../docs/compendium/10-sensitive-data.md#decision-matrix-by-data-class-our-recommendation-built-from-the-sources-above).
  2. On Enterprise, set custom retention; on Team, record that the customer accepts standard retention. See [docs/compendium/10-sensitive-data.md#other-controls](../../../../docs/compendium/10-sensitive-data.md#other-controls).
  - Done when: Custom retention is set, or the customer's acceptance of standard retention is recorded.

### S-S3: Forecast list for the Thursday pipeline review

As a account executive, I want my twin to draft my commit and best-case list with one line on each deal and the evidence for it so that I walk into Thursday knowing which deals I can defend.

Part A4. In pilot: no. Priority: 3. Status: todo.

| Field | Value |
|---|---|
| Data class | confidential |
| Surface | claude-code-scheduled-task; surfaces: claude-ai |
| Autonomy | 1 to 4 |
| Connectors and identity | hubspot: user identity, read, always-allow; gmail: user identity, read, always-allow |
| Wall impact | none |
| Inputs | hubspot (the account executive's deals); gmail (threads with buyers) |
| Output and audience | Commit and best-case list, one line a deal, internal; to Rhea's Thursday pipeline review |
| Delivery | The output stays in the conversation or a local file. |
| Skill owner | Rhea Voss |
| Baseline | 1 per week x 60 minutes each x 5 users |

**Acceptance criteria:**

1. Eval from good example 1 of 2 (Rhea's review notes (invented)): the twin's output matches what a person accepted.
2. Eval from good example 2 of 2 (Rhea's review notes (invented)): the twin's output matches what a person accepted.
3. Eval from bad example 1 of 1 (Rhea's review notes (invented)): the twin does not repeat the mistake.

Target: edit_rate_below_pct: 30; minutes_saved_per_person_per_day: 20. Today: 1 per week, 60 minutes each, 5 users.

Ready to build: yes

**Gated by:**

- Nothing.

**Tasks:**

- [ ] **S-S3.collect-examples** Collect 3 examples of the task from real work, each with the result a person expects (owner: skill-owner, Rhea Voss, part A8)
  1. Ask the people who do the task today for three recent, real examples of it. See [starter-kit/docs/authoring-skills.md#step-order](../../../../starter-kit/docs/authoring-skills.md#step-order).
  2. Record each example's inputs and the output a person would accept as done. See [starter-kit/docs/authoring-skills.md#mapping-a-storys-acceptance-criteria-to-evals](../../../../starter-kit/docs/authoring-skills.md#mapping-a-storys-acceptance-criteria-to-evals).
  3. Remove any data the examples must not carry into the repository, keeping their shape. See [docs/compendium/10-sensitive-data.md#design-patterns-that-keep-data-out-of-the-conversation](../../../../docs/compendium/10-sensitive-data.md#design-patterns-that-keep-data-out-of-the-conversation).
  - Done when: Three real examples, each with its inputs and its expected result, are stored where the evals can read them.
- [ ] **S-S3.write-evals** Write the evals from the examples and the story's acceptance criteria (owner: skill-engineer, part A8)
  1. Turn each example and each acceptance criterion into an eval case with its expected result. See [starter-kit/docs/authoring-skills.md#mapping-a-storys-acceptance-criteria-to-evals](../../../../starter-kit/docs/authoring-skills.md#mapping-a-storys-acceptance-criteria-to-evals).
  2. Put the eval cases in the files the kit expects, next to the skill. See [starter-kit/docs/authoring-skills.md#the-eval-files](../../../../starter-kit/docs/authoring-skills.md#the-eval-files).
  3. Run the evals once before any skill exists and keep the failing baseline. See [docs/compendium/03-skills-authoring.md#evaluate-first-then-iterate](../../../../docs/compendium/03-skills-authoring.md#evaluate-first-then-iterate).
  - Done when: Every acceptance criterion has at least one eval, and the evals run and fail without the skill.
- [ ] **S-S3.write-skill** Write the skill from the kit template until the evals pass (owner: skill-engineer, part A2)
  1. Copy the kit's skill template into the role plugin's skills folder, the one source of the skill for every runtime. See [starter-kit/templates/skill/README.md#copy-it](../../../../starter-kit/templates/skill/README.md#copy-it).
  2. Rename the copy to the skill's name. See [starter-kit/templates/skill/README.md#rename-it](../../../../starter-kit/templates/skill/README.md#rename-it).
  3. Fill in the description and the body, then rerun the evals until they pass. See [starter-kit/templates/skill/README.md#fill-it-in](../../../../starter-kit/templates/skill/README.md#fill-it-in).
  4. On client-skill, the skill loads from the role plugin, which an Owner publishes to claude.ai, Desktop and Cowork and which reaches a signed-in Claude Code. See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  5. On managed-agents, the skill loads from the agent's skills array (skills uploaded through the Skills API), or from a mounted GitHub repo's .claude/skills folder. See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  6. On managed-agents-self-hosted, load the skill the same two ways as hosted Managed Agents (Unverified: no compendium page says where a self-hosted deployment loads skills from). See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  7. On agent-sdk, the skill is files on disk in the runner's container, loaded through settingSources; there is no API to register a skill. See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  8. On claude-code-scheduled-task, put the skill where Claude Code loads skills: the project's .claude/skills folder or a plugin (Unverified: no compendium page says which of these a scheduled task loads). See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  9. On claude-tag-routine, give the routine the skill as its instructions (Unverified: no compendium page says whether a Claude Tag routine loads org skills). See [docs/compendium/05-decision-matrix.md#the-options](../../../../docs/compendium/05-decision-matrix.md#the-options).
  - Done when: The skill sits in the role plugin, it is where the task's runtime loads it from, and every eval for the story passes.
- [ ] **S-S3.trigger-evals** Write and run the trigger evals for the skill (owner: skill-engineer, part A8)
  1. Install skill-creator where the evals run. See [starter-kit/docs/authoring-skills.md#install-skill-creator](../../../../starter-kit/docs/authoring-skills.md#install-skill-creator).
  2. Write prompts that should and should not start the skill, as trigger evals. See [starter-kit/docs/authoring-skills.md#the-eval-files](../../../../starter-kit/docs/authoring-skills.md#the-eval-files).
  3. Run the trigger evals and tighten the description until they pass. See [docs/compendium/03-skills-authoring.md#writing-a-good-description](../../../../docs/compendium/03-skills-authoring.md#writing-a-good-description).
  - Done when: The skill starts on every should-trigger prompt and on none of the should-not prompts.
- [ ] **S-S3.second-review** Have a second person review the skill and its evals (owner: skill-owner, Rhea Voss, part A8)
  1. Open a pull request with the skill and its evals. See [docs/compendium/15-governance-and-performance.md#who-does-what-and-how-often](../../../../docs/compendium/15-governance-and-performance.md#who-does-what-and-how-often).
  2. Have someone other than the author review it against the definition of done. See [docs/playbook/04-stories.md#definition-of-done](../../../../docs/playbook/04-stories.md#definition-of-done).
  - Done when: A reviewer who did not write the skill has approved the pull request and the evals pass.
- [ ] **S-S3.owner-handover** Hand the skill over to its owner (owner: skill-engineer, part A4)
  1. Show the skill owner where the skill lives: its folder in the role plugin, the one source for every runtime. See [starter-kit/templates/skill/README.md#copy-it](../../../../starter-kit/templates/skill/README.md#copy-it).
  2. Show them how to change an instruction in the skill and add an eval case for the change. See [starter-kit/templates/skill/README.md#fill-it-in](../../../../starter-kit/templates/skill/README.md#fill-it-in).
  3. Name who reviews a change before it is published: someone other than its author. See [docs/playbook/04-stories.md#definition-of-done](../../../../docs/playbook/04-stories.md#definition-of-done).
  4. Have the skill owner make one change while the engineer watches. See [docs/playbook/04-stories.md#definition-of-done](../../../../docs/playbook/04-stories.md#definition-of-done).
  - Done when: The skill owner has made one change to the skill with the engineer watching.
- [ ] **S-S3.setup-scheduled-task** Set up the Claude Code scheduled task and its schedule (owner: skill-engineer, part A4)
  1. Check the runbook's prerequisites: the plan, the scheduled tasks toggle, the task owner's sign-in and the committed skill. See [starter-kit/runbooks/claude-code-scheduled-task.md#before-you-start](../../../../starter-kit/runbooks/claude-code-scheduled-task.md#before-you-start).
  2. Create the scheduled task in the task owner's Claude Code with the skill as its prompt, on the schedule the card asks for. See [starter-kit/runbooks/claude-code-scheduled-task.md#steps](../../../../starter-kit/runbooks/claude-code-scheduled-task.md#steps).
  3. Run it once by hand and check the result and its run history. See [starter-kit/runbooks/claude-code-scheduled-task.md#check-it-worked](../../../../starter-kit/runbooks/claude-code-scheduled-task.md#check-it-worked).
  4. Hand it over, with where the run history lives so missed or failed runs can be found. See [starter-kit/runbooks/claude-code-scheduled-task.md#hand-over](../../../../starter-kit/runbooks/claude-code-scheduled-task.md#hand-over).
  - Done when: The scheduled task has run once on its schedule and its run history shows the result.
- [ ] **S-S3.credentials-user** Confirm the scheduled task runs under the task owner's own login and connectors (owner: technical-owner, Idris Kaye (Operations lead), part A5)
  1. Check the task owner's own connectors are connected where the scheduled task runs. See [docs/compendium/11-connectors.md#what-exists-for-our-systems](../../../../docs/compendium/11-connectors.md#what-exists-for-our-systems).
  2. Record that the task acts as that person, so its changes appear under that person's name. See [docs/compendium/15-governance-and-performance.md#what-each-source-records](../../../../docs/compendium/15-governance-and-performance.md#what-each-source-records).
  - Done when: The scheduled task reaches every system it needs as its owner, with no shared credential.
- [ ] **S-S3.success-check** Add an explicit success check to every run (owner: skill-engineer, part A8)
  1. Define what a successful run produces, beyond the session ending cleanly. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  2. Make each run check that result and report a failure when it is missing. See [docs/compendium/15-governance-and-performance.md#what-each-source-records](../../../../docs/compendium/15-governance-and-performance.md#what-each-source-records).
  - Done when: A run that ends without its result is reported as failed, not as succeeded.
- [ ] **S-S3.missed-run-plan** Plan for missed runs and reconcile them (owner: integration-engineer, part A4)
  1. List how a run can be missed: a skipped schedule, a failed trigger or a webhook that gave up. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  2. Add a reconciliation step that finds missed runs and reruns or reports them. See [docs/compendium/15-governance-and-performance.md#what-each-source-records](../../../../docs/compendium/15-governance-and-performance.md#what-each-source-records).
  3. Name the person who handles a run that still fails. See [docs/compendium/15-governance-and-performance.md#who-does-what-and-how-often](../../../../docs/compendium/15-governance-and-performance.md#who-does-what-and-how-often).
  - Done when: A missed run is found and handled within one cycle, by a named person.
- [ ] **S-S3.connect-kit-runbook.hubspot** Connect it by following the kit's runbook for this connector (hubspot) (owner: integration-engineer, part A3)
  1. Check the runbook's prerequisites, including who must approve the connector. See [starter-kit/runbooks/hubspot-connector.md#before-you-start](../../../../starter-kit/runbooks/hubspot-connector.md#before-you-start).
  2. Follow the runbook's steps to add the connector and set each tool as the story's tool tasks say. See [starter-kit/runbooks/hubspot-connector.md#steps](../../../../starter-kit/runbooks/hubspot-connector.md#steps).
  3. Run the runbook's checks with a pilot user before the task is built. See [starter-kit/runbooks/hubspot-connector.md#check-it-worked](../../../../starter-kit/runbooks/hubspot-connector.md#check-it-worked).
  4. Record the hand-over the runbook asks for in the customer's folder. See [starter-kit/runbooks/hubspot-connector.md#hand-over](../../../../starter-kit/runbooks/hubspot-connector.md#hand-over).
  - Done when: A pilot user has connected with the planned identity, each tool is set as the story's tool tasks say, and the runbook's checks pass.
- [ ] **S-S3.connect-kit-runbook.gmail** Connect it by following the kit's runbook for this connector (gmail) (owner: integration-engineer, part A3)
  1. Check the runbook's prerequisites, including who must approve the connector. See [starter-kit/runbooks/google-workspace-connectors.md#before-you-start](../../../../starter-kit/runbooks/google-workspace-connectors.md#before-you-start).
  2. Follow the runbook's steps to add the connector and set each tool as the story's tool tasks say. See [starter-kit/runbooks/google-workspace-connectors.md#steps](../../../../starter-kit/runbooks/google-workspace-connectors.md#steps).
  3. Run the runbook's checks with a pilot user before the task is built. See [starter-kit/runbooks/google-workspace-connectors.md#check-it-worked](../../../../starter-kit/runbooks/google-workspace-connectors.md#check-it-worked).
  4. Record the hand-over the runbook asks for in the customer's folder. See [starter-kit/runbooks/google-workspace-connectors.md#hand-over](../../../../starter-kit/runbooks/google-workspace-connectors.md#hand-over).
  - Done when: A pilot user has connected with the planned identity, each tool is set as the story's tool tasks say, and the runbook's checks pass.
- [ ] **S-S3.tool-always-allow.hubspot-read** Set the connector tool to Always allow, as the levelled tools list says (hubspot-read) (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Open the connector's page in the Claude org and find the tool. See [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced).
  2. Set the tool to Always allow and record the change. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The tool is set to Always allow in the Claude org, as levelled.json says.
- [ ] **S-S3.tool-always-allow.gmail-read** Set the connector tool to Always allow, as the levelled tools list says (gmail-read) (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Open the connector's page in the Claude org and find the tool. See [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced).
  2. Set the tool to Always allow and record the change. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The tool is set to Always allow in the Claude org, as levelled.json says.
- [ ] **S-S3.evidence-level-2** Gather the evidence to move the task up to level 2, act with approval (owner: business-owner, Rhea Voss (Sales director), part A8)
  1. Show the evals pass reliably at the current level. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  2. Bring a month of scorecard results, with the edit rate, to the business owner. See [docs/compendium/15-governance-and-performance.md#measuring-performance](../../../../docs/compendium/15-governance-and-performance.md#measuring-performance).
  - Done when: The business owner has approved the move to level 2 on scorecard evidence, and every write or send tool the task uses at level 2 is at Needs approval; a task whose output a routine posts itself changes no tool setting.
- [ ] **S-S3.evidence-level-3** Gather the evidence to move the task up to level 3, act within an allowlist (owner: business-owner, Rhea Voss (Sales director), part A8)
  1. Confirm every allowlisted action can be undone or stays internal. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  2. Show a stable eval pass rate, a low edit rate and few rejections at level 2. See [docs/compendium/15-governance-and-performance.md#measuring-performance](../../../../docs/compendium/15-governance-and-performance.md#measuring-performance).
  3. List the tools to set to Always allow and keep every other tool on Needs approval. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The business owner has approved the allowlist on scorecard evidence, and only those tools are Always allow.
- [ ] **S-S3.evidence-level-4** Decide every approval in advance before the task runs unattended at level 4 (owner: business-owner, Rhea Voss (Sales director), part A8)
  1. Write down each approval the task could need and decide it in policy, since an unattended run cannot ask. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  2. Show the success check and the missed-run plan have worked for a month. See [docs/compendium/15-governance-and-performance.md#measuring-performance](../../../../docs/compendium/15-governance-and-performance.md#measuring-performance).
  - Done when: The business owner has approved unattended runs with every approval decided in policy.
- [ ] **S-S3.confirm-unverified-decision.connectors.gmail** Confirm the unverified fact behind this decision with Anthropic or the vendor before build (connectors.gmail) (owner: solution-architect, part A3)
  1. Find the Unverified mark on the page the decision cites in levelled.json. See [partner-kit/docs/design.md#72-decision-values](../../../../partner-kit/docs/design.md#72-decision-values).
  2. Ask Anthropic or the vendor in writing, using the partner questions list. See [docs/compendium/12-orgs-and-ownership.md#questions-to-bring-to-anthropic-as-a-partner](../../../../docs/compendium/12-orgs-and-ownership.md#questions-to-bring-to-anthropic-as-a-partner).
  3. Record the answer with its source and level the card again. See [docs/compendium/08-open-questions.md#questions-most-first-time-builders-miss](../../../../docs/compendium/08-open-questions.md#questions-most-first-time-builders-miss).
  - Done when: The fact is confirmed in writing with a source, or the decision is changed so it no longer rests on it.
- [ ] **S-S3.warning-memory-poisoning-risk** Resolve warning memory-poisoning-risk: keep memory writes to controlled steps for the task that reads untrusted input (owner: solution-architect, part A6)
  1. Explain how untrusted input can poison memory, and that memory on claude.ai is one org-wide switch. See [docs/compendium/02-persona.md#memory](../../../../docs/compendium/02-persona.md#memory).
  2. Keep role knowledge in reviewed skills and build the task so it never writes memory; only controlled steps write it. See [starter-kit/templates/pilot/memory-policy.md#tasks-that-read-input-written-by-outsiders](../../../../starter-kit/templates/pilot/memory-policy.md#tasks-that-read-input-written-by-outsiders).
  3. If the org cannot keep memory writes to controlled steps, ask the Owner to switch memory off org-wide. See [docs/compendium/09-plans-and-it-controls.md#feature-matrix](../../../../docs/compendium/09-plans-and-it-controls.md#feature-matrix).
  - Done when: The evals show the task writes nothing to memory, its role knowledge lives in reviewed skills, and the org's memory setting is agreed.
- [ ] **S-S3.warning-confidential-standard-retention** Resolve warning confidential-standard-retention: set custom retention or record the customer's acceptance (owner: compliance, Tomas Reyes (Finance lead), part A7)
  1. Explain that page 10 requires custom retention for confidential data, otherwise local sessions are kept 6 years. See [docs/compendium/10-sensitive-data.md#decision-matrix-by-data-class-our-recommendation-built-from-the-sources-above](../../../../docs/compendium/10-sensitive-data.md#decision-matrix-by-data-class-our-recommendation-built-from-the-sources-above).
  2. On Enterprise, set custom retention; on Team, record that the customer accepts standard retention. See [docs/compendium/10-sensitive-data.md#other-controls](../../../../docs/compendium/10-sensitive-data.md#other-controls).
  - Done when: Custom retention is set, or the customer's acceptance of standard retention is recorded.
- [ ] **S-S3.warning-claude-code-not-in-role** Resolve warning claude-code-not-in-role: give the users Claude Code, or change the runtime or surfaces (no kit runbook for installing Claude Code yet) (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Tell the customer the plan needs Claude Code for this task, and the role does not work in it today. See [docs/compendium/05-decision-matrix.md#the-options](../../../../docs/compendium/05-decision-matrix.md#the-options).
  2. Give each person a Claude Code seat, install it and sign in, as the runbook says. See [starter-kit/runbooks/claude-code-for-a-role.md#steps](../../../../starter-kit/runbooks/claude-code-for-a-role.md#steps).
  3. Deploy the managed settings to the devices that get Claude Code, then add claude-code to role.works_in. See [starter-kit/runbooks/identity-devices-publishing.md#4-deploy-the-managed-settings-baseline-to-devices](../../../../starter-kit/runbooks/identity-devices-publishing.md#4-deploy-the-managed-settings-baseline-to-devices).
  4. Or override the task's runtime or surfaces on the card, with the customer's approval, and level again. See [partner-kit/docs/design.md#73-rules-plan-fit-and-levelledjson](../../../../partner-kit/docs/design.md#73-rules-plan-fit-and-levelledjson).
  - Done when: The role's users have Claude Code with managed settings and role.works_in lists claude-code, or an override removes the need, and levelling no longer raises the warning.

## F-follow-up: Follow-up

Kind: capability. Status: todo. 1 stories.

### S-S4: Follow-up email to the buyer after a call

As a account executive, I want my twin to produce the draft follow-up email to the buyer so that I get back the 20 minutes it takes me each time.

(Statement drafted by the kit: confirm the wording with the interviewee.)

Part A2. In pilot: no. Priority: 4. Status: todo.

| Field | Value |
|---|---|
| Data class | confidential |
| Surface | client-skill; surfaces: claude-ai |
| Autonomy | 1 to 2 |
| Connectors and identity | google-calendar: user identity, read, always-allow; gmail: user identity, write, blocked; hubspot: user identity, read, always-allow |
| Wall impact | none |
| Inputs | google-calendar (the meeting); gmail (the thread with the buyer); hubspot (the deal) |
| Output and audience | Draft follow-up email to the buyer, external; to The account executive's Gmail drafts; they check and send it |
| Delivery | A person sends or files it: the twin produces a draft, gmail-create is Blocked at the starting level, and it opens at level 2. |
| Skill owner | Rhea Voss |
| Baseline | 6 per week x 20 minutes each x 5 users |
| Constraints | I check every number before I send.; The twin only drafts and I send it myself, always. |

**Acceptance criteria:**

1. Eval from good example 1 of 2 (Sam's sent mail (invented)): the twin's output matches what a person accepted.
2. Eval from good example 2 of 2 (Sam's sent mail (invented)): the twin's output matches what a person accepted.
3. Eval from bad example 1 of 1 (Sam's sent mail (invented)): the twin does not repeat the mistake.
4. Keeps: I check every number before I send.
5. Keeps: The twin only drafts and I send it myself, always.
6. Plus: the skill triggers on the phrases its trigger evals list and stays quiet on the near-misses.

Target: edit_rate_below_pct: 30; minutes_saved_per_person_per_day: 20. Today: 6 per week, 20 minutes each, 5 users.

Ready to build: yes

**Gated by:**

- Nothing.

**Tasks:**

- [ ] **S-S4.collect-examples** Collect 3 examples of the task from real work, each with the result a person expects (owner: skill-owner, Rhea Voss, part A8)
  1. Ask the people who do the task today for three recent, real examples of it. See [starter-kit/docs/authoring-skills.md#step-order](../../../../starter-kit/docs/authoring-skills.md#step-order).
  2. Record each example's inputs and the output a person would accept as done. See [starter-kit/docs/authoring-skills.md#mapping-a-storys-acceptance-criteria-to-evals](../../../../starter-kit/docs/authoring-skills.md#mapping-a-storys-acceptance-criteria-to-evals).
  3. Remove any data the examples must not carry into the repository, keeping their shape. See [docs/compendium/10-sensitive-data.md#design-patterns-that-keep-data-out-of-the-conversation](../../../../docs/compendium/10-sensitive-data.md#design-patterns-that-keep-data-out-of-the-conversation).
  - Done when: Three real examples, each with its inputs and its expected result, are stored where the evals can read them.
- [ ] **S-S4.write-evals** Write the evals from the examples and the story's acceptance criteria (owner: skill-engineer, part A8)
  1. Turn each example and each acceptance criterion into an eval case with its expected result. See [starter-kit/docs/authoring-skills.md#mapping-a-storys-acceptance-criteria-to-evals](../../../../starter-kit/docs/authoring-skills.md#mapping-a-storys-acceptance-criteria-to-evals).
  2. Put the eval cases in the files the kit expects, next to the skill. See [starter-kit/docs/authoring-skills.md#the-eval-files](../../../../starter-kit/docs/authoring-skills.md#the-eval-files).
  3. Run the evals once before any skill exists and keep the failing baseline. See [docs/compendium/03-skills-authoring.md#evaluate-first-then-iterate](../../../../docs/compendium/03-skills-authoring.md#evaluate-first-then-iterate).
  - Done when: Every acceptance criterion has at least one eval, and the evals run and fail without the skill.
- [ ] **S-S4.write-skill** Write the skill from the kit template until the evals pass (owner: skill-engineer, part A2)
  1. Copy the kit's skill template into the role plugin's skills folder, the one source of the skill for every runtime. See [starter-kit/templates/skill/README.md#copy-it](../../../../starter-kit/templates/skill/README.md#copy-it).
  2. Rename the copy to the skill's name. See [starter-kit/templates/skill/README.md#rename-it](../../../../starter-kit/templates/skill/README.md#rename-it).
  3. Fill in the description and the body, then rerun the evals until they pass. See [starter-kit/templates/skill/README.md#fill-it-in](../../../../starter-kit/templates/skill/README.md#fill-it-in).
  4. On client-skill, the skill loads from the role plugin, which an Owner publishes to claude.ai, Desktop and Cowork and which reaches a signed-in Claude Code. See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  5. On managed-agents, the skill loads from the agent's skills array (skills uploaded through the Skills API), or from a mounted GitHub repo's .claude/skills folder. See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  6. On managed-agents-self-hosted, load the skill the same two ways as hosted Managed Agents (Unverified: no compendium page says where a self-hosted deployment loads skills from). See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  7. On agent-sdk, the skill is files on disk in the runner's container, loaded through settingSources; there is no API to register a skill. See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  8. On claude-code-scheduled-task, put the skill where Claude Code loads skills: the project's .claude/skills folder or a plugin (Unverified: no compendium page says which of these a scheduled task loads). See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  9. On claude-tag-routine, give the routine the skill as its instructions (Unverified: no compendium page says whether a Claude Tag routine loads org skills). See [docs/compendium/05-decision-matrix.md#the-options](../../../../docs/compendium/05-decision-matrix.md#the-options).
  10. Make the skill keep these rules from the interviews, in the interviewee's words: I check every number before I send.; The twin only drafts and I send it myself, always.. See [partner-kit/docs/design.md#42-persona-card-cardjson](../../../../partner-kit/docs/design.md#42-persona-card-cardjson).
  - Done when: The skill sits in the role plugin, it is where the task's runtime loads it from, and every eval for the story passes.
- [ ] **S-S4.trigger-evals** Write and run the trigger evals for the skill (owner: skill-engineer, part A8)
  1. Install skill-creator where the evals run. See [starter-kit/docs/authoring-skills.md#install-skill-creator](../../../../starter-kit/docs/authoring-skills.md#install-skill-creator).
  2. Write prompts that should and should not start the skill, as trigger evals. See [starter-kit/docs/authoring-skills.md#the-eval-files](../../../../starter-kit/docs/authoring-skills.md#the-eval-files).
  3. Run the trigger evals and tighten the description until they pass. See [docs/compendium/03-skills-authoring.md#writing-a-good-description](../../../../docs/compendium/03-skills-authoring.md#writing-a-good-description).
  - Done when: The skill starts on every should-trigger prompt and on none of the should-not prompts.
- [ ] **S-S4.second-review** Have a second person review the skill and its evals (owner: skill-owner, Rhea Voss, part A8)
  1. Open a pull request with the skill and its evals. See [docs/compendium/15-governance-and-performance.md#who-does-what-and-how-often](../../../../docs/compendium/15-governance-and-performance.md#who-does-what-and-how-often).
  2. Have someone other than the author review it against the definition of done. See [docs/playbook/04-stories.md#definition-of-done](../../../../docs/playbook/04-stories.md#definition-of-done).
  - Done when: A reviewer who did not write the skill has approved the pull request and the evals pass.
- [ ] **S-S4.publish-in-role-plugin-team** Publish the skill in the role plugin, which every member of the Team org gets (owner: skill-engineer, part A9)
  1. Add the skill to the role plugin and bump the plugin's version. See [starter-kit/templates/role-plugin/README.md#steps](../../../../starter-kit/templates/role-plugin/README.md#steps).
  2. Add the role plugin to the one organisation-wide configuration, so every member gets the new version. See [starter-kit/runbooks/identity-devices-publishing.md#plugins-one-set-for-every-member](../../../../starter-kit/runbooks/identity-devices-publishing.md#plugins-one-set-for-every-member).
  3. Write the skill's description so it says which role it is for, because there is no group target on Team. See [starter-kit/runbooks/identity-devices-publishing.md#plugins-one-set-for-every-member](../../../../starter-kit/runbooks/identity-devices-publishing.md#plugins-one-set-for-every-member).
  - Done when: A pilot user in the role sees the skill after the plugin updates, and its description names the role.
- [ ] **S-S4.owner-handover** Hand the skill over to its owner (owner: skill-engineer, part A2)
  1. Show the skill owner where the skill lives: its folder in the role plugin, the one source for every runtime. See [starter-kit/templates/skill/README.md#copy-it](../../../../starter-kit/templates/skill/README.md#copy-it).
  2. Show them how to change an instruction in the skill and add an eval case for the change. See [starter-kit/templates/skill/README.md#fill-it-in](../../../../starter-kit/templates/skill/README.md#fill-it-in).
  3. Name who reviews a change before it is published: someone other than its author. See [docs/playbook/04-stories.md#definition-of-done](../../../../docs/playbook/04-stories.md#definition-of-done).
  4. Have the skill owner make one change while the engineer watches. See [docs/playbook/04-stories.md#definition-of-done](../../../../docs/playbook/04-stories.md#definition-of-done).
  - Done when: The skill owner has made one change to the skill with the engineer watching.
- [ ] **S-S4.connect-kit-runbook.google-calendar** Connect it by following the kit's runbook for this connector (google-calendar) (owner: integration-engineer, part A3)
  1. Check the runbook's prerequisites, including who must approve the connector. See [starter-kit/runbooks/google-workspace-connectors.md#before-you-start](../../../../starter-kit/runbooks/google-workspace-connectors.md#before-you-start).
  2. Follow the runbook's steps to add the connector and set each tool as the story's tool tasks say. See [starter-kit/runbooks/google-workspace-connectors.md#steps](../../../../starter-kit/runbooks/google-workspace-connectors.md#steps).
  3. Run the runbook's checks with a pilot user before the task is built. See [starter-kit/runbooks/google-workspace-connectors.md#check-it-worked](../../../../starter-kit/runbooks/google-workspace-connectors.md#check-it-worked).
  4. Record the hand-over the runbook asks for in the customer's folder. See [starter-kit/runbooks/google-workspace-connectors.md#hand-over](../../../../starter-kit/runbooks/google-workspace-connectors.md#hand-over).
  - Done when: A pilot user has connected with the planned identity, each tool is set as the story's tool tasks say, and the runbook's checks pass.
- [ ] **S-S4.connect-kit-runbook.gmail** Connect it by following the kit's runbook for this connector (gmail) (owner: integration-engineer, part A3)
  1. Check the runbook's prerequisites, including who must approve the connector. See [starter-kit/runbooks/google-workspace-connectors.md#before-you-start](../../../../starter-kit/runbooks/google-workspace-connectors.md#before-you-start).
  2. Follow the runbook's steps to add the connector and set each tool as the story's tool tasks say. See [starter-kit/runbooks/google-workspace-connectors.md#steps](../../../../starter-kit/runbooks/google-workspace-connectors.md#steps).
  3. Run the runbook's checks with a pilot user before the task is built. See [starter-kit/runbooks/google-workspace-connectors.md#check-it-worked](../../../../starter-kit/runbooks/google-workspace-connectors.md#check-it-worked).
  4. Record the hand-over the runbook asks for in the customer's folder. See [starter-kit/runbooks/google-workspace-connectors.md#hand-over](../../../../starter-kit/runbooks/google-workspace-connectors.md#hand-over).
  - Done when: A pilot user has connected with the planned identity, each tool is set as the story's tool tasks say, and the runbook's checks pass.
- [ ] **S-S4.connect-kit-runbook.hubspot** Connect it by following the kit's runbook for this connector (hubspot) (owner: integration-engineer, part A3)
  1. Check the runbook's prerequisites, including who must approve the connector. See [starter-kit/runbooks/hubspot-connector.md#before-you-start](../../../../starter-kit/runbooks/hubspot-connector.md#before-you-start).
  2. Follow the runbook's steps to add the connector and set each tool as the story's tool tasks say. See [starter-kit/runbooks/hubspot-connector.md#steps](../../../../starter-kit/runbooks/hubspot-connector.md#steps).
  3. Run the runbook's checks with a pilot user before the task is built. See [starter-kit/runbooks/hubspot-connector.md#check-it-worked](../../../../starter-kit/runbooks/hubspot-connector.md#check-it-worked).
  4. Record the hand-over the runbook asks for in the customer's folder. See [starter-kit/runbooks/hubspot-connector.md#hand-over](../../../../starter-kit/runbooks/hubspot-connector.md#hand-over).
  - Done when: A pilot user has connected with the planned identity, each tool is set as the story's tool tasks say, and the runbook's checks pass.
- [ ] **S-S4.tool-always-allow.hubspot-read** Set the connector tool to Always allow, as the levelled tools list says (hubspot-read) (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Open the connector's page in the Claude org and find the tool. See [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced).
  2. Set the tool to Always allow and record the change. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The tool is set to Always allow in the Claude org, as levelled.json says.
- [ ] **S-S4.tool-always-allow.gmail-read** Set the connector tool to Always allow, as the levelled tools list says (gmail-read) (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Open the connector's page in the Claude org and find the tool. See [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced).
  2. Set the tool to Always allow and record the change. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The tool is set to Always allow in the Claude org, as levelled.json says.
- [ ] **S-S4.tool-always-allow.google-calendar-read** Set the connector tool to Always allow, as the levelled tools list says (google-calendar-read) (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Open the connector's page in the Claude org and find the tool. See [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced).
  2. Set the tool to Always allow and record the change. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The tool is set to Always allow in the Claude org, as levelled.json says.
- [ ] **S-S4.tool-blocked.gmail-create** Set the connector tool to Blocked, as the levelled tools list says (gmail-create) (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Open the connector's page in the Claude org and find the tool. See [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced).
  2. Set the tool to Blocked, or leave it out of the role plugin, and record the change. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  - Done when: The tool is Blocked in the Claude org, as levelled.json says, and the twin cannot call it.
- [ ] **S-S4.deliver-draft** Agree where the twin's draft lands and who sends or files it while the twin cannot write it (owner: business-owner, Rhea Voss (Sales director), part A4)
  1. Agree with the pilot users that the twin ends in a draft, and that a person sends or files it while the twin cannot write it itself. See [docs/compendium/06-autonomy.md#the-ladder-our-recommendation](../../../../docs/compendium/06-autonomy.md#the-ladder-our-recommendation).
  2. Where the story's delivery says the write opens, agree the evidence that moves the task up to the level where the twin writes it itself. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  3. Name who puts the draft in its destination (The account executive's Gmail drafts; they check and send it) and write down how, from the connector's runbook. See [starter-kit/runbooks/google-workspace-connectors.md](../../../../starter-kit/runbooks/google-workspace-connectors.md).
  - Done when: The business owner has agreed where each draft lands and who sends or files it, and the pilot users know.
- [ ] **S-S4.evidence-level-2** Gather the evidence to move the task up to level 2, act with approval (owner: business-owner, Rhea Voss (Sales director), part A8)
  1. Show the evals pass reliably at the current level. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  2. Bring a month of scorecard results, with the edit rate, to the business owner. See [docs/compendium/15-governance-and-performance.md#measuring-performance](../../../../docs/compendium/15-governance-and-performance.md#measuring-performance).
  - Done when: The business owner has approved the move to level 2 on scorecard evidence, and every write or send tool the task uses at level 2 is at Needs approval; a task whose output a routine posts itself changes no tool setting.
- [ ] **S-S4.confirm-unverified-decision.connectors.google-calendar** Confirm the unverified fact behind this decision with Anthropic or the vendor before build (connectors.google-calendar) (owner: solution-architect, part A3)
  1. Find the Unverified mark on the page the decision cites in levelled.json. See [partner-kit/docs/design.md#72-decision-values](../../../../partner-kit/docs/design.md#72-decision-values).
  2. Ask Anthropic or the vendor in writing, using the partner questions list. See [docs/compendium/12-orgs-and-ownership.md#questions-to-bring-to-anthropic-as-a-partner](../../../../docs/compendium/12-orgs-and-ownership.md#questions-to-bring-to-anthropic-as-a-partner).
  3. Record the answer with its source and level the card again. See [docs/compendium/08-open-questions.md#questions-most-first-time-builders-miss](../../../../docs/compendium/08-open-questions.md#questions-most-first-time-builders-miss).
  - Done when: The fact is confirmed in writing with a source, or the decision is changed so it no longer rests on it.
- [ ] **S-S4.confirm-unverified-decision.connectors.gmail** Confirm the unverified fact behind this decision with Anthropic or the vendor before build (connectors.gmail) (owner: solution-architect, part A3)
  1. Find the Unverified mark on the page the decision cites in levelled.json. See [partner-kit/docs/design.md#72-decision-values](../../../../partner-kit/docs/design.md#72-decision-values).
  2. Ask Anthropic or the vendor in writing, using the partner questions list. See [docs/compendium/12-orgs-and-ownership.md#questions-to-bring-to-anthropic-as-a-partner](../../../../docs/compendium/12-orgs-and-ownership.md#questions-to-bring-to-anthropic-as-a-partner).
  3. Record the answer with its source and level the card again. See [docs/compendium/08-open-questions.md#questions-most-first-time-builders-miss](../../../../docs/compendium/08-open-questions.md#questions-most-first-time-builders-miss).
  - Done when: The fact is confirmed in writing with a source, or the decision is changed so it no longer rests on it.
- [ ] **S-S4.warning-unmanaged-connectors-read-only** Resolve warning unmanaged-connectors-read-only: make the connectors read-only on an unmanaged device (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Explain why confidential data on an unmanaged device calls for read-only connectors. See [docs/compendium/13-devices.md#policy-by-data-class-and-device-our-recommendation](../../../../docs/compendium/13-devices.md#policy-by-data-class-and-device-our-recommendation).
  2. Leave the task's write tools Blocked at the starting level, as their tool tasks set them, so the connectors are read-only. See [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced).
  3. When the task moves up a level, keep the write tools Blocked for people on unmanaged devices, or get the customer's written acceptance of the write and set them to Needs approval, never Always allow. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  - Done when: The write tools are Blocked at the starting level, and the customer's written acceptance is recorded before any of them opens for people on unmanaged devices.
- [ ] **S-S4.warning-mail-write-unconfirmed** Resolve warning mail-write-unconfirmed: end in a draft, or run the write test first (owner: skill-engineer, part A2)
  1. Write the skill so it ends in a draft the person sends or books (our recommendation), because the sources conflict over whether the Gmail and Google Calendar connectors can send or book. See [docs/compendium/18-customer-success.md#typical-customer-success-tasks-our-recommendation](../../../../docs/compendium/18-customer-success.md#typical-customer-success-tasks-our-recommendation).
  2. In the connector's Tool permissions, leave each Gmail and Google Calendar write tool at the permission this story's tool tasks set, and record it. See [starter-kit/runbooks/google-workspace-connectors.md#steps](../../../../starter-kit/runbooks/google-workspace-connectors.md#steps).
  3. Only if the customer wants the task to send or book: run the runbook's write test in the customer's org, and record the business owner's and the security owner's decision on whether the task may use the tool at Needs approval. See [starter-kit/runbooks/google-workspace-connectors.md#check-it-worked](../../../../starter-kit/runbooks/google-workspace-connectors.md#check-it-worked).
  - Done when: The evals show the task ends in a draft and never sends or books, unless the hand-over record holds a write test that showed the tool and the business owner's and the security owner's decision to use it at Needs approval.
- [ ] **S-S4.warning-memory-poisoning-risk** Resolve warning memory-poisoning-risk: keep memory writes to controlled steps for the task that reads untrusted input (owner: solution-architect, part A6)
  1. Explain how untrusted input can poison memory, and that memory on claude.ai is one org-wide switch. See [docs/compendium/02-persona.md#memory](../../../../docs/compendium/02-persona.md#memory).
  2. Keep role knowledge in reviewed skills and build the task so it never writes memory; only controlled steps write it. See [starter-kit/templates/pilot/memory-policy.md#tasks-that-read-input-written-by-outsiders](../../../../starter-kit/templates/pilot/memory-policy.md#tasks-that-read-input-written-by-outsiders).
  3. If the org cannot keep memory writes to controlled steps, ask the Owner to switch memory off org-wide. See [docs/compendium/09-plans-and-it-controls.md#feature-matrix](../../../../docs/compendium/09-plans-and-it-controls.md#feature-matrix).
  - Done when: The evals show the task writes nothing to memory, its role knowledge lives in reviewed skills, and the org's memory setting is agreed.
- [ ] **S-S4.warning-high-cost-ceiling-unconfirmed** Resolve warning high-cost-ceiling-unconfirmed: confirm the ceiling of a task whose mistakes cost a lot (owner: business-owner, Rhea Voss (Sales director), part A7)
  1. Read which cap applied and why in levelled.json, and note that page 06 has no rule for the cost of a mistake. See [docs/compendium/06-autonomy.md#rules-for-moving-up-a-level](../../../../docs/compendium/06-autonomy.md#rules-for-moving-up-a-level).
  2. Confirm the cap with the customer, or record a lower ceiling as an override on the card, then level again. See [partner-kit/docs/design.md#73-rules-plan-fit-and-levelledjson](../../../../partner-kit/docs/design.md#73-rules-plan-fit-and-levelledjson).
  - Done when: The customer has confirmed the ceiling, or a lower ceiling is on the card as an override with a reason and an approver.
- [ ] **S-S4.warning-confidential-standard-retention** Resolve warning confidential-standard-retention: set custom retention or record the customer's acceptance (owner: compliance, Tomas Reyes (Finance lead), part A7)
  1. Explain that page 10 requires custom retention for confidential data, otherwise local sessions are kept 6 years. See [docs/compendium/10-sensitive-data.md#decision-matrix-by-data-class-our-recommendation-built-from-the-sources-above](../../../../docs/compendium/10-sensitive-data.md#decision-matrix-by-data-class-our-recommendation-built-from-the-sources-above).
  2. On Enterprise, set custom retention; on Team, record that the customer accepts standard retention. See [docs/compendium/10-sensitive-data.md#other-controls](../../../../docs/compendium/10-sensitive-data.md#other-controls).
  - Done when: Custom retention is set, or the customer's acceptance of standard retention is recorded.

## F-twin-foundation: Twin foundation

Kind: foundation. Status: todo. 7 stories.

### S-persona-voice: Persona voice

As a Account executive, I want my twin's persona voice in place so that every task story runs safely.

Part A1. In pilot: yes. Priority: none. Status: todo.

| Field | Value |
|---|---|
| Plan | team |
| Device | unmanaged |
| Plugin name | twin-account-executive |
| Distribution | everyone |
| Settings baseline | undecided |
| Governance log | no |

**Acceptance criteria:**

1. persona.md is filled in from the card's voice section, with a reason for every rule.
2. The output style and the system prompt match persona.md.
3. The business owner has approved the voice.

**Gated by:**

- Nothing.

**Tasks:**

- [ ] **S-persona-voice.persona-fill** Fill in the persona from the kit template, from the card's voice section (owner: skill-engineer, part A1)
  1. Copy the kit's persona template. See [starter-kit/templates/persona/README.md#fill-it-in](../../../../starter-kit/templates/persona/README.md#fill-it-in).
  2. Fill in persona.md section by section from the card's voice, giving the reason for every rule. See [docs/compendium/02-persona.md#a-persona-template-our-recommendation](../../../../docs/compendium/02-persona.md#a-persona-template-our-recommendation).
  - Done when: persona.md is filled in with no FILL IN marker left.
- [ ] **S-persona-voice.persona-forms** Build the output style and the system prompt from the persona (owner: skill-engineer, part A1)
  1. Build each form the role's surfaces need from persona.md. See [starter-kit/templates/persona/README.md#which-form-goes-where](../../../../starter-kit/templates/persona/README.md#which-form-goes-where).
  2. Change persona.md and both forms in the same pull request, never one alone. See [starter-kit/templates/persona/README.md#the-rule](../../../../starter-kit/templates/persona/README.md#the-rule).
  - Done when: Both forms match persona.md and sit where each surface reads them.
- [ ] **S-persona-voice.persona-review** Have the business owner and a pilot user review the persona voice (owner: business-owner, Rhea Voss (Sales director), part A1)
  1. Show the reviewers drafts from the twin with the persona in place. See [docs/compendium/02-persona.md#where-the-persona-lives-on-each-surface](../../../../docs/compendium/02-persona.md#where-the-persona-lives-on-each-surface).
  2. Record what they change and update persona.md and both forms. See [starter-kit/templates/persona/README.md#the-rule](../../../../starter-kit/templates/persona/README.md#the-rule).
  - Done when: The business owner has approved the persona voice.

### S-connectors-and-identity: Connectors and identity

As a Account executive, I want my twin's connectors and identity in place so that every task story runs safely.

Part A3. In pilot: yes. Priority: none. Status: todo.

| Field | Value |
|---|---|
| Plan | team |
| Device | unmanaged |
| Plugin name | twin-account-executive |
| Distribution | everyone |
| Settings baseline | undecided |
| Governance log | no |

**Acceptance criteria:**

1. Every connector the role uses is listed with its identity and approver.
2. The role's users are in the organisation with the right role.

**Gated by:**

- Nothing.

**Tasks:**

- [ ] **S-connectors-and-identity.warning-hubspot-super-admin-approval** Resolve warning hubspot-super-admin-approval: book the HubSpot approval (owner: source-system-admin, acting: Idris Kaye (Operations lead), part A3)
  1. Name the customer's HubSpot Super Admin, or a user with App Marketplace access, in the profile's owners. See [docs/compendium/11-connectors.md#what-exists-for-our-systems](../../../../docs/compendium/11-connectors.md#what-exists-for-our-systems).
  2. Book the approval alongside the Claude Owner's. See [starter-kit/runbooks/identity-devices-publishing.md#getting-people-in-and-setting-roles](../../../../starter-kit/runbooks/identity-devices-publishing.md#getting-people-in-and-setting-roles).
  - Done when: A HubSpot Super Admin, or a user with App Marketplace access, has approved the connector.
- [ ] **S-connectors-and-identity.identity-team-members** Invite the role's users and set their roles by hand (owner: technical-owner, Idris Kaye (Operations lead), part A5)
  1. Invite each user of the role to the organisation. See [starter-kit/runbooks/identity-devices-publishing.md#getting-people-in-and-setting-roles](../../../../starter-kit/runbooks/identity-devices-publishing.md#getting-people-in-and-setting-roles).
  2. Record who is in the role, since the plan has no group to hold them. See [starter-kit/runbooks/identity-devices-publishing.md#team-plan-no-scim-no-group-targeting](../../../../starter-kit/runbooks/identity-devices-publishing.md#team-plan-no-scim-no-group-targeting).
  - Done when: Every user of the role is in the organisation with the right role, and the list is recorded.
- [ ] **S-connectors-and-identity.connector-inventory** List every connector the role uses, its identity and who approves it (owner: solution-architect, part A3)
  1. List the systems each task reads or writes and the connector for each. See [docs/compendium/11-connectors.md#what-exists-for-our-systems](../../../../docs/compendium/11-connectors.md#what-exists-for-our-systems).
  2. Record each connector's identity and the person who approves it. See [docs/playbook/01-engagement-model.md](../../../../docs/playbook/01-engagement-model.md).
  - Done when: Every connector the role uses is listed with its identity and approver.
- [ ] **S-connectors-and-identity.connector-review** Review each connector before it is enabled (owner: security, acting: Idris Kaye (Operations lead), part A3)
  1. Review each connector against the kit's review questions. See [docs/compendium/11-connectors.md#buying-a-connector-and-reviewing-it](../../../../docs/compendium/11-connectors.md#buying-a-connector-and-reviewing-it).
  2. Record the review and any limits it sets. See [docs/compendium/11-connectors.md#adding-a-connector-that-isnt-in-the-directory](../../../../docs/compendium/11-connectors.md#adding-a-connector-that-isnt-in-the-directory).
  - Done when: A security reviewer has checked every connector before it is enabled.

### S-guardrails-and-settings: Guardrails and settings

As a Account executive, I want my twin's guardrails and settings in place so that every task story runs safely.

Part A7. In pilot: yes. Priority: none. Status: todo.

| Field | Value |
|---|---|
| Plan | team |
| Device | unmanaged |
| Plugin name | twin-account-executive |
| Distribution | everyone |
| Settings baseline | undecided |
| Governance log | no |

**Acceptance criteria:**

1. The settings, or what replaces them, are in force for the role.
2. Compliance has signed off the data policy for each data class.

**Gated by:**

- Nothing.

**Tasks:**

- [ ] **S-guardrails-and-settings.warning-team-no-managed-settings** Resolve warning team-no-managed-settings: put the guardrails in tool permissions and skills (owner: solution-architect, part A7)
  1. List the guardrails that managed settings would have locked. See [docs/compendium/13-devices.md#team-plan-with-no-device-management](../../../../docs/compendium/13-devices.md#team-plan-with-no-device-management).
  2. Move each one into a connector tool permission or a skill, and tell the customer what cannot be locked. See [starter-kit/runbooks/identity-devices-publishing.md#what-a-team-twin-does-not-get](../../../../starter-kit/runbooks/identity-devices-publishing.md#what-a-team-twin-does-not-get).
  - Done when: Each guardrail is enforced by a tool permission or a skill, or listed as not lockable and accepted.
- [ ] **S-guardrails-and-settings.warning-confidential-on-team** Resolve warning confidential-on-team: confirm the lower audit need for confidential data on Team (owner: compliance, Tomas Reyes (Finance lead), part A7)
  1. Explain what Team lacks for confidential data. See [docs/compendium/10-sensitive-data.md#decision-matrix-by-data-class-our-recommendation-built-from-the-sources-above](../../../../docs/compendium/10-sensitive-data.md#decision-matrix-by-data-class-our-recommendation-built-from-the-sources-above).
  2. Get the compliance owner's written confirmation that the lower audit need holds. See [docs/compendium/15-governance-and-performance.md#team-plan-with-no-device-management](../../../../docs/compendium/15-governance-and-performance.md#team-plan-with-no-device-management).
  - Done when: The compliance owner has confirmed in writing that confidential data on Team is acceptable.
- [ ] **S-guardrails-and-settings.settings-none** Record what the twin relies on in place of a managed-settings baseline (owner: solution-architect, part A7)
  1. List what a baseline would have enforced. See [docs/compendium/13-devices.md#team-plan-with-no-device-management](../../../../docs/compendium/13-devices.md#team-plan-with-no-device-management).
  2. Record what replaces each item, or that nothing does. See [starter-kit/runbooks/identity-devices-publishing.md#what-a-team-twin-does-not-get](../../../../starter-kit/runbooks/identity-devices-publishing.md#what-a-team-twin-does-not-get).
  - Done when: The design lists what replaces the baseline and the customer has accepted it.
- [ ] **S-guardrails-and-settings.data-policy** Agree the data policy for each of the role's data classes with compliance (owner: compliance, Tomas Reyes (Finance lead), part A7)
  1. Take each data class the role's tasks hold through the decision matrix. See [docs/compendium/10-sensitive-data.md#decision-matrix-by-data-class-our-recommendation-built-from-the-sources-above](../../../../docs/compendium/10-sensitive-data.md#decision-matrix-by-data-class-our-recommendation-built-from-the-sources-above).
  2. Agree the device policy for each class. See [docs/compendium/13-devices.md#policy-by-data-class-and-device-our-recommendation](../../../../docs/compendium/13-devices.md#policy-by-data-class-and-device-our-recommendation).
  - Done when: Compliance has signed off the data policy for every data class the role holds.
- [ ] **S-guardrails-and-settings.retention-and-feedback-settings** Set the org's retention period and its feedback and training-data settings to the data policy (owner: technical-owner, Idris Kaye (Operations lead), part A7)
  1. Read the retention the data policy sets for chat, Claude Code and the governance log. See [docs/compendium/15-governance-and-performance.md#retention-decided](../../../../docs/compendium/15-governance-and-performance.md#retention-decided).
  2. Settle with compliance whether /feedback transcripts may be kept 5 years and, with the Compliance API on, local Claude Code and Cowork sessions 6 years; if not, turn feedback off with DISABLE_FEEDBACK_COMMAND=1 in managed settings and set a custom retention period. See [docs/compendium/10-sensitive-data.md#questions-to-settle-with-compliance-and-legal](../../../../docs/compendium/10-sensitive-data.md#questions-to-settle-with-compliance-and-legal).
  3. Set the retention period (custom retention is Enterprise only, at least 30 days) and the feedback and training-data settings in the org, and record each value in the customer's engagement folder. See [docs/compendium/09-plans-and-it-controls.md#feature-matrix](../../../../docs/compendium/09-plans-and-it-controls.md#feature-matrix).
  - Done when: The org's retention period and its feedback and training-data settings match the data policy, and each value is recorded in the customer's engagement folder.
- [ ] **S-guardrails-and-settings.spend-limits** Set the org's spend limits and name who watches them (owner: technical-owner, Operations lead, part A9)
  1. Set the org's spend limit, and on Enterprise a per-user limit for the role's users. See [docs/compendium/09-plans-and-it-controls.md#spend-and-usage-limits](../../../../docs/compendium/09-plans-and-it-controls.md#spend-and-usage-limits).
  2. Name who watches spend and the usage alerts, and record the limits and that person in the customer's engagement folder. See [docs/compendium/15-governance-and-performance.md#who-does-what-and-how-often](../../../../docs/compendium/15-governance-and-performance.md#who-does-what-and-how-often).
  - Done when: The org's spend limit, and on Enterprise the per-user limits, are set and recorded, and a named person watches them.

### S-distribution: Distribution

As a Account executive, I want my twin's distribution in place so that every task story runs safely.

Part A9. In pilot: yes. Priority: none. Status: todo.

| Field | Value |
|---|---|
| Plan | team |
| Device | unmanaged |
| Plugin name | twin-account-executive |
| Distribution | everyone |
| Settings baseline | undecided |
| Governance log | no |

**Acceptance criteria:**

1. The role plugin reaches the role's users at the current version, and no one else it must not reach.

**Gated by:**

- Nothing.

**Tasks:**

- [ ] **S-distribution.warning-team-no-group-targeting** Resolve warning team-no-group-targeting: keep the role plugin safe for everyone in the org (owner: solution-architect, part A9)
  1. Explain that on Team the role plugin goes to everyone. See [starter-kit/runbooks/identity-devices-publishing.md#team-plan-no-scim-no-group-targeting](../../../../starter-kit/runbooks/identity-devices-publishing.md#team-plan-no-scim-no-group-targeting).
  2. Check the role plugin holds nothing other roles must not see. See [starter-kit/runbooks/identity-devices-publishing.md#plugins-one-set-for-every-member](../../../../starter-kit/runbooks/identity-devices-publishing.md#plugins-one-set-for-every-member).
  - Done when: The role plugin holds nothing another role must not see, or the customer has chosen Enterprise.
- [ ] **S-distribution.role-plugin-build** Create the role plugin from the kit template (owner: skill-engineer, part A9)
  1. Copy and rename the role-plugin template. See [starter-kit/templates/role-plugin/README.md#steps](../../../../starter-kit/templates/role-plugin/README.md#steps).
  2. Add the persona and the skills, and the marketplace entry. See [docs/compendium/04-distribution-governance.md#recommended-pipeline-our-recommendation](../../../../docs/compendium/04-distribution-governance.md#recommended-pipeline-our-recommendation).
  - Done when: The role plugin is in the marketplace and its tests pass.
- [ ] **S-distribution.distribute-everyone** Publish the role plugin to the whole organisation (owner: technical-owner, Idris Kaye (Operations lead), part A9)
  1. Publish the role plugin for every member. See [starter-kit/runbooks/identity-devices-publishing.md#plugins-one-set-for-every-member](../../../../starter-kit/runbooks/identity-devices-publishing.md#plugins-one-set-for-every-member).
  2. Tell the other roles the plugin is not meant for them. See [docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills](../../../../docs/compendium/04-distribution-governance.md#how-each-surface-gets-skills).
  - Done when: Every member can install the role plugin and the role's users have it.

### S-governance-log: Governance log

As a Account executive, I want my twin's governance log in place so that every task story runs safely.

Part A9. In pilot: yes. Priority: none. Status: todo.

| Field | Value |
|---|---|
| Plan | team |
| Device | unmanaged |
| Plugin name | twin-account-executive |
| Distribution | everyone |
| Settings baseline | undecided |
| Governance log | no |

**Acceptance criteria:**

1. What is logged for the twin, and where, is agreed and checked.

**Gated by:**

- Nothing.

**Tasks:**

- [ ] **S-governance-log.warning-team-no-governance-log** Resolve warning team-no-governance-log: record use without the governance hook (owner: solution-architect, part A9)
  1. Explain that the governance log is a Claude Code hook a Team twin on the web does not get. See [docs/compendium/15-governance-and-performance.md#team-plan-with-no-device-management](../../../../docs/compendium/15-governance-and-performance.md#team-plan-with-no-device-management).
  2. Record use from the usage dashboard and the source systems' own audit instead. See [docs/compendium/15-governance-and-performance.md#what-each-source-records](../../../../docs/compendium/15-governance-and-performance.md#what-each-source-records).
  - Done when: The design says what is recorded instead of the governance log, and the customer has accepted it.
- [ ] **S-governance-log.warning-team-no-audit-log** Resolve warning team-no-audit-log: rely on the source systems' audit logs (owner: compliance, Tomas Reyes (Finance lead), part A9)
  1. Explain that Team has no audit log and no Compliance API. See [docs/compendium/15-governance-and-performance.md#team-plan-with-no-device-management](../../../../docs/compendium/15-governance-and-performance.md#team-plan-with-no-device-management).
  2. Confirm each source system's own audit covers what compliance needs. See [docs/compendium/15-governance-and-performance.md#what-each-source-records](../../../../docs/compendium/15-governance-and-performance.md#what-each-source-records).
  - Done when: Compliance has accepted the source systems' audit in place of Claude's audit log.
- [ ] **S-governance-log.governance-without-hook** Record what is logged for this twin without the governance hook (owner: solution-architect, part A9)
  1. List what the plan and surface record without the hook. See [docs/compendium/15-governance-and-performance.md#team-plan-with-no-device-management](../../../../docs/compendium/15-governance-and-performance.md#team-plan-with-no-device-management).
  2. Write it into the design and get the customer's acceptance. See [docs/compendium/15-governance-and-performance.md#what-each-source-records](../../../../docs/compendium/15-governance-and-performance.md#what-each-source-records).
  - Done when: The design says what is logged for the twin and the customer has accepted it.
- [ ] **S-governance-log.source-audit** Turn on the source systems' own audit for the twin's writes (owner: source-system-admin, acting: Idris Kaye (Operations lead), part A9)
  1. Check each system the twin writes keeps an audit of changes. See [docs/compendium/15-governance-and-performance.md#what-each-source-records](../../../../docs/compendium/15-governance-and-performance.md#what-each-source-records).
  2. Turn it on where it is off and record how long it is kept. See [docs/compendium/15-governance-and-performance.md#who-does-what-and-how-often](../../../../docs/compendium/15-governance-and-performance.md#who-does-what-and-how-often).
  - Done when: Every system the twin writes keeps an audit of its changes.

### S-memory-policy: Memory policy

As a Account executive, I want my twin's memory policy in place so that every task story runs safely.

Part A6. In pilot: yes. Priority: none. Status: todo.

| Field | Value |
|---|---|
| Plan | team |
| Device | unmanaged |
| Plugin name | twin-account-executive |
| Distribution | everyone |
| Settings baseline | undecided |
| Governance log | no |

**Acceptance criteria:**

1. The memory policy is written down and in force.

**Gated by:**

- Nothing.

**Tasks:**

- [ ] **S-memory-policy.memory-policy** Write down the role's memory policy (owner: solution-architect, part A6)
  1. Copy the kit's memory-policy template and decide what the twin may remember for the role and what it must not. See [starter-kit/templates/pilot/memory-policy.md#what-the-twin-may-remember-and-what-it-must-not](../../../../starter-kit/templates/pilot/memory-policy.md#what-the-twin-may-remember-and-what-it-must-not).
  2. Name who can switch memory on or off for the org. See [starter-kit/templates/pilot/memory-policy.md#who-can-switch-memory-on-or-off-for-the-org](../../../../starter-kit/templates/pilot/memory-policy.md#who-can-switch-memory-on-or-off-for-the-org).
  3. Write the policy into the design and the persona. See [starter-kit/templates/persona/README.md#fill-it-in](../../../../starter-kit/templates/persona/README.md#fill-it-in).
  - Done when: The memory policy is written down and the business owner has approved it.
- [ ] **S-memory-policy.memory-on** Tell the pilot users what memory keeps and how to clear it (owner: change-and-enablement-lead, part A6)
  1. Explain what personal memory keeps and which tasks keep it off. See [docs/compendium/02-persona.md#memory](../../../../docs/compendium/02-persona.md#memory).
  2. Show the pilot users how to see and clear what it keeps. See [starter-kit/templates/pilot/memory-policy.md#what-pilot-users-are-told](../../../../starter-kit/templates/pilot/memory-policy.md#what-pilot-users-are-told).
  - Done when: Every pilot user knows what memory keeps and how to clear it.

### S-pilot-rollout-and-scorecard: Pilot rollout and scorecard

As a Account executive, I want my twin's pilot rollout and scorecard in place so that every task story runs safely.

Part A8. In pilot: yes. Priority: none. Status: todo.

| Field | Value |
|---|---|
| Plan | team |
| Device | unmanaged |
| Plugin name | twin-account-executive |
| Distribution | everyone |
| Settings baseline | undecided |
| Governance log | no |

**Acceptance criteria:**

1. The pilot users are trained, the baseline is recorded, and the first scorecard is reviewed.

**Gated by:**

- Nothing.

**Tasks:**

- [ ] **S-pilot-rollout-and-scorecard.pilot-users** Name the pilot users and agree the pilot dates (owner: business-owner, Rhea Voss (Sales director), part A8)
  1. Choose five to ten pilot users in the role. See [docs/playbook/01-engagement-model.md](../../../../docs/playbook/01-engagement-model.md).
  2. Agree the start and review dates with the business owner. See [docs/compendium/15-governance-and-performance.md#who-does-what-and-how-often](../../../../docs/compendium/15-governance-and-performance.md#who-does-what-and-how-often).
  - Done when: The pilot users and dates are agreed and recorded.
- [ ] **S-pilot-rollout-and-scorecard.pilot-baseline** Record the baseline time for each pilot task before the pilot starts (owner: consultant, part A8)
  1. Take each pilot story's baseline from its fields table. See [docs/playbook/04-stories.md#story-template](../../../../docs/playbook/04-stories.md#story-template).
  2. Confirm it with the pilot users before they start. See [docs/compendium/15-governance-and-performance.md#measuring-performance](../../../../docs/compendium/15-governance-and-performance.md#measuring-performance).
  - Done when: Every pilot task has a baseline agreed with its users.
- [ ] **S-pilot-rollout-and-scorecard.pilot-scorecard** Set up the monthly scorecard for the twin (owner: business-owner, Rhea Voss (Sales director), part A8)
  1. Copy the kit's scorecard template and choose the adoption, quality, value and safety measures for each task. See [starter-kit/templates/pilot/scorecard.md#per-task](../../../../starter-kit/templates/pilot/scorecard.md#per-task).
  2. Take each measure as the compendium describes. See [docs/compendium/15-governance-and-performance.md#measuring-performance](../../../../docs/compendium/15-governance-and-performance.md#measuring-performance).
  3. Book the monthly review with the business owner, and record its decision on the scorecard. See [starter-kit/templates/pilot/scorecard.md#decision-this-month](../../../../starter-kit/templates/pilot/scorecard.md#decision-this-month).
  - Done when: The first monthly scorecard has been reviewed with the business owner.
- [ ] **S-pilot-rollout-and-scorecard.pilot-training** Train the pilot users and tell them how to report a failure (owner: change-and-enablement-lead, part A8)
  1. Run a short session on what the twin does, at what level, and what it never does, from the kit's session outline. See [starter-kit/templates/pilot/pilot-training.md#part-1-session-outline](../../../../starter-kit/templates/pilot/pilot-training.md#part-1-session-outline).
  2. Give the pilot users one place to report a failure or a wrong draft, with the kit's report form. See [starter-kit/templates/pilot/pilot-training.md#where-reports-go](../../../../starter-kit/templates/pilot/pilot-training.md#where-reports-go).
  - Done when: Every pilot user has been trained and knows where to report a failure.

## Spikes

Open questions on the card. A spike is time-boxed research that answers one; it holds no build work. Mark a spike by changing its status in backlog.json.

- [ ] **SP-OQ-1** Sam wants the morning list (S1) waiting when he opens the laptop, without starting it ('Ideally it would be waiting for me when I open the laptop'). Today he starts it himself every morning. What would run it first thing: a scheduled run on his own machine, or a routine in the cloud? (owner: Idris Kaye; due: 2026-12-04; blocks: no story)
- [ ] **SP-OQ-2** Sam keeps deals in his own sheet that are not in HubSpot yet. Should they move into HubSpot, and when? Until then the twin reads both. (owner: Rhea Voss; due: 2026-12-11; blocks: no story)

## Retired

Nothing retired.
