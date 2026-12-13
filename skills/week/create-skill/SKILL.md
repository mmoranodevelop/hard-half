---
name: create-skill
description: >-
  Build a new agent skill, or repair one that isn't working. Walks the whole
  construction path: decide whether the thing deserves to be a skill at all, find
  its leading word, write the description as a routing rule with explicit
  anti-triggers, place each piece on the information hierarchy so the body stays
  legible, prune the no-ops, then verify it fires on the requests it should and
  stays silent on the three nearest requests it shouldn't. Use whenever the user
  wants to write, scaffold, review, shorten, split, or debug a SKILL.md or agent
  skill; reports that a skill never triggers, triggers on the wrong things, or has
  grown too long; wants to turn a repeated prompt, checklist, or CLAUDE.md section
  into something reusable; or asks how to structure skill folders, frontmatter,
  progressive disclosure, or bundled references. NOT for invoking an existing
  skill to do its job — this builds skills, it does not run them. NOT for general
  prompt engineering, and NOT for authoring CLAUDE.md or AGENTS.md, which load
  unconditionally and are governed by different rules.
license: MIT
---

# Create Skill

## The root virtue

A skill exists to wrangle determinism out of a stochastic system. What you are buying is **predictability** — the agent taking the same *process* every run. Not the same output: the same path to it.

Every technique below serves that one goal. When two techniques conflict, the one that makes the run more repeatable wins.

The corollary is the discipline: **a line that does not change what the agent does is not free.** It costs tokens on every invocation and dilutes the lines that do work. Most weak skills are not wrong; they are padded.

## Does this deserve to be a skill?

Answer before writing anything. Most candidates should not be skills, and building one anyway spends context forever to say nothing.

| Situation | Where it belongs |
|---|---|
| You keep pasting the same multi-step procedure | **A skill** |
| A section of `CLAUDE.md` has grown from a fact into a process | **A skill** — move it |
| The discipline is reusable across projects | **A skill** |
| A fact about *this* repo ("we use pnpm", "the API lives at…") | `CLAUDE.md` — it's context, not procedure |
| A one-off task, however elaborate | Just ask for it |
| Behaviour the model already does by default | **Nothing.** Writing it down is a no-op |

That last row is the one people get wrong. Before committing, run the **no-op test** on the whole idea: *would the agent behave differently without this?* If you cannot name the difference, you are about to pay context load for a placebo.

## The construction path

Eight steps. Each ends on a **completion criterion** — a condition you can actually check, because a step whose end is vague invites the agent to declare victory early.

### 1. Name the job, and hunt for the leading word

State in one sentence what process this makes repeatable. Not what it's "about" — what it *does*, in order.

Then look for the **leading word**: a compact concept already living in the model's pretraining that the agent can think *with* while running the skill — *tight*, *red*, *fog of war*, *tracer bullet*, *floor*, *ledger*. It recruits priors the model already holds, so it anchors a whole region of behaviour in one token.

