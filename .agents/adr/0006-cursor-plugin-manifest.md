# Cursor manifest, without a root plugin.json

## Context

The public Cursor marketplace loads two formats. An Agent Plugin is a `plugin.json` at the plugin root and discovers skills only as immediate children of `skills/`. A Cursor plugin is `.cursor-plugin/plugin.json`, and its `skills` field replaces that default scan. This repository has neither file on the commit that restored the repository root as the Claude plugin.

A bare `plugin.json` at the repository root would make OpenAI ignore `.codex-plugin/plugin.json`. Skills are `skills/<process>/<name>/SKILL.md`. Do not add that bare file.

## Decision

Add `.cursor-plugin/plugin.json` at the repository root. Do not add a root `plugin.json`. Do not add `.cursor-plugin/marketplace.json`: this is one plugin, and a marketplace entry would make Cursor look for a second manifest inside `hard-half/`.

`skills` lists the eight process folders under `./skills/`. The Cursor reference scans each given directory one level down for a child that contains `SKILL.md`. A new skill under an existing process folder needs no new line. A new process folder does.

`name` stays `hard-half`. `logo` points at `.claude-plugin/icon.png`, the square icon already in the tree.

## Do not

Add a bare `plugin.json` at the repository root. That file would make OpenAI ignore `.codex-plugin/plugin.json`. Do not flatten the process folders: Claude Code loads the nested skills from the explicit array in `.claude-plugin/plugin.json`.
