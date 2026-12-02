"""Browser-based SSO authentication for the LCP plugin client.

Launches a real Chromium window for the user to complete Appian SSO/MFA,
captures the resulting session cookies, persists them, and replays them as a
``Cookie`` header on plugin API calls — the auth path for SSO-only sites that
don't accept Basic auth.

Works because the plugin's servlet endpoint
(``/suite/plugins/servlet/stateless/lcp-api/*``) sits on Appian's web-API
security chain, which accepts session-cookie auth (``isFullyAuthenticated()``)
and has CSRF disabled, so a captured SSO session authenticates reads and writes.

Generalized for *arbitrary* Appian SSO environments (not tuned to one site):
  * the signin path is fully configurable (``LCP_SIGNIN_PATH``; the default
    ``/suite/`` relies on the site auto-redirecting to its IdP, and multi-IdP
    sites set the ``?signin=<idp>`` path);
  * session-expiry detection treats any non-5xx **HTML** response on a JSON API
    path as an SSO bounce, instead of whitelisting specific redirect status
    codes that happen to be what one environment emits.

Adapted from the appian-home-mcp / Naveen ``buildwithclaude`` browser-auth flow;
the HomeDev-specific status-code assumptions are deliberately generalized here.

Playwright is a core dependency (``LCP_AUTH_METHOD=browser`` is a supported first-class
auth mode), but its BROWSER is a separate download: run ``python -m playwright install
chromium`` with this project's interpreter, once, after installation. See
[install_browsers_command], which is what a failed launch prints.
"""

from __future__ import annotations

import asyncio
import contextlib
import hashlib
import json
import logging
import os
import re
import shutil
import sys
import tempfile
import time
import urllib.parse
from collections.abc import AsyncGenerator
from dataclasses import asdict, dataclass
from pathlib import Path

import httpx

logger = logging.getLogger(__name__)

DEFAULT_STATE_DIR = "~/.appian-devmcp"
# Moves the state directory. Read here and by the Go tools' appian-session module,
# which is what keeps three programs that share this file looking in one place; when
# it is unset they all fall back to DEFAULT_STATE_DIR.
STATE_DIR_ENV = "APPIAN_SESSION_HOME"
LOGIN_TIMEOUT_SECONDS = 300  # 5 min for SSO + MFA
# Session cookies carry no expiry; cap their replayable lifetime so a captured
# session can't be replayed indefinitely after the user has walked away.
SESSION_COOKIE_MAX_AGE = 8 * 3600  # 8 hours
# Appian writes the session's CSRF token into this cookie as its value, and that is
# what X-APPIAN-CSRF-TOKEN must carry. A capture without it authenticates reads and
# fails every POST, so whether it is present is part of what a session is worth.
CSRF_COOKIE = "__appianCsrfToken"

# Matches standard Appian post-login landing pages. Deliberately does NOT match
# /suite/ alone (the login page) or /personalization/mfa_* (MFA challenge pages),
# so wait_for_url only fires after login is fully complete.
# Extended at runtime with LCP_AUTH_LANDING_PATH for custom landing pages.
_DEFAULT_AUTHENTICATED_URL_RE = re.compile(
    r"/suite/(tempo|design|sites|actions|records|reports)"
)


@dataclass
class SessionCookie:
    name: str
    value: str
    domain: str
    expires: float | None = None  # Unix seconds; None = browser session cookie


@dataclass
class LoginResult:
    """What a login left behind, for a caller that has to report it to a person.

    Names the cookies rather than carrying them: this is the return value of a
    command whose output gets printed, and a credential in it would end up in a
    terminal, a log, or an agent's context.
    """

    path: str  # the file another tool will read
    username: str | None  # who the server says this session is, not who was asked for
    reused: bool  # True when a cached session was still live and no browser opened
    cookie_names: list[str]
    can_write: bool  # the CSRF token was captured, so a POST will be accepted


def state_dir() -> Path:
    """Return the directory captured sessions are kept in (see STATE_DIR_ENV)."""
    return Path(os.path.expanduser(os.environ.get(STATE_DIR_ENV, "").strip() or DEFAULT_STATE_DIR))


