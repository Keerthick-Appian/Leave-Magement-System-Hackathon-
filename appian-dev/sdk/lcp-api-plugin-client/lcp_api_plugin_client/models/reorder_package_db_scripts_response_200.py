from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReorderPackageDbScriptsResponse200")


@_attrs_define
class ReorderPackageDbScriptsResponse200:
    """
    Attributes:
        package_uuid (str | Unset):
        script_doc_ids (list[int] | Unset):
        reordered (bool | Unset):
    """

    package_uuid: str | Unset = UNSET
    script_doc_ids: list[int] | Unset = UNSET
    reordered: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        package_uuid = self.package_uuid

        script_doc_ids: list[int] | Unset = UNSET
        if not isinstance(self.script_doc_ids, Unset):
            script_doc_ids = self.script_doc_ids

        reordered = self.reordered

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if package_uuid is not UNSET:
            field_dict["packageUuid"] = package_uuid
        if script_doc_ids is not UNSET:
            field_dict["scriptDocIds"] = script_doc_ids
        if reordered is not UNSET:
            field_dict["reordered"] = reordered

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        package_uuid = d.pop("packageUuid", UNSET)

        script_doc_ids = cast(list[int], d.pop("scriptDocIds", UNSET))

        reordered = d.pop("reordered", UNSET)

        reorder_package_db_scripts_response_200 = cls(
            package_uuid=package_uuid,
            script_doc_ids=script_doc_ids,
            reordered=reordered,
        )

        reorder_package_db_scripts_response_200.additional_properties = d
        return reorder_package_db_scripts_response_200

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
