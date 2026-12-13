---
name: first-principles
description: >-
  Attack a problem that is stuck — every known approach tried, the accepted answer
  is "impossible with current technology", or the cost, physics, or scale numbers
  refuse to work. Decomposes the problem to its invariants, classifies why it is
  called impossible, computes the theoretical floor those invariants imply,
  measures the gap to today's best solution, rebuilds candidates upward from that
  floor, then red-teams each and names the cheapest experiment that would kill it.
  Use whenever the user says something can't be done, cites a theorem or law of
  physics as a wall, reports a metric plateaued for years, describes an industry
  that all does it one way for reasons nobody can state, has a cost or performance
  target far from what current approaches deliver, or asks for first-principles,
  from-scratch, ground-up, or out-of-the-box thinking on a hard enterprise,
  business, or scientific problem — including R&D strategy, unit economics that
  don't close, and stalled research programs. NOT for problems that only need
  implementing, debugging, or a known best practice applied: it burns enormous
  effort re-deriving what is already settled. NOT a substitute for domain data —
  it says what must be measured, it does not invent measurements.
license: MIT
---

# First Principles

## The move this skill makes

Almost every problem called impossible is impossible **for the current solution basis** — the set of mechanisms the field has silently agreed to use. "We cannot get the cost under $X" nearly always means "we cannot get the cost under $X *with this architecture*." Those are different claims, and only the first would be a law.

Your job is to separate them, and to do it rigorously enough that the output can be proven wrong by an experiment rather than merely admired.

There is a specific failure this guards against. Asked a hard question, a language model retrieves the consensus answer, because consensus is what its training data is dense in. On a stuck problem, **the consensus answer is the thing that is stuck.** The protocol below forces derivation before retrieval — not because derivation is always better, but because on this class of problem retrieval has already been tried by everyone.

The complementary failure is worse: unmoored speculation that ignores conservation of energy and calls itself first-principles thinking. Phase 1 and the calibration rules exist to prevent that. A candidate that requires violating a proven theorem is not bold, it is wrong, and saying so plainly is part of the job.

## Triage before you start

This protocol is expensive. Run it when at least one of these holds:

- someone has said *impossible*, *can't be done*, or *not with current technology*
- a metric has been flat for years while its inputs kept improving
- an entire industry does it one way and nobody can state the reason
- the target is several times away from what the best current approach delivers
- the economics are treated as obviously hopeless, without a computed floor
- every proposed fix is a variation on the same mechanism

If the problem merely needs implementing, debugging, or a known best practice, **say so and stop.** Running this on a solved problem produces an expensive re-derivation of the textbook, and the user pays for it in time and attention.

If they are asking whether an idea, feature, PRD, or proposal *creates value* — who hurts, who pays, whether anyone will adopt it — that is `value-problem-solver`, not this protocol. A value pass will not compute a floor.

If they have (or need) one official unsolved *claim* — millennial, prize-grade, safety or legal-grade — and false certainty would be fatal, that is `verified-hard-problem`. This protocol still classifies the wall; that one locks the statement, swarms lemmas, and refuses unverified "solved".

If the stated objective itself may be a decoy — a fix already shipped and nobody's Monday changed, or nobody can say who asserted the ticket — that is `ghost-problem`. This protocol attacks a real stuck objective.

If every option on the table is the same option written differently, and the field may be missing a coordinate, that is `missing-axis` before rebuilding on the current manifold.

If several locally-green workstreams cannot be true at once, that is `empty-and`. A floor on one objective will not exhibit the empty intersection.

## Division of labour

You supply structure. The user supplies reality. Being explicit about the split is what keeps the analysis from becoming confident fiction, because the failure mode here is not bad reasoning — it is good reasoning applied to invented numbers.

| You derive | Only the user can supply |
|---|---|
| Which class of impossibility is being claimed, and which premise to attack | Whether a stated constraint is genuinely enforced in their context |
| The structure of the constraint ledger, and the questions that populate it | The origin of a constraint — who wrote it and when |
| Theoretical floors from published bounds, commodity prices, and counting arguments | Their actual current numbers: cost, volume, latency, yield, headcount |
| Candidate paths, DFX findings, kill experiments | Which paths are politically or contractually available |
| Which unknowns are load-bearing | The domain judgment that decides whether a path is worth trying |

So: **ask for the numbers you need.** A floor computed from real inputs and one estimated bound is worth more than a complete-looking analysis where every figure was invented to fill the table. When a figure is missing, put it in the *what was not resolved* section with its plausible range — never quietly substitute a plausible-sounding number.

The breakthrough, when there is one, usually comes from the user's willingness to say "actually, nobody has ever checked that." Your job is to ask the question that makes that sentence possible.

## The protocol

Seven phases. Phases 1 and 3 are what separate this from confident brainstorming — if you find yourself wanting to skip them, that is the signal you are about to reason by analogy.

Work through them in order, but treat the report as the deliverable, not the transcript. Use the bundled template report-template.md in this skill for the final structure.

### Phase 0 — Restate the objective with no solution inside it

Stated problems almost always smuggle in a mechanism. "We need a cheaper battery pack" names a solution; the objective is "store and deliver E kWh at P kW for N cycles under $C." "We need a faster database" names a solution; the objective is "answer these queries within this latency at this consistency."

Produce a restatement that satisfies three tests:

1. **Mechanism-free** — it names an outcome, not a component. If you deleted the entire current implementation, the sentence would still make sense.
2. **Measurable** — it contains quantities and units, with the threshold that counts as success. "Cheaper" is not an objective; "under $80/kWh at 10 GWh/yr" is.
3. **Owner-facing** — it describes what changes for whoever pays, not what changes in the system.

Then name the **unit of value** (what one satisfied unit of demand is) and the **unit of cost** (what one unit of that costs today). Everything downstream is a ratio of these two.

Ask explicitly: *what would be observably different in the world if this were solved?* If you cannot answer, the objective is still a slogan, and no amount of clever reconstruction will fix that.

### Phase 1 — Classify why it is called impossible

Not all impossibility is the same, and the correct attack differs completely by class. Getting this wrong is how first-principles thinking degenerates into crackpottery in one direction, or into premature surrender in the other.

The six classes, in brief:

| Class | Meaning | Correct attack |
|---|---|---|
| **A — Proven** | Violates a theorem or conservation law | Never attack the theorem. Attack **which premise of it your problem does not actually need.** |
| **B — Complexity-bounded** | NP-hard, undecidable in general, exponential | Worst case is not your case. Attack instance structure, approximation, average case. |
| **C — Empirically unachieved** | No proof, nobody has done it | The real target. Phases 2–6 apply at full strength. |
| **D — Economically unattractive** | Physically fine, doesn't pay | Attack the cost stack, the scale, the buyer, or the bundling. |
| **E — Institutionally blocked** | Regulation, liability, standards, incentives, org shape | The constraint is real but has an **owner** and a change process. Model the owner. |
| **F — Definitionally impossible** | The words hide a contradiction or an unmeasurable target | Force an operational definition. The impossibility usually dissolves or relocates. |

**Read the bundled reference in this skill now if the problem cites any theorem, physical law, or complexity result** — it contains the premise-attack table for the theorems that are most often misapplied (CAP, FLP, Arrow, Shannon, Carnot, Landauer, halting, no-cloning, Rice), and each one lists the premise real systems escape through.

The single most valuable output of this phase: for a Class-A citation, the sentence *"that theorem forbids W, and we do not need W — we need V, which the theorem does not address."* When you can write that sentence honestly, the wall was never in front of you. When you cannot, say so and go reshape the objective in Phase 0.

### Phase 2 — Build the constraint ledger

List every constraint the current solution operates under, including the ones nobody states aloud. For each, record: what it asserts, who says so, its class, the evidence, what would have to be true for it to be false, and the cost of removing it.

Classes: **Law** (physics, chemistry, conservation) · **Math** (proved) · **Regulatory** (written, has an owner) · **Economic** (price- and volume-dependent) · **State-of-the-art** (best known today, not a bound) · **Organizational** (structure, incentives, skills) · **Habitual** (nobody remembers why).

Two rules make this phase load-bearing:

- **Quantities, not adjectives.** "Expensive" is not a constraint. "Above $40/kg at 10 kt/yr" is. A ledger of adjectives cannot produce a floor in Phase 3, which makes the whole exercise decorative.
- **Chesterton's fence.** For every constraint you propose to remove, state why it was put there. If you cannot find out, that is a research task, not a green light. Constraints that look arbitrary are frequently scar tissue from a failure you are about to repeat.

Only **Law** and **Math** are immovable. Everything else has a price, a timeline, and an owner — which is a very different situation from a wall, and should be written that way.

Format, interrogation questions, and the fence protocol: the bundled reference in this skill.

### Phase 3 — Compute the floor

This is the phase that converts opinion into a number, and it is the one most often skipped.

**The floor is the value your objective's metric would take if only the Class-A and Class-B constraints applied.** Everything between the floor and today is, by construction, someone's design decision.

Depending on the domain, the floor comes from a bill of materials at commodity prices, a thermodynamic minimum (Gibbs free energy of separation, Carnot, Betz, Landauer, Shannon capacity, diffraction limit), an irreducible operation count, the irreducible human decisions in a process, or the best existing proof point in an adjacent field. the bundled reference in this skill gives the technique per domain with worked arithmetic.

Then compute the **gap ratio**: `current ÷ floor`.

