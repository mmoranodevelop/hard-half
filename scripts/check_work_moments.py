#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

TABLE_REL = Path("hard-half/skills/find-skill/references/work-moments.md")
SKILLS_SH_REL = Path("skills.sh.json")
HEADER = ("Moment", "Step", "Slug", "Folder")
UNSHIPPED = {"deprecated", "wip", "draft"}


def skills_root(repo_root: Path) -> Path:
    nested = repo_root / "hard-half" / "skills"
    # The moment table lives under this tree, so the directory can exist in a
    # fixture before any skill does. Only treat it as the catalog when a skill
    # is actually there.
    if any(nested.glob("*/SKILL.md")) or any(nested.glob("*/*/SKILL.md")):
        return nested
    return repo_root / "skills"


def shipped_on_disk(repo_root: Path) -> dict[str, str]:
    found: dict[str, str] = {}
    skills = skills_root(repo_root)
    if not skills.is_dir():
        return found
    discovered = sorted(skills.glob("*/SKILL.md"))
    if not discovered:
        discovered = sorted(skills.glob("*/*/SKILL.md"))
    for skill_md in discovered:
        category = skill_md.parent.parent.name
        if category in UNSHIPPED:
            continue
        found[skill_md.parent.name] = category
    return found


def parse_table(text: str) -> tuple[list[tuple[int, str, str, str, str]], list[str]]:
    rows: list[tuple[int, str, str, str, str]] = []
    errors: list[str] = []
    seen_header = False
    for lineno, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) != 4:
            errors.append(f"line {lineno}: expected 4 cells, found {len(cells)}")
            continue
        if not seen_header:
            if tuple(cells) != HEADER:
                errors.append(
                    f"line {lineno}: header must be {' | '.join(HEADER)!r}"
                )
            seen_header = True
            continue
        if all(cell.replace(":", "").replace("-", "").strip() == "" for cell in cells):
            continue
        moment, step, slug, folder = cells
        slug = slug.strip("`").strip()
        if not (moment and step and slug and folder):
            errors.append(f"line {lineno}: a cell is empty")
            continue
        rows.append((lineno, moment, step, slug, folder))
    if not seen_header:
        errors.append("table header is missing")
    return rows, errors


def compare(
    rows: list[tuple[int, str, str, str, str]],
    disk: dict[str, str],
) -> list[str]:
    errors: list[str] = []
    seen: dict[str, int] = {}

    for lineno, _moment, _step, slug, folder in rows:
        if slug in seen:
            errors.append(
                f"line {lineno}: slug {slug!r} is repeated (first at line {seen[slug]})"
            )
        else:
            seen[slug] = lineno

        actual = disk.get(slug)
        if actual is None:
            errors.append(f"line {lineno}: slug {slug!r} is not a shipped skill")
        elif actual != folder:
            errors.append(
                f"line {lineno}: slug {slug!r} is in {actual!r} on disk, table says {folder!r}"
            )

    for slug in sorted(set(disk) - set(seen)):
        errors.append(f"shipped skill {slug!r} has no row")

    return errors


def steps_in_order(rows: list[tuple[int, str, str, str, str]]) -> list[tuple[str, str, list[str]]]:
    order: list[tuple[str, str]] = []
    slugs: dict[tuple[str, str], list[str]] = {}
    for _lineno, moment, step, slug, _folder in rows:
        key = (moment, step)
        if key not in slugs:
            order.append(key)
            slugs[key] = []
        slugs[key].append(slug)
    return [(moment, step, slugs[(moment, step)]) for moment, step in order]


def check_group_alignment(
    expected: list[tuple[str, str, list[str]]],
    groupings: list,
) -> list[str]:
    errors: list[str] = []
    if len(groupings) != len(expected):
        errors.append(
            f"skills.sh.json has {len(groupings)} groups, the table has {len(expected)} steps"
        )
    for index, item in enumerate(expected):
        moment, step, slugs = item
        if index >= len(groupings):
            errors.append(f"skills.sh.json is missing the step {step!r} ({moment})")
            continue
        group = groupings[index]
        if not isinstance(group, dict):
            errors.append(f"skills.sh.json[{index}] is not an object")
            continue
        title = group.get("title")
        if title != step:
            errors.append(
                f"skills.sh.json[{index}] title {title!r} is not the step {step!r}"
            )
        got = group.get("skills")
        if got != slugs:
            errors.append(
                f"skills.sh.json[{index}] {step!r} skills do not match the table"
            )
    return errors


def check_skills_sh(repo_root: Path, rows: list[tuple[int, str, str, str, str]]) -> list[str]:
    path = repo_root / SKILLS_SH_REL
    if not path.is_file():
        return [f"missing {SKILLS_SH_REL.as_posix()}"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"{SKILLS_SH_REL.as_posix()} is not valid JSON: {exc}"]
    groupings = data.get("groupings")
    if not isinstance(groupings, list):
        return [f"{SKILLS_SH_REL.as_posix()} has no groupings array"]
    return check_group_alignment(steps_in_order(rows), groupings)


