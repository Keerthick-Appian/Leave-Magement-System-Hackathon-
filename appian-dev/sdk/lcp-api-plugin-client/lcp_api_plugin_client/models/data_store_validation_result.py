from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_store_validation_item import DataStoreValidationItem


T = TypeVar("T", bound="DataStoreValidationResult")


@_attrs_define
class DataStoreValidationResult:
    """The result of validating one data store against its data source.

    A 200 means the check ran, not that the store is valid — read ``valid``. The three item categories are always
    present as arrays, because an empty array ("nothing was wrong here") and an omitted property ("this was not
    checked") are different answers.

        Attributes:
            uuid (str):
            version_number (int | None | Unset): The version that was validated.
            valid (bool | None | Unset): Whether the store validates. **Null is an abstention**: the platform returned no
                validation result at all, which is not the same as valid, and the category arrays are then absent.
            data_source (list[DataStoreValidationItem] | Unset): Problems reaching the database the store names — a JNDI key
                that resolves to nothing, a connection that fails. Fixed on the data source, not the store.
            mapping_annotations (list[DataStoreValidationItem] | Unset): Problems with the JPA annotations on a mapped
                custom data type. Fixed on the custom data type.
            schema (list[DataStoreValidationItem] | Unset): Problems where the tables do not match what the annotations
                describe — a missing table or column, an incompatible column type. Fixed in the database, or by publishing with
                ``updateSchemaOnPublish``.
    """

    uuid: str
    version_number: int | None | Unset = UNSET
    valid: bool | None | Unset = UNSET
    data_source: list[DataStoreValidationItem] | Unset = UNSET
    mapping_annotations: list[DataStoreValidationItem] | Unset = UNSET
    schema: list[DataStoreValidationItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        version_number: int | None | Unset
        if isinstance(self.version_number, Unset):
            version_number = UNSET
        else:
            version_number = self.version_number

        valid: bool | None | Unset
        if isinstance(self.valid, Unset):
            valid = UNSET
        else:
            valid = self.valid

        data_source: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data_source, Unset):
            data_source = []
            for data_source_item_data in self.data_source:
                data_source_item = data_source_item_data.to_dict()
                data_source.append(data_source_item)

        mapping_annotations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.mapping_annotations, Unset):
            mapping_annotations = []
            for mapping_annotations_item_data in self.mapping_annotations:
                mapping_annotations_item = mapping_annotations_item_data.to_dict()
                mapping_annotations.append(mapping_annotations_item)

        schema: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.schema, Unset):
            schema = []
            for schema_item_data in self.schema:
                schema_item = schema_item_data.to_dict()
                schema.append(schema_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
            }
        )
        if version_number is not UNSET:
            field_dict["versionNumber"] = version_number
        if valid is not UNSET:
            field_dict["valid"] = valid
        if data_source is not UNSET:
            field_dict["dataSource"] = data_source
        if mapping_annotations is not UNSET:
            field_dict["mappingAnnotations"] = mapping_annotations
        if schema is not UNSET:
            field_dict["schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_store_validation_item import DataStoreValidationItem  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        def _parse_version_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        version_number = _parse_version_number(d.pop("versionNumber", UNSET))

        def _parse_valid(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        valid = _parse_valid(d.pop("valid", UNSET))

        _data_source = d.pop("dataSource", UNSET)
        data_source: list[DataStoreValidationItem] | Unset = UNSET
        if _data_source is not UNSET:
            data_source = []
            for data_source_item_data in _data_source:
                data_source_item = DataStoreValidationItem.from_dict(data_source_item_data)

                data_source.append(data_source_item)

        _mapping_annotations = d.pop("mappingAnnotations", UNSET)
        mapping_annotations: list[DataStoreValidationItem] | Unset = UNSET
        if _mapping_annotations is not UNSET:
            mapping_annotations = []
            for mapping_annotations_item_data in _mapping_annotations:
                mapping_annotations_item = DataStoreValidationItem.from_dict(mapping_annotations_item_data)

                mapping_annotations.append(mapping_annotations_item)

        _schema = d.pop("schema", UNSET)
        schema: list[DataStoreValidationItem] | Unset = UNSET
        if _schema is not UNSET:
            schema = []
            for schema_item_data in _schema:
                schema_item = DataStoreValidationItem.from_dict(schema_item_data)

                schema.append(schema_item)

        data_store_validation_result = cls(
            uuid=uuid,
            version_number=version_number,
            valid=valid,
            data_source=data_source,
            mapping_annotations=mapping_annotations,
            schema=schema,
        )

        data_store_validation_result.additional_properties = d
        return data_store_validation_result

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
