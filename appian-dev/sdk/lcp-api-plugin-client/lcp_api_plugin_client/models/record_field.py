from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.record_field_calculation_type import RecordFieldCalculationType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.record_field_meta_data import RecordFieldMetaData


T = TypeVar("T", bound="RecordField")


@_attrs_define
class RecordField:
    """A record type field in the *type-system* vocabulary — the projection `GET /record-types/{uuid}/fields` and the
    batch's `fields` section return.

    This is not the same projection as the `fields[]` inside a `RecordType` definition, which speaks the write
    vocabulary (`fieldName`, `fieldType`, `sourceFieldName`, `isPrimaryKey`, …). The two share only `uuid`, and neither
    is complete: the four properties below that the definition cannot see — `isCustomField`, `expression`,
    `calculationType` and `fieldMetaData` — are why this read exists.

        Attributes:
            name (str | Unset): The field name. Spelled `fieldName` in a `RecordType` definition. Example: customerId.
            uuid (str | Unset): The field UUID. The only key both projections of a field share. Example: field-uuid-123.
            type_ (str | Unset): The field's type as a fully qualified XML QName, not the definition's `fieldType` enum.
                `{http://www.appian.com/ae/types/2009}Integer` here is `NUMBER_INTEGER` there.
                 Example: {http://www.appian.com/ae/types/2009}Integer.
            is_custom_field (bool | Unset): Whether this is a custom (expression-derived) field rather than a source column.
                Always present. Load-bearing beyond the data: it selects the write route, so a `PUT` to `fields/{uuid}` for a
                custom field is rejected with `400` rather than guessed at, and vice versa for `custom-fields/{uuid}`.
                 Example: False.
            expression (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation (parse +
                eval). Invalid expressions are rejected with HTTP 400.
            calculation_type (RecordFieldCalculationType | Unset): When a custom field's value is computed. Present only for
                a custom field whose calculation type is set; a custom field with none is served without this key rather than
                with a null.
                 Example: REAL_TIME.
            field_meta_data (list[RecordFieldMetaData] | Unset): The field's metadata slots, each of which may map an
                interface onto the field. Read-only, and served by no other read — the mapping otherwise exists only in the
                record type's export.

                A mapped slot is what a reference such as `recordType!Case.fields.title.ui.input` resolves through, so a caller
                that cannot see this array cannot resolve such a reference at all. Absent, rather than an empty array, for a
                field with no slots.
    """

    name: str | Unset = UNSET
    uuid: str | Unset = UNSET
    type_: str | Unset = UNSET
    is_custom_field: bool | Unset = UNSET
    expression: str | Unset = UNSET
    calculation_type: RecordFieldCalculationType | Unset = UNSET
    field_meta_data: list[RecordFieldMetaData] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        uuid = self.uuid

        type_ = self.type_

        is_custom_field = self.is_custom_field

        expression = self.expression

        calculation_type: str | Unset = UNSET
        if not isinstance(self.calculation_type, Unset):
            calculation_type = self.calculation_type.value

        field_meta_data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.field_meta_data, Unset):
            field_meta_data = []
            for field_meta_data_item_data in self.field_meta_data:
                field_meta_data_item = field_meta_data_item_data.to_dict()
                field_meta_data.append(field_meta_data_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if type_ is not UNSET:
            field_dict["type"] = type_
        if is_custom_field is not UNSET:
            field_dict["isCustomField"] = is_custom_field
        if expression is not UNSET:
            field_dict["expression"] = expression
        if calculation_type is not UNSET:
            field_dict["calculationType"] = calculation_type
        if field_meta_data is not UNSET:
            field_dict["fieldMetaData"] = field_meta_data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.record_field_meta_data import RecordFieldMetaData  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        uuid = d.pop("uuid", UNSET)

        type_ = d.pop("type", UNSET)

        is_custom_field = d.pop("isCustomField", UNSET)

        expression = d.pop("expression", UNSET)

        _calculation_type = d.pop("calculationType", UNSET)
        calculation_type: RecordFieldCalculationType | Unset
        if isinstance(_calculation_type, Unset):
            calculation_type = UNSET
        else:
            calculation_type = RecordFieldCalculationType(_calculation_type)

        _field_meta_data = d.pop("fieldMetaData", UNSET)
        field_meta_data: list[RecordFieldMetaData] | Unset = UNSET
        if _field_meta_data is not UNSET:
            field_meta_data = []
            for field_meta_data_item_data in _field_meta_data:
                field_meta_data_item = RecordFieldMetaData.from_dict(field_meta_data_item_data)

                field_meta_data.append(field_meta_data_item)

        record_field = cls(
            name=name,
            uuid=uuid,
            type_=type_,
            is_custom_field=is_custom_field,
            expression=expression,
            calculation_type=calculation_type,
            field_meta_data=field_meta_data,
        )

        record_field.additional_properties = d
        return record_field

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
