from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dashboard_filter_config_source_type import DashboardFilterConfigSourceType

T = TypeVar("T", bound="DashboardFilterConfig")


@_attrs_define
class DashboardFilterConfig:
    """Maps a filter to a field on a data source. The sourceType determines
    how sourceUuid and fieldIdentifier are interpreted.

        Attributes:
            source_type (DashboardFilterConfigSourceType): Type of data source backing this filter.
            source_uuid (str): Identifier of the data source (record type or mining process).
            field_identifier (str): For RECORD_TYPE, a dot-separated field query info path. For MINING_PROCESS, the Business
                Process field Appian ID.
    """

    source_type: DashboardFilterConfigSourceType
    source_uuid: str
    field_identifier: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_type = self.source_type.value

        source_uuid = self.source_uuid

        field_identifier = self.field_identifier

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sourceType": source_type,
                "sourceUuid": source_uuid,
                "fieldIdentifier": field_identifier,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_type = DashboardFilterConfigSourceType(d.pop("sourceType"))

        source_uuid = d.pop("sourceUuid")

        field_identifier = d.pop("fieldIdentifier")

        dashboard_filter_config = cls(
            source_type=source_type,
            source_uuid=source_uuid,
            field_identifier=field_identifier,
        )

        dashboard_filter_config.additional_properties = d
        return dashboard_filter_config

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
