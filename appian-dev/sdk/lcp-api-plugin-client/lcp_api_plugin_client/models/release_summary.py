from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReleaseSummary")


@_attrs_define
class ReleaseSummary:
    """Release summary matching the public Release Details REST API response shape.

    Attributes:
        uuid (str | Unset):
        name (str | Unset):
        description (str | Unset):
        is_active (bool | Unset):
        target_release_date (None | str | Unset): Target release date (YYYY-MM-DD), or null.
        number_of_packages (int | Unset): Number of packages associated with the release.
        created_timestamp (int | Unset):
        last_modified_timestamp (int | Unset):
        created_by (None | str | Unset):
        last_modified_by (None | str | Unset):
    """

    uuid: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    is_active: bool | Unset = UNSET
    target_release_date: None | str | Unset = UNSET
    number_of_packages: int | Unset = UNSET
    created_timestamp: int | Unset = UNSET
    last_modified_timestamp: int | Unset = UNSET
    created_by: None | str | Unset = UNSET
    last_modified_by: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        description = self.description

        is_active = self.is_active

        target_release_date: None | str | Unset
        if isinstance(self.target_release_date, Unset):
            target_release_date = UNSET
        else:
            target_release_date = self.target_release_date

        number_of_packages = self.number_of_packages

        created_timestamp = self.created_timestamp

        last_modified_timestamp = self.last_modified_timestamp

        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        else:
            created_by = self.created_by

        last_modified_by: None | str | Unset
        if isinstance(self.last_modified_by, Unset):
            last_modified_by = UNSET
        else:
            last_modified_by = self.last_modified_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if target_release_date is not UNSET:
            field_dict["targetReleaseDate"] = target_release_date
        if number_of_packages is not UNSET:
            field_dict["numberOfPackages"] = number_of_packages
        if created_timestamp is not UNSET:
            field_dict["createdTimestamp"] = created_timestamp
        if last_modified_timestamp is not UNSET:
            field_dict["lastModifiedTimestamp"] = last_modified_timestamp
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if last_modified_by is not UNSET:
            field_dict["lastModifiedBy"] = last_modified_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        is_active = d.pop("isActive", UNSET)

        def _parse_target_release_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        target_release_date = _parse_target_release_date(d.pop("targetReleaseDate", UNSET))

        number_of_packages = d.pop("numberOfPackages", UNSET)

        created_timestamp = d.pop("createdTimestamp", UNSET)

        last_modified_timestamp = d.pop("lastModifiedTimestamp", UNSET)

        def _parse_created_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by = _parse_created_by(d.pop("createdBy", UNSET))

        def _parse_last_modified_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_modified_by = _parse_last_modified_by(d.pop("lastModifiedBy", UNSET))

        release_summary = cls(
            uuid=uuid,
            name=name,
            description=description,
            is_active=is_active,
            target_release_date=target_release_date,
            number_of_packages=number_of_packages,
            created_timestamp=created_timestamp,
            last_modified_timestamp=last_modified_timestamp,
            created_by=created_by,
            last_modified_by=last_modified_by,
        )

        release_summary.additional_properties = d
        return release_summary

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
