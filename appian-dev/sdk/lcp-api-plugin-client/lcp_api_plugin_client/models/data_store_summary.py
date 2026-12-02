from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DataStoreSummary")


@_attrs_define
class DataStoreSummary:
    """One data store as a listing reports it: what it is, without its entities.

    ``entityCount`` stands in for the entities themselves because resolving each entity's type reference costs a type-
    service lookup per entity. Use getDataStore for the entities of one store.

        Attributes:
            uuid (str): The data store's durable identity. Pass this to the get, update and delete.
            name (str):
            description (str | Unset): Empty string when the store has no description.
            data_source_key (None | str | Unset): The JNDI key of the database this store maps onto. Reported as null rather
                than "" when the store has none: the key is what makes a store queryable, and a draft saved before a source was
                picked really can lack one.
            is_draft (bool | Unset): Whether this representation is the unpublished draft.
            auto_update_schema (bool | Unset): Whether Appian may alter the tables itself when this store is published in
                future. A stored property of the store, distinct from the per-request ``updateSchemaOnPublish``.
            version_number (int | None | Unset): This version's number. A draft is version 0.
            num_published_versions (int | Unset): How many times this store has been published. Zero means it has never been
                published, so it maps nothing at runtime.
            entity_count (int | Unset): How many custom data types this store maps.
    """

    uuid: str
    name: str
    description: str | Unset = UNSET
    data_source_key: None | str | Unset = UNSET
    is_draft: bool | Unset = UNSET
    auto_update_schema: bool | Unset = UNSET
    version_number: int | None | Unset = UNSET
    num_published_versions: int | Unset = UNSET
    entity_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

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

        entity_count = self.entity_count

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
        if entity_count is not UNSET:
            field_dict["entityCount"] = entity_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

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

        entity_count = d.pop("entityCount", UNSET)

        data_store_summary = cls(
            uuid=uuid,
            name=name,
            description=description,
            data_source_key=data_source_key,
            is_draft=is_draft,
            auto_update_schema=auto_update_schema,
            version_number=version_number,
            num_published_versions=num_published_versions,
            entity_count=entity_count,
        )

        data_store_summary.additional_properties = d
        return data_store_summary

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
