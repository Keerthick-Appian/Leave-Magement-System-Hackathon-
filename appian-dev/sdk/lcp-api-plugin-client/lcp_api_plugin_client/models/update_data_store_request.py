from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_store_entity_request import DataStoreEntityRequest


T = TypeVar("T", bound="UpdateDataStoreRequest")


@_attrs_define
class UpdateDataStoreRequest:
    """Request body for updating and republishing a data store. Every field is optional and an absent one is left as it
    stands.

        Attributes:
            name (str | Unset): New name. Present but empty is a 400 rather than a rename to "" — omit it to leave the name
                alone.
            description (str | Unset):
            data_source_key (str | Unset): New JNDI key. Present but empty is a 400; omit it to leave the store pointed
                where it is.
            entities (list[DataStoreEntityRequest] | Unset): The **complete** desired entity list, matched against the
                stored one by type. An entity the request leaves out is a removal, which is refused with 409 unless
                ``allowEntityRemoval`` is set. An empty array is a 400: omit ``entities`` to leave the mapping alone, or delete
                the store.
            allow_entity_removal (bool | Unset): Permits this update to remove entity mappings the store has today. Without
                it a removal is refused and nothing is written. Removing a mapping breaks every query and write against that
                type; the table itself is left alone.
                 Default: False.
            auto_update_schema (bool | Unset): Whether Appian may alter the tables itself on future publishes.
            update_schema_on_publish (bool | Unset): Whether this publish may create or alter tables. Defaults to **false**
                here, unlike the create: an update runs against tables that may hold data. A 422 whose complaint is about the
                schema says so when this was false.
                 Default: False.
    """

    name: str | Unset = UNSET
    description: str | Unset = UNSET
    data_source_key: str | Unset = UNSET
    entities: list[DataStoreEntityRequest] | Unset = UNSET
    allow_entity_removal: bool | Unset = False
    auto_update_schema: bool | Unset = UNSET
    update_schema_on_publish: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        data_source_key = self.data_source_key

        entities: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.entities, Unset):
            entities = []
            for entities_item_data in self.entities:
                entities_item = entities_item_data.to_dict()
                entities.append(entities_item)

        allow_entity_removal = self.allow_entity_removal

        auto_update_schema = self.auto_update_schema

        update_schema_on_publish = self.update_schema_on_publish

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if data_source_key is not UNSET:
            field_dict["dataSourceKey"] = data_source_key
        if entities is not UNSET:
            field_dict["entities"] = entities
        if allow_entity_removal is not UNSET:
            field_dict["allowEntityRemoval"] = allow_entity_removal
        if auto_update_schema is not UNSET:
            field_dict["autoUpdateSchema"] = auto_update_schema
        if update_schema_on_publish is not UNSET:
            field_dict["updateSchemaOnPublish"] = update_schema_on_publish

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_store_entity_request import DataStoreEntityRequest  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        data_source_key = d.pop("dataSourceKey", UNSET)

        _entities = d.pop("entities", UNSET)
        entities: list[DataStoreEntityRequest] | Unset = UNSET
        if _entities is not UNSET:
            entities = []
            for entities_item_data in _entities:
                entities_item = DataStoreEntityRequest.from_dict(entities_item_data)

                entities.append(entities_item)

        allow_entity_removal = d.pop("allowEntityRemoval", UNSET)

        auto_update_schema = d.pop("autoUpdateSchema", UNSET)

        update_schema_on_publish = d.pop("updateSchemaOnPublish", UNSET)

        update_data_store_request = cls(
            name=name,
            description=description,
            data_source_key=data_source_key,
            entities=entities,
            allow_entity_removal=allow_entity_removal,
            auto_update_schema=auto_update_schema,
            update_schema_on_publish=update_schema_on_publish,
        )

        return update_data_store_request
