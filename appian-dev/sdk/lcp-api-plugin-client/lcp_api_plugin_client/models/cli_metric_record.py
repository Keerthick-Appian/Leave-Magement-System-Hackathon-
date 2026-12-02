from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CLIMetricRecord")


@_attrs_define
class CLIMetricRecord:
    """One value for one metric key. A record that breaks any constraint here is counted as rejected and skipped; the rest
    of the batch is still recorded.

        Attributes:
            key (str): The metric key, without the ``devmcp.`` prefix the plugin adds. Must begin with ``cli.``, have at
                most 6 dot-separated segments, and match the pattern: lowercase alphanumeric segments with optional internal
                dashes. Example: cli.verb.check.
            value (int): The wall-clock milliseconds of the invocation that produced the key Example: 208.
    """

    key: str
    value: int

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        value = d.pop("value")

        cli_metric_record = cls(
            key=key,
            value=value,
        )

        return cli_metric_record
