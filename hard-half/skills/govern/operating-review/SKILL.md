---
name: operating-review
description: >-
  Use when an MD or program manager needs this period's exception pack: one-page
  score, red/yellow with owner and date, one ASK. Weekly default. Not a decision
  meeting, not a personal week spine, not a board pack.
license: MIT
---

# Operating Review

**One-page exception review** (weekly default) plus exception cards. Monthly skin only when the question is reallocation, not last week's operation. Default: venture weekly. Same spine for F500.

Method origin: Amazon WBR public + lean visual management — exceptions, not tours.

If they want to explain a WBR / teach OGSM: one paragraph then produce or stop.

## When to use

- This week's (or month's) pack must be exception-based
- A status tour must become a one-pager an MD can fly
- Reds exist but have no owner, date, or next action

## When not to use

- One named decision in a room — [Decision Meeting](../decision-meeting/SKILL.md)
- The MD's personal calendar spine — [Weekly Cadence](../../week/weekly-cadence/SKILL.md)
- Board / ELT paper — [Executive Board Memo](../executive-board-memo/SKILL.md)
- Go/Kill a bet — [Portfolio Stage-Gate](../../bet/portfolio-stage-gate/SKILL.md)
- Living RAID dump — [RAID Register](../raid-register/SKILL.md)
- First authorisation — [Program Charter](../../deliver/program-charter/SKILL.md)
- OKR design — [OKR Cascade](../../bet/okr-cascade/SKILL.md)

## Modes

| Mode | When | Output |
|---|---|---|
| **produce** | Default | Filled one-pager + cards |
| **redline** | They pasted a status pack | Same facts, exception-first; list what you killed |
| **refuse** | Missing load-bearing inputs, or they want a tour / board pack labelled MOR | Issues list. Stop |

Pasted slides → **redline**. Every workstream on stage → **refuse**.

## Hard rules

1. **Exceptions, not tours.** Page 1 only if it can change a decision this period.
2. **Split metrics:** controllable input / output / context.
3. **Colour with named thresholds.** Grey (no data) = red for the instrument.
4. **Each yellow/red:** owner, cause-or-unknown, action (not "monitor"), date.
5. **Pull last period's follow-ups onto the page.**
6. **One ASK the chair can close (Type 2 only).** Type 1 → park; route to [Decision Meeting](../decision-meeting/SKILL.md).
7. **Weekly = customer/operation + inputs. Monthly = P&L, capacity, persistent reds, resource moves.** Do not run a monthly P&L every week.
8. **Do not invent numbers or root-cause.** "Unknown" is allowed.

## Intake

If **two** of 1–4 are missing after one round: issues list, not a fake page.

1. Cadence — weekly (default, venture) or monthly (reallocation / P&L)
2. Scope — P&L, program, plant. Chair. What is *out* — load-bearing
3. Plan of record — numbers we said we would hit. If none: say so — load-bearing
4. Metrics they actually have — name, owner, input vs output, yellow/red threshold — load-bearing
5. This period's exceptions — off-standard, or "we have not looked"
6. Last review's open follow-ups

Cannot name one metric that would change a decision this period → refuse the review.

## Output shape

```
OPERATING REVIEW  |  weekly | monthly
Period: [week/month ending YYYY-MM-DD]
Scope: [P&L / program / plant]
Chair: [name]   Facilitator: [name]   Time: [30-60 / 60-90 min]
Default: venture weekly.

ASK: [owner] to [decision/experiment] by [date]. If none: "no decision this sitting."

SCORE (one sentence)
[Customer/operation this period] · [On track / at risk / off] because [cause].

INSTRUMENT PANEL (page 1)
| # | Metric (I/O/C) | Actual | Plan | Δ | Trend | RYGB | Owner | So what |
| 1 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
Green: seen, not discussed. Grey = broken instrument.

EXCEPTIONS (red/yellow only)
1. [Metric] — [red/yellow] — Owner: [name] — Cause or "unknown" — Action: [verb] by [date]

FOLLOW-UPS FROM LAST REVIEW
| Item | Owner | Due | Status |
| [ ] | [ ] | [ ] | [ ] |

DECISIONS IN THE ROOM (Type 2, ready)
| Decision | D | Outcome | P from when |
| [ ] | [ ] | [ ] | [ ] |

CUT FROM PAGE 1
- [metric or workstream] — why it does not change a decision this period
```

