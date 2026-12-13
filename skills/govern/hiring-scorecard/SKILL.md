---
name: hiring-scorecard
description: >-
  Use when opening a role before sourcing: mission, 12-month outcomes, must vs
  nice, walk-aways, named D. Score before debrief. Not a vibe hire, not a JD
  rewrite as the whole job.
license: MIT
---

# Hiring Scorecard

**Role scorecard** — one page the hiring D signs before sourcing: mission, 3–5 dated outcomes, must vs nice, walk-aways, evidence slots. Loop and debrief are the same card, extra tables, not a different method. Default: venture hire (MD's direct report or a workstream lead). F500: same card; HR/legal house rules as a constraint line, not a culture-fit essay.

Method origin: ghSMART Who scorecard (public) + Google re:Work structured interviewing (public).

If they want a structured-interviewing lecture: one paragraph then produce or stop.

## When to use

- Opening a role before sourcing
- JD is a wish list (titles, slogans, no dated outcomes)
- Debrief with no scores and no named D

## When not to use

- Performance of someone already in seat — reuse the card; this skill does not run the review. After they start: [One-on-One](../one-on-one/SKILL.md)
- Employer-brand copy or offer script — not this artifact; [Offer Conversation](../offer-conversation/SKILL.md)
- Legal call (discrimination, disability, immigration) — HR / counsel
- Brainteaser / beer-test as the method — refuse
- Role exists to run a program you cannot describe as outcomes — [Program Charter](../../deliver/program-charter/SKILL.md) first
- Debrief that is actually a decision meeting with no card — build the card, then [Decision Meeting](../decision-meeting/SKILL.md)

## Modes

| Mode | When | Output |
|---|---|---|
| **produce** | Default | Signed-ready scorecard + ASK; add loop/debrief tables if they asked |
| **redline** | They pasted a JD, loop, or debrief | Same card; split must/nice; kill vibe |
| **refuse** | Two load-bearing answers missing, or beer-test as method | Issues list. Stop |

## Hard rules

1. **Mission is a sentence**, not a title.
2. **3–5 dated 12-month outcomes**, observable, necessary and sufficient.
3. **Must vs nice** with evidence slots. Must = walk-away. Nice cannot rescue a must-fail.
4. **Named hiring D.** Panel chemistry is not the D.
5. **Same questions, score before talk.** Interviewers who have not scored do not speak.
6. **No protected characteristics** on the card.
7. **Do not invent bands or scores.** Constraints (location, band, timeline) are facts, not fake musts. Same-day minimum: mission + 3 outcomes + 4 musts + D.

## Intake

If **mission** and **12-month outcomes** are both missing after one round: issues list, not a fake card.

1. Role, one-sentence mission — load-bearing
2. 12-month outcomes they actually need — not a wish list — load-bearing
3. Why now / what failed last search
4. Must vs nice — or "help me split"
5. Who has the D
6. Constraints — location, band, timeline, internal-only — as facts
7. HR/legal house rules you must not violate — or "none stated"

Do not staff a loop with no scorecard.

## Output shape

```
ROLE SCORECARD  |  [role]
D (hiring manager): [name]     Open by: [date]     Comp band: [range or unknown]
Mission (one sentence): [ ]

OUTCOMES (12 months — 3–5, observable, dated; necessary and sufficient)
| # | Outcome | Must? | How we will know |
| 1 | [ ] | Y | [metric / artefact] |
| 2 | [ ] | Y/N | [ ] |
| 3 | [ ] | Y/N | [ ]

COMPETENCIES (behaviours; must = walk-away)
| Competency | Must / nice | Observable here | Evidence slot |
| [ ] | must | [ ] | interview [n] / work sample / reference |

WALK-AWAY
- [No evidence of …]
Protected characteristics: none on this card.

LOOP (fill if interviews this cycle)
| Interview | Covers (musts) | Prompt + predetermined follow-ups | Rubric |
| [n] | [ ] | [prompt]. Follow-ups: [detail, not chat] | poor / borderline / solid / outstanding |
Same questions for every candidate for this job. Independent written scores before debrief.

DEBRIEF (fill if a candidate has been seen)
Candidate: [name]    Scores in before talk? yes / no (if no, stop)
| Must | Independent scores | Evidence (quotes) | Gate |
| [ ] | [ ] | [ ] | gate: pass / hole / extra probe |
Nice distinguishes two people who passed musts. Nice cannot rescue a must-fail.
D decision: advance / offer / reject / extra probe by [date]
Must waived? no | yes — which, why, who owns the risk

ASK: D signs this card by [date] before sourcing. (If debrief: D decides [advance/reject] by [date].)
Holes: [ ]
```

Also the output shape in this skill, the bundled template loop.md in this skill, the bundled template debrief.md in this skill.

## QA (must pass)

1. ASK + named D + date.
2. Mission is a sentence, not a title.
3. Outcomes are dated and observable — not slogans ("drive transformation").
4. Not everything is a must, and not nothing is.
5. Each must has an evidence slot.
6. No protected characteristics.
7. Panel chemistry is not the D.
8. Not a JD essay / culture-fit paragraph with no table. No invented bands or scores.

If 1, 2, 3, or 6 fail: do not ship.

## Escalate / stop

- Legal call → HR / counsel.
- Beer-test → refuse.
- Undescribed program role → [Program Charter](../../deliver/program-charter/SKILL.md).
- Debrief-as-meeting → card then [Decision Meeting](../decision-meeting/SKILL.md).

## Related

- [Decision Meeting](../decision-meeting/SKILL.md) — the debrief, with this card as pre-read
- [Decision Rights](../decision-rights/SKILL.md) — hiring D vs HR Agree
- [One-on-One](../one-on-one/SKILL.md) — after they start, this card is the spine
- [Program Charter](../../deliver/program-charter/SKILL.md) — if the role exists to run a program
- [Stakeholder Alignment](../stakeholder-alignment/SKILL.md) — interviewers and veto-holders never on the card
- [Offer Conversation](../offer-conversation/SKILL.md) — after the D decides to offer

## Bundled templates

These templates ship in this skill. The directory package does not keep them as separate files.

### debrief.md

DEBRIEF  |  [role]  |  [candidate]
D: [name]
Scores in before talk? yes / no (if no, stop)

| Must | Independent scores | Evidence (quotes) | Gate |
| [ ] | [ ] | [ ] | gate: pass / hole / extra probe |

Nice (only if musts passed): [ ]
D decision: advance / offer / reject / extra probe by [date]
Must waived? no | yes — which, why, who owns the risk

ASK: D decides [advance / offer / reject] by [date].
Holes: [unknown — need scores / evidence / D]

### loop.md

INTERVIEW LOOP  |  [role]
Same questions for every candidate for this job. Independent written scores before debrief.

| Interview | Covers (musts) | Prompt + predetermined follow-ups | Rubric |
| [n] | [ ] | [prompt]. Follow-ups: [detail, not chat] | poor / borderline / solid / outstanding |
| Work sample (if any) | [ ] | [artefact, time-box] | same rubric |
| Structured references | musts | [same musts, after you would otherwise offer] | |

Rule: interviewers who have not scored do not speak.

ASK: Loop owner maps every must to at least one interview by [date].
Holes: [unknown — need which must has no evidence slot]
