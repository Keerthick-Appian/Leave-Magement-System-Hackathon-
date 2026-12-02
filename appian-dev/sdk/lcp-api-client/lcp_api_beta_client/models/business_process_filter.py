from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.business_process_filter_operator import BusinessProcessFilterOperator
from ..types import UNSET, Unset

T = TypeVar("T", bound="BusinessProcessFilter")


@_attrs_define
class BusinessProcessFilter:
    """A filter applied to a dataset field.

    Attributes:
        field_query_info (list[str]): Ordered array of UUIDs identifying which field this filter applies to. Same format
            as BusinessProcessField.fieldQueryInfo.
        operator (BusinessProcessFilterOperator):
        value (None | str | Unset): Filter value (e.g. a string, number, or date literal).
        secondary_value (None | str | Unset): Upper bound value, used with the BETWEEN operator.
    """

    field_query_info: list[str]
    operator: BusinessProcessFilterOperator
    value: None | str | Unset = UNSET
    secondary_value: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_query_info = self.field_query_info

        operator = self.operator.value

        value: None | str | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        secondary_value: None | str | Unset
        if isinstance(self.secondary_value, Unset):
            secondary_value = UNSET
        else:
            secondary_value = self.secondary_value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "fieldQueryInfo": field_query_info,
                "operator": operator,
            }
        )
        if value is not UNSET:
            field_dict["value"] = value
        if secondary_value is not UNSET:
            field_dict["secondaryValue"] = secondary_value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field_query_info = cast(list[str], d.pop("fieldQueryInfo"))

        operator = BusinessProcessFilterOperator(d.pop("operator"))

        def _parse_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

        def _parse_secondary_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        secondary_value = _parse_secondary_value(d.pop("secondaryValue", UNSET))

        business_process_filter = cls(
            field_query_info=field_query_info,
            operator=operator,
            value=value,
            secondary_value=secondary_value,
        )

        business_process_filter.additional_properties = d
        return business_process_filter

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
