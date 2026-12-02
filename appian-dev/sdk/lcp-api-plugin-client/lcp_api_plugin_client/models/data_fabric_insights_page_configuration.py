from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.data_fabric_insights_page_configuration_context_type import DataFabricInsightsPageConfigurationContextType
from ..types import UNSET, Unset

T = TypeVar("T", bound="DataFabricInsightsPageConfiguration")


@_attrs_define
class DataFabricInsightsPageConfiguration:
    """What a Data Fabric Insights home page shows. It is the one page kind with no targetUuid, so without this the page
    would carry no configuration at all.

        Attributes:
            context_type (DataFabricInsightsPageConfigurationContextType): FULL puts every record type the viewer can see in
                scope. FILTERED limits it to the record types named by contextRecordTypeUuids. Example: FULL.
            context_record_type_uuids (list[str] | Unset): The record types in scope. Required when contextType is FILTERED;
                empty when it is FULL. Example: ['_a-0000ed97-98a4-8000-9bb5-011c48011c48_105467'].
    """

    context_type: DataFabricInsightsPageConfigurationContextType
    context_record_type_uuids: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        context_type = self.context_type.value

        context_record_type_uuids: list[str] | Unset = UNSET
        if not isinstance(self.context_record_type_uuids, Unset):
            context_record_type_uuids = self.context_record_type_uuids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "contextType": context_type,
            }
        )
        if context_record_type_uuids is not UNSET:
            field_dict["contextRecordTypeUuids"] = context_record_type_uuids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        context_type = DataFabricInsightsPageConfigurationContextType(d.pop("contextType"))

        context_record_type_uuids = cast(list[str], d.pop("contextRecordTypeUuids", UNSET))

        data_fabric_insights_page_configuration = cls(
            context_type=context_type,
            context_record_type_uuids=context_record_type_uuids,
        )

        return data_fabric_insights_page_configuration
