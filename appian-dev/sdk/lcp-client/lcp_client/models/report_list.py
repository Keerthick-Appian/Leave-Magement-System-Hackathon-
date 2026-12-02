from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_report import DatasetReport
    from ..models.process_kpi_report import ProcessKPIReport
    from ..models.process_report import ProcessReport


T = TypeVar("T", bound="ReportList")


@_attrs_define
class ReportList:
    """
    Attributes:
        items (list[DatasetReport | ProcessKPIReport | ProcessReport]): The reports on this page of results.
        total (int): Total number of reports matching the query, regardless of pagination.
        limit (int | Unset): Maximum number of items requested per page.
        offset (int | Unset): Number of items skipped from the beginning of the result set.
    """

    items: list[DatasetReport | ProcessKPIReport | ProcessReport]
    total: int
    limit: int | Unset = UNSET
    offset: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_report import DatasetReport  # noqa: PLC0415
        from ..models.process_kpi_report import ProcessKPIReport  # noqa: PLC0415

        items = []
        for items_item_data in self.items:
            items_item: dict[str, Any]
            if isinstance(items_item_data, DatasetReport):
                items_item = items_item_data.to_dict()
            elif isinstance(items_item_data, ProcessKPIReport):
                items_item = items_item_data.to_dict()
            else:
                items_item = items_item_data.to_dict()

            items.append(items_item)

        total = self.total

        limit = self.limit

        offset = self.offset

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "items": items,
                "total": total,
            }
        )
        if limit is not UNSET:
            field_dict["limit"] = limit
        if offset is not UNSET:
            field_dict["offset"] = offset

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_report import DatasetReport  # noqa: PLC0415
        from ..models.process_kpi_report import ProcessKPIReport  # noqa: PLC0415
        from ..models.process_report import ProcessReport  # noqa: PLC0415

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:

            def _parse_items_item(data: object) -> DatasetReport | ProcessKPIReport | ProcessReport:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_report_type_0 = DatasetReport.from_dict(data)

                    return componentsschemas_report_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_report_type_1 = ProcessKPIReport.from_dict(data)

                    return componentsschemas_report_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_type_2 = ProcessReport.from_dict(data)

                return componentsschemas_report_type_2

            items_item = _parse_items_item(items_item_data)

            items.append(items_item)

        total = d.pop("total")

        limit = d.pop("limit", UNSET)

        offset = d.pop("offset", UNSET)

        report_list = cls(
            items=items,
            total=total,
            limit=limit,
            offset=offset,
        )

        report_list.additional_properties = d
        return report_list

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
