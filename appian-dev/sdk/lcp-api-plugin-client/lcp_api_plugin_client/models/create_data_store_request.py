from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_store_entity_request import DataStoreEntityRequest


T = TypeVar("T", bound="CreateDataStoreRequest")


@_attrs_define
class CreateDataStoreRequest:
    """Request body for creating and publishing a data store.

    Attributes:
        name (str): The data store's name. Must not be blank or padded with whitespace.
        app_uuid (str): UUID of the application to associate the store with. Required: a store that reached no
            application is outside the app's dependency set and absent from its export, so it is not the object the caller
            asked for. If the association fails the create is rolled back.
        data_source_key (str): JNDI key of the database to map onto. List the available keys with GET /data-sources.
             Example: jdbc/AppianAnywhere.
        entities (list[DataStoreEntityRequest]): The custom data types this store maps. At least one is required — a
            published store that maps nothing is writable by nothing.
        description (str | Unset): Optional. Defaults to an empty string.
        auto_update_schema (bool | Unset): Whether Appian may alter the tables itself on *future* publishes. Stored on
            the store; distinct from ``updateSchemaOnPublish``, which applies to this request only.
             Default: False.
        update_schema_on_publish (bool | Unset): Whether this publish may create or alter tables to match the custom
            data types. Defaults to **true** on a create: a store created for a new custom data type has no table behind it
            yet, and there is no existing data to lose. The update defaults it to false for the opposite reason.
             Default: True.
    """

    name: str
    app_uuid: str
    data_source_key: str
    entities: list[DataStoreEntityRequest]
    description: str | Unset = UNSET
    auto_update_schema: bool | Unset = False
    update_schema_on_publish: bool | Unset = True

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        app_uuid = self.app_uuid

        data_source_key = self.data_source_key

        entities = []
        for entities_item_data in self.entities:
            entities_item = entities_item_data.to_dict()
            entities.append(entities_item)

        description = self.description

        auto_update_schema = self.auto_update_schema

        update_schema_on_publish = self.update_schema_on_publish

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "appUuid": app_uuid,
                "dataSourceKey": data_source_key,
                "entities": entities,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if auto_update_schema is not UNSET:
            field_dict["autoUpdateSchema"] = auto_update_schema
        if update_schema_on_publish is not UNSET:
            field_dict["updateSchemaOnPublish"] = update_schema_on_publish

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_store_entity_request import DataStoreEntityRequest  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        app_uuid = d.pop("appUuid")

        data_source_key = d.pop("dataSourceKey")

        entities = []
        _entities = d.pop("entities")
        for entities_item_data in _entities:
            entities_item = DataStoreEntityRequest.from_dict(entities_item_data)

            entities.append(entities_item)

        description = d.pop("description", UNSET)

        auto_update_schema = d.pop("autoUpdateSchema", UNSET)

        update_schema_on_publish = d.pop("updateSchemaOnPublish", UNSET)

        create_data_store_request = cls(
            name=name,
            app_uuid=app_uuid,
            data_source_key=data_source_key,
            entities=entities,
            description=description,
            auto_update_schema=auto_update_schema,
            update_schema_on_publish=update_schema_on_publish,
        )

        return create_data_store_request
