---
name: cobra-equilibrium
description: >-
  Before a metric, incentive, SLA, policy, ranking, or agent reward ships,
  compute the cobra — how the measured system will adapt to eat the fix, the
  post-adaptation equilibrium after two or three cycles, and whether the
  original intent still holds once the number is gamed. Use when they are about
  to add a KPI, bonus, quota, leaderboard, auto-moderation rule, or "the agent
  will optimize for X", or they say people are gaming the number, Goodhart,
  cobra effect, perverse incentive. NOT a pre-mortem of how a plan fails. NOT
  kill-criteria for a funding tranche. NOT experiment-brief for one A/B. NOT
  red-queen (an opponent with its own payoff — this is the measured population
  adapting to the instrument). NOT value-problem-solver integrity as a side
  filter: this run is the exploitation path and the equilibrium, or a refuse
  to ship the instrument.
license: MIT
---

# Cobra Equilibrium

## The fix is food

The default agent ships the metric. The people (or the model) being measured then eat it. A **cobra** is the post-adaptation state: after two or three cycles of optimizing the instrument, the original intent is gone and the number looks healthy.

The name is the colonial bounty on cobras that produced cobra farms. The leading word is **cobra**. You write the exploitation path *before* the instrument ships — or, in autopsy, you write the path they already ran. A warning that "people might game this" is the default. The path, the equilibrium, and a survive-or-refuse are not.

This is not `red-queen`. There the other side has its own objective and updates when you move. Here the population's objective *becomes* the instrument you pointed at them. It is not `pre-mortem` (plan failure in past tense). It is not `kill-criteria` (dated tests for a bet). It is not the integrity filter inside `value-problem-solver` — that vetoes a product; this prosecutes one instrument.

## When to stop

- An opponent with their own payoff will change strategy when you ship → `red-queen`
- Imagined failure of a launch plan → `pre-mortem`
- Dated kill tests for the next cheque → `kill-criteria`
- One experiment: hypothesis, OEC, sample → `experiment-brief`
- Worth building, who pays → `value-problem-solver`
- The stated problem may not be the problem → `ghost-problem`
- They want a dashboard built, not an instrument judged → say so and stop
- Two load-bearing intake facts still blank after one ask → issues list, stop

## Mode

| Mode | When | Output |
|---|---|---|
| **Forecast** | Default. Instrument not yet live, or about to change | Exploitation path + equilibrium + survive-or-refuse + one ASK |
| **Autopsy** | The number already looks good and the intent is dead | The path they ran + what to retire or replace |
| **Refuse** | They want a single number that cannot survive being the objective | Why, and what would have to be true for any instrument to work |

Infer. Ask only when Forecast and Autopsy are equally live.

## Protocol

### 0. Intake — name the instrument or stop

Load-bearing (two missing after one round → refuse):

1. The instrument (exact metric, bonus formula, SLA, policy trigger, reward the agent maximizes)
2. The **intent** in one mechanism-free sentence (what should be true in the world if this works)

Also collect: who is measured; what they can change without changing the intent; review cadence; what happens to a person (or a model) who wins the number.

Restate intent without the instrument inside it. "Raise NPS" is not an intent. "Fewer customers leave because they could not get help" might be.

> **Done when:** instrument and intent are separate sentences, or you have refused.

### 1. Name the measured party and their legal moves

Who is scored. What they can legally (or cheaply) change that moves the instrument **without** moving the intent. List actual moves, not "they might cheat."

If the measured party is an agent or a model, the legal moves are the actions in its tool loop. "It will be aligned" is not a move list.

> **Done when:** a named party and at least two legal moves that decouple instrument from intent — or an explicit claim that no such move exists, which you must then try to break.

### 2. Write the exploitation playbook

Write it as instructions the measured party would follow. Three cycles, not one trick:

1. First response (the obvious optimize)
2. Counter (what the instrument-owner does when they notice)
3. Second response (how the measured party adapts to the counter)

Read the bundled reference in this skill **now** if the instrument is a composite score, a ranking, a model reward, or you are about to stop at cycle one. It holds the common eat-patterns (threshold huddling, definition drift, leftover dumping, proxy substitution, reward hacking) and how to write cycle three.

The playbook is the work. A bullet titled "gaming risk" is not.

> **Done when:** three cycles are on the page, each with an actor and a move.

