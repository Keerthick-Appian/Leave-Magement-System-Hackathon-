from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.object_version_history_item_status import ObjectVersionHistoryItemStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ObjectVersionHistoryItem")


@_attrs_define
class ObjectVersionHistoryItem:
    """The version-comparison tokens for one object, or why they could not be read.

    Attributes:
        uuid (str): The requested UUID, echoed back. The key to match this item to a request. Example:
            _a-0000e5bd-0e0e-8000-4d53-01ef9001ef90_6844.
        status (ObjectVersionHistoryItemStatus): Whether this object's tokens were read. Example: ok.
        object_type (str | Unset): The object's category, using the same values as `ObjectManifestEntry.objectType`.
            Absent on an error item when the type could not be determined.
             Example: EXPRESSION_RULE.
        version_uuid (None | str | Unset): The object's current version UUID — the token Appian's conflict detection
            compares. Regenerated on every save. `null` means the object has no version UUID and so cannot participate in
            lineage comparison at all; compare `diffHash` instead. Present whenever `status` is `ok`, though possibly null.
             Example: 8f1c2d34-5a6b-4c7d-8e9f-0a1b2c3d4e5f.
        history (list[str] | Unset): The object's recorded version UUIDs, oldest first, when this backend can report
            them. Finding the other side's `versionUuid` in here means that side is an ancestor and the change is a fast-
            forward rather than a conflict.

            An empty array and an absent key mean different things. `[]` means the backend reported no recorded versions —
            expected for an object that has never been exported, since rows are written on export rather than on save. An
            absent key means this backend has no read-only history reader, which today is the case for process models.
             Example: ['1a2b3c4d-5e6f-4a7b-8c9d-0e1f2a3b4c5d', '8f1c2d34-5a6b-4c7d-8e9f-0a1b2c3d4e5f'].
        diff_hash (str | Unset): A hash of the object's exportable content, read from the search index. Two objects with
            equal diff hashes are equivalent in content whatever their version UUIDs say, which is how Appian downgrades an
            apparent conflict to a benign new version.

            Expect it only on expression rules, interfaces and decisions. Appian computes this hash for those three types
            alone, so its absence on a record type, site, constant or any other type is normal and permanent, not a gap that
            will fill in later. It can also be absent on a supported type the indexer has not yet covered. Either way
            absence means "unknown", never "different" — do not treat a missing hash as a change.
             Example: 9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08.
        message (str | Unset): Why this object's tokens could not be read, when `status` is `error`, otherwise absent.
            Common causes: the object does not exist or the caller cannot view it; or the object type has no version history
            (applications, groups, data types, and `PROCESS_MODEL_FOLDER` — the one kind of folder that is not a Content
            object and carries no version of any kind).
             Example: Object not found or access denied.
    """

    uuid: str
    status: ObjectVersionHistoryItemStatus
    object_type: str | Unset = UNSET
    version_uuid: None | str | Unset = UNSET
    history: list[str] | Unset = UNSET
    diff_hash: str | Unset = UNSET
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        status = self.status.value

        object_type = self.object_type

        version_uuid: None | str | Unset
        if isinstance(self.version_uuid, Unset):
            version_uuid = UNSET
        else:
            version_uuid = self.version_uuid

        history: list[str] | Unset = UNSET
        if not isinstance(self.history, Unset):
            history = self.history

        diff_hash = self.diff_hash

        message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "status": status,
            }
        )
        if object_type is not UNSET:
            field_dict["objectType"] = object_type
        if version_uuid is not UNSET:
            field_dict["versionUuid"] = version_uuid
        if history is not UNSET:
            field_dict["history"] = history
        if diff_hash is not UNSET:
            field_dict["diffHash"] = diff_hash
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        status = ObjectVersionHistoryItemStatus(d.pop("status"))

        object_type = d.pop("objectType", UNSET)

        def _parse_version_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        version_uuid = _parse_version_uuid(d.pop("versionUuid", UNSET))

        history = cast(list[str], d.pop("history", UNSET))

        diff_hash = d.pop("diffHash", UNSET)

        message = d.pop("message", UNSET)

        object_version_history_item = cls(
            uuid=uuid,
            status=status,
            object_type=object_type,
            version_uuid=version_uuid,
            history=history,
            diff_hash=diff_hash,
            message=message,
        )

        object_version_history_item.additional_properties = d
        return object_version_history_item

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
