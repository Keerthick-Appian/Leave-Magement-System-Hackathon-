from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.cli_metric_record import CLIMetricRecord


T = TypeVar("T", bound="RecordCLIMetricsRequest")


@_attrs_define
class RecordCLIMetricsRequest:
    """A batch of CLI usage metrics, one record per observed value

    Attributes:
        records (list[CLIMetricRecord]): The records in the batch. A batch over 20,000 records has the excess counted as
            rejected rather than refused whole.
    """

    records: list[CLIMetricRecord]

    def to_dict(self) -> dict[str, Any]:
        records = []
        for records_item_data in self.records:
            records_item = records_item_data.to_dict()
            records.append(records_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "records": records,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cli_metric_record import CLIMetricRecord  # noqa: PLC0415

        d = dict(src_dict)
        records = []
        _records = d.pop("records")
        for records_item_data in _records:
            records_item = CLIMetricRecord.from_dict(records_item_data)

            records.append(records_item)

        record_cli_metrics_request = cls(
            records=records,
        )

        return record_cli_metrics_request
