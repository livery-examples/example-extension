"""Unit tests for ``acme.spdx.headers``."""

from __future__ import annotations

from importlib.metadata import version
from pathlib import Path

from acme.spdx.headers import (
    __version__,
    check_files,
    configured_spdx,
    expected_header,
)


def test_spdx_header_check_and_autofix(tmp_path: Path) -> None:
    assert __version__ == version("acme-spdx-headers")
    assert expected_header("MIT") == "# SPDX-License-Identifier: MIT"

    (tmp_path / "workshop.toml").write_text(
        '[workspace]\nname = "demo"\nextensions = ["acme.spdx.headers"]\n'
        '[headers]\nspdx = "MIT"\n',
        encoding="utf-8",
    )
    assert configured_spdx(tmp_path) == "MIT"

    src = tmp_path / "demo.py"
    src.write_text('"""Demo module."""\n', encoding="utf-8")

    missing, fixed = check_files(tmp_path, (src,), spdx="MIT", fix=False)
    assert missing == [src]
    assert fixed == []

    missing, fixed = check_files(tmp_path, (src,), spdx="MIT", fix=True)
    assert missing == []
    assert fixed == [src]
    assert src.read_text("utf-8").startswith("# SPDX-License-Identifier: MIT\n")

    missing, fixed = check_files(tmp_path, (src,), spdx="MIT", fix=False)
    assert missing == []
    assert fixed == []
