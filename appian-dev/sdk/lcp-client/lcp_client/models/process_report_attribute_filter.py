from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.process_report_attribute_filter_operator import ProcessReportAttributeFilterOperator
from ..models.report_process_filter_type import ReportProcessFilterType

T = TypeVar("T", bound="ProcessReportAttributeFilter")


@_attrs_define
class ProcessReportAttributeFilter:
    """Filter cases by a categorical attribute value. For example, include only cases where "region" equals "EMEA".

    Attributes:
        filter_type (ReportProcessFilterType): Discriminator indicating the process report filter type.
        business_process_field_appian_id (None | str): The Appian ID of the case attribute to filter on (as returned by
            the Business Process API's field listing). May be null in responses if the field was renamed or deleted from the
            Business Process.
        operator (ProcessReportAttributeFilterOperator): Whether to include or exclude cases matching the attribute
            values.
        attribute_values (list[str]): The attribute values to match. Multiple values are OR'd together (e.g., ["Appian",
            "CustomerGA"] matches cases where the attribute equals either value). The empty string "" is the sentinel for
            "<No Value>" as selectable in the UI; include it alongside other values to match both (e.g., ["EMEA", ""]
            matches cases where the attribute equals "EMEA" or has no value). To match only cases with no value, send [""].
    """

    filter_type: ReportProcessFilterType
    business_process_field_appian_id: None | str
    operator: ProcessReportAttributeFilterOperator
    attribute_values: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        filter_type = self.filter_type.value

        business_process_field_appian_id: None | str
        business_process_field_appian_id = self.business_process_field_appian_id

        operator = self.operator.value

        attribute_values = self.attribute_values

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "filterType": filter_type,
                "businessProcessFieldAppianId": business_process_field_appian_id,
                "operator": operator,
                "attributeValues": attribute_values,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        filter_type = ReportProcessFilterType(d.pop("filterType"))

        def _parse_business_process_field_appian_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        business_process_field_appian_id = _parse_business_process_field_appian_id(
            d.pop("businessProcessFieldAppianId")
        )

        operator = ProcessReportAttributeFilterOperator(d.pop("operator"))

        attribute_values = cast(list[str], d.pop("attributeValues"))

        process_report_attribute_filter = cls(
            filter_type=filter_type,
            business_process_field_appian_id=business_process_field_appian_id,
            operator=operator,
            attribute_values=attribute_values,
        )

        process_report_attribute_filter.additional_properties = d
        return process_report_attribute_filter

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
