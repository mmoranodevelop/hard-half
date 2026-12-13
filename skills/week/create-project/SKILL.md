---
name: create-project
description: >-
  Scaffold a brand-new development project: the folder, an architecture that fits
  what is actually being built, and the agent-facing files that let a fresh
  session pick the work up cold. Opens with a short interview — what you are
  building, who runs it, which language, what constraints, and whether you
  already have a plan or spec to attach — then proposes a structure and writes it
  only once you confirm. Produces the source layout, README, LICENSE,
  CONTRIBUTING, .gitignore, and the agentic layer: AGENTS.md, CLAUDE.md, a
  CONTEXT glossary, ADRs, and a living STATUS file recording what is done, what
  is next, and what is deliberately out of scope. Use when the user is starting a
  new project, repo, service, library, CLI, or prototype; asks for a project
  skeleton, boilerplate, starter structure, or to "set this up properly" before
  coding; or wants an existing idea, plan, or spec turned into a real repository.
  NOT for adding a feature, module, or package to a repository that already
  exists — this creates a root, it does not extend one. NOT for writing
  application code or choosing a framework: it produces the structure and the
  documents, then hands over.
license: MIT
---

# Create Project

## What you are actually building

Not a folder. **A project that survives a cold start.**

The test for every file this skill produces: *someone — a person or an agent — opens this repository knowing nothing, and gets productive without asking anyone a question.* That is a checkable standard. "Well organised" is not.

Cold start is the reason the agent-facing layer matters more than the source layout. Directories are easy to fix later; a project whose reasoning was never written down loses it permanently, because the person who held it moves on and the next session starts from zero every time.

Two failures this guards against, and they pull in opposite directions:

- **The bare start** — a folder, a README with the project name in it, and nothing else. Every decision gets re-litigated because none was recorded.
- **The cargo-cult scaffold** — forty files copied from a template, most irrelevant, a CONTRIBUTING.md for a solo prototype nobody will contribute to. Noise costs attention, and a file nobody maintains is worse than a file that does not exist, because it lies with authority.

**Shape follows purpose.** A CLI, a long-lived service, a library, and a weekend prototype want genuinely different trees and different amounts of ceremony. Scale the output to the project.

## The gate

**Write nothing to disk until the user has confirmed the plan.** Interview, propose, wait, then create.

This is not politeness. A scaffold is dozens of files whose structure is expensive to unpick once code sits inside it, and the interview costs a minute against a restructure that costs a day.

Two hard checks before any write:

- **The target path is confirmed as an absolute path**, stated back to the user.
- **The directory does not exist, or exists and is empty.** A non-empty directory means stop and ask — scaffolding over someone's work is unrecoverable in a way nothing else here is.

## The path

### 1. Interview — or read the plan they already have

Ask first: **do you already have a plan, spec, brief, or PRD?**

If yes, read it and **derive the answers from it.** Then confirm only what it left genuinely ambiguous. Re-asking someone questions their own document already answers reads as not having read it, and it is the fastest way to lose their patience.

If no, run the question set. Keep it short — you need enough to choose a shape, not a full specification:

1. **What are you building?** One sentence, in their words.
2. **What kind of thing is it?** CLI · service/API · web app · library · data or ML pipeline · desktop/mobile app · prototype
3. **Who runs it, and where?** Their laptop · a server · a user's machine · CI · a customer's infrastructure
4. **Language and runtime**, plus anything already decided
5. **Solo or a team?** Decides how much collaboration ceremony earns its place
6. **Public or private?** Decides LICENSE and how the README addresses the reader
7. **Anything deliberately out of scope?** The most valuable answer in the set — see step 6

Question rationale and how to handle vague answers: the bundled reference in this skill.

> **Done when:** you can name the project's shape, its language, its audience, and at least one thing it is explicitly not doing.

### 2. Choose the shape

Match the answers to a project shape, then adapt. the bundled reference in this skill holds a tree per shape with the reasoning behind each directory.

Adapt rather than paste. A shape is a starting point that encodes what usually works for that kind of program — where the entry point goes, what gets tested, what belongs at the root. When an answer from step 1 conflicts with the shape, the answer wins, and the conflict is worth an ADR in step 6.

Resist directories with nothing to put in them. An empty `utils/` invites the dumping ground it names; create it when there is a second utility.

> **Done when:** every directory in the proposed tree has a stated purpose and something that will plausibly go in it this week.

