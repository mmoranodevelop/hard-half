# The agentic layer

Step 6. What belongs in each agent-facing file — and, just as load-bearing, what does not.

These files are what separate a scaffold from a project that can be resumed. Directories are cheap to fix later; reasoning that was never written down is lost permanently, because the person holding it moves on and every future session restarts from zero.

**Contents**
- [The division of labour](#the-division-of-labour)
- [AGENTS.md](#agentsmd) · [CLAUDE.md](#claudemd) · [CONTEXT.md](#contextmd)
- [.agents/ and ADRs](#agents-and-adrs) · [.out-of-scope/](#out-of-scope)
- [What never goes in these files](#what-never-goes-in-these-files)

`STATUS.md` has its own file: `project-memory.md`.

---

## The division of labour

Each file answers one cold-start question. Overlap is the failure mode — the same rule in two files means one of them will go stale, and there is no way to tell which.

| File | Question | Loaded |
|---|---|---|
| `AGENTS.md` | How do I work here without breaking something? | Every session |
| `CLAUDE.md` | What must I never forget? | Every session (Claude Code) |
| `CONTEXT.md` | What do these words mean here? | On demand |
| `.agents/adr/` | Why is it like this — may I change it? | On demand |
| `STATUS.md` | Where are we, what do I do next? | Every session |
| `.out-of-scope/` | Was this considered, or forgotten? | On demand |

**Always-loaded files stay short.** `AGENTS.md` and `CLAUDE.md` enter context every single session, so their length is a permanent tax. Depth goes into `.agents/` behind pointers. A 400-line AGENTS.md is not thorough; it is skimmed, which means its important lines get skimmed too.

---

## AGENTS.md

The cross-agent standard — read by Claude Code, Codex, Cursor, and others. This is the primary operating document, and everything else points at it.

**What belongs:**

- **The commands.** Build, test, run, lint. Exactly as typed, and correct today. This is the single highest-value section, because it is what an agent needs in the first thirty seconds and what it will otherwise guess wrong.
- **The structure**, with one line per directory saying what goes in it.
- **Conventions that are not self-evident from the code** — naming, error handling, where new modules go. Skip anything a formatter or linter already enforces; that is a no-op.
- **What breaks things.** Migrations that must run in order, a config that must stay in sync, a generated file nobody should hand-edit. The costly-mistake list.
- **Pointers** into `.agents/` for depth.

**What does not:**

- Facts a reader gets from the code in ten seconds
- Anything the linter enforces
- Aspirational process ("we practise TDD") that the repo does not actually do — an aspiration stated as a rule teaches the reader that the file is unreliable
- Long explanations that belong in `.agents/`

Template: the bundled template AGENTS.template.md in this skill.

---

## CLAUDE.md

Claude Code reads this specifically. Since `AGENTS.md` already holds the rules, **CLAUDE.md is a pointer plus anything genuinely Claude-specific.**

```markdown
The operating rules for this project live in [AGENTS.md](./AGENTS.md). Read it
before changing anything.

Depth, loaded when relevant:
- [.agents/adr/](./.agents/adr/) — why the project is shaped this way
- [CONTEXT.md](./CONTEXT.md) — domain vocabulary
- [STATUS.md](./STATUS.md) — what is done and what is next

Before committing:
    <the test command>
```

**Duplicating AGENTS.md here is the mistake to avoid.** Two copies of the same rules drift, and the reader cannot tell which is authoritative. One source of truth, pointed at from the other.

Add a standing rule here when there is a recurring instruction that must survive across sessions — *"update STATUS.md as part of any change"* is the usual one, and it is what makes the memory file actually stay current.

Template: the bundled template CLAUDE.template.md in this skill.

---

## CONTEXT.md

The domain glossary: the project's own vocabulary, defined once.

**Worth writing when** the project has words that a competent outsider would read wrongly. "Account", "job", "session", "tenant", "run" mean something specific in most codebases and something else in the next one. That ambiguity produces real bugs, and the fix costs one paragraph.

**Skip it when** the domain is genuinely generic. A glossary that defines "database" is padding, and padding trains people to stop reading glossaries.

Define terms as the *project* uses them, not as the dictionary does. If two teams use one word differently, that is exactly the entry worth having — record both and which one wins here.

Template: the bundled template CONTEXT.template.md in this skill.

---

## .agents/ and ADRs

`.agents/` holds depth: material too long for an always-loaded file, reached by pointer.

**`.agents/adr/` — Architecture Decision Records.** One file per decision: what was decided, what was rejected, and why.

Write the first one during scaffolding, recording the shape chosen in step 2. It costs five minutes at the only moment the reasoning is fresh, and it is the one artifact that stops the structure being "fixed" back later by someone who never learned why it was that way.

Write a new one when a decision would be **expensive to reverse** and its reasoning is **not obvious from the code**. Both conditions — a reversible decision needs no record, and an obvious one documents itself.

```
.agents/
├── adr/
│   └── 0001-<decision-in-a-few-words>.md
└── <topic>.md          # deep guidance: testing strategy, deploy process
```

The format that works: a title stating the decision as a sentence, the context, the decision, the alternatives rejected *with their reasons*, and the consequences you accepted. The rejected alternatives are the most valuable part — they are what stops the same option being re-proposed every six months.

Template: the bundled template adr.template.md in this skill.

---

## .out-of-scope/

One file per thing deliberately **not** being built, with the reasoning.

Create it when the interview's out-of-scope answer produced something real. Skip the folder entirely if it did not — an empty convention is noise.

It earns its place because rejected ideas come back. Someone proposes it again, or an agent notices the obvious gap and helpfully implements it. Both cost the same argument twice, and the second time nobody remembers the reasoning — only that it feels like an omission.

---

## What never goes in these files

- **Secrets, tokens, connection strings.** Even in examples. `.env.example` carries variable names and never values.
- **Anything not true today.** A testing section in a repo with no tests, a deploy process that does not exist. Aspiration written as fact is the fastest way to make the whole layer untrusted — and once a reader catches one lie, they stop reading all of it.
- **Content duplicated from another of these files.** Point instead.
- **Personal machine paths.** An absolute `/Users/<name>/projects/...` in a committed file breaks for everyone else.
- **Rules with no reason.** "Always use X" without why survives exactly until someone has a good reason not to, and then it gets ignored along with everything near it.

---

## The completion test

Read the layer as a stranger and answer these five. If any answer is "ask someone", that file is not finished.

1. How do I run this?
2. How do I test a change?
3. What am I likely to break, and how do I avoid it?
4. What does this project's odd vocabulary mean?
5. What should I do next?

## Bundled templates

These templates ship in this skill. The directory package does not keep them as separate files.

### CONTRIBUTING.template.md

# Contributing

<!--
  Write this ONLY for a team or public project. A solo repository does not
  need contribution guidelines, and adding them anyway produces a document
  nobody reads and nobody updates — the cargo-cult scaffold in miniature.

  Everything here must be true today. Do not describe a review process that
  does not exist or a CI pipeline that has not been set up.
-->

## Getting set up

```bash
[clone, install, and whatever else is genuinely required]
```

```bash
[the command that proves the setup worked]
```

[Anything that commonly goes wrong on a fresh machine, and its fix. This
paragraph saves more time than the rest of the file combined.]

## Making a change

1. [Branch naming, if there is a convention worth following]
2. Make the change. [AGENTS.md](./AGENTS.md) has the structure and conventions.
3. [The test command that must pass]
4. Update [STATUS.md](./STATUS.md) if the change moves the work forward.

## What gets a pull request accepted

<!-- State the real bar rather than a generic one. Specific expectations are
     actionable; "write good code" is not. -->

- [the actual standard — tests for new behaviour, a changelog entry, a
  migration that runs both directions, whatever genuinely applies]

## Reporting a problem

[Where to open it, and the detail that makes a report actionable here —
usually a reproduction, the version, and what was expected instead.]

## Decisions

Before proposing a structural change, check [`.agents/adr/`](./.agents/adr/)
and [`.out-of-scope/`](./.out-of-scope/) — the reasoning may already be
recorded, and if it is out of date that is a more interesting conversation
than the proposal itself.

### README.template.md

# [Project name]

<!--
  The cold start for a human. A reader who cannot tell what this does within
  ten seconds leaves — so lead with what it DOES, not with how to install it.

  Every command here must work today. A README describing a build that does
  not exist yet trains people to distrust the repository.
-->

[One sentence: what this does. Plain language, no jargon, no marketing.]

[Optional second paragraph: why it exists, or what problem it solves. Only if
it is not obvious from the first sentence.]

## Quickstart

<!-- Working, copyable, in order. If it takes more than a minute to get
     something running, say what the long step is and why. -->

```bash
[install]
```

```bash
[run]
```

[What the reader should see when it works.]

## Usage

[The two or three things people actually do with this. Real examples with
real output beat an exhaustive option list — that belongs in `--help` or
`docs/`.]

## How it works

<!-- Optional. A short orientation for someone about to read the code:
     where the entry point is, what the main pieces are, how they connect.
     Two or three sentences, not an architecture document. -->

## Scope

<!-- Optional but valuable, especially early. What this deliberately does NOT
     do. It sets expectations, and it is the strongest defence against scope
     creep that exists. -->

This does not [the deliberate non-goal from the interview], because [reason].

## Development

See [AGENTS.md](./AGENTS.md) for structure, commands, and conventions, and
[STATUS.md](./STATUS.md) for what is done and what is next.

## License

[LICENCE] — see [LICENSE](./LICENSE).

### CONTEXT.template.md

# CONTEXT.md

<!--
  The project's own vocabulary. Worth writing only when this project uses
  words a competent outsider would read wrongly — "account", "job", "run",
  "session", "tenant" mean something specific here and something else next
  door, and that ambiguity produces real bugs.

  Define terms as THIS PROJECT uses them, not as the dictionary does.
  If a word means two things to two teams, that is the most valuable entry
  in the file: record both and say which one wins here.

  Delete this file if the domain is genuinely generic. A glossary that
  defines "database" trains people to stop reading glossaries.
-->

Shared vocabulary. When a term appears in code, commits, or documentation in this project, it means what it means here.

## Domain

**[Term]** — [what it means here. Where it differs from the everyday or
industry meaning, say so explicitly — that difference is the reason the entry
exists.]

**[Term]** — [...]

## Distinctions that matter

<!-- Pairs of terms people conflate, and the consequence of conflating them.
     Often the highest-value part of the file. -->

**[Term A] vs [Term B]** — [the difference, and what goes wrong when they are
treated as the same thing]

## Names in the code

<!-- Where a code identifier and the business word for the same thing differ.
     Saves the reader from assuming they are two concepts. -->

| In the code | In conversation | Note |
|---|---|---|
| `[identifier]` | [business term] | [why they differ] |

### CLAUDE.template.md

<!--
  A POINTER, not a second copy of AGENTS.md. Two copies of the same rules
  drift apart, and the reader cannot tell which is authoritative.
  Add standing rules here only when they must survive across sessions.
-->

The operating rules for this project live in [AGENTS.md](./AGENTS.md) — structure, commands, conventions, and what breaks things. Read it before changing anything.

**Standing rule, no prompting required:** update [STATUS.md](./STATUS.md) as part of any change that moves the work — what now works, what is half-finished and how far it got, what the next action is. A status file updated at the end of a session is one that gets skipped when the session runs long, which is exactly when it mattered.

Depth, loaded only when relevant:

- [`.agents/adr/`](./.agents/adr/) — why the project is shaped this way. Read the relevant ADR before "fixing" the structure.
- [`CONTEXT.md`](./CONTEXT.md) — domain vocabulary, when a word here means something specific
- [`.out-of-scope/`](./.out-of-scope/) — deliberately rejected, so it is not re-litigated

Before committing:

```bash
[the check that must pass]
```

### AGENTS.template.md

# AGENTS.md

<!--
  Loaded every session — length is a permanent tax. Keep it short and point
  into .agents/ for depth. Delete every section that does not apply; an
  unfilled heading is worse than an absent one.
  Everything here must be TRUE TODAY. Aspiration written as fact teaches the
  reader the file is unreliable, and they stop trusting all of it.
-->

## What this is

[One or two sentences. What the project does and who runs it. Enough that
someone who opened the repo by accident knows whether to keep reading.]

## Commands

<!-- The highest-value section: what an agent needs in its first 30 seconds,
     and what it will otherwise guess wrong. Exact, working commands only. -->

```bash
[install]
```

```bash
[run]
```

```bash
[test]
```

```bash
[lint / typecheck / format]
```

## Structure

```
[tree, one line per directory saying what goes in it]
```

[Anything non-obvious about where new code goes.]

## Conventions

<!-- Only what is NOT self-evident from reading the code, and NOT already
     enforced by a linter or formatter — those are no-ops here. -->

- [naming, error handling, where new modules go, layering rules]

## What breaks things

<!-- The costly-mistake list. This is the section people thank you for. -->

- [migrations that must run in order; a config that must stay in sync with X;
  a generated file that must not be hand-edited; a test that is slow for a
  reason and must not be "optimised"]

## Depth

- [`.agents/adr/`](./.agents/adr/) — why the project is shaped this way
- [`CONTEXT.md`](./CONTEXT.md) — domain vocabulary
- [`STATUS.md`](./STATUS.md) — what is done, what is next

## Before committing

```bash
[the check that must pass]
```

### adr.template.md

# [The decision, stated as a sentence]

<!--
  File as .agents/adr/NNNN-short-slug.md, numbered in order.

  Write one when a decision is EXPENSIVE TO REVERSE and its reasoning is NOT
  OBVIOUS FROM THE CODE. Both conditions: a reversible decision needs no
  record, an obvious one documents itself.

  The title is the decision, not the topic. "Use Postgres rather than
  SQLite for local development", not "Database choice" — a reader scanning
  filenames should get the answer without opening anything.
-->

## Context

[What was true when this was decided. The constraint, the problem, the forces
in tension. Write it so it still makes sense to someone who arrives two years
later and knows none of the surrounding situation.]

## Decision

[What was decided, in plain terms. Present tense: "We store X as Y."]

## Alternatives rejected

<!-- The most valuable section. Rejected options come back — someone proposes
     them again, or an agent notices the obvious gap and helpfully implements
     one. Without the reasons, the same argument runs every six months. -->

**[Alternative]** — [why not. Be specific: "slower" is not a reason,
"adds a network hop on the read path, which is the 100ms budget" is.]

**[Alternative]** — [...]

## Consequences

[What this costs, what it makes harder, what now has to be true. An ADR
listing only benefits is a sales pitch, and a reader who spots that discounts
the whole file.]

## Revisit if

[The condition that would make this decision worth reopening — a scale
threshold, a dependency maturing, a constraint expiring. Constraints have
expiry dates, and naming this one prevents both blind adherence and pointless
re-litigation.]

### STATUS.template.md

# Status

_Last updated: [YYYY-MM-DD]_

<!--
  The file that decides whether the next session starts where this one stopped.
  Everything else describes the project as it IS; this describes where the WORK
  has got to — the thing that otherwise lives only in someone's head.

  Update it as PART of the work, not afterwards.
  Describe the present, and delete freely: git has the history.
  Never invent progress. A scaffold claiming "core implemented" because a
  directory exists poisons trust in the whole layer on day one.
-->

## Where this is

[One paragraph, plain language, written for someone who has never seen this
project. What state is it in?]

## Working

<!-- What actually works right now, with how to see it working. -->

- [thing] — [what it does; the command or URL that demonstrates it]

## In progress

<!-- The highest-value section in the file. Record the half-finished state
     HONESTLY — "the parser handles the first two formats; the third is
     stubbed and returns an empty list, which looks like a bug but isn't yet"
     is the sentence that saves the next session an hour. -->

- [thing] — [how far it got, what is left, and anything half-finished that
  would confuse someone reading the code]

## Next

<!-- Concrete enough that a stranger could start within five minutes.
     "Improve error handling" is not an action. A vague top item is the most
     common reason this file stops being used. -->

1. [the single most useful next action]
2. [...]

## Known problems

<!-- Things that will bite someone. Keep separate from ideas: merging them
     hides the urgent among the optional and nobody triages it. -->

- [problem] — [the impact, and whether it is a deliberate trade or a real bug]

## Ideas and improvements

<!-- Not committed to. Recorded so they are not lost or re-derived. -->

- [idea] — [the one-line reason it might be worth it]

## Decisions not yet in the code

<!-- Agreed but unimplemented. Stops someone "fixing" it back.
     Delete an entry when it lands — the code becomes the record. -->

- [decision] — [what was agreed, and when]
