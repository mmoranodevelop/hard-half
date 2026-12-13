# One plugin directory, under the directory listing caps

> The nested `hard-half/` plugin was rejected. Skills are `skills/<process>/<name>/SKILL.md` at the repository root. There is one `.claude-plugin/`, also at the repository root, and marketplace `source` is `./`. A nested-only plugin made the directory call the folder a marketplace and the submit search hung. Do not flatten `skills/<name>/` and do not add a second `.claude-plugin`. A file named `AGENTS.md`, and any `.py` or `.sh` file, is refused in this tree. Contributor rules are `maintainer/repo-rules.md`. Program files are not in this tree: the directory could not inventory them.

## Context

ADR 0001 kept the repository root as the plugin so the skills tree was reachable as `./skills/...`. A plugin path cannot point above the plugin root, and a path that does installs an empty plugin.

The directory listing for an unverified org scans whatever `source` points at. With `source: "./"` that scan is the whole repository: `AGENTS.md`, `scripts/` (`.py` and `.sh`), font binaries, and every skill file. The listing refuses that shape. The caps are 512 files and 500 KiB of non-image text, and it also refuses `AGENTS.md`, `CLAUDE.md`, `.claude/rules`, `.py`, `.sh`, and `.ttf` inside the scanned directory.

Splitting the catalog into several plugins gets each one under the text cap. That split was tried and closed. The slug `hard-half` is the install contract. A second plugin is a second product.

## Decision

One plugin, name `hard-half`, at the repository root. Marketplace `source` is `./`. There is one `.claude-plugin/plugin.json`, next to `marketplace.json`. Skills live at `skills/<process>/<name>/SKILL.md`. The processes are `understand`, `bet`, `customer`, `deliver`, `govern`, `integrate`, `voice`, and `week`. Each skill's path is in the `skills` array, for example `./skills/understand/first-principles`.

A nested plugin folder with `source` `./hard-half` made the directory say the submitted folder was a marketplace, and the submit search hung. Do not put the plugin manifest back inside `hard-half/`.

`design-source/fonts/` stays out of the skill tree. The carousel names the families and does not ship the binaries.

Templates that used to sit in `assets/` are in the skill body, or in a reference the body already loads, so the file count can clear 512 without deleting a public slug. Nothing was merged. Neighbouring skills are different artifacts, and gluing them would invent a job none of them owns.

The 500 KiB text cap is not met. The `SKILL.md` bodies alone are past it. Reaching the cap means cutting or deleting public skills. This change does not do that.

## Consequences

- `claude plugin validate . --strict` reads the marketplace at the repository root.
- Channel A reads `skills/` at the repository root. The process folders are the immediate children.
- A plugin path still cannot start with `../`.
- Do not add a second marketplace plugin to get under 500 KiB.
- Do not flatten to `skills/<name>/`. The explicit array is what loads the nested skills.

## Do not

Revive a multi-plugin split. Point `source` at `./hard-half` again. That is the marketplace layout the directory refused.
