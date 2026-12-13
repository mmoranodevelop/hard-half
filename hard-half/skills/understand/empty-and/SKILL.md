---
name: empty-and
description: >-
  Prove or kill the claim that several locally-working solutions can coexist:
  write each constraint as a set of allowed values, find the empty AND — the
  smallest pair or n-tuple whose intersection is empty — and name which
  constraint must be dropped, relaxed, or sequenced in time. Use when every
  workstream is green but the whole cannot ship, requirements contradict after
  pairwise review, they want it fast AND cheap AND custom AND compliant, or two
  successful designs cannot share a resource. NOT first-principles (one floor
  on one objective). NOT interdependency-map (schedule couplings across
  projects). NOT issue-tree (why is X down). NOT make-vs-buy. NOT a
  requirements brainstorm: the output is the empty intersection, or an
  exhibited point that proves the AND is nonempty.
license: MIT
---

# Empty And

## The greens can be impossible together

The default agent solves workstreams in parallel and staples the status. Each constraint is locally satisfiable. The **AND** of them is empty: there is no single world in which they are all true at once.

The leading word is **AND**. The work is to exhibit emptiness — the smallest set of constraints with empty intersection — or to exhibit one point in the intersection. "These might conflict" is the default. A named empty tuple, and a drop / relax / sequence, is not.

This is not `first-principles`. That computes a floor for one objective. This asks whether N successful local solutions can be true in the same world. It is not `interdependency-map`: that owns schedule couplings and unblocks. An empty AND can have a perfect Gantt and still be a logical or physical contradiction. It is not `issue-tree`: that diagnoses a down metric.

## When to stop

- One stuck objective, physics or cost floor → `first-principles`
- Cross-project dates and owners, not logical emptiness → `interdependency-map`
- Why is X down → `issue-tree`
- Build vs buy a capability → `make-vs-buy`
- The stated bundle of requirements may itself be a ghost ticket → `ghost-problem`
- Adaptive opponent, not incompatible constraints → `red-queen`
- Implementation of an already-compatible design
- Two load-bearing intake facts still blank after one ask → issues list, stop

## Mode

| Mode | When | Output |
|---|---|---|
| **Prove-empty** | Default. Greens that cannot ship together, or an AND-list of requirements | Empty tuple + drop/relax/sequence + one ASK |
| **Prove-nonempty** | They claim coexistence; you must exhibit a point | One concrete point in the intersection, or the empty tuple you found instead |
| **Sequence** | Emptiness is only simultaneous; time can reopen the set | The order, what is false in each window, what never becomes jointly true |

Infer. Ask only when Prove-empty and Sequence are equally live.

## Protocol

### 0. Intake — write constraints as sets

Load-bearing (two missing after one round → refuse):

1. The list of constraints they want jointly true (names they actually use)
2. For each, what values are **allowed** — a set, not a slogan ("fast" is not a set; "P95 < 200ms on workload W" is)

Also collect: which are already "green" locally; whether they must hold at the same time or may be sequenced; the resource that might be shared (budget, team, spectrum, lock, API, legal entity).

If a constraint cannot be written as a set after one ask, mark it **unlocked** and it cannot enter an AND. Unlocked slogans are how emptiness hides.

Read the bundled reference in this skill **now** if there are more than four constraints, if any is still a slogan, or if they already said "we can do all of it." It holds how to write sets, pairwise vs n-way, and what counts as an exhibited point.

> **Done when:** every constraint in the AND is a set or is marked unlocked-and-excluded.

### 1. Intersect

Pairwise first. Then any n-way the pairs did not catch (three-way emptiness is real: A∩B, B∩C, A∩C nonempty, A∩B∩C empty).

Name the **smallest empty tuple** — the fewest constraints whose AND is empty. Larger lists that contain it are not additional findings; they are the same emptiness with decorations.

If every intersection you can compute is nonempty, you are not done: exhibit **one point** (a toy world is enough) that sits in all the sets at once. "Looks compatible" is not a point.

