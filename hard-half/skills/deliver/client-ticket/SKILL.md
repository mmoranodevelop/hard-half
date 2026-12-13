---
name: client-ticket
description: >-
  Turn a raw client request — email, chat, call notes, or a pasted spec — into
  a structured tracker ticket (ClickUp first; same contract on Jira, Asana,
  Linear) by discovering the destination list's live schema — statuses, custom
  fields, option IDs, templates — and binding every slot to a real field
  instead of guessing names. Use when the user pastes a client ask and wants a
  ticket, says create the ClickUp / Jira / Asana task, open a card for this
  request, or drop this into the client's list. NOT for writing a PRD
  (prd-spec). NOT a change request against a signed baseline (change-control).
  NOT escalating a live issue (issue-escalate). NOT quality-dod, e2e tests, or
  weekly status. Do not invent field IDs or client lists: discover or ask.
license: MIT
---

# Client Ticket

## Fill the live schema

The default agent writes a markdown task and invents field names. On a real workspace that is how you get tickets with empty custom fields, the wrong list, and a status that does not exist. The leading word is **schema**. Nothing is created until the destination's live schema is read and every slot is bound to a real field or marked a hole.

The **ticket contract** is tracker-agnostic (client, type, size, surfaces, intent, dates, checklists). ClickUp, Jira, Asana, and Linear are adapters that *bind* that contract onto whatever the workspace actually has. A dropdown value is the option's id, not the label you wish existed.

Client names, list maps, and field labels belong in the workspace (and optionally in a local overlay). They do not belong in this skill. Discover them.

Write-side effects: the first action is discovery and a preview, not a create. Create when the bind is clean *and* the user asked to file it, or when they pasted a complete spec and nothing load-bearing is still a hole. Spurious activation must produce questions, not tickets.

## When to stop

- Builders need MUST/SHOULD, tests, non-goals → `prd-spec`
- One delta against a signed baseline → `change-control`
- One live issue that needs a ladder → `issue-escalate` (or `client-escalation` if the audience is the account)
- Quality gate before acceptance → `quality-dod`
- Manual E2E inventory → `e2e-manual-test-list`
- Internal weekly narrative → `weekly-status`
- No tracker connected and no destination named after one ask → issues list, stop
- Client or type still ambiguous after one ask → ask; do not guess destructively

## Mode

| Mode | When | Output |
|---|---|---|
| **File** | Default. A request, a destination (or a discoverable one), bind clean | Preview then created ticket + url |
| **Preview** | Bind has holes, or they did not say to create | Filled contract + bind table; no write |
| **Split** | One message holds several requests | One contract per request; file or preview each |
| **Refuse** | No client, no type, no destination after one ask | Issues list |

Infer. Ask only when File and Preview are equally live.

## Protocol

### 0. Destination and schema

Name the tracker (ClickUp / Jira / Asana / Linear / other). If unsaid, infer from connected MCP tools; if several, ask once.

Discover, in order:

1. **Where** — the list / project / board for this client. Match the client name to folder and list names in the workspace. Prefer a clients folder if one exists. Do not use a remembered map from a previous chat.
2. **Statuses** — pick the open status that matches backlog / to do / da fare. If none match, use the list's first open status and say so.
3. **Custom fields** — id, type, options (id + label). This is the schema.
4. **Language** — sample a few recent tasks on that list; match it. Empty list → match the request.
5. **Overlay** — if the current repo has `.hard-half/client-ticket.md`, or the list/project description holds a conventions block, it wins over the fallback pack.

Read the bundled reference in this skill **now**. It holds how to walk ClickUp folders, Jira createmeta, Asana project field settings, and the overlay format.

Inspect the MCP tools actually available in this session and use those. Do not invent tool names. REST is the fallback when MCP is absent.

> **Done when:** tracker, destination id, status list, and field list exist — or you have asked once and stopped.

### 1. Parse into a contract

Split the input if it contains more than one request. Each request gets its own contract.

