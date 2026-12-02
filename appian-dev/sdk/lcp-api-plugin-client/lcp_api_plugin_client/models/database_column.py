from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatabaseColumn")


@_attrs_define
class DatabaseColumn:
    """
    Attributes:
        name (str | Unset):  Example: email_address.
        source_field_type (str | Unset): The column's SQL type, as the database reports it. Example: VARCHAR.
        is_primary_key (bool | Unset):  Example: False.
        is_unique (bool | Unset):  Example: False.
        recommended_type (str | Unset): The Appian field type Appian would map this column to. Example: TEXT.
        interchangeable_types (list[str] | Unset): The Appian field types this column can be read as instead — the only
            values a `fieldMappings` `type` will be accepted from. Example: ['TEXT'].
        composite_pk_precedence (int | Unset): This column's position in a composite primary key. Absent unless the
            column is part of one. Example: 1.
        scale (int | Unset): Digits to the right of the decimal point, for a `DECIMAL` column — a `DECIMAL(10,2)`
            reports a scale of 2. Reported only when the source database reports the column as JDBC `DECIMAL`, so in
            practice it is absent for every other column type; absent when the scale is zero; and absent on Appian before
            26.7, which does not report precision at all. Vendors disagree about what counts as `DECIMAL`: MariaDB and MySQL
            report both `DECIMAL` and `NUMERIC` that way, but an Oracle `NUMBER` and a SQL Server `NUMERIC` are JDBC
            `NUMERIC` and report no scale even though they have one. Treat the key's absence as "not reported", not as
            "scale zero". Example: 2.
        width (int | Unset): Precision — total significant digits — for a `DECIMAL` column, so a `DECIMAL(10,2)` reports
            a width of 10. This is not a character column's declared length; a `VARCHAR(255)` reports no width. Reported
            under exactly the conditions described for `scale`, including the same per-vendor caveat, and absent on Appian
            before 26.7. Example: 10.
        suggested_field_name (str | Unset): The record field name creation would derive from this column, unless a
            `fieldMappings` entry names another. Example: emailAddress.
        suggested_display_name (str | Unset): The field label creation would derive from this column. Example: Email
            Address.
    """

    name: str | Unset = UNSET
    source_field_type: str | Unset = UNSET
    is_primary_key: bool | Unset = UNSET
    is_unique: bool | Unset = UNSET
    recommended_type: str | Unset = UNSET
    interchangeable_types: list[str] | Unset = UNSET
    composite_pk_precedence: int | Unset = UNSET
    scale: int | Unset = UNSET
    width: int | Unset = UNSET
    suggested_field_name: str | Unset = UNSET
    suggested_display_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        source_field_type = self.source_field_type

        is_primary_key = self.is_primary_key

        is_unique = self.is_unique

        recommended_type = self.recommended_type

        interchangeable_types: list[str] | Unset = UNSET
        if not isinstance(self.interchangeable_types, Unset):
            interchangeable_types = self.interchangeable_types

        composite_pk_precedence = self.composite_pk_precedence

        scale = self.scale

        width = self.width

        suggested_field_name = self.suggested_field_name

        suggested_display_name = self.suggested_display_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if source_field_type is not UNSET:
            field_dict["sourceFieldType"] = source_field_type
        if is_primary_key is not UNSET:
            field_dict["isPrimaryKey"] = is_primary_key
        if is_unique is not UNSET:
            field_dict["isUnique"] = is_unique
        if recommended_type is not UNSET:
            field_dict["recommendedType"] = recommended_type
        if interchangeable_types is not UNSET:
            field_dict["interchangeableTypes"] = interchangeable_types
        if composite_pk_precedence is not UNSET:
            field_dict["compositePkPrecedence"] = composite_pk_precedence
        if scale is not UNSET:
            field_dict["scale"] = scale
        if width is not UNSET:
            field_dict["width"] = width
        if suggested_field_name is not UNSET:
            field_dict["suggestedFieldName"] = suggested_field_name
        if suggested_display_name is not UNSET:
            field_dict["suggestedDisplayName"] = suggested_display_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        source_field_type = d.pop("sourceFieldType", UNSET)

        is_primary_key = d.pop("isPrimaryKey", UNSET)

        is_unique = d.pop("isUnique", UNSET)

        recommended_type = d.pop("recommendedType", UNSET)

        interchangeable_types = cast(list[str], d.pop("interchangeableTypes", UNSET))

        composite_pk_precedence = d.pop("compositePkPrecedence", UNSET)

        scale = d.pop("scale", UNSET)

        width = d.pop("width", UNSET)

        suggested_field_name = d.pop("suggestedFieldName", UNSET)

        suggested_display_name = d.pop("suggestedDisplayName", UNSET)

        database_column = cls(
            name=name,
            source_field_type=source_field_type,
            is_primary_key=is_primary_key,
            is_unique=is_unique,
            recommended_type=recommended_type,
            interchangeable_types=interchangeable_types,
            composite_pk_precedence=composite_pk_precedence,
            scale=scale,
            width=width,
            suggested_field_name=suggested_field_name,
            suggested_display_name=suggested_display_name,
        )

        database_column.additional_properties = d
        return database_column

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
