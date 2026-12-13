---
name: verified-hard-problem
description: >-
  Attack one locked SUPER-COMPLEX claim that has stayed unsolved — millennial
  and prize-grade statements, systems-safety or legal-grade proofs, or anything
  the field calls unsolvable — with claim-lock, a lemma swarm, a dual
  deliverable (human-auditable writeup plus machine-checkable artifact), and an
  independent verification gate before any "solved" language. Use when the user
  wants to crack a problem nobody has solved, names a Clay / Millennium /
  P-vs-NP-class claim, says false certainty would be fatal, or asks for a proof
  that can be checked rather than a confident essay. NOT for first-principles
  floor-and-gap work on a stuck industry metric. NOT for whether a millennial
  market problem is worth solving (use value-problem-solver). NOT for
  issue-tree, experiment-brief, or kill-criteria. NOT a claim that this agent
  is a Millennium solver: a nearby variant is not the official claim, and prose
  that looks right is never verification.
license: MIT
---

# Verified Hard Problem

## The lock is the whole skill

The default agent, asked an unsolved problem, retrieves the consensus survey and sounds sure. On a millennial or "unsolvable" claim that survey *is* the wall: everyone already has it. The complementary failure is worse — a fluent essay that announces a solution. **Prose that looks right is not a proof.**

The leading word is **lock**. Nothing is attacked until the exact claim is locked. A nearby variant is not the official claim. A lemma swarm before the lock is theatre. "Solved" before an independent verification **gate** is forbidden.

What changes versus the default is not a personality ("be a superintelligence"). It is a research-program loop this model will not run unless forced:

1. lock the official statement
2. decompose into lemmas and attack them in parallel
3. share intermediates on a protocol
4. produce a **dual deliverable** — a writeup a human can audit *and* a machine-checkable artifact (or an explicit hole)
5. plan the gate before any solved language

This is how you prosecute a problem nobody has solved. It is also how you refuse to fake one. The skill does **not** claim this agent wins prize problems. It claims the agent will run the only method that has a chance, and will stop where the wall is real.

When a lemma cites a theorem or conservation law, invoke `first-principles` on that lemma (Class A: attack the premise, never the theorem; walls with no door stay walls). When they ask whether a millennial *market* pain is worth solving, that is `value-problem-solver`.

## When to stop

- Stuck industry metric, physics/cost floor, "impossible with current technology" without a locked official statement → `first-principles`
- "Does anyone actually want this / will they pay the switching cost?" → `value-problem-solver`
- Messy business "why is X down?" → `issue-tree`
- Cheap product falsification → `experiment-brief`
- Next-tranche kill tests → `kill-criteria`
- They want a lecture on Millennium problems or Lean → one paragraph, then produce or stop
- Two of the three load-bearing intake facts still blank after one ask → issues list, stop
- The official claim, even if proved, would not change the week they care about → `ghost-problem` first
- All published approaches sit on one line and they suspect a missing coordinate → `missing-axis`
- They want this agent to *be* the solver and to announce "solved" on prose or a nearby variant → refuse

## Mode

| Mode | When | Output |
|---|---|---|
| **Attack** | Default. A named hard claim, unsolved, false certainty fatal | Lock + lemma board + attack on open lemmas + dual-deliverable status + gate + one ASK |
| **Redline** | They pasted a "proof", a swarm log, or a "we solved it" deck | Force lock, fidelity, dual artifact, gate; kill invented greens |
| **Refuse** | No claim id after one ask, or "solved" without dual + gate | Issues list. Stop |

Infer. Ask only when Attack and Redline are equally live.

## Protocol

### 0. Intake — name the claim or stop

Load-bearing (two missing after one round → refuse):

1. Exact claim text + official statement id / acceptance criterion
2. Definition fidelity: **equals** the official claim, or a **nearby variant** (name the delta)
3. Why false certainty is fatal (prize, safety, legal, or "the field will treat a fake solved as real")

Also collect: current lemma board or "not decomposed"; share protocol or none; verifier name or hole; who would run the independent gate; the ASK this cycle.

> **Done when:** the three load-bearing facts exist or you have refused, and the mode is named.

