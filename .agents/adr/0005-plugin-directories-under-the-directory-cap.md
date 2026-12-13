# Each Claude plugin is a directory under `plugins/`, and the catalog is several of them

## Context

Channel B submits a plugin folder. With `source: "./"` that folder was the repository, so the listing scanned `AGENTS.md`, `scripts/`, font binaries, and every skill. Two caps make that folder impossible to list:

- 512 files in the plugin directory.
- 500 KiB of non-image text, shared by every markdown, JSON, and YAML file. Images do not count.
- A text file over 256 KiB, and a file that is not markdown, text, JSON, YAML, or a PNG, JPEG, GIF, WebP, or ICO image, cannot ship. `AGENTS.md`, `CLAUDE.md`, `.py`, `.sh`, and `.ttf` are named outright.

The skill tree alone is past both caps. The listing's own remedy is to put the plugin in a subfolder when the repository needs the other files, and to split into smaller plugins when one folder cannot hold the text.

[ADR 0001](0001-repo-root-is-the-plugin.md) rejected `plugins/hard-half/` because the skills stayed *above* that directory, and a plugin path cannot climb out of itself. That failure mode is unchanged.

## Decision

Keep one copy of each skill. Put it *inside* the plugin that ships it:

```
.claude-plugin/marketplace.json          # catalog only; no plugin.json here
plugins/<plugin>/.claude-plugin/plugin.json
plugins/<plugin>/skills/<category>/<name>/SKILL.md
scripts/                                 # repo tooling, outside every plugin
AGENTS.md                                # contributor rules, outside every plugin
design-source/fonts/                     # font binaries, outside every plugin
```

`plugin.json` paths stay `./skills/...`, relative to that plugin directory. The marketplace `source` is `./plugins/<name>`. The slug `hard-half` and the marketplace slug `hard-half` are unchanged. Sibling plugins are `hard-half-delivery`, `hard-half-management`, `hard-half-commercial`, `hard-half-comms`, and `hard-half-mergers`.

A markdown link to a skill in another plugin is the skill's name, not a relative path. The installed plugin does not contain the other plugin's files. Links inside the same plugin stay relative, because those files are there.

`validate_skills.py` fails the build when a plugin directory exceeds either cap or contains a file the listing will not accept.

## Consequences

- Channel A still discovers every skill: the marketplace source directories each contain a `skills/` tree, which the CLI walks.
- Claude Code invocation is `/<plugin>:<skill>`. `find-skill` stays `/hard-half:find-skill`. A skill that moved plugins changed namespace. That is the cost of fitting the catalog under the caps.
- Adding a skill is still "declare its path", and the path is declared in the plugin that holds its category. If that plugin is near the cap, the skill needs another plugin directory rather than a bigger folder.
- Do not copy the tree to keep a root `skills/` in sync. Two copies will drift. Do not put `AGENTS.md` or `scripts/` back inside a plugin to make the root tidy.

## Do not

Point `source` back at `./`. The listing will scan the repository again, and the version will be refused.
