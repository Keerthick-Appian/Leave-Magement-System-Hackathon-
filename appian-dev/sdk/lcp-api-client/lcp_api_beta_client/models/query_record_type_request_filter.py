from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.query_record_type_request_filter_operator import QueryRecordTypeRequestFilterOperator
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.query_record_type_request_filter_value import QueryRecordTypeRequestFilterValue


T = TypeVar("T", bound="QueryRecordTypeRequestFilter")


@_attrs_define
class QueryRecordTypeRequestFilter:
    """
    Attributes:
        field (str): The string name of the field to be filtered by Example: field4.
        operator (QueryRecordTypeRequestFilterOperator): The filter operator to apply to the data; search is currently
            unsupported
        value (QueryRecordTypeRequestFilterValue | Unset): The value to compare to the given field using the given
            operator; can be of any type
    """

    field: str
    operator: QueryRecordTypeRequestFilterOperator
    value: QueryRecordTypeRequestFilterValue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        operator = self.operator.value

        value: dict[str, Any] | Unset = UNSET
        if not isinstance(self.value, Unset):
            value = self.value.to_dict()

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
        from ..models.query_record_type_request_filter_value import QueryRecordTypeRequestFilterValue  # noqa: PLC0415

        d = dict(src_dict)
        field = d.pop("field")

        operator = QueryRecordTypeRequestFilterOperator(d.pop("operator"))

        _value = d.pop("value", UNSET)
        value: QueryRecordTypeRequestFilterValue | Unset
        if isinstance(_value, Unset):
            value = UNSET
        else:
            value = QueryRecordTypeRequestFilterValue.from_dict(_value)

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
