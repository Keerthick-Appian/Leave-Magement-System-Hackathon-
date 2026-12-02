from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_mining_case_case_attributes_item import ProcessMiningCaseCaseAttributesItem
    from ..models.process_mining_case_durations import ProcessMiningCaseDurations


T = TypeVar("T", bound="ProcessMiningCase")


@_attrs_define
class ProcessMiningCase:
    """
    Attributes:
        case_id (int):
        case_name (str | Unset):
        durations (ProcessMiningCaseDurations | Unset):
        case_attributes (list[ProcessMiningCaseCaseAttributesItem] | Unset):
        variant_id (str | Unset):
    """

    case_id: int
    case_name: str | Unset = UNSET
    durations: ProcessMiningCaseDurations | Unset = UNSET
    case_attributes: list[ProcessMiningCaseCaseAttributesItem] | Unset = UNSET
    variant_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        case_id = self.case_id

        case_name = self.case_name

        durations: dict[str, Any] | Unset = UNSET
        if not isinstance(self.durations, Unset):
            durations = self.durations.to_dict()

        case_attributes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.case_attributes, Unset):
            case_attributes = []
            for case_attributes_item_data in self.case_attributes:
                case_attributes_item = case_attributes_item_data.to_dict()
                case_attributes.append(case_attributes_item)

        variant_id = self.variant_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "caseId": case_id,
            }
        )
        if case_name is not UNSET:
            field_dict["caseName"] = case_name
        if durations is not UNSET:
            field_dict["durations"] = durations
        if case_attributes is not UNSET:
            field_dict["caseAttributes"] = case_attributes
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_case_case_attributes_item import ProcessMiningCaseCaseAttributesItem  # noqa: PLC0415
        from ..models.process_mining_case_durations import ProcessMiningCaseDurations  # noqa: PLC0415

        d = dict(src_dict)
        case_id = d.pop("caseId")

        case_name = d.pop("caseName", UNSET)

        _durations = d.pop("durations", UNSET)
        durations: ProcessMiningCaseDurations | Unset
        if isinstance(_durations, Unset):
            durations = UNSET
        else:
            durations = ProcessMiningCaseDurations.from_dict(_durations)

        _case_attributes = d.pop("caseAttributes", UNSET)
        case_attributes: list[ProcessMiningCaseCaseAttributesItem] | Unset = UNSET
        if _case_attributes is not UNSET:
            case_attributes = []
            for case_attributes_item_data in _case_attributes:
                case_attributes_item = ProcessMiningCaseCaseAttributesItem.from_dict(case_attributes_item_data)

                case_attributes.append(case_attributes_item)

        variant_id = d.pop("variantId", UNSET)

        process_mining_case = cls(
            case_id=case_id,
            case_name=case_name,
            durations=durations,
            case_attributes=case_attributes,
            variant_id=variant_id,
        )

        process_mining_case.additional_properties = d
        return process_mining_case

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