A leading word pays twice: in the body it anchors execution (the agent reaches for the same behaviour every time the word appears), and in the description it anchors invocation (when the same word appears in the user's own prompts and docs, the skill fires more reliably).

Read the bundled reference in this skill when nothing obvious presents itself — the hunt has a method, and the payoff is disproportionate.

> **Done when:** you can state the job in one sentence, and you have either a leading word or a deliberate decision that this skill does not need one.

### 2. Choose the invocation mode

Two modes, spending two different budgets:

- **Model-invoked** — the agent can fire it autonomously, and other skills can reach it. Costs **context load**: the description sits in the window every turn, forever.
- **User-invoked** — only the human, typing its name. Costs **cognitive load**: *you* become the index that has to remember it exists. Zero context load. Set `disable-model-invocation: true`.

The test: *must the agent reach this on its own?* Reusable discipline that the user won't know to ask for → model-invoked. Something with side effects, or whose timing you must own → user-invoked.

Reuse is not the test. Reuse is why you extract a skill at all; it says nothing about who fires it.

When user-invoked skills outgrow what you can remember, the cure is a **router skill**: one user-invoked skill that names the others and when to reach for each.

> **Done when:** the mode is chosen, and — if user-invoked — the frontmatter and any `agents/openai.yaml` both say so.

### 3. Write the description before the body

This inverts the instinct, and it is the highest-leverage step in the path. The description is not a title. **It is the routing rule**, and it decides whether anything you write below ever runs. Writing it first also forces the scope question early, while changing your mind is still cheap.

Three parts, in this order:

1. **What it does** — concrete, with the real symptoms named.
2. **When to use it** — explicit triggers, in the words the user would actually type.
3. **When NOT to use it** — the anti-triggers.

Part 3 is the one almost nobody writes, and it is what separates a skill people keep from one they uninstall. A skill that fires on the wrong task costs more trust than a skill that never fires: the first makes the whole set feel unreliable, the second is merely absent.

Keep one trigger per **branch**. Synonyms that rename a single branch are duplication — collapse them.

Mind the budget: `description` + `when_to_use` are **truncated at 1,536 characters combined**, silently, from the end. Since the tail is where the anti-triggers live, overflow deletes exactly the part that protects you.

Full craft, with before/after examples: the bundled reference in this skill.

> **Done when:** the description names concrete symptoms, lists distinct triggers in the user's vocabulary, states at least one anti-trigger, and fits the budget.

### 4. Map the content onto the ladder

A skill is built from **steps** (ordered actions) and **reference** (definitions, rules, facts), mixed freely. The **information hierarchy** ranks where each piece sits, by how immediately the agent needs it:

1. **In-skill step** — an ordered action in `SKILL.md`. The primary tier.
2. **In-skill reference** — a rule or definition in `SKILL.md`, consulted on demand. Often a legitimately flat peer-set; that is an arrangement, not a smell.
3. **External reference** — pushed into a sibling file, reached by a **context pointer**, loaded only when the pointer fires.

**Progressive disclosure** is the move down that ladder. The test that decides it is **branching**: inline what *every* run needs; push behind a pointer what only *some* runs reach.

Push too little down and the body bloats. Push too much and you hide material the agent actually needs. That tension is the entire decision — there is no rule that resolves it for you.

A **context pointer**'s *wording*, not its target, decides whether the agent actually goes there. "See X for details" is a suggestion; "Read X now if the problem cites a theorem" is an instruction with a trigger.

Depth, plus when to split one skill into two: the bundled reference in this skill.

> **Done when:** every planned piece has a tier, and each disclosed file has a pointer whose wording says *when* to open it.

### 5. Write the body

Steps in order, reference co-located. **Co-location** means a concept's definition, rules, and caveats live under one heading rather than scattered, so reading one part brings its neighbours along.

Give every step a completion criterion that is *checkable* (can the agent tell done from not-done?) and, where it matters, *exhaustive* — "every modified model accounted for" binds; "produce a change list" does not.

Explain **why**, not just what. Instructions carrying their reasoning survive situations the author never imagined; bare commands do not. If you find yourself writing ALWAYS or NEVER in capitals, that is a signal the reasoning is missing — supply it instead.

Prompt the **positive**. Steering by prohibition backfires: *don't think of an elephant* names the elephant and makes it more available. State the target behaviour so the banned one is never spoken. Keep a prohibition only as a hard guardrail you cannot phrase positively — and even then, pair it with what to do instead.

> **Done when:** every step has a checkable completion criterion, and no instruction is a bare command whose reason a reader would have to guess.

### 6. Prune, aggressively

Skills accumulate **sediment** — stale layers that settle because adding feels safe and removing feels risky. Pruning is the only defence, and it has to be deliberate.

Three passes:

- **Single source of truth.** Each meaning lives in exactly one authoritative place, so changing the behaviour is a one-place edit. Duplication also inflates a meaning's apparent rank on the ladder past its real one.
- **Relevance.** Does this line still bear on what the skill does?
- **No-ops, sentence by sentence.** Test each sentence in isolation: *does it change behaviour versus the default?* When one fails, delete the whole sentence rather than trimming words from it. Be aggressive — most prose that fails should go, not be rewritten.

Then hunt for **collapse**: a triad spelled out at three sites, or a sentence gesturing at one idea, is a passage begging to become a single leading word. Assume every draft is carrying restatements that a leading word retires.

> **Done when:** you have deleted something. A pruning pass that removes nothing did not happen.

### 7. Test the routing

Untested skills are recognisable on sight. This is the step that separates useful from plausible, and it is the one that gets skipped.

- **It fires when it should** — on a request phrased the way a *stranger* would phrase it, not the way you would.
- **It stays silent when it shouldn't fire** — try the **three nearest** requests, the ones a keyword match would catch. Near-misses are the only informative negatives; an obviously unrelated prompt tests nothing.
- **The body produces the work, not a description of the work.** If the output explains how one *would* do the thing, the body is under-specified.
- **It works in a repo that isn't yours.**

Protocol, and how to iterate on what fails: the bundled reference in this skill.

> **Done when:** one stranger-phrased trigger fires it, three near-misses do not, and it has done real work somewhere other than where it was written.

### 8. Iterate on the failure you observed

Match the fix to the symptom rather than rewriting at random — the bundled reference in this skill maps each observable symptom to its cause and its cheapest defence.

The trap to avoid: strengthening positive triggers is the most common way to silently destroy the anti-triggers. After any description change, **re-run the negatives from step 7.**

> **Done when:** the observed failure is gone and the negatives still pass.

## Mechanics

The contract that decides whether a skill loads at all — required frontmatter, the optional fields worth knowing, directory layout, name/directory agreement, bundled resources, and cross-harness metadata — is in the bundled reference in this skill.

Read it before shipping. Everything above is craft; that file is the part where getting it wrong means nothing runs, usually with no error message.

Starting skeleton: the bundled template skill-template.md in this skill.

## Failure modes, in one place

Recognise these by their symptom; each has a defence in the bundled reference in this skill.

- **Premature completion** — a step ends before it's genuinely done, attention slipping to *being done*.
- **Duplication** — the same meaning in more than one place.
- **Sediment** — stale layers nobody dared remove.
- **Sprawl** — simply too long, even when every line is live.
- **No-op** — a line the model already obeys by default.
- **Negation** — steering by prohibition, which makes the banned thing more available.
- **Silent non-loading** — the skill is perfectly written and never runs, because of a mechanics error.

## Bundled references

Load on demand; each reads on its own.

| File | Read it when |
|---|---|
| the bundled reference in this skill | Step 3 — the routing rule, anti-triggers, the character budget |
| the bundled reference in this skill | Step 4 — the ladder, disclosure, co-location, when to split |
| the bundled reference in this skill | Step 1 or 6 — finding a leading word, and collapsing prose into one |
| the bundled reference in this skill | Step 8, or whenever a skill misbehaves — symptom to cause to defence |
| the bundled reference in this skill | Step 7 — trigger evals, near-miss design, the iteration loop |
| the bundled reference in this skill | Before shipping — frontmatter, layout, budgets, cross-harness |
| the bundled template skill-template.md in this skill | Step 5 — the skeleton to fill in |

---

*The conceptual vocabulary here — leading words, the information hierarchy, the no-op test, sediment, sprawl, and prompting the positive — is adapted from [`writing-great-skills`](https://github.com/mattpocock/skills) by Matt Pocock (MIT). The construction path, the description craft, the mechanics, and the testing protocol are additions.*

## Bundled templates

These templates ship in this skill. The directory package does not keep them as separate files.

### skill-template.md

---
name: your-skill-name
description: >-
  [WHAT IT DOES — concrete, with the real symptoms named. Not the category:
  the words a user in that situation would actually say.]
  Use when [EXPLICIT TRIGGERS in the user's vocabulary, one per branch — no
  synonym pairs]. NOT for [THE NEAREST NEIGHBOUR this should stay out of, and
  why]. NOT for [a second collision, if there is one].
---

<!--
  BUDGET: description + when_to_use are truncated at 1,536 characters combined,
  silently, from the end — which is where the "NOT for" clauses live.
  Target 1,000–1,400. Key use case first.

  USER-INVOKED? Add `disable-model-invocation: true` above, strip the trigger
  lists from the description (nothing routes on them), and add
  `policy.allow_implicit_invocation: false` to agents/openai.yaml.
-->

# [Skill Name]

## [What this is for]

[One or two paragraphs. Lead with the job the skill does. Then state the
defining constraint — the single fact that makes this behave differently from
the obvious default. That line is the most valuable on the page.]

[If the skill has a leading word, introduce it once here, in context, so the
association anchors. Then just use it — re-explaining is duplication.]

## [When to stop / when this is the wrong tool]

[Every skill should be able to conclude it does not apply. State the cases
plainly, so the agent stops instead of forcing the procedure onto a task that
does not fit. Cheap to write, and it prevents the expensive failure.]

## [The procedure]

[Ordered steps, if the skill has them. Delete this section if the skill is all
reference — that is a legitimate shape.]

### 1. [Imperative verb + object]

[What the agent does. Explain why it matters — instructions carrying their
reasoning survive situations you did not imagine.]

[Prompt the positive: state the target behaviour rather than banning its
opposite.]

> **Done when:** [a checkable condition. Can the agent tell done from not-done?
> Where it matters, make it exhaustive — "every X accounted for", not
> "produce a list of X".]

### 2. [...]

> **Done when:** [...]

## [Reference material]

[Flat rules, definitions, and facts consulted on demand. A flat peer-set is
fine — not every skill is a sequence.]

[Co-locate: keep a concept's definition, rules, and caveats under one heading,
so reading one part brings its neighbours along.]

## [Anti-patterns]

[The failure modes specific to *this* skill's domain — what going wrong looks
like here. Delete if the skill has none worth naming; do not pad.]

## Bundled references

[Delete if the skill has no bundled files.]

[Pointer wording decides whether the agent goes. Include an imperative, a
trigger condition, and a payoff — "Read X now if Y, it holds Z" — not
"see X for details".]

| File | Read it when |
|---|---|
| `references/[name].md` | [the condition that should send the agent there] |
| `assets/[name].md` | [when it is used in the output] |

<!--
  BEFORE SHIPPING
  - name equals the directory name, lowercase kebab-case
  - description has all three parts and fits the budget
  - every referenced path exists
  - agents/openai.yaml has display_name and short_description
  - if nested under a category folder, the full path is declared in plugin.json
  - one stranger-phrased trigger fires it; three near-misses do not
  - it has done real work in a repo that is not this one
-->

## Bundled references

These notes ship in this skill so the directory package stays within its file cap.

### description-craft.md

# Description craft

Step 3. The `description` is not a title — it is the **routing rule**. Most systems decide whether to activate a skill primarily from it, so it does the majority of the technical work in a skill and deserves more time than the body.

A perfect body behind a bad description never runs.

---

## The three parts

Write them in this order. The order matters because truncation cuts from the end, and because the agent reads for relevance before it reads for exclusions.

### 1. What it does — concretely

Name the real symptoms, not the category.

```yaml
# Weak — will never fire
description: Helps debug API integrations
```

```yaml
# Strong — the symptoms are the hooks
description: >-
  Diagnose a failing third-party API integration — 401/403 auth failures, 404 on
  documented endpoints, silent payload rejections, webhook retry storms,
  sandbox-versus-production drift.
```

The second version fires because a user in trouble types *those words*. "Helps debug API integrations" matches nothing anyone actually says while their integration is down.

### 2. When to use it — in the user's vocabulary

Explicit triggers, phrased the way a stranger would phrase them. You are not writing a summary for a colleague who already knows what the skill is; you are writing the words a stressed person types at 19:00 on a Friday.

Two disciplines:

- **One trigger per branch.** Synonyms that rename a single branch are duplication. "build features using TDD" and "asks for test-first development" are one branch written twice — collapse them and spend the tokens on a branch you haven't covered.
- **Be slightly pushy.** Skills under-trigger far more often than they over-trigger, because the agent only consults a skill for tasks it cannot already handle. "Use whenever the user mentions…" beats "Can be used for…". But never buy pushiness by cutting part 3.

### 3. When NOT to use it — the anti-triggers

The part almost nobody writes.

A skill that fires on the wrong task costs more trust than one that never fires. The first makes the entire set feel unreliable and gets everything uninstalled; the second is merely absent. Anti-triggers are cheap insurance against the expensive failure.

Write them against the **nearest neighbours**, not against obviously unrelated work:

```yaml
# Useless — nobody was going to confuse these
NOT for writing poetry or booking flights.

# Useful — these are the actual collisions
NOT for debugging your own internal services, where you control both sides and
can read the logs. NOT for first-time integration setup, which is a
configuration task rather than a diagnosis.
```

The test: *what is the closest task this should stay out of?* That is your anti-trigger. If you cannot name one, the skill is not scoped yet — go back to step 1.

---

## The character budget

`description` and `when_to_use` are **truncated at 1,536 characters combined** in the skill listing.

Three consequences:

1. **Truncation is silent.** No error, no warning at runtime. You find out because the skill misbehaves.
2. **It cuts from the end** — where the anti-triggers live. Overflow deletes exactly the part protecting you from spurious activation.
3. **Put the key use case first.** If anything must survive a cut, it is what the skill does.

Target 1,000–1,400 characters. Below ~120 you cannot fit three parts at all. Above 1,400 you have no room to add `when_to_use` later.

---

## Model-facing vs human-facing

The mode chosen in step 2 changes what the description is *for*.

**Model-invoked** → the description is **model-facing**. It is routing input. Keep the rich trigger phrasing; it is doing work every turn.

**User-invoked** → the description is **human-facing**. Nothing routes on it — the agent cannot fire the skill at all. It is a one-line summary read by a person scrolling a slash-command menu. **Strip the trigger lists.** They are pure context load with no reader.

```yaml
# User-invoked: one line, for a human
description: Reference for writing and editing skills — the vocabulary and
  principles that make a skill predictable.
```

Leaving model-facing trigger prose on a user-invoked skill is one of the most common wasted-token mistakes.

---

## Worked revision

**Before** — a real shape of first draft:

```yaml
description: A skill for doing code reviews. It helps you review code carefully
  and thoroughly, looking at many aspects of the code to find issues.
```

Everything wrong at once: no symptoms, no trigger vocabulary, no anti-triggers, and "carefully and thoroughly" is a **no-op** — the agent is already trying to be careful.

**After:**

```yaml
description: >-
  Review a diff for defects that tests would not catch — race conditions,
  N+1 queries, unhandled error paths, missing authorization checks, migrations
  that lock a hot table. Use when the user asks for a review of a branch, pull
  request, or staged changes, says "does this look right", or wants a second
  pair of eyes before merging. NOT for style or formatting, which the linter
  owns. NOT for reviewing a design or plan that has no code yet — that is a
  design discussion, and reviewing prose as if it were a diff produces noise.
```

What changed: the symptoms became the hooks; the triggers use words people actually type ("does this look right"); the two nearest collisions are excluded by name; and "carefully and thoroughly" is gone, because it was never changing behaviour.

---

## Checklist

- [ ] Names concrete symptoms, not a category
- [ ] Triggers are phrased in the user's vocabulary, not yours
- [ ] One trigger per branch — no synonym pairs
- [ ] At least one anti-trigger, aimed at the **nearest** neighbour
- [ ] Under 1,536 characters including `when_to_use`; ideally under 1,400
- [ ] Key use case is first, so truncation would cost the least
- [ ] Human-facing and stripped of triggers, if the skill is user-invoked
- [ ] No line that fails the no-op test ("carefully", "thoroughly", "as needed")

### failure-modes.md

# Failure modes

Diagnostic. Find the symptom, get the cause and the cheapest defence.

Reach for this when a skill is misbehaving in use — not while drafting, where it becomes a checklist that slows you down for no return.

---

## Quick index

| Symptom you observe | Failure mode |
|---|---|
| Steps end half-done; output is thinner than the instruction asked for | [Premature completion](#premature-completion) |
| Editing behaviour requires changing two places | [Duplication](#duplication) |
| The skill has grown and nobody knows which lines still matter | [Sediment](#sediment) |
| Long, every line defensible, still unwieldy | [Sprawl](#sprawl) |
| The skill seems to change nothing | [No-op](#no-op) |
| The agent does the exact thing you told it not to | [Negation](#negation) |
| Perfectly written, never runs | [Silent non-loading](#silent-non-loading) |
| Fires on the wrong tasks | [Over-triggering](#over-triggering) |
| Never fires unless typed by name | [Under-triggering](#under-triggering) |

---

## Premature completion

**What it is.** A step ends before it is genuinely done, the agent's attention slipping from *doing* to *being done*.

**Defence, in order:**

1. **Sharpen the completion criterion.** Cheap and local, and it fixes most cases. Make it checkable and, where it matters, exhaustive — "every modified model accounted for", not "produce a change list".
2. **Only if the criterion is irreducibly fuzzy *and* you have observed the rush**, split by sequence so the later steps are out of view. Steps still ahead exert a pull toward finishing; hiding them removes it.

Do not reach for the split first. It costs a permanent load and usually was not the problem.

---

## Duplication

**What it is.** The same meaning in more than one place.

**Why it costs more than tokens.** Maintenance becomes a two-place edit, and it will eventually be a one-place edit that misses. Duplication also inflates a meaning's apparent rank on the ladder past its real one — say it three times and it reads as three times as important.

**Defence.** One **single source of truth** per meaning. When the same idea appears in the description *and* the body, the body usually loses: the description is doing routing work the body is not.

---

## Sediment

**What it is.** Stale layers that settle because adding feels safe and removing feels risky.

**Why it is the default.** Every edit is additive under uncertainty. Nobody is ever punished for a line that turned out to be unnecessary; everybody remembers the deletion that broke something.

**Defence.** A deliberate pruning pass, not vigilance during editing. **A pruning pass that removes nothing did not happen** — treat that as the signal it is, and look harder.

---

## Sprawl

**What it is.** Simply too long, even when every line is live and unique. Hurts readability and maintainability, wastes tokens on every invocation.

**Defence, in order:**

1. **Disclose reference** behind context pointers — depth becomes nearly free.
2. **Split by branch** so each path carries only what it needs.
3. **Prune** what neither of the above justified keeping.

Note the trap: disclosure moves the cost, pruning removes it. A skill whose every branch needs all thousand lines does not have a disclosure problem.

---

## No-op

**What it is.** A line the model already obeys by default, so you pay load to say nothing.

**The test.** Does it change behaviour versus the default? Run it on each sentence *in isolation*. When one fails, delete the whole sentence — trimming words from a no-op produces a shorter no-op.

**Common offenders:** "be thorough", "think carefully", "consider all options", "use best practices", "be mindful of edge cases". Each feels like instruction and is scenery.

**The fix for a weak leading word is a stronger word, not a different technique.** *Be thorough* fails because the agent is already thorough-ish; *relentless* or *every single one* changes behaviour.

---

## Negation

**What it is.** Steering by prohibition, which backfires: *don't think of an elephant* names the elephant and makes it more available, not less.

**Defence.** Prompt the **positive** — state the target behaviour so the banned one is never spoken.

| Instead of | Write |
|---|---|
| "Don't write vague acceptance criteria" | "Write acceptance criteria a tester could execute without asking a question" |
| "Never skip the schema check" | "Begin by reading the schema; every later step depends on it" |
| "Avoid long functions" | "Each function does one thing its name states" |

Keep a prohibition only as a hard guardrail you cannot phrase positively — and even then, pair it with what to do instead. `NOT for…` in a description is the legitimate case: it is an exclusion boundary, not a behavioural instruction.

---

## Silent non-loading

**What it is.** The skill is well written and never runs, because of a mechanics error rather than a craft one.

**Defence.** the bundled reference in this skill has the full catalogue. The usual causes: missing `name` or `description`, `name` disagreeing with the directory, or a nested skill never declared in `plugin.json`.

**Diagnostic first move:** confirm the skill is *loaded* before diagnosing why it does not *fire*. Check the `/` menu or the installed skill list. Hours get spent tuning descriptions for skills that were never present.

---

## Over-triggering

**What it is.** The skill fires on tasks it should stay out of.

**Why it is the expensive failure.** It costs more trust than never firing. A skill that fires wrongly makes the entire set feel unreliable and gets everything uninstalled; a skill that never fires is merely absent.

**Defence:**

1. **Add anti-triggers** aimed at the nearest neighbours by name.
2. **Narrow the symptoms** — a description written in categories ("helps with performance") catches everything adjacent; one written in symptoms ("N+1 queries, lock contention on a hot table") catches its own cases.
3. **Consider user-invocation.** If it should only ever run when asked, `disable-model-invocation: true` ends the problem permanently.

---

## Under-triggering

**What it is.** It never fires unless typed by name.

**Diagnose in this order** — the causes are ranked by how often they are the real one:

1. **Is it loaded at all?** See silent non-loading.
2. **Is it user-invoked?** Then it *cannot* fire automatically. Working as configured.
3. **Is the description truncated?** Over 1,536 characters and the tail is gone.
4. **Are the triggers in your vocabulary rather than the user's?** The most common real cause. Rewrite them as the words a stranger would type.
5. **Is the task one the agent handles without help?** Skills are consulted for work the model cannot already do easily. A simple one-step task will not pull one in regardless of the description.

**The trap:** strengthening positive triggers is the most common way to silently destroy the anti-triggers. After any description change, re-run the negatives.

### information-architecture.md

# Information architecture

Step 4. Where each piece of a skill sits, and when one skill should become two.

---

## The two content types

A skill is built from **steps** and **reference**, mixed freely. A skill can be all steps, all reference, or both — and "all reference" is a legitimate shape, not a degenerate one.

**Steps** — ordered actions. What the agent does, in sequence.

**Reference** — definitions, rules, facts. Consulted on demand rather than executed in order. Often a genuinely flat peer-set: every rule of a review sitting on one rung. Flatness there is an arrangement, not a smell.

---

## The ladder

The **information hierarchy** ranks material by how immediately the agent needs it.

| Tier | What it is | Cost |
|---|---|---|
| **1. In-skill step** | An ordered action in `SKILL.md` | Loaded on every invocation |
| **2. In-skill reference** | A rule or definition in `SKILL.md`, consulted as needed | Loaded on every invocation |
| **3. External reference** | A sibling file reached by a **context pointer** | Loaded only when the pointer fires |

Tier 3 is where depth becomes cheap. A skill can carry a thousand lines of reference and cost almost nothing per invocation, provided the body only points at it.

**The tension is the whole decision.** Push too little down and the body bloats — every invocation pays for material most runs never touch. Push too much down and you hide material the agent actually needs, and it proceeds without it. No rule resolves this; judgement does.

---

## Branching decides disclosure

The cleanest test.

A **branch** is a distinct way the skill gets used — different runs taking different paths through it.

> **Inline what every branch needs. Push behind a pointer what only some branches reach.**

A debugging skill used on both database and network problems has two branches. The diagnostic loop is shared → inline. The Postgres lock-mode table is one branch only → disclose.

If a skill has exactly one branch and still feels too long, that is **sprawl**, and the cure is pruning rather than disclosure.

---

## Context pointers

A **context pointer** is the line that sends the agent to a disclosed file. **Its wording, not its target, decides whether the agent goes.**

| Pointer | Result |
|---|---|
| "See the bundled reference in this skill for more details." | Often ignored — reads as optional colour |
| "More information is available in the bundled reference in this skill." | Same problem: no trigger, no imperative |
| "**Read the bundled reference in this skill now if the problem cites a theorem or a physical law** — it holds the premise-attack table." | Fires reliably |

Three ingredients in the good version: an **imperative** (read), a **trigger condition** (if the problem cites…), and a **payoff** (it holds…). The trigger is what turns a suggestion into routing.

A table of pointers at the end of a body works well — one row per file, with the *when* in its own column, so the condition is impossible to skim past.

---

## Completion criteria

Every step ends on a **completion criterion**: the condition that tells the agent the work is done.

Two properties:

- **Checkable** — can the agent tell done from not-done? "Analyse the schema" cannot be checked. "Every table with a foreign key accounted for" can.
- **Exhaustive, where it matters** — "every modified model accounted for" binds; "produce a change list" invites stopping at three.

A vague criterion invites **premature completion**: the agent's attention slips to *being done* rather than *doing*. A demanding criterion drives thorough **legwork** — the digging the agent does inside the work — and it binds flat reference just as well as sequences, because "every rule applied" is the same kind of gate as "every step done".

---

## Co-location

Where the ladder decides *how far down* a piece sits, **co-location** decides *what sits beside it* once it's there.

Keep a concept's definition, rules, and caveats under one heading rather than scattered across the file. Reading one part should bring its neighbours with it.

The failure this prevents is the agent applying a rule while its caveat sits four hundred lines away, unread.

---

## When to split a skill

**Granularity** is how finely you divide skills, and every cut spends one of the two loads. Split only when the cut earns it.

### Cut by invocation

Split off a **model-invoked** skill when there is a distinct leading word that should trigger it on its own, or when another skill must be able to reach it.

You pay **context load** for the new always-loaded description, permanently. That independent reach has to be worth a permanent tax.

### Cut by sequence

Split a run of steps when the steps still ahead tempt the agent to rush the one in front of it. Keeping the later steps out of view removes the pull toward being finished, and the agent does more legwork on the current task.

This cut is a **defence against premature completion, and it is the second line of defence.** Try sharpening the completion criterion first — that is cheap and local. Split only when the criterion is irreducibly fuzzy *and* you have actually observed the rush.

### When not to split

- Because the file "feels long" — measure the branches first; sprawl is cured by pruning.
- Because the pieces are conceptually distinct — conceptual tidiness is not worth a permanent context tax.
- Into a skill nothing will ever invoke independently — that is a disclosed reference file wearing a costume.

---

## Deciding, in practice

1. List every piece of material the skill needs.
2. Mark each with the branches that need it.
3. Everything marked *all branches* → inline.
4. Everything marked *some branches* → disclose, with a triggered pointer.
5. If the inlined set is still too long, prune it; do not disclose your way out of sprawl.
6. If two groups share nothing and one has its own leading word, consider the invocation cut.

### leading-words.md

# Leading words

A **leading word** is a compact concept already living in the model's pretraining that the agent thinks *with* while running the skill — *tight*, *red*, *fog of war*, *tracer bullet*, *floor*, *ledger*, *seam*.

It works by recruiting priors the model already holds. Instead of spending forty tokens describing a quality, you spend one that already carries it, and the model arrives with the whole associated region of behaviour attached.

---

## Why it pays twice

**In the body, it anchors execution.** The agent reaches for the same behaviour every time the word appears. Repetition accumulates a distributed definition — though a genuinely strong word may only need to appear once.

**In the description, it anchors invocation.** When the same word lives in the user's prompts, docs, and code, the agent links that shared language to the skill and fires it more reliably. This is why a leading word chosen from the *user's* vocabulary beats a cleverer one from yours.

---

## Finding one

Three routes, in order of yield.

### 1. Look for a restatement begging to collapse

The strongest signal is prose that says one thing three ways.

| Restatement | Collapses to | Why it works |
|---|---|---|
| "fast, deterministic, low-overhead" | a **tight** loop | One pretrained word carrying all three qualities |
| "a loop you believe in" | the loop goes **red** | Converts a fuzzy gate into a binary observable state |
| "the parts of the system you can't see yet" | **fog of war** | Recruits a whole spatial metaphor, including how to dispel it |
| "a thin end-to-end slice that proves the path" | a **tracer bullet** | Carries the purpose *and* the disposability |
| "the theoretical minimum this could cost" | the **floor** | Makes it a number you compute, not an adjective |

Assume every draft is carrying restatements a leading word retires. Go find them — this is the highest-yield pruning move available.

### 2. Steal the domain's own word

If practitioners already say *seam*, *blast radius*, *hot path*, *cutover*, use it. You get the pretrained associations **and** the invocation hook, because the user types it too.

### 3. Invert a fuzzy quality into an observable state

*Be careful about the loop* is unmeasurable. *The loop goes red* is a state the agent can check. Words that name a **state** outperform words that name a **virtue**, because a state has a test and a virtue only has a vibe.

---

## Judging a candidate

Run the **no-op test** on it: does this word change behaviour versus the default?

*Be thorough* fails — the agent is already thorough-ish, so you paid tokens for nothing. The fix is a **stronger word** (*relentless*, *exhaustive*, *every single*), not a different technique. Weak leading words are the most common no-op in skill writing precisely because they feel like they are doing something.

Three more tests:

- **Is it pretrained?** An invented term carries no priors; you must then define it, which costs the tokens the technique was meant to save. Invent only when nothing existing fits, and expect to pay for it.
- **Is it unambiguous here?** A word with a competing meaning in the domain will recruit the wrong region. *Red* in a testing skill is excellent; *red* in a design skill fights the colour.
- **Does it survive repetition?** You will use it a dozen times. A word that grates on the third reading is the wrong word.

---

## Using one well

- **Introduce it once, in context**, so the association is anchored: "the loop goes **red** on the bug — that is the gate."
- **Then just use it.** Re-explaining is duplication, and it signals to the agent that the word cannot be trusted to carry meaning on its own.
- **Put it in the description too**, front-loaded, so it does its invocation work.
- **One leading word per region of behaviour.** Two competing metaphors for the same idea is worse than none — the agent has to reconcile them, and reconciliation is exactly the variance you were trying to remove.

---

## When a skill needs none

Plenty of good skills have no leading word. A skill that is a flat checklist of unrelated rules has nothing to anchor; forcing a metaphor onto it adds a concept the reader must learn for no return.

The decision is legitimate either way — make it deliberately rather than by omission.

### mechanics.md

# Mechanics

The contract that decides whether a skill loads **at all**. Everything else in this skill is craft; this is the part where a mistake means nothing runs, usually with no error message anywhere.

Read before shipping.

**Contents**
- [Frontmatter](#frontmatter)
- [Directory layout](#directory-layout)
- [Bundled resources](#bundled-resources)
- [Plugin distribution](#plugin-distribution)
- [Cross-harness metadata](#cross-harness-metadata)
- [Names are permanent](#names-are-permanent)
- [Silent failure catalogue](#silent-failure-catalogue)

---

## Frontmatter

YAML between `---` markers, at the very top of `SKILL.md`.

```yaml
---
name: skill-name
description: >-
  What it does, when to use it, and when NOT to use it.
---
```

**`name`** — lowercase kebab-case. Make it equal the directory name. Tooling that reads the directory and tooling that reads the field will otherwise resolve the same skill under two identifiers.

**`description`** — the routing rule. See `description-craft.md`.

Under the [Agent Skills](https://agentskills.io) standard these two are what make a skill discoverable. Some installers require both and **skip a skill that lacks them without reporting anything**.

### Optional fields worth knowing

| Field | What it does |
|---|---|
| `disable-model-invocation: true` | Only the human can invoke it. For side effects, or timing you must own. |
| `user-invocable: false` | The inverse: only the agent. For background knowledge that is not a meaningful user action. |
| `when_to_use` | Extra trigger context. **Shares the 1,536-character budget with `description`.** |
| `allowed-tools` | Tools pre-approved for the turn that invokes the skill. |
| `disallowed-tools` | Tools removed from the pool while the skill is active. |
| `argument-hint` | Autocomplete hint, e.g. `[issue-number]`. |
| `model` / `effort` | Override model or effort level while the skill is active. |
| `context: fork` | Run the skill in a forked subagent — worth considering for long protocols whose intermediate reasoning need not land in the main transcript. |

Boolean fields accept `true`/`false`, and also `yes`, `no`, `on`, `off`, `1`, `0` in any case.

---

## Directory layout

```
skill-name/
├── SKILL.md          # required
├── references/       # loaded on demand via context pointers
├── assets/           # templates and files used in the output
├── scripts/          # executed without being read into context
└── agents/
    └── openai.yaml   # cross-harness display metadata
```

`scripts/` is the underrated one. A script **executes without its source entering the context window**, so deterministic and repetitive work belongs there rather than in prose the agent must read and then imitate. If three runs of a skill all end with the agent writing the same helper, that helper should have shipped with the skill.

---

## Bundled resources

**`references/`** — reference material reached by a **context pointer**. The pointer's wording decides whether the agent goes: "See X" is a suggestion, "Read X now if the problem cites a theorem" is an instruction with a trigger.

Every referenced path must exist. A dangling pointer sends the agent nowhere and produces no error — it simply proceeds without the material it was told to load.

Give a reference file over ~300 lines a table of contents.

**`assets/`** — templates, skeletons, and files that end up in the output rather than in the reasoning.

**`scripts/`** — executables. Ship the helper instead of describing it.

---

## Plugin distribution

If the skill ships inside a Claude Code plugin, two things bite:

**Skills at `skills/<name>/SKILL.md`** are found by the plugin's default scan. Skills nested deeper — under a category folder, say `skills/<category>/<name>/` — **are not**. The default scan looks one level down, finds the category folder, and stops.

Nested skills load only when declared explicitly:

```json
"skills": ["./skills/week/create-skill"]
```

Each skill needs its own full path. No globs, no category-level includes, no recursion.

**List the slug in `skills.sh.json`** at the repo root, in the matching group. That file only changes how the catalog appears on skills.sh — not how the CLI installs. An unlisted skill still ships; it just lands in "Other skills".

**Declare components in one place.** With `strict: true` (the default), a component declared in both `plugin.json` and the marketplace entry is a conflict and the plugin refuses to load.

**A `CLAUDE.md` inside a plugin is ignored.** It is not a recognised component. Instructions ship as skills.

**Version pins updates.** Users receive a change only when `plugin.json`'s `version` string moves. Ship without bumping it and every existing install silently keeps the old copy.

---

## Cross-harness metadata

`agents/openai.yaml`, beside the `SKILL.md`:

```yaml
interface:
  display_name: "Create Skill"
  short_description: "Build a skill that actually fires, and prove it"
```

Codex and other Agent-Skills harnesses read this for the skill picker. Without it the skill appears there as a bare slug with no description.

For a user-invoked skill, add the Codex half of the restriction:

```yaml
policy:
  allow_implicit_invocation: false
```

**Both harnesses, or neither.** A skill restricted in one and open in the other behaves differently depending on where it was installed, and nothing surfaces the discrepancy at runtime.

---

## Names are permanent

Once published, these are immutable:

- **The skill's `name`** — it is the invocation path. Renaming breaks every reference and every user's muscle memory.
- **The plugin slug** — users installed with it; renaming breaks their installation with *plugin-not-found*.
- **The marketplace name** — same reasoning.

To change a display label, use `displayName`. Choose the real names as if you cannot change them, because you cannot.

---

## Silent failure catalogue

Every one of these produces a skill that looks fine and does nothing. None of them reports an error.

| Cause | Symptom |
|---|---|
| Missing `name` or `description` | Installer skips the skill entirely |
| `name` ≠ directory name | Resolves under two different identifiers |
| Nested under a category, not declared in `plugin.json` | Valid, installs, invisible to every plugin user |
| Description over 1,536 characters | Tail truncated — the anti-triggers are what's lost |
| Dangling `references/…` path | Agent proceeds without the material |
| `version` not bumped | Existing installs keep the old copy forever |
| Trigger prose left on a user-invoked skill | Context paid every turn, read by nobody |

The common thread: **the skill system fails quietly.** Build the checks into CI, because review does not reliably catch an absence.

### testing-and-iteration.md

# Testing and iteration

Step 7 and 8. Untested skills are recognisable on sight — generic, unconstrained, missing the exceptions only someone who has been burned would know. This is the step that gets skipped, and skipping it is why most published skills do not work.

---

## The four tests

### 1. It fires when it should

Write the trigger prompt **as a stranger would phrase it**, not as you would. You know the skill exists and will unconsciously use its vocabulary; a real user will not.

Concretely: do not name the skill, do not use its leading word, and describe the situation rather than the request. "The integration worked yesterday and now every call comes back 403" beats "help me debug an integration".

### 2. It stays silent when it should

**Three near-misses.** This is the test with the most information in it, and the design of the negatives is what makes it worth anything.

A useful negative is a request that **shares vocabulary or concepts** with the skill but needs something else. A useless negative is obviously unrelated — "write me a haiku" tests nothing about a code-review skill.

For a skill about diagnosing third-party API failures:

| Prompt | Should fire? | Why it is a good test |
|---|---|---|
| "Our partner's API started returning 403 this morning" | ✅ | The real case |
| "My own service returns 403 to the frontend" | ❌ | Same status code, wrong side of the boundary |
| "How do I set up OAuth with this vendor?" | ❌ | Same vendor, configuration not diagnosis |
| "The webhook handler throws on malformed JSON" | ❌ | Same integration, ordinary local bug |

Each negative isolates one dimension the description must discriminate on. That is what makes the failure informative: when one fires, you know *which* boundary is weak.

### 3. The body produces work, not a description of work

The failure looks like: *"To compute the floor, you would identify the irreducible inputs and price them at commodity rates."*

That is the skill explaining itself instead of running. It means the body reads as exposition rather than instruction. Fix by converting the explanatory sentence into an imperative with a completion criterion.

### 4. It works in a repo that isn't yours

Test from a different project. Inside the repo where the skill was written, its `SKILL.md` is just a file in context — you are testing your own reading, not the skill's activation.

This also surfaces hidden dependencies on your setup: a tool you have installed, a directory convention only your projects follow, a `CLAUDE.md` supplying context the skill assumed.

---

## Running it

The fast loop is a symlink from the local skill directory into your working copy, so an edit is live with no reinstall. Then, in a *different* project, run the trigger prompt and the three negatives in **fresh conversations** — a skill already loaded earlier in a conversation contaminates the test, because the model has seen it and will reach for it.

Record what happened, not what you concluded:

| Prompt | Expected | Actual | Notes |
|---|---|---|---|
| stranger-phrased trigger | fires | fires | reached for the bundled reference in this skill unprompted |
| near-miss 1 | silent | **fired** | "403" alone is pulling it in |

The "actual" column is the data. "It seemed fine" is not.

---

## Scaling up

When a skill matters enough to justify it, replace the four hand-run tests with a set of ~20 realistic queries — roughly half should-trigger, half should-not — and measure the trigger rate across several runs each, since activation is stochastic and a single run tells you little.

Two rules make such a set worth building:

- **The queries must be realistic.** Concrete, specific, with the detail real requests carry — file paths, column names, a bit of backstory, lowercase, abbreviations, the occasional typo. "Format this data" tests nothing.
- **Focus on edge cases.** Clear-cut examples pass regardless of description quality, so they discriminate nothing. The near-misses are where the signal is.

Split the set: tune on one half, measure on the other. Optimising a description against the same queries you measure with produces a description that fits those twenty queries and nothing else.

---

## The iteration loop

1. **Observe a specific failure.** Not "it's not great" — which prompt, what happened.
2. **Name the failure mode.** `failure-modes.md` maps symptom → cause → cheapest defence.
3. **Apply the cheapest defence first.** Sharpen a criterion before splitting a skill; add an anti-trigger before rewriting a description.
4. **Re-run the negatives.** Always.
5. **Stop when the failure is gone**, rather than continuing to polish.

### Generalise, don't overfit

You are iterating on three or four examples, but the skill will run on thousands. A fix that makes those examples pass by naming them is worse than no fix — it looks like progress and buys nothing.

The tell is specificity creeping into the skill: a rule that mentions the exact scenario from your test, an exception carved for one prompt. When a problem resists two attempts, try a different metaphor or a different leading word rather than piling on constraints. It is cheap to try and occasionally lands something much better.

### Keep it lean while iterating

Iteration is additive by default, so pair every fix with a pruning pass. If a run shows the agent doing unproductive work, look for the line that caused it and delete that line — do not add a line telling it to stop.

---

## When to stop

- The observed failures are gone and the negatives pass.
- You are making changes you cannot justify with an observation.
- The next improvement would require overfitting to your test cases.

Then use it on real work for a while. The failures that matter most show up in use, not in tests — and they are the ones worth the next iteration.
