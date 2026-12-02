from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.design_object_summary_object_type import DesignObjectSummaryObjectType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.design_object_summary_capabilities import DesignObjectSummaryCapabilities


T = TypeVar("T", bound="DesignObjectSummary")


@_attrs_define
class DesignObjectSummary:
    """
    Attributes:
        appian_id (str): Appian identifier for the design object (UUID for agents, Appian ID for legacy objects)
        name (str): Name of the design object
        object_type (DesignObjectSummaryObjectType): The type of design object
        capabilities (DesignObjectSummaryCapabilities): Capability flags for the design object
        description (None | str | Unset): Description of the design object
    """

    appian_id: str
    name: str
    object_type: DesignObjectSummaryObjectType
    capabilities: DesignObjectSummaryCapabilities
    description: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        appian_id = self.appian_id

        name = self.name

        object_type = self.object_type.value

        capabilities = self.capabilities.to_dict()

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "appianId": appian_id,
                "name": name,
                "objectType": object_type,
                "capabilities": capabilities,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.design_object_summary_capabilities import DesignObjectSummaryCapabilities  # noqa: PLC0415

        d = dict(src_dict)
        appian_id = d.pop("appianId")

        name = d.pop("name")

        object_type = DesignObjectSummaryObjectType(d.pop("objectType"))

        capabilities = DesignObjectSummaryCapabilities.from_dict(d.pop("capabilities"))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        design_object_summary = cls(
            appian_id=appian_id,
            name=name,
            object_type=object_type,
            capabilities=capabilities,
            description=description,
        )

        design_object_summary.additional_properties = d
        return design_object_summary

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