> **Done when:** either a smallest empty tuple is named, or one exhibited point is on the page.

### 2. Drop, relax, or sequence

Only these exits, and only on members of the empty tuple:

| Exit | Honest form |
|---|---|
| **Drop** | Constraint X is out. Who loses, what they will do |
| **Relax** | X's set enlarges by a named amount. Who pays the enlargement |
| **Sequence** | Not simultaneous. Window 1: these true, that false. Window 2: the reverse. What remains forever empty |

Fighting for the full AND after emptiness is exhibited is how programs stay green until the cutover.

If you sequenced, say what never becomes jointly true. Sequencing is not magic coexistence; it is taking turns.

> **Done when:** every member of the empty tuple has drop, relax, or sequence — or you exhibited a point and the AND stands.

### 3. ASK

Exactly one: `drop X` / `relax Y by Z` / `sequence A then B` / `exhibit a point` / `keep fighting` (allowed only if you name the empty tuple on the same line — eyes open). Owner, date.

Use the bundled template one-pager.md in this skill for the page.

Read the bundled reference in this skill if they want a both-and, or if every workstream is green.

> **Done when:** the page has sets, the empty tuple or an exhibited point, one exit per member of the tuple (or nonempty proof), one ASK — and no stapled greens.

## Anti-patterns

- **Slogan-AND.** "Fast, cheap, good" with no sets.
- **Pairwise-only.** Missed a three-way empty.
- **Gantt-as-proof.** A schedule of impossible things is still empty.
- **Decorated tuple.** Eight constraints listed; the empty pair is buried.
- **Fake point.** A world that violates one set, labelled "compromise."
- **Floor-mix-up.** Computing how cheap one objective could be, not whether N can coexist.

## Bundled references

| File | Read it when |
|---|---|
| the bundled reference in this skill | More than four constraints, slogans still on the list, or they said they can do all of it |
| the bundled reference in this skill | They want a both-and, or every workstream is green |
| the bundled template one-pager.md in this skill | You are writing the deliverable |

## Bundled templates

These templates ship in this skill. The directory package does not keep them as separate files.

### one-pager.md

# Empty AND — [BUNDLE]

```
EMPTY AND  |  [what they want jointly true]  |  as-of: [date]
Mode: Prove-empty | Prove-nonempty | Sequence
ASK: [owner] to [drop X / relax Y by Z / sequence A then B / exhibit a point / keep fighting] by [date]

SHARED WORLD (where the sets meet)
[one shipped system / one budget / one cutover night / named resource]

CONSTRAINTS AS SETS
| Name | Space | Allowed set | Local green? | Unlocked (excluded)? |
| [ ] | [ ] | [ ] | yes / no | no / yes |

INTERSECTIONS
Pairwise empty: [tuple or none]
N-way empty (pairs nonempty): [tuple or none]
Smallest empty tuple: [ ]
Reason there is no element: [conservation / mutex / legal exclusivity / budget identity / …]

IF NONEMPTY
Exhibited point: [named values, one per set, same world]
Ugly but inside every set: yes / no

EXITS (only on members of the empty tuple)
Drop: [who loses]
Relax: [set enlarges by — who pays]
Sequence: [window 1 true/false] [window 2]  Forever empty: [ ]

Keep fighting is allowed only with the empty tuple written on the ASK line.
Not a Gantt. Not one floor. Not schedule couplings.
```

## Bundled references

These notes ship in this skill so the directory package stays within its file cap.

### intersection-method.md

# Intersection method

A constraint enters the AND only as a **set of allowed values**. Slogans stay out until they are sets.

## Writing a set

A set has a **space** (what kind of thing is being chosen) and a **cut** (which of those things are allowed).

| Slogan | Not a set | A set |
|---|---|---|
| Fast | — | P95 latency on workload W < 200ms |
| Cheap | — | Fully-loaded monthly cost ≤ €X at volume V |
| Compliant | — | Satisfies control C as audited by party P this year |
| Custom | — | Per-tenant schema allowed to diverge |
| Realtime | — | End-to-end delay < 50ms including the slowest dependency |

