#!/usr/bin/env python3

from __future__ import annotations

import argparse
import sys
import tempfile
from pathlib import Path

TABLE_REL = Path("skills/productivity/find-skill/references/work-moments.md")
HEADER = ("Moment", "Step", "Slug", "Folder")
UNSHIPPED = {"deprecated", "wip", "draft"}


def shipped_on_disk(repo_root: Path) -> dict[str, str]:
    found: dict[str, str] = {}
    skills = repo_root / "skills"
    if not skills.is_dir():
        return found
    for skill_md in sorted(skills.glob("*/*/SKILL.md")):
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


def collect_errors(repo_root: Path) -> list[str]:
    table = repo_root / TABLE_REL
    if not table.is_file():
        return [f"missing {TABLE_REL.as_posix()}"]
    rows, errors = parse_table(table.read_text(encoding="utf-8"))
    errors.extend(compare(rows, shipped_on_disk(repo_root)))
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
    args = parser.parse_args()
    if args.self_test:
        return self_test()

    repo_root = Path(args.repo_root).resolve()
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
        f"{len(steps)} steps, every folder matches disk."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
