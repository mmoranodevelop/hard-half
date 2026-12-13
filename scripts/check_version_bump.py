#!/usr/bin/env python3
"""Fail a pull request that changes a plugin without bumping its version.

Channel B shows users an update only when that plugin's version string
changes. The marketplace version and the root Codex manifest move with any
plugin change, because they are the catalog the install resolves.

BASE is the pull request's base SHA. Exit 0 when nothing relevant changed,
or when every changed manifest's version differs from the base.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path


def show(base: str, path: str) -> str | None:
    result = subprocess.run(
        ["git", "show", f"{base}:{path}"],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        return None
    return result.stdout


def changed(base: str, path: str) -> bool:
    result = subprocess.run(["git", "diff", "--quiet", base, "HEAD", "--", path])
    return result.returncode != 0


def version_of(text: str | None) -> str:
    if text is None:
        return ""
    return json.loads(text).get("version", "")


def main() -> int:
    base = os.environ.get("BASE", "").strip()
    if not base:
        print("BASE is not set", file=sys.stderr)
        return 1

    watched = ("plugins/", ".claude-plugin/", ".codex-plugin/", ".agents/plugins/")
    if not any(changed(base, path) for path in watched):
        print("No skill or manifest changes — version bump not required.")
        return 0

    errors: list[str] = []
    marketplace = ".claude-plugin/marketplace.json"
    if changed(base, "plugins") or changed(base, marketplace):
        old = version_of(show(base, marketplace))
        new = version_of(Path(marketplace).read_text(encoding="utf-8"))
        if old == new:
            errors.append(f"{marketplace} version is still {new!r}")

    for manifest in sorted(Path("plugins").glob("*/.claude-plugin/plugin.json")):
        plugin_dir = manifest.parents[1]
        if not changed(base, plugin_dir.as_posix()):
            continue
        rel = manifest.as_posix()
        old = version_of(show(base, rel))
        new = version_of(manifest.read_text(encoding="utf-8"))
        if old == new:
            errors.append(f"{rel} version is still {new!r}")

    codex = ".codex-plugin/plugin.json"
    if changed(base, "plugins") or changed(base, codex) or changed(base, marketplace):
        old = version_of(show(base, codex))
        new = version_of(Path(codex).read_text(encoding="utf-8"))
        if old == new:
            errors.append(f"{codex} version is still {new!r}")

    if errors:
        for error in errors:
            print(
                f"::error::{error}. Plugin users will never receive this change — bump it."
            )
        return 1

    print("Version bumps present.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
