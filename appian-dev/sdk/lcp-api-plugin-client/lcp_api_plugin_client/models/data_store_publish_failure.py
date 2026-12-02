from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_store_validation_item import DataStoreValidationItem


T = TypeVar("T", bound="DataStorePublishFailure")


@_attrs_define
class DataStorePublishFailure:
    """A create whose draft was saved but could not be published (422).

    This is **not** a no-op. The platform saves the draft before it validates and keeps it, so an object now exists: fix
    it with PUT /data-stores/{uuid} or remove it with the delete. Rolling it back would discard both the caller's work
    and the object the validation errors refer to.

        Attributes:
            error (str | Unset): What failed, and what state the caller has been left in.
            draft_saved (bool | Unset): Whether a draft was written. Read this before ``uuid``: false means nothing exists
                to fix.
            uuid (None | str | Unset): UUID of the saved draft, so it can be addressed. Null when the draft was written but
                its uuid could not be read back.
            associated_with_application (bool | Unset): Whether the draft reached the application. False means it is an
                orphan — outside the app's dependency set and absent from its export — and only findable by uuid.
            valid (bool | None | Unset): Always false or null on this response. Null is an abstention: the publish failed
                for a reason validation never named, the ``error`` message carries the platform's own words, and the category
                arrays are absent.
            data_source (list[DataStoreValidationItem] | Unset):
            mapping_annotations (list[DataStoreValidationItem] | Unset):
            schema (list[DataStoreValidationItem] | Unset):
    """

    error: str | Unset = UNSET
    draft_saved: bool | Unset = UNSET
    uuid: None | str | Unset = UNSET
    associated_with_application: bool | Unset = UNSET
    valid: bool | None | Unset = UNSET
    data_source: list[DataStoreValidationItem] | Unset = UNSET
    mapping_annotations: list[DataStoreValidationItem] | Unset = UNSET
    schema: list[DataStoreValidationItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        error = self.error

        draft_saved = self.draft_saved

        uuid: None | str | Unset
        if isinstance(self.uuid, Unset):
            uuid = UNSET
        else:
            uuid = self.uuid

        associated_with_application = self.associated_with_application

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
        field_dict.update({})
        if error is not UNSET:
            field_dict["error"] = error
        if draft_saved is not UNSET:
            field_dict["draftSaved"] = draft_saved
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if associated_with_application is not UNSET:
            field_dict["associatedWithApplication"] = associated_with_application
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
        error = d.pop("error", UNSET)

        draft_saved = d.pop("draftSaved", UNSET)

        def _parse_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        uuid = _parse_uuid(d.pop("uuid", UNSET))

        associated_with_application = d.pop("associatedWithApplication", UNSET)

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

        data_store_publish_failure = cls(
            error=error,
            draft_saved=draft_saved,
            uuid=uuid,
            associated_with_application=associated_with_application,
            valid=valid,
            data_source=data_source,
            mapping_annotations=mapping_annotations,
            schema=schema,
        )

        data_store_publish_failure.additional_properties = d
        return data_store_publish_failure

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
