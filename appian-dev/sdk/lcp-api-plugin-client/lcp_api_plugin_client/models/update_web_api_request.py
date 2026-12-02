from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.web_api_request_body_type import WebApiRequestBodyType
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateWebAPIRequest")


@_attrs_define
class UpdateWebAPIRequest:
    """
    Attributes:
        name (str | Unset):
        description (None | str | Unset):
        expression (None | str | Unset):
        url_alias (str | Unset):
        http_method (str | Unset):
        request_body_type (None | Unset | WebApiRequestBodyType):
    """

    name: str | Unset = UNSET
    description: None | str | Unset = UNSET
    expression: None | str | Unset = UNSET
    url_alias: str | Unset = UNSET
    http_method: str | Unset = UNSET
    request_body_type: None | Unset | WebApiRequestBodyType = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        expression: None | str | Unset
        if isinstance(self.expression, Unset):
            expression = UNSET
        else:
            expression = self.expression

        url_alias = self.url_alias

        http_method = self.http_method

        request_body_type: None | str | Unset
        if isinstance(self.request_body_type, Unset):
            request_body_type = UNSET
        elif isinstance(self.request_body_type, WebApiRequestBodyType):
            request_body_type = self.request_body_type.value
        else:
            request_body_type = self.request_body_type

        field_dict: dict[str, Any] = {}

        field_dict.update({})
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_expression(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expression = _parse_expression(d.pop("expression", UNSET))

        url_alias = d.pop("urlAlias", UNSET)

        http_method = d.pop("httpMethod", UNSET)

        def _parse_request_body_type(data: object) -> None | Unset | WebApiRequestBodyType:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                request_body_type_type_1 = WebApiRequestBodyType(data)

                return request_body_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WebApiRequestBodyType, data)

        request_body_type = _parse_request_body_type(d.pop("requestBodyType", UNSET))

        update_web_api_request = cls(
            name=name,
            description=description,
            expression=expression,
            url_alias=url_alias,
            http_method=http_method,
            request_body_type=request_body_type,
        )

        return update_web_api_request