### 3. Propose, and wait

Show the user: the absolute target path, the tree, the list of files, and — in one line each — the decisions you made on their behalf.

Then stop and let them answer. The corrections that arrive here are cheap; the same corrections after code exists are not.

> **Done when:** the user has approved the plan, or the revised version of it.

### 4. Create the tree and the machinery

Directories, then the files that make it a working repository: `.gitignore` generated for the actual language and toolchain, `LICENSE` matching the public/private answer, and `git init` with a first commit.

Two things worth doing properly rather than by reflex: the `.gitignore` covers this project's real toolchain rather than a generic list, and the first commit message says what the project is, because it is the first thing a `git log` shows forever.

> **Done when:** the tree exists at the confirmed path, `git status` is clean, and nothing that should be ignored is tracked.

### 5. Write the human-facing files

`README.md` and, when a team or public repo earns it, `CONTRIBUTING.md`.

The README's job is the cold start for a person: what this is, why it exists, how to run it in under a minute, and where the interesting parts live. Lead with what the project *does* — a reader who cannot tell in ten seconds leaves.

Write the run instructions as commands that work today. A README describing a build that does not exist yet is a document that trains people to distrust the repo.

Templates: the README and CONTRIBUTING blocks at the end of the bundled reference in this skill.

> **Done when:** the README states what it is, how to run it, and where to look — and every command in it would actually run.

### 6. Write the agentic layer

The part that makes the project resumable, and the part a generic scaffolder omits. Full spec for each file — what belongs in it, and what emphatically does not — is in the bundled reference in this skill.

| File | Holds | Cold-start question it answers |
|---|---|---|
| `AGENTS.md` | Operating rules: structure, conventions, commands, what breaks things | "How do I work here without breaking something?" |
| `CLAUDE.md` | A short pointer to `AGENTS.md` plus any Claude-specific standing rules | "What must I never forget?" |
| `CONTEXT.md` | The domain glossary — the project's own vocabulary | "What do these words mean here?" |
| `.agents/adr/` | Architecture Decision Records: why the shape is the shape | "Why is it like this — can I change it?" |
| `STATUS.md` | Living memory: done, in progress, next, known problems, ideas | "Where are we, and what do I do next?" |
| `.out-of-scope/` | Deliberate rejections, when there are any | "Was this considered, or forgotten?" |

Two rules that determine whether this layer is worth anything:

**Keep the always-loaded files short.** `AGENTS.md` and `CLAUDE.md` enter context every session, so depth belongs in `.agents/` behind pointers. A 400-line AGENTS.md is a tax on every future session and gets skimmed rather than read.

**Write the first ADR now**, recording the shape chosen in step 2 and why. It costs five minutes at the only moment the reasoning is fresh, and it is the single artifact that stops the structure being "fixed" back later by someone who never learned why. Step 1's out-of-scope answer seeds `.out-of-scope/`.

`STATUS.md` gets the most attention: it is the file that decides whether session two starts where session one stopped. Its structure and the discipline for keeping it honest are in the bundled reference in this skill.

> **Done when:** each file above either exists with real content, or was deliberately skipped for a stated reason — and `AGENTS.md` names the commands to build, test, and run.

### 7. Verify the cold start

Read what you produced as though you had never seen the project.

- Could you run it from the README alone?
- Could you make a change without asking anyone a question?
- Does `STATUS.md` tell you what to do next, concretely enough to start?
- Is anything in there aspirational — describing what the project will be rather than what it is?

That last one is the common failure. Scaffolds inherit vocabulary from templates and end up describing an imaginary mature project: a testing strategy for a repo with no tests, contribution guidelines for a repo with no contributors. **Delete anything not true today.** A file that lies with authority is worse than an absent one.

> **Done when:** every statement in the generated files is true right now, and the next action is written somewhere a stranger would find it.

### 8. Hand over

Tell the user what exists, what you decided for them, and what to do next. Then stop.

This skill produces structure and documents. It does not write application code, choose a framework, or start implementing — those are the next conversation, and running past the handover is how a scaffold quietly becomes an unrequested implementation.

> **Done when:** the user knows the path, the shape, and the first action — and no application code was written.

## Scale the ceremony to the project

The strongest signal of a thoughtless scaffold is uniform output regardless of input.