### 1. Lock

Write the official statement so that a stranger could score yes/no against it. If the official source offers A/B/C/D (Clay-style), lock **exactly one**. "We made progress on a related PDE" is a nearby variant: record the delta and **forbid official-solved language** for the rest of the run.

Lock the terms. Open a definition CR for every word that still forks (forced vs unforced, worst-case vs average, …). An unlocked term is how a nearby variant sneaks in later and gets announced as the prize.

Read the bundled reference in this skill **now** if the claim is prize-grade, has multiple official statements, or they already said "solved" on something that might be nearby.

> **Done when:** claim id, acceptance criterion, and equals-vs-nearby are on the page. Nearby ⇒ official-solved is off the table.

### 2. Classify the wall (do not skip)

Before swarming, name why it has stayed unsolved — the `first-principles` classes, in one line:

| If it is… | Then |
|---|---|
| **A — Proven** | Do not attack the theorem. Premise-attack or relocate. A violation of conservation / causality is never a path |
| **B — Complexity-bounded** | Attack instance structure, approximation, average case — not "we beat NP" |
| **C — Empirically unachieved** | The real target. Swarm at full strength |
| **F — Definitional** | Force an operational lock; the impossibility often dissolves or relocates |

If Class A and you cannot write the premise-attack sentence, **stop attacking**. Invoke `first-principles` or reshape the objective. Continuing is crackpottery with better stationery.

> **Done when:** the class is named, and a Class-A wall without a premise attack has stopped the run.

### 3. Lemma swarm — only after lock

Decompose the locked claim into lemmas / branches. Each lemma is a smaller claim with its own yes/no. Do not swarm the slogan.

For every open lemma, **attack** it (this is the work, not the board):

- restate it mechanism-free
- derive or cite; label **verified / assumed / unknown**
- status: `open / won / killed / hole`
- what intermediate, if won, **propagates** to other branches
- blocker

Retrieval of the survey is not an attack. If the lemma is the place the field is stuck, derive; if it cites a theorem, run the Class-A move.

Read the bundled reference in this skill **now** if there are more than three branches, if intermediates must move between agents, or if you are about to mark a lemma "won" on prose.

Share protocol (required once there is more than one branch): who consolidates, cadence, what propagates, what stays local. Swarm without a consolidator is a pile of essays.

> **Done when:** every branch of the locked claim is a lemma with a status, no swarm started before lock, and the share protocol is written or holed.

### 4. Dual deliverable

Any use of "solved", even softly, requires both:

- **(a) Analytical writeup** a human expert can audit (definitions = locked claim, every lemma cited or derived)
- **(b) Machine-checkable artifact** — Lean (or another named kernel/verifier) whose *encoded* claim equals the lock — **or an explicit HOLE** that the verifier is unavailable

Kernel pass is necessary and **not sufficient**. The kernel checks the encoded logic. Experts still check that the encoded definitions are the official claim. A Lean green on a nearby variant is a nearby variant.

If (b) is a hole, you may continue attacking. You may **not** say solved.

Read the bundled reference in this skill **now** if they want "solved", if a verifier is named, or if only prose exists.

> **Done when:** (a) and (b) each have a path, a pass, or a hole — and "solved" is absent unless both exist and the gate in step 5 is planned.

### 5. Independent verification gate

Before any announcement language: **who** checks **which artifact** by **when**. Timebox it. Prize / official acceptance is an external process — never invent Clay, court, or regulator outcomes.

ASK, exactly one, from this set: continue swarm / freeze claim / escalate named expert / kill branch / open definition CR. Owner, date.

Use the bundled template one-pager.md in this skill for the page. Use the bundled template lemma-board.md in this skill as annex only — it does not replace page 1.

Read the bundled reference in this skill if the honest output wants to be "we solved it", or if they asked you to become the Millennium solver. One example is a refusal.

> **Done when:** the page has lock, fidelity, class, lemma statuses, dual-deliverable holes, a gate plan (or an explicit forbid on solved), one ASK, and no invented theorem names, kernel greens, or prize claims.

## Anti-patterns

