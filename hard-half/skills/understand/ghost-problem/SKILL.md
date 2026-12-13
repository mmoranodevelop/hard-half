---
name: ghost-problem
description: >-
  Find whether the stated problem is a ghost — a proxy metric, a war that
  already ended, a political artifact, a symptom whose parent would kill it,
  or an inherited slogan nobody can justify — and either prove the stated
  problem is load-bearing or name the problem whose death would make this one
  evaporate. Use when a fix shipped and nothing changed, the team has worked
  the same ticket for months, the "real problem" keeps sliding, they inherited
  a problem nobody can source, or they ask whether they are solving the wrong
  problem. NOT for issue-tree (that decomposes a governing question you already
  accept). NOT for jobs-to-be-done (customer hire/fire). NOT for
  first-principles (the objective is real; the mechanism is stuck). NOT for
  value-problem-solver (worth building). NOT a brainstorm of alternative
  framings: a ghost dies on a test or the stated problem stands.
license: MIT
---

# Ghost Problem

## The stated problem is the first suspect

The default agent solves the problem as typed. That is correct when the typed problem is load-bearing. It is how you burn a quarter when the ticket is a **ghost**: a problem whose perfect solution would not change anyone's Monday, or whose death is implied by solving something else.

The leading word is **ghost**. Nothing is implemented against the stated problem until the ghost either dies on a test or the stated problem stands. Reframing as a creative exercise is not the job. The job is a verdict with a kill test.

This is not `issue-tree`. That skill accepts a governing question and splits it. This one asks whether the governing question should exist. It is not `first-principles`: that attacks a real stuck objective. It is not `value-problem-solver`: that asks who pays. A ghost can be valuable to someone (a coalition, a dashboard) and still be the wrong problem to solve.

## When to stop

- The objective is real, stuck on a floor or mechanism → `first-principles`
- They have not even named a question, only a topic → `issue-tree` first, then come back if the question itself looks hollow
- Customer hire/fire, what to stop building → `jobs-to-be-done`
- Worth building / capture vs create → `value-problem-solver`
- One official unsolved claim to lock and verify → `verified-hard-problem`
- Every option on the table is the same option written differently → `missing-axis` (wrong *space*, not wrong problem)
- Implementation, debugging, or a known best practice
- Two load-bearing intake facts still blank after one ask → issues list, stop

## Mode

| Mode | When | Output |
|---|---|---|
| **Hunt** | Default. A named ticket, a sliding "real problem", a shipped fix that changed nothing | Ghost class + parent or load-bearing verdict + confirmation test + one ASK |
| **Confirm** | They already named a suspected parent / decoy | The test that would kill the suspicion, then the verdict |
| **Dissolve** | Origin check shows the war ended | Stop-work sentence. No new solution |

Infer. Ask only when Hunt and Confirm are equally live.

## Protocol

### 0. Intake — name the stated problem or stop

Load-bearing (two missing after one round → refuse):

1. The stated problem in their words, plus who owns the ticket
2. What already shipped against it, and what changed in someone's week (or "nothing" / "unknown")

Also collect: how long it has been open; who first asserted it; what "solved" currently means on the ticket.

Restate the stated problem **mechanism-free**. If you cannot delete the current solution and keep the sentence, you are still holding a solution, not a problem.

> **Done when:** the stated problem is one mechanism-free sentence, or you have refused.

### 1. Run the three displacement tests

A ghost is not a vibe. It fails at least one of these.

| Test | Question | Ghost signal |
|---|---|---|
| **Monday** | If we solved this perfectly on Friday, whose Monday changes — named person, named hour? | Nobody, or only the dashboard owner |
| **Parent** | Name a Y such that solving Y makes this evaporate | A cheaper or truer Y exists |
| **Origin** | Who asserted this, when, and what would they say now? | No source, or the source would withdraw it |

Read the bundled reference in this skill **now** if more than one signal is lit, or if the ticket is older than two cycles with no Monday change. It holds the five classes (proxy, dissolved, political, symptom, inherited) and the test that kills each.

Write which tests fired and which class is the best fit. Multiple classes may stack; pick the one whose death would do the most work.

> **Done when:** every test has a result (fired / clear / unknown), and one class is named or all three tests are clear.

### 2. Verdict

| Verdict | Meaning | What you write |
|---|---|---|
| **Load-bearing** | The stated problem stands | The Monday that would change, and the test that would *unseat* it later |
| **Displaced** | A parent (or a different problem) is the real one | The ghost, the parent, why the parent's death kills the ghost |
| **Dissolved** | The war ended | What ended it, who still tends the ritual, the stop-work sentence |