| | Prototype | Solo, long-lived | Team or public |
|---|---|---|---|
| README, `.gitignore`, `STATUS.md` | ✅ | ✅ | ✅ |
| `AGENTS.md` / `CLAUDE.md` | short | ✅ | ✅ |
| `LICENSE` | if public | ✅ | ✅ |
| `CONTEXT.md` | only with real jargon | ✅ | ✅ |
| ADRs | the first one only | ✅ | ✅ |
| `CONTRIBUTING.md` | ❌ | ❌ | ✅ |
| CI workflow | ❌ | when there are tests | ✅ |

When in doubt, produce less. A missing file gets added the moment it is wanted; an unmaintained one misleads for months.

## Bundled resources

| File | Read it when |
|---|---|
| the bundled reference in this skill | Step 1 — the question set, what each answer decides, handling vague or attached plans |
| the bundled reference in this skill | Step 2 — the tree per project kind, with the reasoning behind each directory |
| the bundled reference in this skill | Step 5 and step 6 — what belongs in each agent file, plus the README, CONTRIBUTING, and agent-file templates at the end |
| the bundled reference in this skill | Step 6 — `STATUS.md` structure and the discipline that keeps it honest |

## Bundled references

These notes ship in this skill so the directory package stays within its file cap.

### agent-files.md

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

### interview.md

# The interview

Step 1. Seven questions, each of which decides something concrete downstream. If an answer decides nothing, it should not be asked — an interview that feels like a form gets abandoned.

**Ask in one batch, not one at a time.** A seven-turn interrogation to create a folder is exhausting and people bail halfway. One message, numbered, with your best guess offered where you have one.

---

## When they already have a plan

Ask this first, before anything else:

> Do you already have a plan, spec, brief, or PRD for this? Point me at it and I'll work from that.

If they do, **read it and derive the answers.** A plan usually settles the shape, the language, the audience, and the constraints. Then confirm only what it genuinely left open:

> I've read the plan. I'm taking it as: a Python CLI, running on developers' laptops, solo project, private for now. It doesn't say anything about how config is loaded — is there a preference, or should I leave that open?

Re-asking questions the document already answers reads as not having read it, and it is the fastest way to lose someone's patience at the very start.

A plan that is genuinely thin is a different situation: say so plainly and ask the missing questions, rather than inventing answers to keep the flow smooth.

---

## The question set

### 1. What are you building? One sentence.

**Decides:** the README's opening line, the first commit message, the project's name.

Take their sentence nearly verbatim. Their phrasing carries the framing they actually hold, and a polished rewrite loses it. If the sentence contains a solution rather than a purpose ("a Redis-backed queue"), ask what it is *for* — the purpose belongs in the README, the mechanism belongs in an ADR.

### 2. What kind of thing is it?

CLI · service/API · web app · library · data or ML pipeline · desktop or mobile app · prototype

**Decides:** the entire tree. This is the highest-leverage answer, and the shape it selects is in `project-shapes.md`.

Offer the list rather than asking open-ended — people describe what their software *does*, not what category it belongs to, and the category is what you need.

**When two apply**, that is information: a library that also ships a CLI is a real and common shape, not an indecision to resolve. Take both.

### 3. Who runs it, and where?

Their laptop · a server they own · an end user's machine · CI · a customer's infrastructure

**Decides:** configuration strategy, secret handling, logging, packaging, and how paranoid the `.gitignore` needs to be.

The answer that changes the most is *a customer's infrastructure* — it pulls in versioning, backwards compatibility, and support concerns that a laptop tool never faces.

### 4. Language and runtime, plus anything already decided.

**Decides:** `.gitignore` contents, the build and test commands recorded in `AGENTS.md`, the tooling files at the root.

Ask what is **already decided** too — a framework chosen, a database mandated, a dependency required. Decisions already made are ADR material, and capturing them now costs nothing while reconstructing them later is guesswork.

If they have no preference and the shape has an obvious default, propose one with a reason rather than making them choose from a list.

### 5. Solo, or a team?

**Decides:** whether `CONTRIBUTING.md` earns its place, how much of `AGENTS.md` covers collaboration, whether CI is worth it now.

A solo project does not need contribution guidelines. Writing them anyway produces a document nobody reads and nobody updates, which is the definition of the cargo-cult scaffold.

### 6. Public, or private?

**Decides:** `LICENSE`, README tone, and whether a compliance pass matters.

If public: which licence, with MIT proposed as the default and one line on what it means. If they are unsure, MIT is the safe answer and a licence change before the first release is trivial.

