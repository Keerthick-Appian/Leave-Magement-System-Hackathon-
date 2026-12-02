"""``lcp-login``: authenticate to an Appian site in a browser, and leave the session
behind for every tool on this machine.

Run it directly (``lcp-login mysite.appiancloud.com``) or as a module
(``uv run python -m lcp_mcp_server.login mysite.appiancloud.com``).

# Why this is a command and not only an auth mode

The browser login already existed here, as ``BrowserSessionAuth`` — but only as a side
effect of an MCP tool call failing to authenticate, constructed from configuration
inside server startup. That is the wrong shape for the other tools that read the file
it writes. SAIL CLI and appian-dev (DevMCP Local) are single static Go binaries: they
replay a captured session and deliberately drive no browser, because bundling one would
mean shipping browser binaries and a second implementation of an SSO/MFA flow that
exists here. So when nothing is cached, what they need is not their own login — it is
this one, reachable as a command, minting a session and printing where it went.

A human is required by construction: the point is a real browser window where SSO and
MFA are completed by hand. Nothing an agent can do makes that succeed.

# What is printed

Cookie NAMES, never values, and the path to a file that is 0600. ``--json`` is for the
tool that spawns this one; the text form is for the person who ran it.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import logging
import sys
import urllib.parse

from .browser_auth import BrowserSessionAuth, LoginResult
from .config import LCPConfig

logger = logging.getLogger(__name__)


def site_base_url(target: str) -> str:
    """Turn a hostname or a pasted URL into the site's base URL.

    Any path is dropped. A session is filed under the bare host, and the auth flow
    builds its own paths (the signin path, ``/suite/cors/ping``) onto this base — so a
    URL pasted out of a browser's address bar, with ``/suite/design`` or a query on it,
    has to be reduced to the site or every one of those paths is built wrong.

    Nothing is trimmed off the end before the scheme is looked for, and that is not
    cosmetic: rstrip("/") turns "https://" into "https:", which then reads as a
    hostname-only argument and becomes the site "https://https" — a name that resolves
    nowhere, reported after a browser has already opened on it.
    """
    t = target.strip()
    if not t:
        raise ValueError("name the site to log in to, as a hostname or a URL")
    if "://" not in t:
        t = "https://" + t
    parsed = urllib.parse.urlparse(t)
    if not parsed.hostname:
        raise ValueError(f"no site in {target!r}: expected a hostname or a URL")
    return f"{parsed.scheme}://{parsed.netloc}"


def _parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="lcp-login",
        description="Log in to an Appian site with a browser and cache the session for "
        "every Appian tool on this machine.",
    )
    p.add_argument("site", help="the Appian site: a hostname, or a URL to reduce to one")
    # NOT defaulted from the USERNAME environment variable, which the rest of this
    # package reads: it is the logged-in OS account on Windows and ambient on any
    # machine, and a wrong value here files the session in a directory no other tool
    # will look in. Absent, the capture goes under "default", where a reader looks
    # when it was given no name either.
    p.add_argument(
        "--user",
        default="",
        help="the Appian account expected; the login is refused if the browser "
        "authenticates as somebody else (default: whoever logs in)",
    )
    p.add_argument(
        "--force",
        action="store_true",
        help="log in again even if a live session is already cached",
    )
    p.add_argument("--json", action="store_true", help="print the result as JSON")
    p.add_argument(
        "--signin-path",
        default="",
        help="path to open for sign-in (default: LCP_SIGNIN_PATH, else /suite/)",
    )
    p.add_argument(
        "--landing-path",
        default="",
        help="path the browser lands on after login, for a site with a custom landing "
        "page (default: LCP_AUTH_LANDING_PATH)",
    )
    p.add_argument(
        "--browser-channel",
        default="",
        help="Playwright channel, e.g. chrome or msedge, to use a system browser "
        "instead of a downloaded Chromium (default: LCP_BROWSER_CHANNEL)",
    )
    return p


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    # stderr, because stdout carries the result — and --json means a program is reading
    # it. Playwright's own progress and this module's log lines are for the human.
    logging.basicConfig(level=logging.INFO, stream=sys.stderr, format="%(message)s")

    try:
        base = site_base_url(args.site)
    except ValueError as e:
        print(f"lcp-login: {e}", file=sys.stderr)
        return 2

    # The config object, so every knob keeps one definition and a .env already set up
    # for the MCP server answers here too. lcp_url is passed rather than read, because
    # the site is this command's argument.
    cfg = LCPConfig(lcp_url=base)
    auth = BrowserSessionAuth(
        base_url=base,
        signin_path=args.signin_path or cfg.signin_path,
        cookie_path=cfg.cookie_path or None,
        browser_profile_path=cfg.browser_profile_path or None,
        auth_landing_path=args.landing_path or cfg.auth_landing_path or None,
        username=args.user or None,
        channel=args.browser_channel or cfg.browser_channel or None,
    )

    try:
        result = asyncio.run(auth.ensure_session(force=args.force))
    except KeyboardInterrupt:
        print("lcp-login: cancelled, and nothing was written", file=sys.stderr)
        return 1
    except (RuntimeError, OSError) as e:
        # RuntimeError is this flow's own refusal (login timed out, no cookies
        # captured, the wrong user authenticated); OSError means the file could not be
        # written, which must not report as a login.
        print(f"lcp-login: {e}", file=sys.stderr)
        return 1

    hostname = urllib.parse.urlparse(base).hostname or base
    if args.json:
        print(json.dumps(_payload(hostname, result), indent=2))
    else:
        for line in _lines(hostname, result):
            print(line)
    return 0


def _payload(hostname: str, r: LoginResult) -> dict:
    return {
        "status": "ok",
        "hostname": hostname,
        "username": r.username,
        "path": r.path,
        "reused": r.reused,
        "canWrite": r.can_write,
        "cookies": r.cookie_names,
    }


def _lines(hostname: str, r: LoginResult) -> list[str]:
    who = r.username or "an account the server did not name"
    if r.reused:
        out = [f"✓ {hostname} already has a live session for {who}"]
    else:
        out = [f"✓ Logged in to {hostname} as {who}"]
    out.append(f"  Session cached for every Appian tool here: {r.path}")
    if not r.can_write:
        # Saying it now, because the failure otherwise arrives from Appian as a 401 on
        # the first write, which reads as bad credentials rather than a missing header.
        out.append(
            "  Reads only: no CSRF token was captured, so a tool replaying this "
            "session will have its writes refused."
        )
    return out


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