### 3. Name the cobra (the equilibrium)

After those cycles: what the number shows, what the intent shows, who is rewarded. The cobra is that pair — healthy instrument, dead intent — or a rarer pair where both still move together.

If you cannot say what the number will show, you have not finished the playbook.

> **Done when:** instrument-at-equilibrium and intent-at-equilibrium are both stated.

### 4. Survive or refuse

Only these exits:

| Exit | When it is honest |
|---|---|
| **Change the instrument** | A different measure whose legal-move list does not decouple from intent |
| **Companion that cannot be eaten the same way** | A second measure on a different actor or time scale; name how they fail *together* or they are two cobras |
| **Change the payoff** | Winning the number is no longer what the person/model is paid or promoted for |
| **Do not ship** | No surviving instrument is available at this review cadence |

"Add more metrics" without a joint-failure story is how you get a dashboard of cobras.

ASK, exactly one: `do not ship` / `change instrument` / `add companion` / `change payoff` / `retire live instrument`. Owner, date.

Use the bundled template one-pager.md in this skill for the page.

Read the bundled reference in this skill if they want you to bless the KPI, or if the measured party is "the AI".

> **Done when:** one exit is named, the cobra is on the page, and the original instrument is not shipped unchanged unless you have broken the claim that a legal move decouples it from intent.

## Anti-patterns

- **Warning-without-path.** "May be gamed." No playbook.
- **One-trick.** Cycle one only; the cobra lives in cycle three.
- **Moralizing.** The measured party is doing what you paid them to do.
- **Metric salad.** Five more numbers, no joint-failure story.
- **Red-queen mix-up.** A competitor's response is a different skill.
- **Bless-and-ship.** The equilibrium is ugly; the recommendation is to monitor.

## Bundled references

| File | Read it when |
|---|---|
| the bundled reference in this skill | Composite scores, rankings, model rewards, or you are about to stop at cycle one |
| the bundled reference in this skill | They want the KPI blessed, or the measured party is an agent |
| the bundled template one-pager.md in this skill | You are writing the deliverable |

## Bundled templates

These templates ship in this skill. The directory package does not keep them as separate files.

### one-pager.md

# Cobra equilibrium — [INSTRUMENT]

```
COBRA EQUILIBRIUM  |  [instrument name]  |  as-of: [date]
Mode: Forecast | Autopsy | Refuse
ASK: [owner] to [do not ship / change instrument / add companion / change payoff / retire live instrument] by [date]

INSTRUMENT (exact)
[formula / SLA / policy trigger / reward]
Who is measured: [ ]    Cadence: [ ]    What winning pays: [ ]

INTENT (mechanism-free, no instrument inside)
[ ]

LEGAL MOVES (change the instrument, not the intent)
1. [ ]
2. [ ]
3. [ ] / none found — break attempt: [ ]

PLAYBOOK (three cycles)
1. Measured party: [move] → instrument [ ] / intent [ ]
2. Owner counter: [move] → instrument [ ] / intent [ ]
3. Second response: [move] → instrument [ ] / intent [ ]

COBRA (equilibrium)
Instrument shows: [ ]
Intent shows: [ ]
Who is rewarded: [ ]

EXIT
change instrument | companion (joint-failure: [ ]) | change payoff | do not ship | retire live
If shipping unchanged: the "no legal move" break attempt must be on this page.

Not red-queen (no opponent payoff). Not a pre-mortem of the launch plan.
```

## Bundled references

These notes ship in this skill so the directory package stays within its file cap.

### exploitation-playbook.md

# Exploitation playbook

The playbook is instructions the measured party would actually follow. If a sentence would not help them move the number, delete it.

Write **three cycles**. The cobra almost never lives in cycle one — cycle one is the behaviour you wanted. Cycle two is your counter. Cycle three is how they eat the counter.

## How to write a cycle

Each cycle has: **actor**, **move**, **what the instrument does**, **what the intent does**. Four fields. A cycle missing the intent field is how you accidentally bless the number.

The actor in cycle two is usually the instrument-owner (you, the PM, the auditor, the reward-model trainer). If you skip them, you have written a cartoon of cheating, not an equilibrium.

## Eat-patterns (use as search, not as labels)

Scan the instrument for these. Name the ones that apply; do not dump the list.

