---
name: pmo-cadence
description: >-
  Use when designing the program/PMO operating rhythm: standup → weekly status →
  SteerCo → phase gates → portfolio — who, when, artefact, decision rights. NOT
  MD personal week. NOT for weekly-cadence, not steering-pack (one sitting), not
  operating-review, not program-roadmap, not board-calendar.
license: MIT
---

# PMO Cadence

**Program / PMO operating rhythm — one page** — standup → weekly status → SteerCo → phase gates → portfolio: who, when, artefact, decision rights. Default: multi-workstream program or client PMO; same spine for internal transformation office. **Not** the MD's personal week.

Method origin: PMO operating-model cadence + MSP / PRINCE2 governance layers (team → PM → board / SteerCo → programme / portfolio) — nested forums with clear decision rights and artefacts, not more meetings for their own sake.

If they want a PMO / MSP lecture: one paragraph then produce or stop.

## When to use

- "Who meets when, brings what, and decides what?" for a program / PMO
- Cadence is bloated, missing a layer, or decision rights are fuzzy
- Standing up a new program office before kickoff
- Align agile team rhythm to SteerCo / gate calendar without double-reporting

## When not to use

- MD personal week (calendar / energy) — [Weekly Cadence](../../week/weekly-cadence/SKILL.md)
- One SteerCo sitting pack (≤3 decisions) — [Steering Pack](../steering-pack/SKILL.md)
- Shop ops KPIs / exceptions — [Operating Review](../../govern/operating-review/SKILL.md)
- Roadmap / tranche timeline — [Program Roadmap](../program-roadmap/SKILL.md)
- Board / corp calendar of meetings — [Board Calendar](../../govern/board-calendar/SKILL.md)
- One project's internal week narrative — [Weekly Status](../weekly-status/SKILL.md)

## Modes

| Mode | When | Output |
|---|---|---|
| **produce** | Default. Named program / PMO | Cadence page + ASK |
| **redline** | They pasted a meeting zoo | Force who/when/artefact/D; kill status-only forums |
| **refuse** | No program name, or they want the MD calendar | Issues list. Stop |

## Hard rules

1. **Named program / PMO + sponsor.** Not a personal productivity week.
2. **Layers on the page** (use what exists): standup / team sync → weekly status → SteerCo → phase gate → portfolio. Skip empty layers; do not invent ghost forums.
3. **Each forum:** cadence (when), owner, audience, artefact in, decisions out (R/A/C/I or D), duration cap.
4. **Decision rights beat attendance lists.** If nothing is decided there, it is not governance — cut or merge.
5. **Artefact → forum mapping.** Weekly status feeds SteerCo; gate pack feeds go/no-go; do not rebuild the same deck thrice.
6. **One ASK** — stand up / cut / merge / re-time a forum, or assign missing D. Owner, date.
7. **Never invent** calendars, owners, or decision rights. Holes stay holes.
8. **One page.** Rhythm board, not a RACI novel.

## Intake

If **two** of 1–3 are missing after one round: issues list, not a fake calendar.

1. Named program / PMO + sponsor — load-bearing
2. Existing forums (or "greenfield") — load-bearing
3. Who has D on scope / cost / date / risk at which layer — load-bearing
4. Delivery method (agile / waterfall / hybrid) affecting team cadence
5. Gate / tranche dates if known
6. Pain: too many meetings / missing SteerCo / late decisions
7. The ASK this period

## Output shape

```
PMO CADENCE  |  [PROGRAM / PMO]  |  as-of: [date]
Sponsor: [ ]    PMO lead: [ ]
ASK: [owner] to [stand up / cut / merge / re-time / assign-D] by [date]

RHYTHM
| Layer | When | Owner | In (artefact) | Out (decision) | Cap |
| Standup / team |  |  | blockers | unblock | 15m |
| Weekly status |  |  | week narrative | exceptions up | 30–45m |
| SteerCo |  |  | steering pack | ≤3 decisions | 60–90m |
| Phase gate |  |  | gate pack | go / no-go / conditional | — |
| Portfolio / programme |  |  | roll-up | prioritize / fund | — |

DECISION RIGHTS (load-bearing)
| Decision class | D at layer | Escalate when |
| Scope / CR |  |  |
| Cost / contingency |  |  |
| Date / crash |  |  |
| Risk accept |  |  |

CUT LIST (status-only or duplicate forums)
| Forum | Why cut/merge | Merge into |
|  |  |  |

NOT THIS PAGE
MD personal week → weekly-cadence    One SteerCo pack → steering-pack
Shop KPIs → operating-review    Timeline → program-roadmap
Corp board dates → board-calendar    One project week → weekly-status

Holes: [ ]
```

Annex: the bundled template cadence-map.md in this skill.

## QA (must pass)

1. Named program / PMO + sponsor (or HOLE).
2. ≥3 layers with when / owner / artefact / decision (or explicit skip).
3. Decision-rights block present.
4. One ASK with owner, verb, date.
5. Not weekly-cadence, not a single steering pack, not board-calendar.
6. No invented owners or forums. One page.

If 1, 4, or 6 fail: do not ship.

## Escalate / stop

- They want the MD's personal operating week → [Weekly Cadence](../../week/weekly-cadence/SKILL.md).
- Next sitting needs decisions now → [Steering Pack](../steering-pack/SKILL.md); cadence still owns the rhythm.
- No sponsor / no D after one ask → refuse ghost governance.
- Portfolio funding fight → escalate; [Program Roadmap](../program-roadmap/SKILL.md) / portfolio tools own prioritization detail.

## Related

- [Weekly Cadence](../../week/weekly-cadence/SKILL.md) — MD personal week
- [Steering Pack](../steering-pack/SKILL.md) — one sitting, ≤3 decisions
- [Weekly Status](../weekly-status/SKILL.md) — internal project week narrative
- [Operating Review](../../govern/operating-review/SKILL.md) — shop exceptions
- [Program Roadmap](../program-roadmap/SKILL.md) — tranche / timeline
- [Board Calendar](../../govern/board-calendar/SKILL.md) — corp board dates
- [Phase Gate](../phase-gate/SKILL.md) — go/no-go artefact at a gate

## Bundled templates

These templates ship in this skill. The directory package does not keep them as separate files.

### cadence-map.md

# PMO Cadence — map annex

Program / PMO: [ ]  Sponsor: [ ]  As-of: [ ]

| Layer | Cadence | Owner | Audience | Artefact in | Decision out | Duration |
|---|---|---|---|---|---|---|
| Standup / team |  |  |  |  |  |  |
| Weekly status |  |  |  |  |  |  |
| SteerCo |  |  |  |  |  |  |
| Phase gate |  |  |  |  |  |  |
| Portfolio |  |  |  |  |  |  |

Cut / merge list: [ ]. Do not invent forums or decision rights.
