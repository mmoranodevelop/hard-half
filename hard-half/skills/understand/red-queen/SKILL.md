---
name: red-queen
description: >-
  Treat the problem as a player that updates when you move: name their payoff
  and update rule, the half-life of your fix, and either a reachable
  equilibrium or an explicit arms-race budget with a stop rule. Use when a
  competitor, fraudster, regulator, immune system, market, or attacker will
  change strategy after you ship, last quarter's countermeasure already died,
  or they ask for a moat that lasts. NOT competitive-teardown (static feature
  matrix of a named rival now). NOT scenario-planning (worlds for one bet).
  NOT cobra-equilibrium (the measured population games the instrument; here
  the other side has its own objective). NOT cyber-incident-brief (this hour's
  incident). NOT a forecast of "they might respond": the output is an update
  rule, a half-life, and an equilibrium or a budget.
license: MIT
---

# Red Queen

## The problem moves when you do

The default agent ships a static countermeasure. If the "problem" is a player with their own payoff, the countermeasure has a **half-life**. You run to stay in the same place. That is the red queen.

The leading word is **red queen**. You name the other player's payoff and how they update, then you compute how long your move lasts if they update as expected. "They might respond" is the default. An update rule, a half-life, and either an equilibrium or an arms-race budget with a stop, is not.

This is not `cobra-equilibrium`. There, the population's objective *becomes* your instrument. Here they already have an objective; your move is an input to their next action. It is not `competitive-teardown`: that is a static where/how/so-what on a named rival today. It is not `scenario-planning`: those are worlds around a bet, not a player who updates because of *this* move. It is not `cyber-incident-brief`: that is this hour.

## When to stop

- The measured population will eat a KPI you are about to ship → `cobra-equilibrium`
- Named rival, our move on a static map → `competitive-teardown`
- Uncertain worlds for a bet, not a player-update → `scenario-planning`
- This hour's incident → `cyber-incident-brief`
- Joint constraints that cannot coexist, no player → `empty-and`
- Stuck mechanism / floor, no adaptive player → `first-principles`
- Implementation of a countermeasure whose half-life is already accepted
- Two load-bearing intake facts still blank after one ask → issues list, stop

## Mode

| Mode | When | Output |
|---|---|---|
| **Forecast** | Default. You are about to move | Update rule + half-life + equilibrium or budget + one ASK |
| **Autopsy** | Last move already died | The update they ran + what half-life you should have expected + next stance |
| **Budget** | You already know there is no cheap equilibrium | Arms-race spend per cycle, stop rule, what you refuse to race |

Infer. Ask only when Forecast and Autopsy are equally live.

## Protocol

### 0. Intake — name the other player or stop

Load-bearing (two missing after one round → refuse):

1. Who the other player is (a kind of actor, not "the market" or "uncertainty")
2. Their **payoff** — what they are trying to make true, in their words if you have them, else labelled **assumed**

Also collect: what you are about to ship (or what already died); how fast they can change; what they can see of your move; your cost per cycle.

If you cannot name a player, this is not a red queen. It may be a floor (`first-principles`), a ghost, or ordinary uncertainty (`scenario-planning`).

> **Done when:** a named player and a payoff sentence exist, or you have refused.

### 1. Write their update rule

What they **see**, **how fast** they can change, **what they try** given that payoff. An update rule is a function: your move → their next move. One sentence is enough if it is specific ("when we add check C, they shift to the next unverified channel within ~N days"). "They adapt" is not a rule.

Read the bundled reference in this skill **now** if the player is a regulator, a market (many players), a model-using attacker, or you are about to write "they will copy us." It holds how to write rules for slow vs fast players, and when "the market" is allowed.

> **Done when:** see / speed / next-move are all on the page.

### 2. Half-life of your move

If they update as in step 1, when does your move stop buying the intent? A date, a cycle count, or a **hole** with a range. Unlabelled eternity is how static fixes get shipped.

If the last move already died, autopsy: write the realized half-life next to the one you would have forecast. The gap is the finding.

> **Done when:** a half-life or a hole with a range is on the page.

### 3. Equilibrium or arms-race budget

Search for a stance where **neither** of you wants to deviate given the payoffs (a boring product, a shared standard, a detected-and-too-costly fraud, a treaty-like stop). If you find one, write it and what would knock it over.

If you cannot find an affordable one, you are in a race. Then you must write:

- spend per cycle (yours)
- what you get for that spend (time, not victory)
- **stop rule** — the observation that ends the race (including "we lose this channel")
- what you **refuse** to race (the thing you will not match)

An arms race without a stop rule is a cobra you are running on yourself.

ASK, exactly one: `ship knowing half-life` / `seek equilibrium` / `set budget and stop` / `do not move` / `change player assumption`. Owner, date.

Use the bundled template one-pager.md in this skill for the page.

Read the bundled reference in this skill if they asked for a lasting moat, or if the last countermeasure already died.

> **Done when:** equilibrium or budget-with-stop is on the page, half-life is not infinite unless you broke the update rule, one ASK.

## Anti-patterns

- **They-might.** No rule, no half-life.
- **Eternal moat.** A feature that lasts because you wish it.
- **Teardown-in-disguise.** Static matrix of the rival today; no update.
- **Cobra-mix-up.** You invented a KPI and called the users an enemy.
- **Race-without-stop.** Matching forever, no observation that ends it.
- **Incident-in-disguise.** This hour's patch list.

## Bundled references

| File | Read it when |
|---|---|
| the bundled reference in this skill | Regulator, market-as-many, model-using attacker, or you are about to write "they will copy us" |
| the bundled reference in this skill | They asked for a lasting moat, or the last countermeasure already died |
| the bundled template one-pager.md in this skill | You are writing the deliverable |

