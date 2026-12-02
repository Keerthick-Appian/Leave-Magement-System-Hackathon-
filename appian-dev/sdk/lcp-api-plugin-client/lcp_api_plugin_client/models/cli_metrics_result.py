from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CLIMetricsResult")


@_attrs_define
class CLIMetricsResult:
    """How much of a batch was recorded

    Attributes:
        accepted (int): How many records were recorded Example: 3.
        rejected (int): How many records were counted and skipped, including any past the batch limit Example: 0.
        problems (list[str]): Why records were rejected, one line each. At most 10 lines, however many records were
            rejected. Example: [].
    """

    accepted: int
    rejected: int
    problems: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        accepted = self.accepted

        rejected = self.rejected

        problems = self.problems

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "accepted": accepted,
                "rejected": rejected,
                "problems": problems,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        accepted = d.pop("accepted")

        rejected = d.pop("rejected")

        problems = cast(list[str], d.pop("problems"))

        cli_metrics_result = cls(
            accepted=accepted,
            rejected=rejected,
            problems=problems,
        )

        cli_metrics_result.additional_properties = d
        return cli_metrics_result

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
