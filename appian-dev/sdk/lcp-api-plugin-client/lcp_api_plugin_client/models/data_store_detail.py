from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_store_detail_entity import DataStoreDetailEntity


T = TypeVar("T", bound="DataStoreDetail")


@_attrs_define
class DataStoreDetail:
    """One data store in full, including each entity and the custom data type it maps.

    Attributes:
        uuid (str):
        name (str):
        entities (list[DataStoreDetailEntity]): Every custom data type this store maps. Always present as an array — an
            empty array is a measurement, and it means the store maps nothing.

            These entities are spelled the way this route reports them — `typeId` plus `typeReference`. The same store read
            through `POST /objects/batch` reports its entities as `DataStoreEntity` instead, with `fullUuid` and `type`. Two
            projections of one mapping, not two mappings.
        description (str | Unset): Empty string when the store has no description.
        data_source_key (None | str | Unset): The JNDI key of the database this store maps onto. Null rather than ""
            when the store has none — see DataStoreSummary.
        is_draft (bool | Unset):
        auto_update_schema (bool | Unset):
        version_number (int | None | Unset):
        num_published_versions (int | Unset):
        is_modified_draft (bool | Unset): Whether the draft differs from the latest published version. True after a
            publish that failed, and the reason ``?version=draft`` is worth reading.
        adapting_explicit_sql_names (bool | Unset): Whether the store adapts explicitly annotated SQL names to the
            database's own casing conventions.
        schema_type (None | str | Unset): The platform's schema-type classification for this store.
        runtime_schema_handling (None | str | Unset): How the platform handles schema differences at runtime for this
            store.
        creator (str | Unset): Username of the store's creator. Empty string when not recorded.
        created_at (datetime.datetime | None | Unset):
        updated_at (datetime.datetime | None | Unset):
    """

    uuid: str
    name: str
    entities: list[DataStoreDetailEntity]
    description: str | Unset = UNSET
    data_source_key: None | str | Unset = UNSET
    is_draft: bool | Unset = UNSET
    auto_update_schema: bool | Unset = UNSET
    version_number: int | None | Unset = UNSET
    num_published_versions: int | Unset = UNSET
    is_modified_draft: bool | Unset = UNSET
    adapting_explicit_sql_names: bool | Unset = UNSET
    schema_type: None | str | Unset = UNSET
    runtime_schema_handling: None | str | Unset = UNSET
    creator: str | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        entities = []
        for entities_item_data in self.entities:
            entities_item = entities_item_data.to_dict()
            entities.append(entities_item)

        description = self.description

        data_source_key: None | str | Unset
        if isinstance(self.data_source_key, Unset):
            data_source_key = UNSET
        else:
            data_source_key = self.data_source_key

        is_draft = self.is_draft

        auto_update_schema = self.auto_update_schema

        version_number: int | None | Unset
        if isinstance(self.version_number, Unset):
            version_number = UNSET
        else:
            version_number = self.version_number

        num_published_versions = self.num_published_versions

        is_modified_draft = self.is_modified_draft

        adapting_explicit_sql_names = self.adapting_explicit_sql_names

        schema_type: None | str | Unset
        if isinstance(self.schema_type, Unset):
            schema_type = UNSET
        else:
            schema_type = self.schema_type

        runtime_schema_handling: None | str | Unset
        if isinstance(self.runtime_schema_handling, Unset):
            runtime_schema_handling = UNSET
        else:
            runtime_schema_handling = self.runtime_schema_handling

        creator = self.creator

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "entities": entities,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if data_source_key is not UNSET:
            field_dict["dataSourceKey"] = data_source_key
        if is_draft is not UNSET:
            field_dict["isDraft"] = is_draft
        if auto_update_schema is not UNSET:
            field_dict["autoUpdateSchema"] = auto_update_schema
        if version_number is not UNSET:
            field_dict["versionNumber"] = version_number
        if num_published_versions is not UNSET:
            field_dict["numPublishedVersions"] = num_published_versions
        if is_modified_draft is not UNSET:
            field_dict["isModifiedDraft"] = is_modified_draft
        if adapting_explicit_sql_names is not UNSET:
            field_dict["adaptingExplicitSqlNames"] = adapting_explicit_sql_names
        if schema_type is not UNSET:
            field_dict["schemaType"] = schema_type
        if runtime_schema_handling is not UNSET:
            field_dict["runtimeSchemaHandling"] = runtime_schema_handling
        if creator is not UNSET:
            field_dict["creator"] = creator
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_store_detail_entity import DataStoreDetailEntity  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        entities = []
        _entities = d.pop("entities")
        for entities_item_data in _entities:
            entities_item = DataStoreDetailEntity.from_dict(entities_item_data)

            entities.append(entities_item)

        description = d.pop("description", UNSET)

        def _parse_data_source_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        data_source_key = _parse_data_source_key(d.pop("dataSourceKey", UNSET))

        is_draft = d.pop("isDraft", UNSET)

        auto_update_schema = d.pop("autoUpdateSchema", UNSET)

        def _parse_version_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        version_number = _parse_version_number(d.pop("versionNumber", UNSET))

        num_published_versions = d.pop("numPublishedVersions", UNSET)

        is_modified_draft = d.pop("isModifiedDraft", UNSET)

        adapting_explicit_sql_names = d.pop("adaptingExplicitSqlNames", UNSET)

        def _parse_schema_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        schema_type = _parse_schema_type(d.pop("schemaType", UNSET))

        def _parse_runtime_schema_handling(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        runtime_schema_handling = _parse_runtime_schema_handling(d.pop("runtimeSchemaHandling", UNSET))

        creator = d.pop("creator", UNSET)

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

        data_store_detail = cls(
            uuid=uuid,
            name=name,
            entities=entities,
            description=description,
            data_source_key=data_source_key,
            is_draft=is_draft,
            auto_update_schema=auto_update_schema,
            version_number=version_number,
            num_published_versions=num_published_versions,
            is_modified_draft=is_modified_draft,
            adapting_explicit_sql_names=adapting_explicit_sql_names,
            schema_type=schema_type,
            runtime_schema_handling=runtime_schema_handling,
            creator=creator,
            created_at=created_at,
            updated_at=updated_at,
        )

        data_store_detail.additional_properties = d
        return data_store_detail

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