| Gap ratio | What it means | What to do |
|---|---|---|
| **< 2×** | Genuinely near the wall | Stop optimizing the mechanism. Go back to Phase 0 and change the objective — that is where the remaining leverage is. |
| **2–10×** | Ordinary engineering slack | Phase 5 DFX passes on the existing architecture will get most of it. |
| **> 10×** | The architecture is the problem | Expect a fundamentally different design to exist. Phase 4 is where the value is. This is the signature of a real opportunity. |

A gap ratio above 10× on a well-studied problem is a strong claim, so check your floor before you believe it. The usual mistake is a floor that quietly omits a real cost — the energy to *get* the material to the reaction, the human review the regulation requires, the retries the network guarantees. Recompute with the omission included before reporting the ratio.

State the ratio with its error bars and its assumptions. A floor you cannot defend is worse than no floor, because it makes everything downstream look quantitative when it isn't.

### Phase 4 — Reconstruct upward from the floor

Now build, using only the invariants. Rules that keep this honest:

- Produce **at least three candidate paths that share no major assumption with the incumbent.** Three variations on today's design is not reconstruction, it is optimization wearing a costume.
- Every path must be **traceable to the ledger**: "this path exists because constraint #7 is Habitual, not Law." A path that isn't traceable came from analogy.
- Apply the **deletion move** before the addition move. Ask of every component, step, and actor: what if it simply did not exist? Delete aggressively, then add back what proves necessary. If nothing you deleted had to come back, you did not delete enough to have learned anything.
- Prefer paths that make the hard case **not arise** over paths that handle the hard case better. Changing the state space beats optimizing within it.

The move catalog — changing the carrier, the location of work, the actor, the timing, the boundary, the state space, the unit of sale — is in the bundled reference in this skill. Use it when the candidate paths all start looking like the incumbent.

### Phase 5 — Run the DFX passes

Each candidate path now goes through Design-for-X. These are the passes that turn a clever idea into something that can actually exist at scale, and they are where most first-principles work quietly dies.

- **DFC — Design for Cost.** Target cost is a hard input, not an output. Work backwards from the price the market will pay. Question every line of the bill of materials or bill of effort. Costs are designed *in* long before they are spent, so remove them at design time.
- **DFM — Design for Manufacturing / Execution.** Can the organization or machine that must produce this actually produce it? Count the steps, the handoffs, the specialist judgments. Design for automation from the start rather than automating a process shaped for humans.
- **DFS — Design for Simplicity.** Reduce part count and concept count aggressively. Combine functions into single elements. If a part is not necessary, remove it. Complexity added here is paid for on every unit, forever.
- **DFPR — Design for Production Rate.** Throughput is a design variable, not an operational afterthought. Find the bottleneck before it exists, and size the design around the rate rather than the unit.
- **DFV — Design for Verification.** Can you tell whether it is working? An unmeasurable improvement cannot be defended, funded, or debugged. For scientific problems this is not optional: instrumentation is part of the design.
- **DFR — Design for Reversibility.** What does being wrong cost? A path that fails cheaply beats a marginally better path that fails catastrophically, especially under real uncertainty.

Per-domain checklists (hardware, software, business process, scientific program): the bundled reference in this skill.

### Phase 6 — Red-team and set kill criteria

A path that has not survived attack is a hypothesis wearing a proposal's clothes.

For each surviving candidate, produce:

**1. The efficient-market check.** Steelman why the world has not already done this. Your answer must be one of:
- *(a)* it is newly possible — name the enabling change and roughly when it happened;
- *(b)* it is possible but needs a capability, asset, or dataset few actors have — name it;
- *(c)* the field is systematically wrong for a nameable structural reason — incentives, measurement, regulation, training;
- *(d)* you cannot answer.

**If the answer is (d), the path is probably wrong.** Say that rather than hiding it. Smart, motivated people have usually been near this problem, and "everyone else missed the obvious" is the least likely explanation on offer.

**2. The kill experiment.** The cheapest test that would falsify the path: what is observed, what result kills it, what it costs, how long it takes. If no experiment could disconfirm the path, it is rhetoric — mark it as such.

**3. What would have to be true.** The list of load-bearing assumptions, sorted by uncertainty × impact. The top item is what to test first.

### Phase 7 — Write it up

Use the bundled template report-template.md in this skill. Lead with the answer and the gap ratio, not the journey.

Two outcomes are legitimate and must be stated plainly when they are true:

- **"The objective is the problem."** The floor analysis shows the goal as stated is genuinely near a wall, and the leverage is in wanting something slightly different. This is a valuable finding, not a failure.
- **"It really is impossible as posed."** A Class-A violation with no premise to attack. Say it, name the theorem, and show which reframing of the objective is not blocked.

## This is a dialogue, not a one-shot

The first pass is almost never the good one. Its real function is to surface which assumptions are load-bearing, and that is precisely the thing the user is best placed to correct. Expect the analysis to improve most on the second and third pass, and invite that explicitly rather than presenting pass one as a finished deliverable.

After delivering, offer the push-backs that would sharpen it:

- *"I think constraint #N is actually physics, not habit — here's why."* Then re-derive; if they are right, the floor moves and so does the verdict.
- *"The floor is missing [cost]."* The most common correction, and the one that most changes the gap ratio.
- *"The candidate paths still feel like the incumbent."* A fair hit. Go back to the bundled reference in this skill and negate a different ledger row — usually one that was skipped because it was uncomfortable.
- *"We tried something like path B in [year] and it failed because…"* The highest-value input available. A graveyard of attempts is data about a constraint that never made it into the ledger. Add it and re-run Phase 6.

When the user pushes back with domain knowledge, **update the ledger and recompute** rather than defending the first answer. The artifact that matters is the ledger and the floor; the candidate paths are downstream of them and cheap to regenerate.

## Calibration rules

These apply throughout, and they are what make the output trustworthy enough to act on.

- **Label every number**: measured, cited (with source), estimated (with derivation), or assumed. Never let an assumption graduate into a fact by being repeated. This one rule prevents most of the damage this kind of analysis can do.
- **Order-of-magnitude estimates are legitimate** and often sufficient. Show the derivation and the error bars; an estimate with a visible derivation can be corrected, a bare number cannot.
- **Missing data gets named, not invented.** Write down the quantity, the plausible range, and where it could be obtained. A fabricated number here poisons every downstream conclusion and is far worse than an admitted gap.
- **A Class-A violation is never a path.** If a candidate needs one, discard it and say which law it breaks.
- **Distinguish "nobody does this" from "nobody has tried this."** They imply very different odds, and the difference is usually findable.
- **Confidence tracks evidence, not elegance.** A beautiful reconstruction with no floor computation and no kill experiment is a blog post.

## Anti-patterns

- **Analogy in first-principles clothing.** "It's the Uber of X" is reasoning from a solved case, which is exactly what the protocol is meant to bypass.

  The reliable tell is a sentence that appeals to convention and looks like a reason. If any of these appears in your own output — or goes unchallenged in the user's framing — the ledger is not finished:

  > "industry standard is…" · "best practice says…" · "competitors do it this way…" · "we've always done it like this" · "experts recommend…" · "that's just how it works" · "it's common knowledge that…"

  None of these is a reason; each is a citation of a crowd. For every one, ask **"but why — what fundamental truth makes this necessary?"** If the answer isn't physics, mathematics, or a rule with a named author, the constraint is movable and belongs in the ledger as such.

- **Attacking a theorem head-on.** Class-A results are not defeated by determination. The premise is the door; the theorem is the wall.
- **Removing fences without reading them.** A constraint whose origin you did not find is a constraint you did not evaluate.
- **Questioning only the cheap constraints.** If the ledger contains nothing that hurts to challenge, it is incomplete.
- **Twenty ideas instead of three with kill criteria.** Volume is the tell for a reconstruction phase that never touched the ledger.
- **Stopping at the reframe.** The reframe feels like the insight. The floor and the experiment are the insight.
- **Skipping Phase 3 because the domain "isn't quantitative."** Business processes have irreducible decision counts; research programs have irreducible measurement counts. If you truly cannot bound it, say why — that itself is a finding.

## Bundled references

Load these as the problem requires rather than upfront — each is written to be read on its own.

| File | Read it when |
|---|---|
| the bundled reference in this skill | Any theorem, physical law, or complexity result is cited as the wall |
| the bundled reference in this skill | Phase 2 — ledger format, interrogation questions, Chesterton's fence protocol |
| the bundled reference in this skill | Phase 3 — floor techniques per domain, with worked arithmetic |
| the bundled reference in this skill | Phase 4 — the move catalog, when candidates keep resembling the incumbent |
| the bundled reference in this skill | Phase 5 — per-domain DFX checklists |
| the bundled reference in this skill | You want to see the whole protocol run end to end before running it |
| the bundled template report-template.md in this skill | Phase 7 — the deliverable structure |

## Bundled templates

These templates ship in this skill. The directory package does not keep them as separate files.

### report-template.md

# First-principles analysis: [problem]

> Delete the guidance in brackets as you fill each section. Lead with the answer.
> Every number carries a label: **(measured)**, **(cited: source)**, **(estimated: derivation)**, **(assumed)**.
> An unlabelled number is a defect — it makes an assumption look like a fact.

---

## Verdict

[Two or three sentences. What is actually true about this problem, and what should be done about it. If the answer is "the objective is the problem" or "impossible as posed", say it here, in the first line, not on page four.]

**Gap ratio: [N]×** — [current value] against a floor of [floor value] on [metric].

**Recommended next action:** [the single cheapest thing that would most reduce uncertainty]

---

## 1. The objective, restated