def _default_path(base_url: str, name: str) -> str:
    """Per-site state path, so multiple sites don't clobber each other."""
    digest = hashlib.sha256(base_url.encode()).hexdigest()[:12]
    return os.path.join(str(state_dir()), f"{name}-{digest}")


def _cookie_dir(hostname: str, username: str) -> Path:
    """Return the per-user cookie directory: <state dir>/<hostname>/<username>/."""
    return state_dir() / hostname / username


def _cookie_file(hostname: str, username: str) -> Path:
    """Return the cookie file path for a given host and user."""
    return _cookie_dir(hostname, username) / "cookies.json"


def _domain_matches(cookie_domain: str, url_hostname: str) -> bool:
    d = (cookie_domain or "").lstrip(".")
    return bool(d) and (url_hostname == d or url_hostname.endswith(f".{d}"))


def _capped_expiry(raw_expires: float | None) -> float:
    """Keep a real future expiry; cap a no-expiry session cookie at 8 hours."""
    if raw_expires and raw_expires > 0:
        return raw_expires
    return time.time() + SESSION_COOKIE_MAX_AGE


def _is_session_expired(response: httpx.Response) -> bool:
    """True if the response looks like an SSO bounce / expired session.

    Generalized across IdPs: re-auth on 401, or on ANY non-5xx response
    whose body is HTML — the LCP API only ever returns JSON, so an HTML body
    means we were redirected to a login page, whatever status code the IdP used
    (200, 302, 303, 403, 405, …). 5xx is excluded so a server-rendered HTML
    *error* page doesn't spuriously pop a browser.

    A JSON 403 is not expiry: it is the plugin refusing a live session a
    permission, which signing in again cannot fix. Appian itself answers a dead
    session or a bad CSRF token with 401, never 403.
    """
    if response.status_code == 401:
        return True
    if response.status_code < 500 and "text/html" in response.headers.get("content-type", ""):
        logger.warning(
            "HTML response (status %d) on a JSON API path — treating as session "
            "expiry and re-authenticating",
            response.status_code,
        )
        return True
    return False


def install_browsers_command() -> str:
    """The command that installs Playwright's Chromium for THIS interpreter.

    Named from ``sys.executable`` rather than written down, because the copy of Playwright
    that needs a browser is by construction the one this process imported. A bare
    ``playwright install`` — which is what Playwright's own error banner recommends — names
    a console script that lives in the virtualenv's ``bin`` and is usually not on ``PATH``,
    so the advice a person gets from the failure does not work where they read it.
    """
    exe = sys.executable or "python3"
    # Double quotes, not shlex.quote: this string is printed for a person to paste, and
    # shlex's single quotes are not what cmd.exe on Windows does with a path holding a space.
    if " " in exe:
        exe = f'"{exe}"'
    return f"{exe} -m playwright install chromium"


def _first_line(text: str) -> str:
    """The first line of a Playwright message, without the banner under it.

    Playwright appends a boxed ASCII advertisement to its setup failures. Everything this
    module says is one line to a person who has to act, so the box is dropped rather than
    forwarded — and dropping it is what lets the remedy be the last thing they read.
    """
    for line in str(text).splitlines():
        if line.strip():
            return line.strip()
    return str(text).strip()


def _launch_failure(err: Exception, channel: str | None) -> RuntimeError:
    """Translate a Playwright launch failure into this flow's own refusal.

    Three readings, and they need different remedies. Playwright raises the same ``Error``
    type for all of them, and that type subclasses ``Exception`` alone — so without this
    every one of them reaches the terminal as a traceback with the banner inside it.
    """
    low = str(err).lower()
    if "executable doesn't exist" in low or "please run the following command" in low:
        return RuntimeError(
            "Playwright has no browser installed, so there is no window to log in with. "
            "Install one with:\n"
            f"  {install_browsers_command()}\n"
            "Run it once; the download is about 150 MB and nothing here fetches it for you."
        )
    if "distribution" in low and "is not found" in low:
        named = channel or "a system browser"
        return RuntimeError(
            f"LCP_BROWSER_CHANNEL asks for {named!r} and Playwright does not find it "
            f"installed: {_first_line(err)}. Install that browser, or unset "
            f"LCP_BROWSER_CHANNEL to use Playwright's own Chromium "
            f"({install_browsers_command()})."
        )
    return RuntimeError(f"the login browser would not start: {_first_line(err)}")


