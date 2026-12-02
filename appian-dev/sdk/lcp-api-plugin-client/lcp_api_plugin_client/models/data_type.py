from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_type_field import DataTypeField


T = TypeVar("T", bound="DataType")


@_attrs_define
class DataType:
    """An Appian custom data type (CDT) — the record-shaped types a designer authors in the Data Type designer and that
    appear in expressions as `type!{urn:com:appian:types:MyApp}MyType`.

    **Read-only.** There is no POST or PUT: creating and updating a data type writes an XSD through the platform's own
    schema writer, which is separate work. A client can download a data type and cannot round-trip one.

    **Identified by a qualified name, not by a UUID.** `uuid` below carries the string `{namespace}LocalName`, which is
    the product's own identity for a data type, and is what `GET /data-types`, a manifest entry and a `POST
    /objects/batch` item all use. Nothing else in this API's `uuid` fields looks like this, so a client that pattern-
    matches Appian UUIDs or builds a path segment out of one has to special-case a data type.

        Attributes:
            uuid (str): The qualified name, `{namespace}LocalName` — this type's identity, and what every other route in
                this API means by a data type's UUID.
                 Example: {urn:com:appian:types:MyApp}MyType.
            name (str): The local part of the qualified name: the name a designer sees, and the name `typename()` answers.
                Not unique on its own — two applications can each define an `Address` in their own namespace — which is why it
                is not the identity.
                 Example: MyType.
            namespace (str): The namespace part of the qualified name. An application-authored type gets
                `urn:com:appian:types:<application prefix>`; a type imported from an XSD keeps the schema's own namespace, which
                is where a slash comes from.
                 Example: urn:com:appian:types:MyApp.
            fields (list[DataTypeField]): The type's fields in declaration order, a base type's first for a type that
                extends another. Inherited fields are not marked as such, so this is one flat list — complete for evaluating an
                expression against the type, insufficient for writing the type back. Never null; empty for a type that declares
                no fields.
            hidden (bool): Whether the type carries Appian's hidden flag, which keeps it out of designer pickers. True for
                most auto-generated types.
                 Example: False.
            system_type (bool): Whether this is a platform type rather than a designer-authored one. Always false for a type
                reached through an application's contents, which is the only way this API enumerates them; reported so a caller
                that asked for a qualified name directly can tell.
                 Example: False.
            auto_generated (bool): Whether Appian generated this type rather than a designer authoring it — the wrapper
                types a web service integration or a process model creates.
                 Example: False.
            description (None | str | Unset): The designer-authored description, or null. Example: A request submitted
                through the customer portal.
            version_id (None | str | Unset): An **opaque** change token, meaningful only compared against a previous
                `versionId` for the same qualified name. It is the environment's own numeric id for this version of the type,
                which Appian mints afresh each time the type is republished, so it changes when the type does. Like every other
                `versionId` in this API it must never be parsed, ordered, or compared across environments. It may also change
                when an application is re-imported without the type having been edited, which a client sees as a spurious change
                rather than as a missed one. Unlike other object types it is not accepted on a write, because there is no write.
                 Example: 5138.
    """

    uuid: str
    name: str
    namespace: str
    fields: list[DataTypeField]
    hidden: bool
    system_type: bool
    auto_generated: bool
    description: None | str | Unset = UNSET
    version_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        namespace = self.namespace

        fields = []
        for fields_item_data in self.fields:
            fields_item = fields_item_data.to_dict()
            fields.append(fields_item)

        hidden = self.hidden

        system_type = self.system_type

        auto_generated = self.auto_generated

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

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
                "namespace": namespace,
                "fields": fields,
                "hidden": hidden,
                "systemType": system_type,
                "autoGenerated": auto_generated,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if version_id is not UNSET:
            field_dict["versionId"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_type_field import DataTypeField  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        namespace = d.pop("namespace")

        fields = []
        _fields = d.pop("fields")
        for fields_item_data in _fields:
            fields_item = DataTypeField.from_dict(fields_item_data)

            fields.append(fields_item)

        hidden = d.pop("hidden")

        system_type = d.pop("systemType")

        auto_generated = d.pop("autoGenerated")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_version_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        version_id = _parse_version_id(d.pop("versionId", UNSET))

        data_type = cls(
            uuid=uuid,
            name=name,
            namespace=namespace,
            fields=fields,
            hidden=hidden,
            system_type=system_type,
            auto_generated=auto_generated,
            description=description,
            version_id=version_id,
        )

        data_type.additional_properties = d
        return data_type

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
