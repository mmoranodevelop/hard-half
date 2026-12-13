# Cursor manifest, without a root plugin.json

## Context

The public Cursor marketplace loads two formats. An Agent Plugin is a `plugin.json` at the plugin root and discovers skills only as immediate children of `skills/`. A Cursor plugin is `.cursor-plugin/plugin.json`, and its `skills` field replaces that default scan. This repository has neither file on the commit that restored the repository root as the Claude plugin.

A root `plugin.json` would also be an OpenAI portable manifest. When that file is present, OpenAI ignores `.codex-plugin/plugin.json` and discovers skills only from a root `skills/` directory. This repository has no such directory. The skills stay at `hard-half/skills/<process>/<name>/SKILL.md`.

## Decision

Add `.cursor-plugin/plugin.json` at the repository root. Do not add a root `plugin.json`. Do not add `.cursor-plugin/marketplace.json`: this is one plugin, and a marketplace entry would make Cursor look for a second manifest inside `hard-half/`.

`skills` is `./hard-half/skills`. Each skill directory is an immediate child of that folder and contains `SKILL.md`. A new skill needs no new line.

`name` stays `hard-half`. `logo` points at `.claude-plugin/icon.png`, the square icon already in the tree.

## Do not

Add a root `plugin.json`. That file would make OpenAI ignore `.codex-plugin/plugin.json`. Do not put process folders back under `skills/`: OpenAI rejects a nested skill (`skill_manifest_nested`).