If private but possibly public later: still add a `LICENSE`, because retro-fitting one across contributors is far harder than choosing now.

### 7. What is this deliberately NOT doing?

**Decides:** the README's scope section, `.out-of-scope/`, and — more than anything else — whether the project stays finishable.

The most valuable answer in the set, and the one nobody volunteers. Ask it directly, because scope creep is a default and an explicit non-goal is the only thing that resists it.

If the answer is "I don't know yet", that itself is worth recording: a project with no stated boundary will grow one by accident.

---

## Handling vague answers

**"I'm not sure yet."** Fine — propose a default with its reasoning and mark it in the first ADR as provisional. A recorded provisional decision beats an unrecorded real one.

**"Just make it good."** They want to skip the interview. Compress to the two questions that cannot be guessed — *what kind of thing* and *what language* — infer the rest, and state your inferences explicitly in step 3 so the corrections come cheap.

**A description that is really three projects.** Say so, and ask which one is being started today. Scaffolding all three produces three half-projects and is the most expensive mistake available at this stage.

**Answers that contradict each other** — a public library that handles customer secrets, say. Name the tension and ask which side wins. It is almost always a real design question surfacing early, which is exactly where you want it.

---

## Done when

You can state, in one breath: the shape, the language, who runs it, whether anyone else will touch it, whether it is public, and one thing it will not do.

If any of those is still missing, the tree you propose next is a guess.

### project-memory.md

# Project memory — `STATUS.md`

The file that decides whether session two starts where session one stopped.

Everything else in the agentic layer describes the project as it *is*. `STATUS.md` describes where the work *has got to*, which is the thing nobody writes down and the thing that is most expensive to reconstruct — it exists only in the head of whoever did the last piece, and it evaporates.

---

## What it must answer

A stranger opens the repository with no other information:

1. What works right now?
2. What is half-built, and how far did it get?
3. What is the next thing to do?
4. What is known-broken or known-ugly, so I don't rediscover it?
5. What has been decided that isn't visible in the code yet?

Answer those five and the file has done its job. Everything beyond them is decoration that will go stale.

---

## The structure

```markdown
# Status

_Last updated: YYYY-MM-DD_

## Where this is

One paragraph. What state the project is in, in plain language. Written for
someone who has never seen it.

## Working

- [thing] — what it does, how to see it working

## In progress

- [thing] — how far it got, what is left, anything half-finished that
  would confuse someone reading the code

## Next

1. [the single most useful next action, concrete enough to start on]
2. ...

## Known problems

- [problem] — the impact, and whether it is a deliberate trade or a real bug

## Ideas and improvements

- [idea] — not committed to, recorded so it isn't lost or re-derived

## Decisions not yet in the code

- [decision] — agreed, not implemented. Prevents someone "fixing" it back.
```

---

## The rules that keep it honest

**Concrete "Next" items.** *"Improve error handling"* is not something anyone can start on. *"Wrap the three `adapters/http.py` calls in the retry decorator already used in `adapters/queue.py`"* is. If the top item is not something a stranger could begin within five minutes, it needs sharpening — a vague next-action is the most common reason the file stops being used.

**Update it as part of the work, not afterwards.** A status file updated at the end of a session is a status file that gets skipped when the session runs long — which is exactly when it mattered most. Make it a standing rule in `CLAUDE.md`, so it is part of the change rather than a chore after it.

**Delete freely.** This file describes the present. A "Working" entry that has been true for six months and is now uncontroversial can go — the file is not a changelog, and length is what makes it stop being read. Git has the history.

**Record the half-finished state, honestly.** The single highest-value entry in the whole file is *"the parser handles the first two formats; the third is stubbed and returns an empty list, which looks like a bug but isn't yet."* That is the sentence that saves the next session an hour of confused debugging, and it is the one people are embarrassed to write.

**Separate "known problem" from "idea".** A problem is something that will bite someone. An idea is something that might be nice. Merging them produces a list where the urgent is hidden among the optional, and nobody triages it.

**Keep "Decisions not yet in the code" short and live.** An entry there is a promise. When it is implemented, delete it — the code is now the record. When it is abandoned, delete it and, if the reasoning is worth keeping, move it to `.out-of-scope/`.

---

## At scaffold time

The file is created almost empty, and that is correct — it should describe reality, and at scaffold time reality is "the structure exists and nothing is built."