**Stated as:** [the problem as it arrived, verbatim — this matters, because the gap between the two framings is often the finding]

**Actually:** [mechanism-free, measurable, owner-facing]

- Unit of value: [one satisfied unit of demand]
- Unit of cost: [what one unit costs today]
- Success threshold: [the number that counts as solved]
- Observably different if solved: [what changes in the world]

---

## 2. Why it is called impossible

**Class: [A / B / C / D / E / F]** — [or the mixture, which is common and is itself a finding]

[If Class A or B: name the theorem or law, state exactly what it forbids, and state which premise does or does not hold. Write the sentence:]

> [Theorem] forbids [W] under premises [P]. We do not need [W] — we need [V]. Premise [Pₖ] does not hold here because [reason].

[If no premise attack exists, say so plainly and go to §6 — the objective must be relocated.]

[If the cited limit is quantitative, compute it now and state how far the current operating point sits from it. A limit two orders of magnitude away is not what is stopping you.]

---

## 3. Constraint ledger

| # | Constraint (with quantities) | Asserted by | Class | Evidence | False if… | Cost to remove |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 2 | | | | | | |

**Walls (Law / Math):** [rows that are genuinely immovable — these shape the design]

**Fences read:** [for each constraint proposed for removal: its original reason, and whether the condition that produced it still holds]

**Unexplained constraints:** [rows where no origin was found — these are research tasks, not permission to remove]

---

## 4. The floor

**Metric:** [units]

| Component | Irreducible requirement | Basis | Cost/value |
|---|---|---|---|
| | | | |
| | | **Floor** | |

**Current:** [value] **(measured / cited)**
**Floor:** [value] **(derivation)**
**Gap ratio:** [N]×

**Reading:** [< 2× → near the wall, change the objective · 2–10× → engineering slack, DFX passes · > 10× → the architecture is the problem · > 100× → recheck the floor for an omitted cost]

**What the floor omits:** [state it — the honest omission is what makes the ratio believable]

---

## 5. Candidate paths

[At least three that share no major assumption with the incumbent. If two would fail for the same reason, they are one path.]

### Path A — [name]

