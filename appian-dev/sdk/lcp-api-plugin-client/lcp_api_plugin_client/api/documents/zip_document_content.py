from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.document_content_zip_request import DocumentContentZipRequest
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: DocumentContentZipRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/documents/content/zip",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | None:
    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())

        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DocumentContentZipRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error]:
    """Download many documents' bytes as one streamed archive

     Streams one `application/zip` containing the current version of every readable document
    named in the request.

    **Servlet transport only.** Every other operation here answers a string body, because the
    SAIL transport hands it to `a!httpResponse()`. An archive cannot go through that, so this
    operation is served by the servlet directly at
    `POST /suite/plugins/servlet/stateless/lcp-api/documents/content/zip`; calling it through
    the expression-function transport returns 501 saying so. Nothing is buffered whole at any
    point on either side, which is what makes it safe to ask for every document in an
    application at once — and one request for all of them is the only affordable shape, since
    a download's cost is dominated by request count rather than by bytes.

    **POST, and it only reads.** The verb is about request size: a uuid list is far too long
    for a query string, the same reason `POST /objects/batch` is a POST. It follows that a
    read-only plugin installation refuses this operation along with every other POST.

    ## Entries are named by uuid; `_manifest.json` is the map

    Each document arrives as `<uuid>.<extension>`, with an extensionless document getting no
    trailing dot. The uuid is sanitized on the way into the name (anything outside
    `[A-Za-z0-9_-]` becomes an underscore, and the only dot is the extension separator), so a
    name is not always the uuid: read `_manifest.json` and never parse a filename.

    ```json
    {
      "requested": 3,
      "included": 2,
      "maxBytesPerDocument": 26214400,
      "documents": [
        {"uuid": "...9523", "entry": "...9523.txt", "name": "Notes", "extension": "txt", "bytes": 40}
      ],
      "errors": [
        {"uuid": "...9999", "reason": "not_found", "error": "No content with uuid ...9999"}
      ]
    }
    ```

    A document that cannot be read costs that document only. `reason` is one of `not_found`,
    `forbidden`, `not_a_document`, `too_large` or `unexpected`, and a document with an
    `errors` row has no entry in the archive.

    Because the status code is spent as soon as the first entry is written, everything that
    can refuse the whole request — a missing or empty `uuids`, more than 500 of them, a
    non-positive `maxBytesPerDocument` — is decided first and answered as a JSON 400. A
    failure after that point cannot be reported as a status: it stops the stream, leaving an
    archive with no central directory, which every zip reader rejects.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (DocumentContentZipRequest): Which documents' bytes to stream, and how large a single
            document may be.

            A uuid this server cannot read does not fail the request: it becomes an `errors` row in
            the archive's `_manifest.json` and every other document still arrives.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: DocumentContentZipRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | None:
    """Download many documents' bytes as one streamed archive

     Streams one `application/zip` containing the current version of every readable document
    named in the request.

    **Servlet transport only.** Every other operation here answers a string body, because the
    SAIL transport hands it to `a!httpResponse()`. An archive cannot go through that, so this
    operation is served by the servlet directly at
    `POST /suite/plugins/servlet/stateless/lcp-api/documents/content/zip`; calling it through
    the expression-function transport returns 501 saying so. Nothing is buffered whole at any
    point on either side, which is what makes it safe to ask for every document in an
    application at once — and one request for all of them is the only affordable shape, since
    a download's cost is dominated by request count rather than by bytes.

    **POST, and it only reads.** The verb is about request size: a uuid list is far too long
    for a query string, the same reason `POST /objects/batch` is a POST. It follows that a
    read-only plugin installation refuses this operation along with every other POST.

    ## Entries are named by uuid; `_manifest.json` is the map

    Each document arrives as `<uuid>.<extension>`, with an extensionless document getting no
    trailing dot. The uuid is sanitized on the way into the name (anything outside
    `[A-Za-z0-9_-]` becomes an underscore, and the only dot is the extension separator), so a
    name is not always the uuid: read `_manifest.json` and never parse a filename.

    ```json
    {
      "requested": 3,
      "included": 2,
      "maxBytesPerDocument": 26214400,
      "documents": [
        {"uuid": "...9523", "entry": "...9523.txt", "name": "Notes", "extension": "txt", "bytes": 40}
      ],
      "errors": [
        {"uuid": "...9999", "reason": "not_found", "error": "No content with uuid ...9999"}
      ]
    }
    ```

    A document that cannot be read costs that document only. `reason` is one of `not_found`,
    `forbidden`, `not_a_document`, `too_large` or `unexpected`, and a document with an
    `errors` row has no entry in the archive.

    Because the status code is spent as soon as the first entry is written, everything that
    can refuse the whole request — a missing or empty `uuids`, more than 500 of them, a
    non-positive `maxBytesPerDocument` — is decided first and answered as a JSON 400. A
    failure after that point cannot be reported as a status: it stops the stream, leaving an
    archive with no central directory, which every zip reader rejects.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (DocumentContentZipRequest): Which documents' bytes to stream, and how large a single
            document may be.

            A uuid this server cannot read does not fail the request: it becomes an `errors` row in
            the archive's `_manifest.json` and every other document still arrives.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DocumentContentZipRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error]:
    """Download many documents' bytes as one streamed archive

     Streams one `application/zip` containing the current version of every readable document
    named in the request.

    **Servlet transport only.** Every other operation here answers a string body, because the
    SAIL transport hands it to `a!httpResponse()`. An archive cannot go through that, so this
    operation is served by the servlet directly at
    `POST /suite/plugins/servlet/stateless/lcp-api/documents/content/zip`; calling it through
    the expression-function transport returns 501 saying so. Nothing is buffered whole at any
    point on either side, which is what makes it safe to ask for every document in an
    application at once — and one request for all of them is the only affordable shape, since
    a download's cost is dominated by request count rather than by bytes.

    **POST, and it only reads.** The verb is about request size: a uuid list is far too long
    for a query string, the same reason `POST /objects/batch` is a POST. It follows that a
    read-only plugin installation refuses this operation along with every other POST.

    ## Entries are named by uuid; `_manifest.json` is the map

    Each document arrives as `<uuid>.<extension>`, with an extensionless document getting no
    trailing dot. The uuid is sanitized on the way into the name (anything outside
    `[A-Za-z0-9_-]` becomes an underscore, and the only dot is the extension separator), so a
    name is not always the uuid: read `_manifest.json` and never parse a filename.

    ```json
    {
      "requested": 3,
      "included": 2,
      "maxBytesPerDocument": 26214400,
      "documents": [
        {"uuid": "...9523", "entry": "...9523.txt", "name": "Notes", "extension": "txt", "bytes": 40}
      ],
      "errors": [
        {"uuid": "...9999", "reason": "not_found", "error": "No content with uuid ...9999"}
      ]
    }
    ```

    A document that cannot be read costs that document only. `reason` is one of `not_found`,
    `forbidden`, `not_a_document`, `too_large` or `unexpected`, and a document with an
    `errors` row has no entry in the archive.

    Because the status code is spent as soon as the first entry is written, everything that
    can refuse the whole request — a missing or empty `uuids`, more than 500 of them, a
    non-positive `maxBytesPerDocument` — is decided first and answered as a JSON 400. A
    failure after that point cannot be reported as a status: it stops the stream, leaving an
    archive with no central directory, which every zip reader rejects.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (DocumentContentZipRequest): Which documents' bytes to stream, and how large a single
            document may be.

            A uuid this server cannot read does not fail the request: it becomes an `errors` row in
            the archive's `_manifest.json` and every other document still arrives.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: DocumentContentZipRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | None:
    """Download many documents' bytes as one streamed archive

     Streams one `application/zip` containing the current version of every readable document
    named in the request.

    **Servlet transport only.** Every other operation here answers a string body, because the
    SAIL transport hands it to `a!httpResponse()`. An archive cannot go through that, so this
    operation is served by the servlet directly at
    `POST /suite/plugins/servlet/stateless/lcp-api/documents/content/zip`; calling it through
    the expression-function transport returns 501 saying so. Nothing is buffered whole at any
    point on either side, which is what makes it safe to ask for every document in an
    application at once — and one request for all of them is the only affordable shape, since
    a download's cost is dominated by request count rather than by bytes.

    **POST, and it only reads.** The verb is about request size: a uuid list is far too long
    for a query string, the same reason `POST /objects/batch` is a POST. It follows that a
    read-only plugin installation refuses this operation along with every other POST.

    ## Entries are named by uuid; `_manifest.json` is the map

    Each document arrives as `<uuid>.<extension>`, with an extensionless document getting no
    trailing dot. The uuid is sanitized on the way into the name (anything outside
    `[A-Za-z0-9_-]` becomes an underscore, and the only dot is the extension separator), so a
    name is not always the uuid: read `_manifest.json` and never parse a filename.

    ```json
    {
      "requested": 3,
      "included": 2,
      "maxBytesPerDocument": 26214400,
      "documents": [
        {"uuid": "...9523", "entry": "...9523.txt", "name": "Notes", "extension": "txt", "bytes": 40}
      ],
      "errors": [
        {"uuid": "...9999", "reason": "not_found", "error": "No content with uuid ...9999"}
      ]
    }
    ```

    A document that cannot be read costs that document only. `reason` is one of `not_found`,
    `forbidden`, `not_a_document`, `too_large` or `unexpected`, and a document with an
    `errors` row has no entry in the archive.

    Because the status code is spent as soon as the first entry is written, everything that
    can refuse the whole request — a missing or empty `uuids`, more than 500 of them, a
    non-positive `maxBytesPerDocument` — is decided first and answered as a JSON 400. A
    failure after that point cannot be reported as a status: it stops the stream, leaving an
    archive with no central directory, which every zip reader rejects.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (DocumentContentZipRequest): Which documents' bytes to stream, and how large a single
            document may be.

            A uuid this server cannot read does not fail the request: it becomes an `errors` row in
            the archive's `_manifest.json` and every other document still arrives.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
