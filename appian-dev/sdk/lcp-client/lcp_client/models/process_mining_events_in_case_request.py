from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_mining_filter_set import ProcessMiningFilterSet


T = TypeVar("T", bound="ProcessMiningEventsInCaseRequest")


@_attrs_define
class ProcessMiningEventsInCaseRequest:
    """
    Attributes:
        case_ids (list[int] | Unset):
        filters (ProcessMiningFilterSet | Unset): Set of filters for Cases, Events, and Followers
        include_event_attributes (bool | Unset):  Default: False.
    """

    case_ids: list[int] | Unset = UNSET
    filters: ProcessMiningFilterSet | Unset = UNSET
    include_event_attributes: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        case_ids: list[int] | Unset = UNSET
        if not isinstance(self.case_ids, Unset):
            case_ids = self.case_ids

        filters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.filters, Unset):
            filters = self.filters.to_dict()

        include_event_attributes = self.include_event_attributes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if case_ids is not UNSET:
            field_dict["caseIds"] = case_ids
        if filters is not UNSET:
            field_dict["filters"] = filters
        if include_event_attributes is not UNSET:
            field_dict["includeEventAttributes"] = include_event_attributes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_filter_set import ProcessMiningFilterSet  # noqa: PLC0415

        d = dict(src_dict)
        case_ids = cast(list[int], d.pop("caseIds", UNSET))

        _filters = d.pop("filters", UNSET)
        filters: ProcessMiningFilterSet | Unset
        if isinstance(_filters, Unset):
            filters = UNSET
        else:
            filters = ProcessMiningFilterSet.from_dict(_filters)

        include_event_attributes = d.pop("includeEventAttributes", UNSET)

        process_mining_events_in_case_request = cls(
            case_ids=case_ids,
            filters=filters,
            include_event_attributes=include_event_attributes,
        )

        process_mining_events_in_case_request.additional_properties = d
        return process_mining_events_in_case_request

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
