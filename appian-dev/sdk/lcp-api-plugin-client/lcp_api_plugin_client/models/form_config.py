from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.form_config_input_map import FormConfigInputMap


T = TypeVar("T", bound="FormConfig")


@_attrs_define
class FormConfig:
    """Form configuration for attended nodes.

    Attributes:
        interface_uuid (str): UUID of the form interface
        input_map (FormConfigInputMap | Unset): Maps interface inputs to their data sources. Keys are interface input
            names (without ri! prefix). Values depend on context:
            For start forms: values are process variable names (without pv! prefix). The form bidirectionally syncs with PVs
            — user input flows back to the PV on submission automatically.
            For task forms: values are typically ACP names defined in customInputs (from the Data tab). Each ACP's
            expression provides data into the form; its saveInto (if set in customInputs) writes user changes back to a PV
            on submission. Without saveInto, data flows one-way in only. Values may also be expressions (e.g. =pv!myVar) in
            existing configurations — these provide read-only form input with no write-back path.
            Required when interfaceUuid is provided.
    """

    interface_uuid: str
    input_map: FormConfigInputMap | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        interface_uuid = self.interface_uuid

        input_map: dict[str, Any] | Unset = UNSET
        if not isinstance(self.input_map, Unset):
            input_map = self.input_map.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "interfaceUuid": interface_uuid,
            }
        )
        if input_map is not UNSET:
            field_dict["inputMap"] = input_map

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.form_config_input_map import FormConfigInputMap  # noqa: PLC0415

        d = dict(src_dict)
        interface_uuid = d.pop("interfaceUuid")

        _input_map = d.pop("inputMap", UNSET)
        input_map: FormConfigInputMap | Unset
        if isinstance(_input_map, Unset):
            input_map = UNSET
        else:
            input_map = FormConfigInputMap.from_dict(_input_map)

        form_config = cls(
            interface_uuid=interface_uuid,
            input_map=input_map,
        )

        return form_config
