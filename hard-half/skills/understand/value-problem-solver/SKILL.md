---
name: value-problem-solver
description: >-
  Run a product idea, feature, decision, project, PRD, vendor proposal, company
  initiative, or agent task through seven value filters — real problem, efficacy,
  validation, communication, access, sustainability, integrity — and produce
  either an Audit verdict on something that already exists or a Design walk
  before anyone writes a PRD or starts building. Infers Audit vs Design from
  context; asks only when genuinely ambiguous. Use when the user asks whether
  something is worth building, whether an idea creates real value, to
  pressure-test a feature or vendor proposal, to audit a PRD, or says the
  solution is looking for a problem, nobody will switch, or we are capturing
  value we did not create. NOT for problems declared impossible or stuck on a
  physics or cost floor (use first-principles). NOT for diagnosing why a metric
  is down (use issue-tree). NOT for writing the PRD itself (use prd-spec) — this
  is the filter pass before or against it. NOT a cash business case, and NOT
  kill-criteria for the next funding tranche.
license: MIT
---

# Value Problem Solver

## The filter is the whole skill

Value is not a property of the thing. It is a relation: **someone**, a **state change** that matters to them, and everything that change **costs anyone**.

> Value = a real improvement in someone's life, minus everything that improvement costs anyone, measured over time.

The leading word is **filter**. Seven filters, not seven phases. A candidate passes through all of them; excellence on one does not rescue a zero on another. Relevance × efficacy × adoption are **multiplicative** — if one term is zero, net value is zero. The seven **guardrails** are vetoes, not weights: a failed guardrail stops the run.

Three distinctions every run keeps on the page:

| Distinction | If you collapse it |
|---|---|
| **Potential vs realized** | A drawer-solution is scored as if someone already lives differently |
| **Gross vs net** | Concentrated, visible, immediate benefit hides diffuse, invisible, future cost |
| **Created vs captured** | Rent, lock-in, and manipulation read as "success" |

Communication is not marketing pasted on afterwards. It is the channel that turns potential into realized. A solution nobody can see, understand, or reach has the same potential and near-zero realized value.

You supply the filter structure. The user supplies who hurts and what they already do. Missing facts stay labelled **unknown** — they are not filled with a plausible story.

## When to stop

Say so and hand off. Forcing the filters onto the wrong job produces a value essay that nobody asked for.