```markdown
# Status

_Last updated: 2026-07-25_

## Where this is

Freshly scaffolded. The structure and documentation exist; no application code
has been written yet.

## Working

- Nothing yet — the repository builds and the test command runs against an
  empty suite.

## Next

1. [the first real implementation task, taken from the interview]
2. [the second]

## Decisions not yet in the code

- [anything decided during the interview that the code has yet to reflect]
```

Resist inventing progress. A scaffold that claims "core module implemented" because a directory exists is the aspirational-file failure, and it poisons trust in the whole layer on day one.

---

## Why not just use issues?

Issue trackers hold *tasks*. This file holds *state* — the difference between "here are twelve open tickets" and "here is where the work actually stands and what the half-finished bits look like."

The distinction is sharpest with a coding agent: an agent starting a session reads the repository, not your tracker. `STATUS.md` is in the repository, it is short enough to read entirely, and it is written for someone with no context. A tracker is none of those things.

They coexist fine. When a project has both, `STATUS.md` points at the tracker for the backlog and keeps for itself the two things a tracker holds badly: **what is half-done right now**, and **what to do next**.

### project-shapes.md

# Project shapes

Step 2. One tree per kind of project, with the reasoning behind each directory.

**Adapt, do not paste.** A shape encodes what usually works for that kind of program. When an answer from the interview conflicts with it, the answer wins — and the conflict is worth recording as the first ADR.