A load-bearing verdict without an unseat-test is a slogan. A displaced verdict without a named parent is a reframe. A dissolved verdict that proposes a new project has not dissolved anything.

If the parent is itself stuck on a floor, invoke `first-principles` on the parent — not on the ghost. If the parent is an official unsolved claim, invoke `verified-hard-problem`.

> **Done when:** one verdict is on the page, with the sentence that would falsify it.

### 3. Confirmation test and ASK

The cheapest observation that would confirm the verdict. What is seen, what result kills the verdict, cost, time. You do not invent the observation; you name where it would come from. Missing facts stay **unknown**.

ASK, exactly one: `confirm parent` / `kill ghost` / `keep stated` / `one interview` / `stop the ritual`. Owner, date.

Use the bundled template one-pager.md in this skill for the page.

Read the bundled reference in this skill if the honest output wants to be a clever new framing, or if they asked you to "rethink the problem" with no ticket.

> **Done when:** the page has stated problem, three tests, class, verdict, unseat/confirm test, one ASK — and no solution was built against a ghost.

## Anti-patterns

- **Reframe-as-product.** Five alternative problem statements, no test, no verdict.
- **Solve-anyway.** The ghost is named in paragraph one; paragraph two designs the original ticket.
- **Parent-without-Monday.** A grander problem is declared; nobody's week is specified.
- **Issue-tree-in-disguise.** The governing question is accepted and split. That is a different skill.
- **Value-in-disguise.** "Is it worth it?" is not "is it the problem?"
- **Infinite suspicion.** Everything is a ghost. Load-bearing is a legal verdict; use it when the tests are clear.

## Bundled references

| File | Read it when |
|---|---|
| the bundled reference in this skill | More than one displacement test fired, or the ticket is older than two cycles with no Monday change |
| the bundled reference in this skill | The run wants a clever reframe, or they asked to rethink the problem with no ticket |
| the bundled template one-pager.md in this skill | You are writing the deliverable |

## Bundled templates

These templates ship in this skill. The directory package does not keep them as separate files.

### one-pager.md

# Ghost problem — [TICKET]

```
GHOST PROBLEM  |  [ticket / stated name]  |  as-of: [date]
Mode: Hunt | Confirm | Dissolve
ASK: [owner] to [confirm parent / kill ghost / keep stated / one interview / stop the ritual] by [date]

STATED PROBLEM (mechanism-free)
[one sentence that survives deleting the current solution]
Owner: [ ]    Open since: [ ]    "Solved" currently means: [ ]

WHAT ALREADY SHIPPED
[ ]    Monday change observed: named person / nothing / unknown

DISPLACEMENT TESTS
Monday: fired / clear / unknown — [whose hour, or nobody]
Parent:  fired / clear / unknown — [Y, or none]
Origin:  fired / clear / unknown — [who, when, would they withdraw?]

CLASS
proxy / dissolved / political / symptom / inherited / none (load-bearing)
Kill test for this class: [observation that would make the class wrong]

VERDICT
Load-bearing | Displaced | Dissolved
Falsifier: [sentence]
If displaced — parent: [mechanism-free]    Why parent's death kills the ghost: [ ]
If dissolved — what ended the war: [ ]    Who still tends the ritual: [ ]

CONFIRMATION / UNSEAT TEST
Observe: [ ]    Kill the verdict if: [ ]    Cost / time: [ ]    Unknowns: [ ]

HANDOFF (if any)
first-principles / jobs-to-be-done / verified-hard-problem / missing-axis / none
on: stated | parent

Do not design a solution against a ghost. Load-bearing may proceed to another skill.
```

## Bundled references

These notes ship in this skill so the directory package stays within its file cap.

### ghost-classes.md

# Ghost classes

Five ways a stated problem fails to be load-bearing. Pick the class whose death does the most work. Stacking is allowed; reporting four classes with no parent is not.

Each class has a **kill test**: the observation that would make this class the wrong diagnosis. If you cannot write the kill test, you do not have a class yet.

## 1. Proxy

They named the stand-in they can chart (NPS, ticket volume, cycle time, a RAG status) instead of the hurt.

**Monday test usually fires.** The dashboard owner is the only Monday.

**Kill test:** a named person, outside the reporting chain, whose actual hour of work changes when the proxy moves — and they would notice without being told the number.

Typical failure of the default agent: optimize the proxy.

## 2. Dissolved

The conditions that made the problem real ended. The ritual (standup, committee, OKR, vendor) continues because stopping would require someone to say the war is over.

**Origin test usually fires.** The asserter has left, the regulation changed, the customer churned, the outage was three years ago.

**Kill test:** one current week in which a named person still pays the original cost, not the cost of maintaining the ritual.

