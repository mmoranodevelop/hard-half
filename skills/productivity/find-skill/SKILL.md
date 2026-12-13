---
name: find-skill
description: >-
  Find, browse, or recommend the one Hard Half skill that owns a job — by
  purpose, category, audience, or artifact — and if none fits, write a brief
  for a skill that should exist, then offer create-skill. Use when the user
  asks which skill to use, how to navigate the catalog, is there a skill for
  X, what do you have for board / tickets / stuck problems, they don't know
  where to start, or they want a skill that is missing. NOT for doing the job
  itself. NOT for writing the new SKILL.md (that is create-skill, after the
  brief). NOT daily task triage (signal-vs-noise). NOT scaffolding a repo
  (create-project / repo-setup).
license: MIT
---

# Find Skill

## The catalog is the product; this is the door

Two hundred skills are useless if the user cannot find the one that owns *this* artifact. The default agent either grabs a neighbour by keyword or offers a tour. The leading word is **index**. Read `references/work-moments.md` first. Take one moment, then one step. Read the one-line artifact in `references/catalog-map.md`. Open a category `README.md` when the person names that folder. Stop when one skill is named, or when you can honestly say the catalog has a hole.

You name the skill. You do not do the job. A spurious activation that produces a recommendation is cheap. One that writes a weekly status in this skill's name is a miss.

If they already named a skill, invoke that one — do not re-route.

## When to stop

- They named the skill → invoke it (if model-invoked) or tell them to type it
- Today's 3–5 tasks, not a catalog search → `signal-vs-noise`
- They want the new `SKILL.md` written now, and the job is already scoped → `create-skill`
- New software project folder → `create-project`
- One-time paths for this repo → `repo-setup`
- Two load-bearing intake facts blank after one ask, and they are not browsing a moment or a folder → issues list, stop

## Mode

| Mode | When | Output |
|---|---|---|
| **Find** | Default. A situation, a goal, an artifact | One skill, two refused neighbours, how to invoke |
| **Browse** | "What do you have for the board / a named account / tickets?" They named a moment, a step, or a current folder, without one artifact. | One step of at most 12 skills, or one question that returns to Find |
| **Gap** | Nothing in the index owns this job | A skill brief + offer to run `create-skill` — do not write the file unless they say yes |

Infer. If they named a moment, a step, or a current folder without one artifact, Browse. If they described a situation, Find. If Find comes up empty after the index, Gap.

## Protocol

### 0. Intake

One round. For **Find** and **Gap**, two of these are load-bearing:

1. The **artifact** they think they need (page, memo, ticket, conversation, tree) — or "I don't know, here's the situation"
2. **Who it is for** (themselves, delivery team, sponsor, board, buyer, acquired company)
3. The **decision or moment** (this week, Day-1, a sitting, a save, a close)
4. What they already tried

For **Browse**, the load-bearing fact is the moment, the step, or the current folder ("the board", "a named account", "client tickets"). Do not interview a browser for a full situation.

> **Done when:** mode is named and its load-bearing facts exist, or you have asked once and stopped.

### 1. Walk the index — do not open two hundred files

Read only what the mode needs, in this order.

1. Pick one moment from the eight below.
2. Read `references/work-moments.md` and keep that moment's rows, then one step.
3. Read the one line for each shortlisted slug in `references/catalog-map.md`.
4. If they named a current folder, skip the step and open `skills/<folder>/README.md` instead.

| Moment | Open it when |
|---|---|
| Capire | The problem is stuck, fake, or not diagnosed yet |
| Scommettere | They are choosing, pricing, or killing a bet, or reading ownership and a raise |
| Vendere e tenere il cliente | Qualify, close, the revenue book, or one named account |
| Consegnare | Authorize, run, go live, after the project, several projects, or staff |
| Governare | The month and cash, people, the board, the room, an incident, or the company system |
| Integrare | A deal has closed and the work is the integration |
| Dire e fare il file | The work is the public voice, or a file with no business moment of its own |
| La settimana e il catalogo | The week, how the team learns, or this catalog |

Match on **audience + artifact + moment**, not on shared keywords. `weekly-status` and `sponsor-status` share "status". They are different artifacts.

Count the rows in the step. More than 12 is not a list. Ask which artifact, then Find.

Read the rows for that moment in `references/work-moments.md` **now**.

> **Done when:** Find has a shortlist of at most five skills, or an empty shortlist. Browse of a step with at most 12 rows uses that step as the list.

### 2. Lattice test (Find)

Pick one. Then name the two nearest you almost picked and why they are wrong for *this* artifact. If you cannot name the neighbours, you have not picked yet.

On a board sitting, pick one artifact. `executive-board-memo` is the paper. `board-spoken` is the spoken minutes. `board-qa-prep` is the question card. Refuse the other two. A decision to make or kill a bet is `business-case`. When the work is the file itself, the deck is `consulting-deck`. A vendor go-live with no closed deal is `go-live-readiness`.

If the shortlist is empty, go to Gap. Do not force a neighbour onto a job it refuses.

> **Done when:** one skill and two refused neighbours, or you have switched to Gap.

### 3. Gap — propose, do not build

When the index has no owner:

Write a **skill brief**, not a `SKILL.md`:

```
GAP BRIEF
Job (one sentence, the process, in order):
Leading word (or none):
Why the default agent fails without it:
Nearest existing skills and why they are the wrong artifact:
Anti-triggers:
Verdict: deserves a skill / belongs in CLAUDE.md / just ask once
```

Most gaps should not become skills. Run the no-op test: would the agent behave differently? If no, say so. If yes, ASK: `write it with create-skill` / `stop`. Do not start `create-skill` until they say write it.

Read `references/gap-brief.md` **now** if you are in Gap.

> **Done when:** a brief and a verdict exist, and no SKILL.md was written unless they asked.

### 4. Output

**Find:**

```
FIND SKILL
Situation: [one sentence]
Skill: /<name>     Moment: <moment> (<folder>)
Why this one: [audience + artifact + moment]
Not these:
- /<neighbour> — [why the artifact is different]
- /<neighbour> — [why]
Invoke: type the name, or say "run it"
```

**Browse:** Name the moment and the step, or the folder they named. If the step has at most 12 skills, list each on one line from `references/catalog-map.md`, and ask which job. If it has more than 12, ask which artifact and switch to Find. Do not print that step. When they name a current folder, open that category README and use the same limit.

**Gap:** the brief + the ASK.

Stop. Do not produce the memo, the ticket, or the deck. If they say "run it", invoke the named **model-invoked** skill. Never invoke `repo-setup` (user-invoked) from here.

> **Done when:** Find names one skill and two neighbours, and the template shows the moment with the current folder in parentheses. Browse lists one step of at most 12 skills, or asks for the artifact and returns to Find. When they name a current folder, Browse opens that category README. Gap has a brief. No job artifact was produced.

## Anti-patterns

- **Keyword grab.** "Status" → the first status skill, not the audience's artifact.
- **Tour.** Twenty skills when they asked for one.
- **Do the job.** This skill wrote the weekly status.
- **Ghost skill.** Inventing a catalog entry that does not exist.
- **Build on a no-op.** Gap that should have been "just ask" becomes a SKILL.md.

## Bundled references

| File | Read it when |
|---|---|
| `references/work-moments.md` | Every run. The moment and the step |
| `references/catalog-map.md` | The one-line artifact for a slug already on the shortlist |
| `references/gap-brief.md` | Mode Gap, or Find came up empty |
