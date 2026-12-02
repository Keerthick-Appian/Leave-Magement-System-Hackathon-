from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ObjectManifestEntry")


@_attrs_define
class ObjectManifestEntry:
    """One object's identity and change token.

    Attributes:
        uuid (str): UUID of the object. Post this to `/objects/batch` to fetch its definition. Either standard UUID
            format or Appian-specific format.

            **One exception, and it is not a UUID at all:** a `DATA_TYPE` entry carries a qualified name,
            `{namespace}LocalName`, because that is the product's own identity for a data type. It is posted to
            `/objects/batch` unchanged like every other entry, so a client that keys objects by this field is unaffected;
            one that validates the shape of a UUID, or builds a path segment out of one, is not.
             Example: _a-0000e5bd-0e0e-8000-4d53-01ef9001ef90_6844.
        object_type (str): The object's category. One of EXPRESSION_RULE, INTERFACE, CONSTANT, DOCUMENT, FOLDER,
            PROCESS_MODEL_FOLDER, INTEGRATION, CONNECTED_SYSTEM, PROCESS_MODEL, RECORD_TYPE, SITE, PORTAL, TEMPO_REPORT,
            PHQ_DASHBOARD, PHQ_REPORT, WEB_API, GROUP, DATA_TYPE, AI_SKILL, APPLICATION. Not declared as an enum because new
            object types are added to the platform over time and an old client should skip an unrecognised type rather than
            fail to parse the whole manifest. APPLICATION is the application this manifest is *of* — an application is not
            one of its own associated objects, so the entry appears exactly once and is not a duplicate of anything the
            application contains. DATA_TYPE is the one category whose `uuid` is not a UUID — see that field. FOLDER covers
            the three kinds of folder the Content engine owns; PROCESS_MODEL_FOLDER is the fourth, which it does not — the
            two are separate categories because the owning service is what decides whether the entry has version history,
            whose role vocabulary its security uses, and which id sequence its numeric id comes from.
             Example: EXPRESSION_RULE.
        version_id (None | str): An **opaque** change token. Its form differs by backend — a content version id, a
            process model version string, a version number, or a version UUID — so it is only ever meaningful when compared
            against a previous `versionId` for the *same* object. Never parse it, and never order by it. `null` means the
            token was unavailable, which a client should treat as "changed" rather than "unchanged".

            Three categories are **always** `null` here, and for one reason: the only id their backend holds does not move
            when the object does, and a token that cannot move is worse than none, because an equal token is read as proof
            of no change. A `GROUP` has no id at all (the personalization engine exposes none). An `APPLICATION`'s content
            version id is only incremented by an import, so it stays at `1` across every rename. An `AI_SKILL`'s
            `versionUuid` rotates only when the owning service considers the skill changed, which excludes a change to its
            name or description. For all three, compare `modifiedAt`.
             Example: 7.
        modified_at (None | str): Last-modified timestamp for display, formatted `yyyy-MM-dd HH:mm:ss` in the server's
            local time — with `.SSS` appended when the backend's stamp carries milliseconds. There is no timezone offset in
            either form, and neither is RFC 3339. One response can carry both precisions, so a reader that matches only one
            of them blanks the other.

            Every backend that keeps a modification time reports it here. One does not: a `DATA_TYPE` is `null` because the
            type engine records a creation time rather than a modification time. It is `null` for a single entry when that
            object's read failed — the entry is still listed, because a download depends on the list being complete and only
            a date is lost.

            Diff on `versionId` wherever there is one, not on this: a stamp's resolution is the backend's, and two edits
            inside one value are one value. For the three categories that never carry a `versionId` — `GROUP`,
            `APPLICATION`, `AI_SKILL` — this field is the only token there is, and that resolution limit is what a client
            accepts by using it: missing an edit takes two saves of the same object inside one stamp value.
             Example: 2026-07-14 09:12:03.
        name (None | str | Unset): The object's own name, for a client that has to label this entry before it has a body
            to read a name out of. It is the name the designer shows: for a `SITE` that is its object name and not its
            display name, which may be an expression; for a `DATA_TYPE` it is the local part of the qualified name this
            entry's `uuid` carries in full; for a `GROUP` it is the group name.

            Absent — not blank — when the read that would have carried it failed. The entry is still listed, on
            `modifiedAt`'s reasoning: what a client depends on is that every entry can be fetched, not that every entry can
            be labelled. So treat an absent name as "not known here" rather than as an unnamed object, and fall back to the
            body, which always carries one.
             Example: AB_getActiveCustomerCount.
    """

    uuid: str
    object_type: str
    version_id: None | str
    modified_at: None | str
    name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        object_type = self.object_type

        version_id: None | str
        version_id = self.version_id

        modified_at: None | str
        modified_at = self.modified_at

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "objectType": object_type,
                "versionId": version_id,
                "modifiedAt": modified_at,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        object_type = d.pop("objectType")

        def _parse_version_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        version_id = _parse_version_id(d.pop("versionId"))

        def _parse_modified_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        modified_at = _parse_modified_at(d.pop("modifiedAt"))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        object_manifest_entry = cls(
            uuid=uuid,
            object_type=object_type,
            version_id=version_id,
            modified_at=modified_at,
            name=name,
        )

        object_manifest_entry.additional_properties = d
        return object_manifest_entry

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
