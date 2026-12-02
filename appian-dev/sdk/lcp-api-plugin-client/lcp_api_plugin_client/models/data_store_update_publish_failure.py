from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_store_validation_item import DataStoreValidationItem


T = TypeVar("T", bound="DataStoreUpdatePublishFailure")


@_attrs_define
class DataStoreUpdatePublishFailure:
    """An update whose draft was saved but could not be published (422).

    Distinct from the create's failure because the caller has been left somewhere else: the store already existed, so
    the **previously published version is still in effect** and unchanged, while the draft now holds the failed edit.
    Read it back with ``?version=draft``, fix it, and PUT again.

        Attributes:
            error (str | Unset): What failed and what state the store is in, including — when ``updateSchemaOnPublish`` was
                false — that the publish was not allowed to alter the data source, since that is this endpoint's default and so
                as likely a cause as the request.
            uuid (str | Unset):
            draft_saved (bool | Unset): Always true on this path: the platform saves the draft first and only then
                validates.
            published_version_unchanged (bool | Unset): Always true on this path. The version the platform queries through
                was not touched by the failed publish.
            valid (bool | None | Unset): Always false or null. Null is an abstention — see DataStorePublishFailure.
            data_source (list[DataStoreValidationItem] | Unset):
            mapping_annotations (list[DataStoreValidationItem] | Unset):
            schema (list[DataStoreValidationItem] | Unset):
    """

    error: str | Unset = UNSET
    uuid: str | Unset = UNSET
    draft_saved: bool | Unset = UNSET
    published_version_unchanged: bool | Unset = UNSET
    valid: bool | None | Unset = UNSET
    data_source: list[DataStoreValidationItem] | Unset = UNSET
    mapping_annotations: list[DataStoreValidationItem] | Unset = UNSET
    schema: list[DataStoreValidationItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        error = self.error

        uuid = self.uuid

        draft_saved = self.draft_saved

        published_version_unchanged = self.published_version_unchanged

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
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if draft_saved is not UNSET:
            field_dict["draftSaved"] = draft_saved
        if published_version_unchanged is not UNSET:
            field_dict["publishedVersionUnchanged"] = published_version_unchanged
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

        uuid = d.pop("uuid", UNSET)

        draft_saved = d.pop("draftSaved", UNSET)

        published_version_unchanged = d.pop("publishedVersionUnchanged", UNSET)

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

        data_store_update_publish_failure = cls(
            error=error,
            uuid=uuid,
            draft_saved=draft_saved,
            published_version_unchanged=published_version_unchanged,
            valid=valid,
            data_source=data_source,
            mapping_annotations=mapping_annotations,
            schema=schema,
        )

        data_store_update_publish_failure.additional_properties = d
        return data_store_update_publish_failure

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
