from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.user_filter_facet_type import UserFilterFacetType
from ..models.user_filter_related_record_sort import UserFilterRelatedRecordSort
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.facet_option import FacetOption


T = TypeVar("T", bound="UserFilter")


@_attrs_define
class UserFilter:
    """
    Attributes:
        uuid (str | Unset):
        name (str | Unset):
        facet_type (UserFilterFacetType | Unset):
        expression (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation (parse +
            eval). Invalid expressions are rejected with HTTP 400.
        label_expression (str | Unset): Display label shown to users. Used by LIST_OF_VALUES and DATE_RANGE filters.
        source_ref (str | Unset): Record field reference for LIST_OF_VALUES and DATE_RANGE filters. Use the field UUID
            from listRecordTypeFields. For fields on related records: "RELATIONSHIP_UUID/FIELD_UUID".
        visibility_expression (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass
            validation (parse + eval). Invalid expressions are rejected with HTTP 400.
        default_option_expression (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass
            validation (parse + eval). Invalid expressions are rejected with HTTP 400.
        options (list[FacetOption] | Unset): Bucket definitions for LIST_OF_VALUES filters.
        start_date_expression (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass
            validation (parse + eval). Invalid expressions are rejected with HTTP 400.
        end_date_expression (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation
            (parse + eval). Invalid expressions are rejected with HTTP 400.
        order_index (int | Unset): Display order (0-based).
        allow_multiple_selections (bool | Unset):
        use_related_record_values (bool | Unset): Whether filter options are dynamically populated from a related record
            type.
        related_record_display_field (str | Unset): Relationship path to the display field
            (RELATIONSHIP_UUID/FIELD_UUID). Only present when useRelatedRecordValues is true.
        related_record_sort (UserFilterRelatedRecordSort | Unset): Sort order for related record filter options. Only
            present when useRelatedRecordValues is true.
    """

    uuid: str | Unset = UNSET
    name: str | Unset = UNSET
    facet_type: UserFilterFacetType | Unset = UNSET
    expression: str | Unset = UNSET
    label_expression: str | Unset = UNSET
    source_ref: str | Unset = UNSET
    visibility_expression: str | Unset = UNSET
    default_option_expression: str | Unset = UNSET
    options: list[FacetOption] | Unset = UNSET
    start_date_expression: str | Unset = UNSET
    end_date_expression: str | Unset = UNSET
    order_index: int | Unset = UNSET
    allow_multiple_selections: bool | Unset = UNSET
    use_related_record_values: bool | Unset = UNSET
    related_record_display_field: str | Unset = UNSET
    related_record_sort: UserFilterRelatedRecordSort | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        facet_type: str | Unset = UNSET
        if not isinstance(self.facet_type, Unset):
            facet_type = self.facet_type.value

        expression = self.expression

        label_expression = self.label_expression

        source_ref = self.source_ref

        visibility_expression = self.visibility_expression

        default_option_expression = self.default_option_expression

        options: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = []
            for options_item_data in self.options:
                options_item = options_item_data.to_dict()
                options.append(options_item)

        start_date_expression = self.start_date_expression

        end_date_expression = self.end_date_expression

        order_index = self.order_index

        allow_multiple_selections = self.allow_multiple_selections

        use_related_record_values = self.use_related_record_values

        related_record_display_field = self.related_record_display_field

        related_record_sort: str | Unset = UNSET
        if not isinstance(self.related_record_sort, Unset):
            related_record_sort = self.related_record_sort.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if name is not UNSET:
            field_dict["name"] = name
        if facet_type is not UNSET:
            field_dict["facetType"] = facet_type
        if expression is not UNSET:
            field_dict["expression"] = expression
        if label_expression is not UNSET:
            field_dict["labelExpression"] = label_expression
        if source_ref is not UNSET:
            field_dict["sourceRef"] = source_ref
        if visibility_expression is not UNSET:
            field_dict["visibilityExpression"] = visibility_expression
        if default_option_expression is not UNSET:
            field_dict["defaultOptionExpression"] = default_option_expression
        if options is not UNSET:
            field_dict["options"] = options
        if start_date_expression is not UNSET:
            field_dict["startDateExpression"] = start_date_expression
        if end_date_expression is not UNSET:
            field_dict["endDateExpression"] = end_date_expression
        if order_index is not UNSET:
            field_dict["orderIndex"] = order_index
        if allow_multiple_selections is not UNSET:
            field_dict["allowMultipleSelections"] = allow_multiple_selections
        if use_related_record_values is not UNSET:
            field_dict["useRelatedRecordValues"] = use_related_record_values
        if related_record_display_field is not UNSET:
            field_dict["relatedRecordDisplayField"] = related_record_display_field
        if related_record_sort is not UNSET:
            field_dict["relatedRecordSort"] = related_record_sort

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.facet_option import FacetOption  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        name = d.pop("name", UNSET)

        _facet_type = d.pop("facetType", UNSET)
        facet_type: UserFilterFacetType | Unset
        if isinstance(_facet_type, Unset):
            facet_type = UNSET
        else:
            facet_type = UserFilterFacetType(_facet_type)

        expression = d.pop("expression", UNSET)

        label_expression = d.pop("labelExpression", UNSET)

        source_ref = d.pop("sourceRef", UNSET)

        visibility_expression = d.pop("visibilityExpression", UNSET)

        default_option_expression = d.pop("defaultOptionExpression", UNSET)

        _options = d.pop("options", UNSET)
        options: list[FacetOption] | Unset = UNSET
        if _options is not UNSET:
            options = []
            for options_item_data in _options:
                options_item = FacetOption.from_dict(options_item_data)

                options.append(options_item)

        start_date_expression = d.pop("startDateExpression", UNSET)

        end_date_expression = d.pop("endDateExpression", UNSET)

        order_index = d.pop("orderIndex", UNSET)

        allow_multiple_selections = d.pop("allowMultipleSelections", UNSET)

        use_related_record_values = d.pop("useRelatedRecordValues", UNSET)

        related_record_display_field = d.pop("relatedRecordDisplayField", UNSET)

        _related_record_sort = d.pop("relatedRecordSort", UNSET)
        related_record_sort: UserFilterRelatedRecordSort | Unset
        if isinstance(_related_record_sort, Unset):
            related_record_sort = UNSET
        else:
            related_record_sort = UserFilterRelatedRecordSort(_related_record_sort)

        user_filter = cls(
            uuid=uuid,
            name=name,
            facet_type=facet_type,
            expression=expression,
            label_expression=label_expression,
            source_ref=source_ref,
            visibility_expression=visibility_expression,
            default_option_expression=default_option_expression,
            options=options,
            start_date_expression=start_date_expression,
            end_date_expression=end_date_expression,
            order_index=order_index,
            allow_multiple_selections=allow_multiple_selections,
            use_related_record_values=use_related_record_values,
            related_record_display_field=related_record_display_field,
            related_record_sort=related_record_sort,
        )

        user_filter.additional_properties = d
        return user_filter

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
