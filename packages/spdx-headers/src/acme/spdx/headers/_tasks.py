# SPDX-License-Identifier: MIT
"""``acme.spdx.headers`` task surface, mounted through ``[workspace] extensions``."""

from __future__ import annotations

from typing import Annotated

from livery.footman import doc, fail, group
from livery.workshop import workspace_root

from acme.spdx.headers._steps import (
    check_files,
    configured_spdx,
    expected_header,
    python_sources,
)

headers = group("headers", help="SPDX license header checks and fixes")


@headers.task(name="check")
def headers_check(
    fix: Annotated[bool, doc("prepend missing SPDX headers in place")] = False,
) -> None:
    """Verify (or insert with ``--fix``) SPDX license headers across Python sources."""
    root = workspace_root()
    if root is None:
        fail("no workspace: no workshop.toml above the working directory")
    spdx = configured_spdx(root)
    if not spdx:
        print("  spdx-headers: [headers] spdx is not configured; nothing to check")
        return
    missing, fixed = check_files(root, python_sources(root), spdx=spdx, fix=fix)
    for path in fixed:
        print(f"  spdx-headers: added header to {path.relative_to(root)}")
    if missing:
        listed = "\n".join(f"  {path.relative_to(root)}" for path in missing)
        fail(f"missing `{expected_header(spdx)}` header in:\n{listed}")
    print(f"  spdx-headers: all Python sources carry `{expected_header(spdx)}`")
