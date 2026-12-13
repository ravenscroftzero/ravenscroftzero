"""Check a small repository policy without printing file contents.

This is a filename/document hygiene check, not a secret scanner. CI separately
runs a maintained secret scanner. Decisions apply only to the tracked checkout.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path, PurePosixPath

REQUIRED = (
    "README.md", "LICENSE", "SECURITY.md", "CONTRIBUTING.md", "CODEOWNERS",
    "docs/adr/0001-repository-governance.md",
)
TEXT_SUFFIXES = {".md", ".py", ".yml", ".yaml"}
CONFLICT = re.compile(r"^(?:<{7}|>{7})(?: |$)", re.MULTILINE)


def forbidden_path(name: str) -> bool:
    parts = PurePosixPath(name).parts
    leaf = parts[-1].lower() if parts else ""
    if any(part.lower() in {".secrets", "secrets.local"} for part in parts):
        return True
    if leaf == ".env" or (leaf.startswith(".env.") and leaf not in {".env.example", ".env.sample"}):
        return True
    if leaf.startswith(("gl-secret-detection-report", "gitleaks-report")) and leaf.endswith(".json"):
        return True
    return leaf.endswith((".pem", ".key")) or leaf in {"id_rsa", "id_ed25519", "id_dsa", "id_ecdsa"}


def inspect(root: Path, tracked: list[str]) -> list[str]:
    """Return fixed rule names only, never file contents or sensitive paths."""
    names = set(tracked)
    failures: list[str] = []
    if any(name not in names for name in REQUIRED):
        failures.append("required-governance-file-missing")
    for name in tracked:
        if forbidden_path(name):
            failures.append("credential-file-name")
        item = root / name
        if item.is_symlink():
            failures.append("tracked-symlink-needs-review")
            continue
        if item.suffix.lower() not in TEXT_SUFFIXES:
            continue
        try:
            raw = item.read_bytes()
            content = raw.decode("utf-8")
        except (OSError, UnicodeError):
            failures.append("unreadable-or-non-utf8-text")
            continue
        if b"\r" in raw:
            failures.append("text-line-endings")
        if raw and not raw.endswith(b"\n"):
            failures.append("text-final-newline")
        if CONFLICT.search(content):
            failures.append("merge-conflict-marker")
    return sorted(set(failures))


def main() -> int:
    try:
        result = subprocess.run(
            ["git", "ls-files", "-z"], check=True, stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
        )
        tracked = [name.decode("utf-8") for name in result.stdout.split(b"\0") if name]
    except (OSError, subprocess.CalledProcessError, UnicodeError):
        print("FAIL: tracked repository files could not be read.", file=sys.stderr)
        return 2
    failures = inspect(Path.cwd(), tracked)
    if failures:
        print("FAIL: repository policy: " + ", ".join(failures), file=sys.stderr)
        return 1
    print("PASS: tracked-file repository policy checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