If two constraints live in different spaces, you must say how they meet (they share a resource, a lock, a person, a legal entity, a time window). Unrelated sets do not AND until you name the shared world they inhabit. The shared world is often "one shipped system, one budget, one night of cutover."

Unlocked = excluded from the AND. Write it on the page so nobody pretends it was checked.

## Pairwise then n-way

For n constraints, pairwise is n(n-1)/2 checks. Do them. Most emptiness is a pair.

Then check for **three-way (and higher) emptiness**: every pair nonempty, the triple empty. Classic shape: three designs each pairwise compatible on a shared resource whose capacity holds two but not three.

You do not need a formal proof assistant. You need a reason the intersection has no element: a conservation law, a mutex, a legal exclusivity, a budget identity, a single-threaded person, a spectrum that cannot be split, a consistency requirement that forbids the combination.

If you cannot name the reason, you do not yet have emptiness — you have a suspicion. Either find the reason or exhibit a point.

## What counts as an exhibited point

One concrete world: named values for every constraint's space, each value inside that constraint's set, all at the same time (or in the sequenced windows you claim).

A toy world counts. "System S with two tenants, P95 180ms on W, cost €X, control C held by P" is a point. "A balanced approach" is not.

The point may be ugly. Ugliness is not emptiness.

## Sequence vs coexistence

If emptiness holds only when the constraints are simultaneous, sequence can reopen sets. Write the windows. In each window, name what is *false*. If after all windows some pair is still never co-true, say so — that pair is still empty in the project's life, just not in a single instant.

Do not label a sequence "we get all of it."

### worked-examples.md

# Worked examples

Illustrative. Unknowns stay unknown.

## 1. Empty pair — consistency vs latency vs the same lock

**Incoming:** "Search is green on latency, catalog is green on strong consistency. Cutover is next month."

**Sets (shared world: one customer-facing read path):**
- L: P95 read < 200ms including catalog
- C: every read sees the latest committed write (no replica lag)

**Pair:** on the current architecture both greens were measured on *different* paths. On the shared path, C forbids the stale replica that L used. Empty pair {L, C}.

**Exit:** `relax C` on the search path (eventual, with a named staleness bound) **or** `relax L` (P95 bound that includes a consistent fetch) **or** `sequence` — consistent path for checkout, stale path for browse — and say browse never satisfies C.

**ASK:** `relax C` on browse, owner, date. Do not ship "both greens."

## 2. Three-way — capacity two, ambitions three

**Incoming:** every squad is green: realtime personalization, full audit trail, and on-device processing. Board wants all three.

**Shared resource:** the same user event cannot be (a) processed only on-device, (b) shipped to an auditable store, and (c) used for a server-side realtime ranker, without relaxing one set.

**Pairs** can be nonempty (on-device + audit with delayed upload; server ranker + audit; on-device + local ranker). **Triple** empty under the current definitions.

**Exit:** `drop` server-side realtime **or** `relax` audit to device-side logs with a different control owner **or** `sequence` phases that never overlap the triple.

**ASK:** `drop` one of the three. `keep fighting` only with the empty triple on the same line.

## 3. Prove-nonempty — exhibit a point

**Incoming:** "Legal says encryption-at-rest AND support must decrypt for this ticket type. Impossible?"

**Sets:** rest-encryption with key held by KMS; support decryption for ticket type T under break-glass G with named two-person rule.

**Point:** ciphertext at rest; G opens KMS for T for 30 minutes; two named roles; session logged. Ugly, nonempty.

**ASK:** none of the empty-tuple exits. The AND stands. If they wanted a floor on cost of G, that is `first-principles`, not this skill.

## 4. Refuse slogans

**Incoming:** "We want it fast AND cheap AND custom AND compliant."

No sets after one ask. **Refuse.** Issues list: four spaces and four cuts. Do not produce a both-and essay.
