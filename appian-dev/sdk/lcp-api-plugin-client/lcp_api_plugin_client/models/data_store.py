from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_store_entity import DataStoreEntity


T = TypeVar("T", bound="DataStore")


@_attrs_define
class DataStore:
    """An Appian data store — the object that binds a set of custom data types to a data source, and the thing
    `a!queryEntity` and a write-to-data-store node address through.

    **This is the download projection, and it is read-only.** A manifest entry lists the store and `POST /objects/batch`
    returns this body; neither writes. Writing a store is the `/data-stores` surface — `POST`, `PUT /data-
    stores/{uuid}`, `DELETE` — which creates, republishes and deletes, and which answers reads with `DataStoreDetail`
    rather than this schema. The two projections differ: `DataStoreDetail` reports an entity's type as `typeId` plus
    `typeReference`, this one as `fullUuid` plus `type`, and only this one carries the composite address an expression
    uses. A store's *security* is written through `PUT /objects/{uuid}/security` like any other content object's.

    **A data store is a content object**, so it has a content version chain and `GET /objects/{uuid}/versions` answers
    for one — unlike the other read-only projections in this API.

    **What is deliberately absent.** A data store says which types it persists and says nothing about the SQL behind
    them: a table name and a column name are authored in the data type's XSD as JPA annotations, and no route in this
    API serves an XSD. So this body cannot answer "what table does this entity write to". `schemaType` and
    `runtimeSchemaHandling` are also omitted — both are null on every store measured in five customer applications, so
    reporting them would add two keys that are never populated.

        Attributes:
            uuid (str): The data store's UUID — an Appian content UUID, unlike a data type's. Example:
                _a-0000f020-2222-4000-9000-000000000002_11001.
            name (str): The name a designer sees, and the name a Data Store Entity constant displays. Example: Customer Data
                Store.
            entities (list[DataStoreEntity]): The store's entities, one per persisted data type, in the order the platform
                holds them. Never null; an empty list means the store persists nothing, which is a legal (if unusable)
                configuration rather than a read that failed.
            is_published (bool): Whether the store has ever been published. **A store that is not published cannot be
                queried at all** — every `a!queryEntity` against it errors — so this is the difference between a store that
                works and one that only looks configured. False means the designer saved a draft and never published it.
                 Example: True.
            adapting_explicit_sql_names (bool): Whether Appian adapts the explicit table and column names in the entities'
                XSDs to the target database's own rules (quoting and case-folding, which differ between MySQL, Oracle and SQL
                Server). True for a store created on 6.6 or later; false for an older one that was never re-saved, which is why
                it is reported rather than assumed.
                 Example: True.
            auto_update_schema (bool): Whether publishing this store lets Appian alter the database schema to match the
                types — creating a table or adding a column. False means publishing fails instead when the schema does not
                already match, which is the usual setting outside development.
                 Example: False.
            description (None | str | Unset): The designer-authored description, or null. Example: Persists the customer
                request types.
            data_source_key (None | str | Unset): The JNDI name of the data source the store writes to, as the designer
                configured it (`jdbc/AppianDS` for the business data source). It names a data source *on this environment*: the
                same store imported elsewhere may point at a different database behind the same key, so this is not a portable
                identity for the database.
                 Example: jdbc/AppianDS.
            version_id (None | str | Unset): An **opaque** change token, the content version of the store, meaningful only
                compared against a previous `versionId` for the same UUID. Unlike other object types it is not accepted on a
                write: `PUT /data-stores/{uuid}` takes neither this nor an `If-Match`, so a concurrent update is not detected
                and the last write wins.
                 Example: 7.
    """

    uuid: str
    name: str
    entities: list[DataStoreEntity]
    is_published: bool
    adapting_explicit_sql_names: bool
    auto_update_schema: bool
    description: None | str | Unset = UNSET
    data_source_key: None | str | Unset = UNSET
    version_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        entities = []
        for entities_item_data in self.entities:
            entities_item = entities_item_data.to_dict()
            entities.append(entities_item)

        is_published = self.is_published

        adapting_explicit_sql_names = self.adapting_explicit_sql_names

        auto_update_schema = self.auto_update_schema

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        data_source_key: None | str | Unset
        if isinstance(self.data_source_key, Unset):
            data_source_key = UNSET
        else:
            data_source_key = self.data_source_key

        version_id: None | str | Unset
        if isinstance(self.version_id, Unset):
            version_id = UNSET
        else:
            version_id = self.version_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "entities": entities,
                "isPublished": is_published,
                "adaptingExplicitSqlNames": adapting_explicit_sql_names,
                "autoUpdateSchema": auto_update_schema,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if data_source_key is not UNSET:
            field_dict["dataSourceKey"] = data_source_key
        if version_id is not UNSET:
            field_dict["versionId"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_store_entity import DataStoreEntity  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        entities = []
        _entities = d.pop("entities")
        for entities_item_data in _entities:
            entities_item = DataStoreEntity.from_dict(entities_item_data)

            entities.append(entities_item)

        is_published = d.pop("isPublished")

        adapting_explicit_sql_names = d.pop("adaptingExplicitSqlNames")

        auto_update_schema = d.pop("autoUpdateSchema")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_data_source_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        data_source_key = _parse_data_source_key(d.pop("dataSourceKey", UNSET))

        def _parse_version_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        version_id = _parse_version_id(d.pop("versionId", UNSET))

        data_store = cls(
            uuid=uuid,
            name=name,
            entities=entities,
            is_published=is_published,
            adapting_explicit_sql_names=adapting_explicit_sql_names,
            auto_update_schema=auto_update_schema,
            description=description,
            data_source_key=data_source_key,
            version_id=version_id,
        )

        data_store.additional_properties = d
        return data_store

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
