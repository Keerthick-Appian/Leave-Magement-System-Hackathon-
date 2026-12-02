from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.source_field_mapping_type import SourceFieldMappingType
from ..types import UNSET, Unset

T = TypeVar("T", bound="SourceFieldMapping")


@_attrs_define
class SourceFieldMapping:
    """How one database column maps to one record field. A record field name never has to equal its column name:
    `sourceFieldName` always names the real column, and `fieldName` names the record field that reads it.

    Used by `POST /record-types` with `createTable: false`, where the entries are the selection of columns to map, and
    by `PUT /record-types/{uuid}/source`, where they override how an already-mapped field is matched — there `fieldName`
    names the *existing* field to move onto that column.

        Attributes:
            source_field_name (str): The database column, matched case-insensitively against the table's columns. A column
                the table does not have is a 400 listing the ones it does. Example: EMAIL_ADDR.
            field_name (str | Unset): The record field name. Defaults to the column name converted to camelCase. On a source
                change, this is how an existing field is pointed at a differently-named column.
                 Example: emailAddress.
            display_name (str | Unset): The field's label. Defaults to the column name as Title Case. Example: Email
                Address.
            description (str | Unset): Field description explaining the field's purpose. Example: Primary email address for
                account notifications.
            type_ (SourceFieldMappingType | Unset): The Appian field type to read the column as. Defaults to the type Appian
                recommends for the column. Only a type the column reports as interchangeable is accepted; anything else is a 400
                naming the recommended type and the interchangeable set, which `GET /data-sources/tables/columns` also reports.
                `fieldType` is accepted as a synonym.
                 Example: EXTRA_LONG_TEXT.
            include (bool | Unset): Source change only: set to false to stop a target column being added as a new field. A
                column an existing field would have matched cannot be left out — that would drop the field.

                Not accepted by `POST /record-types`, which is a 400: there `fieldMappings` is the list of columns to map, so a
                column you do not want is one you leave out.
                 Default: True.
    """

    source_field_name: str
    field_name: str | Unset = UNSET
    display_name: str | Unset = UNSET
    description: str | Unset = UNSET
    type_: SourceFieldMappingType | Unset = UNSET
    include: bool | Unset = True

    def to_dict(self) -> dict[str, Any]:
        source_field_name = self.source_field_name

        field_name = self.field_name

        display_name = self.display_name

        description = self.description

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        include = self.include

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "sourceFieldName": source_field_name,
            }
        )
        if field_name is not UNSET:
            field_dict["fieldName"] = field_name
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if description is not UNSET:
            field_dict["description"] = description
        if type_ is not UNSET:
            field_dict["type"] = type_
        if include is not UNSET:
            field_dict["include"] = include

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_field_name = d.pop("sourceFieldName")

        field_name = d.pop("fieldName", UNSET)

        display_name = d.pop("displayName", UNSET)

        description = d.pop("description", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: SourceFieldMappingType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = SourceFieldMappingType(_type_)

        include = d.pop("include", UNSET)

        source_field_mapping = cls(
            source_field_name=source_field_name,
            field_name=field_name,
            display_name=display_name,
            description=description,
            type_=type_,
            include=include,
        )

        return source_field_mapping
