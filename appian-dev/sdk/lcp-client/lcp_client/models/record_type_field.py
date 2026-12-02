from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.record_type_field_type import RecordTypeFieldType
from ..types import UNSET, Unset

T = TypeVar("T", bound="RecordTypeField")


@_attrs_define
class RecordTypeField:
    """
    Attributes:
        name (str): Field name. Must start with a letter and contain only letters, digits, and underscores.
        type_ (RecordTypeFieldType): Field type. Allowed values: text, long text, extra long text,
            integer, decimal, date, date and time, boolean, user, group, document
        description (None | str | Unset): Description of the field
        display_name (None | str | Unset): Display name shown in the UI. Defaults to the field name if not provided.
        is_primary_key (bool | None | Unset): Whether this field is the primary key. Defaults to false if not provided.
            Default: False.
        uuid (str | Unset): Server-generated unique identifier for this field
    """

    name: str
    type_: RecordTypeFieldType
    description: None | str | Unset = UNSET
    display_name: None | str | Unset = UNSET
    is_primary_key: bool | None | Unset = False
    uuid: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_.value

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        is_primary_key: bool | None | Unset
        if isinstance(self.is_primary_key, Unset):
            is_primary_key = UNSET
        else:
            is_primary_key = self.is_primary_key

        uuid = self.uuid

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "type": type_,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if is_primary_key is not UNSET:
            field_dict["isPrimaryKey"] = is_primary_key
        if uuid is not UNSET:
            field_dict["uuid"] = uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        type_ = RecordTypeFieldType(d.pop("type"))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("displayName", UNSET))

        def _parse_is_primary_key(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_primary_key = _parse_is_primary_key(d.pop("isPrimaryKey", UNSET))

        uuid = d.pop("uuid", UNSET)

        record_type_field = cls(
            name=name,
            type_=type_,
            description=description,
            display_name=display_name,
            is_primary_key=is_primary_key,
            uuid=uuid,
        )

        return record_type_field
