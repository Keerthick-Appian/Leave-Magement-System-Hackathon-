"""Main entry point for Appian DevMCP Server."""

import logging
import sys

import truststore

from .config import LCPConfig
from .server import create_lcp_mcp_server

# Inject OS certificate store before any HTTP clients are created.
# This allows httpx/ssl to trust corporate proxy CAs without disabling
# verification or requiring manual certifi patching.
truststore.inject_into_ssl()

logger = logging.getLogger(__name__)


def main() -> None:
    """Run Appian DevMCP Server."""
    try:
        logging.basicConfig(level=logging.INFO)

        logger.info("Starting Appian DevMCP Server")
        config = LCPConfig()

        if config.config_error:
            logger.error(config.config_error)

        mcp = create_lcp_mcp_server(config)
        mcp.run(transport="stdio")

    except Exception as e:
        logger.error(f"Server error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
