from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rest_metadata import RestMetadata


T = TypeVar("T", bound="Document")


@_attrs_define
class Document:
    """Represents a document in the Appian content management system.

    **Implementation**: Backed by DocumentHandler.getDocument()

        Attributes:
            uuid (str): Unique identifier in standard UUID format Example: 550e8400-e29b-41d4-a716-446655440000.
            name (str): Document name including file extension Example: Report.pdf.
            description (str | Unset): Human-readable description. Settable on create and update; empty string when unset.
                Example: Signed copy of the FY24 annual report..
            extension (None | str | Unset): File extension without the dot (e.g., "pdf", "docx"), read from the column that
                stores it rather than derived from the name — an Appian document's name generally does not carry its extension,
                so the two often disagree. Set on create (explicitly, or derived from the name's last dot when the create
                request omits one) and never changed afterwards: renaming a document or replacing its bytes leaves it alone.
                Null when the document has no extension. Example: pdf.
            size (int | Unset): File size in bytes Example: 1024000.
            created_at (datetime.datetime | Unset): When the current version of the document was created. Renaming a
                document or changing its description leaves this alone; uploading a new version of the file moves it forward to
                that upload. Example: 2024-01-15T10:30:00Z.
            modified_at (datetime.datetime | Unset): When the document was last modified. Example: 2024-01-20T14:45:00Z.
            parent_folder_uuid (str | Unset): UUID of the parent folder Example: parent-folder-uuid.
            last_user_to_modify (None | str | Unset): Username of the user who saved the current version — the same value
                this document's current version reports as `savedBy` from GET /objects/{uuid}/versions. Moves when a new version
                is uploaded; unaffected by a rename. Example: john.doe.
            expiration_date (datetime.datetime | None | Unset): When the document expires, or null for a document that never
                does. Null here is an answer rather than a gap — the field is always present in the response. No request accepts
                an expiry. Example: 2027-01-31T05:00:00Z.
            total_number_of_versions (int | None | Unset): How many versions exist, counting the current one — 1 for a
                document uploaded once, 2 after one content replacement. Matches the `total` reported by GET
                /objects/{uuid}/versions. Example: 1.
            field_rest (RestMetadata | Unset): Response metadata including the Designer URL for this object. Present on get,
                create, and update responses for design objects.
    """

    uuid: str
    name: str
    description: str | Unset = UNSET
    extension: None | str | Unset = UNSET
    size: int | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    modified_at: datetime.datetime | Unset = UNSET
    parent_folder_uuid: str | Unset = UNSET
    last_user_to_modify: None | str | Unset = UNSET
    expiration_date: datetime.datetime | None | Unset = UNSET
    total_number_of_versions: int | None | Unset = UNSET
    field_rest: RestMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        description = self.description

        extension: None | str | Unset
        if isinstance(self.extension, Unset):
            extension = UNSET
        else:
            extension = self.extension

        size = self.size

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        modified_at: str | Unset = UNSET
        if not isinstance(self.modified_at, Unset):
            modified_at = self.modified_at.isoformat()

        parent_folder_uuid = self.parent_folder_uuid

        last_user_to_modify: None | str | Unset
        if isinstance(self.last_user_to_modify, Unset):
            last_user_to_modify = UNSET
        else:
            last_user_to_modify = self.last_user_to_modify

        expiration_date: None | str | Unset
        if isinstance(self.expiration_date, Unset):
            expiration_date = UNSET
        elif isinstance(self.expiration_date, datetime.datetime):
            expiration_date = self.expiration_date.isoformat()
        else:
            expiration_date = self.expiration_date

        total_number_of_versions: int | None | Unset
        if isinstance(self.total_number_of_versions, Unset):
            total_number_of_versions = UNSET
        else:
            total_number_of_versions = self.total_number_of_versions

        field_rest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_rest, Unset):
            field_rest = self.field_rest.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if extension is not UNSET:
            field_dict["extension"] = extension
        if size is not UNSET:
            field_dict["size"] = size
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if modified_at is not UNSET:
            field_dict["modifiedAt"] = modified_at
        if parent_folder_uuid is not UNSET:
            field_dict["parentFolderUuid"] = parent_folder_uuid
        if last_user_to_modify is not UNSET:
            field_dict["lastUserToModify"] = last_user_to_modify
        if expiration_date is not UNSET:
            field_dict["expirationDate"] = expiration_date
        if total_number_of_versions is not UNSET:
            field_dict["totalNumberOfVersions"] = total_number_of_versions
        if field_rest is not UNSET:
            field_dict["_rest"] = field_rest

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rest_metadata import RestMetadata  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        description = d.pop("description", UNSET)

        def _parse_extension(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        extension = _parse_extension(d.pop("extension", UNSET))

        size = d.pop("size", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        _modified_at = d.pop("modifiedAt", UNSET)
        modified_at: datetime.datetime | Unset
        if isinstance(_modified_at, Unset):
            modified_at = UNSET
        else:
            modified_at = datetime.datetime.fromisoformat(_modified_at)

        parent_folder_uuid = d.pop("parentFolderUuid", UNSET)

        def _parse_last_user_to_modify(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_user_to_modify = _parse_last_user_to_modify(d.pop("lastUserToModify", UNSET))

        def _parse_expiration_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expiration_date_type_0 = datetime.datetime.fromisoformat(data)

                return expiration_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expiration_date = _parse_expiration_date(d.pop("expirationDate", UNSET))

        def _parse_total_number_of_versions(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total_number_of_versions = _parse_total_number_of_versions(d.pop("totalNumberOfVersions", UNSET))

        _field_rest = d.pop("_rest", UNSET)
        field_rest: RestMetadata | Unset
        if isinstance(_field_rest, Unset):
            field_rest = UNSET
        else:
            field_rest = RestMetadata.from_dict(_field_rest)

        document = cls(
            uuid=uuid,
            name=name,
            description=description,
            extension=extension,
            size=size,
            created_at=created_at,
            modified_at=modified_at,
            parent_folder_uuid=parent_folder_uuid,
            last_user_to_modify=last_user_to_modify,
            expiration_date=expiration_date,
            total_number_of_versions=total_number_of_versions,
            field_rest=field_rest,
        )

        document.additional_properties = d
        return document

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
