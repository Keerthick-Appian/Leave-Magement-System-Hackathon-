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
        operator (BusinessProcessFilterOperator): The filter operator. Valid operators depend on the field's data type:
            - Text: IN, NOT_IN, STARTS_WITH, NOT_STARTS_WITH, ENDS_WITH, NOT_ENDS_WITH, INCLUDES, NOT_INCLUDES, IS_NULL,
            NOT_NULL
            - Number (Integer/Decimal): EQUALS, NOT_EQUALS, GREATER_THAN, GREATER_THAN_OR_EQUAL, LESS_THAN,
            LESS_THAN_OR_EQUAL, IS_NULL, NOT_NULL
            - Date/Datetime: EQUALS, NOT_EQUALS, GREATER_THAN, GREATER_THAN_OR_EQUAL, LESS_THAN, LESS_THAN_OR_EQUAL,
            IS_THIS, IN_THE_NEXT, RELATIVE, BETWEEN, IS_NULL, NOT_NULL
            - Time: EQUALS, NOT_EQUALS, GREATER_THAN, GREATER_THAN_OR_EQUAL, LESS_THAN, LESS_THAN_OR_EQUAL, BETWEEN,
            IS_NULL, NOT_NULL
            - Boolean: EQUALS, NOT_EQUALS, IS_NULL, NOT_NULL
            - User/Group/Document: IS_NULL, NOT_NULL

            Note: In the Appian UI, IN is displayed as "Equals" and NOT_IN as "Does not equal"
            (text fields), RELATIVE is displayed as "Is in the last" (date/datetime fields),
            and IS_NULL/NOT_NULL are displayed as "Is empty"/"Is not empty".
        values (list[str] | None | Unset): Filter values as an array of strings.

            Cardinality rules:
            - IN, NOT_IN: one or more values allowed
            - BETWEEN: exactly one value required (the lower bound; use secondaryValue for the upper bound)
            - IS_NULL, NOT_NULL: values must be empty or omitted
            - All other operators (EQUALS, NOT_EQUALS, GREATER_THAN, etc.): exactly one value required

            The expected format of each element depends on
            the record field's data type:
            - Text: any string, e.g. "hello"
            - Number (Integer): numeric string (no decimals), e.g. "10"
            - Number (Decimal): decimal string, e.g. "3.14"
            - Boolean: "true" or "false"
            - Date: ISO 8601 date, e.g. "2024-03-15"
            - Date and Time: ISO 8601 datetime, e.g. "2024-03-15T14:30:00.000Z"

            For Date/Datetime fields with the following operators, the value has special meaning:
            - IS_THIS: value is the time unit: "days", "weeks", "months", "quarters", or "years"
            - RELATIVE, IN_THE_NEXT: value is an integer (number of units, e.g. "3")
              and secondaryValue specifies the time unit

            For User, Group, and Document fields, only operators that do not require a value are supported
            (IS_NULL, NOT_NULL). Providing values for these types returns a 400 error.
        secondary_value (None | str | Unset): Secondary filter value. Only used by the following operators (ignored for
            all others):
            - BETWEEN: upper bound value (same format rules as `values`)
            - RELATIVE, IN_THE_NEXT: time unit — "days", "weeks", "months", "quarters", or "years"
    """

    field_query_info: list[str]
    operator: BusinessProcessFilterOperator
    values: list[str] | None | Unset = UNSET
    secondary_value: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_query_info = self.field_query_info

        operator = self.operator.value

        values: list[str] | None | Unset
        if isinstance(self.values, Unset):
            values = UNSET
        elif isinstance(self.values, list):
            values = self.values

        else:
            values = self.values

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
        if values is not UNSET:
            field_dict["values"] = values
        if secondary_value is not UNSET:
            field_dict["secondaryValue"] = secondary_value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field_query_info = cast(list[str], d.pop("fieldQueryInfo"))

        operator = BusinessProcessFilterOperator(d.pop("operator"))

        def _parse_values(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                values_type_0 = cast(list[str], data)

                return values_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        values = _parse_values(d.pop("values", UNSET))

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
            values=values,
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
