from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.change_record_type_source_response_fields_added_item import (
        ChangeRecordTypeSourceResponseFieldsAddedItem,
    )
    from ..models.change_record_type_source_response_fields_remapped_item import (
        ChangeRecordTypeSourceResponseFieldsRemappedItem,
    )
    from ..models.change_record_type_source_response_record_id_changed import (
        ChangeRecordTypeSourceResponseRecordIdChanged,
    )
    from ..models.change_record_type_source_response_source import ChangeRecordTypeSourceResponseSource
    from ..models.change_record_type_source_response_types_changed_item import (
        ChangeRecordTypeSourceResponseTypesChangedItem,
    )


T = TypeVar("T", bound="ChangeRecordTypeSourceResponse")


@_attrs_define
class ChangeRecordTypeSourceResponse:
    """What the source change did to every field. Identical in shape for a dry run, with `dryRun` true and nothing written.

    Attributes:
        record_type_uuid (str | Unset):  Example: abc-123-def-456.
        dry_run (bool | Unset): True when nothing was written. Example: False.
        source (ChangeRecordTypeSourceResponseSource | Unset): The table the record type now reads.
        record_id_field (str | Unset): The field that identifies a row after the change. Example: id.
        record_id_column (str | Unset): The column that field reads. Example: id.
        record_id_changed (ChangeRecordTypeSourceResponseRecordIdChanged | Unset): Present only when the record id moved
            to a different field.
        fields_remapped (list[ChangeRecordTypeSourceResponseFieldsRemappedItem] | Unset): Existing fields that now read
            a different column.
        fields_added (list[ChangeRecordTypeSourceResponseFieldsAddedItem] | Unset): Fields created for target columns
            nothing read.
        types_changed (list[ChangeRecordTypeSourceResponseTypesChangedItem] | Unset): Fields whose type changed because
            the new column could not be read as the old one.
        types_retained (list[str] | Unset): Existing fields that kept their type, because the new column can be read as
            it. Example: ['id'].
        columns_ignored (list[str] | Unset): Target columns no field reads — those excluded with `include: false`, and,
            when `addNewColumnsAsFields` is false, the ones that were not added.
        custom_fields_carried_over (list[str] | Unset): Custom (expression-backed) fields, which have no column and so
            are untouched by a source change. Example: ['fullName'].
        version_id (str | Unset): The record type's version ID after the change, for optimistic concurrency control on
            the next write. Example: 42.
        field_warnings (list[str] | Unset): What the change could not verify, and what it did not carry. Absent when
            there is nothing to warn about.
    """

    record_type_uuid: str | Unset = UNSET
    dry_run: bool | Unset = UNSET
    source: ChangeRecordTypeSourceResponseSource | Unset = UNSET
    record_id_field: str | Unset = UNSET
    record_id_column: str | Unset = UNSET
    record_id_changed: ChangeRecordTypeSourceResponseRecordIdChanged | Unset = UNSET
    fields_remapped: list[ChangeRecordTypeSourceResponseFieldsRemappedItem] | Unset = UNSET
    fields_added: list[ChangeRecordTypeSourceResponseFieldsAddedItem] | Unset = UNSET
    types_changed: list[ChangeRecordTypeSourceResponseTypesChangedItem] | Unset = UNSET
    types_retained: list[str] | Unset = UNSET
    columns_ignored: list[str] | Unset = UNSET
    custom_fields_carried_over: list[str] | Unset = UNSET
    version_id: str | Unset = UNSET
    field_warnings: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        record_type_uuid = self.record_type_uuid

        dry_run = self.dry_run

        source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.to_dict()

        record_id_field = self.record_id_field

        record_id_column = self.record_id_column

        record_id_changed: dict[str, Any] | Unset = UNSET
        if not isinstance(self.record_id_changed, Unset):
            record_id_changed = self.record_id_changed.to_dict()

        fields_remapped: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fields_remapped, Unset):
            fields_remapped = []
            for fields_remapped_item_data in self.fields_remapped:
                fields_remapped_item = fields_remapped_item_data.to_dict()
                fields_remapped.append(fields_remapped_item)

        fields_added: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fields_added, Unset):
            fields_added = []
            for fields_added_item_data in self.fields_added:
                fields_added_item = fields_added_item_data.to_dict()
                fields_added.append(fields_added_item)

        types_changed: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.types_changed, Unset):
            types_changed = []
            for types_changed_item_data in self.types_changed:
                types_changed_item = types_changed_item_data.to_dict()
                types_changed.append(types_changed_item)

        types_retained: list[str] | Unset = UNSET
        if not isinstance(self.types_retained, Unset):
            types_retained = self.types_retained

        columns_ignored: list[str] | Unset = UNSET
        if not isinstance(self.columns_ignored, Unset):
            columns_ignored = self.columns_ignored

        custom_fields_carried_over: list[str] | Unset = UNSET
        if not isinstance(self.custom_fields_carried_over, Unset):
            custom_fields_carried_over = self.custom_fields_carried_over

        version_id = self.version_id

        field_warnings: list[str] | Unset = UNSET
        if not isinstance(self.field_warnings, Unset):
            field_warnings = self.field_warnings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if record_type_uuid is not UNSET:
            field_dict["recordTypeUuid"] = record_type_uuid
        if dry_run is not UNSET:
            field_dict["dryRun"] = dry_run
        if source is not UNSET:
            field_dict["source"] = source
        if record_id_field is not UNSET:
            field_dict["recordIdField"] = record_id_field
        if record_id_column is not UNSET:
            field_dict["recordIdColumn"] = record_id_column
        if record_id_changed is not UNSET:
            field_dict["recordIdChanged"] = record_id_changed
        if fields_remapped is not UNSET:
            field_dict["fieldsRemapped"] = fields_remapped
        if fields_added is not UNSET:
            field_dict["fieldsAdded"] = fields_added
        if types_changed is not UNSET:
            field_dict["typesChanged"] = types_changed
        if types_retained is not UNSET:
            field_dict["typesRetained"] = types_retained
        if columns_ignored is not UNSET:
            field_dict["columnsIgnored"] = columns_ignored
        if custom_fields_carried_over is not UNSET:
            field_dict["customFieldsCarriedOver"] = custom_fields_carried_over
        if version_id is not UNSET:
            field_dict["versionId"] = version_id
        if field_warnings is not UNSET:
            field_dict["_warnings"] = field_warnings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.change_record_type_source_response_fields_added_item import (
            ChangeRecordTypeSourceResponseFieldsAddedItem,  # noqa: PLC0415
        )
        from ..models.change_record_type_source_response_fields_remapped_item import (
            ChangeRecordTypeSourceResponseFieldsRemappedItem,  # noqa: PLC0415
        )
        from ..models.change_record_type_source_response_record_id_changed import (
            ChangeRecordTypeSourceResponseRecordIdChanged,  # noqa: PLC0415
        )
        from ..models.change_record_type_source_response_source import ChangeRecordTypeSourceResponseSource  # noqa: PLC0415
        from ..models.change_record_type_source_response_types_changed_item import (
            ChangeRecordTypeSourceResponseTypesChangedItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        record_type_uuid = d.pop("recordTypeUuid", UNSET)

        dry_run = d.pop("dryRun", UNSET)

        _source = d.pop("source", UNSET)
        source: ChangeRecordTypeSourceResponseSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = ChangeRecordTypeSourceResponseSource.from_dict(_source)

        record_id_field = d.pop("recordIdField", UNSET)

        record_id_column = d.pop("recordIdColumn", UNSET)

        _record_id_changed = d.pop("recordIdChanged", UNSET)
        record_id_changed: ChangeRecordTypeSourceResponseRecordIdChanged | Unset
        if isinstance(_record_id_changed, Unset):
            record_id_changed = UNSET
        else:
            record_id_changed = ChangeRecordTypeSourceResponseRecordIdChanged.from_dict(_record_id_changed)

        _fields_remapped = d.pop("fieldsRemapped", UNSET)
        fields_remapped: list[ChangeRecordTypeSourceResponseFieldsRemappedItem] | Unset = UNSET
        if _fields_remapped is not UNSET:
            fields_remapped = []
            for fields_remapped_item_data in _fields_remapped:
                fields_remapped_item = ChangeRecordTypeSourceResponseFieldsRemappedItem.from_dict(
                    fields_remapped_item_data
                )

                fields_remapped.append(fields_remapped_item)

        _fields_added = d.pop("fieldsAdded", UNSET)
        fields_added: list[ChangeRecordTypeSourceResponseFieldsAddedItem] | Unset = UNSET
        if _fields_added is not UNSET:
            fields_added = []
            for fields_added_item_data in _fields_added:
                fields_added_item = ChangeRecordTypeSourceResponseFieldsAddedItem.from_dict(fields_added_item_data)

                fields_added.append(fields_added_item)

        _types_changed = d.pop("typesChanged", UNSET)
        types_changed: list[ChangeRecordTypeSourceResponseTypesChangedItem] | Unset = UNSET
        if _types_changed is not UNSET:
            types_changed = []
            for types_changed_item_data in _types_changed:
                types_changed_item = ChangeRecordTypeSourceResponseTypesChangedItem.from_dict(types_changed_item_data)

                types_changed.append(types_changed_item)

        types_retained = cast(list[str], d.pop("typesRetained", UNSET))

        columns_ignored = cast(list[str], d.pop("columnsIgnored", UNSET))

        custom_fields_carried_over = cast(list[str], d.pop("customFieldsCarriedOver", UNSET))

        version_id = d.pop("versionId", UNSET)

        field_warnings = cast(list[str], d.pop("_warnings", UNSET))

        change_record_type_source_response = cls(
            record_type_uuid=record_type_uuid,
            dry_run=dry_run,
            source=source,
            record_id_field=record_id_field,
            record_id_column=record_id_column,
            record_id_changed=record_id_changed,
            fields_remapped=fields_remapped,
            fields_added=fields_added,
            types_changed=types_changed,
            types_retained=types_retained,
            columns_ignored=columns_ignored,
            custom_fields_carried_over=custom_fields_carried_over,
            version_id=version_id,
            field_warnings=field_warnings,
        )

        change_record_type_source_response.additional_properties = d
        return change_record_type_source_response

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
