#!/usr/bin/env python3
"""Validate the repo against both distribution channels.

Channel A (`npx skills add mmoranodevelop/hard-half`) needs every SKILL.md to carry
`name` and `description` in YAML frontmatter — without them the skill is simply
invisible to the CLI, with no error.

Channel B (Claude Code plugin) needs `.claude-plugin/marketplace.json` at the
repo root and one `.claude-plugin/plugin.json` per directory under `plugins/`.
Skills sit at `plugins/<plugin>/skills/<category>/<name>/SKILL.md` and are
declared in that plugin's `skills` array — the default scan does not reach
into category folders. Each plugin directory is what a directory submission
scans, so it has to stay inside the file-count and text-size caps on its own.

The skills.sh repo page is display-only and reads `skills.sh.json` at the
repo root. Every shipped skill must appear in exactly one grouping.

Stdlib only, so CI needs no dependency install.

Usage:
    python3 scripts/validate_skills.py [--repo-root .]

Exit code 0 = clean, 1 = at least one error.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

from check_work_moments import TABLE_REL, collect_errors

# A skill body longer than this is a signal to move detail into references/.
# Not fatal — the loader has no limit — but long bodies burn context on every
# invocation, which is the actual cost.
BODY_LINE_WARN = 500

# Descriptions do the routing. Anything this short cannot carry
# what-it-does + when-to-use + when-NOT-to-use.
DESCRIPTION_MIN_CHARS = 120

# Hard limit: `description` + `when_to_use` are truncated at 1536 chars combined
# in the skill listing. Truncation is silent and cuts from the end — which is
# where the "NOT for…" clause lives, so what gets lost is exactly the part that
# prevents spurious activation. Treated as an error, not a style warning.
DESCRIPTION_MAX_CHARS = 1536

# Past this, there is little room left to add a `when_to_use` field later.
# Set high enough that a healthy, fully-specified description does not trip it —
# a warning that fires on every run is a warning nobody reads.
DESCRIPTION_WARN_CHARS = 1400

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

# Directory listing caps for a plugin folder. Non-image files share one budget;
# images do not count toward it. A file the listing will not accept fails here
# so the next skill does not silently push a plugin back over the line.
TEXT_CAP = 500 * 1024
FILE_CAP = 512
TEXT_FILE_CAP = 256 * 1024
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
ALLOWED_EXT = IMAGE_EXT | {".md", ".txt", ".json", ".yaml", ".yml"}
FORBIDDEN_NAMES = {"AGENTS.md", "CLAUDE.md", "CLAUDE.local.md"}

# Phrases that indicate the description states its own negative space. A
# description without one of these will over-trigger, which is the fastest way
# to get a skill set uninstalled.
NEGATIVE_SPACE_MARKERS = ("not for", "not a", "don't use", "do not use", "never use", "not when")


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, where: str, msg: str) -> None:
        self.errors.append(f"{where}: {msg}")

    def warn(self, where: str, msg: str) -> None:
        self.warnings.append(f"{where}: {msg}")


def parse_frontmatter(text: str) -> tuple[dict[str, str], int] | tuple[None, int]:
    """Extract a flat YAML frontmatter block.

    Deliberately a minimal parser rather than PyYAML: the frontmatter we care
    about is flat `key: value` with support for `>-`/`|` block scalars, and
    avoiding the dependency keeps CI to a bare `actions/setup-python`.

    Returns (mapping, body_start_line) or (None, 0) when there is no block.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, 0

    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return None, 0

    data: dict[str, str] = {}
    key: str | None = None
    block_lines: list[str] = []
    block_indent: int | None = None

    def flush() -> None:
        nonlocal key, block_lines, block_indent
        if key is not None:
            data[key] = " ".join(l.strip() for l in block_lines if l.strip()).strip()
        key, block_lines, block_indent = None, [], None

    for raw in lines[1:end]:
        if not raw.strip():
            if key is not None and block_indent is not None:
                block_lines.append("")
            continue

        indent = len(raw) - len(raw.lstrip())
        # Continuation of a block scalar or a wrapped value.
        if key is not None and block_indent is not None and indent >= block_indent:
            block_lines.append(raw)
            continue

        m = re.match(r"^([A-Za-z0-9_.-]+):\s*(.*)$", raw)
        if not m:
            continue
        flush()
        key = m.group(1)
        value = m.group(2).strip()
        if value in (">", ">-", "|", "|-", ">+", "|+"):
            block_lines = []
            block_indent = indent + 1
        else:
            block_lines = [value]
            block_indent = indent + 1
    flush()

    return data, end + 1


