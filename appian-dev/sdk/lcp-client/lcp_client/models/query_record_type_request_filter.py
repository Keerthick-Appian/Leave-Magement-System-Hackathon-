from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.query_record_type_request_filter_operator import QueryRecordTypeRequestFilterOperator
from ..types import UNSET, Unset

T = TypeVar("T", bound="QueryRecordTypeRequestFilter")


@_attrs_define
class QueryRecordTypeRequestFilter:
    """
    Attributes:
        field (str): The string name of the field to be filtered by Example: field4.
        operator (QueryRecordTypeRequestFilterOperator): The filter operator to apply to the data; search is currently
            unsupported
        value (str | Unset): A LcpTypedValue serialized as a JSON string. Uses #t for the type QName, #v for the value,
            and optional #s for a schema hint. For complex types, #t appears alongside the field values rather than wrapping
            them in #v. Use JsonConverter.toJson and JsonConverter.fromJson to produce and consume this format.
             Example: {"#t":"{http://www.appian.com/ae/types/2009}Text","#v":"hello"}.
    """

    field: str
    operator: QueryRecordTypeRequestFilterOperator
    value: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        operator = self.operator.value

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "field": field,
                "operator": operator,
            }
        )
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field = d.pop("field")

        operator = QueryRecordTypeRequestFilterOperator(d.pop("operator"))

        value = d.pop("value", UNSET)

        query_record_type_request_filter = cls(
            field=field,
            operator=operator,
            value=value,
        )

        query_record_type_request_filter.additional_properties = d
        return query_record_type_request_filter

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
