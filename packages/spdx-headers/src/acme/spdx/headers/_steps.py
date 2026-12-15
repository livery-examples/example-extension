# SPDX-License-Identifier: MIT
"""Check and autofix step for ``acme.spdx.headers``."""

from __future__ import annotations

from pathlib import Path

from livery.footman import fail
from livery.workshop import PhaseContext, discover_packages, load_contract


def configured_spdx(root: Path) -> str:
    """Return the workspace's configured ``[headers] spdx`` identifier, or ``""``."""
    contract = load_contract(root / "workshop.toml")
    table = contract.get("headers")
    if not isinstance(table, dict):
        return ""
    return str(table.get("spdx") or "").strip()


def expected_header(spdx: str) -> str:
    """Return the exact leading comment line for *spdx*."""
    return f"# SPDX-License-Identifier: {spdx}"


def check_files(
    root: Path,
    files: tuple[Path, ...],
    *,
    spdx: str,
    fix: bool = False,
) -> tuple[list[Path], list[Path]]:
    """Verify or prepend the SPDX header on *files*; returns ``(missing, fixed)``."""
    header = expected_header(spdx)
    missing: list[Path] = []
    fixed: list[Path] = []
    for path in files:
        if not path.is_file():
            continue
        text = path.read_text("utf-8")
        first_line = text.splitlines()[0] if text else ""
        if first_line == header:
            continue
        if fix:
            updated = f"{header}\n{text}" if text else f"{header}\n"
            path.write_text(updated, encoding="utf-8")
            fixed.append(path)
        else:
            missing.append(path)
    return missing, fixed


def python_sources(root: Path) -> tuple[Path, ...]:
    """Return every Python source file under all workspace packages."""
    found: list[Path] = []
    for pkg in discover_packages(root):
        src_dir = pkg.directory / "src"
        if src_dir.is_dir():
            found.extend(sorted(src_dir.rglob("*.py"), key=lambda p: p.as_posix()))
    return tuple(found)


def check_spdx(ctx: PhaseContext) -> None:
    """Phase step verifying (or fixing under ``--fix``) SPDX headers."""
    spdx = configured_spdx(ctx.root)
    if not spdx:
        return
    targets = python_sources(ctx.root)
    missing, fixed = check_files(ctx.root, targets, spdx=spdx, fix=ctx.fix)
    for path in fixed:
        print(f"  spdx-headers: added header to {path.relative_to(ctx.root)}")
    if missing:
        listed = "\n".join(f"  {path.relative_to(ctx.root)}" for path in missing)
        fail(
            f"missing `{expected_header(spdx)}` header in:\n{listed}\n"
            "Run `fm check --fix` or `fm headers.check --fix` to insert it."
        )
