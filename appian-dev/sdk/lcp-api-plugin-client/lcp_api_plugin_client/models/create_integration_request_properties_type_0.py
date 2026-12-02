from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CreateIntegrationRequestPropertiesType0")


@_attrs_define
class CreateIntegrationRequestPropertiesType0:
    """Configuration properties (validated against the operation schema).

    For HTTP integrations with a `multipart/form-data` body, set the body one of
    two ways:
    - `bodyFormParts`: a structured list of `{name, contentType, value}` objects,
      one per form field. Each is compiled into an `a!httpFormPart(...)` call.
      `value` is a raw SAIL expression fragment (e.g. `ri!requirements`, or a
      literal like `true`); `contentType` is the part's MIME type (e.g.
      `"text/plain"`, or `"auto-detect"` for document parts).
    - `bodyContent`: a raw SAIL expression that must evaluate to a list of
      `a!httpFormPart(...)` values. Overrides `bodyFormParts` when set. Use this
      when you need conditional parts, e.g.
      `if(a!isNotNullOrEmpty(ri!file), a!httpFormPart(name: "file", contentType: "auto-detect", value: ri!file), {})`.

    The body is validated before save: unresolved `ri!` references and, for
    multipart, a body that does not evaluate to `a!httpFormPart(...)` values are
    rejected with a 400.

    The path appended to the connected system's base URL comes as a pair of mutually
    exclusive properties, matching the designer's single field with two editing modes:
    `relativePath` for a literal path written exactly as it reads (`/api/v1/users`, no
    expression quoting) and `relativePathExpression` for a computed one
    (`"/pet/" & ri!petId`). Set at most one; setting both is rejected with a 400, and a
    read reports whichever one matches the stored value so a later update cannot flip the
    mode by accident. On create against an OpenAPI connected system, `{placeholder}`
    segments in `relativePath` become Text rule inputs and the path becomes an expression
    over them, exactly as the designer's operation picker does — send `/pet/{petId}` and
    the minted inputs come back in `inputs`.

    Each `headers` and `queryParameters` entry is `{name, value}` for a literal or
    `{name, valueExpression}` for an expression, the same two editing modes the
    designer offers per row. `value` is sent exactly as written, unquoted and unparsed
    (`application/json`); `valueExpression` is evaluated (`ri!token`,
    `"Bearer " & ri!token`), so the literal text `ri!q` and the expression `ri!q` are
    different requests. Set one per entry; setting both is rejected with a 400, as is a
    `value` that is wholly one quoted string (the spelling a literal needed while `value`
    was an expression; a value that really is quoted, such as an ETag, goes in
    `valueExpression`). A read reports whichever one is stored.

    For HTTP integrations that save the response as a document
    (`responseBodyParsing: CONVERT_BINARY`, or `CONVERT_JSON` with
    `convertBase64ToDocument: true`), the destination folder and the document name
    each come as a pair of mutually exclusive properties — a literal
    (`documentFolderUuid`, `documentName`) or an expression
    (`documentFolderExpression`, `documentNameExpression`). Set at most one of each
    pair; setting both is rejected with a 400, as is a `documentFolderUuid` that
    does not name a folder.

    A `CONVERT_JSON` response takes the folder pair plus `documentLocations`, one
    entry per document to create from the body: `{location, name}` or
    `{location, nameExpression}`. `location` is the path to the base64 field written
    from the response root, e.g. `fv!result.body.data.attachment` — a path spelled
    any other way is ignored at runtime and the document is never created, so it is
    rejected with a 400. Locations must be distinct (a repeat cannot be saved in the
    designer either) and there is a limit of 5 entries, matching the designer's grid.
    Omitting `documentLocations` from an update leaves the stored list alone.
    Note that the response-body schema the designer's location picker offers is
    derived from a live Test Request, which the API cannot perform: after writing
    here, the designer shows the location grid as empty until Test Request is
    clicked. The stored locations are unaffected and the integration creates its
    documents regardless.

        Example:
            {'httpMethod': 'GET', 'relativePath': '/orders', 'headers': [{'name': 'Accept', 'value': 'application/json'}],
                'queryParameters': [{'name': 'status', 'valueExpression': 'ri!status'}]}

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        create_integration_request_properties_type_0 = cls()

        create_integration_request_properties_type_0.additional_properties = d
        return create_integration_request_properties_type_0

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