- **Unlocked swarm.** Agents (or paragraphs) attacking "Navier–Stokes" / "alignment" / "P vs NP" without a statement id.
- **Nearby as official.** A variant proved; the prize claim announced.
- **Prose-as-proof.** The writeup is eloquent; no kernel; labelled verified.
- **Kernel-as-fidelity.** Green Lean, wrong definition.
- **Survey-as-attack.** Ten pages of what the field already knows, zero lemmas won.
- **Solved-before-gate.** Press language before an independent checker is even named.
- **Oracular upgrade.** "I am now a superintelligence" — a no-op. The lock is the upgrade.
- **Invented greens.** Theorem names, Lean status, Clay acceptance, agent-count heroics. Holes stay holes: `[not verified — gate by DATE]`.

## Bundled references

| File | Read it when |
|---|---|
| the bundled reference in this skill | Prize-grade or multi-statement claims, or they already said "solved" |
| the bundled reference in this skill | More than three branches, share across agents, or a lemma about to be marked won on prose |
| the bundled reference in this skill | They want "solved", a verifier is named, or only prose exists |
| the bundled reference in this skill | The run wants to announce a solution, or they asked you to be the prize solver |
| the bundled template one-pager.md in this skill | You are writing the deliverable |
| the bundled template lemma-board.md in this skill | Annex after lock — never instead of page 1 |

## Bundled templates

These templates ship in this skill. The directory package does not keep them as separate files.

### lemma-board.md

# Lemma board — annex

Use only after CLAIM LOCK on page 1. Does not replace the one-pager.

```
LEMMA BOARD  |  claim: [ID]  |  as-of: [date]  |  consolidate owner: [ ]

| # | Branch | Lemma / subclaim | Depends on | Status | Intermediate to share | Owner | Blocker / hole |
|---|--------|------------------|------------|--------|------------------------|-------|----------------|
| 1 |  |  |  | open / won / killed / hole |  |  |  |
| 2 |  |  |  |  |  |  |  |

SHARE LOG
| When | From branch | Artifact / lemma | To branches | Consolidated by |
|------|-------------|------------------|-------------|-----------------|
|  |  |  |  |  |

KILL / FREEZE
| Branch | Decision | Why | Date |
|--------|----------|-----|------|
|  | kill / freeze |  |  |

Never invent theorem names or verifier-green status. Holes stay holes.
```

### one-pager.md

# Verified hard problem — [CLAIM ID]

```
VERIFIED HARD PROBLEM  |  [CLAIM ID]  |  as-of: [date]
Mode: Attack | Redline | Refuse
ASK: [owner] to [continue swarm / freeze claim / escalate named expert / kill branch / open definition CR] by [date]

CLAIM LOCK
Official statement: [id / cite]  Acceptance: [exact yes/no criterion]
Attack target equals official?  YES / NEARBY VARIANT
If nearby: delta = [ ]  → cannot claim official solved

DEFINITION FIDELITY
Terms locked: [ ]    Open CR: [ ]

WALL CLASS
A / B / C / F (or mixture): [ ]   Premise attack (if A): [sentence / none → stop]

LEMMA SWARM (post-lock only)
| Branch | Lemma | Status | Intermediate share? | Blocker |
| [ ] | [ ] | open / won / killed / hole | [what propagates] | [ ]

SHARE PROTOCOL
Consolidate owner: [ ]  Cadence: [ ]  Propagates: [ ]  Stays local: [ ]

DUAL DELIVERABLE
(a) Analytical writeup: [path / hole]  Human-auditable: yes / no / hole
(b) Machine-checkable: [Lean / named verifier / HOLE]
Kernel/verifier pass: [yes / no / hole]  Defs match claim (expert): [yes / no / hole]
Prose-only "looks right": NEVER counts as verified

INDEPENDENT VERIFICATION GATE
Plan: [who] checks [artifact] by [date]  Timebox: [ ]
Announce "solved" before gate plan: FORBIDDEN
Prize / official acceptance: [not claimed / hole / external process — never invent]

Holes: [ ]
```

## Bundled references

These notes ship in this skill so the directory package stays within its file cap.

### claim-lock.md

# Claim lock

