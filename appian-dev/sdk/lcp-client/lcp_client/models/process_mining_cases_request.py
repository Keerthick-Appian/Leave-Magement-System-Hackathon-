from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_mining_filter_set import ProcessMiningFilterSet


T = TypeVar("T", bound="ProcessMiningCasesRequest")


@_attrs_define
class ProcessMiningCasesRequest:
    """
    Attributes:
        variant_ids (list[int] | Unset):
        filters (ProcessMiningFilterSet | Unset): Set of filters for Cases, Events, and Followers
        include_case_attributes (bool | Unset):  Default: False.
        include_case_durations (bool | Unset):  Default: False.
        include_variants (bool | Unset):  Default: False.
    """

    variant_ids: list[int] | Unset = UNSET
    filters: ProcessMiningFilterSet | Unset = UNSET
    include_case_attributes: bool | Unset = False
    include_case_durations: bool | Unset = False
    include_variants: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        variant_ids: list[int] | Unset = UNSET
        if not isinstance(self.variant_ids, Unset):
            variant_ids = self.variant_ids

        filters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.filters, Unset):
            filters = self.filters.to_dict()

        include_case_attributes = self.include_case_attributes

        include_case_durations = self.include_case_durations

        include_variants = self.include_variants

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if variant_ids is not UNSET:
            field_dict["variantIds"] = variant_ids
        if filters is not UNSET:
            field_dict["filters"] = filters
        if include_case_attributes is not UNSET:
            field_dict["includeCaseAttributes"] = include_case_attributes
        if include_case_durations is not UNSET:
            field_dict["includeCaseDurations"] = include_case_durations
        if include_variants is not UNSET:
            field_dict["includeVariants"] = include_variants

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_filter_set import ProcessMiningFilterSet  # noqa: PLC0415

        d = dict(src_dict)
        variant_ids = cast(list[int], d.pop("variantIds", UNSET))

        _filters = d.pop("filters", UNSET)
        filters: ProcessMiningFilterSet | Unset
        if isinstance(_filters, Unset):
            filters = UNSET
        else:
            filters = ProcessMiningFilterSet.from_dict(_filters)

        include_case_attributes = d.pop("includeCaseAttributes", UNSET)

        include_case_durations = d.pop("includeCaseDurations", UNSET)

        include_variants = d.pop("includeVariants", UNSET)

        process_mining_cases_request = cls(
            variant_ids=variant_ids,
            filters=filters,
            include_case_attributes=include_case_attributes,
            include_case_durations=include_case_durations,
            include_variants=include_variants,
        )

        process_mining_cases_request.additional_properties = d
        return process_mining_cases_request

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
