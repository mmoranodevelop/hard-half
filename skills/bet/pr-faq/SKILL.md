---
name: pr-faq
description: >-
  Use when working backwards from a future customer: a one-page press release
  dated in the future plus external/internal FAQ, customer as hero, no vanity
  metrics. Not a blog post, not a business case, not a roadmap, not launch comms
  for a product that already exists.
license: MIT
---

# PR/FAQ

**Future-dated Press Release + FAQ** — one-page PR as if it launched, then external FAQ then internal FAQ. Customer is the hero. Status: iterate / kill / ready for the money test. Default: venture product or program.

Method origin: Amazon Working Backwards public (Bryar/Carr write-ups + Bezos letters: customer first, resist proxies).

If they want a Working Backwards lecture: one paragraph then produce or stop.

## When to use

- New product, service, policy, or program still unbuilt
- "Should we even build this?" before headcount and code
- Skills-forward idea that needs a customer
- Kill-or-commit on slideware that has lived for months

## When not to use

- Launch comms for something that already exists — real comms, not this skill
- Capital math — [Business Case](../business-case/SKILL.md) after this customer test
- Job unclear — [Jobs to Be Done](../jobs-to-be-done/SKILL.md) first
- Competitor-back with no customer — [Competitive Teardown](../competitive-teardown/SKILL.md)
- Board paper — [Executive Board Memo](../../govern/executive-board-memo/SKILL.md)
- Live incident statement — [Crisis Holding](../../govern/crisis-holding/SKILL.md)
- OKRs for a funded program — [OKR Cascade](../okr-cascade/SKILL.md)

## Modes

| Mode | When | Output |
|---|---|---|
| **produce** | Default | Future-dated PR + external FAQ + internal FAQ + ASK |
| **redline** | They pasted a blog, PRD, or deck | Customer-back; vanity killed |
| **refuse** | Two load-bearing facts missing, or a guaranteed-win FAQ | Issues list. Stop |

Honest kill is a valid produce.

## Hard rules

1. **Customer is the hero.** Named segment, not "everyone". Not the company, not the model.
2. **Date in the future.** City + date on the PR. A PR dated today for an unbuilt product is a lie.
3. **PR ≤ 1 page.** Heading, subhead (who + benefit), problem, solution vs what they use today, company quote, hypothetical customer quote, how to start.
4. **FAQ: external first, then internal.** Internal is truth-seeking: why it dies, economics or HOLE, what must be true.
5. **Meaningfully better / faster / cheaper** than the current solution (including do-nothing).
6. **No vanity / proxies.** Banned: brand love, AI-powered, synergy, NPS-as-customer. Use time saved, cost avoided, job completed.
7. **Skills-forward is a fail** — could not have been written from the current roadmap alone.
8. **Do not invent TAM or WTP.** Holes stay holes. Two-sided marketplace → two PRs, one shared internal FAQ.

## Intake

If **two** of 1–3 are missing after one round: issues list, not a fake PR.

1. Customer segment (not "users") — load-bearing
2. Problem they already pay time or money to cope with — load-bearing
3. Current solution (incumbent, workaround, or nothing) — load-bearing
4. Future launch date (even if rough)
5. Kill tests (what would make this not worth building)
6. Constraints you must not hide
7. Decision this meeting is for (iterate / kill / fund discovery)

## Output shape

```
PR/FAQ  |  [product]  |  future date: [Month Day, Year]  |  customer: [segment]
Status: draft / iterate / kill / ready for money test
Door: Type 1 / Type 2 (undo = [ ])
ASK: [owner] to iterate / kill / send to business-case by [date]

PRESS RELEASE (≤ 1 page)
HEADLINE: [customer-understandable outcome]
SUBHEAD: [who] — [benefit]
[CITY, Month Day, Year] — [2–4 sentence summary]
The problem: [their POV; what they do today]
The solution: [how it works; better/faster/cheaper than named substitutes]
Company quote: [specific] — [name, role]
Customer quote: [job completed] — [hypothetical customer, role]
Getting started: [first action]

EXTERNAL FAQ
Who is this for / not for? How does it work? Cost: [ ] or HOLE
What do I use today, and why switch? Week-one failure: [ ]

INTERNAL FAQ
Current solution and switching cost: [ ]
TAM arithmetic or HOLE: [ ]
Unit economics / payback or HOLE: [ ]
What must be true? Top three reasons this dies: [ ]
Capabilities we lack | options rejected | kill criteria if we fund discovery: [ ]

VANITY KILLED: [what you refused to put in the PR]
NOT THIS PAGE
Cheque → business-case    Job unknown → jobs-to-be-done    Live comms → not this skill
Holes: [ ]
```

## QA (must pass)

1. ASK + owner + date. Future city+date on the PR.
2. Customer is a segment; they are the hero.
3. Problem from their POV; solution addresses that problem.
4. Current substitutes named; better/faster/cheaper is specific.
5. PR ≤ 1 page; FAQ external then internal.
6. No vanity metrics.
7. Internal FAQ includes why it dies, economics or HOLE, what must be true.
8. Skills-forward test fails (this is not the current roadmap).
9. Status is honest.

If 2, 3, 6, or 8 fail: do not ship.

## Escalate / stop

- They want a PR/FAQ that cannot fail → refuse; that is a brochure.
- Technology with no customer job after one ask → refuse.
- They want the cheque modelled → [Business Case](../business-case/SKILL.md).
- Copy of an incumbent → kill.

## Related

- [Jobs to Be Done](../jobs-to-be-done/SKILL.md) — the job this PR claims to do
- [Business Case](../business-case/SKILL.md) — the cheque after the customer test
- [Pricing One-Pager](../pricing-one-pager/SKILL.md) — architecture; this may announce a number
- [Competitive Teardown](../competitive-teardown/SKILL.md) — rival system
- [OKR Cascade](../okr-cascade/SKILL.md) — after go

## Bundled templates

These templates ship in this skill. The directory package does not keep them as separate files.

### faq.md

# FAQ — [product]

Customer: [segment]    Future date: [Month Day, Year]

## External FAQ
- Who is this for? Who is it not for?
- How does it work? What does it cost? [or HOLE]
- What do I use today, and why switch?
- What if [week-one failure mode]? How do I get help?

## Internal FAQ
- Current solution and switching cost: [ ]
- TAM arithmetic or HOLE: [ ]
- Unit economics / payback or HOLE: [ ]
- What must be true? Top three reasons this dies: [ ]
- Capabilities we lack | options rejected | kill criteria if we fund discovery: [ ]
