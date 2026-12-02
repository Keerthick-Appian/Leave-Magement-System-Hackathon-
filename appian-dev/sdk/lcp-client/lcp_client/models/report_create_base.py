from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_type import ReportType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportCreateBase")


@_attrs_define
class ReportCreateBase:
    """Common properties shared by all Report creation request subtypes. This schema exists solely as the single source of
    truth for automated conformance tests — it is NOT referenced via allOf by the subtypes. See ADR-APAPI-0002.

        Attributes:
            report_type (ReportType): Discriminator indicating the type of report.
            name (str): Display name of the report. Must be non-empty, non-blank, and at most 100 characters.
            description (None | str | Unset): Optional description. Must be at most 250 characters.
    """

    report_type: ReportType
    name: str
    description: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        report_type = self.report_type.value

        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reportType": report_type,
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        report_type = ReportType(d.pop("reportType"))

        name = d.pop("name")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        report_create_base = cls(
            report_type=report_type,
            name=name,
            description=description,
        )

        report_create_base.additional_properties = d
        return report_create_base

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