## Bundled templates

These templates ship in this skill. The directory package does not keep them as separate files.

### one-pager.md

# Red queen — [PLAYER]

```
RED QUEEN  |  [other player]  |  as-of: [date]
Mode: Forecast | Autopsy | Budget
ASK: [owner] to [ship knowing half-life / seek equilibrium / set budget and stop / do not move / change player assumption] by [date]

PLAYER
Who: [kind of actor — not "the market" unless disaggregated]
Payoff: [what they try to make true]    Source: measured / cited / assumed

OUR MOVE
About to ship / already died: [ ]
Intent of the move (mechanism-free): [ ]
Cost per cycle (ours): [ ] / unknown

UPDATE RULE
They see: [ ]
Speed: [ ]
Next move given payoff: [ ]
"They will copy us" checks — visible / cheaper than not / payoff rewards copy: yes/no/unknown

HALF-LIFE
If they update as above, our move stops buying the intent at: [date / cycles / hole+range]
Autopsy only — realized half-life: [ ]    Gap vs forecast: [ ]

STANCE
Equilibrium (neither wants to deviate): [ ]    What knocks it over: [ ]
OR arms-race budget: spend/cycle [ ]  buys [time, not victory]
Stop rule: [observation that ends the race]
Refuse to race: [ ]

Not a KPI-eat (that's cobra). Not a static teardown. Not this hour's incident.
```

## Bundled references

These notes ship in this skill so the directory package stays within its file cap.

### update-rule.md

# Update rules

An update rule is **see → speed → next move**. If any of the three is missing, you have a mood, not a rule.

## Fast vs slow players

| Player | Typical see | Typical speed | Failure if you treat them as the other |
|---|---|---|---|
| Fraudster / attacker / scrapers | Your shipped control, often immediately | Hours to weeks | You ship a "durable" check |
| Competitor with a release train | Your pricing page, your launch, your customers talking | A quarter to a year | You expect overnight copy, or you expect never |
| Regulator | Harm that is already visible, or a lobby packet | Months to years, then discrete jumps | You model them as a product manager |
| Immune system / biological adversary | Selection pressure | Generations of the pathogen, not of your calendar | You announce a permanent treatment |
| Model-using attacker | Your public surface plus whatever leaked | As fast as they can fine-tune or prompt | You assume last year's attack graph |

Speed is part of the half-life arithmetic. A slow player does not make your move eternal; it makes this cycle long. Write the cycle length.

## When "the market" is allowed

Only if you disaggregate. "The market will respond" is scenario-planning language. For a red queen you need a **kind of actor** (incumbent with a matching product, new entrants on the cheap layer, customers who delay switching, arbitrageurs). Pick the one whose update kills your move first. The others can be holes.

If no actor is faster than your own iteration, say so — the red queen may be *you* racing a ghost. Hand to `ghost-problem` if the other player cannot be named.

## "They will copy us"

Copying is one update, and only if:

- they can see the thing (not a process inside the building)
- they can do it at a cost that beats not copying
- their payoff actually rewards the copy (many incumbents are paid to not cannibalize)

Write those three as yes/no/unknown. A "copy" rule that fails the payoff check is fan fiction. The honest next move might be ignore, block, buy, or regulate — pick one and say why.

## Regulators

Their payoff is rarely "beat you." It is closer to "visible harm stays below a threshold" or "the last inquiry is closed." Their update is often a discrete rule change after a visible event. Your move's half-life may be "until the first public incident," not "until they notice the feature." Write the triggering event, not a vibe about hostility.

## Model-using attackers

Assume they can search your public surface cheaper than you can patch it. The update rule is: each control you add becomes training data for the next bypass. Half-life is then a function of how often they can iterate versus how often you can. An equilibrium here is usually "detected and too costly," not "impossible to attack." If you claim impossibility, that is `verified-hard-problem` or `first-principles` Class A — different skills.

### worked-examples.md

# Worked examples

Illustrative. Unknowns stay unknown.

## 1. Forecast — fraud check with a short half-life

**Incoming:** "We'll add device fingerprinting. That should stop the promo-abuse."

**Player:** people harvesting the promo, paid per successful claim. Payoff: claims, not "beat our product."

**Update rule:** they see the new check on the first failed batch; they switch to the next unverified channel (rented devices, farmed accounts) within days. **Assumed** speed: < 2 weeks. Hole: exact channel.

**Half-life:** the fingerprint buys until that switch — weeks, not a moat.

**Equilibrium:** none affordable at current promo value vs farm cost. **Budget:** spend per cycle on the next check, stop when cost-to-farm < remaining promo margin, or kill the promo.

**ASK:** `set budget and stop` — do not ship fingerprinting as a lasting fix.

## 2. Autopsy — last quarter's paywall copy

**Incoming:** "They copied our plan names and the extra feature died as a differentiator in six weeks."

**Player:** named incumbent. Payoff: keep their accounts from switching, not invent the category.

**Realized half-life:** six weeks. Forecast you should have written: they can copy naming and a checkbox feature in one release train; they cannot copy the switching cost you did not build.

**Next stance:** stop racing checkbox features. Equilibrium to seek: a switching cost or a standard you both sit on. Or `do not move` on features they can copy inside one train.

**ASK:** `seek equilibrium` or `do not move` on the next checkbox.

## 3. Refuse — moat as a wish

**Incoming:** "Design a moat that lasts."

No player, no payoff, no move. **Refuse.** Issues list: who updates, their payoff, the move whose half-life you want to know. A moat without a player is a slogan. If they name a rival and want a static so-what, that is `competitive-teardown`.