class FileCookieStore:
    """Persists captured session cookies to disk as JSON, dropping expired ones."""

    def __init__(self, path: str):
        self._path = Path(os.path.expanduser(path))

    @property
    def path(self) -> Path:
        """The file this store reads and writes."""
        return self._path

    def load(self) -> list[SessionCookie]:
        try:
            data = json.loads(self._path.read_text())
        except (FileNotFoundError, ValueError):
            return []
        now = time.time()
        return [
            SessionCookie(
                name=c["name"],
                value=c["value"],
                domain=c.get("domain", ""),
                expires=c.get("expires"),
            )
            for c in data.get("cookies", [])
            if c.get("expires") is None or c["expires"] >= now
        ]

    def save(self, cookies: list[SessionCookie], username: str | None = None) -> None:
        """Write the cookie file, raising OSError if it cannot be written.

        The caller decides what a failure means. Inside an auth flow it is a warning —
        the in-memory session still works and the next process opens a browser again —
        but a command whose whole job is to leave a session behind must not report
        success over a file that is not there.
        """
        if not cookies:
            return
        # 0700, because the directory names the hosts and identities someone holds
        # sessions for.
        self._path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        payload = {"version": 2, "cookies": [asdict(c) for c in cookies]}
        if username:
            payload["username"] = username
        # Written to a temporary file and renamed, and 0600 from creation rather than
        # chmod'd afterwards: these are credentials, and write_text followed by chmod
        # leaves them readable at the process umask for the width of the write. A
        # reader never sees a half-written file either, which matters because three
        # programs read this one.
        fd, tmp = tempfile.mkstemp(dir=self._path.parent, prefix="cookies-", suffix=".json")
        try:
            with os.fdopen(fd, "w") as f:
                f.write(json.dumps(payload, indent=2))
            os.replace(tmp, self._path)
        except BaseException:
            with contextlib.suppress(OSError):
                os.unlink(tmp)
            raise

    def clear(self) -> None:
        try:
            self._path.unlink(missing_ok=True)
        except OSError:
            pass


def logout(
    base_url: str,
    cookie_path: str | None = None,
    username: str | None = None,
    browser_profile_path: str | None = None,
) -> list[str]:
    """Delete the on-disk state written during browser login: the session-cookie
    file *and* the persistent Chromium profile directory.

    Both are removed because either logout use case — ending a session or
    switching users — wants a genuine sign-out. The cookie file alone holds the
    Appian session, but the browser profile caches the identity provider's own
    session; leaving it behind lets the next login silently re-authenticate as
    the same user (no credential prompt, no MFA), which defeats the purpose.

    Path resolution mirrors what ``BrowserSessionAuth`` uses when it writes state:

    - Default layout (no path overrides): the entire per-user state directory
      ``DEFAULT_STATE_DIR/<hostname>/<username>/`` is removed, using the
      configured ``username`` or ``"default"`` when none is set. This clears the
      cookie file, the browser profile, and anything else written there, without
      having to enumerate each file.
    - When ``cookie_path`` or ``browser_profile_path`` overrides are set, only the
      exact paths the configuration points at are deleted — the surrounding
      directory is left alone, since the user may keep unrelated files there.

    Returns the absolute paths that were actually deleted.
    """
    hostname = urllib.parse.urlparse(base_url.rstrip("/")).hostname or ""
    user_dir_name = username or "default"

    # Common case: no overrides — wipe the whole per-user state directory.
    if not cookie_path and not browser_profile_path:
        user_dir = _cookie_dir(hostname, user_dir_name)
        if user_dir.exists():
            shutil.rmtree(user_dir)
            return [str(user_dir)]
        return []

    # Overrides set — delete only what the configuration explicitly points at.
    deleted: list[str] = []

    if cookie_path:
        cookie_file = Path(os.path.expanduser(cookie_path))
    else:
        cookie_file = _cookie_file(hostname, user_dir_name)
    if cookie_file.exists():
        cookie_file.unlink()
        deleted.append(str(cookie_file))

    if browser_profile_path:
        profile_dir = Path(os.path.expanduser(browser_profile_path))
    else:
        profile_dir = _cookie_dir(hostname, user_dir_name) / "browser-profile"
    if profile_dir.exists():
        shutil.rmtree(profile_dir)
        deleted.append(str(profile_dir))

    return deleted


