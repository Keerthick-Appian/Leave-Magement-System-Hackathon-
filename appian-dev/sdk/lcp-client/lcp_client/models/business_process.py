from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.business_process_dataset import BusinessProcessDataset
    from ..models.business_process_filter_set import BusinessProcessFilterSet
    from ..models.business_process_sync_schedule import BusinessProcessSyncSchedule


T = TypeVar("T", bound="BusinessProcess")


@_attrs_define
class BusinessProcess:
    """Response type for a Business Process. Core properties (appianId, name, description)
    are always returned. Sub-resources are included only when requested via ?expand=.

        Attributes:
            appian_id (str): Unique identifier for this business process.
            name (str): Display name of the business process.
            description (None | str | Unset): Optional description of what this business process represents.
            created_at (datetime.datetime | Unset): Timestamp when this business process was created (ISO 8601).
            modified_at (datetime.datetime | Unset): Timestamp when this business process was last modified (ISO 8601).
            created_by (str | Unset): Username of the user who created this business process.
            modified_by (str | Unset): Username of the user who last modified this business process.
            case_dataset (BusinessProcessDataset | Unset): A dataset anchored on a root record type, with field mappings
                that tell
                the mining service how to interpret the data.
            event_dataset (BusinessProcessDataset | Unset): A dataset anchored on a root record type, with field mappings
                that tell
                the mining service how to interpret the data.
            case_filters (BusinessProcessFilterSet | Unset): A complete filter configuration for a dataset, including the
                combination
                mode and the list of filters.
            event_filters (BusinessProcessFilterSet | Unset): A complete filter configuration for a dataset, including the
                combination
                mode and the list of filters.
            data_sync_schedule (BusinessProcessSyncSchedule | Unset): Controls how frequently the business process re-syncs
                data from its source record types.
            exclude_weekends (bool | None | Unset): Working schedule setting to exclude weekends from duration calculations
                (included when expand=excludeWeekends or expand=all).
            omitted_subresources (list[str] | Unset): Sub-resources that were requested via expand but are omitted from the
                response because the caller
                lacks required privileges (for example, if caseFilters is requested but the caller lacks
                Data Steward access to the record types used in the process).
                Empty when no sub-resources were omitted.
    """

    appian_id: str
    name: str
    description: None | str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    modified_at: datetime.datetime | Unset = UNSET
    created_by: str | Unset = UNSET
    modified_by: str | Unset = UNSET
    case_dataset: BusinessProcessDataset | Unset = UNSET
    event_dataset: BusinessProcessDataset | Unset = UNSET
    case_filters: BusinessProcessFilterSet | Unset = UNSET
    event_filters: BusinessProcessFilterSet | Unset = UNSET
    data_sync_schedule: BusinessProcessSyncSchedule | Unset = UNSET
    exclude_weekends: bool | None | Unset = UNSET
    omitted_subresources: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        appian_id = self.appian_id

        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        modified_at: str | Unset = UNSET
        if not isinstance(self.modified_at, Unset):
            modified_at = self.modified_at.isoformat()

        created_by = self.created_by

        modified_by = self.modified_by

        case_dataset: dict[str, Any] | Unset = UNSET
        if not isinstance(self.case_dataset, Unset):
            case_dataset = self.case_dataset.to_dict()

        event_dataset: dict[str, Any] | Unset = UNSET
        if not isinstance(self.event_dataset, Unset):
            event_dataset = self.event_dataset.to_dict()

        case_filters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.case_filters, Unset):
            case_filters = self.case_filters.to_dict()

        event_filters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.event_filters, Unset):
            event_filters = self.event_filters.to_dict()

        data_sync_schedule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data_sync_schedule, Unset):
            data_sync_schedule = self.data_sync_schedule.to_dict()

        exclude_weekends: bool | None | Unset
        if isinstance(self.exclude_weekends, Unset):
            exclude_weekends = UNSET
        else:
            exclude_weekends = self.exclude_weekends

        omitted_subresources: list[str] | Unset = UNSET
        if not isinstance(self.omitted_subresources, Unset):
            omitted_subresources = self.omitted_subresources

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "appianId": appian_id,
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if modified_at is not UNSET:
            field_dict["modifiedAt"] = modified_at
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if modified_by is not UNSET:
            field_dict["modifiedBy"] = modified_by
        if case_dataset is not UNSET:
            field_dict["caseDataset"] = case_dataset
        if event_dataset is not UNSET:
            field_dict["eventDataset"] = event_dataset
        if case_filters is not UNSET:
            field_dict["caseFilters"] = case_filters
        if event_filters is not UNSET:
            field_dict["eventFilters"] = event_filters
        if data_sync_schedule is not UNSET:
            field_dict["dataSyncSchedule"] = data_sync_schedule
        if exclude_weekends is not UNSET:
            field_dict["excludeWeekends"] = exclude_weekends
        if omitted_subresources is not UNSET:
            field_dict["omittedSubresources"] = omitted_subresources

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.business_process_dataset import BusinessProcessDataset  # noqa: PLC0415
        from ..models.business_process_filter_set import BusinessProcessFilterSet  # noqa: PLC0415
        from ..models.business_process_sync_schedule import BusinessProcessSyncSchedule  # noqa: PLC0415

        d = dict(src_dict)
        appian_id = d.pop("appianId")

        name = d.pop("name")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        _modified_at = d.pop("modifiedAt", UNSET)
        modified_at: datetime.datetime | Unset
        if isinstance(_modified_at, Unset):
            modified_at = UNSET
        else:
            modified_at = datetime.datetime.fromisoformat(_modified_at)

        created_by = d.pop("createdBy", UNSET)

        modified_by = d.pop("modifiedBy", UNSET)

        _case_dataset = d.pop("caseDataset", UNSET)
        case_dataset: BusinessProcessDataset | Unset
        if isinstance(_case_dataset, Unset):
            case_dataset = UNSET
        else:
            case_dataset = BusinessProcessDataset.from_dict(_case_dataset)

        _event_dataset = d.pop("eventDataset", UNSET)
        event_dataset: BusinessProcessDataset | Unset
        if isinstance(_event_dataset, Unset):
            event_dataset = UNSET
        else:
            event_dataset = BusinessProcessDataset.from_dict(_event_dataset)

        _case_filters = d.pop("caseFilters", UNSET)
        case_filters: BusinessProcessFilterSet | Unset
        if isinstance(_case_filters, Unset):
            case_filters = UNSET
        else:
            case_filters = BusinessProcessFilterSet.from_dict(_case_filters)

        _event_filters = d.pop("eventFilters", UNSET)
        event_filters: BusinessProcessFilterSet | Unset
        if isinstance(_event_filters, Unset):
            event_filters = UNSET
        else:
            event_filters = BusinessProcessFilterSet.from_dict(_event_filters)

        _data_sync_schedule = d.pop("dataSyncSchedule", UNSET)
        data_sync_schedule: BusinessProcessSyncSchedule | Unset
        if isinstance(_data_sync_schedule, Unset):
            data_sync_schedule = UNSET
        else:
            data_sync_schedule = BusinessProcessSyncSchedule.from_dict(_data_sync_schedule)

        def _parse_exclude_weekends(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        exclude_weekends = _parse_exclude_weekends(d.pop("excludeWeekends", UNSET))

        omitted_subresources = cast(list[str], d.pop("omittedSubresources", UNSET))

        business_process = cls(
            appian_id=appian_id,
            name=name,
            description=description,
            created_at=created_at,
            modified_at=modified_at,
            created_by=created_by,
            modified_by=modified_by,
            case_dataset=case_dataset,
            event_dataset=event_dataset,
            case_filters=case_filters,
            event_filters=event_filters,
            data_sync_schedule=data_sync_schedule,
            exclude_weekends=exclude_weekends,
            omitted_subresources=omitted_subresources,
        )

        business_process.additional_properties = d
        return business_process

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
