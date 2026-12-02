from __future__ import annotations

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
    """

    appian_id: str
    name: str
    description: None | str | Unset = UNSET
    case_dataset: BusinessProcessDataset | Unset = UNSET
    event_dataset: BusinessProcessDataset | Unset = UNSET
    case_filters: BusinessProcessFilterSet | Unset = UNSET
    event_filters: BusinessProcessFilterSet | Unset = UNSET
    data_sync_schedule: BusinessProcessSyncSchedule | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        appian_id = self.appian_id

        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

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

        business_process = cls(
            appian_id=appian_id,
            name=name,
            description=description,
            case_dataset=case_dataset,
            event_dataset=event_dataset,
            case_filters=case_filters,
            event_filters=event_filters,
            data_sync_schedule=data_sync_schedule,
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