def strip_quotes(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def skills_anchor(skill_md: Path) -> Path | None:
    """The skills/ directory of the plugin that contains this SKILL.md."""
    for parent in skill_md.parents:
        if parent.name == "skills" and (parent.parent / ".claude-plugin" / "plugin.json").is_file():
            return parent
    return None


def validate_skill(skill_md: Path, repo_root: Path, report: Report, seen: dict[str, Path]) -> None:
    where = str(skill_md.relative_to(repo_root))
    text = skill_md.read_text(encoding="utf-8")
    fm, body_start = parse_frontmatter(text)

    if fm is None:
        report.error(where, "no YAML frontmatter block (file must start with '---')")
        return

    name = strip_quotes(fm.get("name", "")).strip()
    description = strip_quotes(fm.get("description", "")).strip()

    if not name:
        report.error(where, "frontmatter is missing required field 'name'")
    else:
        if not NAME_RE.match(name):
            report.error(where, f"name '{name}' must be lowercase kebab-case")
        dir_name = skill_md.parent.name
        if name != dir_name:
            report.error(
                where,
                f"name '{name}' does not match its directory '{dir_name}' — "
                "the two must agree or invocation paths differ between channels",
            )
        if name in seen:
            report.error(where, f"duplicate skill name '{name}', already used by {seen[name]}")
        else:
            seen[name] = skill_md.relative_to(repo_root)

    if not description:
        report.error(where, "frontmatter is missing required field 'description'")
    else:
        # The listing budget is description + when_to_use combined.
        when_to_use = strip_quotes(fm.get("when_to_use", "")).strip()
        n = len(description) + len(when_to_use)
        budget = "description" if not when_to_use else "description + when_to_use"

        if len(description) < DESCRIPTION_MIN_CHARS:
            report.error(
                where,
                f"description is {len(description)} chars — under {DESCRIPTION_MIN_CHARS} it cannot "
                "state what it does, when to use it, and when NOT to, so routing will be unreliable",
            )
        if n > DESCRIPTION_MAX_CHARS:
            report.error(
                where,
                f"{budget} is {n} chars, over the {DESCRIPTION_MAX_CHARS} listing limit — the "
                "overflow is silently truncated, and the tail is where the 'NOT for…' clause lives",
            )
        elif n > DESCRIPTION_WARN_CHARS:
            report.warn(
                where,
                f"{budget} is {n} of {DESCRIPTION_MAX_CHARS} chars — "
                f"only {DESCRIPTION_MAX_CHARS - n} left before silent truncation",
            )
        low = description.lower()
        if not any(m in low for m in NEGATIVE_SPACE_MARKERS):
            report.warn(
                where,
                "description never says when NOT to use the skill — expect spurious activation",
            )

    # Layout: plugins/<plugin>/skills/<category>/<name>/SKILL.md. Categories are
    # organisational only — the plugin loader does not infer them, which is why
    # every skill has to be declared explicitly in that plugin's plugin.json.
    anchor = skills_anchor(skill_md)
    if anchor is None:
        report.error(
            where,
            "SKILL.md is not inside plugins/<plugin>/skills/ — the directory scan "
            "only sees files inside a plugin directory",
        )
    else:
        rel = skill_md.relative_to(anchor)
        if len(rel.parts) != 3:
            report.error(
                where,
                "must be exactly skills/<category>/<name>/SKILL.md inside the plugin — "
                "the category folder is required so the set stays organised as it grows",
            )

    body_lines = len(text.splitlines()) - body_start
    if body_lines > BODY_LINE_WARN:
        report.warn(
            where,
            f"body is {body_lines} lines (soft limit {BODY_LINE_WARN}) — "
            "move detail into references/ so it loads only when needed",
        )

    # Referenced sibling files must exist, or the skill sends the agent nowhere.
    body = "\n".join(text.splitlines()[body_start:])
    for ref in re.findall(r"(?:references|assets|scripts)/[A-Za-z0-9_./-]+\.[A-Za-z0-9]+", body):
        if not (skill_md.parent / ref).exists():
            report.error(where, f"references a bundled file that does not exist: {ref}")

    # Cross-harness metadata. Channel A installs into Codex and other
    # Agent-Skills harnesses too; without this the skill appears there as a bare
    # slug with no description.
    openai_yaml = skill_md.parent / "agents" / "openai.yaml"
    if not openai_yaml.exists():
        report.warn(
            where,
            "no agents/openai.yaml — the skill will show in Codex with no display name "
            "or short description",
        )
    else:
        yaml_text = openai_yaml.read_text(encoding="utf-8")
        for required in ("display_name", "short_description"):
            if required not in yaml_text:
                report.warn(f"{where} (agents/openai.yaml)", f"missing interface.{required}")

        # Not checked here: that `disable-model-invocation` in SKILL.md agrees
        # with `policy.allow_implicit_invocation` in this file. Keeping the two
        # in sync is a documented rule (.agents/invocation.md), enforced by
        # review rather than by CI.


def load_json(path: Path, report: Report) -> dict | None:
    where = path.name
    if not path.exists():
        report.error(where, f"missing required file at {path}")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        report.error(where, f"invalid JSON: {exc}")
        return None


# Categories deliberately excluded from the plugin: kept in the repo for channel A
# and for history, but not shipped in the managed bundle.
UNSHIPPED_CATEGORIES = {"deprecated", "wip", "draft"}


def validate_skill_declarations(
    plugin_root: Path, plugin: dict, report: Report, skill_names: dict[str, Path], repo_root: Path
) -> None:
    """Every skill in this plugin must be listed in its plugin.json `skills` array.

    Skills live at skills/<category>/<name>/ inside the plugin directory. The
    default scan looks one level down, finds the category folder, and stops.
    The explicit array is what loads them. A missing entry installs cleanly and
    is simply absent, with no error anywhere.
    """
    label = plugin.get("name") or plugin_root.name
    declared_raw = plugin.get("skills", [])
    if isinstance(declared_raw, str):
        declared_raw = [declared_raw]

    declared: set[Path] = set()
    for entry in declared_raw:
        if not isinstance(entry, str):
            report.error(label, f"skills entry is not a string: {entry!r}")
            continue
        if not entry.startswith("./"):
            report.error(label, f"skills path '{entry}' must start with './'")
            continue
        if ".." in Path(entry).parts:
            report.error(label, f"skills path '{entry}' must stay inside the plugin")
            continue
        target = plugin_root / entry
        if not target.exists():
            report.error(label, f"skills path '{entry}' does not exist")
            continue
        if not (target / "SKILL.md").exists():
            report.error(label, f"skills path '{entry}' contains no SKILL.md")
            continue
        declared.add(target.resolve())

    for name, skill_md_rel in sorted(skill_names.items()):
        skill_md = (repo_root / skill_md_rel).resolve()
        if not skill_md.is_relative_to(plugin_root):
            continue
        skill_dir = skill_md.parent.resolve()
        if skill_dir in declared:
            continue
        category = skill_md.parent.parent.name
        rel_path = "./" + skill_dir.relative_to(plugin_root).as_posix()
        if category in UNSHIPPED_CATEGORIES:
            report.warn(
                label,
                f"skill '{name}' is in '{category}/' and not shipped in the plugin — "
                "intentional, but it is invisible to channel B users",
            )
        else:
            report.error(
                label,
                f"skill '{name}' is not declared in the 'skills' array — it will be "
                f"silently missing for every plugin user. Add \"{rel_path}\"",
            )


def validate_directory_budget(plugin_root: Path, report: Report) -> None:
    """Fail when a plugin folder would be refused as a directory submission."""
    label = plugin_root.name
    files = [path for path in plugin_root.rglob("*") if path.is_file()]
    if len(files) > FILE_CAP:
        report.error(label, f"{len(files)} files — the directory cap is {FILE_CAP}")
    text = 0
    for path in files:
        rel = path.relative_to(plugin_root)
        if path.name in FORBIDDEN_NAMES:
            report.error(label, f"{rel.as_posix()} cannot ship inside the plugin")
        if ".claude" in rel.parts:
            index = rel.parts.index(".claude")
            if index + 1 < len(rel.parts) and rel.parts[index + 1] == "rules":
                report.error(label, f"{rel.as_posix()} is a rules file the directory will not accept")
        suffix = path.suffix.lower()
        if suffix not in ALLOWED_EXT:
            report.error(label, f"file type not allowed in the plugin: {rel.as_posix()}")
            continue
        if suffix in IMAGE_EXT:
            continue
        size = path.stat().st_size
        text += size
        if size > TEXT_FILE_CAP:
            report.error(
                label,
                f"{rel.as_posix()} is {size} bytes — a text file must stay under {TEXT_FILE_CAP}",
            )
    if text > TEXT_CAP:
        report.error(
            label,
            f"non-image files total {text} bytes — the directory cap is {TEXT_CAP}",
        )


def validate_e2e_coverage(repo_root: Path, report: Report, skill_names: dict[str, Path]) -> None:
    """Warn when a skill has no section in the E2E prompt library.

    `local-testing-scripts.md` is gitignored, so CI never has it — the check is
    a local-workflow nudge, not a repo-integrity rule, and is suppressed under
    CI so it cannot become noise that trains people to ignore warnings.

    The maintenance rule itself lives in AGENTS.md, which is committed, so any
    agent in any session can rebuild the file from scratch.
    """
    if os.environ.get("CI"):
        return

    library = repo_root / "local-testing-scripts.md"
    if not library.exists():
        report.warn(
            "local-testing-scripts.md",
            f"missing — {len(skill_names)} skill(s) have no E2E prompts. "
            "See AGENTS.md 'Maintenance of the E2E tests' for the template",
        )
        return

    text = library.read_text(encoding="utf-8")
    for name in sorted(skill_names):
        if f"`{name}`" not in text:
            report.warn(
                "local-testing-scripts.md",
                f"no section for skill '{name}' — add its must-fire prompts, "
                "near-misses, and output checks",
            )


def validate_skills_sh(repo_root: Path, report: Report, skill_names: dict[str, Path]) -> None:
    """skills.sh.json groups the repo page on skills.sh. Display only.

    It does not change CLI installs or SKILL.md contents. Without it, the
    page falls back to an installs-sorted dump — unreadable at this catalog
    size. skills.sh ignores unknown slugs and parks unlisted ones in
    "Other skills"; both are treated as errors so the page stays curated.
    """
    data = load_json(repo_root / "skills.sh.json", report)
    if data is None:
        return

    groupings = data.get("groupings")
    if not isinstance(groupings, list) or not groupings:
        report.error("skills.sh.json", "'groupings' must be a non-empty array")
        return

    not_grouped = data.get("notGrouped", "bottom")
    if not_grouped not in ("top", "bottom"):
        report.error(
            "skills.sh.json",
            f"notGrouped must be 'top' or 'bottom', got {not_grouped!r}",
        )

    if len(groupings) > 50:
        report.warn("skills.sh.json", f"{len(groupings)} groups — skills.sh only uses the first 50")

    shipped = {
        name
        for name, rel in skill_names.items()
        if len(rel.parts) > 1 and rel.parts[1] not in UNSHIPPED_CATEGORIES
    }

    listed: dict[str, str] = {}
    for i, group in enumerate(groupings):
        label = f"skills.sh.json[{i}]"
        if not isinstance(group, dict):
            report.error(label, "group must be an object")
            continue
        title = group.get("title")
        if not isinstance(title, str) or not title.strip():
            report.error(label, "group needs a non-empty title")
            title = f"group-{i}"
        description = group.get("description")
        if description is not None and (
            not isinstance(description, str) or len(description) > 500
        ):
            report.error(label, "description must be a string of at most 500 characters")
        skills = group.get("skills")
        if not isinstance(skills, list) or not skills:
            report.error(label, "group needs a non-empty skills array")
            continue
        if len(skills) > 500:
            report.warn(label, f"{len(skills)} skills — skills.sh only uses the first 500")
        for slug in skills:
            if not isinstance(slug, str) or not slug.strip():
                report.error(label, f"invalid skill slug: {slug!r}")
                continue
            key = slug.strip().lower().replace(" ", "-").replace("_", "-")
            if key in listed:
                report.error(
                    label,
                    f"skill '{slug}' is already in '{listed[key]}' — first group wins on skills.sh",
                )
                continue
            listed[key] = title
            if key not in shipped:
                report.error(label, f"skill '{slug}' is not a shipped skill in this repo")

    for name in sorted(shipped):
        if name not in listed:
            report.error(
                "skills.sh.json",
                f"shipped skill '{name}' is not in any grouping — it will appear under Other skills",
            )


def validate_manifests(repo_root: Path, report: Report, skill_names: dict[str, Path]) -> None:
    market = load_json(repo_root / ".claude-plugin" / "marketplace.json", report)
    if market is None:
        return

    for field in ("name", "owner", "plugins"):
        if field not in market:
            report.error("marketplace.json", f"missing required field '{field}'")
    if isinstance(market.get("owner"), dict) and "name" not in market["owner"]:
        report.error("marketplace.json", "owner.name is required")
    name = market.get("name", "")
    if name and not NAME_RE.match(name):
        report.error("marketplace.json", f"marketplace name '{name}' must be kebab-case")

    codex_path = repo_root / ".codex-plugin" / "plugin.json"
    codex = load_json(codex_path, report) if codex_path.is_file() else None
    if codex is not None and codex.get("version") != market.get("version"):
        report.error(
            "manifests",
            "'.codex-plugin/plugin.json' version and marketplace.json version differ",
        )
    if isinstance(codex, dict):
        skills = codex.get("skills")
        if isinstance(skills, str) and not (repo_root / skills).is_dir():
            report.error(".codex-plugin/plugin.json", f"skills path '{skills}' does not exist")

    covered: list[Path] = []
    listed: set[str] = set()
    for entry in market.get("plugins", []):
        label = f"marketplace.json[{entry.get('name', '?')}]"
        if "name" not in entry:
            report.error(label, "plugin entry missing 'name'")
        if "source" not in entry:
            report.error(label, "plugin entry missing 'source'")
            continue
        source = entry.get("source")
        if not isinstance(source, str):
            report.error(label, "source must be a relative path string")
            continue
        if not source.startswith("./"):
            report.error(label, f"relative source '{source}' must start with './'")
            continue
        if ".." in Path(source).parts:
            report.error(label, f"source '{source}' must not climb out of the repository")
            continue
        plugin_root = (repo_root / source).resolve()
        if not plugin_root.is_dir():
            report.error(label, f"source path '{source}' does not exist")
            continue
        if plugin_root.name != entry.get("name"):
            report.error(label, "directory name and plugin name differ")
        manifest_path = plugin_root / ".claude-plugin" / "plugin.json"
        plugin = load_json(manifest_path, report)
        if plugin is None:
            continue
        pname = plugin.get("name", "")
        if pname and not NAME_RE.match(pname):
            report.error(label, f"plugin name '{pname}' must be kebab-case")
        if pname != entry.get("name"):
            report.error(
                label,
                f"plugin.json name '{pname}' is not the marketplace entry '{entry.get('name')}'",
            )
        if pname in listed:
            report.error(label, f"plugin name '{pname}' is listed more than once")
        listed.add(pname)
        for shared in ("version", "description"):
            a, b = entry.get(shared), plugin.get(shared)
            if a and b and a != b:
                report.warn(label, f"'{shared}' differs between marketplace.json and plugin.json")
        nested = plugin_root / ".codex-plugin" / "plugin.json"
        if nested.is_file():
            nested_data = load_json(nested, report)
            if nested_data is not None:
                if nested_data.get("version") != plugin.get("version"):
                    report.error(label, "codex version differs from plugin.json")
                if nested_data.get("name") != pname:
                    report.error(label, "codex name differs from plugin.json")
                if nested_data.get("skills") != "./skills/":
                    report.error(label, "codex skills path must be './skills/'")
                if nested_data.get("description") != plugin.get("description"):
                    report.warn(label, "description differs between codex and plugin.json")
        validate_skill_declarations(plugin_root, plugin, report, skill_names, repo_root)
        validate_directory_budget(plugin_root, report)
        covered.append(plugin_root)

    for skill_name, skill_md_rel in sorted(skill_names.items()):
        skill_md = (repo_root / skill_md_rel).resolve()
        if any(skill_md.is_relative_to(plugin_root) for plugin_root in covered):
            continue
        report.error(
            skill_name,
            "skill is not inside a plugin directory listed in marketplace.json",
        )

    if not skill_names:
        report.error("plugins/", "no skills found — both channels would install an empty catalog")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", default=".", help="repository root (default: cwd)")
    args = parser.parse_args()

    repo_root = Path(args.repo_root).resolve()
    report = Report()
    seen: dict[str, Path] = {}

    skill_files = sorted(repo_root.glob("plugins/*/skills/**/SKILL.md"))
    for skill_md in skill_files:
        validate_skill(skill_md, repo_root, report, seen)

    validate_manifests(repo_root, report, seen)
    validate_skills_sh(repo_root, report, seen)
    validate_e2e_coverage(repo_root, report, seen)
    for msg in collect_errors(repo_root):
        report.error(TABLE_REL.as_posix(), msg)

    print(f"Validated {len(skill_files)} skill(s) in {repo_root}")
    for name in sorted(seen):
        print(f"  - {name}")

    if report.warnings:
        print(f"\n{len(report.warnings)} warning(s):")
        for w in report.warnings:
            print(f"  ! {w}")

    if report.errors:
        print(f"\n{len(report.errors)} error(s):")
        for e in report.errors:
            print(f"  x {e}")
        return 1

    print("\nOK — valid for both distribution channels.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