Extract (holes allowed, two load-bearing blanks after one ask → refuse):

1. **Client** — name as given; code is whatever the Client field or list name uses
2. **Ask** — outcome, mechanism-free
3. **Type** — bind later to the type field's *actual* options. Fallback pack (only if those options exist on the schema): Feature / Refactoring / Data Entry / Config / Bug
4. **Size** — S / M / L / XL against the complexity field's options, same rule
5. **Surfaces** — environments / components mentioned; bind to a labels or dropdown field
6. **Urgency** — blocking / deadline / incident signals
7. **Dates** — go-live, start, analysis deadline, development deadline if said

Do not invent a type that is not an option on the schema. If the field is called something else (Type, Issue Type, Categoria), bind by alias — the bundled reference in this skill.

> **Done when:** each request is a contract with client + ask, or you have refused.

### 2. Bind

For every contract slot, find a field:

| Priority | Match |
|---|---|
| 1 | Exact name, case-insensitive |
| 2 | Alias table (Tipologia ↔ Type; Complessità ↔ Size; Ambiente ↔ Components) |
| 3 | Option overlap: most of the values you need exist as options |
| 4 | Hole — show it on the preview; do not invent an option |

Dropdown / labels / select: store the **option id** (ClickUp UUID, Jira option id, Asana enum gid). The label is only for the preview.

Required fields on the create screen that you cannot fill → Preview, not File.

Read the bundled reference in this skill **now** if any field is drop_down, labels, or Jira select, or if names do not match the fallback pack.

> **Done when:** every slot is bound or holed, and no unbound required field is about to be posted.

### 3. Title, description, checklists

**Title:** `[CLIENT_CODE]: outcome`. The outcome, not the work. Include a date when the ask is a launch or campaign and the date is known. Client code = bound Client option or the destination list's own name.

**Description:** pick the template that matches the bound type and size. Write in the list's language.

Read the bundled reference in this skill **now** — Feature/Refactor (M+ vs S), Data Entry, Config, Bug.

**Checklists:** if the destination has a task template or checklist template for this type, use it. Otherwise take the matching pack from the bundled reference in this skill and **drop items that clearly do not apply**. Do not paste the whole M+ set onto an S data-entry.

**Priority:** Urgent = production broken or explicitly blocking; High = deadline inside the current cycle; Normal = default; Low = no date pressure. Map onto the tracker's priority enum (ClickUp 1–4, Jira priority name, Asana none unless a field exists).

**Assignee:** empty unless the user named someone who exists in the workspace.

**Dates:** due = go-live if given; start only if given; analysis/dev deadline fields only if those fields bound.

> **Done when:** title, description, checklists, priority, and dates are filled against the bind, not against a fantasy schema.

### 4. Gate, then create

Show the preview (the bundled template ticket-preview.md in this skill): destination, title, bound fields (label → id), holes, checklists.

Create only if:

- the user asked to file it, **or** the spec was complete and every load-bearing slot bound, **and**
- no required schema field is a hole

Adapter: the bundled reference in this skill — ClickUp `POST /list/{id}/task` with `custom_fields: [{id, value}]`, then checklists; Jira `POST /rest/api/3/issue` after createmeta; Asana task + `custom_fields` map; Linear issue + labels.

After create: one-line summary, url, holes that remain.

If several contracts, create several tickets. Do not bundle unrelated asks.

> **Done when:** each request is a url or a preview that was explicitly not filed, and no custom field was created in the workspace unless the user asked.

## Anti-patterns

- **Remembered map.** Client → list from a previous chat, not from this workspace.
- **Label-as-value.** Posting "Feature" into a dropdown that wants an option UUID.
- **Invented option.** Adding a type the field does not have.
- **Schema-blind markdown.** A beautiful description, empty custom fields.
- **Checklist dump.** Every M+ item on a 20-minute config change.
- **Create-on-guess.** Client or type still a hole.
- **Published clients.** Hardcoding account names into anything that ships.