def write_skills_sh(repo_root: Path, rows: list[tuple[int, str, str, str, str]]) -> None:
    path = repo_root / SKILLS_SH_REL
    data = json.loads(path.read_text(encoding="utf-8"))
    data["groupings"] = [
        {"title": step, "description": moment, "skills": slugs}
        for moment, step, slugs in steps_in_order(rows)
    ]
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def collect_errors(repo_root: Path) -> list[str]:
    table = repo_root / TABLE_REL
    if not table.is_file():
        return [f"missing {TABLE_REL.as_posix()}"]
    rows, errors = parse_table(table.read_text(encoding="utf-8"))
    errors.extend(compare(rows, shipped_on_disk(repo_root)))
    errors.extend(check_skills_sh(repo_root, rows))
    return errors


def _write_skill(root: Path, folder: str, slug: str) -> None:
    skill = root / "skills" / folder / slug
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text(f"---\nname: {slug}\n---\n", encoding="utf-8")


def _write_table(root: Path, body: str) -> None:
    path = root / TABLE_REL
    path.parent.mkdir(parents=True)
    path.write_text(body, encoding="utf-8")


def self_test() -> int:
    header = "| Moment | Step | Slug | Folder |\n| --- | --- | --- | --- |\n"
    failures: list[str] = []

    def expect(label: str, errors: list[str], needle: str) -> None:
        if not any(needle in error for error in errors):
            failures.append(f"{label}: expected an error containing {needle!r}, got {errors!r}")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _write_skill(root, "problem-solving", "alpha")
        _write_skill(root, "problem-solving", "beta")
        disk = shipped_on_disk(root)

        ok_rows, parse_errors = parse_table(
            header
            + "| Understand | Stuck | alpha | problem-solving |\n"
            + "| Understand | Stuck | beta | problem-solving |\n"
        )
        ok_errors = parse_errors + compare(ok_rows, disk)
        if ok_errors:
            failures.append(f"pass case: {ok_errors!r}")

        missing_rows, _ = parse_table(
            header + "| Understand | Stuck | alpha | problem-solving |\n"
        )
        expect("missing", compare(missing_rows, disk), "beta")

        dup_rows, _ = parse_table(
            header
            + "| Understand | Stuck | alpha | problem-solving |\n"
            + "| Understand | Stuck | alpha | problem-solving |\n"
            + "| Understand | Stuck | beta | problem-solving |\n"
        )
        expect("duplicate", compare(dup_rows, disk), "repeated")

        wrong_rows, _ = parse_table(
            header
            + "| Understand | Stuck | alpha | comms |\n"
            + "| Understand | Stuck | beta | problem-solving |\n"
        )
        expect("folder", compare(wrong_rows, disk), "comms")

        _write_table(root, header + "| Understand | Stuck | alpha | problem-solving |\n")
        expect("file", collect_errors(root), "beta")

        aligned = check_group_alignment(
            [("Understand", "Stuck", ["alpha", "beta"])],
            [{"title": "Stuck", "skills": ["alpha", "beta"]}],
        )
        if aligned:
            failures.append(f"group pass: {aligned!r}")
        expect(
            "group title",
            check_group_alignment(
                [("Understand", "Stuck", ["alpha", "beta"])],
                [{"title": "Other", "skills": ["alpha", "beta"]}],
            ),
            "Stuck",
        )
        expect(
            "group slugs",
            check_group_alignment(
                [("Understand", "Stuck", ["alpha", "beta"])],
                [{"title": "Stuck", "skills": ["beta", "alpha"]}],
            ),
            "do not match",
        )

    if failures:
        print("self-test failed:")
        for failure in failures:
            print(f"  x {failure}")
        return 1
    print("self-test OK")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check work-moments.md against the shipped skills on disk."
    )
    parser.add_argument("--repo-root", default=".", help="repository root (default: cwd)")
    parser.add_argument("--self-test", action="store_true", help="run the failure fixtures and exit")
    parser.add_argument(
        "--write-skills-sh",
        action="store_true",
        help="rewrite skills.sh.json groupings from the moment table",
    )
    args = parser.parse_args()
    if args.self_test:
        return self_test()

    repo_root = Path(args.repo_root).resolve()
    if args.write_skills_sh:
        rows, parse_errors = parse_table((repo_root / TABLE_REL).read_text(encoding="utf-8"))
        if parse_errors:
            for error in parse_errors:
                print(f"  x {error}")
            return 1
        write_skills_sh(repo_root, rows)
    errors = collect_errors(repo_root)
    if errors:
        print(f"{len(errors)} error(s) in {TABLE_REL.as_posix()}:")
        for error in errors:
            print(f"  x {error}")
        return 1
    disk = shipped_on_disk(repo_root)
    rows, _ = parse_table((repo_root / TABLE_REL).read_text(encoding="utf-8"))
    moments = {moment for _, moment, _, _, _ in rows}
    steps = {(moment, step) for _, moment, step, _, _ in rows}
    print(
        f"OK — {len(disk)} shipped skill(s), {len(moments)} moments, "
        f"{len(steps)} steps, every folder matches disk, skills.sh.json matches the steps."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
