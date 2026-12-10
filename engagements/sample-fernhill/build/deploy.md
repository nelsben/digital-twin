# Deploy checklist: Fernhill

Written by `cli.py package` from each persona's backlog.json; do not edit it by hand. Change the backlog, then run package again.

The customer's admin works through it in the customer's Claude org, in order. Each step names the backlog task or tasks it comes from, the owner, the runbook section, and the package path it uses under this folder. A ticked box means every task in the step is done in backlog.json. A gated step waits on the open question, spike or sign-off it names.

Credentials live in the customer's secret store. This checklist and every note recorded from it name an environment variable or a placeholder at most, never a key, token, password, org id or instance URL.

When an artifact is live, the consultant records it with `cli.py record <persona-dir> <task-id> --status deployed --by <admin> --evidence <note>`, then `--status verified` with the runbook's check-it-worked result.

## 1. Org settings and data policy

Settings and decisions in the customer's Claude org, before anyone uses a twin.

### account-executive

- [ ] `S-guardrails-and-settings.data-policy`: Agree the data policy for each of the role's data classes with compliance
  - Owner: compliance, Tomas Reyes (Finance lead)
  - Guide: [docs/compendium/10-sensitive-data.md#decision-matrix-by-data-class-our-recommendation-built-from-the-sources-above](../../../docs/compendium/10-sensitive-data.md#decision-matrix-by-data-class-our-recommendation-built-from-the-sources-above)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-guardrails-and-settings.retention-and-feedback-settings`: Set the org's retention period and its feedback and training-data settings to the data policy
  - Owner: technical-owner, Idris Kaye (Operations lead)
  - Guide: [docs/compendium/15-governance-and-performance.md#retention-decided](../../../docs/compendium/15-governance-and-performance.md#retention-decided)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-guardrails-and-settings.spend-limits`: Set the org's spend limits and name who watches them
  - Owner: technical-owner, Operations lead
  - Guide: [docs/compendium/09-plans-and-it-controls.md#spend-and-usage-limits](../../../docs/compendium/09-plans-and-it-controls.md#spend-and-usage-limits)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-guardrails-and-settings.settings-none`: Record what the twin relies on in place of a managed-settings baseline
  - Owner: solution-architect, not named yet
  - Runbook: [starter-kit/runbooks/identity-devices-publishing.md#what-a-team-twin-does-not-get](../../../starter-kit/runbooks/identity-devices-publishing.md#what-a-team-twin-does-not-get)
  - Package: none, a setting, a record or an account in the customer's systems

## 2. Identity and groups

Who the twin's users are, and the accounts its hosted runs use. A credential is created in the customer's secret store; this checklist names it, never its value.

### account-executive

- [ ] `S-connectors-and-identity.identity-team-members`: Invite the role's users and set their roles by hand
  - Owner: technical-owner, Idris Kaye (Operations lead)
  - Runbook: [starter-kit/runbooks/identity-devices-publishing.md#getting-people-in-and-setting-roles](../../../starter-kit/runbooks/identity-devices-publishing.md#getting-people-in-and-setting-roles)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S1.credentials-user`: Confirm the scheduled task runs under the task owner's own login and connectors
  - Owner: technical-owner, Idris Kaye (Operations lead)
  - Guide: [docs/compendium/11-connectors.md#what-exists-for-our-systems](../../../docs/compendium/11-connectors.md#what-exists-for-our-systems)
  - Package: `build/bundles/account-executive/S1/`
- [ ] `S-S3.credentials-user`: Confirm the scheduled task runs under the task owner's own login and connectors
  - Owner: technical-owner, Idris Kaye (Operations lead)
  - Guide: [docs/compendium/11-connectors.md#what-exists-for-our-systems](../../../docs/compendium/11-connectors.md#what-exists-for-our-systems)
  - Package: none, a setting, a record or an account in the customer's systems

## 3. Connectors and tool permissions

Each connector the tasks use, and each tool's permission as the levelled plan sets it.

### account-executive

- [ ] `S-connectors-and-identity.connector-review`: Review each connector before it is enabled
  - Owner: security, acting: Idris Kaye (Operations lead)
  - Guide: [docs/compendium/11-connectors.md#buying-a-connector-and-reviewing-it](../../../docs/compendium/11-connectors.md#buying-a-connector-and-reviewing-it)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S1.connect-kit-runbook.hubspot`, `S-S2.connect-kit-runbook.hubspot`, `S-S3.connect-kit-runbook.hubspot`, `S-S4.connect-kit-runbook.hubspot`: Connect it by following the kit's runbook for this connector (hubspot)
  - Owner: integration-engineer, not named yet
  - Runbook: [starter-kit/runbooks/hubspot-connector.md#before-you-start](../../../starter-kit/runbooks/hubspot-connector.md#before-you-start)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S1.connect-kit-runbook.google-sheets`, `S-S2.connect-kit-runbook.google-sheets`: Connect it by following the kit's runbook for this connector (google-sheets)
  - Owner: integration-engineer, not named yet
  - Runbook: [starter-kit/runbooks/google-workspace-connectors.md#before-you-start](../../../starter-kit/runbooks/google-workspace-connectors.md#before-you-start)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S1.connect-kit-runbook.gmail`, `S-S2.connect-kit-runbook.gmail`, `S-S3.connect-kit-runbook.gmail`, `S-S4.connect-kit-runbook.gmail`: Connect it by following the kit's runbook for this connector (gmail)
  - Owner: integration-engineer, not named yet
  - Runbook: [starter-kit/runbooks/google-workspace-connectors.md#before-you-start](../../../starter-kit/runbooks/google-workspace-connectors.md#before-you-start)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S1.connect-kit-runbook.google-calendar`, `S-S2.connect-kit-runbook.google-calendar`, `S-S4.connect-kit-runbook.google-calendar`: Connect it by following the kit's runbook for this connector (google-calendar)
  - Owner: integration-engineer, not named yet
  - Runbook: [starter-kit/runbooks/google-workspace-connectors.md#before-you-start](../../../starter-kit/runbooks/google-workspace-connectors.md#before-you-start)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S2.twin-marker-hubspot.hubspot`: Create the HubSpot twin marker (Last updated by twin) (hubspot)
  - Owner: source-system-admin, acting: Idris Kaye (Operations lead)
  - Guide: [starter-kit/connectors/hubspot/README.md#create-it-the-hubspot-admin-does-this](../../../starter-kit/connectors/hubspot/README.md#create-it-the-hubspot-admin-does-this)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S1.tool-always-allow.hubspot-read`, `S-S3.tool-always-allow.hubspot-read`, `S-S4.tool-always-allow.hubspot-read`: Set the connector tool to Always allow, as the levelled tools list says (hubspot-read)
  - Owner: technical-owner, Idris Kaye (Operations lead)
  - Guide: [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S1.tool-always-allow.google-sheets-read`: Set the connector tool to Always allow, as the levelled tools list says (google-sheets-read)
  - Owner: technical-owner, Idris Kaye (Operations lead)
  - Guide: [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S1.tool-always-allow.gmail-read`, `S-S2.tool-always-allow.gmail-read`, `S-S3.tool-always-allow.gmail-read`, `S-S4.tool-always-allow.gmail-read`: Set the connector tool to Always allow, as the levelled tools list says (gmail-read)
  - Owner: technical-owner, Idris Kaye (Operations lead)
  - Guide: [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S1.tool-always-allow.google-calendar-read`, `S-S2.tool-always-allow.google-calendar-read`, `S-S4.tool-always-allow.google-calendar-read`: Set the connector tool to Always allow, as the levelled tools list says (google-calendar-read)
  - Owner: technical-owner, Idris Kaye (Operations lead)
  - Guide: [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S2.tool-blocked.hubspot-write`: Set the connector tool to Blocked, as the levelled tools list says (hubspot-write)
  - Owner: technical-owner, Idris Kaye (Operations lead)
  - Guide: [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S2.tool-blocked.google-sheets-write`: Set the connector tool to Blocked, as the levelled tools list says (google-sheets-write)
  - Owner: technical-owner, Idris Kaye (Operations lead)
  - Guide: [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S2.tool-blocked.hubspot-update`: Set the connector tool to Blocked, as the levelled tools list says (hubspot-update)
  - Owner: technical-owner, Idris Kaye (Operations lead)
  - Guide: [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S2.tool-blocked.google-sheets-update`: Set the connector tool to Blocked, as the levelled tools list says (google-sheets-update)
  - Owner: technical-owner, Idris Kaye (Operations lead)
  - Guide: [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S4.tool-blocked.gmail-create`: Set the connector tool to Blocked, as the levelled tools list says (gmail-create)
  - Owner: technical-owner, Idris Kaye (Operations lead)
  - Guide: [docs/compendium/06-autonomy.md#how-a-level-is-enforced](../../../docs/compendium/06-autonomy.md#how-a-level-is-enforced)
  - Package: none, a setting, a record or an account in the customer's systems

## 4. Publish the marketplace

Publish the customer marketplace and the role plugin to the people the plan names.

### account-executive

Distribution: everyone (Team). The plan has no group targeting, so every member gets the role plugin.

- [ ] `S-distribution.distribute-everyone`: Publish the role plugin to the whole organisation
  - Owner: technical-owner, Idris Kaye (Operations lead)
  - Runbook: [starter-kit/runbooks/identity-devices-publishing.md#plugins-one-set-for-every-member](../../../starter-kit/runbooks/identity-devices-publishing.md#plugins-one-set-for-every-member)
  - Package: `build/marketplace/`
- [ ] `S-S2.publish-in-role-plugin-team`: Publish the skill in the role plugin, which every member of the Team org gets
  - Owner: skill-engineer, not named yet
  - Runbook: [starter-kit/runbooks/identity-devices-publishing.md#plugins-one-set-for-every-member](../../../starter-kit/runbooks/identity-devices-publishing.md#plugins-one-set-for-every-member)
  - Package: `build/marketplace/plugins/twin-account-executive/skills/update-the-deal-record-after-a-buyer-writes-or-we-meet/`
- [ ] `S-S4.publish-in-role-plugin-team`: Publish the skill in the role plugin, which every member of the Team org gets
  - Owner: skill-engineer, not named yet
  - Runbook: [starter-kit/runbooks/identity-devices-publishing.md#plugins-one-set-for-every-member](../../../starter-kit/runbooks/identity-devices-publishing.md#plugins-one-set-for-every-member)
  - Package: not built yet. Next: run the build command

## 5. Hosted agents, routines and scheduled tasks

Each runtime outside the chat, created from its bundle.

### account-executive

- [ ] `S-S1.setup-scheduled-task`: Set up the Claude Code scheduled task and its schedule
  - Owner: skill-engineer, not named yet
  - Runbook: [starter-kit/runbooks/claude-code-scheduled-task.md#before-you-start](../../../starter-kit/runbooks/claude-code-scheduled-task.md#before-you-start)
  - Package: `build/bundles/account-executive/S1/`
- [ ] `S-S3.setup-scheduled-task`: Set up the Claude Code scheduled task and its schedule
  - Owner: skill-engineer, not named yet
  - Runbook: [starter-kit/runbooks/claude-code-scheduled-task.md#before-you-start](../../../starter-kit/runbooks/claude-code-scheduled-task.md#before-you-start)
  - Package: not built yet. Next: run the build command

## 6. Governance hook

Where the governance log goes, and the hook that writes it.

### account-executive

- [ ] `S-governance-log.governance-without-hook`: Record what is logged for this twin without the governance hook
  - Owner: solution-architect, not named yet
  - Guide: [docs/compendium/15-governance-and-performance.md#team-plan-with-no-device-management](../../../docs/compendium/15-governance-and-performance.md#team-plan-with-no-device-management)
  - Package: none, a setting, a record or an account in the customer's systems

## 7. Check it worked and hand over

Each runbook's check-it-worked and hand-over step, then each skill's hand-over to its owner.

### account-executive

- [ ] `S-governance-log.source-audit`: Turn on the source systems' own audit for the twin's writes
  - Owner: source-system-admin, acting: Idris Kaye (Operations lead)
  - Guide: [docs/compendium/15-governance-and-performance.md#what-each-source-records](../../../docs/compendium/15-governance-and-performance.md#what-each-source-records)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S1.connect-kit-runbook.hubspot`, `S-S2.connect-kit-runbook.hubspot`, `S-S3.connect-kit-runbook.hubspot`, `S-S4.connect-kit-runbook.hubspot`: Run the runbook's checks with a pilot user before the task is built.
  - Owner: integration-engineer, not named yet
  - Runbook: [starter-kit/runbooks/hubspot-connector.md#check-it-worked](../../../starter-kit/runbooks/hubspot-connector.md#check-it-worked)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S1.connect-kit-runbook.hubspot`, `S-S2.connect-kit-runbook.hubspot`, `S-S3.connect-kit-runbook.hubspot`, `S-S4.connect-kit-runbook.hubspot`: Record the hand-over the runbook asks for in the customer's folder.
  - Owner: integration-engineer, not named yet
  - Runbook: [starter-kit/runbooks/hubspot-connector.md#hand-over](../../../starter-kit/runbooks/hubspot-connector.md#hand-over)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S1.connect-kit-runbook.google-sheets`, `S-S2.connect-kit-runbook.google-sheets`: Run the runbook's checks with a pilot user before the task is built.
  - Owner: integration-engineer, not named yet
  - Runbook: [starter-kit/runbooks/google-workspace-connectors.md#check-it-worked](../../../starter-kit/runbooks/google-workspace-connectors.md#check-it-worked)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S1.connect-kit-runbook.google-sheets`, `S-S2.connect-kit-runbook.google-sheets`: Record the hand-over the runbook asks for in the customer's folder.
  - Owner: integration-engineer, not named yet
  - Runbook: [starter-kit/runbooks/google-workspace-connectors.md#hand-over](../../../starter-kit/runbooks/google-workspace-connectors.md#hand-over)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S1.connect-kit-runbook.gmail`, `S-S2.connect-kit-runbook.gmail`, `S-S3.connect-kit-runbook.gmail`, `S-S4.connect-kit-runbook.gmail`: Run the runbook's checks with a pilot user before the task is built.
  - Owner: integration-engineer, not named yet
  - Runbook: [starter-kit/runbooks/google-workspace-connectors.md#check-it-worked](../../../starter-kit/runbooks/google-workspace-connectors.md#check-it-worked)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S1.connect-kit-runbook.gmail`, `S-S2.connect-kit-runbook.gmail`, `S-S3.connect-kit-runbook.gmail`, `S-S4.connect-kit-runbook.gmail`: Record the hand-over the runbook asks for in the customer's folder.
  - Owner: integration-engineer, not named yet
  - Runbook: [starter-kit/runbooks/google-workspace-connectors.md#hand-over](../../../starter-kit/runbooks/google-workspace-connectors.md#hand-over)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S1.connect-kit-runbook.google-calendar`, `S-S2.connect-kit-runbook.google-calendar`, `S-S4.connect-kit-runbook.google-calendar`: Run the runbook's checks with a pilot user before the task is built.
  - Owner: integration-engineer, not named yet
  - Runbook: [starter-kit/runbooks/google-workspace-connectors.md#check-it-worked](../../../starter-kit/runbooks/google-workspace-connectors.md#check-it-worked)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S1.connect-kit-runbook.google-calendar`, `S-S2.connect-kit-runbook.google-calendar`, `S-S4.connect-kit-runbook.google-calendar`: Record the hand-over the runbook asks for in the customer's folder.
  - Owner: integration-engineer, not named yet
  - Runbook: [starter-kit/runbooks/google-workspace-connectors.md#hand-over](../../../starter-kit/runbooks/google-workspace-connectors.md#hand-over)
  - Package: none, a setting, a record or an account in the customer's systems
- [ ] `S-S1.setup-scheduled-task`: Run it once by hand and check the result and its run history.
  - Owner: skill-engineer, not named yet
  - Runbook: [starter-kit/runbooks/claude-code-scheduled-task.md#check-it-worked](../../../starter-kit/runbooks/claude-code-scheduled-task.md#check-it-worked)
  - Package: `build/bundles/account-executive/S1/`
- [ ] `S-S1.setup-scheduled-task`: Hand it over, with where the run history lives so missed or failed runs can be found.
  - Owner: skill-engineer, not named yet
  - Runbook: [starter-kit/runbooks/claude-code-scheduled-task.md#hand-over](../../../starter-kit/runbooks/claude-code-scheduled-task.md#hand-over)
  - Package: `build/bundles/account-executive/S1/`
- [ ] `S-S3.setup-scheduled-task`: Run it once by hand and check the result and its run history.
  - Owner: skill-engineer, not named yet
  - Runbook: [starter-kit/runbooks/claude-code-scheduled-task.md#check-it-worked](../../../starter-kit/runbooks/claude-code-scheduled-task.md#check-it-worked)
  - Package: not built yet. Next: run the build command
- [ ] `S-S3.setup-scheduled-task`: Hand it over, with where the run history lives so missed or failed runs can be found.
  - Owner: skill-engineer, not named yet
  - Runbook: [starter-kit/runbooks/claude-code-scheduled-task.md#hand-over](../../../starter-kit/runbooks/claude-code-scheduled-task.md#hand-over)
  - Package: not built yet. Next: run the build command
- [ ] `S-S1.owner-handover`: Hand the skill over to its owner
  - Owner: skill-engineer, not named yet
  - Guide: [starter-kit/templates/skill/README.md#copy-it](../../../starter-kit/templates/skill/README.md#copy-it)
  - Package: `build/bundles/account-executive/S1/`
- [ ] `S-S2.owner-handover`: Hand the skill over to its owner
  - Owner: skill-engineer, not named yet
  - Guide: [starter-kit/templates/skill/README.md#copy-it](../../../starter-kit/templates/skill/README.md#copy-it)
  - Package: `build/marketplace/plugins/twin-account-executive/skills/update-the-deal-record-after-a-buyer-writes-or-we-meet/`
- [ ] `S-S3.owner-handover`: Hand the skill over to its owner
  - Owner: skill-engineer, not named yet
  - Guide: [starter-kit/templates/skill/README.md#copy-it](../../../starter-kit/templates/skill/README.md#copy-it)
  - Package: not built yet. Next: run the build command
- [ ] `S-S4.owner-handover`: Hand the skill over to its owner
  - Owner: skill-engineer, not named yet
  - Guide: [starter-kit/templates/skill/README.md#copy-it](../../../starter-kit/templates/skill/README.md#copy-it)
  - Package: not built yet. Next: run the build command
