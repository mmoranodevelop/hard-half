# One plugin directory, under the directory listing caps

## Context

ADR 0001 kept the repository root as the plugin so the skills tree was reachable as `./skills/...`. A plugin path cannot point above the plugin root, and a path that does installs an empty plugin.

The directory listing for an unverified org scans whatever `source` points at. With `source: "./"` that scan is the whole repository: `AGENTS.md`, `scripts/` (`.py` and `.sh`), font binaries, and every skill file. The listing refuses that shape. The caps are 512 files and 500 KiB of non-image text, and it also refuses `AGENTS.md`, `CLAUDE.md`, `.claude/rules`, `.py`, `.sh`, and `.ttf` inside the scanned directory.

Splitting the catalog into several plugins gets each one under the text cap. That split was tried and closed. The slug `hard-half` is the install contract. A second plugin is a second product.

## Decision

One plugin, in `hard-half/`. The marketplace entry at the repository root points at `./hard-half`. Skills live at `hard-half/skills/<process>/<name>/SKILL.md`. Process folders are the work moments `find-skill` already uses: `understand`, `bet`, `customer`, `deliver`, `govern`, `integrate`, `voice`, `week`. The skill directory name stays the slug.

The directory refused a submission that had `marketplace.json` at the root and `source` `./hard-half`, because that is a marketplace pointing at a nested plugin, and the plugin `name` has to stay the name published at v1.0.0. That name is `hard-half`. There is one `.claude-plugin/plugin.json`, at the repository root, and the marketplace `source` is `./`. Skill paths are `./hard-half/skills/...`. They start with `./` and do not point above the repository. The skill directories stay where they are. There is no second plugin manifest inside `hard-half/`.

`AGENTS.md`, `scripts/`, the ADRs, and `design-source/fonts/` stay outside `hard-half/`. Font files are not part of the installed plugin. The carousel names the families and does not ship the binaries.

Templates that used to sit in `assets/` are in the skill body, or in a reference the body already loads, so the file count can clear 512 without deleting a public slug. Nothing was merged. Neighbouring skills are different artifacts, and gluing them would invent a job none of them owns.

The 500 KiB text cap is not met. The `SKILL.md` bodies alone are past it. Reaching the cap means cutting or deleting public skills. This change does not do that.

## Consequences

- `claude plugin validate . --strict` reads the marketplace. `claude plugin validate hard-half --strict --profile directory` is the listing scan.
- Channel A follows the marketplace `source` and then `hard-half/skills/`. There is no `skills/` directory at the repository root.
- A plugin path still cannot start with `../`. Do not move the skills back above `hard-half/` to "tidy" the root.
- Do not add a second marketplace plugin to get under 500 KiB.

## Do not

Revive a multi-plugin split. Point `source` at `./hard-half` again. That is the marketplace layout the directory refused.