Exception card (one per red): the bundled template exception-card.md in this skill. Monthly skin: the bundled template monthly.md in this skill.

## QA (must pass)

1. ASK (or explicit "none this sitting").
2. Named chair + period date.
3. Page 1 has a number where a number is required (actual, plan, or "unknown").
4. A red/yellow has owner + date + action that is not "monitor".
5. Not a workstream tour or a board-pack narrative.
6. Weekly pack is not running monthly P&L questions (or the reverse).
7. No invented numbers or invented root-cause.
8. One page.

If 1, 4, 5, or 7 fail: do not ship.

## Escalate / stop

- No metrics and no way to get them → issues list.
- They want every workstream, two minutes → refuse the tour.
- Board pack labelled "MOR" → [Executive Board Memo](../executive-board-memo/SKILL.md).
- Safety / quality / cyber red saved for the monthly → escalate now.
- Type 1 in the weekly room → [Decision Meeting](../decision-meeting/SKILL.md).
- Punishing "I don't know" → refuse to script a fake cause.

## Related

- [Decision Meeting](../decision-meeting/SKILL.md) — one decision, not this period
- [Weekly Cadence](../../week/weekly-cadence/SKILL.md) — MD personal spine, not team metrics
- [Decision Rights](../decision-rights/SKILL.md) — who has the D on a call that surfaces here
- [RAID Register](../raid-register/SKILL.md) — feeds reds; is not the review
- [Portfolio Stage-Gate](../../bet/portfolio-stage-gate/SKILL.md) — kill/continue a bet
- [Program Charter](../../deliver/program-charter/SKILL.md) — plan of record this sitting inspects
- [OKR Cascade](../../bet/okr-cascade/SKILL.md) — design of Os; this inspects the period
- [Executive Board Memo](../executive-board-memo/SKILL.md) — fiduciary altitude

## Bundled templates

These templates ship in this skill. The directory package does not keep them as separate files.

### exception-card.md

# Exception: [metric]
Colour: red / yellow    Owner: [name]    Date: [YYYY-MM-DD]
Standard / plan: [named threshold]
What happened: [this period vs plan vs prior vs last year]
Cause or unknown: [one sentence — no speculation]
ASK: [verb + object] by [date]
If we do nothing: [cost this period / next]
Follow-up sitting: [WBR / MBR / memo / gate] on [date]

### monthly.md

# Operating review | monthly
Period: [month ending YYYY-MM-DD]
Scope: [P&L / program / plant]
Chair: [name]   Facilitator: [name]   Time: [60-90 min]

ASK: [D] to [reallocate FTE/cash / kill-hold a persistent red] by [date]. If none: "no reallocation this sitting."

## Score (one sentence)
[On track / at risk / off vs plan] because [cause]. Reallocation this month: [none / list].

## P&L and capacity (page 1)
| Metric | Actual | Plan | Δ | Prior | Trend | RYGB | Owner | Decision this month |
|---|---|---|---|---|---|---|---|---|
| Revenue / contribution | | | | | | | | |
| Controllable cost | | | | | | | | |
| Capacity / FTE / bottleneck | | | | | | | | |
| Persistent reds (count) | | | | | | | | |

Weekly inputs live in the WBR. This sitting is reallocation, persistent reds, people, cash.

## Persistent exceptions (≥2 periods)
1. [Metric] — Owner: [name] — Cause or "unknown" — Resource move or kill/hold by [date]

## People / constraint
- [role or bottleneck] — [red/yellow] — Owner: [name] — Date: [YYYY-MM-DD]

## Decisions (resource moves)
| Decision | D | Money / FTE | P | Date |
|---|---|---|---|---|
| | | | | |

## Cut
- Weekly greens; departmental tours; board-pack altitude
