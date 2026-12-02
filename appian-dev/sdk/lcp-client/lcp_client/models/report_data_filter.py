from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_data_filter_operator import ReportDataFilterOperator
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportDataFilter")


@_attrs_define
class ReportDataFilter:
    """
    Attributes:
        field_query_info (list[str]):
        operator (ReportDataFilterOperator):
        value (str | Unset): Filter value as a string. The expected format depends on the record field's data type:
            - Text: any string, e.g. "hello"
            - Number (Integer): numeric string (no decimals), e.g. "10"
            - Number (Decimal): decimal string, e.g. "3.14"
            - Boolean: "true" or "false"
            - Date: ISO 8601 date, e.g. "2024-03-15"
            - Date and Time: ISO 8601 datetime, e.g. "2024-03-15T14:30:00.000Z"

            Required for all operators except IS_NULL and NOT_NULL.
        secondary_value (str | Unset): Secondary filter value for range operators (BETWEEN). Same format rules as value.
            Required when operator is BETWEEN.
    """

    field_query_info: list[str]
    operator: ReportDataFilterOperator
    value: str | Unset = UNSET
    secondary_value: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_query_info = self.field_query_info

        operator = self.operator.value

        value = self.value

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

        operator = ReportDataFilterOperator(d.pop("operator"))

        value = d.pop("value", UNSET)

        secondary_value = d.pop("secondaryValue", UNSET)

        report_data_filter = cls(
            field_query_info=field_query_info,
            operator=operator,
            value=value,
            secondary_value=secondary_value,
        )

        report_data_filter.additional_properties = d
        return report_data_filter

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