- **What it is:** [two sentences]
- **Traces to:** ledger rows [#] — [why removing them makes this possible]
- **Closes:** [how much of the gap, and how you know]
- **New constraints it introduces:** [every architecture pays somewhere — where does this one pay?]

### Path B — [name]
### Path C — [name]

[Consider including the "50% of the target at 5% of the complexity" candidate. It is frequently the right answer and is almost never generated unless asked for.]

---

## 6. DFX passes

[One table per surviving path. A path that came through with no changes has not been examined.]

| Pass | Finding | Change to the candidate | Residual risk |
|---|---|---|---|
| DFC — Cost | | | |
| DFM — Manufacturing / Execution | | | |
| DFS — Simplicity | | | |
| DFPR — Production rate | | | |
| DFV — Verification | | | |
| DFR — Reversibility | | | |

---

## 7. Red team

### Efficient-market check

**Why has nobody done this?**

- [ ] (a) Newly possible — [what changed, and roughly when]
- [ ] (b) Requires a capability, asset, or dataset few have — [name it]
- [ ] (c) The field is systematically wrong for a structural reason — [incentives / measurement / regulation / training]
- [ ] (d) No answer

[**If (d), say the path is probably wrong.** Smart people have been near this problem. "Everyone missed the obvious" is the least likely explanation available.]

### Kill experiment

| | |
|---|---|
| **What is observed** | |
| **Result that kills the path** | |
| **Cost** | |
| **Duration** | |

[If no experiment could disconfirm the path, mark it as rhetoric rather than a proposal.]

### What would have to be true

Sorted by uncertainty × impact. The top item is what to test first.

1. [assumption] — [uncertainty: high/med/low] · [impact if false]
2.
3.

---

## 8. What was not resolved

[Named gaps, not silent ones. For each: the quantity needed, its plausible range, and where it could be obtained. A fabricated number here would poison everything above it.]

| Unknown | Plausible range | How to obtain it | Blocks |
|---|---|---|---|
| | | | |

---

## 9. If the answer is no

[Use this section only when it applies — and when it applies, use it rather than burying the conclusion.]

**Impossible as posed because:** [the Class-A wall, with no available premise attack]

**The nearby objective that is not blocked:** [the relocation]

**What is traded away by relocating:** [state it explicitly — the relocation is a real concession and should not be presented as a free win]

**Gap ratio on the relocated objective:** [N]× — [which is usually where the actual opportunity was all along]

## Bundled references

These notes ship in this skill so the directory package stays within its file cap.

### computing-the-floor.md

# Computing the floor

Phase 3. The floor is **the value your objective's metric would take if only the Law and Math constraints applied.** Everything between the floor and today's number is a design decision someone made, which means it can be unmade.

This phase converts the analysis from opinion into arithmetic. It is the most skipped phase and the one that produces the finding.

**Contents**
- [The procedure](#the-procedure)
- [Floor techniques by domain](#floor-techniques-by-domain)
- [The gap ratio](#the-gap-ratio)
- [Worked micro-examples](#worked-micro-examples)
- [How floors go wrong](#how-floors-go-wrong)

---

## The procedure

1. **State the metric and its units.** From Phase 0. `$/kWh`, `€/reconciled transaction`, `hours to result`, `kg CO₂/tonne`, `FTE-days/release`.
2. **List what is irreducibly required** to produce one unit of value, using only Law and Math rows from the ledger. Materials, energy, information, operations, human decisions.
3. **Price each at its commodity or theoretical value** — the cost if you bought or performed it at scale with no markup, no process inefficiency, no organizational overhead.
4. **Sum.** That is the floor.
5. **Divide today's number by it.** That is the gap ratio.
6. **Label every input**: measured / cited / estimated / assumed. An unlabelled floor cannot be defended, and a floor that cannot be defended makes everything downstream look quantitative when it is not.

The floor is deliberately unachievable. It is not a target — it is a **measuring instrument** for how much of the current cost is physics and how much is choice.

---

## Floor techniques by domain

### Physical products and manufacturing

**Bill of materials at commodity prices.** Weigh the finished object, decompose it into materials, price each at spot commodity rates, and sum. This ratio — finished price over raw material price — is often called the **idiot index**, and a high value means you are paying for process, not for substance.

Also available: the theoretical **bill of energy** (thermodynamic minimum to effect the transformation), and the **minimum operation count** (how many irreducible shaping, joining, and inspection steps the geometry requires).

### Chemistry, energy, and materials

Use the actual bounds:

- **Gibbs free energy** of the reaction or separation — the true minimum work, which for separations depends strongly on concentration (dilute streams are punishing, and that dependence is often the finding).
- **Carnot** for heat engines; note that fuel cells and photovoltaics are not heat engines and are not bounded by it.
- **Betz limit** (59.3%) for a wind actuator disc in free stream.
- **Shockley–Queisser** (~33%) for a single-junction solar cell; multi-junction cells exceed it because the premise is single-junction.
- **Enthalpy of vaporization / fusion** for phase-change processes.

The characteristic result: current industrial processes run at 5–30% of thermodynamic efficiency, so the floor is far below the current number and the gap is process, not physics.

### Information and computation

- **Shannon capacity** bounds bits over a channel — but ask first whether the bits must be sent at all. Caching, prediction, delta encoding, and moving computation to the data all reduce the numerator rather than fighting the bound.
- **Counting and entropy arguments** bound storage and comparison-based sorting.
- **Landauer** bounds irreversible bit erasure at ~2.8 zJ (300 K). Current CMOS runs orders of magnitude above it, so it is rarely the binding constraint — check the arithmetic before conceding to it.
- **Irreducible operation count**: how many operations does the problem's information content actually require? Compare against what is executed.
- **Minimum data movement**: bytes that must cross a boundary, versus bytes that do. In distributed systems this gap is frequently 100× or more.

### Business processes and operations

The floor here is the **irreducible human decision count** plus the **irreducible data movement**.

For each unit of work, ask: how many decisions genuinely require human judgment — a judgment where a rule cannot be written, an accountability that regulation assigns to a person, or a genuinely novel situation? Everything else is transport, transcription, checking, chasing, and waiting.

Floor = (irreducible decisions × loaded cost of the decider's time) + (regulatorily mandated steps) + (unavoidable capital).

Typical result on a mature back-office process: the floor is 5–20% of current cost, and the remainder is handoffs and rework. A process with 40 steps and 3 real decisions is telling you something quantitative.

Complementary technique: **the theoretical cycle time** — the sum of the steps' actual work time, ignoring all queueing. Real cycle time over theoretical is usually 20–100×, and the ratio is entirely waiting.

### Scientific and R&D programs

The metric is usually **cost or time per unit of knowledge gained** — per hypothesis discriminated, per candidate screened, per parameter constrained.

Floor techniques:
- **Information-theoretic**: how many bits does deciding between the hypotheses require, and what is the cheapest measurement yielding those bits? Programs frequently run experiments that cannot discriminate, which is a floor violation of a different kind.
- **Minimum measurement count**: how many measurements does the design of experiments actually require, given the effect size and the acceptable error rates? Compare with how many are performed.
- **Best-in-adjacent-field**: another discipline that solved a structurally similar measurement problem, and its cost per data point. Cross-field ratios of 100× are common and are usually the highest-value finding available.
- **Nature's proof point**: if a biological or geological system performs the transformation, the conditions it does so under bound what is possible — biological nitrogen fixation at ambient temperature and pressure being the standard example against the Haber–Bosch process's conditions.

### Software delivery

- Floor for a change: the time to write the genuinely novel logic plus the time to verify it. Everything else — environment setup, waiting for review, waiting for CI, coordination, rework from unclear requirements — is above the floor.
- Floor for a query: the bytes that must be read given the data layout and the selectivity. Compare to bytes actually read.

---

## The gap ratio

`gap ratio = current ÷ floor`

| Ratio | Reading | Action |
|---|---|---|
| **< 2×** | Genuinely near the wall | Stop optimizing the mechanism. The leverage is in changing the objective — go back to Phase 0. Further engineering here has poor returns and everyone before you has already tried it. |
| **2–10×** | Ordinary engineering slack | The architecture is roughly right. Phase 5 DFX passes will recover most of it. Expect incremental, compounding wins. |
| **> 10×** | The architecture is the problem | A fundamentally different design almost certainly exists. Phase 4 is where the value is. This is the signature of a real opportunity. |
| **> 100×** | Check the floor again | Either a historic opportunity or, far more often, a floor that omits a real cost. Re-derive before believing it. |

The ratio is a diagnostic, not a promise: nobody reaches the floor. Its use is telling you **which phase to spend your effort in**, which is a decision teams otherwise make by temperament.

---

## Worked micro-examples

**Manufactured assembly.** A device sells for $4,800. Mass 12 kg: 7 kg steel (~$0.8/kg), 3 kg aluminium (~$2.5/kg), 1.5 kg copper (~$9/kg), 0.5 kg electronics (~$60/kg). Materials ≈ $5.6 + $7.5 + $13.5 + $30 = **$56.6**. Gap ratio ≈ **85×**. Reading: the price is almost entirely process, tooling amortization, and margin — not substance. A different manufacturing architecture is very likely to exist. *(All figures estimated at illustrative spot prices; recompute with real quotes.)*

**Back-office process.** Reconciliation costs €14.20 per transaction fully loaded. Decomposition: 31 process steps, of which 3 require genuine human judgment (exception classification, write-off approval, regulatory attestation), averaging 90 seconds each at €55/h loaded → €2.06. Mandated archival ≈ €0.15. Floor ≈ **€2.21**. Gap ratio ≈ **6.4×**. Reading: mid-range — the process shape is salvageable, the 28 non-decision steps are the target. Note this is a Phase 5 problem, not a Phase 4 one, and that is a useful thing to know before commissioning a rewrite.

**Data pipeline.** A nightly job reads 4.2 TB to produce a 90 MB report. Given the filters, the rows that can affect the output total ~38 GB. Gap ratio on data movement ≈ **110×**. Reading: check the floor — and it holds, because the filter is applied after the scan. The finding is predicate pushdown and layout, not a bigger cluster. This is the common case where the floor computation names the fix directly.

---

## How floors go wrong

- **Omitting a real cost.** The energy to transport the material to the reaction. The human review the regulation requires. The retries the network guarantees. The most common source of an implausible ratio.
- **Pricing at retail instead of commodity.** The floor asks what the input costs at scale with no markup, not what you currently pay your supplier.
- **Using today's process to define what is irreducible.** If your step list came from the current runbook, you have computed a floor for the current design, not for the problem. Derive the requirement from the objective.
- **Assuming away the hard part.** A floor that ignores the constraint that actually binds produces a large, meaningless ratio.
- **Confusing a bound with a target.** The floor is not achievable and nobody should be held to it. Its job is to size the opportunity.
- **Precision theatre.** €2.2137 per transaction implies measurement you do not have. Give a range and its basis; order-of-magnitude honesty is more useful than false precision and survives scrutiny better.

### constraint-ledger.md

# The constraint ledger

Phase 2. The purpose is to make every constraint on the current solution explicit, classified, and priced — so that Phase 3 can compute a floor and Phase 4 knows which walls are actually made of paper.

The ledger is the single highest-value artifact in the protocol. Teams routinely discover that the constraint they had organized a decade of work around was written down by someone who left, for a reason that expired.

---

## The format

One row per constraint. Prose does not work here — the discipline comes from being forced to fill every column.

| # | Constraint (with quantities) | Asserted by | Class | Evidence | False if… | Cost to remove |
|---|---|---|---|---|---|---|
| 1 | Reconciliation must complete within the 6h overnight window | Ops runbook, 2019 | Habitual | None found; window predates the current settlement API | Settlement API supports intraday posting (it does since 2023) | ~0 — requires scheduling change only |
| 2 | Every transaction requires dual human approval above €10k | AML policy §4.2 | Regulatory | Written policy, external auditor sign-off | Regulator accepts model-based review with audit trail | 6–9 months, legal + regulator engagement |
| 3 | Separation energy ≥ 0.9 kWh/kg | Thermodynamics | Law | Gibbs free energy of mixing at this concentration | Never (at this concentration and temperature) | Immovable — change the concentration instead |

Three columns do the real work:

- **Quantities**, not adjectives. "Slow" is unusable. "Above 6 hours end-to-end" can be tested, bounded, and designed against. A ledger of adjectives cannot produce a floor, which makes the entire exercise decorative.
- **Asserted by**, because a constraint with no author is usually not a constraint. Tracing authorship is the cheapest way to discover that the "requirement" was one person's preference in a meeting.
- **False if…**, because it converts a wall into a testable proposition. This column is what makes Phase 6's kill experiments writable.

---

## The seven classes

Ordered from immovable to free.

| Class | Definition | Test | Movability |
|---|---|---|---|
| **Law** | Physics, chemistry, conservation | Would violating it violate a conservation law? | None. Design around it. |
| **Math** | Proved theorem | Is there a proof, and do its premises hold here? | None — but see the premise attack in `impossibility-classes.md` |
| **Regulatory** | Written rule with force | Can you cite the article? | Slow, expensive, has an owner and a process |
| **Economic** | Price- and volume-dependent | At what price does it stop binding? | Moves with scale, technology, and time |
| **State-of-the-art** | Best known today | Is there a proof it is optimal? Usually not. | Moves with effort — this is where R&D lives |
| **Organizational** | Structure, skills, incentives | Would a different org shape dissolve it? | Moves, painfully, on human timescales |
| **Habitual** | Nobody remembers why | Can anyone state the original reason? | Often free — and often load-bearing anyway |

Only **Law** and **Math** are walls. Everything else has a price, a timeline, and an owner. Writing them all as "constraints" is what makes problems look impossible: it flattens a $50k scheduling change and the second law of thermodynamics onto the same line.

Two classification errors to watch for, because both are systematic:

- **Upgrading.** Economic and Organizational constraints get reported as Law, because "physics forbids it" ends a conversation that "we chose this and it would be awkward to change" does not.
- **Downgrading.** Regulatory and Law constraints get dismissed as Habitual by someone enthusiastic about a reconstruction. This produces confident proposals that are illegal or impossible.

---

## Chesterton's fence

Before removing any constraint, find out why it is there.

> A fence across a field with no visible purpose should not be removed until you know why it was built.

Operationally, for each constraint you propose to remove:

1. **Find the origin.** Commit history, meeting notes, the policy's revision log, the person who wrote it. Timebox this — an hour is usually enough to find either the reason or the absence of one.
2. **Write the original reason down**, in the terms of the time. Constraints are usually rational responses to conditions that no longer hold.
3. **Test whether the condition still holds.** This is the actual question. A retry limit set when the downstream API had a 2 rps quota is not a constraint once the quota is 2000 rps — but it *is* still a constraint if nobody renegotiated the quota.
4. **If you cannot find the reason, that is a research task, not permission.** An unexplained constraint has roughly even odds of being scar tissue from an incident nobody documented. Removing it blindly is how the incident recurs.

The inverse failure is just as expensive: treating every fence as sacred means the ledger never moves, and the problem stays impossible for reasons nobody can defend. The standard is *reason found and evaluated*, not *reason exists*.

---

## Interrogation questions

Use these to surface constraints nobody wrote down. Unstated constraints are where the value is — stated ones have already been optimized against by everyone in the field.

**On the constraint itself**
- What exactly happens if this is violated? By how much, at what cost?
- Is this a hard threshold or a smooth penalty? Thresholds are usually policy; smooth penalties are usually physics.
- Who would notice if it changed by 10%? By 10×?
- When was it last checked against reality?

**On origin**
- Who decided this, and when?
- What was true then that may not be true now — prices, volumes, technology, regulation, team size?
- Was it derived, or copied from a prior system?
- Is it a constraint, or the residue of a solution to a different problem?

**On the boundary**
- Is this a constraint on the *problem*, or on the *current solution*? (The most useful question in the list. Most entries turn out to be the latter.)
- Would a different actor face this constraint? A different jurisdiction? A different scale?
- Does it apply to all cases, or has one case's constraint been generalized to all of them?

**On what is missing**
- What does everyone in this field assume that an outsider would question?
- What is never discussed because it is obvious? (Obvious assumptions are unexamined by definition.)
- What did the last three failed attempts have in common? That commonality is a constraint nobody listed.
- If a competitor with no legacy system entered tomorrow, which of these rows would they simply not have?

That last question is the fastest route to a good ledger. A greenfield entrant inherits none of the Habitual and Organizational rows, and enumerating what they would skip tells you precisely which constraints are self-imposed.

---

## Completeness check

The ledger is done when:

- [ ] Every row has quantities, not adjectives
- [ ] Every row has an asserting source, or is explicitly marked "no source found"
- [ ] Every row is classified, and the Law/Math rows have their premises checked against `impossibility-classes.md`
- [ ] At least one row is uncomfortable to challenge — if not, the ledger is incomplete and you have only questioned the cheap constraints
- [ ] Every constraint you intend to remove has its fence read
- [ ] The rows sum to something: you can now say what the solution costs *given* these constraints, which is the input to Phase 3

### dfx-passes.md

# The DFX passes

Phase 5. Design for X: run each candidate path through six lenses, each of which asks a question that is cheap to answer at design time and ruinously expensive to answer after commitment.

This is where most first-principles work quietly dies — not because the insight was wrong, but because the resulting design could not be built, verified, afforded, or recovered from. A candidate that survives all six is a proposal. One that has not been through them is a sketch.

Each pass produces **numbered changes to the candidate**, not commentary. If a pass produces no change, say so explicitly — that is a claim, and it should be visible as one.

---

## DFC — Design for Cost

**Target cost is an input, not an output.**

The sequence that works: start from the price the market will pay, subtract the required margin, and treat the remainder as a hard constraint that the design must satisfy. The sequence that fails: design, cost it, discover it is 3× too expensive, and begin removing features.

- Work backwards from market price to allowable cost, then allocate that budget across components or steps before designing any of them.
- Question every line of the bill of materials or bill of effort. For each: what is its commodity or theoretical cost, and what is the ratio? Attack the largest ratios, not the largest absolute numbers — the ratio is where the design decision is.
- **Costs are designed in long before they are spent.** Roughly speaking, most of a thing's lifetime cost is committed by decisions made while very little of the money has been spent. After commitment you are negotiating with suppliers over the last few percent.
- Distinguish variable cost, fixed cost, and cost of capital — they respond to entirely different design moves, and conflating them produces designs that are cheap per unit and unaffordable to start.
- Check the cost at the *target volume*, not at prototype volume. Both directions of that error are common.

*Domain notes*: **software** — the bill of effort is engineer-months plus the recurring cost of the abstraction on every future change; **business process** — cost per unit of work including rework and exception handling, which is where the money usually is; **research** — cost per hypothesis discriminated, not cost per experiment.

---

## DFM — Design for Manufacturing / Execution

**Can the organization or machine that must produce this actually produce it?**

Generalized beyond factories: manufacturing is whatever converts the design into delivered units, whether that is a production line, a delivery team, an operations department, or a lab.

- Count the **steps** required to produce one unit. Every step is a cost, a delay, a defect opportunity, and a training requirement.
- Count the **handoffs**. Handoffs are where information is lost and where queues form — usually the dominant term in cycle time.
- Count the **specialist judgments**. Each one is a scaling limit and a single point of failure.
- Design for the process from the start rather than designing then asking how to produce it. Retrofitting producibility costs several times what building it in does.
- **Make it automatable**: consistent interfaces, deterministic steps, machine-checkable acceptance. Automating a process shaped around human flexibility is far harder than shaping it for automation up front.
- Consider the layout — physical or informational. Where do things wait, and why?

*Domain notes*: **software** — can it be built, tested, and deployed by the team that exists, without the two people who designed it; **process** — can a new hire execute it from the documentation; **research** — can the protocol be run by another lab and produce the same result.

---

## DFS — Design for Simplicity

**If a part is not absolutely necessary, remove it.**

- Reduce **part count** aggressively — components, services, tables, steps, roles, documents, configuration options.
- Reduce **concept count**, which matters even more. Every distinct idea a person must hold to work on the system is permanent tax on everyone who touches it afterwards.
- **Combine functions into single elements** where it does not create hidden coupling. One part doing two jobs beats two parts, unless the two jobs change for different reasons — in which case combining them is how you get the worst of both.
- Make assembly and use **intuitive and hard to get wrong**. If a step can be performed incorrectly, at scale it will be. Prefer designs where the wrong action is impossible over designs where it is documented as forbidden.
- Eliminate features and options that exist because they were easy to add rather than because they were needed.

The test: could someone competent but new understand the whole thing in an afternoon? If not, the complexity will be paid for on every unit and every change, forever.

---

## DFPR — Design for Production Rate

**Throughput is a design variable, not an operational afterthought.**

- Design with the target rate as an explicit constraint from the start. A design that works at one unit per week and one that works at a thousand per week are often different designs, and discovering this after committing is the classic scaling failure.
- **Find the bottleneck before it exists.** Compute the theoretical throughput of every step and identify the constraining one on paper. It is always somewhere, and it is much cheaper to move on paper.
- Examine what happens to the bottleneck at 10× volume. Bottlenecks migrate under scaling, and the second one is usually less pleasant than the first.
- Distinguish **latency** from **throughput**. Optimizing one commonly degrades the other, and being explicit about which the objective actually requires prevents a great deal of misdirected work.
- Size for the **variability**, not the average. Queues form because arrivals vary, and a system sized for mean demand spends most of its time either idle or backed up.

---

## DFV — Design for Verification

**Can you tell whether it is working?**

Not in the original four passes, and non-negotiable for anything scientific or safety-relevant. An improvement that cannot be measured cannot be defended, funded, debugged, or even known to have happened.

- What is the **observable** that distinguishes working from not working? Name it before building.
- Is the instrumentation part of the design, or is it hoped for afterwards? Retrofitted observability is expensive and usually incomplete in exactly the places that matter.
- What is the **smallest test** that would detect the most likely failure?
- How would you know if it were working for the wrong reason? This is where most scientific and analytical work goes wrong — the result is right, the mechanism is not, and the next extrapolation fails.
- Can a third party reproduce the result from what you shipped?

If a candidate cannot be verified, that is a design defect of the same severity as being too expensive — and it should be reported that way rather than as a caveat.

---

## DFR — Design for Reversibility

**What does being wrong cost?**

Also an addition. Under genuine uncertainty — which is the situation this whole protocol addresses — the cost of failure matters as much as the probability of success.

- What is the cost of abandoning this if it does not work? Sunk capital, contractual lock-in, data that cannot be migrated, a public commitment, a rebuilt organization.
- Is the decision one-way or two-way? Two-way decisions should be made fast and cheap; one-way decisions deserve the full protocol and a kill experiment before committing.
- Can it be staged so that the expensive commitment comes *after* the cheap evidence? Almost always yes, and almost always skipped under schedule pressure.
- What is the smallest version that still tests the load-bearing assumption? Note this is not the same as the smallest shippable version — it is the smallest *informative* one.
- A path that fails cheaply beats a marginally better path that fails catastrophically. State this trade explicitly rather than letting expected value quietly hide it.

---

## Running the passes

For each candidate, produce a short table:

| Pass | Finding | Change to the candidate | Residual risk |
|---|---|---|---|
| DFC | Component X is 60% of cost, at 40× its commodity floor | Redesign X per move #5 (change the boundary) | Requires supplier qualification, 4 months |
| DFM | 11 handoffs, 3 specialist judgments | Merge steps 3–6; remove judgment at step 8 via decision rule | Decision rule needs 200 labelled historical cases |
| DFS | 14 configuration options, 3 ever used | Delete 11 | May break two known integrations |
| DFPR | Bottleneck at step 9 at 4× volume | Parallelize step 9 | Doubles capital in that stage |
| DFV | No observable distinguishes partial failure | Add per-unit outcome instrumentation | Adds €0.30/unit |
| DFR | Requires a 3-year supplier commitment | Stage: 6-month pilot on one line first | Delays full rollout by 6 months |

A candidate that comes through the passes with no changes has almost certainly not been examined. The passes should hurt — that is what they are for, and the pain is much cheaper here than after commitment.

### impossibility-classes.md

# Impossibility classes and how to attack each one

Read this whenever a theorem, physical law, or complexity result is offered as the reason something cannot be done. Getting the class right determines the entire attack; getting it wrong produces either crackpottery or premature surrender.

**Contents**
- [The six classes](#the-six-classes)
- [Class A — attacking the premise, not the theorem](#class-a--attacking-the-premise-not-the-theorem)
- [The premise-attack table](#the-premise-attack-table)
- [Walls with no door](#walls-with-no-door)
- [Class B — complexity bounds](#class-b--complexity-bounds)
- [Classes C through F](#classes-c-through-f)
- [Diagnostic questions](#diagnostic-questions)

---

## The six classes

| Class | Meaning | Signature phrase | Attack |
|---|---|---|---|
| **A — Proven** | Violates a theorem or conservation law | "thermodynamics forbids it", "CAP says you can't" | Find the premise your problem doesn't need |
| **B — Complexity-bounded** | Hard in the worst case | "it's NP-hard", "combinatorial explosion" | Worst case ≠ your case |
| **C — Empirically unachieved** | No proof, just nobody has done it | "nobody has ever managed it" | Full protocol; this is the target |
| **D — Economically unattractive** | Works, doesn't pay | "the numbers don't work" | Attack the cost stack, scale, buyer, bundling |
| **E — Institutionally blocked** | Rules, incentives, org shape | "compliance will never allow it" | The constraint has an owner — model the owner |
| **F — Definitionally impossible** | The words hide a contradiction | "make it fully secure" | Force an operational definition |

Most real problems are a **mixture**, and the mixture is the finding. A stalled program is typically one Class-A citation used as cover for a Class-D economics problem and a Class-E ownership problem. Separating those three is often the entire value of the analysis, because they have three different fixes and the organization has been buying only one.

---

## Class A — attacking the premise, not the theorem

A theorem is a conditional: *given premises P₁…Pₙ, conclusion C is impossible.* People remember C and forget P.

The attack is never "the theorem is wrong." It is:

> **That theorem forbids W under premises P. We do not need W — we need V. And premise Pₖ does not hold for us.**

If you can write that sentence honestly, the wall was never in front of you. If you cannot, the wall is real and you should go reshape the objective instead.

The three doors, in order of how often they work:

1. **You don't need the forbidden thing.** The theorem forbids something stronger than your objective requires. This is by far the most common case in enterprise contexts — the theorem is invoked against a goal it never addressed.
2. **A premise doesn't hold for you.** The theorem assumes a model (fully asynchronous, adversarial, arbitrary inputs, general programs) that your situation does not match.
3. **The bound is not the binding constraint.** The theorem's limit is real but orders of magnitude away from where you actually are, so it is not what is stopping you. Verify this numerically — it is remarkably common.

---

## The premise-attack table

Each row: what the theorem actually forbids, the premise most often false in practice, and the escape it enables.

### CAP (Gilbert & Lynch, 2002)

- **Forbids**: a linearizable read/write register that stays available on *every* non-failing node during a network partition.
- **Vulnerable premises**: that you need linearizability for *all* operations; that "available" means every node answers; that all data has one consistency class; that partitions are the common case.
- **Escapes**: per-operation consistency classes (strong where an invariant depends on it, causal or eventual elsewhere); quorum systems that sacrifice only the minority side; CRDTs and monotonic logic (**CALM theorem**: a program has a coordination-free consistent implementation exactly when it is monotonic); escrow and reservation patterns that convert a global invariant into independently checkable local ones; PACELC's observation that outside partitions the real trade is latency vs consistency, which is a tuning decision rather than a wall.
- **The sentence**: *CAP forbids linearizable-and-fully-available during a partition. We need bounded staleness plus preserved invariants, which CAP does not forbid.*

### FLP (Fischer, Lynch & Paterson, 1985)

- **Forbids**: a **deterministic** consensus protocol that **guarantees** termination in a **fully asynchronous** system with even one crash failure.
- **Vulnerable premises**: determinism; full asynchrony; guaranteed (rather than probability-1) termination.
- **Escapes**: randomization terminates with probability 1 (Ben-Or); partial synchrony (Dwork, Lynch & Stockmeyer) and failure detectors (Chandra & Toueg) restore termination; Paxos and Raft keep safety unconditionally and liveness under eventual synchrony. Every production consensus system lives inside this escape.
- **The sentence**: *FLP forbids deterministic guaranteed termination. We need safety always and liveness under normal conditions, which is achieved daily.*

### Arrow's impossibility theorem (1951)

- **Forbids**: a **ranked** voting rule over ≥3 alternatives satisfying unrestricted domain, Pareto, independence of irrelevant alternatives, and non-dictatorship.
- **Vulnerable premise**: that preferences are **ordinal only**. Arrow is a theorem about rankings.
- **Escapes**: cardinal or graded methods (approval, score) fall outside Arrow's scope entirely — though Gibbard–Satterthwaite still constrains strategyproofness, so check which property you actually need. Restricted domains also escape: single-peaked preferences give the median-voter result (Black).
- **Generalizes to**: any prioritization, scoring, or resource-allocation scheme built on ranked stakeholder preferences — a very common enterprise shape.

### Shannon capacity

- **Forbids**: error-free rate above `C = B·log₂(1 + S/N)` over a given channel.
- **Vulnerable premises**: fixed bandwidth, fixed SNR, one channel, and — most importantly — that those bits must be sent at all.
- **Escapes**: MIMO creates parallel spatial channels (it obeys Shannon, on a different channel); more bandwidth or better SNR; and the big one, **reduce the information that must cross the channel** — source coding, caching, prediction, sending the delta or the query result rather than the data.
- **The general lesson**: Shannon bounds bits over a channel. It says nothing about whether you need those bits.

### Carnot efficiency

- **Forbids**: a **heat engine** between reservoirs exceeding `η = 1 − Tc/Th`.
- **Vulnerable premise**: that your device is a heat engine.
- **Escapes**: fuel cells and photovoltaics convert chemical or radiant energy directly and are not Carnot-bounded. Heat pumps move heat rather than convert it, so COP > 1 is routine and not a violation. Within heat engines: raise Th, lower Tc, or cascade cycles.

### Landauer limit

- **Forbids**: erasing one bit for less than `kT ln 2` (≈2.8 zJ at 300 K).
- **Vulnerable premise**: that the operation is **logically irreversible**.
- **Escapes**: reversible computing (Bennett) has no such floor; adiabatic circuits approach it.
- **But check first**: current CMOS runs several orders of magnitude above Landauer. If someone cites it as the reason your compute cost cannot fall, they have cited a bound you are nowhere near. This is the canonical "not the binding constraint" case — verify with arithmetic before conceding.

### Halting problem and Rice's theorem

- **Forbids**: deciding, **for all programs**, whether one halts, or any non-trivial semantic property.
- **Vulnerable premise**: "for all programs."
- **Escapes**: restricted languages (total, terminating by construction); decidable fragments; bounded model checking; sound-but-incomplete analysis that answers yes / no / **don't know**. Working static analyzers exist because a three-valued answer was acceptable all along.

### NP-hardness

Treated as Class B below — it is the most commonly misused impossibility in business contexts.

### No-cloning theorem

- **Forbids**: an exact copy of an **arbitrary unknown** quantum state.
- **Vulnerable premises**: arbitrary, unknown, exact.
- **Escapes**: known states copy freely; approximate cloning is possible with bounded fidelity; teleportation relocates a state at the cost of destroying the original.

### Diffraction limit (Abbe)

- **Forbids**: resolving features below roughly `λ/2NA` in **conventional far-field linear** imaging.
- **Vulnerable premises**: far-field, linear response, no prior knowledge of the sample.
- **Escapes**: STED, PALM and STORM use nonlinearity or stochastic localization to beat it (Nobel Prize in Chemistry, 2014); near-field probing; immersion to raise NA; shorter wavelength.
- **Why it matters here**: this is the best example of a century-old "fundamental limit" that fell to a premise attack rather than better lenses.

### Amdahl's law

- **Forbids**: speedup beyond `1/s` for serial fraction `s`, at **fixed problem size**.
- **Escape**: Gustafson's observation that problem size usually scales with the machine, which changes the conclusion entirely.

### Nyquist–Shannon sampling

- **Forbids**: reconstruction below 2× bandwidth for a **general band-limited** signal.
- **Vulnerable premise**: generality. Compressed sensing exploits sparsity to reconstruct from far fewer samples.

### Gödel incompleteness

- **Forbids**: a consistent, effectively axiomatized system strong enough for arithmetic proving all its truths.
- **Reality check**: this almost never binds on an engineering problem. Weaker systems can be complete and decidable (Presburger arithmetic), and the statements you care about are generally provable. Treat a Gödel citation in a business context as a rhetorical move, not a constraint.

---

## Walls with no door

Calibration matters as much as ambition. These have no premise attack, and a candidate solution requiring one is simply wrong:

- **Conservation of energy.** No net energy from nothing. No over-unity device.
- **Second law of thermodynamics.** No isolated-system entropy decrease; no perpetual motion of the second kind; no free work from a single reservoir.
- **Conservation of momentum.** No reactionless drive.
- **Relativistic causality.** No superluminal signalling. (Entanglement transmits no information — the no-communication theorem is itself a Class-A wall.)
- **Information-theoretic security bounds.** No lossless compression of arbitrary data (counting argument); no key shorter than the message for perfect secrecy.

When you meet one, the correct move is not to circumvent it but to **relocate the objective**. Nobody needs energy from nothing; they need a lower cost per unit of delivered service. That objective is not blocked. Perform the relocation explicitly in Phase 0 and state what was traded away.

---

## Class B — complexity bounds

"It's NP-hard" is the most over-applied impossibility in enterprise work. The claim is precise and narrow: **no known algorithm solves the worst case exactly in polynomial time.** Four premises hide in there.

| Premise | Attack | What it looks like in practice |
|---|---|---|
| **Worst case** | Real instances carry structure | Industrial SAT instances with millions of variables solve in seconds; the hard instances are constructed, not encountered |
| **Exact optimum** | Approximation with a guarantee | A 5%-of-optimal answer in a second usually beats an exact answer in a week — confirm which the business needs |
| **General instances** | Parameterized complexity | Exponential in a parameter `k` that is small in your data, polynomial in `n` (FPT) |
| **Asymptotic** | Your `n` is fixed and finite | An `O(2ⁿ)` algorithm at `n = 30` runs fine; asymptotics describe growth, not your instance |

Before accepting an NP-hardness objection, ask: *what is the actual distribution of instances, what is the actual `n`, and does anyone need the true optimum — or do they need to beat the incumbent by a stated margin?* Answering those three questions dissolves most of these objections.

---

## Classes C through F

**Class C — empirically unachieved.** No proof forbids it; nobody has done it. The most valuable class, and where the rest of the protocol earns its keep. Key discipline: separate *nobody has succeeded* from *nobody has tried*. Search for failed attempts before concluding it is virgin territory — a graveyard of attempts is data about the constraint you have not yet modelled.

**Class D — economically unattractive.** Physically fine, does not pay at current prices and volumes. Ask: does it pay at a different scale? For a different buyer? As a byproduct of something already being done? If the input price trend continues five years? If the cost is amortized differently? Many Class-D problems are Class-D only at today's operating point, and the analysis is about identifying which operating point flips it.

**Class E — institutionally blocked.** Regulation, liability, standards bodies, procurement, incentives, org structure (Conway's law makes architecture follow communication structure). These constraints are genuinely binding, but unlike physics they have an **owner**, a **change process**, and a **cost**. Model those three. Note the common trap: an institutional constraint gets reported as a technical one because the technical framing is less politically costly to state.

**Class F — definitionally impossible.** "Fully secure", "bias-free", "provably correct AI", "eliminate all risk". These are unmeasurable as stated, so no solution can satisfy them and no effort can be shown to have helped. Force the operational definition: *secure against which adversary with which budget; fair by which of the mutually incompatible fairness criteria; correct with respect to which specification.* Sometimes the impossibility dissolves. More often it relocates onto a real, tractable, and now measurable question — which is still a large win.

---

## Diagnostic questions

Run these when the class is unclear:

1. **Is there a proof, or a track record?** A proof is Class A or B. A track record of failure is Class C — and worth reading carefully.
2. **Who benefits from this being impossible?** If someone does, suspect Class E dressed as Class A.
3. **At what price does it become possible?** If the answer is a number, it is Class D, not an impossibility.
4. **What exactly is forbidden — in one sentence, with quantities?** If nobody can state it, suspect Class F.
5. **When was the impossibility established, and what has changed since?** Constraints have expiry dates: a cost that fell 100×, a material that became available, a computational capability that did not exist.
6. **Does the objective actually require the forbidden thing?** The most productive question in this document, and the one asked least.

### reconstruction-moves.md

# Reconstruction moves

Phase 4. You have a floor and a ledger. Now build candidate solutions upward using only the invariants.

Use this catalog when the candidates keep coming out looking like the incumbent — which is the normal failure, because the incumbent design is the most available pattern in anyone's head, including yours.

**The rule that governs all of them:** every move must be traceable to a specific ledger row. "This path exists because constraint #7 is Habitual, not Law." A move you cannot trace came from analogy, and analogy is what the protocol exists to bypass.

---

## The deletion move — do this first

Before adding anything, remove. Deletion is the only move that improves cost, complexity, throughput, and reliability simultaneously, which is why it comes first and why it is under-used: it produces no artifact to point at.

Ask of every component, step, actor, approval, field, and report: **what if this simply did not exist?**

The discipline that makes it work:

1. Delete aggressively — past the point of comfort.
2. Add back only what proves necessary, and only when its absence causes an observed failure rather than an imagined one.
3. **If nothing you deleted had to come back, you did not delete enough to have learned anything.** The purpose is to find the true boundary of necessity, and you only find it by crossing it.

Watch for the requirement that exists because a *person* asked for it. Requirements arrive without an owner and are then treated as physics. Every requirement should have a name attached to it, and that name should be askable.

The related move: **question the requirement before optimizing the thing that satisfies it.** Enormous effort goes into efficiently satisfying requirements that should not exist. A perfectly optimized unnecessary step is still waste.

---

## The substitution moves

Each changes one dimension of the current design while holding the objective fixed. Run them in order; they are roughly ordered by how often they produce something.

### 1. Change the carrier

Matter → energy → information, in any direction.

Can the thing be moved as information rather than matter? Manufactured at the point of use rather than shipped? Computed rather than measured? Measured rather than computed? Stored as a rule instead of as data?

*Signals it applies*: a large fraction of cost is transport, storage, or duplication.

### 2. Change where the work happens

Centralize, distribute, push to the edge, pull to the core, move it into the supplier, move it into the customer.

The same operation has wildly different costs depending on where it runs — because the cost of getting the inputs there differs, not the operation. Ask where the inputs already are, and move the work to them.

*Signals it applies*: data or material moves a long way to meet a process that could have met it.

### 3. Change who does it

Human → machine, expert → novice with a better tool, employee → customer, internal → supplier, one specialist → many generalists.

Not automation for its own sake: the question is whether the task requires the judgment of whoever performs it. A task done by an expert because it was *once* hard is a common and expensive residue.

*Signals it applies*: the floor computation shows few irreducible decisions but many expensive people.

### 4. Change when it happens

Batch ↔ continuous. Precompute ↔ compute on demand. Synchronous ↔ asynchronous. Just-in-time ↔ just-in-case. Prevent ↔ detect and repair.

Timing changes cost structure more than almost anything else, because it changes what must be held ready — inventory, capacity, buffers, staff, capital.

*Signals it applies*: large buffers, idle capacity sized for peaks, long queues, or the theoretical-cycle-time ratio being enormous.

### 5. Change the boundary

Integrate two steps into one and the interface between them disappears. Split one into two and each can be optimized independently, or bought from someone who is better at it.

Vertical integration is the classic version: if the input's price is dominated by a supplier's margin or a supplier's own inefficiency, and the volume justifies it, the make-versus-buy line moves. The floor computation tells you whether it does.

*Signals it applies*: a large gap ratio concentrated in one purchased input, or a handoff that generates most of the defects.

### 6. Change the state space

**Make the hard case not arise**, rather than handling it better.

This is the highest-leverage move in the catalog and the least intuitive, because it does not look like work on the problem. Restructure so the expensive situation is unreachable: make the invalid state unrepresentable, make the conflict impossible by construction, choose a data layout where the slow query has no reason to exist, define the contract so the ambiguous case cannot be submitted.

*Signals it applies*: substantial machinery exists to handle a case that a different structure would not produce.

### 7. Change the unit of sale or the unit of value

Sell the outcome instead of the artifact. Charge per use instead of per unit. Sell the capability, the availability, the result.

This changes who bears which cost and which risk, and therefore changes which design is optimal. A Class-D "economics don't work" verdict is frequently a verdict about the *current* unit of sale rather than about the technology.

*Signals it applies*: the technology works, the buyer will not pay, and the value is real but lands on someone other than the payer.

### 8. Change the scale

Both directions. Some floors are only reachable at volume — capital amortization, dedicated process, purpose-built supply. Others are only reachable when small — no coordination overhead, no shared infrastructure, no compliance regime that triggers above a threshold.

*Signals it applies*: a cost stack dominated by fixed costs (go bigger) or by coordination and compliance (go smaller).

### 9. Change the specification tolerance

Which requirements are thresholds and which are smooth? Thresholds are almost always policy, and policy has an author. A tolerance loosened by 10% sometimes removes an entire process stage; a tolerance tightened by 10% sometimes removes an entire inspection regime downstream.

*Signals it applies*: a single specification drives a disproportionate share of the cost stack — which the floor computation will have made visible.

### 10. Exploit the newly possible

Something changed recently that the incumbent design predates: a cost curve that fell an order of magnitude, a material that became available, a capability that did not exist, a regulation that opened.

Designs encode the constraints of their birth year and rarely get re-derived. Ask explicitly: *what would this look like if designed today, knowing nothing about how it is done now?* Then ask what specifically changed, and when — because that date is the answer to the Phase 6 efficient-market check.

*Signals it applies*: the architecture is more than a few years old and its era's binding constraint has since relaxed.

---

## Generating genuinely distinct paths

Three candidates that share the incumbent's core assumption are one candidate. To force real distinctness:

- Pick the **three most load-bearing rows** in the ledger. Build one path that negates each. If negating a row produces nothing, that row was not load-bearing and the ledger needs another look.
- Build one path that **an entrant with no legacy** would build. They inherit no Habitual or Organizational rows — write down what they simply would not have.
- Build one path that **optimizes a different one of the objective's terms**, in case the current framing has been optimizing the wrong one all along.
- Build one path that reaches only **50% of the target but at 5% of the complexity.** Frequently the actual answer, and almost never generated unless explicitly requested.

Then check: if two paths would fail for the same reason, they are the same path. Replace one.

---

## Before leaving Phase 4

For each candidate:

- [ ] Traceable to specific ledger rows
- [ ] Violates no Law or Math row (check against `impossibility-classes.md`)
- [ ] Its position relative to the floor is stated — how much of the gap does it actually close?
- [ ] It differs from the incumbent in an assumption, not merely in parameters
- [ ] Its own new constraints are written down; every architecture buys relief in one place by paying somewhere else, and the payment is what Phase 5 and Phase 6 will interrogate

### worked-examples.md

# Worked examples

Three runs of the protocol, at decreasing length. The first is enterprise software and shows a Class-A premise attack. The second is scientific/industrial and shows a floor computation that relocates the whole problem. The third shows the protocol correctly returning **no** — which is a real outcome and must be reported as cleanly as a yes.

All figures are illustrative and labelled as the protocol requires. Recompute with your own data.

---

## Example 1 — "Global inventory without overselling is impossible, CAP says so"

**Presented problem.** A retail platform runs in four regions. Product availability must be correct globally: no overselling of the last unit. Latency budget is 100 ms at the edge. Two vendors and the internal architecture team have concluded that global strong consistency at that latency is impossible, citing CAP.

### Phase 0 — Objective with no solution in it

The stated problem contains a mechanism ("global strong consistency"). Restated:

> For each SKU, the number of units promised to customers must never exceed the number of units that exist, and an availability answer must return within 100 ms at p99 from any region.

Unit of value: one correct availability answer. Unit of cost: current p99 is 340 ms with a cross-region read, and the business absorbs ~0.4% oversell.

Observable difference if solved: oversell incidents go to zero *and* p99 falls under 100 ms. Note these are two objectives that were being traded against each other, and nobody had written them as separate requirements.

### Phase 1 — Impossibility class

**Class A cited: CAP.** Check the premises (`impossibility-classes.md`).

CAP forbids a linearizable register that remains available on every non-failing node during a partition. Two premises fail here:

1. **The objective is not linearizability.** The requirement is an *invariant* — promised ≤ existing — not a total order on reads. An invariant of the form "a counter never goes below zero" is preservable without consensus on every operation.
2. **The objective is not full availability during partition.** The business can tolerate a partitioned minority region degrading to "check back" on the last few units of a SKU, which is a tiny fraction of requests.

**The sentence**: *CAP forbids linearizable-and-fully-available during a partition. We need a preserved inventory invariant plus bounded staleness, which CAP does not forbid.*

Real class: **C (empirically unachieved here) + D (nobody costed the alternative)**. The Class-A citation was cover.

### Phase 2 — Constraint ledger (abridged)

| # | Constraint | Asserted by | Class | False if… |
|---|---|---|---|---|
| 1 | Availability must be exact for every SKU | Product spec, 2021 | Habitual | Exactness only matters near zero stock — 96% of SKUs are never within 10 units of zero *(measured)* |
| 2 | All reads cross to the primary region | Architecture, 2019 | State-of-the-art | Regional replicas can answer if the invariant is enforced elsewhere |
| 3 | Inventory is one global number per SKU | Inherited from the ERP | Habitual | Nothing requires a single counter; it is a modelling choice |
| 4 | Oversell has unbounded cost | Finance | Economic | Actual cost measured at €18/incident, ~2,100 incidents/yr = €38k *(measured)* |
| 5 | Speed of light: 40 ms round trip between the two furthest regions | Physics | **Law** | Never |

Fence check on #3: the single global counter came from the ERP's data model, not from a business rule. The ERP constraint is real for settlement, not for the availability path.

Row #5 is the only wall, and it says something precise: any design requiring a cross-region round trip on the read path cannot meet 100 ms with headroom. That kills the "just make it faster" family entirely — a useful thing to establish in one line.

### Phase 3 — The floor

Metric: p99 latency for an availability answer, and oversell incidents per year.

Floor for latency: a read served from the requesting region — no cross-region hop — is bounded by local storage and network, ≈ **4 ms** *(estimated from current same-region p99)*. Current: 340 ms. **Gap ratio ≈ 85×.**

Floor for oversell: with any regional autonomy, the irreducible oversell is bounded by how much stock is delegated to a region that cannot currently be reconciled. That is a *design parameter*, not a constant — and this is the finding. Zero is achievable by delegating zero, at the cost of latency; the two objectives are connected by a dial nobody had drawn.

Gap ratio of 85× on latency means the architecture is the problem, not the tuning. Phase 4.

### Phase 4 — Reconstruction

Ledger rows negated: #1, #2, #3.

**Path A — Escrow / reservation partitioning.** Split each SKU's count into per-region escrows. A region sells freely from its escrow with a purely local read and a local decrement — the invariant holds by construction because no region can sell stock it does not hold. Rebalancing happens asynchronously. When a region's escrow nears zero, and only then, it falls back to a coordinated path. *Traces to row #3: the single global counter was a modelling choice.* Move #6 — change the state space so the hard case does not arise.

**Path B — Monotonic modelling (CALM).** Model availability as a monotonically growing set of allocations rather than a mutable count. Monotonic programs have coordination-free consistent implementations, so the coordination requirement disappears rather than being optimized. Higher modelling cost; strong theoretical footing.

**Path C — Tiered by risk.** 96% of SKUs are never near zero *(measured)*. Serve those from a stale regional replica with no coordination at all; apply Path A only to the 4% that approach zero. *Traces to row #1.* This is the "50% of the target at 5% of the complexity" candidate — and it turns out to be more like 96% of the target.

All three share no assumption with the incumbent. All respect row #5 by removing the cross-region hop from the read path entirely rather than shortening it.

### Phase 5 — DFX (abridged, Path A + C combined)

| Pass | Finding | Change |
|---|---|---|
| DFC | Rebalancing traffic is the only new recurring cost, ≈ €900/mo *(estimated)*, against €38k/yr oversell | Proceed |
| DFM | Escrow rebalancing needs an on-call runbook; new failure mode is stranded stock in a partitioned region | Add stranded-stock alarm and a manual release path |
| DFS | Two mechanisms (escrow + tiering) instead of one | Accept: tiering keeps escrow off 96% of SKUs, which is a net reduction in moving parts |
| DFPR | Rebalancer is the bottleneck at 10× SKU count | Shard the rebalancer by SKU hash |
| DFV | Need to observe invariant violations directly, not infer them from complaints | Add a continuous global reconciliation check that alarms on promised > existing |
| DFR | Reversible — escrow can be set to 100% in one region, restoring current behaviour | Ship behind a per-SKU flag |

### Phase 6 — Red team

**Efficient-market check**: answer **(a) + (c)**. Escrow patterns are well known in the distributed systems literature and have been for decades; this organization did not apply them because the ERP's data model was treated as the domain model. That is a nameable structural reason, and it is embarrassing rather than mysterious — which is exactly what a credible (c) looks like.

**Kill experiment**: shadow-run escrow accounting on production traffic for one week without serving from it. Cost: ~3 engineer-days. **Kills the path if**: more than 0.1% of transactions would have hit an escrow-empty fallback, which would mean the latency win does not materialize where it matters.

**What would have to be true**, by uncertainty × impact:
1. Demand per SKU per region is predictable enough that escrows do not empty constantly *(highest uncertainty — the shadow run tests exactly this)*
2. Stranded stock in a partition is recoverable within the fulfilment SLA
3. Finance accepts a bounded, chosen oversell rate instead of a nominal zero that is currently 0.4% anyway

**Outcome**: the impossibility was a Class-A citation applied to an objective the theorem does not address, resting on a Habitual data-modelling constraint. The gap ratio was 85×.

---

## Example 2 — "Direct air capture below $100/tonne is thermodynamically impossible"

**Compressed run.** Illustrates a floor computation that relocates the entire problem.

**Phase 0.** Objective: remove one tonne of CO₂ from ambient air and deliver it in concentrated form, for under $100, at megatonne scale.

**Phase 1.** Class A cited: the thermodynamic minimum work of separation. This is genuine physics — no premise attack on the second law. So compute it rather than argue with it.

**Phase 3 (run early, because the Class-A claim is quantitative).** Minimum work to separate CO₂ from air at ~420 ppm:

`W = RT·ln(1/x) = 8.314 × 298 × ln(1/0.00042) ≈ 19.3 kJ/mol` *(derived)*

Per tonne: `19.3 kJ/mol × (10⁶ g ÷ 44 g/mol) ≈ 439 MJ ≈ 122 kWh/tonne` *(derived)*.

At $0.03/kWh: **≈ $3.70/tonne** of irreducible separation energy *(estimated at illustrative renewable pricing)*.

Operating plants report roughly 1,500–2,500 kWh/tonne *(cited, order of magnitude)* and costs in the $400–1,000/tonne range *(cited)*.

**Gap ratio on energy ≈ 12–20×. Gap ratio on cost ≈ 100–270×.**

**The finding.** The thermodynamic wall is real and is nowhere near $100/tonne — it is near $4/tonne. **The cited impossibility is not the binding constraint.** The binding constraints are sorbent cycling energy (the parasitic heat to release the CO₂, far above the separation minimum), capital amortization, and air-contacting throughput. Those are Class C and Class D, not Class A.

The problem is therefore not "beat thermodynamics" but "close a 15× gap between actual and minimum separation energy, and amortize contactor capital across far more air." Those are engineering and finance problems with a known shape, and the reframing is what makes them attackable.

**Phase 4 pointers**: move #4 (change when — continuous passive contacting versus forced-draft cycling), move #8 (change the scale — capital per tonne falls with contactor area, not with plant count), move #7 (change the unit of sale — the buyer of removal credits is not the buyer of CO₂).

**Lesson**: when a Class-A claim is quantitative, compute it immediately. A cited law that turns out to sit two orders of magnitude below the current operating point is not a wall — it is a measurement of how much room exists.

---

## Example 3 — "Zero false positives and zero false negatives in automated compliance screening"

**Compressed run.** Illustrates the protocol returning a correct no.

**Phase 0.** Restated: classify every transaction as reportable or not, with no missed reports and no incorrect reports, without human review.

**Phase 1.** **Class F, and underneath it Class A.** The requirement is definitionally unachievable unless the two classes are perfectly separable by the available features — which is an empirical property of the data, and here it is false: identical feature vectors appear in both classes *(measured on 18 months of history)*. Given overlapping distributions, no classifier of any kind achieves both zero false positives and zero false negatives. This is not a limitation of the model; it is a property of the data.

**The honest answer**: *impossible as posed*, and no amount of modelling effort changes it. Reporting this early saves the entire program.

**The relocation.** The objective was never really "zero and zero" — it was "no regulatory finding, at acceptable cost." That reframes to a constrained optimization with an explicit, defensible operating point:

> Minimize human review volume subject to false-negative rate below the threshold the regulator will accept, with a documented, auditable basis for the threshold.

Which is achievable, measurable, and — critically — *negotiable with the regulator*, moving the binding constraint from Class A to Class E where it actually lives.

**Phase 3 on the reframed objective.** Floor = the irreducible human reviews implied by the genuinely ambiguous region of the feature space: ≈ 2% of volume *(estimated from the overlap region)*. Current: 100% of flagged volume, ≈ 31%. **Gap ratio ≈ 15×**, which is an ordinary and very fundable engineering problem.

**Lesson**: "impossible as posed" is a finding, not a failure — and it is usually accompanied by a nearby objective with a large gap ratio. Deliver both together. The team asked for the impossible thing because nobody had written down the achievable one.
