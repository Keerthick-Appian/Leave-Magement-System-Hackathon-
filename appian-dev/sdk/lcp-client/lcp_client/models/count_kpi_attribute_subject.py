from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_kpi_count_subject_type import ReportKpiCountSubjectType

T = TypeVar("T", bound="CountKPIAttributeSubject")


@_attrs_define
class CountKPIAttributeSubject:
    """Count cases that have a specific attribute value. Always counts cases (no OCCURRENCE option). The countOption is
    implicitly CASE.

        Attributes:
            subject_type (ReportKpiCountSubjectType): Discriminator indicating the count KPI subject type.
            business_process_field_appian_id (None | str): The Appian ID of the case attribute (as returned by the Business
                Process API's field listing). May be null in responses if the field was renamed or deleted from the Business
                Process.
            attribute_value (str): The specific attribute value to filter on (e.g., "EMEA", "High").
    """

    subject_type: ReportKpiCountSubjectType
    business_process_field_appian_id: None | str
    attribute_value: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        subject_type = self.subject_type.value

        business_process_field_appian_id: None | str
        business_process_field_appian_id = self.business_process_field_appian_id

        attribute_value = self.attribute_value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "subjectType": subject_type,
                "businessProcessFieldAppianId": business_process_field_appian_id,
                "attributeValue": attribute_value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        subject_type = ReportKpiCountSubjectType(d.pop("subjectType"))

        def _parse_business_process_field_appian_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        business_process_field_appian_id = _parse_business_process_field_appian_id(
            d.pop("businessProcessFieldAppianId")
        )

        attribute_value = d.pop("attributeValue")

        count_kpi_attribute_subject = cls(
            subject_type=subject_type,
            business_process_field_appian_id=business_process_field_appian_id,
            attribute_value=attribute_value,
        )

        count_kpi_attribute_subject.additional_properties = d
        return count_kpi_attribute_subject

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
