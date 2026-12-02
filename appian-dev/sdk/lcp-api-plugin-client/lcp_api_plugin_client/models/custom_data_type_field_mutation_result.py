from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_data_type_field import CustomDataTypeField
    from ..models.custom_data_type_persistence import CustomDataTypePersistence
    from ..models.data_store_impact import DataStoreImpact


T = TypeVar("T", bound="CustomDataTypeFieldMutationResult")


@_attrs_define
class CustomDataTypeFieldMutationResult:
    """The updated CDT, plus the data stores that changing it affected.

    Attributes:
        type_reference (str): Qualified XML name for this type, e.g. "{urn:com:appian:types:MyApp}OrderItem". This is
            the CDT's durable identity — the platform defines a data type's uuid as exactly this string — and the value
            every other endpoint takes.
        name (str): Human-readable CDT name.
        id (int | Unset): Numeric type id of the CDT's current version. Not an identifier: every field mutation
            deactivates the type and mints a new id, and no endpoint accepts it. Reported because data store entities
            reference their CDT by this id, which makes version drift visible. Address the CDT by typeReference.
        description (None | str | Unset): Optional description.
        is_hidden (bool | Unset): Whether this CDT is hidden from type pickers and the Designer UI. Hidden CDTs are
            excluded from list responses but can still be fetched, updated, or deleted by typeReference.
        created_by (None | str | Unset): Username of the user who created this CDT.
        created_at (datetime.datetime | None | Unset): ISO-8601 timestamp of when this CDT was created.
        last_modified_at (datetime.datetime | None | Unset): ISO-8601 timestamp of when this CDT was last modified.
        version_id (None | str | Unset): Opaque version identifier for optimistic concurrency control.
        fields (list[CustomDataTypeField] | Unset): List of fields defined on this CDT.
        persistence (CustomDataTypePersistence | Unset): How the CDT asks to be persisted: its type-level JPA
            annotations, of which ``@Table`` is the one callers act on.

            **This is what the type states, not the table it ends up in.** A CDT is not mapped to a table until a data store
            maps it, and a data store maps a type that states no ``@Table`` perfectly well — Appian derives the table name.
            So ``table.stated: false`` means "the type names no table", never "this type has no table". Deriving a name here
            would mean reimplementing Appian's naming rules, and you could not then tell a name the designer chose from one
            this API guessed.

            To learn the table a CDT is *actually* mapped to, read the data store that maps it: that reading needs a
            published data store and a live data source, which is why it does not live here.

            Read ``measured`` first. When it is false no reading was taken and no table or annotations are present at all —
            deliberately, so an unread annotation cannot be mistaken for an absent one.
        data_store_impact (DataStoreImpact | Unset): Which data stores are affected by a change to this CDT. A CDT is a
            schema, so editing one can leave a data store whose table no longer matches the type it persists — and nothing
            else in a successful response would say so.

            This describes state *after* the write, not causation: a data store listed here fails validation now, which this
            change may or may not have caused.

            Read ``measured`` first. When it is false no reading was taken (for example, schema validation is switched off
            on the environment) and no counts are present at all — deliberately, because a zero would be indistinguishable
            from a measured "nothing is affected".
    """

    type_reference: str
    name: str
    id: int | Unset = UNSET
    description: None | str | Unset = UNSET
    is_hidden: bool | Unset = UNSET
    created_by: None | str | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    last_modified_at: datetime.datetime | None | Unset = UNSET
    version_id: None | str | Unset = UNSET
    fields: list[CustomDataTypeField] | Unset = UNSET
    persistence: CustomDataTypePersistence | Unset = UNSET
    data_store_impact: DataStoreImpact | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_reference = self.type_reference

        name = self.name

        id = self.id

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        is_hidden = self.is_hidden

        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        else:
            created_by = self.created_by

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        last_modified_at: None | str | Unset
        if isinstance(self.last_modified_at, Unset):
            last_modified_at = UNSET
        elif isinstance(self.last_modified_at, datetime.datetime):
            last_modified_at = self.last_modified_at.isoformat()
        else:
            last_modified_at = self.last_modified_at

        version_id: None | str | Unset
        if isinstance(self.version_id, Unset):
            version_id = UNSET
        else:
            version_id = self.version_id

        fields: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = []
            for fields_item_data in self.fields:
                fields_item = fields_item_data.to_dict()
                fields.append(fields_item)

        persistence: dict[str, Any] | Unset = UNSET
        if not isinstance(self.persistence, Unset):
            persistence = self.persistence.to_dict()

        data_store_impact: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data_store_impact, Unset):
            data_store_impact = self.data_store_impact.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "typeReference": type_reference,
                "name": name,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if description is not UNSET:
            field_dict["description"] = description
        if is_hidden is not UNSET:
            field_dict["isHidden"] = is_hidden
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if last_modified_at is not UNSET:
            field_dict["lastModifiedAt"] = last_modified_at
        if version_id is not UNSET:
            field_dict["versionId"] = version_id
        if fields is not UNSET:
            field_dict["fields"] = fields
        if persistence is not UNSET:
            field_dict["persistence"] = persistence
        if data_store_impact is not UNSET:
            field_dict["dataStoreImpact"] = data_store_impact

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_data_type_field import CustomDataTypeField  # noqa: PLC0415
        from ..models.custom_data_type_persistence import CustomDataTypePersistence  # noqa: PLC0415
        from ..models.data_store_impact import DataStoreImpact  # noqa: PLC0415

        d = dict(src_dict)
        type_reference = d.pop("typeReference")

        name = d.pop("name")

        id = d.pop("id", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        is_hidden = d.pop("isHidden", UNSET)

        def _parse_created_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by = _parse_created_by(d.pop("createdBy", UNSET))

        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)

                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))

        def _parse_last_modified_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_modified_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_modified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_modified_at = _parse_last_modified_at(d.pop("lastModifiedAt", UNSET))

        def _parse_version_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        version_id = _parse_version_id(d.pop("versionId", UNSET))

        _fields = d.pop("fields", UNSET)
        fields: list[CustomDataTypeField] | Unset = UNSET
        if _fields is not UNSET:
            fields = []
            for fields_item_data in _fields:
                fields_item = CustomDataTypeField.from_dict(fields_item_data)

                fields.append(fields_item)

        _persistence = d.pop("persistence", UNSET)
        persistence: CustomDataTypePersistence | Unset
        if isinstance(_persistence, Unset):
            persistence = UNSET
        else:
            persistence = CustomDataTypePersistence.from_dict(_persistence)

        _data_store_impact = d.pop("dataStoreImpact", UNSET)
        data_store_impact: DataStoreImpact | Unset
        if isinstance(_data_store_impact, Unset):
            data_store_impact = UNSET
        else:
            data_store_impact = DataStoreImpact.from_dict(_data_store_impact)

        custom_data_type_field_mutation_result = cls(
            type_reference=type_reference,
            name=name,
            id=id,
            description=description,
            is_hidden=is_hidden,
            created_by=created_by,
            created_at=created_at,
            last_modified_at=last_modified_at,
            version_id=version_id,
            fields=fields,
            persistence=persistence,
            data_store_impact=data_store_impact,
        )

        custom_data_type_field_mutation_result.additional_properties = d
        return custom_data_type_field_mutation_result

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
