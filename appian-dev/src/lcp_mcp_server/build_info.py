"""Provenance of this MCP server install, read from the bundle's BUILD-INFO.txt.

The plugin factory writes one BUILD-INFO.txt per build and packages the *same* file
into two places: the plugin JAR root and the root of the MCP bundle tarball. So the
values here and the ones the plugin reports from /meta are directly comparable — when
they differ, the two halves came from different builds, which is the single most common
cause of "it works for me" bug reports.

Absent when running from a git checkout rather than an installed bundle; callers get
``available=False`` rather than an error, since a developer's checkout is a legitimate
state and not something to warn about.
"""

import logging
from pathlib import Path

logger = logging.getLogger(__name__)

# Keys the factory writes. Kept explicit rather than returning the whole file so a new
# key added to BUILD-INFO.txt can't silently start appearing in tool output.
_KEYS = (
    "composer_commit",
    "composer_branch",
    "ae_commit",
    "build_timestamp",
    "plugin_src_sha",
    "mcp_src_sha",
)

# The factory places BUILD-INFO.txt at the bundle root, a sibling of src/. Two candidates
# because the same tree is run both ways: installed (bundle root) and, for the editable
# dev install, from a checkout where lcp-mcp-server/ is the closest thing to a root.
_CANDIDATES = (
    Path(__file__).resolve().parents[2] / "BUILD-INFO.txt",  # <bundle>/BUILD-INFO.txt
    Path(__file__).resolve().parents[3] / "BUILD-INFO.txt",
)


def _read() -> dict[str, str]:
    for path in _CANDIDATES:
        try:
            if not path.is_file():
                continue
            values: dict[str, str] = {}
            for line in path.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                key, sep, value = line.partition("=")
                if sep:
                    values[key.strip()] = value.strip()
            return values
        except OSError as e:
            # Unreadable is the same as absent for our purposes: report "unknown"
            # provenance rather than failing a diagnostic call.
            logger.debug("Could not read %s: %s", path, e)
    return {}


_VALUES = _read()


def mcp_build_info() -> dict:
    """Return this install's provenance, with ``available`` recording whether it was found."""
    if not _VALUES:
        return {
            "available": False,
            "detail": (
                "No BUILD-INFO.txt found — this MCP server is running from a source "
                "checkout rather than a plugin-provided bundle, so its version cannot "
                "be compared against the plugin's."
            ),
        }
    info = {"available": True}
    for key in _KEYS:
        value = _VALUES.get(key)
        # composer_branch is absent on a mainline build by design; don't invent "unknown".
        if value:
            info[key] = value
    return info


def mcp_src_sha() -> str | None:
    """The hash of the Python source this bundle was built from, if known."""
    return _VALUES.get("mcp_src_sha") or None
