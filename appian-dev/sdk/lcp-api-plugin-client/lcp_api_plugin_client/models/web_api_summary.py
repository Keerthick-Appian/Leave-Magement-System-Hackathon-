from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.web_api_request_body_type import WebApiRequestBodyType
from ..types import UNSET, Unset

T = TypeVar("T", bound="WebAPISummary")


@_attrs_define
class WebAPISummary:
    """Lightweight summary of a Web API for list responses. Omits the expression field — use GET /web-apis/{uuid} for the
    full object including SAIL expression.

        Attributes:
            uuid (str | Unset): The Appian UUID identifier Example: _a-0000ef01-4394-8000-fc94-7f0000014e7a_12345.
            name (str | Unset): The display name Example: UserForm.
            description (str | Unset): A text description Example: User input form.
            url_alias (str | Unset): URL path segment for the Web API
            http_method (str | Unset): HTTP method (GET, POST, PUT, DELETE, etc.)
            request_body_type (WebApiRequestBodyType | Unset): How the Web API handles request body content. Always one of
                the three named values on read: the stored column has no default, so a Web API created without a request body
                type holds null, and that is reported as NONE rather than passed through. A null sent on create or update is
                likewise coerced to NONE, so there is no way to clear the field back to the empty stored state.
            is_public (bool | Unset):
            logging_enabled (bool | Unset):
    """

    uuid: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    url_alias: str | Unset = UNSET
    http_method: str | Unset = UNSET
    request_body_type: WebApiRequestBodyType | Unset = UNSET
    is_public: bool | Unset = UNSET
    logging_enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        description = self.description

        url_alias = self.url_alias

        http_method = self.http_method

        request_body_type: str | Unset = UNSET
        if not isinstance(self.request_body_type, Unset):
            request_body_type = self.request_body_type.value

        is_public = self.is_public

        logging_enabled = self.logging_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if url_alias is not UNSET:
            field_dict["urlAlias"] = url_alias
        if http_method is not UNSET:
            field_dict["httpMethod"] = http_method
        if request_body_type is not UNSET:
            field_dict["requestBodyType"] = request_body_type
        if is_public is not UNSET:
            field_dict["isPublic"] = is_public
        if logging_enabled is not UNSET:
            field_dict["loggingEnabled"] = logging_enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        url_alias = d.pop("urlAlias", UNSET)

        http_method = d.pop("httpMethod", UNSET)

        _request_body_type = d.pop("requestBodyType", UNSET)
        request_body_type: WebApiRequestBodyType | Unset
        if isinstance(_request_body_type, Unset):
            request_body_type = UNSET
        else:
            request_body_type = WebApiRequestBodyType(_request_body_type)

        is_public = d.pop("isPublic", UNSET)

        logging_enabled = d.pop("loggingEnabled", UNSET)

        web_api_summary = cls(
            uuid=uuid,
            name=name,
            description=description,
            url_alias=url_alias,
            http_method=http_method,
            request_body_type=request_body_type,
            is_public=is_public,
            logging_enabled=logging_enabled,
        )

        web_api_summary.additional_properties = d
        return web_api_summary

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