## Bundled references

| File | Read it when |
|---|---|
| the bundled reference in this skill | Step 0 — walking the workspace, overlays, language sample |
| the bundled reference in this skill | Dropdowns, aliases, option ids, required holes |
| the bundled reference in this skill | Writing the description for the bound type |
| the bundled reference in this skill | S data-entry vs M+ analysis/dev/test/release packs |
| the bundled reference in this skill | Creating on ClickUp, Jira, Asana, Linear |
| the bundled reference in this skill | Ambiguous client, split asks, or a schema that does not match the fallback pack |
| the bundled template ticket-preview.md in this skill | The preview before create |
| the bundled template overlay-template.md in this skill | When they need a local `.hard-half/client-ticket.md` — copy, do not invent clients in this catalog |

## Bundled templates

These templates ship in this skill. The directory package does not keep them as separate files.

### ticket-preview.md

# Client ticket — preview

```
CLIENT TICKET  |  [tracker]  |  as-of: [date]
Mode: File | Preview | Split | Refuse
ASK: [file / pick list / pick type / stop] by [date]  owner: [user unless named]

DESTINATION
Tracker: ClickUp | Jira | Asana | Linear | other
Space / project: [ ]    Folder: [ ]
List / board / section: [name]  [id]
Status on create: [exact string]    Language: [from sample / from request]
Overlay used: .hard-half/client-ticket.md | list description | none

CONTRACT (one per request)
Client: [name] → code [from field or list]
Ask (mechanism-free): [ ]
Type (heuristic → live option): [ ] → [ ]
Size: [S/M/L/XL or live label]
Surfaces: [ ]
Urgency → priority: [ ] → [native]
Dates: due [ ]  start [ ]  analysis [ ]  dev [ ]
Assignee: none unless named [ ]

BIND (label is preview; native value is what you post)
| Slot | Field name | Field id | Native value | Hole? |
| Client | [ ] | [ ] | [option id] | |
| Type | [ ] | [ ] | [ ] | |
| Size | [ ] | [ ] | [ ] | |
| Surfaces | [ ] | [ ] | [ ] | |
| … | | | | |

Required schema fields still empty: [none / names]  → cannot File

TITLE
[CODE]: [outcome]

CHECKLISTS (template on destination / fallback pack, pruned)
- [name]: [items kept]

CREATE
Done: [url]
Holes remaining: [ ]
Do not invent option ids. Do not create fields. Do not assign unless named.
```

### overlay-template.md

# Overlay template

Copy to **the working repo** as `.hard-half/client-ticket.md` (or paste into the ClickUp list / Jira project description). Do not put client names in the public skill.

```markdown
# client-ticket overlay

tracker: clickup          # clickup | jira | asana | linear
workspace:                # optional id or name
clients_folder:           # folder/space that holds per-client lists

# Extra field aliases (live name → slot)
# aliases:
#   Categoria: type
#   T-shirt: size

language:                 # it | en | (empty = sample the list)

# Title pattern if not [CODE]: outcome
# title: "[{code}]: {outcome}"
```

Live schema still wins. This file cannot create a field that does not exist.

## Bundled references

These notes ship in this skill so the directory package stays within its file cap.

### bind-fields.md

# Bind fields

A bind is a pair: **contract slot → (field id, native value)**. The native value for a select is the option id, never the display label.

## Fallback pack (used only as search keys)

These names are what many delivery teams put on ClickUp. They are **search keys**, not a schema. If the live field is named something else, aliases still bind. If the options differ, use the live options.

| Slot | Search names | Fallback options (if present) |
|---|---|---|
| Client | Client, Cliente, Account, Customer | whatever the field actually lists |
| Type | Tipologia, Type, Categoria, Issue Type, Kind | Feature, Refactoring, Data Entry, Config, Bug |
| Size | Complessità, Complexity, Size, T-shirt, Estimate | S, M, L, XL |
| Surfaces | Ambiente, Environment, Canali, Components, Platforms | (labels — match mentioned surfaces to options) |
| Analysis due | Deadline Analisi, Analysis due, Analysis deadline | date |
| Dev due | Deadline Sviluppo, Dev due, Development deadline | date |

