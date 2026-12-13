---
name: goal-cards
description: >-
  Turn a year of wishes into three to five funded goals, for a company or for
  one person. Each candidate becomes a card with four lines: what you want,
  whether it is easy, hard, or impossible, why you want it, and how you hope
  to feel if it happens. Rewrite easy cards until they force a real change.
  Turn an impossible card into this year's controllable milestone, or leave it
  off the plan. Fund only three to five, and name everything else as not
  funded this year. Use when it is annual planning, the list of initiatives is
  longer than the team can execute, someone asks what not to fund, or a
  personal list for next year is a pile of wishes including a result someone
  else decides. NOT for OKRs after the bets are chosen (okr-cascade). NOT for
  roles, dates, and cost (headcount-plan). NOT for the next 18 hours
  (signal-vs-noise). NOT for a budget, a board paper, or several future worlds
  (scenario-planning).
license: MIT
---

# Goal Cards

**Funded deck.** Three to five hard cards, an explicit unfunded list, and which funded priority leads each quarter. One scope per run, company or personal. Default: the coming calendar year.

This is the year horizon. A list fails before the year starts, because nothing was refused. The **card** is the unit. Only a **hard** card can be **funded**.

Method origin: five horizons, far to near. The year horizon is the cut. Later horizons assume this deck exists.

If they want a goal-setting lecture: one paragraph, then produce or stop.

## When to use

- Annual planning, before the year starts
- More initiatives than the team can staff or spend on. The hard part is what not to fund
- A personal list for next year that is a pile of wishes
- A goal whose result depends on someone else's decision (a hire, a buyer, a gate)

## When to stop

- The bets are already chosen and they need measurable key results. [OKR Cascade](../../strategy/okr-cascade/SKILL.md)
- Roles, start dates, fully loaded cost, freeze versus hire. [Headcount Plan](../../management/headcount-plan/SKILL.md)
- What matters in the next 18 hours. [Signal vs Noise](../../productivity/signal-vs-noise/SKILL.md)
- Several worlds for one bet. [Scenario Planning](../../strategy/scenario-planning/SKILL.md)
- The board paper itself. [Executive Board Memo](../../management/executive-board-memo/SKILL.md). This skill can be an input. It is not the paper
- Day one of the quarter, imagining the miss. [Named Fears](../named-fears/SKILL.md)
- Too much already in flight this month. [WIP Limit](../../productivity/wip-limit/SKILL.md)

Company and personal are different decks. A revenue target and a private wish do not share one cap of five.

## Modes

| Mode | When | Output |
|---|---|---|
| **produce** | Default. Candidates exist, the cut does not | Funded deck plus unfunded list |
| **redline** | They pasted a wishlist and called it a plan | Rewrite difficulty, cut until 3, 4, or 5 remain, list the rest as unfunded |
| **refuse** | No candidates and no constraint, or they want a lecture | Issues list, or one paragraph, then stop |

## The cut

One scope, one year. If both scopes arrived, write the company deck and stop. The personal deck is a second run. A merged list is still a wishlist.

> **Done when:** scope and year are written, and the other scope is absent from this deck.

One card per candidate they named. Four lines, short enough to copy by hand. A card you cannot rewrite from memory was a paragraph.

1. What you want.
2. Difficulty. Easy, hard, or impossible.
3. Why. This line is the meaning. Underline it.
4. How you hope to feel if it happens.

You do not invent candidates. A thin list stays thin.

> **Done when:** every named candidate has four lines, or is marked incomplete and not fundable.

Rewrite until a fundable card is hard.

- **Easy.** It asks for no change in how they already operate. Reading six books when they already read five is easy. Rewrite it until it forces a different practice, or leave it unfunded. An easy card bores them, and it was never a plan.
- **Hard.** It forces a change in practice. This is the only difficulty that can be funded.
- **Impossible, because it needs more than a year.** Keep the far aim on the why line. Fund the first milestone that is hard and fits this year.
- **Impossible, because someone else decides.** Fund the behavior they control. Leave the other person's decision off the funded line. They can control how they interview. They cannot control the offer.

> **Done when:** every card is hard, or it is unfundable and the reason is one of the four cases above.

Line 1 is often a vehicle. A title, a number, a race, a new offer. Line 3 is why that vehicle was interesting. If line 3 restates line 1, the card is not fundable. The why is what they check when the year pushes back. Line 4 is the feeling they hope to have, so a later hit that feels empty is visible. It is not a metric.

> **Done when:** every fundable card has a why that is not a restatement of line 1, and a feeling that is not a second copy of the goal.

Fund three, four, or five. A sixth is a merge or a cut. Everything else is off the table for this year. For a company, off the table means not staffed and not spent. For a person, off the table means not this year. "Later" without a year boundary sneaks the wishlist back in.

Then label which funded priority leads each quarter. A label, not the quarter's fears. Two quarters may share a lead. An empty quarter says so.

> **Done when:** the funded count is 3, 4, or 5, every other candidate is on the unfunded list with "not this year", and each quarter names its lead or says none.

Stop. Day one of the quarter is [Named Fears](../named-fears/SKILL.md). Do not write fears, a habit, or a daily minimum in this run.

## Intake

If there are no candidates and no constraint after one pass, issues list. Do not invent a year plan.

1. Scope. Company or personal. Load-bearing
2. The year. Load-bearing
3. The candidates, in their words. Load-bearing
4. What they cannot also do (headcount, cash, hours, a floor they already live). The constraint that makes the cut real
5. Who can confirm the unfunded list

## Output shape

```
GOAL CARDS  |  [company | personal]  |  [year]
ASK: [name] confirms the funded set and the unfunded list before [date the year starts]

FUNDED (3 to 5, each one hard)
1. Want: [ ]
   Difficulty: hard, because it changes [practice]
   Why: [not a restatement of the want]
   Feeling: [ ]
   Leads quarter: [Q1 | Q2 | Q3 | Q4 | more than one]
2. ...

UNFUNDABLE REWRITES (kept off the funded lines)
- [candidate] was easy. Rewrite: [ ] or dropped
- [candidate] was a moonshot. This year's milestone: [ ] or dropped
- [candidate] depended on [someone else's decision]. Controllable line: [ ] or dropped

UNFUNDED THIS YEAR
- [candidate]. Not staffed / not spent, or not this year

QUARTER LEADS
Q1: [funded priority or none]
Q2: [ ]
Q3: [ ]
Q4: [ ]

Holes: [ ]
```

## QA

1. One scope. The other scope is not in the deck.
2. Funded count is 3, 4, or 5. Each funded card is hard.
3. No funded line is an outcome someone else decides, unless the controllable behavior replaced it.
4. Every other candidate is on the unfunded list for this year.
5. Why is not a copy of the want. Feeling is present and is not a KPI.
6. Quarter leads only name funded priorities.
7. ASK names who confirms, and the date is before the year.

If 1 to 4 fail, do not ship the deck.

## Anti-patterns

- Blessing the wishlist by tidying the wording and keeping twelve goals
- Funding "get hired", "win the logo", or "be chosen" as if it were a practice
- Writing OKRs, a budget, or a board narrative in this skill
- Adding a candidate they did not name, to make the deck look full
- Continuing into the quarter's fears in the same run
