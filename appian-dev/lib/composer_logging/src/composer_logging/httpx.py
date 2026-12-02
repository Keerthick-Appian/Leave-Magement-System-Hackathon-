"""httpx client wrapper with logging."""

import time
from typing import Any

import httpx

from .context import correlation_id_var
from .http import log_http_request, log_http_response


class LoggingClient:
    """httpx client wrapper that logs requests/responses and propagates correlation IDs."""

    def __init__(self, **kwargs: Any):
        self._client = httpx.AsyncClient(**kwargs)

    async def __aenter__(self) -> "LoggingClient":
        await self._client.__aenter__()
        return self

    async def __aexit__(self, *args: Any) -> None:
        await self._client.__aexit__(*args)

    async def request(
        self,
        method: str,
        url: str,
        **kwargs: Any,
    ) -> httpx.Response:
        """Make an HTTP request with logging."""
        # Add correlation ID header
        headers = kwargs.pop("headers", {}) or {}
        if corr_id := correlation_id_var.get():
            headers["X-Correlation-ID"] = corr_id
        kwargs["headers"] = headers

        # Log request
        log_http_request(
            method=method,
            url=url,
            headers=headers,
            body=kwargs.get("json") or kwargs.get("content"),
        )

        # Make request
        start_time = time.perf_counter()
        response = await self._client.request(method, url, **kwargs)
        duration_ms = int((time.perf_counter() - start_time) * 1000)

        # Log response
        log_http_response(
            status=response.status_code,
            duration_ms=duration_ms,
            headers=dict(response.headers),
        )

        return response

    async def get(self, url: str, **kwargs: Any) -> httpx.Response:
        return await self.request("GET", url, **kwargs)

    async def post(self, url: str, **kwargs: Any) -> httpx.Response:
        return await self.request("POST", url, **kwargs)

    async def put(self, url: str, **kwargs: Any) -> httpx.Response:
        return await self.request("PUT", url, **kwargs)

    async def patch(self, url: str, **kwargs: Any) -> httpx.Response:
        return await self.request("PATCH", url, **kwargs)

    async def delete(self, url: str, **kwargs: Any) -> httpx.Response:
        return await self.request("DELETE", url, **kwargs)
