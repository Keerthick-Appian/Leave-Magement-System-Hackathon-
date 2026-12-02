from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.connected_system_detail_properties import ConnectedSystemDetailProperties
    from ..models.property_descriptor import PropertyDescriptor


T = TypeVar("T", bound="ConnectedSystemDetail")


@_attrs_define
class ConnectedSystemDetail:
    """Full detail for a connected system including non-credential property values and the live-evaluated schema for the
    current configuration state. Use `schema` to discover which properties are valid given the current field values
    (e.g., which auth-specific fields are active). Fields present in `schema` but null in `properties` are available to
    set. Fields absent from `schema` are not valid for the current state.

        Attributes:
            uuid (str): Connected system UUID
            name (str): Display name
            type_ (str): Connected system type identifier Example: system.http.
            description (str | Unset): Description
            properties (ConnectedSystemDetailProperties | Unset): Configuration property values for the current schema
                state. Keys match the `schema` array. Null value means the field is available but not yet set. Credential fields
                are always null. Fields not in the current schema are absent.
            schema (list[PropertyDescriptor] | Unset): Live-evaluated flat list of PropertyDescriptors valid for the current
                configuration state. Changes when a discriminator field (e.g., authType) is updated. Use this to know what
                fields to set next.
            version_id (str | Unset): Version ID for optimistic concurrency control. Include in PUT/DELETE requests to
                prevent stale writes.
    """

    uuid: str
    name: str
    type_: str
    description: str | Unset = UNSET
    properties: ConnectedSystemDetailProperties | Unset = UNSET
    schema: list[PropertyDescriptor] | Unset = UNSET
    version_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        type_ = self.type_

        description = self.description

        properties: dict[str, Any] | Unset = UNSET
        if not isinstance(self.properties, Unset):
            properties = self.properties.to_dict()

        schema: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.schema, Unset):
            schema = []
            for schema_item_data in self.schema:
                schema_item = schema_item_data.to_dict()
                schema.append(schema_item)

        version_id = self.version_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "type": type_,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if properties is not UNSET:
            field_dict["properties"] = properties
        if schema is not UNSET:
            field_dict["schema"] = schema
        if version_id is not UNSET:
            field_dict["versionId"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connected_system_detail_properties import ConnectedSystemDetailProperties  # noqa: PLC0415
        from ..models.property_descriptor import PropertyDescriptor  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        type_ = d.pop("type")

        description = d.pop("description", UNSET)

        _properties = d.pop("properties", UNSET)
        properties: ConnectedSystemDetailProperties | Unset
        if isinstance(_properties, Unset):
            properties = UNSET
        else:
            properties = ConnectedSystemDetailProperties.from_dict(_properties)

        _schema = d.pop("schema", UNSET)
        schema: list[PropertyDescriptor] | Unset = UNSET
        if _schema is not UNSET:
            schema = []
            for schema_item_data in _schema:
                schema_item = PropertyDescriptor.from_dict(schema_item_data)

                schema.append(schema_item)

        version_id = d.pop("versionId", UNSET)

        connected_system_detail = cls(
            uuid=uuid,
            name=name,
            type_=type_,
            description=description,
            properties=properties,
            schema=schema,
            version_id=version_id,
        )

        connected_system_detail.additional_properties = d
        return connected_system_detail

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
