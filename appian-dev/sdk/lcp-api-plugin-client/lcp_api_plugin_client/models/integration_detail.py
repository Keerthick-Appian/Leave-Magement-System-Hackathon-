from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.integration_detail_properties import IntegrationDetailProperties
    from ..models.integration_input import IntegrationInput
    from ..models.property_descriptor import PropertyDescriptor


T = TypeVar("T", bound="IntegrationDetail")


@_attrs_define
class IntegrationDetail:
    """Full detail for an integration including properties, input parameters, and the live-evaluated schema for the current
    configuration state. Use `schema` to discover which properties are valid. Fields present in `schema` but null in
    `properties` are available to set.

        Attributes:
            uuid (str): Integration UUID
            name (str): Display name
            description (str | Unset): Description
            connected_system_uuid (str | Unset): UUID of the parent connected system
            operation_id (str | Unset): Operation identifier from the connected system type's operations list.
            properties (IntegrationDetailProperties | Unset): Configuration property values for the current schema state.
                Keys match the `schema` array. Null value means the field is available but not yet set. Fields not in the
                current schema are absent.
            inputs (list[IntegrationInput] | Unset): Rule input parameters
            schema (list[PropertyDescriptor] | Unset): Live-evaluated flat list of PropertyDescriptors valid for the current
                configuration state. Use this to know what fields to set next.
            version_id (str | Unset): Version ID for optimistic concurrency control. Include in PUT/DELETE requests to
                prevent stale writes.
    """

    uuid: str
    name: str
    description: str | Unset = UNSET
    connected_system_uuid: str | Unset = UNSET
    operation_id: str | Unset = UNSET
    properties: IntegrationDetailProperties | Unset = UNSET
    inputs: list[IntegrationInput] | Unset = UNSET
    schema: list[PropertyDescriptor] | Unset = UNSET
    version_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        description = self.description

        connected_system_uuid = self.connected_system_uuid

        operation_id = self.operation_id

        properties: dict[str, Any] | Unset = UNSET
        if not isinstance(self.properties, Unset):
            properties = self.properties.to_dict()

        inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = []
            for inputs_item_data in self.inputs:
                inputs_item = inputs_item_data.to_dict()
                inputs.append(inputs_item)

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
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if connected_system_uuid is not UNSET:
            field_dict["connectedSystemUuid"] = connected_system_uuid
        if operation_id is not UNSET:
            field_dict["operationId"] = operation_id
        if properties is not UNSET:
            field_dict["properties"] = properties
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if schema is not UNSET:
            field_dict["schema"] = schema
        if version_id is not UNSET:
            field_dict["versionId"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration_detail_properties import IntegrationDetailProperties  # noqa: PLC0415
        from ..models.integration_input import IntegrationInput  # noqa: PLC0415
        from ..models.property_descriptor import PropertyDescriptor  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        description = d.pop("description", UNSET)

        connected_system_uuid = d.pop("connectedSystemUuid", UNSET)

        operation_id = d.pop("operationId", UNSET)

        _properties = d.pop("properties", UNSET)
        properties: IntegrationDetailProperties | Unset
        if isinstance(_properties, Unset):
            properties = UNSET
        else:
            properties = IntegrationDetailProperties.from_dict(_properties)

        _inputs = d.pop("inputs", UNSET)
        inputs: list[IntegrationInput] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = IntegrationInput.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        _schema = d.pop("schema", UNSET)
        schema: list[PropertyDescriptor] | Unset = UNSET
        if _schema is not UNSET:
            schema = []
            for schema_item_data in _schema:
                schema_item = PropertyDescriptor.from_dict(schema_item_data)

                schema.append(schema_item)

        version_id = d.pop("versionId", UNSET)

        integration_detail = cls(
            uuid=uuid,
            name=name,
            description=description,
            connected_system_uuid=connected_system_uuid,
            operation_id=operation_id,
            properties=properties,
            inputs=inputs,
            schema=schema,
            version_id=version_id,
        )

        integration_detail.additional_properties = d
        return integration_detail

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