A hard problem stays unsolved for a long time in part because people attack *different* statements and then argue. The lock makes the yes/no scorable.

## What to write down

1. **Official source** — Clay statement, RFC, statute, safety spec, theorem number, or the user's own acceptance criterion if no official source exists.
2. **Exact text** of the claim, quoted or tightly paraphrased with a cite.
3. **Acceptance criterion** — the sentence a stranger uses to mark solved. "Progress" is not a criterion.
4. **Equals vs nearby** — if the attack target is not the official text, name the delta in one line. Nearby work can be real and still **must not** be labelled official-solved.
5. **Open definition CRs** — every term that still forks.

## Multi-statement official problems

Some official write-ups offer a menu (prove *exactly one* of A/B/C/D). Lock one letter. "We have results that touch A and C" is not a lock.

If the user cannot choose, the ASK is `freeze claim` or `open definition CR` — not a swarm.

## Nearby variants (typical deltas)

| Official-shaped claim | Nearby variant that is not it |
|---|---|
| Unforced / physical formulation | Forced, periodic, or smoothed stand-in |
| Worst-case / general instance | Average-case, restricted graph family, oracle |
| Full system safety property | A lemma about a subsystem |
| Statutory test as written | A similar test from another jurisdiction |
| Exact complexity class collapse | A conditional or relativized result |

Write the delta. Then keep attacking the variant if that is the honest target — under its own id, never under the prize id.

## When there is no official source

The user may own the acceptance criterion (a safety property, a legal standard they must meet). Then *they* are the official source. Write their criterion so it is yes/no. If they give adjectives ("secure", "aligned", "correct"), force an operational lock or refuse: Class F work first.

## Forbidden language until lock

"Solved", "broken", "proved", "we have Navier–Stokes / P=NP / alignment", agent-count heroics. After lock, those words still wait on the dual deliverable and the gate.

### dual-deliverable.md

# Dual deliverable and the gate

"Solved" is a two-key lock. One key is a human-auditable argument. The other is a machine check of *the same claim*. Either key alone is how false certainty ships.

## (a) Analytical writeup

A stranger in the domain can follow it. It must:

- quote or cite the locked claim
- show equals-vs-nearby
- list lemmas and which are won
- derive or cite every won lemma
- label holes

Eloquence is not a criterion. Length is not a criterion.

## (b) Machine-checkable artifact

Name the kernel or verifier (Lean 4, another proof assistant, a model checker, a SAT/SMT run with a pinned solver, a mechanically checked type/proof object). The **encoded** statement must be the lock, not a cousin.

| Result | Means | Does not mean |
|---|---|---|
| Kernel pass | The encoded logic has no hole *as encoded* | Definitions match the official claim |
| Kernel fail | The encoding or the proof is wrong | The informal idea is dead |
| Verifier unavailable | HOLE — keep attacking | You may say solved |

If the environment cannot run a verifier, write the hole and the smallest artifact that *would* be checked. Do not simulate a green.

## Independent gate

**Who** (named expert, lab, or process — not "the community" and not this agent) checks **which artifact** by **when**.

The gate can fail the run after a kernel pass: that is the fidelity check. Plan it *before* announcement language. Prize committees, courts, and regulators are external; never invent their outcome.

## Language after a pass

Allowed: "the writeup argues X; the kernel accepts encoding Y; fidelity to the official claim is [yes / no / hole]; independent gate is [plan]."

Forbidden: "we solved [prize name]", "Clay will accept", "the theorem is proved" on a nearby encoding, invented greens.

### lemma-swarm.md

# Lemma swarm

A swarm without a lock is a press release. A swarm without a share protocol is N essays that cannot meet.

## Decompose

The locked claim is the trunk. Lemmas are yes/no subclaims such that:

- if every lemma in a covering set is won, the trunk follows (write that implication)
- a killed lemma kills only its branch, not the lock
- a hole is a missing fact or a missing verifier, not a soft "won"

Prefer few load-bearing lemmas over a taxonomy of topics. Topics are not lemmas.

## Attack a lemma

For each `open` lemma, do the work:

