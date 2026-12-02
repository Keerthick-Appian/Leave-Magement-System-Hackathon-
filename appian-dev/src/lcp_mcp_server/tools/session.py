"""Session domain MCP tools — manage the local browser-auth session.

Browser auth (``LCP_AUTH_METHOD=browser``) captures an Appian SSO session in the
browser and persists the resulting cookies to disk, so subsequent tool calls reuse
the session without re-opening a browser. This module exposes the inverse: a logout
tool that deletes those persisted cookies, so the next call forces a fresh login.
"""

import logging

from ..browser_auth import logout as _logout
from . import tool_error
from mcp.types import ToolAnnotations


logger = logging.getLogger(__name__)


def register_tools(mcp, config):
    @mcp.tool(
        meta={"object_type": "Session", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Log Out",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def logout() -> dict:
        """Log out by deleting the persisted browser-auth session from disk.

        Removes both the cookie file and the persistent browser profile that
        browser login (LCP_AUTH_METHOD=browser) wrote, so the captured Appian SSO
        session can no longer be replayed and the next login is a genuine fresh
        sign-in (credential prompt and MFA, not a silent re-auth as the same user).

        Use this to end a session, to switch users, or to recover from a session
        that Appian has invalidated server-side. It only touches local files — it
        does not sign the user out of Appian in an already-open browser window.
        Logging out when nothing is stored is not an error.

        Returns whether a session was cleared (loggedOut) and a short detail
        message.
        """
        try:
            # The helper returns the deleted paths for logging, but they are
            # local filesystem locations under the user's home dir — deliberately
            # kept out of the tool response so they don't leak into the agent's
            # context or the chat transcript. loggedOut + detail is enough for the
            # agent to report the outcome.
            deleted = _logout(
                base_url=config.lcp_url,
                cookie_path=config.cookie_path or None,
                username=config.username or None,
                browser_profile_path=config.browser_profile_path or None,
            )
            if deleted:
                logger.info("Logged out — deleted %d path(s)", len(deleted))
                return {
                    "success": True,
                    "loggedOut": True,
                    "detail": "Deleted the persisted browser-auth session.",
                }
            return {
                "success": True,
                "loggedOut": False,
                "detail": "No persisted session was found — already logged out.",
            }
        except Exception as e:
            raise tool_error(e) from e
