from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_process_field_metadata_data_type import ReportProcessFieldMetadataDataType
from ..models.report_process_field_metadata_field_source import ReportProcessFieldMetadataFieldSource

T = TypeVar("T", bound="ReportProcessFieldMetadata")


@_attrs_define
class ReportProcessFieldMetadata:
    """A built-in process field available for use in PROCESS report columns, sorts, and filters.

    Attributes:
        field_reference (str): The constant field identifier to use in column fieldQueryInfo and sort/filter references.
        description (str): Human-readable description of the field.
        data_type (ReportProcessFieldMetadataDataType): The data type of the field values.
        field_source (ReportProcessFieldMetadataFieldSource): Whether this field comes from the case level or the
            activity/event level.
    """

    field_reference: str
    description: str
    data_type: ReportProcessFieldMetadataDataType
    field_source: ReportProcessFieldMetadataFieldSource
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_reference = self.field_reference

        description = self.description

        data_type = self.data_type.value

        field_source = self.field_source.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "fieldReference": field_reference,
                "description": description,
                "dataType": data_type,
                "fieldSource": field_source,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field_reference = d.pop("fieldReference")

        description = d.pop("description")

        data_type = ReportProcessFieldMetadataDataType(d.pop("dataType"))

        field_source = ReportProcessFieldMetadataFieldSource(d.pop("fieldSource"))

        report_process_field_metadata = cls(
            field_reference=field_reference,
            description=description,
            data_type=data_type,
            field_source=field_source,
        )

        report_process_field_metadata.additional_properties = d
        return report_process_field_metadata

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
