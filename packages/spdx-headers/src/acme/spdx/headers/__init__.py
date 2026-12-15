# Seeded from the python-library template at
# birth; this file is the workspace's own. Edit it directly:
# nothing rewrites it.
"""acme-spdx-headers: a package of the example-extension workspace."""

from __future__ import annotations

__all__ = ["__version__", "hello"]

__version__ = "0.0.0"


def hello() -> str:
    """Return the placeholder greeting; replace with the real API."""
    return "hello from acme-spdx-headers"
