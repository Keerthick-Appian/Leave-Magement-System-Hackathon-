from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.business_process_field_semantic import BusinessProcessFieldSemantic
from ..types import UNSET, Unset

T = TypeVar("T", bound="BusinessProcessField")


@_attrs_define
class BusinessProcessField:
    """Maps a record type field to a semantic role in the business process.
    Use GET /design-objects/record-types/{uuid}?expand=fields,relationships
    to discover available field and relationship UUIDs.

        Attributes:
            appian_id (str): Unique identifier for this field mapping, assigned by the server.
            field_query_info (list[str]): Ordered array of Record Type UUIDs forming the path to the field.
                For a field directly on the root record type, this is a single-element
                array containing just the field UUID. For a field reached through
                relationships, list the relationship UUIDs in order, ending with the
                field UUID.
            semantic (BusinessProcessFieldSemantic): Tells the mining service how to interpret this field.

                Valid values in the CASE dataset:
                - CASE_ID (required, exactly once): Unique case identifier
                - CATEGORICAL_ATTRIBUTE: Low-cardinality filterable field
                - NUMERIC_ATTRIBUTE: Numeric field for aggregation
                - DESCRIPTIVE_ATTRIBUTE: Free-text or high-cardinality field

                Valid values in the EVENT dataset:
                - CASE_ID (required, exactly once): Foreign key to the CASE dataset's CASE_ID
                - ACTION (required): Activity or step name
                - START (required if COMPLETE absent): Event start timestamp
                - COMPLETE (required if START absent): Event completion timestamp
                - CATEGORICAL_ATTRIBUTE: Low-cardinality filterable field
                - NUMERIC_ATTRIBUTE: Numeric field for aggregation
                - DESCRIPTIVE_ATTRIBUTE: Free-text or high-cardinality field
                - EVENT_USER: The user or actor who performed the event
                - AUTOMATION_TYPE: Whether the event was manual or automated
            name_override (None | str | Unset): Optional override for the field name in the process mining UI. Null means
                the name from the underlying data source is used.
            description (None | str | Unset): Optional description of what this field represents.
    """

    appian_id: str
    field_query_info: list[str]
    semantic: BusinessProcessFieldSemantic
    name_override: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        appian_id = self.appian_id

        field_query_info = self.field_query_info

        semantic = self.semantic.value

        name_override: None | str | Unset
        if isinstance(self.name_override, Unset):
            name_override = UNSET
        else:
            name_override = self.name_override

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "appianId": appian_id,
                "fieldQueryInfo": field_query_info,
                "semantic": semantic,
            }
        )
        if name_override is not UNSET:
            field_dict["nameOverride"] = name_override
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        appian_id = d.pop("appianId")

        field_query_info = cast(list[str], d.pop("fieldQueryInfo"))

        semantic = BusinessProcessFieldSemantic(d.pop("semantic"))

        def _parse_name_override(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_override = _parse_name_override(d.pop("nameOverride", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        business_process_field = cls(
            appian_id=appian_id,
            field_query_info=field_query_info,
            semantic=semantic,
            name_override=name_override,
            description=description,
        )

        business_process_field.additional_properties = d
        return business_process_field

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