Aliases are case-insensitive. Strip punctuation. `tipologia` = `Type`.

## Match order

1. **Exact name** of the field.
2. **Alias** from the table.
3. **Option overlap** — you need values A,B,C; the field offers a set that contains most of them. Bind. Values you need that are *not* options stay holes; do not create options.
4. **Type-shaped leftover** — one unbound dropdown whose options look like types, sizes, or clients. Propose it on the preview; do not silently write.

If two fields match the same slot, prefer the one on the destination list over a space-wide field, and the one with options that match the contract.

## Native values

| Tracker type | What you post |
|---|---|
| ClickUp `drop_down` | option UUID (`type_config.options[].id`). Some workspaces still want the option's `orderindex` — if create rejects the UUID, retry with the index **and record which the workspace accepted**. |
| ClickUp `labels` | array of option UUIDs |
| ClickUp `date` | Unix ms |
| ClickUp `short_text` / `text` | string |
| ClickUp `checkbox` | boolean |
| ClickUp `number` | number |
| Jira select / radio | `{ "id": "<option id>" }` or `{ "value": "<label>" }` only when createmeta shows no ids |
| Jira multiselect | array of those objects |
| Jira date | `YYYY-MM-DD` |
| Asana enum | `{ "gid": "<enum option gid>" }` in the `custom_fields` map keyed by field gid |
| Asana multi-enum | array of gids |
| Linear | label ids or state id — Linear has no arbitrary custom fields on all plans |

Never post a label into a ClickUp dropdown. That is the characteristic failure.

## Size heuristic (then bind to live options)

Use this only to pick among options that exist:

- **S** — single action, toggle, copy, campaign / data entry; typically one person, under a day
- **M** — multi-step, 1–2 areas, some coordination; days not sprints
- **L** — cross-system, several people, needs a spec; a sprint or two
- **XL** — multi-sprint initiative

If the field is Fibonacci or story points, map S→1–2, M→3–5, L→8, XL→13+ and pick the nearest existing option.

If the field has no S/M/L, pick the closest label (`Small`, `Quick`, …) and say the mapping on the preview.

## Type heuristic (then bind)

- **Bug** — it worked; now it doesn't
- **Data Entry** — admin / content / configuration that is not a code change (campaign, price, launch, copy)
- **Config** — flags, enable/disable, environment settings
- **Refactoring** — existing behaviour or assets, changed
- **Feature** — behaviour that does not exist yet

If the live options are Bug / Story / Task, map Feature+Refactoring+Config+Data Entry onto Story or Task as the project actually uses them, and say so. Do not invent "Data Entry" on a Jira project that does not have it — put the nuance in the description.

Ambiguous type → ask once.

## Required holes

If createmeta / ClickUp required flag / Asana is_required is true and the slot is a hole, **Preview**. Creating will 400 and leave a partial ticket.

### checklist-packs.md

# Checklist packs

Prefer a **template already on the destination** (ClickUp task template, Jira checklist add-on, Asana task template). These packs are the fallback. Delete any item that cannot apply to this ask. A change with no assets must not carry "Upload assets".

Language: match the destination list. Translate this pack if the list is not English.

## Size S / Data Entry / Config — operating checklist

Include only what the ask touches:

- Configure the entity in the admin panel
- Set values on every list / environment the ask names
- Enable only the bound surfaces
- Apply inclusion / exclusion rules if the ask names them
- Upload assets only if the ask includes them
- Confirm conflict / stacking rules if the ask is a campaign or launch
- Test on staging
- UAT with the requester / PM
- Go-live confirmed

A flag-only task might keep only: configure flag, staging test, UAT, go-live.

## Size M+ — four lists

Do not attach all four to an S. M gets all four unless the user said analysis-only.

