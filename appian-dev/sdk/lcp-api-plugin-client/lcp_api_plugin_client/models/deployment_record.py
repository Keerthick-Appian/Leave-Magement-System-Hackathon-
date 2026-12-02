from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeploymentRecord")


@_attrs_define
class DeploymentRecord:
    """A deployment record, with the text of its log document.

    `patchFileDocId` names a patch package the merge's objects were *exported* into after they were written, not one
    they were imported from — nothing here was imported. It is null for a merge that wrote nothing, because a package of
    no objects is worse than no package. The log document is the account of what the merge did, which is why its text
    comes back on the same response.

        Attributes:
            uuid (str):  Example: 7c0d1f2e-3a4b-5c6d-7e8f-9a0b1c2d3e4f.
            name (str): The only field a history list shows, so it carries both the mechanism and the branch Example: DevMCP
                Local - feature-42.
            description (str | Unset): The caller's sentence, then one saying which mechanism wrote the objects and which
                direction the patch package went
            type_ (str | Unset): INCOMING_MANUAL for every record this API opens Example: INCOMING_MANUAL.
            status (str | Unset): IN_PROGRESS until the merge completes, then COMPLETED, COMPLETED_WITH_IMPORT_ERRORS or
                FAILED Example: COMPLETED.
            requester_uuid (str | Unset): UUID of the user who opened the record Example:
                b9f1a4c2-8d3e-4f50-a617-2c8d9e0f1a2b.
            version_id (int | None | Unset): Deployment version, 2 for records this API opens. A row with no version is read
                by walking its deployment events, of which this record has none. Example: 2.
            created_ts (datetime.datetime | Unset): When the record was opened, ISO-8601 Example: 2026-09-17T14:02:11Z.
            updated_ts (datetime.datetime | None | Unset): When the record was completed, ISO-8601; absent on an IN_PROGRESS
                record Example: 2026-09-17T14:02:19Z.
            patch_file_doc_id (int | None | Unset): Numeric id of the patch package the merge's objects were exported into
                after they were written; null for a merge that wrote nothing. Nothing here was imported from it. Example: 87232.
            patch_file_name (None | str | Unset): The patch package's file name, extension included, read from the document
                rather than inferred; null with no package Example: DevMCP Local - feature-42.zip.
            patch_file_size_bytes (int | None | Unset): The patch package's size in bytes; null with no package, or if the
                document could not be read Example: 14382.
            log_document_id (int | None | Unset): Numeric id of the log document. Populated from the moment the record is
                opened, because Appian's own details view downloads it without checking whether there is one Example: 87231.
            log (None | str | Unset): Text of the log document: a header, then one line per object carrying its outcome, its
                type, its UUID and its name, in that order — and then, where a patch package was exported, the same objects
                again in Appian's import-log grammar, which is what the deployment details view's object grid parses. Null if
                there is no log document or its text could not be read.
            packages (list[str] | Unset): UUIDs of the deployment packages linked to this record
            apps (list[str] | Unset): UUIDs of the applications this record was opened against
    """

    uuid: str
    name: str
    description: str | Unset = UNSET
    type_: str | Unset = UNSET
    status: str | Unset = UNSET
    requester_uuid: str | Unset = UNSET
    version_id: int | None | Unset = UNSET
    created_ts: datetime.datetime | Unset = UNSET
    updated_ts: datetime.datetime | None | Unset = UNSET
    patch_file_doc_id: int | None | Unset = UNSET
    patch_file_name: None | str | Unset = UNSET
    patch_file_size_bytes: int | None | Unset = UNSET
    log_document_id: int | None | Unset = UNSET
    log: None | str | Unset = UNSET
    packages: list[str] | Unset = UNSET
    apps: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        description = self.description

        type_ = self.type_

        status = self.status

        requester_uuid = self.requester_uuid

        version_id: int | None | Unset
        if isinstance(self.version_id, Unset):
            version_id = UNSET
        else:
            version_id = self.version_id

        created_ts: str | Unset = UNSET
        if not isinstance(self.created_ts, Unset):
            created_ts = self.created_ts.isoformat()

        updated_ts: None | str | Unset
        if isinstance(self.updated_ts, Unset):
            updated_ts = UNSET
        elif isinstance(self.updated_ts, datetime.datetime):
            updated_ts = self.updated_ts.isoformat()
        else:
            updated_ts = self.updated_ts

        patch_file_doc_id: int | None | Unset
        if isinstance(self.patch_file_doc_id, Unset):
            patch_file_doc_id = UNSET
        else:
            patch_file_doc_id = self.patch_file_doc_id

        patch_file_name: None | str | Unset
        if isinstance(self.patch_file_name, Unset):
            patch_file_name = UNSET
        else:
            patch_file_name = self.patch_file_name

        patch_file_size_bytes: int | None | Unset
        if isinstance(self.patch_file_size_bytes, Unset):
            patch_file_size_bytes = UNSET
        else:
            patch_file_size_bytes = self.patch_file_size_bytes

        log_document_id: int | None | Unset
        if isinstance(self.log_document_id, Unset):
            log_document_id = UNSET
        else:
            log_document_id = self.log_document_id

        log: None | str | Unset
        if isinstance(self.log, Unset):
            log = UNSET
        else:
            log = self.log

        packages: list[str] | Unset = UNSET
        if not isinstance(self.packages, Unset):
            packages = self.packages

        apps: list[str] | Unset = UNSET
        if not isinstance(self.apps, Unset):
            apps = self.apps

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
        if type_ is not UNSET:
            field_dict["type"] = type_
        if status is not UNSET:
            field_dict["status"] = status
        if requester_uuid is not UNSET:
            field_dict["requesterUuid"] = requester_uuid
        if version_id is not UNSET:
            field_dict["versionId"] = version_id
        if created_ts is not UNSET:
            field_dict["createdTs"] = created_ts
        if updated_ts is not UNSET:
            field_dict["updatedTs"] = updated_ts
        if patch_file_doc_id is not UNSET:
            field_dict["patchFileDocId"] = patch_file_doc_id
        if patch_file_name is not UNSET:
            field_dict["patchFileName"] = patch_file_name
        if patch_file_size_bytes is not UNSET:
            field_dict["patchFileSizeBytes"] = patch_file_size_bytes
        if log_document_id is not UNSET:
            field_dict["logDocumentId"] = log_document_id
        if log is not UNSET:
            field_dict["log"] = log
        if packages is not UNSET:
            field_dict["packages"] = packages
        if apps is not UNSET:
            field_dict["apps"] = apps

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        description = d.pop("description", UNSET)

        type_ = d.pop("type", UNSET)

        status = d.pop("status", UNSET)

        requester_uuid = d.pop("requesterUuid", UNSET)

        def _parse_version_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        version_id = _parse_version_id(d.pop("versionId", UNSET))

        _created_ts = d.pop("createdTs", UNSET)
        created_ts: datetime.datetime | Unset
        if isinstance(_created_ts, Unset):
            created_ts = UNSET
        else:
            created_ts = datetime.datetime.fromisoformat(_created_ts)

        def _parse_updated_ts(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_ts_type_0 = datetime.datetime.fromisoformat(data)

                return updated_ts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_ts = _parse_updated_ts(d.pop("updatedTs", UNSET))

        def _parse_patch_file_doc_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        patch_file_doc_id = _parse_patch_file_doc_id(d.pop("patchFileDocId", UNSET))

        def _parse_patch_file_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        patch_file_name = _parse_patch_file_name(d.pop("patchFileName", UNSET))

        def _parse_patch_file_size_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        patch_file_size_bytes = _parse_patch_file_size_bytes(d.pop("patchFileSizeBytes", UNSET))

        def _parse_log_document_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        log_document_id = _parse_log_document_id(d.pop("logDocumentId", UNSET))

        def _parse_log(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        log = _parse_log(d.pop("log", UNSET))

        packages = cast(list[str], d.pop("packages", UNSET))

        apps = cast(list[str], d.pop("apps", UNSET))

        deployment_record = cls(
            uuid=uuid,
            name=name,
            description=description,
            type_=type_,
            status=status,
            requester_uuid=requester_uuid,
            version_id=version_id,
            created_ts=created_ts,
            updated_ts=updated_ts,
            patch_file_doc_id=patch_file_doc_id,
            patch_file_name=patch_file_name,
            patch_file_size_bytes=patch_file_size_bytes,
            log_document_id=log_document_id,
            log=log,
            packages=packages,
            apps=apps,
        )

        deployment_record.additional_properties = d
        return deployment_record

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