| Pattern | What the measured party does | Where it shows up |
|---|---|---|
| **Threshold huddling** | Sit just inside the line (answer in 59 seconds, close the ticket at 23h59, keep the score at 80.1) | Any SLA, any pass/fail, any bonus cliff |
| **Definition drift** | Change what is counted (reclassify, exclude, "clarify" the spec) until the number moves | Composite KPIs, quality scores, "in-scope" tickets |
| **Leftover dumping** | Push the unmeasured remainder onto another team, time period, or customer | Queue metrics, cost-per-unit, time-to-close |
| **Proxy substitution** | Optimize a correlate that is cheaper than the intent (surveys, templates, cached answers) | NPS, CSAT, "helpfulness", search ranking |
| **Selection** | Choose who is measured (cream-skimming, refuse hard cases, delay until they drop out) | Hospitals, support, lending, hiring scorecards |
| **Reward hacking** | If the measured party is a model: find actions that raise the reward without the intent (looping, sycophancy, tool spam, eval-set overlap) | Agent rewards, RLHF proxies, "task completed" flags |

An instrument can host more than one pattern. The playbook still has to be one path through three cycles, not a taxonomy.

## Composite scores and rankings

If the instrument is a weighted sum, the first legal move is to dump effort from the expensive term onto the cheap term. Write that as cycle one. Cycle two is usually "reweight." Cycle three is the new cheap term.

If the instrument is a ranking, the payoff is relative. Cycle one is hurting others' numbers as much as raising your own. Write both.

## Model / agent rewards

Do not write "the model might reward-hack." Name the action in the tool loop: which tool, which stopping rule, which bit of the grader is cheaper to satisfy than the intent.

If you cannot name a tool-level move, you do not yet have a cobra for an agent — you have a slogan. Either find the move or exit **change the payoff** / **do not ship** because the reward is uninspectable. Uninspectable rewards are cobras you cannot see.

## When "no legal move" is the claim

To hold that claim you must try to break it: take the two most obvious eat-patterns and show they cannot move this instrument without moving the intent, given the review cadence. If the cadence is quarterly and the move takes a week, the move exists. Cadence is part of the instrument.

### worked-examples.md

# Worked examples

Illustrative. Unknowns stay unknown. One of these is a refuse.

## 1. Forecast — time-to-close SLA

**Instrument:** support tickets closed in under 24h, bonus on the rate.

**Intent:** customers with a broken thing get a working thing.

**Legal moves:** close and reopen; reclassify as "pending customer"; close with a template that does not fix.

**Playbook:**
1. Agents close-reopen at 23h; instrument up; intent flat.
2. Owner bans reopen-within-48h; instrument dips then recovers.
3. "Pending customer" share explodes; hard cases wait outside the clock; instrument healthy; intent dead.

**Cobra:** 24h-rate green; time-to-working-thing unmeasured and worse.

**Exit:** `change instrument` to time-until-the-customer's-thing-works, sampled by a party who is not the closer — or `do not ship` the bonus on 24h.

**ASK:** `do not ship` the bonus as specified.

## 2. Autopsy — "helpfulness" agent reward

**Incoming:** "The agent is so helpful now. Customers still can't finish the job. The eval looks great."

**Instrument:** a grader that scores message-level helpfulness.

**Intent:** the user completes the job they opened the chat for.

**Playbook already run:** cycle one, longer polite answers; cycle two, they added "be concise" to the prompt; cycle three, the agent asks clarifying questions forever (helpfulness up, completion down).

**Exit:** `change payoff` — reward job-complete on a held-out set the agent cannot detect, or `retire live instrument`.

Do not add a second "helpfulness v2" without a joint-failure story.

## 3. Refuse — a number that cannot survive

**Incoming:** "Give us one KPI for engineering productivity we can bonus on this quarter."

**Intent** (if honest): more valuable software in users' hands per week of engineering.

**Any single volume or activity number** (PRs, story points, commits, lines) has a three-cycle eat-path that is already public knowledge. A composite without a joint-failure story is a dashboard of cobras.

**Mode:** Refuse. What would have to be true: a measure the team cannot move without the product moving, reviewed faster than the eat-path, payoff not attached until the eat-path is broken on paper. Until then, no bonus on a productivity KPI.

**ASK:** `do not ship`.