- The problem is called impossible, or a physics / cost floor will not move → `first-principles`
- The room has not agreed *what the problem is* → `issue-tree` first; come back when there is a governing question
- They want the builder spec written → `prd-spec` *after* this pass (or instead, if a signed value verdict already exists)
- They want only the customer job and a stop-building list → `jobs-to-be-done` (that is filter 1's interview method, not the seven)
- Cash flows, NPV, options → `business-case`
- Dated kill tests for the next tranche of one bet → `kill-criteria`
- One experiment already scoped → `experiment-brief`
- One official unsolved *claim* (millennial, prize-grade, safety/legal-grade) to attack and verify → `verified-hard-problem`
- The "who hurts" keeps sliding, or a shipped fix changed nobody's week → `ghost-problem`
- About to ship a KPI / bonus / agent reward and need the post-game state → `cobra-equilibrium`
- Implementation, debugging, or a known best practice

If two load-bearing facts in step 0 are still blank after one ask, produce an issues list and stop. A fake filter pass is worse than a refusal.

## Mode

Infer. Ask only when both readings are equally live.

| Mode | When | Output |
|---|---|---|
| **Audit** | They named or pasted a thing that exists — live feature, PRD, vendor proposal, initiative, agent task already specified | Verdict + weakest filter + cheapest kill experiment |
| **Design** | They are about to build, write a PRD, or start something, and the filters must run *first* | What to test smallest, what not to build yet, one-sentence promise |

Do not mix them. An Audit that quietly redesigns the product has not audited it. A Design that scores a fantasy as if it were shipped has not designed it.

## Protocol

### 0. Name before you filter

Write four sentences. If you cannot, you do not have a candidate yet.

1. **Who** — a nameable segment, not "everyone" or "users"
2. **State change** — from what, to what, in their life (mechanism-free)
3. **Today** — the workaround they already pay for (time, money, effort), or "none observed"
4. **Beat** — the best alternative already available, including doing nothing

Label every later claim **verified**, **assumed**, or **unknown**. An unlabelled claim is a defect: it lets an assumption graduate into a fact.

> **Done when:** the four sentences exist, two of them are load-bearing and not blank, and you have named Audit or Design.

### 1. Run the seven filters

For each filter: the question, pass / fail / unknown, the evidence (or the hole), and the typical failure if it is failing. A fail or unknown on a multiplicative term (1, 2, 5) makes net value **zero or unknown** — say that; do not average.

| # | Filter | The question |
|---|---|---|
| 1 | Real problem | Does it exist for real people, and hurt enough that they already spend around it? |
| 2 | Efficacy | Does the solution change that state, measurably, better than the alternative they have? |
| 3 | Validation | Have 1 and 2 been checked with real people, or does the team merely believe them? |
| 4 | Communication | Can the right people see it, understand the promise in ten seconds, and trust it enough to try? |
| 5 | Access | Can they actually obtain and use it — price, practicality, habit-change cost? |
| 6 | Sustainability | Can it keep existing in three years, and at 100×? |
| 7 | Integrity | Who pays costs that are not on our books? Do we earn when they are better off? |

Read the bundled reference in this skill **now** if a filter is the deciding one, if the user is pushing back on a fail, or if you are about to mark a multiplicative filter "pass" on belief alone. It holds the indicators, the honest-cause-vs-symptom test, the millennial-problem suspicion, and the written checklist.

A millennial unsolved problem is *more* suspicious, not less: either people will not change, or cost has always beaten benefit, or prior attempts failed for a reason you do not yet know. Validation is how you find out which, before you burn years.

> **Done when:** all seven have a status, every fail names its typical failure, and any zero on filters 1, 2, or 5 is reflected in the verdict as zero or unknown — not as a weighted score.

### 2. Apply the formula as an instrument, not a number

```
                 Relevance × Efficacy × Adoption
Net value     =  ──────────────────────────────  −  Direct costs  −  Externalities
                         (1 + Friction)

              …integrated over years, not a quarter
```

Three properties, which are the reason to write it down:

1. The first three terms **multiply**. They do not compensate.
2. Externalities **subtract** and are often delayed. Read the integral, not the point.
3. Friction (communication, access, habit change) **divides**. It rarely zeros the value; it can make an identical solution worth a tenth.

If you do not have numbers, do not invent them. State which term is zero, unknown, or load-bearing, and what measurement would pin it. A labelled hole is worth more than a filled-in score.

> **Done when:** the three properties have been applied to *this* candidate, and every quantity (or hole) is labelled.

### 3. Guardrails — veto, not weight

Apply these **before** optimizing anything else. A violation is a stop, not a deduction you make up elsewhere.

1. No hidden harm — if the value depends on someone not knowing what you are doing, it is not value
2. Real consent — whoever bears a cost knows and accepted it freely; unread terms do not count
3. Reversibility — prefer what you can undo; irreversible harm needs certainty you almost never have
4. Aligned incentives — you earn when the user is better off, not when they are worse or trapped
5. Headline test — if the capture mechanism ran on the front page, described accurately, would it be a problem?
6. Time test — in ten years, improvement or tolerated-until-the-cost-showed?
7. Truth in the metric — a proxy that no longer tracks the wellbeing it stood for is not a target

Read the bundled reference in this skill **now** if filter 7 is in play, if the business model might earn on user harm, or if the candidate matches an anti-pattern (lock-in, subsidized growth, engagement-as-wellbeing, Goodhart). It holds the recognition table.

> **Done when:** every guardrail is pass / fail / not-applicable, and any fail has stopped the run or forced a redesign that removes the violation — not a note in the appendix.

### 4. Deliver

Use the bundled template report-template.md in this skill for the page. Lead with the verdict.

**Audit** produces one of:

| Verdict | Meaning |
|---|---|
| **Creates** | Realized net value, or a clear path from potential to realized with evidence |
| **Transfers** | Benefit here is cost somewhere else that was not on the page |
| **Extracts** | Capture without creation (lock-in, rent, hidden harm) |
| **Hypothesis** | Potential only — the load-bearing assumption is unnamed or untested |
| **Refuse** | Cannot name who / state change / today's workaround after one ask |

Name the **weakest filter**, the **cheapest experiment** that would kill the load-bearing assumption (behavior, not opinions), and **when** you will remeasure — value is an integral; a thing that created value can start extracting later.

**Design** produces:

- the smallest thing that tests the load-bearing assumption
- what you will **not** build until that test speaks
- a one-sentence promise a person with the problem recognizes instantly
- the same filter table, scored as *intended*, with every pass marked assumed until evidence exists

Do not write the PRD. If they want it next, say so and stop, or invoke `prd-spec` only after they accept the verdict.

Read the bundled reference in this skill if the honest answer wants to be "yes" out of politeness, or if you have never seen a run that refuses. One of the examples is a no.

> **Done when:** the page has a named verdict, a weakest filter, a kill experiment or an explicit refusal to invent one, claim labels on every assertion, and no PRD.

## Anti-patterns

- **Scoring belief.** Team enthusiasm, friend feedback, or investor excitement marked as validation.
- **Averaging a zero.** A dazzling filter 2 used to excuse a missing problem or a switching cost nobody will pay.
- **Gross as net.** The benefit is on slide one; the off-books cost is a footnote or is absent.
- **Potential as realized.** The demo works; nobody has changed a weekly habit.
- **Capture as creation.** Users stay because leaving hurts, and that gets written down as value.
- **Redesign-during-audit.** The existing thing is quietly replaced with a better one so the verdict can be kind.
- **Guardrail as deduction.** "We lose a few points on integrity but the efficacy is huge."

## Bundled references

| File | Read it when |
|---|---|
| the bundled reference in this skill | A filter is deciding the verdict, the user disputes a fail, or you are about to pass a multiplicative filter on belief |
| the bundled reference in this skill | Filter 7 is live, the model may earn on harm, or the candidate looks like an anti-pattern |
| the bundled reference in this skill | You need a full Audit-no, an Audit-hypothesis, or a Design walk — including a refusal |
| the bundled template report-template.md in this skill | You are writing the deliverable |

## Bundled templates

These templates ship in this skill. The directory package does not keep them as separate files.

### report-template.md

# Value filter: [candidate]

Mode: **Audit** | **Design**
Date: [ ]
Owner of the next test: [ ]

> Lead with the verdict. Every claim is **verified**, **assumed**, or **unknown**.
> An unlabelled claim is a defect. A hole stays a hole.

---

## Verdict

**[Creates / Transfers / Extracts / Hypothesis / Refuse]** — [two or three sentences. If the answer is no, the first line says no.]

**Weakest filter:** [# and name] — [why it decides the run]

**Guardrail veto:** none | [# and name] — [the violation, not a deduction]

**Cheapest kill experiment:** [what you observe, what result kills it, what it costs, how long]. Behavior, not opinions. If you cannot name one, say so.

**Remeasure on:** [date or trigger] — value is an integral; creation can turn into extraction.

---

## 0. Named

| | Sentence | Label |
|---|---|---|
| Who | [nameable segment] | |
| State change | [from → to, in their life, no mechanism] | |
| Today | [workaround they already pay] | |
| Beat | [best alternative, including nothing] | |

---

## 1. Filters

| # | Filter | Status | Evidence or hole | Typical failure if failing |
|---|---|---|---|---|
| 1 | Real problem | result: pass / fail / unknown | | solution looking for a problem |
| 2 | Efficacy | | | works in the demo |
| 3 | Validation | | | enthusiasm as evidence |
| 4 | Communication | | | promise needs a manual |
| 5 | Access | | | switching cost > benefit |
| 6 | Sustainability | | | dies when the subsidy dies |
| 7 | Integrity | | | we earn when they are worse |

Multiplicative terms (1 × 2 × 5): **[product is zero / unknown / intact]**

---

## 2. Formula (instrument)

Which term is zero, unknown, or load-bearing — not a invented score.

- Relevance: [ ]
- Efficacy: [ ]
- Adoption: [ ]
- Friction (communication, access, habit): [ ]
- Direct costs, who pays: [ ]
- Externalities, who pays, when: [ ]

Horizon: [years, not the quarter]

---

## 3. Guardrails

| # | Veto | Status | Note |
|---|---|---|---|
| 1 | No hidden harm | result: pass / fail / n-a | |
| 2 | Real consent | | |
| 3 | Reversibility | | |
| 4 | Aligned incentives | | |
| 5 | Headline test | | |
| 6 | Time test | | |
| 7 | Truth in the metric | | |

---

## 4. If Design — what is not built yet

- Smallest test: [ ]
- Will not build until the test speaks: [ ]
- One-sentence promise: [ ]

Do not attach a PRD. If they want one, that is a later `prd-spec`.

---

## 5. What was not resolved

| Hole | Why it is load-bearing | Where it could be obtained |
|---|---|---|
| | | |

## Bundled references

These notes ship in this skill so the directory package stays within its file cap.

### guardrails-and-antipatterns.md

# Guardrails and anti-patterns

Guardrails fire **before** optimization. A violation is a veto. Do not "weigh" it against a strong filter 2.

## The seven vetoes

1. **No hidden harm.** If your value depends on someone not knowing what you are doing to them, it is not value.
2. **Real consent.** Whoever bears a cost knows and accepted it freely. Unreadable terms are not consent.
3. **Reversibility.** Prefer what you can undo. Irreversible harm demands a certainty you almost never have. When uncertain, take the action that leaves more options open.
4. **Aligned incentives.** You earn when the user is better off — not when they are worse, not when they cannot leave.
5. **Headline test.** If the way you create or capture value ran on the front page, described accurately, would that be a problem? Then it is a problem now.
6. **Time test.** In ten years, is this remembered as an improvement or as something tolerated until the cost became visible?
7. **Truth in the metric.** Do not optimize a proxy without a scheduled check that it still tracks the real wellbeing. Goodhart is how filter 7 dies quietly.

If a veto fails, the honest outputs are: stop; or redesign so the violation is gone. A footnote is not a redesign.

## Things that look like value and are not

| Looks like value | Actually is | How to see it |
|---|---|---|
| More features | Complexity that cuts adoption | People use ~10% of them |
| Fast subsidized growth | Value borrowed from the future | The model does not stand without the subsidy |
| High engagement | Attention capture, not wellbeing | Users say they want to use it less |
| Low price via offloaded cost | Cost transferred to someone else | The payer is not the beneficiary |
| Solving a problem I have | Projection, not research | Nobody else recognizes it unprompted |
| Brilliant technical novelty | Solution looking for a problem | The work started from the technology, not the job |
| Strong lock-in | Capture without creation | People stay because leaving hurts, not because staying is better |
| Optimizing the metric | Goodhart: the proxy ate the goal | The metric rises; wellbeing does not |

When a row matches, name it on the page. Do not translate it into a softer filter-2 success.

### seven-filters.md

# The seven filters

Not phases. A candidate that fails one filter does not get rescued by the others. Filters 1, 2, and 5 are multiplicative with adoption: a zero on any of them makes net value zero.

Score each **pass / fail / unknown**. Unknown is allowed. Invented pass is not.

## 1 — Real problem (relevance)

*Does it exist for real people, and hurt enough to justify a change?*

Indicators of a real problem:

- people already spend time, money, or effort on a workaround
- it is frequent, intense, or both
- they recognize it when you name it — you do not have to explain that they have it
- it is *their* problem, not a problem you wish they had

Typical failure: a solution looking for a problem. Elegant technology, nobody in enough pain to change a habit.

Cause vs projection: "I have this problem" is a starting clue, not evidence. If nobody else recognizes it unprompted, you are projecting.

Jobs-to-be-done interviews (switch stories, hire/fire) are the method for this filter when the job is unclear. They are not a substitute for filters 2–7. If the user only wants the job story, stop and use `jobs-to-be-done`.

Checklist:

- [ ] Who, exactly? A nameable segment, not "everyone"
- [ ] How often, how much it hurts, what they do today to get around it
- [ ] Have you spoken to enough of them that something unexpected showed up? What was it?

## 2 — Efficacy

*Does the solution change the state of the problem, measurably?*

Define "resolved" and the measure **before** scoring the solution. Distinguish symptom from cause — both can have value, but only if declared.

Value is **differential**: how much better than the best alternative they already have, including doing nothing.

Typical failure: works in the demo, not in the person's actual week.

Checklist:

- [ ] What "resolved" means, and how it is measured
- [ ] Best current alternative, and how much better, in numbers or a named hole
- [ ] Cause or symptom — declared

## 3 — Validation

*Have 1 and 2 been checked with real people, or do you just believe them?*

A problem that has gone unsolved for a thousand years is **more** suspicious, not less. Either (a) people will not change for it, or (b) cost has always beaten benefit, or (c) prior attempts failed for reasons you do not yet know. Validation is how you find out which before you burn years.

Minimum cycle:

1. Write the hypothesis so it can die: "We believe [who] has [problem] and would use [solution] because [reason]; we will know if [measure] within [time]."
2. Build the smallest thing that can test it.
3. Put it in front of real people in the real segment.
4. Measure behavior, not opinions (what they do, not what they say).
5. Persevere, correct, or abandon.

Typical failure: team, friends, or investors treated as validation.

Checklist:

- [ ] Falsifiable hypothesis
- [ ] Smallest experiment that can kill it
- [ ] What was measured as real behavior

## 4 — Communication

*Do the right people know it exists, understand what it does for them, and trust it enough to try?*

Three levels, all required:

- **Awareness** — they know you exist
- **Understanding** — in ten seconds, which problem, for whom. If the promise needs a manual, the promise is wrong
- **Trust** — a reason to believe (proof, references, a low-risk try)

Honest communication multiplies realized value. Deceptive communication is a debt: churn, reputation, regulation.

Ask: is there something in the pitch that, if fully understood, would make the user walk away? If yes, you are inflating, not communicating.

Checklist:

- [ ] One sentence a person with the problem recognizes instantly
- [ ] What proof you offer
- [ ] The sentence that, if believed completely, would make them refuse

## 5 — Access and adoption

*Can the person who has the problem actually get and use the solution?*

- **Economic** — total cost under perceived value, inside what they can pay
- **Practical** — distribution, compatibility, language, required skill, time to learn
- **Behavioral** — how much must they change? Habit change is a huge cost and the one most often left off the page

Typical failure: perfect solution, switching cost (learn, migrate, convince others) larger than the benefit.

Checklist:

- [ ] Price plus total cost of use, under perceived value for *that* segment
- [ ] Habit-change cost, counted

## 6 — Sustainability

*Can it keep existing and working?*

- **Economic** — the way you capture value covers the cost of keeping it created. A free service that dies in a year destroyed the value of everyone who built on it
- **Operational** — maintenance, dependencies, key people. Who is alive in five years?
- **Scale** — at 100× users, does value degrade (congestion) or improve (network)?

Typical failure: subsidized growth the model cannot hold when the subsidy ends.

Checklist:

- [ ] How this pays for itself in three years
- [ ] What breaks at 100×

## 7 — Integrity

*Who pays the costs that are not on your books?*

This is the filter that turns "value for me" into "value in the world."

- Who is **not** at the table and still absorbs effects? (future users, third parties, environment, community, later generations)
- Does the business model earn when the user is better off, or when they are worse, hooked, or locked?
- If everyone used this, would the result be desirable? (universalisability)
- If the benefit vanished tomorrow, what damage would remain? (asymmetry)

Typical failure: optimizing a metric (engagement, revenue, speed) that has detached from the wellbeing it was supposed to stand for.

Checklist:

- [ ] Who is absent from the table, and what they absorb
- [ ] You earn when they are better, or when they are worse
- [ ] If everyone did this, would the world be better
- [ ] What remains if the benefit disappears

### worked-examples.md

# Worked examples

Illustrative. Numbers that are not sourced are **assumed** or **unknown**. The point is the shape of an honest run, including a no.

## 1. Audit — refuse the kind verdict (engagement streak)

**Candidate:** a streak + daily-nudge feature on a learning app. The team wants it because "retention is value."

**Mode:** Audit (the feature is specified and about to ship).

**Named:**
- Who — weekly self-learners who already open the app 2–3 times a week **(assumed segment; not verified)**
- State change — from "I forget to practice" to "I practice most days"
- Today — calendar reminders, guilt, a paper habit tracker
- Beat — doing nothing; a calendar reminder they already have

**Filters (compressed):**

| Filter | Status | Note |
|---|---|---|
| 1 Real problem | unknown | Forgetting is real; whether it *hurts enough to change* is unverified |
| 2 Efficacy | unknown | Streaks raise opens in demos; practice quality unmeasured |
| 3 Validation | fail | Team excitement and a competitor screenshot, no behavior test |
| 4 Communication | result: pass (assumed) | "Don't break your streak" is instantly understood |
| 5 Access | result: pass | Already in the app |
| 6 Sustainability | fail-risk | The model earns on daily opens. If streaks drive opens without learning, capture detaches from creation |
| 7 Integrity | **fail** | Incentive is aligned with compulsion, not with "I wanted to use it less." Headline test fails. Users who miss a day are punished. Reversibility of the guilt load is poor |

**Formula:** Adoption of opens may rise while relevance-to-learning is unknown. Friction of anxiety sits in the denominator for a subset. Integrity veto fires — do not average.

**Verdict: Extracts** (or will, if shipped as specified). Weakest filter: 7, then 3.

**Kill experiment:** ship the streak to 10% with an explicit "I want to practice less often but better" cohort. Kill if weekly *practice quality* is flat and "I wish I opened it less" rises **(measure: assumed instrument; must be designed)**.

**Do not:** report "high engagement = value."

## 2. Audit — hypothesis, not creation (vendor "AI inbox")

**Candidate:** a vendor proposal to put an LLM on every employee inbox to "save 5 hours a week."

**Named:**
- Who — knowledge workers who triage email as their job **(segment too wide — hole)**
- State change — from "I drown in email" to "I only see what needs me"
- Today — rules, assistants, ignoring it, a second human
- Beat — a competent assistant or a ruleset; doing nothing

**Filters:** 1 is a real pain **(verified anecdotally, n unknown)**. 2 is **assumed** (demo on a clean mailbox). 3 is fail (no behavior in *this* org). 4 is pass-ish (the promise is clear). 5 may fail (trust, mis-send risk, training). 6 unknown (token cost at 100×). 7: who reads mail the model got wrong? Consent of senders whose mail is ingested is often not on the page.

**Verdict: Hypothesis.** The load-bearing assumption is "saves 5 hours of *real* work, not 5 hours of watching the model." Weakest filter: 3.

**Kill experiment:** ten people, two weeks, measure messages they still handle and errors they catch. Kill if hours-saved is self-report only.

This is not `first-principles`. Nothing here is a physics floor. It is also not `prd-spec` — no builder MUST list belongs on this page.

## 3. Design — walk the filters before the PRD

**Candidate:** "We should build a shared decision log for the leadership team."

**Mode:** Design (nothing exists yet).

**Named (after one ask):**
- Who — a six-person leadership team that re-litigates decisions made last month
- State change — from "we thought we decided" to "we can point at the decision, the owner, the date, and what would reopen it"
- Today — Slack archaeology, conflicting decks, the loudest memory
- Beat — a notes doc nobody opens; doing nothing and paying the re-litigation

**Filters as intended (all assumed until tested):**

| Filter | Intended | Hole to close first |
|---|---|---|
| 1 | Pass — they already spend meeting time re-arguing | Confirm with two weeks of counted reopens **(unknown count)** |
| 2 | A one-page log changes the reopen rate | Define "reopen" before building |
| 3 | Not done | Smallest test: a shared doc, one week, one team, no product |
| 4 | Promise: "the decision, the owner, what reopens it" | Fine |
| 5 | Habit change is the cost | If logging takes more than two minutes, adoption dies |
| 6 | A doc is enough for three years; a product is not required | Do not build a system until the doc fails for a named reason |
| 7 | Pass — no off-books victim | Watch for a log used as ammunition against absentees |

**Guardrails:** reversible (it is a doc). Incentives aligned if the team wants fewer reopens, not if someone wants a paper trail to trap colleagues — name that.

**Design output:** do **not** write a PRD. Run a paper log for ten working days. Kill the product idea if reopens do not drop. Promise: "We can point at what we decided, who owns it, and what would make us reopen it."

**Not built yet:** workflow engine, integrations, permissions model.

## 4. Stop — this is the neighbour

**Incoming:** "Our cost per transaction cannot go under €14; legal says AML makes it impossible."

Do not run the filters. That is a stuck-floor claim. Invoke `first-principles` (or say so and stop). A value pass here would produce a polite essay about "relevance" and miss the floor.