class BrowserSessionAuth(httpx.Auth):
    """httpx auth that replays an Appian SSO session cookie captured via browser.

    Requires an *async* httpx client (the bundle uses one). Loads persisted
    cookies eagerly at construction so the common case opens no browser and the
    MCP stdio handshake isn't blocked; lazily launches Chromium on first use
    only if no valid session exists; re-auths once on session expiry. An
    ``asyncio.Lock`` serialises concurrent logins so racing tool calls open a
    single browser window.
    """

    requires_response_body = False  # we inspect status + content-type only

    def __init__(
        self,
        base_url: str,
        signin_path: str,
        cookie_path: str | None = None,
        browser_profile_path: str | None = None,
        headless: bool = False,
        auth_landing_path: str | None = None,
        username: str | None = None,
        channel: str | None = None,
    ):
        self._base_url = base_url.rstrip("/")
        self._hostname = urllib.parse.urlparse(self._base_url).hostname or ""
        self._signin_path = signin_path
        # Determine initial username for cookie lookup
        self._username: str | None = username or None
        self._initial_username = self._username or "default"
        # Cookie store: use explicit path, or hostname/username layout
        if cookie_path:
            self._store = FileCookieStore(cookie_path)
        else:
            self._store = FileCookieStore(
                str(_cookie_file(self._hostname, self._initial_username))
            )
        self._profile_path = os.path.expanduser(
            browser_profile_path
            or str(_cookie_dir(self._hostname, self._initial_username) / "browser-profile")
        )
        self._headless = headless
        self._channel = channel or None
        if auth_landing_path:
            self._authenticated_url_re = re.compile(
                _DEFAULT_AUTHENTICATED_URL_RE.pattern + "|" + re.escape(auth_landing_path)
            )
        else:
            self._authenticated_url_re = _DEFAULT_AUTHENTICATED_URL_RE
        self._cookies: list[SessionCookie] = self._store.load()  # eager startup load
        if self._cookies:
            logger.info("Loaded %d persisted session cookie(s)", len(self._cookies))
        self._lock = asyncio.Lock()

    # ----- cookie header (domain-scoped) -----
    def _cookie_header(self) -> str:
        matching = [c for c in self._cookies if _domain_matches(c.domain, self._hostname)]
        if not matching:
            if self._cookies:
                logger.warning(
                    "No captured cookie matched host %r — check LCP_URL matches the "
                    "domain you authenticated against",
                    self._hostname,
                )
            return ""
        return "; ".join(f"{c.name}={c.value}" for c in matching)

    def _csrf_token(self) -> str | None:
        """Return the captured __appianCsrfToken value, or None if not present.

        The platform, not the plugin, enforces CSRF on mutating cookie-session
        requests to the servlet chain, and rejects a missing or stale token
        with an HTML 401 (``CsrfChannelEntryPoint``), which re-authenticates.
        Sending the token as X-APPIAN-CSRF-TOKEN is harmless where it is not
        enforced.
        """
        for c in self._cookies:
            if c.name == CSRF_COOKIE and _domain_matches(c.domain, self._hostname):
                return c.value
        return None

    def _inject_auth_headers(self, request: httpx.Request) -> None:
        request.headers.pop("Cookie", None)
        request.headers.pop("X-APPIAN-CSRF-TOKEN", None)
        header = self._cookie_header()
        if header:
            request.headers["Cookie"] = header
        csrf = self._csrf_token()
        if csrf:
            request.headers["X-APPIAN-CSRF-TOKEN"] = csrf

    # ----- httpx.Auth interface -----
    def sync_auth_flow(self, request):
        raise NotImplementedError(
            "BrowserSessionAuth requires an async httpx client (httpx.AsyncClient)."
        )
        yield  # pragma: no cover  (satisfy the generator protocol)

    async def async_auth_flow(
        self, request: httpx.Request
    ) -> AsyncGenerator[httpx.Request, httpx.Response]:
        if not self._cookies:
            await self._ensure_authenticated()
        self._inject_auth_headers(request)
        response = yield request

        if _is_session_expired(response):
            await self._reauthenticate()
            self._inject_auth_headers(request)
            yield request

    # ----- a login on its own, for a command rather than a request -----
    async def ensure_session(self, force: bool = False) -> LoginResult:
        """Make sure a usable session for this site is on disk, and say where it is.

        This is the browser login as a *goal* rather than as a side effect of a failing
        request, which is what lets another tool — one that reads this file and cannot
        create it, because it drives no browser — ask for one. See login.py.

        A cached session is VERIFIED before it is reused, by asking the server who it
        is. Everywhere else this class trusts the local expiry and discovers a dead
        session on the next API call, which is fine when there is a request to retry;
        here there is none, and reporting a stale file as a login would send the caller
        away to fail later against a 401 that reads as bad credentials. ``force``
        skips the reuse and logs in again — for switching identity, or for a session
        the server ended without the cookies expiring.
        """
        async with self._lock:
            if not force:
                self._cookies = self._store.load()
                if self._cookies:
                    await self._fetch_username()
                    if self._username:
                        return self._result(reused=True)
                    logger.info("The cached session is no longer valid — logging in again")
                    self._cookies = []
            self._store.clear()
            self._cookies = await self._login_via_browser()
            await self._fetch_username()
            self._save_cookies(strict=True)
            return self._result(reused=False)

    def _result(self, reused: bool) -> LoginResult:
        names = [c.name for c in self._cookies if _domain_matches(c.domain, self._hostname)]
        return LoginResult(
            path=str(self._store.path),
            username=self._username,
            reused=reused,
            cookie_names=names,
            can_write=CSRF_COOKIE in names,
        )

    # ----- auth lifecycle (lock-serialised) -----
    async def _ensure_authenticated(self) -> None:
        async with self._lock:
            if self._cookies:
                return
            self._cookies = self._store.load()
            if self._cookies:
                return
            logger.info("No valid session — launching browser for SSO login")
            self._cookies = await self._login_via_browser()
            await self._fetch_username()
            self._save_cookies()

    async def _reauthenticate(self) -> None:
        async with self._lock:
            # Clear stale cookies — we know the session is expired (the server
            # returned 401 or an SSO bounce), so persisted cookies are invalid
            # regardless of their local expiry timestamp.
            self._store.clear()
            self._cookies = []
            logger.info("Session expired — re-authenticating via browser")
            self._cookies = await self._login_via_browser()
            await self._fetch_username()
            self._save_cookies()

    def _save_cookies(self, strict: bool = False) -> None:
        """Save cookies to the appropriate directory based on username mode.

        - No USERNAME configured: always write to <hostname>/default/
        - USERNAME configured: write to <hostname>/<ping_username>/
          (refuses if ping username differs from configured USERNAME)

        ``strict`` propagates a write failure instead of warning about it, for a caller
        whose result is the file. Authenticating as the wrong user is refused either
        way: that is not a disk problem but a session for somebody else.
        """
        if self._initial_username and self._initial_username != "default":
            # USERNAME is set — write to the ping-discovered username's directory
            actual = self._username or self._initial_username
            if actual != self._initial_username:
                # Discard the cookies — wrong user authenticated
                self._cookies = []
                raise RuntimeError(
                    f"Authentication failed: expected user {self._initial_username!r} "
                    f"but browser authenticated as {actual!r}. "
                    f"Clear the browser profile at {self._profile_path} and try again."
                )
            # Update our store reference so subsequent reads use the correct path
            self._store = FileCookieStore(str(_cookie_file(self._hostname, actual)))
        try:
            self._store.save(self._cookies, username=self._username)
        except OSError as e:  # disk issues shouldn't crash a tool call
            if strict:
                raise
            logger.warning("Could not persist session cookies: %s", e)

    async def _fetch_username(self) -> None:
        """Call /suite/cors/ping to discover the authenticated username."""
        ping_url = f"{self._base_url}/suite/cors/ping?cv=2"
        headers = {}
        cookie_header = self._cookie_header()
        if cookie_header:
            headers["Cookie"] = cookie_header
        try:
            async with httpx.AsyncClient() as client:
                resp = await client.get(ping_url, headers=headers, timeout=10)
                resp.raise_for_status()
                text = resp.text
                if not text.strip():
                    logger.warning("ping response was empty (status %d)", resp.status_code)
                    self._username = None
                    return
                data = resp.json()
                self._username = data.get("username")
                if self._username:
                    logger.info("Authenticated as: %s", self._username)
                else:
                    logger.warning("ping response missing 'username': %s", data)
        except Exception as e:
            logger.warning("Failed to fetch username from /suite/cors/ping: %s", e)
            self._username = None

    # ----- browser login -----
    async def _login_via_browser(self) -> list[SessionCookie]:
        try:
            from playwright.async_api import Error as PlaywrightError
            from playwright.async_api import async_playwright
        except ImportError as e:
            # The PACKAGE, not the browsers: those are the launch failure below. Playwright is
            # a declared dependency, so this fires only where the environment was assembled
            # some other way, and `uv sync` is what puts it back.
            raise RuntimeError(
                "Browser auth needs the Playwright package, which is not importable here. "
                "Install this project's dependencies with `uv sync`, then install the "
                f"browser with:\n  {install_browsers_command()}"
            ) from e

        signin_url = f"{self._base_url}{self._signin_path}"
        logger.info("Opening browser for Appian SSO login: %s", signin_url)
        Path(self._profile_path).mkdir(parents=True, exist_ok=True)
        async with async_playwright() as p:
            try:
                context = await p.chromium.launch_persistent_context(
                    self._profile_path,
                    headless=self._headless,
                    channel=self._channel,
                )
            except PlaywrightError as e:
                raise _launch_failure(e, self._channel) from e
            try:
                page = context.pages[0] if context.pages else await context.new_page()
                try:
                    await page.goto(signin_url)
                except PlaywrightError as e:
                    # A site that does not resolve or does not answer. Said as one line about
                    # the address, because the browser did open and the next thing the reader
                    # needs is which URL it could not reach.
                    raise RuntimeError(
                        f"the browser could not open {signin_url}: {_first_line(e)}"
                    ) from e
                cookies = await self._wait_for_session(context, page)
            finally:
                await context.close()

        logger.info("Captured %d session cookie(s) via browser SSO", len(cookies))
        return cookies

    async def _wait_for_session(self, context, page) -> list[SessionCookie]:
        """Wait until the browser navigates to a post-login Appian page.

        Uses Playwright's event-driven wait_for_url rather than polling, so it
        fires exactly when navigation to a matching URL completes — not before.
        Deliberately excludes /suite/ alone (the login page) and
        /personalization/mfa_* (MFA challenge pages), so native MFA flows are
        fully handled before the session is captured.
        """
        try:
            from playwright.async_api import TimeoutError as PlaywrightTimeoutError
            await page.wait_for_url(
                self._authenticated_url_re,
                timeout=LOGIN_TIMEOUT_SECONDS * 1000,
            )
        except PlaywrightTimeoutError as e:
            raise RuntimeError(
                "Browser authentication timed out. "
                "Complete the login (including any MFA prompt) in the browser window. "
                "If your Appian instance has a custom default landing page, set "
                "LCP_AUTH_LANDING_PATH to its path (e.g. /suite/sites/my-portal)."
            ) from e
        raw = await context.cookies()
        cookies = [
            SessionCookie(
                name=c["name"],
                value=c["value"],
                domain=c.get("domain", ""),
                expires=_capped_expiry(c.get("expires", -1)),
            )
            for c in raw
            if c["name"] in (
                "JSESSIONID",
                "SPRING_SECURITY_REMEMBER_ME_COOKIE",
                "SCS_REMEMBER_ME_COOKIE",
            )
            or c["name"].startswith("__appian")
        ]
        if not cookies:
            raise RuntimeError(
                "Browser login appeared to succeed but no Appian session cookies "
                "were captured. Check that LCP_URL matches the domain you "
                "authenticated against."
            )
        return cookies
