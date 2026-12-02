from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.record_type_design_object_capabilities_type_0 import RecordTypeDesignObjectCapabilitiesType0
    from ..models.record_type_field import RecordTypeField
    from ..models.record_type_relationship import RecordTypeRelationship


T = TypeVar("T", bound="RecordTypeDesignObject")


@_attrs_define
class RecordTypeDesignObject:
    """A Record Type defines a business entity with fields, relationships, and views.

    Attributes:
        uuid (str): UUID of the record type.
        name (str): Name of the record type
        plural_name (str): Plural name of the record type
        description (None | str | Unset): Description of the record type
        data_source (None | str | Unset): Name of the data source for the record type's backing database table. If not
            provided, uses the first available business data source.
        fields (list[RecordTypeField] | None | Unset): Record type fields. On create, if no primary key field is
            specified, a default "id" integer field is created. On read with expand=fields, returns existing fields.
        relationships (list[RecordTypeRelationship] | None | Unset): Record type relationships (included when
            expand=relationships)
        sql_name (None | str | Unset): SQL table name for this record type. Null when the record type is not SQL-
            enabled.
        capabilities (None | RecordTypeDesignObjectCapabilitiesType0 | Unset): Available capabilities for this record
            type. Only included when expand=capabilities is specified on the request. Allows simpler filtering.
    """

    uuid: str
    name: str
    plural_name: str
    description: None | str | Unset = UNSET
    data_source: None | str | Unset = UNSET
    fields: list[RecordTypeField] | None | Unset = UNSET
    relationships: list[RecordTypeRelationship] | None | Unset = UNSET
    sql_name: None | str | Unset = UNSET
    capabilities: None | RecordTypeDesignObjectCapabilitiesType0 | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.record_type_design_object_capabilities_type_0 import (
            RecordTypeDesignObjectCapabilitiesType0,  # noqa: PLC0415
        )

        uuid = self.uuid

        name = self.name

        plural_name = self.plural_name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        data_source: None | str | Unset
        if isinstance(self.data_source, Unset):
            data_source = UNSET
        else:
            data_source = self.data_source

        fields: list[dict[str, Any]] | None | Unset
        if isinstance(self.fields, Unset):
            fields = UNSET
        elif isinstance(self.fields, list):
            fields = []
            for fields_type_0_item_data in self.fields:
                fields_type_0_item = fields_type_0_item_data.to_dict()
                fields.append(fields_type_0_item)

        else:
            fields = self.fields

        relationships: list[dict[str, Any]] | None | Unset
        if isinstance(self.relationships, Unset):
            relationships = UNSET
        elif isinstance(self.relationships, list):
            relationships = []
            for relationships_type_0_item_data in self.relationships:
                relationships_type_0_item = relationships_type_0_item_data.to_dict()
                relationships.append(relationships_type_0_item)

        else:
            relationships = self.relationships

        sql_name: None | str | Unset
        if isinstance(self.sql_name, Unset):
            sql_name = UNSET
        else:
            sql_name = self.sql_name

        capabilities: dict[str, Any] | None | Unset
        if isinstance(self.capabilities, Unset):
            capabilities = UNSET
        elif isinstance(self.capabilities, RecordTypeDesignObjectCapabilitiesType0):
            capabilities = self.capabilities.to_dict()
        else:
            capabilities = self.capabilities

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "pluralName": plural_name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if data_source is not UNSET:
            field_dict["dataSource"] = data_source
        if fields is not UNSET:
            field_dict["fields"] = fields
        if relationships is not UNSET:
            field_dict["relationships"] = relationships
        if sql_name is not UNSET:
            field_dict["sqlName"] = sql_name
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.record_type_design_object_capabilities_type_0 import (
            RecordTypeDesignObjectCapabilitiesType0,  # noqa: PLC0415
        )
        from ..models.record_type_field import RecordTypeField  # noqa: PLC0415
        from ..models.record_type_relationship import RecordTypeRelationship  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        plural_name = d.pop("pluralName")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_data_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        data_source = _parse_data_source(d.pop("dataSource", UNSET))

        def _parse_fields(data: object) -> list[RecordTypeField] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                fields_type_0 = []
                _fields_type_0 = data
                for fields_type_0_item_data in _fields_type_0:
                    fields_type_0_item = RecordTypeField.from_dict(fields_type_0_item_data)

                    fields_type_0.append(fields_type_0_item)

                return fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RecordTypeField] | None | Unset, data)

        fields = _parse_fields(d.pop("fields", UNSET))

        def _parse_relationships(data: object) -> list[RecordTypeRelationship] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                relationships_type_0 = []
                _relationships_type_0 = data
                for relationships_type_0_item_data in _relationships_type_0:
                    relationships_type_0_item = RecordTypeRelationship.from_dict(relationships_type_0_item_data)

                    relationships_type_0.append(relationships_type_0_item)

                return relationships_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RecordTypeRelationship] | None | Unset, data)

        relationships = _parse_relationships(d.pop("relationships", UNSET))

        def _parse_sql_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sql_name = _parse_sql_name(d.pop("sqlName", UNSET))

        def _parse_capabilities(data: object) -> None | RecordTypeDesignObjectCapabilitiesType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                capabilities_type_0 = RecordTypeDesignObjectCapabilitiesType0.from_dict(data)

                return capabilities_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RecordTypeDesignObjectCapabilitiesType0 | Unset, data)

        capabilities = _parse_capabilities(d.pop("capabilities", UNSET))

        record_type_design_object = cls(
            uuid=uuid,
            name=name,
            plural_name=plural_name,
            description=description,
            data_source=data_source,
            fields=fields,
            relationships=relationships,
            sql_name=sql_name,
            capabilities=capabilities,
        )

        return record_type_design_object
