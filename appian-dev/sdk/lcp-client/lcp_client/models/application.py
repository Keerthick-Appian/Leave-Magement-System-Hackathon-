from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application_content_reference import ApplicationContentReference


T = TypeVar("T", bound="Application")


@_attrs_define
class Application:
    """An Appian application — a logical grouping of design objects.

    Attributes:
        id (str): Unique identifier of the application.
        name (str): Name of the application.
        created_at (datetime.datetime): When the application was created.
        description (None | str | Unset): Description of the application.
        prefix (None | str | Unset): Application prefix used for naming objects within this application (e.g., "TK").
            Set at creation time.
        updated_at (datetime.datetime | None | Unset): When the application was last modified.
        url_identifier (str | Unset): URL-safe slug used to access the application by URL.
        created_by (str | Unset): Username of the application creator.
        contents (list[ApplicationContentReference] | None | Unset): Design objects belonging to this application.
            Omitted or null unless ?expand=contents is specified; when specified, populated with the full list (which may
            itself be empty if the application has no members).
    """

    id: str
    name: str
    created_at: datetime.datetime
    description: None | str | Unset = UNSET
    prefix: None | str | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    url_identifier: str | Unset = UNSET
    created_by: str | Unset = UNSET
    contents: list[ApplicationContentReference] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        created_at = self.created_at.isoformat()

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        prefix: None | str | Unset
        if isinstance(self.prefix, Unset):
            prefix = UNSET
        else:
            prefix = self.prefix

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        url_identifier = self.url_identifier

        created_by = self.created_by

        contents: list[dict[str, Any]] | None | Unset
        if isinstance(self.contents, Unset):
            contents = UNSET
        elif isinstance(self.contents, list):
            contents = []
            for contents_type_0_item_data in self.contents:
                contents_type_0_item = contents_type_0_item_data.to_dict()
                contents.append(contents_type_0_item)

        else:
            contents = self.contents

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "createdAt": created_at,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if url_identifier is not UNSET:
            field_dict["urlIdentifier"] = url_identifier
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if contents is not UNSET:
            field_dict["contents"] = contents

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.application_content_reference import ApplicationContentReference  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prefix = _parse_prefix(d.pop("prefix", UNSET))

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))

        url_identifier = d.pop("urlIdentifier", UNSET)

        created_by = d.pop("createdBy", UNSET)

        def _parse_contents(data: object) -> list[ApplicationContentReference] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                contents_type_0 = []
                _contents_type_0 = data
                for contents_type_0_item_data in _contents_type_0:
                    contents_type_0_item = ApplicationContentReference.from_dict(contents_type_0_item_data)

                    contents_type_0.append(contents_type_0_item)

                return contents_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ApplicationContentReference] | None | Unset, data)

        contents = _parse_contents(d.pop("contents", UNSET))

        application = cls(
            id=id,
            name=name,
            created_at=created_at,
            description=description,
            prefix=prefix,
            updated_at=updated_at,
            url_identifier=url_identifier,
            created_by=created_by,
            contents=contents,
        )

        application.additional_properties = d
        return application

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
