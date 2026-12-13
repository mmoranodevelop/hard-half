---
name: program-roadmap
description: >-
  Use when a program needs this-quarter waves/tranches, capacity, and the
  decisions the board must take — one page, one ASK. Not a program charter, not
  a portfolio gate, not an OKR cascade, not a joint M&A customer roadmap.
license: MIT
---

# Program Roadmap

**Program waves this quarter + one ASK** — tranches on a timeline, capacity against them, decisions due now. Outcome increments, not a stapled Gantt. Default: venture / transformation program; same spine for F500.

Method origin: MSP tranche / progressive delivery (waves that deliver a capability step-change + end-of-tranche review) + APM programme management (benefits-led, iterative next-step decisions) + PMI Standard for Program Management (align components; manage interdependencies at program level — high-level). Reconstruct the operator board. Do not invent dates or FTEs.

If they want an MSP / PI / Gantt lecture: one paragraph then produce or stop.

## When to use

- "What ships this quarter across the program?" / "Which tranche are we in?"
- SteerCo needs waves, capacity, and decisions — not a status tour
- Multiple projects must be sequenced into capability increments
- Near-term tranche is vague; later work is still being dated as if committed

## When not to use

- Authorise the program (outcome, in/out, D, 90 days) — [Program Charter](../program-charter/SKILL.md)
- Go / Kill / Hold / Recycle one bet — [Portfolio Stage-Gate](../../bet/portfolio-stage-gate/SKILL.md)
- Objectives and key results from strategy — [OKR Cascade](../../bet/okr-cascade/SKILL.md)
- Post-close joint 2Q product roadmap for a customer — [Joint Roadmap Q1](../../integrate/joint-roadmap-q1/SKILL.md)
- First 100 days outcomes after close / vendor go-live — [Integration 100](../../integrate/integration-100/SKILL.md)
- Cross-project dependency matrix — [Interdependency Map](../interdependency-map/SKILL.md)
- Single-project plan — stop; not this skill

## Modes

| Mode | When | Output |
|---|---|---|
| **produce** | Default. Program named; tranche candidates exist | One-pager + this-quarter wave table + one ASK |
| **redline** | They pasted a mega-Gantt or "roadmap" of task names | Rebuild as outcome tranches; kill invented far dates |
| **refuse** | No program outcome, or they want a 3-year date novel | Issues list. Stop |

## Hard rules

1. **Tranches are capability increments**, not "Phase 1 Design / Phase 2 Build." End of a tranche = something the org can do that it could not, plus a review decision.
2. **Near-term committed; later coarse.** This quarter (or current + next tranche) gets dates. Beyond that: Next / Later — no fake precision.
3. **Capacity is named or HOLE.** People / teams / budget envelopes against the current tranche — do not invent FTEs or €.
4. **Decisions this sitting** are explicit (continue / reshape / kill next tranche; unlock capacity; accept slip). A roadmap with no decision is a poster.
5. **One ASK** — named D / sponsor to approve the current-tranche commit (or stop/resequence) by date.
6. **Never invent** dates, benefits $, or headcount. Holes stay holes.
7. **One page** (+ optional tranche table annex).

## Intake

If **two** of 1–3 are missing after one round: issues list, not a fake roadmap.

1. Program name, outcome sentence, named D / sponsor — load-bearing
2. Current and next proposed tranches (capability each delivers) — load-bearing
3. Capacity available to the current tranche (teams / named leads / envelope) — load-bearing or HOLE
4. Dependencies that gate the next tranche (names, not vibes)
5. Decisions due this quarter / this SteerCo
6. As-of date and quarter boundaries the org actually uses

## Output shape

```
PROGRAM ROADMAP  |  [program]  |  as-of: [date]  |  D: [name]
ASK: [D] to [approve current-tranche commit / reshape / kill next / unlock capacity] by [date]

BLUF
We are in tranche [n]: [capability]. Next review: [date]. Capacity: [ok / short / HOLE].

TRANCHES (this quarter + horizon)
| Tranche | Capability / outcome | Window | Confidence | Exit / review decision |
| Now |  |  | committed |  |
| Next |  |  | provisional |  |
| Later |  | coarse |  |  |

CAPACITY vs CURRENT TRANCHE
Teams / leads: [ ]   Envelope: [or HOLE]   Gap: [hours/FTE or HOLE]
If short: [resequence / borrow / defer — named]

DECISIONS THIS SITTING
1. [decision, owner, by when]
2. [ ]

LINCHPIN
If [dependency / capacity / decision] slips, tranche [n] breaks.

NOT THIS PAGE
Authorise program → program-charter    Go/Kill bet → portfolio-stage-gate
OKRs → okr-cascade    M&A joint 2Q → joint-roadmap-q1    First 100d → integration-100
Cross-links matrix → interdependency-map

Holes: [ ]
```

Annex: the bundled template tranche-table.md in this skill.

## QA (must pass)

1. Tranches named as capabilities, not design/build phases.
2. Near-term dates; later coarse (Next/Later) — no invented far calendar.
3. Capacity stated with source or HOLE.
4. At least one decision this sitting.
5. One ASK with owner, verb, date.
6. Not charter, gate, OKR, joint M&A roadmap, or integration-100.
7. No invented FTEs, benefits $, or dates.
8. One page (+ optional annex).

If 1, 5, or 7 fail: do not ship.

## Escalate / stop

- No signed outcome / D → refuse; route to [Program Charter](../program-charter/SKILL.md).
- They want Go/Kill of the whole bet → [Portfolio Stage-Gate](../../bet/portfolio-stage-gate/SKILL.md).
- Capacity hole is cash → note; [Cash Runway](../../govern/cash-runway/SKILL.md) owns liquidity.
- Cross-project blocks dominate → produce roadmap then hand matrix to [Interdependency Map](../interdependency-map/SKILL.md).

## Related

- [Program Charter](../program-charter/SKILL.md) — authorises; this sequences
- [Portfolio Stage-Gate](../../bet/portfolio-stage-gate/SKILL.md) — kill/continue a bet
- [OKR Cascade](../../bet/okr-cascade/SKILL.md) — measures; this is the wave plan
- [Joint Roadmap Q1](../../integrate/joint-roadmap-q1/SKILL.md) — M&A customer 2Q sentence
- [Integration 100](../../integrate/integration-100/SKILL.md) — first 100 days after close/go-live
- [Interdependency Map](../interdependency-map/SKILL.md) — critical cross-links
- [Steering Pack](../steering-pack/SKILL.md) — the sitting that consumes this page

## Bundled templates

These templates ship in this skill. The directory package does not keep them as separate files.

### tranche-table.md

# Program Roadmap — tranche table annex

Program: [ ]  As-of: [ ]  D: [ ]

| Tranche | Capability / outcome (org can now…) | Projects in tranche | Window | Confidence (committed / provisional / coarse) | Capacity note | Exit criteria / review decision | Status |
|---|---|---|---|---|---|---|---|
| Now |  |  |  | committed |  |  |  |
| Next |  |  |  | provisional |  |  |  |
| Later |  |  |  | coarse |  |  |  |

Rules: no fake dates on Later; capacity holes stay holes; decisions belong on the one-pager ASK.