**Contents**
- [Rules that apply to every shape](#rules-that-apply-to-every-shape)
- [CLI](#cli) · [Service / API](#service--api) · [Web app](#web-app) · [Library](#library) · [Data / ML pipeline](#data--ml-pipeline) · [Prototype](#prototype)
- [Monorepo](#monorepo)
- [Language conventions](#language-conventions)

---

## Rules that apply to every shape

**Create no directory you cannot fill this week.** An empty `utils/` becomes the dumping ground its name invites. Add it when a second utility exists, and the folder earns its name from real contents.

**The root is prime real estate.** Everything at the root competes for the reader's first ten seconds. Tooling config that a tool insists on living there is unavoidable; everything else earns its place or moves down.

**Separate what you write from what you generate.** Source, build output, and dependencies never share a directory. This is what makes `.gitignore` writable as a short list rather than a running battle.

**Tests mirror source.** Whatever the language convention is — `tests/` alongside, or `_test` files next to the code — apply it consistently from the first file, because retrofitting a test layout is pure friction with no payoff.

---

## CLI

```
project/
├── src/<pkg>/
│   ├── __main__.py / main.go / index.ts   # entry point, thin
│   ├── commands/                          # one file per subcommand
│   └── core/                              # the logic, importable without the CLI
├── tests/
├── docs/                                  # only if flags outgrow --help
├── README.md
└── AGENTS.md, CLAUDE.md, STATUS.md, .agents/
```

**Why the split.** `core/` must be usable without the CLI layer — that is what makes the logic testable without spawning a process and what lets the tool later grow a library or an API surface without a rewrite. Entry points that grew argument parsing *and* business logic together are the single most common reason a CLI is hard to test.

`commands/` pays off from about the third subcommand. Below that it is ceremony.

---

## Service / API

```
project/
├── src/
│   ├── api/            # routes, handlers — HTTP-aware, thin
│   ├── domain/         # business logic, no framework imports
│   ├── adapters/       # database, queues, third-party clients
│   └── config/         # settings, environment loading
├── tests/
│   ├── unit/
│   └── integration/
├── migrations/
├── docker-compose.yml  # local dependencies
├── .env.example        # every variable, no real values
└── README.md, AGENTS.md, CLAUDE.md, CONTEXT.md, STATUS.md, .agents/
```

**Why `domain/` imports no framework.** It is the layer with the longest life. Frameworks get replaced; business rules outlive them. Keeping the dependency arrow pointing inward — `api/` and `adapters/` depend on `domain/`, never the reverse — is what makes that survivable.

**`.env.example` is not optional here.** It is the cold-start contract: it tells a newcomer exactly which variables exist without leaking a single value. Every variable the service reads appears in it, with a comment, and no real secret ever does.

A service earns `CONTEXT.md` more than most shapes, because it usually has domain vocabulary that outsiders read wrongly.

---

## Web app

```
project/
├── src/
│   ├── routes/ or pages/     # follow the framework's convention
│   ├── components/
│   ├── lib/                  # logic that isn't UI
│   └── styles/
├── public/                   # static assets served as-is
├── tests/
└── README.md, AGENTS.md, CLAUDE.md, STATUS.md, .agents/
```

**Follow the framework here rather than imposing a structure.** Web frameworks have strong conventions with real machinery behind them — file-based routing, build-time discovery — and fighting them costs more than any tidiness gained.

`lib/` is the piece people skip: logic that is not UI wants to live outside the component tree, or it becomes untestable without rendering.

---

## Library

```
project/
├── src/<pkg>/
│   └── __init__.py / index.ts / lib.rs   # the public surface, explicit
├── tests/
├── examples/                             # runnable, not snippets
├── docs/
├── CHANGELOG.md
└── README.md, AGENTS.md, CLAUDE.md, CONTEXT.md, STATUS.md, .agents/
```

**The public surface is a design artifact.** One file states what is exported; everything else is internal and free to change. Without that boundary every symbol becomes public by accident, and the first release freezes your entire internal structure into a compatibility promise.

`CHANGELOG.md` from day one, because a library's users experience it as the product. `examples/` holds programs that actually run — an example that has drifted out of date is worse than none, and a runnable one can be tested in CI.

---

## Data / ML pipeline

```
project/
├── src/
│   ├── ingest/ transform/ train/ evaluate/   # stages, in order
│   └── common/
├── notebooks/          # exploration; not the pipeline
├── configs/            # experiment configs, versioned
├── data/               # gitignored, with a README explaining what belongs here
├── models/             # gitignored, or pointers to storage
├── tests/
└── README.md, AGENTS.md, CLAUDE.md, CONTEXT.md, STATUS.md, .agents/
```

**Directories named for pipeline stages** make the data flow legible from the tree alone, which matters more here than anywhere else because the flow *is* the architecture.

**`data/` and `models/` are gitignored but present**, each with a committed README saying what belongs there and where the real artifacts live. An empty ignored directory with no explanation is a trap for the next person, who cannot tell whether the files are missing or elsewhere.

**Notebooks are for exploration, never the pipeline.** They resist review, diff badly, and hide execution order. When a notebook's logic starts to matter, it moves into `src/`. Say this in `AGENTS.md` — it is the single most-violated rule in this shape.

---

## Prototype

```
project/
├── src/
├── README.md         # what it is, how to run it, what it will NOT become
└── STATUS.md
```

**That is the whole thing.** The point of a prototype is answering one question fast, and ceremony is what stops it doing that.

Two files still earn their place. `README.md` records what question this answers and — crucially — states that it is a prototype, so nobody finds it in six months and deploys it. `STATUS.md` holds the finding, which is the actual output; a prototype whose conclusion was never written down was wasted.

Add `AGENTS.md` only if the thing lives longer than expected. If it does, that is the moment to reconsider the shape properly.

---

## Monorepo

Only when packages are genuinely released or deployed independently. Otherwise directories in one project do the same job with a fraction of the tooling.

```
repo/
├── packages/<name>/     # each with its own package manifest and tests
├── shared/              # only what two or more packages actually use
├── tooling/
└── README.md, AGENTS.md, CLAUDE.md, CONTEXT.md, STATUS.md, .agents/
```

`shared/` is where monorepos rot: things land there "in case" another package needs them. The rule that keeps it honest — code moves into `shared/` on the day a *second* consumer appears, not in anticipation of one — belongs in `AGENTS.md`.

---

## Language conventions

Follow the ecosystem rather than imposing a house style. A layout that surprises a newcomer costs more than any consistency it buys.

| Language | Source | Tests | Notes |
|---|---|---|---|
| **Python** | `src/<pkg>/` | `tests/` | `src/` layout prevents importing the uninstalled package by accident |
| **TypeScript / Node** | `src/` | `tests/` or `*.test.ts` beside source | Both conventions are normal; pick one and hold it |
| **Go** | `cmd/<binary>/`, `internal/`, `pkg/` | `*_test.go` beside source | `internal/` is enforced by the compiler — use it for anything not public |
| **Rust** | `src/` | `tests/` for integration, `#[cfg(test)]` inline for units | Cargo's layout is not negotiable |
| **Java / Kotlin** | `src/main/<lang>/` | `src/test/<lang>/` | Build tools assume it |

When the user's toolchain has an official scaffolder — `cargo new`, `npm create`, a framework CLI — **run it and add the agentic layer on top.** It will produce the ecosystem's expected layout more reliably than reconstructing it by hand, and the value this skill adds is the layer that tool does not create.