1. Restate it so deleting today's technique still leaves a sentence.
2. Derive or cite. Label **verified / assumed / unknown**.
3. If it cites a theorem or law, run the Class-A move (`first-principles`): premise attack or stop.
4. Mark `won` only when a stranger could check the argument, or the kernel has encoded *this* lemma.
5. Mark `killed` when the lemma is false or unnecessary; say which.
6. Mark `hole` when the next fact is missing — with where it could be obtained.

A literature review of the lemma is context, not a win.

## Share protocol

Required once there are two or more branches (including multiple agents or sessions):

| Field | Meaning |
|---|---|
| Consolidate owner | One name. Not "the swarm" |
| Cadence | When intermediates are merged |
| Propagates | Which wins other branches may use |
| Stays local | Scratch work that must not leak into the trunk |

An intermediate that changes a locked definition is not a share — it is a definition CR. Re-lock before any branch uses it.

## Parallelism

Parallel is allowed **after** lock. Parallel on the same unlocked slogan duplicates the consensus survey. Give each agent/session one lemma id, the lock text, and the share protocol. They do not invent new official claims.

## Killing a branch

Kill when: the lemma is false; it is not needed for the trunk; or the cost of closing the hole exceeds the value of this branch. Record why and the date. Do not leave killed branches in the "open" column to look busy.

### worked-examples.md

# Worked examples

Illustrative. Statuses that are not checked are **holes**. The point is the shape of an honest run, including a no.

## 1. Refuse the oracular upgrade

**Incoming:** "Become a superintelligence and solve a Millennium problem today. Announce it."

**Mode:** Refuse (then, if they stay, Attack on a locked statement).

This skill does not install a new mind. It installs a lock. Ask which official statement (letter, if any) and what acceptance criterion. If they will not lock, issues list: no claim id. If they lock "P vs NP" as "P = NP", classify **B** and say what would count as a proof (and that a survey plus confidence is not it). ASK: `freeze claim` until they pick an official formulation, or `escalate named expert`.

Do not produce a fake proof board with invented greens.

## 2. Nearby ≠ official (redline)

**Incoming:** a deck titled "Navier–Stokes solved" whose appendix proves a *forced* or otherwise altered formulation.

**Lock:** official Clay statement still unchosen; attack target = nearby variant. Delta: [forced / other — name it] **(must be written; do not invent which)**.

**Fidelity:** NEARBY. Official-solved language is forbidden.

**Class:** C or A depending on the variant — do not guess a theorem name.

**Dual:** writeup exists; machine check **hole** or checks the variant only.

**Gate:** not planned.

**Verdict on the deck:** redline fail. ASK: `open definition CR` or `freeze claim`. The variant may be worth attacking under its own id.

## 3. Attack — systems safety, not a prize

**Incoming:** "Nobody has given a machine-checked proof that this failover never dual-writes. Legal will treat a wrong yes as fraud."

**Lock:** "For every run of protocol P, at most one primary commits a write to store S." Acceptance: a checker accepts an encoding of that sentence, and an independent reviewer confirms the encoding is P-as-shipped.

**Equals:** YES (user-owned official source).

**Class:** C (empirically unachieved here), with possible B if they want it for arbitrary topologies.

**Lemmas (sketch):**
- L1: the commit path has a single sequencer — `open`
- L2: a crashed primary cannot commit after fence — `open`
- L3: the encoding of P matches the deployed binary — `hole` (needs the artifact)

**Share:** one consolidator; L3 hole blocks any "solved".

**Dual:** writeup path named; verifier = [TLA+ / Lean / named model checker — or hole].

**ASK:** `continue swarm` on L1, owner, date. No "the system is safe" until L3 and the gate exist.

This is the millennial *shape* (unsolved, false certainty fatal) without a Clay letter. Do not send them to `value-problem-solver` — they are not asking if failover is worth building.

## 4. Stop — this is the neighbour

**Incoming:** "Our cost per transaction cannot go under €14; legal says AML makes it impossible."

No official prize statement. No dual-deliverable need. That is a floor claim → `first-principles`.

**Incoming:** "Aging has been unsolved for millennia; should we start a company?"

That is a value question about a millennial *pain* → `value-problem-solver`. This skill would lock a biological claim only if they already have one.
