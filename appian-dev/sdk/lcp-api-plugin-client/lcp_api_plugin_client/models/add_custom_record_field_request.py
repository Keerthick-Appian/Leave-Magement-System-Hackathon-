from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.add_custom_record_field_request_calculation_type import AddCustomRecordFieldRequestCalculationType
from ..models.add_custom_record_field_request_field_type import AddCustomRecordFieldRequestFieldType
from ..models.add_custom_record_field_request_template_type import AddCustomRecordFieldRequestTemplateType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AddCustomRecordFieldRequest")


@_attrs_define
class AddCustomRecordFieldRequest:
    """Request body for adding a custom (calculated/expression-based) field to a record type.

    Attributes:
        field_name (str): The field name
        field_type (AddCustomRecordFieldRequestFieldType): The return type of the expression
        expression (str): An Appian SAIL expression. Validated on create/update via two-pass validation (parse + eval).
            Invalid expressions are rejected with HTTP 400.
        version_id (str | Unset): Current version ID for optimistic concurrency control. Read it from the record type
            (GET /record-types/{uuid}) and pass it back to be sure nobody else changed the record type in between; a stale
            token is refused with 409. Optional — an omitted or blank value skips the check and writes unguarded. Example:
            7.
        calculation_type (AddCustomRecordFieldRequestCalculationType | Unset): When the expression is evaluated.
            Default: AddCustomRecordFieldRequestCalculationType.REAL_TIME.
        template_type (AddCustomRecordFieldRequestTemplateType | Unset): Template type. Only NONE is currently
            supported. Default: AddCustomRecordFieldRequestTemplateType.NONE.
        display_name (str | Unset): Human-readable display name. Defaults to fieldName.
        description (str | Unset): Field description
    """

    field_name: str
    field_type: AddCustomRecordFieldRequestFieldType
    expression: str
    version_id: str | Unset = UNSET
    calculation_type: AddCustomRecordFieldRequestCalculationType | Unset = (
        AddCustomRecordFieldRequestCalculationType.REAL_TIME
    )
    template_type: AddCustomRecordFieldRequestTemplateType | Unset = AddCustomRecordFieldRequestTemplateType.NONE
    display_name: str | Unset = UNSET
    description: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        field_name = self.field_name

        field_type = self.field_type.value

        expression = self.expression

        version_id = self.version_id

        calculation_type: str | Unset = UNSET
        if not isinstance(self.calculation_type, Unset):
            calculation_type = self.calculation_type.value

        template_type: str | Unset = UNSET
        if not isinstance(self.template_type, Unset):
            template_type = self.template_type.value

        display_name = self.display_name

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "fieldName": field_name,
                "fieldType": field_type,
                "expression": expression,
            }
        )
        if version_id is not UNSET:
            field_dict["versionId"] = version_id
        if calculation_type is not UNSET:
            field_dict["calculationType"] = calculation_type
        if template_type is not UNSET:
            field_dict["templateType"] = template_type
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field_name = d.pop("fieldName")

        field_type = AddCustomRecordFieldRequestFieldType(d.pop("fieldType"))

        expression = d.pop("expression")

        version_id = d.pop("versionId", UNSET)

        _calculation_type = d.pop("calculationType", UNSET)
        calculation_type: AddCustomRecordFieldRequestCalculationType | Unset
        if isinstance(_calculation_type, Unset):
            calculation_type = UNSET
        else:
            calculation_type = AddCustomRecordFieldRequestCalculationType(_calculation_type)

        _template_type = d.pop("templateType", UNSET)
        template_type: AddCustomRecordFieldRequestTemplateType | Unset
        if isinstance(_template_type, Unset):
            template_type = UNSET
        else:
            template_type = AddCustomRecordFieldRequestTemplateType(_template_type)

        display_name = d.pop("displayName", UNSET)

        description = d.pop("description", UNSET)

        add_custom_record_field_request = cls(
            field_name=field_name,
            field_type=field_type,
            expression=expression,
            version_id=version_id,
            calculation_type=calculation_type,
            template_type=template_type,
            display_name=display_name,
            description=description,
        )

        return add_custom_record_field_request