### Analysis & planning

- Outcome and context in the description
- Functional requirements written and validated
- Out of scope stated
- External dependencies identified
- Requester prerequisites collected
- Acceptance criteria shared
- Estimate filled
- Milestone dates set
- Mockups approved (drop if no UI)
- PRD written or attached (keep for L/XL; drop for M if a short description is the spec)

### Build

- Branch from the correct default branch
- Built to the requirements
- Automated tests (drop if the repo has none)
- Code review approved
- Merge to the target branch
- Deploy staging
- Developer self-test

### Dev test

- Happy path
- Edge cases cited in the analysis
- Regression on related flows
- Test on the bound environment / surface
- Multi-device (drop if not frontend)
- Performance under the stated bar (drop if not relevant)
- No unexpected errors in console / logs
- Real data
- User-facing errors and messages
- Evidence (screenshot/video)
- Acceptance criteria met
- PM sign-off before UAT

### Pre-release & deploy

- Customer UAT (or declared not needed)
- Merge to production
- Production config checked
- Feature flag (drop if none)
- DB migration (drop if none)
- Rollback plan
- Customer communication
- Docs updated
- Post-deploy smoke
- No production regression

## Bug (any size)

Use Dev test + a short operating list of: reproduce on staging, fix, regression on the failing surface, UAT if customer-facing. Skip campaign / launch bullets.

### description-templates.md

# Description templates

Write in the list's language (see discover-schema). The headings below are English; translate them if the list is not (Obiettivo / Contesto / …).

Pick by **bound type** and **size**. If type is a hole, use the S Feature/Config skeleton and mark the hole on the preview.

## Feature or Refactoring — size M, L, XL

```
**Objective:**
[One sentence: what we want to be true, for whom]

**Context:**
[Current state and why this is asked now]

**In scope:**
- [Each deliverable]

**Out of scope:**
- [What is not included]

**Prerequisites:**
- [What must exist before work starts]

**Acceptance:**
- [How we would know it is done — testable]

**Next steps:**
- [Immediate next actions]
```

If size is L or XL and no PRD exists, add one line: PRD still needed (`prd-spec`) — do not expand this ticket into a spec.

## Feature, Refactoring, or Config — size S

```
**Description:**
[What was asked, who, in what channel]

**Objective:**
[What needs to be true]

**Notes:**
[References, constraints, environment]
```

## Data Entry / campaign / launch / price

```
## General
- **Client:** [name / code as on the field]
- **Activity:** [New campaign / Product launch / Price change / …]
- **Go-live:** [date or hole]
- **Surfaces:** [only those mentioned or bound]
- **Scope:** [scope notes]

---

## Detail
- **Name:** [campaign or product]
- **Window:** [from / to]
- **Price:** [as given]
- **Entities / IDs:** [as given — never invent SKUs]
- **Stacking / conflicts:** [yes/no + detail, or hole]
- **Inclusions / exclusions:** [as given, or hole]
```

Drop a bullet that has no data rather than writing "TBD" everywhere. Holes belong in the preview bind table.

## Bug

```
**Description:**
[What happens, where, since when]

**Objective:**
[Expected behaviour]

**Steps to reproduce:**
1. [ ]
2. [ ]

**Notes:**
[Who reported, workaround, links]
```

If steps were not given, write `Steps: hole — ask reporter` rather than inventing a path.

## Title

`[CODE]: outcome`

- Outcome, not a verb of work (`Campaign X 25/07`, not `Implement campaign X`)
- CODE from the Client field option or the list name
- Date in the title when the ask is a dated launch or campaign and the date is known

### discover-schema.md

# Discover the schema

The destination is a living object. Read it this run. A map from last week is how tickets land in the wrong list with the wrong option ids.

## Overlay (local, not in this skill)

If the current working copy has `.hard-half/client-ticket.md`, read it first. It may name:

- default tracker and workspace
- folder that holds client lists
- extra aliases (field names the team actually uses)
- language override