Typical failure: a "revamp" of the ritual.

## 3. Political

The ticket exists to keep a coalition together, to occupy a rival, or to prove a function is busy. Solving it would cost the people who opened it.

**Monday test fires in reverse:** someone's Monday gets *worse* if you solve it (they lose a reason to meet, a budget line, a scapegoat).

**Kill test:** the owner will still sponsor the work after you write the Monday-gets-worse sentence on the page. If they flinch, you have the class.

Do not moralize. Name the coalition and the cost of solving. The ASK is often `stop the ritual` or `keep stated` with eyes open — that is a political choice, not a reasoning failure.

Typical failure: a "better alignment workshop" that feeds the coalition.

## 4. Symptom

A parent problem's death would kill this one. The ticket is a downstream flare.

**Parent test fires.** Y is nameable; X is what Y looks like on this team's board.

**Kill test:** solve (or cheaply simulate solving) Y in a slice and watch whether X's tickets still open. If they do, this is not a symptom of that Y.

The parent must be *more local* than a slogan ("culture", "communication", "tech debt"). A parent you cannot put a confirmation test on is not a parent.

If the parent is stuck on a floor, hand to `first-principles`. If it is a customer job, hand to `jobs-to-be-done` *on the parent*.

Typical failure: treating every symptom as its own epic.

## 5. Inherited slogan

Nobody in the room can say who asserted the problem or what "solved" means. It arrived with a strategy deck, a predecessor, or an industry cliché.

**Origin test fires hard.** "We've always had a data quality problem" with no owner, no Monday, no date.

**Kill test:** a dated assertion with a name, and a yes/no for solved that a stranger could score.

Until the slogan is locked into a stated problem, you cannot displace it — there is nothing to displace. Force a sentence or dissolve.

Typical failure: a new workstream titled with the slogan.

## Choosing among them

If Monday is empty and origin is empty → inherited or dissolved; check current cost.
If a Y is obvious → symptom; do not also call it proxy unless the Y is itself a metric.
If solving would punish the sponsor → political; say so.
If the only Monday is a chart → proxy.

Unknown is allowed. "Could be political or dissolved — ASK: one interview with the original asserter" is a complete step-3.

### worked-examples.md

# Worked examples

Illustrative. Facts you do not have stay **unknown**. The point is the shape of an honest run, including a no.

## 1. Load-bearing — do not displace

**Incoming:** "We've been fighting checkout latency for two quarters. Engineering wants to rethink whether latency is even the problem."

**Stated (mechanism-free):** complete a paid order in under T seconds on the P95 path the customer actually uses.

**Monday:** the on-call merchant success person, 14:00–16:00, still refunds carts that die at pay. **Unknown:** exact volume this week.

**Parent:** "maybe it's trust, not latency" — no Y that would evaporate the refunds without the seconds changing.

**Origin:** named PM, dated incident write-up still current.

**Verdict:** **Load-bearing.** Unseat-test: one week of P95 under T with refund volume unchanged → then hunt a ghost. Until that observation exists, do not reframe.

**ASK:** `keep stated`. Hand to `first-principles` if they now say the seconds cannot move.

## 2. Symptom — parent named

**Incoming:** "The backlog of 'data quality' tickets never shrinks. We keep hiring analysts."

**Stated:** "data quality" — still a slogan. Restate: records in store S disagree with source-of-truth R at a rate that breaks report G.

**Monday:** unclear; the analysts' Monday is *maintaining* the tickets.

**Parent:** two writers, no owner of R, no fence on write. Solving the write-ownership would close the disagreement tickets.

**Class:** symptom (of an unowned write), with inherited-slogan flavour on the epic name.

**Verdict:** **Displaced.** Confirmation: assign write-ownership on one entity type for two weeks; count new disagreement tickets on that type.

**ASK:** `confirm parent`. Do not open another data-quality workstream.

## 3. Dissolved — stop the ritual

**Incoming:** "We need a better vendor-risk committee. The current one is theatre."

**Origin:** committee created after a 2019 incident with a vendor no longer in the stack. Current vendors have a different control owner.

**Monday:** nobody outside the committee. The original cost is gone.

**Verdict:** **Dissolved.** Stop-work: do not redesign the committee. If a current control gap exists, that is a *new* stated problem with a current owner — intake it separately, do not inherit the 2019 name.

**ASK:** `stop the ritual`.

## 4. Refuse the brainstorm

**Incoming:** "Let's rethink the problem. Give me five framings."

No ticket, no owner, no shipped fix. **Refuse.** Issues list: stated problem, owner, what already shipped. Five framings without a Monday test are the failure this skill exists to prevent.
