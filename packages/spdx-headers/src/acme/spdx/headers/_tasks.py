# Seeded from the workshop-extension template at
# birth; this file is the workspace's own. Edit it directly:
# nothing rewrites it.
"""acme.spdx.headers's task surface, mounted through the extensions list.

The workspace contract's ``[workspace] extensions`` entry is the whole
of discovery, and the branded App mounts the same module.
The group below is this extension's namespace: hang the extension's own
verbs on it, or leave it empty while the extension ships content alone.
"""

from livery.footman import group

headers = group(
    "headers",
    help="the headers extension's verbs",
)

# @headers.task(name="hello")
# def hello() -> None:
#     """Say which extension answered."""
#     print("acme.spdx.headers")
