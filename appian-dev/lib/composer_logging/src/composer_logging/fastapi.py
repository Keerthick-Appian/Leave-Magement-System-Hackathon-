"""FastAPI logging middleware."""

import time
from typing import Callable, Sequence

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response
from starlette.types import ASGIApp

from .context import correlation_id_var, generate_correlation_id
from .http import log_http_request, log_http_response

DEFAULT_EXCLUDE_PATHS = ("/health", "/metrics")


class LoggingMiddleware(BaseHTTPMiddleware):
    """Middleware that logs requests/responses and manages correlation IDs."""

    def __init__(
        self,
        app: ASGIApp,
        dispatch: Callable | None = None,
        exclude_paths: Sequence[str] | None = None,
    ) -> None:
        super().__init__(app, dispatch)
        # Paths matched by prefix, so "/health" also covers "/health/" and "/health/live".
        paths = DEFAULT_EXCLUDE_PATHS if exclude_paths is None else exclude_paths
        self._exclude_prefixes = tuple(paths)

    def _is_excluded(self, path: str) -> bool:
        """Return True when the path should not be logged."""
        # startswith(()) is False, so an empty tuple needs no special case.
        return path.startswith(self._exclude_prefixes)

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        excluded = self._is_excluded(request.url.path)

        # Get or generate correlation ID
        corr_id = request.headers.get("X-Correlation-ID") or generate_correlation_id()
        token = correlation_id_var.set(corr_id)

        start_time = time.perf_counter()

        try:
            # Log request
            if not excluded:
                log_http_request(
                    method=request.method,
                    url=str(request.url),
                    headers=dict(request.headers),
                    query_params=dict(request.query_params) if request.query_params else None,
                )

            # Process request
            response = await call_next(request)

            # Log response
            if not excluded:
                duration_ms = int((time.perf_counter() - start_time) * 1000)
                log_http_response(
                    status=response.status_code,
                    duration_ms=duration_ms,
                    headers=dict(response.headers),
                )

            # Add correlation ID to response
            response.headers["X-Correlation-ID"] = corr_id

            return response
        finally:
            correlation_id_var.reset(token)
