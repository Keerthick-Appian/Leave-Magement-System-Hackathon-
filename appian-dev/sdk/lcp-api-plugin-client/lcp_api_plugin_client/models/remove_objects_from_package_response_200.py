from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.remove_objects_from_package_response_200_errors_item import (
        RemoveObjectsFromPackageResponse200ErrorsItem,
    )


T = TypeVar("T", bound="RemoveObjectsFromPackageResponse200")


@_attrs_define
class RemoveObjectsFromPackageResponse200:
    """
    Attributes:
        success (bool | Unset):
        removed (int | Unset):
        requested (int | Unset):
        package_uuid (str | Unset):
        message (str | Unset):
        errors (list[RemoveObjectsFromPackageResponse200ErrorsItem] | Unset):
    """

    success: bool | Unset = UNSET
    removed: int | Unset = UNSET
    requested: int | Unset = UNSET
    package_uuid: str | Unset = UNSET
    message: str | Unset = UNSET
    errors: list[RemoveObjectsFromPackageResponse200ErrorsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        removed = self.removed

        requested = self.requested

        package_uuid = self.package_uuid

        message = self.message

        errors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = []
            for errors_item_data in self.errors:
                errors_item = errors_item_data.to_dict()
                errors.append(errors_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if success is not UNSET:
            field_dict["success"] = success
        if removed is not UNSET:
            field_dict["removed"] = removed
        if requested is not UNSET:
            field_dict["requested"] = requested
        if package_uuid is not UNSET:
            field_dict["packageUuid"] = package_uuid
        if message is not UNSET:
            field_dict["message"] = message
        if errors is not UNSET:
            field_dict["errors"] = errors

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.remove_objects_from_package_response_200_errors_item import (
            RemoveObjectsFromPackageResponse200ErrorsItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        success = d.pop("success", UNSET)

        removed = d.pop("removed", UNSET)

        requested = d.pop("requested", UNSET)

        package_uuid = d.pop("packageUuid", UNSET)

        message = d.pop("message", UNSET)

        _errors = d.pop("errors", UNSET)
        errors: list[RemoveObjectsFromPackageResponse200ErrorsItem] | Unset = UNSET
        if _errors is not UNSET:
            errors = []
            for errors_item_data in _errors:
                errors_item = RemoveObjectsFromPackageResponse200ErrorsItem.from_dict(errors_item_data)

                errors.append(errors_item)

        remove_objects_from_package_response_200 = cls(
            success=success,
            removed=removed,
            requested=requested,
            package_uuid=package_uuid,
            message=message,
            errors=errors,
        )

        remove_objects_from_package_response_200.additional_properties = d
        return remove_objects_from_package_response_200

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
