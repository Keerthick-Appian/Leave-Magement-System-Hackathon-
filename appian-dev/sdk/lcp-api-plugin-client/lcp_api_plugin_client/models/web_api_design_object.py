from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.web_api_request_body_type import WebApiRequestBodyType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rest_metadata import RestMetadata


T = TypeVar("T", bound="WebAPIDesignObject")


@_attrs_define
class WebAPIDesignObject:
    """A Web API is an HTTP endpoint definition that developers create to expose
    application logic as RESTful services.

        Attributes:
            uuid (str | Unset): Appian UUID
            name (str | Unset):
            description (str | Unset):
            expression (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation (parse +
                eval). Invalid expressions are rejected with HTTP 400.
            url_alias (str | Unset): URL path segment for the Web API
            http_method (str | Unset): HTTP method (GET, POST, PUT, DELETE, etc.)
            request_body_type (WebApiRequestBodyType | Unset): How the Web API handles request body content. Always one of
                the three named values on read: the stored column has no default, so a Web API created without a request body
                type holds null, and that is reported as NONE rather than passed through. A null sent on create or update is
                likewise coerced to NONE, so there is no way to clear the field back to the empty stored state.
            is_public (bool | Unset): Whether the Web API is publicly accessible. Absent when a past version was requested
                via the ``version`` parameter: this flag is not persisted per version, so its historical value is unknown (not
                false). A past version is therefore not a complete snapshot — read the current version for the live value before
                restoring, and do not treat its absence as a change when comparing versions.
            logging_enabled (bool | Unset):
            field_rest (RestMetadata | Unset): Response metadata including the Designer URL for this object. Present on get,
                create, and update responses for design objects.
    """

    uuid: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    expression: str | Unset = UNSET
    url_alias: str | Unset = UNSET
    http_method: str | Unset = UNSET
    request_body_type: WebApiRequestBodyType | Unset = UNSET
    is_public: bool | Unset = UNSET
    logging_enabled: bool | Unset = UNSET
    field_rest: RestMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        description = self.description

        expression = self.expression

        url_alias = self.url_alias

        http_method = self.http_method

        request_body_type: str | Unset = UNSET
        if not isinstance(self.request_body_type, Unset):
            request_body_type = self.request_body_type.value

        is_public = self.is_public

        logging_enabled = self.logging_enabled

        field_rest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_rest, Unset):
            field_rest = self.field_rest.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if expression is not UNSET:
            field_dict["expression"] = expression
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
        if field_rest is not UNSET:
            field_dict["_rest"] = field_rest

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rest_metadata import RestMetadata  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        expression = d.pop("expression", UNSET)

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

        _field_rest = d.pop("_rest", UNSET)
        field_rest: RestMetadata | Unset
        if isinstance(_field_rest, Unset):
            field_rest = UNSET
        else:
            field_rest = RestMetadata.from_dict(_field_rest)

        web_api_design_object = cls(
            uuid=uuid,
            name=name,
            description=description,
            expression=expression,
            url_alias=url_alias,
            http_method=http_method,
            request_body_type=request_body_type,
            is_public=is_public,
            logging_enabled=logging_enabled,
            field_rest=field_rest,
        )

        web_api_design_object.additional_properties = d
        return web_api_design_object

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
