from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.business_process_dataset_create import BusinessProcessDatasetCreate


T = TypeVar("T", bound="CreateBusinessProcessRequest")


@_attrs_define
class CreateBusinessProcessRequest:
    """Schema for creating a new business process. Requires a name and both CASE
    and EVENT datasets with valid field mappings. Filters and sync schedule
    can be configured afterward via sub-resource endpoints.

        Attributes:
            name (str): Display name of the business process. Must be non-empty.
            case_dataset (BusinessProcessDatasetCreate): A dataset anchored on a root record type, with field mappings that
                tell
                the mining service how to interpret the data. Used in POST/PUT request bodies.
            event_dataset (BusinessProcessDatasetCreate): A dataset anchored on a root record type, with field mappings that
                tell
                the mining service how to interpret the data. Used in POST/PUT request bodies.
            description (None | str | Unset): Optional description.
            exclude_weekends (bool | None | Unset): Working schedule setting to exclude weekends from duration calculations.
                Default: False.
    """

    name: str
    case_dataset: BusinessProcessDatasetCreate
    event_dataset: BusinessProcessDatasetCreate
    description: None | str | Unset = UNSET
    exclude_weekends: bool | None | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        case_dataset = self.case_dataset.to_dict()

        event_dataset = self.event_dataset.to_dict()

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        exclude_weekends: bool | None | Unset
        if isinstance(self.exclude_weekends, Unset):
            exclude_weekends = UNSET
        else:
            exclude_weekends = self.exclude_weekends

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "caseDataset": case_dataset,
                "eventDataset": event_dataset,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if exclude_weekends is not UNSET:
            field_dict["excludeWeekends"] = exclude_weekends

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.business_process_dataset_create import BusinessProcessDatasetCreate  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        case_dataset = BusinessProcessDatasetCreate.from_dict(d.pop("caseDataset"))

        event_dataset = BusinessProcessDatasetCreate.from_dict(d.pop("eventDataset"))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_exclude_weekends(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        exclude_weekends = _parse_exclude_weekends(d.pop("excludeWeekends", UNSET))

        create_business_process_request = cls(
            name=name,
            case_dataset=case_dataset,
            event_dataset=event_dataset,
            description=description,
            exclude_weekends=exclude_weekends,
        )

        create_business_process_request.additional_properties = d
        return create_business_process_request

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
