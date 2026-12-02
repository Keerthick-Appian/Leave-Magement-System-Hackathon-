from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.environment import Environment
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    sections: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["sections"] = sections

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/environment",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Environment | Error | None:
    if response.status_code == 200:
        response_200 = Environment.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Environment | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    sections: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Environment | Error]:
    """Get the environment's functions, system rules, plugins, data sources and settings

     Returns what this Appian environment offers, as opposed to what any one application contains. A
    client downloads it once per environment and keeps it, which is why the five unrelated sections come
    back from one request: the cost here is dominated by authentication, not retrieval — the same reason
    `POST /objects/batch` exists.

    **`functions` is the palette, not the evaluator's function table.** It is the set the expression
    editor would offer, which is the set an expression may use. Each entry carries every reason the
    editor might withhold it as a separate field — `hiddenFromAutosuggest`, `hiddenFromDocumentation`,
    `previouslyEvolved` (a superseded version of an evolved function) and `toggledOff` (withheld by
    *this* environment's feature toggles) — rather than being filtered out. A caller checking a saved
    expression and a caller offering a completion want different subsets, and a fact that has been
    applied cannot be un-applied. The editor's fourth test, `isFunctionAllowed`, is a property of the
    editing context and not of the function, so it is not represented at all.

    **`internalFunctions` is the difference between the two lists**: names the evaluator holds that the
    palette does not. A name found only there exists but is not a supported function — a distinct answer
    from both "no such function" and "fine", and the honest one for an application already calling
    something it should not.

    **`systemRules` and `internalSystemRules` are the same split over Appian's own rules**, which the
    `a!` domain resolves exactly as it resolves functions — so `a!richTextHeader` and `a!localVariables`
    are callable while appearing in no function list. Appian ships them in two trees and the trees are
    the split: the visible root and the hidden root, with deprecated rules under the second.
    `systemRules` overlaps `functions` rather than duplicating it, because visible system rules are also
    merged into the palette under the `a` domain; the overlap is not exact, since the palette drops any
    rule this environment's feature toggles withhold. Together the four lists are the callable set,
    which is what lets a caller read a name in none of them as one this environment does not have.

    **`plugins[].functions` holds callable lowercase spellings**, because that is how a plugin's
    expression functions are registered. The other module lists hold **display names**: `smartServices`
    here is not the type id a process model names, and `GET /process-models/node-types` is what answers
    that.

    **A data source's credentials are never returned** — name, uuid and database type only. This
    response is written to a file on a developer's machine.

    **`settings.limits[].value` is the effective limit, and `source` says whether anyone chose it.**
    Appian resolves a configuration key through appian-home.properties, then system properties, then
    `custom.properties`, then the shipped resource bundle, and only then its compiled-in default;
    `value` is the answer at the end of that chain. So a design-time check can quote this site's
    chaining limit or node-instance ceiling instead of a constant of its own — and `source` is what
    separates "this site raised it" from "this is what Appian ships", which is the distinction every
    limit finding in Appian Health Check actually turns on. Reading `custom.properties` alone, which is
    what Health Check does, sees one layer of the five and answers "absent" for a value set in any of
    the other four.

    A section that cannot be read is named in `errors` and omitted rather than failing the request,
    because the five read from unrelated subsystems.

    Args:
        sections (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Environment | Error]
    """

    kwargs = _get_kwargs(
        sections=sections,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    sections: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Environment | Error | None:
    """Get the environment's functions, system rules, plugins, data sources and settings

     Returns what this Appian environment offers, as opposed to what any one application contains. A
    client downloads it once per environment and keeps it, which is why the five unrelated sections come
    back from one request: the cost here is dominated by authentication, not retrieval — the same reason
    `POST /objects/batch` exists.

    **`functions` is the palette, not the evaluator's function table.** It is the set the expression
    editor would offer, which is the set an expression may use. Each entry carries every reason the
    editor might withhold it as a separate field — `hiddenFromAutosuggest`, `hiddenFromDocumentation`,
    `previouslyEvolved` (a superseded version of an evolved function) and `toggledOff` (withheld by
    *this* environment's feature toggles) — rather than being filtered out. A caller checking a saved
    expression and a caller offering a completion want different subsets, and a fact that has been
    applied cannot be un-applied. The editor's fourth test, `isFunctionAllowed`, is a property of the
    editing context and not of the function, so it is not represented at all.

    **`internalFunctions` is the difference between the two lists**: names the evaluator holds that the
    palette does not. A name found only there exists but is not a supported function — a distinct answer
    from both "no such function" and "fine", and the honest one for an application already calling
    something it should not.

    **`systemRules` and `internalSystemRules` are the same split over Appian's own rules**, which the
    `a!` domain resolves exactly as it resolves functions — so `a!richTextHeader` and `a!localVariables`
    are callable while appearing in no function list. Appian ships them in two trees and the trees are
    the split: the visible root and the hidden root, with deprecated rules under the second.
    `systemRules` overlaps `functions` rather than duplicating it, because visible system rules are also
    merged into the palette under the `a` domain; the overlap is not exact, since the palette drops any
    rule this environment's feature toggles withhold. Together the four lists are the callable set,
    which is what lets a caller read a name in none of them as one this environment does not have.

    **`plugins[].functions` holds callable lowercase spellings**, because that is how a plugin's
    expression functions are registered. The other module lists hold **display names**: `smartServices`
    here is not the type id a process model names, and `GET /process-models/node-types` is what answers
    that.

    **A data source's credentials are never returned** — name, uuid and database type only. This
    response is written to a file on a developer's machine.

    **`settings.limits[].value` is the effective limit, and `source` says whether anyone chose it.**
    Appian resolves a configuration key through appian-home.properties, then system properties, then
    `custom.properties`, then the shipped resource bundle, and only then its compiled-in default;
    `value` is the answer at the end of that chain. So a design-time check can quote this site's
    chaining limit or node-instance ceiling instead of a constant of its own — and `source` is what
    separates "this site raised it" from "this is what Appian ships", which is the distinction every
    limit finding in Appian Health Check actually turns on. Reading `custom.properties` alone, which is
    what Health Check does, sees one layer of the five and answers "absent" for a value set in any of
    the other four.

    A section that cannot be read is named in `errors` and omitted rather than failing the request,
    because the five read from unrelated subsystems.

    Args:
        sections (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Environment | Error
    """

    return sync_detailed(
        client=client,
        sections=sections,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    sections: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Environment | Error]:
    """Get the environment's functions, system rules, plugins, data sources and settings

     Returns what this Appian environment offers, as opposed to what any one application contains. A
    client downloads it once per environment and keeps it, which is why the five unrelated sections come
    back from one request: the cost here is dominated by authentication, not retrieval — the same reason
    `POST /objects/batch` exists.

    **`functions` is the palette, not the evaluator's function table.** It is the set the expression
    editor would offer, which is the set an expression may use. Each entry carries every reason the
    editor might withhold it as a separate field — `hiddenFromAutosuggest`, `hiddenFromDocumentation`,
    `previouslyEvolved` (a superseded version of an evolved function) and `toggledOff` (withheld by
    *this* environment's feature toggles) — rather than being filtered out. A caller checking a saved
    expression and a caller offering a completion want different subsets, and a fact that has been
    applied cannot be un-applied. The editor's fourth test, `isFunctionAllowed`, is a property of the
    editing context and not of the function, so it is not represented at all.

    **`internalFunctions` is the difference between the two lists**: names the evaluator holds that the
    palette does not. A name found only there exists but is not a supported function — a distinct answer
    from both "no such function" and "fine", and the honest one for an application already calling
    something it should not.

    **`systemRules` and `internalSystemRules` are the same split over Appian's own rules**, which the
    `a!` domain resolves exactly as it resolves functions — so `a!richTextHeader` and `a!localVariables`
    are callable while appearing in no function list. Appian ships them in two trees and the trees are
    the split: the visible root and the hidden root, with deprecated rules under the second.
    `systemRules` overlaps `functions` rather than duplicating it, because visible system rules are also
    merged into the palette under the `a` domain; the overlap is not exact, since the palette drops any
    rule this environment's feature toggles withhold. Together the four lists are the callable set,
    which is what lets a caller read a name in none of them as one this environment does not have.

    **`plugins[].functions` holds callable lowercase spellings**, because that is how a plugin's
    expression functions are registered. The other module lists hold **display names**: `smartServices`
    here is not the type id a process model names, and `GET /process-models/node-types` is what answers
    that.

    **A data source's credentials are never returned** — name, uuid and database type only. This
    response is written to a file on a developer's machine.

    **`settings.limits[].value` is the effective limit, and `source` says whether anyone chose it.**
    Appian resolves a configuration key through appian-home.properties, then system properties, then
    `custom.properties`, then the shipped resource bundle, and only then its compiled-in default;
    `value` is the answer at the end of that chain. So a design-time check can quote this site's
    chaining limit or node-instance ceiling instead of a constant of its own — and `source` is what
    separates "this site raised it" from "this is what Appian ships", which is the distinction every
    limit finding in Appian Health Check actually turns on. Reading `custom.properties` alone, which is
    what Health Check does, sees one layer of the five and answers "absent" for a value set in any of
    the other four.

    A section that cannot be read is named in `errors` and omitted rather than failing the request,
    because the five read from unrelated subsystems.

    Args:
        sections (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Environment | Error]
    """

    kwargs = _get_kwargs(
        sections=sections,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    sections: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Environment | Error | None:
    """Get the environment's functions, system rules, plugins, data sources and settings

     Returns what this Appian environment offers, as opposed to what any one application contains. A
    client downloads it once per environment and keeps it, which is why the five unrelated sections come
    back from one request: the cost here is dominated by authentication, not retrieval — the same reason
    `POST /objects/batch` exists.

    **`functions` is the palette, not the evaluator's function table.** It is the set the expression
    editor would offer, which is the set an expression may use. Each entry carries every reason the
    editor might withhold it as a separate field — `hiddenFromAutosuggest`, `hiddenFromDocumentation`,
    `previouslyEvolved` (a superseded version of an evolved function) and `toggledOff` (withheld by
    *this* environment's feature toggles) — rather than being filtered out. A caller checking a saved
    expression and a caller offering a completion want different subsets, and a fact that has been
    applied cannot be un-applied. The editor's fourth test, `isFunctionAllowed`, is a property of the
    editing context and not of the function, so it is not represented at all.

    **`internalFunctions` is the difference between the two lists**: names the evaluator holds that the
    palette does not. A name found only there exists but is not a supported function — a distinct answer
    from both "no such function" and "fine", and the honest one for an application already calling
    something it should not.

    **`systemRules` and `internalSystemRules` are the same split over Appian's own rules**, which the
    `a!` domain resolves exactly as it resolves functions — so `a!richTextHeader` and `a!localVariables`
    are callable while appearing in no function list. Appian ships them in two trees and the trees are
    the split: the visible root and the hidden root, with deprecated rules under the second.
    `systemRules` overlaps `functions` rather than duplicating it, because visible system rules are also
    merged into the palette under the `a` domain; the overlap is not exact, since the palette drops any
    rule this environment's feature toggles withhold. Together the four lists are the callable set,
    which is what lets a caller read a name in none of them as one this environment does not have.

    **`plugins[].functions` holds callable lowercase spellings**, because that is how a plugin's
    expression functions are registered. The other module lists hold **display names**: `smartServices`
    here is not the type id a process model names, and `GET /process-models/node-types` is what answers
    that.

    **A data source's credentials are never returned** — name, uuid and database type only. This
    response is written to a file on a developer's machine.

    **`settings.limits[].value` is the effective limit, and `source` says whether anyone chose it.**
    Appian resolves a configuration key through appian-home.properties, then system properties, then
    `custom.properties`, then the shipped resource bundle, and only then its compiled-in default;
    `value` is the answer at the end of that chain. So a design-time check can quote this site's
    chaining limit or node-instance ceiling instead of a constant of its own — and `source` is what
    separates "this site raised it" from "this is what Appian ships", which is the distinction every
    limit finding in Appian Health Check actually turns on. Reading `custom.properties` alone, which is
    what Health Check does, sees one layer of the five and answers "absent" for a value set in any of
    the other four.

    A section that cannot be read is named in `errors` and omitted rather than failing the request,
    because the five read from unrelated subsystems.

    Args:
        sections (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Environment | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            sections=sections,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
