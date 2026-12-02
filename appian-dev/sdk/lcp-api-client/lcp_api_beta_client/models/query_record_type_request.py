from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.query_record_type_request_filters_operator import QueryRecordTypeRequestFiltersOperator
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.query_record_type_request_filter import QueryRecordTypeRequestFilter
    from ..models.query_record_type_sort_info import QueryRecordTypeSortInfo


T = TypeVar("T", bound="QueryRecordTypeRequest")


@_attrs_define
class QueryRecordTypeRequest:
    """
    Attributes:
        fields (list[str] | Unset): A list of string field names that identify which fields should be returned by the
            query Example: ['field1', 'field2', 'field3'].
        filters_operator (QueryRecordTypeRequestFiltersOperator | Unset): Operator to join the filters Default:
            QueryRecordTypeRequestFiltersOperator.AND.
        filters (list[QueryRecordTypeRequestFilter] | Unset): A list of filters to be applied to the query
        sort_info (QueryRecordTypeSortInfo | Unset):
    """

    fields: list[str] | Unset = UNSET
    filters_operator: QueryRecordTypeRequestFiltersOperator | Unset = QueryRecordTypeRequestFiltersOperator.AND
    filters: list[QueryRecordTypeRequestFilter] | Unset = UNSET
    sort_info: QueryRecordTypeSortInfo | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        fields: list[str] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = self.fields

        filters_operator: str | Unset = UNSET
        if not isinstance(self.filters_operator, Unset):
            filters_operator = self.filters_operator.value

        filters: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.filters, Unset):
            filters = []
            for filters_item_data in self.filters:
                filters_item = filters_item_data.to_dict()
                filters.append(filters_item)

        sort_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sort_info, Unset):
            sort_info = self.sort_info.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if fields is not UNSET:
            field_dict["fields"] = fields
        if filters_operator is not UNSET:
            field_dict["filtersOperator"] = filters_operator
        if filters is not UNSET:
            field_dict["filters"] = filters
        if sort_info is not UNSET:
            field_dict["sortInfo"] = sort_info

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.query_record_type_request_filter import QueryRecordTypeRequestFilter  # noqa: PLC0415
        from ..models.query_record_type_sort_info import QueryRecordTypeSortInfo  # noqa: PLC0415

        d = dict(src_dict)
        fields = cast(list[str], d.pop("fields", UNSET))

        _filters_operator = d.pop("filtersOperator", UNSET)
        filters_operator: QueryRecordTypeRequestFiltersOperator | Unset
        if isinstance(_filters_operator, Unset):
            filters_operator = UNSET
        else:
            filters_operator = QueryRecordTypeRequestFiltersOperator(_filters_operator)

        _filters = d.pop("filters", UNSET)
        filters: list[QueryRecordTypeRequestFilter] | Unset = UNSET
        if _filters is not UNSET:
            filters = []
            for filters_item_data in _filters:
                filters_item = QueryRecordTypeRequestFilter.from_dict(filters_item_data)

                filters.append(filters_item)

        _sort_info = d.pop("sortInfo", UNSET)
        sort_info: QueryRecordTypeSortInfo | Unset
        if isinstance(_sort_info, Unset):
            sort_info = UNSET
        else:
            sort_info = QueryRecordTypeSortInfo.from_dict(_sort_info)

        query_record_type_request = cls(
            fields=fields,
            filters_operator=filters_operator,
            filters=filters,
            sort_info=sort_info,
        )

        return query_record_type_request