The list or project **description** on the tracker can hold the same block. Overlay wins over the fallback pack; live schema wins over overlay when they disagree (an overlay that names a field that does not exist is a hole, not a create).

Do not commit client names into this catalog. The overlay lives in the *client* repo or in ClickUp.

## ClickUp

Inspect MCP tools in this session (`list_spaces`, `list_folders`, `list_custom_fields`, `create_task`, …). Names vary by server — use what exists.

Walk:

1. Spaces → folders → lists. Match the client string to a list name or folder name (case-insensitive, ignore legal-suffix noise). If a folder looks like a clients bucket (Clienti, Clients, Accounts), search there first.
2. `GET /v2/list/{list_id}` (or MCP equivalent) for statuses.
3. `GET /v2/list/{list_id}/field` for custom fields. Keep `id`, `name`, `type`, and `type_config.options` (`id` + `name` or `label`).
4. Sample 3–5 tasks on the list (`GET /v2/list/{list_id}/task?page=0`) for language and for how titles are actually written.
5. If the list has templates, note checklist names.

Status pick: prefer a name matching `backlog`, `to do`, `todo`, `da fare`, `open`. Else the first status whose type is open.

REST fallback when MCP is missing: [ClickUp API](https://developer.clickup.com/reference/getaccessiblecustomfields) — `GET /v2/list/{list_id}/field`, `POST /v2/list/{list_id}/task`.

## Jira

1. Project key from the client name or from the user. Ask once if several projects match.
2. `GET /rest/api/3/issue/createmeta/{project}/issuetypes` then `.../issuetypes/{issueTypeId}` for the create screen.
3. Bind contract **type** to an issue type if that is how the project splits work; otherwise to a custom field on the screen.
4. For each custom field, keep `fieldId`, `name`, `schema`, `allowedValues` (id + value).
5. Required fields with no bind → Preview, not File.

## Asana

1. Project gid from name match in the workspace.
2. `GET /projects/{project_gid}/custom_field_settings` — each setting has the field gid, name, type, `enum_options`.
3. Asana has no native priority on every org — bind priority to a field if one exists, else leave it off the payload.
4. Sections: pick a section named like backlog / to do if present.

## Linear

1. Team from name match. Project or label for the client if that is how they slice.
2. Workflow states: pick the team's unstarted/backlog state.
3. Labels for type/size/surfaces when no custom fields exist.

## Language

Count the language of sampled titles + descriptions. Majority wins. If the list is empty, use the language of the user's paste. Do not default to Italian unless the schema sample (or overlay) says so — this catalog is used in more than one language.

## What you never do at discover

- Create a list, folder, field, or option to make the bind easier
- Reuse a list id from another workspace
- Treat the fallback pack as the schema

### tracker-adapters.md

# Tracker adapters

Inspect MCP tools in this session first. The names below are the public APIs; MCP wrappers differ. Do not invent a tool. Do not create fields, lists, or options unless the user explicitly asked to change the workspace.

After a successful create, set checklists in a second call if the create endpoint does not accept them.

## ClickUp

**Create:** `POST /v2/list/{list_id}/task`

Body (typical):

```json
{
  "name": "[CODE]: outcome",
  "markdown_description": "...",
  "status": "<exact status string from the list>",
  "priority": 3,
  "due_date": 1719792000000,
  "start_date": null,
  "assignees": [],
  "custom_fields": [
    { "id": "<field uuid>", "value": "<option uuid or native value>" }
  ]
}
```

Priority integers: `1` urgent, `2` high, `3` normal, `4` low.

`custom_fields` values are only saved if the field applies to this task type (`applied_objects` / default task). If a field silently drops, set it with `POST /v2/task/{task_id}/field/{field_id}`.

**Checklists:** `POST /v2/task/{task_id}/checklist` with `{ "name": "…" }`, then add items. MCP servers often expose `create_task` with `custom_fields` as a map of fieldId → value, plus separate checklist tools.

**MCP note:** some servers want `listName` rather than id. Resolve name → id during discover so you do not create in a homonymous list in another space.

Docs: [Get accessible custom fields](https://developer.clickup.com/reference/getaccessiblecustomfields), [Create task](https://developer.clickup.com/reference/createtask).

## Jira Cloud

1. `GET /rest/api/3/issue/createmeta/{projectKey}/issuetypes/{issueTypeId}`
2. `POST /rest/api/3/issue`

```json
{
  "fields": {
    "project": { "key": "ABC" },
    "issuetype": { "id": "10001" },
    "summary": "[CODE]: outcome",
    "description": { "type": "doc", "version": 1, "content": [] },
    "priority": { "name": "High" },
    "duedate": "2026-07-25",
    "customfield_10040": { "id": "10100" }
  }
}
```

ADF for description on Cloud v3; plain string only if the site still accepts it. Checklists are not native — use a checklist custom field, a subtask per pack, or description checkboxes. Say which on the preview.

Do not send fields that are not on the create screen.

Docs: [Create issue](https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-issues/#api-rest-api-3-issue-post).

## Asana

1. `GET /projects/{project_gid}/custom_field_settings`
2. `POST /tasks` with `projects`, `name`, `notes` or `html_notes`, `due_on`, `assignee` (null), `custom_fields`: `{ "<field_gid>": <value> }`

Enum value = option gid. Multi-enum = array of gids.

Put the task in the backlog-like section via `POST /sections/{section_gid}/addTask` if sections exist.

Checklists: `POST /tasks/{task_gid}/subtasks` for each item, or a single task's `html_notes` with `- [ ]` if the team treats that as the list.

Docs: [Custom field settings for a project](https://developers.asana.com/reference/getcustomfieldsettingsforproject).

## Linear

`issueCreate` (GraphQL): team, title, description, state (unstarted), label ids, due date, project.

No arbitrary custom fields on all plans — type/size/surfaces become labels that already exist. Do not create labels silently.

## Other trackers

Same contract. Discover the create metadata. Bind. Preview. Create. If you cannot discover fields, Preview-only markdown is acceptable — then say the tracker was not writable.

## After create

Return: title, url, destination, bound fields (label = native id), remaining holes, checklist names. One ASK only if a hole is load-bearing (wrong list, required field empty).

### worked-examples.md

# Worked examples

Illustrative. No real account names. Unknowns stay holes.

## 1. File — schema matches the fallback pack

**Incoming:** a chat paste asking to set up a dated campaign on two named surfaces, launch Friday, client identifiable from the thread.

**Discover:** list name equals the client code; fields Type, Size, Surfaces, Client exist; options include Data Entry, S, and the two surfaces.

**Bind:** Type=Data Entry (option uuid), Size=S, Surfaces=those two label uuids, Client=list's code, due=Friday.

**Title:** `[CODE]: Campaign … Friday`

**Checklists:** operating pack; asset items dropped (not in the ask).

**Gate:** spec complete, bind clean → create. Summary + url.

## 2. Preview — Jira has Story/Bug only

**Incoming:** "config change: disable the named feature flag on staging."

**Discover:** Jira project, issue types Story and Bug, no Data Entry.

**Bind:** type hole on the fallback pack; map Config → Story; say so. Size field absent → hole.

**Gate:** Preview. Ask whether to file as Story. Do not invent an issue type.

## 3. Split

**Incoming:** two asks in one mail (a campaign and a production login bug).

**Split:** two contracts. Campaign → Data Entry S on the client list. Bug → Bug, Urgent, same list, reproduce-steps hole.

**Gate:** file the campaign if bind clean; Preview the bug until steps exist *unless* they said to file both now — then file the bug with `Steps: hole`.

## 4. Refuse

**Incoming:** "open a ticket for that thing we talked about."

**Discover:** destination unnamed; client unnamed.

**Gate:** Refuse. Issues list. Do not create.
