"""Configuration management for Appian DevMCP Server."""

import os

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class LCPConfig(BaseSettings):
    """LCP API configuration."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # LCP API URL
    lcp_url: str = ""

    @field_validator("lcp_url")
    @classmethod
    def validate_api_url(cls, v: str) -> str:
        """Strip whitespace from LCP API URL."""
        return v.strip()

    @property
    def config_error(self) -> str | None:
        """Return an actionable error message if config is invalid, else None.

        Checks:
        - LCP_URL is set (required for all operations)
        - PASSWORD/LCP_PASSWORD not set unless LCP_AUTH_METHOD=basic
        """
        if not self.lcp_url:
            return (
                "Configuration error: LCP_URL is not set.\n\n"
                "Set LCP_URL to your Appian site URL (e.g. https://mysite.appiancloud.com) "
                "in your environment or .env file."
            )

        auth_raw = os.environ.get("LCP_AUTH_METHOD", "").strip().lower()
        if auth_raw == "basic":
            return None

        # Only flag password vars when LCP_AUTH_METHOD is not explicitly set.
        # If someone explicitly sets LCP_AUTH_METHOD=browser, they know what
        # they're doing (browser auth uses the password for Playwright login).
        if auth_raw:
            return None

        password_vars = [
            v for v in ("PASSWORD", "LCP_PASSWORD") if os.environ.get(v, "").strip()
        ]
        if password_vars:
            return (
                f"Configuration error: {', '.join(password_vars)} is set but "
                f"LCP_AUTH_METHOD is not set (defaults to 'browser').\n\n"
                f"The default auth method changed to 'browser'. To fix this, either:\n"
                f"  • Remove {', '.join(password_vars)} from your environment or .env file\n"
                f"  • Or set LCP_AUTH_METHOD=basic if you still need basic auth"
            )
        return None

    @property
    def base_url(self) -> str:
        """Return full LCP API URL from LCP_URL + LCP_API_PATH."""
        url = self.lcp_url.rstrip("/")
        path = (
            os.environ.get("LCP_API_PATH", "/suite/plugins/servlet/stateless/lcp-api").strip().rstrip("/")
        )
        return f"{url}{path}"

    @property
    def lcp_base_url(self) -> str:
        """Return full LCP API URL."""
        url = self.lcp_url.rstrip("/")
        return f"{url}/suite/lcp/api"

    @property
    def auth_method(self) -> str:
        """Plugin-client auth method: 'browser' (default) or 'basic'."""
        return os.environ.get("LCP_AUTH_METHOD", "browser").strip().lower()

    @property
    def tool_profile(self) -> str:
        """Which tool surface to expose: 'full' (default) or 'local'.

        'local' hides the tools DevMCP Local owns — see tool_profiles.py for the list
        and the reason each survivor survives. Raises ValueError on an unknown value.
        """
        from .tool_profiles import resolve_profile

        return resolve_profile()

    @property
    def signin_path(self) -> str:
        """Sign-in path opened for browser SSO (e.g. '/suite/?signin=my-saml')."""
        return os.environ.get("LCP_SIGNIN_PATH", "/suite/").strip()

    @property
    def cookie_path(self) -> str:
        """Override path for the persisted session-cookie file (browser auth)."""
        return os.environ.get("LCP_COOKIE_PATH", "").strip()

    @property
    def browser_profile_path(self) -> str:
        """Override path for the persistent Chromium profile (browser auth)."""
        return os.environ.get("LCP_BROWSER_PROFILE_PATH", "").strip()

    @property
    def auth_landing_path(self) -> str:
        """Custom post-login landing page path for browser auth.

        Only needed when the Appian instance has a custom default landing page
        that differs from the standard /suite/tempo or /suite/design. The value
        should be the URL path the browser lands on after a successful login,
        e.g. '/suite/sites/my-portal'.
        """
        return os.environ.get("LCP_AUTH_LANDING_PATH", "").strip()

    @property
    def browser_channel(self) -> str:
        """Playwright browser channel (e.g. 'msedge', 'chrome') to use a system browser.

        When set, Playwright uses the specified system-installed browser instead
        of its managed Chromium, bypassing the need for ``playwright install``.
        Useful in corporate environments where the Playwright CDN is blocked.
        """
        return os.environ.get("LCP_BROWSER_CHANNEL", "").strip()

    @property
    def username(self) -> str:
        """Appian username for basic auth or cookie store lookup."""
        return os.environ.get("USERNAME", "").strip()

    @property
    def password(self) -> str:
        """Appian password for basic auth."""
        return os.environ.get("PASSWORD", "").strip()
