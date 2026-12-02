from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.bulk_execution_agent_test_case import BulkExecutionAgentTestCase


T = TypeVar("T", bound="RunAgentTestCasesRequest")


@_attrs_define
class RunAgentTestCasesRequest:
    """
    Attributes:
        test_cases (list[BulkExecutionAgentTestCase]):
        runs_per_test_case (int):
        version_id (int | None | Unset):
        name (None | str | Unset):
        description (None | str | Unset):
        enable_llm_judge (bool | None | Unset):
    """

    test_cases: list[BulkExecutionAgentTestCase]
    runs_per_test_case: int
    version_id: int | None | Unset = UNSET
    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    enable_llm_judge: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        test_cases = []
        for test_cases_item_data in self.test_cases:
            test_cases_item = test_cases_item_data.to_dict()
            test_cases.append(test_cases_item)

        runs_per_test_case = self.runs_per_test_case

        version_id: int | None | Unset
        if isinstance(self.version_id, Unset):
            version_id = UNSET
        else:
            version_id = self.version_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        enable_llm_judge: bool | None | Unset
        if isinstance(self.enable_llm_judge, Unset):
            enable_llm_judge = UNSET
        else:
            enable_llm_judge = self.enable_llm_judge

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "testCases": test_cases,
                "runsPerTestCase": runs_per_test_case,
            }
        )
        if version_id is not UNSET:
            field_dict["versionId"] = version_id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if enable_llm_judge is not UNSET:
            field_dict["enableLlmJudge"] = enable_llm_judge

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bulk_execution_agent_test_case import BulkExecutionAgentTestCase  # noqa: PLC0415

        d = dict(src_dict)
        test_cases = []
        _test_cases = d.pop("testCases")
        for test_cases_item_data in _test_cases:
            test_cases_item = BulkExecutionAgentTestCase.from_dict(test_cases_item_data)

            test_cases.append(test_cases_item)

        runs_per_test_case = d.pop("runsPerTestCase")

        def _parse_version_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        version_id = _parse_version_id(d.pop("versionId", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_enable_llm_judge(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enable_llm_judge = _parse_enable_llm_judge(d.pop("enableLlmJudge", UNSET))

        run_agent_test_cases_request = cls(
            test_cases=test_cases,
            runs_per_test_case=runs_per_test_case,
            version_id=version_id,
            name=name,
            description=description,
            enable_llm_judge=enable_llm_judge,
        )

        run_agent_test_cases_request.additional_properties = d
        return run_agent_test_cases_request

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
