# SPDX-License-Identifier: MIT
"""Self-hosted workshop extension enforcing SPDX license headers."""

from __future__ import annotations

from importlib.metadata import version

from acme.spdx.headers._steps import check_files, configured_spdx, expected_header

__version__ = version("acme-spdx-headers")

__all__ = ["__version__", "check_files", "configured_spdx", "expected_header"]
